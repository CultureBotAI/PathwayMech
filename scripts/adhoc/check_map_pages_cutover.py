"""Rehearse the Pages switch and rollback for PathwayMech #925 (2026-12-13).

Inputs: two packaged site directories named PathwayMech, with native and shared
maps from one revision. Output: a JSON receipt for file parity and browser visits.
"""

import argparse
import hashlib
import json
from http.server import ThreadingHTTPServer
from pathlib import Path
from threading import Thread

LANDING_LINKS = {
    "Text map": "map.html",
    "Sequence map (pLM)": "sequence-map.html",
    "Text embedding map": "map.html",
    "Sequence map (ESM-2 pLM)": "sequence-map.html",
    "Explore text embedding map": "map.html",
    "Explore pLM sequence map": "sequence-map.html",
}


def digests(site):
    return {
        path.relative_to(site).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in site.rglob("*")
        if path.is_file()
    }


def compare(native, shared):
    old, new = digests(native), digests(shared)
    assets = "pages/map-preview/"
    release = json.loads((shared / assets / "release.json").read_bytes())
    assert release["viewport"] == "pan-zoom"
    sets = {"map.html": "pathway-text", "sequence-map.html": "protein-sequence"}
    assert sets.keys() == release["routes"].keys()
    missing = old.keys() - new.keys()
    assert not missing, sorted(missing)
    changed = {name for name in old if old[name] != new[name]}
    assert changed == {"pages/map.html", "pages/sequence-map.html"}, changed
    added = new.keys() - old.keys()
    viewer = release["viewer"]["files"]
    assert set(viewer) == {"viewer.js", "viewer.css"}
    expected = {
        assets + filename for filename in ("viewer.js", "viewer.css", "route.js", "release.json")
    }
    for filename, checksum in {**viewer, "route.js": release["route_js_sha256"]}.items():
        assert new[assets + filename] == checksum, filename
    for name, route in release["routes"].items():
        host = "pages/" + name
        assert (shared / host).stat().st_size and new[host] == route["host_sha256"], host
        assert route["native"] == "native-" + name
        archive = "pages/" + route["native"]
        assert new[archive] == old["pages/" + name] == route["native_sha256"]
        set_id = sets[name]
        assert route["index"] == set_id + "-index.json"
        index = assets + route["index"]
        assert index in new and new[index] == route["index_sha256"], index
        (entry,) = json.loads((shared / index).read_bytes())["sets"]
        assert entry["id"] == set_id and entry["path"] == set_id + ".json"
        points = assets + entry["path"]
        assert new[points] == entry["sha256"], points
        expected.update((archive, index, points))
    assert added == expected, added ^ expected
    assert new["index.html"] == old["index.html"]
    return {
        "source": release["source_revision"],
        "viewer": release["viewer"]["revision"],
        "native_files": len(old),
        "added": sorted(added),
        "changed": {name: {"native": old[name], "shared": new[name]} for name in sorted(changed)},
    }


def view(page, base, route, shared, counts):
    from playwright.sync_api import expect

    sequence = route.startswith("sequence-map")
    protein = "mode=proteins" in route
    count = counts["proteins" if protein else "centroids" if sequence else "texts"]
    expect(page).to_have_url(base + "pages/" + route)
    if shared:
        expect(page.locator("[data-map-status]")).to_contain_text(f"{count:,} matching records")
        expect(page.get_by_role("group", name="Map viewport")).to_be_visible()
        mode = page.get_by_role("combobox", name="Projection view")
    else:
        status = page.locator("#seq-status" if sequence else "#map-status")
        unit = "proteins" if protein else "pathway centroids" if sequence else "markers"
        expect(status).to_contain_text(f"{count} of {count} {unit}")
        mode = page.locator("#seq-mode")
    if sequence:
        expect(mode).to_have_value("proteins" if protein else "pathways")


def visits(page, base, links, shared, counts):
    from playwright.sync_api import expect

    page.goto(base)
    expect(page).to_have_url(base + "pages/index.html")
    for label, route in links.items():
        link = page.get_by_role("link", name=label, exact=True)
        expect(link).to_have_attribute("href", route)
        link.click()
        view(page, base, route, shared, counts)
        page.go_back()
        expect(page).to_have_url(base + "pages/index.html")
    bookmark = "sequence-map.html?mode=proteins"
    page.goto(base + "pages/" + bookmark)
    view(page, base, bookmark, shared, counts)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--native", required=True, type=Path)
    parser.add_argument("--shared", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--canary", action="store_true")
    args = parser.parse_args()
    if any(site.name != "PathwayMech" for site in (args.native, args.shared)):
        parser.error("Place each artifact in its own PathwayMech directory")
    receipt = compare(args.native, args.shared)
    from check_staged_map_browser import QuietHandler, monitor
    from playwright.sync_api import sync_playwright

    assets = args.shared / "pages/map-preview"
    texts = json.loads((assets / "pathway-text.json").read_bytes())
    seq = json.loads((assets / "protein-sequence.json").read_bytes())
    counts = {
        "texts": len(texts["points"]),
        "proteins": len(seq["points"]),
        "centroids": len(
            next(layer["points"] for layer in seq["layers"] if layer["id"] == "pathways")
        ),
    }
    links = {"Text map": "map.html"} if args.canary else LANDING_LINKS
    receipt.update(counts=counts, links=links, checks=[])

    def handler(request, address, server):
        return QuietHandler(request, address, server, directory=server.site.parent)

    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
        base = f"http://127.0.0.1:{server.server_port}/PathwayMech/"
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with sync_playwright() as pw, pw.chromium.launch(channel="chrome") as browser:
                for width in [1280] if args.canary else [1280, 390]:
                    for name in ["native", "shared", "rollback"]:
                        server.site = args.shared if name == "shared" else args.native
                        with browser.new_context(viewport={"width": width, "height": 850}) as ctx:
                            page = ctx.new_page()
                            errors = []
                            monitor(page, errors)
                            visits(page, base, links, name == "shared", counts)
                            assert not errors, errors
                        receipt["checks"].append({"width": width, "renderer": name})
        finally:
            server.shutdown()
            thread.join()
    args.out.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
