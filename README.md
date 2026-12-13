# FactChecker: evidence and verdict demo

This standalone, offline demo checks structured claims against a small set of **fictional** source records. It shows the retrieved excerpt with its source ID and distinguishes disagreement from missing evidence. It contains no private project files or history and needs no credentials, packages, or network access.

## Two-minute walkthrough

With Python 3.10 or newer:

```bash
python3 factchecker.py "Alderbridge Observatory" "viewing deck seats" 36
python3 factchecker.py "Alderbridge Observatory" "viewing deck seats" 50
python3 factchecker.py "Alderbridge Observatory" "ticket price" 10
python3 -m unittest -v
```

| Claim | Verdict | Why |
| --- | --- | --- |
| The deck has 36 seats | `supported` | FIC-01 records 36 seats. |
| The deck has 50 seats | `contradicted` | FIC-01 records a different value. |
| A ticket costs 10 | `insufficient_evidence` | No fixture lists a price. |

## How it works

1. Normalize case and whitespace, then retrieve all records matching the claim's subject and field.
2. Compare the claimed value with the retrieved values. Abstain if no matching evidence exists or the matching sources disagree.
3. Return a JSON result with the verdict, reason, and cited source excerpts.

This is a deterministic evidence-checking baseline, **not live fact-checking or an LLM**. It does not parse arbitrary prose, validate source credibility, or infer that different units and phrases mean the same thing. “Supported” means supported by the included fictional fixtures only.
