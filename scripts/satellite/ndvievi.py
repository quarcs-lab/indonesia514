"""Indonesia514 MOD13Q1 monthly panel. Dry run by default; --submit opts in."""
import argparse
import json
from collections import defaultdict
from datetime import datetime, timezone, timedelta
from pathlib import Path
import ee

PROJECT = 'ee-faviolc2'
ASSET = f'projects/{PROJECT}/assets/mapIndonesia514_shp'
PRODUCT = 'MODIS/061/MOD13Q1'
FOLDER = 'GEE_Indonesia514_MOD13Q1_NDVI_EVI_Monthly'
PREFIX = 'Indonesia514_MOD13Q1_NDVI_EVI_Monthly_'
IDS = ['districtID','district','provinceID','province','islandID','island']
STAT = {'mean':'mean','median':'median','min':'min','max':'max','stdDev':'stddev','p10':'p10','p25':'p25','p75':'p75','p90':'p90','count':'valid_pixel_count'}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--mode', choices=['pilot','production'], default='pilot')
    p.add_argument('--start-year', type=int, default=2000)
    p.add_argument('--end-year', type=int, default=2026)
    p.add_argument('--pilot-month', default='2017-08')
    p.add_argument('--months-per-task', type=int, choices=[1,2,3,4,6,12], default=12)
    p.add_argument('--submit', action='store_true')
    args = p.parse_args()
    ee.Initialize(project=PROJECT)
    fc = ee.FeatureCollection(ASSET)
    n = fc.size().getInfo()
    unique = fc.aggregate_count_distinct('districtID').getInfo()
    print('Districts:', n, 'Unique IDs:', unique)
    if n != 514 or unique != 514 or fc.filter(ee.Filter.notNull(IDS)).size().getInfo()!=514:
        raise RuntimeError('Boundary validation failed')
    fc = fc.map(lambda f: f.set('district_area_m2', f.geometry().area(1)))
    source = ee.ImageCollection(PRODUCT).select(['NDVI','EVI','SummaryQA'])
    stamps = source.aggregate_array('system:time_start').getInfo()
    counts = defaultdict(int)
    for t in stamps:
        dt = datetime(1970,1,1,tzinfo=timezone.utc)+timedelta(milliseconds=t)
        counts[dt.strftime('%Y-%m')] += 1
    if not counts:
        raise RuntimeError('Empty source collection')
    print('First available month:', min(counts), 'Last available month:', max(counts))
    proj = ee.Image(source.first()).select('NDVI').projection().getInfo()
    grid = dict(crs=proj['crs'], crsTransform=proj['transform'], tileScale=8, maxPixelsPerRegion=100000000)
    print('Native projection:', proj)
    nominal = ee.Image(source.first()).select('NDVI').projection().nominalScale().getInfo()
    now = datetime.now(timezone.utc)
    # A composite nominally spans 16 days; leave a conservative 16-day buffer after month end.
    cutoff = (now-timedelta(days=16)).strftime('%Y-%m')
    eligible = sorted(m for m in counts if m >= '2000-03' and m < cutoff)
    if args.mode == 'pilot':
        if args.pilot_month not in eligible:
            raise RuntimeError('Pilot month not available or not mature')
        selected = [args.pilot_month]
    else:
        selected = [m for m in eligible if args.start_year <= int(m[:4]) <= args.end_year]
    if not selected:
        raise RuntimeError('No selected months')
    groups = defaultdict(list)
    for m in selected:
        groups[int(m[:4])].append(m)
    jobs = []
    for year, months in sorted(groups.items()):
        for i in range(0,len(months),args.months_per_task):
            chunk = months[i:i+args.months_per_task]
            suffix = ('PILOT_'+chunk[0].replace('-','_') if args.mode=='pilot' else str(year) if args.months_per_task==12 else chunk[0].replace('-','_')+'_'+chunk[-1].replace('-','_'))
            jobs.append((PREFIX+suffix, chunk))
    print('Mode:', args.mode, 'Export groups:', len(jobs), 'Expected rows:', 514*len(selected))
    print('Selected period:', selected[0], selected[-1])
    if not args.submit:
        print('DRY RUN: no tasks will be submitted')
        for name, months in jobs: print(name, months)
        return
    reducer = ee.Reducer.mean()
    for r in [ee.Reducer.median(),ee.Reducer.minMax(),ee.Reducer.stdDev(),ee.Reducer.percentile([10,25,75,90]),ee.Reducer.count()]:
        reducer = reducer.combine(reducer2=r, sharedInputs=True)
    def mask_scale(img):
        # Preserve Bolivia's acceptance of good and marginal quality.
        qa = img.select('SummaryQA')
        vi = img.select(['NDVI','EVI'])
        valid_range = vi.gte(-2000).And(vi.lte(10000))
        return vi.updateMask(valid_range).updateMask(qa.lte(1).And(qa.gte(0))).multiply(0.0001).rename(['ndvi','evi']).toFloat().copyProperties(img,['system:time_start'])
    def safe_div(a,b):
        a0=ee.Algorithms.IsEqual(a,None); b0=ee.Algorithms.IsEqual(b,None)
        return ee.Algorithms.If(a0,None,ee.Algorithms.If(b0,None,ee.Algorithms.If(ee.Number(b).gt(0),ee.Number(a).divide(ee.Number(b)),None)))
    def safe_diff(a,b):
        return ee.Algorithms.If(ee.Algorithms.IsEqual(a,None),None,ee.Algorithms.If(ee.Algorithms.IsEqual(b,None),None,ee.Number(a).subtract(ee.Number(b))))
    def monthly(ym):
        y,m = map(int,ym.split('-'))
        start=ee.Date.fromYMD(y,m,1)
        c=source.filterDate(start,start.advance(1,'month')).map(mask_scale)
        vi=c.median().rename(['ndvi','evi'])
        obs=c.count().rename(['ndvi_valid_obs','evi_valid_obs'])
        stats=vi.reduceRegions(collection=fc,reducer=reducer,**grid)
        area=ee.Image.pixelArea()
        # Unmask with zero only for area/count diagnostics, never vegetation values.
        areas=area.updateMask(vi.select('ndvi').mask()).unmask(0,False).rename('ndvi_valid_area_m2').addBands(area.updateMask(vi.select('evi').mask()).unmask(0,False).rename('evi_valid_area_m2')).addBands(area.rename('grid_area_m2'))
        stats2=areas.reduceRegions(collection=stats,reducer=ee.Reducer.sum(),**grid)
        # Mean number of valid composites over the entire rasterized district.
        stats3=obs.unmask(0,False).reduceRegions(collection=stats2,reducer=ee.Reducer.mean(),**grid)
        def finish(f):
            f=ee.Feature(f)
            props={k:f.get(k) for k in IDS}
            props.update({'year':y,'month':m,'ym':ym,'date':ym+'-01','district_area_m2':f.get('district_area_m2'),'grid_area_m2':f.get('grid_area_m2'),'n_modis_images':counts[ym],'product':PRODUCT,'product_version':'061','source_frequency':'16-day','monthly_method':'median_of_valid_composites_by_start_month','qa_rule':'SummaryQA in [0,1]; raw VI in [-2000,10000]','scale_factor':0.0001,'nominal_scale_m':nominal,'boundary_asset':ASSET})
            for band in ['ndvi','evi']:
                for k,v in STAT.items(): props[f'{band}_{v}']=f.get(f'{band}_{k}')
                props[f'{band}_iqr']=safe_diff(f.get(f'{band}_p75'),f.get(f'{band}_p25'))
                a=f.get(f'{band}_valid_area_m2')
                props[f'{band}_valid_area_m2']=a
                props[f'{band}_valid_area_share']=safe_div(a,f.get('grid_area_m2'))
                props[f'{band}_valid_obs_mean']=f.get(f'{band}_valid_obs')
            return ee.Feature(None,props)
        return stats3.map(finish)
    selectors=IDS+['year','month','ym','date']
    for b in ['ndvi','evi']:
        selectors += [f'{b}_{v}' for v in STAT.values()]+[f'{b}_{v}' for v in ['iqr','valid_area_m2','valid_area_share','valid_obs_mean']]
    selectors += ['district_area_m2','grid_area_m2','n_modis_images','product','product_version','source_frequency','monthly_method','qa_rule','scale_factor','nominal_scale_m','boundary_asset']
    protected=set()
    for t in ee.batch.Task.list():
        if t.config and t.state in ['READY','RUNNING','COMPLETED','SUCCEEDED','PENDING','CANCEL_REQUESTED']:
            protected.add(t.config.get('description'))
    manifest=Path(__file__).resolve().with_name('ndvievi_tasks.jsonl')
    # Protect against different block layouts overlapping already submitted months.
    if manifest.exists():
        for line in manifest.read_text(encoding='utf-8').splitlines():
            if not line.strip(): continue
            r=json.loads(line)
            if r.get('mode')!=args.mode: continue
            state=ee.data.getTaskStatus(r['task_id'])[0].get('state')
            if state in ['READY','RUNNING','COMPLETED','SUCCEEDED','PENDING','CANCEL_REQUESTED']:
                for name,months in jobs:
                    if name!=r['description'] and set(months)&set(r['months']):
                        raise RuntimeError('Overlapping active/completed export: '+r['description'])
                protected.add(r['description'])
    for name,months in jobs:
        print(name,months)
        if name in protected:
            print('SKIPPED: existing task'); continue
        table=ee.FeatureCollection([monthly(m) for m in months]).flatten()
        task=ee.batch.Export.table.toDrive(collection=table,description=name,folder=FOLDER,fileNamePrefix=name,fileFormat='CSV',selectors=selectors)
        task.start()
        with manifest.open('a',encoding='utf-8') as f:
            f.write(json.dumps({'task_id':task.id,'description':name,'months':months,'mode':args.mode,'expected_rows':514*len(months),'asset':ASSET,'product':PRODUCT,'submitted_at':datetime.now(timezone.utc).isoformat()})+'\n')
        print('SUBMITTED:',task.id)
    print('Finished.')

if __name__=='__main__':
    main()
