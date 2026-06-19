# TUGAS BESAR PEMROSESAN PARALEL 2026
## OPTIMALISASI EKSTRAKSI FITUR TF-IDF PADA ANALISIS TEKS SKALA BESAR MELALUI IMPLEMENTASI KOMPUTASI PARALEL BERBASIS MESSAGE PASSING INTERFACE

[![Python](https://img.shields.io/badge/Python-3.x-blue.svg)](https://www.python.org/)
[![MPI](https://img.shields.io/badge/MPI-mpi4py-orange.svg)](https://mpi4py.readthedocs.io/)
[![License](https://img.shields.io/badge/License-Academic-green.svg)](#lisensi)

Repositori ini berisi implementasi dan analisis komparatif performa algoritma **Term Frequency–Inverse Document Frequency (TF-IDF)** menggunakan arsitektur **serial** dan **komputasi paralel berbasis Message Passing Interface (MPI)** melalui pustaka `mpi4py` dengan pola **master-worker**. Proyek ini merupakan Tugas Besar mata kuliah Pemrosesan Paralel, Program Studi Teknik Informatika, Universitas Mataram, dan telah dikembangkan lebih lanjut menjadi artikel ilmiah yang dipresentasikan pada **SENIFORMA 2026 (Seminar Nasional Informatika Universitas Mataram)**.

---

## Daftar Isi

- [Abstrak](#-abstrak)
- [Anggota Kelompok](#-anggota-kelompok-1)
- [Tautan Output Akhir Tugas Besar](#-tautan-output-akhir-tugas-besar)
- [Latar Belakang](#-latar-belakang)
- [Metodologi Penelitian](#-metodologi-penelitian)
- [Struktur Berkas Repositori](#-struktur-berkas-repositori)
- [Hasil Pengujian & Grafik Performa](#-hasil-pengujian--grafik-performa-execution-time-vs-process)
- [Rekapitulasi Konfigurasi Optimal](#-rekapitulasi-konfigurasi-optimal)
- [Temuan Utama](#-temuan-utama)
- [Panduan Lengkap Menjalankan Program](#-panduan-lengkap-menjalankan-program)
- [Kesimpulan & Saran](#-kesimpulan--saran)
- [Ucapan Terima Kasih](#-ucapan-terima-kasih)

---

## Abstrak

Pertumbuhan data teks tidak terstruktur yang sangat pesat menuntut metode ekstraksi fitur yang cepat dan terukur. Namun, algoritma TF-IDF pada arsitektur serial menghadapi *bottleneck* eksekusi berurutan yang membatasi skalabilitasnya pada korpus berukuran besar. Penelitian ini merancang dan mengimplementasikan TF-IDF paralel berbasis **MPI** melalui `mpi4py` dengan pola *master-worker*, lalu membandingkan kinerjanya terhadap eksekusi serial untuk menemukan konfigurasi proses paling optimal pada berbagai skala data.

Pengujian dilakukan pada korpus berbasis data spam dengan lima ukuran dokumen (10.000–100.000) dan delapan konfigurasi proses **P ∈ {1, 2, 4, 6, 8, 12, 16, 24}**, masing-masing diulang lima kali untuk memperoleh rata-rata waktu eksekusi, *speedup*, dan efisiensi. Hasil menunjukkan bahwa konfigurasi dua proses secara konsisten kurang efektif—bahkan lebih lambat dibanding eksekusi serial pada tiga dari lima skala data—akibat beban komunikasi kamus *document frequency* yang tidak berkurang proporsional terhadap jumlah proses. Konfigurasi optimal bergeser seiring pertumbuhan data: dari **P=12** pada 10.000 dokumen (*speedup* tertinggi **2,60×**), ke **P=16** pada 25.000 dan 50.000 dokumen, hingga **P=24** pada 75.000 dan 100.000 dokumen (*speedup* stabil **1,73×–1,78×**). Efisiensi sistem menurun secara monoton, sejalan dengan **Hukum Amdahl**.

> **Kata kunci:** Komputasi Paralel; Message Passing Interface; Skalabilitas; TF-IDF.

---

## Anggota Kelompok 1

| No. | Nama Lengkap | NIM |
| :--- | :--- | :--- |
| 1 | Jauda Avaro Zufaru | F1D02410059 |
| 2 | M. Sagos | F1D02410070 |
| 3 | Muhammad Akbar | F1D02410075 |
| 4 | Rendy Wahyu Islami | F1D02410133 |
| 5 | Arya Desyahranie | F1D022114 |

**Program Studi Teknik Informatika, Universitas Mataram**
*Dosen Pengampu: Heri Wijayanto, S.T., M.T., Ph.D.*

---

## Tautan Output Akhir Tugas Besar

Seluruh berkas pendukung hasil pengerjaan Tugas Besar Pemrosesan Paralel TF-IDF dari Kelompok 1 dapat diakses melalui tautan Google Drive berikut:

| Berkas | Tautan |
| :--- | :--- |
| 📄 Artikel (*Paper*) Ilmiah | [Buka di Google Drive](https://drive.google.com/drive/folders/1ZYN23Y4wpE-0UZHbn9nTlRF-3_P9l6X2?usp=sharing) |
| 📘 Laporan Akhir Tugas Besar | [Buka di Google Drive](https://drive.google.com/drive/folders/1ksqNPF0FfDPYvzNtmlz8icfrvOMmexGi?usp=sharing) |
| 📊 Slide Presentasi (PowerPoint) | [Buka di Google Drive](https://drive.google.com/drive/folders/1wNna--Xk8n0rPqRaME0Jxju93tTAgawB?usp=sharing) |
| 🎬 Video Presentasi | [Buka di Google Drive](https://drive.google.com/drive/folders/1E0TZe4gLhHsff5AYCZrj1ihJz7mWj3QY?usp=sharing) |

---

## Latar Belakang

Pertumbuhan eksponensial data digital tidak terstruktur—mulai dari ulasan e-commerce, percakapan media sosial, hingga dokumen akademik—menuntut metode transformasi teks menjadi representasi numerik yang efisien. **TF-IDF** tetap menjadi metode pembobotan fitur yang andal karena kesederhanaan logikanya dan kemampuan interpretasinya, meskipun era saat ini didominasi model *deep learning* dan *transformer*.

Masalahnya, implementasi TF-IDF secara serial mengalami **kemacetan eksekusi berurutan (*serial bottleneck*)**: seluruh tahapan pemrosesan—pembacaan berkas, prapemrosesan teks, penghitungan frekuensi kata, hingga agregasi global—dieksekusi oleh satu inti pemrosesan secara linear. Pada dataset berskala besar, pendekatan ini menciptakan inefisiensi fatal terhadap skalabilitas sistem analitik, layaknya jam pasir yang tersumbat di bagian lehernya.

**Message Passing Interface (MPI)** hadir sebagai solusi dengan mendistribusikan beban komputasi ke berbagai unit pemrosesan secara simultan melalui pola **master-worker**: proses *root* (manajer) menyebarkan (*scatter*) potongan data ke seluruh *worker*, setiap *worker* menghitung TF lokal secara serentak, kemudian *root* mengumpulkan (*gather*) dan menyiarkan (*broadcast*) hasil agregat global. Pendekatan ini efektif, namun memperkenalkan *trade-off* baru berupa **overhead komunikasi jaringan**—fenomena yang dalam riset ini disebut sebagai **paradoks granularitas halus**: penambahan jumlah proses tidak selalu berbanding lurus dengan peningkatan kecepatan, karena pada titik tertentu biaya koordinasi antarproses justru melampaui waktu yang dihemat dari komputasi paralel itu sendiri.

### Tujuan Penelitian
1. Merancang dan mengimplementasikan algoritma TF-IDF secara utuh untuk representasi numerik dataset teks.
2. Mengintegrasikan pendekatan paralel berbasis MPI guna mengatasi kendala eksekusi berurutan.
3. Membandingkan performa empiris antara metode serial dan paralel (rasio *speedup* dan efisiensi).
4. Menganalisis skalabilitas sistem untuk menemukan konfigurasi proses optimal pada setiap skala data.

---

## 🔬 Metodologi Penelitian

### Konstruksi Matematis TF-IDF

**1. Term Frequency (TF)** — mengukur kepadatan lokal kata *t* dalam dokumen *d*:

```
TF(t, d) = f(t, d) / |d|
```
- `f(t, d)`: frekuensi kemunculan term *t* dalam dokumen *d*
- `|d|`: jumlah total token dalam dokumen *d*

**2. Inverse Document Frequency (IDF)** — metrik global yang meredam bobot kata umum:

```
IDF(t) = log10( |D| / DF(t) )
```
- `|D|`: jumlah total dokumen dalam dataset
- `DF(t)`: jumlah dokumen yang memuat term *t*

**3. Bobot Akhir TF-IDF:**

```
TF-IDF(t, d) = TF(t, d) × IDF(t)
```

### Arsitektur Paralelisasi MPI

Implementasi paralel memanfaatkan fungsi kolektif `mpi4py` (`scatter`, `gather`, `bcast`) dengan pola **master-worker**:

1. **Scatter** — proses *root* memecah korpus dokumen secara berimbang ke seluruh *worker*.
2. **Local Computation** — setiap *worker* menghitung frekuensi kata (TF) dan kamus *document frequency* lokal secara independen dan simultan.
3. **Gather** — *root* mengumpulkan seluruh kamus *document frequency* lokal untuk diagregasi menjadi nilai global.
4. **Broadcast** — *root* menghitung IDF global dan menyiarkannya kembali ke seluruh *worker* untuk finalisasi bobot TF-IDF secara serempak.

### Dataset & Prapemrosesan

- **Dataset:** korpus berbasis data identifikasi pesan spam (`spam.csv`), dipecah menjadi 5 variasi skala — **10.000, 25.000, 50.000, 75.000, dan 100.000 dokumen**.
- **Prapemrosesan** (ringan/*lightweight*, dilakukan lokal di tiap node):
  - *Case folding* (penyeragaman huruf menjadi *lowercase*)
  - Tokenisasi berbasis spasi (*whitespace tokenization*)
  - **Stopwords removal dan stemming tidak diaktifkan** secara sengaja, untuk mempertahankan beban komputasi yang representatif terhadap kondisi data riil.

### Skema Pengujian

- **Variasi proses:** P ∈ {1, 2, 4, 6, 8, 12, 16, 24}
- **Repetisi:** 5 kali per konfigurasi, diambil rata-rata
- **Metrik evaluasi:**
  | Metrik | Rumus | Keterangan |
  |---|---|---|
  | *Execution Time* | T₁ (serial), Tₚ (paralel) | Waktu eksekusi total |
  | *Speedup* | S(p) = T₁ / Tₚ | Rasio akselerasi terhadap serial |
  | *Efficiency* | E(p) = S(p) / p | Tingkat utilisasi tiap proses tambahan |

---

## Struktur Berkas Repositori

```
.
├── graphs/                     # Direktori gambar hasil plot visualisasi performa (.png)
├── benchmark_results.csv       # Log data mentah hasil pengukuran waktu eksekusi, speedup, dan efisiensi
├── benchmark.py                # Skrip otomatisasi pengujian performa serial vs paralel lintas skala & jumlah proses
├── generate_dataset.py         # Skrip pemecah korpus utama (spam.csv) menjadi berbagai skala data (10k–100k)
├── tfidf_serial.py             # Implementasi TF-IDF murni sekuensial (single-core)
├── tfidf_parallel.py           # Implementasi TF-IDF paralel menggunakan mpi4py (master-worker)
├── visualisasi.py              # Skrip berbasis matplotlib untuk menghasilkan grafik evaluasi kinerja
├── spam.csv                    # Dataset induk
└── README.md
```

---

## Hasil Pengujian & Grafik Performa (Execution Time vs Process)

Pengujian dilakukan pada dataset spam dengan 5 variasi ukuran dokumen (10.000–100.000) dan dieksekusi pada konfigurasi P ∈ {1, 2, 4, 6, 8, 12, 16, 24}.

### 1. Korpus 10.000 Dokumen
Konfigurasi optimal tercapai pada **P=12** dengan *speedup* tertinggi di seluruh eksperimen, yaitu **2,60×**. Konfigurasi 2 proses justru 13,5% lebih lambat dari serial. Penambahan proses ke P=24 menyebabkan *oversubscription*—setiap proses hanya menanggung ±417 dokumen, terlalu ringan untuk mengimbangi biaya koordinasi antarproses.

![Execution Time vs Process (10000 Dokumen)](graphs/dataset_10000.png)

### 2. Korpus 25.000 Dokumen
Sistem memasuki zona *plateau* (saturasi ringan). Konfigurasi optimal berada pada **P=16** dengan *speedup* **1,55×**. Selisih waktu antar-konfigurasi pada rentang P=8–P=24 sangat kecil (~7 ms), mengindikasikan skalabilitas yang mendekati batas untuk skala data ini.

![Execution Time vs Process (25000 Dokumen)](graphs/dataset_25000.png)

### 3. Korpus 50.000 Dokumen
Kurva merepresentasikan manifestasi **Hukum Amdahl** secara jelas: laju penurunan waktu eksekusi semakin landai dengan titik optimal di **P=16** (*speedup* **1,73×**). Sedikit kenaikan waktu di P=24 mengindikasikan titik jenuh mulai terbentuk.

![Execution Time vs Process (50000 Dokumen)](graphs/dataset_50000.png)

### 4. Korpus 75.000 Dokumen
Kurva terus menurun secara monoton tanpa tanda saturasi hingga konfigurasi akhir. Konfigurasi 2 proses berada tepat di titik impas (*break-even*) dengan serial. Titik optimal berada di **P=24** (*speedup* **1,78×**).

![Execution Time vs Process (75000 Dokumen)](graphs/dataset_75000.png)

### 5. Korpus 100.000 Dokumen
Performa serial meningkat tajam pada skala data tertinggi. Arsitektur paralel MPI memangkas waktu secara konsisten tanpa tanda *leveling off* hingga P=24, dengan konfigurasi terbaik pada **P=24** (*speedup* **1,76×**)—mengindikasikan potensi keuntungan tambahan pada konfigurasi proses yang lebih tinggi.

![Execution Time vs Process (100000 Dokumen)](graphs/dataset_100000.png)

### Perbandingan Lintas Skala Data

![Perbandingan Lintas Skala Data](graphs/summary_all.png)

Garis serial menunjukkan pertumbuhan waktu paling curam dan hampir linear terhadap ukuran data, sementara garis konfigurasi 2 proses bergerak sejajar (bahkan kadang melampaui) garis serial—menunjukkan inefisiensinya secara sistematis. Mulai P=4 ke atas, seluruh konfigurasi paralel konsisten berada di bawah garis serial dengan jarak yang semakin melebar seiring bertambahnya volume data.

---

## Rekapitulasi Konfigurasi Optimal

| Ukuran Dataset | Konfigurasi Optimal | Waktu Eksekusi (s) | Speedup | Efisiensi |
| :--- | :---: | :---: | :---: | :---: |
| 10.000 dokumen | **12 Proses** | 0,065 | **2,60×** | 0,2163 |
| 25.000 dokumen | **16 Proses** | 0,147 | 1,55× | 0,0970 |
| 50.000 dokumen | **16 Proses** | 0,250 | 1,73× | 0,1080 |
| 75.000 dokumen | **24 Proses** | 0,382 | 1,78× | 0,0741 |
| 100.000 dokumen | **24 Proses** | 0,505 | 1,76× | 0,0734 |

---

## Temuan Utama

- **Pergeseran konfigurasi optimal mengikuti logika granularitas tugas.** Seiring data bertambah, jumlah proses optimal bergeser dari P=12 → P=16 → P=24, sejalan dengan beban dokumen per proses yang tetap berada pada rasio komputasi-terhadap-komunikasi yang menguntungkan.
- **Konfigurasi 2 proses secara konsisten tidak efektif.** Dari lima skala yang diuji, P=2 menghasilkan *speedup* di bawah 1,0 pada tiga skala (10.000, 50.000, 100.000 dokumen) karena beban komunikasi kamus *document frequency* tidak menyusut proporsional terhadap pengurangan jumlah proses.
- **Efisiensi menurun secara monoton** seiring penambahan proses—sejalan dengan prediksi **Hukum Amdahl**, akibat fraksi sekuensial (agregasi kamus global & penyiaran IDF) yang tetap konstan terlepas dari jumlah proses paralel.
- **Speedup tertinggi (2,60×) justru terjadi pada dataset terkecil**, karena rasio kosakata-terhadap-dokumen yang lebih rendah membuat biaya komunikasi relatif lebih ringan dibanding beban komputasi lokal.
- **Belum mencapai titik saturasi sesungguhnya** pada skala 75.000 dan 100.000 dokumen—kurva waktu eksekusi masih menurun hingga P=24, membuka peluang penelitian lanjutan dengan konfigurasi proses yang lebih tinggi.

---

## Panduan Lengkap Menjalankan Program

Ikuti langkah-langkah berikut untuk mengunduh, mengonfigurasi *environment*, dan mereplikasi eksperimen pembobotan TF-IDF (serial & paralel) pada perangkat lokal menggunakan VSCode.

### 1. Prasyarat Sistem & Instalasi MPI

#### 🪟 Windows
1. Unduh **Microsoft MPI (MS-MPI v10.x atau terbaru)** dari situs resmi Microsoft — dua berkas yang diperlukan:
   - `msmpi.msi` (Runtime environment)
   - `msmpisdk.msi` (SDK untuk development)
2. Instal kedua berkas tersebut seperti aplikasi Windows pada umumnya.
3. Restart VSCode/terminal agar *Environment Path* MPI terbaca secara global.

#### 🐧 Linux (Ubuntu/Debian)
```bash
sudo apt update
sudo apt install openmpi-bin libopenmpi-dev
```

#### 🍎 macOS
```bash
brew install openmpi
```

### 2. Cloning Repositori via VSCode

**Metode A — GUI VSCode (tanpa mengetik perintah):**
1. Buka VSCode → tekan `Ctrl+Shift+P` (Windows/Linux) atau `Cmd+Shift+P` (macOS).
2. Ketik **Git: Clone**, tekan Enter.
3. Masukkan URL repositori:
   ```
   https://github.com/avarozufaru/Tugas-Besar-Pemrosesan-Paralel-Kelompok-1.git
   ```
4. Pilih folder penyimpanan, lalu klik **Open** saat notifikasi muncul.

**Metode B — Terminal Terintegrasi VSCode:**
1. Buka folder kosong via `File > Open Folder`.
2. Buka terminal (`Ctrl+~` atau `Terminal > New Terminal`).
3. Jalankan:
   ```bash
   git clone https://github.com/avarozufaru/Tugas-Besar-Pemrosesan-Paralel-Kelompok-1.git .
   ```
   *(Tanda titik di akhir agar berkas langsung ter-ekstrak di folder aktif tanpa membuat sub-folder baru.)*

### 3. Instalasi Dependensi Python

```bash
pip install mpi4py pandas matplotlib
```

### 4. Alur Eksekusi Program

**Langkah A — Pembuatan Variasi Dataset:**
```bash
python generate_dataset.py
```
Memecah `spam.csv` menjadi subset 10.000, 25.000, 50.000, 75.000, dan 100.000 dokumen.

**Langkah B — Uji Coba Program Serial:**
```bash
python tfidf_serial.py
```

**Langkah C — Uji Coba Program Paralel (MPI):**
```bash
mpiexec -n 4 python tfidf_parallel.py
```
*(Flag `-n` menentukan jumlah core/proses; contoh di atas menggunakan 4 proses.)*

**Langkah D — Otomatisasi Benchmarking:**
```bash
python benchmark.py
```
Mengeksekusi uji performa otomatis lintas 5 skala dataset dan 8 variasi jumlah proses (P ∈ {1, 2, 4, 6, 8, 12, 16, 24}), masing-masing diulang 5 kali, dan memperbarui `benchmark_results.csv`.

**Langkah E — Pembuatan Grafik Performa:**
```bash
python visualisasi.py
```
Menghasilkan ulang seluruh grafik `.png` berdasarkan data terbaru dan menyimpannya ke direktori `graphs/`.

---

## Kesimpulan & Saran

**Kesimpulan:** Implementasi TF-IDF paralel berbasis MPI berhasil mengatasi kemacetan eksekusi berurutan, namun besarnya keuntungan yang diperoleh sangat bergantung pada keseimbangan antara granularitas beban kerja per proses dan biaya komunikasi kolektif MPI. Konfigurasi 2 proses sebaiknya dihindari, sementara konfigurasi optimal perlu disesuaikan secara proporsional terhadap volume data yang diproses.

**Saran Pengembangan Lanjutan:**
- Menguji konfigurasi proses yang lebih tinggi (>24) serta volume data yang lebih besar untuk menemukan titik saturasi yang sesungguhnya, khususnya pada skala 75.000 dan 100.000 dokumen yang belum menunjukkan tanda saturasi.
- Mengeksplorasi pendekatan komunikasi *non-blocking* MPI.
- Mengeksplorasi model hibrida **MPI + OpenMP** untuk menekan biaya komunikasi lebih lanjut.

---

## Ucapan Terima Kasih

Penulis mengucapkan terima kasih kepada **Bapak Heri Wijayanto, S.T., M.T., Ph.D.** selaku dosen pengampu mata kuliah Pemrosesan Paralel, Program Studi Teknik Informatika, Universitas Mataram, atas bimbingan dan arahan selama penyusunan penelitian ini. Apresiasi juga disampaikan kepada seluruh anggota Kelompok 1 atas kontribusi dan kerja sama dalam penyelesaian proyek dan artikel penelitian ini.

