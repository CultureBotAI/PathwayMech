"""Exercise the staging CLI on a small committed native map release."""

import hashlib
import json
import runpy
import subprocess
from pathlib import Path

import pytest

from pathwaymech.saved_maps import build_assets, json_bytes, main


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
    return catalogue, text, seq, txt_source, seq_source


def test_stages_committed_snapshot_only(tmp_path, release):
    cat, text, seq, raw_text, raw_seq = release
    repo = tmp_path / "repo"
    pages, embeds = repo / "pages", repo / "data/embeddings"
    pages.mkdir(parents=True)
    embeds.mkdir(parents=True)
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
    assert t["coverage"]["shown"] == 1 and t["coverage"]["total"] == 2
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
    assert s["layers"][0]["points"][0]["members"] == ["protein-1"]
    assert s["layers"][0]["parent_sha256"] == s["source"]["sha256"]
    assert s["layers"][0]["coverage"] == {"shown": 2, "total": 2}
    assert "distance" not in s["projection"]
    for destination in (output, pages / "should-not-exist"):
        with pytest.raises(SystemExit) as rejected:
            main(["--repo", str(embeds), "--out", str(destination)])
        assert rejected.value.code == 1
    assert not (pages / "should-not-exist").exists()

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
    ],
)
def test_rejects_changed_or_synthetic_native_data(release, change, message):
    catalogue, text, sequence, raw_text, raw_seq = release
    change(text, sequence)
    with pytest.raises(ValueError, match=message):
        build_assets(catalogue, text, sequence, json_bytes(raw_text), json_bytes(raw_seq), "a" * 40)
