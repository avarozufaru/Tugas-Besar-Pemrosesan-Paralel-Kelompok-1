# Tugas Besar Pemrosesan Paralel: Optimalisasi Ekstraksi Fitur TF-IDF

Repositori ini berisi implementasi dan analisis komparatif performa algoritma **Term Frequency - Inverse Document Frequency (TF-IDF)** menggunakan arsitektur serial dan komputasi paralel berbasis **Message Passing Interface (MPI)** melalui pustaka `mpi4py` dengan pola *master-worker*.

---

## 👥 Anggota Kelompok

Berikut adalah susunan anggota kelompok:

| No. | Nama Lengkap | NIM |
| :--- | :--- | :--- |
| 1 | Jauda Avaro Zufaru | F1D02410059 |
| 2 | Muhammad Akbar | F1D02410075 |
| 3 | M. Sagos | F1D02410070 |
| 4 | Rendy Wahyu Islami | F1D02410133 |
| 5 | Arya Desyahranie | F1D022114 |

---

## 📂 Tautan Dokumen Utama

Seluruh berkas pendukung hasil pengerjaan Tugas Besar ini dapat diakses secara langsung melalui tautan Google Drive di bawah ini:

* **Link Paper Artikel Ilmiah:** [Klik di sini untuk membaca Artikel Ilmiah](https://drive.google.com/drive/folders/1ZYN23Y4wpE-0UZHbn9nTlRF-3_P9l6X2?usp=sharing)
* **Laporan Akhir Tugas Besar:** [Klik di sini untuk melihat Laporan Akhir](https://drive.google.com/drive/folders/1ksqNPF0FfDPYvzNtmlz8icfrvOMmexGi?usp=sharing)
* **Slide Presentasi (*Power Point*):** [Klik di sini untuk melihat PowerPoint](https://drive.google.com/drive/folders/1wNna--Xk8n0rPqRaME0Jxju93tTAgawB?usp=sharing)
* **Video Presentasi:** [Klik di sini untuk menonton Video Presentasi](https://drive.google.com/drive/folders/1E0TZe4gLhHsff5AYCZrj1ihJz7mWj3QY?usp=sharing)

---

## 📊 Hasil Pengujian & Grafik Performa (Execution Time vs Process)

Pengujian dilakukan menggunakan dataset berbasis data spam dengan 5 variasi ukuran dokumen (10.000 hingga 100.000 dokumen) dan dieksekusi pada beberapa konfigurasi proses ($P \in \{1, 2, 4, 6, 8, 12, 16, 24\}$). Berikut merupakan visualisasi grafik hasil plot performa:

### 1. Korpus 10.000 Dokumen
Pada skala kecil, konfigurasi optimal tercapai pada **$P=12$** dengan *speedup* tertinggi mencapai **2,60x**. Penambahan proses ke $P=24$ menyebabkan perlambatan (*oversubscription*) karena beban komputasi per node terlalu ringan dibanding biaya komunikasi.
![Execution Time vs Process (10000 Dokumen)](graphs/dataset_10000.png)

### 2. Korpus 25.000 Dokumen
Sistem mulai memasuki zona *plateau* (saturasi ringan). Konfigurasi optimal berada pada **$P=16$** dengan *speedup* sebesar **1,55x**.
![Execution Time vs Process (25000 Dokumen)](graphs/dataset_25000.png)

### 3. Korpus 50.000 Dokumen
Kurva merepresentasikan manifestasi Hukum Amdahl secara jelas. Laju penurunan waktu semakin landai dengan titik optimal di **$P=16$** (*speedup* **1,73x**).
![Execution Time vs Process (50000 Dokumen)](graphs/dataset_50000.png)

### 4. Korpus 75.000 Dokumen
Kurva terus menurun secara monoton hingga konfigurasi akhir tanpa tanda-tanda saturasi awal. Titik optimal berada di **$P=24$** (*speedup* **1,78x**).
![Execution Time vs Process (75000 Dokumen)](graphs/dataset_75000.png)

### 5. Korpus 100.000 Dokumen
Pada kapasitas data tertinggi, performa serial meningkat linear secara tajam. Arsitektur paralel MPI berhasil memangkas waktu secara konsisten dengan konfigurasi terbaik pada **$P=24$** (*speedup* **1,76x**).
![Execution Time vs Process (100000 Dokumen)](graphs/dataset_100000.png)

### Summary All Dataset Comparison
![Perbandingan Lintas Skala Data](graphs/summary_all.png)

---

## 🛠️ Struktur Berkas Repositori

Berdasarkan *workspace* proyek, berikut adalah struktur berkas yang digunakan:
* `graphs/` : Direktori penyimpanan gambar hasil plot visualisasi performa (`.png`).
* `benchmark_results.csv` : Log data mentah hasil pengukuran waktu eksekusi, *speedup*, dan efisiensi.
* `benchmark.py` : Skrip otomatisasi pengujian performa skenario serial vs paralel lintas skala inti proses.
* `generate_dataset.py` : Skrip untuk memecah korpus teks utama (`spam.csv`) ke berbagai skala data (`10k` s.d `100k`).
* `tfidf_serial.py` : Implementasi algoritma pembobotan TF-IDF murni sekuensial (tunggal).
* `tfidf_parallel.py` : Implementasi ekstraksi fitur TF-IDF paralel menggunakan `mpi4py` (Master-Worker).
* `visualisasi.py` : Skrip berbasis `matplotlib` untuk menghasilkan grafik evaluasi kinerja.

---

## 🚀 Panduan Lengkap Menjalankan Program

Ikuti langkah-langkah di bawah ini untuk mereplikasi eksperimen pembobotan TF-IDF sekuensial dan paralel pada perangkat lokal Anda.

### 1. Prasyarat Sistem
Pastikan perangkat keras Anda sudah dikonfigurasi dengan *environment* komputasi yang tepat:
* **Sistem Operasi:** Windows (direkomendasikan menggunakan MS-MPI v10 atau yang terbaru) atau Linux/macOS (menggunakan OpenMPI).
* **Python v3.8+**

Instal seluruh pustaka dependensi Python yang diperlukan dengan menjalankan perintah berikut di terminal/command prompt:
```bash
pip install mpi4py pandas matplotlib
