# Goal 3: Good health and well-being

District indicators for Goal 3 (*ensure healthy lives and promote well-being for all at all ages*): life expectancy, child mortality, two indicators on births, and tobacco use. The format, flags and the long file shared by all goals are described in [`sdgs/README.md`](../README.md).

## Files in this folder

| File | Content |
| --- | --- |
| `life_expectancy.csv` | Life expectancy at birth in wide format: 514 rows, identifier columns, then `uhh_2020` … `uhh_2026` |
| `births_outside_facility.csv` | Births outside a health facility: `nofaskes_2018` … `nofaskes_2024` |
| `first_birth_before_20.csv` | First birth before age 20: `birth20_2018` … `birth20_2025` |
| `under5_mortality.csv` | Under-five mortality, SUPAS 2025: `akba_2025` |
| `infant_mortality.csv` | Infant mortality, SUPAS 2025: `akb_2025` |
| `smoking.csv` | Tobacco use, age 15 and over: `rokok_2024` |

The same values, with flags, are in the long file [`sdgs/sdgs.csv.gz`](../sdgs.csv.gz).

## Indicators

| Code | Indicator | Unit | Target / SDG code | Years |
| --- | --- | --- | --- | --- |
| `life_expectancy` | Life expectancy at birth, SP2020 Long Form basis. *Umur harapan hidup saat lahir (UHH) hasil Long Form SP2020* | years | none (supporting) | 2020–2026 |
| `births_outside_facility` | Ever-married women aged 15–49 whose last live birth in the past 2 years was not in a health facility. *Perempuan pernah kawin 15–49 tahun yang melahirkan anak lahir hidup dalam 2 tahun terakhir tidak di fasilitas kesehatan* | percent | 3.1 (proxy for 3.1.2) | 2018–2024 |
| `first_birth_before_20` | Ever-married women aged 15–49 whose first live birth was before age 20. *Perempuan pernah kawin 15–49 tahun yang melahirkan anak lahir hidup pertama kali berumur kurang dari 20 tahun* | percent | 3.7 (supporting) | 2018–2025 |
| `under5_mortality` | Under-five mortality rate. *Angka kematian balita (AKBA)* | per 1,000 live births | 3.2.1 | 2025 (SUPAS) |
| `infant_mortality` | Infant mortality rate. *Angka kematian bayi (AKB)* | per 1,000 live births | 3.2 (supporting) | 2025 (SUPAS) |
| `smoking` | People aged 15 and over who smoked tobacco in the past month. *Penduduk berumur 15 tahun ke atas yang merokok tembakau selama sebulan terakhir* | percent | 3.a.1 | 2024 |

* **Life expectancy** is not a global SDG indicator, but it summarises mortality at all ages and is used for Goal 3 in the SDSN SDG Index. Higher is better.
* **Births outside a health facility.** SDG 3.1.2 counts births attended by skilled health personnel. Births in a health facility are a close proxy, so the share outside a facility is the complement of a 3.1.2 proxy. Lower is better.
* **First birth before 20.** SDG 3.7.2 is the adolescent birth rate (births per 1,000 women aged 15–19), which BPS does not publish for districts. This share of ever-married women is related but is not the same measure. Lower is better.
* **Child mortality** from the 2025 Intercensal Population Survey (SUPAS 2025), one estimate per district. SDG 3.2.2 is the neonatal mortality rate, which BPS does not publish for districts; the infant mortality rate is shown as a supporting indicator. Lower is better.
* **Tobacco use.** SDG 3.a.1 is the age-standardised prevalence of current tobacco use; the national indicator counts people aged 15 and over who smoked in the past month. BPS publishes it for districts for 2024 only. Lower is better.

## Sources

