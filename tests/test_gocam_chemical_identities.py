"""Independent biochemical regression checks for repaired GO-CAM imports."""

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def record(slug):
    return yaml.load((ROOT / "data/pathways" / f"{slug}.yaml").read_text(), Loader=yaml.CSafeLoader)


def edges(data):
    return {(e["subject"], e["predicate"], e["object"]) for e in data["mechanistic_edges"]}


def test_fox2_stereochemistry_and_distinct_diene_eci1_chemistry():
    data = record("fatty-acid-oxidation-pathway")
    graph = edges(data)
    assert ("RHEA:26528", "has_output", "CHEBI:57319") in graph
    assert ("RHEA:32712", "has_input", "CHEBI:57319") in graph
    assert "CHEBI:15455" not in {n["id"] for n in data["participants"]}
    assert ("RHEA:45241", "has_input", "CHEBI:85110") in graph
    assert ("RHEA:45241", "has_output", "CHEBI:85111") in graph
    # Cis-3 and trans-3 substrates are distinct; both yield the trans-2 class.
    for activity, substrate in [
        ("RHEA:45901", "CHEBI:85489"),
        ("RHEA:45229", "CHEBI:58521"),
    ]:
        assert ("SGD:S000004274", "enables", activity) in graph
        assert (activity, "has_input", substrate) in graph
        assert (activity, "has_output", "CHEBI:85097") in graph
        assert (activity, "provides_input_for", "RHEA:26528") in graph
    assert ("RHEA:45901", "has_input", "CHEBI:58521") not in graph
    assert ("RHEA:45229", "has_input", "CHEBI:85489") not in graph


def test_diene_has_evidenced_alternative_routes_to_fox2_and_sps19():
    data = record("fatty-acid-oxidation-pathway")
    graph = edges(data)
    branches = {
        edge["object"]: edge
        for edge in data["mechanistic_edges"]
        if edge["subject"] == "RHEA:45241"
        and edge["predicate"] == "provides_input_for"
    }
    # Trans/trans diene can enter hydration directly or be reduced before
    # trans-3 isomerization. Neither route equates it with a cis-3 monoene.
    assert set(branches) == {"RHEA:26528", "RHEA:45913"}
    assert ("RHEA:45913", "provides_input_for", "RHEA:45229") in graph
    assert ("RHEA:45913", "provides_input_for", "RHEA:45901") not in graph
    for edge in branches.values():
        assert "conditional" in edge["description"].lower()
        assert any(ev["reference_id"] == "PMID:15904873" for ev in edge["evidence"])
        assert any(ev["reference_id"] == "CHEBI:85111" for ev in edge["evidence"])
    assert any(
        ev["reference_id"] == "PMID:11032827"
        for ev in branches["RHEA:26528"]["evidence"]
    )


def test_dci1_conflicting_assays_do_not_assign_a_native_catalyst_or_compartment():
    data = record("fatty-acid-oxidation-pathway")
    graph = edges(data)
    assert not any(
        subject == "SGD:S000005706"
        and predicate in {"enables", "catalyzes"}
        and target == "RHEA:45241"
        for subject, predicate, target in graph
    )
    assert ("RHEA:45241", "occurs_in", "GO:0005777") not in graph
    assert ("SGD:S000005706", "located_in", "GO:0005777") in graph
    membership = next(
        edge for edge in data["mechanistic_edges"]
        if (edge["subject"], edge["predicate"], edge["object"])
        == ("RHEA:45241", "part_of", "GO:0019395")
    )
    citations = {ev["reference_id"] for ev in membership["evidence"]}
    assert {"PMID:10455114", "PMID:19830908"} <= citations
    assert "MBP-Yor180c" in membership["description"]
    assert "C20/C6" in membership["description"]
    assert "C8" in membership["description"]


def test_eci1_trans_activity_retains_recombinant_construct_scope():
    data = record("fatty-acid-oxidation-pathway")
    edge = next(
        edge for edge in data["mechanistic_edges"]
        if (edge["subject"], edge["predicate"], edge["object"])
        == ("SGD:S000004274", "enables", "RHEA:45229")
    )
    assert any(
        ev["reference_id"] == "PMID:9813046" for ev in edge["evidence"]
    )
    assert any(
        qualifier["endpoint"] == "subject"
        and qualifier["kind"] == "experimental_construct"
        and "M25I" in qualifier["description"]
        and any(ev["reference_id"] == "PMID:9813046" for ev in qualifier["evidence"])
        for qualifier in edge["endpoint_qualifiers"]
    )


def test_mae1_retains_decarboxylation_and_does_not_become_malate_dehydrogenase():
    data = record("gluconeogenesis-i")
    graph = edges(data)
    mae = "SGD:S000001512"
    activities = {o for s, p, o in graph if s == mae and p == "enables"}
    assert activities == {"gomodel:1.1.1.39-RXN"}
    assert ("gomodel:1.1.1.39-RXN", "has_output", "CHEBI:15361") in graph
    assert ("gomodel:1.1.1.39-RXN", "has_output", "CHEBI:16526") in graph
    assert ("gomodel:MALATE-DEH-RXN", "has_output", "CHEBI:16452") in graph


