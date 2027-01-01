"""Offline-first sync stub.

Core operation never touches the network. Sync only runs when explicitly
invoked with --online, and is a no-op placeholder until a real endpoint exists.
Designed to be wrapped by airgap-ai-stack attestation later.
"""


def sync(store, online: bool = False):
    if not online:
        return {"synced": 0, "reason": "offline mode: no network egress"}
    data = store.list()
    reports = [r for r in data if not r.get("synced")]
    # Real implementation would POST to a sovereign endpoint here.
    for r in reports:
        r["synced"] = True
    store.save(data)
    return {"synced": len(reports)}
