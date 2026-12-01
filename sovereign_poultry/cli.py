import argparse
import json
import sys

from .i18n import t
from .model import level, risk_score
from .store import Store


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

    args = p.parse_args(argv)
    store = Store(args.db)

    if args.cmd == "report":
        symptoms = [s for s in args.symptoms.split(",") if s]
        score = risk_score(args.birds, args.sick, args.deaths, symptoms)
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
        cert = {
            "market": args.market,
            "reports": len(reports),
            "worst_score": worst,
            "disease_free": worst < 40,
            "title": t(args.lang, "cert_title"),
            "sovereign": True,
            "synced": all(r.get("synced") for r in reports),
        }
        with open(args.out, "w", encoding="utf-8") as f:
            json.dump(cert, f, ensure_ascii=False, indent=2)
        return 0


if __name__ == "__main__":
    sys.exit(main())
