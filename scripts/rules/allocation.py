"""Seat allocation used to check official results, never to replace them."""
from dataclasses import dataclass
from fractions import Fraction


@dataclass(frozen=True)
class Step:
    party: str
    divisor: int
    quotient: Fraction


@dataclass(frozen=True)
class Allocation:
    seats: dict
    steps: tuple
    tie: bool  # equal quotients compete for the last seats; those seats are left unfilled


def eligible_parties(national_votes, threshold_basis_points):
    """Parties whose national share reaches the threshold (400 = 4%)."""
    total = sum(national_votes.values())
    return {p for p, v in national_votes.items() if v * 10000 >= threshold_basis_points * total}


def sainte_lague(votes, magnitude, eligible=None):
    """Sainte-Lague with divisors 1, 3, 5, ... (Law 7/2017, Art 420)."""
    seats = dict.fromkeys(votes, 0)
    quotients = sorted(
        (
            Step(party, divisor, Fraction(count, divisor))
            for party, count in votes.items()
            if count > 0 and (eligible is None or party in eligible)
            for divisor in range(1, 2 * magnitude, 2)
        ),
        key=lambda s: (-s.quotient, s.party),
    )
    steps = quotients[:magnitude]
    tie = len(quotients) > magnitude and quotients[magnitude].quotient == steps[-1].quotient
    if tie:
        steps = [s for s in steps if s.quotient > quotients[magnitude].quotient]
    for step in steps:
        seats[step.party] += 1
    return Allocation(seats, tuple(steps), tie)
