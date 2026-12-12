"""Capture PathwayMech's three published map populations for CLAW #426 (2026-12-12).

Inputs are a directory containing the original map.html, sequence-map.html and
browse.html, and the matching data/embeddings directory. Print a reproducible
JSON receipt of IDs, geometry, destinations and membership for the viewer cutover.
"""

import argparse
import hashlib
import json
import math
from collections import defaultdict
from html.parser import HTMLParser
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def fingerprint(value):
    encoded = json.dumps(value, ensure_ascii=False, separators=(",", ":"), sort_keys=True)
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


class PublishedPage(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.routes = {}
        self.payloads = {}
        self.record = None
        self.payload = None
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "li":
            self.record = attrs.get("data-id")
        if tag == "a" and self.record:
            href = attrs.get("href", "")
            if href.startswith("records/"):
                require(
                    self.record not in self.routes, f"Duplicate catalogue route for {self.record}"
                )
                self.routes[self.record] = href
                self.record = None
        if tag == "script" and attrs.get("type") == "application/json":
            self.payload = attrs.get("id")
            if self.payload:
                require(self.payload not in self.payloads, f"Duplicate JSON script {self.payload}")
                self.payloads[self.payload] = ""

    def handle_endtag(self, tag):
        if tag == "li":
            self.record = None
        if tag == "script":
            self.payload = None

    def handle_data(self, data):
        if self.payload:
            self.payloads[self.payload] += data


def coordinates(x, y):
    require(
        all(type(axis) in (float, int) and math.isfinite(axis) for axis in (x, y)),
        "Missing or invalid projected position",
    )
    return [x, y]


def point(point_id, xy, primary, destinations):
    return [point_id, xy, primary, destinations]


def verify_points(expected, actual, name):
    require(expected, f"{name} has no points")
    require(len({p[0] for p in expected}) == len(expected), f"{name} has duplicate IDs")
    require(len(expected) == len(actual), f"{name} point count differs")
    for saved, served in zip(expected, actual, strict=True):
        require(saved == served, f"{name} point, coordinate or destination differs for {saved[0]}")
    return {"count": len(actual), "ordered_points_sha256": fingerprint(actual)}


def read_baseline(pages, embeddings):
    routes = PublishedPage(pages / "browse.html").routes
    require(
        routes and len(set(routes.values())) == len(routes), "Catalogue destinations are ambiguous"
    )
    text = json.loads(PublishedPage(pages / "map.html").payloads["corpus-map-data"])
    seq = json.loads(PublishedPage(pages / "sequence-map.html").payloads["seq-map-data"])
    text_path, seq_path = embeddings / "corpus_map.json", embeddings / "sequence_map.json"
    raw_text, raw_seq = (json.loads(path.read_bytes()) for path in (text_path, seq_path))
    text_rows = [
        point(pid, coordinates(x, y), routes[pid], [routes[pid]])
        for x, y, _, pid, *_ in raw_text["points"]
        if pid in routes
    ]
    require(len(text_rows) == raw_text["n"], "Text map includes unmapped or missing points")
    text_result = verify_points(
        text_rows,
        [point(p["id"], coordinates(p["x"], p["y"]), p["url"], [p["url"]]) for p in text["points"]],
        "Text map",
    )

    proteins = []
    members = defaultdict(list)
    for p in raw_seq["points"]:
        protein_id = p["protein_id"]
        records = p["records"]
        require(all(r["id"] in routes for r in records), f"Unmapped pathway for {protein_id}")
        require(
            records and len({r["id"] for r in records}) == len(records),
            f"Missing or duplicate pathway membership for {protein_id}",
        )
        destinations = [routes[r["id"]] for r in records]
        primary = next((routes[r["id"]] for r in records if r["href"] == p["primary_href"]), None)
        require(primary is not None, f"Cannot resolve primary destination for {protein_id}")
        xy = coordinates(p["x"], p["y"])
        proteins.append(point(protein_id, xy, primary, destinations))
        for record in records:
            members[record["id"]].append((protein_id, xy))
    protein_result = verify_points(
        proteins,
        [
            point(p["id"], coordinates(p["x"], p["y"]), p["url"], p["pathway_urls"])
            for p in seq["proteins"]
        ],
        "Protein map",
    )
    require(raw_seq["n"] == len(proteins), "Source protein count differs")

    centroids = []
    for pid, group in sorted(members.items()):
        xy = [
            round(sum(position[axis] for _, position in group) / len(group), 4) for axis in (0, 1)
        ]
        centroids.append([pid, xy, routes[pid], [protein_id for protein_id, _ in group]])
    centroid_result = verify_points(
        centroids,
        [[p["id"], coordinates(p["x"], p["y"]), p["url"], p["proteins"]] for p in seq["pathways"]],
        "Pathway centroids",
    )
    require(raw_seq["n_pathways_covered"] == len(centroids), "Source pathway coverage differs")
    for raw, served in ((raw_text, text), (raw_seq, seq)):
        require(
            all(raw[key] == served[key] for key in ("model", "method")), "Map provenance differs"
        )
    return {
        "catalogue": {"count": len(routes), "record_routes_sha256": fingerprint(routes)},
        "text": {
            **text_result,
            "model": raw_text["model"],
            "projection": raw_text["method"],
            "served_point_metadata_sha256": fingerprint(text["points"]),
            "source_sha256": hashlib.sha256(text_path.read_bytes()).hexdigest(),
        },
        "proteins": {
            **protein_result,
            "model": raw_seq["model"],
            "projection": raw_seq["method"],
            "served_point_metadata_sha256": fingerprint(seq["proteins"]),
            "source_sha256": hashlib.sha256(seq_path.read_bytes()).hexdigest(),
            "points_with_multiple_destinations": sum(len(row[3]) > 1 for row in proteins),
        },
        "pathway_centroids": {
            **centroid_result,
            "parent": "proteins",
            "coordinate_decimals": 4,
            "served_point_metadata_sha256": fingerprint(seq["pathways"]),
            "aggregation": "arithmetic mean of member projected positions",
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pages", type=Path, required=True)
    parser.add_argument("--embeddings", type=Path, default=Path("data/embeddings"))
    args = parser.parse_args()
    print(json.dumps(read_baseline(args.pages, args.embeddings), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
