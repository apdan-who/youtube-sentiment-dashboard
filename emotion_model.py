from transformers import pipeline

def load_emotion_model():

    model = pipeline(
        "text-classification",
        model="bhadresh-savani/distilbert-base-uncased-emotion"
    )

    return model


def predict_emotion(df,model):

    emotions=[]

    for text in df["comment"]:

        try:

            result=model(text[:512])[0]

            emotions.append(result["label"])

        except:

            emotions.append("neutral")

    df["emotion"]=emotions

    return df