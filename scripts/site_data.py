"""Calculated views of the district records for the website. Sources stay untouched."""
from scripts.rules.allocation import eligible_parties, sainte_lague


def _most_votes(record):
    """Party ids with the highest total; more than one on a tie, none if a total is missing."""
    totals = {r["party"]: r["partyTotalVotes"] for r in record["parties"]}
    if None in totals.values():
        return []
    return [party for party, votes in totals.items() if votes == max(totals.values())]


def summary(records, parties, config, report):
    eligible = eligible_parties(config["nationalVotes"], config["thresholdBasisPoints"])
    rows = [r for record in records for r in record["parties"]]
    votes = {}
    for party in parties:
        totals = [r["partyTotalVotes"] for r in rows if r["party"] == party["id"]]
        votes[party["id"]] = None if None in totals else sum(totals)
    valid = None if None in votes.values() else sum(votes.values())
    return {
        "election": "dpr-2024",
        "documentVersion": report.get("documentVersion"),
        "seats": sum(record["magnitude"] for record in records),
        "validVotes": valid,
        "thresholdBasisPoints": config["thresholdBasisPoints"],
        "findings": len(report["findings"]),
        "parties": [
            {**party,
             "votes": votes[party["id"]],
             "share": None if valid is None else votes[party["id"]] / valid,
             "seats": sum(r["seatsOfficial"] for r in rows if r["party"] == party["id"]),
             "meetsThreshold": party["id"] in eligible}
            for party in parties
        ],
        "districts": [
            {"id": record["id"], "name": record["name"], "magnitude": record["magnitude"],
             "mostVotes": _most_votes(record),
             "seats": {r["party"]: r["seatsOfficial"] for r in record["parties"] if r["seatsOfficial"]}}
            for record in records
        ],
    }


def search_index(records):
    """[candidate name, district id, party id, elected] for every candidate."""
    return [
        [c["name"], record["id"], row["party"], c["electedOfficial"]]
        for record in records
        for row in record["parties"]
        for c in row["candidates"] or []
    ]


def with_allocation(record, eligible):
    """The record plus the divisor steps, or None when votes are incomplete."""
    totals = {r["party"]: r["partyTotalVotes"] for r in record["parties"]}
    steps = None
    if None not in totals.values():
        result = sainte_lague(totals, record["magnitude"], eligible)
        steps = [{"party": s.party, "divisor": s.divisor, "quotient": float(s.quotient)}
                 for s in result.steps]
    return {**record, "allocation": steps}
