# Goal 11: Sustainable cities and communities

District indicators for Goal 11 (*make cities and human settlements inclusive, safe, resilient and sustainable*): adequate housing (target 11.1) and air quality (target 11.6). The format, flags and the long file shared by all goals are described in [`sdgs/README.md`](../README.md).

## Files in this folder

| File | Content |
| --- | --- |
| `adequate_housing.csv` | Adequate housing in wide format: 514 rows, identifier columns, then `hunian_2020` … `hunian_2025` |
| `air_pm25.csv` | Annual mean PM2.5: `pm25_1998` … `pm25_2024` |

The same values, with flags, are in the long file [`sdgs/sdgs.csv`](../sdgs.csv) (indicators `adequate_housing` and `air_pm25`).

## Indicators

| Code | Indicator | Unit | SDG code | Years |
| --- | --- | --- | --- | --- |
| `adequate_housing` | Households with access to adequate housing. *Persentase rumah tangga yang memiliki akses terhadap hunian yang layak* | percent of households | 11.1.1 (national 11.1.1.(a)) | 2020–2025 |
| `air_pm25` | Annual mean concentration of fine particulate matter (PM2.5), area mean over the district. *Rata-rata tahunan konsentrasi PM2.5, rata-rata wilayah kabupaten/kota* | µg/m³ (`ug/m3`) | 11.6.2 (proxy) | 1998–2024 |

**Adequate housing.** BPS counts a home as adequate (*layak*) when it meets four conditions: at least 7.2 m² of floor area per person, a durable roof, walls and floor, improved drinking water, and improved sanitation (the last two as in [Goal 6](../goal06_water_sanitation/README.md)). SDG 11.1.1 counts the urban population living in slums or inadequate housing; the national indicator 11.1.1.(a) is the share of households in adequate housing, urban and rural together. Higher is better.

**PM2.5.** Lower is better. The WHO guideline for the annual mean is 5 µg/m³.

**Difference from the SDG definition.** SDG 11.6.2 is the population-weighted annual mean of PM2.5 in urban areas. This indicator is the plain area mean over the whole district, so in large rural districts it shows the air over forests and fields more than the air where people live. Treat it as a proxy.

## Sources

* **Adequate housing:** BPS Web API (https://webapi.bps.go.id/), domain 0000, variable 2699, *11.1.1.(a) Persentase Rumah Tangga yang Memiliki Akses Terhadap Hunian Yang Layak Menurut Kabupaten/Kota*, from Susenas (March). Downloaded by the maintainers on 13 December 2026 (file `kerja_gender_hunian_kabkota_api.csv`, which also holds data for Goals 3, 5 and 8). **Licence:** BPS terms of use. Cite BPS when you use these data.
* **PM2.5, built from a file already in this repository:** [`pm25/pm25_annual.csv.gz`](../../pm25/pm25_annual.csv.gz), column `pm25_mean`. See [`pm25/README.md`](../../pm25/README.md) for how the district means were computed.
* **PM2.5 original data:** Atmospheric Composition Analysis Group (ACAG), Washington University in St. Louis, Surface PM2.5 V6.GL.03, satellite-derived estimates.
* **PM2.5 licence:** CC BY 4.0. Cite Shen, S., Li, C., van Donkelaar, A., Jacobs, N., Wang, C., & Martin, R. V. (2024). Enhancing Global Estimation of Fine Particulate Matter Concentrations by Including Geophysical a Priori Information in Deep Learning. *ACS ES&T Air*, 1(5), 332–345. https://doi.org/10.1021/acsestair.3c00054

## Coverage

* **Adequate housing:** 2020–2025, 509–514 districts a year. 12 district-years in the Papua highlands have no value (flag `not_in_source`): Central Mamberamo 2021–2023, Deiyai, Intan Jaya and Lanny Jaya 2020–2021, Tolikara 2021–2022, Puncak 2024.
* **PM2.5:** 1998–2024, all 514 districts in every year, each from 12 months of data. No value is missing.

## Processing

[`scripts/sdgs/build_sdgs.py`](../../scripts/sdgs/build_sdgs.py):

* **Adequate housing** (function `work_gender_housing`): the BPS values are kept as published (2 decimals), joined on `districtID` (the table uses the current codes).
* **PM2.5** (function `pm25`): copies `pm25_mean` unchanged and stops if a district-year has fewer than 12 months.

## Adequate housing values

The median district rose from 58.2% (2020) to 70.3% (2025). The highest values in 2025 are Ternate City (98.4%), Klungkung (96.6%) and Karanganyar (96.2%). The lowest are in the Papua highlands, where few homes have improved sanitation: Puncak (0.0%), Tolikara (0.6%), Lanny Jaya (0.7%) and Nduga (1.3%).

## In the atlas

The [SDG atlas](../../atlas/sdgs/README.md) shows both indicators. The Goal 11 score is the PM2.5 score. Adequate housing is not part of the Goal 11 score or the SDG index: with only 2020–2025 it would cut the index to 2020–2024.

## How to use

```python
import pandas as pd

URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/main"
pm = pd.read_csv(f"{URL}/sdgs/goal11_cities/air_pm25.csv")
pm[["districtID", "district", "pm25_2015", "pm25_2024"]].head()

h = pd.read_csv(f"{URL}/sdgs/goal11_cities/adequate_housing.csv")
h[["hunian_2020", "hunian_2025"]].describe()
```
