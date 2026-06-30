#!/usr/bin/env python3
"""Build a compact index.json from the case JSON files. Stdlib only."""
import json
import re
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
CASES_DIR = DATA_DIR / "cases"
INDEX_PATH = DATA_DIR / "index.json"


def format_revenue(rev):
    rev = rev or {}
    amount = (rev.get("amount") or "").strip()
    period = (rev.get("period") or "").strip()
    rtype = (rev.get("type") or "").strip()
    out = amount
    if period:
        out = f"{out}/{period}" if out else period
    if rtype:
        out = f"{out} {rtype}".strip()
    return out


def parse_amount(text):
    if not text:
        return 0
    cleaned = text.replace(",", "")
    match = re.search(r"\$?\s*([\d.]+)\s*(million\b|thousand\b|[MmKk]\b)?", cleaned)
    if not match:
        return 0
    num = float(match.group(1))
    unit = (match.group(2) or "").lower()
    if unit in ("m", "million"):
        num *= 1_000_000
    elif unit in ("k", "thousand"):
        num *= 1_000
    return int(num)


def build_record(case):
    ca = case.get("customer_acquisition") or {}
    rev = case.get("revenue") or {}
    return {
        "id": case.get("id", ""),
        "title": case.get("title", ""),
        "business_name": case.get("business_name", ""),
        "niche": case.get("niche", ""),
        "business_model": case.get("business_model", ""),
        "product_type": case.get("product_type", ""),
        "primary_channel": ca.get("primary_channel", "") or "",
        "revenue": format_revenue(rev),
        "revenue_amount": parse_amount(rev.get("amount", "")),
        "tools_used": case.get("tools_used", []),
    }


def build_index():
    records = []
    for path in sorted(CASES_DIR.glob("*.json")):
        case = json.loads(path.read_text())
        records.append(build_record(case))
    INDEX_PATH.write_text(json.dumps(records, indent=2, ensure_ascii=False))
    return records


if __name__ == "__main__":
    recs = build_index()
    print(f"Wrote {len(recs)} records to {INDEX_PATH}")
