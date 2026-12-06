# Nighttime Lights (NTL) Datasets for Indonesia

This folder contains processed Nighttime Lights (NTL) datasets for Indonesia at the district level. Two main datasets are currently available.

Both files are **panel (long) data**: one row per district and period, for all 514 districts. They start with the same identifier columns as every other CSV in this repository, so they merge with the maps and the other datasets on `districtID`.

---

## Dataset 1: Monthly VIIRS-like District Panel (1992–2024)

**File:** `viirs-like_monthly_district_panel_1992_2024.csv.gz` (gzip-compressed CSV, 202,002 rows: 514 districts × 393 months, April 1992 to December 2024; `pd.read_csv` reads it directly)

### Source
* **Data:** Cheng, H., Zhou, Y., Geng, M., & Li, X. (2026). *The World's First Long-Term Global 500 m-Resolution Monthly VIIRS Nighttime Lights Dataset (1992–Present)*. HKU DataHub. https://doi.org/10.25442/hku.31321315
* **Article:** Cheng et al. (2026). A temporally consistent global 500 m-resolution monthly VIIRS-like nighttime light dataset (1992–2024). *Earth System Science Data*.
* **Licence of the data:** CC BY 4.0. Cite the data and the article when you use this file.
* **Version used:** to be confirmed. The article cites version 2 (1992–2024); the latest version on HKU DataHub is version 4 (2026-06-23), which extends to 2025.
* **Modelled values:** according to the article, values from April 1992 to March 2012 are reconstructed from DMSP observations with a deep-learning model (NightNet). They are not VIIRS observations. Compare periods before and after 2012 with care.

### Column Descriptions

#### Identification Columns
| Column | Description |
|--------|-------------|
| `districtID` | 4-digit BPS district code (current codes, after the 2022 Papua split). **Primary key** for joining with other datasets |
| `district`, `province`, `island` | English names, identical to the map files and the other CSVs |
| `provinceID`, `islandID` | BPS province code and island-group code (1 Sumatera, 3 Java, 5 Bali-Nusa Tenggara, 6 Kalimantan, 7 Sulawesi, 8 Maluku, 9 Papua) |
| `district_bahasa`, `province_bahasa`, `island_bahasa` | Official Indonesian names |
| `districtID_old`, `nameID` | Identifiers shared with the other CSVs in this repository |
| `polygon_id` | Identifier of the district polygon used to aggregate the raster (`IDN_XXXX`) |
| `month_year` | Observation period in `YYYY-MM` format |


#### Basic Statistics (Raw Aggregated Values)
| Column | Description |
|--------|-------------|
| `mean` | Average NTL radiance per pixel in the district |
| `median` | Median NTL radiance (robust to outliers) |
| `sd` | Standard deviation of radiance |
| `sum` | Total sum of radiance across all pixels |
| `count` | Number of valid pixels aggregated |
| `min` / `max` | Minimum and maximum radiance values |

#### Log-transformed & Seasonally Adjusted
| Column | Description |
|--------|-------------|
| `log_sum` | Natural log of total radiance (`log(sum)`) |
| `log_sum_sa_common` | Seasonally adjusted log of total radiance |
| `log_sum_sa_regime` | Seasonally adjusted with regime-specific method |

#### Temporal Filters & Smoothing

**Hodrick-Prescott (HP) Trend Filter**  
Decomposes the time series into trend and cyclical components. Higher λ produces smoother long-term trends.
- `hp_trend_lambda_14400`, `hp_trend_lambda_129600`, `hp_trend_lambda_1000000`
- Columns with `_trimmed` reduce edge effects at the start and end of the series.

**Kalman Filter (Local Level Model)**  
State-space model that estimates the underlying level while handling noise.
- Different `qr` values control how responsive the level is to changes (`qr_0p001`, `qr_0p01`, `qr_0p05`).
- `_trimmed` versions apply trimming for robustness.

**Rolling Median**
- `rolling_median_7m`, `rolling_median_13m`, `rolling_median_25m` (window size in months)

**Epanechnikov Kernel Smoothing**
- Columns follow the pattern `epan_rm{window}_k{bandwidth}` (e.g., `epan_rm7m_k5m`)
- Combines rolling median with kernel weighting for flexible smoothing.

**Validity Flags**
Boolean columns ending with `_valid` (e.g., `hp_valid_lambda_14400`, `kalman_valid_qr_0p01`).  
`TRUE` = the filtered value is considered reliable for analysis.

---

## Dataset 2: Annual District-Level NTL (LACC-based, 1992–2022)

