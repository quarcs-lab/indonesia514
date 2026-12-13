# Goal 10: Reduced inequalities

District inequality indicator for Goal 10 (*reduce inequality within and among countries*). The format, flags and the long file shared by all goals are described in [`sdgs/README.md`](../README.md).

## Files in this folder

| File | Content |
| --- | --- |
| `gini_ratio.csv` | Gini ratio in wide format: 514 rows, identifier columns, then `gini_2010` … `gini_2026` |

The same values, with flags, are in the long file [`sdgs/sdgs.csv.gz`](../sdgs.csv.gz) (indicator `gini_ratio`).

## Indicators

| Code | Indicator | Unit | Target | Years |
| --- | --- | --- | --- | --- |
| `gini_ratio` | Gini ratio of household expenditure per capita. *Rasio Gini* | index (0–1) | 10.1 (supporting) | 2010–2026 |

0 means everyone has the same expenditure per capita, and 1 means one person has all of it. Lower is read as better. The global indicator for target 10.1, SDG 10.1.1 (growth of expenditure of the bottom 40%), is not published for districts.

## Source

* **BPS provincial offices**, BPS Web API (https://webapi.bps.go.id/). BPS publishes no district Gini in its national tables (domain 0000 has provinces only). Each provincial office publishes one for its districts, in its own domain and with its own variable number, e.g. Central Java domain 3300 var 58 and West Java domain 3200 var 951. The 33 tables used are listed in `GINI_TABLES` in [`scripts/sdgs/build_sdgs.py`](../../scripts/sdgs/build_sdgs.py).
* The Gini is computed by BPS from the National Socio-Economic Survey (Susenas). Where a table gives March and September values (Riau Islands, West Sulawesi), March is used, as in the other tables.
* Downloaded by the maintainers on 12 December 2026 (file `gini_kabkota_bpsprov_api.csv`, with the script `fetch_gini_kabkota.py`).
* **Licence:** BPS terms of use. Cite BPS when you use these data.

## Coverage

Not every district has a value. Missing values have flag `not_in_source`.

| Years | Districts with a value |
| --- | --- |
| 2010 | 193 |
| 2011–2017 | 303–354 |
| 2018–2025 | 420–479 |
| 2026 | 166 (published so far) |

* **Aceh (23 districts) and Gorontalo (6):** no district table in the API (Aceh publishes urban/rural only, Gorontalo the province only). No values.
* **South, Central and Highland Papua:** values until 2023, from the table of the Papua office. These provinces have no domain in the API yet.
* **Other gaps:** Riau only 2018–2021; Central Java 2016–2020; Jakarta 2023–2024; West Sulawesi only 2014–2020; Bangka Belitung, East Java, West and East Nusa Tenggara and Maluku from 2018; DI Yogyakarta 2014–2024.

## Processing

[`scripts/sdgs/build_sdgs.py`](../../scripts/sdgs/build_sdgs.py) (function `gini_ratio`):

1. The tables list districts by name only, written in many ways ('Kab. Jembrana', '3301 Kabupaten Cilacap', 'TANAH LAUT'). Names are matched to `district_bahasa` in [`gdp/gdp.csv`](../../gdp/gdp.csv) within the province of the table. Short or old names are listed in `GINI_ALIASES`, for example Tanjab Barat, Sidrap, Pangkep, Pasangkayu (Mamuju Utara) and Kepulauan Tanimbar (Maluku Tenggara Barat). The script stops if a label is neither a district nor the province row.
2. A district-year found in two tables must have the same value. This applies to the West Papua office, whose tables for West Papua and Southwest Papua overlap, and to the Papua office.
3. Values are kept as published, with 2 decimals in some older years and 3 in others.

**Left out:** the older East Kalimantan table (domain 6400, var 41, 1996–2014, which also covered North Kalimantan). It holds impossible values: Bontang 2006 = 26.0, and city values of 0.08–0.14 in 2005–2011 (e.g. Samarinda 2011 = 0.076), far below every other city. East Kalimantan therefore starts in 2015 (var 549) and North Kalimantan in 2018 (domain 6500). The table of South Sumatra with expenditure shares (var 875) repeats the Gini of var 623 and is not used.

## Values

86% of the values are between 0.25 and 0.40. District Gini values come from Susenas samples of a few hundred households per district, so in many districts they move by 0.05–0.10 from one year to the next. Use averages over several years when comparing districts. The lowest values (0.11–0.20) are in the Papua highlands (Nduga, Puncak, Yalimo), Southwest Maluku and Bangka Belitung. The highest (0.50–0.54) are in North Jakarta (2021–2022), Yogyakarta City (2022), South Sorong (2025), Central Buton (2018) and Parepare (2014).

## In the atlas

The [SDG atlas](../../atlas/sdgs/README.md) shows the Gini ratio, but it is not part of a Goal 10 score or the SDG index. Counted, the 29 districts of Aceh and Gorontalo would have no index in any year.

## How to use

```python
import pandas as pd

URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/main"
gini = pd.read_csv(f"{URL}/sdgs/goal10_inequality/gini_ratio.csv")
gini[["districtID", "district", "gini_2018", "gini_2025"]].describe()
```
