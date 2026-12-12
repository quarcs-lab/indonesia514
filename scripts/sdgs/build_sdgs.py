"""Build sdgs/sdgs.csv (long format) from the raw source tables.

Run from the repository root:

    python scripts/sdgs/build_sdgs.py --poverty-dir RAW_POVERTY_DIR --pou-dir RAW_POU_DIR \
        --pdrb-sector-file RAW_PDRB_SECTOR_FILE

Both folders hold the BPS tables exactly as downloaded. RAW_POVERTY_DIR (Goal 1):

    0_Persentase Penduduk Miskin (P0) Menurut Kabupaten_Kota, 2004-2023.xlsx   (sheet 'raw'; P0 2004-2022)
    Persentase Penduduk Miskin (P0) Menurut Kabupaten_Kota, <year>.csv          (P0 2023 onwards)
    P1/Indeks Kedalaman Kemiskinan (P1) Menurut Kabupaten_Kota, <year>.csv      (P1 2004 onwards)
    P2/Indeks Keparahan Kemiskinan (P2) Menurut Kabupaten_Kota, <year>.csv      (P2 2004 onwards)

RAW_POU_DIR (Goal 2):

    Prevalensi Ketidakcukupan Konsumsi Pangan (Persen) Per Kabupaten_kota, <year>.csv   (PoU 2017 onwards)

RAW_PDRB_SECTOR_FILE (Goal 9): pdrb_kabkota_sektor_adhk.csv, BPS GRDP by district,
year and category A-U at constant 2010 prices, with the old BPS district code in
domain_id (matched through `districtID_old` in gdp/gdp.csv).

Goal 11 comes from a file already in this repository: pm25/pm25_annual.csv.gz (PM2.5).

The BPS tables of Goals 1 and 2 list districts by name only (no codes). Names are
matched to districtID through `district_bahasa` in gdp/gdp.csv; the few old names
are mapped in NAME_ALIASES. The script stops if a name does not match, if a
district-year appears twice, if a table does not have all 514 districts, if a
value breaks P2 <= P1 <= P0, or if a percent value is outside 0-100.

Output:
  sdgs/sdgs.csv            long: standard identifier columns, then year,
                           indicator, value, source, flag (the main file)
  sdgs/<goal folder>/<indicator>.csv
                           wide, one file per indicator in the folder of its
                           goal (GOAL_FOLDERS): identifier columns, then
                           <short_code>_<year> (e.g. p0_2004 ... p0_2026)
Every indicator must be listed in sdgs/indicators.csv.
"""

import argparse
import glob
import os
import re
import sys

import pandas as pd

ID_COLUMNS = ["districtID", "district", "provinceID", "province", "islandID", "island",
              "district_bahasa", "province_bahasa", "island_bahasa", "districtID_old", "nameID"]
OUT_COLUMNS = ID_COLUMNS + ["year", "indicator", "value", "source", "flag"]
N_DISTRICTS = 514

# Old names in the BPS tables -> current district_bahasa (both normalised by key()).
NAME_ALIASES = {"pontianak": "mempawah", "mahakamhulu": "mahakamulu"}

# Values in the source that cannot be right. They are set to missing with flag
# "implausible_removed"; the raw files are not changed.
# (districtID, year, indicator): reason
IMPLAUSIBLE = {
    (9202, 2004, "poverty_p1"): "Sorong 2004: P1 = 117.7 in the BPS table, above P0 = 53.7; P1 cannot exceed P0",
}

# One folder per goal inside sdgs/, named like the raw-data folders.
GOAL_FOLDERS = {
    1: "goal01_no_poverty", 2: "goal02_zero_hunger", 3: "goal03_health", 4: "goal04_education",
    5: "goal05_gender", 6: "goal06_water_sanitation", 7: "goal07_energy", 8: "goal08_work_growth",
    9: "goal09_industry", 10: "goal10_inequality", 11: "goal11_cities", 12: "goal12_consumption",
    13: "goal13_climate", 14: "goal14_life_below_water", 15: "goal15_life_on_land",
    16: "goal16_institutions", 17: "goal17_partnerships",
}

