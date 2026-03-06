import streamlit as st
import pandas as pd
import re
import plotly.express as px
from collections import Counter

from wordcloud import WordCloud
import matplotlib.pyplot as plt

from transformers import pipeline
from youtube_comment_downloader import YoutubeCommentDownloader
import yt_dlp


# PAGE CONFIG
st.set_page_config(
    page_title="YouTube Sentiment Analyzer",
    page_icon="📊",
    layout="wide"
)

st.title("📊 YouTube Comment")
st.markdown("Analisis Sentimen")


# MODELS
@st.cache_resource
def load_models():

    sentiment_model = pipeline(
        "sentiment-analysis",
        model="indobenchmark/indobert-base-p1"
    )

    emotion_model = pipeline(
        "text-classification",
        model="j-hartmann/emotion-english-distilroberta-base"
    )

    return sentiment_model, emotion_model

sentiment_model, emotion_model = load_models()

# SCRAPE COMMENTS
def scrape_comments(video_url, max_comments):

    downloader = YoutubeCommentDownloader()

    comments = []

    for comment in downloader.get_comments_from_url(video_url):

        comments.append(comment["text"])

        if len(comments) >= max_comments:
            break

    df = pd.DataFrame(comments, columns=["comment"])

    return df


# CLEAN TEXT
def clean_text(text):

    text = text.lower()
    text = re.sub(r"http\S+", "", text)
    text = re.sub(r"[^a-zA-Z ]", "", text)

    return text



# SENTIMENT
def analyze_sentiment(df):

    sentiments = []

    for text in df["comment"]:

        try:
            result = sentiment_model(text[:512])[0]["label"]

            # Mapping label model
            if result == "LABEL_0":
                label = "Negative"
            elif result == "LABEL_1":
                label = "Neutral"
            else:
                label = "Positive"

        except:
            label = "Neutral"

        sentiments.append(label)

    df["sentiment"] = sentiments

    return df



# EMOTION
def detect_emotion(df):

    emotions = []

    for text in df["comment"]:

        try:
            result = emotion_model(text[:512])[0]["label"]
        except:
            result = "neutral"

        emotions.append(result)

    df["emotion"] = emotions

    return df



# TRENDING VIDEO 
def get_trending_videos():

    url = "https://www.youtube.com/feed/trending"

    ydl_opts = {
        "quiet": True,
        "extract_flat": True,
        "skip_download": True
    }

    try:

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:

            info = ydl.extract_info(url, download=False)

        videos = []

        for entry in info.get("entries", [])[:10]:

            videos.append({
                "title": entry.get("title"),
                "url": f"https://youtube.com/watch?v={entry.get('id')}"
            })

        return pd.DataFrame(videos)

    except:

        
        data = {
            "title": [
                "Trending Video 1",
                "Trending Video 2",
                "Trending Video 3"
            ],
            "url": [
                "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
                "https://www.youtube.com/watch?v=3JZ_D3ELwOQ",
                "https://www.youtube.com/watch?v=kJQP7kiw5Fk"
            ]
        }

        return pd.DataFrame(data)


# SIDEBAR
st.sidebar.header(" Settings")

video1 = st.sidebar.text_input("Video URL 1")
video2 = st.sidebar.text_input("Video URL 2")

max_comments = st.sidebar.slider(
    "Jumlah Komentar",
    50,
    500,
    200
)

run_button = st.sidebar.button("Analisis")


# TRENDING VIDEOS
st.sidebar.header("🔥 Trending Indonesia")

if st.sidebar.button("Load Trending"):

    try:
        trending = get_trending_videos()
    except:
        trending = pd.DataFrame()

    st.sidebar.dataframe(trending)


# MAIN ANALYSIS
if run_button:

    with st.spinner("Scraping komentar..."):

        df1 = scrape_comments(video1, max_comments)
        df2 = scrape_comments(video2, max_comments)

    df1["comment"] = df1["comment"].apply(clean_text)
    df2["comment"] = df2["comment"].apply(clean_text)

    df1 = analyze_sentiment(df1)
    df2 = analyze_sentiment(df2)

    df1 = detect_emotion(df1)
    df2 = detect_emotion(df2)

    
    # METRICS
    st.header(" Dashboard Metrics")

    col1,col2,col3 = st.columns(3)

    col1.metric("Total Komentar Video 1", len(df1))
    col2.metric("Total Komentar Video 2", len(df2))

    col3.metric(
        "Positive Video 1",
        df1[df1.sentiment=="LABEL_1"].shape[0]
    )

    
    # SENTIMENT PIE
    st.header("Perbandingan Sentimen")

    pie1 = px.pie(
        df1,
        names="sentiment",
        title="Video 1 Sentiment"
    )

    pie2 = px.pie(
        df2,
        names="sentiment",
        title="Video 2 Sentiment"
    )

    col1,col2 = st.columns(2)

    col1.plotly_chart(pie1, use_container_width=True)
    col2.plotly_chart(pie2, use_container_width=True)

    
    # WORDCLOUD
    st.header(" Wordcloud")

    text1 = " ".join(df1["comment"])
    text2 = " ".join(df2["comment"])

    wc1 = WordCloud(width=800,height=400).generate(text1)
    wc2 = WordCloud(width=800,height=400).generate(text2)

    col1,col2 = st.columns(2)

    fig1, ax1 = plt.subplots()
    ax1.imshow(wc1)
    ax1.axis("off")
    col1.pyplot(fig1)

    fig2, ax2 = plt.subplots()
    ax2.imshow(wc2)
    ax2.axis("off")
    col2.pyplot(fig2)

    # TOP WORDS
    st.header("Top Words Video 1 vs Video 2")

    words1 = Counter(text1.split()).most_common(10)
    words2 = Counter(text2.split()).most_common(10)

    col1,col2 = st.columns(2)

    col1.write("Video 1")
    col1.table(pd.DataFrame(words1, columns=["Word","Count"]))

    col2.write("Video 2")
    col2.table(pd.DataFrame(words2, columns=["Word","Count"]))

    
    # EMOTION
    st.header("Emotion Detection")

    emo1 = px.pie(df1, names="emotion", title="Emotion Video 1")
    emo2 = px.pie(df2, names="emotion", title="Emotion Video 2")

    col1,col2 = st.columns(2)

    col1.plotly_chart(emo1, use_container_width=True)
    col2.plotly_chart(emo2, use_container_width=True)

    
    # VIRAL COMMENTS

    st.header("Komentar Paling Viral")

    col1,col2 = st.columns(2)

    col1.write(df1["comment"].value_counts().head(5))
    col2.write(df2["comment"].value_counts().head(5))

    
    # DOWNLOAD
    st.header("Download Data")

    csv1 = df1.to_csv(index=False).encode("utf-8")
    csv2 = df2.to_csv(index=False).encode("utf-8")

    col1,col2 = st.columns(2)

    col1.download_button(
        "Download Video 1 CSV",
        csv1,
        "video1_comments.csv",
        "text/csv"
    )

    col2.download_button(
        "Download Video 2 CSV",
        csv2,
        "video2_comments.csv",
        "text/csv"
    )