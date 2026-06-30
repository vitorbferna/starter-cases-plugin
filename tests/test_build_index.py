import json
from pathlib import Path
import importlib.util

SCRIPT = Path(__file__).resolve().parent.parent / "skills" / "starter-cases" / "scripts" / "build_index.py"
DATA = Path(__file__).resolve().parent.parent / "skills" / "starter-cases" / "data"

def _load():
    spec = importlib.util.spec_from_file_location("build_index", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def test_format_revenue():
    m = _load()
    assert m.format_revenue({"amount": "$11,000", "period": "month", "type": "MRR"}) == "$11,000/month MRR"
    assert m.format_revenue({"amount": "$440,000", "period": "month", "type": "total"}) == "$440,000/month total"
    assert m.format_revenue({}) == ""

def test_parse_amount():
    m = _load()
    assert m.parse_amount("$45K") == 45000
    assert m.parse_amount("$11 million") == 11000000
    assert m.parse_amount("$1.5M") == 1500000
    assert m.parse_amount("$10M+") == 10000000
    assert m.parse_amount("almost $100,000") == 100000
    assert m.parse_amount(None) == 0
    assert m.parse_amount("") == 0
    assert m.parse_amount("$500 monthly") == 500
    assert m.parse_amount("$2,000 made in a month") == 2000

def test_build_record_defaults_missing_primary_channel():
    m = _load()
    rec = m.build_record({"id": "x", "customer_acquisition": {}, "revenue": {}})
    assert rec["primary_channel"] == ""
    assert rec["revenue_amount"] == 0
    assert rec["tools_used"] == []

def test_build_index_writes_all_cases():
    m = _load()
    records = m.build_index()
    assert len(records) == 163
    index = json.loads((DATA / "index.json").read_text())
    assert len(index) == 163
    required = {"id", "title", "business_name", "niche", "business_model",
                "product_type", "primary_channel", "revenue", "revenue_amount", "tools_used"}
    for rec in index:
        assert required <= set(rec.keys())
        assert rec["id"]
