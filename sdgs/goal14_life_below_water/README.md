# Goal 14: Life below water

District indicators for Goal 14 (*conserve and sustainably use the oceans, seas and marine resources for sustainable development*). The format, flags and the long file shared by all goals are described in [`sdgs/README.md`](../README.md).

## Files in this folder

| File | Content |
| --- | --- |
| `village_waste_to_water.csv` | Villages where most families dump their waste into water (Podes) in wide format: 514 rows, identifier columns, then `sampahair_2024` |

The same values, with flags, are in the long file [`sdgs/sdgs.csv.gz`](../sdgs.csv.gz) (indicator `village_waste_to_water`).

## Indicators

| Code | Indicator | Unit | Target | Years |
| --- | --- | --- | --- | --- |
| `village_waste_to_water` | Villages (desa/kelurahan) where most families dump their waste into a river, irrigation canal, lake, the sea or a drainage ditch. *Persentase desa/kelurahan yang sebagian besar keluarganya membuang sampah ke sungai/saluran irigasi/danau/laut atau drainase* | percent of villages | 14.1 (supporting) | 2024 |

Most Goal 14 indicators describe the sea itself (fish stocks, ocean acidity, marine protected areas) and have no district values. Target 14.1 is to prevent and significantly reduce marine pollution of all kinds, in particular from land-based activities, including marine debris. Waste dumped into rivers and drains ends up in the sea, so this indicator measures one land-based source of marine debris. It counts villages, not tonnes of waste. Lower is better.

A satellite indicator of mangrove extent (target 14.2) is being prepared and will be added later.

## Source

* **BPS provincial publications** *Statistik Potensi Desa Provinsi …*, 2024 edition (Podes 2024), table of the place where most families dispose of their waste (*Banyaknya desa/kelurahan menurut jenis tempat pembuangan sampah sebagian besar keluarga …*, table 3.5 in most provinces), read from the PDFs and checked against the printed totals: the answers add up to the number of villages in every district.
* Downloaded by the maintainers through the BPS Web API on 13 December 2026. Sources, processing and comparability are described in [`sdgs/PODES.md`](../PODES.md).
* **Licence:** BPS terms of use. Cite BPS when you use these data.
* The 2025 update (Pemutakhiran Podes 2025) has no waste disposal table, so there is one year only.

## Processing

The indicator adds two answers of the table: river, irrigation canal, lake or sea, and drainage ditch. Central Sulawesi prints the two as one column, which is used as it is. The other answers are a bin from which waste is collected (in [Goal 11](../goal11_cities/README.md), `village_waste_collected`), a pit or burning, and other. The sum is divided by the number of villages of the district and rounded to 2 decimals.

## Coverage and values

All 514 districts, with no missing values. The median district is 1.9% (mean 6.5%), and 170 districts report none. In Java and Bali–Nusa Tenggara most districts are at 0, because burning or collection is the usual practice. The highest values are in districts along rivers and on islands in the east: Asmat (63.8%), Aru Islands (59.7%), Yapen Islands (58.8%) and East Seram (56.6%). Island medians: Maluku 14.3%, Kalimantan 7.5%, Papua 7.0%, Sulawesi 2.9%, Sumatera 2.4%, Java and Bali–Nusa Tenggara 0.

## In the atlas

The [SDG atlas](../../atlas/sdgs/README.md) shows the indicator, but it is not part of a Goal 14 score or the SDG index: it has one year only.

## How to use

```python
import pandas as pd

URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/main"
w = pd.read_csv(f"{URL}/sdgs/goal14_life_below_water/village_waste_to_water.csv")
w.groupby("island")["sampahair_2024"].median()
```
