# Podes indicators: villages by district, 2024 and 2025

Thirteen SDG indicators in [`sdgs.csv.gz`](sdgs.csv.gz) come from the village potential census (*Potensi Desa*, Podes) of BPS Statistics Indonesia: Podes 2024 and its 2025 update (*Pemutakhiran Podes 2025*). Each one is a **percent of villages** (*desa* and *kelurahan*, including the few UPT/SPT settlement units) in the district, not a percent of people or households.

| Code | Goal | Target | Indicator | Direction |
| --- | --- | --- | --- | --- |
| `village_water_pollution` | 6 | 6.3 (supporting) | Villages with water pollution | lower is better |
| `village_clean_cooking` | 7 | 7.1 (proxy for 7.1.2) | Villages where most families cook with electricity, LPG (any cylinder size), city gas or biogas | higher is better |
| `village_4g_signal` | 9 | 9.c (proxy for 9.c.1) | Villages with a 5G/4G/LTE mobile internet signal | higher is better |
| `village_air_pollution` | 11 | 11.6 (supporting) | Villages with air pollution | lower is better |
| `village_pollution` | 11 | 11.6 (supporting) | Villages with any environmental pollution (water, soil or air): 100 minus the villages without pollution | lower is better |
| `village_natural_disaster` | 13 | 13.1 (supporting) | Villages hit by at least one natural disaster: 100 minus the villages without a disaster | lower is better |
| `village_early_warning` | 13 | 13.1 (supporting) | Villages with a natural disaster early warning system | higher is better |
| `village_waste_collected` | 11 | 11.6 (proxy for 11.6.1) | Villages where most families have their waste collected (2024 only) | higher is better |
| `village_waste_recycling` | 12 | 12.5 (proxy for 12.5.1) | Villages with waste processing or recycling | higher is better |
| `village_waste_to_water` | 14 | 14.1 (supporting) | Villages where most families dump their waste into a river, canal, lake, the sea or a drainage ditch (2024 only) | lower is better |
| `village_crime` | 16 | 16.1 (supporting) | Villages with at least one crime in the last year: 100 minus the villages without crime (2024 only) | lower is better |
| `village_murder` | 16 | 16.1 (proxy for 16.1.1) | Villages with a murder in the last year (2024 only) | lower is better |
| `village_mass_fight` | 16 | 16.1 (supporting) | Villages with a mass fight (*perkelahian massal*) in the last year | lower is better |

The year is the edition: **2024** = Podes 2024 (a full census of all villages), **2025** = Pemutakhiran Podes 2025. Waste disposal, crime and murder are only in the 2024 publications.

## Source

