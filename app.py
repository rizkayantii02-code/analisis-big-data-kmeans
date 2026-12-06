import streamlit as st
import pandas as pd
import plotly.express as px
import streamlit.components.v1 as components
from pathlib import Path

# Konfigurasi halaman
st.set_page_config(
    page_title="Traffic Accident Analytics",
    page_icon="🚗",
    layout="wide"
)

# Lokasi folder data
DATA = Path(__file__).parent / "dashboard"

# Warna tetap setiap cluster
WARNA_CLUSTER = {
    "0": "steelblue",
    "1": "orange"
}

# Membaca data dashboard
@st.cache_data
def load_data():
    return (
        pd.read_csv(DATA / "data_peta.csv"),
        pd.read_csv(DATA / "evaluasi_model.csv"),
        pd.read_csv(DATA / "karakteristik_cluster.csv"),
        pd.read_csv(DATA / "severity_cluster.csv"),
        pd.read_csv(DATA / "wilayah_cluster.csv")
    )

data_peta, evaluasi, karakteristik, severity, wilayah = load_data()

# Menyiapkan kategori untuk visualisasi
data_grafik = karakteristik.copy()
data_grafik["Cluster"] = data_grafik["prediction"].astype(str)

# Sidebar
st.sidebar.title("Menu Dashboard")

menu = st.sidebar.radio(
    "Pilih halaman",
    [
        "Beranda",
        "Peta Interaktif",
        "Analisis Cluster",
        "Evaluasi Model",
        "Tentang Proyek"
    ]
)

st.sidebar.markdown("---")
st.sidebar.info(
    "Apache Spark | K-Means | US Accidents 2016–2023"
)

# Judul utama
st.title("Traffic Accident Analytics Dashboard")

st.caption(
    "Analisis Pengelompokan Lokasi Kecelakaan "
    "Lalu Lintas di Amerika Serikat "
    "Menggunakan K-Means Berbasis Apache Spark"
)

# HALAMAN BERANDA
if menu == "Beranda":

    st.subheader("Ringkasan Hasil Analisis")

    col1, col2, col3, col4 = st.columns(4)

    total = karakteristik["Jumlah_Kecelakaan"].sum()

    col1.metric(
        "Total Kecelakaan",
        f"{total:,}".replace(",", ".")
    )

    col2.metric(
        "Jumlah Cluster",
        len(karakteristik)
    )

    col3.metric(
        "Silhouette Score",
        "0.840105"
    )

    col4.metric(
        "Ukuran Dataset",
        "2,85 GB"
    )

    st.markdown("---")

    kiri, kanan = st.columns(2)

    with kiri:
        fig = px.bar(
            data_grafik,
            x="Cluster",
            y="Jumlah_Kecelakaan",
            color="Cluster",
            title="Distribusi Jumlah Kecelakaan",
            color_discrete_map=WARNA_CLUSTER,
            category_orders={"Cluster": ["0", "1"]},
            labels={
                "Jumlah_Kecelakaan": "Jumlah Kecelakaan"
            }
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    with kanan:
        fig = px.pie(
            data_grafik,
            names="Cluster",
            values="Jumlah_Kecelakaan",
            color="Cluster",
            title="Persentase Anggota Cluster",
            hole=0.4,
            color_discrete_map=WARNA_CLUSTER,
            category_orders={"Cluster": ["0", "1"]}
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    st.subheader("Kesimpulan Hasil Pengelompokan")

    st.write(
        "Algoritma K-Means menghasilkan dua cluster "
        "lokasi kecelakaan. Cluster 0 didominasi "
        "wilayah barat, sedangkan Cluster 1 "
        "didominasi wilayah timur Amerika Serikat."
    )

# HALAMAN PETA
elif menu == "Peta Interaktif":

    st.subheader("Peta Persebaran Lokasi Kecelakaan")

    st.info(
        "Biru: Cluster 0 | Oranye: Cluster 1"
    )

    peta_path = DATA / "peta_interaktif.html"

    if peta_path.exists():

        components.html(
            peta_path.read_text(encoding="utf-8"),
            height=600,
            scrolling=False
        )

    else:
        st.warning("File peta belum ditemukan.")

    st.caption(
        "Peta menggunakan sampel data untuk "
        "mengurangi beban visualisasi."
    )

# HALAMAN ANALISIS CLUSTER
elif menu == "Analisis Cluster":

    st.subheader("Karakteristik Setiap Cluster")

    st.dataframe(
        karakteristik,
        use_container_width=True
    )

    fig = px.bar(
        data_grafik,
        x="Cluster",
        y="Rata_Rata_Severity",
        color="Cluster",
        title="Rata-Rata Severity Setiap Cluster",
        color_discrete_map=WARNA_CLUSTER,
        category_orders={"Cluster": ["0", "1"]},
        labels={
            "Rata_Rata_Severity": "Rata-Rata Severity"
        }
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.subheader("Distribusi Tingkat Keparahan")

    st.dataframe(
        severity,
        use_container_width=True
    )

    st.subheader("Karakteristik Wilayah Cluster")

    st.dataframe(
        wilayah,
        use_container_width=True
    )

# HALAMAN EVALUASI
elif menu == "Evaluasi Model":

    st.subheader("Evaluasi Algoritma K-Means")

    st.metric(
        "Jumlah Cluster Terbaik",
        2
    )

    st.metric(
        "Silhouette Score Akhir",
        "0.840105"
    )

    st.dataframe(
        evaluasi,
        use_container_width=True
    )

    st.success(
        "Nilai Silhouette Score mendekati 1 "
        "menunjukkan pemisahan cluster yang baik."
    )

# HALAMAN TENTANG PROYEK
elif menu == "Tentang Proyek":

    st.subheader("Informasi Proyek")

    st.markdown("""
    **Mata Kuliah:** Analisis Big Data

    **Dataset:** US Accidents (2016–2023)

    **Metode:** K-Means Clustering

    **Pemrosesan Data:** Apache Spark

    **Visualisasi:** Streamlit, Plotly dan Folium

    **Institusi:** Universitas Muhammadiyah Parepare

    **Tahun:** 2026
    """)

    st.markdown(
        "[Sumber Dataset Kaggle]"
        "(https://www.kaggle.com/datasets/"
        "sobhanmoosavi/us-accidents)"
    )

# Footer
st.markdown("---")

st.caption(
    "Proyek Akhir Analisis Big Data | UMPAR 2026"
)
