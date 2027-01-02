from __future__ import annotations

import json
import shutil
from pathlib import Path
from types import SimpleNamespace

import pytest
import yaml

from pathwaymech.cli import (
    SiteError,
    _browse_content,
    _browse_controls,
    _content_vector,
    _home_page,
    _load_or_fallback_corpus_map,
    _load_or_fallback_sequence_map,
    _page,
    _record_facets,
    _record_page,
    _slug,
    check_pages_main,
    render_pages_main,
)


@pytest.mark.parametrize(("reference", "participant", "expected"), [
    ("PMID:123", {"id": "UniProtKB:example"}, ["publications", "protein-grounded"]),
    ("DOI:10.1234/example", {"id": "Other:1"}, ["publications"]),
    ("DOI:10.1234/", {"id": "Other:1"}, []),
    ("DOI:10.1/a b", {"id": "Other:1"}, []),
    ("DOI:10./suffix", {"id": "Other:1"}, []),
    ("DOI:10./", {"id": "Other:1"}, []),
    ("PMID:²", {"id": "Other:1"}, []),
    ("PMID:unknown", {"id": "Other:2", "category": "gene_product"}, ["protein-grounded"]),
    ("DOI:10.invalid", {"id": "Other:3", "category": "protein"}, ["protein-grounded"]),
    ("RHEA:123", {"id": "Other:4"}, []),
])
def test_record_content_checks_publication_ids_and_proteins(reference, participant, expected):
    record = SimpleNamespace(pathway_type="example", participants=[participant],
                             references=[{"id": reference}],
                             reaction_mechanisms=[], gene_clusters=[], mechanistic_edges=[{}])
    _, _, grounding = _record_facets(record)
    states = _browse_content(record, grounding)
    assert [key for key, state in states.items() if state == "present"] == expected
    assert all(state == "missing" for key, state in states.items() if key not in expected)
    record.reaction_mechanisms.append({})
    record.gene_clusters.append({})
    _, _, grounding = _record_facets(record)
    states = _browse_content(record, grounding)
    assert [key for key, state in states.items() if state == "present"] == [
        *expected, "reaction-mechanisms", "gene-clusters",
    ]


def test_partial_content_assessments_have_a_distinct_rendered_state():
    partial = SimpleNamespace(pathway_type="example", participants=[], reaction_mechanisms=None,
                              mechanistic_edges=[])
    _, _, grounding = _record_facets(partial)
    states = _browse_content(partial, grounding)
    assert states == {"publications": "unassessed", "protein-grounded": "missing",
                      "reaction-mechanisms": "unassessed", "gene-clusters": "unassessed"}
    strip = _content_vector(states)
    assert "Publication IDs: not assessed" in strip and ">?Pub</span>" in strip
    assert "Protein participants: not recorded" in strip and ">−Prot</span>" in strip
    counts = {key: {state: int(actual == state) for state in ("present", "missing", "unassessed")}
              for key, actual in states.items()}
    controls = _browse_controls({}, [], counts)
    assert 'value="missing">Not recorded (0)' in controls
    assert 'value="unassessed">Not assessed (1)' in controls


def test_home_statistics_count_records_and_deduplicate_taxa_and_references() -> None:
    records = [
        SimpleNamespace(taxa=[{"id": "NCBITaxon:1"}], mechanistic_edges=[{}, {}],
                        references=[{"id": "PMID:1"}, {"id": "PMID:2"}]),
        SimpleNamespace(taxa=[{"id": "NCBITaxon:1"}], mechanistic_edges=[{}],
                        references=[{"id": "PMID:2"}]),
    ]
    page = _home_page(records, "Sample coverage")

    assert '<dt>Pathway records</dt><dd>2</dd>' in page
    assert '<dt>Taxa represented</dt><dd>1</dd>' in page
    assert '<dt>Mechanistic edges</dt><dd>3</dd>' in page
    assert '<dt>Distinct references</dt><dd>2</dd>' in page


def test_landing_metadata_stays_on_the_homepage() -> None:
    page = _home_page([], "Sample coverage")
    url = "https://culturebotai.github.io/PathwayMech/pages/index.html"
    assert page.count('rel="canonical"') == 1
    assert f'<link rel="canonical" href="{url}">' in page
    assert f'<meta property="og:url" content="{url}">' in page
    payload = page.split('<script type="application/ld+json">', 1)[1].split("</script>", 1)[0]
    data = json.loads(payload)
    assert data["url"] == url and data["@type"] == "CollectionPage"
    assert f'<title>{data["name"]}</title>' in page
    assert f'<meta name="description" content="{data["description"]}">' in page
    assert f'rel="canonical" href="{url}"' not in _page("Other", "<p>Other</p>")


