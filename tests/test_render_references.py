"""Display of source references on rendered pathway record pages."""

import html
from types import SimpleNamespace

import pytest
from lxml.html import fromstring

from pathwaymech.cli import _record_page


def reference_page(reference, edges=()):
    record = SimpleNamespace(id="GO:0000001", label="Example", description="Example pathway",
                             participants=[{"id": "A"}, {"id": "B"}],
                             mechanistic_edges=edges, references=[reference])
    return _record_page(record)


_GO_ARCHIVE = "http://purl.obolibrary.org/obo/go/releases/2026-07-26/extensions/go-plus.ofn"
_ECOCYC_IRON_URL = "https://bf2i-artsymbiocyc.insa-lyon.fr/getxml?id=ECOLI:FE"


@pytest.mark.parametrize(("identifier", "url", "expected"), [
    ("PathBank:SMP0002099", "https://pathbank.org/pathways/SMP0002099",
     "https://pathbank.org/view/SMP0002099"),
    ("PathBank:SMP0002104", "https://pathbank.org/pathways/SMP0002104",
     "https://pathbank.org/view/SMP0002104"),
    ("GO:0016020", _GO_ARCHIVE, "https://www.ebi.ac.uk/QuickGO/term/GO:0016020"),
    ("EcoCyc:FE+2", _ECOCYC_IRON_URL + "+2", _ECOCYC_IRON_URL + "%2B2"),
    ("EcoCyc:FE+2", _ECOCYC_IRON_URL + "%2B2", _ECOCYC_IRON_URL + "%2B2"),
    ("GO:0016020", "https://example.org/snapshot", "https://example.org/snapshot"),
    ("Other:1", _GO_ARCHIVE, _GO_ARCHIVE),
    ("PathBank:SMP0002099", "https://pathbank.org/pathways/SMP0002104",
     "https://pathbank.org/pathways/SMP0002104"),
    ("PMID:123", None, "https://pubmed.ncbi.nlm.nih.gov/123/"),
])
def test_reference_link_resolves_the_cited_identity(identifier, url, expected):
    reference = {"id": identifier, "source_version": "original version"}
    if url:
        reference["url"] = url
    original = dict(reference)
    page = reference_page(reference)
    references = fromstring(page).xpath('//li[@id="reference-1"]')[0]
    links = {link.text: link.get("href") for link in references.iter("a")}
    assert expected in (links[identifier], links.get("retrieved source"))
    assert "(source version: original version)" in page
    assert reference == original


def test_source_words_in_urls_and_identifiers_keep_their_spelling():
    version = ("source https://example.org/MetaCyc22.5; Archive:x/PGDB27.0; "
               "Rhea25152; RHEA17739; ChEBI58671")
    reference = {"id": "PMID:123", "source_version": version}
    assert version in fromstring(reference_page(reference)).text_content()


def test_joined_doi_label_preserves_entire_identifier():
    doi = "10.1234/foo/PGDB27.0/MetaCyc22.5"
    version = f"DOI{doi}; compared to {doi}; retrieved2026-10-12"
    reference = {"id": "PMID:123", "source_version": version}
    expected = f"DOI {doi}; compared to {doi}; retrieved 2026-10-12"
    assert expected in fromstring(reference_page(reference)).text_content()
    assert reference["source_version"] == version


def test_source_words_are_spaced_without_editing_verbatim_evidence_or_ids():
    raw = ("PGDB27.0; retrieved2026-10-12; UniProt2026_03; released2026-09-02; "
           "Rhea142, Rhea139; Pathway Tools/MetaCyc22.5; ChEBI255; release142; "
           "Last-Modified2019-08-16; Tools27.0 inspected2026-10-12; HTTP403; "
           "DOI10.1128/example; MG1655")
    expected = ("PGDB 27.0; retrieved 2026-10-12; UniProt 2026_03; released 2026-09-02; "
                "Rhea 142, Rhea 139; Pathway Tools/MetaCyc 22.5; ChEBI 255; release 142; "
                "Last-Modified 2019-08-16; Tools 27.0 inspected 2026-10-12; "
                "HTTP 403; DOI 10.1128/example; MG1655")
    reference = {"id": "RHEA:27378", "title": "Rhea142 reaction RHEA:27378",
                 "source_version": raw}
    evidence = [{"reference_id": "RHEA:27378", "source_assertion": "MG1655 taxon511145"},
                {"reference_id": "RHEA:27378", "quote": "MG1655 taxon511145"}]
    qualifier = {"endpoint": "subject", "kind": "example", "description": "Scoped example",
                 "evidence": [{"reference_id": "RHEA:27378", "source_assertion": "has taxon99287"}]}
    edges = [{"subject": "A", "predicate": "precedes", "object": "B", "evidence": evidence,
              "endpoint_qualifiers": [qualifier]}]
    page = reference_page(reference, edges)
    assert expected in fromstring(page).text_content()
    assert "Rhea 142 reaction RHEA:27378" in page
    assert "MG1655 taxon 511145</p>" in page
    qualifier_labels = fromstring(page).xpath('//*[@data-qualified="true"]/@aria-label')
    assert any("has taxon 99287" in label for label in qualifier_labels)
    assert "has taxon99287" not in page
    assert "MG1655 taxon511145" in page
    assert reference["source_version"] == raw
    assert evidence[0]["source_assertion"] == "MG1655 taxon511145"


def test_uniprot_audit_prose_retains_all_fields_and_surrounding_text():
    raw = ('Original UniProt JSON; entryAudit {"entryVersion": 84, '
           '"firstPublicDate": "2011-11-16", "lastAnnotationUpdateDate": "2026-09-02", '
           '"lastSequenceUpdateDate": "2019-09-04", "sequenceVersion": 1}; reviewed <later>')
    reference = {"id": "UniProtKB:G3XCX1", "source_version": raw}
    page = reference_page(reference)
    assert ("Original UniProt JSON; entry version 84, sequence version 1, "
            "first public 2011-11-16, last annotation update 2026-09-02, "
            "last sequence update 2019-09-04; reviewed &lt;later&gt;") in page
    assert "entryAudit" not in page
    assert reference["source_version"] == raw


@pytest.mark.parametrize("raw", [
    'entryAudit {"extra": [1, 2], "entryVersion": 84}',
    'entryAudit {"entryVersion": 84',
])
def test_unrecognized_uniprot_audit_text_is_preserved(raw):
    page = reference_page({"id": "UniProtKB:G3XCX1", "source_version": raw})
    assert html.escape(raw) in page
