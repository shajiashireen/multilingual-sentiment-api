from transformers import pipeline

translator = pipeline(
    "translation",
    model="facebook/nllb-200-distilled-600M",
    src_lang="auto",
    tgt_lang="eng_Latn"
)

def translate_to_english(text: str) -> str:
    if not text.strip():
        return ""

    result = translator(text, max_length=512)
    return result[0]["translation_text"]
