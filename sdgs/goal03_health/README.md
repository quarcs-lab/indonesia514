# Goal 3: Good health and well-being

District indicators for Goal 3 (*ensure healthy lives and promote well-being for all at all ages*): life expectancy, child mortality, two indicators on births, tobacco use and health insurance. The format, flags and the long file shared by all goals are described in [`sdgs/README.md`](../README.md).

## Files in this folder

| File | Content |
| --- | --- |
| `life_expectancy.csv` | Life expectancy at birth in wide format: 514 rows, identifier columns, then `uhh_2020` … `uhh_2026` |
| `births_outside_facility.csv` | Births outside a health facility: `nofaskes_2018` … `nofaskes_2024` |
| `first_birth_before_20.csv` | First birth before age 20: `birth20_2018` … `birth20_2025` |
| `under5_mortality.csv` | Under-five mortality, SUPAS 2025: `akba_2025` |
| `infant_mortality.csv` | Infant mortality, SUPAS 2025: `akb_2025` |
| `smoking.csv` | Tobacco use, age 15 and over: `rokok_2024` |
| `health_insurance.csv` | Population with health insurance: `jaminankes_2017` … `jaminankes_2024` |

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
| `health_insurance` | Population (all ages) with at least one health insurance. *Penduduk yang memiliki minimal satu jaminan kesehatan* | percent | 3.8 (proxy) | 2017–2024 |

* **Life expectancy** is not a global SDG indicator, but it summarises mortality at all ages and is used for Goal 3 in the SDSN SDG Index. Higher is better.
* **Births outside a health facility.** SDG 3.1.2 counts births attended by skilled health personnel. Births in a health facility are a close proxy, so the share outside a facility is the complement of a 3.1.2 proxy. Lower is better.
* **First birth before 20.** SDG 3.7.2 is the adolescent birth rate (births per 1,000 women aged 15–19), which BPS does not publish for districts. This share of ever-married women is related but is not the same measure. Lower is better.
* **Child mortality** from the 2025 Intercensal Population Survey (SUPAS 2025), one estimate per district. SDG 3.2.2 is the neonatal mortality rate, which BPS does not publish for districts; the infant mortality rate is shown as a supporting indicator. Lower is better.
* **Tobacco use.** SDG 3.a.1 is the age-standardised prevalence of current tobacco use; the national indicator counts people aged 15 and over who smoked in the past month. BPS publishes it for districts for 2024 only. Lower is better.
* **Health insurance.** SDG target 3.8 is universal health coverage, including financial risk protection. Its global indicators (3.8.1 coverage of essential services, 3.8.2 large household spending on health) are not published for districts. Indonesia's national SDG indicator 3.8.2(a) is the coverage of the national health insurance (JKN, run by BPJS Kesehatan); this indicator is close to it but also counts regional (Jamkesda), private and employer insurance. Higher is better. See the section below.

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

## Population with health insurance (Statistik Kesejahteraan Rakyat)

Percent of the population, all ages, that has at least one health insurance: BPJS Kesehatan for people whose contribution is paid by the government (PBI) or not (non-PBI), regional health insurance (Jamkesda), private insurance, or insurance from an employer. The value is 100 minus the share that has none.

