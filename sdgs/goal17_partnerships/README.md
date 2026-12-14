# Goal 17: Partnerships for the goals

District indicators for Goal 17 (*strengthen the means of implementation and revitalize the Global Partnership for Sustainable Development*). The format, flags and the long file shared by all goals are described in [`sdgs/README.md`](../README.md).

## Files in this folder

| File | Content |
| --- | --- |
| `pad_share.csv` | Own-source revenue (PAD) as a percent of total revenue, wide format: 514 rows, identifier columns, then `pad_2015` … `pad_2024` |
| `local_tax_share.csv` | Regional tax as a percent of total revenue: `pajak_2015` … `pajak_2024` |

The same values, with flags, are in the long file [`sdgs/sdgs.csv.gz`](../sdgs.csv.gz) (indicators `pad_share` and `local_tax_share`).

## Indicators

| Code | Indicator | Unit | Target | Years |
| --- | --- | --- | --- | --- |
| `pad_share` | Own-source revenue (*Pendapatan Asli Daerah*, PAD) as a percent of the total revenue of the district government. *Persentase PAD terhadap total pendapatan daerah (derajat desentralisasi fiskal)* | percent of revenue | 17.1 (proxy) | 2015–2024 |
| `local_tax_share` | Regional tax (*pajak daerah*) as a percent of the total revenue of the district government. *Persentase pajak daerah terhadap total pendapatan daerah* | percent of revenue | 17.1.2 (proxy) | 2015–2024 |

Target 17.1 is to strengthen domestic resource mobilisation to improve the capacity to collect tax and other revenue. Its indicators are national: 17.1.1 is government revenue as a percent of GDP, and 17.1.2 the proportion of the domestic budget funded by domestic taxes. At the district level, the closest measures are the shares of the district's own revenue in its budget: most district revenue is transfers from the central government (*dana perimbangan*/*transfer ke daerah*), and PAD is what the district raises itself (regional taxes, user charges, profits of regional enterprises and other own revenue). Higher is better for both. BPS publishes the same two ratios as *derajat desentralisasi* and *rasio pajak daerah*.

* **Realised revenue** (*realisasi*), not the budget plan, from the budget realisation reports (*Laporan Realisasi Anggaran*, LRA) of the district governments.
* **Total revenue** is *pendapatan daerah*: PAD, transfers and other legal revenue (*lain-lain pendapatan daerah yang sah*). Financing (*pembiayaan*) is not revenue.
* **DKI Jakarta.** The five cities and the regency of DKI Jakarta are administrative areas of the province and have no budget of their own. Their values are empty with the flag `not_applicable`.

## Sources

