from sklearn.feature_extraction.text import CountVectorizer
import pandas as pd

def top_words(df,label,n=20):

    text = df[df["sentiment"]==label]["comment"]

    vectorizer = CountVectorizer()

    X = vectorizer.fit_transform(text)

    words = vectorizer.get_feature_names_out()

    counts = X.toarray().sum(axis=0)

    df_words = pd.DataFrame({
        "word":words,
        "count":counts
    })

    df_words = df_words.sort_values("count",ascending=False)

    return df_words.head(n)