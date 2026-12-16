# Cara menghitung indeks TPB/SDGs kabupaten/kota

*English: [`METHODOLOGY.md`](METHODOLOGY.md)*

[Atlas SDGs](../atlas/sdgs/README.md) memberi setiap kabupaten/kota tiga jenis skor 0–100: skor tiap indikator, skor tiap goal, dan **indeks TPB** secara keseluruhan. Halaman ini menjelaskan cara menghitungnya, indikator mana yang dihitung dan mengapa, serta hubungannya dengan SDG Index SDSN dan atlas SDGs Bolivia. Kodenya ada di [`scripts/sdgs/build_atlas.py`](../scripts/sdgs/build_atlas.py); datanya [`sdgs.csv.gz`](sdgs.csv.gz) dan [`indicators.csv`](indicators.csv).

**Indeks ini masih sementara.** Saat ini mencakup 6 dari 17 goal (Goal 1, 2, 4, 5, 9 dan 11) dengan 10 indikator, untuk 2017–2024. Indeks ini belum menggambarkan TPB secara utuh.

## Ringkas

1. Setiap indikator diubah ke skala 0–100: **0** = kinerja kab/kota terburuk, **100** = terbaik. Batasnya persentil ke-2,5 dan ke-97,5 dari semua kab/kota dan semua tahun indikator tersebut.
2. **Skor goal** = rata-rata sederhana skor indikator dalam goal itu.
3. **Indeks TPB** = rata-rata sederhana skor goal, untuk tahun ketika semua goal dalam indeks punya skor.

Semua indikator dalam satu goal berbobot sama, dan semua goal berbobot sama dalam indeks.

## Langkah 1: skor indikator

Untuk indikator *k*, kab/kota *i* dan tahun *t*, dengan nilai $x_{ikt}$:

$$
s_{ikt} = 100 \times \frac{x_{ikt} - \text{terburuk}_k}{\text{terbaik}_k - \text{terburuk}_k}, \quad \text{dipotong ke 0 dan 100}
$$

* **Batas.** $P_{2,5}$ dan $P_{97,5}$ adalah persentil ke-2,5 dan ke-97,5 dari semua nilai indikator (514 kab/kota, semua tahun yang tersedia). Untuk indikator yang makin tinggi makin baik, terbaik $= P_{97,5}$ dan terburuk $= P_{2,5}$; untuk yang makin rendah makin baik (misalnya kemiskinan), terbaik $= P_{2,5}$ dan terburuk $= P_{97,5}$. Arahnya ada di kolom `direction` pada `indicators.csv`.
* **Pemotongan.** Sekitar 2,5% nilai berada di luar setiap batas; nilai itu mendapat skor 0 atau 100. Dengan persentil, beberapa kab/kota ekstrem tidak menentukan skala.
* **Satu set batas untuk semua tahun.** Batasnya tidak berubah dari tahun ke tahun, sehingga skor bisa dibandingkan antar-tahun: skor yang naik berarti nilai kab/kota itu membaik, bukan karena kab/kota lain memburuk.
* **Nilai terbaik tetap.** Untuk rasio rata-rata lama sekolah perempuan terhadap laki-laki, nilai terbaik adalah kesetaraan (1), bukan persentil ke-97,5; rasio 1 atau lebih mendapat skor 100 (`BEST_FIXED` di skrip).

Batas yang dipakai sekarang (dibulatkan; juga tercantum di catatan atlas):

