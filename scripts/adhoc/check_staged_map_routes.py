"""Verify opt-in PathwayMech map URLs against native Pages and Chrome for #940, 2026-12-12.

Inputs are the staged preview and (optionally) a native public Pages root. Outputs
are a JSON receipt of counts and ordered row/link digests, never raw record data.
"""

import argparse
import hashlib
import json
import re
from functools import partial
from http.server import ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from urllib.parse import parse_qsl, urlencode, urljoin, urlsplit
from urllib.request import urlopen

from check_staged_map_browser import QuietHandler, monitor
from check_staged_route_points import verify_points, verify_scalar_matches
from playwright.sync_api import expect, sync_playwright


def digest(data):
    return hashlib.sha256(data).hexdigest()


def inspect_sources(root, live):
    pages = root / "PathwayMech/pages"
    installed = pages / "map-preview"
    release = json.loads((installed / "release.json").read_bytes())
    bundle = json.loads((root / "index.json").read_bytes())
    canonical_sets = {item["id"]: item for item in bundle["sets"]}
    assert release["source_revision"] == bundle["catalogue"]["revision"]
    assert set(release["routes"]) == {"map.html", "sequence-map.html"}
    assert set(release["viewer"]["files"]) == {"viewer.css", "viewer.js"}
    for name, sha in release["viewer"]["files"].items():
        assert digest((installed / name).read_bytes()) == sha
    assert digest((installed / "route.js").read_bytes()) == release["route_js_sha256"]
    for name, item in release["routes"].items():
        data = (pages / item["native"]).read_bytes()
        assert digest(data) == item["native_sha256"] == bundle["source_files"]["pages/" + name]
        if live:
            with urlopen(urljoin(live.rstrip("/") + "/", name), timeout=30) as response:
                assert response.read() == data, name
        assert (pages / name).read_bytes() != data
        (entry,) = json.loads((installed / item["index"]).read_bytes())["sets"]
        routed = (installed / entry["path"]).read_bytes()
        canonical = canonical_sets[entry["id"]]
        verify_points(canonical, (root / canonical["path"]).read_bytes(), entry, routed)
    return release


def address(root, page, params):
    return (
        root
        + page
        + "?"
        + urlencode({**params, "from": "route-check", "set": "host"})
        + "#main-content"
    )


def parameters(url):
    parsed = urlsplit(url)
    return parsed.path, sorted(parse_qsl(parsed.query, keep_blank_values=True)), parsed.fragment


def native_link(page, native_name):
    target = page.locator("#native-map")
    expect(target).to_have_attribute("href", re.compile(re.escape(native_name)))
    page.wait_for_function("""() => {
        const href = new URL(document.querySelector('#native-map').href);
        return href.search === location.search && href.hash === location.hash;
    }""")
    assert parameters(target.evaluate("a => a.href")) == (
        urlsplit(page.url).path.rsplit("/", 1)[0] + "/" + native_name,
        *parameters(page.url)[1:],
    )


def layout(page):
    document_width = page.evaluate("""() => ({
        content: document.documentElement.scrollWidth,
        viewport: document.documentElement.clientWidth
    })""")
    assert document_width["viewport"] == page.viewport_size["width"]
    assert document_width["content"] <= document_width["viewport"], (page.url, document_width)


def text_case(native, shared, base, constraints):
    native.goto(address(base, "native-map.html", constraints))
    expect(native.locator("#map-status")).to_contain_text("of 270 markers visible")
    rows = native.evaluate("""() => window.nativeMap.points.filter(p => p._active)
        .map(p => [p.id, new URL(p.url, location.href).pathname])""")
    url = address(base, "map.html", constraints)
    shared.goto(url)
    status = shared.locator("[data-map-status]")
    expect(status).to_contain_text(f"{len(rows)} matching record")
    observed = []
    for start in range(0, max(1, len(rows)), 20):
        if start:
            shared.get_by_role("button", name="Next").click()
        observed.extend(
            shared.locator("[data-map-results] > li").evaluate_all(
                "items => items.map(li => [li.dataset.mapPoint, "
                "new URL(li.querySelector('a').href).pathname])"
            )
        )
    assert rows == observed
    assert parameters(shared.url) == parameters(url)
    expect(shared.locator("[data-map-coverage]")).to_contain_text("270 of 330 shown")
    native_link(shared, "native-map.html")
    layout(shared)
    return {"count": len(rows), "ordered_rows_sha256": digest(json.dumps(rows).encode())}


