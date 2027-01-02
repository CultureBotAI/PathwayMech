"""Exercise historical receipt and published-document validation with catalogue fixtures."""

import importlib.util
import json
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/adhoc/check_map_viewer_baseline.py"
spec = importlib.util.spec_from_file_location("map_viewer_baseline", SCRIPT)
baseline = importlib.util.module_from_spec(spec)
spec.loader.exec_module(baseline)


def payload(tag, data):
    return f'<script id="{tag}" type="application/json">{json.dumps(data)}</script>'


def test_catalogue_routes_are_scoped_and_complete():
    row = '<li data-id="A"><ul><li>annotation</li></ul><a href="records/a.html">A</a></li>'
    outside = '<li data-id="outside"><a href="records/outside.html">outside</a></li>'
    assert baseline.PublishedPage(outside + '<ul id="pathway-list">' + row + "</ul>").routes == {
        "A": "records/a.html"
    }
    for invalid in (
        '<li data-id="A"></li>',
        row + row,
        row.replace("</a>", '</a><a href="records/b.html">B</a>'),
    ):
        with pytest.raises(ValueError):
            baseline.PublishedPage('<ul id="pathway-list">' + invalid + "</ul>")


def test_coordinates_accept_equivalent_numbers_and_reject_outside_domain():
    assert (
        len(
            {
                baseline.fingerprint(baseline.coordinates(x, y))
                for x, y in ((0, 1), (0.0, 1.0), (-0.0, 1.0))
            }
        )
        == 1
    )
    for invalid in (True, -0.01, 1.01, float("inf"), float("nan")):
        with pytest.raises(ValueError):
            baseline.coordinates(invalid, 0.5)


@pytest.fixture
def site(tmp_path, monkeypatch):
    # Historical Git authenticity is exercised on the real archive; these files are synthetic.
    monkeypatch.setattr(baseline, "historical_files", lambda files: None)
    (tmp_path / "records").mkdir()
    ids = ["A", "B"]
    urls = ["records/a.html", "records/b.html"]
    items = []
    for key, route in zip(ids, urls, strict=True):
        items.append(f'<li data-id="{key}"><a href="{route}">{key}</a></li>')
        (tmp_path / route).write_text(
            f'<h1>{key}</h1><p id="pathway-identity"><code>{key}</code></p>'
        )
    browse = '<ul id="pathway-list">' + "".join(items) + "</ul>"
    fields = {"model": "fixture", "method": "projection"}
    text = {
        **fields,
        "dim": None,
        "count": 1,
        "points": [
            {"id": "A", "x": 0.0, "y": 1.0, "label": "A", "url": urls[0], "pathway_type": "group"}
        ],
    }
    sequence = {
        **fields,
        "dim": 1280,
        "protein_count": 1,
        "pathway_count": 2,
        "proteins": [
            {
                "id": "P",
                "x": 0.0,
                "y": 1.0,
                "label": "P",
                "url": urls[0],
                "pathway_urls": urls,
                "pathway_labels": ids,
                "pathway_type": "group",
                "taxon": "Unspecified",
            }
        ],
        "pathways": [
            {"id": key, "label": key, "x": 0.0, "y": 1.0, "url": url, "proteins": ["P"]}
            for key, url in zip(ids, urls, strict=True)
        ],
    }
    (tmp_path / "browse.html").write_text(browse)
    (tmp_path / "map.html").write_text(payload("corpus-map-data", text))
    (tmp_path / "sequence-map.html").write_text(payload("seq-map-data", sequence))
    (tmp_path / "corpus_map.json").write_text(
        json.dumps({**fields, "n": 1, "points": [[0, 1, 0, "A", "A"]], "classes": ["group"]})
    )
    (tmp_path / "sequence_map.json").write_text(
        json.dumps(
            {
                **fields,
                "dim": 1280,
                "n": 1,
                "n_pathways_covered": 2,
                "points": [
                    {
                        "protein_id": "P",
                        "x": 0.0,
                        "y": 1.0,
                        "class": "group",
                        "label": "P",
                        "primary_href": urls[0],
                        "records": [
                            {"id": key, "href": url} for key, url in zip(ids, urls, strict=True)
                        ],
                    }
                ],
            }
        )
    )
    return tmp_path


def test_receipt_records_native_dimensions_and_source_revision(site):
    receipt = baseline.read_baseline(site, site)
    assert receipt["source_commit"] == baseline.REVISION
    assert receipt["text"]["dim"] is None
    assert receipt["proteins"]["dim"] == 1280


@pytest.mark.parametrize(
    "route, tag", [("map.html", "corpus-map-data"), ("sequence-map.html", "seq-map-data")]
)
def test_receipt_checks_dimension_against_source(site, route, tag):
    page = site / route
    body = baseline.MapPayload(page.read_bytes(), tag).read()
    body["dim"] = 37
    page.write_text(payload(tag, body))
    with pytest.raises(ValueError, match="dimension"):
        baseline.read_baseline(site, site)


@pytest.mark.parametrize(
    "route, tag, dim",
    [
        ("map.html", "corpus-map-data", 37),
        ("sequence-map.html", "seq-map-data", 37),
        ("sequence-map.html", "seq-map-data", None),
        ("sequence-map.html", "seq-map-data", 1280.0),
    ],
)
def test_public_dimension_matches_receipt(site, route, tag, dim):
    receipt = baseline.read_baseline(site, site)
    documents = {name: (site / name).read_text() for name in baseline.PAGE_NAMES}
    baseline.compare_published(documents, receipt)
    body = baseline.MapPayload(documents[route].encode(), tag).read()
    body["dim"] = dim
    documents[route] = payload(tag, body)
    with pytest.raises(ValueError, match="dimension"):
        baseline.compare_published(documents, receipt)


