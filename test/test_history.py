"""Calculated fields and province grouping, on synthetic input."""
import unittest

from scripts.history_view import derive, province_of


class DeriveTest(unittest.TestCase):
    def test_share_and_turnout_are_calculated_beside_the_sourced_values(self):
        record = derive({"rows": [{"name": "A", "votes": 60}], "valid": 80, "invalid": 20,
                         "cast": None, "registered": 200})
        self.assertEqual(record["rows"][0]["share"], 0.75)
        self.assertEqual(record["turnout"], 0.5)
        self.assertIsNone(record["cast"])

    def test_unknown_invalid_ballots_leave_turnout_unknown(self):
        record = derive({"rows": [], "valid": 80, "invalid": None, "cast": None, "registered": 200})
        self.assertIsNone(record["turnout"])

    def test_a_district_id_names_its_province(self):
        self.assertEqual(province_of("jawa-barat-xi"), "jawa-barat")
        self.assertEqual(province_of("papua-barat-daya"), "papua-barat-daya")


if __name__ == "__main__":
    unittest.main()
