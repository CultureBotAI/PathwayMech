"""Regression tests for the native Rhea material checks in the oxalate checker (issue #840).

Each mutation changes one claim in the record or in the hash-pinned native projection and
must be rejected by the guard named in its message, not by an earlier, unrelated failure.
"""

import copy
import json
import re
import runpy
import subprocess
import sys
from functools import lru_cache
from pathlib import Path

import pytest
import yaml

REPO = Path(__file__).resolve().parents[1]
CHECKER = REPO / "scripts/adhoc/verify_oxalate_catabolism_evidence_20261201.py"
RECORD = REPO / "data/pathways/oxalate-catabolic-process.yaml"
RHEA = "http://rdf.rhea-db.org/"
LEFT = RHEA + "16545_L"
RIGHT = RHEA + "16545_R"
FORMYL_COA = RHEA + "Participant_16545_compound_4107"
FIXTURE_EDGE = "oxalate-catabolism-edge-001"
FIXTURE_REACTION = "RHEA:16546"
# "reordered" reverses the record's lists: no claim changes, so no result may change (#859).
ORDERS = ("committed", "reordered")


@lru_cache(maxsize=1)
def checker():
    return runpy.run_path(str(CHECKER))


@lru_cache(maxsize=1)
def native_inputs():
    projection = checker()["rhea_projection"](REPO / checker()["RHEA_RDF"])
    record = yaml.safe_load(RECORD.read_text(encoding="utf-8"))
    # Use the JSON report representation, so native pairs are mutable lists.
    return json.loads(json.dumps(projection)), record


def inputs(order="committed"):
    projection, record = copy.deepcopy(native_inputs())
    if order == "reordered":
        for key in ("mechanistic_edges", "reactions", "references"):
            record[key].reverse()
    return projection, record


def check(projection, record):
    return checker()["rhea_checks"](projection, record)


def only(rows, key, value):
    found = [row for row in rows if row.get(key) == value]
    assert len(found) == 1, f"expected one row with {key} {value}, found {len(found)}"
    return found[0]


def fixture_edge(record, edge_id=FIXTURE_EDGE):
    return only(record["mechanistic_edges"], "id", edge_id)


def fixture_evidence(record):
    return only(fixture_edge(record)["evidence"], "reference_id", FIXTURE_REACTION)


def fixture_reaction(record):
    return only(record["reactions"], "id", FIXTURE_REACTION)


def edit_locator(record, old, new):
    evidence = fixture_evidence(record)
    assert old in evidence["source_locator"]
    evidence["source_locator"] = evidence["source_locator"].replace(old, new)


def replace_pair(projection, uri, old, new):
    pairs = projection["descriptions"][uri]["pairs"]
    pairs[pairs.index(old)] = new


MUTATIONS = {}


def mutation(message):
    def register(mutate):
        MUTATIONS[mutate.__name__.removeprefix("mutate_")] = (mutate, message)
        return mutate
    return register


@mutation("Locator coefficient mismatch")
def mutate_coefficient(projection, record):
    fixture_edge(record)["coefficient"] = 2


@mutation("Invalid edge coefficient")
def mutate_boolean_coefficient(projection, record):
    fixture_edge(record)["coefficient"] = True


@mutation(f"Material edge {FIXTURE_EDGE}: coefficient must be stated explicitly")
def mutate_missing_coefficient(projection, record):
    # Only the record coefficient goes; the locator and the native RDF still say 1 (#858).
    del fixture_edge(record)["coefficient"]


@mutation("Native side does not contain this participant with this coefficient")
def mutate_consistent_wrong_coefficient(projection, record):
    fixture_edge(record)["coefficient"] = 2
    edit_locator(record, "/rh:contains1[", "/rh:contains2[")


@mutation("Locator reaction or side mismatch")
def mutate_locator_side(projection, record):
    edit_locator(record, "/rh:substrates;", "/rh:products;")


@mutation("Locator reaction or side mismatch")
def mutate_locator_reaction(projection, record):
    edit_locator(record, "/16546']", "/19334']")


