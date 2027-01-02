"""Audit the Rhea list for #1039, 2026-12-31. Run from the repo root with python -m.

--baseline prints the historical omission IDs from main for the fixed test fixture.
--cache-dir checks the current selection with the ontology builder and local RDF.
No downloads or snapshot writes.
"""

import argparse
import json
import subprocess
from pathlib import Path

import yaml

from scripts.build_ontology_identifier_snapshot import read_rhea_updates, walk_identifiers

MAIN = "6543e49622a40b5873b6f2d479d1f7782739169c"
LIST = Path("conf/rhea_identifier_updates.json")
SNAPSHOT = Path("data/identifier_authorities/ontology.json")
ADDED = {"RHEA:22902", "RHEA:24342", "RHEA:24577", "RHEA:75421"}


def baseline():
    listing, snapshot = (
        json.loads(subprocess.check_output(["git", "show", f"{MAIN}:{path}"]))
        for path in (LIST, SNAPSHOT)
    )
    cited = {i for i, term in snapshot["terms"].items() if term["source"] == listing["key"]}
    return cited.difference(listing["ids"])


def check(cache_dir):
    snapshot = json.loads(SNAPSHOT.read_bytes())
    selected = set()
    for path in Path("data/pathways").rglob("*.yaml"):
        raw = path.read_bytes()
        if b"RHEA:" in raw:
            selected.update(walk_identifiers(yaml.safe_load(raw), {"RHEA"}))
    # The replay also retains historical equations cited only as references.
    cited = {i for i, term in snapshot["terms"].items() if term["source"] == "rhea-rdf-142"}
    key, source, terms = read_rhea_updates(LIST, cache_dir, selected | cited)
    if terms.keys() != cited:
        raise ValueError("The replay list must match all Rhea 142 snapshot terms")
    if source != snapshot["sources"][key]:
        raise ValueError("Rhea source metadata mismatch")
    if not ADDED <= selected & terms.keys():
        raise ValueError("The four additions must all be selected")
    mismatches = {i for i, term in terms.items() if term != snapshot["terms"].get(i)}
    if mismatches:
        raise ValueError(f"Different terms: {sorted(mismatches)}")
    print(f"{key} metadata and {len(terms)} complete terms match, including {sorted(ADDED)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--baseline", action="store_true")
    mode.add_argument("--cache-dir", type=Path)
    args = parser.parse_args()
    if args.baseline:
        print(*sorted(baseline()), sep="\n")
    else:
        check(args.cache_dir)
