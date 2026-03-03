import matplotlib
matplotlib.use("Agg")

import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud

df = pd.read_csv("comments_with_sentiment.csv")

text = " ".join(df["comment"].astype(str))

wordcloud = WordCloud(width=800, height=400).generate(text)

plt.figure()
plt.imshow(wordcloud)
plt.axis("off")
plt.savefig("wordcloud.png")

print("Wordcloud berhasil disimpan.")