@mutation("Locator side URI mismatch")
def mutate_side_uri(projection, record):
    edit_locator(record, "16545_L", "16545_R")


@mutation("Native side does not contain this participant with this coefficient")
def mutate_participant_cross_side(projection, record):
    edit_locator(record, "Participant_16545_compound_4107", "Participant_16545_compound_2599")


@mutation("Native side does not contain this participant with this coefficient")
def mutate_participant_other_reaction(projection, record):
    edit_locator(record, "Participant_16545_compound_4107", "Participant_19333_compound_4107")


@mutation("Native chemical identity mismatch")
def mutate_participant_same_side(projection, record):
    edit_locator(record, "Participant_16545_compound_4107", "Participant_16545_compound_1295")


@mutation("Native chemical identity mismatch")
def mutate_chemical_identity(projection, record):
    fixture_edge(record)["subject"] = "CHEBI:57388"


@mutation("Expected an exact ChEBI participant")
def mutate_chemical_not_chebi(projection, record):
    fixture_edge(record)["subject"] = "PUBCHEM.COMPOUND:1"


@mutation("Expected one matching Rhea material evidence item")
def mutate_missing_evidence(projection, record):
    fixture_edge(record)["evidence"] = []


@mutation("Expected one matching Rhea material evidence item")
def mutate_duplicate_evidence(projection, record):
    fixture_edge(record)["evidence"].append(copy.deepcopy(fixture_evidence(record)))


@mutation("Expected one matching Rhea material evidence item")
def mutate_reference_id(projection, record):
    fixture_evidence(record)["reference_id"] = "RHEA:16545"


@mutation("Unsupported or missing Rhea material locator")
def mutate_locator_syntax(projection, record):
    fixture_evidence(record)["source_locator"] += " ignored second path"


@mutation("Material edge cites an undeclared Rhea reaction")
def mutate_undeclared_reaction(projection, record):
    fixture_edge(record)["object"] = "RHEA:16547"


@mutation("do not cover each native reaction side exactly")
def mutate_missing_edge(projection, record):
    record["mechanistic_edges"].remove(fixture_edge(record))


@mutation("do not cover each native reaction side exactly")
def mutate_duplicate_edge(projection, record):
    extra = copy.deepcopy(fixture_edge(record))
    extra["id"] += "-duplicate"
    record["mechanistic_edges"].append(extra)


@mutation("Rhea reference hash mismatch")
def mutate_reference_hash(projection, record):
    reference = next(r for r in record["references"] if r["id"] == "RHEA:16546")
    reference["source_sha256"] = "0" * 64


@mutation("Unexpected scoped Rhea reactions")
def mutate_extra_scoped_reaction(projection, record):
    record["reactions"].append({"id": "RHEA:16547", "direction": "left_to_right"})


@mutation("Record direction is not left_to_right")
def mutate_record_direction(projection, record):
    fixture_reaction(record)["direction"] = "right_to_left"


def declare_twice(rows, conflict, before):
    """Insert a conflicting copy of the FIXTURE_REACTION row just before or after it (#857)."""
    good = only(rows, "id", FIXTURE_REACTION)
    index = rows.index(good) + (0 if before else 1)
    rows.insert(index, {**copy.deepcopy(good), **conflict})


@mutation("Duplicate Rhea reference declaration: RHEA:16546")
def mutate_duplicate_reference_conflict_first(projection, record):
    declare_twice(record["references"], {"source_sha256": "1" * 64}, before=True)


@mutation("Duplicate Rhea reference declaration: RHEA:16546")
def mutate_duplicate_reference_conflict_last(projection, record):
    declare_twice(record["references"], {"source_sha256": "1" * 64}, before=False)


@mutation("Duplicate Rhea reaction declaration: RHEA:16546")
def mutate_duplicate_reaction_conflict_first(projection, record):
    declare_twice(record["reactions"], {"direction": "right_to_left"}, before=True)


@mutation("Duplicate Rhea reaction declaration: RHEA:16546")
def mutate_duplicate_reaction_conflict_last(projection, record):
    declare_twice(record["reactions"], {"direction": "right_to_left"}, before=False)


