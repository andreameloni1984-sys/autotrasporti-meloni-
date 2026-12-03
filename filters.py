import re
from config import KEYWORDS, MIN_RELEVANCE_SCORE

def normalize(text):
    if not text:
        return ""
    text = text.lower()
    text = re.sub(r"\s+", " ", text)
    return text.strip()

def classify(text):
    text = normalize(text)
    categories = []
    for category, words in KEYWORDS.items():
        if any(word.lower() in text for word in words):
            categories.append(category)
    return categories

def relevance_score(text):
    text = normalize(text)
    score = 0
    for words in KEYWORDS.values():
        if any(word.lower() in text for word in words):
            score += 5
    for word in ["sardegna", "autotrasporto", "artigiano", "trasporto merci"]:
        if word in text:
            score += 10
    if any(word in text for word in KEYWORDS["cisterne"][:9]):   # il proprio settore pesa di più
        score += 10
    return score


SECTOR_WORDS = ("autotrasport", "trasporto merci", "trasporto stradale", "mezzi pesanti", "autocarr",
                "veicoli industriali", "cisterna", "cisterne")
MONEY_WORDS = ("bando", "contribut", "incentiv", "agevolazion", "rimborso", "credito d'imposta",
               "credito di imposta", "fondo perduto", "finanziament", "voucher", "decontribuzion", "deduzion")


def sector_opportunity(text):
    """Qualunque aiuto (bando, contributo, rimborso...) per l'autotrasporto, nazionale o regionale."""
    text = normalize(text)
    return any(w in text for w in SECTOR_WORDS) and any(w in text for w in MONEY_WORDS)

def is_relevant(text):
    return relevance_score(text) >= MIN_RELEVANCE_SCORE

def analyze(text):
    score = relevance_score(text)
    relevant = score >= MIN_RELEVANCE_SCORE or sector_opportunity(text)
    return {"score": score, "relevant": relevant, "categories": classify(text)}