* **BPS Web API** (https://webapi.bps.go.id/), domain 0000:
  * var 2206, *[Metode Baru] Umur Harapan Hidup Saat Lahir (UHH) Hasil Long Form SP2020*, listed under the subject *Tujuan Pembangunan Berkelanjutan Edisi I*. This is the life expectancy BPS now uses in the Human Development Index (IPM). Downloaded on 12 December 2026 (file `ipm_komponen_kabkota_api.csv`, which also holds the Goal 4 and Goal 5 data).
  * var 2197, *Proporsi Perempuan Pernah Kawin 15-49 tahun yang Pernah Melahirkan Anak Lahir Hidup dalam 2 Tahun Terakhir Tidak di Fasilitas Kesehatan Menurut Kabupaten/Kota*, and var 2198, *Proporsi Perempuan Pernah Kawin 15-49 tahun yang Melahirkan Anak Lahir Hidup Yang Pertama Kali Berumur Kurang dari 20 tahun Menurut Kabupaten/Kota*, both from Susenas, listed under the subject *Gender*. Downloaded on 13 December 2026 (file `kerja_gender_hunian_kabkota_api.csv`, which also holds data for Goals 5, 8 and 11).
  * var 2800, *Angka Kematian Balita Menurut Kabupaten/Kota, Hasil SUPAS*, and var 2811, *Angka Kematian Bayi Menurut Kabupaten/Kota, Hasil SUPAS* (source note: SUPAS 2025), subject *Kependudukan*; var 2644, *3.a.1\* Persentase Penduduk Berumur 15 Tahun ke Atas yang Merokok Tembakau selama Sebulan Terakhir Menurut Kabupaten/Kota*, subject *Tujuan Pembangunan Berkelanjutan 2025*. Downloaded on 13 December 2026 (file `kesehatan_kabkota_api.csv`, which also holds the Goal 6 handwashing table).
* **Licence:** BPS terms of use. Cite BPS when you use these data.

## Coverage

* **Life expectancy:** all 514 districts, 2020–2026. No value is missing.
* **Births outside a facility:** all 514 districts, 2018–2024. No value is missing.
* **First birth before 20:** all 514 districts, 2018–2025. No value is missing.
* **Child mortality (2025) and tobacco use (2024):** all 514 districts, one year each. No value is missing.

## Processing

[`scripts/sdgs/build_sdgs.py`](../../scripts/sdgs/build_sdgs.py), functions `ipm_components` (life expectancy), `work_gender_housing` (births) and `health_single_year` (child mortality and tobacco use, kept as published):

1. The 26 Papua districts created by the 2022 split are listed in the API under their new codes and under their old codes (91xx, 94xx). In the birth tables they have values only under the old codes until 2023. The old codes are matched through `districtID_old` in [`gdp/gdp.csv`](../../gdp/gdp.csv); where both codes carry a value, the values are identical.
2. BPS publishes the birth tables as proportions with 3 decimals (e.g. 0.218). They are multiplied by 100 (21.8 percent).

## Values

* **Births outside a facility:** the median district fell from 23.4% (2018) to 7.2% (2024). In 2024, 92 districts report 0. These are Susenas samples of a few dozen recent births per district, so small districts can show 0 or jump between years. The highest values in 2024 are in the Papua highlands: Dogiyai, Puncak and Yalimo (100%), Lanny Jaya (95.9%) and Nduga (91.2%).
* **Under-five mortality (SUPAS 2025):** median 17.9 per 1,000 live births. Lowest in Yogyakarta City (10.0), Central and South Jakarta (10.1, 10.6); highest in Nduga (64.1), Teluk Wondama (59.8) and Mappi (58.6). Infant mortality follows the same pattern (median 15.2; Yogyakarta City 8.6, Nduga 49.6).
* **Tobacco use (2024):** median 28.8%. Highest in Lanny Jaya (45.7%), Wonosobo (41.4%) and Lebong (40.9%); lowest in Yahukimo (3.6%), Deiyai (7.3%) and Paniai (8.3%).
* **First birth before 20:** the median district is 25–28% in all years (24.8% in 2025). It is highest in Central Kalimantan and West Kalimantan (Murung Raya 47.8%, Gunung Mas 46.1%, Melawi 45.2% in 2025) and lowest in cities such as Pariaman (2.6%) and Madiun (5.1%).

## Why the older life expectancy series is not used

BPS also publishes life expectancy on the earlier basis (variable 414, 2010–2024). The two series cannot be joined: in 2020–2024 the Long Form values are on average 2.9 years higher, with differences from −0.3 to +10.6 years in single districts. Only the Long Form series is used, so the indicator starts in 2020.

## In the atlas

The [SDG atlas](../../atlas/sdgs/README.md) shows all six indicators, but none is part of a Goal 3 score or the SDG index yet. Life expectancy and the birth indicators start in 2018 or 2020, so counting them would cut the index from 2017–2024 to 2018–2024 or 2020–2024. Child mortality and tobacco use have one year only.

## How to use

```python
import pandas as pd

URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/main"
le = pd.read_csv(f"{URL}/sdgs/goal03_health/life_expectancy.csv")
nf = pd.read_csv(f"{URL}/sdgs/goal03_health/births_outside_facility.csv")
df = le.merge(nf[["districtID", "nofaskes_2024"]], on="districtID")
df[["uhh_2024", "nofaskes_2024"]].corr(method="spearman")
```
