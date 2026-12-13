# Goal 4: Quality education

District schooling indicators for Goal 4 (*ensure inclusive and equitable quality education and promote lifelong learning opportunities for all*). Both are components of the BPS Human Development Index (IPM, new method). The format, flags and the long file shared by all goals are described in [`sdgs/README.md`](../README.md).

## Files in this folder

| File | Content |
| --- | --- |
| `mean_schooling.csv` | Mean years of schooling in wide format: 514 rows, identifier columns, then `rls_2010` … `rls_2026` |
| `expected_schooling.csv` | Expected years of schooling in wide format: 514 rows, identifier columns, then `hls_2010` … `hls_2026` |

The same values, with flags, are in the long file [`sdgs/sdgs.csv.gz`](../sdgs.csv.gz).

## Indicators

| Code | Indicator | Unit | Target | Years |
| --- | --- | --- | --- | --- |
| `mean_schooling` | Mean years of schooling of the population aged 25 and over. *Rata-rata lama sekolah (RLS)* | years | none (supporting) | 2010–2026 |
| `expected_schooling` | Expected years of schooling of a child aged 7. *Harapan lama sekolah (HLS)* | years | 4.1 (supporting) | 2010–2026 |

Neither has a global SDG code. Higher is better for both.

## Source

* **BPS Web API** (https://webapi.bps.go.id/), domain 0000, listed by BPS under the subject *Tujuan Pembangunan Berkelanjutan Edisi I*: variable 415, *[Metode Baru] Rata-rata Lama Sekolah*, and variable 417, *[Metode Baru] Harapan Lama Sekolah*. Downloaded by the maintainers on 12 December 2026 (file `ipm_komponen_kabkota_api.csv`).
* **Licence:** BPS terms of use. Cite BPS when you use these data.

## Coverage

* **Years:** 2010–2026.
* **Districts:** 514 from 2014. Before that, districts not yet formed have no value (flag `not_in_source`): 30 in 2010 for mean schooling (20 for expected schooling), 17 in 2011 and 2012, and 3 in 2013.

## Processing

[`scripts/sdgs/build_sdgs.py`](../../scripts/sdgs/build_sdgs.py) (function `ipm_components`). Before 2022 the 26 Papua districts of the 2022 split have values only under their old codes (91xx, 94xx). These are matched through `districtID_old` in [`gdp/gdp.csv`](../../gdp/gdp.csv); where both codes carry a value, the values are identical. Values are kept as published.

Very low values in the Papua highlands are genuine and rise smoothly over time: for example, expected schooling in Nduga goes from 1.2 years (2010) to 4.8 years (2026).

## Relation to `mys/`

[`mys/mys.csv`](../../mys/mys.csv) (2010–2018, source not documented until now) holds the same BPS mean years of schooling, with two differences:

* Central Sumba and Southwest Sumba 2015 are swapped in `mys.csv`. BPS gives 5.12 and 6.29, and the BPS series of Central Sumba runs 5.10 → 5.12 → 5.21.
* `mys.csv` has 67 values for years before a district was formed (e.g. North Nias 2010) that BPS does not publish.

`mean_schooling` follows BPS and runs to 2026.

## How to use

```python
import pandas as pd

URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/main"
rls = pd.read_csv(f"{URL}/sdgs/goal04_education/mean_schooling.csv")
rls[["districtID", "district", "rls_2010", "rls_2026"]].describe()
```
