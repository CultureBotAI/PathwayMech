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
from urllib.parse import parse_qs, urljoin, urlsplit

from playwright.sync_api import expect, sync_playwright


class QuietHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        # The preview host has no organization-wide favicon. Chrome requests it implicitly.
        if self.path == "/favicon.ico":
            self.send_response(204)
            self.end_headers()
            return
        super().do_GET()

    def log_message(self, format, *args):
        pass


def monitor(page, errors):
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.on(
        "console",
        lambda message: (
            errors.append(f"{message.location.get('url')} {message.text}")
            if message.type == "error"
            else None
        ),
    )
    page.on(
        "response",
        lambda response: (
            errors.append(f"{response.status} {response.url}") if response.status >= 400 else None
        ),
    )
    page.on("requestfailed", lambda request: errors.append(f"{request.failure} {request.url}"))


def check(page, url, text, seq, records, forced_colors):
    errors = []
    monitor(page, errors)

    def fits():
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), page.url

    page.goto(url)
    assert page.evaluate("matchMedia('(forced-colors: active)').matches") == forced_colors
    coverage = page.locator("[data-map-coverage]")
    expect(coverage).to_contain_text(f"{len(text['points'])} of {len(records)} shown")
    fits()
    select_set = page.get_by_role("combobox", name="Map set")
    select_set.select_option(seq["set_id"])
    (layer,) = seq["layers"]
    expect(coverage).to_contain_text(f"{len(layer['points'])} of {len(records)} shown")
    expect(page.locator("[data-map-provenance]")).to_contain_text("mean member positions")
    fits()
    mode = page.get_by_role("combobox", name="Projection view")
    mode.select_option(seq["view_id"])
    expect(coverage).to_contain_text(f"{len(seq['points'])} shown")
    expect(coverage).to_contain_text("total unknown")
    fits()
    query = page.get_by_label("Search map records")
    searches = [
        " ".join(
            [
                row["id"],
                row["label"],
                *row["search_terms"],
                *(link["label"] for link in row["links"]),
            ]
        ).lower()
        for row in seq["points"]
    ]

    def unique(multilink):
        return next(
            row
            for row in seq["points"]
            if (len(row["links"]) > 1) == multilink
            and sum(row["id"].lower() in search for search in searches) == 1
        )

    point = unique(True)
    query.fill(point["id"])
    result = page.locator("[data-map-results] > li")
    expect(result).to_have_count(1)
    expect(result).to_contain_text(point["id"])
    expected_state = {"q": [point["id"]], "set": [seq["set_id"]], "mode": [seq["view_id"]]}
    page.wait_for_function(
        "expected => Object.entries(expected).every(([k,[v]]) => "
        "new URL(location.href).searchParams.get(k) === v)",
        arg=expected_state,
    )
    bookmark = page.url
    assert parse_qs(urlsplit(bookmark).query) == expected_state and bookmark != url
    # A new browser context restores the URL without sharing DOM, storage or history.
    colors = "active" if forced_colors else "none"
    with page.context.browser.new_context(
        viewport=page.viewport_size, forced_colors=colors
    ) as clean:
        fresh = clean.new_page()
        monitor(fresh, errors)
        fresh.goto(bookmark)
        expect(fresh.get_by_role("combobox", name="Map set")).to_have_value(seq["set_id"])
        expect(fresh.get_by_role("combobox", name="Projection view")).to_have_value(seq["view_id"])
        expect(fresh.get_by_label("Search map records")).to_have_value(point["id"])
        expect(fresh.locator("[data-map-results] > li")).to_contain_text(point["id"])
    page.reload()
    expect(mode).to_have_value(seq["view_id"])
    expect(query).to_have_value(point["id"])
    details = result.locator("details")
    summary = details.locator("summary")
    summary.press("Enter")
    expect(summary).to_be_focused()
    expect(details).to_have_attribute("open", "")
    links = details.get_by_role("link")
    expect(links).to_have_text([link["label"] for link in point["links"]])
    hrefs = links.evaluate_all("items => items.map(a => a.href)")
    assert hrefs == [urljoin(url, link["page"]) for link in point["links"]]
    assert hrefs.count(urljoin(url, point["page"])) == 1

    def check_disclosure(focused):
        expect(details).to_have_attribute("open", "")
        expect(focused).to_be_focused()
        expect(focused).to_be_in_viewport()
        fits()
        if not forced_colors:
            return
        assert focused.evaluate("""el => {
            const s = getComputedStyle(el);
            const paint = document.createElement('canvas').getContext('2d');
            paint.fillStyle = s.outlineColor;
            paint.fillRect(0, 0, 1, 1);
            return el.matches(':focus-visible') && s.outlineStyle !== 'none' &&
              parseFloat(s.outlineWidth) > 0 && paint.getImageData(0, 0, 1, 1).data[3] > 0;
        }""")
        assert links.evaluate_all("""items => items.every(el => {
            const box = el.getBoundingClientRect();
            return box.width > 0 && box.height > 0 && box.left >= 0 && box.right <= innerWidth;
        })""")

    check_disclosure(summary)
    destination = next(link for link in point["links"] if link["page"] != point["page"])
    dest_index = hrefs.index(urljoin(url, destination["page"]))
    links.nth(dest_index).press("Enter")
    expect(page.locator("main #pathway-identity code")).to_have_text(records[destination["page"]])
    page.go_back()
    expect(page).to_have_url(bookmark)
    expect(select_set).to_have_value(seq["set_id"])
    expect(mode).to_have_value(seq["view_id"])
    expect(query).to_have_value(point["id"])
    expect(result).to_have_count(1)
    expect(result).to_contain_text(point["id"])
    check_disclosure(links.nth(dest_index))
    page.get_by_role("button", name="Reset search").press("Enter")
    expect(query).to_be_focused()
    single = unique(False)
    query.fill(single["id"])
    expect(result).to_have_count(1)
    expect(result.get_by_role("link")).to_have_text(single["links"][0]["label"])
    fits()
    assert not errors, errors
    print(
        f"{page.viewport_size['width']} px ({colors} forced colors): "
        "three views, expanded disclosure, secondary link, Back focus and reset passed"
    )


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
    sets = {}
    for entry in index["sets"]:
        assert entry["id"] in ("pathway-text", "protein-sequence") and entry["id"] not in sets
        assert entry["path"] == entry["id"] + ".json"
        raw = (bundle / entry["path"]).read_bytes()
        assert hashlib.sha256(raw).hexdigest() == entry["sha256"]
        sets[entry["id"]] = json.loads(raw)
    viewer = args.claw.resolve() / "src/kg_microbe_embeddings/viewer"
    with TemporaryDirectory() as folder, sync_playwright() as playwright:
        root = Path(folder)
        pages = root / "PathwayMech/pages"
        pages.mkdir(parents=True)
        (pages / "data").symlink_to(bundle, target_is_directory=True)
        for name in ("records", "assets", "style.css"):
            (pages / name).symlink_to(native / name, target_is_directory=(native / name).is_dir())
        viewer_files = json.loads((viewer / "release.json").read_bytes())["files"]
        assert set(viewer_files) == {"viewer.js", "viewer.css"}
        for name, digest in viewer_files.items():
            assert hashlib.sha256((viewer / name).read_bytes()).hexdigest() == digest
            (pages / name).symlink_to(viewer / name)
        (pages / "preview.html").write_text(
            '<!doctype html><meta name="viewport" content="width=device-width, initial-scale=1">'
            '<link rel="icon" href="data:,"><link rel="stylesheet" href="viewer.css">'
            "<main data-claw-map "
            'data-index="data/index.json" data-record-root="./"></main>'
            '<script type="module" src="viewer.js"></script>'
        )
        with ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=root)) as server:
            thread = Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                with playwright.chromium.launch(channel="chrome") as browser:
                    for width, forced in ((1280, False), (390, False), (390, True)):
                        with browser.new_context(
                            viewport={"width": width, "height": 850},
                            forced_colors="active" if forced else "none",
                        ) as ctx:
                            url = f"http://127.0.0.1:{server.server_port}/PathwayMech/pages/preview.html"
                            check(
                                ctx.new_page(),
                                url,
                                sets["pathway-text"],
                                sets["protein-sequence"],
                                routes,
                                forced,
                            )
            finally:
                server.shutdown()
                thread.join()


if __name__ == "__main__":
    main()
