import csv
import json
from copy import deepcopy

import pytest
from lxml import html

from pathwaymech import cli
from pathwaymech.cli import _record_page
from pathwaymech.kgx import kgx_edges, kgx_nodes, write_kgx
from pathwaymech.schema import ValidationError, validate_record
from pathwaymech.strict import TARGET_CLASS, validator


@pytest.fixture
def record():
    return {
        "id": "gomodel:test", "label": "Test", "description": "A source assertion fixture.",
        "pathway_type": "test", "taxa": [],
        "participants": [
            {"id": "GO:0005737", "label": "cytoplasm", "category": "cellular_component"},
            {"id": "CHEBI:15377", "label": "water", "category": "small_molecule"},
        ],
        "reactions": [{"id": "gomodel:test/r1", "label": "activity"}],
        "mechanistic_edges": [{
            "id": "e1", "subject": "gomodel:test/r1", "predicate": "occurs_in",
            "object": "GO:0005737", "evidence": [{
                "reference_id": "gomodel:test", "source_assertion": "Activity occurs in cytoplasm.",
                "source_locator": "model.json /facts/0 (BFO:0000066)",
            }],
        }],
        "references": [{"id": "gomodel:test", "title": "Source model"}],
    }


@pytest.mark.parametrize("predicate", ["occurs_in", ["occurs_in"], {"name": "occurs_in"}])
def test_native_cli_indexes_invalid_predicate(record, predicate, tmp_path, monkeypatch, capsys):
    edges = record["mechanistic_edges"]
    edges.append(dict(edges[0], id="e2", predicate=predicate))
    directory = tmp_path / "data" / "pathways"
    directory.mkdir(parents=True)
    (directory / "fixture.yaml").write_text(json.dumps(record), encoding="utf-8")
    monkeypatch.setattr(cli, "ROOT", tmp_path)

    status = cli.validate_main()
    output = capsys.readouterr()
    if isinstance(predicate, str):
        assert status == 0
        assert "validated 1 pathway records" in output.out
        assert output.err == ""
    else:
        assert status == 1
        assert output.out == ""
        assert output.err.strip() == "mechanistic_edges[1].predicate must be a string"


@pytest.fixture(scope="module")
def checker():
    return validator()


def test_structured_source_and_compartment_survive_validation_rendering_and_export(record, checker):
    assert not checker.validate(record, TARGET_CLASS).results
    checked = validate_record(record)
    page = _record_page(checked)
    assert "Source assertion:" in page and "model.json /facts/0" in page
    assert "<blockquote>" not in page
    nodes = {node.id: node.category for node in kgx_nodes([checked])}
    assert nodes["GO:0005737"] == "biolink:CellularComponent"
    assert kgx_edges([checked])[0].predicate == "BFO:0000066"


def test_generic_chemical_class_keeps_its_kind_through_schema_page_and_kgx(
    record, checker, tmp_path,
):
    identifiers = ["MetaCyc:Demethylated-methyl-acceptors", "MetaCyc:Methylated-methyl-acceptors"]
    labels = ["generic acceptor", "generic methylated acceptor"]
    for identifier, label in zip(identifiers, labels, strict=True):
        record["participants"].append({
            "id": identifier, "label": label, "category": "chemical_entity",
        })
    for number, (subject, predicate, obj) in enumerate([
        (identifiers[0], "consumes", "gomodel:test/r1"),
        ("gomodel:test/r1", "produces", identifiers[1]),
    ]):
        record["mechanistic_edges"].append({
            "id": f"generic-{number}", "subject": subject, "predicate": predicate, "object": obj,
            "evidence": [{
                "reference_id": "gomodel:test", "source_assertion": "Generic methyl transfer.",
                "source_locator": f"model.json /facts/{number + 1}",
            }],
        })

    assert not checker.validate(record, TARGET_CLASS).results
    checked = validate_record(record)
    document = html.fromstring(_record_page(checked))
    nodes_path, _ = write_kgx([checked], tmp_path)
    with nodes_path.open() as stream:
        nodes = {node["id"]: node for node in csv.DictReader(stream, delimiter="\t")}
    for identifier in identifiers:
        graphic, = document.xpath("//a[@data-node-id=$identifier]", identifier=identifier)
        assert graphic.get("data-kind") == "chemical"
        assert "Declared type: chemical_entity" in graphic.get("aria-label")
        component, = document.xpath("//*[@id=$anchor]", anchor=graphic.get("href")[1:])
        assert identifier in component.text_content()
        assert nodes[identifier]["category"] == "biolink:ChemicalEntity"
        assert nodes[identifier]["source_category"] == "chemical_entity"
        assert json.loads(nodes[identifier]["source_contexts"])[0]["category"] == "chemical_entity"
    assert nodes["CHEBI:15377"]["category"] == "biolink:SmallMolecule"


