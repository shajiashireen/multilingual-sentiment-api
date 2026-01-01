from transformers import pipeline

lang_detector = pipeline(
    "text-classification",
    model="papluca/xlm-roberta-base-language-detection"
)

def detect_language(text: str) -> str:
    if not text.strip():
        return "Unknown"

    result = lang_detector(text)[0]
    return result["label"]
