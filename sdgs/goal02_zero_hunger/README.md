# Goal 2: Zero hunger

District indicators for SDG target 2.1 (*by 2030, end hunger and ensure access by all people, in particular the poor and people in vulnerable situations, including infants, to safe, nutritious and sufficient food all year round*) and target 2.2 (*by 2030, end all forms of malnutrition, including achieving the internationally agreed targets on stunting and wasting in children under 5 years of age*). The format, flags and the long file shared by all goals are described in [`sdgs/README.md`](../README.md).

## Files in this folder

| File | Content |
| --- | --- |
| `food_pou.csv` | Prevalence of undernourishment in wide format: 514 rows, identifier columns, then `pou_2017` … `pou_2025` |
| `stunting.csv` | Prevalence of stunting among children under five in wide format: 514 rows, identifier columns, then `stunting_2021` … `stunting_2024` |

The same values, with flags, are in the long file [`sdgs/sdgs.csv.gz`](../sdgs.csv.gz) (indicators `food_pou` and `stunting`).

## Indicators

| Code | Indicator | Unit | SDG code | Years |
| --- | --- | --- | --- | --- |
| `food_pou` | Prevalence of undernourishment (PoU): share of the population whose usual food consumption is below the minimum dietary energy requirement. *Prevalensi ketidakcukupan konsumsi pangan* | percent | 2.1.1 | 2017–2025 |
| `stunting` | Prevalence of stunting: children under five whose height-for-age is more than two standard deviations below the WHO Child Growth Standards median. *Prevalensi balita stunting (TB/U < -2 SD)* | percent of children aged 0–59 months | 2.2.1 | 2021–2024 |

Lower is better for both.

