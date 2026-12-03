import os
import requests
from database import get_unnotified, mark_notified

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "")


TELEGRAM_LIMIT = 4000   # Telegram accetta al massimo 4096 caratteri per messaggio


def split_message(text, limit=TELEGRAM_LIMIT):
    """Divide un testo lungo in pezzi sotto il limite di Telegram, tagliando tra una riga e l'altra."""
    parts, current = [], ""
    for line in text.split("\n"):
        while len(line) > limit:                  # riga lunghissima: tagliata a forza
            if current:
                parts.append(current)
                current = ""
            parts.append(line[:limit])
            line = line[limit:]
        candidate = f"{current}\n{line}" if current else line
        if len(candidate) > limit:
            parts.append(current)
            current = line
        else:
            current = candidate
    if current:
        parts.append(current)
    return parts or [""]


def _post(text):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    try:
        response = requests.post(
            url,
            json={"chat_id": CHAT_ID, "text": text, "disable_web_page_preview": True},
            timeout=20
        )
        response.raise_for_status()
        return True
    except requests.RequestException:
        return False


def send_message(text):
    """Invia il testo (diviso in più messaggi se troppo lungo). True solo se arrivano tutti."""
    if not TOKEN or not CHAT_ID:
        return False
    parts = split_message(text)
    for i, part in enumerate(parts, 1):
        if len(parts) > 1:
            part = f"({i}/{len(parts)})\n{part}"
        if not _post(part):
            return False
    return True


def send_unnotified():
    rows = get_unnotified()

    if not rows:
        return 0

    sent_ids = []

    for row in rows:
        (
            item_id,
            title,
            url,
            source,
            categories,
            score,
            deadline,
            status,
            benefit
        ) = row

        message = (
            f"🚛 AUTOTRASPORTI MELONI\n\n"
            f"{title}\n"
            f"Fonte: {source}\n"
            f"Score: {score}\n"
            f"Stato: {status}\n"
            f"Link: {url}"
        )

        if send_message(message):
            sent_ids.append(item_id)

    mark_notified(sent_ids)
    return len(sent_ids)
