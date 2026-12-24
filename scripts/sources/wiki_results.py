"""Election results from table grids (see html_tables). Values are never adjusted."""
import re


def number(text):
    text = text.strip().replace(",", "")
    return int(text) if re.fullmatch(r"\d+", text) else None


def _header(rows):
    """Index of the last header row, the one holding the column titles."""
    found = None
    for i, row in enumerate(rows[:4]):
        if {"Votes", "Elected", "Seats"} & set(row):
            found = i
    if found is None:
        raise ValueError("no header row with Votes")
    return found


def _find(titles, name, start=0):
    return next((i for i in range(start, len(titles)) if titles[i] == name), None)


def national(rows, column=None):
    """Parties or candidate pairs with national totals.

    ``column`` picks a Votes column when a table holds more than one round.
    """
    head = _header(rows)
    titles = rows[head]
    above = rows[head - 1] if head else titles
    heads = [t if t in ("Votes", "Elected", "Appointed") else a if a == "Votes" else t
             for t, a in zip(titles, above)]
    votes = column if column is not None else _find(heads, "Votes")
    if "Elected" in titles:
        seats, appointed = _find(titles, "Elected"), _find(titles, "Appointed")
    else:
        seats, appointed = _find(heads, "Seats") or _find(above, "Seats"), None
    candidates = "Candidate" in titles or "Candidate" in above
    result = {"rows": [], "valid": None, "invalid": None, "cast": None, "registered": None,
              "elected": None, "appointed": None}
    finished = False
    for row in rows[head + 1:]:
        row = row + [""] * (len(titles) - len(row))
        label = row[0].lower()
        if label.startswith("total votes"):
            result["cast"] = number(row[votes])
        elif label.startswith("total"):
            result["valid"] = number(row[votes])
            if seats is not None:
                result["elected"] = number(row[seats])
            if appointed is not None:
                result["appointed"] = number(row[appointed])
            finished = True
        elif label.startswith("valid"):
            result["valid"] = number(row[votes])
        elif label.startswith("invalid") or label.startswith("spoil"):
            result["invalid"] = number(row[votes])
        elif label.startswith("registered"):
            result["registered"] = number(row[votes])
        elif label.startswith("appointed") or row[1].lower().startswith("appointed"):
            result["appointed"] = number(row[seats])
        elif label.startswith("source"):
            break
        elif not finished and row[1].strip():
            entry = {"name": row[1]}
            if candidates:
                entry.update(runningMate=row[2], party=row[3])
            entry["votes"] = number(row[votes])
            if seats is not None:
                entry["seats"] = number(row[seats])
            if appointed is not None:
                entry["appointed"] = number(row[appointed])
            result["rows"].append(entry)
    if result["appointed"] is not None and appointed is None and result["elected"] is not None:
        # A single "Seats" column counts appointed members in its total.
        result["elected"] -= result["appointed"]
    return result


def check(result):
    """Plain statements of every sum that does not close."""
    findings = []
    votes = [r["votes"] for r in result["rows"]]
    if result["valid"] is not None and None not in votes and sum(votes) != result["valid"]:
        findings.append(f"{'Candidate' if 'runningMate' in result['rows'][0] else 'Party'} votes add to "
                        f"{sum(votes):,}, the stated total is {result['valid']:,}.")
    if result["elected"] is not None:
        seats = sum(r.get("seats") or 0 for r in result["rows"])
        if seats != result["elected"]:
            findings.append(f"Party seats add to {seats:,}, the stated total is {result['elected']:,}.")
    return findings


def provinces(rows):
    """Candidate votes by province from a table with a Votes column per candidate."""
    head = _header(rows)
    columns = [i for i, t in enumerate(rows[head]) if t == "Votes"]
    names = [next((r[i] for r in reversed(rows[:head]) if r[i]), "") for i in columns]
    label = columns[0] - 1
    out = []
    for row in rows[head + 1:]:
        if len(row) <= columns[-1] or row[0].lower().startswith(("total", "at-large", "source")):
            break
        votes = [number(row[i]) for i in columns]
        if row[label] and any(v is not None for v in votes):
            out.append({"name": row[label], "votes": votes})
    return {"candidates": names, "rows": out}


def governors(rows):
    """Elected regional heads. A row repeating one value is a province heading."""
    titles = rows[0]
    elected = [i for i, t in enumerate(titles) if t.startswith("Elected")][-1]
    note = _find(titles, "Notes")
    out, province = [], None
    for row in rows[1:]:
        if len(set(row)) == 1:
            province = row[0] or province
            continue
        entry = {"region": re.sub(r"\s*\(details\)", "", row[0]), "elected": row[elected],
                 "note": row[note] if note is not None and note < len(row) else ""}
        if province:
            entry["province"] = province
        out.append(entry)
    return out


def province_seats(rows):
    """Seats by province and party. Cells are read as printed; a blank one stays unknown."""
    head = next(i for i, r in enumerate(rows[:3]) if len(r) > 2 and r[1] == "Total seats" and r[2] != "Seats won")
    names = rows[head][2:]
    out = []
    for row in rows[head + 1:]:
        if len(row) < len(rows[head]) or row[0].lower().startswith(("total", "source")) or not row[0]:
            break
        out.append({"name": row[0], "votes": [number(c) for c in row[2:]], "total": number(row[1])})
    return {"candidates": names, "rows": out}
