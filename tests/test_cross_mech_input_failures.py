"""Invalid input must not become successful, empty cross-corpus evidence."""

import json
import subprocess

import pytest
import yaml

from pathwaymech import cross_mech as cross

HEADERS = "Entry\tReviewed\tOrganism (ID)\tEC number\tRhea ID\tPathway\n"
PATHWAY = {"id": "GO:42", "label": "Example", "participants": [
    {"id": "UniProtKB:P0A749", "label": "MurA"},
]}


def cli_fixture(tmp_path):
    root = tmp_path / "PathwayMech"
    records = root / "data/pathways"
    records.mkdir(parents=True)
    (records / "record.yaml").write_text(yaml.safe_dump(PATHWAY))
    sibling = tmp_path / "Sibling"
    sibling.mkdir()
    (sibling / "record.yaml").write_text("identifier: example\n")
    config = tmp_path / "config.yaml"
    config.write_text(yaml.safe_dump({"version": 1, "mechs": {
        "Sibling": {"records": "*.yaml", "protein_slots": [], "link_slots": []},
    }}))
    return root, sibling, ["--config", str(config), "--mech", f"Sibling={sibling}"]


@pytest.mark.parametrize("payload", ["", "<html>maintenance</html>", "Entry\tEntry\n"])
def test_fetchers_reject_invalid_response_headers(payload):
    with pytest.raises(ValueError, match="headers"):
        cross.fetch_sgd_uniprot_map(lambda _: payload)
    with pytest.raises(ValueError, match="headers"):
        cross.fetch_uniprot_annotations(["P0A749"], fetch=lambda _: payload)


@pytest.mark.parametrize("row", ["P10614\n", "P10614\tS000001049\textra\n",
                                  "invalid\tS000001049\n", "P10614\tbad-sgd\n"])
def test_sgd_fetch_rejects_invalid_rows(row):
    with pytest.raises(ValueError):
        cross.fetch_sgd_uniprot_map(lambda _: "Entry\tSGD\n" + row)


def test_valid_header_only_responses_preserve_unknown_coverage():
    assert cross.fetch_sgd_uniprot_map(lambda _: "Entry\tSGD\n") == {}
    assert cross.fetch_uniprot_annotations(["P0A749"], fetch=lambda _: HEADERS) == {}


@pytest.mark.parametrize("mapping", [
    {"SGD:S000001049": "P10614"}, {"SGD:S000001049": ["P"]},
    {"wrong-id": ["P10614"]},
])
def test_index_refuses_malformed_sgd_mapping(mapping):
    with pytest.raises(ValueError, match="SGD-to-UniProt"):
        cross.build_pathway_index([PATHWAY], mapping)


@pytest.mark.parametrize("mapping", [
    {"P0A749": {"rhea": "RHEA:18681"}}, {"P0A749": "malformed"},
    {"P0A749": {"rhea": ["not-a-reaction"]}},
])
def test_index_refuses_malformed_annotation_mapping(mapping):
    with pytest.raises(ValueError, match="annotation mapping"):
        cross.build_pathway_index([PATHWAY], annotations=mapping)


@pytest.mark.parametrize("kind", ["sgd", "annotations"])
def test_failed_fetch_preserves_explicit_cache_and_report(tmp_path, monkeypatch, kind):
    root, _, args = cli_fixture(tmp_path)
    cache = tmp_path / "input.json"
    cache.write_text(json.dumps({"SGD:S000001049": ["P10614"]} if kind == "sgd"
                                else {"P0A749": {"rhea": ["RHEA:18681"]}}))
    prior = cache.read_bytes()
    output = tmp_path / "report"
    output.mkdir()
    (output / "summary.md").write_text("previous report\n")
    if kind == "sgd":
        fetch = cross.fetch_sgd_uniprot_map
        monkeypatch.setattr(cross, "fetch_sgd_uniprot_map",
                            lambda: fetch(lambda _: "<html>maintenance</html>"))
        args += ["--sgd-map", str(cache), "--fetch-sgd-map"]
    else:
        fetch = cross.fetch_uniprot_annotations
        monkeypatch.setattr(cross, "fetch_uniprot_annotations",
                            lambda ids: fetch(ids, fetch=lambda _: "<html>maintenance</html>"))
        args += ["--annotations", str(cache), "--fetch-annotations"]
    with pytest.raises(SystemExit) as error:
        cross.main([*args, "--out", str(output)], root)
    assert error.value.code == 2
    assert cache.read_bytes() == prior
    assert list(output.iterdir()) == [output / "summary.md"]
    assert (output / "summary.md").read_text() == "previous report\n"


