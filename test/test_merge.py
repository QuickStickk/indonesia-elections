"""Accepting only blocks that add up. Invented figures."""
import unittest

from scripts.sources.candidate_annex import Block, Candidate, reconcile


def block(total, party=1, district="CONTOH I"):
    return Block(district, party, 10, [Candidate(1, "CALON", 5)], total)


class ReconcileTest(unittest.TestCase):
    def test_a_block_that_does_not_add_up_is_listed_with_its_problems(self):
        good, unresolved = reconcile([block(99), block(15, party=2)])
        self.assertEqual([b.party_number for b in good], [2])
        self.assertEqual(unresolved, [("CONTOH I", 1, ["sum 15 != printed total 99"])])

    def test_two_blocks_for_one_party_that_differ_are_not_chosen_between(self):
        other = Block("CONTOH I", 1, 11, [Candidate(1, "CALON", 5)], 16)
        self.assertEqual(reconcile([block(15), other]), ([], [("CONTOH I", 1, ["readings disagree"])]))

    def test_a_district_name_split_by_extraction_is_the_same_district(self):
        good, _ = reconcile([block(15), block(15, district="CON TOH I")])
        self.assertEqual([b.district for b in good], ["CONTOH I"])


if __name__ == "__main__":
    unittest.main()