FLAG_MISSING = "not_in_source"   # no value in the source table (mostly districts not yet formed)
FLAG_REMOVED = "implausible_removed"
FLAG_PRELIMINARY = "preliminary"  # value kept; BPS preliminary figure (angka sementara)

# Goal 9: manufacturing share of GRDP (BPS sector table), see manufacturing_share().
MANUF_YEARS = range(2015, 2026)
MANUF_PRELIMINARY = {2024, 2025}


def key(name):
    """Lower case, letters only (drops spaces, punctuation and footnote marks such as '*')."""
    k = re.sub(r"[^a-z]", "", str(name).lower())
    return NAME_ALIASES.get(k, k)


def district_rows(names, values):
    """Keep district rows: drop province rows (upper case), blank rows and the BPS footnotes."""
    df = pd.DataFrame({"name": list(names), "value": list(values)})
    notes = df.index[df["name"].astype(str).isin(["Indikator", "Metadata Indikator"])]
    if len(notes):
        df = df.loc[:notes[0] - 1]
    df = df[df["name"].notna() & (df["name"].astype(str) != "nan") & ~df["name"].astype(str).str.isupper()]
    df["value"] = pd.to_numeric(df["value"].replace({"-": None, "…": None, "...": None}), errors="coerce")
    return df


def read_bps_csv(path):
    raw = pd.read_csv(path, skiprows=3, header=None, names=["name", "value"], encoding="utf-8-sig", dtype=str)
    return district_rows(raw["name"].str.strip(), raw["value"])


def read_bps_xlsx(path, years):
    raw = pd.read_excel(path, sheet_name="raw", header=None)
    frames = []
    for col, year in raw.iloc[2].items():
        if isinstance(year, (int, float)) and not pd.isna(year) and int(year) in years:
            df = district_rows(raw.iloc[3:, 0].astype(str).str.strip(), raw.iloc[3:, col])
            df["year"] = int(year)
            frames.append(df)
    return pd.concat(frames)


def poverty(folder):
    """P0, P1, P2 by district and year from the BPS tables in `folder`."""
    frames = []
    xlsx = os.path.join(folder, "0_Persentase Penduduk Miskin (P0) Menurut Kabupaten_Kota, 2004-2023.xlsx")
    p0_old = read_bps_xlsx(xlsx, range(2004, 2023))
    p0_old["indicator"] = "poverty_p0"
    frames.append(p0_old)
    for indicator, pattern in [
        ("poverty_p0", "Persentase Penduduk Miskin (P0) Menurut Kabupaten_Kota, *.csv"),
        ("poverty_p1", os.path.join("P1", "Indeks Kedalaman Kemiskinan (P1) Menurut Kabupaten_Kota, *.csv")),
        ("poverty_p2", os.path.join("P2", "Indeks Keparahan Kemiskinan (P2) Menurut Kabupaten_Kota, *.csv")),
    ]:
        paths = sorted(glob.glob(os.path.join(folder, pattern)))
        if not paths:
            sys.exit(f"No files match {pattern} in {folder}")
        for path in paths:
            df = read_bps_csv(path)
            df["year"] = int(re.search(r"(\d{4})\.csv$", path).group(1))
            df["indicator"] = indicator
            frames.append(df)
    df = pd.concat(frames, ignore_index=True)
    df["source"] = "BPS"
    return df


def undernourishment(folder):
    """Prevalence of undernourishment (PoU, SDG 2.1.1) by district and year from the BPS tables in `folder`."""
    pattern = "Prevalensi Ketidakcukupan Konsumsi Pangan (Persen) Per Kabupaten_kota, *.csv"
    paths = sorted(glob.glob(os.path.join(folder, pattern)))
    if not paths:
        sys.exit(f"No files match {pattern} in {folder}")
    frames = []
    for path in paths:
        df = read_bps_csv(path)
        df["year"] = int(re.search(r"(\d{4})\.csv$", path).group(1))
        frames.append(df)
    df = pd.concat(frames, ignore_index=True)
    df["indicator"] = "food_pou"
    df["source"] = "BPS"
    return df


