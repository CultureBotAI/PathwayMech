"""Explicit source corrections must account for every changed equation term."""

import copy
import json
from dataclasses import asdict
from pathlib import Path

import pytest

from pathwaymech.cli import _record_page
from pathwaymech.kgx import kgx_nodes
from pathwaymech.schema import ValidationError, validate_record
from pathwaymech.strict import TARGET_CLASS, validator


def evidence(reference="DOI:fixture"):
    return [{"reference_id": reference, "quote": "Synthetic test evidence."}]


def change(node, side, source, interpreted):
    return dict(
        participant_id=node,
        side=side,
        source_coefficient=source,
        interpreted_coefficient=interpreted,
        status="supported_revision",
        rationale="A separately supported correction; no source identity rewritten.",
        evidence=evidence(),
    )


def record():
    raw = json.loads((Path(__file__).parent / "fixtures/reaction_mechanism.json").read_text())
    m = raw["reaction_mechanisms"][0]
    m["relation_to_source"] = "alternative_interpretation"
    m["source_equation"]["inputs"][0]["coefficient"] = 2
    m["source_quantity_changes"] = [change("CHEBI:1", "inputs", 2, 1)]
    return raw


@pytest.fixture(scope="module")
def checker():
    return validator()


def test_quantity_change_preserves_native_identity_and_closed_round_trip(checker):
    raw = record()
    evidence_item = raw["reaction_mechanisms"][0]["source_quantity_changes"][0]["evidence"][0]
    evidence_item.update(assay_taxon="NCBITaxon:511145", eco_code="ECO:0000269")
    parsed = validate_record(raw)
    assert asdict(parsed)["reaction_mechanisms"] == raw["reaction_mechanisms"]
    assert parsed.reactions == raw["reactions"]
    assert not checker.validate(raw, TARGET_CLASS).results


@pytest.mark.parametrize("key", ["assay_taxon", "eco_code", "other"])
def test_nested_evidence_still_rejects_invalid_qualifiers(key):
    raw = record()
    raw["reaction_mechanisms"][0]["source_quantity_changes"][0]["evidence"][0][key] = "bad"
    with pytest.raises(ValidationError, match=key):
        validate_record(raw)


@pytest.mark.parametrize("side", ["inputs", "outputs"])
@pytest.mark.parametrize("source,interpreted", [(2, 1), (0, 1), (1, 0)])
@pytest.mark.parametrize("reversed_source", [False, True])
def test_both_sides_additions_deletions_and_reversed_source(
    side, source, interpreted, reversed_source
):
    raw = record()
    m = raw["reaction_mechanisms"][0]
    m["source_equation"]["inputs"][0]["coefficient"] = 1
    if source:
        m["source_equation"][side].append(dict(participant_id="CHEBI:4", coefficient=source))
    if interpreted:
        node, step = {"node_id": "CHEBI:4"}, {"step_key": "first"}
        m["edges"].append(
            dict(
                key="extra",
                subject=node if side == "inputs" else step,
                predicate="consumes" if side == "inputs" else "produces",
                object=step if side == "inputs" else node,
                coefficient=interpreted,
                assertion_status="supported",
                evidence=evidence(),
            )
        )
    m["source_quantity_changes"] = [change("CHEBI:4", side, source, interpreted)]
    if reversed_source:
        equation = m["source_equation"]
        equation["inputs"], equation["outputs"] = equation["outputs"], equation["inputs"]
        equation["orientation"] = "reversed"
    validate_record(raw)


