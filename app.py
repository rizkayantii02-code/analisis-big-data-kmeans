
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit.components.v1 as components
from pathlib import Path

# ==========================================
# KONFIGURASI HALAMAN
# ==========================================
st.set_page_config(
    page_title="Traffic Analytics | UMPAR",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="expanded"
)

DATA = Path(__file__).parent / "dashboard"

WARNA_CLUSTER = {
    "0": "#3B82F6",
    "1": "#F59E0B"
}

# ==========================================
# CUSTOM CSS
# ==========================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background-color: #F4F7FB;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1450px;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #14243A 0%, #203B5B 100%);
}

[data-testid="stSidebar"] * {
    color: white !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    padding: 9px 12px;
    border-radius: 8px;
}

h1 {
    color: #14243A;
    font-weight: 800;
}

h2, h3 {
    color: #203B5B;
    font-weight: 700;
}

[data-testid="stMetric"] {
    background: white;
    border: 1px solid #E4EAF2;
    padding: 20px;
    border-radius: 14px;
    box-shadow: 0 3px 12px rgba(20,36,58,0.05);
}

[data-testid="stMetricLabel"] {
    color: #64748B;
    font-weight: 600;
}

[data-testid="stMetricValue"] {
    color: #14243A;
    font-weight: 800;
}

[data-testid="stPlotlyChart"] {
    background: white;
    border-radius: 14px;
    padding: 10px;
    border: 1px solid #E4EAF2;
}

[data-testid="stDataFrame"] {
    border-radius: 12px;
}

.stAlert {
    border-radius: 10px;
}

hr {
    border-color: #E2E8F0;
}

.footer {
    text-align: center;
    color: #94A3B8;
    font-size: 12px;
    padding: 20px 0;
}

