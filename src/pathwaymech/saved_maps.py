"""Stage CLAW saved-coordinate assets from the immutable inputs of a native Pages release."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import subprocess
from collections import defaultdict
from pathlib import Path
from tempfile import TemporaryDirectory

from pathwaymech.cross_mech import record_slug
from pathwaymech.native_map_html import parse_map_html
from pathwaymech.staged_map_routes import sequence_default, stage_routes

CATALOGUE = "pages/pathway_index.json"
TEXT_PAGE = "pages/map.html"
SEQUENCE_PAGE = "pages/sequence-map.html"
TEXT_SOURCE = "data/embeddings/corpus_map.json"
SEQUENCE_SOURCE = "data/embeddings/sequence_map.json"


class MapPayload:
    def __init__(self, source: bytes, element_id: str):
        self.document = parse_map_html(source, element_id)
        matches = [node for node in self.document.iter() if node.get("id") == element_id]
        if not matches:
            raise ValueError(f"Missing JSON map payload: {element_id}")
        if (
            len(matches) != 1
            or matches[0].tag != "script"
            or matches[0].get("type") != "application/json"
        ):
            raise ValueError(f"Ambiguous JSON map payload: {element_id}")
        self.payload = matches[0].text or ""

    def read(self):
        return json.loads(self.payload)


def json_bytes(data) -> bytes:
    return (
        json.dumps(data, ensure_ascii=False, allow_nan=False, separators=(",", ":"), sort_keys=True)
        + "\n"
    ).encode("utf-8")


def _text(value):
    return isinstance(value, str) and bool(value.strip())


def _strings(value, field):
    if not isinstance(value, list) or not value or not all(_text(item) for item in value):
        raise ValueError(f"Expected a nonempty list of strings for {field}")
    return value


def _point(row: dict, routes: dict, kind: str) -> dict:
    if any(not _text(row.get(k)) for k in ("id", "label", "url")):
        raise ValueError("A saved point needs an ID, display label and catalogue page")
    for axis in ("x", "y"):
        value = row.get(axis)
        if type(value) not in (int, float) or not math.isfinite(value) or not 0 <= value <= 1:
            raise ValueError(f"Invalid saved coordinate for {row['id']}")
    if row["url"] not in routes or (kind != "protein" and routes[row["url"]]["id"] != row["id"]):
        raise ValueError(f"Wrong record destination for {row['id']}")
    common = {"id", "label", "url", "x", "y", "pathway_urls", "pathway_labels", "proteins"}
    specific = row.keys() & {"pathway_urls", "pathway_labels", "proteins"}
    expected = {
        "text": set(),
        "protein": {"pathway_urls", "pathway_labels"},
        "centroid": {"proteins"},
    }
    if specific != expected[kind]:
        raise ValueError(f"Unexpected or missing {kind} link/member fields for {row['id']}")
    result = {key: row[key] for key in ("id", "label", "x", "y")}
    result["page"] = row["url"]
    # Preserve the native filter, colour and tooltip fields for a later viewer cutover.
    result["metadata"] = {key: value for key, value in row.items() if key not in common}
    taxa = row.get("taxa")
    if taxa is not None and not isinstance(taxa, list):
        raise ValueError(f"Expected a list of taxa for {row['id']}")
    members = _strings(row["proteins"], "proteins") if kind == "centroid" else []
    terms = [*(taxa or []), *members, row.get("gene_symbol"), row.get("taxon")]
    result["search_terms"] = list(dict.fromkeys(value for value in terms if _text(value)))
    if kind == "protein":
        urls = _strings(row["pathway_urls"], "pathway_urls")
        labels = _strings(row["pathway_labels"], "pathway_labels")
        if row["url"] not in urls or len(set(urls)) != len(urls) or len(urls) != len(labels):
            raise ValueError(f"Invalid ordered destinations for {row['id']}")
        links = []
        for url, label in zip(urls, labels, strict=True):
            if url not in routes or routes[url]["label"] != label:
                raise ValueError(f"Unknown or mislabeled record destination for {row['id']}")
            links.append({"page": url, "label": label})
        result["links"] = links
    if members:
        result["members"] = members
    return result


def native_dimension(raw: dict, native: dict, set_id: str) -> int | None:
    """Check the published dimension against the native renderer's source rules."""
    published = native.get("dim")
    expected = raw.get("dim")
    if set_id == "protein-sequence":
        if "dim" not in raw and "dim" not in native:
            return None  # Older snapshots omit the field on both sides.
        # _load_or_fallback_sequence_map supplies 1280 only for an absent key.
        expected = raw.get("dim", 1280)
    elif expected is None and published is None:
        return None  # Text projections may leave the dimension unspecified.
    if any(type(value) is not int or value <= 0 for value in (expected, published)):
        raise ValueError(f"{set_id} requires a positive integer dimension")
    if published != expected:
        raise ValueError(f"{set_id} native dimension differs from its source")
    return expected