def long_by_id(wide, indicator, source):
    """Wide table (index districtID, one column per year) -> long rows with districtID, year, value."""
    df = wide.rename_axis(index="districtID", columns=None).reset_index().melt(
        id_vars="districtID", var_name="year", value_name="value")
    df["year"] = df["year"].astype(int)
    df["indicator"] = indicator
    df["source"] = source
    df["flag"] = ""
    return df


def manufacturing_share(path):
    """Manufacturing value added (category C) as a percent of GRDP, constant 2010 prices (SDG 9.2.1).

    `path` is the BPS sector table (pdrb_kabkota_sektor_adhk.csv): one row per district
    (old BPS code in domain_id), year and category A-U. GRDP is the sum of the categories
    of that district and year. A district-year without category C, or absent from the
    table, is missing (FLAG_MISSING).
    """
    raw = pd.read_csv(path)
    raw = raw[raw["year"].isin(MANUF_YEARS)]
    if set(raw["adhb_adhk"]) != {"ADHK"}:
        sys.exit(f"{path}: expected constant-price (ADHK) rows only")
    if raw.duplicated(["domain_id", "year", "kategori"]).any():
        sys.exit(f"{path}: duplicate (domain_id, year, kategori) rows")
    ids = pd.read_csv("gdp/gdp.csv", usecols=["districtID", "districtID_old"])
    old_to_new = dict(zip(ids["districtID_old"], ids["districtID"]))
    unknown = sorted(set(raw["domain_id"]) - set(old_to_new))
    if unknown:
        sys.exit(f"{path}: domain_id without a districtID_old in gdp/gdp.csv: {unknown}")
    raw["districtID"] = raw["domain_id"].map(old_to_new)
    grdp = raw.groupby(["districtID", "year"])["value"].sum()
    manuf = raw[raw["kategori"] == "C"].set_index(["districtID", "year"])["value"]
    share = (100 * manuf / grdp).unstack("year")
    share = share.reindex(index=ids["districtID"], columns=list(MANUF_YEARS))
    df = long_by_id(share, "manufacturing_share", "BPS")
    df.loc[df["year"].isin(MANUF_PRELIMINARY) & df["value"].notna(), "flag"] = FLAG_PRELIMINARY
    return df


