"""Fetch the public originals behind the GO:0033611 oxalate catabolic process record.

Purpose: retrieve, byte-for-byte and anonymously, the Europe PMC core records,
UniProtKB entries and QuickGO term that support
data/pathways/oxalate-catabolic-process.yaml, and record their SHA-256 digests.
Open-access full text is fetched only when the Europe PMC core record says
isOpenAccess=Y. No API key, e-mail parameter or e-mail User-Agent is sent.
Inputs: --out-dir, an existing durable directory outside the repository (never
/tmp). Each original is written into its own new subdirectory.
Outputs: the originals plus <out-dir>/fetch-manifest.json (url, path, sha256,
bytes, HTTP status, selected response headers, retrieval time).
Issue/PR: CultureBotAI/PathwayMech#813 (branch
records/oxalate-catabolism-20261201T0435Z).
Date: 2026-12-01. Updated 2026-12-02 for issue #850: adds PMID:8157618 (the oxc
cloning paper that UniProt cites for the UniProtKB P40149 sequence). That paper
gives cited support for attributing the native Oxc measurement to P40149;
equating the 1989 enzyme (PMID:2708315) with P40149 remains a curator inference
(issues #852, #853).
"""

import argparse
import datetime
import hashlib
import json
import tempfile
import urllib.request
from pathlib import Path

SYSTEM_TEMP_ROOTS = (Path("/tmp"), Path("/private/tmp"))
USER_AGENT = "pathwaymech-curation-fetch/1.0"
EPMC = (
    "https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:{pmid}%20AND%20SRC:MED"
    "&resultType=core&format=json"
)
EPMC_FULLTEXT = "https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML"
PMIDS = ["2361939", "9150242", "15213226", "16216870", "17637344", "2708315", "3994481", "8157618"]
UNIPROT = ["O06644", "P40149"]
GO_TERM = "GO:0033611"
HEADERS = ("content-type", "x-uniprot-release", "x-uniprot-release-date", "last-modified", "date")


def is_temporary(path: Path) -> bool:
    """Return whether the resolved path is a temporary root or one of its descendants."""
    resolved = path.resolve()
    roots = (*SYSTEM_TEMP_ROOTS, Path(tempfile.gettempdir()))
    return any(resolved.is_relative_to(root.resolve()) for root in roots)


def uniprot_path(out: Path, accession: str) -> Path:
    return out / f"uniprot-{accession}" / f"UniProt-{accession}.json"


def fetch(url: str, target: Path) -> dict:
    target.parent.mkdir(parents=True, exist_ok=False)
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=60) as response:
        body = response.read()
        status = response.status
        headers = {k: response.headers[k] for k in HEADERS if response.headers.get(k)}
    target.write_bytes(body)
    return {
        "url": url,
        "path": str(target),
        "sha256": hashlib.sha256(body).hexdigest(),
        "bytes": len(body),
        "status": status,
        "headers": headers,
        "retrieved_at": datetime.datetime.now(datetime.UTC).isoformat(timespec="seconds"),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out-dir", type=Path, required=True)
    args = parser.parse_args()
    out = args.out_dir.resolve()
    if not out.is_dir() or is_temporary(out):
        parser.error("--out-dir must be an existing durable directory outside /tmp")
    manifest: dict[str, dict] = {}
    for pmid in PMIDS:
        manifest[f"PMID:{pmid}"] = fetch(EPMC.format(pmid=pmid), out / f"epmc-{pmid}" / "core.json")
    for accession in UNIPROT:
        manifest[f"UniProtKB:{accession}"] = fetch(
            f"https://rest.uniprot.org/uniprotkb/{accession}.json",
            uniprot_path(out, accession),
        )
    manifest[GO_TERM] = fetch(
        f"https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/{GO_TERM}",
        out / "quickgo-GO_0033611" / "term.json",
    )
    for pmid in PMIDS:
        core = json.loads(Path(manifest[f"PMID:{pmid}"]["path"]).read_text(encoding="utf-8"))
        results = core.get("resultList", {}).get("result", [])
        record = results[0] if results else {}
        manifest[f"PMID:{pmid}"]["isOpenAccess"] = record.get("isOpenAccess")
        manifest[f"PMID:{pmid}"]["pmcid"] = record.get("pmcid")
        manifest[f"PMID:{pmid}"]["license"] = record.get("license")
        manifest[f"PMID:{pmid}"]["has_abstract"] = bool(record.get("abstractText"))
        if record.get("isOpenAccess") == "Y" and record.get("pmcid"):
            pmcid = record["pmcid"]
            manifest[f"{pmcid}:fulltext"] = fetch(
                EPMC_FULLTEXT.format(pmcid=pmcid), out / f"epmc-fulltext-{pmcid}" / "fullText.xml"
            )
    text = json.dumps(manifest, indent=1) + "\n"
    (out / "fetch-manifest.json").write_text(text, encoding="utf-8")
    for key, value in manifest.items():
        print(key, value["status"], value["bytes"], value["sha256"], value.get("isOpenAccess", ""))


if __name__ == "__main__":
    main()
