"""Build an opt-in PathwayMech Pages preview with the existing public route names."""

from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
from html import escape
from importlib.resources import files
from pathlib import Path

from pathwaymech.native_map_html import parse_map_html
from pathwaymech.site_display import site_footer

VIEWER_REVISION = "170639fd63574d85ee2256cb31e00f9592ceef59"
VIEWPORT_REVISION = "94df088b0e488298dc2caff365e7db10b1f0c92b"
VIEWER_DIR = "src/kg_microbe_embeddings/viewer"


def _label_text(node):
    """Include inline label text and tails, excluding the enclosed menu's choices."""
    yield node.text or ""
    for child in node:
        if child.tag != "select" and isinstance(child.tag, str):
            yield from _label_text(child)
        yield child.tail or ""


class NativeMenus:
    """Read labels and ordered choices from the committed native HTML."""

    def __init__(self, html: bytes):
        self.labels: dict[str, str] = {}
        self.options: dict[str, dict[str, str]] = {}
        document = parse_map_html(html, "native map controls")
        self.provenance = next((p.text or "" for p in document.iter("p")
                                if p.get("class") == "site-version"), "")
        for label in document.iter("label"):
            control = label.get("for")
            if control is None:
                continue
            if control in self.labels:
                raise ValueError(f"Duplicate native map label {control}")
            self.labels[control] = "".join(_label_text(label)).strip()

        for select in document.iter("select"):
            control = select.get("id")
            if not control:
                raise ValueError("Anonymous native map select")
            if control in self.options:
                raise ValueError(f"Duplicate native map control {control}")
            choices = self.options[control] = {}
            for option in select.iter("option"):
                value = option.get("value")
                if value is None:
                    raise ValueError(f"Missing native option value in {control}")
                if value in choices:
                    raise ValueError(f"Duplicate choice in native map control {control}")
                caption = "".join(option.itertext()).strip()
                if not caption:
                    raise ValueError(f"Missing option caption in {control}")
                choices[value] = caption

    def facet(self, key, field, kind, prefix="map-"):
        control = prefix + key
        choices = self.options[control].copy()
        all_label = choices.pop("", None)
        if not all_label or not choices or (kind == "boolean" and set(choices) != {"yes", "no"}):
            raise ValueError(f"Unsupported native options for {control}")
        labels = {value: label for value, label in choices.items() if value != label}
        return {
            "key": key,
            "field": field,
            "kind": kind,
            "label": self.labels[control],
            "values": list(choices),
            "all_label": all_label,
            **({"value_labels": labels} if labels else {}),
        }

    def colors(self, sequence):
        control = "seq-color" if sequence else "map-color"
        expected = (
            ["pathway_type", "top_taxon"]
            if sequence
            else ["pathway_type", "top_taxon", "has_proteins"]
        )
        if list(self.options[control]) != expected:
            raise ValueError("The native map declares an unsupported color profile")
        colors = []
        for key, label in self.options[control].items():
            fields, missing = [key], "Other"
            if sequence:
                fields, missing = (
                    (["top_taxon", "taxon"], "Unspecified")
                    if key == "top_taxon"
                    else ([key], "pathway")
                )
            spec = {"key": key, "label": label, "fields": fields, "missing": missing}
            if key == "has_proteins":
                spec["boolean_labels"] = {"true": "Protein-grounded", "false": "Other"}
            colors.append(spec)
        return colors


def sequence_default(document):
    """Use the native single-select's initial value for every staged entry point."""
    control = document.find(".//select[@id='seq-mode']")
    if control is None:
        # Coordinate-only snapshots predate the route controls.
        return "pathways"
    options = list(control.iter("option"))
    if not options:
        raise ValueError("Missing native sequence mode options")
    selected = next((o for o in reversed(options) if "selected" in o.attrib), options[0])
    value = selected.get("value")
    if value not in {"pathways", "proteins"}:
        raise ValueError("The native sequence map declares an unsupported default view")
    return value


def profiles(menus, sequence):
    prefix = "seq-" if sequence else "map-"
    controls = {"color", "type", "taxon", "mode" if sequence else "grounding"}
    expected = {prefix + key for key in controls}
    if set(menus.options) != expected or not all(menus.labels.get(key) for key in expected):
        raise ValueError("Changed or unlabelled native map controls")
    if sequence:
        if list(menus.options["seq-mode"]) != ["pathways", "proteins"]:
            raise ValueError("The native sequence map declares an unsupported view")
        profile = {
            # Native matches() joins all six fields, including empty positions.
            "search_fields": [
                "label",
                "id",
                "link_labels",
                "members",
                "metadata.gene_symbol",
                "metadata.taxon",
            ],
            "filters": [
                menus.facet("type", "pathway_type", "text", prefix),
                menus.facet("taxon", "taxa", "terms", prefix),
                {"key": "grounding", "kind": "unavailable", "label": "Protein grounding"},
            ],
            "colors": menus.colors(True),
        }
        return {view: profile for view in menus.options["seq-mode"]}
    return {
        "texts": {
            "search_fields": ["label", "id", "metadata.taxa"],
            "filters": [
                menus.facet("type", "pathway_type", "text"),
                menus.facet("taxon", "taxa", "terms"),
                menus.facet("grounding", "has_proteins", "boolean"),
            ],
            "colors": menus.colors(False),
        }
    }


