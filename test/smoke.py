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


def fixture(folder):
    records, report = run()
    parties = [{**p, "shortName": p["name"]} for p in PARTIES]
    write(folder / "summary.json", summary(records, parties, CONFIG, report))
    write(folder / "search.json", search_index(records))
    for record in records:
        write(folder / "district" / f"{record['id']}.json", with_allocation(record, {"satu", "dua"}))
    write(folder / "map.json", {"derivation": "C", "viewBox": [0, 0, 10, 10], "districts": {
        "contoh-i": {"path": "M1 1l8 0 0 8z", "box": [1, 1, 8, 8]}}})


class Quiet(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map,
                      ".js": "text/javascript"}

    def log_message(self, *args):
        pass


def check(page, base):
    page.goto(base)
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

    page.get_by_role("link", name="Search").click()
    page.get_by_label("Candidate name").fill("c")
    expect(page.locator("#results li")).to_have_count(1)

    page.get_by_role("link", name="About").click()
    expect(page.locator("#view")).to_contain_text("not affiliated")
    expect(page.locator("#view")).to_contain_text("has not approved")

    before = page.evaluate("document.documentElement.dataset.theme || ''")
    page.get_by_role("button", name="Switch colour theme").click()
    assert page.evaluate("document.documentElement.dataset.theme") != before

    page.set_viewport_size({"width": 360, "height": 740})
    for route in ("", "#/map", "#/districts", "#/district/contoh-i"):
        page.goto(base + route)
        expect(page.locator("h1")).to_be_visible()
        assert page.evaluate("document.documentElement.scrollWidth") <= 360, route

    page.goto(base + "#/district/no-such-district")
    expect(page.locator("#view")).to_contain_text("could not be loaded")


def main():
    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder)
        fixture(root / "data")
        assemble_site(root / "data", root / "www" / "indonesia-elections")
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
