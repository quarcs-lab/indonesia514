# Goal 7: Affordable and clean energy

District indicators for Goal 7 (*ensure access to affordable, reliable, sustainable and modern energy for all*). The format, flags and the long file shared by all goals are described in [`sdgs/README.md`](../README.md).

## Files in this folder

| File | Content |
| --- | --- |
| `electricity.csv` | Electric lighting in wide format: 514 rows, identifier columns, then `elec_2021` … `elec_2025` |
| `clean_cooking.csv` | Households cooking with clean fuel (BPS provincial *Statistik Kesejahteraan Rakyat*): `masakrt_2017` … `masakrt_2024` |
| `village_clean_cooking.csv` | Villages cooking with clean fuel (Podes): `masakbersih_2024`, `masakbersih_2025` |

The same values, with flags, are in the long file [`sdgs/sdgs.csv.gz`](../sdgs.csv.gz) (indicators `electricity`, `clean_cooking` and `village_clean_cooking`).

## Indicators

| Code | Indicator | Unit | Target | Years |
| --- | --- | --- | --- | --- |
| `electricity` | Households using electricity (PLN or non-PLN) as their source of lighting. *Persentase rumah tangga yang menggunakan listrik (PLN dan non-PLN)* | percent of households | 7.1 (proxy for 7.1.1) | 2021–2025 |
| `clean_cooking` | Households whose main cooking fuel is clean: electricity, LPG (any cylinder), city gas or biogas. *Persentase rumah tangga dengan bahan bakar utama memasak yang bersih* | percent of households | 7.1 (proxy for 7.1.2) | 2017–2024 |
| `village_clean_cooking` | Villages (desa/kelurahan) where most families cook with clean fuel: electricity, LPG, city gas or biogas. *Persentase desa/kelurahan yang sebagian besar keluarganya memasak dengan bahan bakar bersih* | percent of villages | 7.1 (proxy for 7.1.2) | 2024, 2025 |

The global indicator SDG 7.1.1 is the share of the *population* with access to electricity. This table counts *households*, so it is a proxy. Higher is better.

**Clean cooking (SDG 7.1.2)** is not published by BPS for districts in its national tables (domain 0000): they give the shares of cooking fuels for Indonesia as a whole only. The district values come instead from the provincial publications *Statistik Kesejahteraan Rakyat* (`clean_cooking`, households, 2017–2024) and from the village potential census (`village_clean_cooking`, villages, 2024–2025); both are described below.

## Source

