import ee
import argparse
import json
from datetime import datetime, timezone, timedelta
from pathlib import Path
from collections import defaultdict

# ============================================================
# INDONESIA514 - MONTHLY TEMPERATURE PANEL
# Adapted from the original Bolivia GEE workflow.
# ============================================================

PROJECT = "ee-faviolc2"
ASSET = "projects/ee-faviolc2/assets/mapIndonesia514_shp"
PRODUCT = "ECMWF/ERA5_LAND/MONTHLY_AGGR"
BAND = "temperature_2m"

DRIVE_FOLDER = "GEE_Indonesia514_ERA5Land_Temperature_Monthly"

SCALE = 11132
TILE_SCALE = 8
MAX_PIXELS = 100000000

ID_FIELDS = [
    "districtID",
    "district",
    "provinceID",
    "province",
    "islandID",
    "island"
]

STAT_FIELDS = {
    "mean": "temperature_mean",
    "median": "temperature_median",
    "min": "temperature_min",
    "max": "temperature_max",
    "stdDev": "temperature_stddev",
    "p10": "temperature_p10",
    "p25": "temperature_p25",
    "p75": "temperature_p75",
    "p90": "temperature_p90",
    "count": "temperature_valid_pixel_count"
}

SELECTORS = (
    ID_FIELDS
    + ["year", "month", "ym", "date"]
    + list(STAT_FIELDS.values())
    + [
        "temperature_iqr",
        "temperature_valid_area_m2",
        "temperature_valid_area_share",
        "grid_area_m2",
        "district_area_m2",
        "product",
        "source_band",
        "source_units",
        "output_units",
        "source_frequency",
        "monthly_method",
        "temperature_definition",
        "conversion",
        "scale_m",
        "boundary_asset"
    ]
)

parser = argparse.ArgumentParser()
parser.add_argument(
    "--mode",
    choices=["pilot", "production"],
    default="pilot"
)
parser.add_argument("--start-year", type=int, default=1950)
parser.add_argument("--end-year", type=int, default=2026)
parser.add_argument("--submit", action="store_true")
args = parser.parse_args()

ee.Initialize(project=PROJECT)

# 1. Boundary validation

districts = ee.FeatureCollection(ASSET)

n = districts.size().getInfo()
unique = districts.aggregate_count_distinct("districtID").getInfo()

print("Districts:", n)
print("Unique IDs:", unique)

if n != 514 or unique != 514:
    raise RuntimeError("Boundary validation failed.")

districts = districts.map(
    lambda f: f.set(
        "district_area_m2",
        f.geometry().area(1)
    )
)

# 2. ERA5-Land collection

era5 = ee.ImageCollection(PRODUCT).select(BAND)

timestamps = era5.aggregate_array(
    "system:time_start"
).getInfo()

available = sorted({
    (datetime(1970, 1, 1, tzinfo=timezone.utc) + timedelta(milliseconds=t)).strftime("%Y-%m")
    for t in timestamps
})

if not available:
    raise RuntimeError("ERA5-Land collection is empty.")

print("First available month:", available[0])
print("Last available month:", available[-1])

# Preserve the native ERA5-Land grid.

projection = ee.Image(era5.first()).projection().getInfo()

GRID = {
    "crs": projection["crs"],
    "crsTransform": projection["transform"],
    "tileScale": TILE_SCALE,
    "maxPixelsPerRegion": MAX_PIXELS
}

print("Native projection:", projection)

# 3. Combined spatial reducer

reducer = ee.Reducer.mean()

for additional in [
    ee.Reducer.median(),
    ee.Reducer.minMax(),
    ee.Reducer.stdDev(),
    ee.Reducer.percentile([10, 25, 75, 90]),
    ee.Reducer.count()
]:
    reducer = reducer.combine(
        reducer2=additional,
        sharedInputs=True
    )

# 4. Null-safe operations

def safe_difference(a, b):
    return ee.Algorithms.If(
        ee.Algorithms.IsEqual(a, None),
        None,
        ee.Algorithms.If(
            ee.Algorithms.IsEqual(b, None),
            None,
            ee.Number(a).subtract(ee.Number(b))
        )
    )

def safe_divide(a, b):
    return ee.Algorithms.If(
        ee.Algorithms.IsEqual(a, None),
        None,
        ee.Algorithms.If(
            ee.Algorithms.IsEqual(b, None),
            None,
            ee.Algorithms.If(
                ee.Number(b).gt(0),
                ee.Number(a).divide(ee.Number(b)),
                None
            )
        )
    )

# 5. Monthly statistics

