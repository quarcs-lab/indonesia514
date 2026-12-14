# Indonesia514 SDGs: progress brief, December 2026

14 December 2026 · Rusli Abdulah (SDGs stream) · PDF: [`2026-12_progress_brief_en.pdf`](2026-12_progress_brief_en.pdf) · Bahasa Indonesia: [`2026-12_progress_brief_id.md`](2026-12_progress_brief_id.md)

## What I have done

All 17 SDGs now have district data in Indonesia514: 44 indicators for the 514 districts, merged into `main` through 19 pull requests (#13 to #32, 11 to 14 December 2026).

- **Data layer.** One long file, [`sdgs/sdgs.csv.gz`](https://github.com/quarcs-lab/indonesia514/tree/main/sdgs) (192,750 rows, 1998 to 2026), gives every value with its source and a flag for missing or removed values. One wide CSV per indicator sits in a folder per goal, with a README each. The metadata is in `sdgs/indicators.csv`.
- **Atlas.** The [SDGs Atlas of Indonesia's 514 Districts](https://quarcs-lab.github.io/indonesia514/atlas/sdgs/) is live, in English and Bahasa Indonesia. It has a map, goal tiles, district profiles, a Compare tab with scatter plots, and a district SDG index for 2017 to 2024.
- **Sources.** BPS Web API district tables; the district tables of the 38 provincial Podes publications (Statistik Potensi Desa Provinsi 2024 and 2025), which BPS publishes as public PDFs on its website. These are district aggregates published by BPS, not aggregates we made from Podes microdata; we read them from the PDF tables and checked them against the printed totals; DJPK budget realisations; satellite data (PM2.5 from ACAG, forest from Hansen Global Forest Change via Google Earth Engine); rural access from Wahyuni et al. (2022).
- **Checks.** Every indicator has 514 rows per year. The validator runs on every pull request, and the build is reproducible from the source files.

## Goals and indicators available

Every goal has at least one indicator. Six goals (1, 2, 4, 5, 9 and 11) have series that cover 2017 to 2024, and they form the SDG index.

| Goal | Indicators (SDG indicator or proxy) | Years | In index |
| --- | --- | --- | --- |
| 1 No poverty | Poverty rate P0 (1.2.1), poverty gap P1, severity P2 | 2004–2026 | Yes |
| 2 Zero hunger | Prevalence of undernourishment (2.1.1) | 2017–2025 | Yes |
| 3 Health | Life expectancy, births outside a facility, first birth before 20, under-5 and infant mortality (3.2.1), smoking (3.a.1) | 2018–2026 | No |
| 4 Education | Mean and expected years of schooling | 2010–2026 | Yes |
| 5 Gender | Female/male schooling ratio, women in parliament (5.5.1), gender inequality index, labour force participation ratio | 2010–2025 | Yes |
| 6 Water and sanitation | Drinking water (6.1.1), sanitation (6.2.1), handwashing, villages with water pollution | 2018–2025 | No |
| 7 Energy | Electricity (7.1.1), villages cooking with clean fuel (7.1.2) | 2021–2025 | No |
| 8 Decent work | Growth of real GRDP per capita (8.1.1), unemployment (8.5.2) | 2017–2025 | No |
| 9 Industry and infrastructure | Rural access index (9.1.1), manufacturing share (9.2.1), villages with 4G (9.c.1) | 2014–2025 | Yes |
| 10 Inequality | Gini ratio | 2010–2026 | No |
| 11 Cities | Adequate housing (11.1.1), PM2.5 (11.6.2), villages with air or any pollution, villages with waste collection (11.6.1) | 1998–2025 | Yes |
| 12 Consumption | Villages with waste processing or recycling (12.5.1) | 2024–2025 | No |
| 13 Climate | Villages hit by a natural disaster, villages with an early warning system | 2024–2025 | No |
| 14 Life below water | Villages dumping waste into rivers, the sea or drains | 2024 | No |
| 15 Life on land | Primary forest (15.1.1), tree cover | 2000–2025 | No |
| 16 Peace and institutions | Villages with crime, with a murder (16.1.1), with a mass fight | 2024–2025 | No |
| 17 Partnerships | Own-source revenue (PAD) share (17.1), regional tax share (17.1.2) | 2015–2024 | No |

The years are the span over all indicators of a goal; single indicators can be shorter. Goals outside the index are shown in the atlas with their values, but without a goal score.

## Limitations

The main limits are thin coverage for Goals 12 to 17, short time series, and many proxies instead of the official SDG indicators.

- **The index covers only 6 of 17 goals.** It needs every scored goal to have data for 2017 to 2024. The other 11 goals are mapped but not scored.
- **Short series.** The Podes indicators exist only for 2024 and 2025; some have 2024 only (waste collection, waste to water, crime, murder). Some BPS tables have one year only (under-5 and infant mortality 2025, smoking 2024, handwashing 2018).
- **Proxies.** Podes indicators count villages, not people or tonnes (for example, villages with recycling instead of the recycling rate). Goal 17 uses district budget shares for national indicators. Tree cover includes plantations. PM2.5 is a district area mean, not population weighted.
- **Gaps.** No PAD or tax values for the 6 areas of DKI Jakarta, which have no budget of their own. The Gini ratio has no district table for Aceh and Gorontalo. Crime is reported by village heads and is undercounted in remote areas.
- **Breaks in the series.** PAD is higher in 2017 in both DJPK and BPS. The Podes recycling question is wider in 2025 ("waste/wastewater" instead of "waste"). The 2025 Podes count missed some villages in Papua for security reasons.
- **On hold.** Mangrove extent (14.2) waits for Earth Engine quota; East and North Kalimantan are still missing. District aggregates from our own Susenas microdata are on hold until the BPS agreement is checked. Internet use (17.8.1) and birth registration (16.9.1) have no published district tables for all provinces.

## Proposed next steps

I propose to deepen the data before the data freeze on 15 March 2027, then bring the SDGs into the GeoExplorer for the April release.

1. **Team review of the proxies and the atlas.** Agree which indicators are good enough to keep, and which need a better source.
2. **Widen the index.** Test a shorter window (for example 2021 to 2025) that could add Goals 6, 7 and 8, and agree on the rule as a team.
3. **Mangrove extent (14.2).** Finish the Earth Engine export after the quota resets on 1 January 2027, and check the newer Global Mangrove Watch v4.1.
4. **Coordinate with the other streams.** Population-weighted PM2.5 with the air pollution stream; forest and land cover with the land cover stream.
5. **New data years.** Add the next Podes edition and the 2026 BPS district tables when they are published.
6. **Decide on Susenas aggregates.** If the BPS agreement allows it, they would give longer series for Goals 6 and 7 and new indicators such as birth registration (16.9.1).
7. **Products.** Build the SDG coverage matrix, the SDGs tab of the GeoExplorer (v1, April 2027) and an SDGs notebook.
