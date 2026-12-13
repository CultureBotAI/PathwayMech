"""Exercise the two PathwayMech preview URLs in Chrome for #925, 2026-12-13.

Input: the viewport-enabled Pages preview and its saved coordinates. Output:
a JSON receipt of pointer, keyboard, record-identity and Back checks per view.
Phone sizes, device scale and forced colors here are browser emulations.
"""

import argparse
import json
import math
from functools import partial
from http.server import ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from urllib.parse import urljoin

from check_staged_map_browser import QuietHandler, monitor
from check_staged_map_routes import inspect_sources
from playwright.sync_api import expect, sync_playwright


def projected_centers(points, width, height, zoom):
    # The staged coordinates share a unit-square frame, positive Y up. Work
    # from that source independently of the canvas's painted marks/hit list.
    span = (min(width, height) - 36) * zoom
    return [
        ((row["x"] - 0.5) * span + width / 2, (0.5 - row["y"]) * span + height / 2)
        for row in points
    ]


def hit_case(rows, centers, width, height, kind):
    """Pick an unambiguous test location, clear of marker-hit rounding boundaries."""
    for index, (x, y) in enumerate(centers):
        if not (15 <= x <= width - 15 and 15 <= y <= height - 15):
            continue
        distances = [math.hypot(a - x, b - y) for a, b in centers]
        if any(10.5 <= distance <= 13.5 for distance in distances):
            continue
        nearby = [i for i, distance in enumerate(distances) if distance < 12]
        if kind == "direct" and len(nearby) == 1 and len(rows[index].get("links", [])) <= 1:
            return index, nearby
        if kind == "crowded" and 2 <= len(nearby) <= 8:
            return index, nearby
        if kind == "alternate" and len(rows[index].get("links", [])) > 1:
            return index, nearby
    raise AssertionError(f"No {kind} case at {width} x {height}")


def pointer_at(page, canvas, center):
    canvas.scroll_into_view_if_needed()
    x, y = canvas.evaluate(
        """c => {const r = c.getBoundingClientRect();
        return [r.left + c.clientLeft, r.top + c.clientTop];}"""
    )
    point = x + center[0], y + center[1]
    page.mouse.move(*point)
    return point


def hover_label(row):
    return row["label"] if row["label"] == row["id"] else f"{row['label']} ({row['id']})"


def check_drag(page, canvas, reset, rows, centers, width, height):
    """Find an isolated record with empty space on both sides of its drag."""
    hover = page.locator("[data-map-hover]")
    for index, start in enumerate(centers):
        x, y = start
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
            reset.press("Enter")
            pointer_at(page, canvas, end)
            expect(hover).to_be_empty()
            pointer_at(page, canvas, start)
            expect(hover).to_have_text(label)
            return {"point": rows[index]["id"], "drag_css_pixels": [dx, dy]}
    raise AssertionError(f"No isolated source point with room to drag at {width} x {height}")


def open_with_tabs(page, reset, options, nearby, index, rows, base):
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
            destination = next(link["page"] for link in links if link["page"] != destination)
            for link_index, link in enumerate(links):
                page.keyboard.press("Tab")
                expect(anchors.nth(link_index)).to_be_focused()
                if link["page"] == destination:
                    break
        expected_links = [urljoin(base, link["page"]) for link in links]
        assert anchors.evaluate_all("els => els.map(a => a.href)") == expected_links
        page.keyboard.press("Enter")
        return destination
    raise AssertionError("Selected point missing from the source chooser order")


def check_return(page, bookmark, base, destination, identities, point_id):
    expect(page).to_have_url(urljoin(base, destination))
    expect(page.locator("main #pathway-identity code")).to_have_text(identities[destination])
    page.go_back()
    expect(page).to_have_url(bookmark)
    focused = page.locator("[data-map-selected] a:focus")
    expect(focused).to_be_in_viewport()
    assert focused.evaluate("a => a.href") == urljoin(base, destination)
    assert focused.evaluate("a => a.closest('[data-map-point]').dataset.mapPoint") == point_id
    expect(page.locator("[data-map-zoom]")).to_have_text("Zoom 150%")


