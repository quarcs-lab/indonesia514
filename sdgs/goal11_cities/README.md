# Goal 11: Sustainable cities and communities

District indicators for Goal 11 (*make cities and human settlements inclusive, safe, resilient and sustainable*): adequate housing (target 11.1), air quality (population-weighted PM2.5, SDG 11.6.2) and waste collection (target 11.6). The format, flags and the long file shared by all goals are described in [`sdgs/README.md`](../README.md).

## Files in this folder

| File | Content |
| --- | --- |
| `adequate_housing.csv` | Adequate housing in wide format: 514 rows, identifier columns, then `hunian_2020` … `hunian_2025` |
| `air_pm25_popw.csv` | Annual mean PM2.5 weighted by population: `pm25pop_1998` … `pm25pop_2024` |
| `air_pm25.csv` | Annual mean PM2.5, area mean: `pm25_1998` … `pm25_2024` |
| `village_air_pollution.csv` | Villages with air pollution (Podes): `cemarudara_2024`, `cemarudara_2025` |
| `village_pollution.csv` | Villages with any environmental pollution (Podes): `cemar_2024`, `cemar_2025` |
| `village_waste_collected.csv` | Villages where most families have their waste collected (Podes): `sampahangkut_2024` |

The same values, with flags, are in the long file [`sdgs/sdgs.csv.gz`](../sdgs.csv.gz) (indicators `adequate_housing`, `air_pm25_popw`, `air_pm25`, `village_air_pollution`, `village_pollution` and `village_waste_collected`).

## Indicators

| Code | Indicator | Unit | SDG code | Years |
| --- | --- | --- | --- | --- |
| `adequate_housing` | Households with access to adequate housing. *Persentase rumah tangga yang memiliki akses terhadap hunian yang layak* | percent of households | 11.1.1 (national 11.1.1.(a)) | 2020–2025 |
| `air_pm25_popw` | Annual mean concentration of fine particulate matter (PM2.5), weighted by population. *Rata-rata tahunan konsentrasi PM2.5, tertimbang jumlah penduduk* | µg/m³ (`ug/m3`) | 11.6.2 | 1998–2024 |
| `air_pm25` | Annual mean concentration of fine particulate matter (PM2.5), area mean over the district. *Rata-rata tahunan konsentrasi PM2.5, rata-rata wilayah kabupaten/kota* | µg/m³ (`ug/m3`) | 11.6.2 (proxy) | 1998–2024 |
| `village_air_pollution` | Villages (desa/kelurahan) with air pollution. *Persentase desa/kelurahan yang mengalami pencemaran udara* | percent of villages | 11.6 (supporting) | 2024, 2025 |
| `village_pollution` | Villages with any environmental pollution: water, soil or air. *Persentase desa/kelurahan yang mengalami pencemaran lingkungan* | percent of villages | 11.6 (supporting) | 2024, 2025 |
| `village_waste_collected` | Villages where most families have their waste collected. *Persentase desa/kelurahan yang sebagian besar keluarganya membuang sampah dengan diangkut* | percent of villages | 11.6.1 (proxy) | 2024 |

**Adequate housing.** BPS counts a home as adequate (*layak*) when it meets four conditions: at least 7.2 m² of floor area per person, a durable roof, walls and floor, improved drinking water, and improved sanitation (the last two as in [Goal 6](../goal06_water_sanitation/README.md)). SDG 11.1.1 counts the urban population living in slums or inadequate housing; the national indicator 11.1.1.(a) is the share of households in adequate housing, urban and rural together. Higher is better.

**PM2.5.** Lower is better. The WHO guideline for the annual mean is 5 µg/m³.

