"""Synthetic cases worked by hand. No real election figures."""
import unittest

from scripts.rules.allocation import eligible_parties, sainte_lague


class SainteLagueTest(unittest.TestCase):
    def test_seats_follow_odd_divisor_quotients(self):
        # Quotients: A 300, B 200, A 100, C 100 would tie, so C is 90.
        result = sainte_lague({"a": 300, "b": 200, "c": 90}, 3)
        self.assertEqual(result.seats, {"a": 2, "b": 1, "c": 0})
        self.assertEqual(
            [(s.party, s.divisor) for s in result.steps], [("a", 1), ("b", 1), ("a", 3)]
        )
        self.assertFalse(result.tie)

    def test_equal_quotients_at_the_last_seat_are_reported_not_resolved(self):
        result = sainte_lague({"a": 100, "b": 100}, 1)
        self.assertTrue(result.tie)
        self.assertEqual(result.seats, {"a": 0, "b": 0})

    def test_equal_quotients_that_both_win_are_not_a_tie(self):
        result = sainte_lague({"a": 100, "b": 100}, 2)
        self.assertFalse(result.tie)
        self.assertEqual(result.seats, {"a": 1, "b": 1})

    def test_only_eligible_parties_take_seats(self):
        result = sainte_lague({"a": 100, "b": 900}, 2, eligible={"a"})
        self.assertEqual(result.seats, {"a": 2, "b": 0})


class ThresholdTest(unittest.TestCase):
    def test_exactly_four_percent_passes_and_one_vote_less_fails(self):
        self.assertEqual(eligible_parties({"a": 40, "b": 960}, 400), {"a", "b"})
        self.assertEqual(eligible_parties({"a": 39, "b": 961}, 400), {"b"})


if __name__ == "__main__":
    unittest.main()
