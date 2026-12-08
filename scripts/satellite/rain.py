import argparse
import calendar
import json
from collections import defaultdict
from datetime import datetime, timezone, timedelta
from pathlib import Path
import ee

PROJECT = 'ee-faviolc2'
ASSET = 'projects/ee-faviolc2/assets/mapIndonesia514_shp'
PRODUCT = 'NASA/GPM_L3/IMERG_V07'
BAND = 'precipitation'
FOLDER = 'GEE_Indonesia514_GPM_IMERG_V07_Precipitation_Monthly'
IDS = ['districtID', 'district', 'provinceID', 'province', 'islandID', 'island']
STATS = {'mean':'precip_mean','median':'precip_median','min':'precip_min','max':'precip_max','stdDev':'precip_stddev','p10':'precip_p10','p25':'precip_p25','p75':'precip_p75','p90':'precip_p90','count':'precip_valid_pixel_count'}
FIELDS = IDS + ['year','month','ym','date'] + list(STATS.values()) + ['precip_iqr','precip_valid_area_m2','precip_valid_area_share','grid_area_m2','district_area_m2','n_gpm_images','expected_gpm_images','distinct_gpm_timestamps','temporal_coverage_share','complete_month','n_provisional_images','product','product_version','source_band','source_units','source_frequency','output_units','monthly_method','scale_m','boundary_asset']

def divide(a,b):
    return ee.Algorithms.If(ee.Algorithms.IsEqual(a,None),None,ee.Algorithms.If(ee.Algorithms.IsEqual(b,None),None,ee.Algorithms.If(ee.Number(b).gt(0),ee.Number(a).divide(ee.Number(b)),None)))

