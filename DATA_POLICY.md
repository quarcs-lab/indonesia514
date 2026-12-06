# Data Policy

This page says where Indonesia514 data is stored, what may be published, and what every dataset must document. It applies to every new dataset: SDGs indicators, nighttime lights, PM2.5, SO₂ and NO₂, emissions, land cover, and any other district-level data.

## Principles

1. **Open by default.** District-level data derived from public sources is published openly. Anyone can download it without asking an admin.
2. **Cite and respect the source.** Every dataset names its source, its version and its licence, and we follow that licence.
3. **Analysis-ready in the repository, bulk files in an archive.** The repository holds compact files that load quickly in Colab. Large or complete files go to Zenodo, where they get a DOI.
4. **Nothing confidential.** Microdata, and aggregates that could reveal respondents, are never published.

## Where data is stored

| Place | What goes there | Example |
| --- | --- | --- |
| **GitHub repository** (`<topic>/`) | Analysis-ready district files: annual series, or the core columns of a higher-frequency series. Each file at most **25 MB** (use `.csv.gz` for files that are larger as plain CSV). Checked by `scripts/validate_repo.py` on every pull request | `ntl/global_nighttime_light_dataset_district_1992_2022.csv` |
| **Zenodo** (DOI, frozen versions) | Complete or large files: every column and variant, high-frequency panels, intermediate aggregates. Linked from the folder README and the website | All 65 columns of the monthly NTL panel |
| **Website** | Maps, Moran's I, LISA maps and charts, with download links to the GitHub or Zenodo files | NTL map and LISA map per year |
| **Nowhere** | Raw rasters (link to the source instead), microdata, data whose licence does not allow redistribution | Susenas microdata, original GeoTIFFs |

Processing scripts and notebooks live in the repository, so every published file can be rebuilt.

## Who may publish what

| Kind of source | Rule |
| --- | --- |
| Open satellite or global datasets (nighttime lights, air quality, emissions, land cover) | Publish the district aggregates. Cite the source and follow its licence. Check the licence on the **data record**, not on the article: an article licence does not cover the data |
| Statistics already published by BPS or ministries (GDP, poverty, SDGs indicators) | Publish, citing the table, its year and its URL |
| Aggregates computed from BPS microdata (Susenas, Podes, IBS) | Publish only if the microdata licence agreement allows it and every cell meets its confidentiality threshold. Record the rule used in the README. Otherwise do not publish |
| Licence unknown or unclear | Do not publish until the licence is verified |

## Source licences

Add a row whenever a new source is used. "Verified" means someone read the licence on the data record itself.

| Dataset in this repository | Source | Licence | Status |
| --- | --- | --- | --- |
| `ntl/viirs-like_monthly_district_panel_1992_2024.csv.gz` | Cheng, H., Zhou, Y., Geng, M., Li, X. (2026). *The World's First Long-Term Global 500 m-Resolution Monthly VIIRS Nighttime Lights Dataset (1992–Present)*. HKU DataHub. https://doi.org/10.25442/hku.31321315 | CC BY 4.0 | Verified on the HKU DataHub record (version 4, 2026-06-23) |
| `ntl/global_nighttime_light_dataset_district_1992_2022.csv` | Tang, H., Zhong, Y., Deng, J., Xia, H., & Wei, J. (2025). *Global nighttime light dataset from 1992 to 2022 with focus on low-light areas*. Scientific Data, 12, 982. https://doi.org/10.1038/s41597-025-05246-8 | Article: CC BY-NC-ND 4.0 (no derivatives). Data record: not verified | **At risk.** If the data record also forbids derivatives, our district aggregates may not be shared. Check the data record named in the article's Data Records section |
| `gdp/`, `gfcf/`, `gs/`, `mys/` | BPS Statistics Indonesia and the sources listed in each folder README | BPS terms of use | Cite as listed in each README |

## What every dataset must document

Each data folder has a `README.md` with these sections. The NTL and GDP folders are examples.

1. **Indicator:** name, unit, definition.
2. **Files:** each file, its rows and columns, and where it is stored (GitHub or Zenodo, with the DOI).
3. **Source:** full citation, DOI or URL, the version used, the licence, and the date it was downloaded.
4. **Coverage:** years or months, and the 514 districts. If the source uses other boundaries, say how they were matched to `districtID`.
5. **Processing:** the script that built the file, the boundary file used for zonal statistics, and any transformation (logs, filters, seasonal adjustment).
6. **Columns:** a table of every column. The identifier columns are standard (see the data dictionary in `README.md`), so only the indicator columns need describing.
7. **Flags and known issues.** Mark values that are not direct observations. Examples: modelled or reconstructed values (monthly NTL before April 2012), preliminary statistics (*angka sementara*), and known biases such as gas flares, fishing-boat lights or saturation in city centres.
8. **How to use:** a short Python example that loads the file and merges it on `districtID`.

## File format

- CSV, UTF-8, one header row, `.` as the decimal separator, no thousands separator.
- Every file starts with the standard identifier columns, in the order given in `README.md`.
- **Wide** files have one row per district, with columns named `<indicator>_<year>`.
- **Panel** files have one row per district and period, with a `year` or `month_year` column right after the identifier columns.
- Missing values are left empty. Never write `0` for a missing value.
- Files larger than 25 MB as plain CSV are stored as `.csv.gz`. Over 25 MB even compressed, keep the core columns on GitHub and put the full file on Zenodo.

## Versions and releases

- Every change to data is described in `CHANGELOG.md`.
- Repository versions are GitHub releases named `vYYYY.MM`. Users can load a frozen version with `REPO_URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/vYYYY.MM"`.
- Zenodo records carry the same version name, so a Zenodo file and the repository files of one release belong together.

## Not yet following this policy

- `ntl/viirs-like_monthly_district_panel_1992_2024.csv.gz` is 27 MB with all 65 columns. Plan: keep the 22 core columns on GitHub (about 8 MB), move the full file to Zenodo, and add a column that marks values before April 2012 as modelled.
- The annual NTL source (Tang et al., 2025): the article is CC BY-NC-ND 4.0, which forbids sharing adapted material. The licence of the data record decides whether `ntl/global_nighttime_light_dataset_district_1992_2022.csv` may stay public. Verify it, and if it also forbids derivatives, remove the file or ask the authors for permission.
- `ntl/README.md` still needs the source version used, the boundary file behind `polygon_id`, and a link to the processing script.
