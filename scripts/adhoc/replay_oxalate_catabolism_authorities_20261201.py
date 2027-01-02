"""Replay the additive GO:0033611 oxalate catabolism identifier authorities.

Purpose: project the authority terms used by data/pathways/oxalate-catabolic-process.yaml
from their pinned originals and check that every projected term and source is
present in the committed snapshots with an equal value (a subset check, not a
whole-file comparison). Ontology terms (GO, CHEBI, NCBITaxon, RHEA) come from
the pinned OAK Semantic SQL databases, whose source metadata (including the
database SHA-256) must equal the committed source entries; UniProtKB terms come
from the two per-entry UniProt originals named in
research/pathway_additions/2026-12-01-oxalate-catabolism/uniprot-authorities.json.
With --write, missing terms and sources are added to
data/identifier_authorities/{ontology,sources}.json and the two manifest entries
are appended to conf/identifier_sources.json; files are rewritten only when
something was added, and an existing entry that differs from its projection is
an error, never overwritten.
Inputs: --oak-dir (directory holding go.db, chebi.db, ncbitaxon.db, rhea.db),
--cache-dir (the fetch script's output directory, or a historical cache with
oxalate-catabolism/UniProt-<ACC>.json which takes precedence when present),
--scratch-dir (an existing durable directory, not a system temporary
directory), optional --write.
Outputs: updated snapshot files with --write; otherwise a check only.
Issue/PR: CultureBotAI/PathwayMech#813 (branch
records/oxalate-catabolism-20261201T0435Z).
Date: 2026-12-01.
"""

import argparse
import json
import shutil
import tempfile
from pathlib import Path

from scripts.adhoc.fetch_oxalate_catabolism_sources_20261201 import (
    UNIPROT,
    is_temporary,
    uniprot_path,
)
from scripts.build_ontology_identifier_snapshot import build_snapshot as build_ontology
from scripts.build_source_identifier_snapshot import build_snapshot as build_sources

RECORD = "oxalate-catabolic-process.yaml"
AUTHORITIES = "research/pathway_additions/2026-12-01-oxalate-catabolism/uniprot-authorities.json"


def insert_sorted(mapping: dict, key: str, value) -> dict:
    """Insert key before the first existing key that sorts after it, keeping the rest in place."""
    items = list(mapping.items())
    index = next((i for i, (existing, _) in enumerate(items) if existing > key), len(items))
    items.insert(index, (key, value))
    return dict(items)


def merge(retained: dict, projected: dict, label: str) -> list[str]:
    added = []
    for section in ("sources", "terms"):
        for key, value in projected[section].items():
            if key in retained[section]:
                if retained[section][key] != value:
                    raise ValueError(f"{label}: retained authority differs: {section}/{key}")
                continue
            retained[section] = (
                insert_sorted(retained[section], key, value) if section == "terms"
                else {**retained[section], key: value}
            )
            added.append(f"{section}/{key}")
    return added


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--oak-dir", type=Path, required=True)
    parser.add_argument("--cache-dir", type=Path, required=True,
                        help="Fetch output directory or historical cache root")
    parser.add_argument("--scratch-dir", type=Path, required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[2]
    if not args.scratch_dir.is_dir():
        parser.error("scratch-dir must be an existing durable directory")
    if is_temporary(args.scratch_dir):
        parser.error("scratch-dir must not be a system temporary directory")
    with tempfile.TemporaryDirectory(dir=args.scratch_dir) as directory:
        stage = Path(directory)
        records = stage / "records"
        records.mkdir()
        (records / RECORD).write_bytes((root / "data/pathways" / RECORD).read_bytes())
        output = stage / "ontology.json"
        prefixes = ("GO", "CHEBI", "NCBITaxon", "RHEA")
        oak = {name: args.oak_dir / f"{name.lower()}.db" for name in prefixes}
        if build_ontology(oak, records, [], output) != 0:
            raise SystemExit("ontology projection failed")
        ontology = json.loads(output.read_text(encoding="utf-8"))
        cache = args.cache_dir
        if not (cache / "oxalate-catabolism").exists():
            # Stage the fetcher's bytes under the pinned paths for the usual digest checks.
            target = stage / "oxalate-catabolism"
            target.mkdir()
            for accession in UNIPROT:
                source = uniprot_path(cache, accession)
                shutil.copyfile(source, target / source.name)
            cache = stage
        sources = build_sources(root / AUTHORITIES, records, cache)
    paths = {
        "ontology": root / "data/identifier_authorities/ontology.json",
        "sources": root / "data/identifier_authorities/sources.json",
    }
    retained = {name: json.loads(path.read_text(encoding="utf-8")) for name, path in paths.items()}
    added = merge(retained["ontology"], ontology, "ontology")
    added += merge(retained["sources"], sources, "sources")
    manifest_path = root / "conf/identifier_sources.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    present = {entry["key"]: entry for entry in manifest}
    for entry in json.loads((root / AUTHORITIES).read_text(encoding="utf-8")):
        if entry["key"] in present:
            if present[entry["key"]] != entry:
                raise ValueError(f"manifest entry differs: {entry['key']}")
            continue
        manifest.append(entry)
        added.append(f"manifest/{entry['key']}")
    if added and not args.write:
        raise SystemExit("committed authorities lack: " + ", ".join(added))
    if args.write and added:
        for path, value in (
            (paths["ontology"], retained["ontology"]),
            (paths["sources"], retained["sources"]),
            (manifest_path, manifest),
        ):
            text = json.dumps(value, indent=2, ensure_ascii=False) + "\n"
            path.write_text(text, encoding="utf-8")
    counts = f"{len(ontology['terms'])} ontology and {len(sources['terms'])} source terms"
    print(f"Replayed {counts}; added {added}")


if __name__ == "__main__":
    main()
