
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit.components.v1 as components
from pathlib import Path

# =====================================================
# 1. KONFIGURASI
# =====================================================
st.set_page_config(
    page_title="Traffic Intelligence | UMPAR",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="expanded"
)

DATA = Path(__file__).parent / "dashboard"

WARNA_CLUSTER = {
    "0": "#3B82F6",
    "1": "#F59E0B"
}

# =====================================================
# 2. DESAIN CSS
# =====================================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #F5F7FB;
}

.block-container {
    max-width: 1500px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* SIDEBAR */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #111D30 0%, #1C3554 100%);
}

[data-testid="stSidebar"] * {
    color: #FFFFFF;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    padding: 10px 12px;
    border-radius: 9px;
    transition: all 0.2s ease;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: #294766;
}

/* HEADER */
.hero {
    background: linear-gradient(115deg, #14243A, #28517B);
    padding: 30px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
    box-shadow: 0 8px 25px rgba(20,36,58,0.12);
    animation: fadeIn 0.6s ease;
}

.hero h1 {
    color: white !important;
    font-size: 30px;
    font-weight: 800;
    margin-bottom: 8px;
}

.hero p {
    color: #D5E3F2;
    margin-bottom: 0;
    font-size: 14px;
}

/* SECTION */
.section-title {
    color: #172B45;
    font-size: 21px;
    font-weight: 750;
    margin-top: 15px;
    margin-bottom: 5px;
}

/* METRIC CARDS */
[data-testid="stMetric"] {
    background: white;
    padding: 20px;
    border: 1px solid #E5EAF1;
    border-radius: 15px;
    box-shadow: 0 4px 14px rgba(20,36,58,0.045);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}

[data-testid="stMetric"]:hover {
    transform: translateY(-3px);
    box-shadow: 0 8px 20px rgba(20,36,58,0.09);
}

[data-testid="stMetricLabel"] {
    color: #718096;
    font-weight: 600;
}

[data-testid="stMetricValue"] {
    color: #14243A;
    font-weight: 800;
}

/* CHART */
[data-testid="stPlotlyChart"] {
    background: white;
    padding: 10px;
    border-radius: 15px;
    border: 1px solid #E5EAF1;
    box-shadow: 0 4px 14px rgba(20,36,58,0.04);
}

/* TABLE */
[data-testid="stDataFrame"] {
    border: 1px solid #E5EAF1;
    border-radius: 12px;
}

/* FOOTER */
.footer {
    text-align: center;
    padding: 22px;
    color: #8492A6;
    font-size: 12px;
}

/* ANIMATION */
@keyframes fadeIn {
    from {
        opacity: 0;
        transform: translateY(10px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

.stButton button {
    border-radius: 9px;
}

hr {
    border-color: #E2E8F0;
}
</style>
""", unsafe_allow_html=True)

# =====================================================
# 3. MEMBACA DATA
# =====================================================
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
    st.error(f"Gagal membaca file data: {e}")
    st.stop()

data_grafik = karakteristik.copy()
data_grafik["Cluster"] = data_grafik["prediction"].astype(str)

total = karakteristik["Jumlah_Kecelakaan"].sum()

# =====================================================
# 4. FUNGSI DESAIN GRAFIK
# =====================================================
def atur_grafik(fig):
    fig.update_layout(
        template="plotly_white",
        font=dict(
            family="Inter",
            color="#334155"
        ),
        title_font=dict(
            size=17,
            color="#172B45"
        ),
        margin=dict(l=25, r=25, t=65, b=25),
        paper_bgcolor="white",
        plot_bgcolor="white",
        legend_title_text="Cluster"
    )
    return fig

# =====================================================
# 5. SIDEBAR
# =====================================================
with st.sidebar:

    st.markdown("""
    <div style="padding:10px 0 20px 0;">
        <div style="font-size:27px;font-weight:800;">
            🚗 TRAFFIC
        </div>
        <div style="font-size:14px;letter-spacing:3px;color:#A9C2DE;">
            INTELLIGENCE
        </div>
        <div style="font-size:11px;color:#8EA7C2;margin-top:5px;">
            BIG DATA ANALYTICS
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    menu = st.radio(
        "MAIN MENU",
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

    st.markdown("**PROJECT INFORMATION**")
    st.caption("Dataset: US Accidents")
    st.caption("Metode: K-Means")
    st.caption("Engine: Apache Spark")
    st.caption("Periode: 2016–2023")

    st.markdown("---")

    st.markdown("""
    <div style="font-size:11px;color:#A9C2DE;">
        DEVELOPED FOR<br>
        UNIVERSITAS MUHAMMADIYAH PAREPARE<br>
        © 2026
    </div>
    """, unsafe_allow_html=True)

# =====================================================
# 6. HEADER UTAMA
# =====================================================
st.markdown("""
<div class="hero">
    <div style="font-size:12px;letter-spacing:2px;color:#BBD3EC;">
        BIG DATA PROJECT · UMPAR 2026
    </div>
    <h1>Traffic Accident Analytics</h1>
    <p>
        Analisis Pengelompokan Lokasi Kecelakaan Lalu Lintas
        di Amerika Serikat Menggunakan K-Means Berbasis Apache Spark
    </p>
</div>
""", unsafe_allow_html=True)

# =====================================================
# 7. BERANDA
# =====================================================
if menu == "Beranda":

    st.markdown(
        '<div class="section-title">📊 Ringkasan Hasil Analisis</div>',
        unsafe_allow_html=True
    )

    st.caption("Gambaran umum hasil pengolahan dataset US Accidents.")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Kecelakaan",
        f"{total:,.0f}".replace(",", ".")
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
            text="Jumlah_Kecelakaan",
            labels={
                "Cluster": "Kelompok",
                "Jumlah_Kecelakaan": "Jumlah Kecelakaan"
            }
        )

        fig.update_traces(
            texttemplate="%{y:,.0f}",
            textposition="outside"
        )

        fig.update_layout(showlegend=False)

        st.plotly_chart(
            atur_grafik(fig),
            use_container_width=True
        )

    with kanan:

        fig = px.pie(
            data_grafik,
            names="Cluster",
            values="Jumlah_Kecelakaan",
            color="Cluster",
            title="Persentase Anggota Cluster",
            hole=0.58,
            color_discrete_map=WARNA_CLUSTER,
            category_orders={"Cluster": ["0", "1"]}
        )

        fig.update_traces(
            textposition="inside",
            textinfo="percent+label",
            marker=dict(line=dict(color="white", width=3))
        )

        st.plotly_chart(
            atur_grafik(fig),
            use_container_width=True
        )

    st.markdown("---")

    st.markdown(
        '<div class="section-title">📍 Hasil Pengelompokan Wilayah</div>',
        unsafe_allow_html=True
    )

    a, b = st.columns(2)

    with a:
        st.info(
            "**CLUSTER 0 — WILAYAH BARAT**\n\n"
            "2.483.456 kecelakaan\n\n"
            "32,1% dari seluruh data"
        )

    with b:
        st.warning(
            "**CLUSTER 1 — WILAYAH TIMUR**\n\n"
            "5.244.938 kecelakaan\n\n"
            "67,9% dari seluruh data"
        )

    st.success(
        "Hasil pengujian menghasilkan dua cluster "
        "dengan Silhouette Score sebesar 0.840105."
    )

# =====================================================
# 8. PETA INTERAKTIF
# =====================================================
elif menu == "Peta Interaktif":

    st.markdown(
        '<div class="section-title">🗺️ Peta Persebaran Kecelakaan</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Peta lokasi kecelakaan lalu lintas berdasarkan hasil pengelompokan K-Means."
    )

    a, b = st.columns(2)

    with a:
        st.info("🔵 Cluster 0 — Wilayah Barat")

    with b:
        st.warning("🟠 Cluster 1 — Wilayah Timur")

    peta_path = DATA / "peta_interaktif.html"

    if peta_path.exists():

        components.html(
            peta_path.read_text(encoding="utf-8"),
            height=680,
            scrolling=True
        )

    else:
        st.error("File peta_interaktif.html tidak ditemukan.")

    st.caption(
        "Peta menggunakan sampel titik kecelakaan "
        "untuk menjaga kinerja visualisasi."
    )

# =====================================================
# 9. ANALISIS CLUSTER
# =====================================================
elif menu == "Analisis Cluster":

    st.markdown(
        '<div class="section-title">📍 Analisis Karakteristik Cluster</div>',
        unsafe_allow_html=True
    )

    st.caption("Perbandingan karakteristik hasil pengelompokan.")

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

    fig.update_layout(showlegend=False)

    st.plotly_chart(
        atur_grafik(fig),
        use_container_width=True
    )

    st.markdown("---")

    st.markdown("### Distribusi Tingkat Severity")

    st.dataframe(
        severity,
        use_container_width=True,
        hide_index=True
    )

    st.markdown("---")

    st.markdown("### Karakteristik Wilayah Cluster")

    st.dataframe(
        wilayah,
        use_container_width=True,
        hide_index=True
    )

# =====================================================
# 10. EVALUASI MODEL
# =====================================================
elif menu == "Evaluasi Model":

    st.markdown(
        '<div class="section-title">🎯 Evaluasi Model K-Means</div>',
        unsafe_allow_html=True
    )

    st.caption("Hasil evaluasi kualitas pengelompokan.")

    a, b = st.columns(2)

    a.metric("Jumlah Cluster Terpilih", "2")
    b.metric("Silhouette Score Akhir", "0.840105")

    st.markdown("---")

    st.markdown("### Tabel Hasil Evaluasi")

    st.dataframe(
        evaluasi,
        use_container_width=True,
        hide_index=True
    )

    st.success(
        "Nilai Silhouette Score sebesar 0.840105 "
        "menunjukkan pemisahan cluster yang baik "
        "berdasarkan pengujian yang dilakukan."
    )

# =====================================================
# 11. TENTANG PROYEK
# =====================================================
elif menu == "Tentang Proyek":

    st.markdown(
        '<div class="section-title">ℹ️ Tentang Proyek</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Proyek ini merupakan tugas akhir mata kuliah Analisis Big Data "
        "yang membahas pengelompokan lokasi kecelakaan lalu lintas "
        "di Amerika Serikat menggunakan algoritma K-Means."
    )

    st.markdown("### Informasi Penelitian")

    informasi = pd.DataFrame({
        "Keterangan": [
            "Mata Kuliah",
            "Dataset",
            "Sumber Dataset",
            "Metode",
            "Pemrosesan Data",
            "Evaluasi Model",
            "Visualisasi",
            "Institusi",
            "Tahun"
        ],
        "Informasi": [
            "Analisis Big Data",
            "US Accidents 2016–2023",
            "Kaggle",
            "K-Means Clustering",
            "Apache Spark",
            "Silhouette Score",
            "Streamlit, Plotly, Folium",
            "Universitas Muhammadiyah Parepare",
            "2026"
        ]
    })

    st.dataframe(
        informasi,
        use_container_width=True,
        hide_index=True
    )

    st.markdown("### Anggota Kelompok")

    anggota = pd.DataFrame({
        "No": [1, 2, 3, 4],
        "Nama": [
            "Rizkayanti",
            "Supriadi",
            "Muh Fauzan Abrar",
            "Imam Saputra Ashaf"
        ],
        "NIM": [
            "223280051",
            "1224280051",
            "1224280055",
            "223280064"
        ]
    })

    st.dataframe(
        anggota,
        use_container_width=True,
        hide_index=True
    )

    st.markdown("### Sumber Dataset")

    st.markdown(
        "[Buka Dataset US Accidents di Kaggle](https://www.kaggle.com/datasets/sobhanmoosavi/us-accidents)"
    )

# =====================================================
# 12. FOOTER
# =====================================================
st.markdown("---")

st.markdown("""
<div class="footer">
    <b>TRAFFIC ACCIDENT ANALYTICS</b><br>
    Proyek Akhir Analisis Big Data<br>
    Universitas Muhammadiyah Parepare · 2026
</div>
""", unsafe_allow_html=True)
