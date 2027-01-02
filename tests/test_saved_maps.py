"""Exercise the staging CLI on a small committed native map release."""

import hashlib
import json
import re
import runpy
import shutil
import subprocess
import sys
from copy import deepcopy
from pathlib import Path

import pytest

from pathwaymech.pages_artifact import package
from pathwaymech.saved_maps import build_assets, json_bytes, main, staging_destination


@pytest.fixture
def release():
    catalogue = [
        {"id": "X:A", "page": "records/X_A.html", "label": "Alpha"},
        {"id": "X:B", "page": "records/X_B.html", "label": "Beta"},
    ]
    alpha, beta = catalogue
    xy = {"x": 0.1, "y": 0.4}
    common = {"model": "example-encoder", "method": "pacmap"}
    text = {
        **common,
        "points": [
            {
                "id": alpha["id"],
                "label": "First label",
                "url": alpha["page"],
                **xy,
                "taxa": ["Group Z"],
                "has_proteins": True,
            }
        ],
    }
    seq = {
        **common,
        "proteins": [
            {
                "id": "protein-1",
                "label": "First point",
                **xy,
                "url": beta["page"],
                "pathway_urls": [alpha["page"], beta["page"]],
                "pathway_labels": [alpha["label"], beta["label"]],
                "taxa": ["Group Z"],
            }
        ],
        "pathways": [
            {
                "id": row["id"],
                "label": row["label"],
                "url": row["page"],
                **xy,
                "proteins": ["protein-1"],
            }
            for row in catalogue
        ],
    }
    txt_source = {**common, "n": 1, "points": [[0.1, 0.4, 0, "X:A"]]}
    seq_source = {
        **common,
        "n": 1,
        "n_pathways_covered": 2,
        "points": [
            {
                "protein_id": "protein-1",
                **xy,
                "primary_href": "old/b",
                "records": [{"id": "X:A", "href": "old/a"}, {"id": "X:B", "href": "old/b"}],
            }
        ],
    }
    text["points"].append(
        {
            "id": beta["id"],
            "label": "Second label",
            "url": beta["page"],
            "x": 0.0,
            "y": 1.0,
            "taxa": None,
        }
    )
    txt_source["points"].append([0.0, 1.0, 1, beta["id"]])
    txt_source["n"] = 2
    for identifier, x, y in [("protein-3", 0.45678, 0.91234), ("protein-2", 0.23, 0.31)]:
        seq["proteins"].append(
            {
                "id": identifier,
                "label": identifier,
                "x": x,
                "y": y,
                "url": alpha["page"],
                "pathway_urls": [alpha["page"]],
                "pathway_labels": [alpha["label"]],
            }
        )
        seq_source["points"].append(
            {
                "protein_id": identifier,
                "x": x,
                "y": y,
                "primary_href": "old/a",
                "records": [{"id": alpha["id"], "href": "old/a"}],
            }
        )
    seq_source["n"] = 3
    seq["pathways"][0].update(proteins=["protein-1", "protein-3", "protein-2"], x=0.2623, y=0.5408)
    return catalogue, text, seq, txt_source, seq_source


@pytest.fixture
def snapshot(tmp_path, release, request):
    cat, text, seq, raw_text, raw_seq = release
    overrides = getattr(request, "param", {})
    text["points"][1].update(overrides.get("text_point", {}))
    seq.update(overrides.get("sequence", {}))
    repo = tmp_path / "repo"
    pages, embeds = repo / "pages", repo / "data/embeddings"
    pages.mkdir(parents=True)
    embeds.mkdir(parents=True)
    (repo / "index.html").write_text('<a href="pages/index.html">Open the catalogue</a>')
    (pages / "index.html").write_text('<a href="map.html">Text map</a>')
    (pages / "pathway_index.json").write_bytes(json_bytes({"records": cat}))
    for filename, element, value in [
        ("map.html", "corpus-map-data", text),
        ("sequence-map.html", "seq-map-data", seq),
    ]:
        (pages / filename).write_text(
            f'<script id="{element}" type="application/json">{json.dumps(value)}</script>'
        )
    (embeds / "corpus_map.json").write_bytes(json_bytes(raw_text))
    (embeds / "sequence_map.json").write_bytes(json_bytes(raw_seq))

    def git(*args):
        return subprocess.check_output(["git", "-C", str(repo), *args])

    git("init", "-q")
    git("add", ".")
    git(
        "-c",
        "user.name=Fixture",
        "-c",
        "user.email=fixture@example.invalid",
        "-c",
        "commit.gpgsign=false",
        "commit",
        "-qm",
        "Synthetic coordinate fixture",
    )
    sha = git("rev-parse", "HEAD").decode().strip()
    (pages / "map.html").write_text("uncommitted content")
    return repo, sha


@pytest.mark.parametrize(
    "fragment, unfinished",
    [
        (b'<select id="seq-mode"><option value="a">First</option>', "select"),
        (b'<select id="seq-mode"><option value="" selected>All', "option"),
        (b'<label for="seq-mode">View', "label"),
    ],
)
def test_unfinished_native_menu(fragment, unfinished):
    from pathwaymech.staged_map_routes import NativeMenus

    with pytest.raises(ValueError, match=f"Unclosed native map {unfinished}.*seq-mode"):
        NativeMenus(b"<!doctype html><main>" + fragment)


@pytest.mark.parametrize(
    ("fragment", "message"),
    [
        (b"<label>Unfinished", "Unclosed native map label"),
        (b'<option value="orphan">Last', "Unclosed native map option"),
        (b'<select id="first" ID="last"></select>', "Duplicate HTML attribute"),
    ],
)
def test_native_menu_rejects_ambiguous_or_open_controls(fragment, message):
    from pathwaymech.staged_map_routes import NativeMenus

    with pytest.raises(ValueError, match=message):
        NativeMenus(b'<label for="done">OK</label>' + fragment)


