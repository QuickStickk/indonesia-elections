"""Data the website reads, built from the same synthetic election as test_build."""
import unittest

from scripts.site_data import search_index, summary, with_allocation
from test_build import CONFIG, PARTIES, run


class SiteDataTest(unittest.TestCase):
    def setUp(self):
        self.records, self.report = run()

    def test_national_summary_adds_votes_and_seats_by_party(self):
        result = summary(self.records, PARTIES, CONFIG, self.report)
        self.assertEqual((result["seats"], result["validVotes"]), (2, 390))
        satu, dua = result["parties"]
        self.assertEqual((satu["id"], satu["votes"], satu["seats"], satu["meetsThreshold"]),
                         ("satu", 300, 2, True))
        self.assertAlmostEqual(dua["share"], 90 / 390)
        self.assertEqual(result["districts"][0]["seats"], {"satu": 2})
        self.assertEqual(result["findings"], 0)
        self.assertEqual(result["districts"][0]["mostVotes"], ["satu"])

    def test_a_missing_block_makes_the_national_figure_unknown(self):
        self.records[0]["parties"][1]["partyTotalVotes"] = None
        result = summary(self.records, PARTIES, CONFIG, self.report)
        self.assertIsNone(result["parties"][1]["votes"])
        self.assertIsNone(result["validVotes"])

    def test_search_index_lists_every_candidate_with_district_and_party(self):
        self.assertIn(["C", "contoh-i", "dua", False], search_index(self.records))

    def test_district_allocation_records_each_quotient_in_seat_order(self):
        record = with_allocation(self.records[0], {"satu", "dua"})
        self.assertEqual(
            [(s["party"], s["divisor"], s["quotient"]) for s in record["allocation"]],
            [("satu", 1, 300.0), ("satu", 3, 100.0)],
        )


if __name__ == "__main__":
    unittest.main()