def append_reversed_copy(record, edge_id):
    """Add a copy of a valid edge with its endpoints exchanged; the original stays (#861)."""
    reversed_edge = copy.deepcopy(fixture_edge(record, edge_id))
    reversed_edge["id"] += "-reversed"
    reversed_edge["subject"], reversed_edge["object"] = (
        reversed_edge["object"], reversed_edge["subject"])
    record["mechanistic_edges"].append(reversed_edge)


@mutation("Material edge oxalate-catabolism-edge-001-reversed has scoped reaction RHEA:16546 "
          "on the wrong end of consumes")
def mutate_extra_reversed_consumes_edge(projection, record):
    append_reversed_copy(record, FIXTURE_EDGE)


@mutation("Material edge oxalate-catabolism-edge-003-reversed has scoped reaction RHEA:16546 "
          "on the wrong end of produces")
def mutate_extra_reversed_produces_edge(projection, record):
    append_reversed_copy(record, "oxalate-catabolism-edge-003")


@mutation("Rhea projection hash mismatch")
def mutate_projection_hash(projection, record):
    projection["sha256"] = "0" * 64


@mutation("Native reaction accession mismatch")
def mutate_native_accession(projection, record):
    replace_pair(projection, RHEA + "16546",
                 ["rh:accession", "RHEA:16546"], ["rh:accession", "RHEA:16547"])


@mutation("Native directed reaction is not left-to-right")
def mutate_native_direction(projection, record):
    replace_pair(projection, RHEA + "16546", ["rh:substrates", LEFT], ["rh:substrates", RIGHT])
    replace_pair(projection, RHEA + "16546", ["rh:products", RIGHT], ["rh:products", LEFT])


@mutation("Native side does not contain this participant with this coefficient")
def mutate_native_contains_coefficient(projection, record):
    replace_pair(projection, LEFT, ["rh:contains1", FORMYL_COA], ["rh:contains2", FORMYL_COA])


@mutation("Unsupported native stoichiometry tag")
def mutate_native_noninteger_stoichiometry(projection, record):
    # The tag guard runs before any edge is read, so the rename alone trips it. The edge
    # is also removed so that a checker which merely skipped the tag would accept this.
    replace_pair(projection, LEFT, ["rh:contains1", FORMYL_COA], ["rh:containsN", FORMYL_COA])
    record["mechanistic_edges"].remove(fixture_edge(record))


@mutation("Native side participant lists disagree")
def mutate_native_generic_listing(projection, record):
    projection["descriptions"][LEFT]["pairs"].remove(["rh:contains", FORMYL_COA])


@mutation("Compound projection link mismatch")
def mutate_native_compound_link(projection, record):
    projection["descriptions"][FORMYL_COA]["compound"]["uri"] += "-wrong"


@mutation("Native chemical identity mismatch")
def mutate_native_chebi(projection, record):
    pairs = projection["descriptions"][FORMYL_COA]["compound"]["pairs"]
    old = ["rh:chebi", "http://purl.obolibrary.org/obo/CHEBI_57376"]
    pairs[pairs.index(old)] = ["rh:chebi", "http://purl.obolibrary.org/obo/CHEBI_57388"]


@pytest.mark.parametrize("order", ORDERS)
def test_mutations_target_the_formyl_coa_substrate_edge(order):
    _, record = inputs(order)
    edge = fixture_edge(record)
    assert (edge["subject"], edge["predicate"], edge["object"]) == (
        "CHEBI:57376", "consumes", FIXTURE_REACTION)
    locator = fixture_evidence(record)["source_locator"]
    assert "16545_L" in locator
    assert "Participant_16545_compound_4107" in locator
    assert fixture_reaction(record)["direction"] == "left_to_right"