def _asset(
    raw: dict,
    source: bytes,
    normalized: dict,
    revision: str,
    set_id: str,
    entity: str,
    modality: str,
    view: str,
    label: str,
    points: list,
    total: int | None,
):
    if (
        not points
        or any(
            not _text(raw.get(key)) or raw[key] != normalized.get(key)
            for key in ("model", "method")
        )
        or raw["method"].strip() == "catalogue-grid"
        or len({p["id"] for p in points}) != len(points)
    ):
        raise ValueError(f"{set_id} needs a real saved projection and unique points")
    if any(k in raw for k in ("coverage", "embedded", "eligible", "total")):
        raise ValueError(
            f"{set_id} includes a new coverage schema that requires an explicit mapping"
        )
    dimension = native_dimension(raw, normalized, set_id)
    if "distance" in raw and not _text(raw["distance"]):
        raise ValueError(f"{set_id} needs a nonblank recorded projection distance")
    if "distance" in normalized and (
        not _text(normalized["distance"]) or normalized["distance"] != raw.get("distance")
    ):
        raise ValueError(f"{set_id} normalized distance differs from its source")
    coverage = {
        "shown": len(points),
        "embedded": None,
        "eligible": None,
        "total": total,
        "reasons": {
            "embedded": "The saved projection does not enumerate its complete input vectors.",
            "eligible": "The saved projection does not enumerate its eligible population.",
        },
    }
    if total is None:
        coverage["reasons"]["total"] = "The source counts plotted proteins only."
    encoder = {
        "model": raw["model"],
        **({"dim": dimension} if dimension is not None else {}),
        **{k: raw[k] for k in ("pooling", "max_length") if raw.get(k) is not None},
    }
    projection = {"implementation": raw["method"]}
    if raw.get("distance"):
        projection["distance"] = raw["distance"]
    return {
        "format_version": 1,
        "set_id": set_id,
        "entity_type": entity,
        "modality": modality,
        "view_id": view,
        "view_label": label,
        "source": {"revision": revision, "sha256": hashlib.sha256(source).hexdigest()},
        "encoder": encoder,
        "projection": projection,
        "coverage": coverage,
        "points": points,
        "frame": {"xmin": 0, "xmax": 1, "ymin": 0, "ymax": 1, "y_direction": "up"},
    }