def test_empty_home_collection_has_zero_statistics_and_working_navigation() -> None:
    page = _home_page([], "Sample coverage")

    assert page.count('<dd>0</dd>') == 4
    assert page.count('<h1') == 1
    assert 'href="browse.html"' in page
    assert 'href="https://culturebotai.github.io/mechs/"' in page


def test_record_words_and_identifiers_stay_inside_the_table_scroller() -> None:
    css = (Path(__file__).resolve().parents[1] / "pages/style.css").read_text()
    assert "overflow-wrap: anywhere" not in css
    assert "details > code { overflow-wrap: break-word; }" in css
    assert "overflow-x: auto" in css.split(".table-scroll {", 1)[1].split("}", 1)[0]
    assert "white-space: nowrap" in css.split(".table-scroll td > code", 1)[1].split("}", 1)[0]
    assert 'placeholder="Pathway name, organism or ID"' in _home_page([], "")


def test_slug_uses_safe_path_characters() -> None:
    assert _slug("GO:0006096") == "GO_0006096"


def test_page_escapes_title() -> None:
    page = _page("<Pathway>", "<p>ok</p>")

    assert "<title>&lt;Pathway&gt;</title>" in page


@pytest.mark.parametrize("details", [None, []])
def test_record_page_uses_parent_stylesheet(details) -> None:
    record = SimpleNamespace(
        label="<Pathway>",
        description="ok",
        mechanistic_edges=[],
    )
    if details is not None:
        record.reaction_mechanisms = details

    page = _record_page(record)

    assert 'href="../style.css"' in page
    assert "<title>&lt;Pathway&gt;</title>" in page


# --------------------------------------------------------------------------
# Rendering and checking the committed site
# --------------------------------------------------------------------------

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def site(tmp_path: Path) -> Path:
    """A repository with two real records and a hand-kept stylesheet."""
    records = sorted((ROOT / "data" / "pathways").glob("*.yaml"))[:2]
    (tmp_path / "data" / "pathways").mkdir(parents=True)
    for record in records:
        shutil.copy(record, tmp_path / "data" / "pathways" / record.name)
    (tmp_path / "pages").mkdir()
    (tmp_path / "pages" / "style.css").write_text("body {}\n")
    (tmp_path / "pages" / ".nojekyll").write_text("\n")
    assert render_pages_main([], root=tmp_path) == 0
    return tmp_path


def test_text_map_coverage_matches_distinct_current_pathways(site: Path) -> None:
    records = sorted((site / "data/pathways").glob("*.yaml"))
    identifier, missing = [yaml.safe_load(record.read_text())["id"] for record in records]
    embedding_dir = site / "data/embeddings"
    embedding_dir.mkdir()
    projection_path = embedding_dir / "corpus_map.json"
    projection_path.write_text(json.dumps({
        "model": "Example & model", "method": "pca", "dim": 4, "count": 999,
        "points": [[0, 0, 0, identifier, "Example", "example", ""],
                   {"id": identifier, "x": 0, "y": 0}, {"id": "X:retired", "x": 1, "y": 1},
                   {"id": missing, "x": None, "y": 0}],
    }))
    original = projection_path.read_bytes()
    assert render_pages_main([], root=site) == 0
    for filename in ("index.html", "map.html"):
        page = (site / "pages" / filename).read_text()
        assert "1 of 2 pathways" in page
        assert "Example &amp; model" in page
        assert "4 dimensions" in page
    assert projection_path.read_bytes() == original


@pytest.mark.parametrize("metadata", [
    {}, {"dim": None, "model": None, "method": None},
    {"dim": "unknown", "model": [], "method": "  "}, {"dim": True}, {"dim": 0},
])
def test_text_map_renders_without_usable_embedding_metadata(site: Path, metadata: dict) -> None:
    record = yaml.safe_load(next((site / "data/pathways").glob("*.yaml")).read_text())
    projection_dir = site / "data/embeddings"
    projection_dir.mkdir()
    (projection_dir / "corpus_map.json").write_text(json.dumps({
        **metadata, "points": [{"id": record["id"], "x": 0, "y": 0}],
    }))
    assert render_pages_main([], root=site) == 0
    for filename in ("index.html", "map.html"):
        page = (site / "pages" / filename).read_text()
        assert "1 of 2 pathways. It shows a 2D projection of text embeddings." in page


def test_text_map_without_saved_coordinates_labels_the_grid(site: Path) -> None:
    for filename in ("index.html", "map.html"):
        page = (site / "pages" / filename).read_text()
        assert "catalogue grid" in page
        assert "Saved text coordinates are unavailable" in page
    payload = (site / "pages/map.html").read_text()
    assert '"method":"catalogue-grid"' in payload


def test_a_fresh_render_checks_clean(site: Path) -> None:
    assert render_pages_main(["--check"], root=site) == 0


