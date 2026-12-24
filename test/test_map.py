"""Matching regions to districts and encoding shapes, on synthetic input."""
import unittest

from scripts.map_geometry import assign, svg_path

NAMES = {"names": {"Kota Satu": "Kota Sa Tu"}, "notRegions": ["Danau"]}


class AssignTest(unittest.TestCase):
    def test_regions_are_grouped_by_district_using_the_reviewed_names(self):
        result = assign({"a": ["Kota Satu"], "b": ["Dua"]}, NAMES, ["Kota Sa Tu", "Dua", "Danau"])
        self.assertEqual(result, {"a": ["Kota Sa Tu"], "b": ["Dua"]})

    def test_a_region_with_no_geometry_is_an_error(self):
        with self.assertRaisesRegex(ValueError, "Tiga"):
            assign({"a": ["Tiga"]}, NAMES, ["Dua"])

    def test_geometry_left_over_is_an_error(self):
        with self.assertRaisesRegex(ValueError, "Empat"):
            assign({"a": ["Dua"]}, NAMES, ["Dua", "Empat"])

    def test_a_region_in_two_districts_is_an_error(self):
        with self.assertRaisesRegex(ValueError, "Dua"):
            assign({"a": ["Dua"], "b": ["Dua"]}, NAMES, ["Dua"])


class SvgPathTest(unittest.TestCase):
    def test_rings_become_closed_relative_paths_with_north_up(self):
        ring = [(100.0, 1.0), (101.0, 1.0), (101.0, 0.0), (100.0, 1.0)]
        self.assertEqual(svg_path([ring], scale=10), "M1000 -10l10 0 0 10z")

    def test_points_that_round_together_are_dropped_and_tiny_rings_skipped(self):
        self.assertEqual(svg_path([[(0.0, 0.0), (0.001, 0.0), (0.0, 0.001), (0.0, 0.0)]], scale=10), "")


if __name__ == "__main__":
    unittest.main()
