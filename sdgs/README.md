# Sustainable Development Goals (SDGs) indicators

District-level indicators for the 17 Sustainable Development Goals (*Tujuan Pembangunan Berkelanjutan*, TPB) for the 514 districts. Goals are added as their district data is collected (see [`ROADMAP.md`](../ROADMAP.md), section 5). Thirteen indicators, marked *Podes*, are percents of villages from the village potential census; they are described in [`PODES.md`](PODES.md). The two Goal 15 indicators are computed from satellite forest maps in Google Earth Engine; see [`goal15_life_on_land/`](goal15_life_on_land/README.md). All 17 goals now have at least one indicator.

## Folder layout

```
sdgs/
  sdgs.csv.gz           all goals, long format, gzip-compressed (main file, used by the atlas)
  indicators.csv        one row per indicator, all goals
  README.md             this file: format, flags, how to use
  PODES.md              source and processing of the thirteen indicators from the village potential census (Podes)
  reports/              progress briefs for the team, in English (_en) and Bahasa Indonesia (_id), Markdown and PDF
  goal01_no_poverty/    one folder per goal: wide files and a README with sources and known issues
  ...
```

## Goals

| Goal | Folder | Indicators | Years |
| --- | --- | --- | --- |
| 1 No poverty | [`goal01_no_poverty/`](goal01_no_poverty/README.md) | Poverty P0 (SDG 1.2.1), P1, P2; spending on education, health and social protection as a percent of district government spending, DJPK (proxy for SDG 1.a.2) | 2004–2026; 2016–2024 without 2019 |
| 2 Zero hunger | [`goal02_zero_hunger/`](goal02_zero_hunger/README.md) | Prevalence of undernourishment (SDG 2.1.1); prevalence of stunting among children under five (SDG 2.2.1, Kemenkes surveys) | 2017–2025; 2021–2024 |
| 3 Good health and well-being | [`goal03_health/`](goal03_health/README.md) | Life expectancy at birth, SP2020 Long Form (supporting); births outside a health facility (proxy for SDG 3.1.2); first birth before age 20 (supporting); under-five (SDG 3.2.1) and infant mortality, SUPAS 2025; tobacco use (SDG 3.a.1); population with health insurance (proxy for SDG 3.8) | 2020–2026; 2018–2024; 2018–2025; 2025; 2024; 2017–2024 |
| 4 Quality education | [`goal04_education/`](goal04_education/README.md) | Mean years of schooling, age 25+; expected years of schooling, age 7 (supporting) | 2010–2026 |
| 5 Gender equality | [`goal05_gender/`](goal05_gender/README.md) | Women in the district parliament (SDG 5.5.1(b)); ratio of female to male mean years of schooling (supporting); ratio of female to male labour force participation and gender inequality index IKG (supporting) | 2010–2025, without 2016; 2018–2025 |
| 6 Clean water and sanitation | [`goal06_water_sanitation/`](goal06_water_sanitation/README.md) | Households with improved drinking water (proxy for SDG 6.1.1); with improved sanitation (proxy for SDG 6.2.1); handwashing habit (proxy for SDG 6.2.1(b)); villages with water pollution, Podes (supporting) | 2020–2025; 2018; 2024–2025 |
| 7 Affordable and clean energy | [`goal07_energy/`](goal07_energy/README.md) | Households using electricity for lighting (proxy for SDG 7.1.1; no values for 25 regencies named like a city); households cooking with clean fuel, BPS provincial Kesra publications (proxy for SDG 7.1.2; no values for West Java 2017–2020 and some other province-years); villages where most families cook with clean fuel, Podes (proxy for SDG 7.1.2) | 2021–2025; 2017–2024; 2024–2025 |
| 8 Decent work and economic growth | [`goal08_work_growth/`](goal08_work_growth/README.md) | Growth of real GRDP per capita (SDG 8.1.1); open unemployment rate (SDG 8.5.2) | 2021–2025; 2017–2025 |
| 9 Industry, innovation and infrastructure | [`goal09_industry/`](goal09_industry/README.md) | Rural Access Index (SDG 9.1.1); manufacturing share of GRDP (SDG 9.2.1); villages with a 4G/5G signal, Podes (proxy for SDG 9.c.1) | 2014, 2018–2020; 2015–2025; 2024–2025 |
| 10 Reduced inequalities | [`goal10_inequality/`](goal10_inequality/README.md) | Gini ratio of expenditure per capita, from the BPS provincial offices (supporting; no values for Aceh and Gorontalo) | 2010–2026 |
| 11 Sustainable cities and communities | [`goal11_cities/`](goal11_cities/README.md) | Households with adequate housing (SDG 11.1.1, national 11.1.1.(a)); annual mean PM2.5 weighted by population (SDG 11.6.2) and as district area mean; villages with air pollution and with any pollution, Podes (supporting); villages with waste collection, Podes (proxy for SDG 11.6.1) | 2020–2025; 1998–2024 (both PM2.5); 2024–2025; 2024 |
| 12 Responsible consumption and production | [`goal12_consumption/`](goal12_consumption/README.md) | Villages with waste processing or recycling, Podes (proxy for SDG 12.5.1) | 2024–2025 |
| 13 Climate action | [`goal13_climate/`](goal13_climate/README.md) | Villages hit by a natural disaster and villages with a disaster early warning system, Podes (supporting, target 13.1) | 2024–2025 |
| 14 Life below water | [`goal14_life_below_water/`](goal14_life_below_water/README.md) | Villages where most families dump waste into water, Podes (supporting, target 14.1); mangrove area and its change since 2000, Global Mangrove Watch (target 14.2; part of SDG 6.6.1) | 2024; 1985–2025 and 2000–2025 |
| 15 Life on land | [`goal15_life_on_land/`](goal15_life_on_land/README.md) | Primary forest as a percent of land area, satellite (proxy for SDG 15.1.1; below the official KLHK figure); tree cover as a percent of land area (supporting; tree cover is not forest) | 2001–2025; 2000–2025 |
| 16 Peace, justice and strong institutions | [`goal16_institutions/`](goal16_institutions/README.md) | Villages with crime and with a murder (proxy for SDG 16.1.1), Podes; villages with a mass fight, Podes (supporting, target 16.1) | 2024; 2024–2025 |
| 17 Partnerships for the goals | [`goal17_partnerships/`](goal17_partnerships/README.md) | Own-source revenue (PAD) and regional tax as a percent of district government revenue, DJPK and BPS (proxies for target 17.1 and SDG 17.1.2; not for the six areas of DKI Jakarta); population aged 5+ using the internet, BPS provincial Kesra publications (proxy for SDG 17.8.1; no values for Central Java 2017–2018 and some other province-years) | 2015–2024; 2017–2024 |

