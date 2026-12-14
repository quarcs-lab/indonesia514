# Goal 1: No poverty

District poverty indicators for SDG target 1.2 (*by 2030, reduce at least by half the proportion of men, women and children of all ages living in poverty in all its dimensions according to national definitions*), and the spending of district governments on essential services for target 1.a (*ensure significant mobilization of resources … to implement programmes and policies to end poverty in all its dimensions*). The format, flags and the long file shared by all goals are described in [`sdgs/README.md`](../README.md).

## Files in this folder

| File | Content |
| --- | --- |
| `poverty_p0.csv` | P0 in wide format: 514 rows, identifier columns, then `p0_2004` … `p0_2026` |
| `poverty_p1.csv` | P1 in wide format: `p1_2004` … `p1_2026` |
| `poverty_p2.csv` | P2 in wide format: `p2_2004` … `p2_2026` |
| `essential_spending_share.csv` | Spending on education, health and social protection in wide format: `belanjaesensial_2016` … `belanjaesensial_2024` (no 2019) |

The same values, with flags, are in the long file [`sdgs/sdgs.csv.gz`](../sdgs.csv.gz) (indicators `poverty_p0`, `poverty_p1`, `poverty_p2`, `essential_spending_share`).

## Indicators (target 1.2)

| Code | Indicator | Unit | SDG code | Years |
| --- | --- | --- | --- | --- |
| `poverty_p0` | Poverty headcount ratio (P0): share of the population below the poverty line. *Persentase penduduk miskin* | percent | 1.2.1 | 2004–2026 |
| `poverty_p1` | Poverty gap index (P1): how far the poor are below the poverty line, on average. *Indeks kedalaman kemiskinan* | index | – (supports 1.2) | 2004–2026 |
| `poverty_p2` | Poverty severity index (P2): inequality among the poor. *Indeks keparahan kemiskinan* | index | – (supports 1.2) | 2004–2026 |

All three are lower-is-better. They are the Foster–Greer–Thorbecke measures computed by BPS from the March Susenas against each district's own poverty line, so P0 compares the share of poor people, not a common income level. By construction P2 ≤ P1 ≤ P0.

## Source

