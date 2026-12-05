# Maps / Peta

This folder contains the map files for the **514 districts (kabupaten/kota)** of Indonesia.

## District codes

All map files use the **current district codes (`districtID`)** from BPS (Statistics Indonesia), including the 2022 split of Papua into six provinces (38 provinces in total). The codes are the same as in `gdp/`, `gfcf/`, `gs/` and `mys/`, so every map joins to every dataset on `districtID`.

## Files

| File | Content | Use for |
| --- | --- | --- |
| `mapIndonesia514.geojson` | District boundaries (514 multipolygons) | Choropleth maps, spatial joins |
| `mapIndonesia514.gpkg` | Same boundaries at full resolution (about 3x more vertices than the GeoJSON) | Detailed maps, GIS software |
| `mapIndonesia514_shp.zip` | Same boundaries as a Shapefile (same geometry as the GeoJSON) | GIS software that needs Shapefiles |
| `mapIndonesia514_thiessen.geojson` / `.gpkg` / `_shp.zip` | Thiessen (Voronoi) polygons: one convex cell per district, covering land and sea | **Spatial weights only** (e.g. Queen contiguity). Not for mapping |
| `mapIndonesia514_points.geojson` / `.gpkg` | One point per district | Labels, distance-based weights |

All files use WGS84 (EPSG:4326) and contain only valid geometries.

### Why Thiessen polygons?

Indonesia is an archipelago. With the real boundaries, many island districts touch no other district and get no neighbours in a contiguity matrix. The Thiessen polygons fill the sea, so every district gets neighbours. Build the weights from the Thiessen file and draw the results on `mapIndonesia514.geojson`.

## Columns

Every map file has the same columns, in English:

| Column | Type | Description | Keterangan |
| --- | --- | --- | --- |
| `districtID` | integer | District code (BPS, current codes). Primary join key | Kode kabupaten/kota (BPS, kode terbaru). Kunci gabung utama |
| `district` | text | District name in English | Nama kabupaten/kota dalam bahasa Inggris |
| `provinceID` | integer | Province code (BPS). First two digits of `districtID` | Kode provinsi (BPS). Dua digit pertama `districtID` |
| `province` | text | Province name in English | Nama provinsi dalam bahasa Inggris |
| `islandID` | integer | Island group code: 1 Sumatera, 3 Java, 5 Bali-Nusa Tenggara, 6 Kalimantan, 7 Sulawesi, 8 Maluku, 9 Papua | Kode kelompok pulau: 1 Sumatera, 3 Jawa, 5 Bali-Nusa Tenggara, 6 Kalimantan, 7 Sulawesi, 8 Maluku, 9 Papua |
| `island` | text | Island group name in English | Nama kelompok pulau dalam bahasa Inggris |
| `longitude`, `latitude` | number | Coordinates of the district point (points and Thiessen files only) | Koordinat titik kabupaten/kota (hanya file titik dan Thiessen) |

The names are the same English names as in the `district`, `province` and `island` columns of the CSV files. The official names in Bahasa Indonesia are in the CSV files (`district_bahasa`, `province_bahasa`, `island_bahasa`).

## Example

```python
import geopandas as gpd
import pandas as pd

REPO_URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/main"
gdf_map = gpd.read_file(f"{REPO_URL}/maps/mapIndonesia514.geojson")
df = pd.read_csv(f"{REPO_URL}/gdp/gdp.csv")

# Keep only the key and geometry from the map to avoid duplicate columns
gdf = gdf_map[["districtID", "geometry"]].merge(df, on="districtID", how="inner")
print(len(gdf))  # 514
```

## Older files

Map files that used pre-2022 Papua codes, and the earlier `_new` / `_tp` file names, were removed. The pre-2022 files remain available at the [`legacy-maps-2026`](https://github.com/quarcs-lab/indonesia514/tree/legacy-maps-2026/maps) tag.
