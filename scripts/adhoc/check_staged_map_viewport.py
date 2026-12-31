"""Exercise the two PathwayMech preview URLs in Chrome for #925 and #967, 2026-12-13.

Input: the viewport-enabled Pages preview and its saved coordinates. Output:
a JSON receipt of pointer, keyboard, record-identity and Back checks per view.
Phone sizes, device scale and forced colors here are browser emulations.
"""

import argparse
import json
import math
import re
from functools import partial
from http.server import ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from urllib.parse import urljoin

from check_staged_map_browser import QuietHandler, monitor
from check_staged_map_routes import inspect_sources
from playwright.sync_api import expect, sync_playwright


def projected_centers(points, width, height, zoom, offset=(0, 0)):
    # The staged coordinates share a unit-square frame, positive Y up. Work
    # from that source independently of the canvas's painted marks/hit list.
    span = (min(width, height) - 36) * zoom
    return [
        (
            (row["x"] - 0.5) * span + width * (0.5 + offset[0]),
            (0.5 - row["y"]) * span + height * (0.5 + offset[1]),
        )
        for row in points
    ]


def find_hit(rows, centers, width, height, kind, exclude=None):
    """Pick an unambiguous test location, clear of marker-hit rounding boundaries."""
    for index, (x, y) in enumerate(centers):
        if index == exclude:
            continue
        if not (15 <= x <= width - 15 and 15 <= y <= height - 15):
            continue
        distances = [math.hypot(a - x, b - y) for a, b in centers]
        if any(10.5 <= distance <= 13.5 for distance in distances):
            continue
        nearby = [i for i, distance in enumerate(distances) if distance < 12]
        multiple_links = len(rows[index].get("links", [])) > 1
        if kind == "direct" and len(nearby) == 1 and not multiple_links:
            return index, nearby
        if kind == "crowded" and 2 <= len(nearby) <= 8 and not multiple_links:
            return index, nearby
        if kind == "alternate" and len(nearby) == 1 and multiple_links:
            return index, nearby
    return None


def hit_case(rows, centers, width, height, kind, exclude=None):
    hit = find_hit(rows, centers, width, height, kind, exclude)
    assert hit is not None, f"No {kind} case at {width} x {height}"
    return hit


def canvas_point(canvas, center):
    canvas.scroll_into_view_if_needed()
    x, y = canvas.evaluate(
        """c => {const r = c.getBoundingClientRect();
        return [r.left + c.clientLeft, r.top + c.clientTop];}"""
    )
    return x + center[0], y + center[1]


def pointer_at(page, canvas, center):
    point = canvas_point(canvas, center)
    page.mouse.move(*point)
    return point


def hover_label(row):
    return row["label"] if row["label"] == row["id"] else f"{row['label']} ({row['id']})"


def crowded_label(rows, nearby, centers, index):
    # Aim at this center. Allow up to half a CSS pixel of rounding per axis
    # in the pointer, which can favor another center at most sqrt(2) px away.
    closest = [i for i in nearby if math.dist(centers[i], centers[index]) <= math.sqrt(2)]
    names = "|".join(re.escape(hover_label(rows[i])) for i in closest)
    return re.compile(rf"^(?:{names}) · {len(nearby)} nearby points\. Click to choose\.$")


def layout(page):
    width, scroll = page.evaluate(
        "() => [document.documentElement.clientWidth, document.documentElement.scrollWidth]"
    )
    assert width == page.viewport_size["width"] and scroll <= width, (width, scroll, page.url)


def reset_viewport(page, reset):
    reset.press("Enter")
    expect(reset).to_be_focused()
    expect(page.locator("[data-map-zoom]")).to_have_text("Zoom 100%")
    expect(page.locator("[data-map-viewport-status]")).to_have_text("Viewport centered. Zoom 100%.")
    layout(page)