@pytest.mark.parametrize("order", ORDERS)
def test_native_projection_accepts_all_eight_material_edges(order):
    projection, record = inputs(order)
    result = check(projection, record)
    by_edge = sorted(result, key=lambda r: r["edge"])
    assert by_edge == sorted(check(*inputs()), key=lambda r: r["edge"])
    assert len(result) == 8
    assert {r["reaction"] for r in result} == {"RHEA:16546", "RHEA:19334"}
    assert {(r["reaction"], r["side"], r["chemical_id"]) for r in result} == {
        ("RHEA:16546", "substrates", "CHEBI:57376"), ("RHEA:16546", "substrates", "CHEBI:30623"),
        ("RHEA:16546", "products", "CHEBI:57388"), ("RHEA:16546", "products", "CHEBI:15740"),
        ("RHEA:19334", "substrates", "CHEBI:57388"), ("RHEA:19334", "substrates", "CHEBI:15378"),
        ("RHEA:19334", "products", "CHEBI:57376"), ("RHEA:19334", "products", "CHEBI:16526"),
    }
    assert all(r["coefficient"] == 1 and r["verified"] for r in result)


def test_material_edges_on_unscoped_reactions_stay_out_of_scope():
    # Scope guard for #861, which also holds on the pre-fix checker: only a scoped Rhea
    # reaction on the wrong end is rejected; other reactions are not this checker's to judge.
    projection, record = inputs()
    record["mechanistic_edges"] += [
        {"id": "unscoped-consumes", "subject": "CHEBI:57376", "predicate": "consumes",
         "object": "KEGG:R00001"},
        {"id": "unscoped-produces", "subject": "KEGG:R00001", "predicate": "produces",
         "object": "CHEBI:57388"},
        {"id": "unscoped-rhea-on-wrong-end", "subject": "RHEA:10000", "predicate": "consumes",
         "object": "KEGG:R00001"},
    ]
    assert sorted(check(projection, record), key=lambda r: r["edge"]) == sorted(
        check(*inputs()), key=lambda r: r["edge"])


@pytest.mark.parametrize("order", ORDERS)
@pytest.mark.parametrize("name", sorted(MUTATIONS))
def test_wrong_material_claim_is_rejected(name, order):
    mutate, message = MUTATIONS[name]
    projection, record = inputs(order)
    before = json.dumps((projection, record), sort_keys=True)
    mutate(projection, record)
    # JSON keeps the boolean-versus-integer distinction that Python equality hides.
    assert json.dumps((projection, record), sort_keys=True) != before
    with pytest.raises(ValueError, match=re.escape(message)):
        check(projection, record)


def run_checker(*args):
    return subprocess.run(
        [sys.executable, "-B", str(CHECKER), "--repo", str(REPO), *args],
        capture_output=True, text=True, timeout=300,
    )


def run_on_record(tmp_path, record, name):
    path = tmp_path / f"{name}-record.json"
    path.write_text(json.dumps(record), encoding="utf-8")
    return run_checker("--rhea", "--record", str(path))


def assert_fails_in_one_line(result, message):
    assert result.returncode == 1, result.stdout[-500:] + result.stderr[-500:]
    assert result.stdout == ""
    assert "Traceback" not in result.stderr
    assert result.stderr.splitlines() == ["Rhea material check failed: " + message]


def test_cli_reconciles_real_record_without_downloads():
    result = run_checker("--rhea", "--record", str(RECORD))
    assert result.returncode == 0, result.stderr
    report = json.loads(result.stdout)
    assert report["rhea_mode"] == "record_reconciliation"
    assert len(report["rhea_checks"]) == 8
    assert report["quote_mode"] == "skipped_no_downloads"
    assert "quotes" not in report
    assert "Quote checks skipped" in result.stderr


def test_cli_rejects_wrong_material_coefficient(tmp_path):
    _, record = inputs()
    fixture_edge(record)["coefficient"] = 2
    path = tmp_path / "wrong-coefficient-record.json"
    path.write_text(json.dumps(record), encoding="utf-8")
    result = run_checker("--rhea", "--record", str(path))
    assert result.returncode == 1, result.stdout[-500:] + result.stderr[-500:]
    assert "Rhea material check failed: Locator coefficient mismatch" in result.stderr
    assert "Traceback" not in result.stderr
    assert result.stdout == ""


def null_source_locator(record):
    fixture_evidence(record)["source_locator"] = None


def drop_object(record):
    del fixture_edge(record)["object"]


