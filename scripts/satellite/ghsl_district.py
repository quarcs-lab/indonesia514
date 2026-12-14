"""Population, built-up surface and population-weighted PM2.5 by district from GHSL R2023A.

Writes two CSV files:

  OUT_PREFIX_pop_built.csv  districtID, part, epoch, pop, built_km2
      Residential population (GHS-POP) and built-up surface (GHS-BUILT-S, km2) in each GHSL
      epoch. part "inside": pixels whose centre is inside the district boundary
      (maps/mapIndonesia514.geojson); part "outside": pixels outside every district boundary
      (small islands, coasts the boundary file leaves out) but inside Indonesia, given to the
      district whose Thiessen cell (maps/mapIndonesia514_thiessen.geojson) contains them.
      "Inside Indonesia" is the Indonesia polygon of the Global Mangrove Watch country
      boundaries, as in scripts/satellite/gmw_mangrove.py.
  OUT_PREFIX_pm25_popw.csv  districtID, year, pm25_popw, pop_share_with_pm
      Annual mean PM2.5 weighted by population: the PM2.5 of each 0.01-degree cell
      (ACAG SatPM V6.GL.03, global annual files) weighted by the GHS-POP population of the
      3-arc-second pixels in it, inside and outside parts together. The population of a year
      between two epochs is interpolated linearly, pixel by pixel; years after the last epoch
      in POP_EPOCHS use that epoch. pop_share_with_pm is the share of the population that
      lies in a cell with a PM2.5 value (cells over the sea have none).

The 3-arc-second GHSL grid has its pixel centres on multiples of 1/1200 degree and the
PM2.5 grid has its cell edges on multiples of 0.01 degree, so each GHSL pixel lies in exactly
one PM2.5 cell (12 x 12 pixels per cell). GHS-POP counts people and GHS-BUILT-S gives m2 of
built-up surface per pixel, so both are summed without an area weight.

Sources (all CC BY 4.0):
  GHS-POP R2023A, 4326_3ss tiles: Schiavina, M., Freire, S., Carioli, A., MacManus, K. (2023).
    GHS-POP R2023A - GHS population grid multitemporal (1975-2030). European Commission,
    Joint Research Centre. https://doi.org/10.2905/2FF68A52-5B5B-4A22-8F40-C41DA8332CFE
  GHS-BUILT-S R2023A, 4326_3ss tiles: Pesaresi, M., Politis, P. (2023). GHS-BUILT-S R2023A -
    GHS built-up surface grid, derived from Sentinel2 composite and Landsat, multitemporal
    (1975-2030). European Commission, Joint Research Centre.
    https://doi.org/10.2905/9F06F36F-4B11-47EC-ABB0-4F8B7B1D72EA
  Tiles from https://jeodpp.jrc.ec.europa.eu/ftp/jrc-opendata/GHSL/ (rows R9-R11, columns
    C28-C33 cover Indonesia).
  SatPM V6.GL.03 annual PM2.5, global 0.01-degree files V6GL03.CNNPM25.GL.<year>01-<year>12.nc:
    Shen, S. et al. (2024), ACS ES&T Air 1(5): 332-345. Atmospheric Composition Analysis Group,
    Washington University in St. Louis, https://satpmdata.s3.amazonaws.com/V6GL03/CNNPM25/Annual/GL/
  Global Mangrove Watch country boundaries 20260728 (Zenodo, https://doi.org/10.5281/zenodo.21669655).

Usage:

    pip install geopandas rasterio pandas h5py fsspec aiohttp requests
    python scripts/satellite/ghsl_district.py TILE_DIR maps/mapIndonesia514.geojson \\
        maps/mapIndonesia514_thiessen.geojson COUNTRY.gpkg PM_SOURCE OUT_PREFIX

TILE_DIR holds the downloaded tile zips (GHS_POP_E<epoch>_..._R<r>_C<c>.zip and
GHS_BUILT_S_E<epoch>_..._R<r>_C<c>.zip); they are read without unzipping. PM_SOURCE is a folder
with the global annual nc files or the URL above: the files are 420-450 MB each, and only the
window over Indonesia is read.
"""
import glob
import os
import re
import sys
import zipfile

import fsspec
import geopandas as gpd
import h5py
import numpy as np
import pandas as pd
import rasterio
from rasterio.features import rasterize
from rasterio.windows import Window
from shapely.geometry import box

POP_EPOCHS = [1995, 2000, 2005, 2010, 2015, 2020]
BUILT_EPOCHS = [2000, 2005, 2010, 2015, 2020]
PM_YEARS = list(range(1998, 2025))
WINDOW = (-11.6, 6.6, 94.4, 141.6)        # lat min, lat max, lon min, lon max read from the PM2.5 files
BLOCK = 2400                               # rows of a tile processed at once

