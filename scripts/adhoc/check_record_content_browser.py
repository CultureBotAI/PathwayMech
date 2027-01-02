"""Check PathwayMech's record-content facet pilot in Chrome (2026-12-12).

Inputs: a local preview or published pages directory URL and this checkout's source
YAML. Output: verified source/card parity, filter counts, detail links and viewport.
Run with uv run --no-project --with playwright --with PyYAML python and this script.
"""

import argparse
import re
from pathlib import Path
from urllib.parse import parse_qs, urljoin, urlsplit

import yaml

FEATURES = {
    "publications": "Publication IDs",
    "protein-grounded": "Protein participants",
    "reaction-mechanisms": "Detailed reaction mechanisms",
    "gene-clusters": "Biosynthetic gene clusters",
}
CARDS = "#pathway-list > li[data-id]"
YEAST_RECORD = "gomodel:YeastPathways_GLYCOLYSIS"


def source_vectors(directory):
    """Count document sections independently of the site generator and its data flags."""
    records = {}
    for path in sorted(path for path in directory.rglob("*.yaml") if path.is_file()):
        record = yaml.safe_load(path.read_text(encoding="utf-8"))
        assert record["id"] not in records
        present = {
            "publications": any(re.fullmatch(r"PMID:[0-9]+|DOI:10\.[^/\s]+/\S+", ref["id"])
                                for ref in record["references"]),
            "protein-grounded": any(node["id"].startswith("UniProtKB:")
                                    or node.get("category") in {"protein", "gene_product"}
                                    for node in record["participants"]),
            "reaction-mechanisms": bool(record.get("reaction_mechanisms")),
            "gene-clusters": bool(record.get("gene_clusters")),
        }
        records[record["id"]] = {
            key: "present" if value else "missing" for key, value in present.items()
        }
    assert records
    return records


def card_vectors(page):
    cards = page.locator(CARDS).evaluate_all("""cards => cards.map(card => {
      const strip = card.querySelector('.content-vector[role="img"]');
      return {
        id: card.dataset.id,
        name: strip?.getAttribute('aria-label'),
        cells: Array.from(strip?.querySelectorAll('.content-cell') || [],
          cell => [cell.dataset.feature, cell.dataset.state, cell.innerText])
      };
    })""")
    assert cards and all(card["name"] for card in cards), "Missing accessible record-content vector"
    assert len({card["id"] for card in cards}) == len(cards), "Repeated catalogue ID"
    vectors = {}
    for card in cards:
        assert [key for key, _, _ in card["cells"]] == list(FEATURES), card["id"]
        states = {}
        for key, state, visible_text in card["cells"]:
            symbol, explanation = {"present": ("+", "present"), "missing": ("−", "not recorded"),
                                   "unassessed": ("?", "not assessed")}[state]
            assert visible_text.startswith(symbol), "Missing non-colour indication"
            assert f"{FEATURES[key]}: {explanation}" in card["name"]
            states[key] = state
        vectors[card["id"]] = states
    return vectors


def check_results(page, expected, total):
    from playwright.sync_api import expect

    rows = page.locator(CARDS + ":visible")
    expect(rows).to_have_count(len(expected))
    assert set(rows.evaluate_all("rows => rows.map(row => row.dataset.id)")) == expected
    expect(page.locator("#pathway-status")).to_have_text(
        f"{len(expected)} of {total} pathways match"
    )
    if not expected:
        expect(page.locator("#pathway-empty")).to_be_visible()


def check_short_desktop(page, url):
    """Exercise the sidebar while the document is halfway through a long catalogue."""
    from playwright.sync_api import expect

    page.goto(url)
    ids = set(card_vectors(page))
    page.locator('[data-content-filter="gene-clusters"]').select_option("missing")
    page.evaluate("window.scrollTo(0, document.documentElement.scrollHeight / 2)")
    page.wait_for_function("window.scrollY > innerHeight")
    mid_list = page.evaluate("window.scrollY")
    sidebar = page.locator(".facet-sidebar")
    bounds = sidebar.bounding_box()
    assert bounds and 0 <= bounds["y"] < 120, "Desktop filters left the viewport"
    page.mouse.move(bounds["x"] + 30, bounds["y"] + 100)
    page.mouse.wheel(0, 560)
    reset = page.locator('#pathway-search [type="reset"]')
    status = page.locator("#pathway-status")
    bottom_link = sidebar.get_by_role("link", name="Explore ESM-2 sequence map", exact=False)
    for control in (reset, status, bottom_link):
        expect(control).to_be_in_viewport(ratio=1, timeout=2000)
    assert abs(page.evaluate("window.scrollY") - mid_list) < 8, "Wheel scrolled past the controls"
    sort = page.locator("#pathway-sort")
    sort.focus()
    sort.press("Tab")
    expect(reset).to_be_focused()
    page.keyboard.press("Tab")
    page.keyboard.press("Tab")
    expect(bottom_link).to_be_focused()
    expect(bottom_link).to_be_in_viewport(ratio=1)
    page.keyboard.press("Shift+Tab")
    page.keyboard.press("Shift+Tab")
    expect(reset).to_be_focused()
    # Keyboard activation must also work from the middle of the list.
    reset.press("Enter")
    check_results(page, ids, len(ids))
    height = page.viewport_size["height"]
    print(f"1280 × {height}: Reset, count and final sidebar link reachable halfway down the list")


