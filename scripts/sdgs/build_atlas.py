"""Build the district SDG atlas (atlas/sdgs/index.html) from sdgs/sdgs.csv.gz.

Run from the repository root, after scripts/sdgs/build_sdgs.py:

    python scripts/sdgs/build_atlas.py

Inputs:
  sdgs/sdgs.csv.gz, sdgs/indicators.csv   the SDGs data (long, gzip) and indicator list
  gdp/gdp.csv                          district names (English and Indonesian)
  atlas/sdgs/template.html             page layout, style and code
  atlas/sdgs/map514.topo.json          simplified district boundaries (TopoJSON, 514 districts)
  atlas/sdgs/vendor/*.js               D3 v7 and topojson-client (ISC licence)

Output: atlas/sdgs/index.html, one self-contained file (no server or internet needed).

Scores (0-100), following the SDSN SDG Index and the SDG Atlas of Bolivia:
  * Each indicator is rescaled to 0-100, where 0 is the worst and 100 the best
    district performance. The bounds are the 2.5th and 97.5th percentiles of
    all district-years of that indicator, so scores are comparable over time
    and a few extreme values do not set the scale. Values beyond the bounds
    are capped at 0 or 100. An indicator in BEST_FIXED has a fixed best value
    instead of the upper percentile (the gender parity ratio: 1 = parity).
  * A goal score is the mean of the scores of its indicators in that year,
    leaving out the indicators in NOT_IN_INDEX (shown, but not scored).
  * The SDG index is the mean of the goal scores, for the years in which every
    goal in the atlas has a score. A district without a score in one of the
    goals has no index in that year.
"""

import json
import os
import sys
import warnings

import numpy as np
import pandas as pd

ATLAS = os.path.join("atlas", "sdgs")
LOWER_PCT, UPPER_PCT = 2.5, 97.5

# Official SDG colours and short names (English / Indonesian, TPB).
GOALS = [
    (1, "#E5243B", "No poverty", "Tanpa kemiskinan"),
    (2, "#DDA63A", "Zero hunger", "Tanpa kelaparan"),
    (3, "#4C9F38", "Good health and well-being", "Kehidupan sehat dan sejahtera"),
    (4, "#C5192D", "Quality education", "Pendidikan berkualitas"),
    (5, "#FF3A21", "Gender equality", "Kesetaraan gender"),
    (6, "#26BDE2", "Clean water and sanitation", "Air bersih dan sanitasi layak"),
    (7, "#FCC30B", "Affordable and clean energy", "Energi bersih dan terjangkau"),
    (8, "#A21942", "Decent work and economic growth", "Pekerjaan layak dan pertumbuhan ekonomi"),
    (9, "#FD6925", "Industry, innovation and infrastructure", "Industri, inovasi dan infrastruktur"),
    (10, "#DD1367", "Reduced inequalities", "Berkurangnya kesenjangan"),
    (11, "#FD9D24", "Sustainable cities and communities", "Kota dan permukiman berkelanjutan"),
    (12, "#BF8B2E", "Responsible consumption and production", "Konsumsi dan produksi bertanggung jawab"),
    (13, "#3F7E44", "Climate action", "Penanganan perubahan iklim"),
    (14, "#0A97D9", "Life below water", "Ekosistem lautan"),
    (15, "#56C02B", "Life on land", "Ekosistem daratan"),
    (16, "#00689D", "Peace, justice and strong institutions", "Perdamaian, keadilan dan kelembagaan tangguh"),
    (17, "#19486A", "Partnerships for the goals", "Kemitraan untuk mencapai tujuan"),
]