@pytest.mark.parametrize(
    "mutation",
    [
        lambda m: m.pop("source_quantity_changes"),
        lambda m: m.update(source_quantity_changes=[]),
        lambda m: m["source_quantity_changes"].append(
            copy.deepcopy(m["source_quantity_changes"][0])
        ),
        lambda m: m["source_quantity_changes"][0].update(side="outputs"),
        lambda m: m["source_quantity_changes"][0].update(source_coefficient=1),
        lambda m: m["source_quantity_changes"][0].update(interpreted_coefficient=2),
        lambda m: m["source_quantity_changes"][0].update(participant_id="CHEBI:999"),
        lambda m: m["source_quantity_changes"][0].update(participant_id="UniProtKB:FIXTURE"),
        lambda m: m["source_quantity_changes"][0].update(evidence=[]),
        lambda m: m["source_quantity_changes"][0].update(status="accepted"),
        lambda m: m["source_quantity_changes"][0].update(rationale=""),
        lambda m: m["source_quantity_changes"][0].update(extra="unknown"),
        lambda m: m["source_quantity_changes"][0].update(evidence=evidence("DOI:missing")),
        lambda m: m["source_quantity_changes"][0].update(participant_id=["CHEBI:1"]),
        lambda m: m["source_quantity_changes"][0].update(side=["inputs"]),
        lambda m: m.update(source_quantity_changes=[None]),
        lambda m: m.update(source_quantity_changes=None),
        lambda m: m["source_equation"]["outputs"][0].update(coefficient=2),
    ],
)
def test_incomplete_duplicate_or_false_corrections_fail(mutation):
    raw = record()
    mutation(raw["reaction_mechanisms"][0])
    with pytest.raises(ValidationError):
        validate_record(raw)


@pytest.mark.parametrize("field", ["source_coefficient", "interpreted_coefficient"])
@pytest.mark.parametrize("value", [True, -1, 0.5, None, "1"])
def test_exact_integer_quantities_only(checker, field, value):
    raw = record()
    raw["reaction_mechanisms"][0]["source_quantity_changes"][0][field] = value
    with pytest.raises(ValidationError):
        validate_record(raw)
    assert checker.validate(raw, TARGET_CLASS).results


def test_unchanged_or_zero_zero_terms_are_not_disagreements():
    for node, side, quantity in [("CHEBI:2", "outputs", 1), ("CHEBI:4", "outputs", 0)]:
        raw = record()
        raw["reaction_mechanisms"][0]["source_quantity_changes"].append(
            change(node, side, quantity, quantity)
        )
        with pytest.raises(ValidationError):
            validate_record(raw)


def test_decomposition_cannot_claim_corrections():
    raw = record()
    m = raw["reaction_mechanisms"][0]
    m["relation_to_source"] = "decomposition"
    m["source_equation"]["inputs"][0]["coefficient"] = 1
    with pytest.raises(ValidationError, match="decomposition cannot have source_quantity_changes"):
        validate_record(raw)


def test_mixed_identity_and_quantity_differences_need_disjoint_complete_coverage():
    raw = record()
    m = raw["reaction_mechanisms"][0]
    m["edges"][3]["object"] = {"node_id": "CHEBI:4"}
    m["source_conflicts"] = [
        dict(
            source_participant_id="CHEBI:2",
            interpreted_participant_id="CHEBI:4",
            side="outputs",
            coefficient=1,
            kind="constitution",
            status="supported_revision",
            rationale="Distinct compounds supported by separate evidence.",
            evidence=evidence(),
        )
    ]
    validate_record(raw)
    m["source_quantity_changes"].append(change("CHEBI:2", "outputs", 1, 0))
    with pytest.raises(ValidationError):
        validate_record(raw)


def test_quantity_evidence_is_visible_escaped_and_retained_in_kgx(checker):
    raw = record()
    m = raw["reaction_mechanisms"][0]
    c = m["source_quantity_changes"][0]
    c["rationale"] = "Exact correction <script>unsafe()</script>"
    raw["references"].append(dict(id="DOI:quantity", title="Quantity evidence only"))
    c["evidence"] = [
        dict(reference_id="DOI:quantity", quote="A distinct quantity.", source_locator="Table 1")
    ]
    parsed = validate_record(raw)
    assert not checker.validate(raw, TARGET_CLASS).results
    page = _record_page(parsed)
    for text in [
        "Quantity differences from the source",
        "source coefficient: 2",
        "interpreted coefficient: 1",
        "zero means the material is absent",
        "supported revision",
        "Quantity evidence only",
        "Table 1",
    ]:
        assert text in page
    assert "<script>unsafe()</script>" not in page
    assert "&lt;script&gt;unsafe()&lt;/script&gt;" in page
    nodes = kgx_nodes([parsed])
    parent = next(n for n in nodes if n.id == "RHEA:1")
    context = json.loads(parent.source_contexts)[0]["reaction_mechanisms"][0]
    assert context["mechanism"] == m
    assert "DOI:quantity" in {r["id"] for r in context["references"]}
    assert len(nodes) == len(raw["participants"]) + len(raw["reactions"]) + 1
