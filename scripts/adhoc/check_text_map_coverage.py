"""Verify issue #896 coverage and #895 marker routing in Chrome (2026-12-10).

Input is an archived native PathwayMech pages directory URL with a trailing slash.
Print coverage, viewport and both HTTP responses for the yeast glycolysis marker.
"""

import argparse
from urllib.parse import parse_qs, urljoin, urlsplit

from playwright.sync_api import expect, sync_playwright

GLYCOLYSIS = "gomodel:YeastPathways_GLYCOLYSIS"


def marker_position(canvas, point):
    return canvas.evaluate(
        """(c, p) => {
      const bounds = c.getBoundingClientRect();
      return {x: (42 + p.x * (c.width - 84)) * bounds.width / c.width,
              y: (42 + (1 - p.y) * (c.height - 84)) * bounds.height / c.height};
    }""",
        point,
    )


def choose_filters(page, prefix, point, *, grounding=False):
    available = page.locator(f"#{prefix}-taxon option").evaluate_all("els => els.map(e => e.value)")
    taxon = next((t for t in point["taxa"] if t in available), None)
    if taxon is None:
        raise ValueError("The selected marker has no corresponding taxon control option")
    values = {"color": "top_taxon", "type": point["pathway_type"], "taxon": taxon}
    if grounding:
        values["grounding"] = "yes" if point["has_proteins"] else "no"
    for name, value in values.items():
        page.locator(f"#{prefix}-{name}").select_option(value)
    page.locator(f"#{prefix}-query").fill(point["id"])
    page.wait_for_url(lambda url: parse_qs(urlsplit(url).query).get("q") == [point["id"]])
    return {"q": point["id"], **values}


def check_bookmark(page, prefix, values, status):
    params = parse_qs(urlsplit(page.url).query)
    for name, value in values.items():
        default = ["pathways"] if (prefix, name) == ("seq", "mode") else None
        assert params.get(name, default) == [value], (name, value, params)
        control = "query" if name == "q" else name
        expect(page.locator(f"#{prefix}-{control}")).to_have_value(value)
    expect(page.locator(f"#{prefix}-status")).to_have_text(status)


def check_marker(page, base, prefix, point, identity, labels=()):
    canvas = page.locator(f"#{prefix}-canvas")
    # Move away before returning to the marker, including after history restoration.
    page.mouse.move(1, 1)
    position = marker_position(canvas, point)
    canvas.hover(position=position)
    tip = page.locator(f"#{prefix}-tooltip")
    expect(tip).to_be_visible()
    for label in (point["id"], *labels):
        expect(tip).to_contain_text(label)
    target = urljoin(base, point["url"])
    with page.expect_response(
        lambda r: r.url == target and r.request.is_navigation_request()
        and r.frame == page.main_frame
    ) as result:
        canvas.click(position=position)
    expect(page).to_have_url(target)
    status = result.value.status
    assert status in (200, 304)
    expect(page.locator("main #pathway-identity code")).to_have_text(identity)
    return status


def cold_bookmark(page, bookmark, prefix, filters, status):
    cold = page.context.browser.new_page(viewport=page.viewport_size)
    try:
        cold.goto(bookmark)
        expect(cold).to_have_url(bookmark)
        check_bookmark(cold, prefix, filters, status)
    finally:
        cold.close()


def reset_controls(page, base, route, prefix, defaults):
    page.locator(f"#{prefix}-reset").click()
    expect(page).to_have_url(urljoin(base, route))
    for key, value in defaults.items():
        expect(page.locator(f"#{prefix}-{key}")).to_have_value(value)


def native_payload(page, route, element):
    payload = page.locator(f'script#{element}[type="application/json"]')
    if not payload.count():
        raise ValueError(
            f"{route} lacks native #{element}. For the published shared viewer, "
            "follow docs/STAGE_SAVED_MAPS.md#verify-the-published-shared-maps."
        )
    return payload.evaluate("el => JSON.parse(el.textContent)")


def native_points(page, base):
    page.goto(urljoin(base, "map.html"), wait_until="domcontentloaded")
    return native_payload(page, "map.html", "corpus-map-data")["points"]


def check(page, base):
    points = native_points(page, base)
    page.goto(urljoin(base, "browse.html"))
    catalogue = set(
        page.locator("#pathway-list li[data-id]").evaluate_all(
            "rows => rows.map(row => row.dataset.id)"
        )
    )
    page.goto(urljoin(base, "index.html"))
    card = page.locator("article.home-card", has=page.get_by_text("Corpus text embedding map"))
    home_summary = card.locator("p").inner_text()
    card.get_by_role("link").click()
    page.wait_for_url(urljoin(base, "map.html"), wait_until="domcontentloaded")
    projected = {point["id"] for point in points}
    assert projected <= catalogue
    coverage = f"{len(projected):,} of {len(catalogue):,} pathways"
    assert coverage in home_summary and coverage in page.locator(".map-intro").inner_text()

    point = next(point for point in points if point["id"] == GLYCOLYSIS)
    filters = choose_filters(page, "map", point, grounding=True)
    bookmark = page.url
    status = f"1 of {len(points)} markers visible"
    check_bookmark(page, "map", filters, status)
    cold_bookmark(page, bookmark, "map", filters, status)
    page.reload()
    responses = []
    for _ in range(2):
        check_bookmark(page, "map", filters, status)
        responses.append(check_marker(page, base, "map", point, GLYCOLYSIS))
        page.go_back()
        expect(page).to_have_url(bookmark)
    reset_controls(
        page,
        base,
        "map.html",
        "map",
        {"query": "", "type": "", "taxon": "", "grounding": "", "color": "pathway_type"},
    )
    total = len(points)
    expect(page.locator("#map-status")).to_have_text(f"{total} of {total} markers visible")
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    print(
        f"{page.viewport_size['width']} px: {coverage}; "
        f"selected record HTTP {responses[0]}, then HTTP {responses[1]}"
    )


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
