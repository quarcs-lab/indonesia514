# Goal 15: Life on land

District indicators for Goal 15 (*protect, restore and promote sustainable use of terrestrial ecosystems, sustainably manage forests, combat desertification, and halt and reverse land degradation and halt biodiversity loss*). The format, flags and the long file shared by all goals are described in [`sdgs/README.md`](../README.md).

## Files in this folder

| File | Content |
| --- | --- |
| `forest_primary.csv` | Primary forest as a percent of land area, wide format: 514 rows, identifier columns, then `hutanprimer_2001` … `hutanprimer_2025` |
| `tree_cover.csv` | Tree cover as a percent of land area: `tutupanpohon_2000` … `tutupanpohon_2025` |

The same values are in the long file [`sdgs/sdgs.csv.gz`](../sdgs.csv.gz) (indicators `forest_primary` and `tree_cover`). Both have all 514 districts in every year, with no missing values.

## Indicators

| Code | Indicator | Unit | Target | Years |
| --- | --- | --- | --- | --- |
| `forest_primary` | Primary humid tropical forest as a percent of land area. *Persentase luas hutan primer terhadap luas daratan* | percent of land area | 15.1.1 (proxy) | 2001–2025 |
| `tree_cover` | Land with tree canopy of 30% or more in 2000, minus the tree cover lost since, as a percent of land area. *Persentase tutupan pohon terhadap luas daratan* | percent of land area | 15.1 (supporting) | 2000–2025 |

SDG indicator 15.1.1 is forest area as a proportion of total land area. Its definition (FAO, *Global Forest Resources Assessment*) counts land of more than 0.5 ha with trees taller than 5 m and a canopy cover above 10%, and leaves out land that is mainly in agricultural or urban use, such as oil palm, other tree crops and town parks. In Indonesia the indicator is published by the Ministry of Forestry (KLHK) from its own Landsat land cover maps, which count primary and secondary forest, mangroves and plantation forest (*hutan tanaman*, HTI), but not estate crops. KLHK publishes these figures by province, not by district.

No open district data match that definition exactly, so this folder gives two satellite measures that bracket it. Higher is better for both.

