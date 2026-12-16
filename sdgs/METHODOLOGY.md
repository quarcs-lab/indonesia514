# How the district SDG index is calculated

*Bahasa Indonesia: [`METODOLOGI.md`](METODOLOGI.md)*

The [SDG atlas](../atlas/sdgs/README.md) gives every district three kinds of score from 0 to 100: a score for each indicator, a score for each goal and an overall **SDG index**. This page explains how they are calculated, which indicators are counted and why, and how the method relates to the SDSN SDG Index and to the SDG atlas of Bolivia. The code is [`scripts/sdgs/build_atlas.py`](../scripts/sdgs/build_atlas.py); the data are [`sdgs.csv.gz`](sdgs.csv.gz) and [`indicators.csv`](indicators.csv).

**The index is provisional.** It now covers 6 of the 17 goals (Goals 1, 2, 4, 5, 9 and 11) with 10 indicators, for 2017–2024. It does not yet describe the SDGs as a whole.

## In short

1. Each indicator is rescaled to 0–100: **0** is the worst and **100** the best district performance. The bounds are the 2.5th and 97.5th percentiles of all districts and all years of that indicator.
2. A **goal score** is the simple mean of the scores of the goal's indicators.
3. The **SDG index** is the simple mean of the goal scores, for the years in which every goal in the index has a score.

All indicators within a goal have equal weight, and all goals have equal weight in the index.

## Step 1: indicator score

For indicator *k*, district *i* and year *t*, with value $x_{ikt}$:

$$
s_{ikt} = 100 \times \frac{x_{ikt} - \text{worst}_k}{\text{best}_k - \text{worst}_k}, \quad \text{capped at 0 and 100}
$$

* **Bounds.** Let $P_{2.5}$ and $P_{97.5}$ be the 2.5th and 97.5th percentiles of all values of the indicator (all 514 districts, all years in which it exists). For an indicator where higher is better, best $= P_{97.5}$ and worst $= P_{2.5}$; where lower is better (e.g. poverty), best $= P_{2.5}$ and worst $= P_{97.5}$. The direction is the `direction` column of `indicators.csv`.
* **Capping.** About 2.5% of the values lie beyond each bound; they score 0 or 100. The percentiles keep a few extreme districts from setting the scale.
* **One set of bounds for all years.** The bounds do not change from year to year, so a score can be compared over time: a rising score means the district's value improved, not that the other districts got worse.
* **Fixed best value.** For the ratio of female to male mean years of schooling, the best value is parity (1), not the 97.5th percentile; a ratio of 1 or above scores 100 (`BEST_FIXED` in the script).

The bounds now in use (rounded; the atlas notes list them too):

| Goal | Indicator | SDG | Years | Best (score 100) | Worst (score 0) |
| --- | --- | --- | --- | --- | --- |
| 1 | Poverty headcount ratio P0 (%) | 1.2.1 | 2004–2026 | 3.39 | 37.38 |
| 1 | Poverty gap index P1 | target 1.2 | 2004–2026 | 0.37 | 8.86 |
| 1 | Poverty severity index P2 | target 1.2 | 2004–2026 | 0.06 | 3.12 |
| 2 | Prevalence of undernourishment (%) | 2.1.1 | 2017–2025 | 1.96 | 40.87 |
| 4 | Mean years of schooling, age 25+ | supporting | 2010–2026 | 11.48 | 4.34 |
| 4 | Expected years of schooling, age 7 | target 4.1 | 2010–2026 | 15.42 | 9.78 |
| 5 | Ratio of female to male mean years of schooling | supporting | 2010–2025 | 1.00 (parity) | 0.61 |
| 5 | Women in the district parliament (%) | 5.5.1(b) | 2010–2025 | 33.33 | 0.00 |
| 9 | Manufacturing share of GRDP (%) | 9.2.1 | 2015–2025 | 56.67 | 0.28 |
| 11 | Annual mean PM2.5, population-weighted (µg/m³) | 11.6.2 | 1998–2024 | 6.56 | 33.39 |

