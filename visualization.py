import plotly.express as px
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st
from sklearn.feature_extraction.text import CountVectorizer
from wordcloud import WordCloud


def sentiment_heatmap(df):

    table=pd.crosstab(df["sentiment"],df["likes"])

    fig,ax=plt.subplots()

    sns.heatmap(table,cmap="coolwarm")

    st.pyplot(fig)


def positive_negative_words(df):

    vectorizer=CountVectorizer(max_features=20)

    pos=df[df["sentiment"]=="positive"]["clean"]
    neg=df[df["sentiment"]=="negative"]["clean"]

    pos_vec=vectorizer.fit_transform(pos)
    pos_sum=pos_vec.sum(axis=0)

    pos_words=[
        (word,pos_sum[0,i])
        for word,i in vectorizer.vocabulary_.items()
    ]

    pos_df=pd.DataFrame(pos_words,columns=["word","count"])

    fig=px.bar(pos_df,x="word",y="count",title="Top Positive Words")

    st.plotly_chart(fig)


    neg_vec=vectorizer.fit_transform(neg)
    neg_sum=neg_vec.sum(axis=0)

    neg_words=[
        (word,neg_sum[0,i])
        for word,i in vectorizer.vocabulary_.items()
    ]

    neg_df=pd.DataFrame(neg_words,columns=["word","count"])

    fig=px.bar(neg_df,x="word",y="count",title="Top Negative Words")

    st.plotly_chart(fig)