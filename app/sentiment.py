from transformers import pipeline

sentiment_pipeline = pipeline(
    "sentiment-analysis",
    model="distilbert-base-uncased-finetuned-sst-2-english"
)

def analyze_sentiment(text: str):
    if not text.strip():
        return "Neutral 😐", 0.0

    result = sentiment_pipeline(text)[0]
    label = result["label"]
    score = float(result["score"])

    if label == "POSITIVE":
        return "Positive 😊", score
    elif label == "NEGATIVE":
        return "Negative 😞", score
    else:
        return "Neutral 😐", score
