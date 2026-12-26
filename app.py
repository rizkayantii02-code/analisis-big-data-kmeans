
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit.components.v1 as components
from pathlib import Path

# =====================================================
# KONFIGURASI HALAMAN
# =====================================================

st.set_page_config(
    page_title="TRAFFIC SCOPE | Accident Analytics",
    page_icon="🚦",
    layout="wide",
    initial_sidebar_state="expanded"
)

DATA = Path(__file__).parent / "dashboard"

WARNA_CLUSTER = {
    "0": "#3984F6",
    "1": "#F59E0B"
}

# =====================================================
# CSS PREMIUM
# =====================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #F4F7FC;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #101D35 0%, #172B4D 100%);
}

[data-testid="stSidebar"] * {
    color: #E8EEF8 !important;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: #AAB9D0 !important;
}

[data-testid="stSidebar"] .stRadio label {
    padding: 10px 12px;
    border-radius: 9px;
    font-weight: 600;
}

[data-testid="stSidebar"] .stRadio label:hover {
    background: rgba(255,255,255,0.10);
}

/* Main */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

/* Header */
.hero {
    background: linear-gradient(120deg, #142743, #234C7E);
    padding: 30px 34px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
    box-shadow: 0 8px 25px rgba(20,39,67,0.12);
}

.hero h1 {
    color: white;
    font-size: 31px;
    font-weight: 800;
    margin: 0;
}

.hero p {
    color: #D5E2F4;
    margin: 8px 0 0 0;
    font-size: 14px;
}

/* Section */
.section-title {
    color: #172B4D;
    font-size: 21px;
    font-weight: 800;
    margin-top: 25px;
    margin-bottom: 15px;
}

/* Metric cards */
.metric-card {
    background: white;
    border: 1px solid #E7EDF5;
    padding: 21px;
    border-radius: 15px;
    box-shadow: 0 4px 15px rgba(20,39,67,0.045);
    min-height: 120px;
    transition: 0.2s ease;
}

.metric-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 9px 22px rgba(20,39,67,0.09);
}

.metric-label {
    color: #738198;
    font-size: 12px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.7px;
}

.metric-value {
    color: #172B4D;
    font-size: 27px;
    font-weight: 800;
    margin-top: 10px;
}

.metric-icon {
    font-size: 22px;
}

/* Content cards */
.content-card {
    background: white;
    border: 1px solid #E7EDF5;
    border-radius: 15px;
    padding: 22px;
    box-shadow: 0 4px 15px rgba(20,39,67,0.04);
}

/* Info box */
.info-box {
    background: #EAF2FF;
    border-left: 4px solid #3984F6;
    padding: 16px 19px;
    border-radius: 9px;
    color: #29476D;
    margin: 15px 0;
}

/* Footer */
.footer {
    text-align: center;
    color: #8793A6;
    font-size: 12px;
    padding: 25px 0 5px 0;
    border-top: 1px solid #E4EAF2;
    margin-top: 40px;
}

/* Buttons */
.stButton button {
    border-radius: 9px;
    font-weight: 700;
}

/* Tables */
[data-testid="stDataFrame"] {
    border: 1px solid #E7EDF5;
    border-radius: 12px;
}

/* Hide Streamlit menu */
#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)


# =====================================================
# MEMUAT DATA
# =====================================================

@st.cache_data
def load_data():
    files = {
        "peta": "data_peta.csv",
        "evaluasi": "evaluasi_model.csv",
        "karakteristik": "karakteristik_cluster.csv",
        "severity": "severity_cluster.csv",
        "wilayah": "wilayah_cluster.csv"
    }

    result = {}

    for key, filename in files.items():
        path = DATA / filename
        if path.exists():
            result[key] = pd.read_csv(path)
        else:
            result[key] = pd.DataFrame()

    return result


data = load_data()


# =====================================================
# FUNGSI BANTUAN
# =====================================================

