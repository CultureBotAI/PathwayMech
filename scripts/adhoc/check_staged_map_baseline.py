"""Compare a staged saved-coordinate bundle to the independent #906 receipt (2026-12-12).

Inputs: staged bundle, baseline receipt, PathwayMech Git checkout. Output: verified
point populations, complete native metadata, ordered links, coordinates and memberships.
"""

import argparse
import hashlib
import json
import subprocess
from pathlib import Path


def digest(data):
    return hashlib.sha256(data).hexdigest()


def fingerprint(value):
    return digest(
        json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    )


def same(actual, expected, description):
    if actual != expected:
        raise ValueError(f"{description} differs: got {actual!r}, expected {expected!r}")


def check_coverage(entry, asset, kind, count, catalogue_count):
    coverage = asset["coverage"]
    same(entry["coverage"], coverage, kind + " index coverage")
    same(coverage["shown"], count, kind + " plotted population")
    same(coverage["total"], catalogue_count if kind == "text" else None, kind + " total")
    for field in ["embedded", "eligible"] + (["total"] if kind == "proteins" else []):
        same(coverage[field], None, kind + " " + field)
        reason = coverage["reasons"].get(field)
        if not isinstance(reason, str) or not reason.strip():
            raise ValueError(f"{kind} needs a reason for unknown {field} coverage")


def compare(bundle, baseline, repo):
    index = json.loads((bundle / "index.json").read_bytes())
    catalogue = index["catalogue"]
    source = subprocess.check_output(
        ["git", "-C", str(repo), "show", f"{catalogue['revision']}:pages/pathway_index.json"]
    )
    same(digest(source), catalogue["sha256"], "Catalogue source")
    routes = {row["id"]: row["page"] for row in json.loads(source)["records"]}
    same(len(routes), baseline["catalogue"]["count"], "Catalogue size")
    same(fingerprint(routes), baseline["catalogue"]["record_routes_sha256"], "Catalogue routes")

    def check_rows(kind, rows):
        geometry, metadata = [], []
        for p in rows:
            native = {
                **p["metadata"],
                "id": p["id"],
                "label": p["label"],
                "x": p["x"],
                "y": p["y"],
                "url": p["page"],
            }
            destinations = [p["page"]]
            if kind == "proteins":
                destinations = [link["page"] for link in p["links"]]
                native["pathway_urls"] = destinations
                native["pathway_labels"] = [link["label"] for link in p["links"]]
            elif kind == "pathway_centroids":
                destinations = native["proteins"] = p["members"]
            geometry.append([p["id"], [p["x"], p["y"]], p["page"], destinations])
            metadata.append(native)
        same(len(rows), baseline[kind]["count"], kind + " count")
        same(fingerprint(geometry), baseline[kind]["ordered_points_sha256"], kind + " geometry")
        same(
            fingerprint(metadata),
            baseline[kind]["served_point_metadata_sha256"],
            kind + " metadata",
        )

    entries = {s["id"]: s for s in index["sets"]}
    same(set(entries), {"pathway-text", "protein-sequence"}, "Map sets")
    for name, kind in [("pathway-text", "text"), ("protein-sequence", "proteins")]:
        entry = entries[name]
        data = (bundle / entry["path"]).read_bytes()
        same(digest(data), entry["sha256"], name + " asset")
        asset = json.loads(data)
        check_coverage(entry, asset, kind, baseline[kind]["count"], len(routes))
        same(asset["source"]["sha256"], baseline[kind]["source_sha256"], name + " source")
        same(asset["source"]["revision"], catalogue["revision"], name + " release")
        same(asset["encoder"]["model"], baseline[kind]["model"], name + " model")
        same(asset["projection"]["implementation"], baseline[kind]["projection"], name + " method")
        check_rows(kind, asset["points"])
        if kind == "proteins":
            multi = sum(len(p["links"]) > 1 for p in asset["points"])
            same(
                multi, baseline[kind]["points_with_multiple_destinations"], "Multi-record proteins"
            )
            (layer,) = asset["layers"]
            same(
                layer["coverage"],
                {"shown": baseline["pathway_centroids"]["count"], "total": len(routes)},
                "Centroid coverage",
            )
            same(layer["parent_sha256"], asset["source"]["sha256"], "Centroid parent")
            same(
                layer["coordinate_decimals"],
                baseline["pathway_centroids"]["coordinate_decimals"],
                "Centroid precision",
            )
            check_rows("pathway_centroids", layer["points"])
    print(
        f"Verified {len(routes)} catalogue records, {baseline['text']['count']} text points, "
        f"{baseline['proteins']['count']} protein points and "
        f"{baseline['pathway_centroids']['count']} centroids against the baseline."
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bundle", type=Path, required=True)
    parser.add_argument("--baseline", type=Path, required=True)
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    args = parser.parse_args()
    compare(args.bundle, json.loads(args.baseline.read_bytes()), args.repo)
