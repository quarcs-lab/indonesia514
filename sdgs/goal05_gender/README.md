# Goal 5: Gender equality

A district gender gap indicator for Goal 5 (*achieve gender equality and empower all women and girls*): the ratio of women's to men's mean years of schooling. The format, flags and the long file shared by all goals are described in [`sdgs/README.md`](../README.md).

## Files in this folder

| File | Content |
| --- | --- |
| `gender_schooling_ratio.csv` | Ratio of female to male mean years of schooling in wide format: 514 rows, identifier columns, then `rlsratio_2010` … `rlsratio_2025` (no values in 2016) |

The same values, with flags, are in the long file [`sdgs/sdgs.csv`](../sdgs.csv) (indicator `gender_schooling_ratio`).

## Indicators

| Code | Indicator | Unit | SDG code | Years |
| --- | --- | --- | --- | --- |
| `gender_schooling_ratio` | Mean years of schooling of women / mean years of schooling of men, population aged 25 and over. *Rasio rata-rata lama sekolah perempuan terhadap laki-laki* | ratio | none (supporting) | 2010–2025, without 2016 |

1 means parity, and below 1 means women have had less schooling than men. The ratio is built like the parity indices of SDG 4.5.1, which officially belong to Goal 4. Here it is used as a measure of the gender gap. Goal 5 has no global indicator for this.

## Source

* **BPS Web API** (https://webapi.bps.go.id/), domain 0000, variable 459, *Rata-rata Lama Sekolah (RLS) menurut Jenis Kelamin*, a component of the Gender Development Index (*Indeks Pembangunan Gender*, IPG), listed under the subject *Tujuan Pembangunan Berkelanjutan Edisi I*. Downloaded by the maintainers on 12 December 2026 (file `ipm_komponen_kabkota_api.csv`).
* **Licence:** BPS terms of use. Cite BPS when you use these data.

## Coverage

* **Years:** 2010–2025. BPS publishes 2016 for provinces only (BPS note: *Tahun 2016 hanya level provinsi*), so 2016 has flag `not_in_source` for all districts.
* **Districts:** 514 from 2014 (except 2016). Earlier, districts not yet formed have no value.

## Processing

[`scripts/sdgs/build_sdgs.py`](../../scripts/sdgs/build_sdgs.py) (function `ipm_components`):

1. Matches the old Papua codes (91xx, 94xx) through `districtID_old`, as for Goal 4.
2. Ratio = female mean years of schooling / male mean years of schooling.
3. **Removed (flag `implausible_removed`), 11 district-years:** a value of 0.00 for women is an empty cell, not a measurement. These are North Nias, West Nias, Cirebon, Maybrat and Tambrauw in 2010, and South Manokwari and Pegunungan Arfak in 2010–2012. In 10 of the 11 the value for men is missing too, because the district was not yet formed. Cirebon 2010 has 6.36 years for men.

## Values

The median ratio rose from 0.87 (2010) to 0.94 (2025). The lowest ratios are in the Papua highlands, for example 0.46 in 2025. In 45 districts the ratio is above 1 in some years, mostly cities in West Sumatra and districts in North Sulawesi and Gorontalo; the highest is 1.20.

## In the atlas

In the [SDG atlas](../../atlas/sdgs/README.md) the score stops at parity: a ratio of 1 scores 100, and so does a ratio above 1. Being further above parity is not counted as better. The worst bound is the 2.5th percentile, as for other indicators.

## How to use

```python
import pandas as pd

URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/main"
r = pd.read_csv(f"{URL}/sdgs/goal05_gender/gender_schooling_ratio.csv")
r[["districtID", "district", "rlsratio_2010", "rlsratio_2025"]].describe()
```