def test_a_page_that_differs_from_its_record_fails_the_check(site: Path, capsys) -> None:
    page = next((site / "pages" / "records").glob("*.html"))
    page.write_text(page.read_text() + "<!-- edited by hand -->")

    assert render_pages_main(["--check"], root=site) == 1
    assert f"pages/records/{page.name}: not what its record renders to" in capsys.readouterr().err


def test_a_missing_page_fails_the_check(site: Path) -> None:
    (site / "pages" / "browse.html").unlink()
    assert render_pages_main(["--check"], root=site) == 1


def test_a_page_whose_record_is_gone_fails_the_check_and_a_render_removes_it(
    site: Path, capsys
) -> None:
    """The renderer used to leave such pages published forever."""
    orphan = site / "pages" / "records" / "Removed_record.html"
    orphan.write_text("<html></html>")

    assert render_pages_main(["--check"], root=site) == 1
    assert (
        "pages/records/Removed_record.html: neither rendered from a record nor hand-kept"
        in capsys.readouterr().err
    )
    assert render_pages_main([], root=site) == 0
    assert not orphan.exists()
    assert render_pages_main(["--check"], root=site) == 0


def test_a_render_leaves_the_hand_kept_files_alone(site: Path) -> None:
    (site / "pages" / "style.css").write_text("body { color: red; }\n")
    assert render_pages_main([], root=site) == 0
    assert (site / "pages" / "style.css").read_text() == "body { color: red; }\n"
    assert (site / "pages" / ".nojekyll").is_file()


def test_the_check_writes_nothing(site: Path) -> None:
    page = next((site / "pages" / "records").glob("*.html"))
    page.write_text("stale")
    render_pages_main(["--check"], root=site)
    assert page.read_text() == "stale"


def test_the_committed_site_is_current() -> None:
    """The gate CI and `just validate` run, applied to the real repository."""
    assert render_pages_main(["--check"]) == 0


def test_the_quality_gate_runs_the_site_check(monkeypatch) -> None:
    """`just validate` and CI run the gate; a stale site must fail it."""
    import pathwaymech.cli as cli

    monkeypatch.setattr(cli, "check_pages_main", lambda: 1)
    assert cli.run_qc_main() == 1


def _record_with_id(site: Path, new_id: str, name: str, **changes: str) -> None:
    """A copy of a site record under a new id (every mention of the old id
    replaced, so its edges still resolve)."""
    source = sorted((site / "data" / "pathways").glob("*.yaml"))[0]
    old_id = yaml.safe_load(source.read_text())["id"]
    record = yaml.safe_load(source.read_text().replace(old_id, new_id))
    record.update(changes)
    (site / "data" / "pathways" / name).write_text(yaml.safe_dump(record, sort_keys=False))


@pytest.mark.parametrize(
    "stray", ["pathways.html", "records/old/WikiPathways_WP1.html", "records/WikiPathways_WP3.htm"]
)
def test_a_file_that_is_neither_rendered_nor_hand_kept_fails_the_check(
    site: Path, stray: str, capsys
) -> None:
    """The workflow publishes everything under pages/, so the check reads all of it."""
    (site / "pages" / stray).parent.mkdir(parents=True, exist_ok=True)
    (site / "pages" / stray).write_text("<html></html>")
    assert render_pages_main(["--check"], root=site) == 1
    assert f"pages/{stray}: neither rendered from a record nor hand-kept" in capsys.readouterr().err


def test_browse_classes_are_independent_of_edge_counts(site: Path) -> None:
    # Copy the same record twice so only the type and identifier differ.
    for code, kind in (("A", "biosynthesis"), ("B", "degradation")):
        _record_with_id(site, f"WikiPathways:WP{code}", f"zz-{code}.yaml", pathway_type=kind)
    assert render_pages_main([], root=site) == 0
    page = (site / "pages/browse.html").read_text()
    choices = page.split('<select id="pathway-type">')[1].split("</select>")[0]
    count = len(yaml.safe_load((site / "data/pathways/zz-A.yaml").read_text())["mechanistic_edges"])
    for code, kind in (("A", "biosynthesis"), ("B", "degradation")):
        type_count = page.count(f'data-type="{kind}"')
        assert f'<option value="{kind}">{kind} ({type_count})</option>' in choices
        assert f'data-id="WikiPathways:WP{code}" data-edges="{count}" data-type="{kind}"' in page
        assert f"WikiPathways:WP{code} — {count} mechanistic edges" in page
        assert f"Pathway type: {kind}</span>" in page
    assert "mechanistic edges" not in choices
    assert _record_facets(SimpleNamespace())[0] == "Not recorded"


