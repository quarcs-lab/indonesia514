"""Validate the Indonesia514 data, maps and website.

Run from the repository root:

    python scripts/validate_repo.py

Checks:
  1. Data CSVs (.csv or .csv.gz): the standard identifier columns first,
     integer IDs, the same 514 districtIDs and names in every file, provinceID
     consistent with districtID, one name per district, province and island
     code and no name shared by two districts, no
     numbers stored as text, no stray spaces. Wide files have one row per
     district and numeric indicator columns; panel files (with a year or
     month_year column) have one row per district and period. Each file is
     at most 25 MB (DATA_POLICY.md); larger files belong on Zenodo.
     Long files (with an `indicator` column, e.g. sdgs/sdgs.csv.gz) have one row
     per district, period and indicator.
  1b. SDGs: every indicator in sdgs/sdgs.csv.gz is listed once in
     sdgs/indicators.csv, values are numbers, and a missing value carries a flag.
     Wide copies (sdgs/<goal folder>/<indicator>.csv) hold exactly the values
     of the long file, and every wide SDGs file belongs to a listed indicator.
  2. Map files: the expected files exist, every file has the standard English
     schema, integer IDs, names that match the CSVs, valid 2D geometries in
     EPSG:4326, and clean Shapefile zips.
  3. Website (index.html): every repository link and REPO_URL path points to
     an existing file, every translation key exists in English and Indonesian,
     and every Python code example runs against the local files.
  4. Notebooks: every REPO_URL path points to an existing file.

Exits with status 1 if any check fails.
"""

import glob
import json
import os
import re
import sys
import traceback
import warnings
import zipfile

import geopandas as gpd
import pandas as pd
import pyogrio
import shapely

warnings.filterwarnings("ignore")

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
REPO_URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/main"
N_DISTRICTS = 514
MAX_DATA_FILE_MB = 25          # DATA_POLICY.md: data files on GitHub are at most 25 MB

MAP_SCHEMA = ["districtID", "district", "provinceID", "province", "islandID", "island"]
POINT_SCHEMA = MAP_SCHEMA + ["longitude", "latitude"]
MAP_FILES = {
    # file (or zip/member) -> (columns, allowed geometry types)
    "mapIndonesia514.geojson": (MAP_SCHEMA, {"MultiPolygon"}),
    "mapIndonesia514.gpkg": (MAP_SCHEMA, {"MultiPolygon"}),
    "mapIndonesia514_shp.zip/mapIndonesia514_shp/mapIndonesia514.shp": (MAP_SCHEMA, {"Polygon", "MultiPolygon"}),
    "mapIndonesia514_thiessen.geojson": (POINT_SCHEMA, {"Polygon"}),
    "mapIndonesia514_thiessen.gpkg": (POINT_SCHEMA, {"Polygon"}),
    "mapIndonesia514_thiessen_shp.zip/mapIndonesia514_thiessen_shp/mapIndonesia514_thiessen.shp": (POINT_SCHEMA, {"Polygon"}),
    "mapIndonesia514_points.geojson": (POINT_SCHEMA, {"Point"}),
    "mapIndonesia514_points.gpkg": (POINT_SCHEMA, {"Point"}),
}
CSV_ID_COLUMNS = MAP_SCHEMA + ["district_bahasa", "province_bahasa", "island_bahasa", "districtID_old", "nameID"]
ID_COLUMNS = ["districtID", "provinceID", "islandID"]
PANEL_TIME_COLUMNS = ["year", "month_year"]   # a CSV with one of these is a panel (long) file
INDICATOR_COLUMN = "indicator"                  # a panel with this column holds several indicators (long format)
METADATA_CSVS = {os.path.join("sdgs", "indicators.csv")}   # metadata, not district data
SDGS_FLAGS = {"not_in_source", "implausible_removed", "not_applicable", "preliminary", "estimate"}
SDGS_EMPTY_FLAGS = {"not_in_source", "implausible_removed", "not_applicable"}   # flags of a missing value
NAME_COLUMNS = ["district", "province", "island"]

failures = []


def check(ok, message):
    """Record a failed check; return ok so callers can stop early."""
    if not ok:
        failures.append(message)
    return ok


# 1. Data CSVs -----------------------------------------------------------------

def data_csvs():
    skip = {"maps", "images", "notebooks", "scripts", ".github"}
    paths = glob.glob(os.path.join(ROOT, "*", "*.csv")) + glob.glob(os.path.join(ROOT, "*", "*.csv.gz"))
    paths += glob.glob(os.path.join(ROOT, "sdgs", "goal*", "*.csv"))     # SDGs: one folder per goal
    return sorted(p for p in paths if os.path.relpath(p, ROOT).split(os.sep)[0] not in skip
                  and os.path.relpath(p, ROOT) not in METADATA_CSVS)