def _write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def _install_route_points(source, destination, entry):
    if entry["id"] == "protein-sequence":
        points = json.loads(source.read_bytes())
        normalized = False
        for view in [points, *points["layers"]]:
            for row in view["points"]:
                metadata = row["metadata"]
                # In native JavaScript an empty taxa array is truthy. Only an
                # absent/null array falls back to the scalar organism.
                if metadata.get("taxa") is None and metadata.get("taxon"):
                    metadata["taxa"] = [metadata["taxon"]]
                    normalized = True
        if normalized:
            _write_json(destination, points)
            return hashlib.sha256(destination.read_bytes()).hexdigest()
    shutil.copyfile(source, destination)
    return entry["sha256"]


def export_pages_files(repo, revision, staged, *paths):
    """Copy the published static files from Git without applying export attributes."""
    git = ["git", "-C", str(repo)]
    tree = subprocess.check_output([*git, "ls-tree", "-rz", revision, "--", *paths])
    if not tree:
        raise ValueError("No native Pages files matched the requested paths")
    entries = []
    for item in tree.split(b"\0")[:-1]:
        header, raw_path = item.split(b"\t", 1)
        mode, kind, oid = header.decode("ascii").split()
        name = Path(raw_path.decode("utf-8"))
        if mode not in {"100644", "100755"} or kind != "blob":
            raise ValueError("The native Pages tree contains a non-regular file")
        root_file = name in {Path("index.html"), Path("404.html")}
        if (not root_file and name.parts[:1] != ("pages",)) or ".." in name.parts:
            raise ValueError("Invalid native Pages path")
        entries.append((staged / name, oid.encode("ascii")))

    # Read one reply before requesting the next blob, including its trailing newline.
    with subprocess.Popen(
        [*git, "cat-file", "--batch"], stdin=subprocess.PIPE, stdout=subprocess.PIPE
    ) as reader:
        for target, oid in entries:
            reader.stdin.write(oid + b"\n")
            reader.stdin.flush()
            header = reader.stdout.readline().split()
            if len(header) != 3 or header[:2] != [oid, b"blob"] or not header[2].isdigit():
                raise ValueError("Unexpected native Pages blob header")
            remaining = int(header[2])
            target.parent.mkdir(parents=True, exist_ok=True)
            with target.open("xb") as output:
                while remaining:
                    chunk = reader.stdout.read(min(remaining, 1024 * 1024))
                    if not chunk:
                        raise ValueError("Truncated native Pages blob")
                    output.write(chunk)
                    remaining -= len(chunk)
            if reader.stdout.read(1) != b"\n":
                raise ValueError("Missing native Pages blob terminator")
    if reader.returncode:
        raise subprocess.CalledProcessError(reader.returncode, reader.args)


def _install_viewer(claw, installed, revision):
    def blob(name):
        return subprocess.check_output(
            ["git", "-C", str(claw), "cat-file", "blob", f"{revision}:{VIEWER_DIR}/{name}"]
        )

    release = json.loads(blob("release.json"))
    if (
        not isinstance(release, dict)
        or type(release.get("format_version")) is not int
        or release.get("format_version") != 1
        or not isinstance(release.get("files"), dict)
        or set(release["files"]) != {"viewer.css", "viewer.js"}
    ):
        raise ValueError("Unsupported shared map reader release")
    for name, checksum in release["files"].items():
        data = blob(name)
        if hashlib.sha256(data).hexdigest() != checksum:
            raise ValueError(f"Wrong shared map reader checksum for {name}")
        (installed / name).write_bytes(data)
    return {"revision": revision, "files": release["files"]}