def compare_menus(native, shared, prefix="map"):
    for name in ("type", "taxon") if prefix == "seq" else ("type", "taxon", "grounding"):
        original = native.locator("#" + prefix + "-" + name + " option").evaluate_all(
            "opts => opts.map(o => [o.value, o.textContent])"
        )
        actual = shared.locator(f'[data-map-filter="{name}"] option').evaluate_all(
            r"opts => opts.map(o => [o.value, o.textContent.replace(/ \([\d,]+\)$/, '')])"
        )
        assert actual == original, name


def compare_colors(native, shared, prefix):
    source = native.locator("#" + prefix + "-color")
    target = shared.locator("[data-map-color]")
    options = "opts => opts.map(o => [o.value, o.textContent])"
    choices = source.locator("option").evaluate_all(options)
    assert choices == target.locator("option").evaluate_all(options)
    labels = []
    for choice, _ in choices:
        source.select_option(choice)
        target.select_option(choice)
        expected = native.locator("#" + prefix + "-legend .legend-item").evaluate_all(
            """items => items.map(li => [li.querySelector('.legend-label').textContent,
              li.querySelector('.legend-swatch').style.backgroundColor])"""
        )
        actual = shared.locator("[data-map-legend] li").evaluate_all(
            """items => items.map(li => [li.textContent,
              li.querySelector('.claw-map-swatch').style.backgroundColor])"""
        )
        assert actual == expected and actual, choice
        if prefix == "map" and choice == "pathway_type":
            assert len(actual) == 10
            ranked = sum(int(re.search(r"\((\d+)\)$", label)[1]) for label, _ in actual)
            overflow = shared.locator("[data-map-legend] > [data-map-overflow]")
            expect(overflow).to_have_text(f"Remaining categories ({270 - ranked})")
            assert 0 < ranked < 270
            note = shared.locator(".claw-map-high-contrast-note")
            swatches = shared.locator("[data-map-legend] .claw-map-swatch")
            expect(swatches).to_have_count(11)
            forced = shared.evaluate("matchMedia('(forced-colors: active)').matches")
            for value in (True, False, forced):
                shared.emulate_media(forced_colors="active" if value else "none")
                if value:
                    expect(note).to_be_visible()
                else:
                    expect(note).to_be_hidden()
                expect(shared.locator("[data-map-legend] .claw-map-swatch:visible")).to_have_count(
                    0 if value else 11
                )
            assert ranked + int(re.search(r"\((\d+)\)$", overflow.inner_text())[1]) == 270
        labels.append(
            {
                "color": choice,
                "groups": len(actual),
                "legend_sha256": digest(json.dumps(actual).encode()),
            }
        )
    return labels