def test_a_missing_hand_kept_file_fails_the_check(site: Path, capsys) -> None:
    (site / "pages" / "style.css").unlink()
    assert render_pages_main(["--check"], root=site) == 1
    assert "pages/style.css: hand-kept file is missing" in capsys.readouterr().err


def test_two_records_rendering_to_one_page_are_refused(site: Path, capsys) -> None:
    """Differing only in case is still one file on macOS, so still a collision."""
    _record_with_id(site, "WikiPathways:WPX1", "a.yaml")
    _record_with_id(site, "WikiPathways:wpx1", "b.yaml")
    assert render_pages_main([], root=site) == 1
    assert render_pages_main(["--check"], root=site) == 1
    assert "both render to pages/records/" in capsys.readouterr().err


def test_an_id_whose_case_changed_is_published_under_its_new_name(site: Path) -> None:
    _record_with_id(site, "WikiPathways:WPCASE", "case.yaml")
    assert render_pages_main([], root=site) == 0
    (site / "data" / "pathways" / "case.yaml").unlink()
    _record_with_id(site, "WikiPathways:wpcase", "case.yaml")

    assert render_pages_main([], root=site) == 0
    names = {p.name for p in (site / "pages" / "records").iterdir()}
    assert "WikiPathways_wpcase.html" in names and "WikiPathways_WPCASE.html" not in names
    assert render_pages_main(["--check"], root=site) == 0


def test_a_carriage_return_does_not_make_a_fresh_render_look_stale(site: Path) -> None:
    _record_with_id(site, "WikiPathways:WPCR", "cr.yaml", description="first line\r\nsecond")
    assert render_pages_main([], root=site) == 0
    assert render_pages_main(["--check"], root=site) == 0


def test_the_check_entry_point_fails_a_stale_site_and_writes_nothing(site: Path) -> None:
    """What CI's gate and the Pages refusal step run."""
    page = next((site / "pages" / "records").glob("*.html"))
    page.write_text("stale")
    assert check_pages_main(root=site) == 1
    assert page.read_text() == "stale"
    assert render_pages_main([], root=site) == 0
    assert check_pages_main(root=site) == 0


def test_map_links_follow_published_identifiers_for_both_input_shapes(tmp_path):
    records = [
        SimpleNamespace(id=identifier, label=name, mechanistic_edges=[])
        for identifier, name in (("X:1", "Current first"), ("X:2", "Current second"))
    ]
    projection = tmp_path / "data/embeddings"
    projection.mkdir(parents=True)
    old, first, second = "records/a-source-name.html", "records/X_1.html", "records/X_2.html"
    (projection / "corpus_map.json").write_text(json.dumps({
        "classes": ["example"], "hrefs": {"X:1": old},
        "points": [[0, 0, 0, "X:1", "First", "example", ""],
                   {"id": "X:2", "url": old, "x": 1, "y": 0}, {"id": "X:retired", "url": old}],
    }))
    corpus = _load_or_fallback_corpus_map(records, tmp_path)
    assert [point["url"] for point in corpus["points"]] == [first, second]
    assert corpus["count"] == 2

    path = projection / "sequence_map.json"
    path.write_text(json.dumps({"points": [{
        "protein_id": "protein", "primary_href": old, "records": [
            {"id": "X:2", "href": old, "label": "Older name"},
            {"id": "X:1", "href": "obsolete.html"},
            {"id": "X:retired", "href": "removed.html"}],
    }]}))
    compact = _load_or_fallback_sequence_map(records, tmp_path)
    assert compact["proteins"][0]["url"] == second
    assert compact["proteins"][0]["pathway_urls"] == [second, first]
    assert compact["proteins"][0]["pathway_labels"] == ["Current second", "Current first"]
    assert [p["url"] for p in compact["pathways"]] == [first, second]

    expanded = {
        "proteins": [{"id": "protein", "url": old, "pathway_urls": [old, "retired.html", second],
                      "pathway_labels": ["Older name", "Retired", "Second"]}],
        "pathways": [{"id": "X:1", "url": old}, {"id": "X:2", "url": second},
                     {"id": "X:retired", "url": "retired.html"}],
    }
    path.write_text(json.dumps(expanded))
    normalized = _load_or_fallback_sequence_map(records, tmp_path)
    assert normalized["proteins"][0]["url"] == first
    assert normalized["proteins"][0]["pathway_urls"] == [first, second]
    assert normalized["proteins"][0]["pathway_labels"] == ["Current first", "Current second"]
    assert [p["label"] for p in normalized["pathways"]] == ["Current first", "Current second"]
    assert [p["url"] for p in normalized["pathways"]] == [first, second]
    expanded["proteins"][0]["url"] = "records/unidentified.html"
    path.write_text(json.dumps(expanded))
    with pytest.raises(SiteError, match="unidentified"):
        _load_or_fallback_sequence_map(records, tmp_path)
