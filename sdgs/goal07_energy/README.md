# Goal 7: Affordable and clean energy

District indicator for Goal 7 (*ensure access to affordable, reliable, sustainable and modern energy for all*). The format, flags and the long file shared by all goals are described in [`sdgs/README.md`](../README.md).

## Files in this folder

| File | Content |
| --- | --- |
| `electricity.csv` | Electric lighting in wide format: 514 rows, identifier columns, then `elec_2021` … `elec_2025` |

The same values, with flags, are in the long file [`sdgs/sdgs.csv`](../sdgs.csv) (indicator `electricity`).

## Indicators

| Code | Indicator | Unit | Target | Years |
| --- | --- | --- | --- | --- |
| `electricity` | Households using electricity (PLN or non-PLN) as their source of lighting. *Persentase rumah tangga yang menggunakan listrik (PLN dan non-PLN)* | percent of households | 7.1 (proxy for 7.1.1) | 2021–2025 |

The global indicator SDG 7.1.1 is the share of the *population* with access to electricity. This table counts *households*, so it is a proxy. Higher is better.

**Clean cooking (SDG 7.1.2) is not included.** In its national tables (domain 0000), BPS publishes the shares of cooking fuels for Indonesia as a whole only, not for districts.

## Source

* **BPS**, BPS Web API (https://webapi.bps.go.id/), national domain 0000, var 2832, *Persentase Rumah Tangga yang menggunakan Listrik (PLN/Non PLN)*.
* BPS computes it from the National Socio-Economic Survey (Susenas), March round.
* Downloaded by the maintainers on 12 December 2026 (file `air_sanitasi_listrik_kabkota_api.csv`, which also holds the tables of [Goal 6](../goal06_water_sanitation/README.md)).
* **Licence:** BPS terms of use. Cite BPS when you use these data.

## Coverage

489 districts have a value in every year. The 25 regencies listed below have no value (flag `implausible_removed`).

## Processing

[`scripts/sdgs/build_sdgs.py`](../../scripts/sdgs/build_sdgs.py) (function `household_access`):

1. Rows of level `kabkota` are kept and joined on `districtID` (the BPS code).
2. **Papua 2021–2023.** Under their new codes the 26 districts of the 2022 Papua split have no value for 2021–2023. The table also lists them under their old codes (level `kabkota_kode_lama`). These values are matched by name and used. Where both exist, they are equal; the script stops if they differ.
3. **Regencies with the name of a city removed.** In this table, each regency that shares its name with a city of the same province repeats the value of the city in every year. This includes values that are unlikely to be the same by chance, such as Solok 2025 = 99.64 and Kupang 2021 = 99.97. These are the regencies of Bandung, Bekasi, Bima, Blitar, Bogor, Cirebon, Gorontalo, Jayapura, Kediri, Kupang, Madiun, Magelang, Malang, Mojokerto, Pasuruan, Pekalongan, Probolinggo, Semarang, Serang, Solok, Sorong, Sukabumi, Tangerang, Tasikmalaya and Tegal. All 125 regency values (25 regencies × 5 years) are removed and flagged `implausible_removed`; the city values are kept. The script stops if a later download no longer shows this pattern, so the rule can be checked again. Mempawah (formerly Pontianak regency) has its own name in the table and is not affected.
4. Values are kept as published (2 decimals).

## Values

The national value is 99.2% (2021) to 99.6% (2025). The median district is 99.7% in 2021 and 99.99% in 2025, and 236 districts report 100% in 2025, so the indicator separates districts mainly in eastern Indonesia. The lowest values in 2025 are in Central Papua and Highland Papua: Dogiyai (26.8%), Pegunungan Bintang (26.8%), Intan Jaya (28.2%), Lanny Jaya (36.2%), Paniai (50.1%) and Yahukimo (52.9%).

## In the atlas

The [SDG atlas](../../atlas/sdgs/README.md) shows the indicator, but it is not part of a Goal 7 score or the SDG index. With data only from 2021, it would cut the index to 2021–2024.

## How to use

```python
import pandas as pd

URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/main"
elec = pd.read_csv(f"{URL}/sdgs/goal07_energy/electricity.csv")
elec.nsmallest(10, "elec_2025")[["district", "province", "elec_2025"]]
```
