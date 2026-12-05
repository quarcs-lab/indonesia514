# Gross Regional Domestic Product (GRDP) per Capita / PDRB per Kapita in Constant 2010 Price

This folder contains district-level data for **Gross Regional Domestic Product (GRDP) per Capita**, also known in Indonesian as **PDRB per Kapita (Produk Domestik Regional Bruto per Kapita) Atas Dasar Harga Konstan 2010**.

## Indicator

* **Name:** GRDP per Capita
* **Unit:** Million IDR per Person
* **Definition:** Gross Regional Domestic Product divided by the total population of the district/city.
* **Coverage:** Annual district-level data for all Indonesian districts/cities.

## Data Notes

* **Years 2000–2015:** Data compiled from the Indonesia Regional Dataset developed by QuaRCS Lab.
* **Years 2016–2024:** Data compiled from official BPS (Statistics Indonesia) publications.
* **Year 2024:** Preliminary estimate (*Angka sementara*) where applicable according to BPS publications.
* Administrative boundary harmonization follows the district/city classification used in the dataset.
* **Number format:** values in `gdp_pc.csv` are plain numbers in million IDR with three decimals (e.g. `18.061` = IDR 18,061,000 per person). Earlier versions stored them as text with a comma (`"18,061"`).

## File

* `gdp_pc.csv`: Main GRDP per Capita dataset.

## Data Source

### 2000–2015

* Gunawan, A., Mendez, C., Santos-Marquez, F., Aginta, H., & Miranti, R. C. (2021).
  *Indonesia Regional Dataset – Data supplementary material for published papers of the QuaRCS lab (v1.0.0) [Data set].*
  Zenodo.
  https://doi.org/10.5281/zenodo.4427713

### 2016–2024

* BPS Statistics Indonesia (Badan Pusat Statistik).
  Regional Gross Domestic Product (GRDP/PDRB) publications and district-level statistical tables.
  https://www.bps.go.id

## Citation

If you use this dataset, please cite:

Gunawan, A., Mendez, C., Santos-Marquez, F., Aginta, H., & Miranti, R. C. (2021). *Indonesia Regional Dataset – Data supplementary material for published papers of the QuaRCS lab (v1.0.0) [Data set].* Zenodo. https://doi.org/10.5281/zenodo.4427713

and the corresponding BPS publications used for the 2016–2024 updates.