def test_native_menu_uses_html_text_and_implicit_option_end_tags():
    from pathwaymech.staged_map_routes import NativeMenus

    menus = NativeMenus(
        b'<textarea><select id="example"><option value="x">Fake</select></textarea>'
        b'<label for="mode">View <strong>by</strong> '
        b'<select id="mode"><option value="">All<option value="item">A &amp; B</select>'
        b' group</label>'
    )
    assert menus.options == {"mode": {"": "All", "item": "A & B"}}
    assert menus.labels == {"mode": "View by  group"}


def test_empty_pages_export_reports_missing_selection(snapshot, tmp_path):
    from pathwaymech.staged_map_routes import export_pages_files

    repo, sha = snapshot
    output = tmp_path / "empty"
    with pytest.raises(ValueError, match="No native Pages files"):
        export_pages_files(repo, sha, output, "pages/absent")
    assert not output.exists()


def test_pages_export_uses_one_blob_reader(snapshot, tmp_path, monkeypatch):
    from pathwaymech.staged_map_routes import export_pages_files

    repo, sha = snapshot
    popen = subprocess.Popen
    readers = []

    def track_reader(args, **kwargs):
        if "cat-file" in args:
            readers.append(args)
        return popen(args, **kwargs)

    monkeypatch.setattr(subprocess, "Popen", track_reader)
    output = tmp_path / "site"
    export_pages_files(repo, sha, output, "pages")
    assert len(readers) == 1
    assert (output / "pages/sequence-map.html").read_bytes() == (
        repo / "pages/sequence-map.html"
    ).read_bytes()


@pytest.mark.parametrize("element", ["corpus-map-data", "seq-map-data"])
def test_map_payload_id_belongs_to_one_json_script(element):
    from pathwaymech.saved_maps import MapPayload

    script = f'<script id="{element}" type="application/json">[1]</script>'.encode()
    other = f'<div id="{element}"></div>'.encode()
    assert MapPayload(script, element).read() == [1]
    invalid = (other + script, script + other, script * 2, other, script.replace(b"json", b"xml"))
    for page in (*invalid, b"<main></main>"):
        with pytest.raises(ValueError, match=element):
            MapPayload(page, element).read()


@pytest.mark.parametrize("element", ["corpus-map-data", "seq-map-data"])
def test_map_payload_uses_document_elements_and_unambiguous_attributes(element):
    from pathwaymech.saved_maps import MapPayload

    script = f'<script id="{element}" type="application/json">[42]</script>'
    example = f'<textarea><div id="{element}"></div></textarea>'
    assert MapPayload((script + example).encode(), element).read() == [42]
    invalid = [
        f"<textarea>{script}</textarea>",
        f'<p id="{element}" ID="other">first</p>' + script,
        script.replace(" id=", ' id="other" id='),
        script.replace(" type=", ' type="text/plain" TYPE='),
        script.replace(" type=", ' type="application/json" type='),
    ]
    for page in invalid:
        with pytest.raises(ValueError, match=element):
            MapPayload(page.encode(), element).read()


def test_native_packaging_and_revision_lookup_without_html5lib(snapshot, tmp_path):
    repo, sha = snapshot
    output = tmp_path / "native"
    # Start fresh so imports cached during test collection cannot mask a dependency.
    probe = """
import sys
from pathlib import Path

sys.modules["html5lib"] = None
from pathwaymech.staged_map_routes import VIEWPORT_REVISION
from pathwaymech.pages_artifact import package

print(f"revision={VIEWPORT_REVISION}")
print(package(Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3])))
"""
    result = subprocess.check_output(
        [sys.executable, "-c", probe, repo, sha, output],
        cwd=Path(__file__).resolve().parents[1] / "src",
        text=True,
    )
    revision, budget, packaged = result.splitlines()
    assert budget.startswith("Pages budget OK (")
    assert re.fullmatch(r"revision=[0-9a-f]{40}", revision)
    assert packaged == sha
    assert (output / "pages/map.html").is_file()
    assert (output / "pages/sequence-map.html").is_file()


def test_pages_artifact_publishes_the_committed_root_404(snapshot, tmp_path):
    repo, _ = snapshot
    (repo / "404.html").write_text("Find a pathway")
    subprocess.run(["git", "add", "404.html"], cwd=repo, check=True)
    identity = ["-c", "user.name=fixture", "-c", "user.email="]
    command = ["git", *identity, "commit", "-qm", "Add project recovery page"]
    subprocess.run(command, cwd=repo, check=True)
    (repo / "404.html").write_text("Unpublished")
    output = tmp_path / "artifact"
    package(repo, "HEAD", output)
    assert (output / "404.html").read_text() == "Find a pathway"


def test_native_pages_artifact_uses_committed_publish_tree(snapshot, tmp_path):
    repo, sha = snapshot
    (repo / "pages/untracked.html").write_text("unpublished")
    (repo / "index.html").write_text("unpublished edit")
    output = tmp_path / "artifact"
    assert package(repo, sha, output) == sha
    files = {str(path.relative_to(output)) for path in output.rglob("*") if path.is_file()}
    committed = subprocess.check_output(
        ["git", "-C", str(repo), "ls-tree", "-r", "--name-only", sha, "--", "index.html", "pages"],
        text=True,
    ).splitlines()
    assert files == set(committed)
    for name in committed:
        assert (output / name).read_bytes() == subprocess.check_output(
            ["git", "-C", str(repo), "show", f"{sha}:{name}"]
        )
    with pytest.raises(ValueError, match="new staging directory"):
        package(repo, sha, output)


@pytest.mark.parametrize(
    "entry,empty",
    [
        ("index.html", False),
        ("index.html", True),
        ("pages/index.html", False),
        ("pages/index.html", True),
        ("pages/sequence-map.html", False),
    ],
)
def test_native_pages_require_nonempty_entrypoints_but_allow_absent_map(
    snapshot, tmp_path, entry, empty
):
    repo, _ = snapshot
    git = ["git", "-C", str(repo)]
    if empty:
        (repo / entry).write_bytes(b"")
        subprocess.run([*git, "add", entry], check=True)
    else:
        subprocess.run([*git, "rm", entry], check=True)
    subprocess.run(
        [
            *git,
            "-c",
            "user.name=Fixture",
            "-c",
            "user.email=fixture@example.invalid",
            "-c",
            "commit.gpgsign=false",
            "commit",
            "-qm",
            "Change a published file",
        ],
        check=True,
    )
    out = tmp_path / "missing-entry"
    if entry.endswith("index.html"):
        with pytest.raises(ValueError, match=re.escape(entry)):
            package(repo, "HEAD", out)
        assert not out.exists()
    else:
        package(repo, "HEAD", out)
        assert (out / "pages/map.html").is_file()
        assert not (out / entry).exists()


