"""Check Rhea locators and abstract quotes for the GO:0033611 oxalate catabolic process record.

Purpose: (1) hash-check the tracked Rhea 142 RDF original and print, for the
master and directional reactions RHEA:16545/16546 and RHEA:19333/19334, their
direction, side URIs, contains<N> participants and ChEBI ids, which the record's
source_locator fields cite; (2) assert that every PMID quote in
data/pathways/oxalate-catabolic-process.yaml is an exact substring of the
Europe PMC core abstractText retrieved by
fetch_oxalate_catabolism_sources_20261201.py.
Inputs: --downloads (the fetch script's --out-dir), --record (YAML path).
Outputs: a JSON report on stdout; exit 1 on any hash or quote failure.
The Rhea part prints the projection for manual comparison with the record's
source_locator fields; it does not assert them (tracked as a follow-up issue).
Issue/PR: CultureBotAI/PathwayMech#813 (branch
records/oxalate-catabolism-20261201T0435Z).
Date: 2026-12-01.
"""

import argparse
import gzip
import hashlib
import json
import sys
from pathlib import Path
from xml.etree import ElementTree

import yaml

RHEA_RDF = (
    "research/pathway_additions/2026-10-15-next-264/source-evidence/chemistry/originals/rhea.rdf.gz"
)
RHEA_SHA256 = "8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf"
RDF = "{http://www.w3.org/1999/02/22-rdf-syntax-ns#}"
RH = "{http://rdf.rhea-db.org/}"
BASE = "http://rdf.rhea-db.org/"
MASTERS = ("16545", "19333")


def rhea_projection(path: Path) -> dict:
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    if digest != RHEA_SHA256:
        raise SystemExit(f"Rhea original hash mismatch: {digest}")
    numbers = [str(int(m) + d) for m in MASTERS for d in (0, 1, 2, 3)]
    keep_exact = {BASE + n + suffix for n in numbers for suffix in ("", "_L", "_R")}
    keep_prefixes = tuple(f"{BASE}Participant_{m}_" for m in MASTERS)
    described: dict[str, list[tuple[str, str]]] = {}
    compounds: dict[str, list[tuple[str, str]]] = {}
    with gzip.open(path, "rb") as handle:
        for _, element in ElementTree.iterparse(handle, events=("end",)):
            if element.tag != RDF + "Description":
                continue
            about = element.get(RDF + "about", "")
            pairs = [
                (child.tag.replace(RH, "rh:").replace(RDF, "rdf:"),
                 child.get(RDF + "resource") or (child.text or "").strip())
                for child in element
            ]
            if about in keep_exact or about.startswith(keep_prefixes):
                described.setdefault(about, []).extend(pairs)
            elif about.startswith(BASE + "Compound_"):
                compounds[about] = pairs
            element.clear()
    out: dict[str, dict] = {}
    for about, pairs in sorted(described.items()):
        entry: dict = {"pairs": pairs}
        for tag, value in pairs:
            if tag == "rh:compound" and value in compounds:
                entry["compound"] = {
                    "uri": value,
                    "pairs": [
                        p for p in compounds[value]
                        if p[0] in ("rh:chebi", "rh:name", "rh:accession")
                    ],
                }
        out[about] = entry
    return {"sha256": digest, "descriptions": out}


def quote_checks(downloads: Path, record: Path) -> list[dict]:
    data = yaml.safe_load(record.read_text(encoding="utf-8"))
    results = []
    for edge in data.get("mechanistic_edges", []):
        for evidence in edge.get("evidence", []):
            ref = evidence.get("reference_id", "")
            if not evidence.get("quote") or not ref.startswith("PMID:"):
                continue
            pmid = ref.split(":", 1)[1]
            core_path = downloads / f"epmc-{pmid}" / "core.json"
            core = json.loads(core_path.read_text(encoding="utf-8"))
            abstract = core["resultList"]["result"][0].get("abstractText", "")
            results.append({
                "edge": edge["id"], "pmid": pmid, "quote": evidence["quote"],
                "exact_substring": evidence["quote"] in abstract,
                "length": len(evidence["quote"]),
            })
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--downloads", type=Path, required=True)
    parser.add_argument("--record", type=Path)
    parser.add_argument("--rhea", action="store_true", help="print the Rhea projection")
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[2])
    args = parser.parse_args()
    report: dict = {}
    if args.rhea:
        report["rhea"] = rhea_projection(args.repo / RHEA_RDF)
    if args.record:
        report["quotes"] = quote_checks(args.downloads, args.record)
    print(json.dumps(report, indent=1))
    if any(not q["exact_substring"] or q["length"] > 400 for q in report.get("quotes", [])):
        sys.exit(1)


if __name__ == "__main__":
    main()
