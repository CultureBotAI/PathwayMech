"""The closed LinkML schema describes every record, and each rule in it bites.

A schema that accepts the corpus proves nothing until a record breaking each
rule is shown to be rejected; the cases below each change exactly one thing.
"""

from __future__ import annotations

import copy
import importlib.util
import json
import re
from pathlib import Path

import pytest
import yaml
from linkml_runtime.utils.schemaview import SchemaView

import pathwaymech.cli as cli
from pathwaymech.schema import (
    ALLOWED_CURIE_PREFIXES,
    ALLOWED_EDGE_PREDICATES,
    ValidationError,
    validate_record,
)
from pathwaymech.strict import SCHEMA_PATH, TARGET_CLASS, strict_errors, validator

ROOT = Path(__file__).resolve().parents[1]
RECORDS = sorted((ROOT / "data" / "pathways").rglob("*.yaml"))


@pytest.fixture(scope="module")
def checker():
    return validator()


@pytest.fixture(scope="module")
def record() -> dict:
    fixture = yaml.safe_load(RECORDS[0].read_text(encoding="utf-8"))
    evidence = fixture["mechanistic_edges"][0]["evidence"][0]
    fixture["mechanistic_edges"][0]["evidence"] = [{
        "reference_id": evidence["reference_id"], "quote": "Verbatim quotation fixture.",
    }]
    return fixture


def test_every_record_validates_in_closed_mode() -> None:
    assert strict_errors(RECORDS, ROOT) == []


def _edge(r: dict) -> dict:
    return r["mechanistic_edges"][0]


def test_python_edge_knowledge_level(record):
    raw = copy.deepcopy(record)
    _edge(raw).pop("knowledge_level", None)
    validate_record(raw)
    for level in ("knowledge_assertion", "prediction"):
        _edge(raw)["knowledge_level"] = level
        validate_record(raw)
    for invalid in (None, "uncertain"):
        _edge(raw)["knowledge_level"] = invalid
        with pytest.raises(ValidationError, match="knowledge_level"):
            validate_record(raw)


def _evidence(r: dict) -> dict:
    return _edge(r)["evidence"][0]


CASES = {
    "an undeclared record key": lambda r: r.__setitem__("notes", "x"),
    "an undeclared node key": lambda r: r["participants"][0].__setitem__("role", "x"),
    "an undeclared gene cluster key": lambda r: _gene_cluster(r).__setitem__("role", "x"),
    "an undeclared cluster gene key": lambda r: _cluster_gene(r).__setitem__("role", "x"),
    "an undeclared genomic locus key": lambda r: _genomic_locus(r).__setitem__("role", "x"),
    "an undeclared source mapping key": lambda r: _source_mapping(r).__setitem__(
        "role", "x"
    ),
    "an undeclared edge key": lambda r: _edge(r).__setitem__("weight", 1),
    "an invalid edge knowledge level": lambda r: _edge(r).__setitem__(
        "knowledge_level", "uncertain"
    ),
    "an undeclared evidence key": lambda r: _evidence(r).__setitem__("page", 3),
    "a predicate outside the enum": lambda r: _edge(r).__setitem__("predicate", "causes"),
    "a node CURIE with an unknown prefix": lambda r: r["participants"][0].__setitem__(
        "id", "FOO:1"
    ),
    "a record id that is not a CURIE": lambda r: r.__setitem__("id", "nocolon"),
    "a gene cluster outside MIBiG": lambda r: _gene_cluster(r).__setitem__("id", "RHEA:1"),
    "a reference with neither title nor citation": lambda r: r["references"].__setitem__(
        0, {"id": r["references"][0]["id"]}
    ),
    "a quote longer than 400 characters": lambda r: _evidence(r).__setitem__("quote", "x" * 401),
    "a blank quote": lambda r: _evidence(r).__setitem__("quote", "   "),
    "an edge with no evidence": lambda r: _edge(r).__setitem__("evidence", []),
    "a missing required field": lambda r: r.pop("pathway_type"),
    "a blank label": lambda r: r.__setitem__("label", "  "),
}