@pytest.mark.parametrize("change", [
    lambda e: e.pop("source_locator"),
    lambda e: e.__setitem__("source_locator", " "),
    lambda e: e.pop("source_assertion"),
    lambda e: e.__setitem__("source_assertion", " "),
    lambda e: e.__setitem__("source_assertion", "x" * 401),
    lambda e: e.__setitem__("quote", "This is not also a quotation."),
    lambda e: (e.__setitem__("quote", "A quotation"), e.pop("source_locator")),
])
def test_untraceable_or_ambiguous_structured_evidence_fails_both_validators(
    record, checker, change,
):
    change(record["mechanistic_edges"][0]["evidence"][0])
    assert checker.validate(record, TARGET_CLASS).results
    with pytest.raises(ValidationError):
        validate_record(record)


def test_verbatim_quotes_remain_distinct(record, checker):
    record["mechanistic_edges"][0]["evidence"] = [{
        "reference_id": "gomodel:test", "quote": "A verbatim source excerpt.",
    }]
    assert not checker.validate(record, TARGET_CLASS).results
    page = _record_page(validate_record(record))
    assert "<blockquote>A verbatim source excerpt.</blockquote>" in page


def test_occurs_in_cannot_target_a_small_molecule(record):
    record["mechanistic_edges"][0]["object"] = "CHEBI:15377"
    with pytest.raises(ValidationError, match="cellular_component"):
        validate_record(record)


def test_has_input_direction_and_aggregate_pathway_products(record):
    edge = record["mechanistic_edges"][0]
    edge.update(predicate="has_input", object="CHEBI:15377")
    validate_record(record)
    broken = deepcopy(record)
    broken["mechanistic_edges"][0].update(subject="CHEBI:15377", object="gomodel:test/r1")
    with pytest.raises(ValidationError, match="activity or pathway"):
        validate_record(broken)
    edge.update(subject=record["id"], predicate="produces")
    validate_record(record)


@pytest.mark.parametrize("predicate, exported_predicate", [
    ("has_input", "RO:0002233"), ("has_output", "RO:0002234"),
])
def test_typed_participant_activity_material_edges_survive_page_and_export(
    record, checker, predicate, exported_predicate,
):
    activity = "gomodel:test/source-activity"
    record["participants"].append({
        "id": activity, "label": "Source activity", "category": "molecular_activity",
    })
    evidence = [{
        "reference_id": "gomodel:test",
        "source_assertion": "The source activity names this material in a conditional assay.",
        "source_locator": "model.json /conditional-materials/0",
    }]
    description = "Conditional activity association; not a canonical reaction equation term."
    record["mechanistic_edges"][0].update(
        subject=activity, predicate=predicate, object="CHEBI:15377",
        description=description, evidence=evidence,
    )

    assert not checker.validate(record, TARGET_CLASS).results
    checked = validate_record(record)
    document = html.fromstring(_record_page(checked))
    graphic, = document.xpath("//*[@data-subject=$subject]", subject=activity)
    assert graphic.get("data-object") == "CHEBI:15377"
    assert graphic.get("data-predicate") == predicate
    evidence_row, = document.xpath("//*[@id=$anchor]", anchor=graphic.get("href")[1:])
    assert description in evidence_row.text_content()
    assert evidence[0]["source_assertion"] in evidence_row.text_content()
    assert evidence[0]["source_locator"] in evidence_row.text_content()
    nodes = {node.id: node for node in kgx_nodes([checked])}
    assert nodes[activity].category == "biolink:MolecularActivity"
    assert nodes[activity].source_category == "molecular_activity"
    exported, = kgx_edges([checked])
    assert (exported.subject, exported.predicate, exported.object) == (
        activity, exported_predicate, "CHEBI:15377",
    )
    assert exported.description == description
    assert json.loads(exported.evidence) == evidence
    assert checked.reactions == record["reactions"]


