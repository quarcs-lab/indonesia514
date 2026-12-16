"""Build sdgs/sdgs.csv.gz (long format, gzip-compressed CSV) from the raw source tables.

Run from the repository root:

    python scripts/sdgs/build_sdgs.py --poverty-dir RAW_POVERTY_DIR --pou-dir RAW_POU_DIR \
        --pdrb-sector-file RAW_PDRB_SECTOR_FILE --rai-file RAW_RAI_FILE \
        --gdp-file RAW_GDP_FILE --population-file RAW_POPULATION_FILE --ipm-file RAW_IPM_FILE \
        --gini-file RAW_GINI_FILE --household-file RAW_HOUSEHOLD_FILE \
        --work-gender-housing-file RAW_WORK_GENDER_HOUSING_FILE --health-file RAW_HEALTH_FILE \
        --podes-file RAW_PODES_FILE --forest-dir RAW_FOREST_DIR \
        --finance-file RAW_FINANCE_FILE --spending-file RAW_SPENDING_FILE \
        --stunting-file RAW_STUNTING_FILE --clean-cooking-file RAW_CLEAN_COOKING_FILE \
        --internet-file RAW_INTERNET_FILE --health-insurance-file RAW_HEALTH_INSURANCE_FILE \
        --mangrove-file RAW_MANGROVE_FILE --pm25-popw-file RAW_PM25_POPW_FILE

Both folders hold the BPS tables exactly as downloaded. RAW_POVERTY_DIR (Goal 1):

    0_Persentase Penduduk Miskin (P0) Menurut Kabupaten_Kota, 2004-2023.xlsx   (sheet 'raw'; P0 2004-2022)
    Persentase Penduduk Miskin (P0) Menurut Kabupaten_Kota, <year>.csv          (P0 2023 onwards)
    P1/Indeks Kedalaman Kemiskinan (P1) Menurut Kabupaten_Kota, <year>.csv      (P1 2004 onwards)
    P2/Indeks Keparahan Kemiskinan (P2) Menurut Kabupaten_Kota, <year>.csv      (P2 2004 onwards)

RAW_POU_DIR (Goal 2):

    Prevalensi Ketidakcukupan Konsumsi Pangan (Persen) Per Kabupaten_kota, <year>.csv   (PoU 2017 onwards)

RAW_GDP_FILE and RAW_POPULATION_FILE (Goal 8), both from the BPS Web API:
gdp_514_spending_real_long.csv, GRDP by expenditure at constant 2010 prices (rows with
komponen "PDRB"; domain_id is the current district code, the same values as
gdp/gdp.csv), and penduduk_kabkota_sp2020_api.csv, district population from the
SP2020-based projection (rows with level "kabkota"), written by
BPS_API_Scrapper/script/fetch_penduduk_kabkota.py.

RAW_IPM_FILE (Goals 3, 4 and 5): ipm_komponen_kabkota_api.csv, the Human Development
Index (IPM, new method) and its components from the BPS Web API, written by
BPS_API_Scrapper/script/fetch_ipm_komponen_kabkota.py: life expectancy at birth from the
SP2020 Long Form (var 2206), mean years of schooling (var 415), expected years of schooling
(var 417) and mean years of schooling by sex (var 459). The 26 Papua districts of the 2022
split are also listed under their old codes (level "kabkota_kode_lama"), the only codes
with values before 2022. See ipm_components().

RAW_GINI_FILE (Goal 10): gini_kabkota_bpsprov_api.csv, the Gini ratio of districts from
the tables of the BPS provincial offices (one table per province domain, BPS Web API),
written by BPS_API_Scrapper/script/fetch_gini_kabkota.py. Districts are listed by name
only and matched within their province; see gini_ratio().

RAW_HOUSEHOLD_FILE (Goals 6 and 7): air_sanitasi_listrik_kabkota_api.csv, BPS Web API
district tables of households with improved drinking water (var 2830, 2020-2025), improved
sanitation (var 2748, 2020-2025) and electric lighting (var 2832, 2021-2025), written by
BPS_API_Scrapper/script/fetch_air_sanitasi_listrik_kabkota.py. In var 2832 the Papua
districts of the 2022 split hold their 2021-2023 values under the old codes, and the
regencies named like a city of the same province repeat the city value; see
household_access().

RAW_WORK_GENDER_HOUSING_FILE (Goals 3, 5, 8 and 11): kerja_gender_hunian_kabkota_api.csv,
BPS Web API district tables of open unemployment (var 2824, 2017-2025), women in the
DPRD (var 464, 2010-2025 without 2016), adequate housing (var 2699, 2020-2025), the
gender inequality index IKG (var 2196, 2018-2025), labour force participation by sex
(var 2200, 2018-2025) and two birth tables (vars 2197, 2018-2024, and 2198, 2018-2025),
written by BPS_API_Scrapper/script/fetch_kerja_gender_hunian_kabkota.py. See
work_gender_housing().

RAW_HEALTH_FILE (Goals 3 and 6): kesehatan_kabkota_api.csv, BPS Web API district tables
published for one year only: smoking (var 2644, 2024), handwashing (var 1813, 2018), and
under-five and infant mortality from SUPAS 2025 (vars 2800 and 2811), written by
BPS_API_Scrapper/script/fetch_kesehatan_kabkota.py. See health_single_year().

RAW_PDRB_SECTOR_FILE (Goal 9): pdrb_kabkota_sektor_adhk.csv, BPS GRDP by district,
year and category A-U at constant 2010 prices, with the old BPS district code in
domain_id (matched through `districtID_old` in gdp/gdp.csv).

RAW_RAI_FILE (Goal 9): rai_wahyuni2022_tableA1.csv, the Rural Access Index of Table A1
in Wahyuni, Ikhsan, Damayanti & Khoirunurrofik (2022), Economies 10(9): 229
(CC BY 4.0), copied from the article PDF as printed: code (old BPS district code),
rai_2014, rai_2018, rai_2019, rai_2020. See rural_access() for the flags.

RAW_PODES_FILE (Goals 6, 7, 9, 11, 12, 13, 14 and 16): podes_kabkota.csv, percent of villages
(desa/kelurahan) by district from the village potential census: Podes 2024 and its 2025
update (Pemutakhiran Podes 2025). The values come from the district tables of the 38
provincial BPS publications "Statistik Potensi Desa Provinsi ..." (PDF, BPS Web API),
read from the PDFs (OCR for four scanned publications) and checked against the printed
totals; the processing is described in sdgs/PODES.md. The file has the identifier columns
of gdp/gdp.csv and one column <code>_<year> per indicator and year (2024, 2025; some
tables only 2024). See podes_villages().

RAW_FOREST_DIR (Goal 15): the 14 CSV files exported from Google Earth Engine by
scripts/satellite/gee_forest_cover.py, kept as exported: hansen_forest_kabkota_island<ID>.csv
and primary_palm_kabkota_island<ID>.csv for the 7 islandID values. They hold areas in km2
by district (land, tree cover in 2000, primary forest in 2001 and the yearly loss of each).
See forest_cover().

RAW_FINANCE_FILE (Goal 17): keuangan_kabkota.csv, realised revenue, own-source revenue
(PAD) and regional tax of district governments, one row per district and year 2015-2024,
built from the DJPK (Ministry of Finance) Realisasi APBD files and the BPS publication
Statistik Keuangan Pemerintah Kabupaten/Kota (2023, and the districts missing from DJPK
2024). See local_revenue().

RAW_SPENDING_FILE (Goal 1): belanja_fungsi_kabkota.csv, realised spending of district
governments by function (education, health, social protection and the total of all
functions), one row per district and year 2016-2018 and 2020-2024, built from the DJPK
(Ministry of Finance) Realisasi Belanja per Fungsi files and checked against the DJPK LRA
totals and BPS table 4.10. The columns `check` and `estimate` mark removed and estimated
values. See essential_spending().

RAW_STUNTING_FILE (Goal 2): stunting_kabkota.csv, prevalence of stunting among children under
five, one row per district and year 2021-2024, read from the Ministry of Health (Kemenkes)
survey books: SSGI 2021 and 2022 pocket books (bar charts), SKI 2023 and SSGI 2024 (tables
with 95% confidence intervals). The columns `check` and `estimate` mark missing, removed and
model-based values. See stunting().

RAW_CLEAN_COOKING_FILE (Goal 7): kesra_masak_kabkota.csv, households whose main cooking fuel is
clean (electricity, LPG, city gas or biogas), one row per district and year 2017-2024, read
from the district tables of the provincial BPS publications "Statistik Kesejahteraan Rakyat
Provinsi ..." (Susenas March) by build_kesra_masak_kabkota.py. The columns `check` and
`estimate` mark missing, removed and estimated values. See clean_cooking().

RAW_INTERNET_FILE (Goal 17): kesra_internet_kabkota.csv, the population aged 5 and over that
used the internet in the last 3 months, one row per district and year 2017-2024, read from the
district tables of the same provincial publications by build_kesra_internet_kabkota.py. The
column `check` marks missing and removed values. See internet_use().

RAW_HEALTH_INSURANCE_FILE (Goal 3): kesra_jaminan_kesehatan_kabkota.csv, the population with
at least one health insurance, one row per district and year 2017-2024, read from the district
tables of the same provincial publications by build_kesra_jaminan_kesehatan_kabkota.py. The
column `check` marks missing and removed values. See health_insurance().

RAW_MANGROVE_FILE (Goal 14): mangrove_kabkota_gmw4112.csv, written by
scripts/satellite/gmw_mangrove.py from the Global Mangrove Watch v4.1.12 tiles: km2 of
mangrove per district, part (inside the district boundary, or outside every boundary in the
district's Thiessen cell and inside Indonesia) and year 1985-2025. See mangrove_extent().

RAW_PM25_POPW_FILE (Goal 11): ghsl_kabkota_pm25_popw.csv, written by
scripts/satellite/ghsl_district.py: annual mean PM2.5 (ACAG SatPM V6.GL.03, global 0.01-degree
files) weighted by the GHSL R2023A population grid (GHS-POP), per district and year 1998-2024,
with the share of the population in cells that have a PM2.5 value. See pm25_popw().

Goal 11 comes from a file already in this repository: pm25/pm25_annual.csv.gz (PM2.5).

The BPS tables of Goals 1 and 2 list districts by name only (no codes). Names are
matched to districtID through `district_bahasa` in gdp/gdp.csv; the few old names
are mapped in NAME_ALIASES. The script stops if a name does not match, if a
district-year appears twice, if a table does not have all 514 districts, if a
value breaks P2 <= P1 <= P0, or if a percent value is outside 0-100.

Output:
  sdgs/sdgs.csv.gz         long, gzip-compressed (pandas reads it directly): standard identifier columns, then year,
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
    (1872, 2010, "women_parliament"): "Metro City 2010: 84% women in the DPRD, 28% in 2011 and 24-32% after",
    (7204, 2019, "women_parliament"): "Poso 2019: 80% women in the DPRD, 13.33% in 2018 and 20% in 2020",
    (6402, 2022, "local_tax_share"): "West Kutai 2022: regional tax of -10.6 million rupiah in the DJPK file "
                                      "(34.9 billion in 2021, 43.2 billion in 2024)",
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
FLAG_NOT_APPLICABLE = "not_applicable"  # the indicator is not defined for this district
FLAG_ESTIMATE = "estimate"  # value kept; estimated by the source, not reported

# Goal 9: manufacturing share of GRDP (BPS sector table), see manufacturing_share().
MANUF_YEARS = range(2015, 2026)
MANUF_PRELIMINARY = {2024, 2025}

# Goal 8: real GRDP per capita growth, see gdp_pc_growth(). Population (SP2020 projection)
# starts in 2020, so growth starts in 2021.
GROWTH_YEARS = range(2021, 2026)
GDP_PRELIMINARY = {2024, 2025}   # BPS: 2024 angka sementara, 2025 angka sangat sementara

# Goals 3, 4 and 5: IPM components (BPS Web API), see ipm_components().
IPM_VARS = {
    2206: ("life_expectancy", "BPS WebAPI var 2206 (UHH, Long Form SP2020)"),
    415: ("mean_schooling", "BPS WebAPI var 415 (RLS, IPM new method)"),
    417: ("expected_schooling", "BPS WebAPI var 417 (HLS, IPM new method)"),
}
RLS_BY_SEX_VAR = 459
RLS_RATIO_SOURCE = "BPS WebAPI var 459 (RLS by sex), female / male"

# Goal 10: Gini ratio from the BPS provincial tables, see gini_ratio().
GINI_YEARS = range(2010, 2027)
# (province domain, var_id) used. Left out: 1600 var 875 (same Gini as var 623, plus expenditure
# shares; differs only by rounding) and 6400 var 41 (East Kalimantan 1996-2014: impossible values
# such as Bontang 2006 = 26.0 and Samarinda 2011 = 0.076).
GINI_TABLES = {
    ("1200", 467), ("1300", 83), ("1400", 387), ("1500", 51), ("1600", 623), ("1700", 268), ("1800", 632),
    ("1900", 1174), ("2100", 35), ("3100", 884), ("3200", 951), ("3300", 58), ("3400", 333), ("3500", 488),
    ("3600", 425), ("5100", 41), ("5200", 426), ("5300", 1815), ("6100", 41), ("6200", 371), ("6300", 152),
    ("6400", 549), ("6500", 495), ("7100", 280), ("7200", 52), ("7300", 1743), ("7400", 467), ("7600", 166),
    ("8100", 119), ("8200", 142), ("9100", 171), ("9100", 375), ("9400", 50),
}
# Province domains that cover provinces split later: the West Papua office (9100) also publishes
# Southwest Papua; the Papua office (9400) published the districts of South, Central and
# Highland Papua until 2023.
GINI_DOMAIN_PROVINCES = {"9100": [91, 92], "9400": [94, 95, 96, 97]}
GINI_CATEGORIES = {"", "Tidak ada", "Tahun", "Gini Ratio", "Gini Rasio"}  # turvar labels holding the Gini
# Short or old names in the provincial tables: (domain, key) -> districtID.
GINI_ALIASES = {
    ("1200", "toba"): 1206, ("1200", "labuanbatuutara"): 1223, ("1300", "kepmentawai"): 1301,
    ("1500", "tanjabtimur"): 1506, ("1500", "tanjabbarat"): 1507, ("1600", "pali"): 1612,
    ("3100", "kepseribu"): 3101, ("6400", "pasir"): 6401, ("7100", "kepulauansitaro"): 7108,
    ("7300", "kepselayar"): 7301, ("7300", "pangkep"): 7309, ("7300", "sidrap"): 7314,
    ("7600", "pasangkayu"): 7605, ("8100", "kepulauantanimbar"): 8101,
}
GINI_SOURCE = "BPS provincial offices, BPS WebAPI (Gini ratio by district)"

# Goal 9: Rural Access Index (Table A1 of Wahyuni et al. 2022), see rural_access().
RAI_YEARS = [2014, 2018, 2019, 2020]
RAI_SOURCE = "Wahyuni et al. (2022), Economies 10(9):229, Table A1"
RAI_LATER_VALUE = 10.0       # a 0.0 followed by a value >= this is taken as "not computed"
RAI_GENUINE_ZERO_PROVINCES = {91, 94}  # Papua and West Papua (old codes): all-zero rows kept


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


def gdp_pc_growth(gdp_path, population_path):
    """Annual growth of real GRDP per capita, percent (SDG 8.1.1).

    GRDP per capita = GRDP at constant 2010 prices / population, both from the BPS Web API.
    Growth in year t = 100 * (per capita t / per capita t-1 - 1). A growth that uses a
    preliminary GRDP (GDP_PRELIMINARY) gets FLAG_PRELIMINARY.
    """
    ids = pd.read_csv("gdp/gdp.csv", usecols=["districtID"])["districtID"]
    years = list(range(GROWTH_YEARS[0] - 1, GROWTH_YEARS[-1] + 1))
    gdp = pd.read_csv(gdp_path)
    gdp = gdp[(gdp["komponen"] == "PDRB") & gdp["year"].isin(years)]
    if set(gdp["adhb_adhk"]) != {"ADHK"}:
        sys.exit(f"{gdp_path}: expected constant-price (ADHK) rows only")
    coded = gdp["districtID"].notna()
    if (gdp.loc[coded, "districtID"] != gdp.loc[coded, "domain_id"]).any():
        sys.exit(f"{gdp_path}: domain_id is not the current district code")
    pop = pd.read_csv(population_path)
    pop = pop[(pop["level"] == "kabkota") & pop["year"].isin(years)]
    tables = {}
    for name, df, col in [("GRDP", gdp, "value"), ("population", pop, "penduduk")]:
        if df.duplicated(["domain_id", "year"]).any():
            sys.exit(f"{name}: duplicate (domain_id, year) rows")
        wide = df.pivot(index="domain_id", columns="year", values=col)
        if set(wide.index) != set(ids) or list(wide.columns) != years or wide.isna().any().any() or (wide <= 0).any().any():
            sys.exit(f"{name}: expected a positive value for all {N_DISTRICTS} districts in {years[0]}-{years[-1]}")
        tables[name] = wide
    per_capita = tables["GRDP"] / tables["population"]
    growth = 100 * (per_capita / per_capita.shift(axis=1) - 1)
    growth = growth[list(GROWTH_YEARS)].reindex(ids)
    df = long_by_id(growth, "gdp_pc_growth", "BPS WebAPI (PDRB ADHK 2010; population SP2020 projection)")
    df.loc[df["year"].isin(GDP_PRELIMINARY), "flag"] = FLAG_PRELIMINARY
    return df


def rural_access(path):
    """Rural Access Index (SDG 9.1.1): percent of the rural population within 2 km of an
    all-season national or provincial road, from Table A1 of Wahyuni et al. (2022).

    Codes are old BPS codes, matched through `districtID_old` in gdp/gdp.csv. Flags:
      * A city (kota) absent from the table: FLAG_NOT_APPLICABLE. The RAI counts rural
        people only and the paper removes urban areas, so a city without rural
        population has no RAI (it is not 100).
      * A regency absent from the table: FLAG_MISSING.
      * A printed 0.0 that is not a measurement: FLAG_REMOVED. That is (a) a 0.0
        followed in a later year by a value of RAI_LATER_VALUE or more (the district
        was not yet in the maps used, e.g. Gorontalo city 0.0 in 2014 and 2018,
        99.6 in 2019), and (b) a row with 0.0 in all four years outside Papua and
        West Papua (new or recoded districts such as North Kalimantan, and the cities
        Cilegon and Makassar). All-zero rows in Papua and West Papua are kept: remote
        districts without national or provincial roads.
    """
    raw = pd.read_csv(path)
    cols = [f"rai_{y}" for y in RAI_YEARS]
    if list(raw.columns[:5]) != ["code"] + cols or raw["code"].duplicated().any():
        sys.exit(f"{path}: expected unique codes and columns code, {', '.join(cols)}")
    ids = pd.read_csv("gdp/gdp.csv", usecols=["districtID", "districtID_old"])
    old_to_new = dict(zip(ids["districtID_old"], ids["districtID"]))
    unknown = sorted(set(raw["code"]) - set(old_to_new))
    if unknown:
        sys.exit(f"{path}: codes without a districtID_old in gdp/gdp.csv: {unknown}")
    v = raw.set_index("code")[cols]
    v.columns = RAI_YEARS
    zero = v == 0
    later = v.iloc[:, ::-1].cummax(axis=1).iloc[:, ::-1].shift(-1, axis=1)  # max of the later years
    removed = zero & (later >= RAI_LATER_VALUE)
    all_zero = zero.all(axis=1) & ~(v.index.to_series() // 100).isin(RAI_GENUINE_ZERO_PROVINCES)
    removed = removed | pd.DataFrame({y: all_zero for y in RAI_YEARS})
    v.index = v.index.map(old_to_new)
    removed.index = v.index
    v = v.mask(removed).reindex(ids["districtID"])
    df = long_by_id(v, "rural_access", RAI_SOURCE)
    hit = removed.stack()
    hit = set(hit[hit].index)
    df.loc[[(d, y) in hit for d, y in zip(df["districtID"], df["year"])], "flag"] = FLAG_REMOVED
    absent = ~df["districtID"].isin(removed.index)  # not in Table A1
    df.loc[absent & (df["districtID"] % 100 >= 71), "flag"] = FLAG_NOT_APPLICABLE
    df.loc[absent & (df["districtID"] % 100 < 71), "flag"] = FLAG_MISSING
    return df


HOUSEHOLD_VARS = {   # BPS Web API var -> indicator, source
    2830: ("drinking_water", "BPS WebAPI var 2830: Persentase Rumah Tangga yang Memiliki Akses terhadap "
                             "Sumber Air Minum Layak menurut Kabupaten/Kota (Susenas)"),
    2748: ("sanitation", "BPS WebAPI var 2748: Persentase rumah tangga yang memiliki akses terhadap "
                         "sanitasi layak menurut kabupaten/kota (Susenas)"),
    2832: ("electricity", "BPS WebAPI var 2832: Persentase Rumah Tangga yang menggunakan Listrik "
                          "(PLN/Non PLN) (Susenas)"),
}
HOUSEHOLD_YEARS = {2830: range(2020, 2026), 2748: range(2020, 2026), 2832: range(2021, 2026)}
CITY_COPY_VARS = {2832}   # tables whose regency rows repeat the city of the same name


def city_name_pairs():
    """(regency, city) districtIDs with the same name in the same province, e.g. Kupang."""
    ids = pd.read_csv("gdp/gdp.csv", usecols=["districtID", "district_bahasa", "provinceID"])
    # letters only, without NAME_ALIASES: Mempawah (formerly Pontianak) is not a same-name pair
    ids["base"] = (ids["district_bahasa"].str.replace(r"^(Kota|Kabupaten)\s+", "", regex=True)
                   .str.lower().str.replace(r"[^a-z]", "", regex=True))
    ids["city"] = ids["districtID"] % 100 >= 71
    pairs = ids[~ids["city"]].merge(ids[ids["city"]], on=["provinceID", "base"], suffixes=("_kab", "_kota"))
    return list(zip(pairs["districtID_kab"], pairs["districtID_kota"]))


def household_access(path):
    """Households with improved drinking water (SDG 6.1.1 proxy), improved sanitation (6.2.1
    proxy) and electric lighting (7.1.1 proxy), percent, from the BPS district tables.

    Rows with level "kabkota" carry the current district code. In var 2832 the 26 Papua
    districts of the 2022 split have no value for 2021-2023 under their new codes; the same
    districts are listed by name under their old codes (level "kabkota_kode_lama") and
    those values are used (they must agree where both exist).

    In var 2832 each regency named like a city of the same province (Kupang, Bima, Sorong,
    Solok and 21 more pairs) repeats the value of the city in every year, including
    values such as Solok 2025 = 99.64 and Kupang 2021 = 99.97. These regency values are
    removed (FLAG_REMOVED). A table in CITY_COPY_VARS must have such copies in every
    year; the other tables must have none outside 100.0.
    """
    raw = pd.read_csv(path)
    ids = pd.read_csv("gdp/gdp.csv", usecols=["districtID"])["districtID"]
    pairs = city_name_pairs()
    out = []
    for var, (indicator, source) in HOUSEHOLD_VARS.items():
        part = raw[raw["var_id"] == var]
        kab = part[part["level"] == "kabkota"]
        if set(kab["domain_id"]) != set(ids) or kab.duplicated(["domain_id", "year"]).any():
            sys.exit(f"{path}: var {var} does not list each of the {N_DISTRICTS} districts once a year")
        v = kab.pivot(index="domain_id", columns="year", values="value")
        old = part[part["level"] == "kabkota_kode_lama"]
        if len(old):
            names = kab.drop_duplicates("domain_id").set_index(kab.drop_duplicates("domain_id")["domain_name"].map(key))["domain_id"]
            ov = old.assign(districtID=old["domain_name"].map(key).map(names))
            if ov["districtID"].isna().any():
                sys.exit(f"{path}: var {var} old-code names without a current district: "
                         f"{sorted(ov.loc[ov['districtID'].isna(), 'domain_name'].unique())}")
            ov = ov.pivot(index="districtID", columns="year", values="value").reindex(columns=v.columns)
            both = v.reindex(ov.index).notna() & ov.notna()
            if ((v.reindex(ov.index) - ov).abs()[both] > 1e-9).any().any():
                sys.exit(f"{path}: var {var} new and old codes disagree")
            v.loc[ov.index] = v.loc[ov.index].fillna(ov)
        v = v.reindex(index=ids, columns=list(HOUSEHOLD_YEARS[var]))
        copies = pd.DataFrame(False, index=v.index, columns=v.columns)
        for k, c in pairs:
            copies.loc[k] = (v.loc[k] - v.loc[c]).abs().lt(1e-9) & v.loc[k].notna()
        if var in CITY_COPY_VARS:
            if not copies.loc[[k for k, _ in pairs]].all().all():
                sys.exit(f"{path}: var {var} no longer copies city values into regencies: check CITY_COPY_VARS")
        elif (copies & v.lt(100)).any().any():
            sys.exit(f"{path}: var {var} has regencies equal to their city below 100: check CITY_COPY_VARS")
        removed = copies if var in CITY_COPY_VARS else copies & False
        df = long_by_id(v.mask(removed), indicator, source)
        hit = removed.stack()
        hit = set(hit[hit].index)
        df.loc[[(d, y) in hit for d, y in zip(df["districtID"], df["year"])], "flag"] = FLAG_REMOVED
        out.append(df)
    return pd.concat(out, ignore_index=True)


WGH_VARS = {   # BPS Web API var -> indicator, turvar label, scale, source (full titles in indicators.csv)
    2824: ("unemployment", "Jumlah", 1, "BPS WebAPI var 2824: Tingkat Pengangguran Terbuka, total (Sakernas)"),
    464: ("women_parliament", "Tidak ada", 1, "BPS WebAPI var 464: Keterlibatan Perempuan di Parlemen (IDG)"),
    2699: ("adequate_housing", "Tidak ada", 1, "BPS WebAPI var 2699: Hunian Yang Layak (Susenas)"),
    2196: ("gender_inequality_index", "Tidak ada", 1, "BPS WebAPI var 2196: Indeks Ketimpangan Gender (IKG)"),
    2197: ("births_outside_facility", "Tidak ada", 100,
           "BPS WebAPI var 2197: Melahirkan Tidak di Fasilitas Kesehatan (Susenas), x 100"),
    2198: ("first_birth_before_20", "Tidak ada", 100,
           "BPS WebAPI var 2198: Melahirkan Anak Pertama Berumur < 20 Tahun (Susenas), x 100"),
}
LFPR_VAR = 2200
LFPR_SOURCE = "BPS WebAPI var 2200: TPAK menurut Jenis Kelamin (Sakernas), female / male"


def bps_district_wide(part, path, label):
    """One variable and category of a BPS domain-0000 table -> wide table (districtID x year).

    Rows of level "kabkota" with a current code must list each of the 514 districts once a
    year. Rows under any other code fill the gaps: the old codes of the Papua districts
    split in 2022 (level "kabkota_kode_lama"), and in var 464 also North Kalimantan under
    East Kalimantan codes (6406 Malinau ... 6473 Tarakan). They are matched through
    `districtID_old` in gdp/gdp.csv, otherwise by name, and must agree with the current
    code where both have a value.
    """
    ids = pd.read_csv("gdp/gdp.csv", usecols=["districtID", "districtID_old", "district_bahasa"])
    rows = part[part["level"].isin(["kabkota", "kabkota_kode_lama"])]
    current = (rows["level"] == "kabkota") & rows["domain_id"].isin(ids["districtID"])
    cur, other = rows[current], rows[~current].dropna(subset=["value"])
    if set(cur["domain_id"]) != set(ids["districtID"]) or cur.duplicated(["domain_id", "year"]).any():
        sys.exit(f"{path}: {label} does not list each of the {N_DISTRICTS} districts once a year")
    wide = cur.pivot(index="domain_id", columns="year", values="value")
    if len(other):
        by_old = dict(zip(ids["districtID_old"], ids["districtID"]))
        by_name = dict(zip(ids["district_bahasa"].map(key), ids["districtID"]))
        did = other["domain_id"].map(by_old).fillna(other["domain_name"].map(key).map(by_name))
        if did.isna().any():
            sys.exit(f"{path}: {label}: codes with no current district: "
                     f"{sorted(other.loc[did.isna(), 'domain_name'].unique())}")
        other = other.assign(districtID=did.astype(int))
        if (other.groupby(["districtID", "year"])["value"].nunique() > 1).any():
            sys.exit(f"{path}: {label}: two old codes give different values for one district")
        fill = other.pivot_table(index="districtID", columns="year", values="value", aggfunc="first")
        fill = fill.reindex(columns=wide.columns)
        both = wide.reindex(fill.index).notna() & fill.notna()
        if ((wide.reindex(fill.index) - fill).abs()[both] > 1e-9).any().any():
            sys.exit(f"{path}: {label}: current and old codes disagree")
        wide = wide.combine_first(fill)
    years = range(int(wide.columns.min()), int(wide.columns.max()) + 1)
    return wide.reindex(index=ids["districtID"], columns=years)


def work_gender_housing(path):
    """Goals 3, 5, 8 and 11 from the BPS district tables of the Web API (domain 0000).

    * unemployment (Goal 8, SDG 8.5.2): open unemployment rate, percent, Sakernas August.
    * women_parliament (Goal 5, SDG 5.5.1(b)): share of women in the district parliament
      (DPRD), percent. BPS writes 0.01 for a DPRD without women in some years (the IDG
      formula cannot take 0) and 0 in others; values are kept as published. No 2016 table.
    * adequate_housing (Goal 11, SDG 11.1.1(a)): households with adequate housing, percent.
    * gender_inequality_index (Goal 5, supporting): IKG, 0 = equal.
    * births_outside_facility (Goal 3, proxy for 3.1.2) and first_birth_before_20 (Goal 3,
      supporting for 3.7): proportions of ever-married women aged 15-49, times 100.
    * lfpr_ratio (Goal 5, supporting): labour force participation rate, female / male.
    """
    raw = pd.read_csv(path)
    frames = []
    for var, (indicator, category, scale, source) in WGH_VARS.items():
        part = raw[(raw["var_id"] == var) & (raw["kategori"].str.strip() == category)]
        wide = (bps_district_wide(part, path, f"var {var}") * scale).round(6)   # 0.218 * 100 -> 21.8
        frames.append(long_by_id(wide, indicator, source))
    sex = {c: bps_district_wide(raw[(raw["var_id"] == LFPR_VAR) & (raw["kategori"].str.strip() == c)],
                                path, f"var {LFPR_VAR} {c}") for c in ("Perempuan", "Laki-laki")}
    frames.append(long_by_id((sex["Perempuan"] / sex["Laki-laki"]).round(4), "lfpr_ratio", LFPR_SOURCE))
    return pd.concat(frames, ignore_index=True)


HEALTH_VARS = {   # BPS Web API var -> indicator, source (full titles in indicators.csv)
    2644: ("smoking", "BPS WebAPI var 2644: 3.a.1* Merokok Tembakau, umur 15+ (Susenas)"),
    1813: ("handwashing", "BPS WebAPI var 1813: Kebiasaan Cuci Tangan yang Benar"),
    2800: ("under5_mortality", "BPS WebAPI var 2800: Angka Kematian Balita, SUPAS 2025"),
    2811: ("infant_mortality", "BPS WebAPI var 2811: Angka Kematian Bayi, SUPAS 2025"),
}


def health_single_year(path):
    """Indicators BPS publishes for districts in one year only (Goals 3 and 6).

    * smoking (Goal 3, SDG 3.a.1): people aged 15 and over who smoked tobacco in the past
      month, percent, 2024.
    * handwashing (Goal 6, SDG 6.2.1(b)): population with the correct handwashing habit,
      percent, 2018.
    * under5_mortality (Goal 3, SDG 3.2.1) and infant_mortality (Goal 3, supporting):
      deaths per 1,000 live births, from the 2025 Intercensal Population Survey (SUPAS).
    All four list the 514 districts under their current codes.
    """
    raw = pd.read_csv(path)
    frames = []
    for var, (indicator, source) in HEALTH_VARS.items():
        wide = bps_district_wide(raw[raw["var_id"] == var], path, f"var {var}")
        frames.append(long_by_id(wide, indicator, source))
    return pd.concat(frames, ignore_index=True)


PODES_COLUMNS = {   # column code in podes_kabkota.csv -> (indicator, editions)
    "cookclean": ("village_clean_cooking", (2024, 2025)),
    "signal4g": ("village_4g_signal", (2024, 2025)),
    "pollwater": ("village_water_pollution", (2024, 2025)),
    "pollair": ("village_air_pollution", (2024, 2025)),
    "pollution": ("village_pollution", (2024, 2025)),
    "disaster": ("village_natural_disaster", (2024, 2025)),
    "ews": ("village_early_warning", (2024, 2025)),
    "wastecollect": ("village_waste_collected", (2024,)),
    "wastewater": ("village_waste_to_water", (2024,)),
    "recycle": ("village_waste_recycling", (2024, 2025)),
    "crime": ("village_crime", (2024,)),
    "murder": ("village_murder", (2024,)),
    "massfight": ("village_mass_fight", (2024, 2025)),
}
PODES_SOURCE = {2024: "BPS, Podes 2024 (Statistik Potensi Desa Provinsi, district tables)",
                2025: "BPS, Pemutakhiran Podes 2025 (Statistik Potensi Desa Provinsi, district tables)"}


def podes_villages(path):
    """Percent of villages (desa/kelurahan) by district, Podes 2024 and its 2025 update.

    * village_clean_cooking (Goal 7, proxy for SDG 7.1.2): villages where most families cook
      with electricity, LPG, city gas or biogas.
    * village_water_pollution (Goal 6), village_air_pollution and village_pollution (any
      type; Goal 11): villages with environmental pollution.
    * village_4g_signal (Goal 9, proxy for SDG 9.c.1): villages with a 5G/4G/LTE signal.
    * village_natural_disaster and village_early_warning (Goal 13): villages hit by at least
      one natural disaster, and villages with a natural disaster early warning system.
    * village_waste_collected (Goal 11, proxy for SDG 11.6.1), 2024 only: villages where most
      families have their waste collected (diangkut).
    * village_waste_recycling (Goal 12, proxy for SDG 12.5.1): villages with waste processing
      or recycling (pengolahan/daur ulang sampah).
    * village_waste_to_water (Goal 14, supporting 14.1), 2024 only: villages where most
      families dump their waste into a river, canal, lake, the sea or a drainage ditch.
    * village_crime (Goal 16, supporting 16.1), 2024 only: villages with at least one crime in
      the last year (100 minus the villages without crime); village_murder (proxy for
      SDG 16.1.1), 2024 only: villages with a murder; village_mass_fight (supporting 16.1):
      villages with a mass fight (perkelahian massal).
    Some tables are only in the Podes 2024 publications (editions in PODES_COLUMNS).
    The file already carries districtID; an empty value is a table that is not in the
    publication or a column whose rows do not add up to the printed total (sdgs/PODES.md).
    """
    raw = pd.read_csv(path)
    if raw["districtID"].nunique() != N_DISTRICTS or len(raw) != N_DISTRICTS:
        sys.exit(f"{path}: expected {N_DISTRICTS} districts")
    frames = []
    for code, (indicator, editions) in PODES_COLUMNS.items():
        for year in editions:
            part = long_by_id(raw.set_index("districtID")[[f"{code}_{year}"]].rename(
                columns={f"{code}_{year}": year}), indicator, PODES_SOURCE[year])
            frames.append(part)
    return pd.concat(frames, ignore_index=True)


# Goal 17: own-source revenue of district governments, see local_revenue().
FINANCE_COLUMNS = {"pad_share": "pad_share", "tax_share": "local_tax_share"}
DKI_AREAS = {3101, 3171, 3172, 3173, 3174, 3175}   # DKI Jakarta: no budget of their own


def local_revenue(path):
    """Own-source revenue of district governments (Goal 17, proxies for SDG 17.1), 2015-2024.

    * pad_share: own-source revenue (Pendapatan Asli Daerah, PAD) as a percent of total
      revenue (BPS: derajat desentralisasi).
    * local_tax_share: regional tax (pajak daerah) as a percent of total revenue (BPS: rasio
      pajak daerah).
    The file has one row per district and year with the realised revenue (Laporan Realisasi
    APBD) of DJPK, Ministry of Finance (2015-2022 and 2024) or, for 2023 and the districts
    missing from the DJPK 2024 file, the percent of the BPS publication Statistik Keuangan
    Pemerintah Kabupaten/Kota (same DJPK data); the column `source` names the file or table.
    The five cities and the regency of DKI Jakarta have no budget of their own (the province
    budgets for them): FLAG_NOT_APPLICABLE.
    """
    raw = pd.read_csv(path)
    if raw.duplicated(["districtID", "year"]).any():
        sys.exit(f"{path}: duplicate (districtID, year) rows")
    years = sorted(raw["year"].unique())
    ids = pd.read_csv("gdp/gdp.csv", usecols=["districtID"])["districtID"]
    expected = set(ids) - DKI_AREAS
    for year, part in raw.groupby("year"):
        if set(part["districtID"]) != expected:
            sys.exit(f"{path}: {year} does not have the {len(expected)} districts outside DKI Jakarta")
    source = raw.set_index(["districtID", "year"])["source"]
    year_source = raw.groupby("year")["source"].agg(lambda s: s.value_counts().index[0])
    frames = []
    for column, indicator in FINANCE_COLUMNS.items():
        wide = raw.pivot(index="districtID", columns="year", values=column).reindex(ids)
        df = long_by_id(wide, indicator, "")
        pairs = list(zip(df["districtID"], df["year"]))
        df["source"] = [source.get(pair, year_source[pair[1]]) for pair in pairs]
        df.loc[df["districtID"].isin(DKI_AREAS), "flag"] = FLAG_NOT_APPLICABLE
        frames.append(df)
    if len(years) != years[-1] - years[0] + 1:
        sys.exit(f"{path}: years are not consecutive: {years}")
    return pd.concat(frames, ignore_index=True)


SPENDING_YEARS = [2016, 2017, 2018, 2020, 2021, 2022, 2023, 2024]   # no DJPK district file for 2019
SPENDING_CHECKS = {"incomplete", "implausible_total", "spike"}


def essential_spending(path):
    """Spending on education, health and social protection as a percent of total spending of
    the district government (Goal 1, proxy for SDG 1.a.2), 2016-2018 and 2020-2024.

    The file has one row per district outside DKI Jakarta and year, with the realised spending
    by function of DJPK, Ministry of Finance (Realisasi Belanja per Fungsi) and the share
    `essential_share` = (education + health + social protection) / sum of all functions x 100.
    * `check` not empty: the value is removed (FLAG_REMOVED). "incomplete": the functions add
      up to more than 5% above or below the LRA total spending; "implausible_total": 2023
      (no LRA file) with a total more than twice the neighbouring years; "spike": the share
      differs by more than 20 points from the neighbouring years.
    * `estimate` = 1: DJPK estimated the functions in proportion to the LRA summary (104
      districts in 2021): kept, FLAG_ESTIMATE.
    * no value: the district is not in the DJPK file (FLAG_MISSING).
    The six areas of DKI Jakarta have no budget of their own: FLAG_NOT_APPLICABLE.
    """
    raw = pd.read_csv(path, keep_default_na=False, na_values=[""])
    if raw.duplicated(["districtID", "year"]).any():
        sys.exit(f"{path}: duplicate (districtID, year) rows")
    if sorted(raw["year"].unique()) != SPENDING_YEARS:
        sys.exit(f"{path}: expected the years {SPENDING_YEARS}")
    ids = pd.read_csv("gdp/gdp.csv", usecols=["districtID"])["districtID"]
    expected = set(ids) - DKI_AREAS
    for year, part in raw.groupby("year"):
        if set(part["districtID"]) != expected:
            sys.exit(f"{path}: {year} does not have the {len(expected)} districts outside DKI Jakarta")
    unknown = set(raw["check"].dropna()) - SPENDING_CHECKS
    if unknown:
        sys.exit(f"{path}: unknown values in column check: {sorted(unknown)}")
    wide = raw.pivot(index="districtID", columns="year", values="essential_share").reindex(ids)
    df = long_by_id(wide, "essential_spending_share", "")
    meta = raw.set_index(["districtID", "year"])
    pairs = list(zip(df["districtID"], df["year"]))
    year_source = raw.groupby("year")["source"].agg(lambda s: s.value_counts().index[0])
    df["source"] = [meta["source"].get(pair, year_source[pair[1]]) for pair in pairs]
    removed = [pd.notna(meta["check"].get(pair)) for pair in pairs]
    estimate = [meta["estimate"].get(pair, 0) == 1 for pair in pairs]
    df.loc[removed, ["value", "flag"]] = [None, FLAG_REMOVED]
    df.loc[estimate, "flag"] = FLAG_ESTIMATE
    df.loc[df["districtID"].isin(DKI_AREAS), "flag"] = FLAG_NOT_APPLICABLE
    if (pd.Series(removed) & pd.Series(estimate)).any():
        sys.exit(f"{path}: a row is both removed and an estimate")
    return df


STUNTING_YEARS = [2021, 2022, 2023, 2024]
STUNTING_SOURCE = {
    2021: "Kemenkes, SSGI 2021 (Buku Saku Hasil SSGI Tingkat Nasional, Provinsi, Kabupaten/Kota)",
    2022: "Kemenkes, SSGI 2022 (Buku Saku Hasil SSGI 2022)",
    2023: "Kemenkes, SKI 2023 Dalam Angka (Tabel 15.1-15.38)",
    2024: "Kemenkes, SSGI 2024 Dalam Angka (Tabel 4.3-4.40)",
}
# check values of the stunting file: no value in the source / value removed
STUNTING_MISSING = {"not_in_source", "response_rate_below_70"}
STUNTING_REMOVED = {"outside_ci", "ambiguous_label"}


def stunting(path):
    """Prevalence of stunting (height-for-age below -2 SD) among children under five, percent
    (Goal 2, SDG 2.2.1), 2021-2024, from the Kemenkes survey books.

    The file has one row per district and year. `check`:
    * "not_in_source" (no bar for the district: the 22 districts of East Nusa Tenggara in SSGI
      2022) or "response_rate_below_70" (SKI 2023 prints N/A): FLAG_MISSING.
    * "outside_ci" (SSGI 2024: the value lies outside its own printed 95% CI, three districts of
      North Kalimantan) or "ambiguous_label" (SSGI 2022: "Puncak Jaya" printed on two bars and
      Puncak missing, so neither value can be assigned): FLAG_REMOVED.
    `estimate` = 1: SSGI 2024 value with a symmetric CI, the mark of the small area estimates that
    BPS made for districts with too few or unreliable observations (kept, FLAG_ESTIMATE).
    """
    raw = pd.read_csv(path, keep_default_na=False, na_values=[""])
    if raw.duplicated(["districtID", "year"]).any():
        sys.exit(f"{path}: duplicate (districtID, year) rows")
    if sorted(raw["year"].unique()) != STUNTING_YEARS:
        sys.exit(f"{path}: expected the years {STUNTING_YEARS}")
    ids = pd.read_csv("gdp/gdp.csv", usecols=["districtID"])["districtID"]
    for year, part in raw.groupby("year"):
        if set(part["districtID"]) != set(ids):
            sys.exit(f"{path}: {year} does not have the {N_DISTRICTS} districts")
    checks = set(raw["check"].dropna())
    if checks - STUNTING_MISSING - STUNTING_REMOVED:
        sys.exit(f"{path}: unknown values in column check: {sorted(checks - STUNTING_MISSING - STUNTING_REMOVED)}")
    if (raw["check"].notna() & raw["stunting"].notna()).any() or (raw["check"].isna() & raw["stunting"].isna()).any():
        sys.exit(f"{path}: a row has both a value and a check, or neither")
    if ((raw["stunting"] < 0) | (raw["stunting"] > 100)).any():
        sys.exit(f"{path}: stunting outside 0-100")
    wide = raw.pivot(index="districtID", columns="year", values="stunting").reindex(ids)
    df = long_by_id(wide, "stunting", "")
    df["source"] = df["year"].map(STUNTING_SOURCE)
    meta = raw.set_index(["districtID", "year"])
    pairs = list(zip(df["districtID"], df["year"]))
    check = [meta["check"].get(pair) for pair in pairs]
    df.loc[[c in STUNTING_MISSING for c in check], "flag"] = FLAG_MISSING
    df.loc[[c in STUNTING_REMOVED for c in check], "flag"] = FLAG_REMOVED
    df.loc[[meta["estimate"].get(pair, 0) == 1 for pair in pairs], "flag"] = FLAG_ESTIMATE
    if (df["value"].isna() != df["flag"].isin([FLAG_MISSING, FLAG_REMOVED])).any():
        sys.exit(f"{path}: estimate set on a row without a value")
    return df


CLEAN_COOKING_YEARS = list(range(2017, 2025))
# check values of the clean cooking file: no value in the source / value removed
CLEAN_COOKING_MISSING = {"not_in_source", "not_read"}
CLEAN_COOKING_REMOVED = {"unverified"}


def clean_cooking(path):
    """Households whose main cooking fuel is electricity, LPG, city gas or biogas, percent of
    all households (Goal 7, proxy for SDG 7.1.2), 2017-2024, from the district tables of the
    provincial BPS publications Statistik Kesejahteraan Rakyat (Susenas March).

    The file has one row per district and year. `check`:
    * "not_in_source" (the edition has no district table that separates the clean fuels, e.g.
      West Java 2017-2020) or "not_read" (the table could not be read): FLAG_MISSING.
    * "unverified" (a value was read but did not pass the check of the reading, e.g. two
      row labels swapped in the publication): FLAG_REMOVED.
    `estimate` = 1: the 2024 tables hide unreliable cells as NA; where both a clean and an
    other cell of the row are hidden, the value is the midpoint of its bounds (clean_low,
    clean_high), kept with FLAG_ESTIMATE.
    """
    raw = pd.read_csv(path, keep_default_na=False, na_values=[""])
    if raw.duplicated(["districtID", "year"]).any():
        sys.exit(f"{path}: duplicate (districtID, year) rows")
    if sorted(raw["year"].unique()) != CLEAN_COOKING_YEARS:
        sys.exit(f"{path}: expected the years {CLEAN_COOKING_YEARS}")
    ids = pd.read_csv("gdp/gdp.csv", usecols=["districtID"])["districtID"]
    for year, part in raw.groupby("year"):
        if set(part["districtID"]) != set(ids):
            sys.exit(f"{path}: {year} does not have the {N_DISTRICTS} districts")
    checks = set(raw["check"].dropna())
    if checks - CLEAN_COOKING_MISSING - CLEAN_COOKING_REMOVED:
        sys.exit(f"{path}: unknown values in column check: "
                 f"{sorted(checks - CLEAN_COOKING_MISSING - CLEAN_COOKING_REMOVED)}")
    if (raw["check"].notna() & raw["clean_cooking"].notna()).any() or \
            (raw["check"].isna() & raw["clean_cooking"].isna()).any():
        sys.exit(f"{path}: a row has both a value and a check, or neither")
    if ((raw["clean_cooking"] < 0) | (raw["clean_cooking"] > 100)).any():
        sys.exit(f"{path}: clean_cooking outside 0-100")
    est = raw[raw["estimate"] == 1]
    if not (est["clean_low"].le(est["clean_cooking"] + 1e-9) & est["clean_cooking"].le(est["clean_high"] + 1e-9)).all():
        sys.exit(f"{path}: an estimate lies outside its bounds")
    wide = raw.pivot(index="districtID", columns="year", values="clean_cooking").reindex(ids)
    df = long_by_id(wide, "clean_cooking", "")
    df["source"] = [f"BPS, Statistik Kesejahteraan Rakyat Provinsi, edition {y} (Susenas March {y})" for y in df["year"]]
    meta = raw.set_index(["districtID", "year"])
    pairs = list(zip(df["districtID"], df["year"]))
    check = [meta["check"].get(pair) for pair in pairs]
    df.loc[[c in CLEAN_COOKING_MISSING for c in check], "flag"] = FLAG_MISSING
    df.loc[[c in CLEAN_COOKING_REMOVED for c in check], "flag"] = FLAG_REMOVED
    df.loc[[meta["estimate"].get(pair, 0) == 1 for pair in pairs], "flag"] = FLAG_ESTIMATE
    if (df["value"].isna() != df["flag"].isin([FLAG_MISSING, FLAG_REMOVED])).any():
        sys.exit(f"{path}: estimate set on a row without a value")
    return df


KESRA_YEARS = list(range(2017, 2025))
# check values of the Kesra files without estimates: no value in the source / value removed
KESRA_MISSING = {"not_in_source", "hidden", "not_read"}
KESRA_REMOVED = {"source_error", "unverified"}


def kesra_table(path, column):
    """One indicator read from the district tables of the provincial BPS publications Statistik
    Kesejahteraan Rakyat (Susenas March), 2017-2024: one row per district and year, the value in
    `column` and `check` empty, or no value and `check` saying why. `check` "not_in_source",
    "hidden" (printed as NA) or "not_read": FLAG_MISSING; "source_error" or "unverified":
    FLAG_REMOVED."""
    raw = pd.read_csv(path, keep_default_na=False, na_values=[""])
    if raw.duplicated(["districtID", "year"]).any():
        sys.exit(f"{path}: duplicate (districtID, year) rows")
    if sorted(raw["year"].unique()) != KESRA_YEARS:
        sys.exit(f"{path}: expected the years {KESRA_YEARS}")
    ids = pd.read_csv("gdp/gdp.csv", usecols=["districtID"])["districtID"]
    for year, part in raw.groupby("year"):
        if set(part["districtID"]) != set(ids):
            sys.exit(f"{path}: {year} does not have the {N_DISTRICTS} districts")
    checks = set(raw["check"].dropna())
    if checks - KESRA_MISSING - KESRA_REMOVED:
        sys.exit(f"{path}: unknown values in column check: {sorted(checks - KESRA_MISSING - KESRA_REMOVED)}")
    if (raw["check"].notna() & raw[column].notna()).any() or \
            (raw["check"].isna() & raw[column].isna()).any():
        sys.exit(f"{path}: a row has both a value and a check, or neither")
    if ((raw[column] < 0) | (raw[column] > 100)).any():
        sys.exit(f"{path}: {column} outside 0-100")
    wide = raw.pivot(index="districtID", columns="year", values=column).reindex(ids)
    df = long_by_id(wide, column, "")
    df["source"] = [f"BPS, Statistik Kesejahteraan Rakyat Provinsi, edition {y} (Susenas March {y})" for y in df["year"]]
    check = raw.set_index(["districtID", "year"])["check"]
    check = [check.get(pair) for pair in zip(df["districtID"], df["year"])]
    df.loc[[c in KESRA_MISSING for c in check], "flag"] = FLAG_MISSING
    df.loc[[c in KESRA_REMOVED for c in check], "flag"] = FLAG_REMOVED
    if (df["value"].isna() != df["flag"].isin([FLAG_MISSING, FLAG_REMOVED])).any():
        sys.exit(f"{path}: a missing value without a flag")
    return df


def internet_use(path):
    """Population aged 5 and over that used the internet in the last 3 months, percent (Goal 17,
    proxy for SDG 17.8.1), 2017-2024, from the district tables of the provincial BPS publications
    Statistik Kesejahteraan Rakyat (Susenas March).

    The file has one row per district and year. `check`:
    * "not_in_source" (the edition has no district table of internet use, e.g. Central Java
      2017-2018), "hidden" (the cell is printed as NA) or "not_read": FLAG_MISSING.
    * "source_error" (the table is printed wrongly: North Kalimantan 2024, whose male + female
      column repeats the female column) or "unverified" (a value did not pass the check of the
      reading): FLAG_REMOVED.
    """
    return kesra_table(path, "internet_use")


def health_insurance(path):
    """Population with at least one health insurance (BPJS Kesehatan PBI or non-PBI, Jamkesda,
    private, employer), percent of all ages (Goal 3, proxy for SDG 3.8), 2017-2024: 100 minus
    the column "none" of the district tables of the provincial BPS publications Statistik
    Kesejahteraan Rakyat (Susenas March).

    The file has one row per district and year. `check`:
    * "not_in_source" (the edition has no district table of health insurance ownership, many
      before the 2021 edition), "hidden" (the cell is printed as NA) or "not_read": FLAG_MISSING.
    * "source_error" (the table is printed wrongly, e.g. West Nusa Tenggara 2020, whose column
      "none" is shifted by one row) or "unverified" (an ownership table was read but its values
      do not agree with the check of the reading): FLAG_REMOVED.
    """
    return kesra_table(path, "health_insurance")


MANGROVE_YEARS = list(range(1985, 2026))   # Global Mangrove Watch v4.1.12
MANGROVE_BASE = 2000      # change is measured from 2000: GMW warns that imagery before 1999/2000 is sparse
MANGROVE_MIN_KM2 = 1.0    # change only where the 2000 extent is at least this
MANGROVE_SOURCE = "Global Mangrove Watch v4.1.12 (Bunting et al. 2026), Indonesia514 zonal sums"


def mangrove_extent(path):
    """Mangrove extent by district (Goal 14), 1985-2025, from the zonal sums in `path`.

    * mangrove_area (supporting 14.2), km2: mangrove inside the district boundary plus the
      mangrove outside every district boundary but inside Indonesia that lies in the
      district's Thiessen cell (maps/mapIndonesia514_thiessen): islets, tidal flats and coasts
      that the boundary file leaves out. 0 where the district has no mangrove.
    * mangrove_change (proxy for 14.2; mangrove extent is part of SDG 6.6.1), percent, 2000-2025:
      100 x (area in year t / area in 2000 - 1). FLAG_NOT_APPLICABLE where the 2000 area is
      below MANGROVE_MIN_KM2: a change of a few pixels would be a large percent.
    The areas are the mapped GMW areas, without the accuracy correction (x 0.9775) that GMW
    applies to its country statistics.
    """
    raw = pd.read_csv(path)
    columns = [str(y) for y in MANGROVE_YEARS]
    if list(raw.columns) != ["districtID", "part"] + columns:
        sys.exit(f"{path}: expected the columns districtID, part, {columns[0]} ... {columns[-1]}")
    if raw.duplicated(["districtID", "part"]).any() or set(raw["part"]) != {"inside", "outside"}:
        sys.exit(f"{path}: expected one inside and one outside row per district")
    ids = pd.read_csv("gdp/gdp.csv", usecols=["districtID"])["districtID"]
    if set(raw["districtID"]) != set(ids):
        sys.exit(f"{path}: does not have the {N_DISTRICTS} districts")
    if raw[columns].isna().any().any() or (raw[columns] < 0).any().any():
        sys.exit(f"{path}: missing or negative areas")
    area = raw.groupby("districtID")[columns].sum().reindex(ids)
    area.columns = MANGROVE_YEARS
    base = area[MANGROVE_BASE]
    years = [y for y in MANGROVE_YEARS if y >= MANGROVE_BASE]
    change = 100 * area[years].div(base, axis=0) - 100
    small = base < MANGROVE_MIN_KM2
    change[small] = None
    frames = [long_by_id(area.round(3), "mangrove_area", MANGROVE_SOURCE),
              long_by_id(change.round(2), "mangrove_change", MANGROVE_SOURCE)]
    frames[1].loc[frames[1]["districtID"].isin(base.index[small]), "flag"] = FLAG_NOT_APPLICABLE
    return pd.concat(frames, ignore_index=True)


FOREST_LAST_YEAR = 2025   # last loss year in Hansen Global Forest Change v1.13
FOREST_ISLANDS = 7
FOREST_SOURCE = {
    "forest_primary": "UMD GLAD Primary Humid Tropical Forests 2001 (Turubanova et al. 2018) minus "
                      "Hansen Global Forest Change v1.13 loss, Google Earth Engine",
    "tree_cover": "Hansen Global Forest Change v1.13 (tree canopy >= 30% in 2000 minus loss), Google Earth Engine",
}


def forest_cover(folder):
    """Primary forest and tree cover as a percent of land area (Goal 15), from the GEE exports in `folder`.

    * forest_primary (proxy for SDG 15.1.1), 2001-2025: primary humid tropical forest in
      2001 minus the primary forest lost in 2002 to year t (Hansen lossyear).
    * tree_cover (supporting), 2000-2025: land with tree canopy of 30% or more in 2000,
      minus the tree cover lost in 2001 to year t.
    Both count gross loss only: Hansen has no yearly gain, so a value never rises.
    Land area is the Hansen land mask (datamask = 1) inside the district boundary of
    maps/mapIndonesia514. The areas are sums over the native Hansen grid (0.00025 degree).
    """
    def read(prefix, columns):
        paths = sorted(glob.glob(os.path.join(folder, f"{prefix}_kabkota_island*.csv")))
        if len(paths) != FOREST_ISLANDS:
            sys.exit(f"{folder}: expected {FOREST_ISLANDS} files {prefix}_kabkota_island*.csv, found {len(paths)}")
        df = pd.concat([pd.read_csv(p) for p in paths], ignore_index=True)
        if len(df) != N_DISTRICTS or df["districtID"].nunique() != N_DISTRICTS:
            sys.exit(f"{folder}: {prefix} files do not have {N_DISTRICTS} distinct districts")
        missing = [c for c in columns if c not in df.columns]
        if missing or df[columns].isna().any().any() or (df[columns] < 0).any().any():
            sys.exit(f"{folder}: {prefix} files miss columns {missing} or have empty or negative values")
        return df.set_index("districtID")[columns]

    years = range(2001, FOREST_LAST_YEAR + 1)
    tree = read("hansen_forest", ["land_km2", "forest2000_km2"] + [f"loss_{y}" for y in years])
    prim = read("primary_palm", ["primary2001_km2"] + [f"ploss_{y}" for y in years[1:]])
    land = tree["land_km2"]
    if (land <= 0).any():
        sys.exit(f"{folder}: districts without land area")

    def share(start, losses, first_year):
        """Percent of land: area in first_year, then minus the cumulative loss of each later year."""
        cover = pd.DataFrame({first_year: start})
        cum = losses.cumsum(axis=1)
        for i, y in enumerate(range(first_year + 1, FOREST_LAST_YEAR + 1)):
            cover[y] = start - cum.iloc[:, i]
        if (cover < -1e-6).any().any() or (cover.sub(land, axis=0) > 1e-6).any().any():
            sys.exit(f"{folder}: forest area below zero or above land area")
        return (100 * cover.clip(lower=0).div(land, axis=0)).clip(upper=100).round(3)

    ids = pd.read_csv("gdp/gdp.csv", usecols=["districtID"])["districtID"]
    frames = []
    for indicator, start, losses, first in [
            ("tree_cover", tree["forest2000_km2"], tree[[f"loss_{y}" for y in years]], 2000),
            ("forest_primary", prim["primary2001_km2"], prim[[f"ploss_{y}" for y in years[1:]]], 2001)]:
        wide = share(start, losses, first).reindex(ids)
        frames.append(long_by_id(wide, indicator, FOREST_SOURCE[indicator]))
    return pd.concat(frames, ignore_index=True)


def ipm_components(path):
    """Goals 3, 4 and 5 from the BPS IPM tables (Web API, domain 0000).

    * life_expectancy (Goal 3): life expectancy at birth, years, from the SP2020 Long Form
      (var 2206, 2020 onwards). The older series (var 414) is not used: it is on another
      basis and 2.9 years lower on average in 2020-2024, so the two cannot be joined.
    * mean_schooling (Goal 4): mean years of schooling of people aged 25 and over (var 415).
    * expected_schooling (Goal 4): expected years of schooling at age 7 (var 417).
    * gender_schooling_ratio (Goal 5): mean years of schooling, female / male (var 459).
      BPS publishes 2016 only for provinces (FLAG_MISSING). A 0.00 for one sex is an empty
      cell, not a measurement (e.g. Cirebon 2010, female 0.00, male 6.36): FLAG_REMOVED.

    Rows with level "kabkota_kode_lama" (old codes of the 26 Papua districts split in 2022)
    are matched through `districtID_old` in gdp/gdp.csv. A value listed under both codes
    must be the same.
    """
    raw = pd.read_csv(path)
    raw = raw[raw["level"].isin(["kabkota", "kabkota_kode_lama"])
              & raw["var_id"].isin(list(IPM_VARS) + [RLS_BY_SEX_VAR])].dropna(subset=["value"])
    ids = pd.read_csv("gdp/gdp.csv", usecols=["districtID", "districtID_old"])
    old_to_new = dict(zip(ids["districtID_old"], ids["districtID"]))
    old = raw["level"] == "kabkota_kode_lama"
    unknown = sorted(set(raw.loc[old, "domain_id"]) - set(old_to_new)) + \
        sorted(set(raw.loc[~old, "domain_id"]) - set(ids["districtID"]))
    if unknown:
        sys.exit(f"{path}: domain_id not in gdp/gdp.csv (districtID or districtID_old): {unknown}")
    raw["districtID"] = raw["domain_id"].where(~old, raw["domain_id"].map(old_to_new)).astype(int)
    keys = ["districtID", "var_id", "jenis_kelamin", "year"]
    if (raw.groupby(keys)["value"].nunique() > 1).any():
        sys.exit(f"{path}: a Papua district has different values under its old and new code")
    raw = raw.drop_duplicates(keys)

    frames = []
    for var, (indicator, source) in IPM_VARS.items():
        part = raw[(raw["var_id"] == var) & (raw["jenis_kelamin"] == "total")]
        years = range(part["year"].min(), part["year"].max() + 1)
        wide = part.pivot(index="districtID", columns="year", values="value")
        frames.append(long_by_id(wide.reindex(index=ids["districtID"], columns=years), indicator, source))

    sex = raw[raw["var_id"] == RLS_BY_SEX_VAR].pivot_table(
        index=["districtID", "year"], columns="jenis_kelamin", values="value")
    female, male = sex["perempuan"], sex["laki-laki"]
    empty = (female == 0) | (male == 0)
    ratio = (female / male).mask(empty).unstack("year")
    years = range(sex.index.get_level_values("year").min(), sex.index.get_level_values("year").max() + 1)
    df = long_by_id(ratio.reindex(index=ids["districtID"], columns=years), "gender_schooling_ratio",
                    RLS_RATIO_SOURCE)
    removed = set(empty[empty].index)
    df.loc[[(d, y) in removed for d, y in zip(df["districtID"], df["year"])], "flag"] = FLAG_REMOVED
    frames.append(df)
    return pd.concat(frames, ignore_index=True)


def gini_key(label):
    """Name key of a district label in the provincial Gini tables, and whether it names a city.

    Labels come as 'Kab. Jembrana', 'Kabupaten Bogor', '3301 Kabupaten Cilacap',
    '7601 - Kabupaten Majene', 'Kota Bandung', 'TANAH LAUT' and so on.
    """
    s = re.sub(r"^\d+\s*(-\s*)?", "", str(label).lower().strip())
    city = bool(re.match(r"^(kota|kotamadya)\b", s))
    s = re.sub(r"^(kotamadya|kota|kabupaten|kab\.?|provinsi|prov\.?)\s*", "", s)
    s = re.sub(r"\badm(inistrasi)?\.?(?=\s|$)", "", s)
    return re.sub(r"[^a-z]", "", s), city


def gini_ratio(path):
    """Gini ratio of household expenditure per capita (Goal 10, supporting target 10.1).

    BPS publishes no district Gini in its national tables; each provincial office publishes
    one for its districts (GINI_TABLES). Not covered: Aceh and Gorontalo (no district table
    in the API), and South, Central and Highland Papua after 2023.

    * District names are matched within the province(s) of the table's domain, with
      GINI_ALIASES for short or old names; a label that matches no district must be the
      province row, else the script stops.
    * Two tables (Riau Islands, West Sulawesi) give March and September values: March is
      used, as in the other tables (Susenas March).
    * A district-year found in two tables must have the same value (within 0.001).
    * Values must lie between 0 and 1.
    """
    raw = pd.read_csv(path, dtype={"domain_prov": str})
    raw = raw[[(d, v) in GINI_TABLES for d, v in zip(raw["domain_prov"], raw["var_id"])]]
    missing_tables = GINI_TABLES - set(zip(raw["domain_prov"], raw["var_id"]))
    if missing_tables:
        sys.exit(f"{path}: tables missing: {sorted(missing_tables)}")
    raw = raw[raw["turvar_label"].fillna("").isin(GINI_CATEGORIES) & (raw["turtahun_label"] != "September")]
    ids = pd.read_csv("gdp/gdp.csv", usecols=["districtID", "district_bahasa", "provinceID", "province_bahasa"])
    lookup = {}
    for did, name, prov in zip(ids["districtID"], ids["district_bahasa"], ids["provinceID"]):
        k, city = gini_key(name)
        lookup.setdefault((prov, k), []).append((did, city))
    provinces = {gini_key(p)[0] for p in ids["province_bahasa"]} | {"diyogyakarta", "dkijakarta"}
    matched, unmatched = {}, []
    for dom, label in raw[["domain_prov", "vervar_label"]].drop_duplicates().itertuples(index=False):
        k, city = gini_key(label)
        if (dom, k) in GINI_ALIASES:
            matched[(dom, label)] = GINI_ALIASES[(dom, k)]
            continue
        cands = [c for p in GINI_DOMAIN_PROVINCES.get(dom, [int(dom[:2])]) for c in lookup.get((p, k), [])]
        if len(cands) > 1:  # a regency and a city of the same name
            cands = [c for c in cands if c[1] == city]
        if len(cands) == 1:
            matched[(dom, label)] = cands[0][0]
        elif not any(k.startswith(p) for p in provinces):
            unmatched.append((dom, label))
    if unmatched:
        sys.exit(f"{path}: labels that match no district (add them to GINI_ALIASES): {unmatched}")
    raw = raw.assign(districtID=[matched.get((d, l)) for d, l in zip(raw["domain_prov"], raw["vervar_label"])])
    raw = raw.dropna(subset=["districtID", "value"])
    raw = raw[raw["year"].isin(GINI_YEARS)].astype({"districtID": int})
    if raw.duplicated(["domain_prov", "var_id", "districtID", "year", "turtahun_label"]).any():
        sys.exit(f"{path}: a district appears twice in one table")
    raw = raw.assign(march=raw["turtahun_label"] == "Maret").sort_values("march", ascending=False)
    raw = raw.drop_duplicates(["domain_prov", "var_id", "districtID", "year"])  # March before annual
    spread = raw.groupby(["districtID", "year"])["value"].agg(lambda v: v.max() - v.min())
    if (spread > 0.001 + 1e-9).any():
        sys.exit(f"{path}: tables disagree for {list(spread[spread > 0.001 + 1e-9].index)}")
    raw = raw.drop_duplicates(["districtID", "year"])
    if not raw["value"].between(0, 1).all():
        sys.exit(f"{path}: Gini values outside 0-1")
    wide = raw.pivot(index="districtID", columns="year", values="value")
    return long_by_id(wide.reindex(index=ids["districtID"], columns=GINI_YEARS), "gini_ratio", GINI_SOURCE)


PM25_POPW_YEARS = list(range(1998, 2025))
PM25_POPW_SOURCE = "ACAG SatPM V6.GL.03 weighted by GHSL GHS-POP R2023A, Indonesia514 district sums"


def pm25_popw(path):
    """Annual mean PM2.5 weighted by population (micrograms per m3), SDG 11.6.2, 1998-2024.

    Each 0.01-degree PM2.5 cell counts with the GHS-POP population of the district that lives in
    it; see scripts/satellite/ghsl_district.py. The script stops unless every district has a value
    in every year and at least 99% of its population lies in cells with a PM2.5 value.
    """
    raw = pd.read_csv(path)
    if list(raw.columns) != ["districtID", "year", "pm25_popw", "pop_share_with_pm"]:
        sys.exit(f"{path}: expected the columns districtID, year, pm25_popw, pop_share_with_pm")
    if raw.duplicated(["districtID", "year"]).any() or sorted(raw["year"].unique()) != PM25_POPW_YEARS:
        sys.exit(f"{path}: expected one row per district and year {PM25_POPW_YEARS[0]}-{PM25_POPW_YEARS[-1]}")
    ids = pd.read_csv("gdp/gdp.csv", usecols=["districtID"])["districtID"]
    if set(raw["districtID"]) != set(ids) or len(raw) != len(ids) * len(PM25_POPW_YEARS):
        sys.exit(f"{path}: does not have the {N_DISTRICTS} districts in every year")
    if raw["pm25_popw"].isna().any() or (raw["pm25_popw"] <= 0).any() or (raw["pop_share_with_pm"] < 0.99).any():
        sys.exit(f"{path}: missing or non-positive values, or less than 99% of the population covered")
    wide = raw.pivot(index="districtID", columns="year", values="pm25_popw").reindex(ids)
    return long_by_id(wide.round(3), "air_pm25_popw", PM25_POPW_SOURCE)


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
    parser.add_argument("--gdp-file", required=True,
                        help="BPS GRDP by expenditure, constant 2010 prices (gdp_514_spending_real_long.csv)")
    parser.add_argument("--population-file", required=True,
                        help="BPS district population, SP2020 projection (penduduk_kabkota_sp2020_api.csv)")
    parser.add_argument("--rai-file", required=True,
                        help="Rural Access Index, Table A1 of Wahyuni et al. 2022 (rai_wahyuni2022_tableA1.csv)")
    parser.add_argument("--ipm-file", required=True,
                        help="BPS IPM and its components, Web API (ipm_komponen_kabkota_api.csv)")
    parser.add_argument("--gini-file", required=True,
                        help="Gini ratio by district, BPS provincial tables (gini_kabkota_bpsprov_api.csv)")
    parser.add_argument("--work-gender-housing-file", required=True,
                        help="BPS unemployment, women in DPRD, housing, IKG, LFPR and births by district "
                             "(kerja_gender_hunian_kabkota_api.csv)")
    parser.add_argument("--health-file", required=True,
                        help="BPS smoking, handwashing and SUPAS child mortality by district (kesehatan_kabkota_api.csv)")
    parser.add_argument("--household-file", required=True,
                        help="BPS drinking water, sanitation and electricity by district (air_sanitasi_listrik_kabkota_api.csv)")
    parser.add_argument("--podes-file", required=True,
                        help="percent of villages by district, Podes 2024 and 2025, from the BPS provincial "
                             "publications (podes_kabkota.csv)")
    parser.add_argument("--forest-dir", required=True,
                        help="folder with the 14 Google Earth Engine exports of Goal 15 "
                             "(hansen_forest_kabkota_island*.csv, primary_palm_kabkota_island*.csv)")
    parser.add_argument("--finance-file", required=True,
                        help="revenue, PAD and regional tax of district governments, DJPK and BPS "
                             "(keuangan_kabkota.csv)")
    parser.add_argument("--spending-file", required=True,
                        help="spending of district governments by function, DJPK (belanja_fungsi_kabkota.csv)")
    parser.add_argument("--stunting-file", required=True,
                        help="stunting prevalence by district, Kemenkes SSGI 2021, 2022, 2024 and SKI 2023 "
                             "(stunting_kabkota.csv)")
    parser.add_argument("--clean-cooking-file", required=True,
                        help="households cooking with clean fuel by district, BPS Statistik Kesejahteraan Rakyat "
                             "provincial publications 2017-2024 (kesra_masak_kabkota.csv)")
    parser.add_argument("--internet-file", required=True,
                        help="population aged 5+ using the internet by district, BPS Statistik Kesejahteraan "
                             "Rakyat provincial publications 2017-2024 (kesra_internet_kabkota.csv)")
    parser.add_argument("--health-insurance-file", required=True,
                        help="population with health insurance by district, BPS Statistik Kesejahteraan "
                             "Rakyat provincial publications 2017-2024 (kesra_jaminan_kesehatan_kabkota.csv)")
    parser.add_argument("--pm25-popw-file", required=True,
                        help="population-weighted PM2.5 by district and year, written by "
                             "scripts/satellite/ghsl_district.py (ghsl_kabkota_pm25_popw.csv)")
    parser.add_argument("--mangrove-file", required=True,
                        help="mangrove area by district, part and year from Global Mangrove Watch v4.1.12, "
                             "written by scripts/satellite/gmw_mangrove.py (mangrove_kabkota_gmw4112.csv)")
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
    # Tables that already carry a district code (Goal 1 spending, Goal 2 stunting, Goals 3 to 9 and 11 to 17), or matched
    # within their province (Goal 10).
    coded = [ipm_components(args.ipm_file), household_access(args.household_file),
             work_gender_housing(args.work_gender_housing_file), health_single_year(args.health_file),
             gini_ratio(args.gini_file), gdp_pc_growth(args.gdp_file, args.population_file), manufacturing_share(args.pdrb_sector_file),
             rural_access(args.rai_file), pm25(), podes_villages(args.podes_file),
             forest_cover(args.forest_dir), local_revenue(args.finance_file),
             essential_spending(args.spending_file), stunting(args.stunting_file),
             clean_cooking(args.clean_cooking_file), internet_use(args.internet_file),
             health_insurance(args.health_insurance_file),
             mangrove_extent(args.mangrove_file), pm25_popw(args.pm25_popw_file)]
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
    # gzip with a fixed time stamp, so that the same data give the same bytes (no change in git).
    out.to_csv("sdgs/sdgs.csv.gz", index=False, lineterminator="\n",
               compression={"method": "gzip", "compresslevel": 9, "mtime": 0})
    print(f"sdgs/sdgs.csv.gz: {len(out):,} rows; {out['districtID'].nunique()} districts, "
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
