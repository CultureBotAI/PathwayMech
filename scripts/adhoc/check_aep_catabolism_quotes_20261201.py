"""Check that every PMID quote in the GO:0019635 record is verbatim from its retrieved source.

Purpose: the validator cannot check quotations offline. This script checks
each ``quote`` whose reference is a PMID in
``data/pathways/2-aminoethylphosphonate-catabolic-process.yaml``: the quote
must be an exact substring of the Europe PMC core field named by its
``source_locator`` (``abstractText`` or ``title``) and at most 400 characters.
It also checks that each PMID reference's ``source_sha256`` equals the SHA-256
of the retrieved Europe PMC core response.

Inputs: ``--evidence-dir`` holding ``europepmc-core-<PMID>.json`` as written
by ``scripts/adhoc/fetch_aep_catabolism_sources_20261201.py``.

Outputs: one line per quote on stdout; exit status 1 on any failure.

Issue/PR: CultureBotAI/PathwayMech branch records/aep-catabolism-20261201T0435Z.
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
LOCATOR = re.compile(r"^Europe PMC core resultList\.result\[id='(\d+)'\]\.(abstractText|title)$")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--evidence-dir", type=Path, required=True)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[2]
    record = yaml.safe_load((root / RECORD).read_text(encoding="utf-8"))
    failures = 0
    for reference in record["references"]:
        if not reference["id"].startswith("PMID:"):
            continue
        pmid = reference["id"].removeprefix("PMID:")
        raw = (args.evidence_dir / f"europepmc-core-{pmid}.json").read_bytes()
        if hashlib.sha256(raw).hexdigest() != reference["source_sha256"]:
            print(f"FAIL sha256 {reference['id']}")
            failures += 1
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
            result = json.loads(raw)["resultList"]["result"][0]
            ok = quote in result[field] and len(quote) <= 400
            failures += not ok
            print(f"{'OK  ' if ok else 'FAIL'} {edge['id']} PMID:{pmid}.{field} len={len(quote)}")
    print(f"checked {checked} quotes, {failures} failure(s)")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
