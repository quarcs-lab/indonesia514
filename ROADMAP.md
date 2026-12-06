# Indonesia514 Data Roadmap 2027

**Status:** draft for discussion, December 2026. Dates, leads and indicator lists are proposals to be confirmed by the team.

This roadmap describes what data Indonesia514 plans to collect in 2027, in which order, and how. It covers three streams:

1. **Nighttime lights (NTL):** complete and document the existing series and add official products.
2. **Other satellite data:** air pollution, emissions and land cover, aggregated to the 514 districts.
3. **SDGs indicators:** district-level indicators for the 17 Sustainable Development Goals, mainly from BPS (Statistics Indonesia).

Every dataset follows [`DATA_POLICY.md`](DATA_POLICY.md) for storage, licences and documentation. Changes are recorded in [`CHANGELOG.md`](CHANGELOG.md).

---

## 1. Goals

- Build a **district panel** (514 districts, current BPS codes) that links economic data (GDP, investment, government spending) with environmental, satellite and SDGs data.
- Keep every file **open, documented and reproducible**: source, licence, version and processing script for each dataset.
- Make the data **easy to use**: analysis-ready CSVs that load in Google Colab, and maps, Moran's I and LISA maps on the website.

## 2. Timeline

| Phase | Period (proposed) | Main outputs |
| --- | --- | --- |
| **0. Foundation** | Dec 2026 – Jan 2027 | Shared workflow and templates; indicator inventory; tools ready (see section 6) |
| **1. NTL and SDGs pilot** | Feb – Mar 2027 | NTL complete and documented; SDGs pilot for Goals 1, 4 and 8 |
| **2. Air pollution, emissions, SDGs expansion** | Apr – Jun 2027 | PM2.5, NO₂, SO₂ and emissions panels; SDGs Goals 3, 6, 7, 10 and 11 |
| **3. Land cover and remaining SDGs** | Jul – Sep 2027 | Land cover shares and forest change; remaining SDGs goals with district data |
| **4. Integration and publication** | Oct – Dec 2027 | Website maps, Moran and LISA; SDGs coverage matrix; release `v2027.12` with Zenodo DOIs; data paper draft |

Each phase ends with a GitHub release (`vYYYY.MM`) and a short announcement.

## 3. Stream 1: Nighttime lights

**Already in the repository** (release `v2026.12`):

| File | Product | Period | Licence |
| --- | --- | --- | --- |
| `ntl/viirs-like_monthly_district_panel_1992_2024.csv.gz` | Monthly VIIRS-like NTL (Cheng et al., 2026) | 1992-04 – 2024-12 | CC BY 4.0 |
| `ntl/global_nighttime_light_dataset_district_1992_2022.csv` | Annual LACC NTL (Tang et al., 2025) | 1992 – 2022 | CC0 1.0 |

**To do in Phase 1:**

- Document the processing: the source version used, the boundary file behind `polygon_id`, and the processing script.
- Add a flag column marking monthly values before April 2012 as **modelled** (reconstructed from DMSP), not observed.
- Follow the 25 MB rule: keep the core columns of the monthly panel on GitHub and move the full file to Zenodo.
- Add an **annual official product** downloaded by the team.
- Consider extending the monthly series to 2025 (the source now has version 4, 1992–2025).

**Candidate products** (licence and coverage to be verified on each data record):

| Product | Provider | Frequency | Period |
| --- | --- | --- | --- |
| VIIRS Nighttime Lights (VNL) | Earth Observation Group (EOG) | Annual and monthly | 2012 – present |
| Black Marble (VNP46A3 monthly, VNP46A4 annual) | NASA | Monthly, annual | 2012 – present |
| DMSP-OLS stable lights | NOAA / EOG | Annual | 1992 – 2013 |
| Harmonised DMSP–VIIRS series | Li et al. (2020) and later updates | Annual | 1992 – recent |

**District statistics:** sum of lights, mean radiance, lit area (pixels above a threshold), and log of the sum.

## 4. Stream 2: Air pollution, emissions and land cover

All products are aggregated to the 514 district polygons with the same method (section 6). Candidate products below; licence, resolution and period must be verified on each data record before use.

### 4.1 Air pollution

| Indicator | Candidate products | Period | District statistic |
| --- | --- | --- | --- |
| PM2.5 concentration | Global satellite-derived PM2.5 (Atmospheric Composition Analysis Group, Washington University) | Annual / monthly, about 2000 – recent | **Population-weighted** mean (exposure) and area mean |
| NO₂, SO₂, CO, O₃, HCHO columns | Sentinel-5P TROPOMI (ESA/Copernicus) | 2018 – present | Area mean, monthly and annual |
| NO₂, SO₂ (longer series) | OMI (NASA Aura) | 2004 – present | Area mean, annual |
| Aerosol optical depth | MODIS MAIAC (MCD19A2) | 2000 – present | Area mean, annual |

