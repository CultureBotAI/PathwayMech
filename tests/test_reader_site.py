"""Reader-facing website contracts."""
import re
import shutil
import subprocess
from dataclasses import replace
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

import pytest
import yaml

import pathwaymech.cli as cli
from pathwaymech.cli import SITE_URL, _record_page, _reference_url, _term_url, render_site
from pathwaymech.schema import PathwayRecord
from pathwaymech.site_display import autolink_html, corpus_as_of, rich_text_html

ROOT = Path(__file__).resolve().parents[1]


def record(**changes) -> PathwayRecord:
    base = PathwayRecord(
        id="MetaCyc:PWY-TEST", label="Test pathway", description="Recorded description",
        pathway_type="cofactor-biosynthesis", taxa=[{"id": "NCBITaxon:562", "label": "E. coli"}],
        participants=[], reactions=[], mechanistic_edges=[], references=[],
    )
    return replace(base, **changes)


def between(text: str, start: str, end: str) -> str:
    """The first stretch of `text` from `start` up to the next `end`."""
    head = text.index(start)
    return text[head:text.index(end, head)]


def hrefs(fragment: str) -> list[str]:
    return [value.replace("&amp;", "&") for value in re.findall(r'href="([^"]*)"', fragment)]


def test_every_record_page_links_a_prefilled_issue_for_that_record():
    page = _record_page(record(), "data/pathways/test.yaml")
    actions = between(page, '<p class="record-actions">', "</p>")
    issue = next(link for link in hrefs(actions) if "/issues/new?" in link)
    query = parse_qs(urlsplit(issue).query)
    assert urlsplit(issue)._replace(query="").geturl() == f"{cli.GITHUB_REPO}/issues/new"
    assert query["title"] == ["Problem with MetaCyc:PWY-TEST"]
    assert query["body"] == [f"{SITE_URL}records/MetaCyc_PWY-TEST.html"]
    assert f"{cli.GITHUB_BLOB}/data/pathways/test.yaml" in hrefs(actions)
    assert f"{cli.GITHUB_REPO}/edit/main/data/pathways/test.yaml" in hrefs(actions)


def linked_record() -> PathwayRecord:
    return record(
        participants=[
            {"id": "CHEBI:15377", "label": "water", "category": "small_molecule"},
            {"id": "MetaCyc:CPD-1", "label": "compound one", "category": "small_molecule"},
            {"id": "MetaCyc:ENZ-CPLX", "label": "enzyme", "category": "complex"},
            {"id": "BiGG:acmana", "label": "metabolite", "category": "small_molecule"},
            {"id": "MetaCyc:CCO-IN", "label": "cytosol", "category": "cellular_component"},
            {"id": "WikiPathways:WP1/id4b00dac6", "label": "diagram node"},
            {"id": "FOO:123", "label": "unregistered"},
        ],
        reactions=[{"id": "MetaCyc:RXN-1", "label": "reaction one"},
                   {"id": "MetaCyc:PWY-OTHER", "label": "another record", "category": "pathway"}],
        mechanistic_edges=[{
            "id": "edge-1", "subject": "MetaCyc:RXN-1", "predicate": "has_input",
            "object": "CHEBI:15377", "evidence": [{"reference_id": "PMID:1", "quote": "q"}]}],
        references=[{"id": "PMID:1", "title": "Paper"}],
    )


def test_component_identifiers_link_to_resolvers_and_own_records_open_their_page():
    page = _record_page(linked_record(), own_pages={"MetaCyc:PWY-OTHER": "MetaCyc_PWY-OTHER.html",
                                                    "MetaCyc:PWY-TEST": "MetaCyc_PWY-TEST.html"})
    table = between(page, "<caption>Declared biological components", "</table>")
    links = dict(re.findall(r'<a href="([^"]+)"><code>([^<]+)</code></a>', table))
    by_id = {code: href.replace("&amp;", "&") for href, code in links.items()}
    assert by_id == {
        "NCBITaxon:562": "https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id=562",
        "CHEBI:15377": "https://www.ebi.ac.uk/chebi/CHEBI:15377",
        "MetaCyc:CPD-1": "https://metacyc.org/compound?orgid=META&id=CPD-1",
        "MetaCyc:ENZ-CPLX": "https://metacyc.org/gene?orgid=META&id=ENZ-CPLX",
        "BiGG:acmana": "https://bigg.ucsd.edu/universal/metabolites/acmana",
        "MetaCyc:RXN-1": "https://metacyc.org/META/NEW-IMAGE?type=REACTION&object=RXN-1",
        "MetaCyc:PWY-OTHER": "MetaCyc_PWY-OTHER.html",
    }
    # No public page exists for a compartment frame or a GPML GraphId: shown, not linked.
    for unlinked in ("MetaCyc:CCO-IN", "FOO:123", "WikiPathways:WP1/id4b00dac6"):
        assert f"<code>{unlinked}</code>" in table and f"><code>{unlinked}</code></a>" not in table
    assert 'href="#"' not in page


