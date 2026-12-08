# ERA5-Land Monthly Near-Surface Air Temperature (2m) for Indonesia514

*Suhu Udara Dekat Permukaan Bulanan ERA5-Land (2m) untuk Indonesia514*

## Scientific Summary (English)

This dataset provides harmonized district-level monthly and annual observations for **514 Indonesian districts (kabupaten/kota)** derived from **ECMWF ERA5-Land Monthly Aggregated (ECMWF/ERA5_LAND/MONTHLY_AGGR)** (ECMWF / Copernicus Climate Change Service (C3S)). Coverage spans **1950-02** to **2026-10** (921 months; 473,394 monthly rows; 39,578 annual rows). Validation status: **`PASS_WITH_DOCUMENTED_LIMITATIONS`**. Redistribution status: **`PUBLICATION_APPROVED`**.

## Ringkasan Ilmiah (Bahasa Indonesia)

Dataset ini menyajikan observasi bulanan dan tahunan terharmonisasi untuk **514 kabupaten/kota di Indonesia** yang diturunkan dari **ECMWF ERA5-Land Monthly Aggregated (ECMWF/ERA5_LAND/MONTHLY_AGGR)** (ECMWF / Copernicus Climate Change Service (C3S)). Cakupan waktu meliputi **1950-02** hingga **2026-10** (921 bulan; 473,394 baris bulanan; 39,578 baris tahunan). Status validasi: **`PASS_WITH_DOCUMENTED_LIMITATIONS`**. Status redistribusi: **`PUBLICATION_APPROVED`**.

## Dataset Specification

| Attribute | Value |
|---|---|
| **Dataset Title** | ERA5-Land Monthly Near-Surface Air Temperature (2m) for Indonesia514 |
| **Original Data Provider** | ECMWF / Copernicus Climate Change Service (C3S) |
| **Original Product & Version** | ECMWF ERA5-Land Monthly Aggregated (ECMWF/ERA5_LAND/MONTHLY_AGGR) |
| **Official Source URL** | https://cds.climate.copernicus.eu/datasets/reanalysis-era5-land-monthly-means |
| **DOI / Citation Reference** | https://doi.org/10.24381/cds.68d2bb30 |
| **Territorial Extraction & Consolidation** | Favio Sergio Leiva Cárdenas (Indonesia514 Research Team: Carlos Mendez, Rusli Abdulah, Bimo Arvianto, Favio Leiva) |
| **Native Spatial Resolution** | ~0.1 deg (~9-11 km, native ERA5-Land grid, 11,132 m nominal) |
| **Native Temporal Resolution** | Monthly (native monthly mean of hourly reanalysis) |
| **Geographic Architecture** | `maps/mapIndonesia514.gpkg` (`quarcs-lab/indonesia514`, commit `e885acc2efa26e641d07a4b1b2c892e6eb797e47`, 514 districts, 38 provinces, post-2022 BPS codes) |
| **Temporal Coverage** | `1950-02` to `2026-10` (921 months; incomplete boundary years: [1950, 2026]) |
| **Administrative Units** | 514 canonical districts |
| **Observations** | 473,394 monthly rows; 39,578 annual rows |
| **Scientific Variables** | 15 monthly numeric/scientific columns (32 total documented columns) |
| **Applicable Source Licence** | Copernicus C3S License (free, open, attribution required) (https://cds.climate.copernicus.eu/licences/licence-to-use-copernicus-products) |
| **Redistribution Status** | `PUBLICATION_APPROVED` |
| **Validation Status** | `PASS_WITH_DOCUMENTED_LIMITATIONS` |

## Methodology, QA, Missing Values, Zeros, and Limitations

- **Spatial & Temporal Aggregation:** day-weighted mean of monthly temperature_mean; min of monthly min; max of monthly max; complete_year flags 12-month years
- **Annual Aggregation Rule:** day-weighted mean of monthly temperature_mean; min of monthly min; max of monthly max; complete_year flags 12-month years
- **Missing Values & Zeros:** Missing observations are preserved as empty/NaN and never replaced with zero. Primary indicator (`temperature_mean`): 921 missing, 0 valid zeros.
- **Known Limitations:**
  - 921 district-months have NaN temperature_mean due to ERA5-Land (~11 km) land-sea mask on small/coastal island districts (e.g. Kepulauan Seribu); preserved as missing, not interpolated.

## Files and Variable Dictionary

- `data/temperature_monthly.parquet` & `data/temperature_monthly.csv.gz`
- `data/temperature_annual.parquet` & `data/temperature_annual.csv.gz`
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

> Contains modified Copernicus Climate Change Service information [2026]. Neither the European Commission nor ECMWF is responsible for any use that may be made of the Copernicus information or data it contains.

**Original Source:** Muñoz Sabater, J. (2019). ERA5-Land monthly averaged data from 1950 to present. Copernicus Climate Change Service (C3S) Climate Data Store (CDS). https://doi.org/10.24381/cds.68d2bb30

**Indonesia514 Repository:** Mendez, C., Abdulah, R., Arvianto, B., & Leiva, F. (2026). *Indonesia514: A Data Science Repository to Study Regional Development in Indonesia*. GitHub. https://github.com/quarcs-lab/indonesia514

## Absence of January 1950 (`1950-01`)

The monthly temperature panel begins in **February 1950 (`1950-02`)** rather than January 1950 (`1950-01`). This reflects an upstream source boundary of the **Google Earth Engine `ECMWF/ERA5_LAND/MONTHLY_AGGR`** collection: ERA5-Land hourly reanalysis begins at `1950-01-01T01:00:00Z` (omitting `00:00 UTC` on 1 January 1950 due to model initialization/spin-up), so GEE's monthly aggregated collection starts with the first complete calendar month (`1950-02`, verified in `Scripts/temperature_tasks.jsonl` task `GNZBLLN4KBC7I7BZVMJFFWOF`: `months: [2..12]`, `expected_rows: 5654`). Accordingly, year `1950` has 11 observed months and is explicitly flagged with `complete_year = False` in `temperature_annual.csv.gz`. No synthetic or interpolated `1950-01` values were created.

## Public GitHub Core Panel vs. Complete Research Dataset (`DATA_POLICY.md` 25 MB Rule)

To comply with `quarcs-lab/indonesia514` `DATA_POLICY.md` (maximum 25 MB per file on GitHub), the public GitHub file `temperature_monthly_core.csv.gz` (21.78 MB, 19 columns) retains the canonical identifiers, `month_year`, primary indicators, dispersion, and spatial coverage diagnostics. The following **8 secondary distribution/area columns** are excluded from the GitHub core monthly file and remain preserved in the complete research dataset (`temperature_monthly.parquet` and `temperature_monthly.csv.gz`, 38.835 MB, slated for Zenodo archival):

- Excluded from `temperature_monthly_core.csv.gz`: `temperature_p10, temperature_p25, temperature_p75, temperature_p90, temperature_iqr, temperature_valid_area_m2, grid_area_m2, district_area_m2`
