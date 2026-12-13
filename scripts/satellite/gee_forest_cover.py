"""Forest and tree cover by district (Goal 15) with Google Earth Engine.

Starts 14 Earth Engine export tasks, two per island (islandID 1, 3, 5, 6, 7, 8, 9),
that write CSV files to a Google Drive folder:

  hansen_forest_kabkota_island<ID>.csv
    districtID, total_km2 (all pixels in the district), land_km2 (Hansen land mask,
    datamask = 1), forest2000_km2 (land with tree canopy >= 30% in 2000) and
    loss_2001 ... loss_2025 (that tree cover lost in each year, Hansen lossyear).
  primary_palm_kabkota_island<ID>.csv
    districtID, primary2001_km2 (primary humid tropical forest in 2001, on land),
    ploss_2002 ... ploss_2025 (primary forest lost in each year), palm2019_km2 (oil palm
    in 2019, industrial and smallholder) and treepalm2019_km2 (2019 tree cover that is
    oil palm). The two oil palm columns were used to check whether oil palm explains the
    gap between tree cover and the KLHK forest share (it does not); they are not published.

scripts/sdgs/build_sdgs.py (forest_cover) turns these areas into the percents of
sdgs/goal15_life_on_land/. The areas are sums of the true pixel area
(ee.Image.pixelArea) over the native Hansen grid (0.00025 degree, about 30 m), split
by island so that no task runs out of memory.

Sources (Google Earth Engine catalog):
  UMD/hansen/global_forest_change_2025_v1_13   Hansen et al. (2013), v1.13; CC BY 4.0
  UMD/GLAD/PRIMARY_HUMID_TROPICAL_FORESTS/v1   Turubanova et al. (2018); free use, attribution requested
  BIOPAMA/GlobalOilPalm/v1                     Descals et al. (2021); CC BY 4.0 (check only; the version
                                               used in December 2026, since superseded by v1_2)

Before running, upload maps/mapIndonesia514_shp.zip (unzipped: .shp, .shx, .dbf, .prj,
.cpg) as a table asset in the Earth Engine Code Editor. Then, after `earthengine
authenticate`:

    pip install earthengine-api
    python scripts/satellite/gee_forest_cover.py --project YOUR_CLOUD_PROJECT \
        --districts projects/YOUR_CLOUD_PROJECT/assets/mapIndonesia514 --folder "08_LAND COVER"

The Drive folder is given by name only (Earth Engine does not take a path). The tasks
take from a few minutes to about half an hour each.
"""

import argparse

import ee

GFC_ID = "UMD/hansen/global_forest_change_2025_v1_13"
PRIMARY_ID = "UMD/GLAD/PRIMARY_HUMID_TROPICAL_FORESTS/v1"
PALM_ID = "BIOPAMA/GlobalOilPalm/v1"
LAST_YEAR = 2025      # last loss year in GFC_ID
CANOPY = 30           # tree canopy (%) counted as tree cover
ISLANDS = [1, 3, 5, 6, 7, 8, 9]
N_DISTRICTS = 514


def images():
    """The two multi-band images whose band sums per district are exported."""
    gfc = ee.Image(GFC_ID)
    area = ee.Image.pixelArea().divide(1e6)                       # km2 per pixel
    land = gfc.select("datamask").eq(1)
    lossyear = gfc.select("lossyear")                             # 1 = 2001, ...
    tree2000 = gfc.select("treecover2000").gte(CANOPY).And(land)

    bands = [area.rename("total_km2"), area.multiply(land).rename("land_km2"),
             area.multiply(tree2000).rename("forest2000_km2")]
    for y in range(2001, LAST_YEAR + 1):
        bands.append(area.multiply(tree2000.And(lossyear.eq(y - 2000))).rename(f"loss_{y}"))
    tree = ee.Image.cat(bands)

    primary = ee.ImageCollection(PRIMARY_ID).mosaic().select("Primary_HT_forests").eq(1).unmask(0).And(land)
    palm = ee.ImageCollection(PALM_ID).mosaic().select("classification").lte(2).unmask(0).And(land)
    tree2019 = tree2000.And(lossyear.eq(0).Or(lossyear.gt(19)))
    bands = [area.multiply(primary).rename("primary2001_km2")]
    for y in range(2002, LAST_YEAR + 1):
        bands.append(area.multiply(primary.And(lossyear.eq(y - 2000))).rename(f"ploss_{y}"))
    bands += [area.multiply(palm).rename("palm2019_km2"),
              area.multiply(tree2019.And(palm)).rename("treepalm2019_km2")]
    return {"hansen_forest": tree, "primary_palm": ee.Image.cat(bands)}, gfc


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--project", required=True, help="Google Cloud project registered for Earth Engine")
    parser.add_argument("--districts", required=True, help="table asset with the 514 district boundaries")
    parser.add_argument("--folder", required=True, help="Google Drive folder name for the CSV files")
    args = parser.parse_args()

    ee.Initialize(project=args.project)
    districts = ee.FeatureCollection(args.districts)
    if districts.size().getInfo() != N_DISTRICTS:
        raise SystemExit(f"{args.districts}: expected {N_DISTRICTS} districts")
    stacks, gfc = images()
    proj = gfc.select("treecover2000").projection().getInfo()
    for prefix, stack in stacks.items():
        names = stack.bandNames().getInfo()
        for i in ISLANDS:
            sums = stack.reduceRegions(collection=districts.filter(ee.Filter.eq("islandID", i)),
                                       reducer=ee.Reducer.sum(), crs=proj["crs"],
                                       crsTransform=proj["transform"], tileScale=16)
            task = ee.batch.Export.table.toDrive(collection=sums, description=f"{prefix}_kabkota_island{i}",
                                                 folder=args.folder, fileFormat="CSV",
                                                 selectors=["districtID"] + names)
            task.start()
            print(f"{prefix}_kabkota_island{i}: task {task.id} started")


if __name__ == "__main__":
    main()
