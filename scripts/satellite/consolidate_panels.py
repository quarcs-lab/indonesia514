"""Stages 03 & 04 — Canonical 514-District Harmonization & Monthly/Annual Consolidation.

Produces harmonized, validated monthly and annual Parquet + CSV.GZ panels for all 11
scientific products under Outputs/<product>/data/, strictly preserving:
  - 11 canonical identifier columns from quarcs-lab/indonesia514 (commit e885acc)
  - month_year (YYYY-MM) primary temporal key for monthly panels (validate_repo.py compatible)
  - year (int) primary temporal key for annual panels, with complete_year flags
  - MODIS MCD64A1 V2 only (valid zeros vs missing preserved)
  - EDGAR v8.1 AP year 2000 recovery (70 series recovered; NOX__AGRICULTURE = NaN)
  - EDGAR CO2BIO__IND_PROCESSES (2000-2007 = NaN; 2008-2025 observed)
  - No imputation of missing values; no replacement of missing values with zero.
"""

import calendar
import glob
import hashlib
import json
import os
import shutil
from datetime import datetime, timezone

import numpy as np
import pandas as pd

WORKSPACE = os.environ.get("INDONESIA514_WORKSPACE", ".")
UPSTREAM = os.environ.get("INDONESIA514_REPO", ".")
OUTPUTS = os.path.join(WORKSPACE, "Outputs")
RELEASE_DIR = os.path.join(OUTPUTS, "_release")
REPORTS_DIR = os.path.join(RELEASE_DIR, "reports")
os.makedirs(REPORTS_DIR, exist_ok=True)

CANONICAL_ID_COLS = [
    "districtID",
    "district",
    "provinceID",
    "province",
    "islandID",
    "island",
    "district_bahasa",
    "province_bahasa",
    "island_bahasa",
    "districtID_old",
    "nameID",
]

