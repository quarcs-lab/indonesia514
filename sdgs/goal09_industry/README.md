# Goal 9: Industry, innovation and infrastructure

District industrialisation indicator for SDG target 9.2 (*promote inclusive and sustainable industrialization and significantly raise industry's share of employment and gross domestic product*). The format, flags and the long file shared by all goals are described in [`sdgs/README.md`](../README.md).

## Files in this folder

| File | Content |
| --- | --- |
| `manufacturing_share.csv` | Manufacturing share of GRDP in wide format: 514 rows, identifier columns, then `manuf_2015` … `manuf_2025` |

The same values, with flags, are in the long file [`sdgs/sdgs.csv`](../sdgs.csv) (indicator `manufacturing_share`).

## Indicators (target 9.2)

| Code | Indicator | Unit | SDG code | Years |
| --- | --- | --- | --- | --- |
| `manufacturing_share` | Manufacturing value added as a share of GRDP, constant 2010 prices. *Proporsi nilai tambah industri pengolahan terhadap PDRB (ADHK 2010)* | percent | 9.2.1 | 2015–2025 |

Higher is read as better, as in the SDG target. A high share can also reflect one large plant (an LNG plant or a smelter) in a small economy.

## Source

* **BPS (Statistics Indonesia):** GRDP of districts by industry (*PDRB kabupaten/kota menurut lapangan usaha*, 17 categories A–U), constant 2010 prices, billion IDR. Retrieved from the BPS Web API (SIMDASI) and combined into one table (`pdrb_kabkota_sektor_adhk.csv`, dated 4 December 2026). Districts carry the old BPS code (`districtID_old`).
* **Licence:** BPS terms of use. Cite BPS when you use these data.

## Coverage

* **Years:** 2015–2025. 2024 and 2025 are BPS preliminary figures (flag `preliminary`).
* **Districts:** all 514 from 2023. In 2015–2022, 24–27 districts have no value (flag `not_in_source`): Raja Ampat, Sorong City, South Sorong, Maybrat and parts of Sorong and Tambrauw (Southwest Papua), the districts of South Papua, Central Papua and Papua Pegunungan, Aru Islands in 2019, and Pegunungan Arfak in 2016–2019 (no category C in the source).

## Processing

[`scripts/sdgs/build_sdgs.py`](../../scripts/sdgs/build_sdgs.py) (function `manufacturing_share`):

1. Keeps 2015–2025 and checks that all rows are at constant prices and that no district, year and category appears twice.
2. Maps the old BPS code to `districtID` through `districtID_old` in `gdp/gdp.csv` (all codes match).
3. Share = 100 × category C (*Industri Pengolahan*) / sum of all categories of the district and year. The sum equals GRDP in [`gdp/gdp.csv`](../../gdp/gdp.csv) (largest difference in the share: 0.02 percentage points).

## Known breaks in the source

These come from BPS and are kept as published:

* Anambas Islands, 2018: manufacturing falls from 1,601 to 15 billion IDR (share from 12% to 0.1%), probably a change in how oil and gas processing is classified.
* Southwest Maluku, 2021: manufacturing rises from 10 to 188 billion IDR (share from 1% to 15%).
* Morowali 2018, Central Halmahera 2020–2021 and Sumbawa 2025: the share rises with new nickel and copper smelters.

## How to use

```python
import pandas as pd

URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/main"
m = pd.read_csv(f"{URL}/sdgs/goal09_industry/manufacturing_share.csv")
m.nlargest(10, "manuf_2025")[["districtID", "district", "manuf_2025"]]
```
