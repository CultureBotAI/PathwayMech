"""Verify the PathwayMech Pages map cutover for issue #925 (2026-12-13).

Inputs: published project URL, trusted Pages artifact and its expected source
commit. Output: JSON receipt of public file digests and Chrome interactions.
"""

import argparse
import hashlib
import json
import re
from pathlib import Path
from urllib.parse import urljoin
from urllib.request import urlopen

from check_map_pages_cutover import LANDING_LINKS, visits
from check_staged_map_routes import address, native_link
from check_staged_map_viewport import check_view
from playwright.sync_api import expect, sync_playwright


def verify_files(site, artifact, revision):
    assets = artifact / "pages/map-preview"
    release = json.loads((assets / "release.json").read_bytes())
    assert release["source_revision"] == revision, "Artifact has a different source revision"
    assert release["viewport"] == "pan-zoom"
    assert set(release["routes"]) == {"map.html", "sequence-map.html"}
    paths = [
        artifact / name for name in ("index.html", "pages/index.html", "pages/pathway_index.json")
    ]
    for route, info in release["routes"].items():
        assert info["native"] == "native-" + route
        paths.extend(artifact / "pages" / name for name in (route, info["native"]))
    paths.extend(sorted(assets.iterdir()))
    verified = {}
    for path in paths:
        name = path.relative_to(artifact).as_posix()
        with urlopen(urljoin(site, name), timeout=30) as response:
            assert response.status == 200, name
            observed = hashlib.sha256(response.read()).hexdigest()
        assert observed == hashlib.sha256(path.read_bytes()).hexdigest(), name
        verified[name] = observed
    return release, verified


def check_bookmark(page, base, centroids):
    query = next(
        term
        for point in centroids
        for term in point["search_terms"]
        if term.startswith("UniProtKB:")
    )
    bookmark = address(base, "sequence-map.html", {"mode": "pathways", "q": query})
    page.goto(bookmark)
    expect(page.get_by_role("searchbox")).to_have_value(query)
    status = page.locator("[data-map-status]")
    positive = re.compile(r"\b([1-9][\d,]*) matching records\b")
    expect(status).to_contain_text(positive)
    count = positive.search(status.inner_text()).group(1)
    native_link(page, "native-sequence-map.html")
    page.locator("#native-map").click()
    expect(page.locator("#seq-query")).to_have_value(query)
    expect(page.locator("#seq-mode")).to_have_value("pathways")
    expect(page.locator("#seq-status")).to_contain_text(
        f"{count} of {len(centroids)} pathway centroids"
    )
    page.go_back()
    expect(page).to_have_url(bookmark)
    expect(status).to_contain_text(f"{count} matching records")
    return {"query": query, "matching_centroids": int(count.replace(",", ""))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--site", required=True, help="Public project root, including the project path"
    )
    parser.add_argument(
        "--artifact",
        type=Path,
        required=True,
        help="Extracted site containing index.html and pages/",
    )
    parser.add_argument("--revision", required=True, help="Expected full PathwayMech source commit")
    parser.add_argument(
        "--canary", action="store_true", help="One landing link and desktop text-map interaction"
    )
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    site = args.site.rstrip("/") + "/"
    release, verified = verify_files(site, args.artifact, args.revision)
    pages = args.artifact / "pages"
    assets = pages / "map-preview"
    text = json.loads((assets / "pathway-text.json").read_bytes())
    sequence = json.loads((assets / "protein-sequence.json").read_bytes())
    catalogue = json.loads((pages / "pathway_index.json").read_bytes())
    identities = {row["page"]: row["id"] for row in catalogue["records"]}
    (centroids,) = (layer["points"] for layer in sequence["layers"] if layer["id"] == "pathways")
    views = [
        ("map.html", text["points"], False),
        ("sequence-map.html", centroids, False),
        ("sequence-map.html?mode=proteins", sequence["points"], True),
    ]
    counts = {
        "texts": len(text["points"]),
        "centroids": len(centroids),
        "proteins": len(sequence["points"]),
    }
    covered = f"{counts['texts']:,} of {len(identities):,} shown"
    links = {"Text map": "map.html"} if args.canary else LANDING_LINKS
    receipt = {
        "site": site,
        "source": args.revision,
        "viewer": release["viewer"]["revision"],
        "files": verified,
        "counts": counts,
        "text_coverage": {"shown": counts["texts"], "total": len(identities)},
        "landing_links": links,
        "checks": [],
    }
    with sync_playwright() as pw, pw.chromium.launch(channel="chrome") as browser:
        receipt["browser"] = browser.version
        for width in [1280] if args.canary else [1280, 390]:
            with browser.new_context(
                viewport={"width": width, "height": 850},
                has_touch=width < 500,
                is_mobile=width < 500,
                device_scale_factor=3 if width < 500 else 1,
            ) as ctx:
                page = ctx.new_page()
                errors = []
                page.on("pageerror", lambda error, errors=errors: errors.append(str(error)))
                visits(page, site, links, True, counts)
                base = urljoin(site, "pages/")
                page.goto(base + "map.html")
                expect(page.locator("[data-map-coverage]")).to_contain_text(covered)
                results = [
                    check_view(page, base, route, rows, identities, alternate, width < 500)
                    for route, rows, alternate in (views[:1] if args.canary else views)
                ]
                bookmark = check_bookmark(page, base, centroids)
                assert not errors, errors
                receipt["checks"].append(
                    {"width": width, "views": results, "sequence_search": bookmark}
                )
    args.out.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