* **BPS**, BPS Web API (https://webapi.bps.go.id/), national domain 0000, var 2832, *Persentase Rumah Tangga yang menggunakan Listrik (PLN/Non PLN)*.
* BPS computes it from the National Socio-Economic Survey (Susenas), March round.
* Downloaded by the maintainers on 12 December 2026 (file `air_sanitasi_listrik_kabkota_api.csv`, which also holds the tables of [Goal 6](../goal06_water_sanitation/README.md)).
* **Licence:** BPS terms of use. Cite BPS when you use these data.

## Coverage

489 districts have a value in every year. The 25 regencies listed below have no value (flag `implausible_removed`).

## Processing

[`scripts/sdgs/build_sdgs.py`](../../scripts/sdgs/build_sdgs.py) (function `household_access`):

1. Rows of level `kabkota` are kept and joined on `districtID` (the BPS code).
2. **Papua 2021–2023.** Under their new codes the 26 districts of the 2022 Papua split have no value for 2021–2023. The table also lists them under their old codes (level `kabkota_kode_lama`). These values are matched by name and used. Where both exist, they are equal; the script stops if they differ.
3. **Regencies with the name of a city removed.** In this table, each regency that shares its name with a city of the same province repeats the value of the city in every year. This includes values that are unlikely to be the same by chance, such as Solok 2025 = 99.64 and Kupang 2021 = 99.97. These are the regencies of Bandung, Bekasi, Bima, Blitar, Bogor, Cirebon, Gorontalo, Jayapura, Kediri, Kupang, Madiun, Magelang, Malang, Mojokerto, Pasuruan, Pekalongan, Probolinggo, Semarang, Serang, Solok, Sorong, Sukabumi, Tangerang, Tasikmalaya and Tegal. All 125 regency values (25 regencies × 5 years) are removed and flagged `implausible_removed`; the city values are kept. The script stops if a later download no longer shows this pattern, so the rule can be checked again. Mempawah (formerly Pontianak regency) has its own name in the table and is not affected.
4. Values are kept as published (2 decimals).

## Values

The national value is 99.2% (2021) to 99.6% (2025). The median district is 99.7% in 2021 and 99.99% in 2025, and 236 districts report 100% in 2025, so the indicator separates districts mainly in eastern Indonesia. The lowest values in 2025 are in Central Papua and Highland Papua: Dogiyai (26.8%), Pegunungan Bintang (26.8%), Intan Jaya (28.2%), Lanny Jaya (36.2%), Paniai (50.1%) and Yahukimo (52.9%).

## In the atlas

The [SDG atlas](../../atlas/sdgs/README.md) shows the indicator, but it is not part of a Goal 7 score or the SDG index. With data only from 2021, it would cut the index to 2021–2024.

## Households cooking with clean fuel (Statistik Kesejahteraan Rakyat)

Percent of households whose main cooking fuel is electricity, LPG (3 kg, 5.5 kg or 12 kg cylinders, including Bluegaz), city gas or biogas: the clean fuels of the WHO definition used for SDG 7.1.2. Kerosene, briquettes, charcoal, firewood and other fuels are not clean. The denominator is all households, including the 0.4–2% that do not cook at home. SDG 7.1.2 counts *people*, so this is a proxy. Higher is better.

* **Source:** BPS provincial offices, *Statistik Kesejahteraan Rakyat Provinsi …* (welfare statistics), editions 2017–2024: 34 provinces per edition and 38 in 2024. Each has a district table of households by main cooking fuel, from the March round of the National Socio-Economic Survey (Susenas) of the same year. The 276 PDFs were downloaded from the BPS Web API on 16 December 2026. **Licence:** BPS terms of use; cite BPS and the publication.
* **Reading the tables.** The layout differs between provinces and years. Some tables run over two pages, some are rotated, some list the fuels as rows and the districts as columns, some have no total column, and the 2024 edition hides unreliable cells as *NA*. The tables were read from the text layer of the PDFs. One rotated table (Bali 2018) is an image and was read by OCR. For every district the value is the sum of the clean-fuel columns. Where a clean cell is NA, the value is 100 minus the other fuels and the share not cooking. Where both a clean and an other cell are NA, the value is the midpoint between these two bounds (252 values, mostly 2024, flag `estimate`; median gap between the bounds 0.6 points, at most 2.5).
* **Check.** Each value read was compared with the district aggregate of the Susenas March microdata, computed by the maintainers with the same definition. These aggregates are not published. A value was kept only if it agrees within 0.06 points (an estimate: within its bounds). The published tables are those aggregates, so a value that is read correctly agrees; a disagreement points to a reading error or an error in the publication. Example: the 2024 West Sulawesi table swaps the labels of Majene and Polewali Mandar.
* **Coverage.** 3,705 of the 4,112 district-years have a value. 309 districts have a value in every year and 467 in at least six of the eight. Missing:
  * 282 district-years with flag `not_in_source`. In 260 of them the edition has no district table that separates the clean fuels: West Java 2017–2020 (urban and rural totals only), North Maluku 2018–2022 (electricity and LPG grouped with *Lainnya*), West Sulawesi 2017–2020 and Central Kalimantan 2017 (tables by household characteristics only), North Sumatra 2020 (no housing chapter), and DKI Jakarta 2018–2019, West Nusa Tenggara 2019 and North Sulawesi 2019 (no cooking-fuel table). The other 22 are rows that could not be read.
  * 125 district-years with flag `implausible_removed`: a value was read but did not pass the check. Most are whole tables whose published values differ from the survey aggregate: North Sumatra 2019 (by up to 20 points or more), East Java 2020 (by up to about one point), Bengkulu 2022, and Bangka Belitung 2017–2021, whose tables have no electricity column.
* **Values.** The median district rose from 74.8% (2017) to 94.1% (2024); the median change 2017–2024 was +11 points. In 2024, 60 districts are at 99% or more, and 13 at 0%, all in Papua and Maluku, where most households cook with firewood or kerosene (for example Jayawijaya, Nduga, Dogiyai and South Buru). Where kerosene was replaced by LPG late, the change is fast (Bima 2.9% in 2018, 85.2% in 2024; Karimun 13.8% in 2017, 86.6% in 2020). Some values move with the survey sample (Parigi Moutong 57.5% in 2018, 25.6% in 2019, 40.7% in 2020); they match the survey aggregate and are kept. Across districts, the 2024 household share and the Podes village share below have a rank correlation of 0.81.
* **Processing:** [`scripts/sdgs/build_sdgs.py`](../../scripts/sdgs/build_sdgs.py) (function `clean_cooking`) reads `kesra_masak_kabkota.csv`, one row per district and year with the value, the bounds of an estimate, the reason for a missing value and the page and row label in the publication. That file is written by the maintainers' script `build_kesra_masak_kabkota.py`; the PDFs, the OCR output and the script are kept outside the repository.
* **In the atlas:** shown, but not part of a goal score or the SDG index. Counted, the 407 district-years without a value (for example all of West Java in 2017–2020) would have no index.

## Villages cooking with clean fuel (Podes)

Percent of villages where the fuel used by *most families* for cooking is electricity, LPG (5.5 kg, 12 kg or 3 kg cylinders), city gas or biogas, the clean fuels of the WHO definition used for SDG 7.1.2. Kerosene, briquettes, charcoal, firewood and other fuels are not clean. Higher is better. A village counts as clean or not as a whole, so this is a proxy for the share of the population using clean fuels. 487 districts have a value in 2024 (none for the 27 districts of West Java, whose continuation page prints digits as dashes) and 504 in 2025 (none for the 10 districts of North Maluku, whose publication has no such table). The median district is 99.2% in 2024 and 100% in 2025, but 93 districts (2024) and 82 (2025) have 0%: almost all in eastern Indonesia (Papua, Nusa Tenggara, Maluku and Sulawesi) and on islands where LPG is not widely available, for example Simeulue, where most villages cook with kerosene.

* **Source:** BPS provincial publications *Statistik Potensi Desa Provinsi …*, editions 2024 (Podes 2024) and 2025 (Pemutakhiran Podes 2025), district tables read from the PDFs and checked against the printed totals. Sources, processing, gaps and comparability are described in [`sdgs/PODES.md`](../PODES.md). **Licence:** BPS terms of use; cite BPS.
* **In the atlas:** shown, but not part of a goal score or the SDG index (only 2024 and 2025).

## How to use

```python
import pandas as pd

URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/main"
elec = pd.read_csv(f"{URL}/sdgs/goal07_energy/electricity.csv")
elec.nsmallest(10, "elec_2025")[["district", "province", "elec_2025"]]
```
