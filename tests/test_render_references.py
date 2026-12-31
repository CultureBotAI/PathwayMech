"""Display of source references on rendered pathway record pages."""

import html
from types import SimpleNamespace

import pytest

from pathwaymech.cli import _record_page


def reference_page(reference, edges=()):
    record = SimpleNamespace(label="Example", description="Example pathway",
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
    assert f'<a href="{html.escape(expected)}">{identifier}</a>' in page
    assert "(source version: original version)" in page
    assert reference == original
