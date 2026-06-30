#!/usr/bin/env python3
"""Query the Starter Cases corpus. Stdlib only.

Usage:
  query_cases.py search "first customers saas"      [--limit N]
  query_cases.py filter [--model X] [--channel Y] [--niche Z] [--min-revenue N] [--limit N]
  query_cases.py get <id> [<id> ...]
  query_cases.py channels
  query_cases.py niches
"""
import argparse
import json
import sys
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
INDEX_PATH = DATA_DIR / "index.json"
CASES_DIR = DATA_DIR / "cases"

_SEARCH_FIELDS = ("title", "business_name", "niche", "primary_channel",
                  "product_type", "business_model")


def load_index():
    return json.loads(INDEX_PATH.read_text())


def search(keywords, limit=10):
    terms = [t.lower() for t in keywords.split() if t]
    if not terms:
        return []
    scored = []
    for rec in load_index():
        hay = " ".join(str(rec.get(f, "")) for f in _SEARCH_FIELDS).lower()
        score = sum(hay.count(t) for t in terms)
        if score:
            scored.append((score, rec))
    scored.sort(key=lambda pair: -pair[0])
    return [rec for _, rec in scored[:limit]]


def filter_cases(model=None, channel=None, niche=None, min_revenue=0, limit=50):
    out = []
    for rec in load_index():
        if model:
            haystack = f'{rec.get("business_model", "")} {rec.get("product_type", "")}'.lower()
            if model.lower() not in haystack:
                continue
        if channel and channel.lower() not in rec.get("primary_channel", "").lower():
            continue
        if niche and niche.lower() not in rec.get("niche", "").lower():
            continue
        if min_revenue and rec.get("revenue_amount", 0) < min_revenue:
            continue
        out.append(rec)
    return out[:limit]


def get_cases(ids):
    cases = []
    for cid in ids:
        path = CASES_DIR / f"{cid}.json"
        if path.exists():
            cases.append(json.loads(path.read_text()))
    return cases


def distinct(field):
    values = set()
    for rec in load_index():
        val = rec.get(field)
        if val:
            values.add(val)
    return sorted(values)


def _fmt_line(rec):
    return (f'{rec.get("id", "")}\t{rec.get("business_name", "")} — {rec.get("niche", "")} '
            f'[{rec.get("business_model", "")}] · {rec.get("primary_channel", "")} · {rec.get("revenue", "")}')


def main(argv=None):
    parser = argparse.ArgumentParser(description="Query the Starter Cases corpus.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_search = sub.add_parser("search")
    p_search.add_argument("keywords")
    p_search.add_argument("--limit", type=int, default=10)

    p_filter = sub.add_parser("filter")
    p_filter.add_argument("--model")
    p_filter.add_argument("--channel")
    p_filter.add_argument("--niche")
    p_filter.add_argument("--min-revenue", type=int, default=0)
    p_filter.add_argument("--limit", type=int, default=50)

    p_get = sub.add_parser("get")
    p_get.add_argument("ids", nargs="+")

    sub.add_parser("channels")
    sub.add_parser("niches")

    args = parser.parse_args(argv)

    if args.cmd == "search":
        for rec in search(args.keywords, args.limit):
            print(_fmt_line(rec))
    elif args.cmd == "filter":
        for rec in filter_cases(args.model, args.channel, args.niche,
                                args.min_revenue, args.limit):
            print(_fmt_line(rec))
    elif args.cmd == "get":
        json.dump(get_cases(args.ids), sys.stdout, indent=2, ensure_ascii=False)
        print()
    elif args.cmd == "channels":
        for val in distinct("primary_channel"):
            print(val)
    elif args.cmd == "niches":
        for val in distinct("niche"):
            print(val)


if __name__ == "__main__":
    main()
