"""Capture PathwayMech's three published map populations for CLAW #426 (2026-12-12).

Inputs are a directory containing the original map.html, sequence-map.html and
browse.html, and the matching data/embeddings directory. Print a reproducible
JSON receipt of IDs, geometry, destinations and membership for the viewer cutover.
"""

import argparse
import hashlib
import json
import math
import re
import subprocess
from collections import defaultdict
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin
from urllib.request import urlopen

from pathwaymech.saved_maps import native_dimension

REVISION = "782f2dba25c9cace9a32858a11e023d041ca4d90"
PAGE_NAMES = ("browse.html", "map.html", "sequence-map.html")
ROOT = Path(__file__).resolve().parents[2]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def fingerprint(value):
    encoded = json.dumps(value, ensure_ascii=False, separators=(",", ":"), sort_keys=True)
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


class PublishedPage(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.routes = {}
        self.payloads = {}
        self.list_depth = 0
        self.entries = []
        self.payload = None
        self.feed(html)
        self.close()
        require(not self.entries and not self.list_depth, "Incomplete catalogue list")

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in ("ul", "ol") and (self.list_depth or attrs.get("id") == "pathway-list"):
            self.list_depth += 1
        if tag == "li" and self.list_depth:
            record = attrs.get("data-id")
            if self.list_depth == 1:
                require(record, "Catalogue entry without an ID")
            self.entries.append((record, []))
        if tag == "a" and self.entries:
            href = attrs.get("href", "")
            if href.startswith("records/"):
                require(re.fullmatch(r"records/[^/?#\\]+\.html", href), "Invalid record route")
                for record, links in reversed(self.entries):
                    if record:
                        links.append(href)
                        break
        if tag == "script" and attrs.get("type") == "application/json":
            self.payload = attrs.get("id")
            if self.payload:
                require(self.payload not in self.payloads, f"Duplicate JSON script {self.payload}")
                self.payloads[self.payload] = ""

    def handle_endtag(self, tag):
        if tag == "li" and self.entries:
            record, links = self.entries.pop()
            if record:
                require(
                    record not in self.routes and len(links) == 1,
                    f"Catalogue entry needs one unique destination: {record}",
                )
                self.routes[record] = links[0]
        if tag in ("ul", "ol") and self.list_depth:
            self.list_depth -= 1
        if tag == "script":
            self.payload = None

    def handle_data(self, data):
        if self.payload:
            self.payloads[self.payload] += data


def coordinates(x, y):
    require(
        all(
            type(axis) in (float, int) and math.isfinite(axis) and 0 <= axis <= 1 for axis in (x, y)
        ),
        "Missing or invalid projected position",
    )
    return [0.0 if axis == 0 else float(axis) for axis in (x, y)]


def metadata_fingerprint(rows):
    normalized = []
    for row in rows:
        x, y = coordinates(row["x"], row["y"])
        normalized.append({**row, "x": x, "y": y})
    return fingerprint(normalized)


def point(point_id, xy, primary, destinations):
    return [point_id, xy, primary, destinations]


def verify_points(expected, actual, name):
    require(expected, f"{name} has no points")
    require(len({p[0] for p in expected}) == len(expected), f"{name} has duplicate IDs")
    require(len(expected) == len(actual), f"{name} point count differs")
    for saved, served in zip(expected, actual, strict=True):
        require(saved == served, f"{name} point, coordinate or destination differs for {saved[0]}")
    return {"count": len(actual), "ordered_points_sha256": fingerprint(actual)}


def published_inputs(documents):
    routes = PublishedPage(documents["browse.html"]).routes
    require(
        routes and len(set(routes.values())) == len(routes), "Catalogue destinations are ambiguous"
    )

    def native_payload(route, element):
        payloads = PublishedPage(documents[route]).payloads
        require(
            element in payloads,
            f"{route} lacks native #{element}. For the published shared viewer, "
            "follow docs/STAGE_SAVED_MAPS.md#verify-the-published-shared-maps.",
        )
        return json.loads(payloads[element])

    text = native_payload("map.html", "corpus-map-data")
    seq = native_payload("sequence-map.html", "seq-map-data")
    require(text["count"] == len(text["points"]), "Published text count differs")
    for key in ("protein", "pathway"):
        require(seq[key + "_count"] == len(seq[key + "s"]), "Published " + key + " count differs")
    return routes, text, seq


def served_rows(rows, layer):
    result = []
    for row in rows:
        destinations = (
            row["pathway_urls"]
            if layer == "proteins"
            else row["proteins"]
            if layer == "pathway_centroids"
            else [row["url"]]
        )
        result.append(point(row["id"], coordinates(row["x"], row["y"]), row["url"], destinations))
    return result


def compare_published(documents, receipt):
    routes, text, seq = published_inputs(documents)
    require(
        len(routes) == receipt["catalogue"]["count"]
        and fingerprint(routes) == receipt["catalogue"]["record_routes_sha256"],
        "Published catalogue differs from receipt",
    )
    for layer, rows in (
        ("text", text["points"]),
        ("proteins", seq["proteins"]),
        ("pathway_centroids", seq["pathways"]),
    ):
        saved = receipt[layer]
        require(
            len(rows) == saved["count"]
            and fingerprint(served_rows(rows, layer)) == saved["ordered_points_sha256"],
            f"Published {layer} geometry or membership differs from receipt",
        )
        require(
            metadata_fingerprint(rows) == saved["served_point_metadata_sha256"],
            f"Published {layer} metadata differs from receipt",
        )
    for layer, payload in (("text", text), ("proteins", seq)):
        dimension = payload.get("dim")
        require(
            (dimension is None or type(dimension) is int) and dimension == receipt[layer]["dim"],
            f"Published {layer} dimension differs from receipt",
        )
        require(
            (payload["model"], payload["method"])
            == (receipt[layer]["model"], receipt[layer]["projection"]),
            f"Published {layer} provenance differs from receipt",
        )
    multiple = sum(len(p["pathway_urls"]) > 1 for p in seq["proteins"])
    require(
        multiple == receipt["proteins"]["points_with_multiple_destinations"],
        "Published destination count differs from receipt",
    )


def historical_files(files):
    paths = [name for name, _ in files]
    command = ["git", "-C", str(ROOT), "ls-tree", "-r", REVISION, "--", *paths]
    entries = subprocess.check_output(command, text=True)
    expected = {
        name: fields.split()[2]
        for line in entries.splitlines()
        for fields, name in [line.split("\t", 1)]
    }
    for name, path in files:
        body = path.read_bytes()
        git_content = f"blob {len(body)}\0".encode() + body
        require(
            hashlib.sha1(git_content, usedforsecurity=False).hexdigest() == expected.get(name),
            f"Input differs from historical revision {REVISION}: {name}",
        )


def read_baseline(pages, embeddings):
    documents = {name: (pages / name).read_bytes() for name in PAGE_NAMES}
    routes, text, seq = published_inputs({name: body.decode() for name, body in documents.items()})
    labels = {}
    for record, route in routes.items():
        detail = (pages / route).read_text(encoding="utf-8")
        identity = re.findall(r'<p\s+id="pathway-identity">\s*<code>([^<]+)</code>', detail)
        require(
            [unescape(value) for value in identity] == [record],
            f"Detail identity differs at {route}",
        )
        heading = re.findall(r"<h1(?:\s[^>]*)?>(.*?)</h1>", detail, re.S)
        require(len(heading) == 1, f"Missing unique record heading at {route}")
        labels[route] = unescape(re.sub(r"<[^>]+>", "", heading[0])).strip()
    text_path, seq_path = embeddings / "corpus_map.json", embeddings / "sequence_map.json"
    raw_text, raw_seq = (json.loads(path.read_bytes()) for path in (text_path, seq_path))
    text_rows = []
    require(len(raw_text["points"]) == raw_text["n"], "Source text population differs")
    for row, published in zip(raw_text["points"], text["points"], strict=True):
        x, y, color, pid, label, *_ = row
        require(pid in routes, f"Unmapped text record {pid}")
        require(
            label == published["label"] and raw_text["classes"][color] == published["pathway_type"],
            f"Source text label or class differs for {pid}",
        )
        text_rows.append(point(pid, coordinates(x, y), routes[pid], [routes[pid]]))
    text_result = verify_points(
        text_rows,
        served_rows(text["points"], "text"),
        "Text map",
    )

    proteins = []
    members = defaultdict(list)
    aliases = {url: pid for pid, url in routes.items()}
    for pid, old in raw_text.get("hrefs", {}).items():
        if pid in routes:
            require(aliases.setdefault(old, pid) == pid, "Ambiguous historical text route")
    require(
        all(p["label"] == labels.get(p["url"]) for p in seq["pathways"]),
        "Published centroid label differs from its catalogue record",
    )
    for p, published in zip(raw_seq["points"], seq["proteins"], strict=True):
        protein_id = p["protein_id"]
        records = p["records"]
        require(all(r["id"] in routes for r in records), f"Unmapped pathway for {protein_id}")
        require(
            records and len({r["id"] for r in records}) == len(records),
            f"Missing or duplicate pathway membership for {protein_id}",
        )
        destinations = [routes[r["id"]] for r in records]
        for r in records:
            old = r["href"]
            require(
                isinstance(old, str) and aliases.get(old) == r["id"],
                f"Unverified historical destination for {protein_id}",
            )
        primary_ids = [r["id"] for r in records if r["href"] == p["primary_href"]]
        require(
            len(primary_ids) == 1, f"Cannot uniquely resolve primary destination for {protein_id}"
        )
        primary = routes[primary_ids[0]]
        require(
            p["label"] == published["label"]
            and (p.get("class") or "pathway") == published["pathway_type"]
            and (p.get("organism") or "Unspecified") == published["taxon"]
            and [labels[url] for url in destinations] == published["pathway_labels"],
            f"Source or catalogue metadata differs for {protein_id}",
        )
        xy = coordinates(p["x"], p["y"])
        proteins.append(point(protein_id, xy, primary, destinations))
        for record in records:
            members[record["id"]].append((protein_id, xy))
    protein_result = verify_points(
        proteins,
        served_rows(seq["proteins"], "proteins"),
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
        served_rows(seq["pathways"], "pathway_centroids"),
        "Pathway centroids",
    )
    require(raw_seq["n_pathways_covered"] == len(centroids), "Source pathway coverage differs")
    for raw, served in ((raw_text, text), (raw_seq, seq)):
        require(
            all(raw[key] == served[key] for key in ("model", "method")), "Map provenance differs"
        )
    files = [(f"pages/{name}", pages / name) for name in (*PAGE_NAMES, *routes.values())]
    files.extend((f"data/embeddings/{path.name}", path) for path in (text_path, seq_path))
    historical_files(files)
    return {
        "source_commit": REVISION,
        "source_html_sha256": {
            name: hashlib.sha256(body).hexdigest() for name, body in documents.items()
        },
        "catalogue": {"count": len(routes), "record_routes_sha256": fingerprint(routes)},
        "text": {
            **text_result,
            "dim": native_dimension(raw_text, text, "pathway-text"),
            "model": raw_text["model"],
            "projection": raw_text["method"],
            "served_point_metadata_sha256": metadata_fingerprint(text["points"]),
            "source_sha256": hashlib.sha256(text_path.read_bytes()).hexdigest(),
        },
        "proteins": {
            **protein_result,
            "dim": native_dimension(raw_seq, seq, "protein-sequence"),
            "model": raw_seq["model"],
            "projection": raw_seq["method"],
            "served_point_metadata_sha256": metadata_fingerprint(seq["proteins"]),
            "source_sha256": hashlib.sha256(seq_path.read_bytes()).hexdigest(),
            "points_with_multiple_destinations": sum(len(row[3]) > 1 for row in proteins),
        },
        "pathway_centroids": {
            **centroid_result,
            "parent": "proteins",
            "coordinate_decimals": 4,
            "served_point_metadata_sha256": metadata_fingerprint(seq["pathways"]),
            "aggregation": "arithmetic mean of member projected positions",
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--pages", type=Path)
    source.add_argument(
        "--published-url", help="Compare an archived native site with the saved receipt"
    )
    parser.add_argument("--receipt", type=Path, default=ROOT / "reports/map-viewer-baseline.json")
    parser.add_argument("--embeddings", type=Path, default=Path("data/embeddings"))
    args = parser.parse_args()
    if args.pages:
        print(json.dumps(read_baseline(args.pages, args.embeddings), indent=2, sort_keys=True))
    else:
        documents = {}
        for name in PAGE_NAMES:
            address = urljoin(args.published_url.rstrip("/") + "/", name)
            with urlopen(address, timeout=30) as response:
                require(
                    response.status == 200 and response.geturl() == address,
                    f"Expected the published document at {address}",
                )
                documents[name] = response.read().decode("utf-8")
        receipt = json.loads(args.receipt.read_text())
        compare_published(documents, receipt)
        print("Published catalogue and all three map populations match the recorded receipt.")


if __name__ == "__main__":
    main()
