import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud, STOPWORDS
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
import tempfile
import os

# ===============================
# LOGIN SYSTEM SEDERHANA
# ===============================
def login():
    st.subheader("Login Admin")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username == "admin" and password == "12345":
            st.session_state["logged_in"] = True
        else:
            st.error("Username atau password salah")

if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False

if not st.session_state["logged_in"]:
    login()
    st.stop()

st.set_page_config(layout="wide")
st.title("Dashboard Analisis Sentimen YouTube")

# ===============================
# UPLOAD FILE
# ===============================
uploaded_file = st.file_uploader("Upload file CSV hasil sentimen", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
else:
    df = pd.read_csv("comments_with_sentiment.csv")

# ===============================
# CEK & KONVERSI TANGGAL
# ===============================
if "publishedAt" in df.columns:
    df["publishedAt"] = pd.to_datetime(df["publishedAt"], errors="coerce")
    min_date = df["publishedAt"].min()
    max_date = df["publishedAt"].max()

    start_date, end_date = st.date_input(
        "Filter Tanggal",
        [min_date, max_date]
    )

    df = df[
        (df["publishedAt"] >= pd.to_datetime(start_date)) &
        (df["publishedAt"] <= pd.to_datetime(end_date))
    ]

# ===============================
# STATISTIK
# ===============================
total_komentar = len(df)
jumlah_positif = len(df[df["sentiment"] == "positive"])
persen_positif = (jumlah_positif / total_komentar) * 100 if total_komentar > 0 else 0

col_stat1, col_stat2, col_stat3 = st.columns(3)
col_stat1.metric("Total Komentar", total_komentar)
col_stat2.metric("Jumlah Positif", jumlah_positif)
col_stat3.metric("% Positif", f"{persen_positif:.1f}%")

st.divider()

# ===============================
# TREN SENTIMEN PER WAKTU
# ===============================
if "publishedAt" in df.columns:
    st.subheader("Tren Sentimen Per Waktu")

    df["date"] = df["publishedAt"].dt.date
    trend_data = df.groupby(["date", "sentiment"]).size().unstack().fillna(0)

    fig_trend, ax_trend = plt.subplots()
    trend_data.plot(ax=ax_trend)

    ax_trend.set_title("Tren Sentimen Harian")
    ax_trend.set_xlabel("Tanggal")
    ax_trend.set_ylabel("Jumlah")

    st.pyplot(fig_trend)
    
# ===============================
# FILTER SENTIMEN
# ===============================
sentiment_option = st.selectbox(
    "Pilih Sentimen untuk WordCloud",
    df["sentiment"].unique()
)

filtered_df = df[df["sentiment"] == sentiment_option]

# ===============================
# STOPWORDS INDONESIA
# ===============================
stopwords_indonesia = {
    "yang","dan","di","ke","dari","ini","itu","untuk",
    "dengan","pada","juga","karena","ada","jadi",
    "saya","aku","kamu","nya","aja","ga","gak"
}

all_stopwords = STOPWORDS.union(stopwords_indonesia)

# ===============================
# WARNA OTOMATIS
# ===============================
color_map = {
    "positive": "green",
    "negative": "red",
    "neutral": "gray"
}

sentiment_counts = df["sentiment"].value_counts()
colors = [color_map.get(sent, "blue") for sent in sentiment_counts.index]

col1, col2 = st.columns(2)

# ===============================
# GRAFIK
# ===============================
with col1:
    fig, ax = plt.subplots()
    ax.bar(sentiment_counts.index, sentiment_counts.values, color=colors)
    ax.set_title("Distribusi Sentimen")
    st.pyplot(fig)

    # Simpan sementara grafik untuk PDF
    temp_chart = tempfile.NamedTemporaryFile(delete=False, suffix=".png")
    fig.savefig(temp_chart.name)

# ===============================
# WORDCLOUD
# ===============================
with col2:
    text = " ".join(filtered_df["comment"].astype(str))

    if text.strip() != "":
        wordcloud = WordCloud(
            width=600,
            height=400,
            stopwords=all_stopwords,
            background_color="white"
        ).generate(text)

        fig_wc, ax_wc = plt.subplots()
        ax_wc.imshow(wordcloud)
        ax_wc.axis("off")
        st.pyplot(fig_wc)

# ===============================
# DOWNLOAD CSV
# ===============================
csv_data = filtered_df.to_csv(index=False).encode("utf-8")
st.download_button(
    "Download CSV Hasil Filter",
    csv_data,
    "hasil_filter.csv",
    "text/csv"
)

# ===============================
# EXPORT PDF
# ===============================
if st.button("Export PDF Laporan"):
    pdf_file = "Laporan_Analisis_Sentimen.pdf"
    doc = SimpleDocTemplate(pdf_file)
    elements = []

    styles = getSampleStyleSheet()
    elements.append(Paragraph("Laporan Analisis Sentimen YouTube", styles["Title"]))
    elements.append(Spacer(1, 0.5 * inch))
    elements.append(Paragraph(f"Total Komentar: {total_komentar}", styles["Normal"]))
    elements.append(Paragraph(f"Jumlah Positif: {jumlah_positif}", styles["Normal"]))
    elements.append(Paragraph(f"% Positif: {persen_positif:.1f}%", styles["Normal"]))
    elements.append(Spacer(1, 0.5 * inch))
    elements.append(Image(temp_chart.name, width=4*inch, height=3*inch))

    doc.build(elements)

    with open(pdf_file, "rb") as f:
        st.download_button(
            "Download PDF",
            f,
            file_name=pdf_file,
            mime="application/pdf"
        )

# ===============================
# DATAFRAME
# ===============================
st.subheader("Data Komentar")
st.dataframe(filtered_df)