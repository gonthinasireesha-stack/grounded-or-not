import unittest

from grounded import check


class GroundedTests(unittest.TestCase):
    def test_returns_reference_wording_exactly(self):
        self.assertEqual(
            check("The desk opens at 9 a.m.  on Mondays.", "The desk opens at 9 a.m. on MONDAYS"),
            [{
                "claim": "The desk opens at 9 a.m. on MONDAYS",
                "status": "supported",
                "evidence": "The desk opens at 9 a.m.  on Mondays.",
            }],
        )

    def test_splits_sentences_and_list_items_in_order(self):
        self.assertEqual(
            check("The workshop lasts 45 minutes. Water is provided.",
                  "1. The workshop lasts 45 minutes. Lunch is provided.\n2. Water is provided."),
            [
                {
                    "claim": "The workshop lasts 45 minutes.",
                    "status": "supported",
                    "evidence": "The workshop lasts 45 minutes.",
                },
                {
                    "claim": "Lunch is provided.",
                    "status": "unsupported",
                    "evidence": "no evidence found",
                },
                {
                    "claim": "Water is provided.",
                    "status": "supported",
                    "evidence": "Water is provided.",
                },
            ],
        )

    def test_rejects_changed_numbers_and_negation(self):
        results = check(
            "The bus route has 12 stops. Bikes are not allowed.",
            "The bus route has 15 stops. Bikes are allowed.",
        )
        self.assertEqual(
            [(result["status"], result["evidence"]) for result in results],
            [("unsupported", "no evidence found")] * 2,
        )