Population-weighted PM2.5 also feeds SDG indicator 11.6.2.

### 4.2 Emissions

| Indicator | Candidate products | District statistic |
| --- | --- | --- |
| CO₂, CH₄ and air-pollutant emissions by sector | EDGAR (European Commission JRC), gridded | Sum (tonnes per year), and per capita |
| Fossil-fuel CO₂ | ODIAC | Sum per year |
| Fire emissions | GFED | Sum per year |

Gridded emissions are model estimates (national inventories distributed by proxies). Each README must say so.

### 4.3 Land cover and land use

| Indicator | Candidate products | Period | District statistic |
| --- | --- | --- | --- |
| Land cover classes (10 m) | ESA WorldCover; Google Dynamic World | 2020 – 2021; 2015 – present | Share of land area by class (%) |
| Long land cover series | ESA CCI / Copernicus C3S Land Cover; MODIS MCD12Q1 | 1992 – recent; 2001 – recent | Share of land area by class (%) |
| Forest cover and loss | Hansen Global Forest Change | 2000 – present | Forest share (%), annual loss (ha) |
| Indonesia-specific land cover | MapBiomas Indonesia; KLHK land cover | To verify | Share by class; check licence and access first |

Forest share feeds SDG indicator 15.1.1. Shares are computed in an equal-area projection.

### 4.4 Supporting layers (needed for the methods above)

| Layer | Use | Candidate products |
| --- | --- | --- |
| Population grid | Population weights, per capita values | WorldPop; GHSL population |
| Built-up area | Urbanisation, lit-area checks | GHSL built-up |

## 5. Stream 3: SDGs indicators

**Main source:** BPS. Download through the BPS Web API where tables are available, otherwise from BPS publications. Other official sources are noted where BPS has no district data.

**Phase 0 inventory.** For each of the 17 goals, list the national SDGs (TPB) indicators that are available **at district level**, with the source table, years and unit. Use the official indicator codes from the Indonesian SDGs metadata (Bappenas). Many indicators exist only at national or provincial level; the inventory records this instead of filling gaps.

**First guess of candidate district indicators** (codes are global SDG codes; availability to be confirmed in Phase 0):

| Goal | Candidate district indicators | Likely source | Phase |
| --- | --- | --- | --- |
| 1 No poverty | Poverty rate (1.2.1), poverty depth and severity | BPS (Susenas) | 1 |
| 2 Zero hunger | Stunting prevalence (2.2.1); food security index | Ministry of Health (SSGI); Bapanas (IKP) | 2 |
| 3 Good health | Immunisation coverage (3.b.1); life expectancy | BPS; Ministry of Health | 2 |
| 4 Quality education | School participation (APK/APM); mean and expected years of schooling | BPS | 1 |
| 5 Gender equality | Women's share of seats in local parliaments (5.5.1) | BPS / KPU | 3 |
| 6 Clean water and sanitation | Access to safe drinking water (6.1.1) and sanitation (6.2.1) | BPS (Susenas) | 2 |
| 7 Energy | Households with electricity (7.1.1) | BPS (Susenas) | 2 |
| 8 Decent work and growth | Real GDP per capita growth (8.1.1); open unemployment rate (8.5.2) | BPS | 1 |
| 9 Industry and infrastructure | Manufacturing share of GDP (9.2.1) | BPS (GDP by sector) | 3 |
| 10 Reduced inequalities | Gini ratio; expenditure growth of the bottom 40% (10.1.1) | BPS (Susenas) | 2 |
| 11 Sustainable cities | Annual mean PM2.5, population weighted (11.6.2) | Satellite (Stream 2) | 2 |
| 12 Responsible consumption | Few district indicators expected | To verify | 3 |
| 13 Climate action | Deaths, missing and affected people from disasters (13.1.1) | BNPB (DIBI) | 3 |
| 14 Life below water | Few district indicators expected | To verify | 3 |
| 15 Life on land | Forest area share (15.1.1) | Satellite (Stream 2) | 3 |
| 16 Peace and justice | Birth registration of children under 5 (16.9.1) | BPS (Susenas) | 3 |
| 17 Partnerships | Internet use (17.8.1); own-source revenue share | BPS (Susenas); Ministry of Finance (DJPK) | 3 |