* **Source:** BPS provincial offices, *Statistik Kesejahteraan Rakyat Provinsi …* (welfare statistics), editions 2017–2024: 34 provinces per edition and 38 in 2024, the same 276 PDFs as the clean-cooking indicator of Goal 7 ([`goal07_energy/`](../goal07_energy/README.md)) and internet use of Goal 17 ([`goal17_partnerships/`](../goal17_partnerships/README.md)). From the 2021 edition on, all provinces have the district table *Persentase Penduduk yang Memiliki Jaminan Kesehatan menurut Kabupaten/Kota dan Jenis Jaminan Kesehatan* (in 2024 table 4.7, *… Jenis Jaminan Kesehatan yang Dimiliki*), from the March round of the National Socio-Economic Survey (Susenas) of the same year, with a column for each type and one for *Tidak punya* (none). Before 2021 the tables differ by province. **Licence:** BPS terms of use; cite BPS and the publication.
* **Reading the tables.** The tables were read from the text layer of the PDFs, with the same reader as the other Kesra indicators. Some editions give the table by sex or by urban and rural area, or split it over two blocks; tables of insurance *used* for outpatient or inpatient care are on the same pages and have the same columns.
* **Check.** Each value read was compared with the district aggregate of the Susenas March microdata (all persons, survey weights), computed by the maintainers from the same question (*Apakah memiliki jaminan kesehatan berikut?*, answers A–E and X). These aggregates are not published; their national values are 59.4% (2017) and 75.5% (2024). The column used in a table is the column "none" (or "has any") that agrees with this aggregate for at least 80% of its rows, and a value is kept only if it agrees within 0.06 points. All kept values agree to within 0.005 (rounding).
* **Coverage.** 3,033 of the 4,112 district-years have a value: 179 in 2017, 200 in 2018, 284 in 2019, 379 in 2020, 478 in 2021, 497 in 2022, 509 in 2023 and 507 in 2024. 454 districts have a value in each year 2021–2024, and 88 in every year 2017–2024. Missing:
  * 844 district-years with flag `not_in_source`. In 832 of them the edition has no district table of insurance ownership: before 2021 many editions show only the insurance *used* for treatment, some of them under an ownership title (Bali 2017 and 2018, Maluku 2018), and East Nusa Tenggara 2020 gives the types without a column "none". Every page of these PDFs was searched, the image pages by OCR. The other 12 are cells printed as *NA*: Kepulauan Seribu 2023 and 2024, West Sumbawa 2023, and highland regencies of Papua (three in 2023, six in 2024).
  * 53 district-years with flag `implausible_removed` because the table is printed wrongly: DI Yogyakarta 2021 (the values are not ownership shares: BPJS PBI 2.8–5.0% in every district), West Nusa Tenggara 2020 (the column "none" is shifted by one row) and 2021 (a copy of the 2020 table), East Nusa Tenggara 2019 (the column "none" of the male + female table repeats the male table) and Gorontalo 2022 (the column "none" is 100 minus the sum of the types, so people with two types count twice).
  * 182 district-years with flag `implausible_removed` because the ownership table agrees with the survey data in no column, the types as well as "none": West Java 2017 and 2019, Banten 2017, Bengkulu 2017, North Kalimantan 2017, East Nusa Tenggara 2018, South Sulawesi 2017–2019 and Maluku 2022. In several of them the types and "none" add up to 100, so the base of the table is not the one described; it is not known.
* **Values.** The median district rose from 54.7% (2017) to 80.9% (2024). In 2024, 75 districts are at 95% or more (most of Aceh, whose provincial scheme insures all residents, and districts such as Bojonegoro and West Sumbawa); 21 are below 50%, the lowest Taliabu Island (23.4%), Bangkalan (36.1%), Ogan Komering Ilir and South Ogan Komering Ulu (both 38%). Jambi has the lowest province median (53.5%). Values before 2020 swing where a regional scheme (Jamkesda) started or ended: in South Sumatra, Musi Banyuasin fell from 99.9% (2018) to 23.3% (2019) and Lahat rose from 39.1% to 100%. These values match the survey aggregate and are kept. Across districts, the 2024 value is not related to the poverty rate (rank correlation −0.02).
* **Processing:** [`scripts/sdgs/build_sdgs.py`](../../scripts/sdgs/build_sdgs.py) (function `health_insurance`) reads `kesra_jaminan_kesehatan_kabkota.csv`, one row per district and year with the value, the reason for a missing value and the page and row label in the publication. That file is written by the maintainers' script `build_kesra_jaminan_kesehatan_kabkota.py`; the PDFs and the script are kept outside the repository.

## Why the older life expectancy series is not used

BPS also publishes life expectancy on the earlier basis (variable 414, 2010–2024). The two series cannot be joined: in 2020–2024 the Long Form values are on average 2.9 years higher, with differences from −0.3 to +10.6 years in single districts. Only the Long Form series is used, so the indicator starts in 2020.

## In the atlas

The [SDG atlas](../../atlas/sdgs/README.md) shows all seven indicators, but none is part of a Goal 3 score or the SDG index yet. Life expectancy and the birth indicators start in 2018 or 2020, so counting them would cut the index from 2017–2024 to 2018–2024 or 2020–2024. Child mortality and tobacco use have one year only. Health insurance has no value for 1,079 district-years, most of them before 2021, so those districts would have no index in those years.

## How to use

```python
import pandas as pd

URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/main"
le = pd.read_csv(f"{URL}/sdgs/goal03_health/life_expectancy.csv")
nf = pd.read_csv(f"{URL}/sdgs/goal03_health/births_outside_facility.csv")
df = le.merge(nf[["districtID", "nofaskes_2024"]], on="districtID")
df[["uhh_2024", "nofaskes_2024"]].corr(method="spearman")

# health insurance 2021-2024, the years with (almost) every district
hi = pd.read_csv(f"{URL}/sdgs/goal03_health/health_insurance.csv")
hi[[f"jaminankes_{y}" for y in range(2021, 2025)]].describe()
```