def check_text_history(page, base):
    route = address(base, "map.html", {"taxon": "Saccharomyces cerevisiae"})
    page.goto(route)
    status = page.locator("[data-map-status]")
    expect(status).to_contain_text("11 matching records")
    history_length = page.evaluate("history.length")
    grounding = page.locator('[data-map-filter="grounding"]')
    for value, count in (("no", 0), ("", 11)):
        grounding.select_option(value)
        expect(status).to_contain_text(f"{count} matching records")
        assert dict(parameters(page.url)[1]).get("grounding", "") == value
        assert page.evaluate("history.length") == history_length
        native_link(page, "native-map.html")
    first = page.locator("[data-map-results] > li").first.get_by_role("link")
    record = first.evaluate("a => a.href")
    first.press("Enter")
    expect(page).to_have_url(record)
    expect(page.locator("#pathway-identity code")).to_be_visible()
    page.go_back()
    expect(page).to_have_url(route)
    expect(first).to_be_focused()
    history_length = page.evaluate("history.length")
    grounding.select_option("no")
    expect(status).to_contain_text("0 matching records")
    native_link(page, "native-map.html")
    bookmark = page.url
    assert page.evaluate("history.length") == history_length
    page.go_forward()
    expect(page).to_have_url(record)
    page.go_back()
    expect(page).to_have_url(bookmark)
    page.reload()
    expect(page.locator('[data-map-filter="grounding"]')).to_have_value("no")
    native_link(page, "native-map.html")
    native_url = page.locator("#native-map").evaluate("a => a.href")
    page.locator("#native-map").press("Enter")
    expect(page).to_have_url(native_url)
    expect(page.locator("#map-grounding")).to_have_value("no")
    page.go_back()
    expect(page).to_have_url(bookmark)
    page.go_forward()
    expect(page).to_have_url(native_url)
    page.go_back()
    expect(page).to_have_url(bookmark)
    retired = address(base, "map.html", {"type": "retired-class", "color": "retired-color"})
    page.goto(retired)
    expect(status).to_contain_text("0 matching records")
    expect(page.locator("[data-map-legend]")).to_contain_text("color choice is unavailable")
    assert parameters(page.url) == parameters(retired)
    page.get_by_role("button", name="Reset map").press("Enter")
    expect(status).to_contain_text("270 matching records")
    assert parameters(page.url) == parameters(address(base, "map.html", {}))
    expect(page.get_by_role("searchbox")).to_be_focused()
    page.locator(".skip-link").press("Enter")
    expect(page.locator("#main-content")).to_be_focused()


def check_cold_defaults(page, base):
    for route, query, count in (
        ("map.html", "mode=texts&mode=archived&color=pathway_type", 270),
        ("sequence-map.html", "mode=pathways&color=pathway_type", 216),
    ):
        url = base + route + "?" + query + "&set=opaque&from=first&from=second#main-content"
        page.goto(url)
        expect(page.locator("[data-map-status]")).to_contain_text(f"{count} matching records")
        assert page.url == url
        page.reload()
        expect(page.locator("[data-map-status]")).to_contain_text(f"{count} matching records")
        assert page.url == url
        native_link(page, "native-" + route)
        page.get_by_role("button", name="Reset map").click()
        expected = ["texts", "archived"] if route == "map.html" else []
        pairs = parse_qsl(urlsplit(page.url).query)
        assert [v for k, v in pairs if k == "mode"] == expected
        assert [v for k, v in pairs if k == "from"] == ["first", "second"]
        native_link(page, "native-" + route)


def compare_sequence_rows(native, page, view):
    expected = native.evaluate(
        """view => window.nativeSequence[view].filter(row => row._active).map(row =>
        [row.id, (row.pathway_urls || [row.url])
        .map(value => new URL(value, location.href).pathname)])""",
        view,
    )
    seen = []
    expect(page.locator("[data-map-status]")).to_contain_text(f"{len(expected)} matching records")
    for start in range(0, max(1, len(expected)), 20):
        if start:
            page.get_by_role("button", name="Next").click()
        seen.extend(
            page.locator("[data-map-results] > li").evaluate_all(
                """items => items.map(row => [row.dataset.mapPoint, [...row.querySelectorAll('a')]
            .map(link => new URL(link.href).pathname)])"""
            )
        )
    assert seen == expected, view
    return {"count": len(seen), "ordered_destinations_sha256": digest(json.dumps(seen).encode())}