**Data format.** SDGs data is stored in long format so that many indicators fit one file:

```
sdgs/
  indicators.csv   # one row per indicator: code, goal, target, name_en, name_id, unit,
                   #   direction (higher is better / worse), source, frequency, notes
  sdgs.csv         # standard identifier columns + year, indicator, value, source, flag
  README.md
```

`flag` marks preliminary values (*angka sementara*) and estimates. Missing values stay missing.

**District codes over time.** Data published before the 2022 Papua split uses older codes. Match them with `districtID_old` and record how split districts were handled.

## 6. Common methods

**Boundaries.** Every satellite product is aggregated with the repository's own polygons (`maps/mapIndonesia514.gpkg`), uploaded once as a shared Google Earth Engine asset. Using one boundary file avoids coding errors like the Mempawah case in the first NTL submission.

**Zonal statistics.**

| Data type | Statistic |
| --- | --- |
| Intensity (NTL, pollutant concentration) | Area mean; sum where meaningful (NTL) |
| Exposure (PM2.5) | Population-weighted mean using a population grid |
| Totals (emissions) | Sum of grid cells, split by area share at district borders |
| Categories (land cover) | Share of land area by class, in an equal-area projection |

**Small districts.** Many cities (*kota*) cover only a few pixels of 1 km products. Report the number of pixels (`count`) and avoid products coarser than about 10 km at district level.

**Scripts.** Processing scripts and notebooks go in `scripts/<topic>/` so every file can be rebuilt. API keys (for example the BPS Web API key) are read from environment variables such as `BPS_API_KEY` and are never written into code or committed.

**Output.** Panel CSVs with the standard identifier columns, then `year` or `month_year`, then the indicator columns (see `DATA_POLICY.md`).

## 7. Phase 0 tasks

| Task | Output |
| --- | --- |
| Indicator inventory for SDGs | Availability table: indicator × level × years × source |
| Licence check for each candidate satellite product | Rows in the licence table of `DATA_POLICY.md` |
| Extend the validator for long SDGs files | Unique (`districtID`, `year`, `indicator`) rows; indicator codes listed in `indicators.csv` |
| Shared boundary asset in Google Earth Engine | One asset from `maps/mapIndonesia514.gpkg` |
| Zenodo account and GitHub–Zenodo integration | Decided owner (lab or coordinator); DOI for each release |
| BPS Web API access | Key stored as an environment variable on each machine that runs downloads |
| Simplified boundaries for the website | TopoJSON of about 1–3 MB for interactive maps |
| Templates | Dataset README template, data collection sheet, pull request checklist |

## 8. How to contribute a dataset

1. Pick a dataset from this roadmap and tell the team in Discord, so work is not duplicated.
2. Fork the repository, create a branch, and add the files in a topic folder (`ntl/`, `airquality/`, `emissions/`, `landcover/`, `sdgs/`).
3. Check the licence on the data record and add it to the licence table.
4. Write the folder README with the sections required by `DATA_POLICY.md`.
5. Run `python scripts/validate_repo.py` locally, then open a pull request. The same checks run automatically.
6. A reviewer checks the data and the documentation before merging. The change goes into `CHANGELOG.md` and the next release.

**Definition of done for a dataset:**

- 514 districts, standard identifier columns, validator passes
- Licence verified on the data record
- README complete: source and version, processing, flags and known issues
- Files on GitHub at most 25 MB, larger files on Zenodo
- Dataset card on the website (English and Indonesian)
- Entry in `CHANGELOG.md`

## 9. Roles

| Role | Responsibility | Person |
| --- | --- | --- |
| Coordinator | Priorities, releases, final review | TBD |
| Stream lead: NTL | Products, processing, documentation | TBD |
| Stream lead: air pollution, emissions, land cover | Products, Earth Engine scripts | TBD |
| Stream lead: SDGs | Inventory, BPS downloads, indicator metadata | TBD |
| Website | Maps, Moran and LISA views, dataset cards | TBD |
| Reviewers | Check pull requests (data and documentation) | TBD |

## 10. Risks

| Risk | Mitigation |
| --- | --- |
| Many SDGs indicators are not available at district level | Phase 0 inventory; publish what exists and show gaps in a coverage matrix |
| District splits and code changes over time | Current codes plus `districtID_old`; document the crosswalk |
| Licences that forbid redistribution | Verify on the data record before work starts; do not publish unclear data |
| Repository grows too large | 25 MB rule; full files on Zenodo |
| Modelled values mistaken for observations | Flag columns and known-issue notes in each README |
| Limited team time | One dataset per pull request; pilot before scaling up |
