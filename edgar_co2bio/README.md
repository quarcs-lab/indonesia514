# EDGAR 2026 GHG Monthly District Biogenic CO2 (CO2BIO) Emissions for Indonesia514

*Emisi CO2 Biogenik (CO2BIO) Bulanan Kabupaten/Kota EDGAR 2026 GHG untuk Indonesia514*

## Files in This Folder

| File | Rows | Columns | Size (MB) |
|---|---:|---:|---:|
| `edgar_co2bio_annual.csv.gz` | 13,364 | 23 | 0.74 |
| `edgar_co2bio_monthly.csv.gz` | 160,368 | 21 | 8.36 |
| `metadata/data_dictionary.csv` | — | 22 | — |
| `LICENSE.md`, `CITATION.bib`, `README.md` | — | — | — |

## Source & Download Provenance

- **Source Download / Extraction Date:** `2026-12-08`
- **Processing Script / Notebook:** [`scripts/satellite/Indonesia514_EDGAR_Production_Beautified.ipynb`](../scripts/satellite/Indonesia514_EDGAR_Production_Beautified.ipynb) and [`scripts/satellite/consolidate_panels.py`](../scripts/satellite/consolidate_panels.py)
- **Boundary File Used:** `maps/mapIndonesia514.gpkg` (514 districts, 38 provinces, post-2022 BPS codes, commit `e885acc`).
- **Variable Dictionary:** [`metadata/data_dictionary.csv`](metadata/data_dictionary.csv) (bilingual English & Bahasa Indonesia).
- **Licence:** See [`LICENSE.md`](LICENSE.md) and root [`DATA_POLICY.md`](../DATA_POLICY.md).

## Methodology

- **Spatial Aggregation:** Conservative equal-area (EPSG:6933) sparse district–cell intersection allocation (`E(d) = sum_i w(d,i) * E(i)`) from 0.1-degree EDGAR_2026_GHG monthly gridmaps; assumes uniform within-cell emission density.
- **Temporal & Annual Aggregation:** Native monthly emissions (`tonnes CO2bio/month`, `2000-01`–`2025-12`); annual panel sums 12 monthly values (`min_count=12`, preserving `CO2BIO__IND_PROCESSES` 2000–2007 as `NaN`).
- **Missing Values & Zeros:** Missing observations are left empty (`NaN`) and never replaced with `0`.

## Flags and Known Issues

- **Structural onset:** `CO2BIO__IND_PROCESSES` has no upstream EDGAR 2026 GHG source files before 2008 (`2000–2007` preserved as `NaN`, never zero).
- **Coastal/offshore cell retention (2022):** 221,934,681 t vs. 237,480,698 t official EDGAR IDN (93.45%)

## How to Use (Python)

```python
import pandas as pd

REPO_URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/main"
annual = pd.read_csv(f"{REPO_URL}/edgar_co2bio/edgar_co2bio_annual.csv.gz")
monthly = pd.read_csv(f"{REPO_URL}/edgar_co2bio/edgar_co2bio_monthly.csv.gz")
gdp = pd.read_csv(f"{REPO_URL}/gdp/gdp.csv")[["districtID", "gdp_2022"]]
df_2022 = annual[annual["year"] == 2022].merge(gdp, on="districtID")
print(len(df_2022))  # 514
```

## Attribution & Citation

> EDGAR (Emissions Database for Global Atmospheric Research) Community GHG Database version EDGAR_2026_GHG (2026), European Commission Joint Research Centre (JRC), licensed under CC BY 4.0.

**Original Source:** Crippa, M., Guizzardi, D., Pagani, F., et al. (2026). EDGAR_2026_GHG Community Greenhouse Gas Emissions Database. European Commission, Joint Research Centre (JRC). https://edgar.jrc.ec.europa.eu/dataset_ghg2026

**Indonesia514 Repository:** Mendez, C., Abdulah, R., Arvianto, B., & Leiva, F. (2026). *Indonesia514: A Data Science Repository to Study Regional Development in Indonesia*. GitHub. https://github.com/quarcs-lab/indonesia514