def build_assets(
    catalogue, text, sequence, text_source: bytes, sequence_source: bytes, revision: str
):
    routes = {row["page"]: row for row in catalogue}
    if (
        not routes
        or len(routes) != len(catalogue)
        or any(row["page"] != f"records/{record_slug(row['id'])}.html" for row in catalogue)
    ):
        raise ValueError("The catalogue must have unique native record routes")
    text_raw = json.loads(text_source)
    seq_raw = json.loads(sequence_source)
    if text.get("method") == "catalogue-grid":
        raise ValueError("The catalogue grid is not a saved projection")
    texts = [_point(row, routes, "text") for row in text["points"]]
    proteins = [_point(row, routes, "protein") for row in sequence["proteins"]]
    centroids = [_point(row, routes, "centroid") for row in sequence["pathways"]]
    # The native renderer can omit missing records or substitute positions. A provenance-bound
    # export must account for every original ID and coordinate before it claims the source hash.
    source_text = [
        (p[3], p[0], p[1]) if isinstance(p, list) else (p["id"], p["x"], p["y"])
        for p in text_raw["points"]
    ]
    text_count = text_raw.get("n", len(source_text))
    if (
        [(p["id"], p["x"], p["y"]) for p in texts] != source_text
        or type(text_count) is not int
        or text_count != len(texts)
        or any(type(n) not in (float, int) for _, x, y in source_text for n in (x, y))
    ):
        raise ValueError("Text records or coordinates differ from the saved source")
    by_id = {row["id"]: row["page"] for row in catalogue}
    members = defaultdict(list)
    if (
        len(seq_raw["points"]) != len(proteins)
        or type(seq_raw["n"]) is not int
        or seq_raw["n"] != len(proteins)
    ):
        raise ValueError("Protein coverage differs from the saved source")
    for row, point in zip(seq_raw["points"], proteins, strict=True):
        if not _text(row.get("primary_href")) or any(
            r.get("id") not in by_id or not _text(r.get("href")) for r in row["records"]
        ):
            raise ValueError(
                f"Unknown source record or missing primary destination for {point['id']}"
            )
        dests = [by_id[r["id"]] for r in row["records"]]
        primary = [by_id[r["id"]] for r in row["records"] if r["href"] == row["primary_href"]]
        if (
            (row["protein_id"], row["x"], row["y"]) != (point["id"], point["x"], point["y"])
            or any(type(row[a]) not in (int, float) for a in ("x", "y"))
            or primary != [point["page"]]
            or dests != [link["page"] for link in point["links"]]
        ):
            raise ValueError(f"Protein coordinates or destinations differ for {point['id']}")
        for record in row["records"]:
            members[record["id"]].append(point)
    if (
        [p["id"] for p in centroids] != sorted(members)
        or type(seq_raw["n_pathways_covered"]) is not int
        or seq_raw["n_pathways_covered"] != len(centroids)
    ):
        raise ValueError("Centroid coverage differs from the source membership")
    for centroid in centroids:
        group = members[centroid["id"]]
        if centroid["members"] != [p["id"] for p in group] or any(
            centroid[a] != round(math.fsum(p[a] for p in group) / len(group), 4)
            for a in ("x", "y")
        ):
            raise ValueError(f"Centroid differs from its source members: {centroid['id']}")
    text_set = _asset(
        text_raw,
        text_source,
        text,
        revision,
        "pathway-text",
        "pathway",
        "text",
        "texts",
        "Pathway texts",
        texts,
        len(routes),
    )
    seq_set = _asset(
        seq_raw,
        sequence_source,
        sequence,
        revision,
        "protein-sequence",
        "protein",
        "sequence",
        "proteins",
        "Proteins",
        proteins,
        None,
    )
    seq_set["layers"] = [
        {
            "id": "pathways",
            "label": "Pathway centroids",
            "entity_type": "pathway",
            "parent_sha256": seq_set["source"]["sha256"],
            "aggregation": "mean-projected-coordinates",
            "coordinate_decimals": 4,
            "coverage": {"shown": len(centroids), "total": len(routes)},
            "points": centroids,
        }
    ]
    text_set["source"]["path"] = TEXT_SOURCE
    seq_set["source"]["path"] = SEQUENCE_SOURCE
    return text_set, seq_set


def staging_destination(repo: Path, output: Path) -> Path:
    """Return an unused nonpublic destination without creating files or directories."""
    if (
        output.is_symlink()
        or output.exists()
        or output.resolve().is_relative_to((repo / "pages").resolve())
    ):
        raise ValueError("Choose a new staging directory outside the public pages directory")
    return output.resolve()