def check_toolbar(page, canvas, controls, reset, rows, width, height):
    zoom_in = controls.get_by_role("button", name="Zoom in")
    zoom_out = controls.get_by_role("button", name="Zoom out")
    zoom_in.press("Enter")
    expect(page.locator("[data-map-zoom]")).to_have_text("Zoom 150%")
    zoom_out.press("Enter")
    expect(page.locator("[data-map-zoom]")).to_have_text("Zoom 100%")
    # Pan left is next in the tab order after Zoom out.
    page.keyboard.press("Tab")
    expect(controls.get_by_role("button", name="Pan left")).to_be_focused()
    for direction, offset in (
        ("left", (0.2, 0)),
        ("right", (-0.2, 0)),
        ("up", (0, 0.2)),
        ("down", (0, -0.2)),
    ):
        controls.get_by_role("button", name="Pan " + direction).press("Enter")
        expect(page.locator("[data-map-viewport-status]")).to_have_text(
            f"View center 20% {direction}."
        )
        centers = projected_centers(rows, width, height, 1, offset)
        # Even when a panned, dense protein map has no isolated record in the
        # frame, the exact source IDs of a nearby group distinguish its geometry.
        index, nearby = hit_case(rows, centers, width, height, "crowded")
        point = pointer_at(page, canvas, centers[index])
        expect(page.locator("[data-map-hover]")).to_have_text(
            crowded_label(rows, nearby, centers, index)
        )
        page.mouse.click(*point)
        selected = page.locator("[data-map-selected] > [data-map-point]")
        expect(selected).to_have_count(len(nearby))
        assert selected.evaluate_all("els => els.map(e => e.dataset.mapPoint)") == [
            rows[i]["id"] for i in nearby
        ]
        layout(page)
        reset_viewport(page, reset)


def check_drag(page, canvas, reset, rows, centers, width, height):
    """Find an isolated record with empty space on both sides of its drag."""
    hover = page.locator("[data-map-hover]")
    for index, start in enumerate(centers):
        x, y = start
        if len(rows[index].get("links", [])) > 1:
            continue
        neighbors = [center for i, center in enumerate(centers) if i != index]
        if any(math.dist(start, center) <= 15 for center in neighbors):
            continue
        for dx, dy in ((28, 20), (-28, 20), (28, -20), (-28, -20)):
            end, opposite = (x + dx, y + dy), (x - dx, y - dy)
            if any(not (15 < a < width - 15 and 15 < b < height - 15) for a, b in (start, end)):
                continue
            # At 100%, the end must be empty before dragging and the start
            # must become empty once all the source centers have translated.
            if any(
                math.dist(probe, center) <= 15 for probe in (end, opposite) for center in centers
            ):
                continue
            label = hover_label(rows[index])
            pointer_at(page, canvas, end)
            expect(hover).to_be_empty()
            pointer = pointer_at(page, canvas, start)
            expect(hover).to_have_text(label)
            page.mouse.down()
            page.mouse.move(pointer[0] + dx, pointer[1] + dy, steps=5)
            page.mouse.up()
            pointer_at(page, canvas, start)
            expect(hover).to_be_empty()
            pointer_at(page, canvas, end)
            expect(hover).to_have_text(label)
            reset_viewport(page, reset)
            pointer_at(page, canvas, end)
            expect(hover).to_be_empty()
            pointer_at(page, canvas, start)
            expect(hover).to_have_text(label)
            return {"point": rows[index]["id"], "drag_css_pixels": [dx, dy]}
    raise AssertionError(f"No isolated source point with room to drag at {width} x {height}")


def open_with_tabs(page, reset, options, nearby, index, rows, base, *, last=False):
    """Tab through the actual chooser from the last button before the canvas."""
    reset.focus()
    for position, neighbor in enumerate(nearby):
        option = options.nth(position)
        links = rows[neighbor].get("links") or [{"page": rows[neighbor]["page"]}]
        anchors = option.get_by_role("link")
        first = option.locator("summary") if len(links) > 1 else anchors.first
        page.keyboard.press("Tab")
        expect(first).to_be_focused()
        if neighbor != index:
            continue
        destination = rows[index]["page"]
        if len(links) > 1:
            page.keyboard.press("Enter")
            layout(page)
            target_index = (
                len(links) - 1
                if last
                else next(i for i, link in enumerate(links) if link["page"] != destination)
            )
            destination = links[target_index]["page"]
            for link_index, link in enumerate(links):
                page.keyboard.press("Tab")
                anchor = anchors.nth(link_index)
                expect(anchor).to_be_focused()
                assert anchor.evaluate("a => a.href") == urljoin(base, link["page"])
                if link_index == target_index:
                    break
        expected_links = [urljoin(base, link["page"]) for link in links]
        assert anchors.evaluate_all("els => els.map(a => a.href)") == expected_links
        page.keyboard.press("Enter")
        return destination
    raise AssertionError("Selected point missing from the source chooser order")