**File:** `global_nighttime_light_dataset_district_1992_2022.csv` (15,934 rows: 514 districts × 31 years)

### Source
* **Data:** Tang, H., Zhong, Y., & Xia, H. *Global nighttime light dataset from 1992 to 2022 with focus on low-light areas (updated)*. Harvard Dataverse, version 2 (2025-04-25). https://doi.org/10.7910/DVN/15IKI5
* **Article:** Tang, H., Zhong, Y., Deng, J., Xia, H., & Wei, J. (2025). Global nighttime light dataset from 1992 to 2022 with focus on low-light areas. *Scientific Data*.
* **Licence of the data:** CC0 1.0. The article text is CC BY-NC-ND 4.0, but that licence covers the article only.

### Column Descriptions

| Column | Description |
|--------|-------------|
| `districtID` | 4-digit BPS district code (current codes, after the 2022 Papua split). **Primary key** for joining with other datasets |
| `district`, `province`, `island` | English names, identical to the map files and the other CSVs |
| `provinceID`, `islandID` | BPS province code and island-group code (1 Sumatera, 3 Java, 5 Bali-Nusa Tenggara, 6 Kalimantan, 7 Sulawesi, 8 Maluku, 9 Papua) |
| `district_bahasa`, `province_bahasa`, `island_bahasa` | Official Indonesian names |
| `districtID_old`, `nameID` | Identifiers shared with the other CSVs in this repository |
| `polygon_id` | Identifier of the district polygon used to aggregate the raster (`IDN_XXXX`) |
| `longitude`, `latitude` | Centroid of the district polygon |
| `year` | Year of observation (1992–2022) |
| `product` | Data source/product used (e.g., `LACC`) |
| `count` | Number of pixels aggregated in the district |
| `mean` | Average NTL radiance (DMSP-like scale 0–63) |
| `median` | Median NTL radiance |
| `sum` | Total sum of radiance (Total Sum of Lights) |
| `min` | Minimum radiance value |
| `max` | Maximum radiance value |
| `std` | Standard deviation of radiance |
| `filename` | Source raster file used for aggregation |

### Notes on Dataset 2
- Uses DMSP-like digital number scale (0–63).
- Particularly strong for low-light and rural areas.
- Annual frequency only.

---

## How to Use

```python
import pandas as pd

URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/main"
ntl_year = pd.read_csv(f"{URL}/ntl/global_nighttime_light_dataset_district_1992_2022.csv")
ntl_month = pd.read_csv(f"{URL}/ntl/viirs-like_monthly_district_panel_1992_2024.csv.gz")

# Annual NTL next to GDP for 2022 (GDP is wide: one column per year)
gdp = pd.read_csv(f"{URL}/gdp/gdp.csv")[["districtID", "gdp_2022"]]
df = ntl_year[ntl_year["year"] == 2022].merge(gdp, on="districtID")
```

## Processing Notes

* Identifier columns were standardized to the repository schema (English names, `_bahasa` columns, Riau Islands in island group 1).
* Polygon `IDN_0318` is **Mempawah (6104)**, formerly *Kabupaten Pontianak*. It was first coded as Kota Pontianak (6171); this was corrected, so every district appears once per period.
* All NTL values are unchanged from the original processing.

---

## Citation

**Dataset 1 (Monthly VIIRS-like Panel):**
Cheng, H., Zhou, Y., Geng, M., & Li, X. (2026). The World's First Long-Term Global 500 m-Resolution Monthly VIIRS Nighttime Lights Dataset (1992–Present) [Data set]. HKU DataHub. https://doi.org/10.25442/hku.31321315

Cheng, H., Geng, M., Li, X., Li, S., Zhao, M., Lin, C., Wang, J., Gong, P., & Zhou, Y. (2026). A temporally consistent global 500 m-resolution monthly VIIRS-like nighttime light dataset (1992–2024). *Earth System Science Data*, 18, 3449–3479. https://doi.org/10.5194/essd-18-3449-2026

**Dataset 2 (Annual LACC-based):**
Tang, H., Zhong, Y., & Xia, H. (2025). Global nighttime light dataset from 1992 to 2022 with focus on low-light areas (updated) [Data set]. Harvard Dataverse. https://doi.org/10.7910/DVN/15IKI5

Tang, H., Zhong, Y., Deng, J., Xia, H., & Wei, J. (2025). Global nighttime light dataset from 1992 to 2022 with focus on low-light areas. *Scientific Data*, 12, 982. https://doi.org/10.1038/s41597-025-05246-8

---

*Prepared by Bimo (@Arvibim), June 2026; identifiers standardized December 2026.*