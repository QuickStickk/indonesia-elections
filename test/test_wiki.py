"""Reading result tables, on synthetic tables."""
import unittest

from scripts.sources.html_tables import tables
from scripts.sources.wiki_results import check, governors, national, provinces

LEGISLATIVE = [
    ["", "", "", "", "", "", ""],
    ["Party", "Party", "Votes", "%", "Seats", "Seats", "Seats"],
    ["Party", "Party", "Votes", "%", "Elected", "Appointed", "Total"],
    ["", "Alpha", "1,200", "60.00", "6", "2", "8"],
    ["", "Beta", "800", "40.00", "4", "", "4"],
    ["Total", "Total", "2,000", "100.00", "10", "2", "12"],
    ["Registered voters/turnout", "Registered voters/turnout", "2,500", "\u2013", "", "", ""],
    ["Source: x", "Source: x", "Source: x", "Source: x", "Source: x", "Source: x", "Source: x"],
]
PAIRS = [
    ["Candidate", "Candidate", "Running mate", "Party", "First round", "First round", "Second round", "Second round"],
    ["Candidate", "Candidate", "Running mate", "Party", "Votes", "%", "Votes", "%"],
    ["", "Ani", "Budi", "Alpha", "60", "60.00", "70", "70.00"],
    ["", "Citra", "Dewi", "Beta", "40", "40.00", "30", "30.00"],
    ["Total", "Total", "Total", "Total", "100", "100.00", "100", "100.00"],
    ["Invalid/blank votes", "Invalid/blank votes", "Invalid/blank votes", "Invalid/blank votes", "5", "", "4", ""],
]


class NationalTest(unittest.TestCase):
    def test_elected_appointed_and_totals_are_read_separately(self):
        result = national(LEGISLATIVE)
        self.assertEqual(result["rows"][0], {"name": "Alpha", "votes": 1200, "seats": 6, "appointed": 2})
        self.assertEqual(result["rows"][1], {"name": "Beta", "votes": 800, "seats": 4, "appointed": None})
        self.assertEqual((result["valid"], result["registered"], result["invalid"]), (2000, 2500, None))
        self.assertEqual((result["elected"], result["appointed"]), (10, 2))
        self.assertEqual(check(result), [])

    def test_each_round_is_its_own_column(self):
        second = national(PAIRS, column=6)
        self.assertEqual(second["rows"][0], {"name": "Ani", "runningMate": "Budi", "party": "Alpha", "votes": 70})
        self.assertEqual((second["valid"], second["invalid"]), (100, 4))

    def test_sums_that_disagree_are_reported_not_corrected(self):
        rows = [r[:] for r in LEGISLATIVE]
        rows[3][2] = "1,100"
        result = national(rows)
        self.assertEqual(result["valid"], 2000)
        self.assertEqual(check(result), ["Party votes add to 1,900, the stated total is 2,000."])


class ProvinceTest(unittest.TestCase):
    def test_province_rows_stop_at_the_total(self):
        rows = [["Province", "Ani", "Ani", "Citra", "Citra"],
                ["Province", "Votes", "%", "Votes", "%"],
                ["Aceh", "6", "60", "4", "40"],
                ["Total", "6", "60", "4", "40"]]
        self.assertEqual(provinces(rows), {"candidates": ["Ani", "Citra"],
                                           "rows": [{"name": "Aceh", "votes": [6, 4]}]})

    def test_names_are_found_above_a_row_of_photographs(self):
        rows = [["Province", "Ani", "Ani"], ["Province", "", ""], ["Province", "Votes", "%"],
                ["Aceh", "6", "60"]]
        self.assertEqual(provinces(rows)["candidates"], ["Ani"])


class GovernorTest(unittest.TestCase):
    def test_elected_holder_and_province_heading(self):
        rows = [["Regency", "Previous", "Previous", "Elected", "Elected", "Notes"],
                ["Bali", "Bali", "Bali", "Bali", "Bali", "Bali"],
                ["Badung", "", "Old", "", "New (X)", ""]]
        self.assertEqual(governors(rows), [{"region": "Badung", "province": "Bali", "elected": "New (X)", "note": ""}])


class HtmlTest(unittest.TestCase):
    def test_merged_cells_are_repeated_and_footnotes_dropped(self):
        html = ("<table class='wikitable'><tr><th rowspan='2'>A</th><th colspan='2'>B</th></tr>"
                "<tr><td>1<sup>[1]</sup></td><td>2</td></tr></table>")
        self.assertEqual(tables(html)[0]["rows"], [["A", "B", "B"], ["A", "1", "2"]])


if __name__ == "__main__":
    unittest.main()
