# MODIS MOD13Q1 v061 Monthly Vegetation Indices (NDVI and EVI) for Indonesia514

*Indeks Vegetasi Bulanan MODIS MOD13Q1 v061 (NDVI dan EVI) untuk Indonesia514*

## Scientific Summary (English)

This dataset provides harmonized district-level monthly and annual observations for **514 Indonesian districts (kabupaten/kota)** derived from **MODIS/Terra Vegetation Indices 16-Day L3 Global 250m SIN Grid V061 (MODIS/061/MOD13Q1)** (NASA Land Processes Distributed Active Archive Center (LP DAAC)). Coverage spans **2000-03** to **2026-10** (320 months; 164,480 monthly rows; 13,878 annual rows). Validation status: **`PASS_WITH_DOCUMENTED_LIMITATIONS`**. Redistribution status: **`PUBLICATION_APPROVED`**.

## Ringkasan Ilmiah (Bahasa Indonesia)

Dataset ini menyajikan observasi bulanan dan tahunan terharmonisasi untuk **514 kabupaten/kota di Indonesia** yang diturunkan dari **MODIS/Terra Vegetation Indices 16-Day L3 Global 250m SIN Grid V061 (MODIS/061/MOD13Q1)** (NASA Land Processes Distributed Active Archive Center (LP DAAC)). Cakupan waktu meliputi **2000-03** hingga **2026-10** (320 bulan; 164,480 baris bulanan; 13,878 baris tahunan). Status validasi: **`PASS_WITH_DOCUMENTED_LIMITATIONS`**. Status redistribusi: **`PUBLICATION_APPROVED`**.

## Dataset Specification

| Attribute | Value |
|---|---|
| **Dataset Title** | MODIS MOD13Q1 v061 Monthly Vegetation Indices (NDVI and EVI) for Indonesia514 |
| **Original Data Provider** | NASA Land Processes Distributed Active Archive Center (LP DAAC) |
| **Original Product & Version** | MODIS/Terra Vegetation Indices 16-Day L3 Global 250m SIN Grid V061 (MODIS/061/MOD13Q1) |
| **Official Source URL** | https://lpdaac.usgs.gov/products/mod13q1v061/ |
| **DOI / Citation Reference** | https://doi.org/10.5067/MODIS/MOD13Q1.061 |
| **Territorial Extraction & Consolidation** | Favio Sergio Leiva Cárdenas (Indonesia514 Research Team: Carlos Mendez, Rusli Abdulah, Bimo Arvianto, Favio Leiva) |
| **Native Spatial Resolution** | 250 m native MODIS Sinusoidal grid |
| **Native Temporal Resolution** | 16-day composites aggregated to monthly pixel medians |
| **Geographic Architecture** | `maps/mapIndonesia514.gpkg` (`quarcs-lab/indonesia514`, commit `e885acc2efa26e641d07a4b1b2c892e6eb797e47`, 514 districts, 38 provinces, post-2022 BPS codes) |
| **Temporal Coverage** | `2000-03` to `2026-10` (320 months; incomplete boundary years: [2000, 2026]) |
| **Administrative Units** | 514 canonical districts |
| **Observations** | 164,480 monthly rows; 13,878 annual rows |
| **Scientific Variables** | 31 monthly numeric/scientific columns (56 total documented columns) |
| **Applicable Source Licence** | NASA ESDS Open Data Policy (CC0 1.0 / Public Domain) (https://www.earthdata.nasa.gov/engage/open-data-services-software-policies/data-use-guidance) |
| **Redistribution Status** | `PUBLICATION_APPROVED` |
| **Validation Status** | `PASS_WITH_DOCUMENTED_LIMITATIONS` |

## Methodology, QA, Missing Values, Zeros, and Limitations

- **Spatial & Temporal Aggregation:** unweighted arithmetic mean of monthly NDVI and EVI district means across observed months, with complete_year flag
- **Annual Aggregation Rule:** unweighted arithmetic mean of monthly NDVI and EVI district means across observed months, with complete_year flag
- **Missing Values & Zeros:** Missing observations are preserved as empty/NaN and never replaced with zero. Primary indicator (`ndvi_mean`): 1,008 missing, 0 valid zeros.
- **Known Limitations:**
  - 1,008 district-months have NaN ndvi_mean under MODIS SummaryQA in [0,1] cloud/quality masking.

## Files and Variable Dictionary

- `data/ndvievi_monthly.parquet` & `data/ndvievi_monthly.csv.gz`
- `data/ndvievi_annual.parquet` & `data/ndvievi_annual.csv.gz`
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

> MODIS MOD13Q1 v061 data provided by NASA EOSDIS Land Processes Distributed Active Archive Center (LP DAAC).

**Original Source:** Didan, K. (2021). MODIS/Terra Vegetation Indices 16-Day L3 Global 250m SIN Grid V061. NASA EOSDIS Land Processes Distributed Active Archive Center. https://doi.org/10.5067/MODIS/MOD13Q1.061

**Indonesia514 Repository:** Mendez, C., Abdulah, R., Arvianto, B., & Leiva, F. (2026). *Indonesia514: A Data Science Repository to Study Regional Development in Indonesia*. GitHub. https://github.com/quarcs-lab/indonesia514

## Public GitHub Core Panel vs. Complete Research Dataset (`DATA_POLICY.md` 25 MB Rule)

To comply with `quarcs-lab/indonesia514` `DATA_POLICY.md` (maximum 25 MB per file on GitHub), the public GitHub file `ndvievi_monthly_core.csv.gz` (11.287 MB, 21 columns) retains the canonical identifiers, `month_year`, primary indicators, dispersion, and spatial coverage diagnostics. The following **22 secondary distribution/area columns** are excluded from the GitHub core monthly file and remain preserved in the complete research dataset (`ndvievi_monthly.parquet` and `ndvievi_monthly.csv.gz`, 33.958 MB, slated for Zenodo archival):

- Excluded from `ndvievi_monthly_core.csv.gz`: `ndvi_min, ndvi_max, ndvi_p10, ndvi_p25, ndvi_p75, ndvi_p90, ndvi_iqr, ndvi_valid_pixel_count, ndvi_valid_area_m2, ndvi_valid_obs_mean, evi_min, evi_max, evi_p10, evi_p25, evi_p75, evi_p90, evi_iqr, evi_valid_pixel_count, evi_valid_area_m2, evi_valid_obs_mean, district_area_m2, grid_area_m2`