@pytest.mark.parametrize("predicate", ["has_input", "has_output"])
@pytest.mark.parametrize("category", [
    None, "chemical_entity", "small_molecule", "lipid", "polymer", "protein", "gene",
    "dna", "rna", "cofactor", "complex", "cellular_component", "biological_process", "pathway",
])
def test_material_edges_do_not_admit_other_participant_kinds(record, predicate, category):
    subject = {"id": "gomodel:test/source-activity", "label": "Not a typed activity"}
    if category is not None:
        subject["category"] = category
    record["participants"].append(subject)
    record["mechanistic_edges"][0].update(
        subject=subject["id"], predicate=predicate, object="CHEBI:15377",
    )
    with pytest.raises(ValidationError, match="activity or pathway"):
        validate_record(record)


@pytest.mark.parametrize("predicate", ["has_input", "has_output"])
@pytest.mark.parametrize("conflicting_category", [None, "protein"])
@pytest.mark.parametrize("reverse", [False, True])
def test_ambiguous_participant_activity_cannot_gain_material_edges(
    record, predicate, conflicting_category, reverse,
):
    activity = "gomodel:test/source-activity"
    declarations = [
        {"id": activity, "label": "Source activity", "category": "molecular_activity"},
        {"id": activity, "label": "Conflicting declaration"},
    ]
    if conflicting_category is not None:
        declarations[1]["category"] = conflicting_category
    record["participants"].extend(reversed(declarations) if reverse else declarations)
    record["mechanistic_edges"][0].update(
        subject=activity, predicate=predicate, object="CHEBI:15377",
    )
    with pytest.raises(ValidationError, match="activity or pathway"):
        validate_record(record)


@pytest.mark.parametrize("predicate", ["has_input", "has_output"])
def test_taxon_collision_cannot_gain_activity_material_edges(record, predicate):
    activity = "NCBITaxon:562"
    record["taxa"].append({"id": activity, "label": "Escherichia coli"})
    record["participants"].append({
        "id": activity, "label": "Conflicting activity", "category": "molecular_activity",
    })
    record["mechanistic_edges"][0].update(
        subject=activity, predicate=predicate, object="CHEBI:15377",
    )
    with pytest.raises(ValidationError, match="activity or pathway"):
        validate_record(record)


@pytest.mark.parametrize("predicate, subject, obj", [
    ("consumes", "CHEBI:15377", "gomodel:test/source-activity"),
    ("produces", "gomodel:test/source-activity", "CHEBI:15377"),
    ("provides_input_for", "gomodel:test/source-activity", "gomodel:test/r1"),
    ("causally_upstream_of", "gomodel:test/source-activity", "gomodel:test/r1"),
    ("occurs_in", "gomodel:test/source-activity", "GO:0005737"),
    ("located_in", "gomodel:test/source-activity", "GO:0005737"),
])
def test_activity_material_support_does_not_relax_other_predicates(
    record, predicate, subject, obj,
):
    record["participants"].append({
        "id": "gomodel:test/source-activity", "label": "Activity", "category": "molecular_activity",
    })
    record["mechanistic_edges"][0].update(subject=subject, predicate=predicate, object=obj)
    with pytest.raises(ValidationError):
        validate_record(record)


@pytest.mark.parametrize("kind", ["cellular_component", "biological_process", "molecular_activity"])
@pytest.mark.parametrize("predicate", ["consumes", "produces"])
def test_context_nodes_cannot_be_consumed_as_metabolites(record, kind, predicate):
    record["participants"][0]["category"] = kind
    subject, obj = "GO:0005737", "gomodel:test/r1"
    if predicate == "produces":
        subject, obj = obj, subject
    record["mechanistic_edges"][0].update(subject=subject, predicate=predicate, object=obj)
    with pytest.raises(ValidationError, match="context node as a metabolite"):
        validate_record(record)


@pytest.mark.parametrize("kind", [
    None, "chemical_entity", "small_molecule", "gene", "molecular_activity",
])
def test_cofactor_subject_must_be_a_supported_enzyme(record, kind):
    record["participants"][0] = {
        "id": "CHEBI:18420", "label": "magnesium(2+)", "category": "cofactor",
    }
    if kind is None:
        record["participants"][1].pop("category")
    else:
        record["participants"][1]["category"] = kind
    record["mechanistic_edges"][0].update(
        subject="CHEBI:15377", predicate="has_cofactor", object="CHEBI:18420",
    )
    with pytest.raises(ValidationError, match="enzyme protein or complex"):
        validate_record(record)


