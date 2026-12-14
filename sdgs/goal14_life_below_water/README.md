# Goal 14: Life below water

District indicators for Goal 14 (*conserve and sustainably use the oceans, seas and marine resources for sustainable development*). The format, flags and the long file shared by all goals are described in [`sdgs/README.md`](../README.md).

## Files in this folder

| File | Content |
| --- | --- |
| `village_waste_to_water.csv` | Villages where most families dump their waste into water (Podes) in wide format: 514 rows, identifier columns, then `sampahair_2024` |
| `mangrove_area.csv` | Mangrove area in km²: `mangrove_1985` … `mangrove_2025` |
| `mangrove_change.csv` | Change in mangrove area since 2000, percent: `mangroveubah_2000` … `mangroveubah_2025` |

The same values, with flags, are in the long file [`sdgs/sdgs.csv.gz`](../sdgs.csv.gz) (indicators `village_waste_to_water`, `mangrove_area` and `mangrove_change`).

## Indicators

| Code | Indicator | Unit | Target | Years |
| --- | --- | --- | --- | --- |
| `village_waste_to_water` | Villages (desa/kelurahan) where most families dump their waste into a river, irrigation canal, lake, the sea or a drainage ditch. *Persentase desa/kelurahan yang sebagian besar keluarganya membuang sampah ke sungai/saluran irigasi/danau/laut atau drainase* | percent of villages | 14.1 (supporting) | 2024 |
| `mangrove_area` | Mangrove area. *Luas mangrove* | km² | 14.2 (supporting) | 1985–2025 |
| `mangrove_change` | Change in mangrove area since 2000. *Perubahan luas mangrove sejak 2000* | percent change | 14.2 (proxy; mangrove extent is part of SDG 6.6.1) | 2000–2025 |

Most Goal 14 indicators describe the sea itself (fish stocks, ocean acidity, marine protected areas) and have no district values. Target 14.1 is to prevent and significantly reduce marine pollution of all kinds, in particular from land-based activities, including marine debris. Waste dumped into rivers and drains ends up in the sea, so `village_waste_to_water` measures one land-based source of marine debris. It counts villages, not tonnes of waste. Lower is better.

Target 14.2 is to sustainably manage and protect marine and coastal ecosystems. Mangroves are the coastal ecosystem that satellites map best, and their extent is one of the measures of SDG 6.6.1 (change in the extent of water-related ecosystems over time), which UNEP reports from the same Global Mangrove Watch data. `mangrove_change` is the district version of that measure: (area in year *t* − area in 2000) / area in 2000 × 100, so it is 0 in 2000. Higher is better for both indicators. `mangrove_area` is a size, not a rate: a large district with a long coast has more mangrove, so compare districts with `mangrove_change`.

## Source

### Podes (village_waste_to_water)

* **BPS provincial publications** *Statistik Potensi Desa Provinsi …*, 2024 edition (Podes 2024), table of the place where most families dispose of their waste (*Banyaknya desa/kelurahan menurut jenis tempat pembuangan sampah sebagian besar keluarga …*, table 3.5 in most provinces), read from the PDFs and checked against the printed totals: the answers add up to the number of villages in every district.
* Downloaded by the maintainers through the BPS Web API on 13 December 2026. Sources, processing and comparability are described in [`sdgs/PODES.md`](../PODES.md).
* **Licence:** BPS terms of use. Cite BPS when you use these data.
* The 2025 update (Pemutakhiran Podes 2025) has no waste disposal table, so there is one year only.

### Global Mangrove Watch (mangrove_area, mangrove_change)