def sequence_case(native, page, base, view, constraints):
    params = {"mode": view, **constraints}
    native.goto(address(base, "native-sequence-map.html", params))
    expect(native.locator("#seq-status")).to_contain_text("visible")
    url = address(base, "sequence-map.html", params)
    page.goto(url)
    expect(page.get_by_role("combobox", name="Projection view")).to_have_value(view)
    for key in ("type", "taxon"):
        expect(native.locator("#seq-" + key)).to_have_value(params.get(key, ""))
        expect(page.locator(f'[data-map-filter="{key}"]')).to_have_value(params.get(key, ""))
    expect(page.get_by_role("searchbox")).to_have_value(params.get("q", ""))
    result = compare_sequence_rows(native, page, view)
    assert page.url == url
    native_link(page, "native-sequence-map.html")
    layout(page)
    return {"view": view, "constraints": constraints, **result}


def sequence_canary(native, page, base):
    result = sequence_case(native, page, base, "pathways", {"q": "UniProtKB:P07650"})
    assert result["count"] == 2
    return result


def check_sequence_filter_history(native, page, base):
    """Edit a live cohort, change view, follow a filtered record, then reopen the bookmark."""
    taxon = "Escherichia coli (strain K12)"
    params = {"mode": "proteins", "taxon": taxon}
    sequence_case(native, page, base, "proteins", {"taxon": taxon})
    history = page.evaluate("history.length")
    for key, value in (
        ("q", "UniProtKB:P07650"),
        ("type", "nucleotide-metabolism"),
        ("mode", "pathways"),
    ):
        if key == "q":
            native.locator("#seq-query").fill(value)
            page.get_by_role("searchbox").fill(value)
        else:
            native.locator("#seq-" + key).select_option(value)
            control = (
                page.get_by_role("combobox", name="Projection view")
                if key == "mode"
                else page.locator('[data-map-filter="type"]')
            )
            control.select_option(value)
        params[key] = value
        observed = compare_sequence_rows(native, page, params["mode"])
        assert observed["count"] > 0
        assert page.evaluate("history.length") == history
        native_link(page, "native-sequence-map.html")
        assert parameters(page.url)[1:] == parameters(native.url)[1:]
    bookmark = page.url
    first = page.locator("[data-map-results] > li").first
    record_id = first.get_attribute("data-map-point")
    link = first.get_by_role("link")
    link.press("Enter")
    expect(page.locator("#pathway-identity code")).to_have_text(record_id)
    page.go_back()
    expect(page).to_have_url(bookmark)
    expect(link).to_be_focused()
    assert compare_sequence_rows(native, page, "pathways") == observed
    page.reload()
    expect(page).to_have_url(bookmark)
    assert compare_sequence_rows(native, page, "pathways") == observed
    return observed


