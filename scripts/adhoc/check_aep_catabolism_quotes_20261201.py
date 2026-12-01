"""Check quotes and reference digests in the GO:0019635 record against retrieved originals.

Purpose: the validator cannot check quotations offline. For
``data/pathways/2-aminoethylphosphonate-catabolic-process.yaml`` this script
checks:
- that each ``quote`` with a PMID reference is an exact substring of the
  Europe PMC core field named by its ``source_locator`` (``abstractText`` or
  ``title``), is at most 400 characters, and comes from the result whose
  ``id`` equals that PMID;
- that each reference's ``source_sha256`` equals the SHA-256 of its retrieved
  original: Europe PMC core JSON, UniProt JSON and QuickGO JSON from
  ``--evidence-dir``, and the pinned Rhea 142 RDF from the repository cache.

It does not check ``source_assertion`` fidelity. That remains a manual review
item, recorded in the research README.

Inputs: ``--evidence-dir``, holding ``europepmc-core-<PMID>.json``,
``UniProt-<ACC>.json`` and ``QuickGO-GO_0019635.json`` as written by
``scripts/adhoc/fetch_aep_catabolism_sources_20261201.py``.

Outputs: one line per check on stdout. Exit status is 1 on any failure.

Issue/PR: CultureBotAI/PathwayMech PR #812 (review issues #824, #826).
Date: 2026-12-01.
"""

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

import yaml

RECORD = "data/pathways/2-aminoethylphosphonate-catabolic-process.yaml"
RHEA_RDF = (
    "research/pathway_additions/2026-10-15-next-264/source-evidence/chemistry/originals/rhea.rdf.gz"
)
LOCATOR = re.compile(r"^Europe PMC core resultList\.result\[id='(\d+)'\]\.(abstractText|title)$")


def original(root, evidence_dir, reference_id):
    prefix, _, local = reference_id.partition(":")
    if prefix == "PMID":
        return evidence_dir / f"europepmc-core-{local}.json"
    if prefix == "UniProtKB":
        return evidence_dir / f"UniProt-{local}.json"
    if prefix == "GO":
        return evidence_dir / f"QuickGO-GO_{local}.json"
    if prefix == "RHEA":
        return root / RHEA_RDF
    raise ValueError(f"no original known for {reference_id}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--evidence-dir", type=Path, required=True)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[2]
    record = yaml.safe_load((root / RECORD).read_text(encoding="utf-8"))
    failures = 0
    for reference in record["references"]:
        path = original(root, args.evidence_dir, reference["id"])
        ok = hashlib.sha256(path.read_bytes()).hexdigest() == reference["source_sha256"]
        failures += not ok
        print(f"{'OK  ' if ok else 'FAIL'} sha256 {reference['id']}")
    checked = 0
    for edge in record["mechanistic_edges"]:
        for evidence in edge["evidence"]:
            if "quote" not in evidence:
                continue
            checked += 1
            quote = evidence["quote"]
            match = LOCATOR.match(evidence.get("source_locator", ""))
            if not evidence["reference_id"].startswith("PMID:") or not match:
                print(f"FAIL locator {edge['id']} {evidence.get('source_locator')}")
                failures += 1
                continue
            pmid, field = match.groups()
            if evidence["reference_id"] != f"PMID:{pmid}":
                print(f"FAIL reference/locator mismatch {edge['id']}")
                failures += 1
                continue
            raw = (args.evidence_dir / f"europepmc-core-{pmid}.json").read_text(encoding="utf-8")
            results = [item for item in json.loads(raw)["resultList"]["result"]
                       if item.get("id") == pmid]
            ok = len(results) == 1 and quote in results[0][field] and len(quote) <= 400
            failures += not ok
            print(f"{'OK  ' if ok else 'FAIL'} {edge['id']} PMID:{pmid}.{field} len={len(quote)}")
    digests = len(record["references"])
    print(f"checked {digests} digests and {checked} quotes, {failures} failure(s)")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
