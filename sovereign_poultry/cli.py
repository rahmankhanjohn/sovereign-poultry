import argparse
import json
import sys
from datetime import datetime, timezone

from .i18n import t
from .model import InvalidObservation, level, risk_score
from .store import Store
from .sync import sync


def _level_name(level):
    return level.name


def main(argv=None):
    p = argparse.ArgumentParser(prog="sovereign-poultry")
    p.add_argument("--db", default="sovereign.db.json")
    p.add_argument("--lang", default="en", choices=["en", "bn"])
    sub = p.add_subparsers(dest="cmd", required=True)

    r = sub.add_parser("report")
    r.add_argument("--market", required=True)
    r.add_argument("--birds", type=int, required=True)
    r.add_argument("--sick", type=int, default=0)
    r.add_argument("--deaths", type=int, default=0)
    r.add_argument("--symptoms", default="")

    sub.add_parser("list")

    e = sub.add_parser("export")
    e.add_argument("--market", required=True)
    e.add_argument("--out", default=None,
                   help="write the per-market surveillance summary JSON here")
    e.add_argument("--records", default=None,
                   help="write the market's raw records as a JSON array - the "
                        "batch input for an offline model endpoint")

    a = sub.add_parser("attach")
    a.add_argument("--verdicts", required=True,
                   help="verdicts JSON from the air-gapped model endpoint: "
                        "{model: {name, sha256}, verdicts: [{report_id, "
                        "verdict, confidence}]}")

    s = sub.add_parser("sync")
    s.add_argument("--online", action="store_true",
                   help="explicitly allow the sync operation")

    args = p.parse_args(argv)
    store = Store(args.db)

    if args.cmd == "report":
        symptoms = [s for s in args.symptoms.split(",") if s]
        try:
            score = risk_score(args.birds, args.sick, args.deaths, symptoms)
        except InvalidObservation as exc:
            print("Error: %s" % exc, file=sys.stderr)
            return 2
        lvl = level(score)
        store.add({
            "market": args.market,
            "birds": args.birds,
            "sick": args.sick,
            "deaths": args.deaths,
            "symptoms": symptoms,
            "score": score,
        })
        key = {1: "alert_low", 2: "alert_medium", 3: "alert_high"}[int(lvl)]
        print(f"{lvl.name} ({score}/100): {t(args.lang, key)}")
        return 0

    if args.cmd == "list":
        for rec in store.list():
            print(json.dumps(rec, ensure_ascii=False))
        return 0

    if args.cmd == "export":
        reports = [r for r in store.list() if r.get("market") == args.market]
        if not reports:
            print("no reports", file=sys.stderr)
            return 1
        if not args.out and not args.records:
            print("nothing to write: pass --out and/or --records", file=sys.stderr)
            return 2
        if args.records:
            with open(args.records, "w", encoding="utf-8") as f:
                json.dump(reports, f, ensure_ascii=False, indent=2)
        if not args.out:
            return 0
        worst = max(r.get("score", 0) for r in reports)
        below_threshold = worst < 40
        models = []
        for r in reports:
            m = r.get("model")
            if m:
                entry = {"name": m.get("name"), "sha256": m.get("sha256")}
                if entry not in models:
                    models.append(entry)
        cert = {
            "title": t(args.lang, "cert_title" if below_threshold
                       else "cert_title_disease"),
            "market": args.market,
            "reports": len(reports),
            "report_ids": [r.get("id") for r in reports],
            "worst_score": worst,
            "below_alert_threshold": below_threshold,
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "basis": ("local triage scores only; not a laboratory result"),
            "synced": all(r.get("synced") for r in reports),
            "schema_version": 1,
            "model_verdicts": sum(1 for r in reports if r.get("model")),
            "models": models,
        }
        with open(args.out, "w", encoding="utf-8") as f:
            json.dump(cert, f, ensure_ascii=False, indent=2)
        return 0

    if args.cmd == "attach":
        with open(args.verdicts, "r", encoding="utf-8") as f:
            payload = json.load(f)
        model = payload.get("model") or {}
        verdicts = payload.get("verdicts") or []
        if not model.get("name") or not model.get("sha256") or not verdicts:
            print("verdicts file needs model.name, model.sha256 and a "
                  "non-empty verdicts list", file=sys.stderr)
            return 2
        records = store.list()
        by_id = {r.get("id"): r for r in records}
        missing = [v.get("report_id") for v in verdicts
                   if v.get("report_id") not in by_id]
        if missing:
            print("unknown report_id(s): %s"
                  % ", ".join(str(m) for m in missing), file=sys.stderr)
            return 2
        for v in verdicts:
            rec = by_id[v["report_id"]]
            rec["model"] = {
                "name": model["name"],
                "sha256": model["sha256"],
                "verdict": v.get("verdict"),
                "confidence": v.get("confidence"),
            }
        store.save(records)
        print("attached %d model verdict(s) from %s (sha256 %s)"
              % (len(verdicts), model["name"], model["sha256"]))
        return 0

    if args.cmd == "sync":
        result = sync(store, online=args.online)
        print(json.dumps(result, ensure_ascii=False))
        return 0


if __name__ == "__main__":
    sys.exit(main())
