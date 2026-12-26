"""Tests for the command line interface.

These cover the paths the README documents and the paths it implies: the
Bengali output, the list command, and observations that cannot be scored.
"""

import json

from sovereign_poultry.cli import main


def _db(tmp_path):
    return tmp_path / "db.json"


def _report(tmp_path, birds=100, sick=30, deaths=20, symptoms="respiratory", lang="en"):
    return main([
        "--db", str(_db(tmp_path)), "--lang", lang, "report",
        "--market", "Dhaka",
        "--birds", str(birds),
        "--sick", str(sick),
        "--deaths", str(deaths),
        "--symptoms", symptoms,
    ])


def _stored(tmp_path):
    path = _db(tmp_path)
    if not path.exists():
        return []
    return json.loads(path.read_text(encoding="utf-8"))


def test_report_stores_the_observation(tmp_path, capsys):
    assert _report(tmp_path) == 0
    stored = _stored(tmp_path)
    assert len(stored) == 1
    assert stored[0]["market"] == "Dhaka"
    assert stored[0]["birds"] == 100
    assert stored[0]["created_at"]
    assert stored[0]["synced"] is False


def test_list_prints_each_stored_report(tmp_path, capsys):
    _report(tmp_path)
    capsys.readouterr()
    assert main(["--db", str(_db(tmp_path)), "list"]) == 0
    out = capsys.readouterr().out
    lines = [l for l in out.strip().splitlines() if l.strip()]
    assert len(lines) == 1
    assert json.loads(lines[0])["market"] == "Dhaka"


def test_bengali_output_uses_bengali_script(tmp_path, capsys):
    assert _report(tmp_path, lang="bn") == 0
    out = capsys.readouterr().out
    assert any("ঀ" <= ch <= "৿" for ch in out), (
        "the Bengali output must be in Bengali script, not romanized")


def test_bengali_certificate_title_uses_bengali_script(tmp_path):
    _report(tmp_path, lang="bn")
    out = tmp_path / "cert.json"
    assert main(["--db", str(_db(tmp_path)), "--lang", "bn", "export",
                 "--market", "Dhaka", "--out", str(out)]) == 0
    cert = json.loads(out.read_text(encoding="utf-8"))
    assert any("ঀ" <= ch <= "৿" for ch in cert["title"])


def test_zero_birds_is_rejected(tmp_path, capsys):
    assert _report(tmp_path, birds=0, sick=0, deaths=0) != 0
    assert _stored(tmp_path) == []
    assert "birds" in capsys.readouterr().err.lower()


def test_sick_above_birds_is_rejected(tmp_path, capsys):
    assert _report(tmp_path, birds=10, sick=20, deaths=0) != 0
    assert _stored(tmp_path) == []


def test_deaths_above_sick_is_rejected(tmp_path, capsys):
    assert _report(tmp_path, birds=100, sick=5, deaths=10) != 0
    assert _stored(tmp_path) == []


def test_negative_counts_are_rejected(tmp_path, capsys):
    assert _report(tmp_path, birds=100, sick=-1, deaths=0) != 0
    assert _stored(tmp_path) == []


def test_sync_is_not_reachable_without_the_explicit_online_flag(tmp_path, capsys):
    _report(tmp_path)
    capsys.readouterr()
    rc = main(["--db", str(_db(tmp_path)), "sync"])
    assert rc == 0
    result = json.loads(capsys.readouterr().out)
    assert result["synced"] == 0
    assert _stored(tmp_path)[0]["synced"] is False


def test_sync_with_the_online_flag_marks_the_report_synced(tmp_path, capsys):
    _report(tmp_path)
    capsys.readouterr()
    rc = main(["--db", str(_db(tmp_path)), "sync", "--online"])
    assert rc == 0
    result = json.loads(capsys.readouterr().out)
    assert result["synced"] == 1
    assert _stored(tmp_path)[0]["synced"] is True
