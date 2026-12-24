"""Layout imitates the candidate annex; every name and figure is invented."""
import unittest

from scripts.sources.candidate_annex import check_block, parse

PAGE = """
                                        DAERAH PEMILIHAN           : CONTOH I

1. Partai Contoh Satu                                                                        20.067

     1. CALON SATU, S.E.                                                                     1.200  I

     2. CALON DUA                                                                            0      II

                                    TOTAL SUARA                                              21.267

                                           jdih.kpu.go.id
                                         DAERAH PEMILIHAN          : CONTOH I

2. Partai Contoh Dua                                                          33,009

     1. CALON TIGA                                                            114,914         I

                                   TOTAL SUARA                                147,923
"""


class ParseTest(unittest.TestCase):
    def test_reads_party_only_candidate_and_total_votes(self):
        first, second = parse(PAGE)
        self.assertEqual((first.district, first.party_number), ("CONTOH I", 1))
        self.assertEqual((first.party_only, first.total), (20067, 21267))
        self.assertEqual(
            [(c.number, c.name, c.votes) for c in first.candidates],
            [(1, "CALON SATU, S.E.", 1200), (2, "CALON DUA", 0)],
        )
        self.assertEqual((second.party_only, second.total), (33009, 147923))

    def test_reconciled_block_has_no_problems(self):
        self.assertEqual([check_block(b) for b in parse(PAGE)], [[], []])

    def test_a_vote_that_does_not_add_is_reported_and_left_alone(self):
        block = parse(PAGE.replace("21.267", "21.268"))[0]
        self.assertEqual(check_block(block), ["sum 21267 != printed total 21268"])
        self.assertEqual(block.total, 21268)

    def test_a_missed_candidate_line_is_reported(self):
        block = parse(PAGE.replace("     1. CALON SATU", "     x. CALON SATU"))[0]
        self.assertIn("candidate numbers [2] are not 1..1", check_block(block))

    def test_a_missing_total_is_unknown_not_zero(self):
        block = parse(PAGE.split("TOTAL SUARA")[0])[0]
        self.assertIsNone(block.total)
        self.assertEqual(check_block(block), ["no printed total"])

    def test_reads_two_digit_candidate_numbers_printed_without_a_full_stop(self):
        rows = "".join(f"     {n}. CALON {n}      1\n" for n in range(1, 10))
        text = (
            "DAERAH PEMILIHAN : CONTOH I\n1. Partai Contoh Satu      5\n" + rows
            + "     10 CALON 10      1\n     TOTAL SUARA      15\n"
        )
        self.assertEqual(check_block(parse(text)[0]), [])

    def test_reads_the_layout_where_the_column_header_overlaps_the_party_line(self):
        (block,) = parse(OVERLAID)
        self.assertEqual((block.party_number, block.party_only, block.total), (4, 13238, 13300))
        self.assertEqual([(c.number, c.votes) for c in block.candidates], [(1, 59), (2, 3)])
        self.assertEqual(check_block(block), [])

    def test_missing_party_only_votes_are_unknown_not_zero(self):
        block = parse(OVERLAID.replace("13.238", ""))[0]
        self.assertIsNone(block.party_only)
        self.assertEqual(check_block(block), ["no party-only votes"])

    def test_overprinted_column_numbers_are_not_read_as_votes(self):
        text = OVERLAID.replace(
            "Partai Contoh Empat                 DAN SUARA CALON",
            "Partai Contoh Empat    DATA PEROLEHAN SUARA PARTAI POLITIK          3        4",
        )
        self.assertEqual(parse(text)[0].party_only, 13238)

    def test_reads_party_lines_printed_in_capitals(self):
        (block,) = parse(OVERLAID.replace("Partai Contoh", "PARTAI CONTOH"))
        self.assertEqual(block.party_number, 4)

    def test_a_number_cut_off_mid_group_is_unknown(self):
        for clipped in ("13.30", "13.", "1.3"):
            block = parse(OVERLAID.replace("13.300", clipped))[0]
            self.assertIsNone(block.total, clipped)

    def test_a_repeated_column_label_after_the_party_figure_is_ignored(self):
        text = "DAERAH PEMILIHAN : CONTOH I\n17.  Partai Contoh  13,420  PERINGKAT\nTOTAL SUARA  13,420\n"
        self.assertEqual(parse(text)[0].party_only, 13420)

    def test_a_rank_marked_as_tied_is_still_a_candidate_line(self):
        text = "DAERAH PEMILIHAN : CONTOH I\n24.  Partai Contoh  1\n1.  CALON SATU  609  II*\nTOTAL SUARA  610\n"
        self.assertEqual(check_block(parse(text)[0]), [])

    def test_a_letter_spaced_district_name_is_closed_up(self):
        text = "DAERAH PEMILIHAN : C O N T O H\n1.  Partai Contoh  1\nTOTAL SUARA  1\n"
        self.assertEqual(parse(text)[0].district, "CONTOH")


OVERLAID = """
                     DAERAH PEMILIHAN                 : CONTOH I

NO.                                              URAIAN            SUARA SAH PERINGKAT
                           DATA PEROLEHAN SUARA PARTAI POLITIK
 1                                                                               3        4
 4. Partai Contoh Empat                 DAN SUARA CALON

                                                          2
                                         NOMOR, NAMA PARTAI DAN CALON

                                                                                 13.238

1. CALON SATU, M.M.                                                              59     I

2. CALON DUA                                                                     3      II

                                      TOTAL SUARA                                13.300
"""


if __name__ == "__main__":
    unittest.main()
