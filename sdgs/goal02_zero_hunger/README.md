# Goal 2: Zero hunger

District food-security indicators for SDG target 2.1 (*by 2030, end hunger and ensure access by all people, in particular the poor and people in vulnerable situations, including infants, to safe, nutritious and sufficient food all year round*). The format, flags and the long file shared by all goals are described in [`sdgs/README.md`](../README.md).

## Files in this folder

| File | Content |
| --- | --- |
| `food_pou.csv` | Prevalence of undernourishment in wide format: 514 rows, identifier columns, then `pou_2017` … `pou_2025` |

The same values are in the long file [`sdgs/sdgs.csv.gz`](../sdgs.csv.gz) (indicator `food_pou`).

## Indicators (target 2.1)

| Code | Indicator | Unit | SDG code | Years |
| --- | --- | --- | --- | --- |
| `food_pou` | Prevalence of undernourishment (PoU): share of the population whose usual food consumption is below the minimum dietary energy requirement. *Prevalensi ketidakcukupan konsumsi pangan* | percent | 2.1.1 | 2017–2025 |

Lower is better.

## Source

* **BPS (Statistics Indonesia)**, Susenas: [Prevalensi Ketidakcukupan Konsumsi Pangan (Persen) per Kabupaten/Kota (Persen)](https://www.bps.go.id/id/statistics-table/2/MjI2OSMy/prevalensi-ketidakcukupan-konsumsi-pangan--persen--per-kabupaten-kota--persen-.html)
* **Downloaded:** one table per year, 2017–2025, on 11 December 2026.
* **Licence:** BPS terms of use. Cite BPS and the table when you use these data.

## Coverage

* **Years:** 2017–2025.
* **Districts:** all 514, with current codes, in every year. No value is missing.

## Processing

[`scripts/sdgs/build_sdgs.py`](../../scripts/sdgs/build_sdgs.py) builds `sdgs/sdgs.csv.gz` from the BPS tables as downloaded:

1. Reads the yearly tables. They list districts only, by name, with no codes and no province rows.
2. Matches districts by name with `district_bahasa` in `gdp/gdp.csv`, after removing case, spaces and punctuation. All 514 districts match in every year.
3. Stops if a district appears twice in a year, if a year does not have 514 districts, or if a value is outside 0–100.
4. Writes the long file (`sdgs/sdgs.csv.gz`), then the wide file in this folder. Values are unchanged.

## Not included

* **Food insecurity experience scale (FIES, SDG 2.1.2).** BPS publishes it for provinces only, not districts, so it is not in this folder.
* **Food security index (IKP / FSVA)** and **stunting** are not yet added.

## How to use

```python
import pandas as pd

URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/main"
pou = pd.read_csv(f"{URL}/sdgs/goal02_zero_hunger/food_pou.csv")
pou[["districtID", "district", "pou_2017", "pou_2025"]].head()
```
