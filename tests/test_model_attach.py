"""Tests for the v0.2 model seams: records-dump export, schema_version, and
verdict attachment from an air-gapped model endpoint."""

import json

from sovereign_poultry.cli import main

from test_certificate import _report, _export  # reuse the helpers


def _report_db(db, birds=1000, sick=0, deaths=0, symptoms=""):
    return _report(db, birds, sick, deaths, symptoms)


def _verdicts_file(path, report_ids, name="qwen2.5-3b-instruct",
                   sha256="abc123", verdict="consistent with mild illness"):
    payload = {
        "model": {"name": name, "sha256": sha256},
        "verdicts": [
            {"report_id": rid, "verdict": verdict, "confidence": 0.7}
            for rid in report_ids
        ],
    }
    with open(path, "w", encoding="utf-8") as f:
        json.dump(payload, f)
    return path


def test_new_records_carry_schema_version(tmp_path):
    db = tmp_path / "db.json"
    main(["--db", str(db), "report", "--market", "Dhaka",
          "--birds", "1000", "--sick", "10"])
    with open(db, encoding="utf-8") as f:
        recs = json.load(f)
    assert recs and recs[0]["schema_version"] == 1


def test_records_dump_writes_the_markets_raw_records(tmp_path):
    db = tmp_path / "db.json"
    main(["--db", str(db), "report", "--market", "Dhaka",
          "--birds", "1000", "--sick", "10"])
    main(["--db", str(db), "report", "--market", "Dhaka",
          "--birds", "900", "--sick", "5", "--deaths", "2"])
    main(["--db", str(db), "report", "--market", "Other",
          "--birds", "500", "--sick", "1"])
    dump = tmp_path / "records.json"
    rc = main(["--db", str(db), "export", "--market", "Dhaka",
               "--records", str(dump)])
    assert rc == 0
    with open(dump, encoding="utf-8") as f:
        recs = json.load(f)
    assert len(recs) == 2
    assert all(r["market"] == "Dhaka" for r in recs)


def test_records_mode_does_not_require_out(tmp_path):
    db = tmp_path / "db.json"
    _report_db(db)
    rc = main(["--db", str(db), "export", "--market", "Dhaka",
               "--records", str(tmp_path / "r.json")])
    assert rc == 0
    assert not (tmp_path / "summary.json").exists()


def test_export_without_out_or_records_is_an_error(tmp_path):
    db = tmp_path / "db.json"
    _report_db(db)
    rc = main(["--db", str(db), "export", "--market", "Dhaka"])
    assert rc == 2


def test_attach_puts_the_model_block_on_records(tmp_path):
    db = tmp_path / "db.json"
    main(["--db", str(db), "report", "--market", "Dhaka",
          "--birds", "1000", "--sick", "10"])
    main(["--db", str(db), "report", "--market", "Dhaka",
          "--birds", "900", "--sick", "5"])
    with open(db, encoding="utf-8") as f:
        ids = [r["id"] for r in json.load(f)]
    vf = _verdicts_file(tmp_path / "verdicts.json", ids)
    rc = main(["--db", str(db), "attach", "--verdicts", str(vf)])
    assert rc == 0
    with open(db, encoding="utf-8") as f:
        recs = json.load(f)
    assert all(r["model"]["name"] == "qwen2.5-3b-instruct" for r in recs)
    assert all(r["model"]["sha256"] == "abc123" for r in recs)
    assert all(r["model"]["verdict"] for r in recs)


def test_attach_rejects_unknown_report_ids_without_partial_writes(tmp_path):
    db = tmp_path / "db.json"
    main(["--db", str(db), "report", "--market", "Dhaka",
          "--birds", "1000", "--sick", "10"])
    vf = _verdicts_file(tmp_path / "verdicts.json", ["no-such-id"])
    rc = main(["--db", str(db), "attach", "--verdicts", str(vf)])
    assert rc == 2
    with open(db, encoding="utf-8") as f:
        recs = json.load(f)
    assert all("model" not in r for r in recs)


def test_export_surfaces_model_provenance_after_attach(tmp_path):
    db = tmp_path / "db.json"
    main(["--db", str(db), "report", "--market", "Dhaka",
          "--birds", "1000", "--sick", "10"])
    main(["--db", str(db), "report", "--market", "Dhaka",
          "--birds", "900", "--sick", "5", "--deaths", "2"])
    with open(db, encoding="utf-8") as f:
        ids = [r["id"] for r in json.load(f)]
    vf = _verdicts_file(tmp_path / "verdicts.json", ids)
    main(["--db", str(db), "attach", "--verdicts", str(vf)])
    out = tmp_path / "cert.json"
    assert main(["--db", str(db), "export", "--market", "Dhaka",
                 "--out", str(out)]) == 0
    with open(out, encoding="utf-8") as f:
        cert = json.load(f)
    assert cert["model_verdicts"] == 2
    assert cert["models"] == [{"name": "qwen2.5-3b-instruct",
                               "sha256": "abc123"}]
