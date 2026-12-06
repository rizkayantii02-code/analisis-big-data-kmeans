# Analisis Pengelompokan Lokasi Kecelakaan Lalu Lintas di Amerika Serikat Menggunakan Algoritma K-Means Berbasis Apache Spark

## Deskripsi Proyek

Proyek ini merupakan tugas akhir mata kuliah Analisis Big Data yang bertujuan untuk mengelompokkan lokasi kecelakaan lalu lintas di Amerika Serikat menggunakan algoritma K-Means berbasis Apache Spark.

Pengolahan data dilakukan melalui tahapan pengumpulan data, preprocessing, Exploratory Data Analysis (EDA), pemodelan K-Means, evaluasi model, dan visualisasi hasil melalui dashboard interaktif berbasis web.

## Tujuan Proyek

1. Mengolah dataset kecelakaan lalu lintas berskala besar menggunakan Apache Spark.
2. Mengelompokkan lokasi kecelakaan berdasarkan koordinat geografis menggunakan algoritma K-Means.
3. Mengevaluasi kualitas pengelompokan menggunakan Silhouette Score.
4. Menampilkan hasil analisis melalui dashboard dan peta interaktif.

## Dataset

- Nama Dataset: US Accidents (2016–2023)
- Sumber: Kaggle
- Ukuran Dataset: 2,85 GB
- Jumlah Data Pemodelan: 7.728.394
- Format Data: CSV
- Wilayah: Amerika Serikat

[Sumber Dataset](https://www.kaggle.com/datasets/sobhanmoosavi/us-accidents)

## Teknologi yang Digunakan

- Python
- Apache Spark (PySpark)
- Spark MLlib
- Apache Parquet
- Pandas
- Matplotlib
- Plotly
- Folium
- Streamlit
- Kaggle Notebook
- GitHub

## Arsitektur Sistem

Dataset CSV → Apache Spark → Data Preprocessing → Penyimpanan Parquet → EDA → K-Means Clustering → Evaluasi Model → Dashboard Interaktif

## Tahapan Pengerjaan

1. Identifikasi masalah dan penentuan topik.
2. Studi literatur dan identifikasi dataset.
3. Pengumpulan dataset.
4. Data preprocessing.
5. Exploratory Data Analysis (EDA).
6. Implementasi algoritma K-Means.
7. Evaluasi dan interpretasi hasil.
8. Visualisasi dan dashboard.
9. Penyusunan laporan akhir.
10. Presentasi dan demonstrasi proyek.

## Hasil Pengujian K-Means

Pengujian jumlah cluster dilakukan menggunakan sampel 5% dengan nilai K mulai dari 2 hingga 10.

| Jumlah Cluster (K) | Silhouette Score |
|---|---:|
| 2 | 0.840124 |
| 3 | 0.681068 |
| 4 | 0.624263 |
| 5 | 0.734281 |
| 6 | 0.760768 |
| 7 | 0.730598 |
| 8 | 0.651231 |
| 9 | 0.716761 |
| 10 | 0.733700 |

Berdasarkan hasil pengujian, jumlah cluster terbaik adalah K = 2 karena memiliki nilai Silhouette Score tertinggi.

## Evaluasi Model Akhir

| Pengujian | Jumlah Cluster | Silhouette Score |
|---|---:|---:|
| Sampel 5% | 2 | 0.840124 |
| Seluruh Dataset | 2 | 0.840105 |

Nilai Silhouette Score yang mendekati 1 menunjukkan bahwa hasil pengelompokan memiliki pemisahan cluster yang baik berdasarkan fitur dan ukuran jarak yang digunakan.

## Hasil Pengelompokan

| Cluster | Jumlah Kecelakaan | Persentase | Rata-Rata Severity |
|---|---:|---:|---:|
| Cluster 0 | 2.483.456 | 32,13% | 2,18 |
| Cluster 1 | 5.244.938 | 67,87% | 2,23 |
| Total | 7.728.394 | 100% | - |

Cluster 0 didominasi oleh lokasi kecelakaan di wilayah barat Amerika Serikat, sedangkan Cluster 1 didominasi oleh wilayah tengah dan timur Amerika Serikat.

Hasil pengelompokan menunjukkan pola persebaran geografis kecelakaan, bukan secara langsung tingkat risiko kecelakaan suatu wilayah.

## Dashboard Interaktif

Dashboard dikembangkan menggunakan Streamlit untuk menampilkan hasil analisis secara interaktif.

Fitur dashboard:

- Ringkasan hasil analisis.
- Distribusi jumlah kecelakaan.
- Persentase anggota cluster.
- Peta interaktif lokasi kecelakaan.
- Analisis karakteristik cluster.
- Distribusi tingkat keparahan.
- Evaluasi algoritma K-Means.
- Informasi proyek.

Peta interaktif menggunakan sampel 1.000 titik untuk mengurangi beban visualisasi, sedangkan pemodelan akhir menggunakan seluruh data hasil preprocessing.

[Akses Dashboard Interaktif](https://traffic-accident-kmeans.streamlit.app/)

## Notebook Pengolahan Data

[Kaggle Notebook](https://www.kaggle.com/code/rizkayanti/analisis-big-data-k-means-apache-spark)

## Struktur Repositori

    analisis-big-data-kmeans/
    ├── dashboard/
    │   ├── data_peta.csv
    │   ├── evaluasi_model.csv
    │   ├── jumlah_cluster.csv
    │   ├── karakteristik_cluster.csv
    │   ├── severity_cluster.csv
    │   ├── wilayah_cluster.csv
    │   └── peta_interaktif.html
    ├── analisis-big-data-k-means-apache-spark.ipynb
    ├── app.py
    ├── requirements.txt
    └── README.md

## Cara Menjalankan Program

### Pengolahan Data

1. Buka notebook melalui Kaggle.
2. Tambahkan dataset US Accidents (2016–2023).
3. Jalankan seluruh kode secara berurutan.
4. Simpan hasil preprocessing, pemodelan, dan evaluasi.

Apache Spark dijalankan dalam mode lokal dengan pemrosesan paralel pada lingkungan Kaggle Notebook.

### Dashboard

Unduh atau clone repositori GitHub, kemudian jalankan perintah berikut:

    pip install -r requirements.txt

    streamlit run app.py

Dashboard juga dapat diakses secara langsung melalui tautan Streamlit yang tersedia.

## Kesimpulan

Implementasi Apache Spark dan algoritma K-Means berhasil mengolah 7.728.394 data kecelakaan lalu lintas dan menghasilkan dua kelompok lokasi kecelakaan dengan Silhouette Score sebesar 0.840105.

Hasil analisis disajikan melalui dashboard interaktif untuk mempermudah pemahaman terhadap pola persebaran lokasi dan karakteristik kecelakaan lalu lintas di Amerika Serikat.