def test_stages_committed_snapshot_only(tmp_path, release, snapshot):
    cat, _, _, _, raw_seq = release
    repo, sha = snapshot
    pages, embeds = repo / "pages", repo / "data/embeddings"
    output = tmp_path / "staged"
    assert main(["--repo", str(repo), "--revision", sha, "--out", str(output)]) == 0
    index = json.loads((output / "index.json").read_bytes())
    assert (
        index["catalogue"]["sha256"]
        == hashlib.sha256((pages / "pathway_index.json").read_bytes()).hexdigest()
    )
    text_set, sequence_set = index["sets"]
    assert index["default_set"] == text_set["id"]
    for entry in index["sets"]:
        assert hashlib.sha256((output / entry["path"]).read_bytes()).hexdigest() == entry["sha256"]
    t, s = [json.loads((output / e["path"]).read_bytes()) for e in (text_set, sequence_set)]
    assert t["points"][0]["search_terms"] == ["Group Z"]
    assert t["points"][0]["metadata"]["has_proteins"] is True
    assert t["coverage"]["shown"] == 2 and t["coverage"]["total"] == 2
    assert t["points"][1]["metadata"]["taxa"] is None and t["points"][1]["search_terms"] == []
    assert (
        s["source"]["revision"] == sha
        and s["source"]["sha256"] == hashlib.sha256(json_bytes(raw_seq)).hexdigest()
    )
    assert s["frame"] == {"xmin": 0, "xmax": 1, "ymin": 0, "ymax": 1, "y_direction": "up"}
    assert sequence_set["default_view"] == "pathways" and s["view_id"] == "proteins"
    assert s["points"][0]["links"] == [{"label": r["label"], "page": r["page"]} for r in cat]
    assert s["points"][0]["page"] == cat[1]["page"]
    assert all(
        s["coverage"][k] is None and s["coverage"]["reasons"][k]
        for k in ("embedded", "eligible", "total")
    )
    assert s["layers"][0]["points"][0]["members"] == ["protein-1", "protein-3", "protein-2"]
    assert s["layers"][0]["parent_sha256"] == s["source"]["sha256"]
    assert s["layers"][0]["coverage"] == {"shown": 2, "total": 2}
    assert "distance" not in s["projection"]
    assert "distance" not in t["projection"]
    repeated = tmp_path / "repeated"
    assert main(["--repo", str(repo), "--revision", "HEAD", "--out", str(repeated)]) == 0
    assert [(p.name, p.read_bytes()) for p in sorted(output.iterdir())] == [
        (p.name, p.read_bytes()) for p in sorted(repeated.iterdir())
    ]
    for destination in (output, pages / "should-not-exist"):
        with pytest.raises(SystemExit) as rejected:
            main(["--repo", str(embeds), "--out", str(destination)])
        assert rejected.value.code == 1
    assert not (pages / "should-not-exist").exists()
    # Existing filesystem entries are rejected before reading the release or creating any output.
    existing_entry = tmp_path / "reserved-output"
    existing_entry.symlink_to(tmp_path / "unallocated")
    with pytest.raises(ValueError, match="new staging directory"):
        staging_destination(repo, existing_entry)
    assert existing_entry.is_symlink() and not (tmp_path / "unallocated").exists()

    # A self-consistent, rehashed asset must still match the catalogue denominator.
    verifier = runpy.run_path(
        str(Path(__file__).resolve().parents[1] / "scripts/adhoc/check_staged_map_baseline.py")
    )
    routes = {row["id"]: row["page"] for row in cat}
    baseline = {
        "catalogue": {
            "count": len(routes),
            "record_routes_sha256": verifier["fingerprint"](routes),
        },
        "text": {"count": len(t["points"])},
    }
    t["coverage"]["total"] = len(routes) + 1
    text_set["coverage"] = t["coverage"]
    altered = json_bytes(t)
    (output / text_set["path"]).write_bytes(altered)
    text_set["sha256"] = hashlib.sha256(altered).hexdigest()
    (output / "index.json").write_bytes(json_bytes(index))
    with pytest.raises(ValueError, match="text total differs"):
        verifier["compare"](output, baseline, repo)


@pytest.mark.parametrize(
    ("change", "message"),
    [
        (lambda text, seq: text.update(method="catalogue-grid"), "catalogue grid"),
        (lambda text, seq: seq["proteins"][0].update(x=0.5), "coordinates or destinations"),
        (lambda text, seq: seq["proteins"][0]["pathway_urls"].reverse(), "mislabeled"),
        (lambda text, seq: seq["pathways"][0].update(proteins=["missing"]), "source members"),
        (lambda text, seq: seq["pathways"][0].update(y=0.6), "source members"),
        (lambda text, seq: text["points"][0].update(x=1.1), "Invalid saved coordinate"),
        (lambda text, seq: text["points"][0].update(x=0.2), "Text records or coordinates"),
        (lambda text, seq: text["points"].reverse(), "Text records or coordinates"),
        (lambda text, seq: seq["proteins"].reverse(), "coordinates or destinations"),
        (lambda text, seq: seq["pathways"][0]["proteins"].reverse(), "source members"),
        (
            lambda text, seq: (
                seq["proteins"][0]["pathway_urls"].reverse(),
                seq["proteins"][0]["pathway_labels"].reverse(),
            ),
            "coordinates or destinations",
        ),
        (
            lambda text, seq: seq["proteins"][0].update(url="records/X_A.html"),
            "coordinates or destinations",
        ),
        (lambda text, seq: seq["proteins"][0].pop("pathway_urls"), "link/member fields"),
        (lambda text, seq: seq["pathways"][0].pop("proteins"), "link/member fields"),
        (lambda text, seq: text["points"][0].update(proteins=["unexpected"]), "link/member fields"),
        (lambda text, seq: text["points"][0].update(taxa="not a list"), "list of taxa"),
        (lambda text, seq: seq.update(model="another"), "saved projection"),
        (lambda text, seq: text.update(method="different"), "saved projection"),
        (lambda text, seq: text.update(distance="cosine"), "normalized distance"),
    ],
)
def test_rejects_changed_or_synthetic_native_data(release, change, message):
    catalogue, text, sequence, raw_text, raw_seq = release
    change(text, sequence)
    with pytest.raises(ValueError, match=message):
        build_assets(catalogue, text, sequence, json_bytes(raw_text), json_bytes(raw_seq), "a" * 40)


