"""Reproduce the four Pim gene authorities from previously archived 27.0 originals."""

import copy
import gzip
import hashlib
import json
from pathlib import Path

import pytest

from pathwaymech.biocyc_p321 import (
    GENE_KIND,
    p321_metadata,
    p321_term,
    validate_p321_assertions,
    validate_p321_metadata,
)

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "research/pathway_additions/2026-10-15-next-267/evidence-retention"
PIM = {
    "G-58823": ("pimC", "RPA3714", "MONOMER-20676", "Q6N3I0"),
    "G-58824": ("pimD", "RPA3713", "MONOMER-20677", "Q6N3I1"),
    "G-58825": ("pimF", "RPA3717", "MONOMER-20678", "Q6N3H7"),
    "G-58826": ("pimB", "RPA3715", "MONOMER-20679", "Q6N3H9"),
}


@pytest.fixture(scope="module")
def manifest():
    content = json.loads((ARCHIVE / "content-map.json").read_bytes())
    rows = json.loads((ROOT / "conf/identifier_sources.json").read_bytes())
    result = {}
    for row in rows:
        if row["kind"] != GENE_KIND:
            continue
        frame = row["url"].split("META:")[-1]
        if frame not in PIM:
            continue
        files = {}
        for source in (row, row["product_source"]):
            stored = content[source["sha256"]]["storage"]
            path = (ROOT / stored["path"]).resolve()
            assert path.is_relative_to(ROOT / "research/pathway_additions")
            packed = path.read_bytes()
            assert hashlib.sha256(packed).hexdigest() == stored["stored_sha256"]
            body = gzip.decompress(packed)
            assert hashlib.sha256(body).hexdigest() == source["sha256"]
            files[source["path"]] = body
        assert frame not in result
        result[frame] = (row, files)
    assert result.keys() == PIM.keys()
    return result


def stage(manifest, tmp_path, frame="G-58823"):
    row, files = manifest[frame]
    for name, data in files.items():
        dest = (tmp_path / name).resolve()
        assert dest.is_relative_to(tmp_path)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
    return copy.deepcopy(row)


@pytest.mark.parametrize("frame", PIM)
def test_pim_identity_and_companion(manifest, tmp_path, frame):
    row = stage(manifest, tmp_path, frame)
    metadata = p321_metadata(row, tmp_path)
    ident, term = p321_term(metadata, row["key"])
    name, locus, monomer, accession = PIM[frame]
    assert ident == "MetaCyc:" + frame
    assert term == {
        "label": name,
        "synonyms": [],
        "source": row["key"],
        "entity_type": "native_gene",
        "label_kind": "canonical",
    }
    pair = metadata["native_metacyc_gene"]
    product = pair["product_source"]["document"]
    gene = pair["document"]["projection"]
    assert gene["locus"] == locus
    assert gene["product"]["id"] == product["id"] == "MetaCyc:" + monomer
    assert product["projection"]["gene"]["id"] == ident
    assert product["projection"]["uniprot"] == accession
    assert product["projection"]["species"] == "MetaCyc:TAX-1076"
    assert "original_base64" not in json.dumps(pair)
    validate_p321_assertions({row["key"]: metadata}, [(ident, row["key"])])


@pytest.mark.parametrize("side", ["gene", "product"])
def test_pim_rejects_rehashed_original(manifest, tmp_path, side):
    row = stage(manifest, tmp_path)
    source = row if side == "gene" else row["product_source"]
    path = tmp_path / source["path"]
    changed = path.read_bytes() + b"\n"
    path.write_bytes(changed)
    source["sha256"] = hashlib.sha256(changed).hexdigest()
    with pytest.raises(ValueError, match="archived Pim"):
        p321_metadata(row, tmp_path)


@pytest.mark.parametrize("change", ["name", "release", "link", "locus", "accession", "extra"])
def test_pim_consumer_checks_the_whole_identity(manifest, tmp_path, change):
    metadata = p321_metadata(stage(manifest, tmp_path), tmp_path)
    pair = metadata["native_metacyc_gene"]
    gene = pair["document"]["projection"]
    protein = pair["product_source"]["document"]["projection"]
    if change == "name":
        gene["label"] = "pimD"
    elif change == "release":
        metadata["version"] = pair["product_source"]["version"] = "27.1"
    elif change == "link":
        protein["gene"]["id"] = "MetaCyc:G-58824"
    elif change == "locus":
        gene["locus"] = "I8G32_RS19125"
    elif change == "accession":
        protein["uniprot"] = "Q6N3I1"
    else:
        gene["activity"] = "measured"
    with pytest.raises(ValueError):
        validate_p321_metadata(metadata)


def test_pim_disallows_swaps_and_downgrade(manifest, tmp_path):
    row = stage(manifest, tmp_path)
    other = stage(manifest, tmp_path, "G-58824")
    swapped = dict(row, product_source=other["product_source"])
    with pytest.raises(ValueError, match="pair mismatch"):
        p321_metadata(swapped, tmp_path)
    with pytest.raises(ValueError, match="typed scope"):
        validate_p321_assertions({"alternate": {"url": row["url"]}}, [])
