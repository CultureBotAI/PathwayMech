"""Check the staged #914 shared map in desktop and mobile Chrome (2026-12-12).

Inputs are the real staged bundle, matching native pages, and the CLAW viewer.
Outputs are per-viewport receipts for counts, bookmarks, and destination identity.
"""

import argparse
import hashlib
import json
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Thread

from playwright.sync_api import expect, sync_playwright


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


def check(page, url, text, seq, records):
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.goto(url)
    coverage = page.locator("[data-map-coverage]")
    expect(coverage).to_contain_text(f"{len(text['points'])} of {len(records)} shown")
    page.get_by_role("combobox", name="Map set").select_option(seq["set_id"])
    (layer,) = seq["layers"]
    expect(coverage).to_contain_text(f"{len(layer['points'])} of {len(records)} shown")
    expect(page.locator("[data-map-provenance]")).to_contain_text("mean member positions")
    mode = page.get_by_role("combobox", name="Projection view")
    mode.select_option(seq["view_id"])
    expect(coverage).to_contain_text(f"{len(seq['points'])} shown")
    expect(coverage).to_contain_text("total unknown")
    query = page.get_by_label("Search map records")
    point = next(row for row in seq["points"] if len(row["links"]) > 1)
    query.fill(point["id"])
    result = page.locator("[data-map-results] > li")
    expect(result).to_have_count(1)
    bookmark = page.url
    page.reload()
    expect(mode).to_have_value(seq["view_id"])
    expect(query).to_have_value(point["id"])
    details = result.locator("details")
    details.locator("summary").press("Enter")
    links = details.get_by_role("link")
    expect(links).to_have_text([link["label"] for link in point["links"]])
    destination = next(link for link in point["links"] if link["page"] != point["page"])
    details.get_by_role("link", name=destination["label"], exact=True).press("Enter")
    expect(page.locator("main #pathway-identity code")).to_have_text(records[destination["page"]])
    page.go_back()
    expect(page).to_have_url(bookmark)
    expect(query).to_have_value(point["id"])
    expect(result).to_have_count(1)
    page.get_by_role("button", name="Reset search").press("Enter")
    expect(query).to_be_focused()
    single = next(row for row in seq["points"] if len(row["links"]) == 1)
    query.fill(single["id"])
    expect(result).to_have_count(1)
    expect(result.get_by_role("link")).to_have_text(single["links"][0]["label"])
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    assert not errors, errors
    print(f"{page.viewport_size['width']} px: three views, secondary link, Back and reset passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("bundle", "pages", "claw"):
        parser.add_argument("--" + name, type=Path, required=True)
    args = parser.parse_args()
    bundle = args.bundle.resolve()
    index = json.loads((bundle / "index.json").read_bytes())
    native = args.pages.resolve()
    catalogue = (native / "pathway_index.json").read_bytes()
    assert hashlib.sha256(catalogue).hexdigest() == index["catalogue"]["sha256"]
    routes = {row["page"]: row["id"] for row in json.loads(catalogue)["records"]}
    sets = {s["id"]: json.loads((bundle / s["path"]).read_bytes()) for s in index["sets"]}
    viewer = args.claw.resolve() / "src/kg_microbe_embeddings/viewer"
    with TemporaryDirectory() as folder, sync_playwright() as playwright:
        root = Path(folder)
        pages = root / "PathwayMech/pages"
        pages.mkdir(parents=True)
        (pages / "data").symlink_to(bundle, target_is_directory=True)
        (pages / "records").symlink_to(native / "records", target_is_directory=True)
        for name, digest in json.loads((viewer / "release.json").read_bytes())["files"].items():
            assert hashlib.sha256((viewer / name).read_bytes()).hexdigest() == digest
            (pages / name).symlink_to(viewer / name)
        (pages / "preview.html").write_text(
            '<!doctype html><meta name="viewport" content="width=device-width, initial-scale=1">'
            '<link rel="stylesheet" href="viewer.css"><main data-claw-map '
            'data-index="data/index.json" data-record-root="./"></main>'
            '<script type="module" src="viewer.js"></script>'
        )
        with ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=root)) as server:
            thread = Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                browser = playwright.chromium.launch(channel="chrome")
                for width in (1280, 390):
                    page = browser.new_page(viewport={"width": width, "height": 850})
                    url = f"http://127.0.0.1:{server.server_port}/PathwayMech/pages/preview.html"
                    check(page, url, sets["pathway-text"], sets["protein-sequence"], routes)
                    page.close()
                browser.close()
            finally:
                server.shutdown()
                thread.join()


if __name__ == "__main__":
    main()