* **BPS provincial offices**, *Statistik Potensi Desa Provinsi …* (DKI Jakarta: *Statistik Potensi Kelurahan Provinsi DKI Jakarta*), editions 2024 and 2025, one publication per province and edition (76 PDFs). The national publication *Statistik Potensi Desa Indonesia* gives provinces only; the provincial publications give the same tables by district.
* Downloaded as PDF through the BPS Web API (https://webapi.bps.go.id/) by the maintainers on 13 December 2026. The publication ids are listed at the end of this page.
* Tables used (numbers vary a little by province): type of cooking fuel used by most families (2024: 3.2; 2025: 2.3), mobile internet signal (7.3; 4.7), environmental pollution (14.2; 2.5), natural disaster mitigation (15.1; 8.1), natural disasters (15.2; 8.2), environmental conservation and waste processing (3.6; 2.7) and mass fights (18.2; 8.5); 2024 only: place of waste disposal of most families (3.5) and crime by type (18.4).
* **Licence:** BPS terms of use. Cite BPS (*Statistik Potensi Desa Provinsi …*, the edition year) when you use these data.

## Processing

The PDFs, the scripts that read them and the intermediate tables are kept by the maintainers outside this repository; only the district values are published here. The steps:

1. **Reading the tables.** Values are read from the word positions on each PDF page and placed in their column by the printed column numbers "(1) (2) …". The publications of DKI Jakarta 2024, West Papua 2024 and Southeast Sulawesi 2025, and some pages of Bengkulu 2024, are scanned images without text; they were read by optical character recognition (the macOS Vision text recogniser and RapidOCR, several passes per page, with the reading of each word chosen by vote).
2. **Checks.** For every table and province: one row per district plus the province total; the rows of each column add up to the printed province total; categories that exclude each other add up to the printed "Jumlah"; and the number of villages of a district is the same in every table. A column that fails a check is not corrected by guessing: it is dropped, and the indicator has no value for that province and year (see *Gaps*).
3. **Corrections proven by other numbers.** A few misprints are replaced only where other figures in the same publication prove the right value, for example a printed total of 1,476 for 3,476 in a Central Java 2024 table (the rows add up to 3,476, and 5,087 + 3,476 = 8,563 villages). Where the text of a printed total cannot be read (Bengkulu 2024, pollution) it is computed from the rows; for that table all values and totals were compared with the page image. The same rule fixed four cells of the newer tables: in the mass fight tables of 2024, Cilacap (printed "–", 4; the rows then add up to the printed total, and table 18.1 of the same publication counts the same villages) and Lebak (printed "–", 6); in the environmental management table of Highland Papua 2025, Tolikara (printed "–", 2: "Ada" plus "Tidak ada" must equal the villages). The crime and mass fight tables of Bengkulu 2024 have totals that cannot be read; they are computed from the rows. The mass fight table of West Papua 2024 is a scanned page that the OCR could not read reliably; its 24 numbers were typed from the page image and pass the same checks. Riau 2025 prints only the cooking fuel columns that are used (LPG 12 kg, LPG 3 kg, city gas); they add up to the printed total, so the other fuels are 0.
4. **Districts.** Rows are matched to `districtID` by their order in the table, which follows the BPS district code in every province (checked for all 514 districts; the names that differ are official renamings: Mamuju Utara → Pasangkayu, Maluku Tenggara Barat → Kepulauan Tanimbar, Toba Samosir → Toba).
5. **Percent.** Each count is divided by the number of villages of the district: in 2024 villages with plus villages without a base transceiver station (BTS); in 2025 the "Jumlah" of the signal table. Both equal the "Jumlah" of the cooking fuel table in every district that has one. Values are rounded to 2 decimals. Indonesia: 84,276 villages in 2024 and 84,139 in 2025.

## Gaps

Missing values carry the flag `not_in_source` in `sdgs.csv.gz`.

| Indicator | Year | Province (districts) | Reason |
| --- | --- | --- | --- |
| `village_clean_cooking` | 2024 | West Java (27) | The continuation page prints some digits as dashes ("43–"); the values cannot be read |
| `village_clean_cooking` | 2025 | North Maluku (10) | The publication has no table of cooking fuel by type |
| `village_water_pollution` | 2024 | Banten (8) | The rows add up to 239, the printed total is 319 (Tangerang regency is printed "–") |
| `village_early_warning` | 2024 | Banten (8) | The rows add up to 104, the printed total is 112 |
| `village_air_pollution` | 2024 | West Papua (7) | The rows add up to 10, the printed total is 4 |

## Comparing 2024 and 2025

* **Natural disasters** cover different periods: 2023 to April 2024 (Podes 2024) and January 2024 to May 2025 (2025 update). The periods overlap and differ in length, so the two years are not comparable. The indicator includes geophysical hazards (earthquakes, volcanic eruptions, tsunami) as well as climate-related ones.
* **Papua 2025.** In nine districts of Papua, Central Papua and Highland Papua (Mamberamo Raya, Dogiyai, Nabire, Paniai, Nduga, Jayawijaya, Mamberamo Tengah, Yalimo, Pegunungan Bintang) some villages could not be surveyed in 2025 for security and other reasons; the percent is of the villages surveyed.
* **Villages, not people.** A village counts once whatever its population, so the percent of villages is not the percent of the population of the district.
* **Waste dumped into water.** `village_waste_to_water` adds two answers of the waste disposal table: river, irrigation canal, lake or sea, and drainage ditch. Central Sulawesi 2024 prints the two as one column, so its value is that column.
* **Waste processing or recycling.** Neither table states a reference period; the 2025 column is "sampah/limbah", the 2024 column "sampah".
* **Crime is reported by the village head**, not taken from police records. Crime that is not reported to the village office is not counted, which probably explains the low values in the remote highlands of Papua. In cities with few kelurahan one murder or mass fight moves the percent a lot (Cimahi City: 4 of 15 kelurahan with a murder in 2024).
* **Mobile signal 2024.** In 2024 the internet signal was asked only in villages with a mobile phone signal; villages without one are counted as without a 4G/5G signal, as in 2025.

## Publications

| ID | Province | BPS domain | 2024 edition: publication id (release date) | 2025 edition: publication id (release date) |
| --- | --- | --- | --- | --- |
| 11 | Aceh | 1100 | `8d70bca920aa512d63f10a2d` (2024-12-27) | `3fb6d6db6f2cf3b4e870459b` (2025-12-31) |
| 12 | North Sumatera | 1200 | `94b6d36f75014b423258587d` (2024-12-31) | `6a110e1d76d45cd9ab1ad897` (2025-12-30) |
| 13 | West Sumatera | 1300 | `231d78863caffde657439713` (2025-01-31) | `4b714c14c1e3fa8fba64f0dd` (2026-01-30) |
| 14 | Riau | 1400 | `63c978ccd4399b9ea39ba7a8` (2025-01-15) | `b526525c73baf5182ba0c7cd` (2025-12-22) |
| 15 | Jambi | 1500 | `f160be800e129b01e2494430` (2024-12-23) | `aa54922e27683629fa280379` (2025-12-23) |
| 16 | South Sumatera | 1600 | `b38b9ebcc91f40ba14b57210` (2024-12-31) | `312880b6e673c26a80c33fc4` (2025-12-16) |
| 17 | Bengkulu | 1700 | `9b6b5b560a541d05b8adac6f` (2024-12-20) | `d5f794bc0103e5a4933a4e06` (2025-12-22) |
| 18 | Lampung | 1800 | `b80dda48bfdbf74f322e4f47` (2024-12-30) | `d35e3bf890ed2b26fd1732d5` (2025-12-30) |
| 19 | Bangka Belitung Islands | 1900 | `eda142d254814b2ec262bdf4` (2024-12-20) | `b01ac72dc46159b97e6b2598` (2025-12-23) |
| 21 | Riau Islands | 2100 | `8914bdcf00d0306ff093e52c` (2024-12-30) | `37b814ef2ae11d7a15ec4cb9` (2025-12-22) |
| 31 | DKI Jakarta | 3100 | `38a7b9fef8e5b2c81715a883` (2024-12-11) | `b1f425e1dea54e2618d58a72` (2025-12-15) |
| 32 | West Java | 3200 | `1f6b4fbd4df3649dad58ac22` (2024-12-27) | `b2685ac47b229eca03719350` (2025-12-30) |
| 33 | Central Java | 3300 | `6b167fa005f88e6ca347e7cc` (2025-02-03) | `b3cd491df3566e882bc80ce1` (2026-02-11) |
| 34 | Yogyakarta | 3400 | `fb81523dbe9308b10ae1ab31` (2024-12-11) | `d8c0d81862caaa1821980d3a` (2025-12-19) |
| 35 | East Java | 3500 | `91c431a34437ec9ae06c4c70` (2024-12-18) | `3bd5528c9cd5667bf53f425a` (2025-12-10) |
| 36 | Banten | 3600 | `0bcbc8d9a8c4cfb93b8962c1` (2024-12-11) | `44fa9d97c5ae7a3186fb3ac9` (2025-12-31) |
| 51 | Bali | 5100 | `1bf44db739d2196db1f0d3fc` (2024-12-24) | `659028a270dad1bcd6275284` (2025-12-30) |
| 52 | West Nusa Tenggara | 5200 | `42c8af2ba2890761dbc445db` (2024-12-31) | `824d1a6b2b3b548aea0dd629` (2025-12-19) |
| 53 | East Nusa Tenggara | 5300 | `85073a4e63ff92d7bf956366` (2024-12-31) | `4a06c5363a458a53126ad23a` (2025-12-17) |
| 61 | West Kalimantan | 6100 | `395a9a975ecf259933ffbdcb` (2024-12-30) | `b24597b0c89792bd496ebc11` (2025-12-30) |
| 62 | Central Kalimantan | 6200 | `cdfacd34072263c22d5ae8e4` (2024-12-31) | `f65354050663f25614db767a` (2025-12-30) |
| 63 | South Kalimantan | 6300 | `276a6dcc47b421eed201450d` (2024-12-20) | `19b4856cba230b2b46985fba` (2025-12-29) |
| 64 | East Kalimantan | 6400 | `0ec0cb6478b68b4754831bf3` (2024-12-30) | `9315113a9c9ec59750c6955b` (2025-12-30) |
| 65 | North Kalimantan | 6500 | `c2c9a0886f54f6ae6c92ba11` (2024-12-13) | `55c4120228e69e3511b5fc12` (2025-12-18) |
| 71 | North Sulawesi | 7100 | `e5f67f12b9c74641abce2db8` (2024-12-31) | `a871bd4eb2fe02532e3c8141` (2025-12-30) |
| 72 | Central Sulawesi | 7200 | `7ef3d1700b94281d4292cdd6` (2024-12-30) | `cc094bfa658c9d3fdc8e848e` (2025-12-31) |
| 73 | South Sulawesi | 7300 | `20df35cf23b6719bde83c0b5` (2025-02-19) | `26b15da2f9c831efa5cf95fb` (2026-03-03) |
| 74 | Southeast Sulawesi | 7400 | `e6547eea1e3544648a004e6e` (2025-01-31) | `3c9ae9a6141063267c1a352d` (2026-01-09) |
| 75 | Gorontalo | 7500 | `1e483cd36f9f640c76668bf0` (2024-12-31) | `8404299df45fffcd95449f36` (2025-12-31) |
| 76 | West Sulawesi | 7600 | `b5ab448b7d4b8c95f0ea2fb9` (2024-12-27) | `11275eed0e7ea59fb9f9674a` (2025-12-31) |
| 81 | Maluku | 8100 | `07aa948b2bcf55e6a09cb5c2` (2025-01-30) | `d93a2c8bc3cadf31066b3cd3` (2026-01-09) |
| 82 | North Maluku | 8200 | `aee35d6cd250fb7b3a93577a` (2024-12-30) | `6ef48fcd2dca9961b2a4e62d` (2025-12-31) |
| 91 | West Papua | 9100 | `034e5db2bd06b04b4d86ea47` (2025-02-24) | `a66c573e816f510dbfa54c11` (2025-12-30) |
| 92 | Southwest Papua | 9100 | `0d68cd601d0de0c63ecfa5af` (2025-02-24) | `a52fab752d79d9fda8062137` (2025-12-30) |
| 94 | Papua | 9400 | `37580f67f1a68d0cae7043af` (2024-12-27) | `aca40b261139c02b0e4ccb18` (2025-12-19) |
| 95 | South Papua | 9400 | `ef86124facfe5bf3a4458d1f` (2024-12-27) | `b5fb024fe4bd0cc28d4b6441` (2025-12-19) |
| 96 | Central Papua | 9400 | `b02d8c80e5986a667f9c1406` (2024-12-27) | `16e53e3e6025622bb1730e27` (2025-12-19) |
| 97 | Papua Pegunungan | 9400 | `93839ab730bc63f6654ed388` (2024-12-27) | `cb1e4ad907c9c62406f65dd5` (2025-12-19) |

A publication can be found on the website of the BPS province (domain) by its title, or through the BPS Web API (`view/domain/<domain>/model/publication/id/<publication id>`).