## Step 2: goal score

$$
G_{igt} = \frac{1}{n} \sum_{k \in g} s_{ikt}
$$

the mean of the scores of the *n* indicators of goal *g* that have a value for district *i* in year *t*. If one indicator of the goal is missing for a district, the goal score is the mean of the others; if all are missing, the district has no goal score that year.

## Step 3: SDG index

$$
\text{Index}_{it} = \frac{1}{6} \sum_{g} G_{igt}, \qquad g \in \{1, 2, 4, 5, 9, 11\}
$$

The index is calculated only for the years in which every goal in it has a score (now **2017–2024**: undernourishment starts in 2017 and PM2.5 ends in 2024). A district without a score in one of the goals has **no index** in that year; it is not given the mean of its other goals. In 2017–2022, 24–27 districts have no index, nearly all in the Papua provinces, because BPS has no manufacturing share (Goal 9) for them before 2023. From 2023 all 514 districts have an index.

## Worked example: Yogyakarta City, 2024

| Goal | Indicator | Value | Score | Goal score |
| --- | --- | --- | --- | --- |
| 1 | Poverty P0 | 6.26% | 100 × (6.26 − 37.38) / (3.39 − 37.38) = **91.6** | |
| 1 | Poverty P1 | 0.76 | 95.4 | |
| 1 | Poverty P2 | 0.14 | 97.4 | (91.6 + 95.4 + 97.4) / 3 = **94.8** |
| 2 | Undernourishment | 10.35% | 78.4 | **78.4** |
| 4 | Mean years of schooling | 12.12 | 100 (above the bound, capped) | |
| 4 | Expected years of schooling | 17.66 | 100 (capped) | **100.0** |
| 5 | Female/male schooling ratio | 0.973 | 93.2 | |
| 5 | Women in the DPRD | 12.5% | 37.5 | **65.3** |
| 9 | Manufacturing share | 11.5% | 19.9 | **19.9** |
| 11 | PM2.5, population-weighted | 15.39 µg/m³ | 67.1 | **67.1** |
| | | | **SDG index** | (94.8 + 78.4 + 100 + 65.3 + 19.9 + 67.1) / 6 = **70.9** |

## Which indicators are counted

The atlas shows 49 indicators for all 17 goals, but only 10 are counted in the goal scores and the index. The other 39 are shown, with their own 0–100 score, but left out of the goal scores and the index (`NOT_IN_INDEX` in the script, each with its reason). An indicator is left out when counting it would make the index less comparable or less fair:

* **Too few years.** Counted, the index could only be calculated for the years the indicator exists: stunting (2021–2024), life expectancy (2020–2026), drinking water, sanitation, housing (2020–2025), electricity and GRDP per capita growth (2021–2025), the gender inequality index and labour force ratio (2018–2025), and others. With only one or two years: all 13 Podes indicators, under-five and infant mortality (SUPAS 2025), tobacco use and handwashing. The Rural Access Index (2014, 2018–2020) would make the Goal 9 score jump between 2020 and 2021.
* **Missing districts.** Counted, these districts would have no index at all: the Gini ratio (no district values for Aceh and Gorontalo, 29 districts), own-source revenue, regional tax and spending on essential services (no budget of their own for the six areas of DKI Jakarta), mangrove change (only districts with at least 1 km² of mangrove in 2000).
* **Not a measure of performance.** Mangrove area depends on the coastline. Primary forest and tree cover depend on geography first and are larger in remote, poorer districts (rank correlation with poverty +0.30 to +0.37); open unemployment is lower in poor, agrarian districts where most work is informal (−0.34). Counted, they would lift poor districts in the index.
* **Replaced.** The area-mean PM2.5 is replaced by the population-weighted PM2.5, which follows the SDG 11.6.2 definition.

