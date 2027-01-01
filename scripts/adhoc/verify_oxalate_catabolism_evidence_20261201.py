"""Check Rhea locators and abstract quotes for the GO:0033611 oxalate catabolic process record.

Purpose: (1) hash-check the tracked Rhea 142 RDF original and project, for the
master and directional reactions RHEA:16545/16546 and RHEA:19333/19334, their
direction, side URIs, contains<N> participants and ChEBI ids; with --record,
reconcile every Rhea consumes/produces edge of the record with that projection
(directed side, side URI, contains<N> participant and coefficient, compound
link, exact ChEBI id, source_locator and reference hash) and require the edges
to cover each native reaction side exactly (issue #840); (2) assert that every
PMID quote in data/pathways/oxalate-catabolic-process.yaml is an exact
substring of the Europe PMC core abstractText retrieved by
fetch_oxalate_catabolism_sources_20261201.py.
Inputs: --rhea (projection; reconciliation when --record is also given),
--record (YAML path), --downloads (the fetch script's --out-dir; needed only for
quote checks, which are reported as skipped when --rhea runs without it).
Outputs: a JSON report on stdout; exit 1 on any hash, Rhea material-edge or
quote failure, exit 2 on a usage error. Without --record, --rhea is a
projection-only diagnostic. Protein assertions, process membership, strain
specificity and prose fidelity are not checked here and still need review.
Issue/PR: CultureBotAI/PathwayMech#813; Rhea reconciliation: issue #840.
Date: 2026-12-01.
"""

import argparse
import gzip
import hashlib
import json
import re
import sys
from collections import Counter
from collections.abc import Iterator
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
SCOPED_REACTIONS = frozenset({"RHEA:16546", "RHEA:19334"})
CHEBI_PURL = "http://purl.obolibrary.org/obo/CHEBI_"
# The one material locator grammar this record uses: the directed reaction's
# side, that side's contains<N> participant, then the participant's ChEBI link.
MATERIAL_LOCATOR = re.compile(
    r"rdf:Description\[@rdf:about='(http://rdf\.rhea-db\.org/[0-9]+)'\]"
    r"/rh:(substrates|products);\s*"
    r"rdf:Description\[@rdf:about='(http://rdf\.rhea-db\.org/[0-9]+_[LR])'\]"
    r"/rh:contains([1-9][0-9]*)"
    r"\[@rdf:resource='(http://rdf\.rhea-db\.org/Participant_[0-9]+_compound_[0-9]+)'\];\s*"
    r"rh:compound/rh:chebi"
)
STOICHIOMETRY_TAG = re.compile(r"rh:contains([1-9][0-9]*)")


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


def _require(condition: object, message: str) -> None:
    if not condition:
        raise ValueError(message)


def _text(mapping: dict, key: str, where: str) -> str:
    """Return a required string field, or fail with a message naming it (#860)."""
    value = mapping.get(key)
    _require(isinstance(value, str) and value, f"{where}: {key} must be a non-empty string")
    return value


def _reference_id(item: dict, where: str) -> str:
    reference_id = _text(item, "reference_id", where)
    _require(reference_id == reference_id.strip(),
             f"{where}: reference_id must not be blank or padded with whitespace")
    _require(not any(char.isspace() for char in reference_id),
             f"{where}: reference_id must not contain whitespace")
    return reference_id


def _unique_rhea_rows(data: dict, field: str, kind: str) -> dict:
    """Index a record's RHEA: declarations by id; a repeated id fails instead of shadowing."""
    rows = data.get(field, [])
    # A null or integer value is not iterable and would escape main() as a TypeError (#864).
    _require(isinstance(rows, list), f"{field} must be a list")
    indexed: dict = {}
    for index, row in enumerate(rows):
        row_id = row.get("id") if isinstance(row, dict) else None
        _require(isinstance(row_id, str), f"A {kind} declaration has no string id")
        _require(row_id and row_id == row_id.strip(),
                 f"{field}[{index}]: id must not be blank or padded with whitespace")
        if row_id.startswith("RHEA:"):
            _require(row_id not in indexed, f"Duplicate Rhea {kind} declaration: {row_id}")
            indexed[row_id] = row
    return indexed


def _indexed_edges(data: dict) -> Iterator[tuple[int, dict]]:
    edges = data.get("mechanistic_edges", [])
    _require(isinstance(edges, list), "mechanistic_edges must be a list")
    for index, edge in enumerate(edges):
        _require(isinstance(edge, dict), f"mechanistic_edges[{index}] must be a mapping")
        yield index, edge


