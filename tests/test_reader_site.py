"""Reader-facing website contracts."""
import re
from dataclasses import replace
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

import pytest

import pathwaymech.cli as cli
from pathwaymech.cli import SITE_URL, _record_page, _reference_url, _term_url
from pathwaymech.schema import PathwayRecord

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
