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
    e.add_argument("--out", required=True)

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
        worst = max(r.get("score", 0) for r in reports)
        below_threshold = worst < 40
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
        }
        with open(args.out, "w", encoding="utf-8") as f:
            json.dump(cert, f, ensure_ascii=False, indent=2)
        return 0

    if args.cmd == "sync":
        result = sync(store, online=args.online)
        print(json.dumps(result, ensure_ascii=False))
        return 0


if __name__ == "__main__":
    sys.exit(main())
