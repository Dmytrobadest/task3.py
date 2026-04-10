# Програма для перекладу тексту

from googletrans import Translator, LANGUAGES

translator = Translator()


def TransLate(text, lang):
    try:
        lang = CodeLang(lang)  
        result = translator.translate(text, dest=lang)
        return result.text
    except Exception as e:
        return "Помилка перекладу: " + str(e)



def LangDetect(txt):
    try:
        detected = translator.detect(txt)
        return f"Detected(lang={detected.lang}, confidence={detected.confidence})"
    except Exception as e:
        return "Помилка визначення мови: " + str(e)



def CodeLang(lang):
    lang = lang.lower()

    
    if lang in LANGUAGES:
        return lang

    
    for code, name in LANGUAGES.items():
        if name.lower() == lang:
            return code

    return lang  



txt = "Доброго дня. Як справи?"
lang = "en"

print(txt)
print(LangDetect(txt))
print(TransLate(txt, lang))
print(CodeLang("En"))
print(CodeLang("English"))