def check_sequence(native, page, base):
    mode = page.get_by_role("combobox", name="Projection view")
    reset = page.get_by_role("button", name="Reset map")
    status = page.locator("[data-map-status]")
    start = address(base, "sequence-map.html", {})
    page.goto(start)
    expect(mode).to_have_value("pathways")
    expect(status).to_contain_text("216 matching records")
    native.goto(address(base, "native-sequence-map.html", {}))
    expect(native.locator("#seq-status")).to_contain_text("216 of 216 pathway centroids")
    colors = {"pathways": compare_colors(native, page, "seq")}
    compare_menus(native, page, "seq")
    rows = {"pathways": compare_sequence_rows(native, page, "pathways")}
    native_link(page, "native-sequence-map.html")
    history_length = page.evaluate("history.length")
    mode.select_option("proteins")
    native.locator("#seq-mode").select_option("proteins")
    expect(status).to_contain_text("994 matching records")
    colors["proteins"] = compare_colors(native, page, "seq")
    rows["proteins"] = compare_sequence_rows(native, page, "proteins")
    assert page.evaluate("history.length") == history_length
    native_link(page, "native-sequence-map.html")
    expect(page).to_have_url(re.compile(r"[?&]mode=proteins(?:&|#|$)"))
    saved = page.url
    page.reload()
    expect(mode).to_have_value("proteins")
    expect(status).to_contain_text("994 matching records")
    native_link(page, "native-sequence-map.html")
    first = page.locator("[data-map-results] > li").first
    if first.locator("summary").count():
        first.locator("summary").press("Enter")
    link = first.get_by_role("link").first
    destination = link.evaluate("a => a.href")
    link.press("Enter")
    expect(page).to_have_url(destination)
    expect(page.locator("#pathway-identity code")).to_be_visible()
    page.go_back()
    expect(page).to_have_url(saved)
    expect(mode).to_have_value("proteins")
    try:
        expect(link).to_be_focused()
    except AssertionError as error:
        focus = page.evaluate("""() => ({activeTag: document.activeElement?.tagName,
            activeId: document.activeElement?.id, fragment: location.hash,
            navigation: performance.getEntriesByType('navigation')[0]?.type,
            pendingReturn: Boolean(history.state?.clawMapReturn)})""")
        raise AssertionError(f"Expected record-link focus after Back: {focus}") from error
    page.go_forward()
    expect(page).to_have_url(destination)
    page.go_back()
    expect(page).to_have_url(saved)
    reset.press("Enter")
    expect(mode).to_have_value("pathways")
    expect(status).to_contain_text("216 matching records")
    assert parameters(page.url) == parameters(start)
    native_link(page, "native-sequence-map.html")
    cases = [sequence_canary(native, page, base)]
    # Span field boundaries so a query built from a set of terms or from the
    # wrong label order cannot pass a collection of single-word checks.
    boundary_queries = native.evaluate("""() => {
        const centroid = window.nativeSequence.pathways[0];
        const protein = window.nativeSequence.proteins[0];
        return {pathways: centroid.id + '  ' + centroid.proteins[0],
                proteins: protein.id + ' ' + protein.pathway_labels[0]};
    }""")
    scalar_fields = native.evaluate("""() => {
        const points = [...window.nativeSequence.pathways, ...window.nativeSequence.proteins];
        return Object.fromEntries(['taxon', 'gene_symbol'].map(key => {
            const values = points.map(p => p[key]).filter(v => typeof v === 'string' && v.trim());
            return [key, {populated: values.length, query: values[0] || null}];
        }));
    }""")
    assert scalar_fields["taxon"]["populated"] > 0
    rows["scalar_search_fields"] = scalar_fields
    for view in ("pathways", "proteins"):
        boundary = sequence_case(native, page, base, view, {"q": boundary_queries[view]})
        assert boundary["count"] > 0
        cases.append(boundary)
        for sample in scalar_fields.values():
            if sample["query"]:
                cases.append(sequence_case(native, page, base, view, {"q": sample["query"]}))
        for constraints in (
            {"q": "uNiPrOtKb:P07650"},
            {"q": "nucleotide"},
            {"type": "nucleotide-metabolism"},
            {"taxon": "Escherichia coli (strain K12)"},
            {
                "q": "nucleotide",
                "type": "nucleotide-metabolism",
                "taxon": "Escherichia coli (strain K12)",
            },
            {"q": "no-such-record"},
        ):
            cases.append(sequence_case(native, page, base, view, constraints))
        # The sequence map has no native grounding control.
        url = address(base, "sequence-map.html", {"mode": view, "grounding": "yes"})
        page.goto(url)
        expect(status).to_contain_text("Unavailable in this view")
        expect(page.locator("[data-map-results] > li")).to_have_count(0)
        assert page.url == url
        native_link(page, "native-sequence-map.html")
        reset.click()
        expect(status).to_contain_text("216 matching records")
        assert parameters(page.url) == parameters(start)
        retired = address(base, "sequence-map.html", {"mode": view, "taxon": "retired taxon"})
        page.goto(retired)
        expect(status).to_contain_text("0 matching records")
        expect(page.locator('[data-map-filter="taxon"]')).to_have_value("retired taxon")
        assert page.url == retired
        native_link(page, "native-sequence-map.html")
    verify_scalar_matches(scalar_fields, cases)
    rows["filtered"] = cases
    rows["edited"] = check_sequence_filter_history(native, page, base)
    held = address(
        base,
        "sequence-map.html",
        {
            "mode": "proteins",
            "q": "archived search",
            "type": "archived class",
            "taxon": "archived term",
            "grounding": "yes",
        },
    )
    page.goto(held)
    expect(status).to_contain_text("Unavailable in this view")
    expect(page.locator("[data-map-results] > li")).to_have_count(0)
    assert parameters(page.url) == parameters(held)
    native_link(page, "native-sequence-map.html")
    expect(page.locator("[data-map-coverage]")).to_contain_text("994 shown")
    archived_url = page.locator("#native-map").evaluate("a => a.href")
    page.locator("#native-map").press("Enter")
    expect(page).to_have_url(archived_url)
    expect(page.locator("#seq-status")).to_contain_text("0 of 994")
    page.go_back()
    expect(status).to_contain_text("Unavailable in this view")
    reset.press("Enter")
    expect(status).to_contain_text("216 matching records")
    assert parameters(page.url) == parameters(start)
    bad = address(base, "sequence-map.html", {"mode": "retired", "q": "archived search"})
    page.goto(bad)
    expect(page.get_by_role("status")).to_contain_text(
        "unavailable for the bookmarked projection mode"
    )
    assert parameters(page.url) == parameters(bad)
    native_link(page, "native-sequence-map.html")
    page.evaluate("location.hash='updated-fragment'")
    clear = page.get_by_role("link", name="Clear projection mode")
    clear.focus()
    expect(clear).to_have_attribute("href", re.compile("#updated-fragment$"))
    page.get_by_role("link", name="Clear projection mode").click()
    expect(status).to_contain_text("0 matching records")
    page.go_back()
    expect(page.get_by_role("status")).to_contain_text(
        "unavailable for the bookmarked projection mode"
    )
    page.go_forward()
    expect(status).to_contain_text("0 matching records")
    layout(page)
    conflicting = base + "sequence-map.html?mode=pathways&mode=proteins&from=one&from=two"
    page.goto(conflicting)
    expect(page.get_by_role("status")).to_contain_text("unavailable for the bookmarked projection")
    native_link(page, "native-sequence-map.html")
    page.get_by_role("link", name="Clear projection mode").click()
    expect(status).to_contain_text("216 matching records")
    assert urlsplit(page.url).query == "from=one&from=two"
    return colors, rows


