import json
from sovereign_poultry.store import Store


def test_add_and_list(tmp_path):
    s = Store(tmp_path / "data.json")
    s.add({"market": "Dhaka", "birds": 100, "sick": 2, "deaths": 0, "symptoms": []})
    reports = s.list()
    assert len(reports) == 1
    assert reports[0]["market"] == "Dhaka"


def test_persistence(tmp_path):
    p = tmp_path / "data.json"
    s = Store(p)
    s.add({"market": "Comilla", "birds": 50, "sick": 1, "deaths": 0, "symptoms": []})
    s2 = Store(p)
    assert len(s2.list()) == 1
