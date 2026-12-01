"""Fetch the public originals behind the GO:0019635 2-aminoethylphosphonate record.

Purpose: retrieve, byte-for-byte, the anonymous public responses cited by
``data/pathways/2-aminoethylphosphonate-catabolic-process.yaml`` and record
their SHA-256 digests and retrieval receipts. No credentials, no email
parameter and a generic User-Agent are used.

Inputs: ``--out-dir``, an existing empty durable directory outside the
repository (not a system temporary directory).

Outputs: one file per response in ``--out-dir`` plus ``receipts.json``
(URL, HTTP status, selected response headers, UTC retrieval time, byte count
and SHA-256 per file).

Sources: Europe PMC core JSON (PMID 12107130, 9649311, 7592415), Europe PMC
fullTextXML (PMC135204, PMC177490), UniProtKB JSON (P96060, Q7ZAP3) and
QuickGO (GO:0019635).

Issue/PR: CultureBotAI/PathwayMech branch records/aep-catabolism-20261201T0435Z.
Date: 2026-12-01.
"""

import argparse
import hashlib
import json
import time
import urllib.error
import urllib.request
from datetime import UTC, datetime
from pathlib import Path

EPMC = "https://www.ebi.ac.uk/europepmc/webservices/rest"
TARGETS = {
    "europepmc-core-12107130.json": (
        f"{EPMC}/search?query=EXT_ID:12107130%20AND%20SRC:MED&resultType=core&format=json"
    ),
    "europepmc-core-9649311.json": (
        f"{EPMC}/search?query=EXT_ID:9649311%20AND%20SRC:MED&resultType=core&format=json"
    ),
    "europepmc-core-7592415.json": (
        f"{EPMC}/search?query=EXT_ID:7592415%20AND%20SRC:MED&resultType=core&format=json"
    ),
    "europepmc-fulltext-PMC135204.xml": f"{EPMC}/PMC135204/fullTextXML",
    "europepmc-fulltext-PMC177490.xml": f"{EPMC}/PMC177490/fullTextXML",
    "UniProt-P96060.json": "https://rest.uniprot.org/uniprotkb/P96060.json",
    "UniProt-Q7ZAP3.json": "https://rest.uniprot.org/uniprotkb/Q7ZAP3.json",
    "QuickGO-GO_0019635.json": (
        "https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0019635"
    ),
}
KEEP_HEADERS = ("content-type", "last-modified", "x-uniprot-release", "x-uniprot-release-date")


def fetch(url):
    request = urllib.request.Request(url, headers={"User-Agent": "pathwaymech-curation/1.0"})
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            return response.status, dict(response.headers), response.read()
    except urllib.error.HTTPError as error:
        return error.code, dict(error.headers), error.read()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out-dir", type=Path, required=True)
    args = parser.parse_args()
    out = args.out_dir.resolve()
    if not out.is_dir():
        parser.error("out-dir must be an existing directory")
    if str(out).startswith(("/tmp/", "/private/tmp/")):
        parser.error("out-dir must not be a system temporary directory")
    receipts = {}
    for name, url in TARGETS.items():
        retrieved = datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
        status, headers, body = fetch(url)
        (out / name).write_bytes(body)
        lowered = {key.lower(): value for key, value in headers.items()}
        receipts[name] = {
            "url": url,
            "status": status,
            "retrieved_at": retrieved,
            "bytes": len(body),
            "sha256": hashlib.sha256(body).hexdigest(),
            "headers": {key: lowered[key] for key in KEEP_HEADERS if key in lowered},
        }
        print(f"{status} {len(body):>8} {receipts[name]['sha256']} {name}")
        time.sleep(0.5)
    (out / "receipts.json").write_text(json.dumps(receipts, indent=2, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()
