"""Exercise the fetch and replay file layouts with local, invented responses."""

import hashlib
import json
import sys

import pytest

from scripts.adhoc import fetch_oxalate_catabolism_sources_20261201 as fetch
from scripts.adhoc import replay_oxalate_catabolism_authorities_20261201 as replay


def test_replay_accepts_fetch_output_and_checks_original_bytes(tmp_path, monkeypatch, capsys):
    downloaded, old = tmp_path / "downloads", tmp_path / "legacy"
    downloaded.mkdir()
    (old / "oxalate-catabolism").mkdir(parents=True)

    def fake_fetch(url, target):
        target.parent.mkdir()
        entry = {
            "primaryAccession": target.stem.removeprefix("UniProt-"),
            "proteinDescription": {"recommendedName": {"fullName": {"value": "Example"}}},
        }
        target.write_text(json.dumps(entry))
        return {
            "status": 200,
            "bytes": target.stat().st_size,
            "sha256": hashlib.sha256(target.read_bytes()).hexdigest(),
        }

    monkeypatch.setattr(fetch, "fetch", fake_fetch)
    monkeypatch.setattr(fetch, "PMIDS", [])
    monkeypatch.setattr(fetch, "is_temporary", lambda path: False)
    monkeypatch.setattr(sys, "argv", ["fetch", "--out-dir", str(downloaded)])
    fetch.main()
    capsys.readouterr()

    # Match the two snapshot terms against a private fixture manifest and nothing else.
    files = sorted(downloaded.glob("uniprot-*/*.json"))
    assert len(files) == 2
    entries, participants = [], []
    for path in files:
        accession = json.loads(path.read_bytes())["primaryAccession"]
        participants.append({"id": "UniProtKB:" + accession})
        relative = "oxalate-catabolism/" + path.name
        (old / relative).write_bytes(path.read_bytes())
        entries.append(
            {
                "key": accession,
                "path": relative,
                "kind": "uniprot",
                "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                "license": "test",
                "version": "test",
                "url": "https://example.org/" + accession,
            }
        )
    records = tmp_path / "data/pathways"
    records.mkdir(parents=True)
    (records / replay.RECORD).write_text(json.dumps({"id": "Test:1", "participants": participants}))
    manifest = tmp_path / replay.AUTHORITIES
    manifest.parent.mkdir(parents=True)
    manifest.write_text(json.dumps(entries))
    (tmp_path / "conf").mkdir()
    (tmp_path / "conf/identifier_sources.json").write_bytes(manifest.read_bytes())
    saved = tmp_path / "data/identifier_authorities"
    saved.mkdir()
    (saved / "sources.json").write_text(json.dumps(replay.build_sources(manifest, records, old)))
    (saved / "ontology.json").write_text('{"terms": {}, "sources": {}}')

    def fake_ontology(oak, records, extra, output):
        output.write_bytes((saved / "ontology.json").read_bytes())
        return 0

    monkeypatch.setattr(replay, "__file__", str(tmp_path / "scripts/adhoc/replay.py"))
    monkeypatch.setattr(replay, "build_ontology", fake_ontology)
    monkeypatch.setattr(replay, "is_temporary", lambda path: False)

    def run(cache):
        monkeypatch.setattr(
            sys,
            "argv",
            ["replay", "--oak-dir", ".", "--scratch-dir", str(tmp_path), "--cache-dir", str(cache)],
        )
        replay.main()
        return capsys.readouterr().out

    expected = run(old)
    assert "2 source terms" in expected
    assert run(downloaded) == expected
    for path in files:
        raw = path.read_bytes()
        path.write_bytes(raw + b" ")
        with pytest.raises(ValueError, match="sha256"):
            run(downloaded)
        path.write_bytes(raw)