tile_dir, districts_path, thiessen_path, country_path, pm_source, out_prefix = sys.argv[1:7]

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


def pm_path(year):
    name = f"V6GL03.CNNPM25.GL.{year}01-{year}12.nc"
    return pm_source.rstrip("/") + "/" + name


# PM2.5 grid of the window: cell edges on multiples of 0.01 degree.
with fsspec.open(pm_path(PM_YEARS[0]), block_size=2 ** 22).open() as f:
    h = h5py.File(f, "r")
    lat = h["lat"][:]
    lon = h["lon"][:]
I0, I1 = int(np.searchsorted(lat, WINDOW[0])), int(np.searchsorted(lat, WINDOW[1]))
J0, J1 = int(np.searchsorted(lon, WINDOW[2])), int(np.searchsorted(lon, WINDOW[3]))
LAT_EDGE = int(round((float(lat[I0]) - 0.005) * 100))   # southern edge of window row 0, in 0.01 degree
LON_EDGE = int(round((float(lon[J0]) - 0.005) * 100))   # western edge of window column 0
NROW, NCOL = I1 - I0, J1 - J0


def tif_in_zip(path):
    with zipfile.ZipFile(path) as z:
        names = [n for n in z.namelist() if n.endswith(".tif")]
    if len(names) != 1:
        sys.exit(f"{path}: expected one tif")
    return f"zip://{os.path.abspath(path)}!/{names[0]}"


tiles = {}
for path in glob.glob(os.path.join(tile_dir, "*.zip")):
    m = re.match(r"GHS_(POP|BUILT_S)_E(\d{4})_GLOBE_R2023A_4326_3ss_V1_0_(R\d+_C\d+)\.zip$", os.path.basename(path))
    if m:
        tiles.setdefault(m.group(3), {})[(m.group(1), int(m.group(2)))] = path
if not tiles:
    sys.exit(f"no GHSL tiles in {tile_dir}")

pop = {p: np.zeros((len(POP_EPOCHS), nid)) for p in ("inside", "outside")}
built = {p: np.zeros((len(BUILT_EPOCHS), nid)) for p in ("inside", "outside")}
pair_keys, pair_pops = [], []          # (district, PM cell) pairs and their population per epoch
left_out = 0.0
for k, (tile, files) in enumerate(sorted(tiles.items())):
    with rasterio.open(tif_in_zip(files[("POP", POP_EPOCHS[0])])) as r0:
        tr, height, width, bounds = r0.transform, r0.height, r0.width, r0.bounds
    m0 = int(round(tr.c * 1200 + 0.5))       # column 0 centre = m0 / 1200 degree east
    n0 = int(round(tr.f * 1200 - 0.5))       # row 0 centre = n0 / 1200 degree north
    tb = box(*bounds)
    d_in, t_in = dist[dist.intersects(tb)], thie[thie.intersects(tb)]
    if not len(t_in):
        continue
    readers = {}
    for key in [("POP", e) for e in POP_EPOCHS] + [("BUILT_S", e) for e in BUILT_EPOCHS]:
        if key not in files:
            sys.exit(f"tile {tile}: missing {key}")
        readers[key] = rasterio.open(tif_in_zip(files[key]))
        if not readers[key].transform.almost_equals(tr, precision=1e-7) or readers[key].shape != (height, width):
            sys.exit(f"tile {tile}: {key} is on a different grid")
    for top in range(0, height, BLOCK):
        nrows = min(BLOCK, height - top)
        win = Window(0, top, width, nrows)
        wtr = rasterio.windows.transform(win, tr)
        shape = (nrows, width)
        zin = rasterize(((g, index[i]) for g, i in zip(d_in.geometry, d_in.districtID)), out_shape=shape,
                        transform=wtr, fill=0, dtype="int32") if len(d_in) else np.zeros(shape, "int32")
        zth = rasterize(((g, index[i]) for g, i in zip(t_in.geometry, t_in.districtID)), out_shape=shape,
                        transform=wtr, fill=0, dtype="int32")
        zc = rasterize([(idn, 1)], out_shape=shape, transform=wtr, fill=0, dtype="uint8") \
            if idn.intersects(box(*rasterio.windows.bounds(win, tr))) else np.zeros(shape, "uint8")
        label = np.where(zin > 0, zin, np.where(zc == 1, zth, 0))
        part_in = zin > 0
        vals = {key: np.clip(rd.read(1, window=win).astype("float64"), 0, None) for key, rd in readers.items()}
        any_val = np.zeros(shape, bool)
        for v in vals.values():
            any_val |= v > 0
        rr, cc = np.nonzero(any_val & (label > 0))
        lab, ins = label[rr, cc], part_in[rr, cc]
        left_out += vals[("POP", 2020)][(label == 0) & (zth > 0)].sum()
        for i, e in enumerate(POP_EPOCHS):
            v = vals[("POP", e)][rr, cc]
            pop["inside"][i] += np.bincount(lab[ins], weights=v[ins], minlength=nid)
            pop["outside"][i] += np.bincount(lab[~ins], weights=v[~ins], minlength=nid)
        for i, e in enumerate(BUILT_EPOCHS):
            v = vals[("BUILT_S", e)][rr, cc] / 1e6
            built["inside"][i] += np.bincount(lab[ins], weights=v[ins], minlength=nid)
            built["outside"][i] += np.bincount(lab[~ins], weights=v[~ins], minlength=nid)
        # PM2.5 cell of each pixel centre (n / 1200 degree north, m / 1200 degree east)
        n = n0 - top - rr
        m = m0 + cc
        prow = np.floor_divide(n - 12 * LAT_EDGE, 12)
        pcol = np.floor_divide(m - 12 * LON_EDGE, 12)
        if (prow < 0).any() or (prow >= NROW).any() or (pcol < 0).any() or (pcol >= NCOL).any():
            sys.exit(f"tile {tile}: pixels outside the PM2.5 window {WINDOW}")
        key = (lab.astype("int64") * NROW + prow) * NCOL + pcol
        uk, inv = np.unique(key, return_inverse=True)
        pair_keys.append(uk)
        pair_pops.append(np.stack([np.bincount(inv, weights=vals[("POP", e)][rr, cc], minlength=len(uk))
                                   for e in POP_EPOCHS], axis=1))
    for rd in readers.values():
        rd.close()
    print(f"{k + 1}/{len(tiles)} tiles ({tile})", file=sys.stderr, flush=True)