@pytest.mark.parametrize("axis", ["x", "y"])
def test_centroid_rounding_is_stable_at_four_decimals(release, axis):
    cat, text, seq, raw_text, raw_seq = release
    # Sequential addition on Python 3.11 rounds this mean to 0.1081.
    for index, value in enumerate([0.1, 0.2, 0.02415]):
        seq["proteins"][index][axis] = raw_seq["points"][index][axis] = value
    alpha, beta = seq["pathways"]
    alpha[axis] = 0.108
    beta[axis] = 0.1
    sources = json_bytes(raw_text), json_bytes(raw_seq)
    build_assets(cat, text, seq, *sources, "f" * 40)
    alpha[axis] = 0.1081
    with pytest.raises(ValueError, match="Centroid differs"):
        build_assets(cat, text, seq, *sources, "f" * 40)


@pytest.mark.parametrize("update_count", [False, True])
def test_extra_raw_text_point_without_catalogue_route(release, update_count):
    cat, text, seq, raw_text, raw_seq = release
    raw_text["points"].append([0.25, 0.5, 0, "X:missing"])
    if update_count:
        raw_text["n"] = len(raw_text["points"])

    with pytest.raises(ValueError, match="Text records or coordinates"):
        build_assets(cat, text, seq, json_bytes(raw_text), json_bytes(raw_seq), "f" * 40)


@pytest.mark.parametrize("update_count", [False, True])
def test_extra_raw_protein_point_without_catalogue_route(release, update_count):
    cat, text, seq, raw_text, raw_seq = release
    raw_seq["points"].append(
        {
            "protein_id": "protein-unmapped",
            "x": 0.25,
            "y": 0.5,
            "primary_href": "old/missing",
            "records": [{"id": "X:missing", "href": "old/missing"}],
        }
    )
    if update_count:
        raw_seq["n"] = len(raw_seq["points"])

    with pytest.raises(ValueError, match="Protein coverage"):
        build_assets(cat, text, seq, json_bytes(raw_text), json_bytes(raw_seq), "f" * 40)


def test_unrouted_text_member_with_matching_counts(release):
    cat, text, seq, raw_text, raw_seq = release
    raw_text["points"][1][3] = "X:missing"
    assert raw_text["n"] == len(raw_text["points"]) == len(text["points"])
    with pytest.raises(ValueError, match="Text records or coordinates"):
        build_assets(cat, text, seq, json_bytes(raw_text), json_bytes(raw_seq), "f" * 40)


def test_unrouted_protein_member_with_matching_counts(release):
    cat, text, seq, raw_text, raw_seq = release
    raw_seq["points"][0]["records"][1]["id"] = "X:missing"
    assert raw_seq["n"] == len(raw_seq["points"]) == len(seq["proteins"])
    with pytest.raises(ValueError, match="Unknown source record"):
        build_assets(cat, text, seq, json_bytes(raw_text), json_bytes(raw_seq), "f" * 40)


@pytest.mark.parametrize("distance", [" ", True, 1])
def test_invalid_distance(release, distance):
    cat, text, seq, raw_text, raw_seq = release
    raw_text["distance"] = distance
    with pytest.raises(ValueError, match="recorded projection distance"):
        build_assets(cat, text, seq, json_bytes(raw_text), json_bytes(raw_seq), "f" * 40)


@pytest.mark.parametrize(
    ("source", "change", "message"),
    [
        ("text", {"model": "  "}, "saved projection"),
        ("sequence", {"method": 1}, "saved projection"),
        ("text", {"n": True}, "Text records or coordinates"),
        ("sequence", {"n_pathways_covered": True}, "Centroid coverage"),
        ("sequence", {"eligible": 5}, "new coverage schema"),
    ],
)
def test_rejects_unmapped_raw_schema(release, source, change, message):
    cat, text, seq, raw_text, raw_seq = release
    (raw_text if source == "text" else raw_seq).update(change)
    with pytest.raises(ValueError, match=message):
        build_assets(cat, text, seq, json_bytes(raw_text), json_bytes(raw_seq), "f" * 40)


def test_staging_boundary_uses_the_resolved_public_directory(tmp_path):
    public = tmp_path / "public"
    public.mkdir()
    repo = tmp_path / "checkout"
    repo.mkdir()
    (repo / "pages").symlink_to(public, target_is_directory=True)
    with pytest.raises(ValueError, match="outside the public pages"):
        staging_destination(repo, public / "output")
    assert staging_destination(repo, tmp_path / "staged") == tmp_path / "staged"