def check_return(page, bookmark, base, destination, identities, point_id, zoom):
    expect(page).to_have_url(urljoin(base, destination))
    expect(page.locator("main #pathway-identity code")).to_have_text(identities[destination])
    page.go_back()
    expect(page).to_have_url(bookmark)
    focused = page.locator("[data-map-selected] a:focus")
    expect(focused).to_be_in_viewport()
    assert focused.evaluate("a => a.href") == urljoin(base, destination)
    assert focused.evaluate("a => a.closest('[data-map-point]').dataset.mapPoint") == point_id
    expect(page.locator("[data-map-zoom]")).to_have_text(f"Zoom {math.floor(100 * zoom + 0.5)}%")


def check_last_destination(page, base, bookmark, rows, identities, reset, canvas, centers):
    """Open the final source-ordered link of a longest chooser at the reset viewport."""
    index = max(range(len(rows)), key=lambda i: len(rows[i].get("links", [])))
    row = rows[index]
    links = row["links"]
    assert len(links) >= 3, "The source fixture must include a longer protein chooser"
    page.mouse.click(*pointer_at(page, canvas, centers[index]))
    options = page.locator("[data-map-selected] > [data-map-point]")
    target = page.locator(f"[data-map-selected] > [data-map-point={json.dumps(row['id'])}]")
    expect(target).to_be_visible()
    selected_ids = options.evaluate_all("els => els.map(e => e.dataset.mapPoint)")
    nearby = [i for i, source in enumerate(rows) if source["id"] in selected_ids]
    assert row["id"] in selected_ids and selected_ids == [rows[i]["id"] for i in nearby]
    destination = open_with_tabs(page, reset, options, nearby, index, rows, base, last=True)
    assert destination == links[-1]["page"]
    check_return(page, bookmark, base, destination, identities, row["id"], 1)
    expect(target.get_by_role("link")).to_have_count(len(links))
    expect(target.get_by_role("link").last).to_be_focused()
    return {"point": row["id"], "destination": destination, "link_count": len(links)}


