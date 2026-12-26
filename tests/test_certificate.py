"""Tests for the certificate export.

The export used to write a document titled "Disease-Free Compliance
Certificate" no matter what the evidence said, and to hard-code
"sovereign": true. A certificate that cannot be false is not a certificate.
"""

import json

from sovereign_poultry.cli import main


def _report(db, birds, sick, deaths, symptoms=""):
    return main([
        "--db", str(db), "report",
        "--market", "Dhaka",
        "--birds", str(birds),
        "--sick", str(sick),
        "--deaths", str(deaths),
        "--symptoms", symptoms,
    ])


def _export(db, out, market="Dhaka"):
    return main(["--db", str(db), "export", "--market", market, "--out", str(out)])


def test_a_disease_free_market_gets_the_disease_free_title(tmp_path):
    db = tmp_path / "db.json"
    _report(db, 1000, 0, 0)
    out = tmp_path / "cert.json"
    assert _export(db, out) == 0
    cert = json.loads(out.read_text(encoding="utf-8"))
    assert cert["below_alert_threshold"] is True
    assert "Disease-Free" in cert["title"]


def test_a_diseased_market_does_not_get_a_disease_free_title(tmp_path):
    db = tmp_path / "db.json"
    _report(db, 100, 40, 30, "respiratory,sudden_death")
    out = tmp_path / "cert.json"
    assert _export(db, out) == 0
    cert = json.loads(out.read_text(encoding="utf-8"))
    assert cert["below_alert_threshold"] is False
    assert "Disease-Free" not in cert["title"]


def test_the_certificate_does_not_assert_sovereignty(tmp_path):
    """Nothing in the run proves sovereignty, so the export must not claim it."""
    db = tmp_path / "db.json"
    _report(db, 1000, 0, 0)
    out = tmp_path / "cert.json"
    _export(db, out)
    cert = json.loads(out.read_text(encoding="utf-8"))
    assert "sovereign" not in cert


def test_the_certificate_says_what_it_is_based_on(tmp_path):
    db = tmp_path / "db.json"
    _report(db, 1000, 0, 0)
    out = tmp_path / "cert.json"
    _export(db, out)
    cert = json.loads(out.read_text(encoding="utf-8"))
    assert "not a laboratory" in cert["basis"].lower()


def test_the_certificate_is_traceable_to_the_reports(tmp_path):
    db = tmp_path / "db.json"
    _report(db, 1000, 0, 0)
    _report(db, 1000, 1, 0)
    out = tmp_path / "cert.json"
    _export(db, out)
    cert = json.loads(out.read_text(encoding="utf-8"))
    assert cert["reports"] == 2
    assert len(cert["report_ids"]) == 2
    assert cert["generated_at"]


def test_export_without_reports_fails(tmp_path):
    db = tmp_path / "db.json"
    out = tmp_path / "cert.json"
    assert _export(db, out) == 1
    assert not out.exists()
