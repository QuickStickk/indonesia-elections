"""Joining and checking, on a two-party synthetic election."""
import unittest

from scripts.build_dpr_2024 import assemble
from scripts.sources.candidate_annex import Block, Candidate
from scripts.sources.determination import District, Member

PARTIES = [{"number": 1, "id": "satu", "name": "Partai Satu"},
           {"number": 2, "id": "dua", "name": "Partai Dua"}]
CONFIG = {"seats": 2, "districts": 1, "thresholdBasisPoints": 400,
          "nationalVotes": {"satu": 300, "dua": 90}}


def blocks():
    return [Block("CONTOH I", 1, 100, [Candidate(1, "A", 150), Candidate(2, "B", 50)], 300),
            Block("CONTOH I", 2, 30, [Candidate(1, "C", 60)], 90)]


def districts(second=Member(2, "B", 50, 2, "Partai Satu")):
    return [District("CON TOH I", 2, [Member(1, "A", 150, 1, "PARTAI  SATU"), second])]


def run(b=None, d=None, unresolved=()):
    return assemble(b or blocks(), list(unresolved), d or districts(), PARTIES, CONFIG)


def codes(report):
    return [(f["code"], f["severity"]) for f in report["findings"]]


class AssembleTest(unittest.TestCase):
    def test_a_consistent_election_has_no_findings(self):
        data, report = run()
        self.assertEqual(report["findings"], [])
        self.assertEqual(report["allocationChecked"], 1)
        party = data[0]["parties"][0]
        self.assertEqual((party["party"], party["partyOnlyVotes"], party["partyTotalVotes"],
                          party["seatsOfficial"]), ("satu", 100, 300, 2))
        self.assertEqual([c["electedOfficial"] for c in party["candidates"]], [True, True])

    def test_elected_member_votes_are_checked_against_the_annex(self):
        _, report = run(d=districts(Member(2, "B", 51, 2, "Partai Satu")))
        self.assertIn(("member-votes-differ", "warning"), codes(report))

    def test_seats_that_do_not_fill_the_district_are_an_error(self):
        short = [District("CONTOH I", 2, [Member(1, "A", 150, 1, "Partai Satu")])]
        _, report = run(d=short)
        self.assertIn(("V07", "error"), codes(report))

    def test_allocation_that_differs_from_the_determination_is_reported(self):
        _, report = run(d=districts(Member(2, "C", 60, 1, "Partai Dua")))
        self.assertIn(("E03", "warning"), codes(report))

    def test_allocation_is_not_checked_when_a_party_block_is_missing(self):
        data, report = run(b=blocks()[:1], unresolved=[("CONTOH I", 2, ["no printed total"])])
        self.assertEqual(report["allocationChecked"], 0)
        self.assertIn(("unresolved-block", "warning"), codes(report))
        dua = [p for p in data[0]["parties"] if p["party"] == "dua"][0]
        self.assertIsNone(dua["partyTotalVotes"])

    def test_a_party_block_that_was_not_found_at_all_is_listed(self):
        _, report = run(b=blocks()[:1])
        self.assertIn(("missing-block", "warning"), codes(report))


if __name__ == "__main__":
    unittest.main()