| Goal | Indikator | SDG | Tahun | Terbaik (skor 100) | Terburuk (skor 0) |
| --- | --- | --- | --- | --- | --- |
| 1 | Persentase penduduk miskin P0 (%) | 1.2.1 | 2004–2026 | 3,39 | 37,38 |
| 1 | Indeks kedalaman kemiskinan P1 | target 1.2 | 2004–2026 | 0,37 | 8,86 |
| 1 | Indeks keparahan kemiskinan P2 | target 1.2 | 2004–2026 | 0,06 | 3,12 |
| 2 | Prevalensi ketidakcukupan konsumsi pangan (%) | 2.1.1 | 2017–2025 | 1,96 | 40,87 |
| 4 | Rata-rata lama sekolah, umur 25+ | pendukung | 2010–2026 | 11,48 | 4,34 |
| 4 | Harapan lama sekolah, umur 7 | target 4.1 | 2010–2026 | 15,42 | 9,78 |
| 5 | Rasio rata-rata lama sekolah perempuan/laki-laki | pendukung | 2010–2025 | 1,00 (setara) | 0,61 |
| 5 | Perempuan di DPRD kab/kota (%) | 5.5.1(b) | 2010–2025 | 33,33 | 0,00 |
| 9 | Porsi industri pengolahan dalam PDRB (%) | 9.2.1 | 2015–2025 | 56,67 | 0,28 |
| 11 | Rata-rata tahunan PM2.5, tertimbang penduduk (µg/m³) | 11.6.2 | 1998–2024 | 6,56 | 33,39 |

## Langkah 2: skor goal

$$
G_{igt} = \frac{1}{n} \sum_{k \in g} s_{ikt}
$$

yaitu rata-rata skor dari *n* indikator goal *g* yang punya nilai untuk kab/kota *i* pada tahun *t*. Jika satu indikator dalam goal kosong, skor goal adalah rata-rata indikator lainnya; jika semuanya kosong, kab/kota itu tidak punya skor goal pada tahun tersebut.

## Langkah 3: indeks TPB

$$
\text{Indeks}_{it} = \frac{1}{6} \sum_{g} G_{igt}, \qquad g \in \{1, 2, 4, 5, 9, 11\}
$$

Indeks hanya dihitung untuk tahun ketika semua goal di dalamnya punya skor (sekarang **2017–2024**: ketidakcukupan pangan mulai 2017 dan PM2.5 berakhir 2024). Kab/kota yang tidak punya skor di salah satu goal **tidak punya indeks** pada tahun itu; ia tidak diberi rata-rata dari goal lainnya. Pada 2017–2022 ada 24–27 kab/kota tanpa indeks, hampir semuanya di provinsi-provinsi Papua, karena BPS tidak punya porsi industri pengolahan (Goal 9) untuk mereka sebelum 2023. Sejak 2023 semua 514 kab/kota punya indeks.

## Contoh hitungan: Kota Yogyakarta, 2024

| Goal | Indikator | Nilai | Skor | Skor goal |
| --- | --- | --- | --- | --- |
| 1 | Kemiskinan P0 | 6,26% | 100 × (6,26 − 37,38) / (3,39 − 37,38) = **91,6** | |
| 1 | Kemiskinan P1 | 0,76 | 95,4 | |
| 1 | Kemiskinan P2 | 0,14 | 97,4 | (91,6 + 95,4 + 97,4) / 3 = **94,8** |
| 2 | Ketidakcukupan pangan | 10,35% | 78,4 | **78,4** |
| 4 | Rata-rata lama sekolah | 12,12 | 100 (di atas batas, dipotong) | |
| 4 | Harapan lama sekolah | 17,66 | 100 (dipotong) | **100,0** |
| 5 | Rasio lama sekolah P/L | 0,973 | 93,2 | |
| 5 | Perempuan di DPRD | 12,5% | 37,5 | **65,3** |
| 9 | Porsi industri pengolahan | 11,5% | 19,9 | **19,9** |
| 11 | PM2.5 tertimbang penduduk | 15,39 µg/m³ | 67,1 | **67,1** |
| | | | **Indeks TPB** | (94,8 + 78,4 + 100 + 65,3 + 19,9 + 67,1) / 6 = **70,9** |

## Indikator yang dihitung

Atlas menampilkan 49 indikator untuk ke-17 goal, tetapi hanya 10 yang dihitung dalam skor goal dan indeks. Ke-39 lainnya tetap tampil dengan skor 0–100-nya sendiri, tetapi tidak dihitung dalam skor goal dan indeks (`NOT_IN_INDEX` di skrip, masing-masing dengan alasannya). Sebuah indikator tidak dihitung bila memasukkannya membuat indeks kurang bisa dibandingkan atau kurang adil:

