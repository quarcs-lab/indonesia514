# Goal 5: Gender equality

District indicators for Goal 5 (*achieve gender equality and empower all women and girls*): women in the district parliament, the gap in schooling and in labour force participation, and the gender inequality index. The format, flags and the long file shared by all goals are described in [`sdgs/README.md`](../README.md).

## Files in this folder

| File | Content |
| --- | --- |
| `women_parliament.csv` | Women in the DPRD in wide format: 514 rows, identifier columns, then `dprd_2010` … `dprd_2025` (no values in 2016) |
| `gender_schooling_ratio.csv` | Ratio of female to male mean years of schooling: `rlsratio_2010` … `rlsratio_2025` (no values in 2016) |
| `lfpr_ratio.csv` | Ratio of female to male labour force participation: `tpakratio_2018` … `tpakratio_2025` |
| `gender_inequality_index.csv` | Gender inequality index (IKG): `ikg_2018` … `ikg_2025` |

The same values, with flags, are in the long file [`sdgs/sdgs.csv.gz`](../sdgs.csv.gz).

## Indicators

| Code | Indicator | Unit | Target / SDG code | Years |
| --- | --- | --- | --- | --- |
| `women_parliament` | Share of seats held by women in the district parliament (DPRD). *Keterlibatan perempuan di parlemen* | percent | 5.5.1(b) | 2010–2025, without 2016 |
| `gender_schooling_ratio` | Mean years of schooling of women / mean years of schooling of men, population aged 25 and over. *Rasio rata-rata lama sekolah perempuan terhadap laki-laki* | ratio | none (supporting) | 2010–2025, without 2016 |
| `lfpr_ratio` | Labour force participation rate of women / of men, population aged 15 and over. *Rasio TPAK perempuan terhadap laki-laki* | ratio | none (supporting) | 2018–2025 |
| `gender_inequality_index` | Gender Inequality Index: the loss in achievement from inequality between women and men in reproductive health, empowerment and the labour market. *Indeks Ketimpangan Gender (IKG)* | index (0–1) | none (supporting) | 2018–2025 |

* **Women in the DPRD:** SDG 5.5.1(b) is the proportion of seats held by women in local governments. Higher is better.
* **The two ratios:** 1 means parity. Below 1 means women have had less schooling, or take part less in the labour force, than men. The schooling ratio is built like the parity indices of SDG 4.5.1, which officially belong to Goal 4; here it measures the gender gap.
* **IKG:** 0 means no inequality and 1 the most. Lower is better. BPS builds it from births outside a health facility and first births before age 20 (both in [Goal 3](../goal03_health/README.md)), women in parliament, the share with upper secondary education or more, and labour force participation, so it overlaps with the other indicators here.

## Sources