def test_edge_endpoints_and_the_record_identity_link_without_linking_to_itself():
    page = _record_page(linked_record(), own_pages={"MetaCyc:PWY-TEST": "MetaCyc_PWY-TEST.html"})
    edges = between(page, "<caption>Mechanistic edges and their cited evidence", "</table>")
    assert hrefs(between(edges, "<td>", "</td>")) == [
        "https://metacyc.org/META/NEW-IMAGE?type=REACTION&object=RXN-1"]
    assert "https://www.ebi.ac.uk/chebi/CHEBI:15377" in hrefs(edges)
    identity = between(page, '<p id="pathway-identity">', "</p>")
    assert hrefs(identity) == ["https://metacyc.org/META/NEW-IMAGE?type=PATHWAY&object=PWY-TEST"]


@pytest.mark.parametrize("identifier, category, expected", [
    ("GO:0019305", "", "https://www.ebi.ac.uk/QuickGO/term/GO:0019305"),
    ("EC:1.1.1.169", "", "https://enzyme.expasy.org/EC/1.1.1.169"),
    ("UniProtKB:A0R5M7", "", "https://www.uniprot.org/uniprotkb/A0R5M7/entry"),
    ("SGD:S000000010", "", "https://www.yeastgenome.org/locus/S000000010"),
    ("PathBank:SMP0000807", "", "https://pathbank.org/view/SMP0000807"),
    ("KEGG:ppu:PP_2515", "", "https://www.kegg.jp/entry/ppu:PP_2515"),
    ("EcoCyc:FE+2", "small_molecule", "https://ecocyc.org/compound?orgid=ECOLI&id=FE%2B2"),
    ("gomodel:YeastPathways_GLYCOLYSIS", "", "https://model.geneontology.org/YeastPathways_GLYCOLYSIS"),
    # Ids with no page of their own stay unlinked rather than becoming 404s.
    ("gomodel:1.1.1.190-RXN", "", None),
    ("gomodel:6882d2b800000609/6882d2b800000610", "", None),
    ("PathBank:PW002085", "", None),
    ("RHEA-COMP:10000", "", None),
    ("BiGG:acmana", "", None),
    ("MetaCyc:CPD-1", "", None),
    ("MetaCyc:X&other=true", "small_molecule", None),
    ("not a curie", "", None),
])
def test_term_routes(identifier, category, expected):
    assert _term_url(identifier, category) == expected


def test_citation_routes_keep_their_contract():
    assert _reference_url("MetaCyc:PWY-6543") == (
        "https://metacyc.org/META/NEW-IMAGE?type=PATHWAY&object=PWY-6543")
    assert _reference_url("EcoCyc:CPLX0-226") == "https://ecocyc.org/gene?id=CPLX0-226"
    assert _reference_url("FOO:1") is None


def test_references_open_the_sources_page_and_keep_the_retrieved_file():
    page = _record_page(record(references=[
        {"id": "UniProtKB:P00001", "title": "Protein",
         "url": "https://rest.uniprot.org/uniprotkb/P00001.json"},
        {"id": "PMID:42", "title": "Paper", "url": "https://pubmed.ncbi.nlm.nih.gov/42/"},
        {"id": "MetaCyc:ENZRXN-1", "title": "Undeclared frame",
         "url": "https://websvc.biocyc.org/getxml?META:ENZRXN-1"},
    ]))
    references = between(page, "<h2>References</h2>", "</ul>")
    first = between(references, '<li id="reference-1">', "</li>")
    assert hrefs(first) == ["https://www.uniprot.org/uniprotkb/P00001/entry",
                            "https://rest.uniprot.org/uniprotkb/P00001.json"]
    assert "retrieved source" in first
    second = between(references, '<li id="reference-2">', "</li>")
    assert hrefs(second) == ["https://pubmed.ncbi.nlm.nih.gov/42/"]
    third = between(references, '<li id="reference-3">', "</li>")
    assert hrefs(third) == ["https://websvc.biocyc.org/getxml?META:ENZRXN-1"]