**Population-weighted and area mean.** SDG 11.6.2 is the annual mean of PM2.5 weighted by population: the air where people live. `air_pm25_popw` follows that definition. Each 0.01-degree PM2.5 cell (about 1.1 km) counts with the number of people of the district living in it, so in a large district the air over forests and fields counts little and the air over towns counts much. `air_pm25` is the plain area mean over the whole district and is kept for comparison. The two are close (correlation 0.988 over all district-years; rank correlation 0.985 in 2024). The population-weighted value is higher where people live in a polluted part of the district: Deli Serdang 35.0 against 23.5 µg/m³ in 2024 (its towns border Medan, while the south is hills), Bogor 35.6 against 29.6, Medan City 48.3 against 42.5. It is lower where people live on a cleaner coast or valley: Gayo Lues 13.6 against 16.6. In 2024, 20 districts are more than 2 µg/m³ higher and 2 more than 2 µg/m³ lower.

The UN definition is for urban areas; at district level `air_pm25_popw` covers the whole population of the district, urban and rural.

## Sources

* **Adequate housing:** BPS Web API (https://webapi.bps.go.id/), domain 0000, variable 2699, *11.1.1.(a) Persentase Rumah Tangga yang Memiliki Akses Terhadap Hunian Yang Layak Menurut Kabupaten/Kota*, from Susenas (March). Downloaded by the maintainers on 13 December 2026 (file `kerja_gender_hunian_kabkota_api.csv`, which also holds data for Goals 3, 5 and 8). **Licence:** BPS terms of use. Cite BPS when you use these data.
* **Population-weighted PM2.5:** the annual global 0.01-degree files of ACAG SatPM V6.GL.03 (`V6GL03.CNNPM25.GL.<year>01-<year>12.nc`, https://satpmdata.s3.amazonaws.com/V6GL03/CNNPM25/Annual/GL/; only the window over Indonesia is read), weighted by the population grid **GHS-POP R2023A** of the European Commission Joint Research Centre: Schiavina, M., Freire, S., Carioli, A. and MacManus, K. (2023), *GHS-POP R2023A – GHS population grid multitemporal (1975–2030)*, https://doi.org/10.2905/2FF68A52-5B5B-4A22-8F40-C41DA8332CFE, 3 arc-second tiles (about 90 m), epochs 1995–2020. **Licence: CC BY 4.0** (both, read on the ACAG and JRC sites on 14 December 2026). The Asia file of SatPM (`AS`) is not used: it ends at 10°S and leaves out Rote, Sabu and the south of Sumba and Timor.
* **Area-mean PM2.5, built from a file already in this repository:** [`pm25/pm25_annual.csv.gz`](../../pm25/pm25_annual.csv.gz), column `pm25_mean`. See [`pm25/README.md`](../../pm25/README.md) for how the district means were computed.
* **PM2.5 original data:** Atmospheric Composition Analysis Group (ACAG), Washington University in St. Louis, Surface PM2.5 V6.GL.03, satellite-derived estimates.
* **PM2.5 licence:** CC BY 4.0. Cite Shen, S., Li, C., van Donkelaar, A., Jacobs, N., Wang, C., & Martin, R. V. (2024). Enhancing Global Estimation of Fine Particulate Matter Concentrations by Including Geophysical a Priori Information in Deep Learning. *ACS ES&T Air*, 1(5), 332–345. https://doi.org/10.1021/acsestair.3c00054

## Coverage

* **Adequate housing:** 2020–2025, 509–514 districts a year. 12 district-years in the Papua highlands have no value (flag `not_in_source`): Central Mamberamo 2021–2023, Deiyai, Intan Jaya and Lanny Jaya 2020–2021, Tolikara 2021–2022, Puncak 2024.
* **PM2.5:** 1998–2024, all 514 districts in every year (area mean: each from 12 months of data). No value is missing. For `air_pm25_popw`, every district has all its population in cells with a PM2.5 value.

## Processing

[`scripts/sdgs/build_sdgs.py`](../../scripts/sdgs/build_sdgs.py):

* **Adequate housing** (function `work_gender_housing`): the BPS values are kept as published (2 decimals), joined on `districtID` (the table uses the current codes).
* **Population-weighted PM2.5** (function `pm25_popw`), from the district file written by [`scripts/satellite/ghsl_district.py`](../../scripts/satellite/ghsl_district.py). The script gives each 3-arc-second GHS-POP pixel to a district by its centre: inside the district boundary of [`maps/mapIndonesia514`](../../maps/README.md), or, for the 0.2% of the population on islands and coasts outside every boundary but inside Indonesia, to the district of its Thiessen cell (as for the mangroves of [Goal 14](../goal14_life_below_water/README.md)). Each pixel lies in one PM2.5 cell (12 × 12 pixels per cell). The district value is the mean PM2.5 of its cells, each weighted by the district's population in it. GHSL has a population map every 5 years; years between two epochs use the pixel-by-pixel linear interpolation, and 2021–2024 use the 2020 map (the 2025 map is a projection). `build_sdgs.py` rounds to 3 decimals and stops if a district-year is missing or less than 99% of a district's population lies in cells with a PM2.5 value.
* **Area-mean PM2.5** (function `pm25`): copies `pm25_mean` unchanged and stops if a district-year has fewer than 12 months.

## Adequate housing values

The median district rose from 58.2% (2020) to 70.3% (2025). The highest values in 2025 are Ternate City (98.4%), Klungkung (96.6%) and Karanganyar (96.2%). The lowest are in the Papua highlands, where few homes have improved sanitation: Puncak (0.0%), Tolikara (0.6%), Lanny Jaya (0.7%) and Nduga (1.3%).

## In the atlas

The [SDG atlas](../../atlas/sdgs/README.md) shows these indicators. The Goal 11 score is the score of the population-weighted PM2.5 (`air_pm25_popw`); until December 2026 it was the area mean (`air_pm25`), which is still shown but no longer scored. The switch changed the SDG index little: rank correlation with the previous index 0.996–0.997 in every year 2017–2024, mean change 0.3–0.4 points; the largest change is Deli Serdang (−5.8 points in 2024). Adequate housing is not part of the Goal 11 score or the SDG index: with only 2020–2025 it would cut the index to 2020–2024.

## Population-weighted PM2.5 values

The median district rose from 8.4 µg/m³ in 1998 to 19.7 in 2015, the year of the large peat fires, and fell to 15.4 in 2024. Weighted by population over all of Indonesia, the mean is 24.2 µg/m³ in 2015 and 21.0 in 2024: in 2024 three quarters of the population live in districts above 15 µg/m³ (the WHO interim target 3) and 24% in districts above 25 µg/m³. Districts below the WHO guideline of 5 µg/m³ are found only in 1998–2000 and 2010 (a wet La Niña year with few fires: 8 districts of West and Central Kalimantan, and Supiori in Papua), none since. The highest values in 2024 are in Medan City (48.3) and the cities of the Jakarta area (Bekasi City 40.8, Depok City 40.5, East Jakarta 40.2); the lowest in Maluku (Tanimbar Islands 6.5, Tual City 6.7, Southeast Maluku 6.8). Island medians in 2024: Java 20.4, Sumatera 17.2, Sulawesi 14.1, Papua 13.4, Kalimantan and Bali–Nusa Tenggara 12.8, Maluku 9.8.

**Known issues.** The weights come from GHS-POP, which places each census count on the built-up areas of its census unit. Its district totals differ from BPS (2020: Indonesia 271.9 million against 270.2 million in SP2020, but 0.74 to 1.46 times the BPS figure for 90% of districts), and its growth between 2015 and 2020 is not that of BPS in many districts. This changes the weights only within a district, so it matters little for a mean of PM2.5; the same data were judged not good enough for SDG 11.3.1 (land consumption against population growth), which is not included. PM2.5 itself is a satellite estimate (see [`pm25/README.md`](../../pm25/README.md)).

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
pm = pd.read_csv(f"{URL}/sdgs/goal11_cities/air_pm25_popw.csv")
pm[["districtID", "district", "pm25pop_2015", "pm25pop_2024"]].head()

h = pd.read_csv(f"{URL}/sdgs/goal11_cities/adequate_housing.csv")
h[["hunian_2020", "hunian_2025"]].describe()
```