def metric_card(icon, label, value):
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-icon">{icon}</div>
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
    </div>
    """, unsafe_allow_html=True)


def section_title(title):
    st.markdown(
        f'<div class="section-title">{title}</div>',
        unsafe_allow_html=True
    )


def hero(title, subtitle):
    st.markdown(f"""
    <div class="hero">
        <h1>{title}</h1>
        <p>{subtitle}</p>
    </div>
    """, unsafe_allow_html=True)


def chart_layout(fig, height=380):
    fig.update_layout(
        height=height,
        paper_bgcolor="white",
        plot_bgcolor="white",
        font=dict(
            family="Inter",
            color="#34445D",
            size=12
        ),
        margin=dict(l=20, r=20, t=45, b=20),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        )
    )
    return fig


# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:
    st.markdown("""
    <div style="padding:15px 5px 25px 5px;">
        <div style="font-size:32px;">🚦</div>
        <div style="font-size:22px;font-weight:800;color:white;">
            TRAFFIC SCOPE
        </div>
        <div style="font-size:10px;letter-spacing:2px;color:#9EB4D3;">
            INTELLIGENT ACCIDENT ANALYTICS
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown(
        "<p style='font-size:10px;letter-spacing:1.5px;'>MAIN MENU</p>",
        unsafe_allow_html=True
    )

    menu = st.radio(
        "Navigasi",
        [
            "🏠 Beranda",
            "🗺️ Peta Interaktif",
            "📊 Analisis Cluster",
            "🎯 Evaluasi Model",
            "ℹ️ Tentang Proyek"
        ],
        label_visibility="collapsed"
    )

    st.markdown("---")

    st.markdown("""
    <div style="background:rgba(255,255,255,0.07);
                padding:15px;border-radius:12px;">
        <div style="font-weight:700;font-size:12px;">
            PROJECT INFORMATION
        </div>
        <div style="font-size:11px;margin-top:10px;">
            Algoritma<br><b>K-Means Clustering</b>
        </div>
        <div style="font-size:11px;margin-top:10px;">
            Framework<br><b>Apache Spark</b>
        </div>
        <div style="font-size:11px;margin-top:10px;">
            Dataset<br><b>US Accidents 2016–2023</b>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        "<div style='text-align:center;font-size:10px;"
        "color:#9EB4D3;margin-top:30px;'>UMPAR • 2026</div>",
        unsafe_allow_html=True
    )


# =====================================================
# BERANDA
# =====================================================

if menu == "🏠 Beranda":

    hero(
        "Traffic Accident Analytics",
        "Dashboard analisis pengelompokan lokasi kecelakaan lalu lintas di Amerika Serikat menggunakan K-Means dan Apache Spark."
    )

    section_title("Overview Dataset")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        metric_card("🚗", "Total Kecelakaan", "7.728.394")

    with c2:
        metric_card("📍", "Jumlah Cluster", "2")

    with c3:
        metric_card("🎯", "Silhouette Score", "0.840105")

    with c4:
        metric_card("📅", "Periode Dataset", "2016–2023")

    section_title("Distribusi Hasil Cluster")

    left, right = st.columns(2)

    with left:
        st.markdown('<div class="content-card">', unsafe_allow_html=True)
        st.markdown("**Jumlah Data Setiap Cluster**")

        cluster_data = pd.DataFrame({
            "Cluster": ["Cluster 0", "Cluster 1"],
            "Jumlah": [2483456, 5244938]
        })

        fig = px.bar(
            cluster_data,
            x="Cluster",
            y="Jumlah",
            color="Cluster",
            color_discrete_sequence=["#3984F6", "#F59E0B"],
            text_auto=".2s"
        )

        fig.update_traces(
            textposition="outside",
            marker_line_width=0
        )

        fig.update_layout(showlegend=False)
        st.plotly_chart(chart_layout(fig), use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with right:
        st.markdown('<div class="content-card">', unsafe_allow_html=True)
        st.markdown("**Persentase Distribusi Cluster**")

        pie_data = pd.DataFrame({
            "Cluster": ["Cluster 0", "Cluster 1"],
            "Persentase": [32.13, 67.87]
        })

        fig = px.pie(
            pie_data,
            names="Cluster",
            values="Persentase",
            hole=0.65,
            color="Cluster",
            color_discrete_map={
                "Cluster 0": "#3984F6",
                "Cluster 1": "#F59E0B"
            }
        )

        fig.update_traces(
            textinfo="label+percent",
            textfont_size=13
        )

        st.plotly_chart(chart_layout(fig), use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    section_title("Karakteristik Hasil Pengelompokan")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="content-card">
            <div style="color:#3984F6;font-weight:800;">
                CLUSTER 0
            </div>
            <h2 style="color:#172B4D;">2.483.456</h2>
            <p style="color:#738198;">32,13% dari keseluruhan data</p>
            <hr>
            <p><b>Rata-rata Severity:</b> 2,18</p>
            <p><b>Latitude:</b> 37,1448</p>
            <p><b>Longitude:</b> -118,1435</p>
            <p style="color:#738198;font-size:12px;">
                Secara umum berada di wilayah bagian barat Amerika Serikat.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="content-card">
            <div style="color:#F59E0B;font-weight:800;">
                CLUSTER 1
            </div>
            <h2 style="color:#172B4D;">5.244.938</h2>
            <p style="color:#738198;">67,87% dari keseluruhan data</p>
            <hr>
            <p><b>Rata-rata Severity:</b> 2,23</p>
            <p><b>Latitude:</b> 35,7544</p>
            <p><b>Longitude:</b> -83,6034</p>
            <p style="color:#738198;font-size:12px;">
                Secara umum berada di wilayah bagian timur Amerika Serikat.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class="info-box">
        <b>Kesimpulan:</b> Hasil K-Means membentuk dua kelompok lokasi
        kecelakaan berdasarkan koordinat geografis latitude dan longitude.
        Pengelompokan ini menunjukkan pola persebaran lokasi, bukan
        pengukuran langsung tingkat risiko kecelakaan.
    </div>
    """, unsafe_allow_html=True)