def test_annotation_late_batch_failure_is_not_partial_success():
    replies = iter([HEADERS + "P0A749\treviewed\t83333\t\t\t\n", "<html>error</html>"])
    with pytest.raises(ValueError, match="headers"):
        cross.fetch_uniprot_annotations(["P0A749", "P10614"], fetch=lambda _: next(replies),
                                       batch=1)


@pytest.mark.parametrize("use_git", [False, True])
def test_zero_selected_files_are_incomplete(tmp_path, use_git, isolated_git):
    if use_git:
        for args in [("init", "-q"), ("-c", "user.name=Test", "-c",
                     "user.email=test@example.invalid", "commit", "--allow-empty", "-qm", "empty")]:
            subprocess.run(["git", "-C", str(tmp_path), *args], check=True)
    coverage = cross.ScanCoverage()
    _, _, errors = cross.scan_sibling(tmp_path, cross.MechSpec("Sibling", ["data/*.yaml"]),
                                     ref="HEAD" if use_git else None, coverage=coverage)
    assert errors and "no records match" in errors[0]
    assert coverage.status == "incomplete"
    assert coverage.files_seen == 0


def test_empty_pathway_cohort_is_an_error(tmp_path):
    root, _, args = cli_fixture(tmp_path)
    (root / "data/pathways/record.yaml").unlink()
    with pytest.raises(SystemExit) as error:
        cross.main([*args, "--check-links"], root)
    assert error.value.code == 2


def test_incomplete_scan_does_not_replace_refreshed_cache_or_reports(tmp_path, monkeypatch):
    root, sibling, args = cli_fixture(tmp_path)
    (sibling / "record.yaml").unlink()
    cache = tmp_path / "sgd.json"
    cache.write_text('{"SGD:S000001049": ["P10614"]}\n')
    prior = cache.read_bytes()
    monkeypatch.setattr(cross, "fetch_sgd_uniprot_map", lambda: {})
    output = tmp_path / "report"
    output.mkdir()
    (output / "summary.md").write_text("previous report\n")
    assert cross.main([*args, "--check-links", "--sgd-map", str(cache), "--fetch-sgd-map",
                       "--out", str(output)], root) == 1
    assert cache.read_bytes() == prior
    assert (output / "summary.md").read_text() == "previous report\n"
    assert list(output.iterdir()) == [output / "summary.md"]


@pytest.mark.parametrize("target", [None, "", [], 42])
def test_selected_link_requires_nonempty_string_target(tmp_path, target):
    (tmp_path / "record.yaml").write_text(yaml.safe_dump({"related_records": [
        {"corpus": "PathwayMech", "identifier": target},
    ]}))
    spec = cross.MechSpec("Sibling", ["*.yaml"], link_slots=[
        cross.SlotSpec("related_records[]", id_key="identifier", when={"corpus": "PathwayMech"}),
    ])
    _, links, errors = cross.scan_sibling(tmp_path, spec)
    assert not links
    assert errors and "nonempty string target" in errors[0]


@pytest.mark.parametrize("prefilter", [False, True])
def test_wrong_case_stray_url_is_detected_as_broken(tmp_path, prefilter):
    url = cross.record_url("GO:42").replace("/PathwayMech/", "/pathwaymech/")
    (tmp_path / "record.yaml").write_text(yaml.safe_dump({"notes": url}))
    scan = cross.scan_sibling(tmp_path, cross.MechSpec("Sibling", ["*.yaml"], prefilter=prefilter))
    report = cross.build_report(cross.build_pathway_index([PATHWAY]), {"Sibling": scan})
    assert len(report.link_checks) == 1
    assert report.link_checks[0]["status"] == "unknown_record"


def test_pinned_blob_reader_preserves_duplicate_blobs_and_unusual_paths(tmp_path, isolated_git):
    names = ["data/a.yaml", "data/nested/tab\tline\ncopy.yaml"]
    payload = b"identifier: same-record\n"
    for name in names:
        path = tmp_path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(payload)
    for args in [("init", "-q"), ("add", "."), ("-c", "user.name=Test", "-c",
                 "user.email=test@example.invalid", "commit", "-qm", "pinned records")]:
        subprocess.run(["git", "-C", str(tmp_path), *args], check=True)
    for name in names:
        (tmp_path / name).write_text("working tree changed\n")
    spec = cross.MechSpec("Sibling", ["data/**/*.yaml"])
    actual = list(cross.git_documents(tmp_path, "HEAD", spec))
    assert actual == [(name, payload) for name in names]