* **BPS Web API** (https://webapi.bps.go.id/), domain 0000:
  * var 464, *Keterlibatan Perempuan di Parlemen*, a component of the Gender Empowerment Index (*Indeks Pemberdayaan Gender*, IDG), subject *Gender*;
  * var 459, *Rata-rata Lama Sekolah (RLS) menurut Jenis Kelamin*, a component of the Gender Development Index (*Indeks Pembangunan Gender*, IPG), subject *Tujuan Pembangunan Berkelanjutan Edisi I*;
  * var 2200, *Tingkat Partisipasi Angkatan Kerja Menurut Jenis Kelamin* (Sakernas August), subject *Gender*;
  * var 2196, *Indeks Ketimpangan Gender (IKG)*, subject *Gender*.
* Downloaded by the maintainers: var 459 on 12 December 2026 (file `ipm_komponen_kabkota_api.csv`); vars 464, 2200 and 2196 on 13 December 2026 (file `kerja_gender_hunian_kabkota_api.csv`).
* **Licence:** BPS terms of use. Cite BPS when you use these data.

## Coverage

* **Women in the DPRD:** 496–497 districts a year in 2010–2013, 513–514 from 2014. Districts not yet formed have no value (19 districts in 2010–2013, e.g. Pangandaran, Pesisir Barat, Mahakam Ulu, Malaka). BPS has no 2016 table, so 2016 has flag `not_in_source` for all districts.
* **Schooling ratio:** 514 districts from 2014 (except 2016). BPS publishes 2016 for provinces only (BPS note: *Tahun 2016 hanya level provinsi*). Earlier, districts not yet formed have no value.
* **Labour force ratio and IKG:** 513 districts in 2018 (no value for North Lombok) and 514 from 2019.

## Processing

[`scripts/sdgs/build_sdgs.py`](../../scripts/sdgs/build_sdgs.py), functions `ipm_components` (schooling ratio) and `work_gender_housing` (the other three):

1. **Old codes.** The 26 Papua districts created by the 2022 split hold their earlier values under their old codes (91xx, 94xx), matched through `districtID_old` in [`gdp/gdp.csv`](../../gdp/gdp.csv). In var 464 the five districts of North Kalimantan are also listed under East Kalimantan codes (6406 Malinau … 6473 Tarakan) for 2020–2024, and Puncak Jaya under its old code 9411; they are matched by name. Where a district has a value under both codes, the values are identical.
2. **Ratios** = female value / male value. The labour force ratio is rounded to 4 decimals.
3. **Removed (flag `implausible_removed`):**
   * Women in the DPRD, 2 values: Metro City 2010 (84%; 28% in 2011 and 24–32% after) and Poso 2019 (80%; 13.33% in 2018 and 20% in 2020).
   * Schooling ratio, 11 district-years: a value of 0.00 for women is an empty cell, not a measurement. These are North Nias, West Nias, Cirebon, Maybrat and Tambrauw in 2010, and South Manokwari and Pegunungan Arfak in 2010–2012. In 10 of the 11 the value for men is missing too, because the district was not yet formed. Cirebon 2010 has 6.36 years for men.
4. **0.01 in women in the DPRD.** For a DPRD without women, BPS writes 0.01 in 2010–2014 and 2019 (170 values) and 0 in the other years (207 values). For example, the Mentawai Islands have 0.01 in 2010–2014 and 2019, and 0 in 2015–2018 and 2020–2025. The likely reason is that the IDG formula cannot take 0. The values are kept as published; read 0.01 as 0.

## Values

* **Women in the DPRD:** the median district rose from 11.1% (2010) to 15.6% (2023–2025). The national DPRD share in the BPS table is 22.3% in 2025. In 2025, 23 DPRDs have no women (e.g. North Aceh, Padang Pariaman, South Solok). The highest shares are South Barito (52%), Manado City (50%) and Minahasa (48.6%).
* **Schooling ratio:** the median ratio rose from 0.87 (2010) to 0.94 (2025). The lowest ratios are in the Papua highlands, for example 0.46 in 2025. In 45 districts the ratio is above 1 in some years, mostly cities in West Sumatra and districts in North Sulawesi and Gorontalo; the highest is 1.20.
* **Labour force ratio:** median 0.63–0.69. It is lowest in mining and plantation districts (East Bolaang Mongondow 0.40, Morowali 0.42 in 2025). It is close to 1 in the Papua highlands (Nduga, Yalimo, Lanny Jaya), where women and men both farm.
* **IKG:** the median fell from 0.53 (2018) to 0.40 (2025). It is lowest in cities (Madiun 0.09, Pariaman 0.10) and highest in the Papua highlands and some regencies of Kalimantan and South Sumatra (Yahukimo 0.87, Sekadau 0.86).

## In the atlas

* **Goal 5 score:** the mean of the scores of women in the DPRD and the schooling ratio. For the schooling ratio the score stops at parity: a ratio of 1 or above scores 100, so being further above parity is not counted as better.
* **Shown without a score:** the labour force ratio and the IKG start in 2018, so they would cut the index from 2017–2024 to 2018–2024. They are not part of the Goal 5 score or the SDG index. For the labour force ratio, parity also scores 100.

## How to use

```python
import pandas as pd

URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/main"
w = pd.read_csv(f"{URL}/sdgs/goal05_gender/women_parliament.csv")
w[["districtID", "district", "dprd_2014", "dprd_2025"]].describe()
```