@pytest.mark.skipif(shutil.which("node") is None, reason="Node runs the staged route script")
def test_blank_mode_uses_selected_native_view(tmp_path):
    route = Path(__file__).resolve().parents[1] / "src/pathwaymech/assets/staged-map-route.js"
    (tmp_path / "viewer.js").write_text("exports.mountViewer = host => host.mounted = true;")
    # Keep the menu order stable while changing the native default.
    setup = """
    import assert from 'node:assert/strict';
    const element = {
      dataset: {nativeModes: 'groups items', nativeDefaultMode: 'items'},
      addEventListener() {}, setAttribute() {},
      replaceChildren() {}, removeAttribute() {}
    };
    globalThis.document = {
      documentElement: element, querySelector: () => element, getElementById: () => element,
      createElement: () => element
    };
    globalThis.window = element;
    globalThis.matchMedia = () => element;
    globalThis.location = new URL('https://example.org/sequence-map.html?mode=');
    """
    checks = """
    assert.equal(element.mounted, true);
    for (const query of ['?mode=', '?mode=&mode=items', '?mode=groups', '?mode=items&mode=items']) {
      location.search = query;
      assert.equal(unsupportedMode(), false, query);
    }
    for (const query of ['?mode=&mode=groups', '?mode=items&mode=groups', '?mode=retired']) {
      location.search = query;
      assert.equal(unsupportedMode(), true, query);
    }
    """
    subprocess.run(
        ["node", "--input-type=module"], cwd=tmp_path, input=setup + route.read_text() + checks,
        text=True, check=True,
    )


@pytest.mark.parametrize("viewport, selected", [(False, None), (True, None), (False, "proteins")])
def test_opt_in_route_hosts_use_committed_menus_and_keep_native_bytes(
    tmp_path, snapshot, monkeypatch, capsys, viewport, selected
):
    from pathwaymech import staged_map_routes

    repo, original = snapshot

    def git(*args):
        return subprocess.check_output(["git", "-C", str(repo), *args])

    selects = {
        "type": [("", "Any class"), ("second", "Second"), ("first", "First")],
        "taxon": [("", "Any group"), ("A &amp; B", "A &amp; B")],
        "grounding": [("", "Any state"), ("yes", "Recorded"), ("no", "Missing")],
        "color": [("pathway_type", "Class"), ("top_taxon", "Group")],
        "mode": [("pathways", "Aggregate"), ("proteins", "Individual")],
    }
    pages = repo / "pages"
    native_files = {}
    for name, prefix, keys in [
        ("map.html", "map", ("color", "type", "taxon", "grounding")),
        ("sequence-map.html", "seq", ("mode", "color", "type", "taxon")),
    ]:
        native = git("show", f"{original}:pages/{name}")
        for key in keys:
            choices = list(selects[key])
            if prefix == "map" and key == "color":
                choices.append(("has_proteins", "State"))
            identifier = prefix + "-" + key
            menu = "".join(
                f'<option value="{v}"{" selected" if key == "mode" and v == selected else ""}>'
                f"{label}"
                for v, label in choices
            )
            native += (
                f'<label for="{identifier}">{key}<select id="{identifier}">{menu}</select></label>'
            ).encode()
        (pages / name).write_bytes(native)
        native_files[name] = native
    blackbox = repo / staged_map_routes.VIEWER_DIR
    blackbox.mkdir(parents=True)
    files = {"viewer.js": b"export function mountViewer() {}\n", "viewer.css": b"main {}\n"}
    for name, raw in files.items():
        (blackbox / name).write_bytes(raw)
    (blackbox / "release.json").write_bytes(
        json_bytes(
            {
                "format_version": 1,
                "files": {k: hashlib.sha256(v).hexdigest() for k, v in files.items()},
            }
        )
    )
    (pages / "archival-label.txt").write_bytes(b"literal $Format:%H$\n")
    (pages / ".gitattributes").write_text(
        "archival-label.txt export-subst\nstyle.css export-ignore\n"
    )
    (pages / "style.css").write_text("main { color: inherit; }\n")
    git("add", "pages", staged_map_routes.VIEWER_DIR)
    git(
        "-c",
        "user.name=Fixture",
        "-c",
        "user.email=fixture@example.invalid",
        "-c",
        "commit.gpgsign=false",
        "commit",
        "-qm",
        "Opaque native route fixture",
    )
    sha = git("rev-parse", "HEAD").decode().strip()
    revision_setting = "VIEWPORT_REVISION" if viewport else "VIEWER_REVISION"
    monkeypatch.setattr(staged_map_routes, revision_setting, sha)
    viewport_args = ["--preview-viewport"] if viewport else []
    (blackbox / "viewer.js").write_text("Dirty viewer")
    (pages / "map.html").write_text("Dirty native map")
    output = tmp_path / "preview"
    main(
        [
            "--repo",
            str(repo),
            "--revision",
            sha,
            "--out",
            str(output),
            "--preview-with-claw",
            str(repo),
            *viewport_args,
        ]
    )

    site = output / "PathwayMech/pages"
    assets = site / "map-preview"
    assert (site / "archival-label.txt").read_bytes() == b"literal $Format:%H$\n"
    assert (site / "style.css").read_bytes() == (pages / "style.css").read_bytes()
    assert (assets / "viewer.js").read_bytes() == files["viewer.js"]
    release = json.loads((assets / "release.json").read_bytes())
    text_host = (site / "map.html").read_text()
    sequence_host = (site / "sequence-map.html").read_text()
    assert "The text map covers 2 of 2 pathways." in text_host
    assert "2D PaCMAP projection of <code>example-encoder</code> text embeddings" in text_host
    assert "3 proteins embedded with <code>example-encoder</code>" in sequence_host
    assert "Protein coordinates cover 2 of 2 pathways" in sequence_host
    assert release["source_revision"] == release["viewer"]["revision"] == sha
    assert release.get("viewport") == ("pan-zoom" if viewport else None)
    if viewport:
        artifact = tmp_path / "shared-site"
        assert package(repo, sha, artifact, claw=repo) == sha
        assert {p.name for p in artifact.iterdir()} == {"index.html", "pages"}
        assert (artifact / "index.html").read_bytes() == git("show", f"{sha}:index.html")
        for expected in site.rglob("*"):
            if expected.is_file():
                assert (
                    artifact / "pages" / expected.relative_to(site)
                ).read_bytes() == expected.read_bytes()
    assert (
        hashlib.sha256((assets / "route.js").read_bytes()).hexdigest() == release["route_js_sha256"]
    )
    for name, item in release["routes"].items():
        assert (site / item["native"]).read_bytes() == native_files[name]
        assert hashlib.sha256(native_files[name]).hexdigest() == item["native_sha256"]
        assert hashlib.sha256((site / name).read_bytes()).hexdigest() == item["host_sha256"]
        assert (
            hashlib.sha256((assets / item["index"]).read_bytes()).hexdigest()
            == item["index_sha256"]
        )
        assert item["index"] in (site / name).read_text()
        assert ('data-map-viewport="pan-zoom"' in (site / name).read_text()) == viewport
        modes = "pathways proteins" if name == "sequence-map.html" else ""
        assert f'data-native-modes="{modes}"' in (site / name).read_text()
    text = json.loads((assets / "pathway-text-index.json").read_bytes())["sets"][0]
    assert text["preserve_set_param"] and text["history_mode"] == "replace"
    assert text["preserve_mode_param"] and text["preserve_cold_url"]
    assert (assets / text["path"]).read_bytes() == (output / text["path"]).read_bytes()
    spec = text["view_profiles"]["texts"]
    assert spec["search_fields"] == ["label", "id", "metadata.taxa"]
    type_filter, taxon, grounding = spec["filters"]
    assert type_filter["values"] == ["second", "first"]
    assert taxon["values"] == ["A & B"]
    assert grounding["value_labels"] == {"yes": "Recorded", "no": "Missing"}
    assert [item["key"] for item in spec["colors"]] == ["pathway_type", "top_taxon", "has_proteins"]
    seq = json.loads((assets / "protein-sequence-index.json").read_bytes())["sets"][0]
    expected = selected or "pathways"
    root_index = json.loads((output / "index.json").read_bytes())
    assert root_index["sets"][1]["default_view"] == seq["default_view"] == expected
    assert seq["reset_to_default_view"]
    assert f'data-native-default-mode="{expected}"' in sequence_host
    assert seq["preserve_cold_url"] and "preserve_mode_param" not in seq
    assert set(seq["view_profiles"]) == {"pathways", "proteins"}
    for view in seq["view_profiles"].values():
        assert view["search_fields"] == [
            "label",
            "id",
            "link_labels",
            "members",
            "metadata.gene_symbol",
            "metadata.taxon",
        ]
        kind, organism, grounding = view["filters"]
        assert (kind["field"], kind["kind"], kind["values"]) == (
            "pathway_type",
            "text",
            ["second", "first"],
        )
        assert (organism["field"], organism["kind"], organism["values"]) == (
            "taxa",
            "terms",
            ["A & B"],
        )
        assert grounding["kind"] == "unavailable"
    with pytest.raises(ValueError, match="Duplicate choice"):
        staged_map_routes.NativeMenus(
            b'<select id="x"><option value="a">A</option><option value="a">A</option></select>'
        )
    for data in [
        b'<select><option value="">Any</option></select>',
        b'<select id="a"><option>A</option></select>',
        b'<select id="a"><option value="a"></option></select>',
    ]:
        with pytest.raises(ValueError):
            staged_map_routes.NativeMenus(data)
    for extra in (b'<select id="map-new"></select>', b""):
        data = native_files["map.html"] + extra if extra else b'<select id="map-color"></select>'
        with pytest.raises(ValueError, match="native map controls"):
            staged_map_routes.profiles(staged_map_routes.NativeMenus(data), False)
    with pytest.raises(ValueError, match="Unsupported native options"):
        staged_map_routes.profiles(
            staged_map_routes.NativeMenus(
                native_files["map.html"].replace(b'value="yes"', b'value="other"')
            ),
            False,
        )
    # A committed release manifest with one wrong checksum fails the complete
    # normal staging path even if its first asset and all companion pages exist.
    (blackbox / "viewer.js").write_bytes(b"changed release bytes")
    git("add", str(blackbox / "viewer.js"))
    git(
        "-c",
        "user.name=Fixture",
        "-c",
        "user.email=fixture@example.invalid",
        "-c",
        "commit.gpgsign=false",
        "commit",
        "-qm",
        "Inconsistent viewer release fixture",
    )
    monkeypatch.setattr(
        staged_map_routes, revision_setting, git("rev-parse", "HEAD").decode().strip()
    )
    incomplete = tmp_path / "incomplete"
    with pytest.raises(SystemExit) as failure:
        main(
            [
                "--repo",
                str(repo),
                "--revision",
                sha,
                "--out",
                str(incomplete),
                "--preview-with-claw",
                str(repo),
                *viewport_args,
            ]
        )
    assert not incomplete.exists()
    assert failure.value.code == 1 and "checksum" in capsys.readouterr().err
    for invalid, message in [
        ([], "Unsupported shared"),
        ({"format_version": True, "files": {}}, "Unsupported shared"),
        ({"format_version": 1, "files": []}, "Unsupported shared"),
        (
            {"format_version": 1, "files": {"viewer.css": "0" * 64, "viewer.js": "0" * 64}},
            "checksum",
        ),
    ]:
        monkeypatch.setattr(
            staged_map_routes.subprocess,
            "check_output",
            lambda args, d=invalid: (
                json_bytes(d) if args[-1].endswith("release.json") else b"viewer"
            ),
        )
        with pytest.raises(ValueError, match=message):
            staged_map_routes._install_viewer(repo, assets, sha)


