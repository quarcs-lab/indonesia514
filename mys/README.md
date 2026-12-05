# Mean Years of Schooling / Rata-rata Lama Sekolah

This folder contains district-level data for **Mean Years of Schooling (MYS)**, known in Indonesian as **Rata-rata Lama Sekolah (RLS)**.

## Indicator

- **Name:** Mean Years of Schooling
- **Label:** Mean Years of Schooling (MYS)
- **Unit:** Years
- **Definition:** Average number of years of formal schooling completed by the adult population. Confirm the age group and method against the original source.
- **Period:** 2010–2018 (columns `mys_2010` … `mys_2018`)

## Data Notes

- **Coverage:** 514 districts/cities (kabupaten/kota), no missing values.
- **District codes:** Uses the current district codes (`districtID`), including the 2022 Papua province split. The previous codes are kept in `districtID_old`.
- **Origin:** Migrated from the former `maps/Indonesia514mys.gpkg`, which used pre-2022 Papua codes. Values were recoded to current codes with the `districtID_old` → `districtID` crosswalk and rounded to 2 decimals (the largest rounding change was below 0.000001).
- **Renamed districts:** 6104 Pontianak is now Mempawah; 6411 Mahakam Hulu is now Mahakam Ulu. Names follow `gdp/gdp.csv`.

## File

- `mys.csv`: Main mean years of schooling dataset.

## Data Source

- Not documented in the original file. To be confirmed (likely BPS, Rata-rata Lama Sekolah, a component of the Human Development Index).