@pytest.mark.parametrize("case", CASES, ids=list(CASES))
def test_a_record_breaking_one_rule_is_rejected(checker, record, case) -> None:
    broken = copy.deepcopy(record)
    CASES[case](broken)
    assert checker.validate(broken, TARGET_CLASS).results, f"{case} was accepted"


def test_the_quote_limit_is_400_characters_not_fewer(checker, record) -> None:
    edited = copy.deepcopy(record)
    _evidence(edited)["quote"] = "a\n" + "b" * 398
    assert not checker.validate(edited, TARGET_CLASS).results


def test_the_schema_and_the_python_validator_name_the_same_predicates() -> None:
    enum = SchemaView(str(SCHEMA_PATH)).get_enum("EdgePredicateEnum")
    assert set(enum.permissible_values) == ALLOWED_EDGE_PREDICATES


def test_the_schema_documents_consumes_and_produces_direction() -> None:
    enum = SchemaView(str(SCHEMA_PATH)).get_enum("EdgePredicateEnum")

    assert (
        enum.permissible_values["consumes"].description
        == "The subject participant is consumed by the object reaction or pathway."
    )
    assert (
        enum.permissible_values["produces"].description
        == "The subject reaction or pathway produces the object participant."
    )


def test_schema_and_python_validator_allow_the_same_biological_prefixes() -> None:
    view = SchemaView(str(SCHEMA_PATH))
    patterns = {
        view.induced_slot("id", name).pattern
        for name in ("PathwayRecord", "NamedNode")
    }
    assert len(patterns) == 1
    allowed = re.match(r"\^\(([^)]*)\):", patterns.pop()).group(1).split("|")
    assert {prefix.replace(r"\.", ".") for prefix in allowed} == ALLOWED_CURIE_PREFIXES


def test_the_schema_directory_does_not_shadow_the_schema_module() -> None:
    """src/pathwaymech/schema/ holds YAML beside the module schema.py. Adding an
    __init__.py there would make the directory win the import and silently
    hide the Python validator."""
    assert not (SCHEMA_PATH.parent / "__init__.py").exists()
    spec = importlib.util.find_spec("pathwaymech.schema")
    assert spec is not None and spec.origin and spec.origin.endswith("schema.py")


def test_the_quality_gate_runs_strict_validation(monkeypatch) -> None:
    """`just validate` and CI run the gate; a strict failure must fail it."""
    monkeypatch.setattr(cli, "_validate_strict_gate", lambda: 1)
    assert cli.run_qc_main() == 1


def test_the_command_names_the_failing_record(tmp_path, capsys, record) -> None:
    (tmp_path / "data" / "pathways").mkdir(parents=True)
    broken = copy.deepcopy(record)
    broken["notes"] = "x"
    path = tmp_path / "data" / "pathways" / "broken.yaml"
    path.write_text(yaml.safe_dump(broken), encoding="utf-8")
    assert cli.validate_strict_main([], root=tmp_path) == 1
    assert "data/pathways/broken.yaml: Additional properties" in capsys.readouterr().err


# --------------------------------------------------------------------------
# Every rule the schema declares, driven from the schema itself (#195)
# --------------------------------------------------------------------------

# A valid event, for the class no committed record uses yet.
_CURATION_EVENT = {
    "timestamp": "2026-09-28T00:00:00Z",
    "curator": "pathwaymech-tests",
    "action": "EDITED",
}

# Where one instance of each class sits in a record, to break it there.
_GENE_CLUSTER = {
    "id": "MIBiG:BGC0000001",
    "label": "mini metabolite biosynthetic gene cluster",
    "products": ["mini metabolite"],
    "biosynthetic_classes": ["RiPP"],
    "genes": [{"id": "gene-a", "label": "gene A"}],
    "loci": [{"accession": "ABCD01000001.1", "start": 10, "end": 80}],
}
_SOURCE_MAPPING = {
    "subject_id": "UniProt:P12345",
    "subject_label": "Mini enzyme",
    "predicate_id": "skos:exactMatch",
    "object_id": "UniProtKB:P12345",
    "object_label": "Mini enzyme",
    "mapping_justification": "semapv:UnspecifiedMatching",
    "confidence": "1.0",
    "source_pathway_id": "Reactome:R-TEST-12345",
    "source_element_id": "mini_enzyme",
}