# Short labels for the selector and tables (the long names are in indicators.csv).
SHORT = {
    "poverty_p0": ("Poverty rate P0", "Kemiskinan P0"),
    "poverty_p1": ("Poverty gap P1", "Kedalaman kemiskinan P1"),
    "poverty_p2": ("Poverty severity P2", "Keparahan kemiskinan P2"),
    "food_pou": ("Undernourishment (PoU)", "Ketidakcukupan pangan (PoU)"),
    "stunting": ("Stunting among children under 5", "Balita stunting"),
    "life_expectancy": ("Life expectancy", "Umur harapan hidup"),
    "births_outside_facility": ("Births outside a health facility", "Persalinan di luar faskes"),
    "first_birth_before_20": ("First birth before age 20", "Melahirkan pertama < 20 th"),
    "under5_mortality": ("Under-five mortality (SUPAS)", "Kematian balita (SUPAS)"),
    "infant_mortality": ("Infant mortality (SUPAS)", "Kematian bayi (SUPAS)"),
    "smoking": ("Tobacco use, age 15+", "Merokok, umur 15+"),
    "health_insurance": ("Population with health insurance", "Penduduk yang memiliki jaminan kesehatan"),
    "mean_schooling": ("Mean years of schooling", "Rata-rata lama sekolah"),
    "expected_schooling": ("Expected years of schooling", "Harapan lama sekolah"),
    "gender_schooling_ratio": ("Schooling ratio female/male", "Rasio lama sekolah P/L"),
    "women_parliament": ("Women in the DPRD", "Perempuan di DPRD"),
    "gender_inequality_index": ("Gender inequality index (IKG)", "Indeks ketimpangan gender (IKG)"),
    "lfpr_ratio": ("Labour force participation ratio F/M", "Rasio TPAK P/L"),
    "gdp_pc_growth": ("GRDP per capita growth", "Pertumbuhan PDRB per kapita"),
    "unemployment": ("Open unemployment rate", "Tingkat pengangguran terbuka"),
    "rural_access": ("Rural access (RAI)", "Akses perdesaan (RAI)"),
    "manufacturing_share": ("Manufacturing share", "Porsi industri pengolahan"),
    "gini_ratio": ("Gini ratio", "Rasio Gini"),
    "drinking_water": ("Improved drinking water", "Air minum layak"),
    "sanitation": ("Improved sanitation", "Sanitasi layak"),
    "handwashing": ("Handwashing habit", "Kebiasaan cuci tangan"),
    "electricity": ("Electric lighting", "Penerangan listrik"),
    "adequate_housing": ("Adequate housing", "Hunian layak"),
    "air_pm25": ("PM2.5, area mean", "PM2.5, rata-rata wilayah"),
    "air_pm25_popw": ("PM2.5, population-weighted", "PM2.5, tertimbang penduduk"),
    "village_water_pollution": ("Villages with water pollution", "Desa dengan pencemaran air"),
    "village_clean_cooking": ("Villages cooking with clean fuel", "Desa memasak dengan bahan bakar bersih"),
    "clean_cooking": ("Households cooking with clean fuel", "Rumah tangga memasak dengan bahan bakar bersih"),
    "village_4g_signal": ("Villages with 4G/5G signal", "Desa dengan sinyal 4G/5G"),
    "village_air_pollution": ("Villages with air pollution", "Desa dengan pencemaran udara"),
    "village_pollution": ("Villages with any pollution", "Desa dengan pencemaran"),
    "village_natural_disaster": ("Villages hit by a natural disaster", "Desa yang mengalami bencana alam"),
    "village_early_warning": ("Villages with disaster early warning", "Desa dengan peringatan dini bencana"),
    "forest_primary": ("Primary forest (% of land)", "Hutan primer (% daratan)"),
    "tree_cover": ("Tree cover (% of land)", "Tutupan pohon (% daratan)"),
    "village_waste_collected": ("Villages with waste collection", "Desa dengan sampah diangkut"),
    "village_waste_recycling": ("Villages recycling waste", "Desa dengan daur ulang sampah"),
    "village_waste_to_water": ("Villages dumping waste into water", "Desa membuang sampah ke perairan"),
    "village_crime": ("Villages with crime", "Desa dengan kejahatan"),
    "village_murder": ("Villages with a murder", "Desa dengan pembunuhan"),
    "village_mass_fight": ("Villages with a mass fight", "Desa dengan perkelahian massal"),
    "pad_share": ("Own-source revenue (PAD) share", "Porsi PAD"),
    "local_tax_share": ("Regional tax share of revenue", "Porsi pajak daerah"),
    "internet_use": ("Population using the internet", "Penduduk yang menggunakan internet"),
    "essential_spending_share": ("Spending on education, health and social protection",
                                 "Belanja pendidikan, kesehatan dan perlindungan sosial"),
    "mangrove_area": ("Mangrove area", "Luas mangrove"),
    "mangrove_change": ("Mangrove change since 2000", "Perubahan mangrove sejak 2000"),
}
# Indicators shown in the atlas but left out of goal scores and the SDG index, because
# their years or districts are too sparse: counted, they would shift the goal score in
# the years they exist, or remove districts or years from the index.
NOT_IN_INDEX = {
    "rural_access": ("only 2014 and 2018-2020", "hanya 2014 dan 2018-2020"),
    "gdp_pc_growth": ("only 2021-2025: in the index it would cut the index to 2021-2024",
                      "hanya 2021-2025: di indeks, indeks tinggal 2021-2024"),
    "life_expectancy": ("only 2020-2026 (SP2020 Long Form): in the index it would cut the index to 2020-2024",
                        "hanya 2020-2026 (Long Form SP2020): di indeks, indeks tinggal 2020-2024"),
    "gini_ratio": ("no district values for Aceh and Gorontalo: counted, their 29 districts would have no index",
                   "tidak ada untuk Aceh dan Gorontalo: di indeks, 29 kab/kotanya tidak punya indeks"),
    "drinking_water": ("only 2020-2025: in the index it would cut the index to 2020-2024",
                       "hanya 2020-2025: di indeks, indeks tinggal 2020-2024"),
    "sanitation": ("only 2020-2025: in the index it would cut the index to 2020-2024",
                   "hanya 2020-2025: di indeks, indeks tinggal 2020-2024"),
    "electricity": ("only 2021-2025: in the index it would cut the index to 2021-2024",
                    "hanya 2021-2025: di indeks, indeks tinggal 2021-2024"),
    "clean_cooking": ("no value for 407 district-years (e.g. West Java 2017-2020, not in the publication): "
                      "counted, they would have no index",
                      "tidak ada nilai untuk 407 kab/kota-tahun (mis. Jawa Barat 2017-2020, tidak ada di publikasi): "
                      "di indeks, mereka tidak punya indeks"),
    "internet_use": ("no value for 137 district-years (e.g. Central Java 2017-2018, not in the publication): "
                     "counted, they would have no index",
                     "tidak ada nilai untuk 137 kab/kota-tahun (mis. Jawa Tengah 2017-2018, tidak ada di publikasi): "
                     "di indeks, mereka tidak punya indeks"),
    "health_insurance": ("no value for 1,079 district-years (e.g. Aceh 2017-2020, no district table of ownership "
                         "in the publication): counted, they would have no index",
                         "tidak ada nilai untuk 1.079 kab/kota-tahun (mis. Aceh 2017-2020, tidak ada tabel kepemilikan "
                         "per kab/kota di publikasi): di indeks, mereka tidak punya indeks"),
    "unemployment": ("lower in poorer, agrarian districts where most work is informal (rank correlation "
                     "with poverty P0 -0.34): counted, it would lift poor districts in the index",
                     "lebih rendah di kab/kota miskin dan agraris yang kerjanya banyak informal (korelasi "
                     "peringkat dengan P0 -0,34): di indeks, kab/kota miskin terangkat"),
    "under5_mortality": ("one year only (SUPAS 2025)", "hanya satu tahun (SUPAS 2025)"),
    "infant_mortality": ("one year only (SUPAS 2025)", "hanya satu tahun (SUPAS 2025)"),
    "smoking": ("one year only (2024)", "hanya satu tahun (2024)"),
    "handwashing": ("one year only (2018)", "hanya satu tahun (2018)"),
    "adequate_housing": ("only 2020-2025: in the index it would cut the index to 2020-2024",
                         "hanya 2020-2025: di indeks, indeks tinggal 2020-2024"),
    "gender_inequality_index": ("only 2018-2025: in the index it would cut the index to 2018-2024",
                                "hanya 2018-2025: di indeks, indeks tinggal 2018-2024"),
    "lfpr_ratio": ("only 2018-2025: in the index it would cut the index to 2018-2024",
                   "hanya 2018-2025: di indeks, indeks tinggal 2018-2024"),
    "births_outside_facility": ("only 2018-2024: in the index it would cut the index to 2018-2024",
                                "hanya 2018-2024: di indeks, indeks tinggal 2018-2024"),
    "first_birth_before_20": ("only 2018-2025: in the index it would cut the index to 2018-2024",
                              "hanya 2018-2025: di indeks, indeks tinggal 2018-2024"),
}
# Podes (village potential census) 2024 and its 2025 update: two years only.
NOT_IN_INDEX.update({k: ("only 2024 and 2025 (Podes)", "hanya 2024 dan 2025 (Podes)") for k in [
    "village_water_pollution", "village_clean_cooking", "village_4g_signal", "village_air_pollution",
    "village_pollution", "village_natural_disaster", "village_early_warning", "village_waste_recycling",
    "village_mass_fight"]})
