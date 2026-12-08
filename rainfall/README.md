# NASA GPM IMERG V07 Monthly Accumulated Precipitation for Indonesia514

*Curah Hujan Akumulasi Bulanan NASA GPM IMERG V07 untuk Indonesia514*

## Files in This Folder

| File | Rows | Columns | Size (MB) |
|---|---:|---:|---:|
| `rainfall_annual.csv.gz` | 14,906 | 21 | 0.52 |
| `rainfall_monthly.csv.gz` | 177,844 | 33 | 11.83 |
| `metadata/data_dictionary.csv` | — | 22 | — |
| `LICENSE.md`, `CITATION.bib`, `README.md` | — | — | — |

## Source & Download Provenance

- **Source Download / Extraction Date:** `2026-12-07`
- **Processing Script / Notebook:** [`scripts/satellite/rain.py`](../scripts/satellite/rain.py) and [`scripts/satellite/consolidate_panels.py`](../scripts/satellite/consolidate_panels.py)
- **Boundary File Used:** `maps/mapIndonesia514.gpkg` (514 districts, 38 provinces, post-2022 BPS codes, commit `e885acc`).
- **Variable Dictionary:** [`metadata/data_dictionary.csv`](metadata/data_dictionary.csv) (bilingual English & Bahasa Indonesia).
- **Licence:** See [`LICENSE.md`](LICENSE.md) and root [`DATA_POLICY.md`](../DATA_POLICY.md).

## Methodology

- **Spatial Aggregation:** Native GPM IMERG V07 (0.1 deg, 30-min) half-hourly rates multiplied by 0.5 h and summed over complete calendar months, then aggregated to 514 district polygons.
- **Temporal & Annual Aggregation:** Monthly accumulated precipitation (`mm/month`, `1998-01`–`2026-10`); annual panel sums monthly `precip_mean` (`mm/year`) with explicit `complete_year` flag (`2026` has 10 months).
- **Missing Values & Zeros:** Missing observations are left empty (`NaN`) and never replaced with `0`.

## Flags and Known Issues

- **End period (`2026-10`):** `2026-11` was excluded because all 514 districts had incomplete half-hourly GPM coverage (`complete_month = False`, `NaN`).
- **Provisional granules:** Recent GPM IMERG V07 months include provisional half-hourly granules, explicitly counted in `n_provisional_images`.

## How to Use (Python)

```python
import pandas as pd

REPO_URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/main"
annual = pd.read_csv(f"{REPO_URL}/rainfall/rainfall_annual.csv.gz")
monthly = pd.read_csv(f"{REPO_URL}/rainfall/rainfall_monthly.csv.gz")
gdp = pd.read_csv(f"{REPO_URL}/gdp/gdp.csv")[["districtID", "gdp_2022"]]
df_2022 = annual[annual["year"] == 2022].merge(gdp, on="districtID")
print(len(df_2022))  # 514
```

## Attribution & Citation

> Data provided by NASA Goddard Earth Sciences Data and Information Services Center (GES DISC) / GPM Science Team (IMERG V07).

**Original Source:** Huffman, G. J., Stocker, E. F., Bolvin, D. T., Nelkin, E. J., & Tan, J. (2023). GPM IMERG Final Precipitation L3 Half Hourly 0.1 degree x 0.1 degree V07. Goddard Earth Sciences Data and Information Services Center (GES DISC). https://doi.org/10.5067/GPM/IMERG/3B-HH/07

**Indonesia514 Repository:** Mendez, C., Abdulah, R., Arvianto, B., & Leiva, F. (2026). *Indonesia514: A Data Science Repository to Study Regional Development in Indonesia*. GitHub. https://github.com/quarcs-lab/indonesia514
