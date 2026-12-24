"""Calculated fields for the history pages. Sourced values are left as they are."""
import re


def derive(record):
    """Add each row's vote share and the turnout, or None where a figure is missing."""
    valid = record.get("valid")
    for row in record["rows"]:
        row["share"] = row["votes"] / valid if valid and row["votes"] is not None else None
    cast = record.get("cast")
    if cast is None and valid is not None and record.get("invalid") is not None:
        cast = valid + record["invalid"]
    registered = record.get("registered")
    record["turnout"] = cast / registered if cast and registered else None
    return record


def province_of(district_id):
    return re.sub(r"-[ivx]+$", "", district_id)


def areas_to_current(listed, shapes, parents):
    """Current province shapes making up each province listed in an election.

    A later province joins the nearest province it was split from that the election lists.
    """
    found = {}
    for shape in sorted(shapes):
        at = shape
        while at is not None and at not in listed:
            at = parents.get(at)
        if at is not None:
            found.setdefault(at, []).append(shape)
    return found


def leaders(values):
    """Positions holding the highest figure. More than one is a tie."""
    best = max((v for v in values if v), default=None)
    return [i for i, v in enumerate(values) if best is not None and v == best]


def percentage_areas(charts, election, names):
    """Rows for one election from printed percentages. A figure not printed stays unknown."""
    held = {slug: chart["results"][election] for slug, chart in charts.items() if election in chart["results"]}
    parties = sorted({party for results in held.values() for party in results})
    rows = []
    for slug, results in sorted(held.items(), key=lambda item: names[item[0]]):
        values = [results.get(party) for party in parties]
        row = {"name": names[slug], "id": slug, "ids": [slug], "votes": values,
               "share": [None if v is None else round(v / 100, 4) for v in values], "lead": leaders(values)}
        if "includes" in charts[slug]:
            row["includes"] = charts[slug]["includes"]
        rows.append(row)
    return {"measure": "percent", "candidates": parties, "parties": parties, "rows": rows}
