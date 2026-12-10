"""Build the core monthly NTL panel kept on GitHub from the full 65-column panel.

The full panel (all smoothing and filter columns) is too large for the 25 MB
limit in DATA_POLICY.md. The repository keeps the identifier columns, the
period, the raw aggregates and the log / seasonally adjusted series, plus a
flag for the modelled (pre-VIIRS) months. The full file goes to Zenodo.

Usage, from the repository root:

    python scripts/ntl/make_monthly_core.py FULL.csv.gz ntl/viirs-like_monthly_district_panel_1992_2024.csv.gz

FULL.csv.gz is the full panel, e.g. the file at tag v2026.12:
https://raw.githubusercontent.com/quarcs-lab/indonesia514/v2026.12/ntl/viirs-like_monthly_district_panel_1992_2024.csv.gz
(note: at that tag district 9103 still carries the wrong English name, fixed in
PR #11; the script takes the identifier columns from gdp/gdp.csv, so the output
is correct either way.)
"""

import gzip
import sys

import pandas as pd

ID_COLUMNS = ["districtID", "district", "provinceID", "province", "islandID", "island",
              "district_bahasa", "province_bahasa", "island_bahasa", "districtID_old", "nameID"]
CORE_COLUMNS = ["polygon_id", "month_year", "modelled",
                "mean", "median", "sd", "sum", "count", "min", "max",
                "log_sum", "log_sum_sa_common", "log_sum_sa_regime"]
# Cheng et al. (2026): April 1992 to March 2012 is reconstructed from DMSP with
# a deep-learning model (NightNet); from April 2012 the values are VIIRS-based.
FIRST_VIIRS_MONTH = "2012-04"


def main(src, dst):
    full = pd.read_csv(src, low_memory=False)
    ids = pd.read_csv("gdp/gdp.csv", usecols=ID_COLUMNS)
    full = ids.merge(full.drop(columns=ID_COLUMNS[1:]), on="districtID", how="right", validate="1:m")
    full["modelled"] = full["month_year"] < FIRST_VIIRS_MONTH
    core = full[ID_COLUMNS + CORE_COLUMNS].sort_values(["districtID", "month_year"])
    # mtime=0 keeps the gzip bytes identical between runs.
    with gzip.GzipFile(dst, "wb", compresslevel=9, mtime=0) as f:
        core.to_csv(f, index=False, lineterminator="\n")
    print(f"{dst}: {len(core):,} rows, {core.shape[1]} columns, "
          f"{core['modelled'].sum():,} modelled rows")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
