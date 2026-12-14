"""Mangrove area by district (Goal 14) from Global Mangrove Watch v4.1 GeoTIFF tiles.

Writes one CSV row per district and part, with the km2 of mangrove in each year 1985-2025:

  districtID, part, 1985, 1986, ..., 2025
    part "inside":  mangrove inside the district boundary (maps/mapIndonesia514.geojson);
    part "outside": mangrove outside every district boundary (small islands, tidal flats and
                    coasts that the boundary file leaves out) but inside Indonesia, given to
                    the district whose Thiessen cell (maps/mapIndonesia514_thiessen.geojson)
                    contains it.

scripts/sdgs/build_sdgs.py (mangrove_extent) adds the two parts of each district. Each
mangrove pixel counts with its true area on the WGS84 ellipsoid and belongs to the polygon
that contains its centre. "Inside Indonesia" is the Indonesia polygon that GMW uses for its
country statistics: the Thiessen cells also cover parts of Malaysia, the Philippines,
Timor-Leste, Papua New Guinea and Australia near the border, and without this mask about
6,700 km2 of their mangrove would be counted.

Sources (both CC BY 4.0):
  Global Mangrove Watch v4.1.12 (July 2026), timeseries of mangrove extent, raster stack
    gmw_mng_ext_v4112_stack.tar.gz: 1-degree tiles, 41 bands (1985-2025), value 1 = mangrove.
    Bunting, P., Hilarides, L., Rosenqvist, A. et al., Zenodo, https://doi.org/10.5281/zenodo.21346457
  Global Mangrove Watch country boundaries, version 20260728,
    gmw_openstreetmap_country_boundaries_20260728.gpkg.gz (row gmw_allocation = IDN).
    Zenodo, https://doi.org/10.5281/zenodo.21669655

Usage: download the two files above, extract the tiles that cover Indonesia (the tile names
are in gmw_v4112_tiles.geojson of the same record; the 333 tiles that intersect Indonesia),
gunzip the country file, then:

    pip install geopandas rasterio pandas
    python scripts/satellite/gmw_mangrove.py "TILE_DIR/*.tif" maps/mapIndonesia514.geojson \
        maps/mapIndonesia514_thiessen.geojson COUNTRY.gpkg 1985-2025 mangrove_kabkota.csv

BAND_NAMES is a comma-separated list of the band names or a range of years such as 1985-2025.

It takes about 7 minutes for the 333 tiles on a laptop.

The same method was checked with GMW v3.0 (2020): the inside areas match the Google Earth
Engine reduceRegions sums over the same grid within 0.4% (median district) and the outside
areas within 0.01%; the national total (29,014 km2) is 1.8% below the GMW v3 country
statistic for Indonesia. With v4.1.12 the national totals, multiplied by the accuracy correction
of 0.9775 that GMW applies, equal the GMW country statistic for Indonesia within 0.01% in every
year 1985-2025.
"""
import glob
import math
import sys

import geopandas as gpd
import numpy as np
import pandas as pd
import rasterio
from rasterio.features import rasterize
from shapely.geometry import box

tile_glob, districts_path, thiessen_path, country_path, band_names, out = sys.argv[1:7]
if "-" in band_names:
    first, last = (int(y) for y in band_names.split("-"))
    bands = [str(y) for y in range(first, last + 1)]
else:
    bands = band_names.split(",")
A, F = 6378137.0, 1 / 298.257223563
E2 = F * (2 - F)
E = math.sqrt(E2)


def q(phi):
    s = np.sin(phi)
    return (1 - E2) * (s / (1 - E2 * s * s) - (1 / (2 * E)) * np.log((1 - E * s) / (1 + E * s)))


def row_area_km2(top, res_y, res_x, nrows):
    """Ellipsoidal area of one pixel in each row (km2)."""
    lat_top = np.radians(top - res_y * np.arange(nrows))
    lat_bot = np.radians(top - res_y * (np.arange(nrows) + 1))
    return (A * A / 2) * np.radians(res_x) * np.abs(q(lat_top) - q(lat_bot)) / 1e6


dist = gpd.read_file(districts_path)[["districtID", "geometry"]]
thie = gpd.read_file(thiessen_path)[["districtID", "geometry"]]
dist["districtID"] = dist["districtID"].astype(int)
thie["districtID"] = thie["districtID"].astype(int)
country = gpd.read_file(country_path)
country = country[country["gmw_allocation"] == "IDN"].geometry
if len(country) != 1:
    sys.exit("no single IDN polygon in the country file")
idn = country.iloc[0]
ids = sorted(dist["districtID"])
index = {d: i + 1 for i, d in enumerate(ids)}
nid = len(ids) + 1
tot = {p: np.zeros((len(bands), nid)) for p in ["inside", "outside", "foreign"]}
tiles = sorted(glob.glob(tile_glob))
for k, path in enumerate(tiles):
    with rasterio.open(path) as r:
        if r.count != len(bands):
            sys.exit(f"{path}: {r.count} bands, expected {len(bands)}")
        tb = box(*r.bounds)
        shape, tr = (r.height, r.width), r.transform
        d_in = dist[dist.intersects(tb)]
        t_in = thie[thie.intersects(tb)]
        zin = rasterize(((g, index[i]) for g, i in zip(d_in.geometry, d_in.districtID)), out_shape=shape,
                        transform=tr, fill=0, dtype="int32") if len(d_in) else np.zeros(shape, "int32")
        zth = rasterize(((g, index[i]) for g, i in zip(t_in.geometry, t_in.districtID)), out_shape=shape,
                        transform=tr, fill=0, dtype="int32") if len(t_in) else np.zeros(shape, "int32")
        zc = rasterize([(idn, 1)], out_shape=shape, transform=tr, fill=0, dtype="uint8") \
            if idn.intersects(tb) else np.zeros(shape, "uint8")
        area = row_area_km2(tr.f, -tr.e, tr.a, r.height)
        for b in range(len(bands)):
            a = r.read(b + 1)
            rr, cc = np.nonzero(a > 0)
            if not len(rr):
                continue
            w = area[rr]
            zi = zin[rr, cc]
            ins = zi > 0
            tot["inside"][b] += np.bincount(zi[ins], weights=w[ins], minlength=nid)
            out_r, out_c, out_w = rr[~ins], cc[~ins], w[~ins]
            zt = zth[out_r, out_c]
            idn_px = zc[out_r, out_c] == 1
            tot["outside"][b] += np.bincount(np.where(idn_px, zt, 0), weights=out_w, minlength=nid)
            tot["foreign"][b] += np.bincount(np.where(idn_px, 0, zt), weights=out_w, minlength=nid)
    if (k + 1) % 25 == 0:
        print(f"{k + 1}/{len(tiles)} tiles", file=sys.stderr, flush=True)
rows = []
for part, m in tot.items():
    if part == "foreign":
        continue
    df = pd.DataFrame(m[:, 1:].T, columns=bands)
    df.insert(0, "part", part)
    df.insert(0, "districtID", ids)
    rows.append(df)
pd.concat(rows).to_csv(out, index=False)
print(f"km2 in {bands[0]}: inside {tot['inside'][0, 1:].sum():.1f}, outside {tot['outside'][0, 1:].sum():.1f}; "
      f"left out: outside Indonesia but in a Thiessen cell {tot['foreign'][0, 1:].sum():.1f}, "
      f"in no Thiessen cell {tot['foreign'][0, 0]:.1f}", file=sys.stderr)