def test_receipt_normalizes_coordinates_in_both_fingerprints(site):
    original = baseline.read_baseline(site, site)
    page = site / "map.html"
    for x in (0, -0.0):
        text = baseline.MapPayload(page.read_bytes(), "corpus-map-data").read()
        text["points"][0].update(x=x, y=1)
        page.write_text(payload("corpus-map-data", text))
        changed = baseline.read_baseline(site, site)
        assert changed["source_html_sha256"] != original["source_html_sha256"]
        assert changed["text"] == original["text"]


@pytest.mark.parametrize(
    "route, tag, layer",
    [
        ("map.html", "corpus-map-data", "points"),
        ("sequence-map.html", "seq-map-data", "proteins"),
        ("sequence-map.html", "seq-map-data", "pathways"),
    ],
)
def test_public_comparison_normalizes_only_coordinates(site, route, tag, layer):
    receipt = baseline.read_baseline(site, site)
    documents = {name: (site / name).read_text() for name in baseline.PAGE_NAMES}
    body = baseline.MapPayload(documents[route].encode(), tag).read()
    row = body[layer][0]
    for x in (0, -0.0):
        row.update(x=x, y=1)
        documents[route] = payload(tag, body)
        baseline.compare_published(documents, receipt)
    row.update(x=0.25, y=1.0)
    documents[route] = payload(tag, body)
    with pytest.raises(ValueError, match="geometry"):
        baseline.compare_published(documents, receipt)
    row.update(x=0.0, label="changed")
    documents[route] = payload(tag, body)
    with pytest.raises(ValueError, match="metadata"):
        baseline.compare_published(documents, receipt)


def test_published_geometry_and_membership_require_independent_receipt(site):
    receipt = baseline.read_baseline(site, site)
    documents = {name: (site / name).read_text() for name in baseline.PAGE_NAMES}
    baseline.compare_published(documents, receipt)
    body = baseline.MapPayload(documents["map.html"].encode(), "corpus-map-data").read()
    body["points"][0]["x"] = 0.25
    documents["map.html"] = payload("corpus-map-data", body)
    with pytest.raises(ValueError, match="geometry"):
        baseline.compare_published(documents, receipt)
    body["points"] = []
    body["count"] = 0
    documents["map.html"] = payload("corpus-map-data", body)
    with pytest.raises(ValueError, match="geometry"):
        baseline.compare_published(documents, receipt)


@pytest.mark.parametrize("case", ["unmapped", "ambiguous", "unknown alias", "incorrect identity"])
def test_mismatched_sources_fail_before_receipt(site, case):
    if case == "unmapped":
        path = site / "corpus_map.json"
        data = json.loads(path.read_text())
        data["points"].append([0, 1, 0, "absent", "absent"])
    elif case == "incorrect identity":
        (site / "records/a.html").write_text(
            '<h1>A</h1><p id="pathway-identity"><code>B</code></p>'
        )
    else:
        path = site / "sequence_map.json"
        data = json.loads(path.read_text())
        data["points"][0]["records"][1]["href"] = (
            "records/a.html" if case == "ambiguous" else "records/unknown.html"
        )
    if case != "incorrect identity":
        path.write_text(json.dumps(data))
    with pytest.raises(ValueError):
        baseline.read_baseline(site, site)


def test_unmapped_text_point_with_matching_counts(site):
    path = site / "corpus_map.json"
    data = json.loads(path.read_text())
    data["points"][0][3] = "absent"
    path.write_text(json.dumps(data))
    with pytest.raises(ValueError, match="Unmapped text record absent"):
        baseline.read_baseline(site, site)


@pytest.mark.parametrize(
    "route, tag", [("map.html", "corpus-map-data"), ("sequence-map.html", "seq-map-data")]
)
@pytest.mark.parametrize("case", ["earlier element", "later element", "wrong type", "wrong tag"])
def test_required_payload_is_one_json_script(site, route, tag, case):
    receipt = baseline.read_baseline(site, site)
    documents = {name: (site / name).read_text() for name in baseline.PAGE_NAMES}
    baseline.compare_published(documents, receipt)
    page = documents[route]
    shadow = f'<div id="{tag}"></div>'
    documents[route] = {
        "earlier element": shadow + page,
        "later element": page + shadow,
        "wrong type": page.replace("application/json", "text/plain"),
        "wrong tag": page.replace("script", "div"),
    }[case]
    with pytest.raises(ValueError, match=tag):
        baseline.compare_published(documents, receipt)


@pytest.mark.parametrize("route", ["map.html", "sequence-map.html"])
def test_shared_host_requires_published_checks(site, route):
    receipt = baseline.read_baseline(site, site)
    documents = {name: (site / name).read_text() for name in baseline.PAGE_NAMES}
    baseline.compare_published(documents, receipt)
    documents[route] = (
        '<div id="map-host" data-index="map-preview/index.json"></div>'
        '<script type="module" src="map-preview/route.js"></script>'
    )
    with pytest.raises(ValueError, match=rf"{route}.*native.*STAGE_SAVED_MAPS"):
        baseline.compare_published(documents, receipt)
