"""Province figures for the history maps, on synthetic input."""
import unittest

from scripts.history_view import areas_to_current, leaders, percentage_areas
from scripts.sources.wiki_results import province_seats


class ProvinceSeatsTest(unittest.TestCase):
    def test_reads_party_columns_until_the_total_row(self):
        grid = [["Province", "Total seats", "Seats won", "Seats won"],
                ["Province", "Total seats", "A", "B"],
                ["North", "5", "3", "2"],
                ["South", "4", "", "4"],
                ["Total", "9", "3", "6"],
                ["Source: x", "Source: x", "Source: x", "Source: x"]]
        self.assertEqual(province_seats(grid), {"candidates": ["A", "B"], "rows": [
            {"name": "North", "votes": [3, 2], "total": 5},
            {"name": "South", "votes": [None, 4], "total": 4}]})


class AreasTest(unittest.TestCase):
    PARENTS = {"child": "parent", "grandchild": "child"}

    def test_a_later_province_joins_the_nearest_parent_listed_at_the_time(self):
        found = areas_to_current(["parent", "other"], ["parent", "child", "grandchild", "other"], self.PARENTS)
        self.assertEqual(found, {"parent": ["child", "grandchild", "parent"], "other": ["other"]})
        found = areas_to_current(["parent", "child"], ["parent", "child", "grandchild"], self.PARENTS)
        self.assertEqual(found, {"parent": ["parent"], "child": ["child", "grandchild"]})

    def test_a_shape_with_no_listed_province_is_left_undrawn(self):
        self.assertEqual(areas_to_current(["parent"], ["parent", "other"], {}), {"parent": ["parent"]})

    def test_a_tie_names_every_leader_and_no_figures_names_none(self):
        self.assertEqual(leaders([3, 5, 5]), [1, 2])
        self.assertEqual(leaders([None, 4]), [1])
        self.assertEqual(leaders([0, None]), [])

    def test_printed_percentages_become_rows_without_filling_gaps(self):
        charts = {"north": {"includes": "East", "results": {"e1": {"A": 60, "B": 40}}},
                  "south": {"results": {"e1": {"B": 51.5}, "e2": {"A": 1}}},
                  "west": {"results": {"e2": {"A": 1}}}}
        found = percentage_areas(charts, "e1", {"north": "North", "south": "South"})
        self.assertEqual(found["candidates"], ["A", "B"])
        self.assertEqual(found["rows"], [
            {"name": "North", "id": "north", "ids": ["north"], "votes": [60, 40], "share": [0.6, 0.4],
             "lead": [0], "includes": "East"},
            {"name": "South", "id": "south", "ids": ["south"], "votes": [None, 51.5], "share": [None, 0.515],
             "lead": [1]}])


if __name__ == "__main__":
    unittest.main()
