from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse, HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

from app.translator import translate_to_english
from app.sentiment import analyze_sentiment

app = FastAPI()

templates = Jinja2Templates(directory="templates")


class TextRequest(BaseModel):
    text: str


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/analyze")
def analyze_text(payload: TextRequest):
    try:
        text = payload.text.strip()

        translated = translate_to_english(text)
        sentiment, confidence = analyze_sentiment(translated)

        return {
            "original_text": text,
            "translated_text": translated,
            "sentiment": sentiment,
            "confidence": round(confidence, 3)
        }

    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})