def test_viewport_preview_requires_reader(tmp_path, capsys):
    output = tmp_path / "preview"
    with pytest.raises(SystemExit) as error:
        main(["--out", str(output), "--preview-viewport"])
    assert error.value.code == 1
    assert "--preview-with-claw" in capsys.readouterr().err
    assert not output.exists()


def test_route_taxon_fallback_preserves_source_and_explicit_empty_array(tmp_path):
    from pathwaymech.staged_map_routes import _install_route_points

    data = {
        "points": [{"metadata": {"taxon": "A"}}, {"metadata": {"taxon": "B", "taxa": []}}],
        "layers": [{"points": [{"metadata": {"taxon": "C", "taxa": None}}, {"metadata": {}}]}],
    }
    source, result = tmp_path / "source.json", tmp_path / "installed.json"
    source.write_bytes(json_bytes(data))
    canonical = source.read_bytes()
    config = {"id": "protein-sequence", "sha256": hashlib.sha256(canonical).hexdigest()}
    assert (
        _install_route_points(source, result, config)
        == hashlib.sha256(result.read_bytes()).hexdigest()
    )
    assert source.read_bytes() == canonical
    verify_points = runpy.run_path(
        str(Path(__file__).resolve().parents[1] / "scripts/adhoc/check_staged_route_points.py")
    )["verify_points"]
    original = {**config, "path": "sequence.json"}
    routed = {**original, "sha256": hashlib.sha256(result.read_bytes()).hexdigest()}
    verify_points(original, canonical, routed, result.read_bytes())
    with pytest.raises(ValueError, match="native taxon fallback"):
        verify_points(original, canonical, original, canonical)
    altered = json.loads(canonical)
    del altered["layers"][0]["points"][0]["metadata"]["taxa"]
    with pytest.raises(ValueError, match="Canonical point asset checksum"):
        verify_points(original, json_bytes(altered), routed, result.read_bytes())
    data["points"][0]["metadata"]["taxa"] = ["A"]
    data["layers"][0]["points"][0]["metadata"]["taxa"] = ["C"]
    assert json.loads(result.read_bytes()) == data


