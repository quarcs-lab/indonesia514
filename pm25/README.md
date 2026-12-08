# SatPM V6.GL.03 Monthly Surface PM2.5 Concentrations for Indonesia514

*Konsentrasi PM2.5 Permukaan Bulanan SatPM V6.GL.03 untuk Indonesia514*

## Files in This Folder

| File | Rows | Columns | Size (MB) |
|---|---:|---:|---:|
| `pm25_annual.csv.gz` | 13,878 | 19 | 0.59 |
| `pm25_monthly.csv.gz` | 166,536 | 31 | 18.33 |
| `metadata/data_dictionary.csv` | — | 22 | — |
| `LICENSE.md`, `CITATION.bib`, `README.md` | — | — | — |

## Source & Download Provenance

- **Source Download / Extraction Date:** `2026-12-07`
- **Processing Script / Notebook:** [`scripts/satellite/Indonesia514_Monthly_PM25.ipynb`](../scripts/satellite/Indonesia514_Monthly_PM25.ipynb) and [`scripts/satellite/consolidate_panels.py`](../scripts/satellite/consolidate_panels.py)
- **Boundary File Used:** `maps/mapIndonesia514.gpkg` (514 districts, 38 provinces, post-2022 BPS codes, commit `e885acc`).
- **Variable Dictionary:** [`metadata/data_dictionary.csv`](metadata/data_dictionary.csv) (bilingual English & Bahasa Indonesia).
- **Licence:** See [`LICENSE.md`](LICENSE.md) and root [`DATA_POLICY.md`](../DATA_POLICY.md).

## Methodology

- **Spatial Aggregation:** Area-based strict pixel-center zonal statistics of SatPM V6.GL.03 (0.01 deg, ~1.1 km) over all 514 district polygons (NOT population-weighted exposure). Strict pixel-center extraction succeeded for all 514 districts.
- **Temporal & Annual Aggregation:** Monthly concentrations (`ug/m3`, `1998-01`–`2024-12`); annual panel computes calendar-day-weighted mean of monthly `pm25_mean` with `complete_year` flag.
- **Missing Values & Zeros:** Missing observations are left empty (`NaN`) and never replaced with `0`.

## Flags and Known Issues

- **Area-weighted concentration (not population-weighted):** Represents district area-mean surface PM2.5 (`ug/m3`), not population-weighted exposure. Strict pixel-center extraction succeeded for all 514 districts (including Kepulauan Seribu), so always-empty fallback columns were removed.
- **Confirmed extreme smoke episodes (Tapin `6305`, South Kalimantan):** Monthly means of `443.0 µg/m³` in `2006-10` (1,751 valid pixels; range `216.6–496.5 µg/m³`) and `401.0 µg/m³` in `2009-09` (1,751 valid pixels; range `244.0–444.9 µg/m³`) are legitimate severe El Niño peatland fire smoke episodes, coinciding with `>5,700 km²` (`2006-10`) and `>6,200 km²` (`2009-09`) burned across South and Central Kalimantan in `fire/`.

## How to Use (Python)

```python
import pandas as pd

REPO_URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/main"
annual = pd.read_csv(f"{REPO_URL}/pm25/pm25_annual.csv.gz")
monthly = pd.read_csv(f"{REPO_URL}/pm25/pm25_monthly.csv.gz")
gdp = pd.read_csv(f"{REPO_URL}/gdp/gdp.csv")[["districtID", "gdp_2022"]]
df_2022 = annual[annual["year"] == 2022].merge(gdp, on="districtID")
print(len(df_2022))  # 514
```

## Attribution & Citation

> Surface PM2.5 (V6.GL.03) dataset provided by the Atmospheric Composition Analysis Group, Washington University in St. Louis (CC BY 4.0). Cite Shen et al. (2024).

**Original Source:** Shen, S., Li, C., van Donkelaar, A., Jacobs, N., Wang, C., & Martin, R. V. (2024). Enhancing Global Estimation of Fine Particulate Matter Concentrations by Including Geophysical a Priori Information in Deep Learning. ACS ES&T Air, 1(5), 332-345. https://doi.org/10.1021/acsestair.3c00054

**Indonesia514 Repository:** Mendez, C., Abdulah, R., Arvianto, B., & Leiva, F. (2026). *Indonesia514: A Data Science Repository to Study Regional Development in Indonesia*. GitHub. https://github.com/quarcs-lab/indonesia514
