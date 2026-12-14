# Changelog

All notable changes to the Indonesia514 data, maps and website. Versions are named by year and month (`vYYYY.MM`) and published as [GitHub releases](https://github.com/quarcs-lab/indonesia514/releases).

To keep using the files of one version after `main` changes, load them from its tag instead of `main`:

```python
REPO_URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/v2026.12"
```

## [Unreleased]

### Added

- **Atlas: different year per axis in the Compare scatter plot.** Each axis has its own year selector next to its indicator (e.g. spending on essential services in 2018 against poverty in 2024), to look at lags across districts. Both start at the Compare year; choosing another year for one axis switches to different years, and *Same year* or the Compare year selector switches back. The title, axis labels, tooltip, JPEG and link (`lag=1&yx=…&yy=…`) show both years, and the subtitle says how many years Y is after X. With the same year on both axes the view is as before.
- **SDGs Goal 1: spending on education, health and social protection as a percent of district government spending** (`essential_spending_share`, proxy for SDG 1.a.2), 2016–2018 and 2020–2024, with the wide file `sdgs/goal01_no_poverty/essential_spending_share.csv` (`belanjaesensial_<year>`): realised spending by function from the DJPK (Ministry of Finance) *Realisasi Belanja per Fungsi* files, checked against the DJPK LRA totals and BPS table 4.10. No district file for 2019. 158 values whose functions do not add up to the LRA total, whose 2023 total is implausible or whose share jumps in one year are removed (`implausible_removed`); the 104 values that DJPK estimated in 2021 are kept with the new flag `estimate`; DKI Jakarta is `not_applicable`. `sdgs/sdgs.csv.gz` now has 196,862 rows and 45 indicators. The atlas shows the indicator without a goal score, so the SDG index and goal scores are unchanged.
- **SDGs progress brief, December 2026** (`sdgs/reports/`): what was done, the goals and indicators available, limitations and proposed next steps, in English (`2026-12_progress_brief_en`) and Bahasa Indonesia (`2026-12_progress_brief_id`), each as Markdown and PDF.
- **SDGs Goals 12, 14, 16 and 17: every goal now has at least one indicator.** Ten indicators in `sdgs/sdgs.csv.gz` (now 192,750 rows), with wide files and a README in the new folders `sdgs/goal12_consumption/`, `sdgs/goal14_life_below_water/`, `sdgs/goal16_institutions/` and `sdgs/goal17_partnerships/`:
  - **Six more Podes indicators** (percent of villages, from the same 38 provincial BPS publications as the first seven): villages with waste processing or recycling (`village_waste_recycling`, proxy for SDG 12.5.1, 2024–2025), with a mass fight (`village_mass_fight`, Goal 16, 2024–2025), and, from Podes 2024 only, villages where most families have their waste collected (`village_waste_collected`, proxy for SDG 11.6.1, Goal 11), where most dump it into a river, lake, the sea or a drain (`village_waste_to_water`, Goal 14, target 14.1), with at least one crime (`village_crime`, Goal 16) and with a murder (`village_murder`, proxy for SDG 16.1.1). All 514 districts, no missing values. Four cells printed as "–" are corrected where other figures of the same publication prove the value, and one scanned West Papua table was typed from the page image; all are listed in `sdgs/PODES.md`.
  - **Goal 17: own-source revenue (`pad_share`) and regional tax (`local_tax_share`) as percents of district government revenue**, proxies for target 17.1 and SDG 17.1.2, 2015–2024: realised revenue from the DJPK (Ministry of Finance) Realisasi APBD files, and for 2023 (and ten districts missing from DJPK 2024) the BPS publication *Statistik Keuangan Pemerintah Kabupaten/Kota*, whose 2024 tables equal the DJPK shares. The six areas of DKI Jakarta have no budget of their own (`not_applicable`); a negative regional tax of West Kutai 2022 is flagged `implausible_removed`. `scripts/sdgs/build_sdgs.py` takes `--finance-file`.
  - The atlas shows all ten without a goal score (one or two years, or no value for DKI Jakarta), so the SDG index and goal scores are unchanged. The map tooltip now says why an indicator does not apply to a district (e.g. a DKI Jakarta area without a budget of its own). Licence rows added to `DATA_POLICY.md`.
- **SDGs Goal 15: primary forest and tree cover as percents of land area.** Two indicators in `sdgs/sdgs.csv.gz`, with wide files in the new folder `sdgs/goal15_life_on_land/`: primary forest (`forest_primary`, proxy for SDG 15.1.1, 2001–2025), the UMD primary humid tropical forest of 2001 (Turubanova et al. 2018) minus its yearly loss in Hansen Global Forest Change v1.13, and tree cover (`tree_cover`, supporting, 2000–2025), land with tree canopy of 30% or more in 2000 minus its yearly loss. All 514 districts, no missing values. District sums of pixel area on the 30 m Hansen grid, computed in Google Earth Engine by the new script `scripts/satellite/gee_forest_cover.py`. Both count gross loss only, so a value never rises. The folder README compares both with the official KLHK forest share by province (2023: KLHK 51.2%, primary forest 44.6%, tree cover 69.4%): primary forest is the closest (mean absolute difference 6.7 points) but too low in Java, Bali and Nusa Tenggara, where most forest is secondary. The atlas shows both, without a Goal 15 score or a place in the SDG index. Licences added to `DATA_POLICY.md`.
- **SDGs: seven indicators from the village potential census (Podes 2024 and 2025), and Goal 13.** Percents of villages (desa/kelurahan) by district from the district tables of the 38 provincial BPS publications *Statistik Potensi Desa Provinsi …*, editions 2024 (Podes 2024) and 2025 (Pemutakhiran Podes 2025): water pollution (`village_water_pollution`, Goal 6), cooking with clean fuel (`village_clean_cooking`, proxy for SDG 7.1.2), 4G/5G signal (`village_4g_signal`, proxy for SDG 9.c.1), air pollution and any pollution (`village_air_pollution`, `village_pollution`, Goal 11), and villages hit by a natural disaster and with an early warning system (`village_natural_disaster`, `village_early_warning`, in the new folder `sdgs/goal13_climate/`). The tables were read from the PDFs (OCR for four scanned publications) and checked against the printed totals; only the district values are in the repository. 60 values are missing where a table is not in the publication or its rows do not add up to the printed total (flag `not_in_source`). Source, processing, gaps and comparability in `sdgs/PODES.md`. `scripts/sdgs/build_sdgs.py` takes `--podes-file`. The atlas shows them without a goal score; the SDG index and goal scores are unchanged. `sdgs/sdgs.csv` is now 24.2 MiB, close to the 25 MiB limit of the validator.
- **Atlas: Compare tab and JPEG download.** The SDG atlas has a second tab with a scatter plot of any two of its measures (one dot per district, coloured by island group, national medians, OLS trend line and correlation), and for up to 4 chosen districts an SDG score profile and an indicator table. The map and the Compare charts can be downloaded as JPEG for slides (16:9, 4:3 or square) with a plain white background, title, legend and source line.
- **SDGs indicators (`sdgs/`), starting with Goal 1.** `sdgs/sdgs.csv` holds the indicators in long format (identifier columns + `year`, `indicator`, `value`, `source`, `flag`); `sdgs/indicators.csv` describes each indicator (goal, target, SDG code, names in English and Indonesian, unit, direction, source URL). First indicators: poverty headcount ratio P0 (SDG 1.2.1), poverty gap index P1 and poverty severity index P2 for all 514 districts, 2004–2026, from BPS (Susenas, March). The same values are also in wide format, one file per indicator in one folder per goal (`sdgs/goal01_no_poverty/poverty_p0.csv`, `poverty_p1.csv`, `poverty_p2.csv`: one row per district, columns `p0_2004` … `p0_2026`, with a README on sources and known issues). Built from the BPS tables with `scripts/sdgs/build_sdgs.py`. One impossible BPS value (P1 Sorong 2004 = 117.7, above P0) is removed and flagged.
- **SDGs Goal 2: prevalence of undernourishment (SDG 2.1.1).** Indicator `food_pou` in `sdgs/sdgs.csv` and the wide file `sdgs/goal02_zero_hunger/food_pou.csv` (`pou_2017` … `pou_2025`): share of the population whose food consumption is below the minimum dietary energy requirement, all 514 districts, 2017–2025, from BPS (Susenas). No missing values. `scripts/sdgs/build_sdgs.py` now also takes `--pou-dir` and stops if a percent value is outside 0–100.
- **SDGs: four indicators that BPS publishes for districts in one year only.** From the national BPS Web API tables (domain 0000), with wide files and documented in the Goal 3 and Goal 6 READMEs: under-five mortality (`under5_mortality`, SDG 3.2.1) and infant mortality (`infant_mortality`) from SUPAS 2025, tobacco use at age 15 and over (`smoking`, SDG 3.a.1, 2024), and the handwashing habit (`handwashing`, proxy for SDG 6.2.1(b), 2018). All 514 districts, no missing values. `scripts/sdgs/build_sdgs.py` takes `--health-file`. The atlas shows them without a goal score, with the year slider disabled; the SDG index and goal scores are unchanged. A search of the 38 provincial BPS domains found district tables for internet use, birth registration, immunisation, crime and waste in only 1–9 provinces each, too few to map.
- **SDGs: seven indicators for Goals 3, 5, 8 and 11 from the BPS district tables.** All from the national BPS Web API tables (domain 0000), each with a wide file in its goal folder and documented in the goal READMEs: births outside a health facility (`births_outside_facility`, proxy for SDG 3.1.2, 2018–2024) and first births before age 20 (`first_birth_before_20`, 2018–2025), Goal 3; women in the district parliament (`women_parliament`, SDG 5.5.1(b), 2010–2025 without 2016), the ratio of female to male labour force participation (`lfpr_ratio`, 2018–2025) and the gender inequality index (`gender_inequality_index`, IKG, 2018–2025), Goal 5; the open unemployment rate (`unemployment`, SDG 8.5.2, 2017–2025), Goal 8; and households with adequate housing (`adequate_housing`, SDG 11.1.1, 2020–2025), Goal 11. Old Papua codes (and, for var 464, North Kalimantan under East Kalimantan codes) fill the gaps of the current codes. Two impossible values of women in the DPRD (Metro City 2010 = 84%, Poso 2019 = 80%) are flagged `implausible_removed`. `scripts/sdgs/build_sdgs.py` takes `--work-gender-housing-file`. In the atlas, women in the DPRD joins the Goal 5 score (the SDG index stays 2017–2024; rank correlation with the previous index 0.95). The other six are shown without a goal score: five have too few years, and open unemployment is lower in poorer agrarian districts, so counted it would lift them in the index. `sdgs/sdgs.csv` now has 142,892 rows (23.5 MB); the `source` column of the new rows is short, the full BPS titles are in `sdgs/indicators.csv`.
- **SDGs Goals 6 and 7 from the BPS district tables.** Three indicators in `sdgs/sdgs.csv`, each with a wide file and a README in its goal folder: households with access to improved drinking water (`drinking_water`, proxy for SDG 6.1.1, 2020–2025) and to improved sanitation (`sanitation`, proxy for SDG 6.2.1, 2020–2025), `sdgs/goal06_water_sanitation/`; and households using electricity for lighting (`electricity`, proxy for SDG 7.1.1, 2021–2025), `sdgs/goal07_energy/`. All from the national BPS Web API tables (vars 2830, 2748, 2832, Susenas). In the electricity table the 26 Papua districts of the 2022 split are filled for 2021–2023 from their rows under the old codes. The 25 regencies named like a city of the same province (Bandung, Bekasi, Kupang, Solok, Sorong and others) repeat the city value in every year of that table; their 125 values are removed and flagged `implausible_removed`. Clean cooking (SDG 7.1.2) has no national district table and is not included. `scripts/sdgs/build_sdgs.py` takes `--household-file`. The atlas shows Goals 6 and 7 without a goal score and keeps them out of the SDG index, which is unchanged (2017–2024).
- **SDGs Goal 10: Gini ratio by district.** Indicator `gini_ratio` in `sdgs/sdgs.csv` and the wide file `sdgs/goal10_inequality/gini_ratio.csv` (`gini_2010` … `gini_2026`), a supporting indicator for target 10.1. BPS publishes district Gini only in the tables of its provincial offices; 33 of them are downloaded with the BPS Web API and matched to `districtID` by name within each province (`GINI_ALIASES` for short and old names). Coverage is 420–479 districts a year in 2018–2025 and lower before. Aceh and Gorontalo have no district table, and South, Central and Highland Papua end in 2023. The older East Kalimantan table (1996–2014) is left out because it has impossible values. `scripts/sdgs/build_sdgs.py` takes `--gini-file`. The atlas shows Goal 10 without a goal score and keeps it out of the SDG index, which is unchanged.
- **SDGs Goals 3, 4 and 5 from the BPS Human Development Index tables.** Four indicators in `sdgs/sdgs.csv`, each with a wide file and a README in its goal folder: life expectancy at birth on the SP2020 Long Form basis (`life_expectancy`, Goal 3, 2020–2026), mean years of schooling of people aged 25 and over (`mean_schooling`, Goal 4, 2010–2026), expected years of schooling at age 7 (`expected_schooling`, Goal 4, 2010–2026), and the ratio of female to male mean years of schooling (`gender_schooling_ratio`, Goal 5, 2010–2025; BPS publishes 2016 for provinces only). All from the BPS Web API; the old codes of the 26 Papua districts split in 2022 are matched through `districtID_old`. Eleven female values of 0.00 (empty cells) are flagged `implausible_removed`. The older life expectancy series is not joined to the Long Form series (2.9 years apart on average). `scripts/sdgs/build_sdgs.py` takes `--ipm-file`. The atlas adds Goals 4 and 5 to the SDG index (still 2017–2024) and shows Goal 3 without a goal score; for the Goal 5 ratio the best score is at parity. `mean_schooling` is the source of `mys/mys.csv`, which has two swapped 2015 values (Central and Southwest Sumba) and 67 values for years before a district existed (see the Goal 4 README).
- **SDGs Goal 8: growth of real GRDP per capita (SDG 8.1.1).** Indicator `gdp_pc_growth` in `sdgs/sdgs.csv` and the wide file `sdgs/goal08_work_growth/gdp_pc_growth.csv` (`gdppcg_2021` … `gdppcg_2025`), all 514 districts: GRDP at constant 2010 prices (same as `gdp/gdp.csv`) divided by the SP2020-based population projection, both from the BPS Web API; 2024–2025 flagged `preliminary`. `scripts/sdgs/build_sdgs.py` takes `--gdp-file` and `--population-file`. `gdp/gdp_pc.csv` is not used (Papua rows shifted, Jambi at current prices from 2016; see the Goal 8 README). The atlas shows Goal 8 without a goal score and keeps it out of the SDG index until the series is longer.
- **SDGs Goal 9: Rural Access Index (SDG 9.1.1).** Indicator `rural_access` in `sdgs/sdgs.csv` and the wide file `sdgs/goal09_industry/rural_access.csv` (`rai_2014`, `rai_2018`, `rai_2019`, `rai_2020`): share of the rural population within 2 km of an all-season national or provincial road, from Table A1 of Wahyuni et al. (2022), *Economies* 10(9): 229 (CC BY 4.0). New flag `not_applicable` for the 36 cities without rural population (no RAI, not 100); 72 printed zeros that are not measurements are flagged `implausible_removed` (see the Goal 9 README). `scripts/sdgs/build_sdgs.py` takes `--rai-file`; the validator accepts `not_applicable` and checks that missing-value flags have no value. The atlas shows the RAI and hatches districts where an indicator does not apply; the RAI is not part of the Goal 9 score or the SDG index (only 2014 and 2018–2020, it would make the index jump between 2020 and 2021).
- **SDGs Goals 9 and 11 from data already collected.** Two indicators in `sdgs/sdgs.csv`, each with a wide file and a README in its goal folder: manufacturing value added as a share of GRDP at constant 2010 prices (`manufacturing_share`, SDG 9.2.1, 2015–2025, `sdgs/goal09_industry/`), from the BPS GRDP-by-industry tables downloaded with the BPS Web API (2024–2025 flagged `preliminary`); and annual mean PM2.5 over each district (`air_pm25`, a proxy for SDG 11.6.2, 1998–2024, `sdgs/goal11_cities/`), from `pm25/`. `scripts/sdgs/build_sdgs.py` now also takes `--pdrb-sector-file`. The atlas shows the two new goals.
- **SDGs Atlas of Indonesia's 514 Districts (`atlas/sdgs/index.html`), online at https://quarcs-lab.github.io/indonesia514/atlas/sdgs/.** An interactive, self-contained page for the SDGs data: goal tiles in the official SDG colours, maps of each indicator (value or 0–100 score), goal scores and a provisional SDG index (2017–2025), district profiles, province summaries and rankings, in Bahasa Indonesia and English, with a light and a dark theme. Built from `sdgs/sdgs.csv` with `scripts/sdgs/build_atlas.py`; see `atlas/sdgs/README.md` for the scoring method. The website lists it as an app card.
- **`scripts/validate_repo.py` checks long files and SDGs:** a file with an `indicator` column must have one row per district, period and indicator; every indicator in `sdgs/sdgs.csv` must be listed in `sdgs/indicators.csv`, values must be numbers, a missing value must carry a flag, and the wide SDGs files must hold the same values as `sdgs/sdgs.csv`.

- **`DATA_POLICY.md`**: where data is stored (GitHub for files up to 25 MB, Zenodo for large or complete files), what may be published, a licence table per source, and what every dataset README must document.
- **`ROADMAP.md`**: plan for 2027: data collection (nighttime lights, air pollution, emissions, land cover, SDGs indicators), the GeoExplorer and reports, with timeline, methods and task division.
- **Satellite Climate, Vegetation, Fire, Air Quality, and Licensed Atmospheric Emissions Panels** (`temperature/`, `rainfall/`, `ndvievi/`, `fire/`, `pm25/`, `edgar_ap/`, `edgar_ch4/`, `edgar_n2o/`, `edgar_co2bio/`), prepared by Favio Sergio Leiva Cárdenas: harmonized 514-district monthly and annual panels (`.csv.gz`, all <= 25 MB), processing scripts in `scripts/satellite/`, bilingual (EN/ID) variable dictionaries, per-product `README.md`, `LICENSE.md`, and `CITATION.bib`. IEA-EDGAR fossil CO2 and GWP100 remain excluded from public distribution pending IEA CC BY-NC-ND 4.0 clearance.

### Changed

- **`sdgs/sdgs.csv` is now `sdgs/sdgs.csv.gz` (gzip-compressed).** Same rows and columns, byte for byte once unzipped; 1.5 MB instead of 24.2 MiB, which had come close to the 25 MiB limit for data files. `pd.read_csv` reads it directly: change `sdgs/sdgs.csv` to `sdgs/sdgs.csv.gz` in URLs and code. The wide files per indicator in the goal folders stay uncompressed. `build_sdgs.py` writes it with a fixed gzip time stamp, so a rebuild with the same data gives the same bytes; `build_atlas.py` and the validator read it.
- **Monthly NTL panel is now the core file (27 MB → 9 MB).** `ntl/viirs-like_monthly_district_panel_1992_2024.csv.gz` was above the 25 MB limit in `DATA_POLICY.md`. It keeps the same name and rows (514 districts × 393 months), with 24 of the 65 columns: the identifiers, `polygon_id`, `month_year`, the raw aggregates (`mean`, `median`, `sd`, `sum`, `count`, `min`, `max`) and `log_sum`, `log_sum_sa_common`, `log_sum_sa_regime`. Values are unchanged. New column `modelled` is `True` for April 1992 to March 2012, when values are reconstructed from DMSP rather than observed by VIIRS. The smoothed series (HP, Kalman, rolling median, Epanechnikov and their `_valid` flags) are dropped from GitHub; the full file will go to Zenodo and is available at tag `v2026.12` until then. Built with `scripts/ntl/make_monthly_core.py`.
- **`scripts/validate_repo.py`** now fails if a data file is larger than 25 MB.
- **`sdgs/goal09_industry/README.md`** links the CC BY 4.0 licence of the Rural Access Index and lists the changes made to the published table, as the licence asks.

### Fixed

- **Atlas, Compare tab: the year notes.** When the selected year had no data, the scatter plot and the SDG score profile moved to a later year (for example 2014 for the Rural Access Index and 2017 for the SDG index when 2007 was selected) but still said they used the latest earlier year. Each card now says which year it shows and why: the latest earlier year with data, or the first year with data when there is none before. The indicator table says that an indicator is empty when it has no value up to the selected year.
- **District 9103 is now named Teluk Wondama.** The English `district` column called it Teluk Bintuni, the same name as 9104, in every data CSV and every map file. `district_bahasa`, `nameID`, the IDs and the geometry were already correct, so merges on `districtID` are not affected; labels in tables, charts and maps were. Code that selects 9103 or 9104 by the English name needs updating.
- **`scripts/validate_repo.py`** now fails if a district code has more than one name, or if two districts share a name (`district` and `district_bahasa`).

## [v2026.12] - 2026-12-06

This version renames map files and columns. Code written for the earlier files needs the changes listed in [Migrating from earlier files](#migrating-from-earlier-files).

### Added

- **Nighttime lights (`ntl/`)**, prepared by Bimo ([@Arvibim](https://github.com/Arvibim)): annual LACC-based NTL (1992–2022) and a monthly VIIRS-like panel (1992–2024, `.csv.gz`) for all 514 districts. Both are panel data: one row per district and period.
- **Mean years of schooling (`mys/mys.csv`)**, 2010–2018, recoded to current district codes. The data was previously in `maps/Indonesia514mys.gpkg`.
- **Data dictionary** in English and Bahasa Indonesia, on the website and in the README.
- **`maps/README.md`**, describing every map file and when to use it.
- **EDA summary and figures** in `gdp/README.md` (2015 vs 2025).
- **Automatic checks.** `scripts/validate_repo.py` runs on every pull request (GitHub Actions). It checks IDs, names and values in the CSVs; schema, IDs and geometry in the maps; and links, translations and code examples on the website.

### Changed

- **Current district codes in every file.** All data and maps use BPS codes after the 2022 Papua split: 514 districts in 38 provinces. `districtID_old` in the CSVs keeps the code before the split for joining older data.
- **One English schema for maps and CSVs.** `district`, `province` and `island` hold English names in every file. The official Indonesian names are in `district_bahasa`, `province_bahasa` and `island_bahasa` (CSVs). `districtID`, `provinceID` and `islandID` are integers.
- **Every CSV starts with the same identifier columns:** `districtID, district, provinceID, province, islandID, island, district_bahasa, province_bahasa, island_bahasa, districtID_old, nameID`.
- **Map files renamed** (see the table below).
- **`gdp/gdp_pc.csv` stores numbers.** Values were text with a comma (`"18,061"`); they are now numbers in million IDR (`18.061`).
- **Riau Islands** (province 21, 7 districts): `islandID` changed from 2 to 1, matching its island group, Sumatera.
- **Website:** dataset cards show the full coverage (GDP, GFCF and government spending 2010–2025) and describe the actual data instead of "sample data".

### Fixed

- `provinceID` of districts 9111 and 9112 (now 91, Papua Barat) and 9202 and 9203 (now 92, Papua Barat Daya) in the data CSVs.
- 45 invalid polygons in the Shapefiles. All map geometries are now valid, 2D and in EPSG:4326.
- Website code examples: example 1 failed in Google Colab because of an old column name, and example 2 merged only 488 of the 514 districts.

### Removed

- Map files with pre-2022 codes or duplicate formats: the previous `mapIndonesia514.geojson`, `.gpkg` and `.zip`, `mapIndonesia514-opt.geojson`, `mapIndonesia514points.gpkg`, `mapIndonesia514tp.*` and `Indonesia514mys.gpkg`. They remain available at the tag [`legacy-maps-2026`](https://github.com/quarcs-lab/indonesia514/tree/legacy-maps-2026/maps).
- The `fid` row-number column in CSVs and maps.

### Migrating from earlier files

**Map files**

| Before | Now |
| --- | --- |
| `maps/mapIndonesia514_new.geojson`, `.gpkg` | `maps/mapIndonesia514.geojson`, `.gpkg` |
| `maps/mapIndonesia514_new.zip` | `maps/mapIndonesia514_shp.zip` |
| `maps/mapIndonesia514_new_tp.*`, `maps/mapIndonesia514tp.*` | `maps/mapIndonesia514_thiessen.geojson`, `.gpkg`, `_thiessen_shp.zip` |
| `maps/mapIndonesia514_new_points.*`, `maps/mapIndonesia514points.gpkg` | `maps/mapIndonesia514_points.geojson`, `.gpkg` |
| `maps/Indonesia514mys.gpkg` | `mys/mys.csv` (join it to a map on `districtID`) |

Note that `maps/mapIndonesia514.geojson` existed before with **pre-2022 codes**. The same name now holds the boundaries with current codes.

**Columns**

| Before | Now |
| --- | --- |
| `district_en`, `province_en`, `island_en` (CSVs) | `district`, `province`, `island` |
| `district`, `province`, `island` in the maps (Indonesian names) | the same columns, now with English names |
| `district_en`, `distr_t_en` (maps) | removed; use `district` |
| `province`, `island` in `gs/gs.csv` (Indonesian names) | `province_bahasa`, `island_bahasa` |
| `fid` | removed |
| IDs stored as text in the maps (`"1101"`) | integers (`1101`) |

**Merging a map with a CSV:** keep only `districtID` and `geometry` from the map, so the name columns are not duplicated:

```python
import geopandas as gpd
import pandas as pd

REPO_URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/main"
gdf = gpd.read_file(f"{REPO_URL}/maps/mapIndonesia514.geojson")
gdp = pd.read_csv(f"{REPO_URL}/gdp/gdp.csv")
gdf = gdf[["districtID", "geometry"]].merge(gdp, on="districtID")
```

## Before v2026.12

The repository was developed without releases from April to October 2026:

- **April 2026:** website, GDP, GFCF and government spending data, and the first district maps.
- **June 2026:** GDP, GFCF and government spending extended to 2010–2025 with updated district IDs, GFCF and government spending shares of GDP, GDP per capita, Thiessen and point maps, and the EDA and ESDA notebooks.

[Unreleased]: https://github.com/quarcs-lab/indonesia514/compare/v2026.12...HEAD
[v2026.12]: https://github.com/quarcs-lab/indonesia514/releases/tag/v2026.12