def _gene_cluster(r: dict) -> dict:
    r["gene_clusters"] = [copy.deepcopy(_GENE_CLUSTER)]
    return r["gene_clusters"][0]


def _cluster_gene(r: dict) -> dict:
    return _gene_cluster(r)["genes"][0]


def _genomic_locus(r: dict) -> dict:
    return _gene_cluster(r)["loci"][0]


def _source_mapping(r: dict) -> dict:
    r["source_mappings"] = [dict(_SOURCE_MAPPING)]
    return r["source_mappings"][0]


def _endpoint_qualifier(r: dict) -> dict:
    r["mechanistic_edges"][0]["endpoint_qualifiers"] = [{
        "endpoint": "subject", "kind": "experimental_construct",
        "description": "Synthetic schema fixture for a tagged protein.",
        "evidence": [{"reference_id": r["references"][0]["id"],
                      "quote": "Synthetic schema fixture evidence."}],
    }]
    return r["mechanistic_edges"][0]["endpoint_qualifiers"][0]


def _reaction_mechanism(r: dict) -> dict:
    r.clear()
    r.update(json.loads((ROOT / "tests/fixtures/reaction_mechanism.json").read_text()))
    m = r["reaction_mechanisms"][0]
    evidence = [{"reference_id": "DOI:fixture", "quote": "Synthetic evidence."}]
    m["relation_to_source"] = "alternative_interpretation"
    m["edges"][0]["subject"] = {"node_id": "CHEBI:4"}
    m["steps"][0]["hypotheses"] = [{
        "description": "Unobserved state", "status": "proposed", "evidence": evidence,
    }]
    m["source_conflicts"] = [{
        "source_participant_id": "CHEBI:1", "interpreted_participant_id": "CHEBI:4",
        "side": "inputs", "coefficient": 1, "kind": "stereo", "status": "unresolved",
        "rationale": "Unresolved synthetic isomer conflict", "evidence": evidence,
    }]
    m["source_equation"]["outputs"][0]["coefficient"] = 2
    m["source_quantity_changes"] = [{
        "participant_id": "CHEBI:2", "side": "outputs",
        "source_coefficient": 2, "interpreted_coefficient": 1,
        "status": "supported_revision", "rationale": "Synthetic quantity correction",
        "evidence": evidence,
    }]
    return m


_WHERE = {
    "PathwayRecord": lambda r: r,
    "NamedNode": lambda r: r["participants"][0],
    "GeneCluster": _gene_cluster,
    "ClusterGene": _cluster_gene,
    "GenomicLocus": _genomic_locus,
    "SourceMapping": _source_mapping,
    "MechanisticEdge": lambda r: r["mechanistic_edges"][0],
    "EndpointQualifier": _endpoint_qualifier,
    "EvidenceItem": lambda r: r["mechanistic_edges"][0]["evidence"][0],
    "Reference": lambda r: r["references"][0],
    "CurationEvent": lambda r: r.setdefault("curation_history", [dict(_CURATION_EVENT)])[0],
    "ReactionMechanism": _reaction_mechanism,
    "MechanismSourceEquation": lambda r: _reaction_mechanism(r)["source_equation"],
    "MechanismMaterialTerm": lambda r: _reaction_mechanism(r)["source_equation"]["inputs"][0],
    "MechanismStep": lambda r: _reaction_mechanism(r)["steps"][0],
    "MechanisticHypothesis": lambda r: _reaction_mechanism(r)["steps"][0]["hypotheses"][0],
    "MechanismEndpoint": lambda r: _reaction_mechanism(r)["edges"][0]["subject"],
    "MechanismEdge": lambda r: _reaction_mechanism(r)["edges"][0],
    "MechanismSourceConflict": lambda r: _reaction_mechanism(r)["source_conflicts"][0],
    "MechanismSourceQuantityChange": lambda r: _reaction_mechanism(r)["source_quantity_changes"][0],
}
_VIEW = SchemaView(str(SCHEMA_PATH))
_REQUIRED = [
    (name, slot)
    for name in _WHERE
    for slot in _VIEW.class_slots(name)
    if _VIEW.induced_slot(slot, name).required
]
# Every slot whose pattern refuses a blank string.
_NON_BLANK = [
    (name, slot)
    for name in _WHERE
    for slot in _VIEW.class_slots(name)
    if (pattern := _VIEW.induced_slot(slot, name).pattern) and not re.search(pattern, "  ")
]