* **Tahunnya terlalu sedikit.** Jika dihitung, indeks hanya bisa dibuat untuk tahun-tahun indikator itu tersedia: stunting (2021–2024), umur harapan hidup (2020–2026), air minum, sanitasi, hunian layak (2020–2025), listrik dan pertumbuhan PDRB per kapita (2021–2025), indeks ketimpangan gender dan rasio TPAK (2018–2025), dan lainnya. Hanya satu atau dua tahun: ke-13 indikator Podes, kematian balita dan bayi (SUPAS 2025), merokok dan cuci tangan. Indeks Akses Perdesaan (2014, 2018–2020) akan membuat skor Goal 9 melompat antara 2020 dan 2021.
* **Ada kab/kota yang kosong.** Jika dihitung, kab/kota ini tidak punya indeks sama sekali: rasio Gini (tidak ada untuk Aceh dan Gorontalo, 29 kab/kota), porsi PAD, pajak daerah dan belanja layanan dasar (enam wilayah DKI Jakarta tidak punya APBD sendiri), perubahan mangrove (hanya kab/kota dengan mangrove minimal 1 km² pada 2000).
* **Bukan ukuran kinerja.** Luas mangrove bergantung pada garis pantai. Hutan primer dan tutupan pohon terutama bergantung pada geografi dan lebih luas di kab/kota terpencil dan miskin (korelasi peringkat dengan kemiskinan +0,30 sampai +0,37); pengangguran terbuka lebih rendah di kab/kota miskin dan agraris yang kerjanya banyak informal (−0,34). Jika dihitung, kab/kota miskin justru terangkat dalam indeks.
* **Diganti.** PM2.5 rata-rata wilayah diganti oleh PM2.5 tertimbang penduduk, sesuai definisi SDG 11.6.2.

Indikator baru awalnya ditampilkan tanpa skor goal. Indikator itu baru masuk indeks setelah tahun dan cakupan kab/kotanya cukup lengkap, dan perubahannya dicatat di [`CHANGELOG.md`](../CHANGELOG.md) beserta dampaknya pada peringkat.

## Hubungan dengan SDG Index SDSN dan atlas Bolivia

