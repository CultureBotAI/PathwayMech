"""German NBN citations stay reference-only through validation and export."""

import csv
import importlib
import io
import json

import pytest
import yaml
from lxml import html
from test_handle_references import ROOT, set_reference

from pathwaymech.cli import _record_page
from pathwaymech.identifiers import _load_authority, _load_policy
from pathwaymech.kgx import render_kgx
from pathwaymech.schema import ALLOWED_CURIE_PREFIXES, ValidationError, validate_record
from pathwaymech.strict import TARGET_CLASS

pytest_plugins = ["test_handle_references"]

NBN = "urn:nbn:de:bvb:91-diss20060602-1315354911"
URL = "https://nbn-resolving.org/" + NBN


@pytest.mark.parametrize("identifier", [
    NBN, "urn:nbn:de:1111-20091210269", "urn:nbn:de:gbv:089-3321752945",
])
def test_supported_nbn_ids_are_declared_references(record, checker, identifier):
    set_reference(record, identifier)
    validate_record(record)
    assert not checker.validate(record, TARGET_CLASS).results


@pytest.mark.parametrize("identifier", [
    "urn:", "urn:nbn:de:", "urn:nbn:de:bvb:91-", "urn:nbn:de:bvb:91-x",
    "urn:nbn:de:bvb:91-12x", "urn:nbn:de::91-123", "urn:nbn:de:bvb:-123",
    "urn:nbn:de:bvb:91-12 3", "urn:nbn:de:bvb:91-12\t3", NBN + "\n",
    NBN + "?x", NBN + "#page=53", NBN + "/fragment/page=53", NBN + "/extra",
    "urn:nbn:de:bvb:91-é3", "urn:nbn:de:bvb:91-%323", "urn:nbn:de:bvb:91-_23",
    "urn:nbn:de:BVB:91-123", "URN:NBN:DE:bvb:91-123", "urn:nbn:ch:bel-9039",
    "urn:isbn:9781234567897", URL,
])
def test_malformed_or_out_of_profile_nbn_ids_fail_both(record, checker, identifier):
    set_reference(record, identifier)
    with pytest.raises(ValidationError):
        validate_record(record)
    assert checker.validate(record, TARGET_CLASS).results


def test_undeclared_nbn_evidence_is_rejected(record):
    record["mechanistic_edges"][0]["evidence"][0]["reference_id"] = NBN
    with pytest.raises(ValidationError, match="reference"):
        validate_record(record)


@pytest.mark.parametrize("collection", [None, "taxa", "participants", "reactions"])
def test_nbn_is_not_a_biological_identifier(record, checker, collection):
    assert "urn" not in ALLOWED_CURIE_PREFIXES
    if collection is None:
        record["id"] = NBN
    else:
        record[collection].append({"id": NBN, "label": "Invalid biological identifier"})
    with pytest.raises(ValidationError, match="prefix"):
        validate_record(record)
    assert checker.validate(record, TARGET_CLASS).results


@pytest.mark.parametrize("endpoint", ["subject", "object"])
def test_declared_nbn_reference_is_not_an_edge_endpoint(record, endpoint):
    set_reference(record, NBN)
    record["mechanistic_edges"][0][endpoint] = NBN
    with pytest.raises(ValidationError, match="does not resolve locally"):
        validate_record(record)


@pytest.mark.parametrize("name", ["sources.json", "ontology.json"])
def test_authorities_cannot_issue_nbn_biological_terms(tmp_path, name):
    path = tmp_path / name
    path.write_text(json.dumps({
        "version": 1,
        "sources": {"fixture": {
            "url": URL, "version": "fixture", "license": "fixture", "sha256": "a" * 64,
        }},
        "terms": {NBN: {"label": "fixture", "synonyms": [], "source": "fixture"}},
    }))
    with pytest.raises(ValueError, match="invalid authority identifier"):
        _load_authority(path)


def test_authority_policy_cannot_configure_urn_namespace(tmp_path):
    path = tmp_path / "policy.yaml"
    path.write_text(yaml.safe_dump({
        "version": 1, "namespaces": {"urn": {"snapshot": "sources.json", "policy": "exact"}},
        "contextual_labels": [],
    }))
    with pytest.raises(ValueError, match="unknown configured namespace: urn"):
        _load_policy(path, tmp_path)


def test_nbn_citations_are_not_collected_as_authority_terms(record, tmp_path, monkeypatch):
    set_reference(record, NBN)
    monkeypatch.syspath_prepend(str(ROOT / "scripts"))
    source = importlib.import_module("build_source_identifier_snapshot")
    ontology = importlib.import_module("build_ontology_identifier_snapshot")
    (tmp_path / "record.yaml").write_text(yaml.safe_dump(record))
    assert source.corpus_ids(tmp_path) == {
        "MetaCyc:TEST-HANDLE", "NCBITaxon:562", "CHEBI:15377", "RHEA:16109",
    }
    assert ontology.walk_identifiers(record, {"CHEBI", "GO", "NCBITaxon", "RHEA"}) == {
        "NCBITaxon:562", "CHEBI:15377", "RHEA:16109",
    }


def test_nbn_metadata_survives_render_and_export_without_a_graph_node(record):
    set_reference(record, NBN)
    record["references"][0]["url"] = URL
    checked = validate_record(record)
    page = html.fromstring(_record_page(checked))
    assert page.xpath("//a[@href=$url]", url=URL)
    assert NBN in page.text_content()
    assert not page.xpath("//*[@data-node-id=$identifier]", identifier=NBN)
    exported = render_kgx([checked])
    nodes = list(csv.DictReader(io.StringIO(exported["nodes.tsv"]), delimiter="\t"))
    edges = list(csv.DictReader(io.StringIO(exported["edges.tsv"]), delimiter="\t"))
    assert NBN not in {node["id"] for node in nodes}
    assert len(edges) == 1
    assert json.loads(edges[0]["reference_metadata"]) == record["references"]
    assert json.loads(edges[0]["evidence"]) == record["mechanistic_edges"][0]["evidence"]
    assert edges[0]["source_records"] == NBN