def test_the_schema_driven_cases_cover_the_schema() -> None:
    assert set(_WHERE) == set(_VIEW.all_classes())


# The rules pinned here are the Python validator's (src/pathwaymech/schema.py).
# The cases above are generated from the schema, so on their own they would
# follow a schema that lost a rule; these sets are what keep it from losing one.
EXPECTED_REQUIRED = (
    {
        ("PathwayRecord", slot)
        for slot in ("id", "label", "description", "pathway_type", "taxa", "participants",
                     "reactions", "mechanistic_edges", "references")
    }
    | {("GeneCluster", slot) for slot in ("id", "label")}
    | {("ClusterGene", "id"), ("GenomicLocus", "accession")}
    | {
        ("SourceMapping", slot)
        for slot in (
            "subject_id",
            "subject_label",
            "predicate_id",
            "object_id",
            "object_label",
            "mapping_justification",
            "confidence",
            "source_pathway_id",
            "source_element_id",
        )
    }
    | {("MechanisticEdge", slot) for slot in ("id", "subject", "predicate", "object", "evidence")}
    | {("EndpointQualifier", slot) for slot in ("endpoint", "kind", "description", "evidence")}
    | {("NamedNode", "id"), ("NamedNode", "label"), ("Reference", "id"),
       ("EvidenceItem", "reference_id"),
       ("CurationEvent", "timestamp")}
    | {("ReactionMechanism", s) for s in (
        "version", "key", "source_reaction_id", "relation_to_source", "description",
        "evidence", "source_equation", "steps", "edges")}
    | {("MechanismSourceEquation", s) for s in ("orientation", "inputs", "outputs")}
    | {("MechanismMaterialTerm", s) for s in ("participant_id", "coefficient")}
    | {("MechanismStep", s) for s in (
        "key", "label", "description", "assertion_status", "evidence")}
    | {("MechanisticHypothesis", s) for s in ("description", "status", "evidence")}
    | {("MechanismEdge", s) for s in (
        "key", "subject", "predicate", "object", "assertion_status", "evidence")}
    | {("MechanismSourceConflict", s) for s in (
        "source_participant_id", "interpreted_participant_id", "side", "coefficient",
        "kind", "status", "rationale", "evidence")}
    | {("MechanismSourceQuantityChange", s) for s in (
        "participant_id", "side", "source_coefficient", "interpreted_coefficient",
        "status", "rationale", "evidence")}
)
EXPECTED_NON_BLANK = (
    {("PathwayRecord", slot) for slot in ("id", "label", "description", "pathway_type")}
    | {("EndpointQualifier", "description")}
    | {("PathwayRecord", "detail_only_participant_ids")}
    | {("ReactionMechanism", s) for s in ("key", "source_reaction_id", "description")}
    | {("MechanismMaterialTerm", "participant_id")}
    | {("MechanismStep", s) for s in ("key", "label", "description")}
    | {("MechanisticHypothesis", s) for s in ("description", "status")}
    | {("MechanismEndpoint", s) for s in ("node_id", "step_key")}
    | {("MechanismEdge", s) for s in ("key", "description")}
    | {("MechanismSourceConflict", s) for s in (
        "source_participant_id", "interpreted_participant_id", "rationale")}
    | {("MechanismSourceQuantityChange", s) for s in ("participant_id", "rationale")}
    | {("NamedNode", "id"), ("NamedNode", "label"), ("MechanisticEdge", "id"),
       ("EvidenceItem", "quote"), ("Reference", "id"), ("Reference", "title"),
       ("EvidenceItem", "source_assertion"), ("EvidenceItem", "source_locator"),
       ("EvidenceItem", "assay_taxon"), ("EvidenceItem", "eco_code"),
       ("Reference", "url"), ("Reference", "source_version"), ("Reference", "source_sha256"),
       ("Reference", "citation"), ("CurationEvent", "timestamp")}
    | {("GeneCluster", slot) for slot in ("id", "label", "products",
                                          "biosynthetic_classes")}
    | {("ClusterGene", "id"), ("ClusterGene", "label"), ("GenomicLocus", "accession")}
    | {
        ("SourceMapping", slot)
        for slot in (
            "subject_id",
            "subject_label",
            "predicate_id",
            "object_id",
            "object_label",
            "mapping_justification",
            "confidence",
            "source_pathway_id",
            "source_element_id",
        )
    }
)


