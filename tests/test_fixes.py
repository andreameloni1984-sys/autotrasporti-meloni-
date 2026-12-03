import importlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))


def test_long_message_is_split_under_telegram_limit(monkeypatch):
    import alerts
    sent = []
    monkeypatch.setattr(alerts, "TOKEN", "t")
    monkeypatch.setattr(alerts, "CHAT_ID", "1")
    monkeypatch.setattr(alerts, "_post", lambda text: sent.append(text) or True)
    text = "\n".join(f"• Bando numero {i} " + "x" * 400 for i in range(15))   # ~6.500 caratteri
    assert alerts.send_message(text)
    assert len(sent) == 2 and all(len(p) <= 4096 for p in sent)
    assert sent[0].startswith("(1/2)") and "Bando numero 14" in sent[1]


def test_failed_part_reports_failure(monkeypatch):
    import alerts
    monkeypatch.setattr(alerts, "TOKEN", "t")
    monkeypatch.setattr(alerts, "CHAT_ID", "1")
    monkeypatch.setattr(alerts, "_post", lambda text: False)
    assert not alerts.send_message("ciao")


def test_same_url_with_new_deadline_is_updated(tmp_path, monkeypatch):
    import config
    monkeypatch.setattr(config, "DATABASE_PATH", str(tmp_path / "db.sqlite"))
    import database
    importlib.reload(database)
    database.init_db()
    args = dict(title="Bando mezzi", url="https://x/bando", source="MIT", categories=["mezzi"], score=5)
    assert database.add_opportunity(deadline="31/12/2026", **args)
    database.mark_notified([r[0] for r in database.get_unnotified()])
    assert not database.add_opportunity(deadline="31/12/2026", **args)          # nulla di nuovo
    assert database.add_opportunity(deadline="31/01/2027", **args)              # scadenza cambiata
    rows = database.get_unnotified()
    assert len(rows) == 1 and rows[0][6] == "31/01/2027"


def test_national_trucking_aid_is_relevant_even_with_low_score():
    from filters import analyze
    r = analyze("Decreto MIT: contributo per gli investimenti delle imprese di autotrasporto, domande dal 10 gennaio")
    assert r["relevant"] and "autotrasporto" in r["categories"]


def test_tanker_sector_is_recognised():
    from filters import analyze
    r = analyze("Bando per il rinnovo dei semirimorchi cisterna per sfarinati e cereali: contributo a fondo perduto")
    assert r["relevant"] and "cisterne" in r["categories"]
    assert not analyze("Concerto di Natale in piazza a Cagliari")["relevant"]
