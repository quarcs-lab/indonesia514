# Goal 1: No poverty

District poverty indicators for SDG target 1.2 (*by 2030, reduce at least by half the proportion of men, women and children of all ages living in poverty in all its dimensions according to national definitions*). The format, flags and the long file shared by all goals are described in [`sdgs/README.md`](../README.md).

## Files in this folder

| File | Content |
| --- | --- |
| `poverty_p0.csv` | P0 in wide format: 514 rows, identifier columns, then `p0_2004` … `p0_2026` |
| `poverty_p1.csv` | P1 in wide format: `p1_2004` … `p1_2026` |
| `poverty_p2.csv` | P2 in wide format: `p2_2004` … `p2_2026` |

The same values, with flags, are in the long file [`sdgs/sdgs.csv.gz`](../sdgs.csv.gz) (indicators `poverty_p0`, `poverty_p1`, `poverty_p2`).

## Indicators (target 1.2)

| Code | Indicator | Unit | SDG code | Years |
| --- | --- | --- | --- | --- |
| `poverty_p0` | Poverty headcount ratio (P0): share of the population below the poverty line. *Persentase penduduk miskin* | percent | 1.2.1 | 2004–2026 |
| `poverty_p1` | Poverty gap index (P1): how far the poor are below the poverty line, on average. *Indeks kedalaman kemiskinan* | index | – (supports 1.2) | 2004–2026 |
| `poverty_p2` | Poverty severity index (P2): inequality among the poor. *Indeks keparahan kemiskinan* | index | – (supports 1.2) | 2004–2026 |

All three are lower-is-better. They are the Foster–Greer–Thorbecke measures computed by BPS from the March Susenas against each district's own poverty line, so P0 compares the share of poor people, not a common income level. By construction P2 ≤ P1 ≤ P0.

## Source

* **BPS (Statistics Indonesia)**, Susenas (March):
  * P0: [Persentase Penduduk Miskin (P0) Menurut Kabupaten/Kota (Persen)](https://www.bps.go.id/id/statistics-table/2/NjIxIzI=/persentase-penduduk-miskin--p0--menurut-kabupaten-kota--persen-.html)
  * P1: [Indeks Kedalaman Kemiskinan (P1) Menurut Kabupaten/Kota](https://www.bps.go.id/id/statistics-table/2/NjIyIzI=/indeks-kedalaman-kemiskinan--p1--menurut-kabupaten-kota.html)
  * P2: [Indeks Keparahan Kemiskinan (P2) Menurut Kabupaten/Kota](https://www.bps.go.id/id/statistics-table/2/NjIzIzI=/indeks-keparahan-kemiskinan--p2--menurut-kabupaten-kota.html)
* **Downloaded:** P0 2004–2023 as one table (before June 2024); P0 2023–2026 and P1, P2 2004–2026 as one table per year on 11 December 2026. The 2023 values in both P0 downloads are identical.
* **Licence:** BPS terms of use. Cite BPS and the table when you use these data.

## Coverage

* **Years:** 2004–2026 (March of each year).
* **Districts:** all 514, with current codes. BPS publishes the tables on the current district list, so districts formed after 2004 have no value before they existed: 99 districts are empty in 2004, 17 in 2010–2014 and 3 in 2015. P0 is complete from 2016, P1 and P2 from 2017.

## Processing

[`scripts/sdgs/build_sdgs.py`](../../scripts/sdgs/build_sdgs.py) builds `sdgs/sdgs.csv.gz` from the BPS tables as downloaded:

1. Reads P0 2004–2022 from the combined table and P0 2023–2026, P1 and P2 from the yearly tables; drops province rows and the notes under each table.
2. Matches districts by name, because the BPS tables have no codes: names are compared with `district_bahasa` in `gdp/gdp.csv` after removing case, spaces and punctuation. Old names in the 2004–2022 table are mapped: *Pontianak* → Mempawah (6104), *Mahakam Hulu* → Mahakam Ulu, *Karang Asem* → Karangasem, *Nduga \** → Nduga. All 514 districts match in every table.
3. Stops if a district appears twice in a year or if any row breaks P2 ≤ P1 ≤ P0.
4. Writes the long file (`sdgs/sdgs.csv.gz`) with flags for missing and removed values, then the wide files in this folder. Values are otherwise unchanged.

## Known issues

* **Sorong (9202), 2004, P1:** the BPS table gives 117.7, above P0 (53.7). P1 cannot exceed P0, so the value is removed (`flag = implausible_removed`). P0 and P2 for that year are kept.
* **Muna Barat, Buton Tengah and Buton Selatan, 2016:** BPS publishes P0 but not P1 or P2 (`flag = not_in_source`).
* **Comparisons over time:** each value is measured against the poverty line of that district and year. Check the BPS metadata for changes in method before reading long trends.

## How to use

```python
import pandas as pd

URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/main"
p0 = pd.read_csv(f"{URL}/sdgs/goal01_no_poverty/poverty_p0.csv")
p0[["districtID", "district", "p0_2004", "p0_2026"]].head()
```
