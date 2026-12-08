# EDGAR 2026 GHG Monthly District Biogenic CO2 (CO2BIO) Emissions for Indonesia514

*Emisi CO2 Biogenik (CO2BIO) Bulanan Kabupaten/Kota EDGAR 2026 GHG untuk Indonesia514*

## Scientific Summary (English)

This dataset provides harmonized district-level monthly and annual observations for **514 Indonesian districts (kabupaten/kota)** derived from **EDGAR_2026_GHG Community GHG Database — CO2BIO (2000-2025)** (European Commission, Joint Research Centre (JRC)). Coverage spans **2000-01** to **2025-12** (312 months; 160,368 monthly rows; 13,364 annual rows). Validation status: **`PASS_WITH_DOCUMENTED_LIMITATIONS`**. Redistribution status: **`PUBLICATION_APPROVED`**.

## Ringkasan Ilmiah (Bahasa Indonesia)

Dataset ini menyajikan observasi bulanan dan tahunan terharmonisasi untuk **514 kabupaten/kota di Indonesia** yang diturunkan dari **EDGAR_2026_GHG Community GHG Database — CO2BIO (2000-2025)** (European Commission, Joint Research Centre (JRC)). Cakupan waktu meliputi **2000-01** hingga **2025-12** (312 bulan; 160,368 baris bulanan; 13,364 baris tahunan). Status validasi: **`PASS_WITH_DOCUMENTED_LIMITATIONS`**. Status redistribusi: **`PUBLICATION_APPROVED`**.

## Dataset Specification

| Attribute | Value |
|---|---|
| **Dataset Title** | EDGAR 2026 GHG Monthly District Biogenic CO2 (CO2BIO) Emissions for Indonesia514 |
| **Original Data Provider** | European Commission, Joint Research Centre (JRC) |
| **Original Product & Version** | EDGAR_2026_GHG Community GHG Database — CO2BIO (2000-2025) |
| **Official Source URL** | https://edgar.jrc.ec.europa.eu/dataset_ghg2026 |
| **DOI / Citation Reference** | https://edgar.jrc.ec.europa.eu/dataset_ghg2026 |
| **Territorial Extraction & Consolidation** | Favio Sergio Leiva Cárdenas (Indonesia514 Research Team: Carlos Mendez, Rusli Abdulah, Bimo Arvianto, Favio Leiva) |
| **Native Spatial Resolution** | 0.1 deg (~11.1 km native EDGAR grid; EPSG:6933 equal-area allocation) |
| **Native Temporal Resolution** | Monthly |
| **Geographic Architecture** | `maps/mapIndonesia514.gpkg` (`quarcs-lab/indonesia514`, commit `e885acc2efa26e641d07a4b1b2c892e6eb797e47`, 514 districts, 38 provinces, post-2022 BPS codes) |
| **Temporal Coverage** | `2000-01` to `2025-12` (312 months; incomplete boundary years: []) |
| **Administrative Units** | 514 canonical districts |
| **Observations** | 160,368 monthly rows; 13,364 annual rows |
| **Scientific Variables** | 8 monthly numeric/scientific columns (24 total documented columns) |
| **Applicable Source Licence** | CC BY 4.0 (European Union / JRC) (https://creativecommons.org/licenses/by/4.0/) |
| **Redistribution Status** | `PUBLICATION_APPROVED` |
| **Validation Status** | `PASS_WITH_DOCUMENTED_LIMITATIONS` |

## Methodology, QA, Missing Values, Zeros, and Limitations

- **Spatial & Temporal Aggregation:** Conservative equal-area (EPSG:6933) sparse district-cell intersection allocation; assumes uniform within-cell distribution
- **Annual Aggregation Rule:** Sum of monthly emissions (min_count=12) with complete_year flag.
- **Missing Values & Zeros:** Missing observations are preserved as empty/NaN and never replaced with zero. Primary indicator (`CO2BIO__BUILDINGS`): 0 missing, 0 valid zeros.
- **Known Limitations:**
  - CO2BIO__IND_PROCESSES has no upstream source files before 2008 (preserved as NaN for 2000-2007, not zero).
  - EDGAR 0.1-degree equal-area (EPSG:6933) conservative intersection allocation assumes uniform within-cell emission density.

## Files and Variable Dictionary

- `data/edgar_co2bio_monthly.parquet` & `data/edgar_co2bio_monthly.csv.gz`
- `data/edgar_co2bio_annual.parquet` & `data/edgar_co2bio_annual.csv.gz`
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

> EDGAR (Emissions Database for Global Atmospheric Research) Community GHG Database version EDGAR_2026_GHG (2026), European Commission Joint Research Centre (JRC), licensed under CC BY 4.0.

**Original Source:** Crippa, M., Guizzardi, D., Pagani, F., et al. (2026). EDGAR_2026_GHG Community Greenhouse Gas Emissions Database. European Commission, Joint Research Centre (JRC). https://edgar.jrc.ec.europa.eu/dataset_ghg2026

**Indonesia514 Repository:** Mendez, C., Abdulah, R., Arvianto, B., & Leiva, F. (2026). *Indonesia514: A Data Science Repository to Study Regional Development in Indonesia*. GitHub. https://github.com/quarcs-lab/indonesia514