def difference(a,b):
    return ee.Algorithms.If(ee.Algorithms.IsEqual(a,None),None,ee.Algorithms.If(ee.Algorithms.IsEqual(b,None),None,ee.Number(a).subtract(ee.Number(b))))

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--mode',choices=['pilot','production'],default='pilot')
    p.add_argument('--start-year',type=int,default=1998)
    p.add_argument('--end-year',type=int,default=2026)
    p.add_argument('--submit',action='store_true')
    args = p.parse_args()
    if args.start_year > args.end_year:
        p.error('start-year must not exceed end-year')
    ee.Initialize(project=PROJECT)
    districts = ee.FeatureCollection(ASSET)
    n = districts.size().getInfo()
    unique = districts.aggregate_count_distinct('districtID').getInfo()
    print('Districts:',n,'Unique IDs:',unique)
    if n != 514 or unique != 514:
        raise RuntimeError('Boundary validation failed')
    districts = districts.map(lambda f: f.set('district_area_m2',f.geometry().area(1)))
    gpm = ee.ImageCollection(PRODUCT).select(BAND)
    bounds = ee.Dictionary({'first':gpm.aggregate_min('system:time_start'),'last':gpm.aggregate_max('system:time_start')}).getInfo()
    epoch = datetime(1970,1,1,tzinfo=timezone.utc)
    first = epoch + timedelta(milliseconds=bounds['first'])
    last = epoch + timedelta(milliseconds=bounds['last'])
    print('First image:',first,'Last image:',last)
    projection = ee.Image(gpm.first()).projection().getInfo()
    grid = dict(crs=projection['crs'],crsTransform=projection['transform'],tileScale=8,maxPixelsPerRegion=100000000)
    print('Native projection:',projection)
    scale = ee.Image(gpm.first()).projection().nominalScale().getInfo()
    reducer = ee.Reducer.mean()
    for r in [ee.Reducer.median(),ee.Reducer.minMax(),ee.Reducer.stdDev(),ee.Reducer.percentile([10,25,75,90]),ee.Reducer.count()]:
        reducer = reducer.combine(reducer2=r,sharedInputs=True)

    def monthly(year,month):
        start = ee.Date.fromYMD(year,month,1)
        end = start.advance(1,'month')
        col = gpm.filterDate(start,end)
        expected = calendar.monthrange(year,month)[1]*48
        count = col.size()
        distinct = col.aggregate_count_distinct('system:time_start')
        # Check that every expected half-hour timestamp exists, not just the count.
        expected_times = ee.List.sequence(start.millis(),end.millis().subtract(1800000),1800000)
        actual_times = ee.List(col.aggregate_array('system:time_start'))
        missing = expected_times.removeAll(actual_times).size()
        complete = count.eq(expected).And(ee.Number(distinct).eq(expected)).And(missing.eq(0))
        # An incomplete month stays missing; do not extrapolate or turn it into zero.
        empty = ee.Image.constant(0).rename('precip').toFloat().selfMask()
        total = col.sum().multiply(0.5).rename('precip').toFloat()
        total = total.updateMask(col.count().eq(expected))
        image = ee.Image(ee.Algorithms.If(complete,total,empty))
        stats = image.reduceRegions(collection=districts,reducer=reducer,**grid)
        area = ee.Image.pixelArea()
        # Explicit zero for missing area; precipitation itself remains masked.
        area_image = area.updateMask(image.mask()).unmask(0).rename('valid_area_m2').addBands(area.rename('grid_area_m2'))
        areas = area_image.reduceRegions(collection=districts,reducer=ee.Reducer.sum(),**grid)
        joined = ee.FeatureCollection(ee.Join.saveFirst('area_feature').apply(primary=stats,secondary=areas,condition=ee.Filter.equals(leftField='districtID',rightField='districtID')))
        def row(feature):
            f = ee.Feature(feature)
            a = ee.Feature(f.get('area_feature'))
            valid = a.get('valid_area_m2')
            total_area = a.get('grid_area_m2')
            props = {k:f.get(k) for k in IDS}
            props.update({v:f.get(k) for k,v in STATS.items()})
            props.update(dict(year=year,month=month,ym=f'{year:04d}-{month:02d}',date=f'{year:04d}-{month:02d}-01',precip_iqr=difference(f.get('p75'),f.get('p25')),precip_valid_area_m2=valid,precip_valid_area_share=divide(valid,total_area),grid_area_m2=total_area,district_area_m2=f.get('district_area_m2'),n_gpm_images=count,expected_gpm_images=expected,distinct_gpm_timestamps=distinct,temporal_coverage_share=count.divide(expected),complete_month=complete,n_provisional_images=col.filter(ee.Filter.eq('status','provisional')).size(),product=PRODUCT,product_version='07',source_band=BAND,source_units='mm/hour',source_frequency='30-minute',output_units='mm/month',monthly_method='sum_half_hourly_rates_times_0.5_complete_pixels_only',scale_m=scale,boundary_asset=ASSET))
            return ee.Feature(None,props)
        return joined.map(row)

    groups = defaultdict(list)
    now = datetime.now(timezone.utc)
    if args.mode == 'pilot':
        groups[2005] = [1]
    else:
        for year in range(max(args.start_year,first.year),min(args.end_year,last.year)+1):
            for month in range(1,13):
                if (year,month) < (first.year,first.month) or (year,month) > (last.year,last.month) or (year,month) >= (now.year,now.month):
                    continue
                groups[year].append(month)
    if not groups:
        raise RuntimeError('No months selected')
    protected = set()
    for task in ee.batch.Task.list():
        if task.state in {'READY','PENDING','RUNNING','COMPLETED','SUCCEEDED','CANCEL_REQUESTED'} and task.config:
            protected.add(task.config.get('description'))
    print('Mode:',args.mode,'Export groups:',len(groups),'Expected rows:',514*sum(map(len,groups.values())))
    if not args.submit:
        print('DRY RUN: no tasks will be submitted')
    manifest = Path(__file__).with_name('rain_tasks.jsonl')
    for year,months in sorted(groups.items()):
        suffix = 'PILOT_2005_01' if args.mode == 'pilot' else str(year)
        name = 'Indonesia514_GPM_IMERG_V07_Precipitation_Monthly_'+suffix
        print(name,'Months:',months)
        if name in protected:
            print('SKIPPED: existing task')
            continue
        if not args.submit:
            continue
        table = ee.FeatureCollection([monthly(year,m) for m in months]).flatten()
        task = ee.batch.Export.table.toDrive(collection=table,description=name,folder=FOLDER,fileNamePrefix=name,fileFormat='CSV',selectors=FIELDS)
        task.start()
        with manifest.open('a',encoding='utf-8') as f:
            f.write(json.dumps(dict(task_id=task.id,description=name,year=year,months=months,expected_rows=514*len(months),asset=ASSET,product=PRODUCT,submitted_at=datetime.now(timezone.utc).isoformat()))+'\n')
        print('SUBMITTED:',task.id)
    print('Finished.')

if __name__ == '__main__':
    main()
