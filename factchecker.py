"""Offline evidence checking over explicitly fictional records."""
import argparse
from dataclasses import asdict, dataclass
import json
from typing import Iterable


@dataclass(frozen=True)
class Evidence:
    source_id: str
    source: str
    excerpt: str
    subject: str
    field: str
    value: str


FIXTURES = (
    Evidence("FIC-01", "Alderbridge Observatory, fictional visitor guide",
             "The public viewing deck has 36 seats.",
             "Alderbridge Observatory", "viewing deck seats", "36"),
    Evidence("FIC-02", "Alderbridge Observatory, fictional visitor guide",
             "The observatory closes on Mondays.",
             "Alderbridge Observatory", "closed day", "Monday"),
    Evidence("FIC-03", "Juniper Ferry, fictional timetable",
             "The first departure is at 08:30.",
             "Juniper Ferry", "first departure", "08:30"),
)


def normalize(text: str) -> str:
    return " ".join(text.casefold().split())


def check(
    subject: str, field: str, value: str, records: Iterable[Evidence] = FIXTURES
) -> dict:
    """Retrieve matching facts, then compare the recorded and claimed values."""
    key = (normalize(subject), normalize(field))
    claim = normalize(value)
    if not all((*key, claim)):
        raise ValueError("subject, field, and value must not be empty")

    matches = sorted(
        (r for r in records if (normalize(r.subject), normalize(r.field)) == key),
        key=lambda r: r.source_id,
    )
    values = {normalize(r.value) for r in matches}
    if not values:
        verdict, reason = "insufficient_evidence", "No fixture covers this subject and field."
    elif len(values) > 1:
        verdict, reason = "insufficient_evidence", "Matching sources disagree."
    elif claim in values:
        verdict, reason = "supported", "The claimed value matches the retrieved evidence."
    else:
        verdict, reason = "contradicted", "The retrieved evidence records a different value."

    return {
        "verdict": verdict,
        "reason": reason,
        "claim": {"subject": subject, "field": field, "value": value},
        "citations": [
            {k: v for k, v in asdict(r).items() if k in {"source_id", "source", "excerpt"}}
            for r in matches
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("subject")
    parser.add_argument("field")
    parser.add_argument("value")
    args = parser.parse_args()
    try:
        result = check(args.subject, args.field, args.value)
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
