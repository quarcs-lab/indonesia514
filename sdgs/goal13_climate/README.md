# Goal 13: Climate action

District indicators for Goal 13 (*take urgent action to combat climate change and its impacts*). The format, flags and the long file shared by all goals are described in [`sdgs/README.md`](../README.md).

## Files in this folder

| File | Content |
| --- | --- |
| `village_natural_disaster.csv` | Villages hit by a natural disaster (Podes) in wide format: 514 rows, identifier columns, then `bencana_2024`, `bencana_2025` |
| `village_early_warning.csv` | Villages with a natural disaster early warning system (Podes): `peringatan_2024`, `peringatan_2025` |

The same values, with flags, are in the long file [`sdgs/sdgs.csv.gz`](../sdgs.csv.gz) (indicators `village_natural_disaster` and `village_early_warning`).

## Indicators

| Code | Indicator | Unit | Target | Years |
| --- | --- | --- | --- | --- |
| `village_natural_disaster` | Villages (desa/kelurahan) hit by at least one natural disaster. *Persentase desa/kelurahan yang mengalami bencana alam* | percent of villages | 13.1 (supporting) | 2024, 2025 |
| `village_early_warning` | Villages with a natural disaster early warning system. *Persentase desa/kelurahan yang memiliki sistem peringatan dini bencana alam* | percent of villages | 13.1 (supporting) | 2024, 2025 |

Target 13.1 is to strengthen resilience and adaptive capacity to climate-related hazards and natural disasters. Its global indicator 13.1.1 counts deaths, missing and affected *persons*; these two indicators count *villages*, so they are supporting indicators. Lower is better for `village_natural_disaster`, higher for `village_early_warning`.

* `village_natural_disaster` is 100 minus the percent of villages without a natural disaster. The disasters listed are landslides, floods, flash floods, earthquakes, tsunami, tidal waves, whirlwinds, volcanic eruptions, forest and land fires, drought and abrasion, so the indicator includes geophysical hazards, not only climate-related ones.
* The **reference periods differ**: 2023 to April 2024 in Podes 2024 and January 2024 to May 2025 in the 2025 update. The periods overlap and have different lengths, so the two years are not comparable.

## Source

* **BPS provincial publications** *Statistik Potensi Desa Provinsi …*, editions 2024 (Podes 2024) and 2025 (Pemutakhiran Podes 2025), tables of natural disasters and of natural disaster mitigation by district, read from the PDFs and checked against the printed totals.
* Downloaded by the maintainers through the BPS Web API on 13 December 2026. Sources, processing, gaps and comparability are described in [`sdgs/PODES.md`](../PODES.md).
* **Licence:** BPS terms of use. Cite BPS when you use these data.

## Coverage

`village_natural_disaster` has all 514 districts in both years. `village_early_warning` has 506 districts in 2024: none for the 8 districts of Banten, whose rows add up to 104 while the printed total is 112 (flag `not_in_source`), and all 514 in 2025.

## Values

The median district had a natural disaster in 35.8% of its villages in 2024 and 39.6% in 2025; 7 districts (2024) and 21 (2025) report a disaster in every village. Early warning systems are rare: the median district has one in 6.3% (2024) and 7.7% (2025) of its villages, and 54 districts have none in each year. The highest shares are in Bali, where seven of the nine districts report a system in every village in 2025, followed by Sleman, Sumedang and Kuningan (above 96%).

## In the atlas

The [SDG atlas](../../atlas/sdgs/README.md) shows both indicators, but they are not part of a Goal 13 score or the SDG index: with only 2024 and 2025 they would cut the index to those years.

## How to use

```python
import pandas as pd

URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/main"
d = pd.read_csv(f"{URL}/sdgs/goal13_climate/village_natural_disaster.csv")
e = pd.read_csv(f"{URL}/sdgs/goal13_climate/village_early_warning.csv")
df = d.merge(e[["districtID", "peringatan_2025"]], on="districtID")
df[["bencana_2025", "peringatan_2025"]].corr()
```
