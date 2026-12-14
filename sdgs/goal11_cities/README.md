# Goal 11: Sustainable cities and communities

District indicators for Goal 11 (*make cities and human settlements inclusive, safe, resilient and sustainable*): adequate housing (target 11.1), air quality and waste collection (target 11.6). The format, flags and the long file shared by all goals are described in [`sdgs/README.md`](../README.md).

## Files in this folder

| File | Content |
| --- | --- |
| `adequate_housing.csv` | Adequate housing in wide format: 514 rows, identifier columns, then `hunian_2020` … `hunian_2025` |
| `air_pm25.csv` | Annual mean PM2.5: `pm25_1998` … `pm25_2024` |
| `village_air_pollution.csv` | Villages with air pollution (Podes): `cemarudara_2024`, `cemarudara_2025` |
| `village_pollution.csv` | Villages with any environmental pollution (Podes): `cemar_2024`, `cemar_2025` |
| `village_waste_collected.csv` | Villages where most families have their waste collected (Podes): `sampahangkut_2024` |

The same values, with flags, are in the long file [`sdgs/sdgs.csv.gz`](../sdgs.csv.gz) (indicators `adequate_housing`, `air_pm25`, `village_air_pollution`, `village_pollution` and `village_waste_collected`).

## Indicators

| Code | Indicator | Unit | SDG code | Years |
| --- | --- | --- | --- | --- |
| `adequate_housing` | Households with access to adequate housing. *Persentase rumah tangga yang memiliki akses terhadap hunian yang layak* | percent of households | 11.1.1 (national 11.1.1.(a)) | 2020–2025 |
| `air_pm25` | Annual mean concentration of fine particulate matter (PM2.5), area mean over the district. *Rata-rata tahunan konsentrasi PM2.5, rata-rata wilayah kabupaten/kota* | µg/m³ (`ug/m3`) | 11.6.2 (proxy) | 1998–2024 |
| `village_air_pollution` | Villages (desa/kelurahan) with air pollution. *Persentase desa/kelurahan yang mengalami pencemaran udara* | percent of villages | 11.6 (supporting) | 2024, 2025 |
| `village_pollution` | Villages with any environmental pollution: water, soil or air. *Persentase desa/kelurahan yang mengalami pencemaran lingkungan* | percent of villages | 11.6 (supporting) | 2024, 2025 |
| `village_waste_collected` | Villages where most families have their waste collected. *Persentase desa/kelurahan yang sebagian besar keluarganya membuang sampah dengan diangkut* | percent of villages | 11.6.1 (proxy) | 2024 |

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

## Villages with air or any pollution (Podes)

Percent of villages whose head reports air pollution (`village_air_pollution`), and percent with any pollution of water, soil or air (`village_pollution`, 100 minus the villages without pollution; a village with several types counts once). Lower is better. Unlike PM2.5, these record pollution felt in the village, from any source. `village_air_pollution` has 507 districts in 2024 (none for the 7 districts of West Papua, whose rows do not add up to the printed total) and 514 in 2025; `village_pollution` has all 514 in both years. Medians: air 4.1% (2024) and 4.3% (2025); any pollution 15.5% and 12.3%. Some extreme values are as published: North Gorontalo 2024 reports air pollution in all 124 villages, and in 2025 Padang Panjang City (all 16 villages) and Sikka (192 of 194), both near volcanoes that erupted in 2024–2025 (Marapi and Lewotobi Laki-laki).

* **Source:** BPS provincial publications *Statistik Potensi Desa Provinsi …*, editions 2024 (Podes 2024) and 2025 (Pemutakhiran Podes 2025), district tables read from the PDFs and checked against the printed totals. Sources, processing, gaps and comparability are described in [`sdgs/PODES.md`](../PODES.md). **Licence:** BPS terms of use; cite BPS.
* **In the atlas:** shown, but not part of a goal score or the SDG index (only 2024 and 2025).

## Villages with waste collection (Podes)

Percent of villages where most families put their waste in a bin from which it is collected (*tempat sampah, kemudian diangkut*), from the Podes 2024 table of the place where most families dispose of their waste (*Banyaknya desa/kelurahan menurut jenis tempat pembuangan sampah sebagian besar keluarga …*, table 3.5 in most provinces). The other answers are a pit or burning, a river, canal, lake or the sea, a drainage ditch, and other; the answers add up to the number of villages in every district. Higher is better.

* **Proxy for 11.6.1**, the share of municipal solid waste collected and managed in controlled facilities. This indicator counts villages, not tonnes of waste, and says nothing about where the collected waste goes.
* **2024 only:** the 2025 update has no waste disposal table.
* **Values:** all 514 districts. The median district has collection in 14.7% of its villages (mean 31.3%); 49 districts, mostly cities, have it in every village, and 18 in none. It is higher where poverty is lower (rank correlation with the poverty rate P0 of 2024: −0.57). The answers "river, canal, lake or sea" and "drainage ditch" are in [Goal 14](../goal14_life_below_water/README.md) (`village_waste_to_water`).
* **Source:** BPS provincial publications *Statistik Potensi Desa Provinsi …*, 2024 edition, read from the PDFs and checked against the printed totals ([`sdgs/PODES.md`](../PODES.md)). **Licence:** BPS terms of use; cite BPS.
* **In the atlas:** shown, but not part of a goal score or the SDG index (one year only).

## How to use

```python
import pandas as pd

URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/main"
pm = pd.read_csv(f"{URL}/sdgs/goal11_cities/air_pm25.csv")
pm[["districtID", "district", "pm25_2015", "pm25_2024"]].head()

h = pd.read_csv(f"{URL}/sdgs/goal11_cities/adequate_housing.csv")
h[["hunian_2020", "hunian_2025"]].describe()
```
