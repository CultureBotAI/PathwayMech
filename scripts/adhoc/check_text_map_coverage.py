"""Verify issue #896 coverage and #895 marker routing in Chrome (2026-12-10).

Input is an archived native PathwayMech pages directory URL with a trailing slash.
Print coverage, viewport and the HTTP status of the yeast glycolysis marker.
"""
import argparse
from urllib.parse import urljoin

GLYCOLYSIS = "gomodel:YeastPathways_GLYCOLYSIS"


def native_points(page, base):
    page.goto(urljoin(base, "map.html"), wait_until="domcontentloaded")
    payload = page.locator('script#corpus-map-data[type="application/json"]')
    if not payload.count():
        raise ValueError(
            "map.html lacks native #corpus-map-data. For the published shared viewer, "
            "follow docs/STAGE_SAVED_MAPS.md#verify-the-published-shared-maps."
        )
    return payload.evaluate("el => JSON.parse(el.textContent).points")


def check(page, base):
    points = native_points(page, base)
    page.goto(urljoin(base, "browse.html"))
    catalogue = set(page.locator("#pathway-list li[data-id]").evaluate_all(
        "rows => rows.map(row => row.dataset.id)"
    ))
    page.goto(urljoin(base, "index.html"))
    card = page.locator("article.home-card", has=page.get_by_text("Corpus text embedding map"))
    home_summary = card.locator("p").inner_text()
    card.get_by_role("link").click()
    page.wait_for_url(urljoin(base, "map.html"))
    projected = {point["id"] for point in points}
    assert projected <= catalogue
    coverage = f"{len(projected):,} of {len(catalogue):,} pathways"
    assert coverage in home_summary and coverage in page.locator(".map-intro").inner_text()

    point = next(point for point in points if point["id"] == GLYCOLYSIS)
    page.get_by_role("searchbox", name="Search pathways").fill(GLYCOLYSIS)
    canvas = page.locator("#map-canvas")
    position = canvas.evaluate("""(c, p) => {
      const bounds = c.getBoundingClientRect();
      return {x: (42 + p.x * (c.width - 84)) * bounds.width / c.width,
              y: (42 + (1 - p.y) * (c.height - 84)) * bounds.height / c.height};
    }""", point)
    canvas.hover(position=position)
    assert GLYCOLYSIS in page.locator("#map-tooltip").inner_text()
    expected = urljoin(base, point["url"])
    with page.expect_response(
        lambda response: response.url == expected and response.request.is_navigation_request()
        and response.frame == page.main_frame
    ) as result:
        canvas.click(position=position)
    page.wait_for_url(expected)
    status = result.value.status
    assert status in (200, 304) and GLYCOLYSIS in page.locator("main").inner_text()
    print(f"{page.viewport_size['width']} px: {coverage}; selected record HTTP {status}")


def main():
    from playwright.sync_api import sync_playwright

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
