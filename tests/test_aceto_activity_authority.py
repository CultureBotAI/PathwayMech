"""Issuing-original ownership and semantic boundaries for two EcoCyc activities."""

from __future__ import annotations

import base64
import copy
import gzip
import hashlib
import json
from pathlib import Path
from xml.etree import ElementTree as ET

import pytest
import yaml

from pathwaymech.biocyc_aceto_activity import (
    FIELD,
    aceto_activity_metadata,
    aceto_activity_term,
    validate_aceto_activity_assertions,
    validate_aceto_activity_metadata,
)
from pathwaymech.identifiers import _load_authority, identifier_errors
from scripts.build_source_identifier_snapshot import build_snapshot

FIXTURES = Path(__file__).parent / "fixtures/ecocyc_activity_authority"
ENTRIES = json.loads((FIXTURES / "manifest.json").read_text())


@pytest.mark.parametrize("prefix", [
    "https://ecocyc.org/gene?id=",
    "https://www.ecocyc.org/gene?id=",
    "https://bf2i-artsymbiocyc.insa-lyon.fr/getxml?ECOLI%3A",
])
def test_untyped_activity_request_without_selected_term(prefix):
    source = {"url": prefix + "ACETOACETYL-COA-TRANSFER-ENZRXN"}
    with pytest.raises(ValueError, match="typed owner"):
        validate_aceto_activity_assertions({"unselected": source}, [])


def stage(tmp_path, index):
    entry = copy.deepcopy(ENTRIES[index])
    raw = gzip.decompress((FIXTURES / (entry["path"] + ".gz")).read_bytes())
    assert hashlib.sha256(raw).hexdigest() == entry["sha256"]
    (tmp_path / entry["path"]).write_bytes(raw)
    return entry


def snapshot(meta):
    ident, term = aceto_activity_term(meta, "source")
    return {"version": 1, "sources": {"source": meta}, "terms": {ident: term}}


def consume(tmp_path, value):
    p = tmp_path / "authority.json"
    p.write_text(json.dumps(value))
    return _load_authority(p)


@pytest.mark.parametrize("index", [0, 1])
def test_complete_original_roundtrip(tmp_path, index):
    entry = stage(tmp_path, index)
    meta = aceto_activity_metadata(entry, tmp_path)
    raw = (tmp_path / entry["path"]).read_bytes()
    assert base64.b64decode(meta[FIELD]["original_base64"], validate=True) == raw
    assert len(meta[FIELD]["projection"]["slots"]) == len(ET.fromstring(raw)[1])
    assert consume(tmp_path, snapshot(meta)) == snapshot(meta)["terms"]


@pytest.mark.parametrize("index", [0, 1])
@pytest.mark.parametrize("mutation", ["label", "enzyme", "reaction", "namespace", "slot"])
def test_modified_original_cannot_be_admitted_by_resigning(tmp_path, index, mutation):
    entry = stage(tmp_path, index)
    root = ET.fromstring((tmp_path / entry["path"]).read_bytes())
    entity = root[1]
    if mutation == "label":
        entity.find("common-name").text = "invented label"
    elif mutation in {"enzyme", "reaction"}:
        entity.find(mutation)[0].set("frameid", "UNRELATED")
    elif mutation == "namespace":
        entity.set("orgid", "META")
    else:
        entity.remove(entity[-1])
    raw = ET.tostring(root)
    (tmp_path / entry["path"]).write_bytes(raw)
    entry["sha256"] = hashlib.sha256(raw).hexdigest()
    with pytest.raises(ValueError, match="pinned"):
        aceto_activity_metadata(entry, tmp_path)
    meta = aceto_activity_metadata(stage(tmp_path, index), tmp_path)
    meta["sha256"] = entry["sha256"]
    meta[FIELD]["original_base64"] = base64.b64encode(raw).decode("ascii")
    with pytest.raises(ValueError, match="pinned"):
        consume(tmp_path, snapshot_without_validation(meta))


def snapshot_without_validation(meta):
    ident = meta[FIELD]["id"]
    return {
        "version": 1,
        "sources": {"source": meta},
        "terms": {
            ident: {
                "label": meta[FIELD]["projection"]["label"],
                "synonyms": [],
                "source": "source",
                "entity_type": "native_aceto_activity",
                "label_kind": "canonical",
            }
        },
    }


@pytest.mark.parametrize(
    "field,value",
    [
        ("version", "22.5"),
        ("sha256", "0" * 64),
        ("kind", "metacyc-html"),
        ("url", "https://example.org/anything"),
    ],
)
def test_source_context_is_bound(tmp_path, field, value):
    entry = stage(tmp_path, 0)
    entry[field] = value
    with pytest.raises(ValueError):
        aceto_activity_metadata(entry, tmp_path)
    meta = aceto_activity_metadata(stage(tmp_path, 0), tmp_path)
    meta[field] = value
    with pytest.raises(ValueError):
        validate_aceto_activity_metadata(meta)


@pytest.mark.parametrize("field", ["label", "synonyms", "enzyme", "reaction", "slots"])
def test_projection_is_replayed(tmp_path, field):
    meta = aceto_activity_metadata(stage(tmp_path, 0), tmp_path)
    meta[FIELD]["projection"][field] = [] if field in {"synonyms", "slots"} else "FORGED"
    with pytest.raises(ValueError, match="projection"):
        validate_aceto_activity_metadata(meta)


