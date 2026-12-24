"""Two text extractions of one annex check each other. Invented figures."""
import unittest

from scripts.sources.candidate_annex import Block, Candidate, merge


def block(total, party=1, district="CONTOH I", party_only=10):
    return Block(district, party, party_only, [Candidate(1, "CALON", 5)], total)


class MergeTest(unittest.TestCase):
    def test_a_reading_that_adds_up_is_preferred_to_one_that_does_not(self):
        good, unresolved = merge([block(99)], [block(15)])
        self.assertEqual([b.total for b in good], [15])
        self.assertEqual(unresolved, [])

    def test_two_readings_that_add_up_but_differ_are_not_chosen_between(self):
        good, unresolved = merge([block(15)], [block(16, party_only=11)])
        self.assertEqual(good, [])
        self.assertEqual(unresolved, [("CONTOH I", 1, ["readings disagree"])])

    def test_a_block_that_never_adds_up_is_listed_with_its_problems(self):
        good, unresolved = merge([block(99)], [])
        self.assertEqual(good, [])
        self.assertEqual(unresolved, [("CONTOH I", 1, ["sum 15 != printed total 99"])])

    def test_a_district_name_split_by_extraction_is_the_same_district(self):
        good, _ = merge([block(15)], [block(15, district="CON TOH I")])
        self.assertEqual(len(good), 1)
        self.assertEqual(good[0].district, "CONTOH I")


if __name__ == "__main__":
    unittest.main()