# =====================================================
# PETA INTERAKTIF
# =====================================================

elif menu == "🗺️ Peta Interaktif":

    hero(
        "Peta Persebaran Kecelakaan",
        "Visualisasi geografis hasil pengelompokan lokasi kecelakaan lalu lintas."
    )

    section_title("Peta Cluster Kecelakaan")

    map_path = DATA / "peta_interaktif.html"

    if map_path.exists():
        with open(map_path, "r", encoding="utf-8") as file:
            map_html = file.read()

        components.html(
            map_html,
            height=700,
            scrolling=True
        )
    else:
        st.error("File peta_interaktif.html tidak ditemukan.")

    st.markdown("""
    <div class="info-box">
        <b>Keterangan warna:</b><br>
        🔵 Cluster 0 — kelompok lokasi pertama<br>
        🟠 Cluster 1 — kelompok lokasi kedua<br><br>
        Peta menampilkan sampel sebanyak 1.000 titik untuk menjaga
        performa visualisasi.
    </div>
    """, unsafe_allow_html=True)


# =====================================================
# ANALISIS CLUSTER
# =====================================================

elif menu == "📊 Analisis Cluster":

    hero(
        "Analisis Cluster",
        "Melihat karakteristik dan perbandingan hasil pengelompokan data."
    )

    section_title("Karakteristik Cluster")

    karakteristik = data["karakteristik"]

    if not karakteristik.empty:
        st.dataframe(
            karakteristik,
            use_container_width=True,
            hide_index=True
        )
    else:
        st.warning("Data karakteristik cluster belum tersedia.")

    section_title("Perbandingan Severity")

    severity = data["severity"]

    if not severity.empty:
        st.markdown('<div class="content-card">', unsafe_allow_html=True)

        st.dataframe(
            severity,
            use_container_width=True,
            hide_index=True
        )

        st.markdown('</div>', unsafe_allow_html=True)

    else:
        st.warning("Data severity cluster belum tersedia.")

    section_title("Informasi Wilayah Cluster")

    wilayah = data["wilayah"]

    if not wilayah.empty:
        st.dataframe(
            wilayah,
            use_container_width=True,
            hide_index=True
        )
    else:
        st.warning("Data wilayah cluster belum tersedia.")


