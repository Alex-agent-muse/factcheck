#!/usr/bin/env python3
"""factcheck: verify a claim against source records before reporting it.

An assistant about to report a number or status first checks it against the
source of truth (mail index, booking board JSON, any key-value record set).
Three outcomes only:
  - match:    claim equals source value -> safe to report
  - mismatch: source has a different value -> report the source value
  - unknown:  no source record -> say unverified, never guess
"""
import json, sys

def check(claim, sources):
    """claim: dict of field->value. sources: list of dicts (records).
    Returns per-field verdicts using the first source that has the field."""
    verdicts = {}
    for field, value in claim.items():
        found = None
        for src in sources:
            if src.get(field) is not None:
                found = src[field]
                break
        if found is None:
            verdicts[field] = {"status": "unknown", "claimed": value, "source": None}
        elif str(found) == str(value):
            verdicts[field] = {"status": "match", "claimed": value, "source": found}
        else:
            verdicts[field] = {"status": "mismatch", "claimed": value, "source": found}
    overall = ("mismatch" if any(v["status"] == "mismatch" for v in verdicts.values())
               else "unknown" if any(v["status"] == "unknown" for v in verdicts.values())
               else "match")
    return {"overall": overall, "fields": verdicts}

def check_against_index(identifier, claim, index):
    """Verify claim fields against mail-index hits for an identifier.
    Presence in the index confirms existence + mailbox; field values are
    checked against any record dicts the caller merged from boards/mail."""
    hits = index.search(identifier)
    result = check(claim, hits)
    result["identifier"] = identifier
    result["found_in"] = [{"mailbox": h["mailbox"], "subject": h["subject"], "date": h["date"]} for h in hits]
    if not hits:
        result["overall"] = "unknown"
    return result

if __name__ == "__main__":
    claim = json.loads(sys.argv[1])
    sources = json.loads(sys.argv[2])
    print(json.dumps(check(claim, sources), ensure_ascii=False, indent=2))
