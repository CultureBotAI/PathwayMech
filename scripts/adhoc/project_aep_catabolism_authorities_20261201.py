"""Project and replay the additive GO:0019635 identifier authorities.

Purpose: build the authority terms needed by
``data/pathways/2-aminoethylphosphonate-catabolic-process.yaml`` with the
repository's own snapshot builders, over a scratch corpus holding only that
record, and either insert them into the committed snapshots (``--apply``) or
check that the committed snapshots already contain exactly those values
(default). Existing sources and terms must be identical; only new keys are
appended, so the shared snapshot diffs are insertions only.

Inputs:
  --oak-dir    directory with the pinned OAK Semantic SQL go.db, chebi.db,
               ncbitaxon.db and rhea.db (their SHA-256 must equal the
               committed ontology.json source pins, which the builder records)
  --cache-dir  source cache holding the paths named in
               research/pathway_additions/2026-12-01-aep-catabolism/authorities.json
  --scratch-dir an existing durable directory outside /tmp

Outputs: with ``--apply``, appended entries in
data/identifier_authorities/ontology.json, data/identifier_authorities/sources.json
and conf/identifier_sources.json; otherwise a replay report on stdout.

Rebase: if another PR changes these snapshots first, take main's versions of
the three JSON files, rerun with ``--apply``, then rerun without it to replay.

Issue/PR: CultureBotAI/PathwayMech PR #812 (review issues #823, #826).
Date: 2026-12-01.
"""

import argparse
import json
import sys
import tempfile
from pathlib import Path

from scripts.build_ontology_identifier_snapshot import build_snapshot as build_ontology
from scripts.build_source_identifier_snapshot import build_snapshot as build_sources

RECORD = "2-aminoethylphosphonate-catabolic-process.yaml"
MANIFEST = "research/pathway_additions/2026-12-01-aep-catabolism/authorities.json"
EXPECTED_ONTOLOGY = {"GO:0019635", "RHEA:17022", "RHEA:18906", "CHEBI:57418", "CHEBI:58383"}
EXPECTED_SOURCES = {"UniProtKB:P96060", "UniProtKB:Q7ZAP3"}


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def dump(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def merge(committed, projected, expected, label):
    """Return the new terms; fail on any change to an existing source or term."""
    for key, value in projected["sources"].items():
        if key in committed["sources"] and committed["sources"][key] != value:
            raise ValueError(f"{label}: source {key} differs from the committed pin")
    new_terms = {}
    for key, value in projected["terms"].items():
        if key in committed["terms"]:
            if committed["terms"][key] != value:
                raise ValueError(f"{label}: existing term {key} differs")
        else:
            new_terms[key] = value
    if set(new_terms) != expected:
        raise ValueError(f"{label}: new terms {sorted(new_terms)} != expected {sorted(expected)}")
    return new_terms


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--oak-dir", type=Path, required=True)
    parser.add_argument("--cache-dir", type=Path, required=True)
    parser.add_argument("--scratch-dir", type=Path, required=True)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[2]
    if not args.scratch_dir.is_dir():
        parser.error("scratch-dir must be an existing durable directory")
    if str(args.scratch_dir.resolve()).startswith(("/tmp/", "/private/tmp/")):
        parser.error("scratch-dir must not be a system temporary directory")
    ontology_path = root / "data/identifier_authorities/ontology.json"
    sources_path = root / "data/identifier_authorities/sources.json"
    manifest_path = root / "conf/identifier_sources.json"
    with tempfile.TemporaryDirectory(dir=args.scratch_dir) as directory:
        stage = Path(directory)
        records = stage / "records"
        records.mkdir()
        (records / RECORD).write_bytes((root / "data/pathways" / RECORD).read_bytes())
        oak = {prefix: args.oak_dir / f"{name}.db" for prefix, name in
               (("GO", "go"), ("CHEBI", "chebi"), ("NCBITaxon", "ncbitaxon"), ("RHEA", "rhea"))}
        if build_ontology(oak, records, [], stage / "ontology.json") != 0:
            sys.exit("ontology projection failed")
        ontology_projection = load(stage / "ontology.json")
        source_projection = build_sources(root / MANIFEST, records, args.cache_dir)
    ontology = load(ontology_path)
    sources = load(sources_path)
    manifest = load(manifest_path)
    added = load(root / MANIFEST)
    if args.apply:
        new_ontology = merge(ontology, ontology_projection, EXPECTED_ONTOLOGY, "ontology")
        new_sources = merge(sources, source_projection, EXPECTED_SOURCES, "sources")
        for key in sorted(new_ontology):
            ontology["terms"][key] = new_ontology[key]
        for key, value in source_projection["sources"].items():
            sources["sources"].setdefault(key, value)
        for key in sorted(new_sources):
            sources["terms"][key] = new_sources[key]
        known = {entry["key"]: entry for entry in manifest}
        for entry in added:
            if entry["key"] in known and known[entry["key"]] != entry:
                raise ValueError(f"manifest entry {entry['key']} exists with different content")
        manifest.extend(entry for entry in added if entry["key"] not in known)
        dump(ontology_path, ontology)
        dump(sources_path, sources)
        dump(manifest_path, manifest)
        print(f"Inserted {len(new_ontology)} ontology and {len(new_sources)} source terms")
        return
    for label, committed, projected in (
        ("ontology", ontology, ontology_projection), ("sources", sources, source_projection),
    ):
        for section in ("sources", "terms"):
            for key, value in projected[section].items():
                if committed[section].get(key) != value:
                    raise ValueError(f"{label}: committed {section}/{key} differs from projection")
    for entry in added:
        if entry not in manifest:
            raise ValueError(f"manifest entry {entry['key']} missing from {manifest_path.name}")
    print(f"Replayed {len(ontology_projection['terms'])} ontology and "
          f"{len(source_projection['terms'])} source authority terms")


if __name__ == "__main__":
    main()
