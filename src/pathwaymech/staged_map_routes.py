"""Build an opt-in PathwayMech Pages preview with the existing public route names."""

from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import tarfile
from html import escape
from html.parser import HTMLParser
from pathlib import Path
from tempfile import TemporaryFile

VIEWER_REVISION = "435b377b09746999d70cf452e3c5bf5c92ac9e2e"
VIEWER_DIR = "src/kg_microbe_embeddings/viewer"


class NativeMenus(HTMLParser):
    """Read labels and ordered choices from the committed native HTML."""

    def __init__(self, html: bytes):
        super().__init__()
        self.labels: dict[str, str] = {}
        self.options: dict[str, dict[str, str]] = {}
        self.select = self.label = self.option = None
        self.parts: list[str] = []
        self.feed(html.decode("utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag == "label" and "for" in values:
            self.label = values["for"]
            self.parts = []
        elif tag == "select" and "id" in values:
            self.select = values["id"]
            if self.select in self.options:
                raise ValueError(f"Duplicate native map control {self.select}")
            self.options[self.select] = {}
        elif tag == "option" and self.select is not None:
            self.option = values["value"]
            self.parts = []

    def handle_data(self, data):
        if self.label is not None or self.option is not None:
            self.parts.append(data)

    def handle_endtag(self, tag):
        if tag == "label" and self.label is not None:
            self.labels[self.label] = "".join(self.parts).strip()
            self.label = None
        elif tag == "option" and self.option is not None:
            options = self.options[self.select]
            if self.option in options:
                raise ValueError(f"Duplicate choice in native map control {self.select}")
            options[self.option] = "".join(self.parts).strip()
            self.option = None
        elif tag == "select":
            self.select = None

    def facet(self, key, field, kind):
        control = "map-" + key
        choices = self.options[control].copy()
        all_label = choices.pop("")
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


def profiles(menus, sequence):
    if sequence:
        if list(menus.options["seq-mode"]) != ["pathways", "proteins"]:
            raise ValueError("The native sequence map declares an unsupported view")
        profile = {
            "search_fields": [],
            "filters": [
                {"key": key, "kind": "unavailable", "label": menus.labels["seq-" + key]}
                for key in ("type", "taxon")
            ]
            + [{"key": "grounding", "kind": "unavailable", "label": "Protein grounding"}],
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


def _native_pages(repo, revision, staged):
    # Stream the immutable archive, accepting regular files and directories only.
    with TemporaryFile() as packed:
        subprocess.run(
            ["git", "-C", str(repo), "archive", revision, "pages"], stdout=packed, check=True
        )
        packed.seek(0)
        with tarfile.open(fileobj=packed) as archive:
            for member in archive:
                name = Path(member.name)
                if not name.parts or name.parts[0] != "pages" or ".." in name.parts:
                    raise ValueError("Invalid path in the native Pages archive")
                path = staged / name
                if member.isdir():
                    path.mkdir(parents=True, exist_ok=True)
                elif member.isfile():
                    with archive.extractfile(member) as source, path.open("xb") as target:
                        shutil.copyfileobj(source, target)
                else:
                    raise ValueError("Unexpected file type in the native Pages archive")


def _install_viewer(claw, installed):
    def blob(name):
        return subprocess.check_output(
            ["git", "-C", str(claw), "cat-file", "blob", f"{VIEWER_REVISION}:{VIEWER_DIR}/{name}"]
        )

    release = json.loads(blob("release.json"))
    if release.get("format_version") != 1 or set(release["files"]) != {"viewer.css", "viewer.js"}:
        raise ValueError("Unsupported shared map reader release")
    for name, checksum in release["files"].items():
        data = blob(name)
        if hashlib.sha256(data).hexdigest() != checksum:
            raise ValueError(f"Wrong shared map reader checksum for {name}")
        (installed / name).write_bytes(data)
    return {"revision": VIEWER_REVISION, "files": release["files"]}


def stage_routes(repo, commit, bundle, sets, claw):
    project = bundle / "PathwayMech"
    _native_pages(repo, commit, project)
    pages = project / "pages"
    installed = pages / "map-preview"
    installed.mkdir()
    manifest = json.loads((bundle / "index.json").read_bytes())
    release = {"source_revision": commit, "viewer": _install_viewer(claw, installed), "routes": {}}
    route_script = Path(__file__).with_name("assets") / "staged-map-route.js"
    script = route_script.read_bytes()
    (installed / "route.js").write_bytes(script)
    release["route_js_sha256"] = hashlib.sha256(script).hexdigest()
    for entry, filename, title in (
        (sets[0], "map.html", "Pathway text map"),
        (sets[1], "sequence-map.html", "Protein sequence map"),
    ):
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
        set_id = entry["id"]
        index_file = set_id + "-index.json"
        _write_json(
            installed / index_file,
            {
                "format_version": 1,
                "default_set": set_id,
                "sets": [
                    {
                        **entry,
                        "view_profiles": profile,
                        "reset_to_default_view": True,
                        "preserve_set_param": True,
                        "history_mode": "replace",
                    }
                ],
            },
        )
        shutil.copyfile(bundle / entry["path"], installed / entry["path"])
        archived = "native-" + filename
        with (pages / archived).open("xb") as original:
            original.write(native)
        route.write_text(_host(title, index_file, archived, sequence), encoding="utf-8")
        release["routes"][filename] = {
            "native": archived,
            "native_sha256": digest,
            "index": index_file,
        }
    _write_json(installed / "release.json", release)


def _host(title, index, native, sequence):
    other = (
        '<a href="map.html">Text map</a>'
        if sequence
        else '<a href="sequence-map.html">Sequence map</a>'
    )
    explanation = (
        "<p>Browse saved positions and open linked pathway records. "
        "The native sequence map provides search and its pathway class and organism filters.</p>"
        if sequence
        else ""
    )
    modes = "pathways proteins" if sequence else ""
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
{explanation}<p><a id="native-map" href="{native}">Open the native map with these settings</a></p>
<noscript>The interactive map requires JavaScript.
 <a href="browse.html">Browse the catalogue</a>.</noscript>
<div id="map-host" data-index="map-preview/{index}" data-record-root="./"
 data-native-modes="{modes}"></div>
<script type="module" src="map-preview/route.js"></script></main></body></html>\n"""
