# Sustainable Development Goals (SDGs) indicators

District-level indicators for the 17 Sustainable Development Goals (*Tujuan Pembangunan Berkelanjutan*, TPB) for the 514 districts. The folder starts with **Goal 1 (No poverty)**; other goals are added as their district data is collected (see [`ROADMAP.md`](../ROADMAP.md), section 5).

## Files

| File | Content | Stored |
| --- | --- | --- |
| `sdgs.csv` | All indicators in **long format**: one row per district, year and indicator (35,466 rows: 514 districts × 23 years × 3 indicators) | GitHub |
| `indicators.csv` | One row per indicator: code, short code, goal, target, SDG code, English and Indonesian names, unit, direction, source and source URL, years | GitHub |
| `poverty_p0.csv`, `poverty_p1.csv`, `poverty_p2.csv` | The same values in **wide format**, one file per indicator: 514 rows, one column per year (`p0_2004` … `p0_2026`), like `gdp/gdp.csv`. Generated from `sdgs.csv`; no flags | GitHub |

### Columns of `sdgs.csv`

The file starts with the standard identifier columns (`districtID` … `nameID`, see the data dictionary in the main [`README.md`](../README.md)), followed by:

| Column | Description |
| --- | --- |
| `year` | Year of the value |
| `indicator` | Indicator code, described in `indicators.csv` (e.g. `poverty_p0`) |
| `value` | The value, in the unit given in `indicators.csv`. Empty when there is no value |
| `source` | Short name of the source (`BPS`) |
| `flag` | Empty for a normal value. `not_in_source`: the source table has no value (mostly districts not yet formed). `implausible_removed`: the source value is impossible and was removed (see *Known issues*). `preliminary` and `estimate` are reserved for later indicators |

**Which file to use.** `sdgs.csv` is the main file: all indicators in one table, with flags, and the source for the GeoExplorer. The wide files are copies for spreadsheets and for merging with the other wide files in this repository. Both are written by the same script, and the validator checks that they hold the same values.

## Indicators

### Goal 1: No poverty (target 1.2)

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

[`scripts/sdgs/build_sdgs.py`](../scripts/sdgs/build_sdgs.py) builds `sdgs.csv` from the BPS tables as downloaded:

1. Reads P0 2004–2022 from the combined table and P0 2023–2026, P1 and P2 from the yearly tables; drops province rows and the notes under each table.
2. Matches districts by name, because the BPS tables have no codes: names are compared with `district_bahasa` in `gdp/gdp.csv` after removing case, spaces and punctuation. Old names in the 2004–2022 table are mapped: *Pontianak* → Mempawah (6104), *Mahakam Hulu* → Mahakam Ulu, *Karang Asem* → Karangasem, *Nduga \** → Nduga. All 514 districts match in every table.
3. Stops if a district appears twice in a year or if any row breaks P2 ≤ P1 ≤ P0.
4. Writes the long file with flags for missing and removed values, then one wide file per indicator. Values are otherwise unchanged.

## Known issues

* **Sorong (9202), 2004, P1:** the BPS table gives 117.7, above P0 (53.7). P1 cannot exceed P0, so the value is removed (`flag = implausible_removed`). P0 and P2 for that year are kept.
* **Muna Barat, Buton Tengah and Buton Selatan, 2016:** BPS publishes P0 but not P1 or P2 (`flag = not_in_source`).
* **Comparisons over time:** each value is measured against the poverty line of that district and year. Check the BPS metadata for changes in method before reading long trends.

## How to use

```python
import pandas as pd

URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/main"
sdgs = pd.read_csv(f"{URL}/sdgs/sdgs.csv")
indicators = pd.read_csv(f"{URL}/sdgs/indicators.csv")

# One column per indicator (wide), for one year
p = (sdgs[sdgs["year"] == 2025]
     .pivot_table(index="districtID", columns="indicator", values="value")
     .reset_index())

# Next to GDP per capita (wide file: one column per year)
gdp_pc = pd.read_csv(f"{URL}/gdp/gdp_pc.csv")[["districtID", "grdp_pc_2024"]]
df = p.merge(gdp_pc, on="districtID")

# Or the wide file of one indicator: one row per district, one column per year
p0 = pd.read_csv(f"{URL}/sdgs/poverty_p0.csv")
p0[["districtID", "district", "p0_2004", "p0_2026"]].head()
```