* **2015–2022 and 2024: DJPK, Ministry of Finance** (*Direktorat Jenderal Perimbangan Keuangan, Kementerian Keuangan*), the files of realised regional budgets (*Realisasi APBD*) by local government, from the DJPK data portal (https://djpk.kemenkeu.go.id/portal/data/apbd), one file per year:
  `LRA-2015_update-28-Januari-2020.xlsx`, `LRA-2016_update-28-Januari-2020.xlsx`, `LRA_2017_update_23_November_2022.xlsx`, `LRA2018_10092020-Website-1.xlsx`, `LRA-2019_update-21-Oktober-2020.xlsx`, `Realisasi-APBD-2020_08092021.xlsx`, `Realisasi-APBD-2021_19102022.xlsx`, `10012024_Data_Realisasi_Ringkas_APBD_2022.xlsx` and `31102025_Data_Realisasi_Ringkas_APBD_2024.xlsx`. The shares are computed from the rupiah amounts of total revenue, PAD and regional tax.
* **2023, and ten districts missing from the DJPK 2024 file: BPS**, *Statistik Keuangan Pemerintah Kabupaten/Kota 2023 dan 2024* (released 31 December 2024) and *… 2024 dan 2025* (released 31 December 2025), tables 4.3 (*rasio pajak daerah*) and 4.4 (*derajat desentralisasi*), by province, as printed (2 decimals). BPS builds these tables from the same DJPK data. No DJPK file for 2023 was available. The ten districts filled from BPS in 2024 are Kudus, North Barito (no value in BPS either), Murung Raya, Pinrang, Teluk Bintuni, South Sorong, Mamberamo Raya, Mappi, Jayawijaya and Tolikara; the column `source` of `sdgs.csv.gz` names the file or table of each value.
* **Licence.** The DJPK files and the BPS publications are public government statistics; neither states a licence. Cite DJPK, Ministry of Finance (and BPS for 2023) when you use these data.

## Processing

The files and the scripts that read them are kept by the maintainers outside this repository; the steps:

1. **DJPK files.** In each file the rows of total revenue, PAD and regional tax are found by their labels, and each local government column (or row, in the 2019 file) is matched to `districtID` by name. All 508 districts outside DKI Jakarta are matched in every year; the few names that differ are official renamings or short forms (for example Pangkep → Pangkajene dan Kepulauan, Mamuju Utara → Pasangkayu, Maluku Tenggara Barat → Kepulauan Tanimbar, Toba Samosir → Toba).
2. **Checks.** One value per district and year; revenue above zero; PAD not empty and not negative; regional tax not above PAD and PAD not above revenue.
3. **The definitions match BPS.** For 2024, where both exist, the BPS tables equal the shares computed from the DJPK file to 2 decimals for 498 districts (PAD) and 497 (tax). The 2022 edition of the BPS publication adds *lain-lain pendapatan sesuai ketentuan* to PAD, so it is not used.
4. Values are rounded to 2 decimals, as BPS prints them.

## Coverage and flags

* 508 districts in every year; the 6 areas of DKI Jakarta are `not_applicable`.
* **Missing (`not_in_source`):** North Barito 2024 (both indicators; in neither DJPK nor BPS); regional tax of Puncak 2021 and 2022 and of Tolikara 2021 (empty in the DJPK files).
* **Removed (`implausible_removed`):** regional tax of West Kutai 2022, which is −10.6 million rupiah in the DJPK file (34.9 billion in 2021 and 43.2 billion in 2024).
* **Zero regional tax.** The DJPK files give a regional tax of exactly 0 for some highland Papua regencies in some years (Central Mamberamo, Intan Jaya, Pegunungan Arfak 2015–2019; Puncak and Tolikara 2015–2020; Deiyai and South Manokwari 2015–2016; Nduga 2017). These are kept as published. Some other Papua values are below 0.005% and print as 0.00.
* **2017 is higher.** PAD rises in 2017 and falls back in 2018 in many districts: the median PAD share is 7.3% (2016), 10.2% (2017) and 8.8% (2018), and the PAD of all districts together 96, 125 and 114 trillion rupiah. The rise is in other own-source revenue (*lain-lain PAD yang sah*: 39.7, 58.3 and 44.3 trillion), not in regional tax. The BPS publication for 2017 (*Statistik Keuangan Pemerintah Kabupaten/Kota 2017–2018*) has the same values, so they are kept as published. Compare 2017 with the years around it with care.

## Values

PAD is a small part of district revenue. The median district raised 7.3% of its revenue itself in 2015 and 10.5% in 2024; for regional tax the median was 1.5% (2015) and 2.9% (2024). For all districts together (sum of PAD over sum of revenue), the PAD share rose from 13.3% in 2015 to 18.0% in 2024. The highest shares are in Badung (Bali, 87% in 2023 and 2024, a tourism economy), Surabaya City (about 60%), Gianyar, Tangerang, the cities of Tangerang, South Tangerang, Semarang and Denpasar. In 2024 ten regencies of Papua are below 1%, the lowest Nduga (0.3%), Mamberamo Raya, Puncak, Lanny Jaya and Central Mamberamo. Year-to-year changes above 15 points occur only in Badung (2020 and 2022, the fall and return of tourism with COVID-19), Gianyar (2023) and Siak (2023).

## In the atlas

The [SDG atlas](../../atlas/sdgs/README.md) shows both indicators, but they are not part of a Goal 17 score or the SDG index: the six areas of DKI Jakarta have no value, so counting them would leave those areas without an index.

## How to use

```python
import pandas as pd

URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/main"
p = pd.read_csv(f"{URL}/sdgs/goal17_partnerships/pad_share.csv")
p.groupby("island")[["pad_2015", "pad_2024"]].median()
```
