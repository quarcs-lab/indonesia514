"""Indonesia514 monthly MCD64A1 burned area. Dry run unless --submit."""
import argparse
import json
from collections import defaultdict
from datetime import datetime, timezone, timedelta
from pathlib import Path
import ee

PROJECT = 'ee-faviolc2'
ASSET = f'projects/{PROJECT}/assets/mapIndonesia514_shp'
PRODUCT = 'MODIS/061/MCD64A1'
FOLDER = 'GEE_Indonesia514_MCD64A1_Fire_Monthly_V2'
PREFIX = 'Indonesia514_MCD64A1_Fire_Monthly_V2_'
IDS = ['districtID','district','provinceID','province','islandID','island']
STAT = {'mean':'mean','median':'median','min':'min','max':'max','stdDev':'stddev','p10':'p10','p25':'p25','p75':'p75','p90':'p90','count':'valid_pixel_count'}
ACTIVE = {'READY','PENDING','RUNNING','COMPLETED','SUCCEEDED','CANCEL_REQUESTED'}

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
    n, unique = fc.size().getInfo(), fc.aggregate_count_distinct('districtID').getInfo()
    print('Districts:', n, 'Unique IDs:', unique)
    if n != 514 or unique != 514 or fc.filter(ee.Filter.notNull(IDS)).size().getInfo()!=514:
        raise RuntimeError('Boundary validation failed')
    fc = fc.map(lambda f: f.set('district_area_m2', f.geometry().area(1)))
    source = ee.ImageCollection(PRODUCT).select(['BurnDate','QA'])
    counts = defaultdict(int)
    for t in source.aggregate_array('system:time_start').getInfo():
        dt = datetime(1970,1,1,tzinfo=timezone.utc)+timedelta(milliseconds=t)
        counts[dt.strftime('%Y-%m')] += 1
    if not counts: raise RuntimeError('Empty collection')
    print('First available month:',min(counts),'Last available month:',max(counts))
    projection=ee.Image(source.first()).select('BurnDate').projection()
    proj=projection.getInfo(); nominal=projection.nominalScale().getInfo()
    grid=dict(crs=proj['crs'],crsTransform=proj['transform'],tileScale=8,maxPixelsPerRegion=100000000)
    print('Native projection:',proj)
    cutoff=datetime.now(timezone.utc).strftime('%Y-%m')
    eligible=sorted(m for m in counts if m>='2000-11' and m<cutoff)
    selected=[args.pilot_month] if args.mode=='pilot' else [m for m in eligible if args.start_year<=int(m[:4])<=args.end_year]
    if not selected or any(m not in eligible or counts[m]!=1 for m in selected):
        raise RuntimeError('Selected month unavailable or has unexpected image count')
    groups=defaultdict(list)
    for m in selected: groups[int(m[:4])].append(m)
    jobs=[]
    for year,months in sorted(groups.items()):
        for i in range(0,len(months),args.months_per_task):
            chunk=months[i:i+args.months_per_task]
            suffix=('PILOT_'+chunk[0].replace('-','_') if args.mode=='pilot' else str(year) if args.months_per_task==12 else chunk[0].replace('-','_')+'_'+chunk[-1].replace('-','_'))
            jobs.append((PREFIX+suffix,chunk))
    print('Mode:',args.mode,'Export groups:',len(jobs),'Expected rows:',514*len(selected))
    print('Selected period:',selected[0],selected[-1])
    if not args.submit:
        print('DRY RUN: no tasks will be submitted')
        for name,months in jobs: print(name,months)
        return
    reducer=ee.Reducer.mean()
    for r in [ee.Reducer.median(),ee.Reducer.minMax(),ee.Reducer.stdDev(),ee.Reducer.percentile([10,25,75,90]),ee.Reducer.count(),ee.Reducer.sum().unweighted().setOutputs(['pixel_count_burned'])]:
        reducer=reducer.combine(reducer2=r,sharedInputs=True)
    def div(a,b):
        return ee.Algorithms.If(ee.Algorithms.IsEqual(a,None),None,ee.Algorithms.If(ee.Algorithms.IsEqual(b,None),None,ee.Algorithms.If(ee.Number(b).gt(0),ee.Number(a).divide(ee.Number(b)),None)))
    def diff(a,b):
        return ee.Algorithms.If(ee.Algorithms.IsEqual(a,None),None,ee.Algorithms.If(ee.Algorithms.IsEqual(b,None),None,ee.Number(a).subtract(ee.Number(b))))
    def monthly(ym):
        y,m=map(int,ym.split('-')); start=ee.Date.fromYMD(y,m,1)
        img=ee.Image(source.filterDate(start,start.advance(1,'month')).first())
        qa=img.select('QA'); bd=img.select('BurnDate').unmask(0)
        land=qa.bitwiseAnd(1).eq(1)
        valid=land.And(qa.bitwiseAnd(2).neq(0)).And(bd.gte(0)).And(bd.lte(366))
        burned=bd.gt(0).updateMask(valid).rename('burned').toByte()
        stats=burned.reduceRegions(collection=fc,reducer=reducer,**grid)
        area=ee.Image.pixelArea()
        # Zero area only for diagnostics; burned area is null if no valid area.
        areas=area.multiply(burned).unmask(0,False).rename('raw_burned_area_m2').addBands(area.updateMask(burned.mask()).unmask(0,False).rename('burned_valid_area_m2')).addBands(area.updateMask(land).unmask(0,False).rename('land_area_m2')).addBands(area.rename('grid_area_m2'))
        stats=areas.reduceRegions(collection=stats,reducer=ee.Reducer.sum(),**grid)
        def finish(f):
            f=ee.Feature(f); va=f.get('burned_valid_area_m2'); ga=f.get('grid_area_m2'); la=f.get('land_area_m2')
            ba=ee.Algorithms.If(ee.Number(ee.Algorithms.If(ee.Algorithms.IsEqual(va,None),0,va)).gt(0),f.get('raw_burned_area_m2'),None)
            props={k:f.get(k) for k in IDS}
            props.update({f'burned_{v}':f.get(k) for k,v in STAT.items()})
            props.update({'year':y,'month':m,'ym':ym,'date':ym+'-01','burned_iqr':diff(f.get('p75'),f.get('p25')),'burned_pixel_count':f.get('pixel_count_burned'),'burned_pixel_share':div(f.get('pixel_count_burned'),f.get('count')),'burned_valid_area_m2':va,'burned_valid_area_share':div(va,ga),'burned_valid_land_share':div(va,la),'burned_area_m2':ba,'burned_area_km2':div(ba,1e6),'burned_area_ha':div(ba,1e4),'burned_area_share':div(ba,ga),'burned_area_observed_share':div(ba,va),'grid_area_m2':ga,'land_area_m2':la,'district_area_m2':f.get('district_area_m2'),'n_source_images':counts[ym],'source_available':True,'product':PRODUCT,'product_version':'061','source_frequency':'monthly','monthly_method':'native_monthly_product','qa_rule':'QA bits 0 and 1 set; masked BurnDate restored to zero only on QA-valid land; BurnDate in [0,366]','burn_rule':'BurnDate > 0','nominal_scale_m':nominal,'boundary_asset':ASSET})
            return ee.Feature(None,props)
        return stats.map(finish)
    selectors=IDS+['year','month','ym','date']+[f'burned_{v}' for v in STAT.values()]+['burned_iqr','burned_pixel_count','burned_pixel_share','burned_valid_area_m2','burned_valid_area_share','burned_valid_land_share','burned_area_m2','burned_area_km2','burned_area_ha','burned_area_share','burned_area_observed_share','grid_area_m2','land_area_m2','district_area_m2','n_source_images','source_available','product','product_version','source_frequency','monthly_method','qa_rule','burn_rule','nominal_scale_m','boundary_asset']
    protected={t.config.get('description') for t in ee.batch.Task.list() if t.config and t.state in ACTIVE}
    manifest=Path(__file__).resolve().with_name('burn_v2_tasks.jsonl')
    if manifest.exists():
        for line in manifest.read_text(encoding='utf-8').splitlines():
            if not line.strip(): continue
            r=json.loads(line)
            if r.get('mode')!=args.mode: continue
            if ee.data.getTaskStatus(r['task_id'])[0].get('state') in ACTIVE:
                for name,months in jobs:
                    if name!=r['description'] and set(months)&set(r['months']): raise RuntimeError('Overlapping export: '+r['description'])
                protected.add(r['description'])
    for name,months in jobs:
        print(name,months)
        if name in protected: print('SKIPPED: existing task'); continue
        table=ee.FeatureCollection([monthly(m) for m in months]).flatten()
        task=ee.batch.Export.table.toDrive(collection=table,description=name,folder=FOLDER,fileNamePrefix=name,fileFormat='CSV',selectors=selectors)
        task.start()
        with manifest.open('a',encoding='utf-8') as f:
            f.write(json.dumps({'task_id':task.id,'description':name,'months':months,'mode':args.mode,'expected_rows':514*len(months),'asset':ASSET,'product':PRODUCT,'submitted_at':datetime.now(timezone.utc).isoformat()})+'\n')
        print('SUBMITTED:',task.id)
    print('Finished.')

if __name__=='__main__': main()