def test_the_schema_requires_exactly_what_the_python_validator_requires() -> None:
    assert set(_REQUIRED) == EXPECTED_REQUIRED


def test_the_schema_refuses_blanks_exactly_where_the_python_validator_does() -> None:
    assert set(_NON_BLANK) == EXPECTED_NON_BLANK


@pytest.mark.parametrize(("name", "slot"), _REQUIRED, ids=[f"{n}.{s}" for n, s in _REQUIRED])
def test_removing_any_required_slot_is_rejected(checker, record, name, slot) -> None:
    broken = copy.deepcopy(record)
    _WHERE[name](broken).pop(slot)
    assert checker.validate(broken, TARGET_CLASS).results, f"{name}.{slot} is not enforced"


@pytest.mark.parametrize(("name", "slot"), _NON_BLANK, ids=[f"{n}.{s}" for n, s in _NON_BLANK])
def test_blanking_any_non_blank_slot_is_rejected(checker, record, name, slot) -> None:
    broken = copy.deepcopy(record)
    target = _WHERE[name](broken)
    target[slot] = "  "
    assert checker.validate(broken, TARGET_CLASS).results, f"{name}.{slot} accepts blanks"


def test_bgc_shaped_fields_are_validated_by_both_schemas(checker, record) -> None:
    edited = copy.deepcopy(record)
    edited["gene_clusters"] = [copy.deepcopy(_GENE_CLUSTER)]
    assert not checker.validate(edited, TARGET_CLASS).results
    assert validate_record(edited).gene_clusters == [_GENE_CLUSTER]


@pytest.mark.parametrize("confidence", ["high", "-0.1", "1.1", "1.0\n", "0.\u0665"])
def test_source_mapping_confidence_must_be_zero_to_one_in_both(
    checker,
    record,
    confidence,
) -> None:
    changed = copy.deepcopy(record)
    _source_mapping(changed)["confidence"] = confidence
    assert checker.validate(changed, TARGET_CLASS).results
    with pytest.raises(ValidationError, match="confidence"):
        validate_record(changed)


@pytest.mark.parametrize(("field", "value"), [("start", 0), ("end", -1)])
def test_bgc_locus_coordinates_must_be_positive(checker, record, field, value) -> None:
    broken = copy.deepcopy(record)
    _genomic_locus(broken)[field] = value
    assert checker.validate(broken, TARGET_CLASS).results
    with pytest.raises(ValidationError) as raised:
        validate_record(broken)
    assert raised.value.errors == [f"gene_clusters[0].loci[0].{field} must be a positive integer"]


# --------------------------------------------------------------------------
# Where the schema was looser than the Python validator (#193)
# --------------------------------------------------------------------------