.header-box {
    background: linear-gradient(120deg, #14243A, #28517B);
    padding: 28px;
    border-radius: 16px;
    color: white;
    margin-bottom: 25px;
}

.header-box h2 {
    color: white !important;
    margin-bottom: 5px;
}

.header-box p {
    color: #D7E5F5;
    margin-bottom: 0;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# MEMBACA DATA
# ==========================================
@st.cache_data
def load_data():
    return (
        pd.read_csv(DATA / "data_peta.csv"),
        pd.read_csv(DATA / "evaluasi_model.csv"),
        pd.read_csv(DATA / "karakteristik_cluster.csv"),
        pd.read_csv(DATA / "severity_cluster.csv"),
        pd.read_csv(DATA / "wilayah_cluster.csv")
    )

try:
    data_peta, evaluasi, karakteristik, severity, wilayah = load_data()
except Exception as e:
    st.error(f"Data dashboard gagal dibaca: {e}")
    st.stop()

data_grafik = karakteristik.copy()
data_grafik["Cluster"] = data_grafik["prediction"].astype(str)
data_grafik["Warna"] = data_grafik["Cluster"].map(WARNA_CLUSTER)

total = karakteristik["Jumlah_Kecelakaan"].sum()

# ==========================================
# SIDEBAR
# ==========================================
with st.sidebar:
    st.markdown("## 🚗 TRAFFIC")
    st.markdown("### ANALYTICS")
    st.caption("BIG DATA PROJECT | UMPAR")
    st.markdown("---")

    menu = st.radio(
        "NAVIGASI",
        [
            "Beranda",
            "Peta Interaktif",
            "Analisis Cluster",
            "Evaluasi Model",
            "Tentang Proyek"
        ],
        label_visibility="visible"
    )

    st.markdown("---")
    st.markdown("**Teknologi**")
    st.caption("⚙️ Apache Spark")
    st.caption("📊 K-Means")
    st.caption("🗺️ Folium")
    st.caption("📈 Streamlit & Plotly")

    st.markdown("---")
    st.caption("Universitas Muhammadiyah Parepare")
    st.caption("2026")

# ==========================================
# HEADER
# ==========================================
st.markdown("""
<div class="header-box">
    <h2>Traffic Accident Analytics</h2>
    <p>Analisis Pengelompokan Lokasi Kecelakaan Lalu Lintas
    di Amerika Serikat Menggunakan K-Means Berbasis Apache Spark</p>
</div>
""", unsafe_allow_html=True)

# ==========================================
# BERANDA
# ==========================================
if menu == "Beranda":

    st.subheader("📊 Ringkasan Hasil Analisis")
    st.caption("Gambaran umum hasil pengolahan dataset US Accidents 2016–2023.")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Total Kecelakaan",
        f"{total:,.0f}".replace(",", "."),
        help="Jumlah seluruh data yang dianalisis"
    )

    c2.metric("Jumlah Cluster", len(karakteristik))
    c3.metric("Silhouette Score", "0.840105")
    c4.metric("Ukuran Dataset", "2,85 GB")

    st.markdown("---")

    kiri, kanan = st.columns(2)

    with kiri:
        fig = px.bar(
            data_grafik,
            x="Cluster",
            y="Jumlah_Kecelakaan",
            color="Cluster",
            title="Jumlah Kecelakaan per Cluster",
            color_discrete_map=WARNA_CLUSTER,
            category_orders={"Cluster": ["0", "1"]},
            text_auto=".2s",
            labels={
                "Jumlah_Kecelakaan": "Jumlah Kecelakaan",
                "Cluster": "Kelompok"
            }
        )

        fig.update_layout(
            template="plotly_white",
            showlegend=False,
            margin=dict(l=20, r=20, t=60, b=20),
            title_font_size=17
        )

        st.plotly_chart(fig, use_container_width=True)

    with kanan:
        fig = px.pie(
            data_grafik,
            names="Cluster",
            values="Jumlah_Kecelakaan",
            color="Cluster",
            title="Persentase Anggota Cluster",
            hole=0.55,
            color_discrete_map=WARNA_CLUSTER,
            category_orders={"Cluster": ["0", "1"]},
            labels={"Cluster": "Kelompok"}
        )

        fig.update_traces(
            textposition="inside",
            textinfo="percent+label"
        )

        fig.update_layout(
            template="plotly_white",
            margin=dict(l=20, r=20, t=60, b=20),
            title_font_size=17
        )

        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")
    st.subheader("📌 Kesimpulan Hasil Pengelompokan")

    col1, col2 = st.columns(2)

    with col1:
        st.info(
            "**Cluster 0 — Wilayah Barat**\n\n"
            "2.483.456 data kecelakaan (32,1%)."
        )

    with col2:
        st.warning(
            "**Cluster 1 — Wilayah Timur**\n\n"
            "5.244.938 data kecelakaan (67,9%)."
        )

    st.success(
        "Pengelompokan menghasilkan dua cluster dengan "
        "nilai Silhouette Score sebesar 0.840105."
    )

# ==========================================
# PETA INTERAKTIF
# ==========================================
elif menu == "Peta Interaktif":

    st.subheader("🗺️ Peta Persebaran Lokasi Kecelakaan")
    st.caption("Visualisasi persebaran titik kecelakaan berdasarkan hasil K-Means.")

    col1, col2 = st.columns(2)

    with col1:
        st.info("🔵 Cluster 0 — Wilayah Barat")

    with col2:
        st.warning("🟠 Cluster 1 — Wilayah Timur")

    peta_path = DATA / "peta_interaktif.html"

    if peta_path.exists():
        components.html(
            peta_path.read_text(encoding="utf-8"),
            height=650,
            scrolling=True
        )
    else:
        st.error("File peta_interaktif.html tidak ditemukan.")

    st.caption(
        "Peta menampilkan sampel titik kecelakaan untuk "
        "menjaga kinerja visualisasi."
    )

# ==========================================
# ANALISIS CLUSTER
# ==========================================
elif menu == "Analisis Cluster":

    st.subheader("📍 Analisis Karakteristik Cluster")
    st.caption("Perbandingan karakteristik data pada setiap kelompok.")

    st.dataframe(
        karakteristik,
        use_container_width=True,
        hide_index=True
    )

    fig = px.bar(
        data_grafik,
        x="Cluster",
        y="Rata_Rata_Severity",
        color="Cluster",
        title="Rata-Rata Severity Setiap Cluster",
        color_discrete_map=WARNA_CLUSTER,
        category_orders={"Cluster": ["0", "1"]},
        text_auto=".3f"
    )

    fig.update_layout(
        template="plotly_white",
        showlegend=False,
        title_font_size=17
    )

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")
    st.subheader("Tingkat Severity")

    st.dataframe(
        severity,
        use_container_width=True,
        hide_index=True
    )

    st.markdown("---")
    st.subheader("Karakteristik Wilayah")

    st.dataframe(
        wilayah,
        use_container_width=True,
        hide_index=True
    )

# ==========================================
# EVALUASI MODEL
# ==========================================
elif menu == "Evaluasi Model":

    st.subheader("🎯 Evaluasi Algoritma K-Means")
    st.caption("Hasil evaluasi kualitas pengelompokan data.")

    c1, c2 = st.columns(2)

    c1.metric("Jumlah Cluster Terpilih", "2")
    c2.metric("Silhouette Score Akhir", "0.840105")

    st.markdown("---")
    st.subheader("Perbandingan Hasil Evaluasi")

    st.dataframe(
        evaluasi,
        use_container_width=True,
        hide_index=True
    )

    st.success(
        "Nilai Silhouette Score sebesar 0.840105 "
        "menunjukkan hasil pemisahan cluster yang baik "
        "berdasarkan evaluasi yang dilakukan."
    )

# ==========================================
# TENTANG PROYEK
# ==========================================
elif menu == "Tentang Proyek":

    st.subheader("ℹ️ Tentang Proyek")

    st.markdown("""
    Proyek ini merupakan tugas akhir mata kuliah **Analisis Big Data**
    yang membahas pengelompokan lokasi kecelakaan lalu lintas
    di Amerika Serikat.

    ### Informasi Penelitian

    | Keterangan | Informasi |
    |---|---|
    | Dataset | US Accidents 2016–2023 |
    | Sumber | Kaggle |
    | Metode | K-Means Clustering |
    | Pemrosesan | Apache Spark |
    | Evaluasi | Silhouette Score |
    | Visualisasi | Streamlit, Plotly, Folium |
    | Institusi | Universitas Muhammadiyah Parepare |
    | Tahun | 2026 |

    ### Sumber Dataset

    [US Accidents Dataset - Kaggle](https://www.kaggle.com/datasets/sobhanmoosavi/us-accidents)

    ### Anggota Kelompok

    1. Rizkayanti
    2. Supriadi
    3. Muh Fauzan Abrar
    4. Imam Saputra Ashaf
    """)

# ==========================================
# FOOTER
# ==========================================
st.markdown("---")
st.markdown("""
<div class="footer">
    Proyek Akhir Analisis Big Data<br>
    Universitas Muhammadiyah Parepare · 2026
</div>
""", unsafe_allow_html=True)