def check_interaction(page, url, screenshots, source):
    from playwright.sync_api import expect

    errors = []
    page.on("pageerror", lambda exc: errors.append(str(exc)))
    page.goto(url)
    vectors = card_vectors(page)
    assert vectors == source, "Rendered catalogue differs from its source YAML"
    ids = set(vectors)
    total = len(ids)
    check_results(page, ids, total)
    controls = page.locator("select[data-content-filter]")
    keys = controls.evaluate_all("controls => controls.map(c => c.dataset.contentFilter)")
    assert keys == list(FEATURES)
    clipped = controls.evaluate_all("""controls => controls.filter(control => {
      const style = getComputedStyle(control);
      const canvas = document.createElement('canvas').getContext('2d');
      canvas.font = style.font;
      const available = control.clientWidth - parseFloat(style.paddingLeft)
                        - parseFloat(style.paddingRight) - 18; // native dropdown arrow
      return Array.from(control.options).some(option => canvas.measureText(option.text).width
                                                        > available + 1);
    }).map(control => control.id)""")
    assert not clipped, f"Content filter option text clipped: {clipped}"
    legend = page.locator(".content-key")
    expect(legend).to_be_visible()
    expect(legend).to_contain_text("Not recorded")
    expect(legend).to_contain_text("? Not assessed")
    for label in FEATURES.values():
        expect(legend).to_contain_text(label)
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), "Viewport overflow"

    for key in FEATURES:
        control = page.locator(f'[data-content-filter="{key}"]')
        expect(control).to_have_accessible_name(FEATURES[key])
        unknown = control.locator('option[value="unassessed"]')
        expect(unknown).to_have_text("Not assessed (0)")
        expect(unknown).to_be_disabled()
        for state in ("present", "missing"):
            expected = {rid for rid, values in vectors.items() if values[key] == state}
            option = control.locator(f'option[value="{state}"]')
            expect(option).to_have_text(re.compile(rf"\({len(expected)}\)"))
            control.select_option(state)
            check_results(page, expected, total)
        control.select_option("")

    required, excluded = "publications", "gene-clusters"
    required_control = page.locator(f'[data-content-filter="{required}"]')
    required_control.focus()
    required_control.press("p")
    required_control.press("Tab")
    expect(required_control).to_have_value("present")
    expect(page.locator('[data-content-filter="protein-grounded"]')).to_be_focused()
    page.locator(f'[data-content-filter="{excluded}"]').select_option("missing")
    mixed = {
        rid for rid, v in vectors.items() if v[required] == "present" and v[excluded] == "missing"
    }
    assert mixed
    check_results(page, mixed, total)
    page.locator("#pathway-sort").select_option("id-asc")
    shown = page.locator(CARDS + ":visible")
    assert shown.evaluate_all("""rows => rows.every((r, i) => !i ||
      rows[i-1].dataset.id.localeCompare(r.dataset.id) <= 0)""")
    query = parse_qs(urlsplit(page.url).query)
    assert required in query["has"] and excluded in query["missing"]
    page.reload()
    check_results(page, mixed, total)
    expect(required_control).to_have_value("present")
    expect(page.locator(f'[data-content-filter="{excluded}"]')).to_have_value("missing")
    page.locator("#pathway-query").fill("<unmatched>")
    check_results(page, set(), total)
    reset = page.locator('#pathway-search [type="reset"]')
    reset.focus()
    reset.press("Enter")
    check_results(page, ids, total)
    assert not {"has", "missing", "q"}.intersection(parse_qs(urlsplit(page.url).query))
    if screenshots:
        page.locator("#pathway-query").fill("glucose")
        matching = page.locator(CARDS + ":visible")
        patterns = matching.evaluate_all("rows => rows.map(row => row.dataset.content)")
        assert len(set(patterns)) > 1, "Choose a preview query that shows different card content"
        width = page.viewport_size["width"]
        if width < 600:
            legend.evaluate("el => el.scrollIntoView({block: 'start'})")
        else:
            page.evaluate("window.scrollTo(0, 0)")
        page.screenshot(path=screenshots / f"record-content-{width}.png")

    page.goto(url + "?grounding=protein-grounded")
    grounded = {rid for rid, v in vectors.items() if v["protein-grounded"] == "present"}
    check_results(page, grounded, total)
    # Restoring an old unknown-state bookmark must keep an empty cohort explicit.
    page.goto(url + "?unassessed=gene-clusters")
    expect(page.locator('[data-content-filter="gene-clusters"]')).to_have_value("unassessed")
    check_results(page, set(), total)
    page.goto(url)
    page.locator("#pathway-query").fill(YEAST_RECORD)
    check_results(page, {YEAST_RECORD}, total)
    page.locator(CARDS + ":visible a").first.click()
    expect(page.locator("main")).to_contain_text(YEAST_RECORD)
    assert not errors, errors
    print(f"{page.viewport_size['width']} px: {total} cards, {len(mixed)} mixed matches, link OK")
    return total