def test_aro8_transamination_has_one_amino_donor_on_each_side():
    graph = edges(record("tryptophan-degradation"))
    aid = "gomodel:TRYPTOPHAN-AMINOTRANSFERASE-RXN"
    assert (aid, "has_input", "CHEBI:57912") in graph
    assert (aid, "has_input", "CHEBI:16810") in graph
    assert (aid, "has_output", "CHEBI:29985") in graph
    assert (aid, "has_output", "CHEBI:17640") in graph
    assert (aid, "has_input", "CHEBI:29985") not in graph


def test_psa1_uses_triphosphate_donor_and_diphosphate_leaving_group():
    graph = edges(record("dolichyl-phosphate-d-mannose-biosynthesis"))
    assert ("RHEA:15230", "has_input", "CHEBI:37565") in graph
    assert ("RHEA:15230", "has_output", "CHEBI:33019") in graph
    assert ("RHEA:15230", "has_output", "CHEBI:57527") in graph
    assert ("RHEA:15230", "has_input", "CHEBI:58189") not in graph


def test_arg2_and_arg7_acetyl_glutamate_labels_have_located_independent_evidence():
    data = record("l-arginine-biosynthesis-ii-acetyl-cycle")
    for aid, protein in [
        ("gomodel:N-ACETYLTRANSFER-RXN", "P40360"),
        ("gomodel:YeastPathways_ARGSYNBSUB-PWY/6a4c244800000704", "Q04728"),
    ]:
        node = next(n for n in data["reactions"] if n["id"] == aid)
        assert "glutamate" in node["label"] and "methionine" not in node["label"]
        edge = next(
            e
            for e in data["mechanistic_edges"]
            if e["predicate"] == "enables" and e["object"] == aid
        )
        assert any(
            ev["reference_id"] == f"UniProtKB:{protein}"
            and "acetylglutamate" in ev.get("source_assertion", "").lower()
            and ev["source_locator"].startswith(
                f"https://rest.uniprot.org/uniprotkb/{protein}.json#/comments/"
            )
            for ev in edge["evidence"]
        )
        material_roles = [
            e for e in data["mechanistic_edges"]
            if e["subject"] == aid and e["predicate"] in {"has_input", "has_output"}
        ]
        assert {(e["predicate"], e["object"]): e["coefficient"] for e in material_roles} == {
            ("has_input", "CHEBI:29985"): 1,  # L-glutamate
            ("has_input", "CHEBI:57288"): 1,  # Acetyl-CoA
            ("has_output", "CHEBI:44337"): 1,  # N-acetyl-L-glutamate
            ("has_output", "CHEBI:57287"): 1,  # Coenzyme A
            ("has_output", "CHEBI:15378"): 1,
        }
        # Formal reaction evidence belongs to the chemical roles, independently of the catalyst.
        assert all(any(
            ev["reference_id"] == "RHEA:24293"
            and "http://rdf.rhea-db.org/24293" in ev["source_locator"]
            and "http://rdf.rhea-db.org/Compound_" in ev["source_locator"]
            for ev in role["evidence"]
        ) for role in material_roles)


def test_yeast_datp_retains_diphosphate_route_without_unenabled_class_iii_branch():
    data = record("adenosine-deoxyribonucleotides-de-novo-biosynthesis-ii")
    graph = edges(data)
    assert not any("gomodel:RXN0-745" in (s, o) for s, _, o in graph)
    assert ("gomodel:ADPREDUCT-RXN", "has_output", "CHEBI:57667") in graph
    assert ("gomodel:DADPKIN-RXN", "has_output", "CHEBI:61404") in graph
    assert any(r["id"] == "PMID:6370695" for r in data["references"])


def test_coq1_net_elongation_preserves_six_unit_product():
    data = record("hexaprenyl-diphosphate-biosynthesis")
    activity = next(r for r in data["reactions"] if r["id"] == "RHEA:27559")
    assert "all-trans-hexaprenyl diphosphate" in activity["label"]
    assert (activity["id"], "has_output", "CHEBI:58179") in edges(data)
    assert ("SGD:S000000207", "enables", activity["id"]) in edges(data)
    material_roles = {
        (edge["predicate"], edge["object"]): edge["coefficient"]
        for edge in data["mechanistic_edges"]
        if edge["subject"] == activity["id"]
        and edge["predicate"] in {"has_input", "has_output"}
    }
    assert material_roles == {
        ("has_input", "CHEBI:175763"): 1,  # C15 farnesyl diphosphate
        ("has_input", "CHEBI:128769"): 3,  # Three C5 isopentenyl units
        ("has_output", "CHEBI:58179"): 1,  # C30 hexaprenyl diphosphate
        ("has_output", "CHEBI:33019"): 3,
    }
