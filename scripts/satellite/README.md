# Satellite, Climate, and Atmospheric Processing Scripts

Extraction and consolidation scripts for the 9 satellite, climate, PM2.5, and EDGAR emissions panels in `indonesia514`: `temperature`, `rainfall`, `ndvievi`, `fire`, `pm25`, `edgar_ap`, `edgar_ch4`, `edgar_n2o`, and `edgar_co2bio`.

## Run Order

1. **Extract raw monthly district statistics** (the three extraction tracks are independent and can run in any order):
   - **Google Earth Engine (GEE) scripts** — run locally with `earthengine-api` authenticated (`ee.Authenticate()`). All four scripts default to a dry run; pass `--mode production --submit` to submit export tasks to Google Drive:
     - `temperature.py` → ERA5-Land monthly 2m air temperature (`ECMWF/ERA5_LAND/MONTHLY_AGGR`)
     - `rain.py` → GPM IMERG v07 monthly precipitation (`NASA/GPM_L3/IMERG_V07`)
     - `ndvievi.py` → MODIS MOD13Q1 v061 monthly NDVI/EVI (`MODIS/061/MOD13Q1`)
     - `burn_v2.py` → MODIS MCD64A1 v061 monthly burned area (`MODIS/061/MCD64A1`)
   - **PM2.5 notebook (Google Colab):** `Indonesia514_Monthly_PM25.ipynb` → zonal statistics over ACAG SatPM V6.GL.03 NetCDFs, checkpointed to Hugging Face.
   - **EDGAR notebook (Google Colab):** `Indonesia514_EDGAR_Production_Beautified.ipynb` → area-weighted district totals over JRC EDGAR NetCDFs stored on Google Drive.
2. **Download raw exports** from Google Drive (GEE + EDGAR) and Hugging Face (PM2.5) into `Outputs/<product>/` inside your working directory.
3. **Harmonize and consolidate panels:**
   ```bash
   export INDONESIA514_WORKSPACE=/path/to/working_dir
   export INDONESIA514_REPO=/path/to/indonesia514
   python scripts/satellite/consolidate_panels.py
   ```
   This aligns all panels to the 11 canonical district identifier columns from `maps/mapIndonesia514.gpkg` / `gdp/gdp.csv`, builds monthly and annual `.csv.gz` tables, and preserves missing values as `NaN` (no imputation).
4. **Validate repository outputs** from the repository root:
   ```bash
   python scripts/validate_repo.py
   ```

## Settings to Change Before Running

All scripts contain the original author's project IDs and storage paths as defaults. Update these before running in your own environment:

| File | Setting(s) to update | Purpose |
|---|---|---|
| `temperature.py`, `rain.py`, `ndvievi.py`, `burn_v2.py` | `PROJECT` | Your Google Earth Engine Cloud project ID (currently `ee-faviolc2`). |
| `temperature.py`, `rain.py`, `ndvievi.py`, `burn_v2.py` | `ASSET` | Path to your uploaded `maps/mapIndonesia514.gpkg` GEE FeatureCollection asset (`projects/<PROJECT>/assets/...`). |
| `temperature.py` (`DRIVE_FOLDER`), `rain.py` / `ndvievi.py` / `burn_v2.py` (`FOLDER`) | `DRIVE_FOLDER` / `FOLDER` | Target Google Drive folder name for exported monthly CSVs. |
| `Indonesia514_EDGAR_Production_Beautified.ipynb` | `ROOT`, `OUT` | Google Drive paths for raw EDGAR NetCDF inputs (`ROOT`) and district output/checkpoint files (`OUT`). |
| `Indonesia514_Monthly_PM25.ipynb` | `REPO`, `HF_REF`, `OUTPUT_REPO`, `OUTPUT_PREFIX`, Colab secret `HF_Writing` | Source Hugging Face dataset/commit for ACAG V6.GL.03 NetCDFs (`REPO`, `HF_REF`), your destination Hugging Face dataset repo (`OUTPUT_REPO`, `OUTPUT_PREFIX`), and your Hugging Face write token stored in Colab Secrets as `HF_Writing`. |
| `consolidate_panels.py` | `INDONESIA514_WORKSPACE`, `INDONESIA514_REPO` | Environment variables pointing to your local workspace (`Outputs/<product>/`) and local clone of `quarcs-lab/indonesia514`. |