@pytest.mark.parametrize(("text", "selected"), [
    ("unrelated text", False), ("P0A749", True), ("p0a749", False),
    ("prefixP0A749suffix", True), ("PathwayMech", True),
    ("pathwaymech", True), ("PaThWaYmEcH", True),
])
def test_prefilter_preserves_literal_corpus_and_accession_matching(tmp_path, text, selected):
    (tmp_path / "record.yaml").write_text(yaml.safe_dump({"identifier": "example", "notes": text}))
    coverage = cross.ScanCoverage()
    spec = cross.MechSpec("Sibling", ["*.yaml"], prefilter=True)
    _, _, errors = cross.scan_sibling(tmp_path, spec, prefilter_terms=["P0A749"], coverage=coverage)
    assert not errors
    assert coverage.files_parsed == int(selected)
    assert coverage.files_filtered == int(not selected)
    assert coverage.status == "complete"


@pytest.fixture
def pin(tmp_path, isolated_git):
    """Build tree entries in Git, including names a host filesystem might reject."""
    def git(*args, data=None):
        return subprocess.check_output(["git", "-C", str(tmp_path), *args], input=data)

    git("init", "-q")

    def commit(entries):
        index = bytearray()
        for payload, names in entries:
            oid = git("hash-object", "-w", "--stdin", data=payload).strip()
            for name in names:
                index.extend(b"100644 " + oid + b"\t" + name + b"\0")
        git("update-index", "-z", "--index-info", data=bytes(index))
        git("-c", "user.name=Test", "-c", "user.email=", "commit", "-qm", "fixture")
        return "HEAD"

    return commit


@pytest.mark.parametrize("extra", [[], [b"unrelated-\xff.txt"]])
def test_ref_inventory_ignores_unrelated_paths(tmp_path, pin, extra):
    payload = b"id: Example\n"
    ref = pin([(payload, [b"data/one.yaml", *extra])])
    spec = cross.MechSpec("Sibling", ["data/*.yaml"])
    assert list(cross.git_documents(tmp_path, ref, spec)) == [("data/one.yaml", payload)]


def test_selected_non_utf8_path_fails_with_the_record_name(tmp_path, pin):
    ref = pin([(b"id: Example\n", [b"data/bad-\xff.yaml"])])
    with pytest.raises(OSError, match=r"data/bad-\\xff\.yaml"):
        list(cross.git_documents(tmp_path, ref, cross.MechSpec("Sibling", ["data/*.yaml"])))


def test_selected_record_symlink_is_not_yaml(tmp_path, pin):
    (tmp_path / "link.yaml").symlink_to("example.txt")
    subprocess.run(["git", "-C", str(tmp_path), "add", "link.yaml"], check=True)
    ref = pin([(b"other\n", [b"example.txt"])])
    with pytest.raises(OSError, match=r"link\.yaml.*symbolic link"):
        list(cross.git_documents(tmp_path, ref, cross.MechSpec("Sibling", ["*.yaml"])))


def test_subdirectory_inventory_keeps_relative_paths_across_blob_batches(tmp_path, pin):
    root = tmp_path / "nested"
    root.mkdir()
    names = [f"data/{i:04}.yaml" for i in range(2001)]
    payloads = [b"id: A\n", b"id: B\nextra: a longer blob"]
    ref = pin([(body, [b"nested/" + name.encode() for name in names[i::2]])
               for i, body in enumerate(payloads)] + [(b"outside", [b"data/other.yaml"])])
    actual = cross.git_documents(root, ref, cross.MechSpec("Sibling", ["data/*.yaml"]))
    assert list(actual) == [(name, payloads[i % 2]) for i, name in enumerate(names)]


def test_configured_url_is_counted_once(tmp_path):
    url = cross.record_url("GO:42")
    (tmp_path / "a.yaml").write_text(yaml.safe_dump({"link": url}))
    spec = cross.MechSpec("Sibling", ["*.yaml"], link_slots=[cross.SlotSpec("link")])
    _, links, errors = cross.scan_sibling(tmp_path, spec)
    assert not errors and [link.target for link in links] == [url]


def test_cli_fetches_both_caches_without_network(tmp_path, monkeypatch):
    root, _, args = cli_fixture(tmp_path)
    sgd, annotations = tmp_path / "sgd.json", tmp_path / "annotations.json"
    mapping = {"SGD:S000001049": ["P10614"]}
    results = {"P0A749": {"rhea": ["RHEA:18681"]}}

    def fetch(ids):
        assert set(ids) == {"P0A749"}
        return results

    monkeypatch.setattr(cross, "fetch_sgd_uniprot_map", lambda: mapping)
    monkeypatch.setattr(cross, "fetch_uniprot_annotations", fetch)
    assert cross.main([*args, "--sgd-map", str(sgd), "--fetch-sgd-map",
                       "--annotations", str(annotations), "--fetch-annotations"], root) == 0
    assert json.loads(sgd.read_text()) == mapping
    assert json.loads(annotations.read_text()) == results
