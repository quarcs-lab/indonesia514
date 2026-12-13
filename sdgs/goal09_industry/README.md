# Goal 9: Industry, innovation and infrastructure

District indicators for SDG target 9.1 (*develop quality, reliable, sustainable and resilient infrastructure … with a focus on affordable and equitable access for all*) and target 9.2 (*promote inclusive and sustainable industrialization and significantly raise industry's share of employment and gross domestic product*). The format, flags and the long file shared by all goals are described in [`sdgs/README.md`](../README.md).

## Files in this folder

| File | Content |
| --- | --- |
| `rural_access.csv` | Rural Access Index in wide format: 514 rows, identifier columns, then `rai_2014`, `rai_2018`, `rai_2019`, `rai_2020` |
| `manufacturing_share.csv` | Manufacturing share of GRDP in wide format: 514 rows, identifier columns, then `manuf_2015` … `manuf_2025` |
| `village_4g_signal.csv` | Villages with a 4G/5G signal (Podes): `sinyal4g_2024`, `sinyal4g_2025` |

The same values, with flags, are in the long file [`sdgs/sdgs.csv.gz`](../sdgs.csv.gz) (indicators `rural_access`, `manufacturing_share` and `village_4g_signal`).

## Indicators

| Code | Indicator | Unit | SDG code | Years |
| --- | --- | --- | --- | --- |
| `rural_access` | Rural Access Index: share of the rural population living within 2 km of an all-season road. *Indeks Akses Perdesaan* | percent | 9.1.1 | 2014, 2018–2020 |
| `manufacturing_share` | Manufacturing value added as a share of GRDP, constant 2010 prices. *Proporsi nilai tambah industri pengolahan terhadap PDRB (ADHK 2010)* | percent | 9.2.1 | 2015–2025 |
| `village_4g_signal` | Villages (desa/kelurahan) with a 5G/4G/LTE mobile internet signal. *Persentase desa/kelurahan dengan sinyal internet telepon seluler 5G/4G/LTE* | percent of villages | 9.c (proxy for 9.c.1) | 2024, 2025 |

For both, higher is read as better, as in the SDG targets. A high manufacturing share can also reflect one large plant (an LNG plant or a smelter) in a small economy.

## Rural Access Index (9.1.1)

### Source

* **Paper:** Wahyuni, R. N. T., Ikhsan, M., Damayanti, A., & Khoirunurrofik, K. (2022). Inter-District Road Infrastructure and Spatial Inequality in Rural Indonesia. *Economies*, 10(9), 229. https://doi.org/10.3390/economies10090229. Values from Table A1 (*Indonesian RAI using the national road network map, WorldPop, and Podes by district*), pages 13–16.
* **Method (from the paper):** rural population within 2 km of a national or provincial road passable all year, divided by the rural population. Population from WorldPop, roads from the Directorate General of Highways, urban areas removed with the BPS urban–rural classification (Podes). District roads are not included, so the index understates access where district roads matter.
* **Licence:** CC BY 4.0 (stated on the article; https://creativecommons.org/licenses/by/4.0/). The values may be shared and adapted with credit. Cite the paper when you use these data. Changes made here: district codes mapped to `districtID`, 72 printed zeros removed and cities without rural population flagged (see Processing).

### Coverage

* **Years:** 2014, 2018, 2019 and 2020 only.
* **Cities:** the table has no value for 36 cities, among them Jakarta, Medan, Bandung, Surabaya, Denpasar and Pontianak. The RAI counts rural people only, so a city without rural population has no RAI. These cities have flag `not_applicable`, not a value of 100. Cities that do have rural population (e.g. Sabang, Padang Panjang, Kupang) are in the table.
* **Regencies without a value** (flag `not_in_source`): Kepulauan Seribu, and four regencies formed in 2013–2014 in Southeast Sulawesi (Konawe Kepulauan, Muna Barat, Buton Tengah, Buton Selatan).

### Processing

[`scripts/sdgs/build_sdgs.py`](../../scripts/sdgs/build_sdgs.py) (function `rural_access`). The input `rai_wahyuni2022_tableA1.csv` is Table A1 copied from the article PDF as printed (473 districts), by a script kept with the raw data.

1. Maps the paper's codes (BPS codes before the 2022 Papua split) to `districtID` through `districtID_old` in `gdp/gdp.csv` (all codes match).
2. Removes printed values of 0.0 that are not measurements (flag `implausible_removed`, 72 values):
   * a 0.0 followed in a later year by 10 or more: the district was not yet in the maps used. Example: Gorontalo City, 0.0 in 2014 and 2018, then 99.6. This covers Malaka, Penukal Abab Lematang Ilir, Pesisir Barat, Pangandaran, Kolaka Timur, Mamuju Tengah, Pulau Taliabu, Manokwari Selatan and Pekalongan City (2014 and 2018), and Kepulauan Anambas, Batam City, Wakatobi and Maybrat (2014);
   * 0.0 in all four years outside Papua and West Papua: the five districts of North Kalimantan (recoded when the province was formed in 2012), Kepulauan Meranti, Musi Rawas Utara, Mahakam Ulu, Banggai Laut, Morowali Utara, and the cities of Cilegon and Makassar.
   
   All-zero rows in Papua and West Papua (Mappi, Asmat, Mamberamo Raya, Nduga, Puncak, Intan Jaya) are kept: these remote districts have almost no national or provincial roads.
3. The other values are kept as printed. Some cities change a lot between 2014 or 2018 and 2019 (Pangkal Pinang 0.2 → 85.4, Parepare 6.9 → 73.3, Sorong City 88.2 → 31.8), probably because of changes in the road map or the urban classification.

In the [SDG atlas](../../atlas/sdgs/README.md) the RAI is shown as an indicator but is not part of the Goal 9 score or the SDG index: with only four years it would make the index jump between 2020 and 2021.

## Manufacturing share (9.2.1)

### Source

* **BPS (Statistics Indonesia):** GRDP of districts by industry (*PDRB kabupaten/kota menurut lapangan usaha*, 17 categories A–U), constant 2010 prices, billion IDR. Retrieved from the BPS Web API (SIMDASI) and combined into one table (`pdrb_kabkota_sektor_adhk.csv`, dated 4 December 2026). Districts carry the old BPS code (`districtID_old`).
* **Licence:** BPS terms of use. Cite BPS when you use these data.

### Coverage

* **Years:** 2015–2025. 2024 and 2025 are BPS preliminary figures (flag `preliminary`).
* **Districts:** all 514 from 2023. In 2015–2022, 24–27 districts have no value (flag `not_in_source`): Raja Ampat, Sorong City, South Sorong, Maybrat and parts of Sorong and Tambrauw (Southwest Papua), the districts of South Papua, Central Papua and Papua Pegunungan, Aru Islands in 2019, and Pegunungan Arfak in 2016–2019 (no category C in the source).

### Processing

[`scripts/sdgs/build_sdgs.py`](../../scripts/sdgs/build_sdgs.py) (function `manufacturing_share`):

1. Keeps 2015–2025 and checks that all rows are at constant prices and that no district, year and category appears twice.
2. Maps the old BPS code to `districtID` through `districtID_old` in `gdp/gdp.csv` (all codes match).
3. Share = 100 × category C (*Industri Pengolahan*) / sum of all categories of the district and year. The sum equals GRDP in [`gdp/gdp.csv`](../../gdp/gdp.csv) (largest difference in the share: 0.02 percentage points).

### Known breaks in the source

These come from BPS and are kept as published:

* Anambas Islands, 2018: manufacturing falls from 1,601 to 15 billion IDR (share from 12% to 0.1%), probably a change in how oil and gas processing is classified.
* Southwest Maluku, 2021: manufacturing rises from 10 to 188 billion IDR (share from 1% to 15%).
* Morowali 2018, Central Halmahera 2020–2021 and Sumbawa 2025: the share rises with new nickel and copper smelters.

## Villages with a 4G/5G signal (Podes)

Percent of villages where the strongest mobile internet signal is 5G, 4G or LTE. SDG 9.c.1 is the share of the *population* covered by a mobile network, by technology; this counts villages, so it is a proxy. Higher is better. In 2024 the question was asked only in villages with a mobile phone signal; villages without one count as without 4G/5G. All 514 districts, both years. The median district is 93.4% in 2024 and 94.7% in 2025; 95 and 114 districts have 100%. The lowest values are in the Papua highlands: Intan Jaya, Puncak, Nduga and Dogiyai have 0–1% in at least one of the two years.

* **Source:** BPS provincial publications *Statistik Potensi Desa Provinsi …*, editions 2024 (Podes 2024) and 2025 (Pemutakhiran Podes 2025), district tables read from the PDFs and checked against the printed totals. Sources, processing, gaps and comparability are described in [`sdgs/PODES.md`](../PODES.md). **Licence:** BPS terms of use; cite BPS.
* **In the atlas:** shown, but not part of a goal score or the SDG index (only 2024 and 2025).

## How to use

```python
import pandas as pd

URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/main"
m = pd.read_csv(f"{URL}/sdgs/goal09_industry/manufacturing_share.csv")
m.nlargest(10, "manuf_2025")[["districtID", "district", "manuf_2025"]]

# RAI with its flags (not_applicable for cities without rural population)
s = pd.read_csv(f"{URL}/sdgs/sdgs.csv.gz", keep_default_na=False, na_values=[""])
rai = s[s["indicator"] == "rural_access"]
rai.groupby("year")["flag"].value_counts()
```