NOT_IN_INDEX.update({k: ("one year only (Podes 2024)", "hanya satu tahun (Podes 2024)") for k in [
    "village_waste_collected", "village_waste_to_water", "village_crime", "village_murder"]})
# Goal 17: the six areas of DKI Jakarta have no budget of their own.
NOT_IN_INDEX.update({k: ("no value for the six areas of DKI Jakarta (no budget of their own): counted, "
                         "they would have no index",
                         "tidak ada untuk enam wilayah DKI Jakarta (tanpa APBD sendiri): di indeks, "
                         "wilayah itu tidak punya indeks")
                     for k in ["pad_share", "local_tax_share"]})
# Goal 1 spending: no DKI Jakarta values either, and no year 2019.
NOT_IN_INDEX["essential_spending_share"] = (
    "no value for the six areas of DKI Jakarta (no budget of their own) and no 2019: counted, those "
    "areas would have no index and 2019 no Goal 1 score",
    "tidak ada untuk enam wilayah DKI Jakarta (tanpa APBD sendiri) dan tahun 2019: di indeks, wilayah "
    "itu tidak punya indeks dan 2019 tidak punya skor Goal 1")
# Goal 11: the score uses the population-weighted PM2.5 (the SDG 11.6.2 definition).
NOT_IN_INDEX["air_pm25"] = (
    "replaced in the Goal 11 score by the population-weighted PM2.5, the SDG 11.6.2 definition",
    "diganti dalam skor Goal 11 oleh PM2.5 tertimbang penduduk, sesuai definisi SDG 11.6.2")
