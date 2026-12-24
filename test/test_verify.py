"""Comparing shown figures with figures read from official documents, on synthetic input."""
import unittest

from scripts.verify import compare

RECORD = {"rows": [{"name": "Alpha", "votes": 100, "seats": 3}, {"name": "Beta", "votes": 50, "seats": 1}],
          "valid": 150, "invalid": 5, "registered": None}


class CompareTest(unittest.TestCase):
    def test_equal_figures_match_and_absent_ones_are_listed_as_unchecked(self):
        result = compare(RECORD, {"rows": {"Alpha": {"votes": 100, "seats": 3}}, "totals": {"valid": 150}})
        self.assertEqual((result["status"], result["matched"], result["differs"]), ("partly checked", 3, []))
        self.assertEqual(result["unchecked"], ["Beta votes", "Beta seats", "Invalid ballots"])

    def test_matches_means_every_figure_was_compared(self):
        full = {"rows": {"Alpha": {"votes": 100, "seats": 3}, "Beta": {"votes": 50, "seats": 1}},
                "totals": {"valid": 150, "invalid": 5}}
        self.assertEqual(compare(RECORD, full)["status"], "matches")

    def test_reports_whether_each_side_adds_to_its_own_total(self):
        official = {"rows": {"Alpha": {"votes": 100}, "Beta": {"votes": 50}}, "totals": {"valid": 140}}
        self.assertEqual(compare(RECORD, official)["sums"], {"shown": True, "official": False})

    def test_a_sum_with_a_figure_missing_is_unknown(self):
        official = {"rows": {"Alpha": {"votes": 100}}, "totals": {"valid": 150}}
        self.assertEqual(compare(RECORD, official)["sums"], {"shown": True, "official": None})

    def test_both_figures_are_kept_where_they_differ(self):
        result = compare(RECORD, {"rows": {"Beta": {"votes": 55, "seats": None}}, "totals": {}})
        self.assertEqual(result["status"], "differs")
        self.assertEqual(result["differs"], [{"item": "Beta votes", "shown": 50, "official": 55}])
        self.assertEqual(RECORD["rows"][1]["votes"], 50)

    def test_nothing_compared_is_not_a_match(self):
        self.assertEqual(compare(RECORD, None)["status"], "not checked")

    def test_an_official_row_for_an_unknown_name_is_an_error(self):
        with self.assertRaisesRegex(ValueError, "Gamma"):
            compare(RECORD, {"rows": {"Gamma": {"votes": 1}}, "totals": {}})


if __name__ == "__main__":
    unittest.main()
