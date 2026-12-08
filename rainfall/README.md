# NASA GPM IMERG V07 Monthly Accumulated Precipitation for Indonesia514

*Curah Hujan Akumulasi Bulanan NASA GPM IMERG V07 untuk Indonesia514*

## Scientific Summary (English)

This dataset provides harmonized district-level monthly and annual observations for **514 Indonesian districts (kabupaten/kota)** derived from **NASA GPM IMERG V07 (NASA/GPM_L3/IMERG_V07)** (NASA Goddard Earth Sciences Data and Information Services Center (GES DISC) / PPS). Coverage spans **1998-01** to **2026-11** (347 months; 178,358 monthly rows; 14,906 annual rows). Validation status: **`PASS_WITH_DOCUMENTED_LIMITATIONS`**. Redistribution status: **`PUBLICATION_APPROVED`**.

## Ringkasan Ilmiah (Bahasa Indonesia)

Dataset ini menyajikan observasi bulanan dan tahunan terharmonisasi untuk **514 kabupaten/kota di Indonesia** yang diturunkan dari **NASA GPM IMERG V07 (NASA/GPM_L3/IMERG_V07)** (NASA Goddard Earth Sciences Data and Information Services Center (GES DISC) / PPS). Cakupan waktu meliputi **1998-01** hingga **2026-11** (347 bulan; 178,358 baris bulanan; 14,906 baris tahunan). Status validasi: **`PASS_WITH_DOCUMENTED_LIMITATIONS`**. Status redistribusi: **`PUBLICATION_APPROVED`**.

## Dataset Specification

| Attribute | Value |
|---|---|
| **Dataset Title** | NASA GPM IMERG V07 Monthly Accumulated Precipitation for Indonesia514 |
| **Original Data Provider** | NASA Goddard Earth Sciences Data and Information Services Center (GES DISC) / PPS |
| **Original Product & Version** | NASA GPM IMERG V07 (NASA/GPM_L3/IMERG_V07) |
| **Official Source URL** | https://gpm.nasa.gov/data/imerg |
| **DOI / Citation Reference** | https://doi.org/10.5067/GPM/IMERG/3B-HH/07 |
| **Territorial Extraction & Consolidation** | Favio Sergio Leiva Cárdenas (Indonesia514 Research Team: Carlos Mendez, Rusli Abdulah, Bimo Arvianto, Favio Leiva) |
| **Native Spatial Resolution** | 0.1 deg (~11.1 km native IMERG grid) |
| **Native Temporal Resolution** | 30-minute native granules aggregated to monthly sums |
| **Geographic Architecture** | `maps/mapIndonesia514.gpkg` (`quarcs-lab/indonesia514`, commit `e885acc2efa26e641d07a4b1b2c892e6eb797e47`, 514 districts, 38 provinces, post-2022 BPS codes) |
| **Temporal Coverage** | `1998-01` to `2026-11` (347 months; incomplete boundary years: [2026]) |
| **Administrative Units** | 514 canonical districts |
| **Observations** | 178,358 monthly rows; 14,906 annual rows |
| **Scientific Variables** | 21 monthly numeric/scientific columns (43 total documented columns) |
| **Applicable Source Licence** | NASA ESDS Open Data Policy (CC0 1.0 / Public Domain) (https://www.earthdata.nasa.gov/engage/open-data-services-software-policies/data-use-guidance) |
| **Redistribution Status** | `PUBLICATION_APPROVED` |
| **Validation Status** | `PASS_WITH_DOCUMENTED_LIMITATIONS` |

## Methodology, QA, Missing Values, Zeros, and Limitations

- **Spatial & Temporal Aggregation:** sum of monthly precip_mean (mm/year) with complete_year flag requiring 12 complete months
- **Annual Aggregation Rule:** sum of monthly precip_mean (mm/year) with complete_year flag requiring 12 complete months
- **Missing Values & Zeros:** Missing observations are preserved as empty/NaN and never replaced with zero. Primary indicator (`precip_mean`): 515 missing, 44 valid zeros.
- **Known Limitations:**
  - 7,196 district-months include provisional GPM IMERG V07 half-hourly granules (flagged in n_provisional_images).
  - 514 district-months have incomplete_month=False and are masked as NaN rather than extrapolated.

## Files and Variable Dictionary

- `data/rainfall_monthly.parquet` & `data/rainfall_monthly.csv.gz`
- `data/rainfall_annual.parquet` & `data/rainfall_annual.csv.gz`
- `metadata/data_dictionary.csv` & `metadata/data_dictionary.md` (EN/ID, zero undocumented columns)
- `metadata/provenance.json`, `metadata/temporal_coverage.csv`, `metadata/spatial_coverage.csv`, `metadata/checksums.sha256`
- `validation/validation_report.md`, `validation/validation_results.json`, `validation/missing_values.csv`, `validation/zero_values.csv`
- `code/` — original extraction script/notebook and reproducible `consolidate.py`
- `LICENSE.md` & `CITATION.bib`

## Reproducibility

```bash
python code/consolidate.py
```

## Attribution & Citation

> Data provided by NASA Goddard Earth Sciences Data and Information Services Center (GES DISC) / GPM Science Team (IMERG V07).

**Original Source:** Huffman, G. J., Stocker, E. F., Bolvin, D. T., Nelkin, E. J., & Tan, J. (2023). GPM IMERG Final Precipitation L3 Half Hourly 0.1 degree x 0.1 degree V07. Goddard Earth Sciences Data and Information Services Center (GES DISC). https://doi.org/10.5067/GPM/IMERG/3B-HH/07

**Indonesia514 Repository:** Mendez, C., Abdulah, R., Arvianto, B., & Leiva, F. (2026). *Indonesia514: A Data Science Repository to Study Regional Development in Indonesia*. GitHub. https://github.com/quarcs-lab/indonesia514