@pytest.mark.parametrize(
    "field,value",
    [
        ("label", "different name"),
        ("synonyms", ["invented alias"]),
        ("entity_type", "protein"),
        ("label_kind", "source_context"),
    ],
)
def test_serialized_term_cannot_change_type_or_label(tmp_path, field, value):
    value_snapshot = snapshot(aceto_activity_metadata(stage(tmp_path, 0), tmp_path))
    next(iter(value_snapshot["terms"].values()))[field] = value
    with pytest.raises(ValueError):
        consume(tmp_path, value_snapshot)


@pytest.mark.parametrize("unselected", [False, True])
def test_downgrade_rejected_even_without_selected_terms(tmp_path, unselected):
    value = snapshot(aceto_activity_metadata(stage(tmp_path, 0), tmp_path))
    del value["sources"]["source"][FIELD]
    del value["sources"]["source"]["kind"]
    if unselected:
        value["terms"] = {}
    with pytest.raises(ValueError, match="typed owner"):
        consume(tmp_path, value)


def test_other_activity_cannot_own_claim(tmp_path):
    value = snapshot(aceto_activity_metadata(stage(tmp_path, 0), tmp_path))
    value["sources"]["source"] = aceto_activity_metadata(stage(tmp_path, 1), tmp_path)
    with pytest.raises(ValueError):
        consume(tmp_path, value)


def test_normal_producer_builds_two_verified_activities(tmp_path):
    entries = [stage(tmp_path, i) for i in [0, 1]]
    manifest = tmp_path / "manifest.json"
    manifest.write_text(json.dumps(entries))
    records = tmp_path / "records"
    records.mkdir()
    (records / "selection.yaml").write_text(
        yaml.safe_dump(
            {
                "id": "EcoCyc:" + entries[0]["path"][:-4],
                "participants": [{"id": "EcoCyc:" + e["path"][:-4]} for e in entries],
            }
        )
    )
    value = build_snapshot(manifest, records, tmp_path)
    assert len(value["terms"]) == len(value["sources"]) == 2
    assert consume(tmp_path, value) == value["terms"]


@pytest.mark.parametrize("mutation", ["valid", "category", "section", "label"])
def test_record_role_and_label_cannot_be_waived(tmp_path, mutation):
    value = snapshot(aceto_activity_metadata(stage(tmp_path, 0), tmp_path))
    ident, term = next(iter(value["terms"].items()))
    value["sources"]["anchor"] = {
        "url": "https://example.org/anchor",
        "version": "1",
        "sha256": "a" * 64,
        "license": "test",
    }
    value["terms"]["GO:0000001"] = {"label": "test pathway", "synonyms": [], "source": "anchor"}
    (tmp_path / "authority.json").write_text(json.dumps(value))
    (tmp_path / "conf").mkdir()
    (tmp_path / "conf/identifier_policy.yaml").write_text(
        yaml.safe_dump(
            {
                "version": 1,
                "namespaces": {
                    n: {"snapshot": "authority.json", "policy": "canonical_or_synonym"}
                    for n in ["GO", "EcoCyc"]
                },
                "contextual_labels": [
                    {
                        "namespace": "EcoCyc",
                        "sections": ["participants", "reactions"],
                        "record_prefixes": ["GO"],
                        "reason": "broad rule test",
                    }
                ],
            }
        )
    )
    node = {"id": ident, "label": term["label"], "category": "molecular_activity"}
    record = {
        "id": "GO:0000001",
        "label": "test pathway",
        "participants": [node],
        "taxa": [],
        "reactions": [],
    }
    if mutation == "category":
        node["category"] = "protein"
    elif mutation == "section":
        record["participants"] = []
        record["reactions"] = [node]
    elif mutation == "label":
        node["label"] = "test protein"
    path = tmp_path / "data/pathways/record.yaml"
    path.parent.mkdir(parents=True)
    path.write_text(yaml.safe_dump(record))
    errors = identifier_errors(tmp_path)
    if mutation == "valid":
        assert errors == []
    else:
        assert any(
            ("LABEL_MISMATCH" if mutation == "label" else "ENTITY_TYPE_MISMATCH") in e
            for e in errors
        )


@pytest.mark.parametrize(
    "request_url",
    [
        "https://bf2i-artsymbiocyc.insa-lyon.fr/getxml?ECOLI:ACETOACETYL-COA-TRANSFER-ENZRXN",
        "https://bf2i-artsymbiocyc.insa-lyon.fr/getxml?id=META:ACETOACETYL-COA-TRANSFER-ENZRXN",
        "https://bf2i-artsymbiocyc.insa-lyon.fr/getxml?id=ECOLI:ACETOACETYL-COA-TRANSFER-ENZRXN&detail=full",
    ],
)
def test_exact_acquired_request_is_preserved(tmp_path, request_url):
    entry = stage(tmp_path, 0)
    entry["url"] = request_url
    with pytest.raises(ValueError, match="request"):
        aceto_activity_metadata(entry, tmp_path)


@pytest.mark.parametrize("kind", ["metacyc-html", "ecocyc-protein-xml"])
@pytest.mark.parametrize("selected", [False, True])
def test_producer_rejects_request_downgrade_before_selection(tmp_path, kind, selected):
    entry = stage(tmp_path, 0)
    entry["kind"] = kind
    manifest = tmp_path / "manifest.json"
    manifest.write_text(json.dumps([entry]))
    records = tmp_path / "records"
    records.mkdir()
    identifier = "EcoCyc:ACETOACETYL-COA-TRANSFER-ENZRXN" if selected else "GO:0000001"
    (records / "selection.yaml").write_text(yaml.safe_dump({"id": identifier}))
    with pytest.raises(ValueError, match="typed owner"):
        build_snapshot(manifest, records, tmp_path)