def check_view(page, base, route, rows, identities, alternate, touch):
    bookmark = urljoin(base, route)
    page.goto(bookmark)
    expect(page.locator("[data-map-status]")).to_contain_text(f"{len(rows):,} matching records")
    controls = page.get_by_role("group", name="Map viewport")
    expect(controls).to_be_visible()
    canvas = page.locator("[data-map-canvas]")
    width, height = canvas.evaluate("c => [c.clientWidth, c.clientHeight]")
    assert canvas.evaluate("""c => c.width === Math.round(c.clientWidth * devicePixelRatio)
        && c.height === Math.round(c.clientHeight * devicePixelRatio)""")
    layout(page)
    reset = controls.get_by_role("button", name="Reset viewport")
    check_toolbar(page, canvas, controls, reset, rows, width, height)
    controls.get_by_role("button", name="Zoom in").press("Enter")
    expect(page.locator("[data-map-zoom]")).to_have_text("Zoom 150%")
    selections = {}
    for kind in ["direct", "crowded", "alternate"] if alternate else ["direct", "crowded"]:
        offset = (0, 0.2) if kind == "direct" else (0, 0)
        if kind == "direct":
            controls.get_by_role("button", name="Pan up").press("Enter")
            expect(page.locator("[data-map-viewport-status]")).to_have_text("View center 20% up.")
        zoom = 1.5
        centers = projected_centers(rows, width, height, zoom, offset)
        hit = find_hit(rows, centers, width, height, kind)
        # In the narrowest protein plot every multi-destination marker is
        # crowded at 150%. Zoom until a real isolated example is in frame.
        while kind == "alternate" and hit is None and zoom < 8:
            controls.get_by_role("button", name="Zoom in").press("Enter")
            zoom = min(8, zoom * 1.5)
            centers = projected_centers(rows, width, height, zoom, offset)
            hit = find_hit(rows, centers, width, height, kind)
        assert hit is not None, f"No {kind} case at {width} × {height}, zoom {zoom}"
        index, nearby = hit
        row = rows[index]
        pointer = pointer_at(page, canvas, centers[index])
        expected_hover = hover_label(row)
        if len(nearby) > 1:
            expected_hover = crowded_label(rows, nearby, centers, index)
        expect(page.locator("[data-map-hover]")).to_have_text(expected_hover)
        layout(page)
        page.mouse.click(*pointer)
        destination = row["page"]
        if kind != "direct":
            expect(page).to_have_url(bookmark)
            options = page.locator("[data-map-selected] > [data-map-point]")
            expect(options).to_have_count(len(nearby))
            expected_ids = [rows[i]["id"] for i in nearby]
            assert options.evaluate_all("els => els.map(e => e.dataset.mapPoint)") == expected_ids
            layout(page)
            destination = open_with_tabs(page, reset, options, nearby, index, rows, base)
        check_return(page, bookmark, base, destination, identities, row["id"], zoom)
        selections[kind] = {
            "nearby": len(nearby),
            "point": row["id"],
            "destination": destination,
            "zoom": zoom,
        }
        layout(page)
        if kind == "direct":
            # Check the restored hit against the independently panned geometry.
            # A reader restoring only zoom would hover a different location.
            pointer_at(page, canvas, centers[index])
            expect(page.locator("[data-map-hover]")).to_have_text(expected_hover)
            selections[kind]["return_offset"] = list(offset)
            selections[kind]["return_status"] = page.locator(
                "[data-map-viewport-status]"
            ).inner_text()
            if touch:
                tap_index, _ = hit_case(rows, centers, width, height, "direct", exclude=index)
                tapped = rows[tap_index]
                page.mouse.move(0, 0)
                tap_point = canvas_point(canvas, centers[tap_index])
                expect(page.locator("[data-map-hover]")).to_be_empty()
                page.touchscreen.tap(*tap_point)
                check_return(page, bookmark, base, tapped["page"], identities, tapped["id"], zoom)
                selections["emulated_tap"] = tapped["id"]
            controls.get_by_role("button", name="Pan down").press("Enter")
            expect(page.locator("[data-map-viewport-status]")).to_have_text(
                "View center at origin."
            )
    reset_viewport(page, reset)
    default_centers = projected_centers(rows, width, height, 1)
    if alternate:
        selections["last_destination"] = check_last_destination(
            page, base, bookmark, rows, identities, reset, canvas, default_centers
        )
    selections["drag"] = check_drag(page, canvas, reset, rows, default_centers, width, height)
    expect(page).to_have_url(bookmark)
    return {"route": route, "records": len(rows), "selections": selections}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preview", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument(
        "--canary",
        nargs="?",
        const="text",
        choices=("text", "proteins"),
        help="Visit one desktop view (text by default)",
    )
    args = parser.parse_args()
    release = inspect_sources(args.preview, live=None)
    if release.get("viewport") != "pan-zoom":
        parser.error("Build the preview with --preview-viewport to exercise viewport navigation")
    pages = args.preview / "PathwayMech/pages"
    catalogue = json.loads((pages / "pathway_index.json").read_bytes())
    identities = {row["page"]: row["id"] for row in catalogue["records"]}
    text = json.loads((args.preview / "pathway-text.json").read_bytes())
    sequence = json.loads((args.preview / "protein-sequence.json").read_bytes())
    unit_frame = {"xmin": 0, "xmax": 1, "ymin": 0, "ymax": 1, "y_direction": "up"}
    assert text["frame"] == sequence["frame"] == unit_frame
    (centroids,) = sequence["layers"]
    assert centroids["id"] == "pathways"
    views = [
        ("map.html", text["points"], False),
        ("sequence-map.html", centroids["points"], False),
        ("sequence-map.html?mode=proteins", sequence["points"], True),
    ]
    sizes = [(1280, 1, False), (390, 3, False), (320, 2, True)]
    if args.canary:
        views = [views[-1] if args.canary == "proteins" else views[0]]
        sizes = sizes[:1]
    receipt = {"viewer": release["viewer"], "source": release["source_revision"], "contexts": []}
    with ThreadingHTTPServer(
        ("127.0.0.1", 0), partial(QuietHandler, directory=args.preview)
    ) as server:
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with sync_playwright() as runner, runner.chromium.launch(channel="chrome") as browser:
                receipt["browser"] = browser.version
                base = f"http://127.0.0.1:{server.server_port}/PathwayMech/pages/"
                for width, dpr, forced in sizes:
                    with browser.new_context(
                        viewport={"width": width, "height": 850},
                        device_scale_factor=dpr,
                        is_mobile=width < 500,
                        has_touch=width < 500,
                        forced_colors="active" if forced else "none",
                    ) as context:
                        page = context.new_page()
                        errors = []
                        monitor(page, errors)
                        results = [
                            check_view(page, base, route, rows, identities, alternate, width < 500)
                            for route, rows, alternate in views
                        ]
                        assert not errors, errors
                        receipt["contexts"].append(
                            {"width": width, "dpr": dpr, "forced_colors": forced, "views": results}
                        )
        finally:
            server.shutdown()
            thread.join()
    args.out.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print(f"Passed {len(sizes)} Chrome context(s), {len(views)} view(s) each: {args.out}")


if __name__ == "__main__":
    main()
