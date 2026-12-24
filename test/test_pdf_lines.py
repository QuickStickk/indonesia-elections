"""Rebuilding table rows from positioned text. Coordinates are PDF points, y upwards."""
import unittest

from scripts.sources.pdf_text import lines_from_fragments


class LinesTest(unittest.TestCase):
    def test_cells_on_one_row_join_left_to_right_and_rows_run_top_down(self):
        fragments = [
            (300, 90, 330, 100, "12,377"),
            (20, 70, 60, 80, "TOTAL SUARA"),
            (20, 91, 30, 101, "1."),
            (40, 90, 120, 100, "CALON SATU"),
        ]
        self.assertEqual(lines_from_fragments(fragments), ["1.  CALON SATU  12,377", "TOTAL SUARA"])

    def test_fragments_of_one_cell_are_separated_by_a_single_space(self):
        fragments = [(40, 90, 60, 100, "Partai"), (62, 90, 90, 100, "NasDem")]
        self.assertEqual(lines_from_fragments(fragments), ["Partai NasDem"])


if __name__ == "__main__":
    unittest.main()