def rhea_checks(projection: dict, data: dict) -> list[dict]:
    """Reconcile the record's Rhea material edges with the hash-pinned native RDF.

    Raises ValueError naming the first disagreement. Only the material locator
    grammar this record uses is accepted. Each RHEA: reaction and reference must be
    declared once, and no material edge may put a scoped reaction on its chemical end.
    """
    _require(projection.get("sha256") == RHEA_SHA256, "Rhea projection hash mismatch")
    descriptions = projection["descriptions"]

    def pairs(uri: str) -> list:
        _require(uri in descriptions, "Rhea description missing: " + uri)
        return descriptions[uri]["pairs"]

    def values(uri: str, predicate: str) -> list[str]:
        return [value for tag, value in pairs(uri) if tag == predicate]

    def one(uri: str, predicate: str) -> str:
        found = values(uri, predicate)
        _require(len(found) == 1, f"Expected one {predicate} for {uri}")
        return found[0]

    # A second row with the same id would otherwise shadow the first, so a conflicting
    # hash or direction could pass or fail depending on list order (#857).
    references = _unique_rhea_rows(data, "references", "reference")
    reactions = _unique_rhea_rows(data, "reactions", "reaction")
    _require(set(reactions) == SCOPED_REACTIONS, "Unexpected scoped Rhea reactions")
    expected: Counter = Counter()
    for reaction_id, reaction in sorted(reactions.items()):
        uri = BASE + reaction_id.split(":", 1)[1]
        _require(one(uri, "rh:accession") == reaction_id,
                 "Native reaction accession mismatch: " + reaction_id)
        _require(references.get(reaction_id, {}).get("source_sha256") == RHEA_SHA256,
                 "Rhea reference hash mismatch: " + reaction_id)
        _require(reaction.get("direction") == "left_to_right",
                 "Record direction is not left_to_right: " + reaction_id)
        for side, suffix in (("substrates", "_L"), ("products", "_R")):
            side_uri = one(uri, "rh:" + side)
            _require(side_uri.endswith(suffix),
                     "Native directed reaction is not left-to-right: " + reaction_id)
            # Every participant is listed once under the generic rh:contains and
            # once under rh:contains<N>; fail closed on any other stoichiometry.
            listed: Counter = Counter()
            counted: Counter = Counter()
            for tag, participant_uri in pairs(side_uri):
                if tag == "rh:contains":
                    listed[participant_uri] += 1
                elif tag.startswith("rh:contains"):
                    stoichiometry = STOICHIOMETRY_TAG.fullmatch(tag)
                    _require(stoichiometry,
                             f"Unsupported native stoichiometry tag {tag} on {side_uri}")
                    counted[participant_uri] += 1
                    key = (reaction_id, side, participant_uri, int(stoichiometry.group(1)))
                    expected[key] += 1
            _require(listed and listed == counted,
                     "Native side participant lists disagree: " + side_uri)

    observed: Counter = Counter()
    results = []
    # Check each entry's shape before any method lookup or set membership, so a malformed
    # entry fails in one line instead of escaping main() as a traceback (#863).
    for index, edge in _indexed_edges(data):
        predicate = edge.get("predicate")
        _require(isinstance(predicate, str),
                 f"mechanistic_edges[{index}]: predicate must be a string")
        _require(predicate and predicate == predicate.strip(),
                 f"mechanistic_edges[{index}]: predicate must not be blank or padded "
                 "with whitespace")
        if predicate not in {"consumes", "produces"}:
            continue
        where = "Material edge " + _text(edge, "id", "A material edge")
        subject, obj = _text(edge, "subject", where), _text(edge, "object", where)
        reaction_id, chemical_id = (obj, subject) if predicate == "consumes" else (subject, obj)
        if not reaction_id.startswith("RHEA:"):
            # Edges on other reactions are out of scope, but a scoped reaction on the
            # chemical end is a reversed material claim, not an unrelated one (#861).
            _require(chemical_id not in reactions,
                     f"{where} has scoped reaction {chemical_id} on the wrong end of {predicate}")
            continue
        _require(reaction_id in reactions, "Material edge cites an undeclared Rhea reaction")
        _require(re.fullmatch(r"CHEBI:[0-9]+", chemical_id), "Expected an exact ChEBI participant")
        # Compare only what the record states; a default would report an absent record
        # coefficient as verified (#858).
        _require(edge.get("coefficient") is not None,
                 f"{where}: coefficient must be stated explicitly")
        coefficient = edge["coefficient"]
        _require(type(coefficient) is int and coefficient > 0, "Invalid edge coefficient")
        side = "substrates" if predicate == "consumes" else "products"
        uri = BASE + reaction_id.split(":", 1)[1]
        items = edge.get("evidence") or []
        _require(isinstance(items, list) and all(isinstance(e, dict) for e in items),
                 f"{where}: evidence must be a list of mappings")
        evidence = []
        for index, item in enumerate(items):
            reference_id = _reference_id(item, f"{where} evidence[{index}]")
            if reference_id.startswith("RHEA:"):
                evidence.append(item)
        _require(len(evidence) == 1 and evidence[0]["reference_id"] == reaction_id,
                 "Expected one matching Rhea material evidence item")
        match = MATERIAL_LOCATOR.fullmatch(_text(evidence[0], "source_locator", where))
        _require(match, "Unsupported or missing Rhea material locator")
        source_uri, source_side, side_uri, source_coefficient, participant_uri = match.groups()
        _require(source_uri == uri and source_side == side, "Locator reaction or side mismatch")
        _require(one(uri, "rh:" + side) == side_uri, "Locator side URI mismatch")
        _require(int(source_coefficient) == coefficient, "Locator coefficient mismatch")
        _require(participant_uri in values(side_uri, f"rh:contains{coefficient}"),
                 "Native side does not contain this participant with this coefficient")
        compound_uri = one(participant_uri, "rh:compound")
        compound = descriptions[participant_uri].get("compound", {})
        _require(compound.get("uri") == compound_uri, "Compound projection link mismatch")
        compound_pairs = compound.get("pairs", [])
        chebi = [v for k, v in compound_pairs if k == "rh:chebi"]
        accession = [v for k, v in compound_pairs if k == "rh:accession"]
        _require(chebi == [CHEBI_PURL + chemical_id.split(":", 1)[1]]
                 and accession == [chemical_id], "Native chemical identity mismatch")
        observed[(reaction_id, side, participant_uri, coefficient)] += 1
        results.append({
            "edge": edge["id"], "reaction": reaction_id, "side": side,
            "participant_uri": participant_uri, "chemical_id": chemical_id,
            "coefficient": coefficient, "verified": True,
        })
    missing = sorted(expected - observed)
    extra = sorted(observed - expected)
    _require(not missing and not extra,
             "Record material edges do not cover each native reaction side exactly "
             f"(missing {missing}, extra {extra})")
    return results