# Goal 2 stunting: only 2021-2024 (survey estimates).
NOT_IN_INDEX["stunting"] = (
    "only 2021-2024 (Kemenkes surveys): in the index it would cut the index to 2021-2024",
    "hanya 2021-2024 (survei Kemenkes): di indeks, indeks tinggal 2021-2024")
# Goal 14: mangroves grow only on some coasts, so inland districts have none.
NOT_IN_INDEX["mangrove_area"] = (
    "an area that depends on coastline and geography (0 for inland districts), not on performance",
    "luas yang bergantung pada garis pantai dan geografi (0 untuk kab/kota pedalaman), bukan kinerja")
NOT_IN_INDEX["mangrove_change"] = (
    "only districts with at least 1 km² of mangrove in 2000: counted, the other districts would have no index",
    "hanya kab/kota dengan mangrove minimal 1 km² pada 2000: di indeks, kab/kota lain tidak punya indeks")
# Goal 15: forest depends on geography first (cities and most of Java have almost none),
# and more forest goes with more poverty (rank correlation with P0 in 2023: +0.30 for
# primary forest, +0.37 for tree cover).
NOT_IN_INDEX.update({k: ("larger in remote, poorer districts (rank correlation with poverty P0 +0.30 to "
                         "+0.37) and near zero in cities: counted, it would lift poor districts in the index",
                         "lebih besar di kab/kota terpencil dan miskin (korelasi peringkat dengan P0 +0,30 "
                         "sampai +0,37) dan hampir nol di kota: di indeks, kab/kota miskin terangkat")
                     for k in ["forest_primary", "tree_cover"]})