def test_a_401_character_quote_ending_in_a_newline_is_rejected(checker, record) -> None:
    """`$` matches before a final newline in Python's re, so it admitted 401."""
    broken = copy.deepcopy(record)
    _evidence(broken)["quote"] = "x" * 400 + "\n"
    assert checker.validate(broken, TARGET_CLASS).results


@pytest.mark.parametrize("value", [None, "c"], ids=["citation-null", "citation-set"])
def test_an_explicit_null_is_an_error_not_an_omission(checker, record, value) -> None:
    broken = copy.deepcopy(record)
    reference = {"id": broken["references"][0]["id"], "title": None}
    if value is not None:
        reference["citation"] = value
    broken["references"][0] = reference
    assert checker.validate(broken, TARGET_CLASS).results


@pytest.mark.parametrize("curie", ["CHEBI:", "CHEBI: 123", "CHEBI:12 3", "CHEBI:123\n"])
def test_a_curie_needs_a_local_part_without_whitespace(checker, record, curie) -> None:
    """A new, unreferenced node, so no other rule (edge resolution) can be
    what rejects it."""
    broken = copy.deepcopy(record)
    broken["participants"].append({"id": curie, "label": "added"})
    assert checker.validate(broken, TARGET_CLASS).results
    with pytest.raises(ValidationError) as raised:
        validate_record(broken)
    assert raised.value.errors == [
        f"participants[{len(broken['participants']) - 1}].id "
        "must have a local part with no whitespace"
    ]


# --------------------------------------------------------------------------
# What the gate reads (#191, #192, #194)
# --------------------------------------------------------------------------


def _repo_with(tmp_path: Path, files: dict[str, object]) -> Path:
    for name, content in files.items():
        path = tmp_path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            content if isinstance(content, str) else yaml.safe_dump(content), encoding="utf-8"
        )
    return tmp_path


def test_a_record_in_a_subdirectory_is_validated_too(tmp_path, record, capsys) -> None:
    """Every other gate recurses; the closed one must read the same records."""
    broken = copy.deepcopy(record)
    broken["notes"] = "x"
    root = _repo_with(tmp_path, {"data/pathways/good.yaml": record,
                                 "data/pathways/group/nested.yaml": broken})
    assert cli.validate_strict_main([], root=root) == 1
    assert "data/pathways/group/nested.yaml: Additional properties" in capsys.readouterr().err


def test_a_draft_outside_the_repository_is_checked_not_crashed(tmp_path, record, capsys) -> None:
    root = _repo_with(tmp_path / "repo", {"data/pathways/good.yaml": record})
    draft = tmp_path / "draft.yaml"
    broken = copy.deepcopy(record)
    broken["notes"] = "x"
    draft.write_text(yaml.safe_dump(broken), encoding="utf-8")
    assert cli.validate_strict_main([str(draft)], root=root) == 1
    assert f"{draft.resolve()}: Additional properties" in capsys.readouterr().err


def test_an_unreadable_record_is_named(tmp_path) -> None:
    root = _repo_with(tmp_path, {"data/pathways/broken.yaml": "id: [unclosed\n"})
    errors = strict_errors([root / "data/pathways/broken.yaml"], root)
    assert errors and errors[0].startswith("data/pathways/broken.yaml: unreadable")


def test_the_conventional_script_runs_the_closed_gate() -> None:
    """scripts/validate_strict.py is the closed LinkML gate in every sibling Mech."""
    text = (ROOT / "scripts" / "validate_strict.py").read_text(encoding="utf-8")
    assert "validate_strict_main" in text and "validate_main()" not in text


# --------------------------------------------------------------------------
# curation_history: CurationEvent (TaxonMech's shape; the year guard is fleet-wide), optional
# --------------------------------------------------------------------------


def _with_history(record: dict, *events: object) -> dict:
    changed = copy.deepcopy(record)
    changed["curation_history"] = list(events)
    return changed


def test_a_record_with_a_curation_event_validates_in_both_validators(checker, record) -> None:
    changed = _with_history(record, dict(_CURATION_EVENT, llm_assisted=False))
    assert not checker.validate(changed, TARGET_CLASS).results
    validate_record(changed)