def stage_routes(repo, commit, bundle, sets, claw, *, viewport=False):
    project = bundle / "PathwayMech"
    export_pages_files(repo, commit, project, "pages")
    pages = project / "pages"
    installed = pages / "map-preview"
    installed.mkdir()
    manifest = json.loads((bundle / "index.json").read_bytes())
    revision = VIEWPORT_REVISION if viewport else VIEWER_REVISION
    release = {
        "source_revision": commit,
        "viewer": _install_viewer(claw, installed, revision),
        "routes": {},
    }
    if viewport:
        release["viewport"] = "pan-zoom"
    script = files("pathwaymech").joinpath("assets", "staged-map-route.js").read_bytes()
    (installed / "route.js").write_bytes(script)
    release["route_js_sha256"] = hashlib.sha256(script).hexdigest()
    by_id = {item["id"]: item for item in sets}
    if len(sets) != 2 or set(by_id) != {"pathway-text", "protein-sequence"}:
        raise ValueError("Unexpected saved coordinate sets for the native entry routes")
    for set_id, filename, title in (
        ("pathway-text", "map.html", "Pathway text map"),
        ("protein-sequence", "sequence-map.html", "Protein sequence map"),
    ):
        entry = by_id[set_id]
        route = pages / filename
        native = route.read_bytes()
        digest = hashlib.sha256(native).hexdigest()
        if digest != manifest["source_files"]["pages/" + filename]:
            raise ValueError(f"The committed native map bytes differ for {filename}")
        menus = NativeMenus(native)
        sequence = filename == "sequence-map.html"
        profile = profiles(menus, sequence)
        if entry["default_view"] not in profile:
            raise ValueError("The staged default view is absent from the native route profile")
        index_file = set_id + "-index.json"
        points_sha = _install_route_points(bundle / entry["path"], installed / entry["path"], entry)
        _write_json(
            installed / index_file,
            {
                "format_version": 1,
                "default_set": set_id,
                "sets": [
                    {
                        **entry,
                        "sha256": points_sha,
                        "view_profiles": profile,
                        "reset_to_default_view": True,
                        "preserve_set_param": True,
                        "preserve_cold_url": True,
                        **({"preserve_mode_param": True} if not sequence else {}),
                        "history_mode": "replace",
                    }
                ],
            },
        )
        archived = "native-" + filename
        with (pages / archived).open("xb") as original:
            original.write(native)
        asset = json.loads((installed / entry["path"]).read_bytes())
        modes = " ".join(profile) if sequence else ""
        default_mode = entry["default_view"] if sequence else ""
        host = _host(title, index_file, archived, asset, viewport, modes,
                     default_mode, menus.provenance)
        if b'<details id="unplotted">' in native:
            link = f'<p><a href="{archived}#unplotted">Records without text-map coordinates</a></p>'
            host = host.replace('<p><a id="native-map"', link + '<p><a id="native-map"')
        if (pages / "schema.html").is_file():
            host = host.replace(
                '<a href="https://culturebotai.github.io/mechs/">',
                '<a href="schema.html">Schema</a> <a href="https://culturebotai.github.io/mechs/">')
        route.write_text(host, encoding="utf-8")
        release["routes"][filename] = {
            "native": archived,
            "native_sha256": digest,
            "host_sha256": hashlib.sha256(route.read_bytes()).hexdigest(),
            "index": index_file,
            "index_sha256": hashlib.sha256((installed / index_file).read_bytes()).hexdigest(),
        }
    _write_json(installed / "release.json", release)


def _host(title, index, native, asset, viewport, modes, default_mode, provenance=""):
    sequence = asset["modality"] == "sequence"
    coverage = asset["coverage"]
    shown = coverage["shown"]
    model = escape(asset["encoder"]["model"])
    method = asset["projection"]["implementation"]
    projection = "PaCMAP" if method.casefold() == "pacmap" else escape(method)
    other = (
        '<a href="map.html">Text map</a>'
        if sequence
        else '<a href="sequence-map.html">Sequence map</a>'
    )
    if sequence:
        coverage = next(layer["coverage"] for layer in asset["layers"] if layer["id"] == "pathways")
        dim = asset["encoder"].get("dim")
        dimensions = f" ({escape(str(dim))} dimensions)" if dim is not None else ""
        explanation = (
            f"This {projection} projection shows {shown:,} proteins embedded with "
            f"<code>{model}</code>{dimensions}. Protein coordinates cover "
            f"{coverage['shown']:,} of {coverage['total']:,} pathways. "
            "Each pathway centroid is the mean position of its plotted proteins. "
            "An individual protein can link to several pathways."
        )
    else:
        explanation = (
            f"The text map covers {shown:,} of {coverage['total']:,} pathways. "
            f"It shows a 2D {projection} projection of <code>{model}</code> text embeddings."
        )
    viewport_attribute = ' data-map-viewport="pan-zoom"' if viewport else ""
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)} | PathwayMech</title><link rel="icon" href="data:,">
<link rel="stylesheet" href="style.css"><link rel="stylesheet" href="map-preview/viewer.css"></head>
<body><a class="skip-link" href="#main-content">Skip to main content</a>
<header><nav aria-label="Map navigation"><a href="index.html">PathwayMech</a>
<a href="browse.html">Browse all pathways</a>{other}
<a href="https://culturebotai.github.io/mechs/">All Mech projects</a>
<button type="button" id="theme-toggle" class="theme-toggle"
 aria-label="Toggle dark mode" aria-pressed="false">Theme</button>
</nav></header><main id="main-content"><h1>{escape(title)}</h1>
<p class="map-intro">{explanation}</p>
<p><a id="native-map" href="{native}">Open the native map with these settings</a></p>
<noscript>The interactive map requires JavaScript.
 <a href="browse.html">Browse the catalogue</a>.</noscript>
<div id="map-host" data-index="map-preview/{index}" data-record-root="./"
 data-native-modes="{escape(modes)}"
 data-native-default-mode="{escape(default_mode)}"{viewport_attribute}></div>
<script type="module" src="map-preview/route.js"></script></main>
{site_footer(provenance)}</body></html>\n"""
