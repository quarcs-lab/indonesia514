# SatPM V6.GL.03 Monthly Surface PM2.5 Concentrations for Indonesia514

*Konsentrasi PM2.5 Permukaan Bulanan SatPM V6.GL.03 untuk Indonesia514*

## Scientific Summary (English)

This dataset provides harmonized district-level monthly and annual observations for **514 Indonesian districts (kabupaten/kota)** derived from **SatPM V6.GL.03 (Asia regional monthly NetCDF)** (Atmospheric Composition Analysis Group (ACAG), Washington University in St. Louis). Coverage spans **1998-01** to **2024-12** (324 months; 166,536 monthly rows; 13,878 annual rows). Validation status: **`PASS_WITH_DOCUMENTED_LIMITATIONS`**. Redistribution status: **`PUBLICATION_APPROVED`**.

## Ringkasan Ilmiah (Bahasa Indonesia)

Dataset ini menyajikan observasi bulanan dan tahunan terharmonisasi untuk **514 kabupaten/kota di Indonesia** yang diturunkan dari **SatPM V6.GL.03 (Asia regional monthly NetCDF)** (Atmospheric Composition Analysis Group (ACAG), Washington University in St. Louis). Cakupan waktu meliputi **1998-01** hingga **2024-12** (324 bulan; 166,536 baris bulanan; 13,878 baris tahunan). Status validasi: **`PASS_WITH_DOCUMENTED_LIMITATIONS`**. Status redistribusi: **`PUBLICATION_APPROVED`**.

## Dataset Specification

| Attribute | Value |
|---|---|
| **Dataset Title** | SatPM V6.GL.03 Monthly Surface PM2.5 Concentrations for Indonesia514 |
| **Original Data Provider** | Atmospheric Composition Analysis Group (ACAG), Washington University in St. Louis |
| **Original Product & Version** | SatPM V6.GL.03 (Asia regional monthly NetCDF) |
| **Official Source URL** | https://sites.wustl.edu/acag/datasets/surface-pm2-5/ |
| **DOI / Citation Reference** | https://doi.org/10.1021/acsestair.3c00054 |
| **Territorial Extraction & Consolidation** | Favio Sergio Leiva Cárdenas (Indonesia514 Research Team: Carlos Mendez, Rusli Abdulah, Bimo Arvianto, Favio Leiva) |
| **Native Spatial Resolution** | 0.01 deg (~1.1 km) |
| **Native Temporal Resolution** | Monthly |
| **Geographic Architecture** | `maps/mapIndonesia514.gpkg` (`quarcs-lab/indonesia514`, commit `e885acc2efa26e641d07a4b1b2c892e6eb797e47`, 514 districts, 38 provinces, post-2022 BPS codes) |
| **Temporal Coverage** | `1998-01` to `2024-12` (324 months; incomplete boundary years: []) |
| **Administrative Units** | 514 canonical districts |
| **Observations** | 166,536 monthly rows; 13,878 annual rows |
| **Scientific Variables** | 21 monthly numeric/scientific columns (42 total documented columns) |
| **Applicable Source Licence** | CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/) |
| **Redistribution Status** | `PUBLICATION_APPROVED` |
| **Validation Status** | `PASS_WITH_DOCUMENTED_LIMITATIONS` |

## Methodology, QA, Missing Values, Zeros, and Limitations

- **Spatial & Temporal Aggregation:** Area-based pixel-center zonal statistics with all-touched fallback flagged by pm25_used_all_touched_fallback; NOT population-weighted exposure
- **Annual Aggregation Rule:** day-weighted mean of monthly area-based pm25_mean
- **Missing Values & Zeros:** Missing observations are preserved as empty/NaN and never replaced with zero. Primary indicator (`pm25_mean`): 0 missing, 0 valid zeros.
- **Known Limitations:**
  - Area-weighted pixel-center spatial aggregation (NOT population-weighted exposure). 0 district-months (0 small districts: []) used all-touched fallback (flagged).

## Files and Variable Dictionary

- `data/pm25_monthly.parquet` & `data/pm25_monthly.csv.gz`
- `data/pm25_annual.parquet` & `data/pm25_annual.csv.gz`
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

> Surface PM2.5 (V6.GL.03) dataset provided by the Atmospheric Composition Analysis Group, Washington University in St. Louis (CC BY 4.0). Cite Shen et al. (2024).

**Original Source:** Shen, S., Li, C., van Donkelaar, A., Jacobs, N., Wang, C., & Martin, R. V. (2024). Enhancing Global Estimation of Fine Particulate Matter Concentrations by Including Geophysical a Priori Information in Deep Learning. ACS ES&T Air, 1(5), 332-345. https://doi.org/10.1021/acsestair.3c00054

**Indonesia514 Repository:** Mendez, C., Abdulah, R., Arvianto, B., & Leiva, F. (2026). *Indonesia514: A Data Science Repository to Study Regional Development in Indonesia*. GitHub. https://github.com/quarcs-lab/indonesia514