# Each is a valid RFC 3339 date-time, so only the year guard can reject it.
@pytest.mark.parametrize(
    "timestamp",
    ["2206-08-22T12:00:00Z", "1999-12-31T23:59:59Z", "2106-01-01T00:00:00Z"],
)
def test_a_timestamp_outside_the_year_guard_is_rejected_by_both(checker, record, timestamp) -> None:
    changed = _with_history(record, dict(_CURATION_EVENT, timestamp=timestamp))
    assert checker.validate(changed, TARGET_CLASS).results
    with pytest.raises(ValidationError, match="timestamp"):
        validate_record(changed)


# Each passes the year guard, so only the date-time check can reject it.
@pytest.mark.parametrize(
    "timestamp",
    ["2026-13-99T00:00:00Z", "2026-09-28", "2026-09-28T00:00:00", "2026-garbage"],
)
def test_a_year_guarded_non_date_time_is_rejected_by_both(checker, record, timestamp) -> None:
    changed = _with_history(record, dict(_CURATION_EVENT, timestamp=timestamp))
    assert checker.validate(changed, TARGET_CLASS).results
    with pytest.raises(ValidationError, match="RFC 3339"):
        validate_record(changed)


def test_an_event_without_a_timestamp_is_rejected_by_both(checker, record) -> None:
    event = dict(_CURATION_EVENT)
    del event["timestamp"]
    changed = _with_history(record, event)
    assert checker.validate(changed, TARGET_CLASS).results
    with pytest.raises(ValidationError, match="timestamp"):
        validate_record(changed)


def test_every_event_is_checked_not_only_the_first(checker, record) -> None:
    later = dict(_CURATION_EVENT, timestamp="2206-08-22T12:00:00Z")
    changed = _with_history(record, dict(_CURATION_EVENT), later)
    assert checker.validate(changed, TARGET_CLASS).results
    with pytest.raises(ValidationError, match=r"curation_history\[1\]\.timestamp"):
        validate_record(changed)


def test_an_unquoted_timestamp_is_rejected_not_coerced(record) -> None:
    """YAML loads an unquoted timestamp as a datetime, which is not a string."""
    loaded = yaml.safe_load("timestamp: 2026-09-28T00:00:00Z")
    changed = _with_history(record, dict(_CURATION_EVENT, **loaded))
    with pytest.raises(ValidationError, match="quoted"):
        validate_record(changed)


# A valid event that is not wrapped in a list, a bare string, and an explicit null.
@pytest.mark.parametrize("history", [dict(_CURATION_EVENT), "2026-09-28T00:00:00Z", None])
def test_curation_history_must_be_a_list_in_both(checker, record, history) -> None:
    changed = copy.deepcopy(record)
    changed["curation_history"] = history
    assert checker.validate(changed, TARGET_CLASS).results
    with pytest.raises(ValidationError, match="curation_history must be a list"):
        validate_record(changed)


def test_an_event_that_is_not_a_mapping_is_rejected_by_both(checker, record) -> None:
    changed = _with_history(record, "EDITED")
    assert checker.validate(changed, TARGET_CLASS).results
    with pytest.raises(ValidationError, match=r"curation_history\[0\] must be a mapping"):
        validate_record(changed)


# --------------------------------------------------------------------------
# Stage 6 schema extensions (#675, #677): edge coefficient, encodes, assay_taxon, eco_code,
# and consistent reaction typing
# --------------------------------------------------------------------------


def test_mechanistic_edge_coefficient_and_evidence_annotations_validate_in_both(
    checker, record
) -> None:
    changed = copy.deepcopy(record)
    _edge(changed)["coefficient"] = 2
    _evidence(changed)["assay_taxon"] = "NCBITaxon:511145"
    _evidence(changed)["eco_code"] = "ECO:0000269"
    assert not checker.validate(changed, TARGET_CLASS).results
    validated = validate_record(changed)
    assert validated.mechanistic_edges[0]["coefficient"] == 2
    assert validated.mechanistic_edges[0]["evidence"][0]["assay_taxon"] == "NCBITaxon:511145"
    assert validated.mechanistic_edges[0]["evidence"][0]["eco_code"] == "ECO:0000269"