## Files

| File | Content |
| --- | --- |
| `sdgs.csv.gz` | All indicators in **long format**, gzip-compressed CSV (until December 2026 the uncompressed `sdgs.csv`): one row per district, year and indicator (now 247,234 rows: 514 districts × 23 years × 3 poverty indicators, plus 514 × 8 years of spending on essential services, 9 years of undernourishment, 4 years of stunting, 7 years of life expectancy, 7 years of births outside a health facility, 8 years of first births before 20, 1 year each of under-five and infant mortality, tobacco use and handwashing, 17 years each of mean and expected schooling, 16 years each of the female/male schooling ratio and of women in the DPRD, 8 years each of the female/male labour force participation ratio and the IKG, 6 years each of improved drinking water and sanitation, 5 years of electric lighting, 5 years of GRDP per capita growth, 9 years of open unemployment, 4 years of the Rural Access Index, 11 years of manufacturing share, 17 years of the Gini ratio, 6 years of adequate housing, 27 years each of population-weighted and area-mean PM2.5, 2 years (2024, 2025) each of nine Podes indicators and 1 year (2024) each of four, 25 years of primary forest, 26 years of tree cover, 41 years of mangrove area and 26 years of mangrove change, and 10 years each of the PAD and regional tax shares). Each indicator covers only the years its source publishes |
| `indicators.csv` | One row per indicator: code, short code, goal, target, SDG code, English and Indonesian names, unit, direction, source and source URL, years |
| `goalNN_*/<indicator>.csv` | The same values in **wide format**, one file per indicator in the folder of its goal: 514 rows, one column per year (`<short_code>_<year>`, e.g. `p0_2004`), like `gdp/gdp.csv`. Generated from `sdgs.csv.gz`; no flags |

### Columns of `sdgs.csv.gz`

The file starts with the standard identifier columns (`districtID` … `nameID`, see the data dictionary in the main [`README.md`](../README.md)), followed by:

| Column | Description |
| --- | --- |
| `year` | Year of the value |
| `indicator` | Indicator code, described in `indicators.csv` (e.g. `poverty_p0`) |
| `value` | The value, in the unit given in `indicators.csv` (`percent`, `percent_change`, `index`, `years`, `ratio`, `ug/m3` or `per_1000_live_births`). Empty when there is no value |
| `source` | Short name of the source (e.g. `BPS`) |
| `flag` | Empty for a normal value. `not_in_source`: the source table has no value (mostly districts not yet formed). `implausible_removed`: the source value is impossible and was removed (see the goal README). `not_applicable`: the indicator is not defined for this district (e.g. the Rural Access Index for a city without rural population); not the same as missing data. `preliminary`: the value is kept but is a BPS preliminary figure (*angka sementara*). `estimate`: the value is kept but was estimated by the source rather than reported (so far the 2021 spending of 104 districts, Goal 1, and the 2024 stunting values of 106 districts that are small area estimates, Goal 2) |

**Which file to use.** `sdgs.csv.gz` is the main file: all indicators in one table, with flags, and the source of the [SDG atlas](../atlas/sdgs/README.md). It is a gzip-compressed CSV (2.2 MB instead of 34 MB): `pd.read_csv` reads it directly, and any unzip tool gives the plain CSV. The wide files are uncompressed copies for spreadsheets, for viewing on GitHub and for merging with the other wide files in this repository. Both are written by [`scripts/sdgs/build_sdgs.py`](../scripts/sdgs/build_sdgs.py), and the validator checks that they hold the same values.

## How to use

```python
import pandas as pd

URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/main"
sdgs = pd.read_csv(f"{URL}/sdgs/sdgs.csv.gz")
indicators = pd.read_csv(f"{URL}/sdgs/indicators.csv")

# One column per indicator (wide), for one year
p = (sdgs[sdgs["year"] == 2025]
     .pivot_table(index="districtID", columns="indicator", values="value")
     .reset_index())

# Next to GDP per capita (wide file: one column per year)
gdp_pc = pd.read_csv(f"{URL}/gdp/gdp_pc.csv")[["districtID", "grdp_pc_2024"]]
df = p.merge(gdp_pc, on="districtID")

# Or the wide file of one indicator: one row per district, one column per year
p0 = pd.read_csv(f"{URL}/sdgs/goal01_no_poverty/poverty_p0.csv")
```
