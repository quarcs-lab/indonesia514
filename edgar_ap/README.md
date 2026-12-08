# EDGAR v8.1 Monthly Sectoral Air Pollutant Emissions for Indonesia514

*Emisi Polutan Udara Sektoral Bulanan EDGAR v8.1 untuk Indonesia514*

## Scientific Summary (English)

This dataset provides harmonized district-level monthly and annual observations for **514 Indonesian districts (kabupaten/kota)** derived from **EDGAR v8.1 Global Air Pollutant Emissions (2000-2022)** (European Commission, Joint Research Centre (JRC)). Coverage spans **2000-01** to **2022-12** (276 months; 141,864 monthly rows; 11,822 annual rows). Validation status: **`PASS_WITH_DOCUMENTED_LIMITATIONS`**. Redistribution status: **`PUBLICATION_APPROVED`**.

## Ringkasan Ilmiah (Bahasa Indonesia)

Dataset ini menyajikan observasi bulanan dan tahunan terharmonisasi untuk **514 kabupaten/kota di Indonesia** yang diturunkan dari **EDGAR v8.1 Global Air Pollutant Emissions (2000-2022)** (European Commission, Joint Research Centre (JRC)). Cakupan waktu meliputi **2000-01** hingga **2022-12** (276 bulan; 141,864 baris bulanan; 11,822 baris tahunan). Status validasi: **`PASS_WITH_DOCUMENTED_LIMITATIONS`**. Status redistribusi: **`PUBLICATION_APPROVED`**.

## Dataset Specification

| Attribute | Value |
|---|---|
| **Dataset Title** | EDGAR v8.1 Monthly Sectoral Air Pollutant Emissions for Indonesia514 |
| **Original Data Provider** | European Commission, Joint Research Centre (JRC) |
| **Original Product & Version** | EDGAR v8.1 Global Air Pollutant Emissions (2000-2022) |
| **Official Source URL** | https://edgar.jrc.ec.europa.eu/dataset_ap81 |
| **DOI / Citation Reference** | https://doi.org/10.5194/essd-16-2811-2024 |
| **Territorial Extraction & Consolidation** | Favio Sergio Leiva Cárdenas (Indonesia514 Research Team: Carlos Mendez, Rusli Abdulah, Bimo Arvianto, Favio Leiva) |
| **Native Spatial Resolution** | 0.1 deg (~11.1 km native EDGAR grid; EPSG:6933 equal-area allocation) |
| **Native Temporal Resolution** | Monthly |
| **Geographic Architecture** | `maps/mapIndonesia514.gpkg` (`quarcs-lab/indonesia514`, commit `e885acc2efa26e641d07a4b1b2c892e6eb797e47`, 514 districts, 38 provinces, post-2022 BPS codes) |
| **Temporal Coverage** | `2000-01` to `2022-12` (276 months; incomplete boundary years: []) |
| **Administrative Units** | 514 canonical districts |
| **Observations** | 141,864 monthly rows; 11,822 annual rows |
| **Scientific Variables** | 71 monthly numeric/scientific columns (87 total documented columns) |
| **Applicable Source Licence** | CC BY 4.0 (European Commission JRC) (https://edgar.jrc.ec.europa.eu/dataset_ap81) |
| **Redistribution Status** | `PUBLICATION_APPROVED` |
| **Validation Status** | `PASS_WITH_DOCUMENTED_LIMITATIONS` |

## Methodology, QA, Missing Values, Zeros, and Limitations

- **Spatial & Temporal Aggregation:** Conservative equal-area (EPSG:6933) sparse district-cell intersection allocation; assumes uniform within-cell distribution
- **Annual Aggregation Rule:** Sum of monthly emissions (min_count=12) with complete_year flag.
- **Missing Values & Zeros:** Missing observations are preserved as empty/NaN and never replaced with zero. Primary indicator (`PM2.5__TRANSPORT`): 0 missing, 0 valid zeros.
- **Known Limitations:**
  - NOX__AGRICULTURE for year 2000 is NaN (upstream JRC NetCDF is empty); 70 other AP series for 2000 were recovered from validated checkpoints. OC__IND_PROCESSES is structurally absent from upstream EDGAR v8.1 AP.
  - EDGAR 0.1-degree equal-area (EPSG:6933) conservative intersection allocation assumes uniform within-cell emission density.

## Files and Variable Dictionary

- `data/edgar_ap_monthly.parquet` & `data/edgar_ap_monthly.csv.gz`
- `data/edgar_ap_annual.parquet` & `data/edgar_ap_annual.csv.gz`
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

> Source: European Commission, Joint Research Centre (JRC). Emissions Database for Global Atmospheric Research (EDGAR) v8.1 Air Pollutant Emissions (https://edgar.jrc.ec.europa.eu/dataset_ap81), licensed under CC BY 4.0.

**Original Source:** Crippa, M., Guizzardi, D., Pagani, F., et al. (2024). Insights into the spatial distribution of global, national, and subnational greenhouse gas emissions in EDGAR. Earth System Science Data, 16, 2811-2830. https://doi.org/10.5194/essd-16-2811-2024

**Indonesia514 Repository:** Mendez, C., Abdulah, R., Arvianto, B., & Leiva, F. (2026). *Indonesia514: A Data Science Repository to Study Regional Development in Indonesia*. GitHub. https://github.com/quarcs-lab/indonesia514

## Public GitHub Partitioning vs. Complete Research Dataset (`DATA_POLICY.md` 25 MB Rule)

To comply with the 25 MB GitHub file limit without dropping any of the 71 substance–sector air pollutant series, `edgar_ap` is delivered on GitHub as **9 per-substance monthly `.csv.gz` files** (`edgar_ap_<substance>_monthly.csv.gz`, each <= 25 MB) plus the unified 71-series `edgar_ap_annual.csv.gz`. **Zero variables are excluded** from the public monthly release. The unified 71-series monthly Parquet/CSV.GZ research archive remains preserved in local research storage for Zenodo archival.
