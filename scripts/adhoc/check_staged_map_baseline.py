"""Compare a staged saved-coordinate bundle to the independent #906 receipt (2026-12-12).

Inputs: staged bundle, baseline receipt, PathwayMech Git checkout. Output: verified
point populations, complete native metadata, ordered links, coordinates and memberships.
"""

import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path

from pathwaymech.saved_maps import MapPayload, native_dimension


def digest(data):
    return hashlib.sha256(data).hexdigest()


def fingerprint(value):
    return digest(
        json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    )


def same(actual, expected, description):
    if actual != expected:
        raise ValueError(f"{description} differs: got {actual!r}, expected {expected!r}")


def check_fingerprint(expected, description, *representations):
    if not any(fingerprint(rows) == expected for rows in representations):
        raise ValueError(f"{description} differs from receipt")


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
    revision = catalogue["revision"]
    if not isinstance(revision, str) or not re.fullmatch(r"[0-9a-f]{40}", revision):
        raise ValueError("Expected a full source commit SHA")
    same(catalogue["path"], "pages/pathway_index.json", "Catalogue path")
    files = {
        "pages/pathway_index.json",
        "pages/map.html",
        "pages/sequence-map.html",
        "data/embeddings/corpus_map.json",
        "data/embeddings/sequence_map.json",
    }
    same(set(index["source_files"]), files, "Source file paths")

    def git(*args):
        try:
            return subprocess.check_output(["git", "-C", str(repo), *args])
        except subprocess.CalledProcessError as error:
            raise ValueError("Could not read the staged release from Git") from error

    same(git("cat-file", "-t", revision).strip(), b"commit", "Git object type")
    inputs = {path: git("cat-file", "blob", f"{revision}:{path}") for path in files}
    same(
        {path: digest(raw) for path, raw in inputs.items()},
        index["source_files"],
        "Git source bytes",
    )
    if "source_html_sha256" in baseline:
        reference = baseline["source_commit"]
        if not isinstance(reference, str) or not re.fullmatch(r"[0-9a-f]{40}", reference):
            raise ValueError("Expected an immutable baseline source commit")
        for page in ("map.html", "sequence-map.html"):
            path = "pages/" + page
            expected = baseline["source_html_sha256"][page]
            same(
                digest(git("cat-file", "blob", f"{reference}:{path}")),
                expected,
                "Baseline HTML " + page,
            )
            same(digest(inputs[path]), expected, "Staged HTML " + page)
    source = inputs[catalogue["path"]]
    same(digest(source), catalogue["sha256"], "Catalogue source")
    routes = {row["id"]: row["page"] for row in json.loads(source)["records"]}
    same(len(routes), baseline["catalogue"]["count"], "Catalogue size")
    same(fingerprint(routes), baseline["catalogue"]["record_routes_sha256"], "Catalogue routes")

    def check_rows(kind, rows, original):
        geometry, original_geometry = [], []
        metadata, normalized_rows = [], []
        for p, source_row in zip(rows, original, strict=True):
            if p["metadata"].keys() & {
                "id",
                "label",
                "x",
                "y",
                "url",
                "pathway_urls",
                "pathway_labels",
                "proteins",
            }:
                raise ValueError("Reserved point metadata field")
            # Numeric equality is exact. JSON spelling only matters to legacy digests.
            xy = [p["x"], p["y"]]
            original_xy = [source_row["x"], source_row["y"]]
            if any(type(v) not in (float, int) or not 0 <= v <= 1 for v in xy + original_xy):
                raise ValueError(f"Invalid {kind} coordinate")
            same(xy, original_xy, kind + " Git point coordinates")
            native = {
                **p["metadata"],
                "id": p["id"],
                "label": p["label"],
                "url": p["page"],
            }
            destinations = [p["page"]]
            if kind == "proteins":
                destinations = [link["page"] for link in p["links"]]
                native["pathway_urls"] = destinations
                native["pathway_labels"] = [link["label"] for link in p["links"]]
            elif kind == "pathway_centroids":
                destinations = native["proteins"] = p["members"]
            coordinates = [0.0 if v == 0 else float(v) for v in xy]
            geometry.append([p["id"], coordinates, p["page"], destinations])
            original_geometry.append([p["id"], original_xy, p["page"], destinations])
            metadata.append(native)
            normalized_rows.append({**native, "x": coordinates[0], "y": coordinates[1]})
            components = [
                *(source_row.get("taxa") or []),
                *(source_row.get("proteins") or []),
                source_row.get("gene_symbol"),
                source_row.get("taxon"),
            ]
            expected_terms = list(
                dict.fromkeys(t for t in components if isinstance(t, str) and t.strip())
            )
            same(p["search_terms"], expected_terms, kind + " search terms")
        original_metadata = [
            {k: v for k, v in row.items() if k not in {"x", "y"}} for row in original
        ]
        same(fingerprint(metadata), fingerprint(original_metadata), kind + " Git point metadata")
        same(len(rows), baseline[kind]["count"], kind + " count")
        check_fingerprint(
            baseline[kind]["ordered_points_sha256"], kind + " geometry", geometry, original_geometry
        )
        # Older metadata receipts included both coordinates. Retain their native
        # and float spellings only at this boundary, after checking every other field.
        check_fingerprint(
            baseline[kind]["served_point_metadata_sha256"],
            kind + " metadata",
            metadata,
            original,
            normalized_rows,
        )

    same(index["default_set"], "pathway-text", "Default set")
    same([s["id"] for s in index["sets"]], ["pathway-text", "protein-sequence"], "Ordered map sets")
    entries = {s["id"]: s for s in index["sets"]}
    for name, kind in [("pathway-text", "text"), ("protein-sequence", "proteins")]:
        entry = entries[name]
        same(entry["path"], name + ".json", name + " asset path")
        data = (bundle / entry["path"]).read_bytes()
        same(digest(data), entry["sha256"], name + " asset")
        asset = json.loads(data)
        check_coverage(entry, asset, kind, baseline[kind]["count"], len(routes))
        same(asset["set_id"], name, name + " identifier")
        source_path = "data/embeddings/" + (
            "corpus_map.json" if kind == "text" else "sequence_map.json"
        )
        same(asset["source"]["path"], source_path, name + " coordinate path")
        same(asset["source"]["sha256"], digest(inputs[source_path]), name + " Git coordinates")
        raw = json.loads(inputs[source_path])
        page, element = (
            ("pages/map.html", "corpus-map-data")
            if kind == "text"
            else ("pages/sequence-map.html", "seq-map-data")
        )
        native = MapPayload(inputs[page], element).read()
        dimension = native_dimension(raw, native, name)
        encoder = {
            "model": raw["model"],
            **({"dim": dimension} if dimension is not None else {}),
            **{k: raw[k] for k in ("pooling", "max_length") if raw.get(k) is not None},
        }
        # JSON types matter here. Python considers True, 1 and 1.0 equal.
        same(fingerprint(asset["encoder"]), fingerprint(encoder), name + " Git encoder")
        projection = {"implementation": raw["method"]}
        if "distance" in raw:
            projection["distance"] = raw["distance"]
        same(asset["projection"], projection, name + " Git projection")
        same(
            asset["frame"],
            {"xmin": 0, "xmax": 1, "ymin": 0, "ymax": 1, "y_direction": "up"},
            name + " frame",
        )
        same(asset["source"]["sha256"], baseline[kind]["source_sha256"], name + " source")
        same(asset["source"]["revision"], catalogue["revision"], name + " release")
        same(asset["encoder"]["model"], baseline[kind]["model"], name + " model")
        same(asset["projection"]["implementation"], baseline[kind]["projection"], name + " method")
        check_rows(kind, asset["points"], native["points" if kind == "text" else "proteins"])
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
            same(layer["id"], "pathways", "Centroid view ID")
            same(layer["aggregation"], "mean-projected-coordinates", "Centroid aggregation")
            check_rows("pathway_centroids", layer["points"], native["pathways"])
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
