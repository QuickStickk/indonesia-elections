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