* **`forest_primary` is the proxy for 15.1.1.** It counts mature natural forest only, so it leaves out secondary forest and HTI, which KLHK counts. It is therefore lower than the KLHK figure, by about 6 points nationally, and much lower where forests are mostly secondary or dry: Java, Bali and Nusa Tenggara (see [the comparison](#comparison-with-the-official-klhk-figures)).
* **`tree_cover` is a supporting indicator. Tree cover is not forest.** It counts any 30 m pixel with tree canopy of 30% or more, so it includes rubber, coconut, mixed gardens, mature oil palm planted before 2000 and trees in towns. It is about 20 points above the KLHK forest share.
* **Gross loss only.** Both start from a map of one year (2000 or 2001) and subtract the area lost in each later year. The Hansen data have no yearly gain, so forest that grows back, and trees planted after 2000, are never added. A value can only stay the same or fall. Do not read a fall as net deforestation in the KLHK sense, which nets out regrowth.
* **Land area** is the Hansen land mask (`datamask` = 1; permanent water and no-data pixels left out) inside the district boundary of [`maps/mapIndonesia514`](../../maps/README.md). It sums to 187.5 million ha for Indonesia, against 187.9 million ha in the KLHK tables.

## Source

* **Hansen Global Forest Change v1.13 (2000–2025):** Hansen, M. C., Potapov, P. V., Moore, R., Hancher, M., Turubanova, S. A., Tyukavina, A., Thau, D., Stehman, S. V., Goetz, S. J., Loveland, T. R., Kommareddy, A., Egorov, A., Chini, L., Justice, C. O. and Townshend, J. R. G. (2013). High-Resolution Global Maps of 21st-Century Forest Cover Change. *Science* 342: 850–853. Data: University of Maryland, Google Earth Engine asset `UMD/hansen/global_forest_change_2025_v1_13`. **Licence: CC BY 4.0.** Bands used: `treecover2000`, `lossyear`, `datamask`.
* **Primary Humid Tropical Forests (2001):** Turubanova, S., Potapov, P., Tyukavina, A. and Hansen, M. (2018). Ongoing primary forest loss in Brazil, Democratic Republic of the Congo, and Indonesia. *Environmental Research Letters* 13: 074028. https://doi.org/10.1088/1748-9326/aacd1c. Google Earth Engine asset `UMD/GLAD/PRIMARY_HUMID_TROPICAL_FORESTS/v1`. **Terms:** "may be used by anyone, anywhere, anytime without permission, license or royalty payment"; attribution with the citation above is requested.
* Both licences were read on the Google Earth Engine catalog records on 14 December 2026.

## Processing

[`scripts/satellite/gee_forest_cover.py`](../../scripts/satellite/gee_forest_cover.py) sums the true pixel area (`ee.Image.pixelArea`) of each layer over each district, on the native Hansen grid (0.00025 degree, about 30 m), and exports the sums in km² to CSV. [`scripts/sdgs/build_sdgs.py`](../../scripts/sdgs/build_sdgs.py) (`forest_cover`) turns them into percents:

* `tree_cover` in year *t* = (tree cover in 2000 − tree cover lost in 2001 to *t*) / land area × 100.
* `forest_primary` in year *t* = (primary forest in 2001 − primary forest lost in 2002 to *t*) / land area × 100. Primary forest lost in 2001 is not in the 2001 map, so the loss starts in 2002, as in Global Forest Watch.

Values are rounded to 3 decimals. The exports were run on 14 December 2026. The district areas match the map: the total area of each district differs from its area in `mapIndonesia514.gpkg` by at most 1.3%.

The exports also measured oil palm in 2019 (Descals et al. 2021, `BIOPAMA/GlobalOilPalm/v1`), to test whether oil palm explains the gap between tree cover and the KLHK figures. It does not: only 6,838 km² of the 2019 tree cover is oil palm, out of 115,436 km² of oil palm. Most oil palm was planted on land cleared after 2000, which the tree cover series has already subtracted as loss. Tree cover without oil palm is therefore almost the same as `tree_cover` (69.1% against 69.4% nationally in 2023) and is not published.

## Comparison with the official KLHK figures

Forest as a percent of land area in 2023, by province. KLHK: forest (*hutan*) over total land area, from *Rekalkulasi Penutupan Lahan Indonesia 2023* (KLHK), as published by BPS in the static table *Rekapitulasi Luas Penutupan Lahan Hutan dan Non Hutan Menurut Provinsi Tahun 2014–2023* (table 2110). The other two columns are the district areas of this folder summed by province.

| Province | KLHK forest | Primary forest (`forest_primary`) | Tree cover (`tree_cover`) |
| --- | ---: | ---: | ---: |
| Aceh | 55.7 | 54.4 | 74.1 |
| North Sumatera | 27.5 | 24.2 | 59.6 |
| West Sumatera | 45.5 | 46.6 | 74.2 |
| Riau | 28.9 | 18.0 | 41.0 |
| Jambi | 30.6 | 21.3 | 53.0 |
| South Sumatera | 18.2 | 8.2 | 45.0 |
| Bengkulu | 32.2 | 33.4 | 68.5 |
| Lampung | 9.9 | 7.0 | 44.6 |
| Bangka Belitung Islands | 14.3 | 8.8 | 40.1 |
| Riau Islands | 40.6 | 38.3 | 67.7 |
| DKI Jakarta | 1.7 | 0.0 | 2.1 |
| West Java | 18.3 | 4.8 | 52.4 |
| Central Java | 19.0 | 1.6 | 42.6 |
| Yogyakarta | 7.0 | 0.0 | 41.9 |
| East Java | 25.5 | 4.7 | 38.2 |
| Banten | 18.3 | 6.8 | 55.6 |
| Bali | 17.2 | 10.6 | 64.4 |
| West Nusa Tenggara | 44.3 | 21.5 | 52.9 |
| East Nusa Tenggara | 36.0 | 3.2 | 46.6 |
| West Kalimantan | 39.0 | 38.0 | 65.9 |
| Central Kalimantan | 48.9 | 46.1 | 68.5 |
| South Kalimantan | 25.8 | 16.6 | 51.4 |
| East Kalimantan | 63.0 | 44.7 | 69.8 |
| North Kalimantan | 85.4 | 82.0 | 86.7 |
| North Sulawesi | 38.6 | 39.0 | 82.4 |
| Central Sulawesi | 62.2 | 61.0 | 80.2 |
| South Sulawesi | 33.7 | 29.8 | 60.1 |
| Southeast Sulawesi | 51.8 | 48.8 | 71.4 |
| Gorontalo | 59.0 | 56.1 | 71.8 |
| West Sulawesi | 49.8 | 51.2 | 75.7 |
| Maluku | 67.0 | 62.8 | 85.7 |
| North Maluku | 65.6 | 67.1 | 88.9 |
| West Papua | 93.5 | 88.2 | 94.9 |
| Southwest Papua | 92.4 | 88.4 | 95.6 |
| Papua | 94.3 | 90.7 | 97.1 |
| South Papua | 67.6 | 61.3 | 88.3 |
| Central Papua | 87.5 | 86.4 | 95.4 |
| Papua Pegunungan | 81.6 | 81.6 | 94.2 |
| **Indonesia** | **51.2** | **44.6** | **69.4** |

Across the 38 provinces, primary forest is on average 6.4 points below KLHK (mean absolute difference 6.7 points, correlation 0.97). Tree cover is on average 20.8 points above (correlation 0.89). In 21 of the 29 provinces outside Java, Bali and Nusa Tenggara, primary forest is within 5 points of KLHK; the largest gaps there are East Kalimantan (18 points) and Riau, South Sumatera, Jambi and South Kalimantan (9 to 11 points), provinces with much secondary and plantation forest. The trends also differ: from 2014 to 2023 the KLHK share stays between 49.8% and 51.2%, because it nets out regrowth and replanting, while primary forest falls steadily from 46.5% to 44.6%.

## Values

* **Primary forest.** Nationally 50.2% of land in 2001 and 44.3% in 2025; 110,401 km² was lost between 2002 and 2025. The median district had 15.7% in 2001 and 11.6% in 2025. 85 districts have no primary forest in any year: 62 of them are in Java, and 54 are cities. The largest falls are in Riau: Dumai City (56.4% to 17.8%), Rokan Hilir, Pelalawan and Bengkalis (each more than 30 points). The highest shares in 2025 are Waropen (95.3%), Malinau (95.1%), Tambrauw and Teluk Wondama.
* **Tree cover.** Nationally 85.9% of land in 2000 and 68.2% in 2025; the median district fell from 77.9% to 57.8%. The yearly loss was largest in 2016 (likely reflecting the 2015 fires), then 2012 and 2009. The lowest values are in the Jakarta cities and Tangerang City (below 0.5%).

## In the atlas

The [SDG atlas](../../atlas/sdgs/README.md) shows both indicators, but they are not part of a Goal 15 score or the SDG index. Forest depends on geography first: cities and most of Java have almost none. More forest also goes with more poverty: the rank correlation with poverty P0 in 2023 is +0.30 for primary forest and +0.37 for tree cover. Counted, either indicator would lift poor, remote districts in the index.

## How to use

```python
import pandas as pd

URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/main"
f = pd.read_csv(f"{URL}/sdgs/goal15_life_on_land/forest_primary.csv")
f["loss_2001_2025"] = f["hutanprimer_2001"] - f["hutanprimer_2025"]   # percentage points of land
f.nlargest(10, "loss_2001_2025")[["district", "province", "hutanprimer_2001", "hutanprimer_2025"]]
```
