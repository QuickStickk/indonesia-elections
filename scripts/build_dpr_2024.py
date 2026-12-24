"""Build and check the DPR 2024 dataset (first determination).

Run: python -m scripts.build_dpr_2024
Output goes to research-cache/, which is ignored, while reuse of KPU figures is unresolved.
"""
import json
import re
import sys

from scripts.rules.allocation import eligible_parties, sainte_lague
from scripts.site_data import search_index, summary, with_allocation
from scripts.sources import candidate_annex, determination, kpu_2024, pdf_text, transcription

ROOT = kpu_2024.ROOT
OUTPUT = ROOT / "research-cache" / "build" / "dpr-2024"


def _key(district):
    return "".join(district.split()).upper()


def _slug(district):
    return re.sub(r"[^a-z0-9]+", "-", district.lower()).strip("-")


def national_findings(blocks, parties, expected, code):
    """Compare each party's district totals with a published national figure."""
    findings = []
    for party in parties:
        found = sum(b.total for b in blocks if b.party_number == party["number"])
        if found != expected[party["id"]]:
            findings.append({"code": code, "severity": "warning", "target": party["id"],
                             "detail": f"districts sum to {found}, national figure {expected[party['id']]}"})
    return findings


def assemble(blocks, unresolved, districts, parties, config):
    """Return (district records, report). Source figures are copied, never adjusted."""
    findings = []

    def flag(code, severity, target, detail):
        findings.append({"code": code, "severity": severity, "target": target, "detail": detail})

    by_number = {p["number"]: p for p in parties}
    by_name = {" ".join(p["name"].split()).upper(): p for p in parties}
    by_block = {(_key(b.district), b.party_number): b for b in blocks}
    eligible = eligible_parties(config["nationalVotes"], config["thresholdBasisPoints"])

    for name, number, problems in unresolved:
        flag("unresolved-block", "warning", f"{name}:{by_number[number]['id']}", "; ".join(problems))
    listed = {(_key(name), number) for name, number, _ in unresolved}
    for district in districts:
        for party in parties:
            key = (_key(district.name), party["number"])
            if key not in by_block and key not in listed:
                flag("missing-block", "warning", f"{district.name}:{party['id']}",
                     "no block found in the candidate annex")
    if len(districts) != config["districts"]:
        flag("district-count", "error", "dpr-2024", f"{len(districts)} districts")
    total_seats = sum(d.magnitude or 0 for d in districts)
    if total_seats != config["seats"]:
        flag("V08", "error", "dpr-2024", f"magnitudes sum to {total_seats}")

    records, checked = [], 0
    for district in districts:
        if len(district.members) != district.magnitude:
            flag("V07", "error", district.name,
                 f"{len(district.members)} members for {district.magnitude} seats")
        seats, elected = {}, set()
        for member in district.members:
            party = by_name[" ".join(member.party_name.split()).upper()]
            seats[party["id"]] = seats.get(party["id"], 0) + 1
            elected.add((party["number"], member.list_number))
            block = by_block.get((_key(district.name), party["number"]))
            if block is None:
                continue
            votes = {c.number: c.votes for c in block.candidates}.get(member.list_number)
            if votes != member.votes:
                flag("member-votes-differ", "warning", f"{district.name}:{party['id']}:{member.list_number}",
                     f"determination {member.votes}, annex {votes}")

        rows, totals = [], {}
        for party in parties:
            block = by_block.get((_key(district.name), party["number"]))
            if block is not None:
                totals[party["id"]] = block.total
            rows.append({
                "party": party["id"],
                "partyOnlyVotes": block.party_only if block else None,
                "partyTotalVotes": block.total if block else None,
                "seatsOfficial": seats.get(party["id"], 0),
                "candidates": [
                    {"listPosition": c.number, "name": c.name, "personalVotes": c.votes,
                     "electedOfficial": (party["number"], c.number) in elected}
                    for c in block.candidates
                ] if block else None,
            })
        # The annex spelling is preferred: the determination can split words.
        name = next((b.district for (key, _), b in by_block.items() if key == _key(district.name)),
                    district.name)
        records.append({"id": _slug(name), "name": name,
                        "magnitude": district.magnitude, "parties": rows})

        if len(totals) == len(parties):  # never allocate from a partial set of votes
            checked += 1
            result = sainte_lague(totals, district.magnitude, eligible)
            if result.tie:
                flag("E04", "warning", district.name, "tie at the last seat")
            elif {p: n for p, n in result.seats.items() if n} != seats:
                flag("E03", "warning", district.name, f"calculated {result.seats}, determined {seats}")

    findings += national_findings(blocks, parties, config["nationalVotes"], "V04")

    report = {"documentVersion": "first determination", "districts": len(records),
              "seats": total_seats, "allocationChecked": checked, "findings": findings}
    return records, report


def apply_amendment(original, amended):
    """Replace whole districts with their amended tables; refuse a partial district."""
    changed = {}
    for block in amended:
        changed.setdefault(_key(block.district), set()).add(block.party_number)
    for district, parties in changed.items():
        expected = {b.party_number for b in original if _key(b.district) == district}
        if parties != expected:
            raise ValueError(f"amended {district} has {len(parties)} parties, original {len(expected)}")
    return [b for b in original if _key(b.district) not in changed] + list(amended)


def read_tables(path, transcribed):
    """Blocks from the text layer plus transcribed scan pages, then reconciled."""
    text, blank = pdf_text.read(path)
    return (*candidate_annex.reconcile(candidate_annex.parse(text) + transcribed), blank)


def _write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=1, sort_keys=True) + "\n",
                    encoding="utf-8", newline="\n")


def main():
    parties = json.loads((ROOT / "data/mappings/parties-2024.json").read_text(encoding="utf-8"))
    config = json.loads((ROOT / "data/mappings/dpr-2024-checks.json").read_text(encoding="utf-8"))
    lock = json.loads(kpu_2024.LOCK.read_text(encoding="utf-8"))
    files = kpu_2024.fetch()
    typed = transcription.load(kpu_2024.CACHE / "transcribed.json",
                               {f["name"]: f["sha256"] for f in lock["files"]})

    original, unresolved, _ = read_tables(files["2024kpt360_L3.pdf"],
                                          typed.get("2024kpt360_L3.pdf", []))
    amended, amended_unresolved, _ = read_tables(files["2024kpt1060.pdf"],
                                                 typed.get("2024kpt1060.pdf", []))
    text, _ = pdf_text.read(files["2024kpt1206.pdf"])
    districts = determination.parse(text)

    first = national_findings(original, parties, config["nationalVotesFirst"],
                              "V04-first-determination")
    current = apply_amendment(original, amended)
    records, report = assemble(current, unresolved + amended_unresolved, districts, parties, config)
    report["findings"] += first
    report["documentVersion"] = "amended: Decision 360/2024 as changed by 1060/2024"
    report["transcribedBlocks"] = sum(len(blocks) for blocks in typed.values())
    eligible = eligible_parties(config["nationalVotes"], config["thresholdBasisPoints"])
    for record in records:
        _write(OUTPUT / "district" / f"{record['id']}.json", with_allocation(record, eligible))
    _write(OUTPUT / "summary.json", summary(records, parties, config, report))
    _write(OUTPUT / "search.json", search_index(records))
    _write(OUTPUT / "validation-report.json", report)
    errors = sum(f["severity"] == "error" for f in report["findings"])
    print(f"districts {report['districts']}, seats {report['seats']}, allocation checked "
          f"{report['allocationChecked']}, transcribed blocks {report['transcribedBlocks']}, "
          f"findings {len(report['findings'])}, errors {errors}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
