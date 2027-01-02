"""Snapshot generation must obtain assertions from the independent authority."""

from __future__ import annotations

import gzip
import hashlib
import json
import sqlite3
from pathlib import Path

import pytest
import yaml

from scripts.build_ontology_identifier_snapshot import main, walk_identifiers, walk_labels


@pytest.fixture
def authority(tmp_path: Path) -> Path:
    database = tmp_path / "authority.db"
    with sqlite3.connect(database) as connection:
        connection.execute("CREATE TABLE prefix (prefix TEXT, base TEXT)")
        connection.executemany("INSERT INTO prefix VALUES (?, ?)", [
            ("obo", "http://purl.obolibrary.org/obo/"),
            ("cc", "https://creativecommons.org/licenses/"),
        ])
        connection.execute(
            "CREATE TABLE statements (subject TEXT, predicate TEXT, object TEXT, value TEXT)"
        )
        connection.executemany("INSERT INTO statements VALUES (?, ?, ?, ?)", [
            ("obo:go.owl", "owl:versionIRI", "obo:go/releases/2026-07-26/go.owl", None),
            ("obo:go.owl", "owl:versionInfo", None, "2026-07-26"),
            ("obo:go.owl", "dcterms:license", "cc:by/4.0/", None),
            ("GO:0008150", "rdfs:label", None, "biological_process"),
            ("GO:0008150", "oio:hasExactSynonym", None, "biological process"),
            ("GO:0008150", "oio:hasRelatedSynonym", None, "physiological phenomenon"),
            ("GO:0006096", "rdfs:label", None, "glycolytic process"),
        ])
    return database


def write_record(corpus: Path, relative_path: str, identifier: str, label: str) -> None:
    path = corpus / relative_path
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(yaml.safe_dump({"id": identifier, "label": label}), encoding="utf-8")


def build(authority: Path, corpus: Path, output: Path) -> int:
    return main([
        "--source", f"GO={authority}", "--corpus", str(corpus), "--output", str(output),
    ])