* **BPS (Statistics Indonesia)**, Susenas (March):
  * P0: [Persentase Penduduk Miskin (P0) Menurut Kabupaten/Kota (Persen)](https://www.bps.go.id/id/statistics-table/2/NjIxIzI=/persentase-penduduk-miskin--p0--menurut-kabupaten-kota--persen-.html)
  * P1: [Indeks Kedalaman Kemiskinan (P1) Menurut Kabupaten/Kota](https://www.bps.go.id/id/statistics-table/2/NjIyIzI=/indeks-kedalaman-kemiskinan--p1--menurut-kabupaten-kota.html)
  * P2: [Indeks Keparahan Kemiskinan (P2) Menurut Kabupaten/Kota](https://www.bps.go.id/id/statistics-table/2/NjIzIzI=/indeks-keparahan-kemiskinan--p2--menurut-kabupaten-kota.html)
* **Downloaded:** P0 2004–2023 as one table (before June 2024); P0 2023–2026 and P1, P2 2004–2026 as one table per year on 11 December 2026. The 2023 values in both P0 downloads are identical.
* **Licence:** BPS terms of use. Cite BPS and the table when you use these data.

## Coverage

* **Years:** 2004–2026 (March of each year).
* **Districts:** all 514, with current codes. BPS publishes the tables on the current district list, so districts formed after 2004 have no value before they existed: 99 districts are empty in 2004, 17 in 2010–2014 and 3 in 2015. P0 is complete from 2016, P1 and P2 from 2017.

## Processing

[`scripts/sdgs/build_sdgs.py`](../../scripts/sdgs/build_sdgs.py) builds `sdgs/sdgs.csv.gz` from the BPS tables as downloaded:

1. Reads P0 2004–2022 from the combined table and P0 2023–2026, P1 and P2 from the yearly tables; drops province rows and the notes under each table.
2. Matches districts by name, because the BPS tables have no codes: names are compared with `district_bahasa` in `gdp/gdp.csv` after removing case, spaces and punctuation. Old names in the 2004–2022 table are mapped: *Pontianak* → Mempawah (6104), *Mahakam Hulu* → Mahakam Ulu, *Karang Asem* → Karangasem, *Nduga \** → Nduga. All 514 districts match in every table.
3. Stops if a district appears twice in a year or if any row breaks P2 ≤ P1 ≤ P0.
4. Writes the long file (`sdgs/sdgs.csv.gz`) with flags for missing and removed values, then the wide files in this folder. Values are otherwise unchanged.

## Known issues

* **Sorong (9202), 2004, P1:** the BPS table gives 117.7, above P0 (53.7). P1 cannot exceed P0, so the value is removed (`flag = implausible_removed`). P0 and P2 for that year are kept.
* **Muna Barat, Buton Tengah and Buton Selatan, 2016:** BPS publishes P0 but not P1 or P2 (`flag = not_in_source`).
* **Comparisons over time:** each value is measured against the poverty line of that district and year. Check the BPS metadata for changes in method before reading long trends.

## Spending on essential services (target 1.a)

| Code | Indicator | Unit | SDG code | Years |
| --- | --- | --- | --- | --- |
| `essential_spending_share` | Spending on education, health and social protection as a percent of total spending of the district government. *Persentase belanja pendidikan, kesehatan dan perlindungan sosial terhadap total belanja* | percent | – (proxy for 1.a.2) | 2016–2018, 2020–2024 |

SDG 1.a.2 is the share of total government spending that goes to education, health and social protection. Here it is measured for the budget of each district government (APBD kabupaten/kota) only: spending by the central government and the province in the district is not included. Higher is better in the atlas, but a high share can also mean a small budget for everything else. Spending is classified by function (*fungsi*) as reported by the district to the Ministry of Finance; the share is (education + health + social protection) / the sum of all functions × 100, from realised spending (*realisasi*), not the budget.

**Source.**

* **DJPK (Directorate General of Fiscal Balance), Ministry of Finance**, *Realisasi Belanja per Fungsi (per Jenis)*, one Excel file per year, published on [djpk.kemenkeu.go.id](https://djpk.kemenkeu.go.id/) (the same open source as the Goal 17 revenue data). Files used: 2016 and 2017 (*Realisasi-Belanja-per-Fungsi-per-Jenis-2016/2017.xlsx*), 2018 (*Realisasi-2018_perfungsi_perjenis_260221.xlsx*), 2020 (*Belanja-Fungsi_Website_15112021.xlsx*), 2021 (*Realisasi_Belanja_Fungsi_per_Jenis_2021_17012023_publish.xlsx*, sheet `pv_proposionalitas`), 2022 (*12012024_Data_Realisasi_Belanja_Fungsi_2022.xlsx*), 2023 (*18112024_Data_Realisasi_Belanja_Fungsi_2023.xlsx*) and 2024 (*31102025_Realisasi_Belanja_Daerah_2024.xlsx*). The `source` column of the long file names the file of each value.
* **Checks only:** the DJPK *Laporan Realisasi Anggaran* (LRA) files of Goal 17 (total spending, *Belanja Daerah*) and the BPS publications *Statistik Keuangan Pemerintah Kabupaten/Kota 2023 dan 2024* and *2024 dan 2025*, table 4.10 (education and health ratios computed by BPS from DJPK data).

**Coverage.** The 508 districts with a budget of their own; the five cities and the regency of DKI Jakarta are `not_applicable` (the province budgets for them). Years 2016–2018 and 2020–2024: DJPK has no district file of realised spending by function for 2019 (the 2019 files are budgets), and the 2015 file has only 366 districts, most of which do not add up to the LRA total, so 2015 is not used. North Barito (6205) is missing from the 2024 file (`not_in_source`).

**Processing.** A script outside the repository reads the DJPK files as published, sums all spending types (51–54) by function, matches districts to `districtID` by name (the alias list of Goal 17) and writes one row per district and year with the totals, the share and two columns used here:

1. **Estimates kept** (`flag = estimate`): in 2021 DJPK marks 104 districts with "\*": their functions are estimated in proportion to the LRA summary, not reported. The values are kept (median 46.5%, against 48.7% for the other districts that year).
2. **2024 tagging:** the 2024 file puts most education spending and part of health spending in separate columns "Pendidikan Tagging" and "Kesehatan Tagging"; they are added to their function. With them, the functions add up to the LRA total in all 498 districts that have one.
3. **Values removed** (`flag = implausible_removed`, 158 values):
   * *Functions do not add up* (132): the sum of all functions is more than 5% above or below the LRA total spending of the same year: 61 districts in 2016, 45 in 2017, 11 in 2018, 13 in 2020 and 2 in 2022. 122 of them are below the total (incomplete reports, e.g. Rokan Hilir 2017 with 1% and South Tapanuli 2017 with 3% of the LRA total); 10 are above it.
   * *Total too large* (7, 2023, the only year without an LRA file): the sum of the functions is more than twice the mean of 2022 and 2024, nearly all of it in the function "economy": North Aceh, Bengkalis, Bangka, Rote Ndao, Paser, Parigi Moutong and Tojo Una-Una (e.g. Paser 12.7 trillion rupiah against 2.5 trillion in 2022). BPS table 4.10 for 2023 has the same values, so the error is in the DJPK data.
   * *One-year spike* (19): the share differs by more than 20 points from both neighbouring years (for 2016 and 2024, from the nearest year without a problem). Most are in 2024 (11), where some districts report no education or health spending at all (Surakarta City, Ternate City, West Halmahera and Melawi with 0%, Garut with 4%) or put other spending under education (Grobogan 84%); the others in 2024 are Subang, Gorontalo City, South Buru, Biak Numfor and Boven Digoel. The rest are Majalengka 2016, Jepara 2018, Soppeng and Nabire 2022, and Magelang City, Malang City, Pinrang and Enrekang 2023 (in 2023 BPS table 4.10 has the same low values).
4. **Check against BPS:** for 2023 the education and health shares equal BPS table 4.10 to 0.01 point in all 502 districts BPS lists. For 2024 the health share agrees (median difference 0.09 point), but the education share is a median 0.6 point higher in the DJPK file than in BPS (the reason is not documented; BPS may have used an earlier version of the 2024 data); the DJPK file is used because it adds up to the LRA total.

**What the data show.** The median share is 44–48% each year (education about 25–28%, health 13–18%, social protection about 1%). It is highest in Java (median 53.6% in 2024) and lowest in Papua (35.4%) and Kalimantan (38.9%), where the regencies spend more on administration, infrastructure and the economy; the lowest values in 2024 are Mamberamo Raya (15.1%), Banyuwangi (16.3%) and Yalimo (17.1%). Districts with more poverty spend a slightly smaller share (rank correlation with P0 −0.33 in 2016, −0.12 in 2024).

**Known issues.**

* A district's functional classification can change from year to year (in 2024 DJPK moved to a new tagging of education and health), so compare single years with care; 2021 has 104 estimated values.
* The function "social protection" is small in district budgets (about 1%): most social assistance is paid by the central government.
* Removed values are not filled. 376 of the 508 districts have a value in all eight years and 503 in at least six.

## How to use

```python
import pandas as pd

URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/main"
p0 = pd.read_csv(f"{URL}/sdgs/goal01_no_poverty/poverty_p0.csv")
p0[["districtID", "district", "p0_2004", "p0_2026"]].head()
```