def is_text(series):
    """True for text columns, whether pandas reads them as object or as the str dtype."""
    return series.dtype == object or pd.api.types.is_string_dtype(series)


def one_to_one(df, code, name):
    """Codes whose rows carry several names, and names that appear under several codes."""
    by_code = df.groupby(code)[name].nunique()
    by_name = df.groupby(name)[code].nunique()
    return by_code[by_code > 1].index.tolist() + by_name[by_name > 1].index.tolist()


def check_csvs():
    reference = pd.read_csv(os.path.join(ROOT, "gdp", "gdp.csv"))
    ref_ids = set(reference["districtID"])
    ref_idx = reference.set_index("districtID")
    for path in data_csvs():
        name = os.path.relpath(path, ROOT)
        size_mb = os.path.getsize(path) / 1024 ** 2
        check(size_mb <= MAX_DATA_FILE_MB,
              f"{name}: {size_mb:.1f} MB, above the {MAX_DATA_FILE_MB} MB limit (put the full file on Zenodo)")
        df = pd.read_csv(path, low_memory=False)
        head = list(df.columns[:len(CSV_ID_COLUMNS)])
        if not check(head == CSV_ID_COLUMNS, f"{name}: identifier columns {head}, expected {CSV_ID_COLUMNS}"):
            continue
        values = df.columns[len(CSV_ID_COLUMNS):]
        time = [c for c in PANEL_TIME_COLUMNS if c in values]
        if time:
            keys = ["districtID", time[0]] + ([INDICATOR_COLUMN] if INDICATOR_COLUMN in values else [])
            dup = df.duplicated(keys).sum()
            check(not dup, f"{name}: {dup} duplicate ({', '.join(keys)}) rows")
            text = [c for c in values if is_text(df[c]) and c != time[0]
                    and df[c].dropna().astype(str).str.fullmatch(r"-?[\d.,]+(?:[eE][-+]?\d+)?").all()]
            check(not text, f"{name}: numbers stored as text: {text[:5]}")
        else:
            check(len(df) == N_DISTRICTS, f"{name}: {len(df)} rows, expected {N_DISTRICTS}")
            check(df["districtID"].is_unique, f"{name}: duplicate districtID")
            text = [c for c in values if not pd.api.types.is_numeric_dtype(df[c])]
            check(not text, f"{name}: indicator columns stored as text (not numbers): {text[:5]}")
        for col in ID_COLUMNS:
            check(pd.api.types.is_integer_dtype(df[col]), f"{name}: {col} is not integer")
        if check(set(df["districtID"]) == ref_ids, f"{name}: districtIDs differ from gdp/gdp.csv"):
            same = ref_idx.loc[df["districtID"], CSV_ID_COLUMNS[1:]].reset_index(drop=True)
            differs = [c for c in CSV_ID_COLUMNS[1:] if not same[c].equals(df[c].reset_index(drop=True))]
            check(not differs, f"{name}: identifier columns differ from gdp/gdp.csv: {differs}")
        bad = df.loc[df["provinceID"] != df["districtID"] // 100, "districtID"].tolist()
        check(not bad, f"{name}: provinceID does not match districtID prefix for {bad}")
        for code, label in (("districtID", "district"), ("districtID", "district_bahasa"),
                            ("provinceID", "province"), ("islandID", "island")):
            bad = one_to_one(df, code, label)
            check(not bad, f"{name}: {code} and {label} are not one-to-one: {bad}")
        for col in [c for c in df.columns if is_text(df[c])]:
            vals = df[col].dropna().astype(str)
            stray = vals[vals != vals.str.strip()].unique().tolist()
            check(not stray, f"{name}: stray spaces in {col}: {stray[:3]}")


def check_sdgs():
    meta_path = os.path.join(ROOT, "sdgs", "indicators.csv")
    data_path = os.path.join(ROOT, "sdgs", "sdgs.csv.gz")
    if not os.path.exists(data_path):
        return
    if not check(os.path.exists(meta_path), "sdgs/indicators.csv is missing"):
        return
    meta = pd.read_csv(meta_path)
    needed = ["indicator", "goal", "target", "sdg_indicator", "name_en", "name_id", "unit", "direction", "source"]
    missing = [c for c in needed if c not in meta.columns]
    if not check(not missing, f"sdgs/indicators.csv: missing columns {missing}"):
        return
    check(meta["indicator"].is_unique, "sdgs/indicators.csv: duplicate indicator codes")
    check(meta["goal"].between(1, 17).all(), "sdgs/indicators.csv: goal outside 1-17")
    bad = sorted(set(meta["direction"]) - {"higher_better", "lower_better", "neutral"})
    check(not bad, f"sdgs/indicators.csv: unknown direction values {bad}")

    data = pd.read_csv(data_path, keep_default_na=False, na_values=[""])
    unlisted = sorted(set(data["indicator"]) - set(meta["indicator"]))
    check(not unlisted, f"sdgs/sdgs.csv.gz: indicators not in sdgs/indicators.csv: {unlisted}")
    check(pd.api.types.is_numeric_dtype(data["value"]), "sdgs/sdgs.csv.gz: value column is not numeric")
    flags = set(data["flag"].dropna())
    check(flags <= SDGS_FLAGS, f"sdgs/sdgs.csv.gz: unknown flags {sorted(flags - SDGS_FLAGS)}")
    unflagged = (data["value"].isna() & data["flag"].isna()).sum()
    check(not unflagged, f"sdgs/sdgs.csv.gz: {unflagged} missing values without a flag")
    filled = (data["value"].notna() & data["flag"].isin(SDGS_EMPTY_FLAGS)).sum()
    check(not filled, f"sdgs/sdgs.csv.gz: {filled} values with a flag for missing values")

    if "short_code" in meta.columns:
        check(meta["short_code"].is_unique, "sdgs/indicators.csv: duplicate short_code")
        short = dict(zip(meta["indicator"], meta["short_code"]))
        wide_files = {os.path.basename(p)[:-4]: p for p in glob.glob(os.path.join(ROOT, "sdgs", "goal*", "*.csv"))}
        stray = sorted(set(wide_files) - set(meta["indicator"]))
        check(not stray, f"sdgs/: wide files without an indicator in sdgs/indicators.csv: {stray}")
        for indicator, part in data.groupby("indicator"):
            path = wide_files.get(indicator)
            if indicator not in short or path is None:
                continue
            goal = int(meta.loc[meta["indicator"] == indicator, "goal"].iloc[0])
            check(os.path.basename(os.path.dirname(path)).startswith(f"goal{goal:02d}_"),
                  f"{os.path.relpath(path, ROOT)}: indicator of goal {goal} is in the wrong goal folder")
            expected = part.pivot(index="districtID", columns="year", values="value")
            expected.columns = [f"{short[indicator]}_{year}" for year in expected.columns]
            wide = pd.read_csv(path).set_index("districtID")
            same = (list(wide.columns[len(CSV_ID_COLUMNS) - 1:]) == list(expected.columns)
                    and wide[expected.columns].reindex(expected.index).equals(expected))
            check(same, f"{os.path.relpath(path, ROOT)}: values differ from sdgs/sdgs.csv.gz (rebuild with scripts/sdgs/build_sdgs.py)")


# 2. Map files -----------------------------------------------------------------

def check_maps():
    maps_dir = os.path.join(ROOT, "maps")
    names = pd.read_csv(os.path.join(ROOT, "gdp", "gdp.csv")).set_index("districtID")
    expected = {f.split("/")[0] for f in MAP_FILES}
    present = {f for f in os.listdir(maps_dir) if not f.startswith(".") and f != "README.md"}
    check(not expected - present, f"maps/: missing files {sorted(expected - present)}")
    check(not present - expected, f"maps/: unexpected files {sorted(present - expected)} (add them to MAP_FILES)")

    for member, (columns, geom_types) in MAP_FILES.items():
        top = member.split("/")[0]
        if top not in present:
            continue
        path = os.path.join(maps_dir, top)
        if top.endswith(".zip"):
            with zipfile.ZipFile(path) as z:
                entries = z.namelist()
            inner = member.split("/", 1)[1]          # path of the .shp inside the zip
            stem = inner[:-len(".shp")]
            for ext in (".shp", ".shx", ".dbf", ".prj", ".cpg"):
                check(stem + ext in entries, f"maps/{top}: missing {stem + ext}")
            check(not any("__MACOSX" in e for e in entries), f"maps/{top}: contains __MACOSX entries")
            path = f"/vsizip/{path}/{inner}"
        label = f"maps/{member}"
        gdf = gpd.read_file(path)
        if not check(list(gdf.columns) == columns + ["geometry"],
                     f"{label}: columns {list(gdf.columns)}, expected {columns + ['geometry']}"):
            continue
        for col in ID_COLUMNS:
            check(pd.api.types.is_integer_dtype(gdf[col]), f"{label}: {col} is not integer")
        check(len(gdf) == N_DISTRICTS and gdf["districtID"].is_unique, f"{label}: expected {N_DISTRICTS} unique districtIDs")
        if not check(set(gdf["districtID"]) == set(names.index), f"{label}: districtIDs differ from gdp/gdp.csv"):
            continue
        ref = names.loc[gdf["districtID"]]
        for col in ("provinceID", "islandID"):
            check((gdf[col].values == ref[col].values).all(), f"{label}: {col} differs from gdp/gdp.csv")
        for col in NAME_COLUMNS:
            check((gdf[col].values == ref[col].values).all(), f"{label}: {col} differs from gdp/gdp.csv")
        check(gdf.crs is not None and gdf.crs.to_epsg() == 4326, f"{label}: CRS is not EPSG:4326")
        geoms = gdf.geometry.values
        check(not (gdf.geometry.isna() | gdf.is_empty).any(), f"{label}: null or empty geometries")
        invalid = gdf.loc[~gdf.is_valid, "districtID"].tolist()
        check(not invalid, f"{label}: invalid geometries for {invalid[:10]}")
        check(not shapely.has_z(geoms).any(), f"{label}: geometries have Z coordinates")
        types = set(gdf.geom_type)
        check(types <= geom_types, f"{label}: geometry types {types}, expected {geom_types}")


# 3. Website -------------------------------------------------------------------

def check_website():
    html = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()

    links = re.findall(r"github\.com/quarcs-lab/indonesia514/(?:blob|tree)/main/([^\"'`)\s]+)", html)
    raw = re.findall(r'REPO_URL \+ "/?([^"]+)"', html) + re.findall(r'\{REPO_URL\}/([^"\']+)', html)
    for rel in sorted(set(links + raw)):
        check(os.path.exists(os.path.join(ROOT, rel)), f"index.html: link to missing file {rel}")

    def keys(block):
        return set(re.findall(r'^\s*"([\w.]+)":', block, re.M))
    en_block = html[html.index("en: {"):html.index("id: {")]
    id_block = html[html.index("id: {"):]
    id_block = id_block[:id_block.index("\n          },")]
    en_keys, id_keys = keys(en_block), keys(id_block)
    used = set(re.findall(r"t\(lang, '([\w.]+)'\)", html))
    used |= set(re.findall(r'(?:label_key|desc): "([\w.]+)"', html))
    for key in sorted(used):
        check(key in en_keys, f"index.html: translation key '{key}' missing in English")
        check(key in id_keys, f"index.html: translation key '{key}' missing in Indonesian")

    examples = re.findall(r'title="([^"]+\.py)"\s*code=\{`([\s\S]*?)`\}', html)
    check(examples, "index.html: no Python code examples found")
    import matplotlib
    matplotlib.use("Agg")
    import plotly.io as pio
    pio.renderers.default = "json"
    for title, code in examples:
        code = code.replace(f'"{REPO_URL}"', repr(ROOT))
        code = code.replace("fig.show()", "pass").replace("plt.show()", "pass")
        namespace = {"display": lambda *args, **kwargs: None}
        try:
            exec(compile(code, title, "exec"), namespace)
        except Exception:
            failures.append(f"index.html: example {title} failed:\n{traceback.format_exc(limit=2)}")


# 4. Notebooks -----------------------------------------------------------------

def check_notebooks():
    for path in sorted(glob.glob(os.path.join(ROOT, "notebooks", "*.ipynb"))):
        nb = json.load(open(path, encoding="utf-8"))
        source = "\n".join("".join(c["source"]) for c in nb["cells"])
        for rel in sorted(set(re.findall(r"\{REPO_URL\}/([^\"'\s]+)", source))):
            check(os.path.exists(os.path.join(ROOT, rel)),
                  f"{os.path.relpath(path, ROOT)}: reference to missing file {rel}")


def main():
    for name, fn in [("data CSVs", check_csvs), ("SDGs", check_sdgs), ("map files", check_maps),
                     ("website", check_website), ("notebooks", check_notebooks)]:
        before = len(failures)
        fn()
        status = "OK" if len(failures) == before else f"{len(failures) - before} problem(s)"
        print(f"[{status}] {name}")
    if failures:
        print("\nProblems found:")
        for f in failures:
            print(f"- {f}")
        sys.exit(1)
    print("\nAll checks passed.")


if __name__ == "__main__":
    os.chdir(ROOT)
    main()