@pytest.mark.parametrize("text, links", [
    ("with ECO:0000269 PMID:11697907.", [("https://pubmed.ncbi.nlm.nih.gov/11697907/",
                                          "PMID:11697907")]),
    ("see doi:10.1038/nrmicro.2016.94).", [("https://doi.org/10.1038/nrmicro.2016.94",
                                            "doi:10.1038/nrmicro.2016.94")]),
    ("(10.1016/0005-2744(70)90044-4)", [("https://doi.org/10.1016/0005-2744%2870%2990044-4",
                                         "10.1016/0005-2744(70)90044-4")]),
    ("full text PMC94635.html", [("https://pmc.ncbi.nlm.nih.gov/articles/PMC94635/",
                                  "PMC94635")]),
    ("at https://example.org/a?b=1&c=2, then", [("https://example.org/a?b=1&amp;c=2",
                                                 "https://example.org/a?b=1&amp;c=2")]),
    ("javascript:alert(1) and PMID:x", []),
    ("https://user:secret@example.org/x", []),
    # Markup around a citation ends the token instead of joining it (TraitMech #2022).
    ("[10.1038/x](https://doi.org/10.1038/x)", [
        ("https://doi.org/10.1038/x", "10.1038/x"),
        ("https://doi.org/10.1038/x", "https://doi.org/10.1038/x")]),
    ("**10.1099/y**", [("https://doi.org/10.1099/y", "10.1099/y")]),
    ("`10.1146/z`", [("https://doi.org/10.1146/z", "10.1146/z")]),
    ("see **https://example.org/b**; and https://example.org/c:", [
        ("https://example.org/b", "https://example.org/b"),
        ("https://example.org/c", "https://example.org/c")]),
    ("(https://example.org/a)-(https://example.org/b)", [
        ("https://example.org/a", "https://example.org/a"),
        ("https://example.org/b", "https://example.org/b")]),
    ("rdf:about='http://rdf.rhea-db.org/20374'", [
        ("http://rdf.rhea-db.org/20374", "http://rdf.rhea-db.org/20374")]),
    ('https://example.org/"><script>x</script>', [("https://example.org/", "https://example.org/")]),
])
def test_autolink_links_only_citation_tokens_and_keeps_the_text(text, links):
    rendered = autolink_html(text)
    assert re.findall(r'<a href="([^"]*)">([^<]*)</a>', rendered) == links
    assert "<script>" not in rendered
    assert re.sub(r"<[^>]+>", "", rendered).replace("&amp;", "&").replace(
        "&lt;", "<").replace("&gt;", ">").replace("&quot;", '"').replace("&#x27;", "'") == text


def test_scientific_formatting_survives_beside_a_linked_citation():
    assert rich_text_html("H<sup>+</sup> efflux (PMID:7)") == (
        'H<sup>+</sup> efflux (<a href="https://pubmed.ncbi.nlm.nih.gov/7/">PMID:7</a>)')