rows = []
for part in ("inside", "outside"):
    for i, e in enumerate(POP_EPOCHS):
        b = built[part][BUILT_EPOCHS.index(e)] if e in BUILT_EPOCHS else np.full(nid, np.nan)
        rows.append(pd.DataFrame({"districtID": ids, "part": part, "epoch": e,
                                  "pop": pop[part][i][1:].round(1), "built_km2": b[1:].round(4)}))
pd.concat(rows).sort_values(["districtID", "part", "epoch"]).to_csv(f"{out_prefix}_pop_built.csv", index=False)
print(f"population {POP_EPOCHS[-1]}: inside {pop['inside'][-1].sum():,.0f}, outside {pop['outside'][-1].sum():,.0f}; "
      f"left out (outside Indonesia but in a Thiessen cell) {left_out:,.0f}", file=sys.stderr)

keys = np.concatenate(pair_keys)
pops = np.concatenate(pair_pops)
uk, inv = np.unique(keys, return_inverse=True)
pops = np.stack([np.bincount(inv, weights=pops[:, i], minlength=len(uk)) for i in range(pops.shape[1])], axis=1)
lab = uk // (NROW * NCOL)
cell = uk % (NROW * NCOL)
prow, pcol = cell // NCOL, cell % NCOL

out = []
for year in PM_YEARS:
    with fsspec.open(pm_path(year), block_size=2 ** 22).open() as f:
        h = h5py.File(f, "r")
        if not (np.array_equal(h["lat"][I0:I1], lat[I0:I1]) and np.array_equal(h["lon"][J0:J1], lon[J0:J1])):
            sys.exit(f"{year}: PM2.5 grid differs from {PM_YEARS[0]}")
        pm = h["PM25"][I0:I1, J0:J1].astype("float64")
    v = pm[prow, pcol]
    ok = np.isfinite(v) & (v >= 0)
    if year >= POP_EPOCHS[-1]:
        w = pops[:, -1]
    else:
        j = int(np.searchsorted(POP_EPOCHS, year, side="right"))
        e1, e2 = POP_EPOCHS[j - 1], POP_EPOCHS[j]
        t = (year - e1) / (e2 - e1)
        w = (1 - t) * pops[:, j - 1] + t * pops[:, j]
    num = np.bincount(lab[ok], weights=w[ok] * v[ok], minlength=nid)
    den = np.bincount(lab[ok], weights=w[ok], minlength=nid)
    tot = np.bincount(lab, weights=w, minlength=nid)
    with np.errstate(invalid="ignore", divide="ignore"):
        out.append(pd.DataFrame({"districtID": ids, "year": year, "pm25_popw": (num / den)[1:].round(3),
                                 "pop_share_with_pm": (den / tot)[1:].round(4)}))
    print(f"PM2.5 {year} done", file=sys.stderr, flush=True)
pd.concat(out).to_csv(f"{out_prefix}_pm25_popw.csv", index=False)
