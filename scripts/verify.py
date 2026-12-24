"""Compare shown figures with official ones. Neither is changed. Standard library only."""

TOTALS = (("valid", "Valid votes"), ("invalid", "Invalid ballots"), ("registered", "Registered voters"))


def compare(record, official):
    """Status, the number of equal figures, both values where they differ, and what was not compared."""
    rows = (official or {}).get("rows", {})
    totals = (official or {}).get("totals", {})
    unknown = set(rows) - {r["name"] for r in record["rows"]}
    if unknown:
        raise ValueError(f"official rows with no counterpart: {sorted(unknown)}")
    pairs = [(f"{r['name']} {field}", r.get(field), rows.get(r["name"], {}).get(field))
             for r in record["rows"] for field in ("votes", "seats") if r.get(field) is not None]
    pairs += [(label, record.get(key), totals.get(key)) for key, label in TOTALS if record.get(key) is not None]
    differs = [{"item": item, "shown": shown, "official": found}
               for item, shown, found in pairs if found is not None and found != shown]
    matched = sum(found == shown for _, shown, found in pairs)
    status = "differs" if differs else "matches" if matched else "not checked"
    return {"status": status, "matched": matched, "differs": differs,
            "unchecked": [item for item, _, found in pairs if found is None]}
