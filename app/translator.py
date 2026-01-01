from googletrans import Translator

translator = Translator()

def detect_language(text: str):
    return translator.detect(text).lang

def translate_to_english(text: str):
    return translator.translate(text, dest="en").text
