from transformers import pipeline

sentiment_model = pipeline(
    "sentiment-analysis",
    model="indobenchmark/indobert-base-p1"
)

def predict_sentiment(text):
    result = sentiment_model(text[:512])[0]
    return result["label"]