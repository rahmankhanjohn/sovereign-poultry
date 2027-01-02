import json
import os
import uuid
from datetime import datetime, timezone

# Record schema version. Records written before this field existed are
# version 1 implicitly; a missing key must never break a read.
SCHEMA_VERSION = 1


class Store:
    def __init__(self, path):
        self.path = str(path)

    def _load(self):
        if not os.path.exists(self.path):
            return []
        with open(self.path, "r", encoding="utf-8") as f:
            return json.load(f)

    def _save(self, data):
        tmp = self.path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        os.replace(tmp, self.path)

    def add(self, report: dict) -> dict:
        data = self._load()
        rec = {
            "id": str(uuid.uuid4()),
            "schema_version": SCHEMA_VERSION,
            "created_at": datetime.now(timezone.utc).isoformat(),
            "synced": False,
            **report,
        }
        data.append(rec)
        self._save(data)
        return rec

    def save(self, data):
        """Persist a full list of records."""
        self._save(data)

    def list(self):
        return self._load()