def test_citations_link_in_every_part_of_a_record_page():
    page = _record_page(record(
        description="Described in PMID:101.",
        participants=[{"id": "UniProtKB:P00001", "label": "protein", "category": "protein"}],
        reactions=[{"id": "RHEA:1", "label": "reaction"}],
        mechanistic_edges=[{
            "id": "edge-1", "subject": "RHEA:1", "predicate": "has_participant",
            "object": "UniProtKB:P00001", "description": "Edge note PMID:102.",
            "endpoint_qualifiers": [{"endpoint": "object", "kind": "construct",
                                     "description": "Construct from PMID:103.",
                                     "evidence": [{"reference_id": "PMID:1", "quote": "q"}]}],
            "evidence": [{"reference_id": "PMID:1",
                          "source_assertion": "Asserted with ECO:0000269 PMID:104.",
                          "source_locator": "PMID:999 locator stays code"}]}],
        references=[{"id": "PMID:1", "title": "Title citing doi:10.1000/xyz",
                     "source_version": "DOI 10.1000/abc; retrieved"}],
        curation_history=[{"timestamp": "2026-10-01T00:00:00Z", "changes": "Fixed per PMID:105"}],
    ))
    expected = {
        between(page, "<main", "<dl>"): "https://pubmed.ncbi.nlm.nih.gov/101/",
        between(page, "<p>Edge note", "</p>"): "https://pubmed.ncbi.nlm.nih.gov/102/",
        between(page, '<div class="endpoint-qualifier"', "</p>"):
            "https://pubmed.ncbi.nlm.nih.gov/103/",
        between(page, "<strong>Source assertion:</strong>", "</p>"):
            "https://pubmed.ncbi.nlm.nih.gov/104/",
        between(page, '<li id="reference-1">', "</li>"): "https://doi.org/10.1000/xyz",
        between(page, 'id="history-title"', "</section>"): "https://pubmed.ncbi.nlm.nih.gov/105/",
    }
    for section, url in expected.items():
        assert url in hrefs(section), section[:60]
    assert "https://doi.org/10.1000/abc" in hrefs(between(page, '<li id="reference-1">', "</li>"))
    locator = between(page, "<summary>Source location</summary>", "</details>")
    assert hrefs(locator) == []


def test_unplotted_records_remain_reachable_by_their_rendered_id():
    files = cli.render_site([record(), record(id="RHEA:12345", label="Unplotted")])
    page = cli._map_page({"points": []}, "No coordinates", [record(id="RHEA:12345")])
    links = hrefs(between(page, '<details id="unplotted">', "</details>"))
    assert links == ["records/RHEA_12345.html"]
    assert links[0] in files


HARNESS = ROOT / "tests" / "site_features_harness.cjs"
needs_node = pytest.mark.skipif(shutil.which("node") is None, reason="requires Node.js")


def test_each_map_offers_its_data_as_a_keyboard_reachable_table():
    files = render_site([record()])
    for name, prefix in (("map.html", "map"), ("sequence-map.html", "seq")):
        page = files[name]
        table = between(page, f'<details class="map-table" id="{prefix}-table">', "</details>")
        assert "<summary>View data as table</summary>" in table, name
        assert re.search(r'<div class="table-scroll" role="region" tabindex="0" '
                         r'aria-label="[^"]+">', table), name
        assert hrefs(between(page, "<noscript>", "</noscript>")) == ["browse.html"], name


@needs_node
@pytest.mark.parametrize("name, scenario", [
    ("map.html", "map_table_lists_the_plotted_records_and_follows_the_search"),
    ("sequence-map.html", "sequence_table_links_each_proteins_pathways"),
])
def test_shipped_map_table(tmp_path, name, scenario):
    scripts = re.findall(r"<script>(.*?)</script>", render_site([record()])[name], re.S)
    assert len(scripts) == 1
    script = tmp_path / "map.js"
    script.write_text(scripts[0])
    result = subprocess.run(["node", str(HARNESS), str(script), scenario],
                            capture_output=True, text=True, timeout=15)
    assert result.returncode == 0, result.stdout + result.stderr
    assert f"Site feature passed: {scenario}" in result.stdout


@needs_node
@pytest.mark.parametrize("scenario", ["saved_choice_applies_before_the_page_parses",
                                      "first_click_flips_the_os_theme"])
def test_shipped_theme_script(scenario):
    script = ROOT / "src/pathwaymech/assets/theme.js"
    result = subprocess.run(["node", str(HARNESS), str(script), scenario],
                            capture_output=True, text=True, timeout=15)
    assert result.returncode == 0, result.stdout + result.stderr
    assert f"Site feature passed: {scenario}" in result.stdout


def test_native_pages_share_one_early_theme_preference():
    files = render_site([record()])
    for name, page in files.items():
        if name.endswith(".html"):
            prefix = "../" if name.startswith("records/") else ""
            head = between(page, "<head>", "</head>")
            assert f'<script src="{prefix}assets/theme.js"></script>' in head
            assert "mech-theme" not in page
    assert "mech-theme" not in files["assets/pathway-network.js"]


def test_footer_licences_are_what_the_licence_files_say():
    scope = (ROOT / "LICENSE").read_text()
    assert "Creative Commons Attribution 4.0" in scope and "CC-BY-4.0" in scope
    assert "BSD-3-Clause" in scope and "retain their own licenses" in scope
    assert (ROOT / "LICENSE-DATA").read_text().startswith("Attribution 4.0 International")
    assert (ROOT / "LICENSE-CODE").read_text().startswith("BSD 3-Clause License")