def quote_checks(downloads: Path, data: dict) -> list[dict]:
    results = []
    for index, edge in _indexed_edges(data):
        where = f"mechanistic_edges[{index}]"
        items = edge.get("evidence", [])
        _require(isinstance(items, list), f"{where}.evidence must be a list")
        for item_index, evidence in enumerate(items):
            item_where = f"{where}.evidence[{item_index}]"
            _require(isinstance(evidence, dict), f"{item_where} must be a mapping")
            if "quote" not in evidence:
                continue
            quote = evidence["quote"]
            _require(isinstance(quote, str), f"{item_where}: quote must be a string")
            _require(quote.strip(), f"{item_where}: quote must not be blank")
            ref = _reference_id(evidence, item_where)
            if not ref.startswith("PMID:"):
                continue
            pmid = ref.removeprefix("PMID:")
            _require(re.fullmatch(r"[0-9]+", pmid),
                     f"{item_where}: reference_id must contain ASCII digits after PMID:")
            edge_id = _text(edge, "id", where)
            core_path = downloads / f"epmc-{pmid}" / "core.json"
            core = json.loads(core_path.read_text(encoding="utf-8"))
            abstract = core["resultList"]["result"][0].get("abstractText", "")
            results.append({
                "edge": edge_id, "pmid": pmid, "quote": quote,
                "exact_substring": quote in abstract, "length": len(quote),
            })
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--downloads", type=Path, help="fetch-script --out-dir, for quote checks")
    parser.add_argument("--record", type=Path)
    parser.add_argument(
        "--rhea", action="store_true",
        help="project the Rhea original; with --record, reconcile the material edges",
    )
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[2])
    args = parser.parse_args()
    if not args.rhea and args.record is None:
        parser.error("nothing to check: give --rhea, --record or both")
    if args.record is not None and not args.rhea and args.downloads is None:
        parser.error("--record without --rhea checks only quotes, so it needs --downloads")
    data = None
    if args.record is not None:
        data = yaml.safe_load(args.record.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise SystemExit("Record root must be a mapping")
    report: dict = {}
    if args.rhea:
        report["rhea"] = rhea_projection(args.repo / RHEA_RDF)
        report["rhea_mode"] = "projection_only" if args.record is None else "record_reconciliation"
        if data is not None:
            try:
                report["rhea_checks"] = rhea_checks(report["rhea"], data)
            except ValueError as error:
                raise SystemExit(f"Rhea material check failed: {error}") from None
    if data is not None:
        if args.downloads is None:
            report["quote_mode"] = "skipped_no_downloads"
            print("Quote checks skipped: --downloads was not given.", file=sys.stderr)
        else:
            report["quote_mode"] = "checked"
            try:
                report["quotes"] = quote_checks(args.downloads, data)
            except ValueError as error:
                raise SystemExit(f"Quote check failed: {error}") from None
    print(json.dumps(report, indent=1))
    if any(not q["exact_substring"] or q["length"] > 400 for q in report.get("quotes", [])):
        sys.exit(1)


if __name__ == "__main__":
    main()