@pytest.mark.parametrize("field, malform", [
    ("source_locator", null_source_locator), ("object", drop_object),
])
def test_cli_reports_malformed_material_evidence_in_one_line(tmp_path, field, malform):
    # These inputs used to escape the handler as a TypeError or KeyError traceback (#860).
    _, record = inputs()
    malform(record)
    path = tmp_path / f"malformed-{field}-record.json"
    path.write_text(json.dumps(record), encoding="utf-8")
    result = run_checker("--rhea", "--record", str(path))
    assert result.returncode == 1, result.stdout[-500:] + result.stderr[-500:]
    assert result.stdout == ""
    assert "Traceback" not in result.stderr
    assert result.stderr.splitlines() == [
        f"Rhea material check failed: Material edge {FIXTURE_EDGE}: {field} must be a non-empty "
        "string"
    ]


def test_cli_rejects_material_edge_without_record_coefficient(tmp_path):
    # The locator and the native RDF still supply 1, but the record states nothing (#858).
    _, record = inputs()
    del fixture_edge(record)["coefficient"]
    result = run_on_record(tmp_path, record, "missing-coefficient")
    assert_fails_in_one_line(
        result, f"Material edge {FIXTURE_EDGE}: coefficient must be stated explicitly")


def append_evidence(record, item):
    """Add an item after the valid Rhea item on the fixture edge; return its index (#862)."""
    items = fixture_edge(record)["evidence"]
    items.append(item)
    return len(items) - 1


@pytest.mark.parametrize("reference_id", [None, 16546, [FIXTURE_REACTION]],
                         ids=["null", "integer", "list"])
def test_cli_rejects_malformed_evidence_identifier_beside_valid_rhea_item(
        tmp_path, reference_id):
    # These used to be dropped while the valid item still verified all eight edges (#862).
    _, record = inputs()
    malformed = {**copy.deepcopy(fixture_evidence(record)), "reference_id": reference_id}
    index = append_evidence(record, malformed)
    result = run_on_record(tmp_path, record, "malformed-evidence-identifier")
    assert_fails_in_one_line(
        result, f"Material edge {FIXTURE_EDGE} evidence[{index}]: reference_id must be a "
        "non-empty string")


def test_cli_accepts_non_rhea_evidence_beside_valid_rhea_item(tmp_path):
    # Passing control for #862: a well-formed literature item is not material evidence.
    _, record = inputs()
    catalysis = fixture_edge(record, "oxalate-catabolism-edge-009")["evidence"]
    append_evidence(record, copy.deepcopy(only(catalysis, "reference_id", "PMID:2361939")))
    result = run_on_record(tmp_path, record, "non-rhea-evidence")
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)["rhea_checks"] == check(*inputs())


def copied_evidence(record, reference_id):
    """Copy the fixture's Rhea item, or the record's own item with this literature id."""
    if reference_id == FIXTURE_REACTION:
        return copy.deepcopy(fixture_evidence(record))
    catalysis = fixture_edge(record, "oxalate-catabolism-edge-009")["evidence"]
    return copy.deepcopy(only(catalysis, "reference_id", reference_id))


@pytest.mark.parametrize("copied, reference_id", [
    (FIXTURE_REACTION, "   "),
    (FIXTURE_REACTION, " " + FIXTURE_REACTION),
    (FIXTURE_REACTION, "\t" + FIXTURE_REACTION),
    (FIXTURE_REACTION, FIXTURE_REACTION + " "),
    ("PMID:2361939", "PMID:2361939 "),
], ids=["spaces-only", "leading-space", "leading-tab", "trailing-space", "padded-pmid"])
def test_cli_rejects_blank_or_padded_evidence_identifier_beside_valid_rhea_item(
        tmp_path, copied, reference_id):
    # Blank and leading-padded identifiers used to miss the prefix test and be skipped while
    # the valid item verified all eight edges; a padded literature id was ignored (#870).
    _, record = inputs()
    malformed = {**copied_evidence(record, copied), "reference_id": reference_id}
    index = append_evidence(record, malformed)
    result = run_on_record(tmp_path, record, "padded-evidence-identifier")
    assert_fails_in_one_line(
        result, f"Material edge {FIXTURE_EDGE} evidence[{index}]: reference_id must not be "
        "blank or padded with whitespace")