When a new indicator is added it is shown first without a goal score. It enters the index only when its years and districts are complete enough, and the change is described in [`CHANGELOG.md`](../CHANGELOG.md) with its effect on the ranking.

## Relation to the SDSN SDG Index and the Bolivia atlas

The method follows the logic of the **SDSN SDG Index** (Sachs et al., *Sustainable Development Report*; methodology in Lafortune et al. 2018), which the **Atlas municipal de los ODS en Bolivia 2020** (Andersen, Canelas, Gonzales and Peñaranda 2020, SDSN Bolivia) also uses: linear 0–100 rescaling, the 2.5th percentile as the lower bound, and equal-weight means within and across goals. It is **not a copy** of the Bolivia atlas. The code was written for this repository, and [DS4Bolivia](https://github.com/quarcs-lab/ds4bolivia), the template of Indonesia514, calculates no index: it uses the published Bolivian index (IMDS) as data. The design of the atlas (the goal tiles, the 0–100 scores and the dark theme) does follow the Bolivia atlas.

| | SDSN SDG Index / Bolivia atlas 2020 | Indonesia514 |
| --- | --- | --- |
| Units | Countries / 339 municipalities | 514 districts |
| Years | One cross-section (Bolivia: data from 2012 to 2019, one year per indicator) | Panel, 2017–2024, comparable over time |
| Score 0 (worst) | 2.5th percentile of the units | 2.5th percentile of all districts **and years** |
| Score 100 (best) | The SDG target where there is one (e.g. 0% extreme energy poverty, 100% institutional births), otherwise the mean of the top 5 units or expert judgement, set and justified indicator by indicator | The 97.5th percentile of all districts and years; parity (1) for the gender ratio |
| Meaning of 100 | The target is reached | The district is among the best in Indonesia (not that the 2030 target is reached) |
| Goal score | Simple mean of the indicator scores | Same |
| Index | Combines the goal scores with equal weight (Bolivia: 15 goals, 62 indicators) | Simple mean of the goal scores (6 goals, 10 indicators) |
| Missing goal | — | No index for that district and year |
| Traffic-light dashboard | Yes: red/orange/yellow/green from thresholds per indicator, the goal colour from the two worst indicators | No: maps of values or scores in quantile classes |

### Why it differs

* **Upper bound (100).** The Bolivia team set the best value of each of its 62 indicators by hand: the SDG target where there is one, otherwise the mean of the five best municipalities or expert judgement, with a justification for each (Table 17 of the atlas). Indonesia514 has no such agreed list yet, and several of its indicators have no district target at all (the manufacturing share, years of schooling). The 97.5th percentile is one rule for every indicator that needs no judgement, so it was used as a provisional choice. Whether to move to target-based bounds is an open question for the project team.
* **Bounds pooled over years.** The Bolivia atlas is one snapshot (one year per indicator). Indonesia514 follows districts from 2017 to 2024, so the bounds must stay the same in every year; otherwise a score could rise only because the other districts got worse. The bounds are therefore taken from all districts and years together.
* **No traffic lights.** The Bolivia colours need two thresholds per indicator (green and red), again set by targets or expert judgement. The atlas uses quantile maps instead until such thresholds are agreed.
* **No index when a goal is missing.** A mean over fewer goals would not be comparable with the others, so such a district gets no index in that year.
* **Fewer goals and indicators.** Only indicators with enough years and districts are counted (see above).

### How much the choice matters

As a test, the 2024 index was recalculated the Bolivia way: best value = the SDG target where there is one (0 for poverty P0, P1, P2 and undernourishment, "leave no one behind" as in the Bolivia atlas; 50% women in the DPRD; parity 1 for the schooling ratio; 5 µg/m³ for PM2.5, the WHO 2021 guideline), otherwise the mean of the five best districts (years of schooling, manufacturing share); worst value = the 2.5th percentile of 2024. These targets were chosen for the test only.

| 2024 | Now (percentiles) | Bolivia way (targets) |
| --- | --- | --- |
| Median SDG index | 62.6 | 54.2 |
| Yogyakarta City | 70.9 | 65.6 |
| Rank correlation between the two | | 0.982 |
| Median change in rank | | 15 places (8% of districts move 50 places or more) |
| Top five | Balikpapan, Kediri, Batam, Bintan, Bontang | the same five, in another order |

With targets, the scores are lower, because 100 then means the target is reached and many districts are far from it (e.g. 0% poverty). The ranking hardly changes. The choice matters for statements such as "district X is halfway to the target", not for which districts lead or lag.

## Limitations

* **Few goals.** Six goals, one or two indicators for most of them. The ranking depends strongly on these indicators: Goal 9 is the manufacturing share alone, so industrial and resource cities score high (Balikpapan, Kediri, Batam lead in 2024) and service cities lower (Yogyakarta 19.9 on Goal 9).
* **Relative bounds.** Adding a year or a new edition of the data can move the percentiles and so slightly change the scores of earlier years. Rankings change very little.
* **Skewed scores.** Most districts are close to the best values, so differences among the lowest-scoring districts, mostly in Papua, stand out more than those at the top.
* **Equal weights** are a convention, not a judgement that every goal matters equally.
* **Proxies.** Several indicators are proxies or supporting indicators, not the official SDG indicator (see the `sdg_indicator` and `target` columns of `indicators.csv`).

## Reproduce the index

This code recalculates the index from the repository files (pandas and numpy only) and gives the same values as the atlas:

```python
import numpy as np
import pandas as pd

URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/main/"
sdgs = pd.read_csv(URL + "sdgs/sdgs.csv.gz", usecols=["districtID", "year", "indicator", "value"])
meta = pd.read_csv(URL + "sdgs/indicators.csv").set_index("indicator")

# The ten indicators in the index, by goal
IN_INDEX = {1: ["poverty_p0", "poverty_p1", "poverty_p2"], 2: ["food_pou"],
            4: ["mean_schooling", "expected_schooling"],
            5: ["gender_schooling_ratio", "women_parliament"],
            9: ["manufacturing_share"], 11: ["air_pm25_popw"]}
BEST_FIXED = {"gender_schooling_ratio": 1.0}  # parity

scores = {}
for keys in IN_INDEX.values():
    for k in keys:
        wide = sdgs[sdgs.indicator == k].pivot(index="districtID", columns="year", values="value")
        lo, hi = np.nanpercentile(wide, 2.5), np.nanpercentile(wide, 97.5)  # all districts and years
        hi = BEST_FIXED.get(k, hi)
        best, worst = (lo, hi) if meta.loc[k, "direction"] == "lower_better" else (hi, lo)
        scores[k] = (100 * (wide - worst) / (best - worst)).clip(0, 100)

year = 2024
goals = pd.DataFrame({g: pd.concat([scores[k][year] for k in keys], axis=1).mean(axis=1)
                      for g, keys in IN_INDEX.items()})
index = goals.mean(axis=1, skipna=False)  # no index if a goal score is missing
print(index.loc[3471].round(1))  # Yogyakarta City: 70.9
```

## References

* Andersen, L. E., Canelas, S., Gonzales, A., & Peñaranda, L. (2020). *Atlas municipal de los Objetivos de Desarrollo Sostenible en Bolivia 2020*. La Paz: Universidad Privada Boliviana and SDSN Bolivia. https://atlas.sdsnbolivia.org (methodology: section *Metodología para la construcción del Índice Municipal de Desarrollo Sostenible*, and Table 17 for the bounds).
* Lafortune, G., Fuller, G., Moreno, J., Schmidt-Traub, G., & Kroll, C. (2018). *SDG Index and Dashboards: Detailed Methodological Paper*. Bertelsmann Stiftung and Sustainable Development Solutions Network.
* Sachs, J. D., Lafortune, G., Fuller, G., & Drumm, E. *Sustainable Development Report* (annual). SDSN. https://www.sdgindex.org