def test_the_landing_states_the_code_licence_beside_the_data_licence():
    page = render_site([record()])["index.html"]
    downloads = between(page, 'id="downloads-title"', "</section>")
    assert f"{cli.GITHUB_BLOB}/LICENSE-CODE" in hrefs(downloads)
    assert f"{cli.GITHUB_BLOB}/LICENSE-DATA" in hrefs(downloads)


def test_record_footer_links_both_licences_and_the_scope_of_third_party_terms():
    footer = between(_record_page(record()), '<footer class="site-footer">', '</footer>')
    assert hrefs(footer)[:3] == [f"{cli.GITHUB_BLOB}/{name}" for name in
                                 ("LICENSE-DATA", "LICENSE-CODE", "LICENSE")]


def test_every_page_type_footer_states_the_licences_and_a_dated_version():
    files = render_site([record(curation_history=[{"timestamp": "2026-10-01T09:30:00Z"}]),
                         record(id="MetaCyc:PWY-LATER", label="Later",
                                curation_history=[{"timestamp": "2026-10-05T12:00:00Z"}])])
    for name, page in files.items():
        if not name.endswith(".html"):
            continue
        footer = between(page, '<footer class="site-footer">', "</footer>")
        licences = [f"{cli.GITHUB_BLOB}/{licence}"
                    for licence in ("LICENSE-DATA", "LICENSE-CODE", "LICENSE")]
        assert hrefs(footer)[:3] == licences, name
        assert "Project data:" in footer and "CC BY 4.0" in footer and "BSD-3-Clause" in footer
        assert "Third-party source material keeps its own terms" in footer
        if name.startswith("records/"):
            # A record page states its own record's date, never the corpus's.
            assert "Corpus as of" not in footer and "pathway record" not in footer, name
        else:
            assert "Corpus as of 2026-10-05 12:00 UTC · 2 pathway records" in footer, name
    test_page = between(files["records/MetaCyc_PWY-TEST.html"], '<footer class="site-footer">',
                        "</footer>")
    assert "Record as of 2026-10-01 09:30 UTC" in test_page


def test_a_record_page_does_not_change_when_another_record_does():
    """A corpus-wide date or count in record footers rewrote every record page on
    each curation commit, so concurrent record PRs conflicted on all of them."""
    stable = record(id="MetaCyc:PWY-A", label="A",
                    curation_history=[{"timestamp": "2026-10-01T09:30:00Z"}])

    def site(moving_date: str, extra: bool = False) -> dict[str, str]:
        moving = record(id="MetaCyc:PWY-B", label="B",
                        curation_history=[{"timestamp": moving_date}])
        added = [record(id="MetaCyc:PWY-C", label="C")] if extra else []
        return render_site([stable, moving, *added])

    before = site("2026-10-02T00:00:00Z")
    curated = site("2026-10-20T00:00:00Z")
    grown = site("2026-10-02T00:00:00Z", extra=True)
    page = "records/MetaCyc_PWY-A.html"
    assert curated[page] == before[page], "another record's curation rewrote this page"
    assert grown[page] == before[page], "adding a record rewrote this page"
    assert curated["records/MetaCyc_PWY-B.html"] != before["records/MetaCyc_PWY-B.html"]
    assert curated["index.html"] != before["index.html"], "aggregate pages keep the corpus date"


def test_the_corpus_date_comes_from_recorded_curation_never_the_clock():
    records = [record(curation_history=[{"timestamp": "2026-10-12T19:55:52.877350+00:00"},
                                        {"timestamp": "2026-10-05T06:05:08Z"}])]
    sessions = [[{"session": {"timestamp": "2026-10-25T16:45:00Z"}},
                 {"session": {"timestamp": "not a time"}}]]
    assert corpus_as_of(records, sessions) == "2026-10-25 16:45 UTC"
    assert corpus_as_of(records, []) == "2026-10-12 19:55 UTC"
    assert corpus_as_of([record()], []) == ""
    assert corpus_as_of([record(curation_history=[{"timestamp": "2026-10-12T21:00:00-05:00"}])],
                        []) == "2026-10-13 02:00 UTC"