def test_cli_rejects_padded_identifier_before_valid_rhea_item(tmp_path):
    _, record = inputs()
    item = {**fixture_evidence(record), "reference_id": " " + FIXTURE_REACTION}
    fixture_edge(record)["evidence"].insert(0, item)
    result = run_on_record(tmp_path, record, "padded-first-identifier")
    assert_fails_in_one_line(
        result, f"Material edge {FIXTURE_EDGE} evidence[0]: reference_id must not be "
        "blank or padded with whitespace")


@pytest.mark.parametrize("reference_id", ["RH EA:16546", "PMID:236 1939", "PMID:236\t1939"])
def test_rejects_internal_whitespace_before_classifying_evidence(reference_id):
    projection, record = inputs()
    fixture_edge(record)["evidence"].insert(0, {"reference_id": reference_id})
    with pytest.raises(ValueError) as caught:
        check(projection, record)
    assert str(caught.value) == (
        f"Material edge {FIXTURE_EDGE} evidence[0]: reference_id must not contain whitespace")


@pytest.mark.parametrize("predicate", ["", "   ", " consumes", "produces\t"])
def test_rejects_blank_or_padded_predicates_before_dispatch(predicate):
    projection, record = inputs()
    record["mechanistic_edges"].insert(0, {**fixture_edge(record), "id": "extra",
                                            "predicate": predicate})
    with pytest.raises(ValueError) as caught:
        check(projection, record)
    assert str(caught.value) == (
        "mechanistic_edges[0]: predicate must not be blank or padded with whitespace")


def test_accepts_unrelated_unpadded_predicate():
    projection, record = inputs()
    expected = check(projection, record)
    record["mechanistic_edges"].insert(0, {"id": "extra", "predicate": "catalyzes"})
    assert check(projection, record) == expected


LIST_PREDICATE_EDGE = {"id": "list-predicate", "subject": "CHEBI:57376",
                       "predicate": ["consumes"], "object": FIXTURE_REACTION}


@pytest.mark.parametrize("entry, problem", [
    (None, " must be a mapping"), (LIST_PREDICATE_EDGE, ": predicate must be a string"),
], ids=["null-entry", "list-predicate"])
def test_cli_reports_malformed_edge_entry_in_one_line(tmp_path, entry, problem):
    # With all eight valid edges present, these used to end in a traceback (#863).
    _, record = inputs()
    edges = record["mechanistic_edges"]
    edges.append(copy.deepcopy(entry))
    result = run_on_record(tmp_path, record, "malformed-edge-entry")
    assert_fails_in_one_line(result, f"mechanistic_edges[{len(edges) - 1}]{problem}")


@pytest.mark.parametrize("shape", ["null", "mapping"])
def test_cli_reports_non_list_mechanistic_edges_in_one_line(tmp_path, shape):
    # A null value, or the same edges keyed by id, used to end in a traceback (#863).
    _, record = inputs()
    edges = record["mechanistic_edges"]
    record["mechanistic_edges"] = None if shape == "null" else {e["id"]: e for e in edges}
    result = run_on_record(tmp_path, record, f"{shape}-mechanistic-edges")
    assert_fails_in_one_line(result, "mechanistic_edges must be a list")


@pytest.mark.parametrize("predicate", ["missing", "null"])
def test_cli_rejects_edge_without_predicate_in_one_line(tmp_path, predicate):
    # A checker that skipped a missing or null predicate as out of scope would still verify
    # the eight valid edges beside this entry; the other entry-shape tests cannot tell (#872).
    _, record = inputs()
    entry = {"id": f"{predicate}-predicate", "subject": "CHEBI:57376", "object": FIXTURE_REACTION}
    if predicate == "null":
        entry["predicate"] = None
    edges = record["mechanistic_edges"]
    edges.append(entry)
    result = run_on_record(tmp_path, record, f"{predicate}-predicate")
    assert_fails_in_one_line(
        result, f"mechanistic_edges[{len(edges) - 1}]: predicate must be a string")


