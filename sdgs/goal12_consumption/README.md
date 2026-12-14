# Goal 12: Responsible consumption and production

District indicators for Goal 12 (*ensure sustainable consumption and production patterns*). The format, flags and the long file shared by all goals are described in [`sdgs/README.md`](../README.md).

## Files in this folder

| File | Content |
| --- | --- |
| `village_waste_recycling.csv` | Villages with waste processing or recycling (Podes) in wide format: 514 rows, identifier columns, then `daurulang_2024`, `daurulang_2025` |

The same values, with flags, are in the long file [`sdgs/sdgs.csv.gz`](../sdgs.csv.gz) (indicator `village_waste_recycling`).

## Indicators

| Code | Indicator | Unit | Target | Years |
| --- | --- | --- | --- | --- |
| `village_waste_recycling` | Villages (desa/kelurahan) with waste processing or recycling. *Persentase desa/kelurahan yang memiliki kegiatan pengolahan/daur ulang sampah* | percent of villages | 12.5.1 (proxy) | 2024, 2025 |

Target 12.5 is to substantially reduce waste generation through prevention, reduction, recycling and reuse. Its global indicator 12.5.1 is the national recycling rate, in tonnes of material recycled. No district has that figure. This indicator counts the villages that report any waste processing or recycling activity (*pengolahan/daur ulang sampah/limbah*), so it measures how widespread recycling is, not how much waste is recycled. Higher is better.

* **Tables.** Podes 2024: *Banyaknya desa/kelurahan menurut kegiatan pelestarian lingkungan dan pengolahan sampah* (table 3.6 in most provinces). Pemutakhiran Podes 2025: *Banyaknya desa/kelurahan menurut kabupaten/kota dan keberadaan kegiatan pengelolaan dan pelestarian lingkungan* (table 2.7). Neither table states a reference period, and the 2025 column reads "sampah/limbah" (waste) where 2024 reads "sampah". Read the change from 2024 to 2025 with care.
* **Villages, not people.** A village counts once whatever its population.

## Source

* **BPS provincial publications** *Statistik Potensi Desa Provinsi …*, editions 2024 (Podes 2024) and 2025 (Pemutakhiran Podes 2025), read from the PDFs and checked against the printed totals. The share is the villages with the activity ("Ada") over the villages of the district; "Ada" plus "Tidak ada" equals the number of villages in every district.
* Downloaded by the maintainers through the BPS Web API on 13 December 2026. Sources, processing and comparability are described in [`sdgs/PODES.md`](../PODES.md).
* **Licence:** BPS terms of use. Cite BPS when you use these data.

## Coverage

All 514 districts in both years, with no missing values.

## Values

The median district has waste processing or recycling in 5.7% of its villages in 2024 and 7.5% in 2025 (means 16.6% and 19.2%). 54 districts (2024) and 47 (2025) report none. The highest shares are in cities and in Bali: every village in 2024 in Kepulauan Seribu, Cimahi, Batu and Bangli. The two years are closely related (rank correlation 0.86). Recycling is more common where poverty is lower (rank correlation with the poverty rate P0 of 2024: −0.51 in 2024, −0.45 in 2025).

## In the atlas

The [SDG atlas](../../atlas/sdgs/README.md) shows the indicator, but it is not part of a Goal 12 score or the SDG index: with only 2024 and 2025 it would cut the index to those years.

## How to use

```python
import pandas as pd

URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/main"
r = pd.read_csv(f"{URL}/sdgs/goal12_consumption/village_waste_recycling.csv")
r.groupby("island")[["daurulang_2024", "daurulang_2025"]].median()
```