def test_schema_page_documents_every_class_slot_and_enum():
    schema = yaml.safe_load((ROOT / "src/pathwaymech/schema/pathwaymech.yaml").read_text())
    page = render_site([record()])["schema.html"]
    for name, element in schema["classes"].items():
        section = between(page, f'<section class="schema-class" id="class-{name}"', "</section>")
        for slot in (element.get("attributes") or {}):
            assert f'<tr id="class-{name}-{slot}">' in section, (name, slot)
    for name, enum in schema["enums"].items():
        section = between(page, f'<section class="schema-enum" id="enum-{name}"', "</section>")
        for value in enum["permissible_values"]:
            assert f"<dt><code>{value}</code>" in section, (name, value)
    targets = set(re.findall(r'id="([^"]+)"', page))
    assert {link[1:] for link in hrefs(page) if link.startswith("#")} <= targets
    taxa = between(page, '<tr id="class-PathwayRecord-taxa">', "</tr>")
    assert hrefs(taxa) == ["#class-NamedNode"]
    assert "<td>Required, multivalued</td>" in taxa
    history = between(page, '<tr id="class-PathwayRecord-curation_history">', "</tr>")
    assert hrefs(history) == ["#class-CurationEvent"]
    assert "<td>Optional, multivalued</td>" in history


def test_schema_evidence_choice_and_locator_are_explicit():
    section = between(cli._schema_page(), 'id="class-EvidenceItem"', "</section>")
    intro = re.sub(r"<[^>]+>", "", section.split("<table>")[0])
    assert "Supply either a quote or a source_assertion, never both." in intro
    assert "A source_assertion also requires a source_locator." in intro
    for slot in ("quote", "source_assertion"):
        row = between(section, f'<tr id="class-EvidenceItem-{slot}">', "</tr>")
        assert "<td>Exactly one of the two</td>" in row
    locator = between(section, '<tr id="class-EvidenceItem-source_locator">', "</tr>")
    assert "Required with <code>source_assertion</code>" in locator


def test_schema_prose_keeps_format_examples_as_text(tmp_path):
    """Schema descriptions give identifier formats, not citations to follow."""
    schema = tmp_path / "fixture.yaml"
    schema.write_text("""\
id: https://example.org/fixture
name: fixture
prefixes:
  linkml: https://w3id.org/linkml/
default_range: string
imports:
  - linkml:types
classes:
  Thing:
    description: A thing, cited as DOI:10.1000/xyz.
    attributes:
      reference:
        description: A citation such as PMID:12345678 or https://example.org/x.
enums:
  Kind:
    description: As in PMC1234567.
    permissible_values:
      one:
        description: From doi:10.1000/abc.
""")
    page = cli._schema_page(schema_path=schema)
    main = between(page, "<main", "</main>")
    for example in ("DOI:10.1000/xyz", "PMID:12345678", "https://example.org/x",
                    "PMC1234567", "doi:10.1000/abc"):
        assert example in main
    citations = ("https://pubmed.ncbi.nlm.nih.gov/", "https://doi.org/",
                 "https://pmc.ncbi.nlm.nih.gov/", "https://example.org/")
    assert [link for link in hrefs(main) if link.startswith(citations)] == []


def test_the_schema_page_renders_the_same_bytes_twice():
    cli._schema_reference.cache_clear()
    first = cli._schema_page()
    cli._schema_reference.cache_clear()
    assert cli._schema_page() == first


def test_schema_navigation_respects_the_depth_of_the_page():
    for name, page in render_site([record()]).items():
        if name.endswith(".html"):
            link = "../schema.html" if name.startswith("records/") else "schema.html"
            assert link in hrefs(between(page, "<header>", "</header>"))


def test_the_not_found_page_works_at_any_address():
    """GitHub serves it at the missing address, at any depth: nothing may be relative."""
    page = cli._not_found_page()
    assert '<meta name="robots" content="noindex">' in page
    head = between(page, "<head>", "</head>")
    assert '<link rel="stylesheet" href="/PathwayMech/pages/style.css">' in head
    assert '<script src="/PathwayMech/pages/assets/theme.js"></script>' in head
    references = hrefs(page) + re.findall(r'(?:src|action)="([^"]+)"', page)
    assert [ref for ref in references
            if not ref.startswith(("/PathwayMech/", "https://", "#"))] == []
    assert re.search(r'action="([^"]+)"', page).group(1) == "/PathwayMech/pages/browse.html"
    main = between(page, "<main", "</main>")
    assert {"/PathwayMech/pages/browse.html", "/PathwayMech/pages/index.html"} <= set(hrefs(main))
    assert page.index('<a class="skip-link" href="#main-content">') < page.index("<main")
    footer = between(page, '<footer class="site-footer">', "</footer>")
    assert f"{cli.GITHUB_BLOB}/LICENSE-CODE" in hrefs(footer)
    # No corpus date or record count, so a curation change never rewrites it.
    assert "Corpus as of" not in page
    assert not re.search(r"[0-9] pathway record", page)