# =====================================================
# EVALUASI MODEL
# =====================================================

elif menu == "🎯 Evaluasi Model":

    hero(
        "Evaluasi Model K-Means",
        "Evaluasi kualitas pengelompokan menggunakan Silhouette Score."
    )

    section_title("Hasil Evaluasi")

    c1, c2 = st.columns(2)

    with c1:
        metric_card("🎯", "Silhouette Score", "0.840105")

    with c2:
        metric_card("🔢", "Jumlah Cluster (K)", "2")

    st.markdown("""
    <div class="info-box">
        <b>Interpretasi:</b> Silhouette Score memiliki rentang nilai
        -1 hingga 1. Nilai yang semakin mendekati 1 menunjukkan bahwa
        data dalam cluster cenderung lebih dekat satu sama lain dan
        lebih terpisah dari cluster lainnya.
    </div>
    """, unsafe_allow_html=True)

    section_title("Tabel Evaluasi Model")

    evaluasi = data["evaluasi"]

    if not evaluasi.empty:
        st.dataframe(
            evaluasi,
            use_container_width=True,
            hide_index=True
        )
    else:
        st.warning("Data evaluasi_model.csv belum tersedia.")


# =====================================================
# TENTANG PROYEK
# =====================================================

elif menu == "ℹ️ Tentang Proyek":

    hero(
        "Tentang Traffic Scope",
        "Informasi mengenai proyek analisis Big Data."
    )

    section_title("Deskripsi Proyek")

    st.markdown("""
    <div class="content-card">
        <h3 style="color:#172B4D;">
            Analisis Pengelompokan Lokasi Kecelakaan Lalu Lintas
        </h3>
        <p style="color:#64748B;line-height:1.8;">
            Proyek ini bertujuan untuk mengelompokkan lokasi kecelakaan
            lalu lintas di Amerika Serikat berdasarkan koordinat geografis
            menggunakan algoritma K-Means. Pengolahan data dilakukan
            menggunakan Apache Spark melalui PySpark.
        </p>
    </div>
    """, unsafe_allow_html=True)

    section_title("Teknologi yang Digunakan")

    tech1, tech2, tech3 = st.columns(3)

    with tech1:
        metric_card("⚡", "Big Data Processing", "Apache Spark")

    with tech2:
        metric_card("🧠", "Algoritma", "K-Means")

    with tech3:
        metric_card("📊", "Dashboard", "Streamlit")

    section_title("Dataset")

    st.markdown("""
    <div class="content-card">
        <b>US Accidents (2016–2023)</b>
        <p style="color:#64748B;">
            Dataset berisi informasi kecelakaan lalu lintas di Amerika
            Serikat selama periode 2016 hingga 2023.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.link_button(
        "Buka Dataset Kaggle",
        "https://www.kaggle.com/datasets/sobhanmoosavi/us-accidents"
    )

    section_title("Anggota Kelompok")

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

    st.markdown("""
    <div class="info-box">
        <b>Universitas Muhammadiyah Parepare</b><br>
        Proyek Mata Kuliah Analisis Big Data<br>
        Tahun 2026
    </div>
    """, unsafe_allow_html=True)


# =====================================================
# FOOTER
# =====================================================

st.markdown("""
<div class="footer">
    <b>TRAFFIC SCOPE</b> — Intelligent Accident Analytics<br>
    Universitas Muhammadiyah Parepare • 2026
</div>
""", unsafe_allow_html=True)
