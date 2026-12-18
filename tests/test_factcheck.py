import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))
from factcheck import check

def test_match():
    r = check({"confirmation_number": "87919995", "total_price": "699.23"},
              [{"confirmation_number": "87919995", "total_price": "699.23"}])
    assert r["overall"] == "match"

def test_mismatch():
    r = check({"total_price": "699.23"}, [{"total_price": "699.37"}])
    assert r["overall"] == "mismatch"
    assert r["fields"]["total_price"]["source"] == "699.37"

def test_unknown():
    r = check({"total_price": "699.23"}, [{"confirmation_number": "1"}])
    assert r["overall"] == "unknown"

if __name__ == "__main__":
    test_match(); test_mismatch(); test_unknown()
    print("all tests passed")