@pytest.mark.parametrize("coeff", [0, -1, True, "2", None])
def test_mechanistic_edge_coefficient_must_be_a_positive_int_in_both(
    checker, record, coeff
) -> None:
    changed = copy.deepcopy(record)
    _edge(changed)["coefficient"] = coeff
    assert checker.validate(changed, TARGET_CLASS).results
    with pytest.raises(
        ValidationError, match=r"mechanistic_edges\[0\]\.coefficient must be a positive integer"
    ):
        validate_record(changed)


@pytest.mark.parametrize("taxon", ["NCBITaxon:abc", "511145", "NCBITaxon:511145\n", None])
def test_evidence_assay_taxon_must_be_an_ncbitaxon_curie_in_both(
    checker, record, taxon
) -> None:
    changed = copy.deepcopy(record)
    _evidence(changed)["assay_taxon"] = taxon
    assert checker.validate(changed, TARGET_CLASS).results
    with pytest.raises(ValidationError, match="assay_taxon must be an NCBITaxon CURIE"):
        validate_record(changed)


@pytest.mark.parametrize("eco", ["ECO:123", "ECO:ABCDEFG", "ECO:0000269\n", None])
def test_evidence_eco_code_must_be_a_7_digit_eco_curie_in_both(
    checker, record, eco
) -> None:
    changed = copy.deepcopy(record)
    _evidence(changed)["eco_code"] = eco
    assert checker.validate(changed, TARGET_CLASS).results
    with pytest.raises(ValidationError, match="eco_code must be a 7-digit ECO CURIE"):
        validate_record(changed)


def test_encodes_predicate_accepts_gene_to_protein_in_both_and_rejects_bad_endpoints(
    checker, record
) -> None:
    changed = copy.deepcopy(record)
    changed["participants"].extend([
        {"id": "EcoCyc:EG10001", "label": "test gene", "category": "gene"},
        {"id": "UniProtKB:P00001", "label": "test protein", "category": "protein"},
    ])
    changed["mechanistic_edges"].append({
        "id": "edge-encodes",
        "subject": "EcoCyc:EG10001",
        "predicate": "encodes",
        "object": "UniProtKB:P00001",
        "evidence": [{
            "reference_id": changed["references"][0]["id"],
            "quote": "The test gene encodes the test protein.",
        }],
    })
    assert not checker.validate(changed, TARGET_CLASS).results
    validate_record(changed)

    bad_subject = copy.deepcopy(changed)
    bad_subject["participants"][-2]["category"] = "small_molecule"
    with pytest.raises(
        ValidationError, match="encodes subject must be a gene, dna, or rna participant"
    ):
        validate_record(bad_subject)

    bad_object = copy.deepcopy(changed)
    bad_object["participants"][-1]["category"] = "small_molecule"
    with pytest.raises(
        ValidationError, match="encodes object must be a protein, rna, or complex participant"
    ):
        validate_record(bad_object)

    bad_reaction = copy.deepcopy(changed)
    bad_reaction["mechanistic_edges"][-1]["object"] = bad_reaction["reactions"][0]["id"]
    with pytest.raises(
        ValidationError,
        match=(
            "encodes must connect a gene or nucleic-acid participant "
            "to a gene-product participant"
        ),
    ):
        validate_record(bad_reaction)


def test_reactions_mixing_explicit_and_omitted_categories_are_rejected(record) -> None:
    changed = copy.deepcopy(record)
    changed["reactions"] = [
        {"id": "RHEA:10000", "label": "typed reaction", "category": "molecular_activity"},
        {"id": "RHEA:10001", "label": "untyped reaction"},
    ]
    with pytest.raises(
        ValidationError,
        match="reactions must not mix entries with explicit category and entries without category",
    ):
        validate_record(changed)
