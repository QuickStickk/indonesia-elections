"""Layout imitates the member determination; names and figures are invented."""
import unittest

from scripts.sources.determination import parse

PAGE = """
                                DAERAH    PEMILIHAN   :   CONTOH    UTARA   I

10                              ALOKASI   KURSI       :   3                       7

(1)                      (2)                     (3)             (4)                    (5)

1.   CALON SATU, S.E.                    125.234         1    Partai  Contoh    Satu

2.   CALON DUA                           91,816          4    Partai  Contoh Empat

                                DAERAH    PEMILIHAN   :   CONTOH    UTARA   I

10.  CALON TIGA                          614             12   Partai  Contoh Satu
"""


class DeterminationTest(unittest.TestCase):
    def test_reads_magnitude_and_members_across_pages(self):
        (district,) = parse(PAGE)
        self.assertEqual((district.name, district.magnitude), ("CONTOH UTARA I", 3))
        self.assertEqual(
            [(m.order, m.name, m.votes, m.list_number, m.party_name) for m in district.members],
            [
                (1, "CALON SATU, S.E.", 125234, 1, "Partai Contoh Satu"),
                (2, "CALON DUA", 91816, 4, "Partai Contoh Empat"),
                (10, "CALON TIGA", 614, 12, "Partai Contoh Satu"),
            ],
        )


if __name__ == "__main__":
    unittest.main()
