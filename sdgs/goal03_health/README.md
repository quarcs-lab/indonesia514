# Goal 3: Good health and well-being

District life expectancy, a supporting indicator for Goal 3 (*ensure healthy lives and promote well-being for all at all ages*). Life expectancy is not a global SDG indicator, but it summarises mortality at all ages and is used for Goal 3 in the SDSN SDG Index. The format, flags and the long file shared by all goals are described in [`sdgs/README.md`](../README.md).

## Files in this folder

| File | Content |
| --- | --- |
| `life_expectancy.csv` | Life expectancy at birth in wide format: 514 rows, identifier columns, then `uhh_2020` … `uhh_2026` |

The same values, with flags, are in the long file [`sdgs/sdgs.csv`](../sdgs.csv) (indicator `life_expectancy`).

## Indicators

| Code | Indicator | Unit | SDG code | Years |
| --- | --- | --- | --- | --- |
| `life_expectancy` | Life expectancy at birth, SP2020 Long Form basis. *Umur harapan hidup saat lahir (UHH) hasil Long Form SP2020* | years | none (supporting) | 2020–2026 |

Higher is better.

## Source

* **BPS Web API** (https://webapi.bps.go.id/), domain 0000, variable 2206, *[Metode Baru] Umur Harapan Hidup Saat Lahir (UHH) Hasil Long Form SP2020*, listed by BPS under the subject *Tujuan Pembangunan Berkelanjutan Edisi I*. Downloaded by the maintainers on 12 December 2026 (file `ipm_komponen_kabkota_api.csv`, which also holds the Goal 4 and Goal 5 data).
* This is the life expectancy BPS now uses in the Human Development Index (IPM).
* **Licence:** BPS terms of use. Cite BPS when you use these data.

## Coverage

* **Years:** 2020–2026.
* **Districts:** all 514 in every year. No value is missing.

## Processing

[`scripts/sdgs/build_sdgs.py`](../../scripts/sdgs/build_sdgs.py) (function `ipm_components`). The 26 Papua districts created by the 2022 split are listed in the API twice: under their new codes and under their old codes (91xx, 94xx). The old codes are matched through `districtID_old` in [`gdp/gdp.csv`](../../gdp/gdp.csv); where both codes carry a value, the values are identical.

## Why the older series is not used

BPS also publishes life expectancy on the earlier basis (variable 414, 2010–2024). The two series cannot be joined: in 2020–2024 the Long Form values are on average 2.9 years higher, with differences from −0.3 to +10.6 years in single districts. Only the Long Form series is used, so the indicator starts in 2020.

## In the atlas

The [SDG atlas](../../atlas/sdgs/README.md) shows this indicator, but it is not part of a Goal 3 score or the SDG index yet: with only 2020–2026 it would cut the index from 2017–2024 to 2020–2024.

## How to use

```python
import pandas as pd

URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/main"
le = pd.read_csv(f"{URL}/sdgs/goal03_health/life_expectancy.csv")
le[["districtID", "district", "uhh_2020", "uhh_2026"]].describe()
```