def check_degraded(context, base):
    for suffix, status_text in (
        ("viewer.js", "shared map could not be loaded"),
        ("pathway-text-index.json", "Map unavailable"),
    ):
        page = context.new_page()
        page.route("**/map-preview/" + suffix, lambda route: route.abort())
        page.goto(address(base, "map.html", {}))
        expect(page.get_by_role("status")).to_contain_text(status_text)
        native_link(page, "native-map.html")
        target = page.locator("#native-map").evaluate("a => a.href")
        page.locator("#native-map").click()
        expect(page).to_have_url(target)
        expect(page.locator("#map-status")).to_contain_text("270 of 270")
        page.close()


def exercise(browser, base, width, forced, canary, screenshots):
    errors = []
    with browser.new_context(
        viewport={"width": width, "height": 850},
        forced_colors="active" if forced else "none",
        is_mobile=width < 600,
        has_touch=width < 600,
        device_scale_factor=3 if width < 600 else 1,
    ) as context:
        native, shared = context.new_page(), context.new_page()
        monitor(native, errors)
        monitor(shared, errors)
        native.add_init_script("""const parse = JSON.parse; JSON.parse = function(...args) {
          const data = parse.apply(this, args);
          if (data && Array.isArray(data.points) && typeof data.count === 'number')
            window.nativeMap = data;
          if (data && Array.isArray(data.proteins) && Array.isArray(data.pathways))
            window.nativeSequence = data;
          return data;
        };""")
        if canary == "sequence":
            result = sequence_canary(native, shared, base)
            assert not errors, errors
            return {"width": width, "forced_colors": forced, "sequence": result}
        cases = [{"taxon": "Saccharomyces cerevisiae"}]
        if not canary:
            cases.extend(
                [
                    {},
                    {"type": "carbohydrate-metabolism"},
                    {"grounding": "no"},
                    {"q": "glycogen"},
                    {
                        "taxon": "Saccharomyces cerevisiae",
                        "type": "carbohydrate-metabolism",
                        "grounding": "yes",
                    },
                    {"taxon": "Saccharomyces cerevisiae", "q": "no-match-archived-label"},
                ]
            )
        results = [text_case(native, shared, base, case) for case in cases]
        assert results[0]["count"] == 11
        compare_menus(native, shared)
        colors = {}
        sequence_rows = {}
        if not canary:
            # The active text cohort stays at 11; each legend counts all 270 plotted records.
            text_case(native, shared, base, cases[0])
            colors["texts"] = compare_colors(native, shared, "map")
            expect(shared.locator('[data-map-filter="taxon"]')).to_have_value(cases[0]["taxon"])
            expect(shared.locator("[data-map-status]")).to_contain_text("11 matching records")
            expect(shared.locator("[data-map-legend]")).to_contain_text("all 270 plotted records")
            layout(shared)
            if screenshots and not forced:
                screenshots.mkdir(parents=True, exist_ok=True)
                shared.screenshot(
                    path=screenshots / f"pathway-text-{width}.png", full_page=True, scale="css"
                )
            check_text_history(shared, base)
            check_cold_defaults(shared, base)
            seq_colors, sequence_rows = check_sequence(native, shared, base)
            colors.update(seq_colors)
            if not forced and width == 1280:
                check_degraded(context, base)
                shared.emulate_media(color_scheme="dark")
                shared.goto(address(base, "map.html", {}))
                toggle = shared.locator("#theme-toggle")
                expect(toggle).to_have_attribute("aria-pressed", "true")
                toggle.click()
                expect(toggle).to_have_attribute("aria-pressed", "false")
                expect(shared.locator("html")).to_have_attribute("data-theme", "light")
        assert not errors, errors
        return {
            "width": width,
            "forced_colors": forced,
            "text": results,
            "colors": colors,
            "sequence": sequence_rows,
        }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preview", type=Path, required=True)
    parser.add_argument("--live", help="Existing public native Pages root for a byte comparison")
    parser.add_argument(
        "--canary",
        nargs="?",
        const="text",
        choices=["text", "sequence"],
        help="Check a single text or sequence cohort at desktop width",
    )
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument(
        "--screenshots", type=Path, help="Save the desktop and narrow text-map views"
    )
    args = parser.parse_args()
    root = args.preview.resolve()
    release = inspect_sources(root, args.live)
    with ThreadingHTTPServer(("127.0.0.1", 0), partial(QuietHandler, directory=root)) as server:
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            base = f"http://127.0.0.1:{server.server_port}/PathwayMech/pages/"
            with (
                sync_playwright() as playwright,
                playwright.chromium.launch(channel="chrome") as browser,
            ):
                widths = (
                    [(1280, False)] if args.canary else [(1280, False), (390, False), (390, True)]
                )
                checks = [
                    exercise(browser, base, width, forced, args.canary, args.screenshots)
                    for width, forced in widths
                ]
        finally:
            server.shutdown()
            thread.join()
    receipt = {
        "source": release["source_revision"],
        "viewer": release["viewer"],
        "live_native_root": args.live,
        "canary": bool(args.canary),
        "checks": checks,
    }
    args.out.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print(f"Verified {len(checks)} Chrome context(s), receipt at {args.out}")


if __name__ == "__main__":
    main()
