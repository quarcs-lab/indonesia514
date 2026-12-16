# Proposal: Bolivia-style bounds for the district SDG scores

*Draft for review, December 2026. Nothing in the atlas has changed yet; the scores still use percentile bounds, explained in `sdgs/METHODOLOGY.md` ([pull request #40](https://github.com/quarcs-lab/indonesia514/pull/40)).*

The SDG scores of the atlas are to follow the method of the *Atlas municipal de los ODS en Bolivia 2020* (Andersen et al. 2020, Table 17). This note proposes the best and worst value of every indicator, as Table 17 does for Bolivia, and shows what the change does to the index. **Two decisions are needed** (section 4).

## 1. Rules

| | Rule | Source |
| --- | --- | --- |
| **Best value (score 100)** | In this order: (1) the SDG target, or "leave no one behind" (0% or 100%) where the target is to end something; (2) an international standard (WHO, UNDP) or parity; (3) the mean of the five best districts in the latest year | Bolivia Table 17; SDSN (Lafortune et al. 2018) |
| **Worst value (score 0)** | The 2.5th percentile of all district-years (97.5th where lower is better) | Bolivia: the 2.5th percentile |
| Scores | Linear between worst and best, capped at 0 and 100; goal = mean of indicators; index = mean of goals | Same as Bolivia |
| **Adapted for a panel** | Bolivia has one year. Here all bounds are **fixed numbers** written in the script (as in Table 17), the same for 2017–2024, and changed only by decision. A district's score then rises only when its own value improves | — |

## 2. The ten indicators in the index

| Goal | Indicator | Best now (97.5th pct) | **Proposed best** | Basis | Worst (2.5th pct) | Districts at the target, latest year |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Poverty P0 (%) | 3.39 | **0** | SDG 1.2 / leave no one behind (Bolivia: 0 for poverty) | 37.38 | 0% |
| 1 | Poverty gap P1 | 0.37 | **0** | Same | 8.86 | 0% |
| 1 | Poverty severity P2 | 0.06 | **0** | Same | 3.12 | 0% |
| 2 | Undernourishment PoU (%) | 1.96 | **0** | SDG 2.1, end hunger | 40.87 | 0% |
| 4 | Mean years of schooling, 25+ | 11.48 | **12** | 12-year compulsory education (*wajib belajar 12 tahun*); top 5 = 12.67 | 4.34 | 3% |
| 4 | Expected years of schooling, age 7 | 15.42 | **18** | UNDP HDI maximum; top 5 = 17.20 | 9.78 | 0% |
| 5 | Female/male schooling ratio | 1 | **1** | Parity (Bolivia: 1 for parity indicators) | 0.61 | — |
| 5 | Women in the DPRD (%) | 33.33 | **50** | Parity (SDSN) | 0.00 | 0.4% |
| 9 | Manufacturing share of GRDP (%) | 56.67 | **to decide** | No usable SDG target (9.2 is for least developed countries); see 4.1 | 0.28 | — |
| 11 | PM2.5, population-weighted (µg/m³) | 6.56 | **5** | WHO 2021 air quality guideline | 33.39 | 0% |

The worst values are the same as now; only the best values change.

## 3. Effect on the 2024 index

| | Now (percentiles) | A: Goal 9 best = top-5 mean (75.7%) | B: Goal 9 best = 56.7% (as now) | C: Goal 9 out of the index |
| --- | --- | --- | --- | --- |
| Median index | 62.6 | 56.6 | 57.5 | 64.3 |
| Rank correlation with now | 1 | 0.991 | 0.995 | 0.821 |
| Median change in rank | 0 | 10 | 8 | 49 |
| Districts with an index, 2017 | 487 | 487 | 487 | 514 |
| Top five | Balikpapan, Kediri, Batam, Bintan, Bontang | Kediri, Balikpapan, Bontang, Batam, Bintan | Balikpapan, Kediri, Batam, Bintan, Bontang | Manado, Kendari, Banjar Baru, Minahasa, Banda Aceh |
| Bottom three | Intan Jaya, Deiyai, Paniai | Intan Jaya, Paniai, Deiyai | same as A | same as A |
| Yogyakarta / Surabaya / Jayapura | 70.9 / 70.4 / 57.8 | 66.7 / 62.6 / 51.8 | 67.5 / 64.0 / 52.1 | 77.0 / 70.2 / 61.1 |

With targets, scores fall by about 5–6 points at the median, because 100 now means the target is met and no district has reached most targets yet. The ranking hardly changes. The Goal 9 decision changes the ranking much more than the switch to targets.

## 4. Decisions needed

**4.1 Manufacturing share (Goal 9).** It is the only indicator of Goal 9 in the index and it drives the top of the ranking: industrial and resource cities (Balikpapan, Batam, Bontang) lead, service cities score low (Yogyakarta 19.9 on Goal 9). There is no district target. Options:

* **A.** Top-5 mean, 75.7% (the Bolivia rule). The five best are refinery or smelter districts, so most districts score near 0 on Goal 9.
* **B.** Keep the 97.5th percentile, 56.7%, for this indicator only (a documented exception).
* **C.** Leave the manufacturing share out of the index until Goal 9 has a better indicator (e.g. the Rural Access Index or 4G coverage, once they have enough years). Every district then has an index from 2017, and the ranking changes most (top: Manado, Kendari, Banjar Baru).

*Suggestion:* B for now, and C once Goal 9 has a second indicator with enough years.

**4.2 Traffic lights.** The Bolivia atlas also colours each indicator and goal (green, yellow, orange, red) by two thresholds per indicator, the goal colour by its two worst indicators. Add this as a second step, after the bounds are agreed?

## 5. Proposed bounds for the other 39 indicators

These are shown in the atlas with a 0–100 score but are not in the index (too few years or districts, or not a measure of performance). Their bounds matter for the maps and enter the index only if an indicator is added later.

| Goal | Indicator | Proposed best | Basis | Worst |
| --- | --- | --- | --- | --- |
| 1 | Spending on education, health and social protection (%) | 65.5 | Top 5 (2024) | 22.7 |
| 2 | Stunting, under 5 (%) | 0 | SDG 2.2 / leave no one behind (Bolivia: 0 for chronic malnutrition) | 41.4 |
| 3 | Life expectancy (years) | 78.7 | Top 5 (2026) | 66.8 |
| 3 | Births outside a health facility (%) | 0 | Leave no one behind (Bolivia: 100% institutional births) | 73.4 |
| 3 | First birth before age 20 (%) | 0 | Leave no one behind (Bolivia: 0 for adolescent fertility) | 43.2 |
| 3 | Under-five mortality (per 1,000) | 25 | SDG 3.2 (Bolivia: 25); 77% of districts already meet it | 50.5 |
| 3 | Infant mortality (per 1,000) | 12 | Bolivia: 12 (SDG 3.2 sets 12 for neonatal mortality) | 38.5 |
| 3 | Tobacco use, 15+ (%) | 8.9 | Top 5 (2024) | 38.3 |
| 5 | Gender inequality index IKG | 0 | Equality | 0.81 |
| 5 | Female/male labour force participation | 1 | Parity | 0.47 |
| 6 | Improved drinking water (%) | 100 | SDG 6.1 | 47.2 |
| 6 | Improved sanitation (%) | 100 | SDG 6.2 | 30.3 |
| 6 | Handwashing habit (%) | 100 | SDG 6.2 | 7.1 |
| 6 | Villages with water pollution (%) | 0 | Leave no one behind | 48.5 |
| 7 | Electric lighting (%) | 100 | SDG 7.1 | 76.6 |
| 7 | Villages cooking with clean fuel (%) | 100 | SDG 7.1 | 0 |
| 8 | GRDP per capita growth (%) | 7 | SDG 8.1 benchmark (7% for least developed countries); top 5 = 35%, mining booms | −0.6 |
| 8 | Open unemployment (%) | 0.55 | Top 5 (2025) | 10.2 |
| 9 | Rural Access Index (%) | 100 | SDG 9.1.1 | 0.2 |
| 9 | Villages with 4G/5G (%) | 100 | SDG 9.c | 35.9 |
| 10 | Gini ratio | 0.20 | Top 5 (2026) | 0.42 |
| 11 | Adequate housing (%) | 100 | SDG 11.1 | 12.0 |
| 11 | PM2.5, area mean (µg/m³) | 5 | WHO 2021 | 32.5 |
| 11 | Villages with air pollution / any pollution (%) | 0 | Leave no one behind | 28.3 / 60.0 |
| 11 | Villages with waste collection (%) | 100 | SDG 11.6.1 | 0 |
| 12 | Villages recycling waste (%) | 100 | SDG 12.5 | 0 |
| 13 | Villages hit by a natural disaster (%) | 0 | Exposure to hazards, not performance; keep out of the index | 100 |
| 13 | Villages with early warning (%) | 100 | Sendai Framework target (g) | 0 |
| 14 | Villages dumping waste into water (%) | 0 | Leave no one behind (target 14.1) | 38.7 |
| 14 | Mangrove area (km²) | keep percentile (696) | Geography, not performance; keep out of the index | 0 |
| 14 | Mangrove change since 2000 (%) | 0 | No net loss; gains score 100 | −41.0 |
| 15 | Primary forest / tree cover (% of land) | 93.9 / 98.2 | Top 5 (2025); geography first, keep out of the index | 0 / 4.4 |
| 16 | Villages with crime / murder / mass fight (%) | 0 | Leave no one behind (SDG 16.1) | 90.8 / 5.8 / 18.5 |
| 17 | Own-source revenue (PAD) share (%) | 62.5 | Top 5 (2024) (Bolivia: top 5 for local tax share) | 1.1 |
| 17 | Regional tax share (%) | 52.6 | Top 5 (2024) | 0.1 |

## 6. Questions for the review

1. Are the rules in section 1 right, in particular fixed bounds for all years?
2. Goal 9: option A, B or C?
3. Mean and expected years of schooling: 12 and 18, or the top-5 means (12.7 and 17.2)?
4. Any target to change in sections 2 and 5 (for example Indonesian national targets from the RPJMN or the national SDG action plan instead of global ones)?
5. Traffic lights: now or later?

After approval, the bounds go into `scripts/sdgs/build_atlas.py` as a table, the atlas is rebuilt, and `sdgs/METHODOLOGY.md` is updated, in one pull request.