def _two_record_site(tmp_path: Path) -> Path:
    for path in sorted((ROOT / "data" / "pathways").glob("*.yaml"))[:2]:
        target = tmp_path / "data" / "pathways" / path.name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(path, target)
    (tmp_path / "pages").mkdir()
    (tmp_path / "pages" / "style.css").write_text("body {}\n")
    (tmp_path / "pages" / ".nojekyll").write_text("\n")
    return tmp_path


def test_the_render_writes_the_root_not_found_page_and_the_check_guards_it(tmp_path, capsys):
    site = _two_record_site(tmp_path)
    assert cli.render_pages_main([], root=site) == 0
    assert (site / "404.html").read_text() == cli._not_found_page()
    assert not (site / "pages" / "404.html").exists()
    assert cli.render_pages_main(["--check"], root=site) == 0
    (site / "404.html").write_text("stale")
    assert cli.render_pages_main(["--check"], root=site) == 1
    assert "404.html: not what the renderer writes" in capsys.readouterr().err
    (site / "404.html").unlink()
    assert cli.render_pages_main(["--check"], root=site) == 1


def test_a_map_link_to_a_page_no_record_renders_fails_the_render(monkeypatch):
    real = cli._load_or_fallback_corpus_map

    def stale(records, root):
        payload = real(records, root)
        payload["points"] = [{"id": "missing", "url": "records/not-a-record.html"}]
        return payload

    monkeypatch.setattr(cli, "_load_or_fallback_corpus_map", stale)
    with pytest.raises(cli.SiteError, match="records/not-a-record.html"):
        render_site([record()])


def test_the_narrow_layout_keeps_a_wide_table_inside_its_scrolling_region():
    """At 390 px a bare `1fr` column grew to fit the open protein table, so the
    page scrolled sideways and the table's own region never did."""
    css = (ROOT / "pages/style.css").read_text()
    narrow = between(css, "@media (max-width: 860px) {", "\n}\n")
    rule = between(narrow, ".browse-layout {", "}")
    assert "grid-template-columns: minmax(0, 1fr);" in rule


def test_readable_identifiers_keep_whole_words_when_linked():
    css = (ROOT / "pages/style.css").read_text()
    selectors = ('main code a[href]', 'main a[href]:has(> code)', 'main a[href^="https://doi.org/"]')
    for selector in selectors:
        assert "overflow-wrap: normal" in between(css, selector, "}")


def test_missing_source_addresses_remain_readable_and_keep_a_working_alternate():
    missing_doi = "10.1021/ja101721e.s001"
    missing = f"https://doi.org/{missing_doi}"
    available = "https://doi.org/10.1021/ja061413o.s001"
    archive = "https://example.org/saved-supplement"
    retired = "https://biocyc.org/META/NEW-IMAGE?type=OBJECT&object=WATER"
    original = record(
        description=f"See DOI:{missing_doi}, {missing} and {available}.",
        references=[{"id": f"DOI:{missing_doi}", "url": archive},
                    {"id": "Unknown:source", "url": retired}],
    )
    page = _record_page(original)
    assert missing not in hrefs(page) and retired not in hrefs(page)
    assert available in hrefs(page) and archive in hrefs(page)
    assert f"See DOI:{missing_doi}, {missing} and " in page
    assert "Recorded source (unavailable)" in page
    assert original.references[1]["url"] == retired


def test_biocyc_landing_and_prose_keep_the_literal_plus_in_the_query():
    url = "https://pathway.yeastgenome.org/getxml?id=META:MG+2&detail=full"
    corrected = url.replace("MG+2", "MG%2B2")
    page = _record_page(record(description=url, references=[{"id": "MetaCyc:MG+2", "url": url}]))
    assert hrefs(page).count(corrected) == 2
    assert url not in hrefs(page)
