from fastapi import FastAPI
from app.schemas import SentimentRequest, SentimentResponse
from app.services.sentiment_service import analyze_sentiment

app = FastAPI(title="Sentiment Analyzer API")

@app.get("/")
def root():
    return {"message": "Sentiment Analyzer API is running"}

@app.post("/analyze", response_model=SentimentResponse)
def analyze_text(request: SentimentRequest):
    result = analyze_sentiment(request.text)
    return SentimentResponse(text=request.text, sentiment=result["label"], score=result["score"])
