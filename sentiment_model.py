import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB

from sklearn.metrics import accuracy_score,classification_report,confusion_matrix


def train_model():

    data = pd.read_csv("data/training_sentiment.csv")

    X = data["text"]
    y = data["sentiment"]

    vectorizer = TfidfVectorizer()

    X_vec = vectorizer.fit_transform(X)

    X_train,X_test,y_train,y_test = train_test_split(
        X_vec,y,test_size=0.2,random_state=42
    )

    model = MultinomialNB()

    model.fit(X_train,y_train)

    y_pred = model.predict(X_test)

    acc = accuracy_score(y_test,y_pred)

    report = classification_report(y_test,y_pred)

    cm = confusion_matrix(y_test,y_pred)

    return model,vectorizer,acc,report,cm