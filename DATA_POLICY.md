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
| Open satellite or global datasets (nighttime lights, air quality, emissions, land cover) | Publish the district aggregates. Cite the source and follow its licence. Check the licence on the **data record**, not on the article: an article licence does not cover the data. Example: the Tang et al. article is CC BY-NC-ND 4.0, but its data is CC0 |
| Statistics already published by BPS or ministries (GDP, poverty, SDGs indicators) | Publish, citing the table, its year and its URL |
| Aggregates computed from BPS microdata (Susenas, Podes, IBS) | Publish only if the microdata licence agreement allows it and every cell meets its confidentiality threshold. Record the rule used in the README. Otherwise do not publish |
| Licence unknown or unclear | Do not publish until the licence is verified |

## Source licences

Add a row whenever a new source is used. "Verified" means someone read the licence on the data record itself.

| Dataset in this repository | Source | Licence | Status |
| --- | --- | --- | --- |
| `ntl/viirs-like_monthly_district_panel_1992_2024.csv.gz` | Cheng, H., Zhou, Y., Geng, M., Li, X. (2026). *The World's First Long-Term Global 500 m-Resolution Monthly VIIRS Nighttime Lights Dataset (1992–Present)*. HKU DataHub. https://doi.org/10.25442/hku.31321315 | CC BY 4.0 | Verified on the HKU DataHub record (version 4, 2026-06-23) |
| `ntl/global_nighttime_light_dataset_district_1992_2022.csv` | Data: Tang, H., Zhong, Y., Xia, H. *Global nighttime light dataset from 1992 to 2022 with focus on low-light areas (updated)*. Harvard Dataverse. https://doi.org/10.7910/DVN/15IKI5. Article: Tang et al. (2025), Scientific Data, 12, 982. https://doi.org/10.1038/s41597-025-05246-8 | CC0 1.0 (data). The article text is CC BY-NC-ND 4.0, which covers the article only | Verified on the Harvard Dataverse record (version 2, 2025-04-25) |
| `gdp/`, `gfcf/`, `gs/`, `mys/` | BPS Statistics Indonesia and the sources listed in each folder README | BPS terms of use | Cite as listed in each README |
| `sdgs/` (Goal 1: poverty P0, P1, P2; Goal 2: prevalence of undernourishment; Goals 3–5: life expectancy, births, child mortality (SUPAS 2025), tobacco use, mean and expected years of schooling, schooling by sex, women in the DPRD, labour force participation by sex, IKG; Goals 6–7: improved drinking water, improved sanitation, handwashing, electric lighting; Goal 8: GRDP per capita growth, open unemployment; Goal 9: manufacturing share; Goal 10: Gini ratio; Goal 11: adequate housing) | BPS Statistics Indonesia: Susenas district tables for P0, P1, P2 (March) and prevalence of undernourishment; Human Development Index components (BPS Web API); district household access to improved drinking water, improved sanitation and electricity, Susenas (BPS Web API vars 2830, 2748, 2832); district open unemployment (Sakernas, var 2824), women in the DPRD (var 464), adequate housing (var 2699), IKG (var 2196), labour force participation by sex (var 2200) and births (vars 2197, 2198), tobacco use (var 2644), handwashing (var 1813), and under-five and infant mortality from SUPAS 2025 (vars 2800, 2811), BPS Web API; district Gini ratio from the tables of the BPS provincial offices (BPS Web API); GRDP by expenditure and by industry (constant 2010 prices) and population (SP2020 projection), BPS Web API, linked in the goal READMEs and `sdgs/indicators.csv` | BPS terms of use | Published BPS tables, cite BPS and the table (2026-12-13) |
| `sdgs/` (Goals 6, 7, 9, 11, 12, 13, 14 and 16: thirteen percents of villages from Podes 2024 and Pemutakhiran Podes 2025) | BPS provincial offices, *Statistik Potensi Desa Provinsi …* 2024 and 2025 (38 provinces), district tables read from the PDFs; publication ids in `sdgs/PODES.md` | BPS terms of use | Published BPS tables, cite BPS and the publication (2026-12-13) |
| `sdgs/` (Goal 7: households cooking with clean fuel, 2017–2024) | BPS provincial offices, *Statistik Kesejahteraan Rakyat Provinsi …* editions 2017–2024 (34–38 provinces, Susenas March), district tables read from the PDFs; see `sdgs/goal07_energy/README.md` | BPS terms of use | Published BPS tables, cite BPS and the publication (2026-12-16) |
| `sdgs/` (Goal 3: population with health insurance, 2017–2024) | BPS provincial offices, *Statistik Kesejahteraan Rakyat Provinsi …* editions 2017–2024 (34–38 provinces, Susenas March), district tables read from the PDFs; see `sdgs/goal03_health/README.md` | BPS terms of use | Published BPS tables, cite BPS and the publication (2026-12-16) |
| `sdgs/` (Goal 17: population using the internet, 2017–2024) | BPS provincial offices, *Statistik Kesejahteraan Rakyat Provinsi …* editions 2017–2024 (34–38 provinces, Susenas March), district tables read from the PDFs; see `sdgs/goal17_partnerships/README.md` | BPS terms of use | Published BPS tables, cite BPS and the publication (2026-12-16) |
| `sdgs/` (Goal 2: stunting) | Kemenkes (Ministry of Health), Badan Kebijakan Pembangunan Kesehatan: *Buku Saku Hasil SSGI* 2021 (https://repository.badankebijakan.kemkes.go.id/id/eprint/4899/) and 2022 (https://repository.badankebijakan.kemkes.go.id/id/eprint/4855/), *SKI 2023 Dalam Angka* (https://www.badankebijakan.kemkes.go.id/ski-2023-dalam-angka/) and *SSGI 2024 Dalam Angka* (https://www.badankebijakan.kemkes.go.id/survei-status-gizi-indonesia-ssgi-2024/), district tables and charts | No licence stated; the books carry no copyright or reproduction notice; public government statistics | Published government tables, cite Kemenkes and the publication (2026-12-14) |
| `sdgs/` (Goal 9: Rural Access Index, SDG 9.1.1) | Table A1 of Wahyuni, Ikhsan, Damayanti & Khoirunurrofik (2022), *Economies* 10(9): 229, https://doi.org/10.3390/economies10090229 | CC BY 4.0 | Cite the paper (2026-12-12) |
| `sdgs/` (Goal 17: own-source revenue and regional tax) | DJPK, Ministry of Finance, Realisasi APBD files 2015–2022 and 2024 (https://djpk.kemenkeu.go.id/portal/data/apbd); BPS, *Statistik Keuangan Pemerintah Kabupaten/Kota* 2023–2024 and 2024–2025, tables 4.3 and 4.4 | No licence stated; public government statistics | Published government tables, cite DJPK and BPS (2026-12-14) |
| `sdgs/` (Goal 15: tree cover, and the loss used for primary forest) | Hansen et al. (2013), Global Forest Change v1.13 (2000–2025), University of Maryland; Google Earth Engine `UMD/hansen/global_forest_change_2025_v1_13` | CC BY 4.0 | Verified on the Google Earth Engine catalog record (2026-12-14); cite Hansen et al. (2013) |
| `sdgs/` (Goal 15: primary forest 2001) | Turubanova et al. (2018), *Environmental Research Letters* 13: 074028, Primary Humid Tropical Forests; Google Earth Engine `UMD/GLAD/PRIMARY_HUMID_TROPICAL_FORESTS/v1` | Free use without permission or payment; attribution requested | Verified on the Google Earth Engine catalog record (2026-12-14); cite Turubanova et al. (2018) |
| `sdgs/` (Goal 14: mangrove area and change) | Global Mangrove Watch v4.1.12, timeseries of mangrove extent 1985–2025 (Bunting, Hilarides, Rosenqvist et al. 2026), Zenodo https://doi.org/10.5281/zenodo.21346457; district boundaries masked to Indonesia with the GMW country boundaries 20260728, Zenodo https://doi.org/10.5281/zenodo.21669655 | CC BY 4.0 (both) | Verified on both Zenodo records (2026-12-14) |
| `sdgs/` (Goal 11: PM2.5, from `pm25/`) | ACAG, Washington University in St. Louis, Surface PM2.5 V6.GL.03 (Shen et al. 2024) | CC BY 4.0 | Same source and licence as `pm25/`; cite Shen et al. (2024) (2026-12-12) |
| `sdgs/` (Goal 11: population-weighted PM2.5) | ACAG SatPM V6.GL.03 global annual files (https://satpmdata.s3.amazonaws.com/V6GL03/), weighted by JRC GHSL GHS-POP R2023A (Schiavina et al. 2023, https://doi.org/10.2905/2FF68A52-5B5B-4A22-8F40-C41DA8332CFE) | CC BY 4.0 (both) | Read on the SatPM V6.GL.03 page and in the JRC `copyright.txt` of the GHSL download server; cite Shen et al. (2024) and Schiavina et al. (2023) (2026-12-14) |
| `temperature/` | ECMWF ERA5-Land Monthly Aggregated (`ECMWF/ERA5_LAND/MONTHLY_AGGR`, Muñoz Sabater, 2019). https://doi.org/10.24381/cds.68d2bb30 | Copernicus C3S Licence (attribution required) | Verified on Copernicus CDS record & Licence to use Copernicus Products (2026-12-08) |
| `rainfall/` | NASA GPM IMERG V07 (`NASA/GPM_L3/IMERG_V07`, Huffman et al., 2023). https://doi.org/10.5067/GPM/IMERG/3B-HH/07 | NASA ESDS Open Data (CC0 1.0) | Verified on NASA Earthdata Open Data Policy SPD-41a & GES DISC V07 record (2026-12-08) |
| `ndvievi/` | NASA MODIS MOD13Q1 v061 (`MODIS/061/MOD13Q1`, Didan, 2021). https://doi.org/10.5067/MODIS/MOD13Q1.061 | NASA ESDS Open Data (CC0 1.0) | Verified on NASA LP DAAC MOD13Q1 v061 record & ESDS SPD-41a policy (2026-12-08) |
| `fire/` | NASA MODIS MCD64A1 v061 (`MODIS/061/MCD64A1`, Giglio et al., 2021). https://doi.org/10.5067/MODIS/MCD64A1.061 | NASA ESDS Open Data (CC0 1.0) | Verified on NASA LP DAAC MCD64A1 v061 record & ESDS SPD-41a policy (2026-12-08) |
| `pm25/` | ACAG WashU SatPM V6.GL.03 (https://www.satpm.org/v6-gl-03; Shen et al., 2024, https://doi.org/10.1021/acsestair.3c00054) | CC BY 4.0 | Verified on ACAG SatPM V6.GL.03 portal & AWS Open Data record (2026-12-08) |
| `edgar_ap/` | European Commission JRC EDGAR v8.1 Air Pollutants (2000–2022). https://edgar.jrc.ec.europa.eu/dataset_ap81 | CC BY 4.0 (EU JRC attribution required) | Verified on JRC EDGAR `dataset_ap81` record (v8.1, 2026-12-08) |
| `edgar_ch4/`, `edgar_n2o/`, `edgar_co2bio/` | European Commission JRC EDGAR_2026_GHG (2000–2025). https://edgar.jrc.ec.europa.eu/dataset_ghg2026 | CC BY 4.0 (EU-owned components; IEA-EDGAR fossil CO2 & GWP100 excluded due to CC BY-NC-ND 4.0) | Verified verbatim on JRC EDGAR `dataset_ghg2026` record (2026 release, 2026-12-08) |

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

- The full 65-column monthly NTL panel is not on Zenodo yet. GitHub keeps the 24-column core file (about 9 MB, with a `modelled` flag for values before April 2012); until the Zenodo record exists, the full file is available at tag `v2026.12`.
- `ntl/README.md` still needs the version of the monthly source that was used, the boundary file behind `polygon_id`, and a link to the processing script.