# Why an indicator does not apply to some districts (flag not_applicable), shown in the map
# tooltip and legend. Indicators not listed show only "Not applicable".
NA_REASON = {
    "rural_access": ("city without rural population", "kota tanpa penduduk perdesaan"),
    "pad_share": ("DKI Jakarta area without a budget of its own", "wilayah DKI Jakarta tanpa APBD sendiri"),
    "local_tax_share": ("DKI Jakarta area without a budget of its own", "wilayah DKI Jakarta tanpa APBD sendiri"),
    "essential_spending_share": ("DKI Jakarta area without a budget of its own",
                                 "wilayah DKI Jakarta tanpa APBD sendiri"),
    "mangrove_change": ("less than 1 km² of mangrove in 2000", "mangrove kurang dari 1 km² pada 2000"),
}
# Indicators whose best value is fixed rather than the upper percentile: for the ratio of
# female to male schooling, parity (1) is the best; a ratio above 1 also scores 100.
BEST_FIXED = {"gender_schooling_ratio": 1.0, "lfpr_ratio": 1.0}
UNIT = {"percent": ("%", "%"), "percent_change": ("%", "%"), "index": ("index", "indeks"),
        "ug/m3": ("µg/m³", "µg/m³"), "years": ("years", "tahun"), "ratio": ("ratio", "rasio"),
        "per_1000_live_births": ("per 1,000 live births", "per 1.000 kelahiran hidup"),
        "km2": ("km²", "km²")}


def rnd(values, decimals):
    return [None if pd.isna(v) else round(float(v), decimals) for v in values]


