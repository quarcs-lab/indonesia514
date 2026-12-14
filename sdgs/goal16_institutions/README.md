# Goal 16: Peace, justice and strong institutions

District indicators for Goal 16 (*promote peaceful and inclusive societies for sustainable development, provide access to justice for all and build effective, accountable and inclusive institutions at all levels*). The format, flags and the long file shared by all goals are described in [`sdgs/README.md`](../README.md).

## Files in this folder

| File | Content |
| --- | --- |
| `village_crime.csv` | Villages with at least one crime (Podes) in wide format: 514 rows, identifier columns, then `kejahatan_2024` |
| `village_murder.csv` | Villages with a murder (Podes): `pembunuhan_2024` |
| `village_mass_fight.csv` | Villages with a mass fight (Podes): `perkelahian_2024`, `perkelahian_2025` |

The same values, with flags, are in the long file [`sdgs/sdgs.csv.gz`](../sdgs.csv.gz) (indicators `village_crime`, `village_murder` and `village_mass_fight`).

## Indicators

| Code | Indicator | Unit | Target | Years |
| --- | --- | --- | --- | --- |
| `village_crime` | Villages (desa/kelurahan) with at least one crime in the last year. *Persentase desa/kelurahan yang terjadi tindak kejahatan selama setahun terakhir* | percent of villages | 16.1 (supporting) | 2024 |
| `village_murder` | Villages with a murder in the last year. *Persentase desa/kelurahan yang terjadi pembunuhan selama setahun terakhir* | percent of villages | 16.1.1 (proxy) | 2024 |
| `village_mass_fight` | Villages with a mass fight (*perkelahian massal*) in the last year. *Persentase desa/kelurahan yang terjadi perkelahian massal* | percent of villages | 16.1 (supporting) | 2024, 2025 |

Target 16.1 is to significantly reduce all forms of violence and related death rates everywhere. Its indicator 16.1.1 counts victims of intentional homicide per 100,000 people, and 16.1.3 the people who were victims of violence. These indicators count *villages* where the village head reports an incident, not victims or people. Lower is better for all three.

* **`village_crime`** is 100 minus the percent of villages with no crime (*tidak ada tindak kejahatan*) in the table of crime by type (Podes 2024, table 18.4 in most provinces). The types listed are theft, robbery, fraud or embezzlement, assault, arson, rape or crimes against decency, drug abuse or trafficking, gambling, murder, human trafficking and corruption.
* **`village_murder`** is the murder column (*pembunuhan*) of the same table. In cities with few kelurahan one incident moves the value a lot: Cimahi City has 4 of its 15 kelurahan with a murder (26.7%).
* **`village_mass_fight`** comes from the table of mass fights: Podes 2024 *Banyaknya desa/kelurahan yang mengalami kejadian perkelahian massal dan kategori korban* (table 18.2), and Pemutakhiran Podes 2025 *… keberadaan kejadian perkelahian massal* (table 8.5). Both refer to the last year.
* **Reporting.** The answers come from the village head (*kepala desa/lurah*), not from police records. Crime that is not reported to the village office is not counted, which probably explains the low crime values in the remote highlands of Papua.
* Crime and murder are only in the Podes 2024 publications; the 2025 update has no crime table.

## Source

* **BPS provincial publications** *Statistik Potensi Desa Provinsi …*, editions 2024 (Podes 2024) and 2025 (Pemutakhiran Podes 2025), read from the PDFs and checked against the printed totals: each column adds up to the printed province total; villages without crime and villages with a mass fight do not exceed the number of villages; mass fights with deaths or injuries do not exceed the villages with a mass fight; and in 2025 "Ada" plus "Tidak ada" equals the number of villages.
* Downloaded by the maintainers through the BPS Web API on 13 December 2026. Sources, processing and the few corrections proven by other numbers in the same publication are described in [`sdgs/PODES.md`](../PODES.md).
* **Licence:** BPS terms of use. Cite BPS when you use these data.

## Coverage

All 514 districts in every year, with no missing values.

## Values

* **Crime (2024):** the median district reports a crime in 37.1% of its villages (mean 39.1%). Crime is more often reported where poverty is lower (rank correlation with the poverty rate P0 of 2024: −0.44), which partly reflects reporting: cities and dense areas record more incidents.
* **Murder (2024):** 187 districts report none; the median is 0.66% of villages. The highest shares are in cities with few kelurahan (Cimahi, Singkawang, Banjarbaru, Tanjung Pinang).
* **Mass fights:** 144 districts (2024) and 136 (2025) report none; the median is 1.4% (2024) and 1.2% (2025). The highest shares are in cities: Tual, Magelang, Depok and Ambon in 2024, Sorong, Tual, Depok and Ambon in 2025. The rank correlation between the two years is 0.64.

## In the atlas

The [SDG atlas](../../atlas/sdgs/README.md) shows the three indicators, but they are not part of a Goal 16 score or the SDG index: crime and murder have one year only, and mass fights only 2024 and 2025.

## How to use

```python
import pandas as pd

URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/main"
c = pd.read_csv(f"{URL}/sdgs/goal16_institutions/village_crime.csv")
m = pd.read_csv(f"{URL}/sdgs/goal16_institutions/village_mass_fight.csv")
df = c.merge(m[["districtID", "perkelahian_2024"]], on="districtID")
df.groupby("island")[["kejahatan_2024", "perkelahian_2024"]].median()
```
