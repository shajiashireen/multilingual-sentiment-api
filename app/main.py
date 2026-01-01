from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi import Request
from pydantic import BaseModel

from app.translator import translate_to_english, detect_language
from app.sentiment import analyze_sentiment

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

class TextRequest(BaseModel):
    text: str


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/analyze")
def analyze(payload: TextRequest):
    text = payload.text
    lang = detect_language(text)
    translated = translate_to_english(text)
    sentiment, confidence = analyze_sentiment(translated)

    return {
        "original_text": text,
        "detected_language": lang,
        "translated_text": translated,
        "sentiment": sentiment,
        "confidence": confidence
    }
