"""National results 1955-2024 and 2024 regional heads from pinned Wikipedia revisions.

Run: python -m scripts.build_history
Output, data/history/, is secondary and licensed CC BY-SA 4.0 (see DATA_LICENSE.md).
"""
import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

from scripts.history_view import areas_to_current, derive, leaders, percentage_areas
from scripts.sources import wiki_results
from scripts.sources.html_tables import tables
from scripts.verify import compare

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / "research-cache" / "wikipedia"
OUTPUT = ROOT / "data" / "history"


def _load(name):
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))


def fetch(key, revision):
    path = CACHE / f"{key}-{revision}.html"
    if not path.exists():
        CACHE.mkdir(parents=True, exist_ok=True)
        time.sleep(10)  # stay well inside the site's rate limit
        query = urllib.parse.urlencode({"action": "parse", "oldid": revision, "prop": "text",
                                        "format": "json", "maxlag": 5})
        request = urllib.request.Request(f"https://en.wikipedia.org/w/api.php?{query}",
                                         headers={"User-Agent": "election-atlas-build"})
        with urllib.request.urlopen(request, timeout=60) as response:
            path.write_text(json.load(response)["parse"]["text"]["*"], encoding="utf-8", newline="\n")
    return tables(path.read_text(encoding="utf-8"))


def _province_findings(result, table, aliases, measure):
    findings = []
    for i, label in enumerate(table["candidates"]):
        row = next((r for r in result["rows"] if r["name"] == aliases.get(label)), None)
        values = [r["votes"][i] for r in table["rows"]]
        if row is None:
            findings.append(f"Province figures for {label or 'an unnamed column'} could not be checked.")
        elif sum(v or 0 for v in values) != row[measure]:
            findings.append(f"Province {measure} for {row['name']} add to {sum(v or 0 for v in values):,}, "
                            f"the national figure is {row[measure]:,}.")
    for r in table["rows"]:
        if r.get("total") is not None and sum(v or 0 for v in r["votes"]) != r["total"]:
            findings.append(f"Party seats in {r['name']} add to {sum(v or 0 for v in r['votes'])}, "
                            f"the stated total is {r['total']}.")
    return findings


def _provinces(item, rows, config, shapes, result, findings):
    """Figures by province, with the shapes to draw each one and who leads it."""
    measure = item.get("measure", "votes")
    grid = rows(item["page"], item["provinces"])
    table = wiki_results.province_seats(grid) if measure == "seats" else wiki_results.provinces(grid)
    if "overseas" in item:
        extra = rows(item["page"], item["overseas"])[-1]
        table["rows"].append({"name": "Overseas", "votes": [wiki_results.number(extra[i]) for i in (2, 4)]})
    names = {**config["columnNames"], **item.get("columnNames", {})}
    findings += _province_findings(result, table, names, measure)
    ids = config["provinceIds"]
    unknown = [r["name"] for r in table["rows"] if r["name"] not in ids and r["name"] not in config["notDrawn"]]
    if unknown:
        raise ValueError(f"{item['id']}: unmapped provinces {unknown}")
    current = areas_to_current({ids[r["name"]] for r in table["rows"] if r["name"] in ids},
                               shapes, config["splitFrom"])
    for row in table["rows"]:
        row["id"] = ids.get(row["name"])
        row["ids"] = current.get(row["id"], [])
        row["lead"] = leaders(row["votes"])
        total = sum(v or 0 for v in row["votes"])
        row["share"] = [v / total if total and v is not None else None for v in row["votes"]]
    return {**table, "measure": measure,
            "parties": [names.get(n, n) for n in table["candidates"]]}


def main():
    config = _load("mappings/history.json")
    lock = _load("sources/wikipedia.lock.json")
    pages = {key: fetch(key, page["revision"]) for key, page in lock["pages"].items()}

    def rows(page, index):
        return pages[page][index]["rows"]

    def source(page):
        entry = lock["pages"][page]
        query = urllib.parse.urlencode({"title": entry["title"].replace(" ", "_"), "oldid": entry["revision"]})
        return {"title": entry["title"], "url": f"{lock['site']}/w/index.php?{query}"}

    shapes = _load("dpr-2024/provinces.json")["districts"]
    shapes_slugs = sorted(shapes)
    official = _load("official/figures.json")
    charts = _load("transcriptions/pemilu-asia.json")
    province_names = {}
    for name, slug in config["provinceIds"].items():
        province_names.setdefault(slug, name)
    for slug in shapes_slugs:
        province_names.setdefault(slug, slug.replace("-", " ").title())
    elections = []
    for item in config["legislative"] + config["presidential"]:
        result = wiki_results.national(rows(item["page"], item["table"]), item.get("column"))
        if "column" in item:  # candidates who did not reach this round have no figure
            result["rows"] = [r for r in result["rows"] if r["votes"] is not None]
        findings = wiki_results.check(result)
        record = {k: item[k] for k in ("id", "year", "date", "body", "context", "label") if k in item}
        record.update(kind=item.get("kind", "presidential"), source=source(item["page"]), **result)
        if "provinces" in item:
            record["provinces"] = _provinces(item, rows, config, shapes, result, findings)
        elif any(item["id"] in chart["results"] for chart in charts["provinces"].values()):
            record["provinces"] = {**percentage_areas(charts["provinces"], item["id"], province_names),
                                   "source": charts["source"]}
        for field in ("councilSeats",):
            if field in item:
                grid = rows(item["page"], item[field])
                record[field] = [r for r in grid if not r[0].startswith("Source") and any(r)]
        record["findings"] = findings
        if "councilSeats" in record:
            header, *body = record["councilSeats"]
            for row in body:
                total = sum(wiki_results.number(c) or 0 for c in row[1:-1])
                if total != wiki_results.number(row[-1]):
                    record["findings"].append(f"Provincial council seats for {row[0]} add to {total}, "
                                              f"the stated total is {row[-1]}.")
        figures = official.get(record["id"])
        record["check"] = compare(record, figures)
        if figures:
            record["check"].update(documents=figures["documents"], note=figures.get("note"),
                                   reports=figures.get("reports", []))
        elections.append(derive(record))

    selections = [{**{k: item[k] for k in ("id", "date", "office")}, "source": source(item["page"]),
                   **wiki_results.national(rows(item["page"], item["table"]))}
                  for item in config["selections"]]
    regional = {name: [entry for index in config["regional"][name]
                       for entry in wiki_results.governors(rows(config["regional"]["page"], index))]
                for name in ("governors", "mayors", "regents")}
    regional["source"] = source(config["regional"]["page"])

    OUTPUT.mkdir(parents=True, exist_ok=True)
    for name, value in (("elections", elections), ("selections", selections), ("regional", regional)):
        (OUTPUT / f"{name}.json").write_text(
            json.dumps(value, ensure_ascii=False, indent=1, sort_keys=True) + "\n",
            encoding="utf-8", newline="\n")
    for e in elections:
        print(e["id"], "rows", len(e["rows"]), "valid", e["valid"], "elected", e["elected"],
              "appointed", e["appointed"], "reg", e["registered"], "prov",
              len(e.get("provinces", {}).get("rows", [])), "findings", e["findings"])
    print({k: len(v) for k, v in regional.items() if k != "source"})


if __name__ == "__main__":
    main()
