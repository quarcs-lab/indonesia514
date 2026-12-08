# EDGAR v8.1 Monthly Sectoral Air Pollutant Emissions for Indonesia514

*Emisi Polutan Udara Sektoral Bulanan EDGAR v8.1 untuk Indonesia514*

## Files in This Folder

| File | Rows | Columns | Size (MB) |
|---|---:|---:|---:|
| `edgar_ap_annual.csv.gz` | 11,822 | 86 | 7.05 |
| `edgar_ap_bc_monthly.csv.gz` | 141,864 | 21 | 9.37 |
| `edgar_ap_co_monthly.csv.gz` | 141,864 | 21 | 9.46 |
| `edgar_ap_nh3_monthly.csv.gz` | 141,864 | 21 | 9.41 |
| `edgar_ap_nmvoc_monthly.csv.gz` | 141,864 | 21 | 9.41 |
| `edgar_ap_nox_monthly.csv.gz` | 141,864 | 21 | 9.23 |
| `edgar_ap_oc_monthly.csv.gz` | 141,864 | 20 | 8.11 |
| `edgar_ap_pm10_monthly.csv.gz` | 141,864 | 21 | 9.38 |
| `edgar_ap_pm25_monthly.csv.gz` | 141,864 | 21 | 9.17 |
| `edgar_ap_so2_monthly.csv.gz` | 141,864 | 21 | 9.37 |
| `metadata/data_dictionary.csv` | — | 22 | — |
| `LICENSE.md`, `CITATION.bib`, `README.md` | — | — | — |

## Source & Download Provenance

- **Source Download / Extraction Date:** `2026-12-08`
- **Processing Script / Notebook:** [`scripts/satellite/Indonesia514_EDGAR_Production_Beautified.ipynb`](../scripts/satellite/Indonesia514_EDGAR_Production_Beautified.ipynb) and [`scripts/satellite/consolidate_panels.py`](../scripts/satellite/consolidate_panels.py)
- **Boundary File Used:** `maps/mapIndonesia514.gpkg` (514 districts, 38 provinces, post-2022 BPS codes, commit `e885acc`).
- **Variable Dictionary:** [`metadata/data_dictionary.csv`](metadata/data_dictionary.csv) (bilingual English & Bahasa Indonesia).
- **Licence:** See [`LICENSE.md`](LICENSE.md) and root [`DATA_POLICY.md`](../DATA_POLICY.md).

## Methodology

- **Spatial Aggregation:** Conservative equal-area (EPSG:6933) sparse district–cell intersection allocation (`E(d) = sum_i w(d,i) * E(i)`) from 0.1-degree EDGAR v8.1 AP monthly gridmaps; assumes uniform within-cell emission density.
- **Temporal & Annual Aggregation:** Native monthly emissions (`tonnes/month`, `2000-01`–`2022-12`); annual panel sums 12 monthly values (`min_count=12`, preserving `NOX__AGRICULTURE` 2000 as `NaN`).
- **Missing Values & Zeros:** Missing observations are left empty (`NaN`) and never replaced with `0`.

## Flags and Known Issues

- **Known source exceptions:** `NOX__AGRICULTURE` is `NaN` for year 2000 (empty upstream NetCDF; 70 other AP series for 2000 were recovered from validated checkpoints). `OC__IND_PROCESSES` is structurally absent from upstream EDGAR v8.1 AP.
- **Column naming:** Fine particulate columns use `PM25__*` (without a dot) for R and Stata compatibility.
- **Coastal/offshore cell retention (514-district sum vs. official JRC EDGAR national Indonesia total, 2022):** Clipping 0.1-degree gridmaps to land polygons excludes offshore/coastal sea fractions. 2022 comparisons: `BC`: 112,808 t vs. 124,827 t official EDGAR IDN (90.37%); `CO`: 8,895,632 t vs. 9,757,767 t official EDGAR IDN (91.16%); `NH3`: 2,267,251 t vs. 2,345,742 t official EDGAR IDN (96.65%); `NMVOC`: 4,281,368 t vs. 4,542,739 t official EDGAR IDN (94.25%); `NOX`: 2,661,110 t vs. 3,183,479 t official EDGAR IDN (83.59%); `OC`: 359,127 t vs. 385,273 t official EDGAR IDN (93.21%); `PM10`: 1,514,875 t vs. 1,663,777 t official EDGAR IDN (91.05%); `PM2.5`: 977,925 t vs. 1,085,472 t official EDGAR IDN (90.09%); `SO2`: 2,282,364 t vs. 2,991,060 t official EDGAR IDN (76.31%).

## How to Use (Python)

```python
import pandas as pd

REPO_URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/main"
annual = pd.read_csv(f"{REPO_URL}/edgar_ap/edgar_ap_annual.csv.gz")
monthly = pd.read_csv(f"{REPO_URL}/edgar_ap/edgar_ap_bc_monthly.csv.gz")
gdp = pd.read_csv(f"{REPO_URL}/gdp/gdp.csv")[["districtID", "gdp_2022"]]
df_2022 = annual[annual["year"] == 2022].merge(gdp, on="districtID")
print(len(df_2022))  # 514
```

## Attribution & Citation

> Source: European Commission, Joint Research Centre (JRC). Emissions Database for Global Atmospheric Research (EDGAR) v8.1 Air Pollutant Emissions (https://edgar.jrc.ec.europa.eu/dataset_ap81), licensed under CC BY 4.0.

**Original Source:** Crippa, M., Guizzardi, D., Pagani, F., et al. (2024). Insights into the spatial distribution of global, national, and subnational greenhouse gas emissions in EDGAR. Earth System Science Data, 16, 2811-2830. https://doi.org/10.5194/essd-16-2811-2024

**Indonesia514 Repository:** Mendez, C., Abdulah, R., Arvianto, B., & Leiva, F. (2026). *Indonesia514: A Data Science Repository to Study Regional Development in Indonesia*. GitHub. https://github.com/quarcs-lab/indonesia514

## Public GitHub Partitioning vs. Complete Research Dataset (`DATA_POLICY.md` 25 MB Rule)

To comply with the 25 MB GitHub file limit without dropping any of the 71 substance–sector air pollutant series, `edgar_ap` is delivered on GitHub as **9 per-substance monthly `.csv.gz` files** (`edgar_ap_<substance>_monthly.csv.gz`, each <= 25 MB) plus the unified 71-series `edgar_ap_annual.csv.gz`. **Zero variables are excluded** from the public monthly release. The unified 71-series monthly Parquet/CSV.GZ research archive remains preserved in local research storage for Zenodo archival.