def check_view(page, base, route, rows, identities, alternate, touch):
    bookmark = urljoin(base, route)
    page.goto(bookmark)
    expect(page.locator("[data-map-status]")).to_contain_text(f"{len(rows):,} matching records")
    controls = page.get_by_role("group", name="Map viewport")
    expect(controls).to_be_visible()
    canvas = page.locator("[data-map-canvas]")
    width, height = canvas.evaluate("c => [c.clientWidth, c.clientHeight]")
    assert canvas.evaluate("c => c.width === Math.round(c.clientWidth * devicePixelRatio)")
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    # Reach the pan button by tabbing from the preceding zoom button. Check
    # keyboard activation, feedback and reset before testing saved positions.
    controls.get_by_role("button", name="Zoom out").focus()
    page.keyboard.press("Tab")
    left = controls.get_by_role("button", name="Pan left")
    expect(left).to_be_focused()
    page.keyboard.press("Enter")
    expect(page.locator("[data-map-viewport-status]")).to_contain_text("20% left")
    reset = controls.get_by_role("button", name="Reset viewport")
    reset.press("Enter")
    expect(reset).to_be_focused()
    controls.get_by_role("button", name="Zoom in").press("Enter")
    expect(page.locator("[data-map-zoom]")).to_have_text("Zoom 150%")
    centers = projected_centers(rows, width, height, 1.5)
    selections = {}
    for kind in ["direct", "crowded", "alternate"] if alternate else ["direct", "crowded"]:
        index, nearby = hit_case(rows, centers, width, height, kind)
        row = rows[index]
        pointer = pointer_at(page, canvas, centers[index])
        expected_hover = hover_label(row)
        if len(nearby) > 1:
            expected_hover = f"{len(nearby)} nearby points. Click to choose."
        expect(page.locator("[data-map-hover]")).to_have_text(expected_hover)
        page.mouse.click(*pointer)
        destination = row["page"]
        if kind != "direct":
            expect(page).to_have_url(bookmark)
            options = page.locator("[data-map-selected] > [data-map-point]")
            expect(options).to_have_count(len(nearby))
            expected_ids = [rows[i]["id"] for i in nearby]
            assert options.evaluate_all("els => els.map(e => e.dataset.mapPoint)") == expected_ids
            destination = open_with_tabs(page, reset, options, nearby, index, rows, base)
        check_return(page, bookmark, base, destination, identities, row["id"])
        selections[kind] = {"nearby": len(nearby), "point": row["id"], "destination": destination}
        if kind == "direct" and touch:
            # Chrome's touch-input API exercises the touch handler; it cannot
            # assess hit accuracy or screen-reader gestures on a real phone.
            page.touchscreen.tap(*pointer_at(page, canvas, centers[index]))
            check_return(page, bookmark, base, destination, identities, row["id"])
            selections["emulated_tap"] = row["id"]
    reset.press("Enter")
    expect(page.locator("[data-map-zoom]")).to_have_text("Zoom 100%")
    default_centers = projected_centers(rows, width, height, 1)
    selections["drag"] = check_drag(page, canvas, reset, rows, default_centers, width, height)
    expect(page).to_have_url(bookmark)
    return {"route": route, "records": len(rows), "selections": selections}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preview", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--canary", action="store_true", help="Visit the desktop text route only")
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
    views = [("map.html", text["points"], False)]
    sizes = [(1280, 1, False)]
    if not args.canary:
        views.extend(
            [
                ("sequence-map.html", centroids["points"], False),
                ("sequence-map.html?mode=proteins", sequence["points"], True),
            ]
        )
        sizes.extend([(390, 3, False), (320, 2, True)])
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
