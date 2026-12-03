import os

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "")

DATABASE_PATH = os.getenv(
    "DATABASE_PATH",
    "data/autotrasporti.db"
)

REQUEST_TIMEOUT = int(os.getenv("REQUEST_TIMEOUT", "20"))

MIN_RELEVANCE_SCORE = int(
    os.getenv("MIN_RELEVANCE_SCORE", "35")
)

KEYWORDS = {
    # L'attività: trasporto in cisterna di sfarinati e cereali (merci alimentari sfuse)
    "cisterne": [
        "cisterna",
        "cisterne",
        "silos",
        "sfarinati",
        "farine",
        "cereali",
        "mangimi",
        "pulverulent",
        "merci sfuse",
        "rinfusa",
        "trasporto alimentare",
        "merci pericolose adr"
    ],

    "autotrasporto": [
        "autotrasporto",
        "autotrasportatori",
        "albo degli autotrasportatori",
        "albo autotrasporto",
        "trasporto merci su strada",
        "trasporto stradale",
        "trasporto merci",
        "trasportatore",
        "conto terzi",
        "conto proprio",
        "camion",
        "autocarro",
        "rimorchio",
        "semirimorchio",
        "flotta"
    ],

    "gasolio": [
        "gasolio",
        "carburante",
        "diesel",
        "accisa",
        "credito carburante",
        "rimborso accise",
        "carburanti",
        "hvo"
    ],

    "mezzi": [
        "rinnovo parco",
        "veicoli",
        "mezzi pesanti",
        "autocarri",
        "euro vi",
        "euro 6",
        "ecobonus",
        "rottamazione"
    ],

    "rimessa": [
        "rimessa",
        "deposito",
        "garage",
        "piazzale",
        "area di sosta",
        "capannone",
        "immobile",
        "terreno"
    ],

    "officina": [
        "officina",
        "attrezzature",
        "macchinari",
        "impianti",
        "beni strumentali",
        "nuova sabatini"
    ],

    "energia": [
        "energia",
        "fotovoltaico",
        "autoconsumo",
        "batterie",
        "accumulo",
        "efficientamento energetico",
        "colonnine",
        "ricarica"
    ],

    "formazione": [
        "formazione",
        "patente",
        "cqc",
        "sicurezza",
        "autisti",
        "lavoratori",
        "formazione professionale"
    ],

    "lavoro": [
        "assunzione",
        "occupazione",
        "incentivo assunzione",
        "contributo assunzioni",
        "apprendistato"
    ],

    "artigianato": [
        "artigianato",
        "impresa artigiana",
        "artigiano",
        "artigiane",
        "confartigianato",
        "cna"
    ],

    "sardegna": [
        "sardegna",
        "regione sardegna",
        "sardegnaimpresa",
        "sipes",
        "buras",
        "cagliari",
        "oristano",
        "sassari",
        "nuoro",
        "sud sardegna"
    ],

    "finanza": [
        "contributo",
        "incentivo",
        "agevolazione",
        "finanziamento",
        "credito d'imposta",
        "credito imposta",
        "fondo perduto",
        "garanzia",
        "bando",
        "voucher"
    ],

    "logistica": [
        "porto",
        "porti",
        "intermodale",
        "logistica",
        "autostrada del mare",
        "trasporto combinato",
        "toll",
        "pedaggio"
    ]
}

MAIN_CATEGORIES = {
    "cisterne": ["cisterna", "cisterne", "silos", "sfarinati", "cereali", "mangimi", "pulverulent", "rinfusa"],
    "news": ["articolo", "articoli", "news", "notizia", "notizie", "novità", "aggiornamento"],
    "contributi": ["contributo", "contributi", "fondo perduto", "contributo a fondo perduto"],
    "incentivi": ["incentivo", "incentivi", "agevolazione", "agevolazioni", "ecobonus", "bonus"],
    "bandi": ["bando", "bandi", "avviso", "avvisi", "domande", "sportello"],
    "finanziamenti": ["finanziamento", "finanziamenti", "finanziamento agevolato", "fondo di garanzia", "sabatini", "leasing"],
    "gasolio": ["gasolio", "diesel", "carburante", "carburanti", "accisa", "accise", "hvo", "rimborso carburante"],
    "mezzi": ["camion", "autocarro", "autocarri", "rimorchio", "semirimorchio", "veicoli", "flotta", "parco veicolare", "rottamazione"],
    "immobili": ["rimessa", "deposito", "garage", "piazzale", "capannone", "capannoni", "immobile", "terreno"],
    "energia": ["energia", "fotovoltaico", "autoconsumo", "batterie", "accumulo", "efficientamento", "colonnine", "ricarica"],
    "normative": ["normativa", "normative", "legge", "decreto", "decreti", "circolare", "circolari", "obbligo", "obblighi"],
    "sardegna": ["sardegna", "regione sardegna", "buras", "sardegnaimpresa", "sipes"],
    "scadenze": ["scadenza", "scadenze", "chiusura", "termine", "termini"]
}

CATEGORY_LABELS = {
    "cisterne": "🛢️ CISTERNE E SFARINATI",
    "news": "📰 NEWS",
    "contributi": "💶 CONTRIBUTI",
    "incentivi": "🎯 INCENTIVI",
    "bandi": "📋 BANDI",
    "finanziamenti": "🏦 FINANZIAMENTI",
    "gasolio": "⛽ GASOLIO",
    "mezzi": "🚚 MEZZI",
    "immobili": "🏗️ IMMOBILI",
    "energia": "⚡ ENERGIA",
    "normative": "⚖️ NORMATIVE",
    "sardegna": "🏝️ SARDEGNA",
    "scadenze": "⏰ SCADENZE"
}

IMPORTANT_WORDS = [
    "apertura",
    "aperto",
    "domande",
    "scadenza",
    "proroga",
    "rifinanziamento",
    "nuova misura",
    "nuovo bando",
    "modifica",
    "decreto",
    "circolare",
    "contributo",
    "incentivo",
    "credito",
    "rimborso"
]