def test_kgx_preserves_qualified_evidence_provenance_and_direction(record, tmp_path):
    record["reactions"][0].update(category="molecular_activity", direction="right_to_left")
    record["mechanistic_edges"][0]["description"] = "Location is inferred from similarity."
    record["references"][0].update(
        url="https://example.org/model.json", source_version="v2", source_sha256="a" * 64,
    )
    checked = validate_record(record)
    nodes_path, edges_path = write_kgx([checked], tmp_path)
    with nodes_path.open() as stream:
        nodes = {n["id"]: n for n in csv.DictReader(stream, delimiter="\t")}
    with edges_path.open() as stream:
        edge = next(csv.DictReader(stream, delimiter="\t"))
    assert nodes["gomodel:test/r1"]["direction"] == "right_to_left"
    assert nodes["gomodel:test/r1"]["source_category"] == "molecular_activity"
    assert edge["description"] == record["mechanistic_edges"][0]["description"]
    assert json.loads(edge["evidence"]) == record["mechanistic_edges"][0]["evidence"]
    assert json.loads(edge["reference_metadata"]) == record["references"]


def test_explicit_node_kinds_override_prefix_guesses_in_either_record_order(record):
    inferred = deepcopy(record)
    inferred["id"] = "gomodel:other"
    inferred["participants"][0].pop("category")
    inferred["mechanistic_edges"] = []
    first, second = validate_record(record), validate_record(inferred)
    for ordered in ([first, second], [second, first]):
        node = next(n for n in kgx_nodes(ordered) if n.id == "GO:0005737")
        assert node.category == "biolink:CellularComponent"
        assert node.source_category == "cellular_component"


def test_shared_identifier_keeps_each_records_direction_and_label(record):
    record["reactions"][0]["direction"] = "left_to_right"
    other = deepcopy(record)
    other["id"] = "gomodel:other"
    other["reactions"][0].update(direction="right_to_left", label="reverse pathway flow")
    first, second = validate_record(record), validate_record(other)
    for ordered in ([first, second], [second, first]):
        node = next(n for n in kgx_nodes(ordered) if n.id == "gomodel:test/r1")
        assert node.direction == ""
        contexts = {x["record_id"]: x for x in json.loads(node.source_contexts)}
        assert contexts["gomodel:test"]["direction"] == "left_to_right"
        assert contexts["gomodel:other"]["direction"] == "right_to_left"
        assert contexts["gomodel:other"]["label"] == "reverse pathway flow"


def test_typed_and_legacy_proteins_can_have_cofactors(record):
    record["participants"][0] = {
        "id": "CHEBI:18420", "label": "magnesium(2+)", "category": "cofactor",
    }
    record["participants"][1] = {"id": "UniProtKB:P00001", "label": "enzyme"}
    record["mechanistic_edges"][0].update(
        subject="UniProtKB:P00001", predicate="has_cofactor", object="CHEBI:18420",
    )
    validate_record(record)
    for category in ("protein", "complex"):
        record["participants"][1]["category"] = category
        validate_record(record)


def test_kgx_preserves_alternative_cofactor_qualification(record):
    record["participants"] = [
        {"id": "UniProtKB:P9WK17", "label": "malate synthase G", "category": "protein"},
        {"id": "CHEBI:29035", "label": "manganese(2+)", "category": "cofactor"},
    ]
    evidence = {
        "reference_id": "gomodel:test",
        "source_assertion": (
            "Mn(2+) can replace Mg(2+); these are alternatives, not joint requirements."
        ),
        "source_locator": "comments[commentType='COFACTOR'].note",
    }
    record["mechanistic_edges"][0].update(
        subject="UniProtKB:P9WK17", predicate="has_cofactor", object="CHEBI:29035",
        evidence=[evidence], description="Alternative catalytic metal.",
    )
    edge = kgx_edges([validate_record(record)])[0]
    assert json.loads(edge.evidence) == [evidence]
    assert edge.description == "Alternative catalytic metal."
