# MODIS MCD64A1 v061 Monthly Burned Area (Validated V2) for Indonesia514

*Luas Area Terbakar Bulanan MODIS MCD64A1 v061 (V2 Tervalidasi) untuk Indonesia514*

## Files in This Folder

| File | Rows | Columns | Size (MB) |
|---|---:|---:|---:|
| `fire_annual.csv.gz` | 13,878 | 21 | 0.43 |
| `fire_monthly.csv.gz` | 159,854 | 38 | 5.76 |
| `metadata/data_dictionary.csv` | — | 22 | — |
| `LICENSE.md`, `CITATION.bib`, `README.md` | — | — | — |

## Source & Download Provenance

- **Source Download / Extraction Date:** `2026-12-07`
- **Processing Script / Notebook:** [`scripts/satellite/burn_v2.py`](../scripts/satellite/burn_v2.py) and [`scripts/satellite/consolidate_panels.py`](../scripts/satellite/consolidate_panels.py)
- **Boundary File Used:** `maps/mapIndonesia514.gpkg` (514 districts, 38 provinces, post-2022 BPS codes, commit `e885acc`).
- **Variable Dictionary:** [`metadata/data_dictionary.csv`](metadata/data_dictionary.csv) (bilingual English & Bahasa Indonesia).
- **Licence:** See [`LICENSE.md`](LICENSE.md) and root [`DATA_POLICY.md`](../DATA_POLICY.md).

## Methodology

- **Spatial Aggregation:** Native MODIS MCD64A1 v061 (500 m Sinusoidal) V2 algorithm restoring valid unburned land (`BurnDate == 0`) on QA-valid land pixels (bits 0 & 1 set), distinguishing valid zeros from missing observations.
- **Temporal & Annual Aggregation:** Native monthly burned area (`km2`, `ha`, `m2`); annual panel sums monthly burned area (distinct from unique annual burned surface if pixels burn in multiple months) with `complete_year` flag.
- **Missing Values & Zeros:** Missing observations are left empty (`NaN`) and never replaced with `0`.

## Flags and Known Issues

- **V2 algorithm:** Strictly uses the corrected V2 extractor restoring valid zero burned area on QA-valid unburned land; `NaN` occurs only when zero QA-valid land pixels were observed.
- **Aug–Sep 2026 burned area (~12,596 km²):** Confirmed from standard MODIS Collection 6.1 (`MODIS/061/MCD64A1`: `4,783.45 km²` in Aug 2026 + `7,812.60 km²` in Sep 2026, led by Merauke `1,536 km²`, Ketapang `926 km²`, and Pulang Pisau `894 km²`). Although `MODIS/061/MCD64A1` is the standard science collection (not NRT), recent 2026 months may still be subject to routine NASA Collection 6.1 updates.

## How to Use (Python)

```python
import pandas as pd

REPO_URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/main"
annual = pd.read_csv(f"{REPO_URL}/fire/fire_annual.csv.gz")
monthly = pd.read_csv(f"{REPO_URL}/fire/fire_monthly.csv.gz")
gdp = pd.read_csv(f"{REPO_URL}/gdp/gdp.csv")[["districtID", "gdp_2022"]]
df_2022 = annual[annual["year"] == 2022].merge(gdp, on="districtID")
print(len(df_2022))  # 514
```

## Attribution & Citation

> MODIS MCD64A1 v061 data provided by NASA EOSDIS Land Processes Distributed Active Archive Center (LP DAAC).

**Original Source:** Giglio, L., Justice, C., Boschetti, L., & Roy, D. (2021). MODIS/Terra+Aqua Burned Area Monthly L3 Global 500m SIN Grid V061. NASA EOSDIS Land Processes Distributed Active Archive Center. https://doi.org/10.5067/MODIS/MCD64A1.061

**Indonesia514 Repository:** Mendez, C., Abdulah, R., Arvianto, B., & Leiva, F. (2026). *Indonesia514: A Data Science Repository to Study Regional Development in Indonesia*. GitHub. https://github.com/quarcs-lab/indonesia514
