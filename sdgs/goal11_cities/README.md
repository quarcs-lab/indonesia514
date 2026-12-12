# Goal 11: Sustainable cities and communities

District air-quality indicator for SDG target 11.6 (*reduce the adverse per capita environmental impact of cities, including by paying special attention to air quality*). The format, flags and the long file shared by all goals are described in [`sdgs/README.md`](../README.md).

## Files in this folder

| File | Content |
| --- | --- |
| `air_pm25.csv` | Annual mean PM2.5 in wide format: 514 rows, identifier columns, then `pm25_1998` … `pm25_2024` |

The same values are in the long file [`sdgs/sdgs.csv`](../sdgs.csv) (indicator `air_pm25`).

## Indicators (target 11.6)

| Code | Indicator | Unit | SDG code | Years |
| --- | --- | --- | --- | --- |
| `air_pm25` | Annual mean concentration of fine particulate matter (PM2.5), area mean over the district. *Rata-rata tahunan konsentrasi PM2.5, rata-rata wilayah kabupaten/kota* | µg/m³ (`ug/m3`) | 11.6.2 (proxy) | 1998–2024 |

Lower is better. The WHO guideline for the annual mean is 5 µg/m³.

**Difference from the SDG definition.** SDG 11.6.2 is the population-weighted annual mean of PM2.5 in urban areas. This indicator is the plain area mean over the whole district, so in large rural districts it shows the air over forests and fields more than the air where people live. Treat it as a proxy.

## Source

* **Built from a file already in this repository:** [`pm25/pm25_annual.csv.gz`](../../pm25/pm25_annual.csv.gz), column `pm25_mean`. See [`pm25/README.md`](../../pm25/README.md) for how the district means were computed.
* **Original data:** Atmospheric Composition Analysis Group (ACAG), Washington University in St. Louis, Surface PM2.5 V6.GL.03, satellite-derived estimates.
* **Licence:** CC BY 4.0. Cite Shen, S., Li, C., van Donkelaar, A., Jacobs, N., Wang, C., & Martin, R. V. (2024). Enhancing Global Estimation of Fine Particulate Matter Concentrations by Including Geophysical a Priori Information in Deep Learning. *ACS ES&T Air*, 1(5), 332–345. https://doi.org/10.1021/acsestair.3c00054

## Coverage

* **Years:** 1998–2024.
* **Districts:** all 514 in every year, each from 12 months of data. No value is missing.

## Processing

[`scripts/sdgs/build_sdgs.py`](../../scripts/sdgs/build_sdgs.py) (function `pm25`) copies `pm25_mean` unchanged and stops if a district-year has fewer than 12 months.

## How to use

```python
import pandas as pd

URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/main"
pm = pd.read_csv(f"{URL}/sdgs/goal11_cities/air_pm25.csv")
pm[["districtID", "district", "pm25_2015", "pm25_2024"]].head()
```
