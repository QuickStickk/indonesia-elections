"""National results 1955-2024 and 2024 regional heads from pinned Wikipedia revisions.

Run: python -m scripts.build_history
Output, data/history/, is secondary and licensed CC BY-SA 4.0 (see DATA_LICENSE.md).
"""
import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

from scripts.history_view import derive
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


def _province_findings(result, table):
    findings = []
    for i, name in enumerate(table["candidates"]):
        values = [row["votes"][i] for row in table["rows"]]
        row = next((r for r in result["rows"] if set(r["name"].split()) & set(name.split())), None)
        if row is None or None in values:
            findings.append(f"Province figures for {name or 'an unnamed column'} could not be checked.")
        elif sum(values) != row["votes"]:
            findings.append(f"Province votes for {row['name']} add to {sum(values):,}, "
                            f"the national figure is {row['votes']:,}.")
    return findings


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

    official = _load("official/figures.json")
    elections = []
    for item in config["legislative"] + config["presidential"]:
        result = wiki_results.national(rows(item["page"], item["table"]), item.get("column"))
        if "column" in item:  # candidates who did not reach this round have no figure
            result["rows"] = [r for r in result["rows"] if r["votes"] is not None]
        findings = wiki_results.check(result)
        record = {k: item[k] for k in ("id", "year", "date", "body", "context", "label", "map") if k in item}
        record.update(kind=item.get("kind", "presidential"), source=source(item["page"]), **result)
        if isinstance(item.get("provinces"), int):
            table = wiki_results.provinces(rows(item["page"], item["provinces"]))
            if "overseas" in item:
                extra = rows(item["page"], item["overseas"])[-1]
                votes = [wiki_results.number(extra[i]) for i in (2, 4)]
                table["rows"].append({"name": "Overseas", "votes": votes})
            findings += _province_findings(result, table)
            if item.get("map"):
                for row in table["rows"]:
                    row["id"] = config["provinceIds2024"].get(row["name"])
            record["provinces"] = table
        for field in ("provinceSeats", "councilSeats"):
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
            record["check"].update(documents=figures["documents"], note=figures.get("note"))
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