def monthly_stats(year, month):

    start = ee.Date.fromYMD(year, month, 1)
    end = start.advance(1, "month")

    image = ee.Image(
        era5.filterDate(start, end).first()
    ).subtract(273.15).rename(
        "temperature"
    ).toFloat()

    # Temperature distribution.
    stats = image.reduceRegions(
        collection=districts,
        reducer=reducer,
        **GRID
    )

    # Compute valid and total area on the same grid.
    pixel_area = ee.Image.pixelArea()

    area_image = pixel_area.updateMask(
        image.mask()
    ).rename(
        "valid_area_m2"
    ).addBands(
        pixel_area.rename("grid_area_m2")
    )

    area_stats = area_image.reduceRegions(
        collection=districts,
        reducer=ee.Reducer.sum(),
        **GRID
    )

    joined = ee.Join.saveFirst(
        "area_feature"
    ).apply(
        primary=stats,
        secondary=area_stats,
        condition=ee.Filter.equals(
            leftField="districtID",
            rightField="districtID"
        )
    )

    def complete(feature):

        f = ee.Feature(feature)
        area = ee.Feature(f.get("area_feature"))

        valid_area = area.get("valid_area_m2")
        grid_area = area.get("grid_area_m2")

        props = {
            field: f.get(field)
            for field in ID_FIELDS
        }

        props.update({
            target: f.get(source)
            for source, target in STAT_FIELDS.items()
        })

        props.update({
            "year": year,
            "month": month,
            "ym": f"{year:04d}-{month:02d}",
            "date": f"{year:04d}-{month:02d}-01",

            "temperature_iqr": safe_difference(
                f.get("p75"), f.get("p25")
            ),

            "temperature_valid_area_m2": valid_area,

            "temperature_valid_area_share": safe_divide(
                valid_area, grid_area
            ),

            "grid_area_m2": grid_area,

            "district_area_m2": f.get(
                "district_area_m2"
            ),

            "product": PRODUCT,
            "source_band": BAND,
            "source_units": "kelvin",
            "output_units": "degrees_celsius",
            "source_frequency": "monthly",

            "monthly_method":
                "native_monthly_mean_of_hourly_temperature",

            "temperature_definition":
                "air_temperature_at_2_metres",

            "conversion": "temperature_2m - 273.15",
            "scale_m": SCALE,
            "boundary_asset": ASSET
        })

        return ee.Feature(None, props)

    return ee.FeatureCollection(joined).map(complete)

# 6. Select export periods

groups = defaultdict(list)

if args.mode == "pilot":

    pilot_month = "2017-08"

    if pilot_month not in available:
        raise RuntimeError("Pilot month unavailable.")

    groups[2017] = [8]

else:

    for ym in available:

        year, month = map(int, ym.split("-"))

        if args.start_year <= year <= args.end_year:
            groups[year].append(month)

if not groups:
    raise RuntimeError("No available months selected.")

# 7. Duplicate task protection

existing = ee.batch.Task.list()

protected = {
    task.config.get("description")
    for task in existing
    if task.config
    and task.state in [
        "READY",
        "RUNNING",
        "COMPLETED",
        "SUCCEEDED",
        "CANCEL_REQUESTED"
    ]
}

# 8. Export annual tables

manifest = Path("temperature_tasks.jsonl")

print("Mode:", args.mode)
print("Export groups:", len(groups))
print("Expected rows:", 514 * sum(map(len, groups.values())))

if not args.submit:
    print("DRY RUN: no tasks will be submitted.")

for year, months in sorted(groups.items()):

    suffix = (
        "PILOT_2017_08"
        if args.mode == "pilot"
        else str(year)
    )

    name = (
        "Indonesia514_ERA5Land_Temperature_Monthly_"
        + suffix
    )

    print(name, "Months:", months)

    if name in protected:
        print("SKIPPED: existing task.")
        continue

    if not args.submit:
        continue

    tables = [
        monthly_stats(year, month)
        for month in months
    ]

    annual = ee.FeatureCollection(tables).flatten()

    task = ee.batch.Export.table.toDrive(
        collection=annual,
        description=name,
        folder=DRIVE_FOLDER,
        fileNamePrefix=name,
        fileFormat="CSV",
        selectors=SELECTORS
    )

    task.start()

    record = {
        "task_id": task.id,
        "description": name,
        "year": year,
        "months": months,
        "expected_rows": 514 * len(months),
        "asset": ASSET,
        "product": PRODUCT,
        "submitted_at": datetime.now(
            timezone.utc
        ).isoformat()
    }

    with manifest.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")

    print("SUBMITTED:", task.id)

print("Finished.")

