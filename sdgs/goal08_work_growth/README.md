# Goal 8: Decent work and economic growth

District economic growth indicator for SDG target 8.1 (*sustain per capita economic growth in accordance with national circumstances*). The format, flags and the long file shared by all goals are described in [`sdgs/README.md`](../README.md).

## Files in this folder

| File | Content |
| --- | --- |
| `gdp_pc_growth.csv` | Growth of real GRDP per capita in wide format: 514 rows, identifier columns, then `gdppcg_2021` … `gdppcg_2025` |

The same values, with flags, are in the long file [`sdgs/sdgs.csv`](../sdgs.csv) (indicator `gdp_pc_growth`).

## Indicators (target 8.1)

| Code | Indicator | Unit | SDG code | Years |
| --- | --- | --- | --- | --- |
| `gdp_pc_growth` | Annual growth rate of real GRDP per capita. *Laju pertumbuhan PDRB per kapita riil* | percent change | 8.1.1 | 2021–2025 |

Higher is read as better, as in the SDG target. In districts with large mines or smelters, growth follows output of one plant and can be very high or negative (see below).

## Sources

Both come from the BPS Web API (https://webapi.bps.go.id/), downloaded by the maintainers:

* **GRDP:** GRDP of districts by expenditure at constant 2010 prices (*PDRB kabupaten/kota menurut pengeluaran, ADHK 2010*), billion IDR, the row `PDRB` (total). File `gdp_514_spending_real_long.csv`. The values are identical to [`gdp/gdp.csv`](../../gdp/gdp.csv).
* **Population:** *Jumlah Penduduk menurut Kabupaten/Kota* (BPS Web API, domain 0000, variable 2790, age group total), the population projection based on the 2020 Population Census (SP2020), 2020–2026. Downloaded on 12 December 2026. For each year the 514 districts add up to the national total. The API also lists 26 Papua districts a second time under their pre-2022 codes, with the same values; those rows are not used.
* **Licence:** BPS terms of use. Cite BPS when you use these data.

## Coverage

* **Years:** 2021–2025. Growth needs the previous year, and the SP2020 population series starts in 2020.
* **Districts:** all 514 in every year. No value is missing.
* **Preliminary:** 2024 and 2025 use preliminary GRDP (*angka sementara* and *angka sangat sementara*) and have flag `preliminary`.

## Processing

[`scripts/sdgs/build_sdgs.py`](../../scripts/sdgs/build_sdgs.py) (function `gdp_pc_growth`):

1. Keeps the rows `PDRB` at constant prices and the district rows of the population table, 2020–2025, and checks that every district has a positive value in every year.
2. GRDP per capita = GRDP / population.
3. Growth in year *t* = 100 × (per capita *t* / per capita *t*−1 − 1).

Check: GRDP and population summed over the 514 districts give per capita growth of 2.73% (2021), 4.17% (2022), 4.02% (2023), 3.92% (2024) and 4.06% (2025).

## Large values

These follow BPS GRDP and are kept as published:

* Central Halmahera: +156.8% (2021), +98.0% (2022), +59.1% (2025), nickel processing at Weda Bay.
* Morowali, North Morowali, Konawe, South and East Halmahera: 10–50% in several years, nickel smelters.
* Mimika: +35.3% (2021) and −27.1% (2025), copper mine output.
* Penajam Paser Utara: +23.7% (2023), −28.7% (2025).

The atlas scores use the 2.5th and 97.5th percentiles as bounds, so these values do not stretch the scale.

## Why not `gdp/gdp_pc.csv`

`gdp/gdp_pc.csv` is not used here. Compared with GRDP / population from the BPS Web API (2020–2024), about 463 districts agree within 1%, but:

* 30 districts in Papua and West Papua hold the values of another district (e.g. the row of Jayapura City holds the values of Mimika), probably from the 2022 code change;
* the 11 districts of Jambi are at current prices from 2016 onwards, not constant prices.

## In the atlas

The [SDG atlas](../../atlas/sdgs/README.md) shows this indicator, but it is not part of a Goal 8 score or the SDG index yet: with only 2021–2025 it would cut the index to 2021–2024. It will count once population for 2010–2019 is added.

## How to use

```python
import pandas as pd

URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/main"
g = pd.read_csv(f"{URL}/sdgs/goal08_work_growth/gdp_pc_growth.csv")
g[["districtID", "district", "gdppcg_2021", "gdppcg_2025"]].describe()
```
