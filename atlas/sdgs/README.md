# SDGs Atlas of Indonesia's 514 Districts

An interactive atlas of the SDGs indicators in [`sdgs/`](../../sdgs/README.md) for the 514 districts: maps, 0–100 scores, district profiles, province summaries and rankings, in Bahasa Indonesia and English, with a light and a dark theme.

**Open it:** [`index.html`](index.html) is one self-contained file (about 3 MB). It works offline in any browser; only the web fonts need an internet connection.

## What it shows

* **Goal tiles** in the official SDG colours. All 17 goals have at least one indicator and can be opened.
* **SDG index** (provisional): the mean of the goal scores, for the years in which every goal in the atlas has data (now 2017–2024, Goals 1, 2, 4, 5, 9 and 11; 2025 has no index because PM2.5, Goal 11, ends in 2024). Since December 2026 the Goal 11 score uses the population-weighted PM2.5 (the SDG 11.6.2 definition) instead of the area mean; rank correlation of the index with the previous one 0.996–0.997 in every year. A district without a score in one of the goals has no index in that year (for example the Papua districts without a manufacturing share before 2023).
* **Goal score**: the mean of the 0–100 scores of the goal's indicators that are in the index (for example, Goal 5: women in the DPRD and the female/male schooling ratio; Goal 9: the manufacturing share only). Indicators listed in `NOT_IN_INDEX` in `build_atlas.py` are shown but not scored:
  * **Too few years**, so counted they would shorten the index: stunting (Goal 2, 2021–2024), life expectancy (Goal 3, 2020–2026), births outside a health facility and first births before age 20 (Goal 3, from 2018), the female/male labour force participation ratio and the IKG (Goal 5, from 2018), improved drinking water and sanitation (Goal 6, 2020–2025), electric lighting (Goal 7, 2021–2025), GRDP per capita growth (Goal 8, 2021–2025) and adequate housing (Goal 11, 2020–2025).
  * **Two years only (Podes 2024 and 2025):** the percents of villages from the village potential census: water pollution (Goal 6), cooking with clean fuel (Goal 7), 4G/5G signal (Goal 9), air and any pollution (Goal 11), waste recycling (Goal 12), natural disasters and early warning systems (Goal 13) and mass fights (Goal 16).
  * **One year only:** under-five and infant mortality (Goal 3, SUPAS 2025), tobacco use (Goal 3, 2024), the handwashing habit (Goal 6, 2018), and from Podes 2024 waste collection (Goal 11), waste dumped into water (Goal 14), crime and murder (Goal 16).
  * **Own-source revenue (PAD) and regional tax** (Goal 17, 2015–2024) and **spending on education, health and social protection** (Goal 1, 2016–2024 without 2019) have no value for the six areas of DKI Jakarta, which have no budget of their own; counted, they would have no index (and the spending share would also leave 2019 without a Goal 1 score).
  * **The Rural Access Index** (Goal 9) exists only for 2014 and 2018–2020 and would make the Goal 9 score and the SDG index jump between 2020 and 2021 (median +2, up to +12 points).
  * **Households cooking with clean fuel** (Goal 7, 2017–2024): no value for 407 of the 4,112 district-years, mostly where the provincial publication has no district table that separates the clean fuels (West Java 2017–2020, North Maluku 2018–2022); counted, those districts would have no index in those years.
  * **Population with health insurance** (Goal 3, 2017–2024): no value for 1,079 of the 4,112 district-years, mostly before 2021, where the provincial publication has no district table of insurance ownership (e.g. Aceh 2017–2020) or prints it wrongly; counted, those districts would have no index in those years.
  * **Population using the internet** (Goal 17, 2017–2024): no value for 137 of the 4,112 district-years, mostly where the provincial publication has no district table of internet use (Central Java 2017–2018, West Sulawesi 2017–2020); counted, those districts would have no index in those years.
  * **The Gini ratio** (Goal 10): Aceh and Gorontalo have no district values, so counted, their 29 districts would have no index in any year.
  * **Open unemployment** (Goal 8, 2017–2025) is lower in poorer, agrarian districts, where most people work informally (rank correlation with poverty P0 −0.34 in 2024). Counted, it would lift poor districts in the index (rank correlation of the 2024 index with and without it: 0.87).
  * **Area-mean PM2.5** (Goal 11, 1998–2024): replaced in the Goal 11 score by the population-weighted PM2.5, the SDG 11.6.2 definition.
  * **Mangrove area and its change since 2000** (Goal 14, 1985–2025): the area depends on the coastline (inland districts have none), and the change exists only for districts with at least 1 km² of mangrove in 2000, so counted, the other districts would have no index.
  * **Primary forest and tree cover** (Goal 15, 2001–2025 and 2000–2025) depend on geography first: cities and most of Java have almost none, and more forest goes with more poverty (rank correlation with poverty P0 in 2023: +0.30 and +0.37). Counted as a Goal 15 score, they would lift poor, remote districts (rank correlation of the 2024 index with and without Goal 15: 0.82). Goal 15 has a tile but no score.

  Goals 3, 6, 7, 8, 10, 12, 13, 14, 15, 16 and 17 can be opened but have no goal score.
