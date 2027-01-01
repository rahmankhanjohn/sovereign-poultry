import json
from sovereign_poultry.cli import main


def test_report_and_score(tmp_path, capsys):
    rc = main(["--db", str(tmp_path / "db.json"), "report", "--market", "Dhaka", "--birds", "100", "--sick", "30", "--deaths", "20", "--symptoms", "respiratory,sudden_death"])
    assert rc == 0
    out = capsys.readouterr().out
    assert "HIGH" in out


def test_export_certificate(tmp_path):
    db = tmp_path / "db.json"
    main(["--db", str(db), "report", "--market", "Dhaka", "--birds", "1000", "--sick", "0", "--deaths", "0"])
    rc = main(["--db", str(db), "export", "--market", "Dhaka", "--out", str(tmp_path / "cert.json")])
    assert rc == 0
    cert = json.loads((tmp_path / "cert.json").read_text())
    assert cert["market"] == "Dhaka"
    assert "below_alert_threshold" in cert
