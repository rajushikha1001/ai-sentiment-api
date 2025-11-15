from transformers import pipeline
from app.config import MODEL_NAME

sentiment_pipeline = pipeline("sentiment-analysis", model=MODEL_NAME)

def analyze_sentiment(text: str):
    result = sentiment_pipeline(text)[0]
    return result
