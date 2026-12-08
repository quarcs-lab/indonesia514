# MODIS MCD64A1 v061 Monthly Burned Area (Validated V2) for Indonesia514

*Luas Area Terbakar Bulanan MODIS MCD64A1 v061 (V2 Tervalidasi) untuk Indonesia514*

## Scientific Summary (English)

This dataset provides harmonized district-level monthly and annual observations for **514 Indonesian districts (kabupaten/kota)** derived from **MODIS/Terra+Aqua Burned Area Monthly L3 Global 500m SIN Grid V061 (MODIS/061/MCD64A1, V2 Extractor)** (NASA Land Processes Distributed Active Archive Center (LP DAAC)). Coverage spans **2000-11** to **2026-09** (311 months; 159,854 monthly rows; 13,878 annual rows). Validation status: **`PASS_WITH_DOCUMENTED_LIMITATIONS`**. Redistribution status: **`PUBLICATION_APPROVED`**.

## Ringkasan Ilmiah (Bahasa Indonesia)

Dataset ini menyajikan observasi bulanan dan tahunan terharmonisasi untuk **514 kabupaten/kota di Indonesia** yang diturunkan dari **MODIS/Terra+Aqua Burned Area Monthly L3 Global 500m SIN Grid V061 (MODIS/061/MCD64A1, V2 Extractor)** (NASA Land Processes Distributed Active Archive Center (LP DAAC)). Cakupan waktu meliputi **2000-11** hingga **2026-09** (311 bulan; 159,854 baris bulanan; 13,878 baris tahunan). Status validasi: **`PASS_WITH_DOCUMENTED_LIMITATIONS`**. Status redistribusi: **`PUBLICATION_APPROVED`**.

## Dataset Specification

| Attribute | Value |
|---|---|
| **Dataset Title** | MODIS MCD64A1 v061 Monthly Burned Area (Validated V2) for Indonesia514 |
| **Original Data Provider** | NASA Land Processes Distributed Active Archive Center (LP DAAC) |
| **Original Product & Version** | MODIS/Terra+Aqua Burned Area Monthly L3 Global 500m SIN Grid V061 (MODIS/061/MCD64A1, V2 Extractor) |
| **Official Source URL** | https://lpdaac.usgs.gov/products/mcd64a1v061/ |
| **DOI / Citation Reference** | https://doi.org/10.5067/MODIS/MCD64A1.061 |
| **Territorial Extraction & Consolidation** | Favio Sergio Leiva Cárdenas (Indonesia514 Research Team: Carlos Mendez, Rusli Abdulah, Bimo Arvianto, Favio Leiva) |
| **Native Spatial Resolution** | 500 m native MODIS Sinusoidal grid |
| **Native Temporal Resolution** | Monthly (native monthly burned area product) |
| **Geographic Architecture** | `maps/mapIndonesia514.gpkg` (`quarcs-lab/indonesia514`, commit `e885acc2efa26e641d07a4b1b2c892e6eb797e47`, 514 districts, 38 provinces, post-2022 BPS codes) |
| **Temporal Coverage** | `2000-11` to `2026-09` (311 months; incomplete boundary years: [2000, 2026]) |
| **Administrative Units** | 514 canonical districts |
| **Observations** | 159,854 monthly rows; 13,878 annual rows |
| **Scientific Variables** | 26 monthly numeric/scientific columns (48 total documented columns) |
| **Applicable Source Licence** | NASA ESDS Open Data Policy (CC0 1.0 / Public Domain) (https://www.earthdata.nasa.gov/engage/open-data-services-software-policies/data-use-guidance) |
| **Redistribution Status** | `PUBLICATION_APPROVED` |
| **Validation Status** | `PASS_WITH_DOCUMENTED_LIMITATIONS` |

## Methodology, QA, Missing Values, Zeros, and Limitations

- **Spatial & Temporal Aggregation:** sum of monthly burned area (distinct from unique annual burned surface if pixels burn in multiple months)
- **Annual Aggregation Rule:** sum of monthly burned area (distinct from unique annual burned surface if pixels burn in multiple months)
- **Missing Values & Zeros:** Missing observations are preserved as empty/NaN and never replaced with zero. Primary indicator (`burned_area_km2`): 251 missing, 145,574 valid zeros.
- **Known Limitations:**
  - 251 district-months have NaN burned_area_km2 where zero QA-valid land pixels were observed; valid unburned observations are explicitly 0.0 (V2 algorithm).

## Files and Variable Dictionary

- `data/fire_monthly.parquet` & `data/fire_monthly.csv.gz`
- `data/fire_annual.parquet` & `data/fire_annual.csv.gz`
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

> MODIS MCD64A1 v061 data provided by NASA EOSDIS Land Processes Distributed Active Archive Center (LP DAAC).

**Original Source:** Giglio, L., Justice, C., Boschetti, L., & Roy, D. (2021). MODIS/Terra+Aqua Burned Area Monthly L3 Global 500m SIN Grid V061. NASA EOSDIS Land Processes Distributed Active Archive Center. https://doi.org/10.5067/MODIS/MCD64A1.061

**Indonesia514 Repository:** Mendez, C., Abdulah, R., Arvianto, B., & Leiva, F. (2026). *Indonesia514: A Data Science Repository to Study Regional Development in Indonesia*. GitHub. https://github.com/quarcs-lab/indonesia514
