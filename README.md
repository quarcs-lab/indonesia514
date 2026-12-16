# Indonesia514

A Data Science Repository to Study Regional Development across **514 Districts** in Indonesia.

**Website:** [https://quarcs-lab.github.io/indonesia514/](https://quarcs-lab.github.io/indonesia514/)

## Project Status

This project is in **early development** (initial draft). Here is the current status of each component:

| Component | Status | Notes |
| --- | --- | --- |
| Website (`index.html`) | Draft | Bilingual SPA (English/Bahasa) with all sections |
| District boundaries (GeoJSON) | Complete | 514 district polygons in multiple formats |
| GDP data (`gdp/gdp.csv`) | Sample | 16-row sample; full 514-district data pending |
| GFCF data (`gfcf/gfcf.csv`) | Sample | 16-row sample; full 514-district data pending |
| Gov. Spending (`gs/gs.csv`) | Sample | 16-row sample; full 514-district data pending |
| Interactive apps (GeoExplorer) | Planned | Placeholder on website |
| Jupyter notebooks | Planned | Placeholder cards on website |
| GitHub Pages deployment | Pending | Enable in repository settings |

### Roadmap

- [ ] Replace sample CSVs with full 514-district datasets
- [ ] Create exploratory data analysis (EDA) notebook
- [ ] Create spatial analysis notebook
- [ ] Build GeoExplorer interactive app
- [ ] Add night-time lights and population data
- [ ] Add satellite embeddings data
- [ ] Deploy website via GitHub Pages

## Focus Areas

- **Regional GDP** — District-level Gross Domestic Product analysis
- **Investment (GFCF)** — Gross Fixed Capital Formation patterns
- **Government Spending** — Fiscal policy and public expenditure distribution
- **Multi-level analysis** — District > Province > Island aggregation

## Datasets

All datasets use `districtID` as the primary join key.

| Dataset | Description | Join Key |
| --- | --- | --- |
| `gdp/gdp.csv` | District GDP time series (2010–2025) | `districtID` |
| `gfcf/gfcf.csv` | Gross Fixed Capital Formation (2010–2025) | `districtID` |
| `gs/gs.csv` | Government Spending (2010–2025) | `districtID` |
| `mys/mys.csv` | Mean years of schooling (2010–2018) | `districtID` |
| `sdgs/sdgs.csv.gz` | SDGs indicators in long format, one row per district, year and indicator. So far Goal 1: poverty P0, P1, P2 (2004–2026) and spending on education, health and social protection (2016–2024), Goal 2: prevalence of undernourishment (2017–2025) and stunting among children under five (2021–2024, Kemenkes SSGI and SKI surveys), Goal 3: life expectancy (2020–2026), births outside a health facility (2018–2024) and first births before age 20 (2018–2025), under-five and infant mortality (SUPAS 2025), tobacco use (2024) and the population with health insurance (2017–2024, read from the BPS provincial publications *Statistik Kesejahteraan Rakyat*), Goal 4: mean and expected years of schooling (2010–2026), Goal 5: women in the district parliament (2010–2025), ratio of female to male mean years of schooling (2010–2025), of female to male labour force participation and the gender inequality index IKG (2018–2025), all three from the BPS Web API, Goal 6: households with improved drinking water and with improved sanitation (2020–2025) and handwashing habit (2018), Goal 7: households using electricity for lighting (2021–2025), both from the BPS Web API, and households cooking with clean fuel (2017–2024, read from the BPS provincial publications *Statistik Kesejahteraan Rakyat*), Goal 8: growth of real GRDP per capita (2021–2025) and open unemployment rate (2017–2025), BPS Web API, Goal 9: Rural Access Index (2014, 2018–2020, from Wahyuni et al. 2022) and manufacturing share of GRDP (2015–2025, from BPS), Goal 10: Gini ratio (2010–2026, from the BPS provincial offices; not for Aceh and Gorontalo), and Goal 11: households with adequate housing (2020–2025, BPS Web API) and annual mean PM2.5, population-weighted and area mean (1998–2024, ACAG with the JRC GHSL population grid); and thirteen percents of villages from Podes 2024 and 2025 (BPS provincial publications, see `sdgs/PODES.md`): water pollution (Goal 6), cooking with clean fuel (Goal 7), 4G/5G signal (Goal 9), air and any pollution and waste collection (Goal 11), waste recycling (Goal 12), natural disasters and early warning systems (Goal 13), waste dumped into water (Goal 14), crime, murder and mass fights (Goal 16); Goal 14: mangrove area (1985–2025) and its change since 2000, from Global Mangrove Watch v4.1; Goal 15: primary forest (2001–2025, proxy for SDG 15.1.1) and tree cover (2000–2025) as percents of land area, from Hansen Global Forest Change and the UMD primary forest map via Google Earth Engine; and Goal 17: own-source revenue (PAD) and regional tax as percents of district government revenue (2015–2024, DJPK Ministry of Finance and BPS; not for the six areas of DKI Jakarta) and the population aged 5+ using the internet (2017–2024, read from the BPS provincial publications *Statistik Kesejahteraan Rakyat*). Indicator list in `sdgs/indicators.csv`. One folder per goal (e.g. `sdgs/goal01_no_poverty/`) with wide copies, one file per indicator. See [`sdgs/README.md`](sdgs/README.md) | `districtID` + `year` + `indicator` (wide files: `districtID`) |
| `ntl/` | Nighttime lights, panel data: annual (1992–2022) and monthly (1992–2024, `.csv.gz`). See [`ntl/README.md`](ntl/README.md) | `districtID` + `year` / `month_year` |
| `temperature/` | ERA5-Land 2m air temperature panel: monthly core (1950–2026) and annual (`.csv.gz`). Copernicus C3S | `districtID` + `month_year` / `year` |
| `rainfall/` | NASA GPM IMERG V07 precipitation panel: monthly & annual (1998-01–2026-10, `.csv.gz`). NASA Open Data (CC0) | `districtID` + `month_year` / `year` |
| `ndvievi/` | MODIS MOD13Q1 v061 vegetation indices (NDVI/EVI): monthly core & annual (2000–2026, `.csv.gz`). NASA Open Data (CC0) | `districtID` + `month_year` / `year` |
| `fire/` | MODIS MCD64A1 v061 validated V2 burned area: monthly & annual (2000–2026, `.csv.gz`). NASA Open Data (CC0) | `districtID` + `month_year` / `year` |
| `pm25/` | SatPM V6.GL.03 area-based surface PM2.5: monthly & annual (1998–2024, `.csv.gz`). CC BY 4.0 | `districtID` + `month_year` / `year` |
| `edgar_ap/` | EDGAR v8.1 sectoral air pollutants (9 substances, 71 series): monthly by substance & annual (2000–2022, `.csv.gz`). CC BY 4.0 | `districtID` + `month_year` / `year` |
| `edgar_ch4/` | EDGAR 2026 GHG sectoral methane (CH4): monthly & annual (2000–2025, `.csv.gz`). CC BY 4.0 | `districtID` + `month_year` / `year` |
| `edgar_n2o/` | EDGAR 2026 GHG sectoral nitrous oxide (N2O): monthly & annual (2000–2025, `.csv.gz`). CC BY 4.0 | `districtID` + `month_year` / `year` |
| `edgar_co2bio/` | EDGAR 2026 GHG sectoral biogenic CO2 (CO2BIO): monthly & annual (2000–2025, `.csv.gz`). CC BY 4.0 | `districtID` + `month_year` / `year` |
| `maps/mapIndonesia514.geojson` | District boundaries (514 polygons). Also `.gpkg` and `mapIndonesia514_shp.zip` (Shapefile) | `districtID` |
| `maps/mapIndonesia514_thiessen.geojson` | Thiessen (Voronoi) polygons, **for spatial weights only, not for mapping**. Also `.gpkg` and `_shp.zip` | `districtID` |
| `maps/mapIndonesia514_points.geojson` | One point per district. Also `.gpkg` | `districtID` |

### District codes

**All data and map files use the current district codes (`districtID`)** from BPS (Statistics Indonesia), including the 2022 split of Papua into six provinces: 514 districts in 38 provinces. The CSV files also keep `districtID_old`, the code before the split, so you can join older data.

The Papua province codes follow BPS: Papua Barat 91, Papua Barat Daya 92, Papua 94, Papua Selatan 95, Papua Tengah 96, Papua Pegunungan 97. The Ministry of Home Affairs (Kemendagri) uses different numbers for the new provinces, so check the code system before joining outside data.

Older map files with pre-2022 codes were removed. They remain available at the [`legacy-maps-2026`](https://github.com/quarcs-lab/indonesia514/tree/legacy-maps-2026/maps) tag. See [`maps/README.md`](maps/README.md) for details on the map files.

### Data dictionary

Column names are in English in every file, and the maps and CSVs use the same names (`district`, `province`, `island` hold the English names in both). Every CSV starts with the same identifier columns, in this order: `districtID, district, provinceID, province, islandID, island, district_bahasa, province_bahasa, island_bahasa, districtID_old, nameID`, followed by the indicator columns. Most CSVs are wide (one row per district, one column per year); panel files such as the NTL data are long (one row per district and `year` or `month_year`). The Indonesian description is given for each column.

| Column | Files | Description | Keterangan |
| --- | --- | --- | --- |
| `districtID` | Maps & CSVs | District code (BPS, current codes). Integer. Primary join key | Kode kabupaten/kota (BPS, kode terbaru). Angka bulat. Kunci gabung utama |
| `district` | Maps & CSVs | District name in English | Nama kabupaten/kota dalam bahasa Inggris |
| `provinceID` | Maps & CSVs | Province code (BPS). Integer. First two digits of `districtID` | Kode provinsi (BPS). Angka bulat. Dua digit pertama `districtID` |
| `province` | Maps & CSVs | Province name in English | Nama provinsi dalam bahasa Inggris |
| `islandID` | Maps & CSVs | Island group code. Integer: 1 Sumatera, 3 Java, 5 Bali-Nusa Tenggara, 6 Kalimantan, 7 Sulawesi, 8 Maluku, 9 Papua | Kode kelompok pulau. Angka bulat: 1 Sumatera, 3 Jawa, 5 Bali-Nusa Tenggara, 6 Kalimantan, 7 Sulawesi, 8 Maluku, 9 Papua |
| `island` | Maps & CSVs | Island group name in English | Nama kelompok pulau dalam bahasa Inggris |
| `longitude`, `latitude` | Points & Thiessen maps | Coordinates of the district point (WGS84) | Koordinat titik kabupaten/kota (WGS84) |
| `districtID_old` | CSVs | District code before the 2022 Papua split | Kode kabupaten/kota sebelum pemekaran Papua 2022 |
| `district_bahasa`, `province_bahasa`, `island_bahasa` | CSVs | Official names in Bahasa Indonesia | Nama resmi dalam Bahasa Indonesia |
| `nameID` | CSVs | Lower-case name key without spaces | Kunci nama huruf kecil tanpa spasi |
| `<indicator>_<year>` | CSVs | Indicator value for that year, e.g. `gdp_2022`, `mys_2018` | Nilai indikator pada tahun tersebut, mis. `gdp_2022`, `mys_2018` |
| `year`, `month_year` | Panel CSVs (e.g. NTL) | Period of the row: one row per district and year or month | Periode baris: satu baris per kabupaten/kota per tahun atau bulan |

When you merge a map with a CSV, keep only `districtID` and `geometry` from the map to avoid duplicate columns:

```python
gdf = gdf_map[["districtID", "geometry"]].merge(df, on="districtID", how="inner")
```

## Quick Start

```python
import pandas as pd

REPO_URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/main"

df_gdp  = pd.read_csv(f"{REPO_URL}/gdp/gdp.csv")
df_gfcf = pd.read_csv(f"{REPO_URL}/gfcf/gfcf.csv")
df_gs   = pd.read_csv(f"{REPO_URL}/gs/gs.csv")

df = pd.merge(df_gdp, df_gfcf[['districtID', 'gfcf_2022']], on='districtID')
df = pd.merge(df, df_gs[['districtID', 'gs_2022']], on='districtID')
```

## Citation

Mendez, C., Abdulah, R., Arvianto, B., & Leiva, F. (2026). Indonesia514: A Data Science Repository to Study Regional Development in Indonesia. GitHub. <https://github.com/quarcs-lab/indonesia514>

```bibtex
@misc{indonesia5142026,
  author = {Mendez, Carlos and Abdulah, Rusli and Arvianto, Bimo and Leiva, Favio},
  title = {{Indonesia514}: A Data Science Repository to Study Regional Development in Indonesia},
  year = {2026},
  publisher = {GitHub},
  journal = {GitHub repository},
  howpublished = {\url{https://github.com/quarcs-lab/indonesia514}}
}
```

## Roadmap

See [ROADMAP.md](ROADMAP.md) for the 2027 plan: nighttime lights, air pollution, emissions, land cover and SDGs data, the GeoExplorer and reports, with the timeline, methods and task division.

## Data policy

See [DATA_POLICY.md](DATA_POLICY.md) for where data is stored (GitHub or Zenodo), what may be published, the licence of each source, and what every dataset must document.

## Changelog

See [CHANGELOG.md](CHANGELOG.md) for what changed in each version, including how to update code written for earlier files.

## License

MIT