def check_details(page, url, source):
    from playwright.sync_api import expect

    page.goto(url)
    for key in FEATURES:
        control = page.locator(f'[data-content-filter="{key}"]')
        for state in ("present", "missing"):
            expected = {rid for rid, values in source.items() if values[key] == state}
            control.select_option(state)
            if not expected:
                check_results(page, expected, len(source))
                continue
            row = page.locator(CARDS + ":visible").first
            identifier = row.get_attribute("data-id")
            assert source[identifier][key] == state
            previous = page.url
            row.get_by_role("link").click()
            expect(page.locator("#pathway-identity")).to_have_text(identifier)
            if key == "publications":
                ids = page.locator('li[id^="reference-"] code').all_text_contents()
                citation_id = re.compile(r"PMID:[0-9]+|DOI:10\.[^/\s]+/\S+")
                found = any(citation_id.fullmatch(value) for value in ids)
            elif key == "protein-grounded":
                found = page.locator('tr[id^="component-"]').evaluate_all("""rows => rows.some(r =>
                  r.cells[0].querySelector('code').textContent.startsWith('UniProtKB:') ||
                  /^(protein|gene product)(?:$|Detail only)/.test(r.cells[1].textContent))""")
            elif key == "reaction-mechanisms":
                found = bool(page.locator("section.reaction-mechanism").count())
            else:
                heading = page.get_by_role("heading", name="Biosynthetic gene clusters", exact=True)
                found = bool(heading.count())
            assert found == (state == "present"), (identifier, key, state)
            page.go_back()
            expect(page).to_have_url(previous)
            expect(control).to_have_value(state)
            check_results(page, expected, len(source))
        control.select_option("")
    print("Checked all four filters, record details for nonempty results and Back navigation.")


def main():
    from playwright.sync_api import expect, sync_playwright

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pages_url")
    parser.add_argument("--channel", default="chrome")
    parser.add_argument("--screenshots", type=Path, help="Save desktop and mobile preview PNGs")
    args = parser.parse_args()
    if args.screenshots:
        args.screenshots.mkdir(parents=True, exist_ok=True)
    url = urljoin(args.pages_url.rstrip("/") + "/", "browse.html")
    source = source_vectors(Path(__file__).resolve().parents[2] / "data" / "pathways")
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(channel=args.channel)
        for height in (640, 720):
            with browser.new_context(viewport={"width": 1280, "height": height}) as context:
                check_short_desktop(context.new_page(), url)
        views = ((1280, 970, "light"), (390, 850, "dark"), (320, 700, "light"))
        for width, height, theme in views:
            viewport = {"width": width, "height": height}
            with browser.new_context(viewport=viewport, color_scheme=theme) as context:
                screenshots = args.screenshots if width in (1280, 390) else None
                page = context.new_page()
                total = check_interaction(page, url, screenshots, source)
                if width == 1280:
                    check_details(page, url, source)
        with browser.new_context(viewport={"width": 390, "height": 850},
                                 java_script_enabled=False) as context:
            page = context.new_page()
            page.goto(url)
            assert len(card_vectors(page)) == total
            expect(page.locator(".content-key").first).to_be_visible()
            expect(page.locator("#pathway-search")).to_be_hidden()
            link = page.locator(f'{CARDS}[data-id="{YEAST_RECORD}"] a').first
            link.click()
            expect(page.locator("main")).to_contain_text(YEAST_RECORD)
            print(f"JavaScript disabled: {total} card strips and a working record link")
        browser.close()


if __name__ == "__main__":
    main()
