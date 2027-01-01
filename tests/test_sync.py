"""Tests for the sync stub.

The stub reported that it had synced a report and then saved a fresh,
unmodified list, so the flag never reached disk. It reported work it had not
done.
"""

from sovereign_poultry.store import Store
from sovereign_poultry.sync import sync


def _store(tmp_path):
    s = Store(tmp_path / "db.json")
    s.add({"market": "Dhaka", "birds": 100, "sick": 2, "deaths": 0,
           "symptoms": [], "score": 10})
    return s


def test_online_sync_persists_the_synced_flag(tmp_path):
    s = _store(tmp_path)
    result = sync(s, online=True)
    assert result["synced"] == 1
    reloaded = Store(tmp_path / "db.json").list()
    assert reloaded[0]["synced"] is True


def test_offline_sync_changes_nothing(tmp_path):
    s = _store(tmp_path)
    result = sync(s, online=False)
    assert result["synced"] == 0
    assert "reason" in result
    reloaded = Store(tmp_path / "db.json").list()
    assert reloaded[0]["synced"] is False


def test_syncing_twice_syncs_nothing_the_second_time(tmp_path):
    s = _store(tmp_path)
    sync(s, online=True)
    result = sync(s, online=True)
    assert result["synced"] == 0
