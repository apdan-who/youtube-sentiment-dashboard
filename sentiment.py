import pandas as pd
from textblob import TextBlob


df = pd.read_csv("comments.csv")

def get_sentiment(text):
    analysis = TextBlob(str(text))
    polarity = analysis.sentiment.polarity

    if polarity > 0:
        return "Positive"
    elif polarity < 0:
        return "Negative"
    else:
        return "Neutral"

df["sentiment"] = df["comment"].apply(get_sentiment)

df.to_csv("comments_with_sentiment.csv", index=False)

print("✅ Analisis sentimen selesai!")
print(df["sentiment"].value_counts())