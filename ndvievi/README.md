# MODIS MOD13Q1 v061 Monthly Vegetation Indices (NDVI and EVI) for Indonesia514

*Indeks Vegetasi Bulanan MODIS MOD13Q1 v061 (NDVI dan EVI) untuk Indonesia514*

## Files in This Folder

| File | Rows | Columns | Size (MB) |
|---|---:|---:|---:|
| `ndvievi_annual.csv.gz` | 13,878 | 26 | 1.23 |
| `ndvievi_monthly_core.csv.gz` | 164,480 | 21 | 11.29 |
| `metadata/data_dictionary.csv` | — | 22 | — |
| `LICENSE.md`, `CITATION.bib`, `README.md` | — | — | — |

## Source & Download Provenance

- **Source Download / Extraction Date:** `2026-12-07`
- **Processing Script / Notebook:** [`scripts/satellite/ndvievi.py`](../scripts/satellite/ndvievi.py) and [`scripts/satellite/consolidate_panels.py`](../scripts/satellite/consolidate_panels.py)
- **Boundary File Used:** `maps/mapIndonesia514.gpkg` (514 districts, 38 provinces, post-2022 BPS codes, commit `e885acc`).
- **Variable Dictionary:** [`metadata/data_dictionary.csv`](metadata/data_dictionary.csv) (bilingual English & Bahasa Indonesia).
- **Licence:** See [`LICENSE.md`](LICENSE.md) and root [`DATA_POLICY.md`](../DATA_POLICY.md).

## Methodology

- **Spatial Aggregation:** Native MODIS MOD13Q1 v061 (250 m Sinusoidal) 16-day composites filtered by `SummaryQA in [0,1]` and scaled by `0.0001`, reduced to monthly pixel medians and district zonal statistics.
- **Temporal & Annual Aggregation:** Monthly pixel medians of valid 16-day composites; annual panel computes arithmetic mean of monthly district NDVI/EVI across observed months with `complete_year` flag.
- **Missing Values & Zeros:** Missing observations are left empty (`NaN`) and never replaced with `0`.

## Flags and Known Issues

- **Kepulauan Seribu & urban missingness:** Kepulauan Seribu (`3101`) is `NaN` in all 320 months, and dense urban/coastal districts exhibit scattered `NaN` months (e.g., Central Jakarta `3173`: 36 missing months; West Jakarta `3174`: 29; Yogyakarta City `3471`: 21; Metro City `1872`: 19) due to MODIS 250 m `SummaryQA` cloud/water masking.
- **Extended archive (planned):** To comply with `DATA_POLICY.md` (<= 25 MB on GitHub), `ndvievi_monthly_core.csv.gz` omits 22 secondary quantile/pixel-count columns (`ndvi_min`, `ndvi_max`, `ndvi_p10`, `ndvi_p25`, `ndvi_p75`, `ndvi_p90`, `ndvi_iqr`, `ndvi_valid_pixel_count`, `ndvi_valid_area_m2`, `ndvi_valid_obs_mean`, `evi_min`, `evi_max`, `evi_p10`, `evi_p25`, `evi_p75`, `evi_p90`, `evi_iqr`, `evi_valid_pixel_count`, `evi_valid_area_m2`, `evi_valid_obs_mean`, `district_area_m2`, `grid_area_m2`). Archiving the full 43-column monthly panel on Zenodo with a DOI is planned for a future release.

## How to Use (Python)

```python
import pandas as pd

REPO_URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/main"
annual = pd.read_csv(f"{REPO_URL}/ndvievi/ndvievi_annual.csv.gz")
monthly = pd.read_csv(f"{REPO_URL}/ndvievi/ndvievi_monthly_core.csv.gz")
gdp = pd.read_csv(f"{REPO_URL}/gdp/gdp.csv")[["districtID", "gdp_2022"]]
df_2022 = annual[annual["year"] == 2022].merge(gdp, on="districtID")
print(len(df_2022))  # 514
```

## Attribution & Citation

> MODIS MOD13Q1 v061 data provided by NASA EOSDIS Land Processes Distributed Active Archive Center (LP DAAC).

**Original Source:** Didan, K. (2021). MODIS/Terra Vegetation Indices 16-Day L3 Global 250m SIN Grid V061. NASA EOSDIS Land Processes Distributed Active Archive Center. https://doi.org/10.5067/MODIS/MOD13Q1.061

**Indonesia514 Repository:** Mendez, C., Abdulah, R., Arvianto, B., & Leiva, F. (2026). *Indonesia514: A Data Science Repository to Study Regional Development in Indonesia*. GitHub. https://github.com/quarcs-lab/indonesia514

## Public GitHub Core Panel vs. Complete Research Dataset (`DATA_POLICY.md` 25 MB Rule)

To comply with `quarcs-lab/indonesia514` `DATA_POLICY.md` (maximum 25 MB per file on GitHub), the public GitHub file `ndvievi_monthly_core.csv.gz` (11.287 MB, 21 columns) retains the canonical identifiers, `month_year`, primary indicators, dispersion, and spatial coverage diagnostics. The following **22 secondary distribution/area columns** are excluded from the GitHub core monthly file and remain preserved in the complete research dataset (`ndvievi_monthly.parquet` and `ndvievi_monthly.csv.gz`, 33.958 MB, slated for Zenodo archival):

- Excluded from `ndvievi_monthly_core.csv.gz`: `ndvi_min, ndvi_max, ndvi_p10, ndvi_p25, ndvi_p75, ndvi_p90, ndvi_iqr, ndvi_valid_pixel_count, ndvi_valid_area_m2, ndvi_valid_obs_mean, evi_min, evi_max, evi_p10, evi_p25, evi_p75, evi_p90, evi_iqr, evi_valid_pixel_count, evi_valid_area_m2, evi_valid_obs_mean, district_area_m2, grid_area_m2`