@pytest.mark.parametrize("value", [None, 7, {"id": FIXTURE_REACTION}],
                         ids=["null", "integer", "mapping"])
@pytest.mark.parametrize("field", ["references", "reactions"])
def test_cli_reports_non_list_declarations_in_one_line(tmp_path, field, value):
    # Null and integer values used to end in a TypeError traceback (#864). A mapping already
    # failed in one line, but with a message that did not name the field.
    _, record = inputs()
    record[field] = value
    result = run_on_record(tmp_path, record, f"non-list-{field}")
    assert_fails_in_one_line(result, f"{field} must be a list")


@pytest.mark.parametrize("field, kind", [("references", "reference"), ("reactions", "reaction")])
def test_cli_reports_non_mapping_declaration_row_in_one_line(tmp_path, field, kind):
    # Not reproduced in #864: a row that is not a mapping already failed in one line before
    # the list guard was added. This pins that behaviour; it passes on both trees.
    _, record = inputs()
    record[field].append(FIXTURE_REACTION)
    result = run_on_record(tmp_path, record, f"non-mapping-{kind}-row")
    assert_fails_in_one_line(result, f"A {kind} declaration has no string id")


@pytest.mark.parametrize("declaration_id", [
    "", "   ", " " + FIXTURE_REACTION, FIXTURE_REACTION + "\t",
], ids=["empty", "blank", "leading", "trailing"])
@pytest.mark.parametrize("field", ["references", "reactions"])
def test_rejects_blank_or_padded_declarations_before_indexing(field, declaration_id):
    projection, record = inputs()
    genuine = only(record[field], "id", FIXTURE_REACTION)
    conflict = {"source_sha256": "0" * 64} if field == "references" else {
        "direction": "right_to_left"}
    record[field].insert(0, {**genuine, **conflict, "id": declaration_id})
    with pytest.raises(ValueError) as caught:
        check(projection, record)
    assert str(caught.value) == f"{field}[0]: id must not be blank or padded with whitespace"


def test_cli_projection_only_does_not_require_downloads():
    result = run_checker("--rhea")
    assert result.returncode == 0, result.stderr
    report = json.loads(result.stdout)
    assert report["rhea_mode"] == "projection_only"
    assert "rhea_checks" not in report
    assert "quote_mode" not in report


def run_quote_check(tmp_path, record):
    path = tmp_path / "record.json"
    path.write_text(json.dumps(record), encoding="utf-8")
    return run_checker("--record", str(path), "--downloads", str(tmp_path))


@pytest.mark.parametrize("edges, problem", [
    (None, "mechanistic_edges must be a list"),
    ([{}, None], "mechanistic_edges[1] must be a mapping"),
    ([{}, {"evidence": None}], "mechanistic_edges[1].evidence must be a list"),
    ([{}, {"evidence": [{}, None]}], "mechanistic_edges[1].evidence[1] must be a mapping"),
    ([{"evidence": [{"reference_id": None, "quote": "text"}]}],
     "mechanistic_edges[0].evidence[0]: reference_id must be a non-empty string"),
    ([{"evidence": [{"reference_id": "PMID:1", "quote": []}]}],
     "mechanistic_edges[0].evidence[0]: quote must be a string"),
    ([{"evidence": [{"reference_id": "PMID:1", "quote": "text"}]}],
     "mechanistic_edges[0]: id must be a non-empty string"),
])
def test_quote_cli_reports_malformed_nested_field(tmp_path, edges, problem):
    result = run_quote_check(tmp_path, {"mechanistic_edges": edges})
    assert result.returncode == 1
    assert result.stdout == ""
    assert result.stderr.splitlines() == [f"Quote check failed: {problem}"]


