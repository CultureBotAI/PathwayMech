"""Independent checks of the four archived PWY-5177 gene assignments."""

import base64
import hashlib
import json
import tarfile
from pathlib import Path

import pytest

from pathwaymech.biocyc_glutaryl import (
    FIELD,
    KIND,
    NODE_ROLES,
    glutaryl_metadata,
    glutaryl_term,
    validate_glutaryl_assertions,
    validate_glutaryl_metadata,
)
from pathwaymech.identifiers import _load_authority
from scripts.build_source_identifier_snapshot import build_snapshot

ROOT = Path(__file__).resolve().parents[1]
PACKET = ROOT / "research/pathway_additions/2026-10-15-next-269/accepted-preparation"
ARCHIVE = PACKET / "native-graph-design.tar.gz"
GENES = {
    "G-44560": ("mdpX", "MONOMER-19851"),
    "G-44561": ("Mpe_A3367", "MONOMER-19852"),
    "G-80394": ("PS417_10515", "MONOMER-20831"),
    "G1G01-166": ("gcdH", "G1G01-166-MONOMER"),
}


@pytest.fixture(scope="module")
def originals():
    # Use the archive's original bytes, independent of the snapshot under test.
    with tarfile.open(ARCHIVE) as archive:
        return {
            gene: archive.extractfile(f"inputs/native/META-{gene}.xml").read()
            for gene in GENES
        }


def source(tmp_path, gene, body):
    name = f"META-{gene}.xml"
    (tmp_path / name).write_bytes(body)
    return {
        "key": gene, "kind": KIND, "version": "27.0", "path": name,
        "url": f"https://bf2i-artsymbiocyc.insa-lyon.fr/getxml?META:{gene}",
        "sha256": hashlib.sha256(body).hexdigest(), "license": "BioCyc",
    }


@pytest.mark.parametrize("gene", GENES)
def test_issued_gene_identity_and_product(tmp_path, originals, gene):
    entry = source(tmp_path, gene, originals[gene])
    metadata = glutaryl_metadata(entry, tmp_path)
    ident, term = glutaryl_term(metadata, gene)
    name, product = GENES[gene]
    assert ident == "MetaCyc:" + gene
    assert term["label"] == name and term["label_kind"] == "canonical"
    assert term["synonyms"] == []
    assert NODE_ROLES[term["entity_type"]] == ("participants", {"gene"})
    assert term["entity_type"] == "native_glutaryl_gene"
    assert metadata[FIELD]["projection"]["product"] == "MetaCyc:" + product
    assert base64.b64decode(metadata[FIELD]["original_base64"]) == originals[gene]
    snapshot = {"version": 1, "sources": {gene: metadata}, "terms": {ident: term}}
    path = tmp_path / "authority.json"
    path.write_text(json.dumps(snapshot))
    assert _load_authority(path) == snapshot["terms"]


@pytest.mark.parametrize("gene", GENES)
def test_rehashed_gene_cannot_change_product(tmp_path, originals, gene):
    product = GENES[gene][1].encode()
    changed = originals[gene].replace(product, b"OTHER-PROTEIN")
    assert changed != originals[gene]
    with pytest.raises(ValueError, match="unexpected glutaryl gene original"):
        glutaryl_metadata(source(tmp_path, gene, changed), tmp_path)
    meta = glutaryl_metadata(source(tmp_path, gene, originals[gene]), tmp_path)
    meta["sha256"] = hashlib.sha256(changed).hexdigest()
    meta[FIELD]["original_base64"] = base64.b64encode(changed).decode()
    with pytest.raises(ValueError, match="unexpected glutaryl gene original"):
        validate_glutaryl_metadata(meta)


@pytest.mark.parametrize("gene", GENES)
def test_gene_cannot_reassign_protein_or_source_kind(tmp_path, originals, gene):
    meta = glutaryl_metadata(source(tmp_path, gene, originals[gene]), tmp_path)
    meta[FIELD]["projection"]["product"] = "MetaCyc:OTHER-PROTEIN"
    with pytest.raises(ValueError, match="does not match original bytes"):
        validate_glutaryl_metadata(meta)
    with pytest.raises(ValueError, match="complete native identity"):
        validate_glutaryl_assertions({"wrong": {"url": meta["url"], "kind": "xml"}}, [])


def test_snapshot_checks_unselected_gene(tmp_path, originals):
    entries = [source(tmp_path, gene, body) for gene, body in originals.items()]
    manifest = tmp_path / "manifest.json"
    selector = tmp_path / "selector"
    selector.mkdir()
    (selector / "pathway.yaml").write_text("id: MetaCyc:G-44560\n")
    manifest.write_text(json.dumps(entries))
    result = build_snapshot(manifest, selector, tmp_path)
    assert set(result["terms"]) == {"MetaCyc:G-44560"}
    bad = originals["G1G01-166"].replace(b"PP_0158", b"PP_0157")
    entries[-1] = source(tmp_path, "G1G01-166", bad)
    manifest.write_text(json.dumps(entries))
    with pytest.raises(ValueError, match="unexpected glutaryl gene original"):
        build_snapshot(manifest, selector, tmp_path)