* **Global Mangrove Watch (GMW) v4.1.12**, timeseries of mangrove extent 1985–2025 (July 2026): Bunting, P., Hilarides, L., Rosenqvist, A. et al. Zenodo, https://doi.org/10.5281/zenodo.21346457. File `gmw_mng_ext_v4112_stack.tar.gz`: 1-degree GeoTIFF tiles on a grid of about 30 m (0.8 arc-seconds), one band per year, value 1 = mangrove. The 333 tiles that cover Indonesia are used.
* **GMW country boundaries**, version 20260728, `gmw_openstreetmap_country_boundaries_20260728.gpkg.gz`, the Indonesia polygon (`gmw_allocation` = IDN) that GMW uses for its country statistics. Zenodo, https://doi.org/10.5281/zenodo.21669655.
* **Licence: CC BY 4.0** (both records, read on Zenodo on 14 December 2026). Cite Bunting et al. when you use these data.
* GMW maps mangroves from Landsat (and, from 2015, also Sentinel-2) imagery with ALOS PALSAR and Sentinel-1 radar. Imagery is sparse before 2000 in the tropics, so GMW fills years without good images from the years around them.

## Processing

### Podes (village_waste_to_water)

The indicator adds two answers of the table: river, irrigation canal, lake or sea, and drainage ditch. Central Sulawesi prints the two as one column, which is used as it is. The other answers are a bin from which waste is collected (in [Goal 11](../goal11_cities/README.md), `village_waste_collected`), a pit or burning, and other. The sum is divided by the number of villages of the district and rounded to 2 decimals.

### Global Mangrove Watch

[`scripts/satellite/gmw_mangrove.py`](../../scripts/satellite/gmw_mangrove.py) sums, for each district and year, the area of the mangrove pixels on the WGS84 ellipsoid (pixel area by latitude) and writes km². Each pixel belongs to the polygon that contains its centre:

* **Inside:** pixels inside the district boundary of [`maps/mapIndonesia514.geojson`](../../maps/README.md).
* **Outside:** pixels outside every district boundary (small islands, tidal flats and river mouths that the boundary file leaves out) but inside the GMW Indonesia polygon go to the district whose [Thiessen cell](../../maps/README.md) contains them. They are 1.8% of the national total (592 of 32,188 km² in 2025). The Indonesia polygon keeps out mangroves of Malaysia, the Philippines, Timor-Leste, Papua New Guinea and Australia that lie in the Thiessen cells of border districts (about 6,700 km² without it).

[`scripts/sdgs/build_sdgs.py`](../../scripts/sdgs/build_sdgs.py) (`mangrove_extent`) adds the two parts. `mangrove_area` is rounded to 3 decimals and is 0 where a district has no mangrove. `mangrove_change` is rounded to 2 decimals and is `not_applicable` where the district had less than 1 km² of mangrove in 2000: a percent change from a smaller base is mostly noise. The areas are the mapped areas. GMW multiplies its country statistics by 0.9775 to correct for the commission errors found in its accuracy assessment; this correction is not applied here.

**Checks.** The national totals multiplied by 0.9775 equal the GMW country statistic for Indonesia (`gmw_v4_timeseries_4112_gmw_country_stats_corr_area_formatted.xlsx`, same Zenodo record) within 0.01% in every year 1985–2025. The same method run on GMW v3.0 (2020) gives inside areas within 0.4% (median district) of the sums computed in Google Earth Engine with `reduceRegions` over the same grid, and outside areas within 0.01%.

## Coverage and values

### Podes (village_waste_to_water)

All 514 districts, with no missing values. The median district is 1.9% (mean 6.5%), and 170 districts report none. In Java and Bali–Nusa Tenggara most districts are at 0, because burning or collection is the usual practice. The highest values are in districts along rivers and on islands in the east: Asmat (63.8%), Aru Islands (59.7%), Yapen Islands (58.8%) and East Seram (56.6%). Island medians: Maluku 14.3%, Kalimantan 7.5%, Papua 7.0%, Sulawesi 2.9%, Sumatera 2.4%, Java and Bali–Nusa Tenggara 0.

### Global Mangrove Watch

`mangrove_area` has all 514 districts in every year 1985–2025. 334 districts have mangrove in 2025 and 179 never have any. `mangrove_change` has values for the 253 districts with at least 1 km² of mangrove in 2000; the other 261 are `not_applicable`.