@pytest.mark.parametrize(
    "kind, published", [("text", 37), ("sequence", 37), ("sequence", None)]
)
def test_native_dimension_matches_saved_projection(release, kind, published):
    cat, text, seq, raw_text, raw_seq = release
    raw_seq["dim"] = seq["dim"] = 1280
    text["dim"] = None  # The text source omits this field.
    sources = json_bytes(raw_text), json_bytes(raw_seq)
    text_asset, seq_asset = build_assets(cat, text, seq, *sources, "f" * 40)
    assert "dim" not in text_asset["encoder"]
    assert seq_asset["encoder"]["dim"] == 1280
    native = text if kind == "text" else seq
    if published is None:
        del native["dim"]
    else:
        native["dim"] = published
    with pytest.raises(ValueError, match="dimension"):
        build_assets(cat, text, seq, *sources, "f" * 40)


@pytest.mark.parametrize("kind", ["text", "sequence"])
@pytest.mark.parametrize(
    "declared, published",
    [(1, True), (True, 1), (1, 1.0), (1.0, 1), (0, 0), (-1, -1), ("1", "1"), (1.5, 1.5)],
)
def test_only_positive_integer_dimensions(release, kind, declared, published):
    cat, text, seq, raw_text, raw_seq = release
    raw, native = (raw_text, text) if kind == "text" else (raw_seq, seq)
    raw["dim"], native["dim"] = declared, published
    with pytest.raises(ValueError, match="dimension"):
        build_assets(cat, text, seq, json_bytes(raw_text), json_bytes(raw_seq), "f" * 40)