The sections below describe undernourishment first, then [stunting](#stunting-target-22).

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

## Stunting (target 2.2)

### Source

The Ministry of Health (Kemenkes, Badan Kebijakan Pembangunan Kesehatan) measures children under five in a yearly survey with a district sample: the *Studi/Survei Status Gizi Indonesia* (SSGI) in 2021, 2022 and 2024 and the *Survei Kesehatan Indonesia* (SKI) in 2023, which took the place of SSGI that year. Each value comes from the district table or chart of the official results:

| Year | Publication | Where in it | What it gives |
| --- | --- | --- | --- |
| 2021 | *Buku Saku Hasil Studi Status Gizi Indonesia (SSGI) Tingkat Nasional, Provinsi, Kabupaten/Kota Tahun 2021* ([BKPK repository 4899](https://repository.badankebijakan.kemkes.go.id/id/eprint/4899/)) | bar charts by province, pp. 64–97 | value (one decimal) |
| 2022 | *Buku Saku Hasil Survei Status Gizi Indonesia (SSGI) 2022* ([BKPK repository 4855](https://repository.badankebijakan.kemkes.go.id/id/eprint/4855/)) | bar charts by province, pp. 16–48 | value (one decimal) |
| 2023 | *Survei Kesehatan Indonesia (SKI) 2023 Dalam Angka* ([Kemenkes](https://www.badankebijakan.kemkes.go.id/ski-2023-dalam-angka/)) | Bab 15, tables 15.1–15.38, pp. 947–964 | value, 95% confidence interval, weighted number of children |
| 2024 | *Survei Status Gizi Indonesia (SSGI) 2024 Dalam Angka* ([Kemenkes](https://www.badankebijakan.kemkes.go.id/survei-status-gizi-indonesia-ssgi-2024/)) | tables 4.3–4.40, pp. 44–61 | value, 95% confidence interval |

* **Downloaded:** 14 December 2026.
* **Licence:** none stated. The books carry no copyright or reproduction notice. Cite Kemenkes and the publication when you use these data.

### Coverage

| Year | Districts with a value | Missing or removed |
| --- | --- | --- |
| 2021 | 514 | none |
| 2022 | 490 | 22 districts of East Nusa Tenggara (the book has no chart for the province); Puncak and Puncak Jaya (see below) |
| 2023 | 499 | 15 districts where the survey response rate was below 70%, printed N/A: Ketapang, Mahakam Ulu, Manokwari, Maybrat, Asmat and ten districts of Central Papua and Highland Papua |
| 2024 | 511 | Tana Tidung, Nunukan and Tarakan City (see below) |

474 districts have a value in all four years.

### Processing

A script outside this repository reads the four books and writes one table with a row per district and year; [`scripts/sdgs/build_sdgs.py`](../../scripts/sdgs/build_sdgs.py) (`stunting()`) reads that table, checks it and writes the long and wide files.

1. **2023 and 2024 tables.** The text of each table is read row by row: district name, then value and confidence interval for each nutrition measure (and, in 2023, the weighted number of children). Only stunting is kept. Province total rows are dropped.
2. **2021 and 2022 charts.** Each chart has one bar per district with the value printed above it. A value label is paired with the district label under the same bar by its position on the page, and the script checks that higher values sit higher on the page. Six 2021 pages with horizontal labels (Bangka Belitung, DKI Jakarta, DI Yogyakarta, North Kalimantan, Gorontalo, West Sulawesi) were read by hand and checked against the same positions. Several pages were compared with the printed chart by eye.
3. **Names to codes.** Districts are matched by name within their province (for 2021–2022, within the old provinces of Papua and West Papua). Old and misspelt names are mapped by hand: for example *Pontianak* is Mempawah, *Pasir* is Paser, *Kutai* is Kutai Kartanegara, *Yapen Waropen* is Kepulauan Yapen, *Kepulauan Kei* is Maluku Tenggara, *Kepulauan Tanimbar* is Maluku Tenggara Barat and *Pasangkayu* is Mamuju Utara. In SKI 2023, *Sangihe Talaud* stands for Kepulauan Sangihe (Kepulauan Talaud has its own row). Every year matches all 514 districts one to one.
4. **Values removed** (flag `implausible_removed`):
   * **SSGI 2024, North Kalimantan:** Tana Tidung (7.4, printed CI 11.1–18.0), Nunukan (21.7, CI 22.8–31.3) and Tarakan City (12.6, CI 18.9–28.7). The value lies outside its own confidence interval, so either the value or the interval is misprinted.
   * **SSGI 2022, Papua:** the chart labels two bars *Kab. Puncak Jaya* (42.5 and 42.0) and has no bar for Puncak, so neither value can be assigned. Both districts have no 2022 value.
5. **Small area estimates** (flag `estimate`). SSGI 2024 says that BPS estimated the prevalence with small area estimation (SAE) for districts with a relative standard error above 25%, a response rate below 70%, a change of more than 10% from 2023, or no fieldwork for security reasons. The book does not list these districts. Direct survey estimates have asymmetric confidence intervals (computed on the logit scale), but 106 districts have an interval that is symmetric around the value (both halves equal within 0.15 points) and about 70% wider (median width 14.1 points against 8.2). These 106 values are kept and flagged `estimate`. The rule is ours, not Kemenkes'.
6. **Low precision in 2023**, kept without a flag: SKI 2023 marks three values with a relative standard error above 25% (Surabaya City, 1.6; Sungai Penuh City, 4.1; Sarolangun, 4.8) and two with fewer than 50 weighted children (Kepulauan Seribu, Supiori).

### What the data show

* The median district fell from 25.7% in 2021 to 23.4% (2022), 22.6% (2023) and 22.2% (2024). For comparison, the national rates published by Kemenkes are 24.4%, 21.6%, 21.5% and 19.8%.
* Stunting is highest in East Nusa Tenggara and Papua: in 2024, South Central Timor (56.8%), Dogiyai (55.8%), Intan Jaya, Southwest Sumba and North Central Timor (above 47%). The lowest values are in Bali (Klungkung 5.2%, Gianyar 5.4%), Tanjung Balai City, South Tapanuli and Sarolangun. Island medians in 2024: Java 17.6%, Sumatera 20.5%, Kalimantan 22.5%, Maluku 24.9%, Sulawesi 25.1%, Bali–Nusa Tenggara 29.8%, Papua 30.6%.
* 59 districts were below 14% in 2024, the national target for that year.
* Stunting and poverty go together: the rank correlation with poverty P0 is 0.43 in both 2021 and 2024.

### Known issues

* **These are survey estimates for small samples.** In 2023 the median 95% confidence interval is 8.3 points wide (up to 27.7). A change of a few points between two years is usually within the error. The confidence intervals are not in this repository; use the books for them.
* **Large jumps between years.** Some districts move by more than 20 points from one year to the next: Pamekasan 38.7 → 8.1 (2021 → 2022), Pohuwato 34.6 → 6.4, Situbondo 30.9 → 4.1 (2022 → 2023), Deiyai 13.4 → 50.2. The values are as printed (the charts were checked by eye); the jumps come from the survey. The correlation between two consecutive years is 0.56–0.77.
* **2024 is partly modelled on 2023.** One of the SAE rules is a change of more than 10% from 2023, so for some districts the 2024 value is pulled towards a model that may use 2023. Compare 2023 and 2024 with this in mind.
* **2021 and 2022 have no confidence intervals** and come from charts with values rounded to one decimal.
* **Year.** The year is the survey year. Kemenkes publishes each round in the following year (SSGI 2024 in 2025).

## Not included

* **Food insecurity experience scale (FIES, SDG 2.1.2).** BPS publishes it for provinces only, not districts, so it is not in this folder.
* **Wasting and overweight (SDG 2.2.2).** SKI 2023 and SSGI 2024 have both by district with confidence intervals, SSGI 2022 has both as bar charts and SSGI 2021 has wasting only. Not yet added.
* **Food security index (IKP / FSVA)** is not yet added. The FSVA stunting values are not used: they are missing or near zero in the 2020 and 2021 editions.

## How to use

```python
import pandas as pd

URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/main"
pou = pd.read_csv(f"{URL}/sdgs/goal02_zero_hunger/food_pou.csv")
pou[["districtID", "district", "pou_2017", "pou_2025"]].head()

st = pd.read_csv(f"{URL}/sdgs/goal02_zero_hunger/stunting.csv")
st.groupby("island")[["stunting_2021", "stunting_2024"]].median()
```
