"""Check pre-migration sequence map navigation in Chrome, CLAW #426, 2026-12-12.

Input is a published PathwayMech /pages/ URL. Verify both legacy bookmarks, a
protein with multiple record destinations, its pathway centroid, and Back on a
phone and desktop. Output is a per-viewport receipt.
"""

import argparse
from urllib.parse import parse_qs, urljoin, urlsplit

from check_text_map_coverage import marker_position
from playwright.sync_api import expect, sync_playwright


def check(page, base):
    page.goto(urljoin(base, "index.html"))
    page.locator('a[href="sequence-map.html"]').last.click()
    mode = page.get_by_label("Projection view")
    query = page.locator("#seq-query")
    status = page.locator("#seq-status")
    canvas = page.locator("#seq-canvas")
    payload = page.locator("#seq-map-data").evaluate("el => JSON.parse(el.textContent)")
    proteins, pathways = payload["proteins"], payload["pathways"]
    protein = next(p for p in proteins if len(p["pathway_urls"]) > 1)
    pathway = next(p for p in pathways if protein["id"] in p["proteins"])

    for view, point, count, unit in (
        ("pathways", pathway, len(pathways), "pathway centroids"),
        ("proteins", protein, len(proteins), "proteins"),
    ):
        mode.select_option(view)
        page.locator("#seq-color").select_option("top_taxon")
        query.fill(point["id"])
        expect(status).to_have_text(f"1 of {count} {unit} visible")
        bookmark = page.url
        params = parse_qs(urlsplit(bookmark).query)
        assert params["q"] == [point["id"]] and params["color"] == ["top_taxon"]
        assert params.get("mode", ["pathways"]) == [view]
        page.reload()
        expect(mode).to_have_value(view)
        expect(query).to_have_value(point["id"])
        expect(status).to_have_text(f"1 of {count} {unit} visible")
        position = marker_position(canvas, point)
        canvas.hover(position=position)
        expect(page.locator("#seq-tooltip")).to_contain_text(point["id"])
        if view == "proteins":
            for label in point["pathway_labels"]:
                expect(page.locator("#seq-tooltip")).to_contain_text(label)
        target = urljoin(base, point["url"])
        with page.expect_response(lambda response, target=target: response.url == target) as result:
            canvas.click(position=position)
        expect(page).to_have_url(target)
        assert result.value.status == 200
        page.go_back()
        expect(page).to_have_url(bookmark)
        expect(query).to_have_value(point["id"])
        expect(status).to_have_text(f"1 of {count} {unit} visible")
        page.get_by_role("button", name="Reset filters & zoom").click()
        expect(mode).to_have_value("pathways")
        expect(status).to_have_text(f"{len(pathways)} of {len(pathways)} pathway centroids visible")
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
