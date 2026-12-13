"""Tests for verdicts, citation grounding and abstention."""
import unittest

from factchecker import Evidence, FIXTURES, check


class FactCheckerTests(unittest.TestCase):
    def test_supported_and_exact_citation(self):
        result = check("  alderbridge observatory ", "VIEWING   DECK SEATS", "36")
        self.assertEqual(result["verdict"], "supported")
        self.assertEqual(result["citations"], [{
            "source_id": "FIC-01",
            "source": "Alderbridge Observatory, fictional visitor guide",
            "excerpt": "The public viewing deck has 36 seats.",
        }])

    def test_contradicted(self):
        result = check("Alderbridge Observatory", "closed day", "Sunday")
        self.assertEqual(result["verdict"], "contradicted")
        self.assertEqual(result["citations"][0]["source_id"], "FIC-02")

    def test_unknown_field_and_subject(self):
        for subject, field in [
            ("Alderbridge Observatory", "ticket price"),
            ("Another Observatory", "viewing deck seats"),
        ]:
            with self.subTest(subject=subject, field=field):
                result = check(subject, field, "36")
                self.assertEqual(result["verdict"], "insufficient_evidence")
                self.assertEqual(result["citations"], [])

    def test_conflict_abstains_even_when_one_source_matches(self):
        conflict = Evidence("FIC-04", "Fictional seating plan",
                            "The public viewing deck has 30 seats.",
                            "Alderbridge Observatory", "viewing deck seats", "30")
        result = check("Alderbridge Observatory", "viewing deck seats", "36",
                       (*FIXTURES, conflict))
        self.assertEqual(result["verdict"], "insufficient_evidence")
        self.assertEqual([c["source_id"] for c in result["citations"]], ["FIC-01", "FIC-04"])

    def test_empty_input_rejected(self):
        with self.assertRaises(ValueError):
            check("   ", "viewing deck seats", "36")


if __name__ == "__main__":
    unittest.main()
