import matplotlib
matplotlib.use("Agg")

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("comments_with_sentiment.csv")

sentiment_counts = df["sentiment"].value_counts()

plt.figure()
plt.bar(sentiment_counts.index, sentiment_counts.values)
plt.title("Distribusi Sentimen Komentar YouTube")
plt.xlabel("Sentimen")
plt.ylabel("Jumlah")
plt.savefig("sentiment_bar_chart.png")

print("Bar chart berhasil disimpan.")