@pytest.mark.parametrize("snapshot", [{"sequence": {"dim": 1280}}], indirect=True)
def test_renderer_sequence_default_and_strict_staged_dimension(staged_baseline, snapshot):
    output, baseline, compare, _ = staged_baseline
    repo, _ = snapshot
    compare(output, baseline, repo)
    path = output / "protein-sequence.json"
    asset = json.loads(path.read_bytes())
    assert asset["encoder"]["dim"] == 1280
    # Rehash the edited asset to exercise the verifier independently of staging.
    asset["encoder"]["dim"] = 1280.0
    path.write_bytes(json_bytes(asset))
    index = output / "index.json"
    data = json.loads(index.read_bytes())
    data["sets"][1]["sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
    index.write_bytes(json_bytes(data))
    with pytest.raises(ValueError, match="encoder|dimension"):
        compare(output, baseline, repo)


def test_missing_sequence_dimension_never_licenses_an_arbitrary_value(release):
    cat, text, seq, raw_text, raw_seq = release
    for value in (37, 1280.0, None):
        seq["dim"] = value
        with pytest.raises(ValueError, match="dimension"):
            build_assets(cat, text, seq, json_bytes(raw_text), json_bytes(raw_seq), "f" * 40)


def test_explicit_encoder_fields_and_distance(release):
    cat, text, seq, raw_text, raw_seq = release
    raw_text.update(distance="cosine", dim=None, pooling=None, max_length=None)
    text["distance"] = "cosine"
    asset, _ = build_assets(cat, text, seq, json_bytes(raw_text), json_bytes(raw_seq), "f" * 40)
    assert asset["encoder"] == {"model": "example-encoder"}
    assert asset["projection"] == {"implementation": "pacmap", "distance": "cosine"}


@pytest.fixture
def staged_baseline(tmp_path, release, snapshot):
    verifier = runpy.run_path(
        str(Path(__file__).resolve().parents[1] / "scripts/adhoc/check_staged_map_baseline.py")
    )
    fingerprint, compare = verifier["fingerprint"], verifier["compare"]
    cat, text, seq, raw_text, raw_seq = release
    repo, sha = snapshot
    output = tmp_path / "staged"
    main(["--repo", str(repo), "--revision", sha, "--out", str(output)])
    routes = {row["id"]: row["page"] for row in cat}
    native_pages = ("map.html", "sequence-map.html")
    baseline = {
        "catalogue": {"count": len(cat), "record_routes_sha256": fingerprint(routes)},
        "source_commit": sha,
        "source_html_sha256": {
            name: hashlib.sha256(
                subprocess.check_output(["git", "-C", str(repo), "show", f"{sha}:pages/{name}"])
            ).hexdigest()
            for name in native_pages
        },
    }
    for kind, rows, raw in [
        ("text", text["points"], raw_text),
        ("proteins", seq["proteins"], raw_seq),
        ("pathway_centroids", seq["pathways"], raw_seq),
    ]:
        geometries = [
            [
                r["id"],
                [r["x"], r["y"]],
                r["url"],
                r.get("pathway_urls", r.get("proteins", [r["url"]])),
            ]
            for r in rows
        ]
        baseline[kind] = {
            "count": len(rows),
            "model": raw["model"],
            "projection": raw["method"],
            "source_sha256": hashlib.sha256(json_bytes(raw)).hexdigest(),
            "ordered_points_sha256": fingerprint(geometries),
            "served_point_metadata_sha256": fingerprint(rows),
        }
    baseline["proteins"]["points_with_multiple_destinations"] = 1
    baseline["pathway_centroids"]["coordinate_decimals"] = 4
    return output, baseline, compare, fingerprint


@pytest.mark.parametrize(
    "snapshot",
    [{"text_point": {"x": 0, "y": 1}}, {"text_point": {"x": -0.0, "y": 1.0}}],
    indirect=True,
)
@pytest.mark.parametrize("receipt", ["original", "normalized", "without_xy"])
def test_baseline_coordinate_spellings(staged_baseline, release, snapshot, receipt):
    output, baseline, compare, fingerprint = staged_baseline
    repo, _ = snapshot
    rows = deepcopy(release[1]["points"])
    if receipt != "original":
        rows[1].update(x=0.0, y=1.0)
        baseline["text"]["ordered_points_sha256"] = fingerprint([
            [p["id"], [p["x"], p["y"]], p["url"], [p["url"]]] for p in rows
        ])
        if receipt == "without_xy":
            for row in rows:
                del row["x"], row["y"]
        baseline["text"]["served_point_metadata_sha256"] = fingerprint(rows)
    compare(output, baseline, repo)
    for field in ("ordered_points_sha256", "served_point_metadata_sha256"):
        wrong = deepcopy(baseline)
        wrong["text"][field] = "0" * 64
        with pytest.raises(ValueError, match="text geometry|text metadata"):
            compare(output, wrong, repo)


def test_baseline_verifies_committed_inputs_and_staged_contents(
    tmp_path, release, snapshot, staged_baseline
):
    output, baseline, compare, _ = staged_baseline
    repo, _ = snapshot
    raw_text = release[3]
    compare(output, baseline, repo)
    for name in baseline["source_html_sha256"]:
        different_html = deepcopy(baseline)
        different_html["source_html_sha256"][name] = "0" * 64
        with pytest.raises(ValueError, match=f"Baseline HTML {name}"):
            compare(output, different_html, repo)
    with pytest.raises(ValueError, match="immutable baseline source commit"):
        compare(output, {**baseline, "source_commit": "HEAD"}, repo)
    manifest_path, asset_path = output / "index.json", output / "pathway-text.json"
    original = json.loads(manifest_path.read_bytes())
    asset = json.loads(asset_path.read_bytes())
    for edit, message in [
        (lambda i, a: a["points"][1].update(x=0, y=1), None),
        (lambda i, a: a["points"][1].update(x=0.01), "Git point coordinates"),
        (lambda i, a: a["points"][1].update(label="Changed"), "Git point metadata"),
        (lambda i, a: a["points"][1].update(y=True), "coordinate"),
        (lambda i, a: i["sets"].append(i["sets"][0]), "Ordered map sets"),
        (lambda i, a: i["catalogue"].update(path="elsewhere"), "Catalogue path"),
        (lambda i, a: a["source"].update(path="elsewhere"), "coordinate path"),
        (lambda i, a: a["projection"].update(distance="cosine"), "Git projection"),
        (lambda i, a: a["frame"].update(y_direction="down"), "frame"),
        (
            lambda i, a: a["points"][0]["metadata"].update(id="unexpected"),
            "Reserved point metadata",
        ),
    ]:
        changed, item = deepcopy(original), deepcopy(asset)
        edit(changed, item)
        raw = json_bytes(item)
        changed["sets"][0]["sha256"] = hashlib.sha256(raw).hexdigest()
        asset_path.write_bytes(raw)
        manifest_path.write_bytes(json_bytes(changed))
        if message is None:
            compare(output, baseline, repo)
            continue
        with pytest.raises(ValueError, match=message):
            compare(output, baseline, repo)
    asset_path.write_bytes(json_bytes(asset))
    source_path = repo / "data/embeddings/corpus_map.json"
    # Both source files remain readable with identical coordinates but new Git bytes.
    source_path.write_bytes(json_bytes(raw_text) + b"\n")
    sequence_page = repo / "pages/sequence-map.html"
    sequence_page.write_bytes(sequence_page.read_bytes() + b"\n")
    subprocess.run(
        [
            "git",
            "-C",
            str(repo),
            "add",
            "data/embeddings/corpus_map.json",
            "pages/sequence-map.html",
        ],
        check=True,
    )
    subprocess.run(
        [
            "git",
            "-C",
            str(repo),
            "-c",
            "user.name=Fixture",
            "-c",
            "user.email=fixture@example.invalid",
            "-c",
            "commit.gpgsign=false",
            "commit",
            "-qm",
            "Reformatted map sources",
        ],
        check=True,
    )
    later = subprocess.check_output(
        ["git", "-C", str(repo), "rev-parse", "HEAD"], text=True
    ).strip()
    original["catalogue"]["revision"] = later
    manifest_path.write_bytes(json_bytes(original))
    with pytest.raises(ValueError, match="Git source bytes"):
        compare(output, baseline, repo)
    later_output = tmp_path / "staged-later"
    main(["--repo", str(repo), "--revision", later, "--out", str(later_output)])
    with pytest.raises(ValueError, match="Staged HTML sequence-map.html"):
        compare(later_output, baseline, repo)


@pytest.mark.parametrize("limit", ["MAX_FILES", "MAX_BYTES"])
def test_pages_budget_covers_the_entire_staged_tree(snapshot, tmp_path, monkeypatch, limit):
    from pathwaymech import pages_artifact

    repo, sha = snapshot
    output = tmp_path / "artifact"
    package(repo, sha, output)
    files = [p for p in output.rglob("*") if p.is_file()]
    size = len(files) if limit == "MAX_FILES" else sum(p.stat().st_size for p in files)
    monkeypatch.setattr(pages_artifact, limit, size)
    package(repo, sha, tmp_path / "at-limit")
    monkeypatch.setattr(pages_artifact, limit, size - 1)
    with pytest.raises(ValueError, match="Pages budget"):
        package(repo, sha, tmp_path / "over-limit")
    assert not (tmp_path / "over-limit").exists()
