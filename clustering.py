from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans
import pandas as pd

def comment_clustering(texts,n_clusters=3):

    vectorizer=TfidfVectorizer(max_features=1000)

    X=vectorizer.fit_transform(texts)

    kmeans=KMeans(n_clusters=n_clusters,random_state=42)

    labels=kmeans.fit_predict(X)

    return labels