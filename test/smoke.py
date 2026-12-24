"""Browser check of the staged site, on synthetic data, under the Pages subpath.

Run: python test/smoke.py            (uses installed Edge)
     SMOKE_CHANNEL=chrome python test/smoke.py
"""
import functools
import http.server
import json
import os
import sys
import tempfile
import threading
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parents[1]), str(Path(__file__).resolve().parent)]

from playwright.sync_api import expect, sync_playwright

from scripts.assemble_site import assemble_site
from scripts.site_data import search_index, summary, with_allocation
from test_build import CONFIG, PARTIES, run


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value), encoding="utf-8")


def history(folder):
    source = {"title": "Sample", "url": "https://example.org/"}
    base = {"year": 2000, "date": "1 May 2000", "source": source, "findings": [], "invalid": None,
            "registered": None, "turnout": None, "elected": None, "appointed": None, "valid": 10}
    write(folder / "elections.json", [
        {**base, "id": "leg1971", "year": 1971, "kind": "legislative", "body": "DPR", "context": "new-order",
         "check": {"status": "differs", "matched": 1, "unchecked": ["Invalid ballots"], "note": None,
                   "sums": {"shown": True, "official": False},
                   "reports": [{"title": "Sample report", "url": "https://example.org/r"}],
                   "differs": [{"item": "Partai Lama votes", "shown": 10, "official": 12}],
                   "documents": [{"title": "Sample decision", "url": "https://example.org/d.pdf", "pages": "3"}]},
         "appointed": 1, "elected": 2,
         "rows": [{"name": "Partai Lama", "votes": 10, "share": 1.0, "seats": 2, "appointed": 1}],
         "provinces": {"measure": "seats", "candidates": ["PL", "PB"], "parties": ["Golkar", "United Development Party"],
                       "rows": [{"name": "Contoh", "id": "contoh", "ids": ["contoh"], "votes": [1, 1], "share": [0.5, 0.5], "lead": [0, 1]},
                                {"name": "Jauh", "ids": [], "votes": [2, 0], "share": [1.0, 0.0], "lead": [0]}]}},
        {**base, "id": "leg1977", "year": 1977, "kind": "legislative", "body": "DPR",
         "check": {"status": "partly checked", "matched": 1, "differs": [], "unchecked": ["Golkar seats"], "note": None,
                   "documents": [{"title": "Sample book", "url": "https://example.org/b.pdf", "pages": "4"}]},
         "rows": [
            {"name": "Golkar", "votes": 10, "share": 1.0, "seats": 1}],
         "provinces": {"measure": "percent", "candidates": ["Golkar"], "parties": ["Golkar"],
                       "source": {"title": "Sample charts", "url": "https://example.org/c"},
                       "rows": [{"name": "Contoh", "id": "contoh", "ids": ["contoh"], "votes": [66], "share": [0.66],
                                 "lead": [0], "includes": "Tetangga"}]}},
        {**base, "id": "pres2024", "year": 2024, "kind": "presidential", "label": "2024",
         "check": {"status": "not checked", "matched": 0, "differs": [], "unchecked": ["Valid votes"]},
         "rows": [{"name": "Ani", "runningMate": "Budi", "party": "X", "votes": 10, "share": 1.0}],
         "provinces": {"measure": "votes", "candidates": ["Ani"], "parties": ["Ani"], "rows": [
             {"name": "Contoh", "id": "contoh", "ids": ["contoh"], "votes": [10], "share": [1.0], "lead": [0]}]}},
    ])
    write(folder / "selections.json", [{**base, "id": "sel", "office": "President", "rows": [
        {"name": "Citra", "runningMate": "", "party": "Y", "votes": 3}]}])
    write(folder / "regional.json", {"source": source, "mayors": [], "regents": [],
                                     "governors": [{"region": "Contoh", "elected": "Dewi (Z)", "note": ""}]})


def fixture(folder):
    records, report = run()
    parties = [{**p, "shortName": p["name"]} for p in PARTIES]
    write(folder / "summary.json", summary(records, parties, CONFIG, report))
    write(folder / "search.json", search_index(records))
    for record in records:
        write(folder / "district" / f"{record['id']}.json", with_allocation(record, {"satu", "dua"}))
    write(folder / "provinces.json", {"viewBox": [0, 0, 10, 10], "districts": {
        "contoh": {"path": "M1 1l8 0 0 8z", "box": [1, 1, 8, 8]}}})
    write(folder / "map.json", {"derivation": "C", "viewBox": [0, 0, 10, 10], "districts": {
        "contoh-i": {"path": "M1 1l8 0 0 8z", "box": [1, 1, 8, 8]}}})


class Quiet(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map,
                      ".js": "text/javascript"}

    def log_message(self, *args):
        pass


