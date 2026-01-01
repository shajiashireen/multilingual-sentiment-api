from textblob import TextBlob

def analyze_sentiment(text: str):
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity

    if polarity > 0.1:
        return "Positive 😊", round(polarity, 2)
    elif polarity < -0.1:
        return "Negative 😞", round(abs(polarity), 2)
    else:
        return "Neutral 😐", 0.0
