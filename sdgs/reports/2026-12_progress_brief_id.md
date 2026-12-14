# Indonesia514 SDGs: laporan singkat perkembangan, Desember 2026

14 Desember 2026 · Rusli Abdulah (workstream SDGs) · PDF: [`2026-12_progress_brief_id.pdf`](2026-12_progress_brief_id.pdf) · English: [`2026-12_progress_brief_en.md`](2026-12_progress_brief_en.md)

## Apa yang sudah saya lakukan

Ke-17 goal SDGs sekarang punya data kabupaten/kota di Indonesia514: 44 indikator untuk 514 kab/kota, masuk ke `main` lewat 19 pull request (#13 sampai #32, 11–14 Desember 2026).

- **Lapisan data.** Satu file panjang, [`sdgs/sdgs.csv.gz`](https://github.com/quarcs-lab/indonesia514/tree/main/sdgs) (192.750 baris, 1998–2026), memuat setiap nilai beserta sumbernya dan flag untuk nilai yang kosong atau dihapus. Ada satu CSV lebar per indikator di folder per goal, masing-masing dengan README. Metadata ada di `sdgs/indicators.csv`.
- **Atlas.** [Atlas SDGs 514 Kabupaten/Kota Indonesia](https://quarcs-lab.github.io/indonesia514/atlas/sdgs/) sudah live, dalam bahasa Inggris dan Indonesia. Isinya peta, ubin goal, profil kab/kota, tab Compare dengan scatter plot, dan indeks SDGs kab/kota 2017–2024.
- **Sumber.** Tabel kab/kota BPS Web API; tabel kab/kota dari 38 publikasi Podes provinsi (Statistik Potensi Desa Provinsi 2024 dan 2025) yang diterbitkan BPS dalam bentuk PDF dan terbuka untuk publik di website BPS. Ini agregat kab/kota yang dipublikasikan BPS, bukan hasil agregasi mikrodata Podes oleh kami; angkanya dibaca dari tabel PDF dan dicek terhadap jumlah yang dicetak; realisasi APBD DJPK; data satelit (PM2.5 dari ACAG, hutan dari Hansen Global Forest Change lewat Google Earth Engine); akses perdesaan dari Wahyuni dkk. (2022).
- **Pengecekan.** Setiap indikator punya 514 baris per tahun. Validator berjalan di setiap pull request, dan build bisa diulang dari file sumber dengan hasil yang sama.

## Goals dan indikator yang sudah ada

Setiap goal punya minimal satu indikator. Enam goal (1, 2, 4, 5, 9 dan 11) punya deret 2017–2024, dan keenamnya membentuk indeks SDGs.

| Goal | Indikator (indikator SDG atau proksi) | Tahun | Masuk indeks |
| --- | --- | --- | --- |
| 1 Tanpa kemiskinan | Persentase penduduk miskin P0 (1.2.1), indeks kedalaman P1, indeks keparahan P2 | 2004–2026 | Ya |
| 2 Tanpa kelaparan | Prevalensi ketidakcukupan konsumsi pangan (2.1.1) | 2017–2025 | Ya |
| 3 Kesehatan | Umur harapan hidup, persalinan di luar fasilitas kesehatan, kelahiran pertama sebelum usia 20, kematian balita (3.2.1) dan bayi, merokok (3.a.1) | 2018–2026 | Tidak |
| 4 Pendidikan | Rata-rata lama sekolah dan harapan lama sekolah | 2010–2026 | Ya |
| 5 Kesetaraan gender | Rasio lama sekolah perempuan/laki-laki, perempuan di parlemen (5.5.1), indeks ketimpangan gender, rasio partisipasi angkatan kerja | 2010–2025 | Ya |
| 6 Air bersih dan sanitasi | Air minum (6.1.1), sanitasi (6.2.1), cuci tangan, desa dengan pencemaran air | 2018–2025 | Tidak |
| 7 Energi | Listrik (7.1.1), desa yang memasak dengan bahan bakar bersih (7.1.2) | 2021–2025 | Tidak |
| 8 Pekerjaan layak | Pertumbuhan PDRB riil per kapita (8.1.1), pengangguran terbuka (8.5.2) | 2017–2025 | Tidak |
| 9 Industri dan infrastruktur | Indeks akses perdesaan (9.1.1), porsi industri pengolahan (9.2.1), desa dengan sinyal 4G (9.c.1) | 2014–2025 | Ya |
| 10 Ketimpangan | Rasio Gini | 2010–2026 | Tidak |
| 11 Kota | Rumah layak huni (11.1.1), PM2.5 (11.6.2), desa dengan pencemaran udara atau pencemaran apa pun, desa dengan sampah diangkut (11.6.1) | 1998–2025 | Ya |
| 12 Konsumsi | Desa dengan pengolahan/daur ulang sampah (12.5.1) | 2024–2025 | Tidak |
| 13 Iklim | Desa yang mengalami bencana alam, desa dengan sistem peringatan dini | 2024–2025 | Tidak |
| 14 Ekosistem laut | Desa yang membuang sampah ke sungai, laut atau saluran | 2024 | Tidak |
| 15 Ekosistem darat | Hutan primer (15.1.1), tutupan pohon | 2000–2025 | Tidak |
| 16 Perdamaian dan kelembagaan | Desa dengan kejahatan, pembunuhan (16.1.1), perkelahian massal | 2024–2025 | Tidak |
| 17 Kemitraan | Porsi PAD (17.1), porsi pajak daerah (17.1.2) terhadap pendapatan daerah | 2015–2024 | Tidak |

Kolom tahun adalah rentang semua indikator dalam satu goal; satu indikator bisa lebih pendek. Goal yang tidak masuk indeks tetap tampil di atlas dengan nilainya, tetapi tanpa skor goal.

## Keterbatasan

Keterbatasan utama: cakupan Goal 12–17 masih tipis, deret waktunya pendek, dan banyak indikator berupa proksi, bukan indikator SDG resmi.

- **Indeks baru mencakup 6 dari 17 goal.** Setiap goal yang diberi skor harus punya data 2017–2024. Sebelas goal lainnya tampil di peta tetapi belum diberi skor.
- **Deret pendek.** Indikator Podes hanya ada untuk 2024 dan 2025; sebagian hanya 2024 (sampah diangkut, sampah ke air, kejahatan, pembunuhan). Beberapa tabel BPS hanya satu tahun (kematian balita dan bayi 2025, merokok 2024, cuci tangan 2018).
- **Proksi.** Indikator Podes menghitung desa, bukan penduduk atau ton (misalnya desa dengan kegiatan daur ulang, bukan tingkat daur ulang). Goal 17 memakai porsi anggaran kab/kota untuk indikator yang aslinya nasional. Tutupan pohon ikut menghitung perkebunan. PM2.5 adalah rata-rata wilayah, belum dibobot penduduk.
- **Data kosong.** Enam wilayah DKI Jakarta tidak punya nilai PAD dan pajak karena tidak punya APBD sendiri. Rasio Gini tidak punya tabel kab/kota untuk Aceh dan Gorontalo. Kejahatan dilaporkan oleh kepala desa, sehingga di daerah terpencil kemungkinan tercatat lebih rendah dari kenyataan.
- **Patahan deret.** PAD 2017 lebih tinggi, baik di data DJPK maupun BPS. Pertanyaan daur ulang di Podes 2025 lebih luas ("sampah/limbah", bukan hanya "sampah"). Podes 2025 tidak berhasil mendata sebagian desa di Papua karena alasan keamanan.
- **Ditunda.** Luas mangrove (14.2) menunggu kuota Earth Engine; Kalimantan Timur dan Utara belum ada. Agregat kab/kota dari mikrodata Susenas milik sendiri ditunda sampai perjanjian dengan BPS dicek. Penggunaan internet (17.8.1) dan akta kelahiran (16.9.1) belum punya tabel kab/kota yang terbit untuk semua provinsi.

## Usulan ke depan

Saya mengusulkan memperdalam data sebelum data freeze 15 Maret 2027, lalu membawa SDGs ke GeoExplorer untuk rilis April.

1. **Review proksi dan atlas bersama tim.** Sepakati indikator mana yang cukup baik untuk dipertahankan dan mana yang butuh sumber lebih baik.
2. **Perluas indeks.** Uji jendela waktu yang lebih pendek (misalnya 2021–2025) yang bisa menambah Goal 6, 7 dan 8, lalu sepakati aturannya bersama tim.
3. **Luas mangrove (14.2).** Selesaikan ekspor Earth Engine setelah kuota reset 1 Januari 2027, dan cek Global Mangrove Watch v4.1 yang lebih baru.
4. **Koordinasi dengan workstream lain.** PM2.5 berbobot penduduk dengan workstream polusi udara; hutan dan tutupan lahan dengan workstream land cover.
5. **Tahun data baru.** Tambahkan edisi Podes berikutnya dan tabel kab/kota BPS 2026 begitu terbit.
6. **Putuskan soal agregat Susenas.** Kalau perjanjian dengan BPS mengizinkan, agregat ini memberi deret lebih panjang untuk Goal 6 dan 7 serta indikator baru seperti akta kelahiran (16.9.1).
7. **Produk.** Susun matriks cakupan SDGs, tab SDGs di GeoExplorer (v1, April 2027), dan notebook SDGs.
