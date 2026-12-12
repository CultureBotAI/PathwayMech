"""Check pre-migration sequence map navigation in Chrome, CLAW #426, 2026-12-12.

Input is a published PathwayMech /pages/ URL. Verify both legacy bookmarks, a
protein with multiple record destinations, its pathway centroid, and Back on a
phone and desktop. Output is a per-viewport receipt.
"""

import argparse
import sys
from pathlib import Path
from urllib.parse import parse_qs, urljoin, urlsplit

from playwright.sync_api import expect, sync_playwright

# Allow python -P or PYTHONSAFEPATH without relying on the caller's working directory.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_text_map_coverage import (  # noqa: E402
    check_bookmark,
    check_marker,
    choose_filters,
    cold_bookmark,
    reset_controls,
)


def check(page, base):
    page.goto(urljoin(base, "index.html"))
    page.locator('a[href="sequence-map.html"]').last.click()
    page.wait_for_url(urljoin(base, "sequence-map.html"), wait_until="domcontentloaded")
    mode = page.get_by_label("Projection view")
    status = page.locator("#seq-status")
    payload = page.locator("#seq-map-data").evaluate("el => JSON.parse(el.textContent)")
    proteins, pathways = payload["proteins"], payload["pathways"]
    protein = next(p for p in proteins if len(p["pathway_urls"]) > 1)
    by_url = {p["url"]: p for p in pathways}
    pathway = next(by_url[link] for link in protein["pathway_urls"] if link != protein["url"])
    assert protein["id"] in pathway["proteins"]

    for view, point, count, unit in (
        ("pathways", pathway, len(pathways), "pathway centroids"),
        ("proteins", protein, len(proteins), "proteins"),
    ):
        mode.select_option(view)
        filters = choose_filters(page, "seq", point)
        filters["mode"] = view
        expect(status).to_have_text(f"1 of {count} {unit} visible")
        bookmark = page.url
        params = parse_qs(urlsplit(bookmark).query)
        assert params["q"] == [point["id"]] and params["color"] == ["top_taxon"]
        assert params.get("mode", ["pathways"]) == [view]
        expected = f"1 of {count} {unit} visible"
        cold_bookmark(page, bookmark, "seq", filters, expected)
        page.reload()
        for _ in range(2):
            expect(mode).to_have_value(view)
            check_bookmark(page, "seq", filters, expected)
            check_marker(
                page,
                base,
                "seq",
                point,
                by_url[point["url"]]["id"],
                point.get("pathway_labels", ()),
            )
            page.go_back()
            expect(page).to_have_url(bookmark)
        reset_controls(
            page,
            base,
            "sequence-map.html",
            "seq",
            {"mode": "pathways", "query": "", "type": "", "taxon": "", "color": "pathway_type"},
        )
        expect(status).to_have_text(f"{len(pathways)} of {len(pathways)} pathway centroids visible")
    for path in protein["pathway_urls"]:
        response = page.goto(urljoin(base, path))
        assert response and response.status in (200, 304) and response.url == urljoin(base, path)
        expect(page.locator("main #pathway-identity code")).to_have_text(by_url[path]["id"])
    width = page.viewport_size["width"]
    print(f"{width} px: both sequence bookmarks, primary links and Back passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pages_url")
    parser.add_argument("--channel", default="chrome")
    args = parser.parse_args()
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(channel=args.channel)
        for width in (1280, 390):
            page = browser.new_page(viewport={"width": width, "height": 850})
            check(page, args.pages_url.rstrip("/") + "/")
            page.close()
        browser.close()


if __name__ == "__main__":
    main()
