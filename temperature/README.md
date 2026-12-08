# ERA5-Land Monthly Near-Surface Air Temperature (2m) for Indonesia514

*Suhu Udara Dekat Permukaan Bulanan ERA5-Land (2m) untuk Indonesia514*

## Files in This Folder

| File | Rows | Columns | Size (MB) |
|---|---:|---:|---:|
| `temperature_annual.csv.gz` | 39,578 | 19 | 1.20 |
| `temperature_monthly_core.csv.gz` | 473,394 | 19 | 21.78 |
| `metadata/data_dictionary.csv` | — | 22 | — |
| `LICENSE.md`, `CITATION.bib`, `README.md` | — | — | — |

## Source & Download Provenance

- **Source Download / Extraction Date:** `2026-12-07`
- **Processing Script / Notebook:** [`scripts/satellite/temperature.py`](../scripts/satellite/temperature.py) and [`scripts/satellite/consolidate_panels.py`](../scripts/satellite/consolidate_panels.py)
- **Boundary File Used:** `maps/mapIndonesia514.gpkg` (514 districts, 38 provinces, post-2022 BPS codes, commit `e885acc`).
- **Variable Dictionary:** [`metadata/data_dictionary.csv`](metadata/data_dictionary.csv) (bilingual English & Bahasa Indonesia).
- **Licence:** See [`LICENSE.md`](LICENSE.md) and root [`DATA_POLICY.md`](../DATA_POLICY.md).

## Methodology

- **Spatial Aggregation:** Native ERA5-Land (~0.1 deg, 11,132 m) zonal statistics over canonical 514 district polygons (`maps/mapIndonesia514.gpkg`), converting `temperature_2m` from Kelvin to Celsius (`K - 273.15`).
- **Temporal & Annual Aggregation:** Monthly native means; annual panel computes calendar-day-weighted mean of monthly `temperature_mean` with explicit `complete_year` flag (`1950` has 11 months because GEE `ECMWF/ERA5_LAND/MONTHLY_AGGR` begins `1950-02`; `2026` has 10 months).
- **Missing Values & Zeros:** Missing observations are left empty (`NaN`) and never replaced with `0`.

## Flags and Known Issues

- **Absence of January 1950 (`1950-01`):** GEE `ECMWF/ERA5_LAND/MONTHLY_AGGR` begins in `1950-02` because ERA5-Land hourly reanalysis begins at `1950-01-01T01:00:00Z` (omitting `00:00 UTC`). Year `1950` has 11 months (`complete_year = False`).
- **Small coastal islands:** Kepulauan Seribu (`3101`) is `NaN` across all 921 months under ERA5-Land's ~11 km land-sea mask; preserved as empty, never interpolated.
- **Extended archive (planned):** To comply with `DATA_POLICY.md` (<= 25 MB on GitHub), `temperature_monthly_core.csv.gz` omits 8 secondary quantile/area columns (`temperature_p10`, `temperature_p25`, `temperature_p75`, `temperature_p90`, `temperature_iqr`, `temperature_valid_area_m2`, `grid_area_m2`, `district_area_m2`). Archiving the full 27-column monthly panel on Zenodo with a DOI is planned for a future release.

## How to Use (Python)

```python
import pandas as pd

REPO_URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/main"
annual = pd.read_csv(f"{REPO_URL}/temperature/temperature_annual.csv.gz")
monthly = pd.read_csv(f"{REPO_URL}/temperature/temperature_monthly_core.csv.gz")
gdp = pd.read_csv(f"{REPO_URL}/gdp/gdp.csv")[["districtID", "gdp_2022"]]
df_2022 = annual[annual["year"] == 2022].merge(gdp, on="districtID")
print(len(df_2022))  # 514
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