def pm25():
    """Annual mean PM2.5 (micrograms per m3), area mean over each district, from pm25/pm25_annual.csv.gz."""
    raw = pd.read_csv("pm25/pm25_annual.csv.gz", usecols=["districtID", "year", "pm25_mean", "complete_year"])
    if not raw["complete_year"].all():
        sys.exit("pm25/pm25_annual.csv.gz: some district-years do not have 12 months")
    wide = raw.pivot(index="districtID", columns="year", values="pm25_mean")
    return long_by_id(wide, "air_pm25", "ACAG SatPM V6.GL.03 (Indonesia514 pm25/)")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--poverty-dir", required=True, help="folder with the BPS P0, P1 and P2 tables")
    parser.add_argument("--pou-dir", required=True, help="folder with the BPS prevalence of undernourishment tables")
    parser.add_argument("--pdrb-sector-file", required=True,
                        help="BPS GRDP by sector, constant 2010 prices (pdrb_kabkota_sektor_adhk.csv)")
    args = parser.parse_args()

    ids = pd.read_csv("gdp/gdp.csv", usecols=ID_COLUMNS)[ID_COLUMNS]
    lookup = dict(zip(ids["district_bahasa"].map(key), ids["districtID"]))
    if len(lookup) != N_DISTRICTS:
        sys.exit("district_bahasa in gdp/gdp.csv is not unique after normalising")

    # BPS tables matched by district name (Goals 1 and 2).
    named = pd.concat([poverty(args.poverty_dir), undernourishment(args.pou_dir)], ignore_index=True)
    named["districtID"] = named["name"].map(key).map(lookup)
    unmatched = sorted(named.loc[named["districtID"].isna(), "name"].unique())
    if unmatched:
        sys.exit(f"Names that match no districtID: {unmatched} (add them to NAME_ALIASES)")
    named["districtID"] = named["districtID"].astype(int)
    named["flag"] = ""
    # Tables that already carry a district code (Goals 9 and 11).
    coded = [manufacturing_share(args.pdrb_sector_file), pm25()]
    df = pd.concat([named.drop(columns="name")] + coded, ignore_index=True)

    unknown_ids = set(df["districtID"]) - set(ids["districtID"])
    if unknown_ids:
        sys.exit(f"districtID not in gdp/gdp.csv: {sorted(unknown_ids)}")
    if df.duplicated(["districtID", "year", "indicator"]).any():
        sys.exit("Duplicate (districtID, year, indicator) rows in the source tables")
    per_table = df.groupby(["indicator", "year"]).size()
    if (per_table != N_DISTRICTS).any():
        sys.exit(f"Tables without {N_DISTRICTS} districts:\n{per_table[per_table != N_DISTRICTS]}")

    df.loc[df["value"].isna() & (df["flag"] == ""), "flag"] = FLAG_MISSING
    for (did, year, indicator), _reason in IMPLAUSIBLE.items():
        hit = (df["districtID"] == did) & (df["year"] == year) & (df["indicator"] == indicator)
        if hit.sum() != 1:
            sys.exit(f"IMPLAUSIBLE entry {(did, year, indicator)} not found")
        df.loc[hit, ["value", "flag"]] = [None, FLAG_REMOVED]

    wide = df.pivot_table(index=["districtID", "year"], columns="indicator", values="value")
    if ((wide["poverty_p1"] > wide["poverty_p0"]) | (wide["poverty_p2"] > wide["poverty_p1"])).any():
        sys.exit("Some rows break P2 <= P1 <= P0: check the BPS tables and IMPLAUSIBLE")

    meta = pd.read_csv("sdgs/indicators.csv")
    unknown = set(df["indicator"]) - set(meta["indicator"])
    if unknown:
        sys.exit(f"Indicators missing from sdgs/indicators.csv: {sorted(unknown)}")
    percent = df["indicator"].isin(meta.loc[meta["unit"] == "percent", "indicator"])
    if (percent & ~df["value"].between(0, 100) & df["value"].notna()).any():
        sys.exit("Some percent values are outside 0-100: check the source tables")

    out = ids.merge(df, on="districtID", how="right")[OUT_COLUMNS]
    out = out.sort_values(["districtID", "year", "indicator"])
    out.to_csv("sdgs/sdgs.csv", index=False, lineterminator="\n")
    print(f"sdgs/sdgs.csv: {len(out):,} rows; {out['districtID'].nunique()} districts, "
          f"{out['year'].min()}-{out['year'].max()}, indicators {sorted(out['indicator'].unique())}")
    print(out["flag"].replace("", "(none)").value_counts().to_string())

    # Wide copies, one file per indicator, generated from the long file.
    short = dict(zip(meta["indicator"], meta["short_code"]))
    goal = dict(zip(meta["indicator"], meta["goal"]))
    for indicator, part in out.groupby("indicator"):
        wide = part.pivot(index="districtID", columns="year", values="value")
        wide.columns = [f"{short[indicator]}_{year}" for year in wide.columns]
        wide = ids.merge(wide.reset_index(), on="districtID", how="left")
        folder = os.path.join("sdgs", GOAL_FOLDERS[goal[indicator]])
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, f"{indicator}.csv")
        wide.to_csv(path, index=False, lineterminator="\n")
        print(f"{path}: {len(wide)} rows, {wide.shape[1] - len(ID_COLUMNS)} year columns")


if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
    main()
