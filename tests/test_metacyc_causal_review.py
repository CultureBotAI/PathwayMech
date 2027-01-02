"""Regressions for source-verified chemistry and qualified protein context."""

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def record(slug):
    return yaml.safe_load((ROOT / "data/pathways" / f"{slug}.yaml").read_text())


def triples(data):
    return {(e["subject"], e["predicate"], e["object"]) for e in data["mechanistic_edges"]}


def test_glyoxylate_cycle_regenerates_oxaloacetate():
    edges = triples(record("glyoxylate-cycle"))
    assert ("RHEA:21433", "produces", "CHEBI:16452") in edges
    assert ("CHEBI:16452", "consumes", "RHEA:16846") in edges
    # Oxaloacetate is the explicitly supported shared intermediate closing the cycle.
    assert ("RHEA:21433", "provides_input_for", "RHEA:16846") in edges
    assert ("RHEA:10229", "produces", "CHEBI:16383") in edges
    assert ("CHEBI:16383", "consumes", "RHEA:22145") in edges


def test_tryptophan_synthase_scopes_indole_steps_under_overall_reaction():
    data = record("l-tryptophan-biosynthesis")
    edges = triples(data)
    assert ("EC:4.2.1.20", "catalyzes", "RHEA:10533") in edges
    for component in ("RHEA:14082", "RHEA:26435"):
        assert (component, "part_of", "RHEA:10533") in edges
        assert ("EC:4.2.1.20", "catalyzes", component) not in edges
    assert ("RHEA:14082", "produces", "CHEBI:16881") in edges
    assert ("CHEBI:16881", "consumes", "RHEA:26435") in edges
    assert ("RHEA:14082", "provides_input_for", "RHEA:26435") in edges


def test_spontaneous_decomposition_is_not_assigned_to_upstream_enzyme():
    edges = triples(record("l-isoleucine-biosynthesis-i-from-threonine"))
    # Rhea assigns this EC class to the overall ammonia-lyase reaction.
    assert ("EC:4.3.1.19", "catalyzes", "RHEA:22109") in edges
    for component in ("RHEA:40676", "RHEA:39968", "RHEA:39976"):
        assert ("EC:4.3.1.19", "catalyzes", component) not in edges
        assert (component, "part_of", "RHEA:22109") in edges
    assert ("RHEA:40676", "produces", "CHEBI:48306") in edges
    assert ("RHEA:39968", "produces", "CHEBI:76545") in edges


def test_reference_strain_mutant_and_cluster_disagreement_are_not_overstated():
    for slug in ("l-valine-biosynthesis", "l-isoleucine-biosynthesis-i-from-threonine"):
        data = record(slug)
        assert "UniProtKB:P0DP90" not in {n["id"] for n in data["participants"]}
        edges = triples(data)
        assert ("UniProtKB:P05791", "has_cofactor", "CHEBI:30408") in edges
        assert ("UniProtKB:P05791", "has_cofactor", "CHEBI:190135") not in edges


def test_feedback_targets_assayed_entity_and_preserves_opposite_valine_effects():
    data = record("l-isoleucine-biosynthesis-i-from-threonine")
    edges = triples(data)
    assert ("CHEBI:57762", "activates", "UniProtKB:P04968") in edges
    # Barak et al. assayed AHAS III, not an isolated IlvI subunit.
    assert ("CHEBI:57762", "inhibits", "MetaCyc:ACETOLACTSYNIII-CPLX") in edges
    assert ("CHEBI:57762", "inhibits", "UniProtKB:P00893") not in edges
    assert ("CHEBI:58045", "inhibits", "UniProtKB:P04968") in edges
    inhibition = next(
        e for e in data["mechanistic_edges"]
        if (e["subject"], e["predicate"], e["object"])
        == ("CHEBI:57762", "inhibits", "MetaCyc:ACETOLACTSYNIII-CPLX")
    )
    assert any(e["reference_id"] == "PMID:3301814" for e in inhibition["evidence"])
    assert any(q["endpoint"] == "object" for q in inhibition["endpoint_qualifiers"])


def test_air_carboxylation_has_bacterial_primary_evidence():
    data = record("inosine-5-phosphate-biosynthesis-ii")
    assert data["taxa"][0]["id"] == "NCBITaxon:158"
    edge = next(
        e
        for e in data["mechanistic_edges"]
        if e["subject"] == "EC:4.1.1.21" and e["predicate"] == "catalyzes"
    )
    assert edge["object"] == "RHEA:10794"
    # The original supplement directly assays the forward reaction; the indexed
    # main-article abstract alone does not describe those experimental details.
    assert any(
        e["reference_id"] == "DOI:10.1021/bi102033a.s001"
        and "Figure S3" in e["source_locator"]
        for e in edge["evidence"]
    )
