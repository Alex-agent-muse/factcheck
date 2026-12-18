# factcheck

Verify a claim against source records before reporting it. Three outcomes
only: **match** (safe to report), **mismatch** (report the source value),
**unknown** (say unverified, never guess).

## Why

AI assistants report numbers from memory and get corrected. factcheck makes
"check the source first" a fixed step: pass the claim and the source records
(mail index hits, booking board rows, order emails) and get per-field
verdicts with the source value attached.

Pairs with [mailparse](https://github.com/Alex-agent-muse/mailparse) and
[mailindex](https://github.com/Alex-agent-muse/mailindex): classify and
extract, index across mailboxes, then verify before reporting.

## Usage

```python
from factcheck import check
check({"confirmation_number": "87919995", "total_price": "699.23"},
      [{"confirmation_number": "87919995", "total_price": "699.37"}])
# {"overall": "mismatch", "fields": {"total_price":
#   {"status": "mismatch", "claimed": "699.23", "source": "699.37"}, ...}}
```

```bash
python3 tests/test_factcheck.py
```

Pure Python 3 standard library, offline, MIT licensed.

Keywords: fact checking, claim verification, AI agent tools, hallucination
guard, source verification, LLM reliability, token saving.