def stage(
    repo: Path,
    revision: str,
    output: Path,
    *,
    route_viewer: Path | None = None,
    viewport: bool = False,
):
    """Read a single committed snapshot and publish its complete staging directory atomically."""
    if viewport and route_viewer is None:
        raise ValueError("--preview-viewport requires --preview-with-claw CHECKOUT")

    def git(*args):
        return subprocess.check_output(["git", "-C", str(repo), *args])

    repo = Path(git("rev-parse", "--show-toplevel").decode().strip())
    output = staging_destination(repo, output)
    commit = (
        git("rev-parse", "--verify", "--end-of-options", revision + "^{commit}").decode().strip()
    )

    inputs = {
        path: git("cat-file", "blob", f"{commit}:{path}")
        for path in (CATALOGUE, TEXT_PAGE, SEQUENCE_PAGE, TEXT_SOURCE, SEQUENCE_SOURCE)
    }
    catalogue = inputs[CATALOGUE]
    sequence = MapPayload(inputs[SEQUENCE_PAGE], "seq-map-data")
    default_mode = sequence_default(sequence.document)
    assets = build_assets(
        json.loads(catalogue)["records"],
        MapPayload(inputs[TEXT_PAGE], "corpus-map-data").read(),
        sequence.read(),
        inputs[TEXT_SOURCE],
        inputs[SEQUENCE_SOURCE],
        commit,
    )
    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=output.parent) as temporary:
        staged = Path(temporary) / "bundle"
        staged.mkdir()
        sets = []
        for asset in assets:
            name = asset["set_id"] + ".json"
            encoded = json_bytes(asset)
            (staged / name).write_bytes(encoded)
            sets.append(
                {
                    "id": asset["set_id"],
                    "label": (
                        "Protein sequence map"
                        if asset["modality"] == "sequence"
                        else "Pathway text map"
                    ),
                    "entity_type": asset["entity_type"],
                    "modality": asset["modality"],
                    "status": "ready",
                    "point_format": "saved-coordinates-v1",
                    "path": name,
                    "sha256": hashlib.sha256(encoded).hexdigest(),
                    "coverage": asset["coverage"],
                    "default_view": (
                        default_mode if asset["modality"] == "sequence" else asset["view_id"]
                    ),
                }
            )
        (staged / "index.json").write_bytes(
            json_bytes(
                {
                    "format_version": 1,
                    "default_set": sets[0]["id"],
                    "sets": sets,
                    "source_files": {
                        path: hashlib.sha256(data).hexdigest() for path, data in inputs.items()
                    },
                    "catalogue": {
                        "revision": commit,
                        "path": CATALOGUE,
                        "sha256": hashlib.sha256(catalogue).hexdigest(),
                    },
                }
            )
        )
        if route_viewer is not None:
            stage_routes(repo, commit, staged, sets, route_viewer, viewport=viewport)
        staged.rename(output)
    return commit


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path.cwd(), help="PathwayMech checkout")
    parser.add_argument(
        "--revision", default="HEAD", help="Git revision of all five release inputs"
    )
    parser.add_argument("--out", type=Path, required=True, help="New staging directory")
    parser.add_argument(
        "--preview-with-claw",
        type=Path,
        metavar="CHECKOUT",
        help="Also stage the two local Pages entry routes using a pinned shared reader",
    )
    parser.add_argument(
        "--preview-viewport",
        action="store_true",
        help="Use the pinned pan-and-zoom candidate on both local preview routes",
    )
    args = parser.parse_args(argv)
    try:
        commit = stage(
            args.repo,
            args.revision,
            args.out,
            route_viewer=args.preview_with_claw,
            viewport=args.preview_viewport,
        )
    except (
        OSError,
        ValueError,
        KeyError,
        TypeError,
        IndexError,
        subprocess.CalledProcessError,
    ) as e:
        parser.exit(1, f"Cannot stage saved maps: {e}\n")
    print(f"Staged coordinates from {commit} at {args.out}")
    return 0