def check(page, base):
    page.goto(base)
    expect(page.locator("h1")).to_have_text("Indonesia's national elections, 1955 to 2024")
    expect(page.locator("table.overview").first).to_contain_text("2 of 2")
    page.goto(base)
    expect(page.locator("table.overview").first).to_contain_text("Partly checked")
    page.goto(f"{base}#/election/leg1977")
    expect(page.locator("#view")).to_contain_text("1 could not be compared")
    page.locator("svg.map a").press("Enter")
    expect(page.locator("aside.card")).to_contain_text("66%")
    expect(page.locator("aside.card")).to_contain_text("still include Tetangga")
    expect(page.locator("aside.card")).to_contain_text("Sample charts")
    page.goto(base)
    page.get_by_role("link", name="DPR 1971").click()
    expect(page.locator("#view")).to_contain_text("not freely competitive")
    expect(page.locator("#view")).to_contain_text("appointed")
    expect(page.locator("#view")).to_contain_text("Partai Lama")
    expect(page.locator("table.differences")).to_contain_text("12")
    expect(page.locator("#view")).to_contain_text("do not add up to its own total")
    expect(page.get_by_role("link", name="Sample report")).to_be_visible()
    expect(page.locator("svg.map a")).to_have_attribute("aria-label", "Contoh: tied, PL 1, PB 1")
    expect(page.locator(".legend")).to_contain_text("Tied")
    expect(page.locator("#view")).to_contain_text("Not drawn: Jauh")
    page.get_by_label("Colour by").select_option("1")
    expect(page.locator("svg.map a")).to_have_attribute("aria-label", "Contoh: PB 1, 50.00% of seats")
    expect(page.locator(".legend")).to_contain_text("Over 35%")
    expect(page.locator("#view")).to_contain_text("Sample decision")
    expect(page.locator("#view")).to_contain_text("Not compared: Invalid ballots")

    page.goto(base + "#/president")
    expect(page.locator("#view")).to_contain_text("not popular votes")
    page.get_by_role("link", name="President 2024").click()
    expect(page.locator("#view")).to_contain_text("Ani and Budi")
    card = page.locator("aside.card")
    expect(card).to_be_hidden()
    page.locator("svg.map a").press("Enter")
    expect(card.locator("h2")).to_have_text("Contoh")
    expect(card).to_contain_text("Most votes")
    expect(card).to_contain_text("100.00%")
    expect(card).to_contain_text("DPR 1971")
    expect(card).to_contain_text("Tied: PL and PB")
    page.keyboard.press("Escape")
    expect(card).to_be_hidden()
    expect(page.locator("#view")).to_contain_text("Not checked against an official document")
    expect(page.locator("svg.map a")).to_have_count(1)
    expect(page.locator("svg.map a")).to_have_attribute("aria-label", "Contoh: Ani 100.00%")

    page.goto(base + "#/regional")
    expect(page.locator("#view")).to_contain_text("Dewi (Z)")

    page.goto(base + "#/dpr-2024")
    expect(page.locator("h1")).to_have_text("DPR election, 14 February 2024")
    expect(page.locator("#view")).to_contain_text("2 seats")
    expect(page.locator(".hemicycle circle")).to_have_count(2)
    expect(page.locator("table.parties tbody tr")).to_have_count(2)

    page.get_by_role("link", name="Districts").click()
    expect(page.locator(".district-card")).to_have_count(1)
    page.locator(".district-card").click()
    expect(page.locator("h1")).to_contain_text("CONTOH I")
    expect(page.locator(".candidate.elected")).to_have_count(2)
    expect(page.locator("table.allocation tbody tr")).to_have_count(2)

    page.get_by_role("link", name="Map").click()
    shape = page.locator("svg.map a")
    expect(shape).to_have_count(1)
    expect(shape).to_have_attribute("aria-label", "CONTOH I: most votes Partai Satu")
    page.get_by_label("Colour by").select_option("satu")
    expect(shape).to_have_attribute("aria-label", "CONTOH I: Partai Satu 2 of 2 seats")
    shape.focus()
    expect(page.locator("#readout")).to_contain_text("2 of 2")
    shape.press("Enter")
    expect(page.locator("h1")).to_contain_text("CONTOH I")

    page.get_by_role("link", name="Candidates").click()
    page.get_by_label("Candidate name").fill("c")
    expect(page.locator("#results li")).to_have_count(1)

    page.get_by_role("link", name="About").click()
    expect(page.locator("#view")).to_contain_text("not affiliated")
    expect(page.locator("#view")).to_contain_text("has not approved")
    expect(page.locator("#view")).to_contain_text("CC BY-SA 4.0")

    expect(page.locator('nav a[aria-current="page"]')).to_have_text("About")
    page.goto(base)
    expect(page.locator('nav a[aria-current="page"]')).to_have_text("All elections")
    rows = page.locator("table.overview").first.locator("tbody tr")
    expect(rows.locator(".swatch")).to_have_count(rows.count())
    page.goto(base + "#/about")

    before = page.evaluate("document.documentElement.dataset.theme || ''")
    page.get_by_role("button", name="Switch colour theme").click()
    assert page.evaluate("document.documentElement.dataset.theme") != before

    page.set_viewport_size({"width": 360, "height": 740})
    for route in ("", "#/president", "#/regional", "#/election/leg1971", "#/election/pres2024", "#/dpr-2024", "#/map", "#/districts", "#/district/contoh-i"):
        page.goto(base + route)
        expect(page.locator("h1")).to_be_visible()
        assert page.evaluate("document.documentElement.scrollWidth") <= 360, route

    page.goto(base + "#/district/no-such-district")
    expect(page.locator("#view")).to_contain_text("could not be loaded")


def main():
    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder)
        fixture(root / "data")
        history(root / "history")
        assemble_site(root / "data", root / "www" / "indonesia-elections", root / "history")
        handler = functools.partial(Quiet, directory=str(root / "www"))
        server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
        threading.Thread(target=server.serve_forever, daemon=True).start()
        base = f"http://127.0.0.1:{server.server_port}/indonesia-elections/"
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(channel=os.environ.get("SMOKE_CHANNEL", "msedge"))
            page = browser.new_page()
            errors = []
            page.on("pageerror", lambda error: errors.append(str(error)))
            check(page, base)
            browser.close()
        server.shutdown()
        assert not errors, errors
    print("smoke test passed")


if __name__ == "__main__":
    main()
