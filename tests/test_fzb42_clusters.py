"""Keep the reviewed FZB42 cluster scope and reproducible authority inputs."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
import yaml

from pathwaymech.kgx import kgx_edges, kgx_nodes
from pathwaymech.schema import validate_records

ROOT = Path(__file__).resolve().parents[1]
CASES = [
    (
        "surfactin", "2026-11-26", "MIBiG:BGC0000433",
        {"CAE02630.1", "CAE02631.1", "CAE02633.1"},
    ),
    (
        "bacillomycin", "2026-11-27", "MIBiG:BGC0001090",
        {"ABS74179.1", "ABS74180.1", "ABS74181.1", "ABS74182.1"},
    ),
]


def record(name):
    return yaml.safe_load(
        (ROOT / "data/pathways" / f"{name}-biosynthetic-gene-cluster.yaml").read_text()
    )


@pytest.mark.parametrize("name,date,cluster,accessions", CASES)
def test_fzb42_protein_input_is_in_standard_rebuild_manifest(name, date, cluster, accessions):
    key = f"{name}-genbank-{date}"
    manifest = json.loads((ROOT / "conf/identifier_sources.json").read_text())
    matches = [entry for entry in manifest if entry["key"] == key]
    assert len(matches) == 1, f"standard rebuild must declare {key} exactly once"
    original = json.loads(
        (ROOT / "research/discovery" / f"{date}-{name}-authorities.json").read_text()
    )
    expected = next(entry for entry in original if entry["key"] == key)
    assert matches[0] == expected
    assert matches[0]["kind"] == "ncbi-protein-xml"
    refs = {ref["id"]: ref for ref in record(name)["references"]}
    for accession in accessions:
        assert refs[f"NCBIProtein:{accession}"]["source_sha256"] == matches[0]["sha256"]
        assert accession in matches[0]["url"]
    mibig = [entry for entry in manifest if entry["key"] == "mibig-4.0"]
    assert len(mibig) == 1
    assert refs[cluster]["source_sha256"] == mibig[0]["sha256"]


@pytest.mark.parametrize("name,date,cluster,accessions", CASES)
def test_cluster_genetic_evidence_stays_scoped(name, date, cluster, accessions):
    data = record(name)
    assert data["taxa"] == [{"id": "NCBITaxon:326423", "label": "Bacillus velezensis FZB42"}]
    assert "Bacillus amyloliquefaciens FZB42" in data["description"]
    assert data["reactions"] == []
    assert {node["id"] for node in data["participants"]} == {
        f"NCBIProtein:{accession}" for accession in accessions
    }
    assert len(data["mechanistic_edges"]) == len(accessions)
    knockout = "srfAA-component" if name == "surfactin" else "bmyA-component"
    for edge in data["mechanistic_edges"]:
        assert edge["predicate"] == "enables" and edge["object"] == cluster
        primary = [e for e in edge["evidence"] if e["reference_id"] == "PMID:14762003"]
        assert bool(primary) == (edge["id"] == knockout)
        if primary:
            assert "cluster involvement, not" in edge["description"]
            assert "sufficiency" in edge["description"]
            assert "polar effects" in edge["description"]
        else:
            assert "empty" in " ".join(e.get("source_assertion", "") for e in edge["evidence"])
    assert "questionable" in data["description"]


def test_locus_versions_and_gene_name_disagreement_are_not_collapsed():
    surfactin = record("surfactin")["gene_clusters"][0]
    assert surfactin["loci"] == [{"accession": "AJ575642.1"}]
    assert len(surfactin["genes"]) == 9
    data = record("bacillomycin")
    assert data["gene_clusters"][0]["loci"] == [
        {"accession": "CP000560.1", "start": 1867976, "end": 1912622}
    ]
    gene = next(g for g in data["gene_clusters"][0]["genes"] if g["id"].endswith("ABS74182.1"))
    assert gene["label"] == "bmyD"
    edge = next(e for e in data["mechanistic_edges"] if e["id"] == "bmyD-component")
    assert "fabD" in edge["description"]
    for edge in data["mechanistic_edges"]:
        genbank = next(e for e in edge["evidence"] if e["reference_id"] == edge["subject"])
        assert "CP000560.2:" in genbank["source_assertion"]
    assert "not used to remap" in data["description"]


def test_combined_export_keeps_seven_component_edges_and_one_taxon():
    records = validate_records([record(case[0]) for case in CASES])
    assert len(records) == 2
    edges = list(kgx_edges(records))
    assert len(edges) == 7
    assert all(edge.predicate == "pathwaymech:enables" for edge in edges)
    assert len({edge.id for edge in edges}) == 7
    nodes = list(kgx_nodes(records))
    assert sum(node.id == "NCBITaxon:326423" for node in nodes) == 1


@pytest.mark.parametrize("name,date,cluster,accessions", CASES)
def test_cluster_authorities_cover_registered_source_inputs(name, date, cluster, accessions):
    snapshot = json.loads((ROOT / "data/identifier_authorities/sources.json").read_text())
    expected = {f"NCBIProtein:{accession}" for accession in accessions} | {cluster}
    missing = expected - snapshot["terms"].keys()
    assert not missing, f"source rebuild is incomplete: {sorted(missing)}"
    manifest = {e["key"]: e for e in json.loads(
        (ROOT / "conf/identifier_sources.json").read_text()
    )}
    for identifier in expected:
        source_key = "mibig-4.0" if identifier == cluster else f"{name}-genbank-{date}"
        assert snapshot["terms"][identifier]["source"] == source_key
        authority = snapshot["sources"][source_key]
        for field in ("sha256", "url", "version", "license"):
            assert authority[field] == manifest[source_key][field]
