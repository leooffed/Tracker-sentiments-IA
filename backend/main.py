from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from textblob import TextBlob

app = FastAPI()

# IMPORTANT: AUTORISER NEXT.js a parler a pyton
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class SentimentRequest(BaseModel):
    text: str

@app.post("/analyze")
async def analyze_sentiment(request: SentimentRequest):
    # creation d'un object Textblob avec text recu
    blob = TextBlob(request.text)

    # Analyse de la polarite (score entre -1.0 et 1.0)\
    polarity = blob.sentiment.polarity

    # Ici, tu utiliseras plus tard "TextBlod" 
    # determination du label
    status = "neutre"
    if polarity > 0.1:
        status = "positif"
    elif polarity < -0.1:
        status = "negatif"
    

    # on genere 7 scores aleatoires pour simuler une tendance
    history_score = [round(polarity * (i/5), 2) for i in range(1, 8)]

    return {
        "text": request.text,
        "sentiment": status,
        "history": history_score,
        "score": round(polarity, 2)
    }