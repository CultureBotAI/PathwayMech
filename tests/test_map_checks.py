"""Offline regressions for the map rehearsal checks."""

import hashlib
import json

import pytest

from scripts.adhoc import check_staged_route_points as points


@pytest.mark.parametrize("counts", [(0, 2), (1, 0), (0, 0)])
def test_populated_scalar_must_match_in_at_least_one_view(counts):
    fields = {
        "taxon": {"populated": 1, "query": "Test species"},
        "gene_symbol": {"populated": 0, "query": None},
    }
    cases = [
        {"view": view, "constraints": {"q": "Test species"}, "count": count}
        for view, count in zip(("pathways", "proteins"), counts, strict=True)
    ]
    # An unrelated positive result cannot satisfy the sampled query.
    cases.append({"view": "proteins", "constraints": {"q": "another"}, "count": 1})
    if any(counts):
        points.verify_scalar_matches(fields, cases)
    else:
        with pytest.raises(AssertionError, match="taxon"):
            points.verify_scalar_matches(fields, cases)


def test_one_populated_scalar_cannot_mask_another():
    fields = {
        "taxon": {"populated": 1, "query": "Test species"},
        "gene_symbol": {"populated": 1, "query": "geneA"},
    }
    cases = [
        {"view": view, "constraints": {"q": query}, "count": count}
        for view in ("pathways", "proteins")
        for query, count in [("Test species", 1), ("geneA", 0)]
    ]
    with pytest.raises(AssertionError, match="gene_symbol"):
        points.verify_scalar_matches(fields, cases)


@pytest.fixture
def sites(tmp_path):
    native, shared = tmp_path / "native", tmp_path / "shared"
    assets = shared / "pages/map-preview"
    assets.mkdir(parents=True)
    (native / "pages").mkdir(parents=True)

    def put(path, content):
        path.write_text(content, encoding="utf-8")
        return hashlib.sha256(path.read_bytes()).hexdigest()

    for site in (native, shared):
        put(site / "index.html", "home")
    viewer = {name: put(assets / name, name) for name in ("viewer.css", "viewer.js")}
    routes = {}
    for name, key in [("map.html", "pathway-text"), ("sequence-map.html", "protein-sequence")]:
        put(native / "pages" / name, name)
        archive = "native-" + name
        point_file = key + ".json"
        index = key + "-index.json"
        entry = {"id": key, "path": point_file, "sha256": put(assets / point_file, "{}")}
        routes[name] = {
            "native": archive,
            "native_sha256": put(shared / "pages" / archive, name),
            "host_sha256": put(shared / "pages" / name, "shared " + name),
            "index": index,
            "index_sha256": put(assets / index, json.dumps({"sets": [entry]})),
        }
    release = {
        "source_revision": "example",
        "viewer": {"revision": "example", "files": viewer},
        "viewport": "pan-zoom",
        "route_js_sha256": put(assets / "route.js", "route"),
        "routes": routes,
    }
    put(assets / "release.json", json.dumps(release))
    return native, shared


@pytest.mark.parametrize(
    "path",
    [
        "pages/map.html",
        "pages/sequence-map.html",
        "pages/map-preview/pathway-text-index.json",
        "pages/map-preview/protein-sequence-index.json",
    ],
)
@pytest.mark.parametrize("damage", ["missing", "empty", "altered"])
def test_compare_rejects_damaged_route_files(sites, path, damage):
    from scripts.adhoc.check_map_pages_cutover import compare

    native, shared = sites
    assert compare(native, shared)["native_files"] == 3
    target = shared / path
    if damage == "missing":
        target.unlink()
    elif damage == "empty":
        target.write_bytes(b"")
    else:
        target.write_bytes(target.read_bytes() + b" ")
    with pytest.raises(AssertionError) as error:
        compare(native, shared)
    assert path in str(error.value)