Metode ini mengikuti logika **SDG Index SDSN** (Sachs dkk., *Sustainable Development Report*; metodologi di Lafortune dkk. 2018), yang juga dipakai **Atlas municipal de los ODS en Bolivia 2020** (Andersen, Canelas, Gonzales dan Peñaranda 2020, SDSN Bolivia): penskalaan linear 0–100, persentil ke-2,5 sebagai batas bawah, dan rata-rata berbobot sama di dalam goal dan antar-goal. Metode ini **bukan salinan** atlas Bolivia. Kodenya ditulis untuk repositori ini, dan [DS4Bolivia](https://github.com/quarcs-lab/ds4bolivia), template Indonesia514, tidak menghitung indeks: DS4Bolivia memakai indeks Bolivia yang sudah terbit (IMDS) sebagai data. Desain atlasnya (ubin goal, skor 0–100 dan tema gelap) memang mengikuti atlas Bolivia.

| | SDG Index SDSN / atlas Bolivia 2020 | Indonesia514 |
| --- | --- | --- |
| Unit | Negara / 339 munisipalitas | 514 kab/kota |
| Tahun | Satu potret (Bolivia: data 2012–2019, satu tahun per indikator) | Panel 2017–2024, bisa dibandingkan antar-tahun |
| Skor 0 (terburuk) | Persentil ke-2,5 antar-unit | Persentil ke-2,5 dari semua kab/kota **dan tahun** |
| Skor 100 (terbaik) | Target SDG bila ada (misalnya 0% kemiskinan energi ekstrem, 100% persalinan di faskes), jika tidak ada rata-rata 5 unit terbaik atau penilaian ahli, ditetapkan dan dijelaskan per indikator | Persentil ke-97,5 dari semua kab/kota dan tahun; kesetaraan (1) untuk rasio gender |
| Arti skor 100 | Target tercapai | Kab/kota termasuk yang terbaik di Indonesia (bukan berarti target 2030 tercapai) |
| Skor goal | Rata-rata sederhana skor indikator | Sama |
| Indeks | Menggabungkan skor goal dengan bobot sama (Bolivia: 15 goal, 62 indikator) | Rata-rata sederhana skor goal (6 goal, 10 indikator) |
| Goal kosong | — | Kab/kota itu tidak punya indeks pada tahun tersebut |
| Dasbor lampu lalu lintas | Ada: merah/oranye/kuning/hijau dari ambang per indikator, warna goal dari dua indikator terburuk | Tidak ada: peta nilai atau skor dalam kelas kuantil |

### Mengapa berbeda

* **Batas atas (100).** Tim Bolivia menetapkan nilai terbaik untuk setiap 62 indikatornya satu per satu: target SDG bila ada, jika tidak ada rata-rata lima munisipalitas terbaik atau penilaian ahli, masing-masing dengan alasannya (Tabel 17 atlas tersebut). Indonesia514 belum punya daftar seperti itu yang disepakati, dan beberapa indikatornya tidak punya target tingkat kab/kota sama sekali (porsi industri pengolahan, lama sekolah). Persentil ke-97,5 adalah satu aturan untuk semua indikator yang tidak memerlukan penilaian, sehingga dipakai sebagai pilihan sementara. Apakah perlu beralih ke batas berbasis target masih menjadi pertanyaan terbuka bagi tim proyek.
* **Batas digabung antar-tahun.** Atlas Bolivia adalah satu potret (satu tahun per indikator). Indonesia514 mengikuti kab/kota dari 2017 sampai 2024, sehingga batasnya harus sama di setiap tahun; jika tidak, skor bisa naik hanya karena kab/kota lain memburuk. Karena itu batas diambil dari semua kab/kota dan tahun sekaligus.
* **Tanpa lampu lalu lintas.** Warna di atlas Bolivia memerlukan dua ambang per indikator (hijau dan merah), yang juga ditetapkan dari target atau penilaian ahli. Atlas ini memakai peta kuantil sampai ambang seperti itu disepakati.
* **Tanpa indeks bila ada goal yang kosong.** Rata-rata dari goal yang lebih sedikit tidak bisa dibandingkan dengan kab/kota lain, sehingga kab/kota itu tidak diberi indeks pada tahun tersebut.
* **Lebih sedikit goal dan indikator.** Hanya indikator dengan tahun dan cakupan kab/kota yang cukup yang dihitung (lihat di atas).

### Seberapa besar pengaruh pilihan ini

Sebagai uji, indeks 2024 dihitung ulang dengan cara Bolivia: nilai terbaik = target SDG bila ada (0 untuk kemiskinan P0, P1, P2 dan ketidakcukupan pangan, "tidak ada yang tertinggal" seperti di atlas Bolivia; 50% perempuan di DPRD; kesetaraan 1 untuk rasio lama sekolah; 5 µg/m³ untuk PM2.5, pedoman WHO 2021), jika tidak ada target maka rata-rata lima kab/kota terbaik (lama sekolah, porsi industri pengolahan); nilai terburuk = persentil ke-2,5 tahun 2024. Target-target ini dipilih hanya untuk uji ini.

| 2024 | Sekarang (persentil) | Cara Bolivia (target) |
| --- | --- | --- |
| Median indeks TPB | 62,6 | 54,2 |
| Kota Yogyakarta | 70,9 | 65,6 |
| Korelasi peringkat keduanya | | 0,982 |
| Median perubahan peringkat | | 15 peringkat (8% kab/kota bergeser 50 peringkat atau lebih) |
| Lima teratas | Balikpapan, Kediri, Batam, Bintan, Bontang | lima yang sama, urutannya lain |

Dengan target, skornya lebih rendah, karena 100 berarti target tercapai dan banyak kab/kota masih jauh darinya (misalnya kemiskinan 0%). Peringkatnya hampir tidak berubah. Pilihan ini penting untuk pernyataan seperti "kab/kota X sudah setengah jalan menuju target", bukan untuk menentukan kab/kota mana yang unggul atau tertinggal.

## Keterbatasan

* **Goal masih sedikit.** Enam goal, kebanyakan dengan satu atau dua indikator. Peringkat sangat bergantung pada indikator ini: Goal 9 hanya berisi porsi industri pengolahan, sehingga kota industri dan sumber daya mendapat skor tinggi (Balikpapan, Kediri, Batam teratas pada 2024) dan kota jasa lebih rendah (Yogyakarta 19,9 di Goal 9).
* **Batas relatif.** Penambahan tahun atau edisi data baru bisa menggeser persentil sehingga skor tahun-tahun sebelumnya sedikit berubah. Peringkatnya hampir tidak berubah.
* **Skor menceng.** Sebagian besar kab/kota dekat dengan nilai terbaik, sehingga perbedaan di antara kab/kota berskor terendah, kebanyakan di Papua, lebih menonjol daripada di bagian atas.
* **Bobot sama** adalah konvensi, bukan penilaian bahwa setiap goal sama pentingnya.
* **Proksi.** Beberapa indikator adalah proksi atau indikator pendukung, bukan indikator SDG resmi (lihat kolom `sdg_indicator` dan `target` di `indicators.csv`).

## Menghitung ulang indeks

Kode ini menghitung ulang indeks dari berkas repositori (hanya pandas dan numpy) dan memberi nilai yang sama dengan atlas:

```python
import numpy as np
import pandas as pd

URL = "https://raw.githubusercontent.com/quarcs-lab/indonesia514/main/"
sdgs = pd.read_csv(URL + "sdgs/sdgs.csv.gz", usecols=["districtID", "year", "indicator", "value"])
meta = pd.read_csv(URL + "sdgs/indicators.csv").set_index("indicator")

# Sepuluh indikator dalam indeks, per goal
IN_INDEX = {1: ["poverty_p0", "poverty_p1", "poverty_p2"], 2: ["food_pou"],
            4: ["mean_schooling", "expected_schooling"],
            5: ["gender_schooling_ratio", "women_parliament"],
            9: ["manufacturing_share"], 11: ["air_pm25_popw"]}
BEST_FIXED = {"gender_schooling_ratio": 1.0}  # kesetaraan

scores = {}
for keys in IN_INDEX.values():
    for k in keys:
        wide = sdgs[sdgs.indicator == k].pivot(index="districtID", columns="year", values="value")
        lo, hi = np.nanpercentile(wide, 2.5), np.nanpercentile(wide, 97.5)  # semua kab/kota dan tahun
        hi = BEST_FIXED.get(k, hi)
        best, worst = (lo, hi) if meta.loc[k, "direction"] == "lower_better" else (hi, lo)
        scores[k] = (100 * (wide - worst) / (best - worst)).clip(0, 100)

year = 2024
goals = pd.DataFrame({g: pd.concat([scores[k][year] for k in keys], axis=1).mean(axis=1)
                      for g, keys in IN_INDEX.items()})
index = goals.mean(axis=1, skipna=False)  # tanpa indeks bila ada skor goal yang kosong
print(index.loc[3471].round(1))  # Kota Yogyakarta: 70.9
```

## Rujukan

* Andersen, L. E., Canelas, S., Gonzales, A., & Peñaranda, L. (2020). *Atlas municipal de los Objetivos de Desarrollo Sostenible en Bolivia 2020*. La Paz: Universidad Privada Boliviana dan SDSN Bolivia. https://atlas.sdsnbolivia.org (metodologi: bagian *Metodología para la construcción del Índice Municipal de Desarrollo Sostenible*, dan Tabel 17 untuk batas-batasnya).
* Lafortune, G., Fuller, G., Moreno, J., Schmidt-Traub, G., & Kroll, C. (2018). *SDG Index and Dashboards: Detailed Methodological Paper*. Bertelsmann Stiftung dan Sustainable Development Solutions Network.
* Sachs, J. D., Lafortune, G., Fuller, G., & Drumm, E. *Sustainable Development Report* (tahunan). SDSN. https://www.sdgindex.org