# Constant metadata strings that bloat CSVs unnecessarily if repeated 500k times;
# preserved in provenance.json and README, while keeping all scientific + QA + coverage columns.
DROP_CONST_COLS = {
    "district",
    "provinceID",
    "province",
    "islandID",
    "island",
    "year",
    "month",
    "ym",
    "date",
}


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def load_canonical_registry():
    gdp_path = os.path.join(UPSTREAM, "gdp", "gdp.csv")
    df_ref = pd.read_csv(gdp_path)[CANONICAL_ID_COLS].copy()
    for c in ["districtID", "provinceID", "islandID", "districtID_old"]:
        df_ref[c] = df_ref[c].astype("int64")
    assert len(df_ref) == 514 and df_ref["districtID"].is_unique
    # Verify 2022 Papua codes (91, 92, 94, 95, 96, 97)
    papua_provs = sorted(df_ref[df_ref["islandID"] == 9]["provinceID"].unique().tolist())
    assert papua_provs == [91, 92, 94, 95, 96, 97], f"Unexpected Papua provinces: {papua_provs}"
    # Verify provinceID == districtID // 100
    assert (df_ref["provinceID"] == df_ref["districtID"] // 100).all()
    reg_out = os.path.join(REPORTS_DIR, "canonical_districts_514.csv")
    df_ref.to_csv(reg_out, index=False)
    return df_ref


def harmonize_ids(df, ref_df):
    df = df.copy()
    df["districtID"] = pd.to_numeric(df["districtID"], errors="raise").astype("int64")
    # Drop raw non-canonical ID name columns before clean merge
    drop_raw = [c for c in CANONICAL_ID_COLS[1:] if c in df.columns]
    df = df.drop(columns=drop_raw)
    merged = ref_df.merge(df, on="districtID", how="right", validate="one_to_many")
    if merged["district"].isna().any():
        bad = merged.loc[merged["district"].isna(), "districtID"].unique().tolist()
        raise RuntimeError(f"Unmatched districtIDs: {bad[:10]}")
    return merged


def days_in_ym(ym_series):
    parts = ym_series.str.split("-", expand=True)
    years = parts[0].astype(int)
    months = parts[1].astype(int)
    return pd.Series(
        [calendar.monthrange(y, m)[1] for y, m in zip(years, months)],
        index=ym_series.index,
        dtype="float64",
    )


def save_outputs(prod, df_monthly, df_annual, extra_provenance=None):
    prod_dir = os.path.join(OUTPUTS, prod)
    data_dir = os.path.join(prod_dir, "data")
    meta_dir = os.path.join(prod_dir, "metadata")
    val_dir = os.path.join(prod_dir, "validation")
    code_dir = os.path.join(prod_dir, "code")
    for d in [data_dir, meta_dir, val_dir, code_dir]:
        os.makedirs(d, exist_ok=True)

    # Sort deterministically
    df_monthly = df_monthly.sort_values(["districtID", "month_year"]).reset_index(drop=True)
    m_pq = os.path.join(data_dir, f"{prod}_monthly.parquet")
    m_gz = os.path.join(data_dir, f"{prod}_monthly.csv.gz")
    df_monthly.to_parquet(m_pq, index=False)
    df_monthly.to_csv(m_gz, index=False, compression="gzip")

    files_written = {
        "monthly_parquet": {"path": m_pq, "rows": len(df_monthly), "cols": len(df_monthly.columns), "size_mb": round(os.path.getsize(m_pq) / 1e6, 3), "sha256": sha256_file(m_pq)},
        "monthly_csv_gz": {"path": m_gz, "rows": len(df_monthly), "cols": len(df_monthly.columns), "size_mb": round(os.path.getsize(m_gz) / 1e6, 3), "sha256": sha256_file(m_gz)},
    }

    if df_annual is not None:
        df_annual = df_annual.sort_values(["districtID", "year"]).reset_index(drop=True)
        a_pq = os.path.join(data_dir, f"{prod}_annual.parquet")
        a_gz = os.path.join(data_dir, f"{prod}_annual.csv.gz")
        df_annual.to_parquet(a_pq, index=False)
        df_annual.to_csv(a_gz, index=False, compression="gzip")
        files_written["annual_parquet"] = {"path": a_pq, "rows": len(df_annual), "cols": len(df_annual.columns), "size_mb": round(os.path.getsize(a_pq) / 1e6, 3), "sha256": sha256_file(a_pq)}
        files_written["annual_csv_gz"] = {"path": a_gz, "rows": len(df_annual), "cols": len(df_annual.columns), "size_mb": round(os.path.getsize(a_gz) / 1e6, 3), "sha256": sha256_file(a_gz)}

    # Write temporal_coverage.csv
    ym_counts = df_monthly.groupby("month_year")["districtID"].nunique().reset_index(name="n_districts")
    ym_counts.to_csv(os.path.join(meta_dir, "temporal_coverage.csv"), index=False)

    # Write spatial_coverage.csv
    sp = (
        df_monthly.groupby(["districtID", "district", "province", "island"])["month_year"]
        .agg(n_months="nunique", first_month="min", last_month="max")
        .reset_index()
    )
    sp.to_csv(os.path.join(meta_dir, "spatial_coverage.csv"), index=False)

    # Write checksums.sha256
    with open(os.path.join(meta_dir, "checksums.sha256"), "w", encoding="utf-8") as fh:
        for k, v in files_written.items():
            fh.write(f"{v['sha256']}  data/{os.path.basename(v['path'])}\n")

    # Write provenance.json
    prov = {
        "product": prod,
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "canonical_map_repo": "https://github.com/quarcs-lab/indonesia514",
        "canonical_map_commit": "e885acc2efa26e641d07a4b1b2c892e6eb797e47",
        "canonical_map_file": "maps/mapIndonesia514.gpkg",
        "canonical_map_sha256": "5ef34b0f077ee8f6acc68fb69eac858d58adef7f4513e784f9656ebddb243f0b",
        "monthly_first_period": str(df_monthly["month_year"].min()),
        "monthly_last_period": str(df_monthly["month_year"].max()),
        "monthly_n_periods": int(df_monthly["month_year"].nunique()),
        "monthly_n_districts": int(df_monthly["districtID"].nunique()),
        "monthly_rows": int(len(df_monthly)),
        "monthly_columns": list(df_monthly.columns),
        "annual_rows": int(len(df_annual)) if df_annual is not None else 0,
        "annual_columns": list(df_annual.columns) if df_annual is not None else [],
        "files": {k: {fk: fv for fk, fv in v.items() if fk != "path"} for k, v in files_written.items()},
    }
    if extra_provenance:
        prov.update(extra_provenance)
    with open(os.path.join(meta_dir, "provenance.json"), "w", encoding="utf-8") as fh:
        json.dump(prov, fh, indent=2)

    print(
        f"  [{prod}] monthly={len(df_monthly):,} rows ({files_written['monthly_csv_gz']['size_mb']} MB gz) "
        f"| annual={len(df_annual) if df_annual is not None else 0:,} rows"
    )
    return prov


def copy_extraction_code(prod, src_rel):
    dest_dir = os.path.join(OUTPUTS, prod, "code")
    os.makedirs(dest_dir, exist_ok=True)
    src = os.path.join(WORKSPACE, src_rel)
    if os.path.exists(src):
        shutil.copy2(src, os.path.join(dest_dir, os.path.basename(src)))
    # Write reproducible wrapper consolidate.py
    wrapper = os.path.join(dest_dir, "consolidate.py")
    with open(wrapper, "w", encoding="utf-8") as fh:
        fh.write(
            f'"""Reproducible consolidation entry point for {prod}.\n'
            f'Invokes Scripts/Contract_01/stage03_04_consolidate.py for product={prod}.\n"""\n'
            f'import subprocess, sys, os\n'
            f'script = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", "Scripts", "Contract_01", "stage03_04_consolidate.py"))\n'
            f'sys.exit(subprocess.call([sys.executable, script, "--only", "{prod}"]))\n'
        )


def consolidate_temperature(ref_df):
    files = sorted(glob.glob(os.path.join(OUTPUTS, "temperature", "raw", "*.csv")))
    dfs = [pd.read_csv(f) for f in files]
    raw = pd.concat(dfs, ignore_index=True)
    raw["month_year"] = raw["ym"].astype(str).str.strip()
    keep_data = [
        "temperature_mean", "temperature_median", "temperature_min", "temperature_max",
        "temperature_stddev", "temperature_p10", "temperature_p25", "temperature_p75",
        "temperature_p90", "temperature_iqr", "temperature_valid_pixel_count",
        "temperature_valid_area_m2", "temperature_valid_area_share",
        "grid_area_m2", "district_area_m2",
    ]
    df_m = harmonize_ids(raw[["districtID", "month_year"] + keep_data], ref_df)
    df_m = df_m[CANONICAL_ID_COLS + ["month_year"] + keep_data]

    # Annual derivative: day-weighted mean of monthly temperature_mean
    tmp = df_m[["districtID", "month_year", "temperature_mean", "temperature_min", "temperature_max", "temperature_valid_area_share"]].copy()
    tmp["year"] = tmp["month_year"].str.slice(0, 4).astype("int64")
    tmp["days"] = days_in_ym(tmp["month_year"])
    tmp["w_temp"] = tmp["temperature_mean"] * tmp["days"]
    tmp["w_days"] = np.where(tmp["temperature_mean"].notna(), tmp["days"], 0.0)

    g = tmp.groupby(["districtID", "year"], as_index=False).agg(
        w_temp_sum=("w_temp", "sum"),
        w_days_sum=("w_days", "sum"),
        temperature_min=("temperature_min", "min"),
        temperature_max=("temperature_max", "max"),
        temperature_valid_area_share_mean=("temperature_valid_area_share", "mean"),
        n_months_observed=("temperature_mean", lambda s: int(s.notna().sum())),
        n_months_in_panel=("month_year", "nunique"),
    )
    g["temperature_mean"] = np.where(g["w_days_sum"] > 0, g["w_temp_sum"] / g["w_days_sum"], np.nan)
    g["complete_year"] = g["n_months_in_panel"] == 12
    g = g.drop(columns=["w_temp_sum", "w_days_sum"])
    ann_cols = ["year", "temperature_mean", "temperature_min", "temperature_max", "temperature_valid_area_share_mean", "n_months_observed", "n_months_in_panel", "complete_year"]
    df_a = ref_df.merge(g[["districtID"] + ann_cols], on="districtID", how="right")[CANONICAL_ID_COLS + ann_cols]

    copy_extraction_code("temperature", os.path.join("Scripts", "temperature.py"))
    return save_outputs(
        "temperature",
        df_m,
        df_a,
        {
            "source_product": "ECMWF/ERA5_LAND/MONTHLY_AGGR",
            "source_band": "temperature_2m",
            "source_units": "kelvin",
            "output_units": "degrees_celsius",
            "conversion": "temperature_2m - 273.15",
            "annual_aggregation": "day-weighted mean of monthly temperature_mean; min of monthly min; max of monthly max; complete_year flags 12-month years",
            "raw_file_count": len(files),
        },
    )


def consolidate_rainfall(ref_df):
    files = sorted(glob.glob(os.path.join(OUTPUTS, "rainfall", "raw", "*.csv")))
    dfs = [pd.read_csv(f) for f in files]
    raw = pd.concat(dfs, ignore_index=True)
    raw["month_year"] = raw["ym"].astype(str).str.strip()
    keep_data = [
        "precip_mean", "precip_median", "precip_min", "precip_max", "precip_stddev",
        "precip_p10", "precip_p25", "precip_p75", "precip_p90", "precip_iqr",
        "precip_valid_pixel_count", "precip_valid_area_m2", "precip_valid_area_share",
        "grid_area_m2", "district_area_m2",
        "n_gpm_images", "expected_gpm_images", "distinct_gpm_timestamps",
        "temporal_coverage_share", "complete_month", "n_provisional_images",
    ]
    df_m = harmonize_ids(raw[["districtID", "month_year"] + keep_data], ref_df)
    df_m = df_m[CANONICAL_ID_COLS + ["month_year"] + keep_data]

    tmp = df_m[["districtID", "month_year", "precip_mean", "precip_valid_area_share", "complete_month", "n_provisional_images"]].copy()
    tmp["year"] = tmp["month_year"].str.slice(0, 4).astype("int64")
    tmp["is_complete_m"] = tmp["complete_month"].astype(bool).astype(int)
    g = tmp.groupby(["districtID", "year"], as_index=False).agg(
        precip_annual_sum=("precip_mean", lambda s: s.sum(min_count=1)),
        precip_monthly_mean=("precip_mean", "mean"),
        precip_monthly_max=("precip_mean", "max"),
        precip_valid_area_share_mean=("precip_valid_area_share", "mean"),
        n_months_observed=("precip_mean", lambda s: int(s.notna().sum())),
        n_complete_months=("is_complete_m", "sum"),
        n_provisional_images_sum=("n_provisional_images", "sum"),
        n_months_in_panel=("month_year", "nunique"),
    )
    g["complete_year"] = (g["n_months_in_panel"] == 12) & (g["n_complete_months"] == 12)
    ann_cols = [
        "year", "precip_annual_sum", "precip_monthly_mean", "precip_monthly_max",
        "precip_valid_area_share_mean", "n_months_observed", "n_complete_months",
        "n_provisional_images_sum", "n_months_in_panel", "complete_year",
    ]
    df_a = ref_df.merge(g[["districtID"] + ann_cols], on="districtID", how="right")[CANONICAL_ID_COLS + ann_cols]

    copy_extraction_code("rainfall", os.path.join("Scripts", "rain.py"))
    return save_outputs(
        "rainfall",
        df_m,
        df_a,
        {
            "source_product": "NASA/GPM_L3/IMERG_V07",
            "source_band": "precipitation",
            "source_units": "mm/hour (30-minute)",
            "output_units": "mm/month (monthly); mm/year (annual sum)",
            "annual_aggregation": "sum of monthly precip_mean (mm/year) with complete_year flag requiring 12 complete months",
            "raw_file_count": len(files),
        },
    )


def consolidate_ndvievi(ref_df):
    files = sorted(glob.glob(os.path.join(OUTPUTS, "ndvievi", "raw", "*.csv")))
    dfs = [pd.read_csv(f) for f in files]
    raw = pd.concat(dfs, ignore_index=True)
    raw["month_year"] = raw["ym"].astype(str).str.strip()
    keep_data = [
        "ndvi_mean", "ndvi_median", "ndvi_min", "ndvi_max", "ndvi_stddev",
        "ndvi_p10", "ndvi_p25", "ndvi_p75", "ndvi_p90", "ndvi_iqr",
        "ndvi_valid_pixel_count", "ndvi_valid_area_m2", "ndvi_valid_area_share", "ndvi_valid_obs_mean",
        "evi_mean", "evi_median", "evi_min", "evi_max", "evi_stddev",
        "evi_p10", "evi_p25", "evi_p75", "evi_p90", "evi_iqr",
        "evi_valid_pixel_count", "evi_valid_area_m2", "evi_valid_area_share", "evi_valid_obs_mean",
        "district_area_m2", "grid_area_m2", "n_modis_images",
    ]
    df_m = harmonize_ids(raw[["districtID", "month_year"] + keep_data], ref_df)
    df_m = df_m[CANONICAL_ID_COLS + ["month_year"] + keep_data]

    tmp = df_m[["districtID", "month_year", "ndvi_mean", "ndvi_median", "evi_mean", "evi_median", "ndvi_valid_area_share", "evi_valid_area_share"]].copy()
    tmp["year"] = tmp["month_year"].str.slice(0, 4).astype("int64")
    g = tmp.groupby(["districtID", "year"], as_index=False).agg(
        ndvi_mean=("ndvi_mean", "mean"),
        ndvi_median_mean=("ndvi_median", "mean"),
        ndvi_monthly_min=("ndvi_mean", "min"),
        ndvi_monthly_max=("ndvi_mean", "max"),
        evi_mean=("evi_mean", "mean"),
        evi_median_mean=("evi_median", "mean"),
        evi_monthly_min=("evi_mean", "min"),
        evi_monthly_max=("evi_mean", "max"),
        ndvi_valid_area_share_mean=("ndvi_valid_area_share", "mean"),
        evi_valid_area_share_mean=("evi_valid_area_share", "mean"),
        n_months_observed_ndvi=("ndvi_mean", lambda s: int(s.notna().sum())),
        n_months_observed_evi=("evi_mean", lambda s: int(s.notna().sum())),
        n_months_in_panel=("month_year", "nunique"),
    )
    g["complete_year"] = g["n_months_in_panel"] == 12
    ann_cols = [
        "year", "ndvi_mean", "ndvi_median_mean", "ndvi_monthly_min", "ndvi_monthly_max",
        "evi_mean", "evi_median_mean", "evi_monthly_min", "evi_monthly_max",
        "ndvi_valid_area_share_mean", "evi_valid_area_share_mean",
        "n_months_observed_ndvi", "n_months_observed_evi", "n_months_in_panel", "complete_year",
    ]
    df_a = ref_df.merge(g[["districtID"] + ann_cols], on="districtID", how="right")[CANONICAL_ID_COLS + ann_cols]

    copy_extraction_code("ndvievi", os.path.join("Scripts", "ndvievi.py"))
    return save_outputs(
        "ndvievi",
        df_m,
        df_a,
        {
            "source_product": "MODIS/061/MOD13Q1",
            "scale_factor": 0.0001,
            "qa_rule": "SummaryQA in [0,1]; raw VI in [-2000,10000]",
            "annual_aggregation": "unweighted arithmetic mean of monthly NDVI and EVI district means across observed months, with complete_year flag",
            "raw_file_count": len(files),
        },
    )


def consolidate_fire(ref_df):
    files = sorted(glob.glob(os.path.join(OUTPUTS, "fire", "raw", "*.csv")))
    # Enforce V2 only
    for f in files:
        if "_v2_" not in os.path.basename(f).lower():
            raise RuntimeError(f"Non-V2 fire file found in raw/: {f}")
    dfs = [pd.read_csv(f) for f in files]
    raw = pd.concat(dfs, ignore_index=True)
    raw["month_year"] = raw["ym"].astype(str).str.strip()
    keep_data = [
        "burned_mean", "burned_median", "burned_min", "burned_max", "burned_stddev",
        "burned_p10", "burned_p25", "burned_p75", "burned_p90", "burned_iqr",
        "burned_valid_pixel_count", "burned_pixel_count", "burned_pixel_share",
        "burned_valid_area_m2", "burned_valid_area_share", "burned_valid_land_share",
        "burned_area_m2", "burned_area_km2", "burned_area_ha",
        "burned_area_share", "burned_area_observed_share",
        "grid_area_m2", "land_area_m2", "district_area_m2",
        "n_source_images", "source_available",
    ]
    df_m = harmonize_ids(raw[["districtID", "month_year"] + keep_data], ref_df)
    df_m = df_m[CANONICAL_ID_COLS + ["month_year"] + keep_data]

    tmp = df_m[["districtID", "month_year", "burned_area_m2", "burned_area_km2", "burned_area_ha", "burned_pixel_count", "burned_valid_area_share", "burned_valid_land_share"]].copy()
    tmp["year"] = tmp["month_year"].str.slice(0, 4).astype("int64")
    g = tmp.groupby(["districtID", "year"], as_index=False).agg(
        burned_area_m2_sum=("burned_area_m2", lambda s: s.sum(min_count=1)),
        burned_area_km2_sum=("burned_area_km2", lambda s: s.sum(min_count=1)),
        burned_area_ha_sum=("burned_area_ha", lambda s: s.sum(min_count=1)),
        burned_pixel_count_sum=("burned_pixel_count", lambda s: s.sum(min_count=1)),
        burned_valid_area_share_mean=("burned_valid_area_share", "mean"),
        burned_valid_land_share_mean=("burned_valid_land_share", "mean"),
        n_months_observed=("burned_area_km2", lambda s: int(s.notna().sum())),
        n_months_in_panel=("month_year", "nunique"),
    )
    g["complete_year"] = g["n_months_in_panel"] == 12
    ann_cols = [
        "year", "burned_area_m2_sum", "burned_area_km2_sum", "burned_area_ha_sum",
        "burned_pixel_count_sum", "burned_valid_area_share_mean", "burned_valid_land_share_mean",
        "n_months_observed", "n_months_in_panel", "complete_year",
    ]
    df_a = ref_df.merge(g[["districtID"] + ann_cols], on="districtID", how="right")[CANONICAL_ID_COLS + ann_cols]

    copy_extraction_code("fire", os.path.join("Scripts", "burn_v2.py"))
    return save_outputs(
        "fire",
        df_m,
        df_a,
        {
            "source_product": "MODIS/061/MCD64A1",
            "algorithm_version": "V2 (corrected BurnDate mask restoring zero on QA-valid unburned land)",
            "qa_rule": "QA bits 0 and 1 set; masked BurnDate restored to zero only on QA-valid land; BurnDate in [0,366]",
            "annual_aggregation": "sum of monthly burned area (distinct from unique annual burned surface if pixels burn in multiple months)",
            "raw_file_count": len(files),
        },
    )


def consolidate_pm25(ref_df):
    files = sorted(glob.glob(os.path.join(OUTPUTS, "pm25", "raw", "annual", "*.parquet")))
    dfs = [pd.read_parquet(f) for f in files]
    raw = pd.concat(dfs, ignore_index=True)
    raw["month_year"] = raw["ym"].astype(str).str.strip()
    keep_data = [
        "district_area_km2",
        "pm25_mean", "pm25_median", "pm25_min", "pm25_max", "pm25_std", "pm25_sum",
        "pm25_p10", "pm25_p25", "pm25_p75", "pm25_p90", "pm25_iqr",
        "pm25_count", "pm25_count_zero", "pm25_count_positive",
        "pm25_count_strict", "pm25_mean_strict",
        "pm25_count_fallback", "pm25_mean_fallback", "pm25_used_all_touched_fallback",
        "pm25_valid_cell_count", "pm25_mean_valid_cells",
    ]
    df_m = harmonize_ids(raw[["districtID", "month_year"] + keep_data], ref_df)
    df_m = df_m[CANONICAL_ID_COLS + ["month_year"] + keep_data]

    tmp = df_m[["districtID", "month_year", "pm25_mean", "pm25_median", "pm25_min", "pm25_max", "pm25_used_all_touched_fallback"]].copy()
    tmp["year"] = tmp["month_year"].str.slice(0, 4).astype("int64")
    tmp["days"] = days_in_ym(tmp["month_year"])
    tmp["w_pm"] = tmp["pm25_mean"] * tmp["days"]
    tmp["w_days"] = np.where(tmp["pm25_mean"].notna(), tmp["days"], 0.0)
    tmp["fb_int"] = tmp["pm25_used_all_touched_fallback"].fillna(False).astype(bool).astype(int)

    g = tmp.groupby(["districtID", "year"], as_index=False).agg(
        w_pm_sum=("w_pm", "sum"),
        w_days_sum=("w_days", "sum"),
        pm25_median_mean=("pm25_median", "mean"),
        pm25_monthly_min=("pm25_min", "min"),
        pm25_monthly_max=("pm25_max", "max"),
        pm25_fallback_months=("fb_int", "sum"),
        n_months_observed=("pm25_mean", lambda s: int(s.notna().sum())),
        n_months_in_panel=("month_year", "nunique"),
    )
    g["pm25_mean"] = np.where(g["w_days_sum"] > 0, g["w_pm_sum"] / g["w_days_sum"], np.nan)
    g["complete_year"] = g["n_months_in_panel"] == 12
    g = g.drop(columns=["w_pm_sum", "w_days_sum"])
    ann_cols = [
        "year", "pm25_mean", "pm25_median_mean", "pm25_monthly_min", "pm25_monthly_max",
        "pm25_fallback_months", "n_months_observed", "n_months_in_panel", "complete_year",
    ]
    df_a = ref_df.merge(g[["districtID"] + ann_cols], on="districtID", how="right")[CANONICAL_ID_COLS + ann_cols]

    copy_extraction_code("pm25", os.path.join("Notebooks", "Indonesia514_Monthly_PM25.ipynb"))
    return save_outputs(
        "pm25",
        df_m,
        df_a,
        {
            "source_product": "SatPM V6.GL.03 (ACAG Washington University in St. Louis)",
            "units": "ug/m3",
            "spatial_method": "Area-based pixel-center zonal statistics with all-touched fallback flagged by pm25_used_all_touched_fallback; NOT population-weighted exposure",
            "annual_aggregation": "day-weighted mean of monthly area-based pm25_mean",
            "raw_file_count": len(files),
        },
    )


def consolidate_edgar_ap(ref_df):
    # 1. Read 2001-2022 annual wide parquets
    ann_files = sorted(glob.glob(os.path.join(OUTPUTS, "edgar_ap", "raw", "annual", "*.parquet")))
    dfs = [pd.read_parquet(f) for f in ann_files]
    df_01_22 = pd.concat(dfs, ignore_index=True)

    # Identify all 71 substance__sector columns
    series_cols = sorted([c for c in df_01_22.columns if "__" in c])
    assert len(series_cols) == 71, f"Expected 71 AP series, got {len(series_cols)}"

    # 2. Recover year 2000 from the 70 validated checkpoints (preserving NOX__AGRICULTURE as NaN!)
    ckpt_files = sorted(glob.glob(os.path.join(OUTPUTS, "edgar_ap", "raw", "checkpoints_2000", "*", "*", "2000.parquet")))
    assert len(ckpt_files) == 70, f"Expected 70 AP 2000 checkpoints, got {len(ckpt_files)}"
    ckpts = []
    for cf in ckpt_files:
        c = pd.read_parquet(cf, columns=["districtID", "year", "month", "substance", "sector", "emissions_tonnes", "district_area_km2"])
        c["col_name"] = c["substance"].astype(str) + "__" + c["sector"].astype(str)
        ckpts.append(c)
    df_c = pd.concat(ckpts, ignore_index=True)
    area_map = df_c.groupby("districtID")["district_area_km2"].first()
    piv = df_c.pivot(index=["districtID", "year", "month"], columns="col_name", values="emissions_tonnes").reset_index()
    piv.columns.name = None
    piv["district_area_km2"] = piv["districtID"].map(area_map)
    # Explicitly add missing NOX__AGRICULTURE as NaN (NEVER zero!)
    for sc in series_cols:
        if sc not in piv.columns:
            piv[sc] = np.nan
    piv = piv[["districtID", "year", "month", "district_area_km2"] + series_cols]

    # Combine 2000 + 2001-2022
    df_all = pd.concat(
        [piv, df_01_22[["districtID", "year", "month", "district_area_km2"] + series_cols]],
        ignore_index=True,
    )
    df_all["month_year"] = df_all["year"].astype(int).astype(str).str.zfill(4) + "-" + df_all["month"].astype(int).astype(str).str.zfill(2)
    df_m = harmonize_ids(df_all[["districtID", "month_year", "district_area_km2"] + series_cols], ref_df)
    df_m = df_m[CANONICAL_ID_COLS + ["month_year", "district_area_km2"] + series_cols]

    # Annual sum (min_count=12 so partial/missing NOX__AGRICULTURE 2000 stays NaN, never 0!)
    tmp = df_m[["districtID", "month_year", "district_area_km2"] + series_cols].copy()
    tmp["year"] = tmp["month_year"].str.slice(0, 4).astype("int64")
    agg_dict = {"district_area_km2": "first", "month_year": "nunique"}
    for sc in series_cols:
        agg_dict[sc] = lambda s: s.sum(min_count=12)
    g = tmp.groupby(["districtID", "year"], as_index=False).agg(agg_dict)
    g = g.rename(columns={"month_year": "n_months_in_panel"})
    g["complete_year"] = g["n_months_in_panel"] == 12
    ann_cols = ["year", "district_area_km2"] + series_cols + ["n_months_in_panel", "complete_year"]
    df_a = ref_df.merge(g[["districtID"] + ann_cols], on="districtID", how="right")[CANONICAL_ID_COLS + ann_cols]

    copy_extraction_code("edgar_ap", os.path.join("Notebooks", "Indonesia514_EDGAR_Production_Beautified.ipynb"))
    return save_outputs(
        "edgar_ap",
        df_m,
        df_a,
        {
            "source_product": "EDGAR v8.1 Global Air Pollutant Emissions (2000-2022)",
            "official_url": "https://edgar.jrc.ec.europa.eu/dataset_ap81",
            "units": "tonnes/month (monthly); tonnes/year (annual)",
            "spatial_method": "Conservative equal-area (EPSG:6933) sparse district-cell intersection allocation; assumes uniform within-cell distribution",
            "known_exceptions": [
                "NOX__AGRICULTURE year 2000 is NaN because upstream v8.1_FT2022_AP_NOx_2000_bkl_AGRICULTURE_emi.nc is empty; other 70 AP series for year 2000 were recovered from validated checkpoints.",
                "OC__IND_PROCESSES is structurally absent from the upstream EDGAR v8.1 AP inventory.",
            ],
            "raw_file_count": len(ann_files) + len(ckpt_files),
        },
    )


def consolidate_edgar_ghg_family(ref_df):
    ghg_files = sorted(glob.glob(os.path.join(OUTPUTS, "_edgar_raw", "annual_ghg", "*.parquet")))
    dfs = [pd.read_parquet(f) for f in ghg_files]
    raw = pd.concat(dfs, ignore_index=True)
    raw["month_year"] = raw["year"].astype(int).astype(str).str.zfill(4) + "-" + raw["month"].astype(int).astype(str).str.zfill(2)

    products = {
        "edgar_ch4": ("CH4__", "tonnes CH4/month", "EDGAR 2026 GHG — Methane (CH4)"),
        "edgar_n2o": ("N2O__", "tonnes N2O/month", "EDGAR 2026 GHG — Nitrous Oxide (N2O)"),
        "edgar_co2bio": ("CO2BIO__", "tonnes CO2bio/month", "EDGAR 2026 GHG — Biogenic Carbon Dioxide (CO2BIO)"),
        "edgar_co2": ("CO2__", "tonnes CO2/month", "IEA-EDGAR 2026 GHG — Fossil Carbon Dioxide (CO2)"),
        "edgar_gwp100": ("GWP_100_AR5_GHG__", "tonnes CO2-eq (AR5 GWP100)/month", "EDGAR 2026 GHG — GWP100 AR5 Aggregate (CO2-eq)"),
    }
    provs = {}
    for prod, (prefix, unit_str, title) in products.items():
        cols = sorted([c for c in raw.columns if c.startswith(prefix)])
        df_sub = raw[["districtID", "month_year", "district_area_km2"] + cols].copy()
        df_m = harmonize_ids(df_sub, ref_df)
        df_m = df_m[CANONICAL_ID_COLS + ["month_year", "district_area_km2"] + cols]

        tmp = df_m[["districtID", "month_year", "district_area_km2"] + cols].copy()
        tmp["year"] = tmp["month_year"].str.slice(0, 4).astype("int64")
        agg_dict = {"district_area_km2": "first", "month_year": "nunique"}
        for sc in cols:
            agg_dict[sc] = lambda s: s.sum(min_count=12)
        g = tmp.groupby(["districtID", "year"], as_index=False).agg(agg_dict)
        g = g.rename(columns={"month_year": "n_months_in_panel"})
        g["complete_year"] = g["n_months_in_panel"] == 12
        ann_cols = ["year", "district_area_km2"] + cols + ["n_months_in_panel", "complete_year"]
        df_a = ref_df.merge(g[["districtID"] + ann_cols], on="districtID", how="right")[CANONICAL_ID_COLS + ann_cols]

        copy_extraction_code(prod, os.path.join("Notebooks", "Indonesia514_EDGAR_Production_Beautified.ipynb"))
        notes = []
        if prod == "edgar_co2bio":
            notes.append("CO2BIO__IND_PROCESSES has no inventoried upstream files before 2008; values for 2000-2007 are NaN (not zero).")
        if prod == "edgar_gwp100":
            notes.append("GWP_100_AR5_GHG is a CO2-equivalent aggregate; NEVER add it to constituent gases (CO2, CH4, N2O).")
        if prod == "edgar_co2":
            notes.append("IEA-EDGAR fossil CO2 is subject to CC BY-NC-ND 4.0 / IEA rights; RESTRICTED from public redistribution.")
        provs[prod] = save_outputs(
            prod,
            df_m,
            df_a,
            {
                "source_product": title,
                "official_url": "https://edgar.jrc.ec.europa.eu/dataset_ghg2026",
                "units": unit_str,
                "spatial_method": "Conservative equal-area (EPSG:6933) sparse district-cell intersection allocation; assumes uniform within-cell distribution",
                "known_exceptions": notes,
                "raw_file_count": len(ghg_files),
            },
        )
    return provs


def main():
    import argparse

    p = argparse.ArgumentParser()
    p.add_argument("--only", default="all")
    args = p.parse_args()

    ref_df = load_canonical_registry()
    print(f"Loaded canonical 514-district registry from {UPSTREAM}\\gdp\\gdp.csv")

    all_provs = {}
    if args.only in ("all", "temperature"):
        all_provs["temperature"] = consolidate_temperature(ref_df)
    if args.only in ("all", "rainfall"):
        all_provs["rainfall"] = consolidate_rainfall(ref_df)
    if args.only in ("all", "ndvievi"):
        all_provs["ndvievi"] = consolidate_ndvievi(ref_df)
    if args.only in ("all", "fire"):
        all_provs["fire"] = consolidate_fire(ref_df)
    if args.only in ("all", "pm25"):
        all_provs["pm25"] = consolidate_pm25(ref_df)
    if args.only in ("all", "edgar_ap"):
        all_provs["edgar_ap"] = consolidate_edgar_ap(ref_df)
    if args.only in ("all", "edgar_ch4", "edgar_n2o", "edgar_co2bio", "edgar_co2", "edgar_gwp100"):
        ghg_provs = consolidate_edgar_ghg_family(ref_df)
        all_provs.update(ghg_provs)

    if args.only == "all":
        inv_out = os.path.join(REPORTS_DIR, "consolidation_summary.json")
        with open(inv_out, "w", encoding="utf-8") as fh:
            json.dump(all_provs, fh, indent=2)
        print(f"Consolidation complete for {len(all_provs)} products! Saved {inv_out}")


if __name__ == "__main__":
    main()
