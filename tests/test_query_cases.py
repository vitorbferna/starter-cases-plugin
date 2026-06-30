from pathlib import Path
import importlib.util

SCRIPT = Path(__file__).resolve().parent.parent / "skills" / "starter-cases" / "scripts" / "query_cases.py"

def _load():
    spec = importlib.util.spec_from_file_location("query_cases", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def test_search_returns_ranked_records():
    m = _load()
    results = m.search("SaaS", limit=5)
    assert isinstance(results, list)
    assert 1 <= len(results) <= 5
    assert all("id" in r for r in results)
    blob = " ".join(str(results[0].get(f, "")) for f in
                    ("title", "business_name", "niche", "primary_channel",
                     "product_type", "business_model")).lower()
    assert "saas" in blob

def test_search_no_match_returns_empty():
    m = _load()
    assert m.search("zzzznotarealterm") == []

def test_filter_by_min_revenue():
    m = _load()
    results = m.filter_cases(min_revenue=100000)
    assert len(results) > 0
    assert all(r["revenue_amount"] >= 100000 for r in results)

def test_get_cases_returns_full_dicts():
    m = _load()
    first_id = m.search("SaaS", limit=1)[0]["id"]
    cases = m.get_cases([first_id])
    assert len(cases) == 1
    # full case has fields the index does not
    assert "customer_acquisition" in cases[0]
    assert "growth_tactics" in cases[0]

def test_get_cases_ignores_unknown_id():
    m = _load()
    assert m.get_cases(["definitely-not-an-id"]) == []

def test_distinct_niches_nonempty():
    m = _load()
    niches = m.distinct("niche")
    assert len(niches) > 1
    assert niches == sorted(niches)
