# Goal 6: Clean water and sanitation

District indicators for Goal 6 (*ensure availability and sustainable management of water and sanitation for all*). The format, flags and the long file shared by all goals are described in [`sdgs/README.md`](../README.md).

## Files in this folder

| File | Content |
| --- | --- |
| `drinking_water.csv` | Improved drinking water in wide format: 514 rows, identifier columns, then `water_2020` … `water_2025` |
| `sanitation.csv` | Improved sanitation in wide format: 514 rows, identifier columns, then `sanit_2020` … `sanit_2025` |
| `handwashing.csv` | Correct handwashing habit: `cuci_2018` |
| `village_water_pollution.csv` | Villages with water pollution (Podes): `cemarair_2024`, `cemarair_2025` |

The same values, with flags, are in the long file [`sdgs/sdgs.csv.gz`](../sdgs.csv.gz) (indicators `drinking_water`, `sanitation`, `handwashing` and `village_water_pollution`).

## Indicators

| Code | Indicator | Unit | Target | Years |
| --- | --- | --- | --- | --- |
| `drinking_water` | Households with access to an improved source of drinking water. *Persentase rumah tangga yang memiliki akses terhadap sumber air minum layak* | percent of households | 6.1 (proxy for 6.1.1) | 2020–2025 |
| `sanitation` | Households with access to improved sanitation. *Persentase rumah tangga yang memiliki akses terhadap sanitasi layak* | percent of households | 6.2 (proxy for 6.2.1) | 2020–2025 |
| `handwashing` | Population with the correct handwashing habit. *Proporsi populasi yang mempunyai kebiasaan cuci tangan yang benar* | percent | 6.2 (proxy for 6.2.1(b)) | 2018 |
| `village_water_pollution` | Villages (desa/kelurahan) with water pollution. *Persentase desa/kelurahan yang mengalami pencemaran air* | percent of villages | 6.3 (supporting) | 2024, 2025 |

Both follow the national definitions of *layak* (improved). The global indicators SDG 6.1.1 and 6.2.1 count *safely managed* services, a stricter level. BPS publishes the safely managed shares (Web API var 2741 for drinking water, var 2749 for sanitation) for provinces only, so the improved shares are used here as proxies. SDG 6.2.1(b) counts the population with a handwashing facility with soap and water at home; the handwashing table counts the habit of washing hands correctly, and BPS publishes it for districts for 2018 only. Higher is better.

## Source

* **BPS**, BPS Web API (https://webapi.bps.go.id/), national domain 0000:
  * var 2830, *Persentase Rumah Tangga yang Memiliki Akses terhadap Sumber Air Minum Layak menurut Kabupaten/Kota*;
  * var 2748, *Persentase rumah tangga yang memiliki akses terhadap sanitasi layak menurut kabupaten/kota*.
* BPS computes both from the National Socio-Economic Survey (Susenas), March round.
* var 1813, *Proporsi Populasi yang Mempunyai Kebiasaan Cuci Tangan yang Benar menurut Wilayah*, subject *Tujuan Pembangunan Berkelanjutan Edisi I*, 2018. Downloaded on 13 December 2026 (file `kesehatan_kabkota_api.csv`, which also holds Goal 3 tables).
* Downloaded by the maintainers on 12 December 2026 (file `air_sanitasi_listrik_kabkota_api.csv`, which also holds the electricity table of [Goal 7](../goal07_energy/README.md)).
* **Licence:** BPS terms of use. Cite BPS when you use these data.

## Coverage

All 514 districts are listed under their current codes, including the six Papua provinces after the 2022 split. Missing values have flag `not_in_source`.

| Indicator | Districts with a value per year | Missing |
| --- | --- | --- |
| `drinking_water` | 512–514 | Central Mamberamo 2020–2022 and 2024; Lanny Jaya 2024–2025 |
| `sanitation` | 509–513 | 20 district-years in the Papua highlands: Central Mamberamo, Deiyai, Intan Jaya, Lanny Jaya, Paniai, Puncak, Tolikara and Yalimo |
| `handwashing` | 514 (2018 only) | none |

## Processing

[`scripts/sdgs/build_sdgs.py`](../../scripts/sdgs/build_sdgs.py) (function `household_access`):

1. Rows of level `kabkota` are kept and joined on `districtID` (the BPS code). The script stops if a table does not list each of the 514 districts once a year.
2. Values are kept as published (2 decimals).
3. In the BPS electricity table, regencies that share their name with a city in the same province repeat the city value (see [Goal 7](../goal07_energy/README.md)). The script checks that the two tables used here have no such copies below 100%; it finds none.

## Values

* **Drinking water:** the median district rose from 89.6% (2020) to 92.6% (2025). 28 districts were below 50% in 2020 and 11 in 2025. The lowest values in 2025 are Nduga (14.9%), Central Mamberamo (20.3%), Tolikara, Anambas Islands, Teluk Wondama and Yalimo (30–32%).
* **Sanitation:** the median district rose from 81.5% (2020) to 88.2% (2025). 39 districts were below 50% in 2020 and 24 in 2025. The lowest values in 2025 are in the Papua highlands: Tolikara (1.1%), Nduga (4.0%), Lanny Jaya (5.6%), Central Mamberamo (6.1%) and Dogiyai (10.9%).

* **Handwashing (2018):** median 45.5%. Highest in Batu City (79.1%), the Sangihe Islands (78.9%) and Klungkung (78.2%); lowest in the Papua highlands: Nduga (0.0%), Dogiyai (0.3%), Intan Jaya (1.2%) and Deiyai (2.0%).

District values come from Susenas samples of a few hundred households per district, so small districts can move by several points from one year to the next.

## In the atlas

The [SDG atlas](../../atlas/sdgs/README.md) shows the three indicators, but they are not part of a Goal 6 score or the SDG index. With data only from 2020, drinking water and sanitation would cut the index to 2020–2024; handwashing has one year only.

## Villages with water pollution (Podes)

Percent of villages whose head reports pollution of water (rivers, lakes, wells and the like) in the village. Lower is better. It describes where pollution is felt, not the quality of water bodies measured for SDG 6.3.2. 506 districts have a value in 2024 (none for the 8 districts of Banten, whose rows do not add up to the printed total) and all 514 in 2025. The median district is 11.1% in 2024 and 8.1% in 2025; the highest values are in Gunung Mas, Mataram City, Pekalongan City and Sibolga City (70-86%).

* **Source:** BPS provincial publications *Statistik Potensi Desa Provinsi …*, editions 2024 (Podes 2024) and 2025 (Pemutakhiran Podes 2025), district tables read from the PDFs and checked against the printed totals. Sources, processing, gaps and comparability are described in [`sdgs/PODES.md`](../PODES.md). **Licence:** BPS terms of use; cite BPS.
* **In the atlas:** shown, but not part of a goal score or the SDG index (only 2024 and 2025).

## How to use

```python
import pandas as pd

URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/main"
water = pd.read_csv(f"{URL}/sdgs/goal06_water_sanitation/drinking_water.csv")
sanit = pd.read_csv(f"{URL}/sdgs/goal06_water_sanitation/sanitation.csv")
df = water.merge(sanit[["districtID", "sanit_2025"]], on="districtID")
df[["water_2025", "sanit_2025"]].corr()
```