* **Indicators**: each one as its value (quantile map in the goal colour) or as a 0–100 score. Hatched districts are those where the indicator does not apply (flag `not_applicable`, e.g. the Rural Access Index for cities without rural population); they are shown apart from "no data".
* **Compare tab**: a scatter plot of any two measures (SDG index, goal scores or indicators) for one year, one dot per district. Each axis has its own year selector next to its indicator: both start at the Compare year, and choosing another year for one axis shows the two measures in different years (e.g. spending in 2018 on X and poverty in 2024 on Y, to look at lags; only districts with a value in both years are drawn). "Same year" or the Compare year selector puts both axes back on one year. Dots are coloured by island group, with the national medians as dashed lines, an OLS trend line and the Pearson correlation. Up to 4 districts can be highlighted (from the search box, by clicking a dot, or with "+ Compare" in the district profile); for them the tab also shows the SDG score profile (bars per goal, with the national and optionally the province median) and a table of all indicators with values, national ranks and scores. Each part uses the selected year when it has data for it; otherwise the latest earlier year, or, when there is none, the first year with data (for example the SDG index, which starts in 2017). The year used is in the title of each card, and a note under it says when it differs from the selected year.
* **JPEG download**: the map and each chart of the Compare tab have a "Download JPEG" menu with three sizes for slides (16:9 at 1920×1080, 4:3 at 1600×1200, square at 1080×1080). The image has a plain white background, the SDG colour band, title, legend and a source line, also when the atlas is in the dark theme. It is drawn in the browser; nothing is sent to a server.
* **Controls**: year slider, province filter, district search, and legend classes that filter the map. The data are in [`sdgs/`](../../sdgs/README.md). The state is kept in the URL (e.g. `index.html#g=1&k=poverty_p0&y=2026&d=9403&lang=en`, or for the Compare tab `#tab=compare&c=3578,3527&cy=2024&sx=mean_schooling&sy=poverty_p0`, with `&lag=1&yx=2018&yy=2024` for different years per axis), so a view can be shared as a link.

## Scores

Each indicator is rescaled to 0–100, where 0 is the worst and 100 the best district performance. The bounds are the 2.5th and 97.5th percentiles of all district-years of that indicator, so scores are comparable over time; values beyond the bounds are capped at 0 or 100. One exception, set in `BEST_FIXED` in `build_atlas.py`: for the ratios of female to male schooling and labour force participation (Goal 5) the best value is parity (1), so a ratio of 1 or above scores 100. This follows the SDSN SDG Index and the [Atlas de los ODS en Bolivia](https://atlasods.sdsnbolivia.org/), with one difference: 100 is the best observed district performance, not the 2030 target. The bounds are listed in the atlas notes.

Because most districts are close to the best values, the score distributions are skewed towards 100: differences among the lowest-scoring districts, mostly in Papua, stand out more than those at the top.

## Files

| File | Content |
| --- | --- |
| `index.html` | The atlas. **Generated**: do not edit by hand |
| `template.html` | Layout, style and code of the page |
| `map514.topo.json` | District boundaries simplified for the web (TopoJSON, 514 districts, current codes), from the Indonesia514 maps |
| `vendor/` | [D3](https://d3js.org) v7.9.2 and [topojson-client](https://github.com/topojson/topojson-client) v3.1.0 (ISC licence) |

## Rebuild

After `sdgs/sdgs.csv.gz` changes (new indicator or new year):

```bash
python scripts/sdgs/build_sdgs.py --poverty-dir RAW_POVERTY_DIR --pou-dir RAW_POU_DIR \
    --pdrb-sector-file RAW_PDRB_SECTOR_FILE --rai-file RAW_RAI_FILE \
    --gdp-file RAW_GDP_FILE --population-file RAW_POPULATION_FILE --ipm-file RAW_IPM_FILE \
    --gini-file RAW_GINI_FILE --household-file RAW_HOUSEHOLD_FILE \
    --work-gender-housing-file RAW_WORK_GENDER_HOUSING_FILE --health-file RAW_HEALTH_FILE \
    --podes-file RAW_PODES_FILE --forest-dir RAW_FOREST_DIR --finance-file RAW_FINANCE_FILE
python scripts/sdgs/build_atlas.py
```

A new indicator needs a short label in `SHORT` in [`scripts/sdgs/build_atlas.py`](../../scripts/sdgs/build_atlas.py), and a new unit an entry in `UNIT`; its goal tile then becomes active on its own. A year in which an indicator has no value at all is left out of that indicator.

## Citation

The atlas is part of the Indonesia514 project. Cite it as:

Mendez, C., Abdulah, R., Arvianto, B., & Leiva, F. (2026). *Indonesia514: A data science repository to study regional development in Indonesia*. GitHub. https://github.com/quarcs-lab/indonesia514

and the data sources (BPS; for PM2.5, ACAG and Shen et al. 2024, weighted by the JRC GHSL population grid (Schiavina et al. 2023); for forest, Hansen et al. 2013 and Turubanova et al. 2018; for district revenue, DJPK, Ministry of Finance). The atlas itself is at https://quarcs-lab.github.io/indonesia514/atlas/sdgs/.

## Design

The layout follows the regio28 [Food Security Atlas](https://regio28.com/2026/11/07/interactive-atlas-food-security-indonesia-514-districts/) (Rusli Abdulah); the goal tiles, the 0–100 scores and the dark theme follow the SDG Atlas of Bolivia (SDSN Bolivia).