Indonesia has 33,285 km² of mangrove in 2000 and 32,188 km² in 2025 (−3.3%). The area is lowest in 2014 (31,583 km²) and has grown slowly since. Papua holds 44% of it (14,080 km² in 2025); the largest districts are Merauke (3,077 km²), Mimika (2,664), Teluk Bintuni (2,639), Aru Islands (1,614), Asmat (1,484) and Banyuasin (1,402).

Change 2000–2025 by island group: Kalimantan −16.3%, Sulawesi −10.2%, Sumatera −4.5%, Papua +2.8%, Maluku +3.1%, Bali–Nusa Tenggara +6.1% and Java +46% (396 to 578 km²). The largest losses in km² are in Bulungan (−418), Tana Tidung (−285), Paser (−159), Banyuasin (−152), Mimika (−116) and Kutai Kartanegara (−101): the Mahakam delta and the coasts of North and East Kalimantan, where mangroves were cleared for shrimp ponds. In percent (districts with at least 10 km² in 2000) the largest losses are Pohuwato (−57%), East Luwu (−54%), Tana Tidung (−48%), Musi Banyuasin (−47%) and Bulungan (−40%). The median district gains 2.2%, and 43% of the 253 districts lose mangrove. The largest gain is in Merauke (+504 km²).

### Known issues

* **Before 2000 the series is less reliable.** GMW fills years without good Landsat images from the years around them, and the tropics have few images before 2000. Use 1985–1999 with care; `mangrove_change` starts in 2000.
* **Steps in 1999 and 2004.** The national area falls by 3.6% in 1999 and 2.9% in 2004, mostly in North and East Kalimantan (Bulungan, Kutai Kartanegara, Tana Tidung, Paser, Nunukan, Kotabaru, and Ogan Komering Ilir in 1999), and stays flat in the years after. Mangroves there were cleared for shrimp ponds, but over several years: the steps show when GMW detected the change, not when each pond was dug.
* **Gains.** Java gains steadily from 2005 (377 km²) to 2025, with no single-year jump, mostly on the north coast and Madura (Gresik, Sumenep, Demak, Bangkalan, Sidoarjo, Bekasi). Merauke gains steadily from 2004 to 2021. These may be planting, natural growth on new mud flats or classification; GMW does not separate them. The largest percent gains come from small bases (Bekasi 2.2 to 12.3 km², +468%; North Jakarta +468%).
* **Large swings in small districts.** Simeulue loses 40% of its mangrove from 2007 to 2014 and has regained a little since; Aceh Singkil falls by 28% in 2010 and is back to −7% in 2025. The 2004–2005 earthquakes raised or lowered parts of these coasts, which may explain part of it, but swings like Aceh Singkil's can also come from classification. Check a district's whole series before reading one year.
* **District boundaries at sea.** The boundary file follows the coastline, not the marine boundaries of districts. Mangrove outside every boundary is given to the nearest district by its Thiessen cell, which can differ from the administrative claim on small islands.

## In the atlas

The [SDG atlas](../../atlas/sdgs/README.md) shows all three indicators, but none is part of a Goal 14 score or the SDG index. `village_waste_to_water` has one year only. Mangroves grow only on some coasts: `mangrove_area` is a size, not a rate, and `mangrove_change` has values only for the 253 districts with at least 1 km² of mangrove in 2000, so counted, the other districts would have no index. Districts without a value of `mangrove_change` are hatched as not applicable.

## How to use

```python
import pandas as pd

URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/main"
w = pd.read_csv(f"{URL}/sdgs/goal14_life_below_water/village_waste_to_water.csv")
w.groupby("island")["sampahair_2024"].median()

m = pd.read_csv(f"{URL}/sdgs/goal14_life_below_water/mangrove_area.csv")
m.groupby("island")[["mangrove_2000", "mangrove_2025"]].sum()
```
