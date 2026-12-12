"""Stage CLAW saved-coordinate assets from the immutable inputs of a native Pages release."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import subprocess
from collections import defaultdict
from html.parser import HTMLParser
from pathlib import Path
from tempfile import TemporaryDirectory

from pathwaymech.cross_mech import record_slug


class MapPayload(HTMLParser):
    def __init__(self, source: bytes, element_id: str):
        super().__init__()
        self.element_id = element_id
        self.active = False
        self.parts: list[str] = []
        self.found = False
        self.feed(source.decode("utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "script" and attrs.get("id") == self.element_id:
            if self.found or attrs.get("type") != "application/json":
                raise ValueError(f"Ambiguous JSON map payload: {self.element_id}")
            self.active = self.found = True

    def handle_endtag(self, tag):
        if tag == "script":
            self.active = False

    def handle_data(self, data):
        if self.active:
            self.parts.append(data)

    def read(self):
        return json.loads("".join(self.parts))


def json_bytes(data) -> bytes:
    return (
        json.dumps(data, ensure_ascii=False, allow_nan=False, separators=(",", ":"), sort_keys=True)
        + "\n"
    ).encode("utf-8")


def _point(row: dict, routes: dict, *, catalogue_entity: bool) -> dict:
    for axis in ("x", "y"):
        value = row[axis]
        if type(value) not in (int, float) or not math.isfinite(value) or not 0 <= value <= 1:
            raise ValueError(f"Invalid saved coordinate for {row['id']}")
    if any(not isinstance(row[k], str) or not row[k].strip() for k in ("id", "label")):
        raise ValueError("A saved point needs an ID and display label")
    if row["url"] not in routes or (catalogue_entity and routes[row["url"]]["id"] != row["id"]):
        raise ValueError(f"Wrong record destination for {row['id']}")
    common = {"id", "label", "url", "x", "y", "pathway_urls", "pathway_labels", "proteins"}
    result = {key: row[key] for key in ("id", "label", "x", "y")}
    result["page"] = row["url"]
    # Preserve the native filter, colour and tooltip fields for a later viewer cutover.
    result["metadata"] = {key: value for key, value in row.items() if key not in common}
    terms = [
        *row.get("taxa", []),
        *row.get("proteins", []),
        row.get("gene_symbol"),
        row.get("taxon"),
    ]
    result["search_terms"] = list(dict.fromkeys(value for value in terms if value))
    if "pathway_urls" in row:
        urls, labels = row["pathway_urls"], row["pathway_labels"]
        if row["url"] not in urls or len(set(urls)) != len(urls) or len(urls) != len(labels):
            raise ValueError(f"Invalid ordered destinations for {row['id']}")
        links = []
        for url, label in zip(urls, labels, strict=True):
            if url not in routes or routes[url]["label"] != label:
                raise ValueError(f"Unknown or mislabeled record destination for {row['id']}")
            links.append({"page": url, "label": label})
        result["links"] = links
    if "proteins" in row:
        result["members"] = row["proteins"]
    return result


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
        or not raw.get("model")
        or not raw.get("method")
        or raw["method"] == "catalogue-grid"
        or any(raw[key] != normalized[key] for key in ("model", "method"))
        or len({p["id"] for p in points}) != len(points)
    ):
        raise ValueError(f"{set_id} needs a real saved projection and unique points")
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
        **{k: raw[k] for k in ("dim", "pooling", "max_length") if k in raw},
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
    texts = [_point(row, routes, catalogue_entity=True) for row in text["points"]]
    proteins = [_point(row, routes, catalogue_entity=False) for row in sequence["proteins"]]
    centroids = [_point(row, routes, catalogue_entity=True) for row in sequence["pathways"]]
    # The native renderer can omit missing records or substitute positions. A provenance-bound
    # export must account for every original ID and coordinate before it claims the source hash.
    source_text = [
        (p[3], p[0], p[1]) if isinstance(p, list) else (p["id"], p["x"], p["y"])
        for p in text_raw["points"]
    ]
    if [(p["id"], p["x"], p["y"]) for p in texts] != source_text or text_raw.get(
        "n", len(source_text)
    ) != len(texts):
        raise ValueError("Text records or coordinates differ from the saved source")
    by_id = {row["id"]: row["page"] for row in catalogue}
    members = defaultdict(list)
    if len(seq_raw["points"]) != len(proteins) or seq_raw["n"] != len(proteins):
        raise ValueError("Protein coverage differs from the saved source")
    for row, point in zip(seq_raw["points"], proteins, strict=True):
        dests = [by_id[r["id"]] for r in row["records"]]
        primary = [by_id[r["id"]] for r in row["records"] if r["href"] == row["primary_href"]]
        if (
            (row["protein_id"], row["x"], row["y"]) != (point["id"], point["x"], point["y"])
            or primary != [point["page"]]
            or dests != [link["page"] for link in point["links"]]
        ):
            raise ValueError(f"Protein coordinates or destinations differ for {point['id']}")
        for record in row["records"]:
            members[record["id"]].append(point)
    if [p["id"] for p in centroids] != sorted(members) or seq_raw["n_pathways_covered"] != len(
        centroids
    ):
        raise ValueError("Centroid coverage differs from the source membership")
    for centroid in centroids:
        group = members[centroid["id"]]
        if centroid["members"] != [p["id"] for p in group] or any(
            centroid[a] != round(sum(p[a] for p in group) / len(group), 4) for a in ("x", "y")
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
    for asset, filename in [(text_set, "corpus_map.json"), (seq_set, "sequence_map.json")]:
        asset["source"]["path"] = f"data/embeddings/{filename}"
    return text_set, seq_set


def stage(repo: Path, revision: str, output: Path):
    """Read a single committed snapshot and publish its complete staging directory atomically."""

    def git(*args):
        return subprocess.check_output(["git", "-C", str(repo), *args])

    repo = Path(git("rev-parse", "--show-toplevel").decode().strip())
    commit = (
        git("rev-parse", "--verify", "--end-of-options", revision + "^{commit}").decode().strip()
    )

    def read(path):
        return git("show", f"{commit}:{path}")

    catalogue = read("pages/pathway_index.json")
    assets = build_assets(
        json.loads(catalogue)["records"],
        MapPayload(read("pages/map.html"), "corpus-map-data").read(),
        MapPayload(read("pages/sequence-map.html"), "seq-map-data").read(),
        read("data/embeddings/corpus_map.json"),
        read("data/embeddings/sequence_map.json"),
        commit,
    )
    output = output.resolve()
    if output.exists() or output.is_relative_to(repo.resolve() / "pages"):
        raise ValueError("Choose a new staging directory outside the public pages directory")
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
                    "default_view": "pathways"
                    if asset["modality"] == "sequence"
                    else asset["view_id"],
                }
            )
        (staged / "index.json").write_bytes(
            json_bytes(
                {
                    "format_version": 1,
                    "default_set": sets[0]["id"],
                    "sets": sets,
                    "catalogue": {
                        "revision": commit,
                        "path": "pages/pathway_index.json",
                        "sha256": hashlib.sha256(catalogue).hexdigest(),
                    },
                }
            )
        )
        staged.rename(output)
    return commit


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path.cwd(), help="PathwayMech checkout")
    parser.add_argument(
        "--revision", default="HEAD", help="Git revision of all five release inputs"
    )
    parser.add_argument("--out", type=Path, required=True, help="New staging directory")
    args = parser.parse_args(argv)
    try:
        commit = stage(args.repo, args.revision, args.out)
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