def test_nested_snapshot_uses_authority_not_corpus_labels(
    tmp_path: Path, authority: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    corpus = tmp_path / "corpus"
    write_record(corpus, "record.yaml", "GO:0008150", "invented nonsense")
    # A label beginning with a CURIE is still prose, never an identifier slot.
    write_record(corpus, "nested/record.yaml", "GO:0006096", "GO:9999999 curator description")
    output = tmp_path / "snapshot.json"

    assert build(authority, corpus, output) == 0

    snapshot = json.loads(output.read_text())
    assert set(snapshot["terms"]) == {"GO:0008150", "GO:0006096"}
    assert snapshot["terms"]["GO:0008150"] == {
        "label": "biological_process",
        "synonyms": ["biological process"],
        "source": "go-2026-07-26",
    }
    assert snapshot["terms"]["GO:0006096"]["label"] == "glycolytic process"
    assert "LABEL_DIFFERENCE" in capsys.readouterr().out
    assert snapshot["sources"]["go-2026-07-26"] == {
        "url": "http://purl.obolibrary.org/obo/go/releases/2026-07-26/go.owl",
        "version": "2026-07-26",
        "license": "https://creativecommons.org/licenses/by/4.0/",
        "sha256": hashlib.sha256(authority.read_bytes()).hexdigest(),
        "sha256_scope": "uncompressed_semantic_sql_database",
    }


def test_refresh_preserves_existing_ids(tmp_path, authority, capsys):
    corpus = tmp_path / "corpus"
    output = tmp_path / "snapshot.json"
    write_record(corpus, "record.yaml", "GO:0008150", "biological_process")
    assert build(authority, corpus, output) == 0
    original = output.read_bytes()

    # The same number of selected terms can still lose a reviewed identifier.
    write_record(corpus, "record.yaml", "GO:0006096", "glycolytic process")
    assert build(authority, corpus, output) == 1
    assert "GO:0008150" in capsys.readouterr().err
    assert output.read_bytes() == original

    write_record(corpus, "other.yaml", "GO:0008150", "biological_process")
    assert build(authority, corpus, output) == 0
    assert set(json.loads(output.read_bytes())["terms"]) == {"GO:0008150", "GO:0006096"}


def test_refresh_refuses_unreadable_term_list(tmp_path, authority):
    corpus = tmp_path / "corpus"
    write_record(corpus, "record.yaml", "GO:0008150", "biological_process")
    output = tmp_path / "snapshot.json"
    output.write_text('{"terms": []}')
    assert build(authority, corpus, output) == 1
    assert output.read_text() == '{"terms": []}'


def test_unresolved_identifier_does_not_publish_or_replace_snapshot(
    tmp_path: Path, authority: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    corpus = tmp_path / "corpus"
    write_record(corpus, "record.yaml", "GO:9999999", "invented but plausible process")
    output = tmp_path / "snapshot.json"

    assert build(authority, corpus, output) == 1
    assert not output.exists()
    assert "UNRESOLVED\tGO:9999999" in capsys.readouterr().err

    output.write_text("previous reviewed snapshot\n")
    assert build(authority, corpus, output) == 1
    assert output.read_text() == "previous reviewed snapshot\n"


@pytest.mark.parametrize("source_state", ["missing", "empty", "no_terms", "no_license"])
def test_unavailable_or_empty_authority_never_publishes(
    tmp_path: Path, authority: Path, source_state: str
) -> None:
    corpus = tmp_path / "corpus"
    write_record(corpus, "record.yaml", "GO:0008150", "biological_process")
    if source_state == "missing":
        authority.unlink()
    elif source_state == "empty":
        authority.write_bytes(b"")
    else:
        with sqlite3.connect(authority) as connection:
            if source_state == "no_terms":
                connection.execute("DELETE FROM statements WHERE subject LIKE 'GO:%'")
            else:
                connection.execute("DELETE FROM statements WHERE predicate='dcterms:license'")
    output = tmp_path / "snapshot.json"

    assert build(authority, corpus, output) == 1
    assert not output.exists()


@pytest.mark.parametrize("empty_selection", [False, True])
def test_missing_corpus_or_zero_identifier_selection_cannot_publish(
    tmp_path: Path, authority: Path, empty_selection: bool
) -> None:
    corpus = tmp_path / "corpus"
    if empty_selection:
        write_record(corpus, "record.yaml", "MetaCyc:TRPSYN-PWY", "tryptophan biosynthesis")
    output = tmp_path / "snapshot.json"

    assert build(authority, corpus, output) == 1
    assert not output.exists()


def test_rhea_refresh_list_covers_new_snapshot_terms() -> None:
    root = Path(__file__).resolve().parents[1]
    updates = json.loads((root / "conf/rhea_identifier_updates.json").read_bytes())
    snapshot = json.loads((root / "data/identifier_authorities/ontology.json").read_bytes())
    assert updates["key"] in snapshot["sources"]
    cited = {i for i, term in snapshot["terms"].items() if term["source"] == updates["key"]}

    assert set(updates["ids"]) == cited
    assert len(updates["ids"]) == len(cited)


def test_quickgo_manifest_covers_the_saved_responses() -> None:
    root = Path(__file__).resolve().parents[1]
    entries = json.loads((root / "conf/quickgo_identifier_updates.json").read_bytes())
    snapshot = json.loads((root / "data/identifier_authorities/ontology.json").read_bytes())
    assert {e["id"] for e in entries} == {"GO:0005476", "GO:0032153"}
    for entry in entries:
        key = snapshot["terms"][entry["id"]]["source"]
        assert entry["key"] == key
        assert {k: entry[k] for k in snapshot["sources"][key]} == snapshot["sources"][key]


@pytest.mark.parametrize("defect", [None, "hash", "id", "obsolete", "ambiguous", "unselected"])
def test_quickgo_replay_uses_only_the_pinned_live_term(tmp_path, authority, defect):
    corpus = tmp_path / "corpus"
    write_record(corpus, "record.yaml", "GO:0008150", "invented label")
    item = {
        "id": "GO:0006096" if defect in {"id", "unselected"} else "GO:0008150",
        "name": "issuer name", "isObsolete": defect == "obsolete",
        "synonyms": [{"type": "exact", "name": "second"}, {"type": "related", "name": "ignore"},
                     {"type": "exact", "name": "first"}],
    }
    results = [item, item] if defect == "ambiguous" else [item]
    raw = json.dumps({"numberOfHits": len(results), "results": results}).encode()
    (tmp_path / "go.json").write_bytes(raw)
    identifier = "GO:0006096" if defect == "unselected" else "GO:0008150"
    entry = {
        "id": identifier, "key": "quickgo-example", "path": "go.json",
        "url": f"https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/{identifier}",
        "version": "example", "license": "CC-BY-4.0",
        "sha256": "0" * 64 if defect == "hash" else hashlib.sha256(raw).hexdigest(),
    }
    manifest = tmp_path / "manifest.json"
    manifest.write_text(json.dumps([entry]))
    output = tmp_path / "snapshot.json"
    status = main([
        "--source", f"GO={authority}", "--corpus", str(corpus), "--output", str(output),
        "--quickgo-updates", str(manifest), "--cache-dir", str(tmp_path),
    ])
    if defect:
        assert status == 1 and not output.exists()
    else:
        assert status == 0
        assert json.loads(output.read_bytes())["terms"]["GO:0008150"] == {
            "label": "issuer name", "synonyms": ["second", "first"], "source": "quickgo-example",
        }


@pytest.mark.parametrize("defect", [None, "hash", "missing", "duplicate", "accession",
                                  "status", "equation", "class", "unselected"])
def test_rhea_correction_uses_original_rdf_and_fails_closed(
    tmp_path: Path, authority: Path, defect: str | None,
) -> None:
    corpus = tmp_path / "corpus"
    write_record(corpus, "record.yaml", "GO:0008150", "biological_process")
    write_record(corpus, "reaction.yaml", "RHEA:27983", "made-up equation")
    # The database deliberately carries the obsolete equation. It must not
    # remain as a synonym when the current native authority corrects it.
    with sqlite3.connect(authority) as connection:
        connection.execute("INSERT INTO statements VALUES (?, ?, ?, ?)",
                           ("RHEA:27983", "rdfs:label", None, "obsolete equation"))
    accession = "RHEA:99999" if defect == "accession" else "RHEA:27983"
    status = "Obsolete" if defect == "status" else "Approved"
    kind = "Compound" if defect == "class" else "DirectionalReaction"
    equation = "different" if defect == "equation" else "2 ATP =&gt; 2 AMP"
    obj = f'''<rdf:Description rdf:about="http://rdf.rhea-db.org/27983">
      <rdfs:subClassOf rdf:resource="http://rdf.rhea-db.org/{kind}"/>
      <rh:id>27983</rh:id><rh:accession>{accession}</rh:accession>
      <rdfs:label>2 ATP =&gt; 2 AMP</rdfs:label><rh:equation>{equation}</rh:equation>
      <rh:status rdf:resource="http://rdf.rhea-db.org/{status}"/>
    </rdf:Description>'''
    if defect == "missing":
        obj = ""
    if defect == "duplicate":
        obj += obj
    xml = f'''<rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"
      xmlns:rdfs="http://www.w3.org/2000/01/rdf-schema#"
      xmlns:rh="http://rdf.rhea-db.org/">{obj}</rdf:RDF>'''
    artifact = tmp_path / "rhea.rdf.gz"
    artifact.write_bytes(gzip.compress(xml.encode()))
    sha = hashlib.sha256(artifact.read_bytes()).hexdigest()
    manifest = tmp_path / "updates.json"
    manifest.write_text(json.dumps({
        "key": "rhea-rdf-142", "path": artifact.name,
        "url": "https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz",
        "version": "142", "license": "CC-BY-4.0",
        "sha256": "0" * 64 if defect == "hash" else sha,
        "ids": ["RHEA:99999" if defect == "unselected" else "RHEA:27983"],
    }))
    output = tmp_path / "snapshot.json"
    assert build(authority, corpus, output) == 0
    original = output.read_bytes()
    result = main([
        "--source", f"GO={authority}", "--source", f"RHEA={authority}",
        "--corpus", str(corpus), "--output", str(output),
        "--rhea-updates", str(manifest), "--cache-dir", str(tmp_path),
    ])
    if defect:
        assert result == 1
        assert output.read_bytes() == original
    else:
        assert result == 0
        snapshot = json.loads(output.read_text())
        assert snapshot["terms"]["RHEA:27983"] == {
            "label": "2 ATP => 2 AMP", "synonyms": [], "source": "rhea-rdf-142",
        }
        assert snapshot["terms"]["GO:0008150"]["label"] == "biological_process"
        assert snapshot["sources"]["rhea-rdf-142"]["sha256"] == sha
        assert snapshot["sources"]["rhea-rdf-142"]["sha256_scope"] == "complete_original_gzip_rdf"


@pytest.mark.parametrize("prefix,identifier,reference", [
    ("GO", "GO:0008150", "GO:9999999"),
    ("RHEA", "RHEA:16109", "RHEA:29170"),
])
def test_obsolete_reference_only_id_does_not_enter_nested_snapshot(
    tmp_path: Path, authority: Path, prefix: str, identifier: str, reference: str,
    capsys: pytest.CaptureFixture[str],
) -> None:
    if prefix == "RHEA":
        with sqlite3.connect(authority) as connection:
            connection.execute("INSERT INTO statements VALUES (?, ?, ?, ?)",
                               (identifier, "rdfs:label", None, "fixture reaction"))
    corpus = tmp_path / "corpus"
    path = corpus / "nested/deep/record.yaml"
    path.parent.mkdir(parents=True)
    record = {
        "id": identifier, "label": "biological_process" if prefix == "GO" else "fixture reaction",
        "references": [{"id": reference, "label": "historical citation", "title": "Obsolete"}],
        "nested": [{"references": [{"id": identifier, "label": "citation, not canonical label"}]}],
    }
    path.write_text(yaml.safe_dump(record), encoding="utf-8")
    original = path.read_bytes()
    output = tmp_path / "snapshot.json"
    assert main(["--source", f"{prefix}={authority}", "--corpus", str(corpus),
                 "--output", str(output)]) == 0
    assert set(json.loads(output.read_text())["terms"]) == {identifier}
    assert path.read_bytes() == original
    streams = capsys.readouterr()
    assert "UNRESOLVED" not in streams.err
    assert "citation, not canonical label" not in streams.out


@pytest.mark.parametrize("slot", ["id", "subject_id", "object_id", "source_id", "target_id"])
def test_reference_exclusion_keeps_nested_nonreference_identifier_slots(slot: str) -> None:
    record = {
        "id": "GO:0008150", "label": "biological_process",
        "nested": [{"mapping": {slot: "GO:0006096"}, "references": [{
            "id": "GO:9999999", "label": "obsolete citation",
            "nested": {"source_id": "GO:8888888", "target_id": "GO:7777777"},
        }]}],
    }
    assert walk_identifiers(record, {"GO"}) == {"GO:0008150", "GO:0006096"}
    assert walk_labels(record) == [("GO:0008150", "biological_process")]


@pytest.mark.parametrize("placement", ["record", "participant", "mapping", "explicit_include"])
def test_citation_does_not_exempt_an_unresolved_actual_identifier(
    tmp_path: Path, authority: Path, placement: str, capsys: pytest.CaptureFixture[str],
) -> None:
    corpus = tmp_path / "corpus"
    corpus.mkdir()
    identifier = "GO:9999999"
    record = {"id": "GO:0008150", "label": "biological_process",
              "references": [{"id": identifier, "title": "Historical citation"}]}
    if placement == "record":
        record["id"] = identifier
    elif placement == "participant":
        record["participants"] = [{"id": identifier, "label": "invented"}]
    elif placement == "mapping":
        record["nested"] = [{"source_id": identifier}]
    (corpus / "record.yaml").write_text(yaml.safe_dump(record), encoding="utf-8")
    output = tmp_path / "snapshot.json"
    output.write_text("previous reviewed snapshot\n")
    args = ["--source", f"GO={authority}", "--corpus", str(corpus), "--output", str(output)]
    if placement == "explicit_include":
        args += ["--include-id", identifier]
    assert main(args) == 1
    assert "UNRESOLVED\tGO:9999999" in capsys.readouterr().err
    assert output.read_text() == "previous reviewed snapshot\n"


def test_explicit_retention_keeps_reference_only_authority(
    tmp_path: Path, authority: Path,
) -> None:
    corpus = tmp_path / "corpus"
    corpus.mkdir()
    record = {"id": "GO:0008150", "label": "biological_process", "references": [
        {"id": "GO:0006096", "title": "Retained old authority"},
        {"id": "GO:9999999", "title": "Obsolete historical citation"},
    ]}
    (corpus / "record.yaml").write_text(yaml.safe_dump(record), encoding="utf-8")
    output = tmp_path / "snapshot.json"
    assert main(["--source", f"GO={authority}", "--corpus", str(corpus),
                 "--include-id", "GO:0006096", "--output", str(output)]) == 0
    assert set(json.loads(output.read_text())["terms"]) == {"GO:0008150", "GO:0006096"}