@pytest.mark.parametrize("reference_id, problem", [
    ("", "must be a non-empty string"),
    ("   ", "must not be blank or padded with whitespace"),
    (" PMID:1", "must not be blank or padded with whitespace"),
    ("PMID:1 ", "must not be blank or padded with whitespace"),
    ("PM ID:1", "must not contain whitespace"),
    ("PMID:1 2", "must not contain whitespace"),
])
def test_quote_cli_validates_raw_identifier_before_prefix_and_lookup(
        tmp_path, reference_id, problem):
    items = [{"reference_id": reference_id, "quote": "text"}, {"reference_id": "PMID:1"}]
    record = {"mechanistic_edges": [{}, {"id": "e", "evidence": items}]}
    result = run_quote_check(tmp_path, record)
    assert result.returncode == 1
    assert result.stdout == ""
    assert result.stderr.splitlines() == [
        f"Quote check failed: mechanistic_edges[1].evidence[0]: reference_id {problem}"]


def write_quote_cache(tmp_path):
    cache = tmp_path / "epmc-1"
    cache.mkdir()
    (cache / "core.json").write_text(json.dumps({
        "resultList": {"result": [{"abstractText": "The abstract has some words."}]},
    }), encoding="utf-8")


@pytest.mark.parametrize("field, value, problem", [
    ("quote", None, "quote must be a string"),
    ("quote", "", "quote must not be blank"),
    ("quote", " ", "quote must not be blank"),
    ("quote", "\t\n", "quote must not be blank"),
    ("quote", 12, "quote must be a string"),
    ("reference_id", "PMID:", "reference_id must contain ASCII digits after PMID:"),
    ("reference_id", "PMID:x", "reference_id must contain ASCII digits after PMID:"),
    ("reference_id", "PMID:1x", "reference_id must contain ASCII digits after PMID:"),
    ("reference_id", "PMID:１２", "reference_id must contain ASCII digits after PMID:"),
], ids=["null", "empty", "space", "tab-newline", "number", "empty-pmid", "letter-pmid",
        "mixed-pmid", "unicode-pmid"])
def test_quote_cli_rejects_invalid_quote_or_pmid(tmp_path, field, value, problem):
    write_quote_cache(tmp_path)
    valid = {"reference_id": "PMID:1", "quote": "some words"}
    evidence = [valid, {"reference_id": "OTHER:2"}, {**valid, field: value}]
    record = {"mechanistic_edges": [{}, {"id": "e", "evidence": evidence}]}
    result = run_quote_check(tmp_path, record)
    assert result.returncode == 1
    assert result.stdout == ""
    assert result.stderr.splitlines() == [
        f"Quote check failed: mechanistic_edges[1].evidence[2]: {problem}"]


@pytest.mark.parametrize("quote, matches", [("some words", True), ("absent", False),
                                           (" some words ", False)])
def test_quote_cli_reports_exact_substring(tmp_path, quote, matches):
    write_quote_cache(tmp_path)
    evidence = [{"reference_id": "OTHER:1", "quote": "elsewhere"},
                {"reference_id": "PMID:1"}, {"reference_id": "PMID:1", "quote": quote}]
    result = run_quote_check(tmp_path, {"mechanistic_edges": [{"id": "e", "evidence": evidence}]})
    assert result.returncode == (0 if matches else 1)
    assert result.stderr == ""
    assert json.loads(result.stdout) == {
        "quote_mode": "checked", "quotes": [
            {"edge": "e", "pmid": "1", "quote": quote, "exact_substring": matches,
             "length": len(quote)}],
    }


@pytest.mark.parametrize("record", [None, [], "scalar"], ids=["null", "list", "scalar"])
@pytest.mark.parametrize("mode", ["rhea", "quotes"])
def test_cli_rejects_non_mapping_record_root(tmp_path, record, mode):
    if mode == "rhea":
        result = run_on_record(tmp_path, record, "non-mapping")
    else:
        result = run_quote_check(tmp_path, record)
    assert result.returncode == 1
    assert result.stdout == ""
    assert result.stderr.splitlines() == ["Record root must be a mapping"]


def test_cli_quote_only_mode_requires_downloads():
    result = run_checker("--record", str(RECORD))
    assert result.returncode == 2
    assert "needs --downloads" in result.stderr


def test_cli_requires_something_to_check():
    result = run_checker()
    assert result.returncode == 2
    assert "nothing to check" in result.stderr