def main():
    ids = pd.read_csv("gdp/gdp.csv", usecols=["districtID", "district", "district_bahasa", "province",
                                                "province_bahasa", "island", "island_bahasa"])
    ids = ids.sort_values("districtID").reset_index(drop=True)
    order = ids["districtID"].tolist()

    meta = pd.read_csv("sdgs/indicators.csv")
    long = pd.read_csv("sdgs/sdgs.csv.gz", usecols=["districtID", "year", "indicator", "value", "flag"],
                       keep_default_na=False, na_values=[""])
    missing = set(long["indicator"]) - set(SHORT)
    if missing:
        sys.exit(f"Add short labels to SHORT in build_atlas.py for: {sorted(missing)}")

    indicators, values, scores = [], {}, {}
    for _, m in meta.iterrows():
        part = long[long["indicator"] == m["indicator"]]
        wide = part.pivot(index="districtID", columns="year", values="value").reindex(order)
        wide = wide.dropna(axis=1, how="all")  # a year without any value (e.g. a series break) is left out
        v = wide.to_numpy(dtype=float)
        lo, hi = np.nanpercentile(v, LOWER_PCT), np.nanpercentile(v, UPPER_PCT)
        if m["indicator"] in BEST_FIXED:
            if m["direction"] != "higher_better":
                sys.exit(f"BEST_FIXED needs a higher_better indicator: {m['indicator']}")
            hi = BEST_FIXED[m["indicator"]]
        if m["direction"] == "lower_better":
            best, worst = lo, hi
        else:
            best, worst = hi, lo
        s = np.clip(100 * (v - worst) / (best - worst), 0, 100)
        decimals = 2
        indicators.append({
            "key": m["indicator"], "goal": int(m["goal"]), "target": "" if pd.isna(m["target"]) else str(m["target"]),
            "sdg": "" if pd.isna(m["sdg_indicator"]) else str(m["sdg_indicator"]),
            "label": {"en": m["name_en"], "id": m["name_id"]},
            "short": {"en": SHORT[m["indicator"]][0], "id": SHORT[m["indicator"]][1]},
            "naTip": ({"en": NA_REASON[m["indicator"]][0], "id": NA_REASON[m["indicator"]][1]}
                      if m["indicator"] in NA_REASON else None),
            "unit": {"en": UNIT[m["unit"]][0], "id": UNIT[m["unit"]][1]},
            "higherIsBetter": m["direction"] == "higher_better",
            "decimals": decimals,
            "source": {"name": m["source"], "url": m["source_url"]},
            "years": [int(y) for y in wide.columns],
            "best": round(float(best), 2), "worst": round(float(worst), 2),
            "bestFixed": m["indicator"] in BEST_FIXED,
            # Districts for which the indicator is not defined (flag not_applicable), by position.
            "inIndex": m["indicator"] not in NOT_IN_INDEX,
            "na": [order.index(d) for d in sorted(set(part.loc[part["flag"] == "not_applicable", "districtID"]))],
        })
        values[m["indicator"]] = {int(y): rnd(v[:, i], decimals) for i, y in enumerate(wide.columns)}
        scores[m["indicator"]] = {int(y): s[:, i] for i, y in enumerate(wide.columns)}

    # Goal scores: mean of the indicator scores of the goal, per year.
    goal_scores, goal_years = {}, {}
    for g in sorted({i["goal"] for i in indicators if i["inIndex"]}):
        keys = [i["key"] for i in indicators if i["goal"] == g and i["inIndex"]]
        years = sorted({y for k in keys for y in scores[k]})
        goal_scores[g] = {}
        for y in years:
            stack = np.vstack([scores[k][y] for k in keys if y in scores[k]])
            with warnings.catch_warnings():  # all-missing columns give NaN, as intended
                warnings.simplefilter("ignore", RuntimeWarning)
                goal_scores[g][y] = np.nanmean(stack, axis=0) if stack.shape[0] > 1 else stack[0]
        goal_years[g] = years
    # SDG index: mean of all goal scores, only in years where every goal has one.
    common = sorted(set.intersection(*[set(y) for y in goal_years.values()]))
    index = {y: np.mean(np.vstack([goal_scores[g][y] for g in goal_scores]), axis=0) for y in common}

    goals = []
    for n, color, en, id_ in GOALS:
        goals.append({"n": n, "color": color, "name": {"en": en, "id": id_},
                      "indicators": [i["key"] for i in indicators if i["goal"] == n],
                      "scored": [i["key"] for i in indicators if i["goal"] == n and i["inIndex"]],
                      "years": goal_years.get(n, [])})

    data = {
        "built": pd.Timestamp.today().strftime("%Y-%m-%d"),
        "ids": order,
        "districts": {
            "en": ids["district"].tolist(), "id": ids["district_bahasa"].tolist(),
            "provEn": ids["province"].tolist(), "provId": ids["province_bahasa"].tolist(),
            "islandEn": ids["island"].tolist(), "islandId": ids["island_bahasa"].tolist(),
        },
        "goals": goals,
        "indicators": indicators,
        "values": values,
        "scores": {k: {y: rnd(a, 1) for y, a in d.items()} for k, d in scores.items()},
        "goalScores": {g: {y: rnd(a, 1) for y, a in d.items()} for g, d in goal_scores.items()},
        "index": {y: rnd(a, 1) for y, a in index.items()},
        "indexYears": common,
        "bounds": {"lower_pct": LOWER_PCT, "upper_pct": UPPER_PCT},
    }

    template = open(os.path.join(ATLAS, "template.html"), encoding="utf-8").read()
    vendor = "\n".join(open(os.path.join(ATLAS, "vendor", f), encoding="utf-8").read()
                       for f in ["d3.v7.9.2.min.js", "topojson-client.v3.1.0.min.js"])
    topo = open(os.path.join(ATLAS, "map514.topo.json"), encoding="utf-8").read()
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
    for marker in ["/*__VENDOR__*/", "/*__DATA__*/", "/*__TOPO__*/"]:
        if template.count(marker) != 1:
            sys.exit(f"{marker} must appear once in template.html")
    html = (template.replace("/*__VENDOR__*/", vendor)
                    .replace("/*__DATA__*/", payload)
                    .replace("/*__TOPO__*/", topo))
    out = os.path.join(ATLAS, "index.html")
    open(out, "w", encoding="utf-8").write(html)
    print(f"{out}: {len(html) / 1e6:.2f} MB; {len(indicators)} indicators, goals "
          f"{sorted(goal_scores)}, SDG index {common[0]}-{common[-1]}")
    for i in indicators:
        print(f"  {i['key']}: best {i['best']}, worst {i['worst']} ({i['years'][0]}-{i['years'][-1]})")


if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
    main()
