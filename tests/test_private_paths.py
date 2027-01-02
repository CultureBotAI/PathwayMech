"""Regression tests for the changed-file home path check (issue 1025)."""

import gzip
import io
import json
import subprocess
import sys
import zipfile
from pathlib import Path
from urllib.parse import quote_from_bytes

import pytest

from scripts.check_private_paths import USERS, count

CHECK = Path(__file__).resolve().parents[1] / "scripts/check_private_paths.py"
ACCOUNT = b"fixture-1025"
MAC = b"/Users/" + ACCOUNT
LINUX = b"/home/" + ACCOUNT


def git(repo, *args):
    subprocess.run(["git", "-c", "user.name=fixture", "-c", "user.email=", *args],
                   cwd=repo, check=True, capture_output=True)


def commit(repo):
    git(repo, "add", "-A")
    git(repo, "commit", "-qm", "fixture")


@pytest.fixture
def repo(tmp_path):
    git(tmp_path, "init", "-q")
    (tmp_path / "receipt").write_bytes(MAC + b"/old")
    commit(tmp_path)
    return tmp_path


def check(repo, status, base="HEAD", *args):
    result = subprocess.run(
        [sys.executable, str(CHECK), "--base", base, *args], cwd=repo, capture_output=True
    )
    output = result.stdout + result.stderr
    assert ACCOUNT not in output and str(repo).encode() not in output
    assert result.returncode == status, output
    return output


def increase(name, before=0, after=1, *, linux=0, windows=0):
    platforms = f"Linux={linux} macOS={after - linux - windows} Windows={windows}"
    return f'"{name}" home prefixes {before} -> {after} ({platforms})\n'.encode()


def archive(**files):
    stream = io.BytesIO()
    with zipfile.ZipFile(stream, "w", zipfile.ZIP_DEFLATED) as z:
        for name, data in files.items():
            z.writestr(name, data)
    return stream.getvalue()


def test_existing_changed_deleted_and_untracked(repo):
    assert not check(repo, 0)
    path = repo / "receipt"
    path.write_bytes(b"new note\n" + MAC + b"/old")
    assert not check(repo, 0)
    path.write_bytes(MAC + b"/new")
    assert not check(repo, 0)  # A different leaf still uses one home prefix.
    path.unlink()
    (repo / "checks with spaces").write_bytes(LINUX + b"/db")
    assert b"checks with spaces" in check(repo, 1)
    git(repo, "add", "-A")
    assert check(repo, 1) == increase("checks with spaces", linux=1)


def test_explicit_commits_and_per_file_counts(repo):
    receipt = repo / "receipt"
    receipt.write_bytes(b"\n".join([MAC + b"/old"] * 2 + [LINUX + b"/x"]))
    commit(repo)
    receipt.write_bytes(b"clean")
    output = check(repo, 1, "HEAD^", "--head", "HEAD")
    assert output == increase("receipt", 1, 3, linux=1)
    assert not check(repo, 0)
    check(repo, 2, "missing-base")


def test_review_fields_and_encodings(repo):
    # Shapes from saved commands, proposal locators and file URIs, using a synthetic login.
    data = b"\n".join([
        b"check --root=" + MAC + b"/repo",
        b'{"locator":"' + MAC.replace(b"/", rb"\/") + rb'\/inputs"}',
        LINUX.replace(b"/", rb"\u002f") + b"/file",
        b"file://" + MAC.replace(b"/", b"%2F") + b"%2fwork",
        LINUX.replace(b"/", b"%252f") + b"/cache",
    ])
    (repo / "review.yaml").write_bytes(data)
    out = check(repo, 1)
    # One decoding pass leaves the double-percent-encoded prefix hidden.
    assert out == increase("review.yaml", 0, 4, linux=1)


def test_public_links_ci_and_examples(repo):
    # The CI transcripts and web links use these shapes.
    (repo / "notes").write_bytes(
        b"file:///home/runner/work/project\n/Users/runner/work/project\n"
        b"/home/<account>/doc /Users/username/repo <home>/work\n"
        b"https://example.invalid" + LINUX + b"/page\n"
    )
    assert not check(repo, 0)


def test_encoded_users_web_route_counts(repo):
    (repo / "notes").write_bytes(
        b"https%3A%2F%2Fexample.invalid%2FUsers%2F" + ACCOUNT + b"/repo"
    )
    assert check(repo, 1) == increase("notes")


def test_compressed_deltas_and_zip_names(repo):
    path = repo / "evidence.zip"
    path.write_bytes(archive(log=MAC + b"/old"))
    commit(repo)
    path.write_bytes(archive(log=MAC + b"/old", extra=b"clean"))
    assert not check(repo, 0)
    path.write_bytes(archive(log=MAC + b"/old", **{LINUX.decode() + "/file": MAC}))
    (repo / "trace.gz").write_bytes(gzip.compress(LINUX))
    out = check(repo, 1)
    assert sorted(out.splitlines(True)) == [
        increase("evidence.zip", 1, 3, linux=1), increase("trace.gz", linux=1)
    ]


def test_unreadable_inputs_warn_and_other_members_still_count(repo):
    (repo / "partial.zip.part-001").write_bytes(b"PK")
    (repo / "other.xz").write_bytes(b"invalid")
    (repo / "broken.gz").write_bytes(b"invalid")
    (repo / "large.gz").write_bytes(gzip.compress(b"x" * (8 * 1024 * 1024 + 1)))
    (repo / "nested.zip").write_bytes(archive(log=gzip.compress(MAC)))
    assert check(repo, 0).count(b"not inspected") == 5
    (repo / "nested.zip").write_bytes(archive(log=gzip.compress(MAC), plain=LINUX))
    out = check(repo, 1)
    assert out.count(b"not inspected") == 5 and increase("nested.zip", linux=1) in out


def test_unchanged_move_and_unknown_baseline(repo):
    git(repo, "mv", "receipt", "renamed")
    assert not check(repo, 0)
    path = repo / "legacy.gz"
    path.write_bytes(gzip.compress(MAC + b"/old\n" + b"x" * (8 * 1024 * 1024)))
    commit(repo)
    path.write_bytes(gzip.compress(MAC + b"/old"))
    assert b"not inspected" in check(repo, 0)


def test_large_text_and_oversize_input(repo):
    # Actual exported tables can exceed the archive expansion budget.
    table = repo / "edges.tsv"
    table.write_bytes(b"x\n" * (4 * 1024 * 1024) + MAC)
    assert check(repo, 1) == increase("edges.tsv")
    with table.open("wb") as stream:
        stream.truncate(64 * 1024 * 1024 + 1)
    assert b"not inspected" in check(repo, 0)


def test_move_with_unrelated_edit_and_new_zip_comment(repo):
    path = repo / "receipt"
    path.write_bytes(MAC + b"/old\n" + b"evidence line\n" * 10)
    commit(repo)
    git(repo, "mv", "receipt", "summary")
    with (repo / "summary").open("ab") as stream:
        stream.write(b"new note\n")
    assert not check(repo, 0)
    with zipfile.ZipFile(repo / "bundle.zip", "w") as z:
        member = zipfile.ZipInfo("note")
        member.comment = LINUX + b"/cache"
        z.writestr(member, b"clean")
    assert check(repo, 1) == increase("bundle.zip", linux=1)


@pytest.mark.parametrize("row", ["csv", "quoted", "query", "public"])
def test_remote_route_and_local_fields(repo, row):
    public = b"https://example.invalid" + LINUX + b"/guide"
    data = {
        "csv": public + b"," + LINUX + b"/log," + MAC + b"/db",
        "quoted": b'"' + public + b'","' + MAC + b'/log"',
        "query": public + b"?locator=" + MAC.replace(b"/", b"%2F") + b"%2Fdb",
        "public": public + b"?lang=en",
    }
    (repo / "fields.csv").write_bytes(data[row])
    commit(repo)
    output = check(repo, 0 if row == "public" else 1, "HEAD^", "--head", "HEAD")
    expected = {
        "csv": increase("fields.csv", 0, 2, linux=1),
        "quoted": increase("fields.csv"),
        "query": increase("fields.csv"),
        "public": b"",
    }
    assert output == expected[row]


@pytest.mark.parametrize("style", ["native", "escaped", "encoded", "forward", "case", "ordinary"])
def test_windows_profile_forms(repo, style):
    native = b"Q:\\Users\\" + ACCOUNT + b"\\work\\check"
    data = {
        "native": native,
        "escaped": b'{"path":"' + native.replace(b"\\", b"\\\\") + b'"}',
        "encoded": native.replace(b"\\", b"%5C").replace(b":", b"%3A"),
        "forward": native.replace(b"\\", b"/"),
        "case": native.replace(b"Users", b"uSeRs"),
        "ordinary": native.replace(b"Users", b"Programs"),
    }
    (repo / "trace").write_bytes(data[style])
    commit(repo)
    expected = b"" if style == "ordinary" else increase("trace", windows=1)
    assert check(repo, int(bool(expected)), "HEAD^", "--head", "HEAD") == expected


def test_windows_serialization_change_is_not_a_new_locator(repo):
    value = b"Q:/Users/" + ACCOUNT + b"/old"
    path = repo / "trace"
    path.write_bytes(value)
    commit(repo)
    path.write_bytes(value.replace(b"/", b"\\\\"))
    assert not check(repo, 0)
    path.write_bytes(value.replace(b"/", b"\\").replace(b"old", b"new"))
    assert not check(repo, 0)


def test_site_link_and_adjacent_locators_all_count(repo):
    folder = repo / "home" / ACCOUNT.decode()
    folder.mkdir(parents=True)
    (folder / "help").write_text("page")
    commit(repo)
    (repo / "links").write_bytes(
        b'<a href="' + LINUX + b'/help?locator=' + MAC + b'/db">help</a>\n'
        b'<img src="file://' + LINUX + b'/avatar">'
    )
    assert check(repo, 1) == increase("links", 0, 3, linux=2)


@pytest.mark.parametrize("prefix", [b"/Users/", b"/home/", b"Q:\\Users\\"])
def test_unicode_profile_and_malformed_neighbor(repo, prefix):
    login = "試験".encode()
    (repo / "trace").write_bytes(b"\xff\n" + prefix + login + b"/work\n\x80")
    commit(repo)
    assert check(repo, 1, "HEAD^", "--head", "HEAD") == increase(
        "trace", linux=int(prefix == b"/home/"), windows=int(prefix.startswith(b"Q:"))
    )


def test_distinct_unicode_account_tails_keep_one_prefix(repo):
    trace = repo / "trace"
    prefix = b"/home/" + ACCOUNT
    trace.write_bytes(prefix + "試験".encode() + b"/work")
    commit(repo)
    trace.write_bytes(prefix + "試作".encode() + b"/work")
    assert not check(repo, 0)
    trace.write_bytes(b"unrelated \xff bytes")
    assert not check(repo, 0)


@pytest.mark.parametrize("root,total", [("home", 4), ("Users", 7)])
def test_local_links_are_independent_of_site_files(repo, root, total):
    folder = repo / root / ACCOUNT.decode()
    folder.mkdir(parents=True)
    (folder / "index.html").write_text("page")
    route = b"/" + root.encode() + b"/" + ACCOUNT + b"/"
    (repo / "report.md").write_bytes(b"\n".join([
        b"[page](" + route + b")",
        b'<a href="' + route + b'index.html">file</a>',
        b"." + route,
        b".." + route,
        b"../../.." + route,
        b"[local](file:///var/.." + route + b"file)",
        b'<a href="file:///var/%2e%2e' + route + b'file">file</a>',
    ]))
    # Both absolute links and both file URIs count. Only Users also counts in relative links.
    expected = increase("report.md", 0, total, linux=total if root == "home" else 0)
    git(repo, "add", root)
    assert check(repo, 1) == expected
    commit(repo)
    assert check(repo, 1, "HEAD^", "--head", "HEAD") == expected


def test_localhost_file_authority_matches_empty_authority(repo):
    trace = repo / "trace"
    trace.write_bytes(b"file://" + MAC + b"/old")
    commit(repo)
    trace.write_bytes(b"file://localhost" + MAC + b"/old")
    assert not check(repo, 0)
    trace.write_bytes(b"file://localhost" + MAC + b"/new\nfile://localhost" + LINUX)
    assert check(repo, 1) == increase("trace", 1, 2, linux=1)


@pytest.mark.parametrize("root", ["home", "Users"])
@pytest.mark.parametrize("account,leaf,changed", [
    (ACCOUNT.decode(), "測", "試"),
    ("試験", "測", "試"),
    (ACCOUNT.decode(), "𐐀", "𐐁"),
])
def test_json_unicode_leaf_changes_keep_the_count(repo, root, account, leaf, changed):
    path = repo / "trace"
    value = {"where": "/".join(("", root, account, f"report-{leaf}.txt"))}
    path.write_text(json.dumps(value))
    commit(repo)
    value["where"] = value["where"].replace(leaf, changed)
    path.write_text(json.dumps(value))
    commit(repo)
    assert not check(repo, 0, "HEAD^", "--head", "HEAD")
    path.write_text(json.dumps(value, ensure_ascii=False), encoding="utf-8")
    assert not check(repo, 0)


@pytest.mark.parametrize("style", ["native", "json", "changed"])
def test_windows_numeric_u_account(repo, style):
    native = "Q:\\Users\\" + "u123456" + r"\Documents\notes.txt"
    trace = repo / "trace"
    trace.write_text(native)
    if style == "native":
        assert check(repo, 1) == increase("trace", windows=1)
    else:
        commit(repo)
        trace.write_text(json.dumps(native if style == "json" else native + ".new"))
        assert not check(repo, 0)


def test_json_escaped_backslash_keeps_one_prefix(repo):
    prefix = "Q:\\Users\\" + ACCOUNT.decode()
    path = repo / "trace"
    path.write_text(json.dumps(prefix + r"\u0061"))
    commit(repo)
    path.write_text(json.dumps(prefix + r"\a"))
    assert not check(repo, 0)


@pytest.mark.parametrize("compression", [
    zipfile.ZIP_STORED, zipfile.ZIP_DEFLATED, zipfile.ZIP_BZIP2, zipfile.ZIP_LZMA,
])
def test_bad_zip_member_warns_and_later_member_is_checked(repo, compression):
    stream = io.BytesIO()
    with zipfile.ZipFile(stream, "w", compression) as z:
        z.writestr("broken", b"first member")
        z.writestr("readable", LINUX + b"/work")
    data = bytearray(stream.getvalue())
    # Damage the first member's data, past the four-byte ZIP LZMA prefix if present.
    start = data.index(b"broken") + len(b"broken")
    data[start + (4 if compression == zipfile.ZIP_LZMA else 0)] = 0xFF
    (repo / "partial.zip").write_bytes(data)
    warning = b'"partial.zip" not inspected in full\n'
    assert check(repo, 1) == warning + increase("partial.zip", linux=1)


WIN = b"Q:\\Users\\" + ACCOUNT
MIXED = MAC.replace(b"Users", b"uSeRS")


@pytest.mark.parametrize(("value", "expected"), [
    (MAC.lower(), 1),
    (MAC.upper(), 1),
    (MIXED + b"/Documents/report", 1),
    (b'{"location":"' + MIXED + b'/file"}', 1),
    (b"file://" + MIXED, 1),
    (b"file://localhost" + MIXED, 1),
    (b"https://example.invalid" + MIXED + b"/route", 0),
    (b"https://example.invalid/page?location=" + MIXED, 1),
    (LINUX.upper(), 0),
    (b"./docs" + LINUX + b"/readme", 0),
    (b"../" + b"home/docs/readme.md", 0),
    (b"./" + b"home/docs/readme.md", 0),
    (b"assets" + LINUX + b"/page", 0),
    (b"[log](file:///var/.." + LINUX + b"/local.log)", 1),
    (b'<a href="file:///var/..' + LINUX + b'/local.log">log</a>', 1),
    (b"file:///var/sub/.." + LINUX, 0),
    (b"file:///var/sub/%2e%2e" + LINUX, 0),
    (b"file://localhost" + LINUX, 1),
    (b"GET " + MAC.lower() + b" HTTP/1.1", 0),
    (b"https://example.invalid" + MAC.lower() + b"/profile", 0),
    (b"/" + b"users/me", 0),
    (b"../docs" + MAC.lower() + b"/readme.md", 0),
    (b"/".join([b"", b"users", str(7 * 10007).encode(), b"Documents", b"run.txt"]), 1),
    (WIN, 1),
    (WIN.replace(b"Users", b"Programs"), 0),
    (b"." + LINUX + b"/readme", 0),
    (b".." + MAC + b"/readme", 1),
    (b"[link](../.." + LINUX + b"/help)", 0),
    (b"file:///var/.." + LINUX + b"/info", 1),
    (b"file:///var/%2e%2e" + MAC + b"/info", 1),
    (b"-I" + LINUX + b"/include", 1),
    (b"cc -isystem" + MAC + b"/include", 1),
    (b"-L" + WIN + b"\\lib", 1),
    (b"relative-I" + MAC, 1),
    (b"file://" + LINUX.replace(ACCOUNT, b"runner") + b"/work/project", 0),
    (LINUX.replace(ACCOUNT, b"runner") + b"/notes", 1),
    (MAC.replace(ACCOUNT, b"username") + b"/Documents", 1),
    (MAC.replace(ACCOUNT, b"example") + b"/private", 1),
    (WIN.replace(ACCOUNT, b"u123456") + b"\\u0001\\notes", 1),
])
def test_personal_locator_policy(value, expected):
    assert count(value) == expected


def test_users_case_variants_count_once_in_both_modes(repo):
    log = repo / "log"
    log.write_bytes(MIXED + b"/Data\n" + MAC.lower() + b"/Data")
    assert check(repo, 1) == increase("log", 0, 2)
    commit(repo)
    assert check(repo, 1, "HEAD^", "--head", "HEAD") == increase("log", 0, 2)
    log.write_bytes(MAC.upper() + b"/Data\n" + MAC + b"/data")
    assert not check(repo, 0)


@pytest.mark.parametrize("root", [b"Users", b"USERS", b"users", b"uSeRs"])
@pytest.mark.parametrize("sep", [b"/", b"\\", b"\\\\"])
def test_drive_selects_windows_once(root, sep):
    path = b"q:" + sep.join([b"", root, ACCOUNT, b"trace"])
    assert count(path) == 1
    assert [m.lastgroup for m in USERS.finditer(path)] == ["Windows"]
    assert count(json.dumps(path.decode()).encode()) == 1
    assert count(quote_from_bytes(path, safe="").encode()) == 1
    assert count(path + b"\n" + MAC) == 2


def test_macos_root_spelling_decides_even_inside_web_requests():
    lower = MAC.lower()
    upper = MAC.upper()
    public = b"https://example.invalid" + lower
    assert count(b"GET " + lower + b" HTTP/1.1") == 0
    assert count(b"file://" + lower) == 1
    assert count(public + b"," + upper) == 1
    assert count(public + b'?path=' + upper.replace(b"/", b"%2F")) == 1
    assert count(b"https://example.invalid" + upper) == 1
    assert count(b" ".join([lower, MAC, MIXED, upper])) == 4


@pytest.mark.parametrize("root", [LINUX, MAC, WIN])
def test_one_prefix_per_serialized_occurrence(repo, root):
    log = repo / "log"
    prefix = root.decode() + (r"\report-" if root == WIN else "/report-")
    value = {"where": prefix + "測.txt"}
    literal = json.dumps(value, ensure_ascii=False)
    escaped = json.dumps(value)
    log.write_text(escaped + "\n" + escaped, encoding="utf-8")
    assert count(log.read_bytes()) == 2 * count(literal.encode()) == 2
    platforms = {"linux": 2 if root == LINUX else 0, "windows": 2 if root == WIN else 0}
    assert check(repo, 1) == increase("log", 0, 2, **platforms)
    log.write_text(literal, encoding="utf-8")
    commit(repo)
    log.write_text(escaped, encoding="utf-8")
    commit(repo)
    assert count(log.read_bytes()) == count(literal.encode()) == 1
    assert not check(repo, 0, "HEAD^", "--head", "HEAD")
    log.write_text(literal, encoding="utf-8")
    assert not check(repo, 0)
    log.write_text(literal + "\n" + escaped, encoding="utf-8")
    assert check(repo, 1) == increase("log", 1, 2, **platforms)
    log.write_text(json.dumps({"where": prefix}), encoding="utf-8")
    assert not check(repo, 0)


@pytest.mark.parametrize("root", [LINUX, MAC, WIN])
def test_literal_and_escaped_unicode_count_once_in_mixed_text(root):
    prefix = root.decode() + "/report-"
    leaf = prefix + "𐐀.txt"
    serialized = json.dumps(leaf).encode()
    literal = leaf.encode()
    assert count(serialized) == count(literal) == 1
    native = b"Q:\\Users\\" + b"u123456" + b"\\u0001\\notes"
    assert count(native) == count(json.dumps(native.decode()).encode()) == 1
    assert count(native + b"\n" + serialized) == 2


@pytest.mark.parametrize("quote,root", [(b'"', LINUX), (b"'", MAC), (b'"', WIN)])
def test_quoted_locator_leaf_after_space_is_neutral(repo, quote, root):
    log = repo / "log"
    directory = root + b"/Project Files/"
    log.write_bytes(quote + directory + b"old.txt" + quote)
    commit(repo)
    log.write_bytes(quote + directory + b"new.txt" + quote)
    assert not check(repo, 0)


def test_partial_zip_counts_readable_members_together(repo):
    path = repo / "partial.zip"
    nested = gzip.compress(MAC)
    path.write_bytes(archive(nested=nested, log=MAC + b"/old"))
    commit(repo)
    warning = b'"partial.zip" not inspected in full\n'
    path.write_bytes(archive(nested=nested, log=MAC + b"/old", extra=b"clean"))
    assert check(repo, 0) == warning
    path.write_bytes(archive(nested=nested, log=MAC + b"/new", extra=LINUX))
    expected = warning + increase("partial.zip", 1, 2, linux=1)
    assert check(repo, 1) == expected
    commit(repo)
    assert check(repo, 1, "HEAD^", "--head", "HEAD") == expected


@pytest.mark.parametrize("authority", [b"file:", b"file://", b"file://localhost"])
def test_local_uri_prefix_boundaries(authority):
    assert count(LINUX) == 1
    assert count(authority + LINUX) == 1
    assert count(authority + b"/var/%2e%2e" + LINUX) == 1
    assert count(authority + b"/var/sub/.." + LINUX) == 0
    assert count(authority + MIXED) == 1
    assert count(authority + MAC) == 1


def test_native_windows_separator_after_a_quoted_space_is_literal():
    native = WIN + rb"\Project Files\u123456\log"
    quoted = b'"' + native + b'"'
    assert count(quoted) == count(json.dumps(native.decode()).encode()) == 1


def test_incomplete_member_does_not_create_a_false_addition_when_readable(repo):
    path = repo / "partial.zip"
    path.write_bytes(archive(old=gzip.compress(MAC), good=LINUX))
    commit(repo)
    path.write_bytes(archive(old=MAC, good=LINUX, new=MAC))
    warning = b'"partial.zip" not inspected in full\n'
    assert check(repo, 1) == warning + increase("partial.zip", 1, 2, linux=1)


def encoded_locator(root):
    item = quote_from_bytes(root + b"/one", safe="")
    return json.dumps({"locator": item}).replace("%", r"\u0025").encode()


SEARCH = b"PYTHONPATH=/opt/lib:" + MAC + b"/one"
RUNNER_TOOL = LINUX.replace(ACCOUNT, b"runner") + b"/.local/bin"
BUILD_HEADER = (MAC.replace(ACCOUNT, b"runner") +
                b"/miniforge3/conda-bld/rdkit-meta_123/work/Code/GraphMol/PeriodicTable.h")


@pytest.mark.parametrize(("value", "expected"), [
    (SEARCH, increase("log")),
    (SEARCH + b":/opt/src:" + MAC + b"/two", increase("log", 0, 2)),
    (WIN + b"\\one", increase("log", windows=1)),
    (encoded_locator(LINUX), increase("log", linux=1)),
    (encoded_locator(MAC), increase("log")),
    (encoded_locator(WIN), increase("log", windows=1)),
    (b"-I" + MIXED + b"/include", increase("log")),
    (b"Runner Image Provisioner\nHosted Compute Agent\nAdded " + RUNNER_TOOL
     + b" to the path\n", b""),
    (b"Violation occurred on line 93 in file " + BUILD_HEADER, b""),
    (RUNNER_TOOL, increase("log", linux=1)),
    (BUILD_HEADER, increase("log")),
    (b"Runner Image Provisioner\\nHosted Compute Agent\\nAdded " + RUNNER_TOOL
     + b" to the path\\n" + LINUX + b"/notes", increase("log", linux=1)),
    (b"Violation occurred on line 93 in file " + BUILD_HEADER + b"\n" + MAC + b"/notes",
     increase("log")),
])
def test_reviewer_cases_in_both_git_modes(repo, value, expected):
    (repo / "log").write_bytes(value)
    assert check(repo, int(bool(expected))) == expected
    commit(repo)
    assert check(repo, int(bool(expected)), "HEAD^", "--head", "HEAD") == expected


@pytest.mark.parametrize(("before", "after"), [
    (b"-I" + MAC, MAC),
    (SEARCH, b"-I" + MAC + b"/one"),
    (MAC + b"/old", MAC + b"/new"),
])
def test_equal_prefix_count_is_neutral(repo, before, after):
    path = repo / "log"
    path.write_bytes(before)
    commit(repo)
    path.write_bytes(after)
    assert not check(repo, 0)


def test_one_decoding_pass_also_applies_to_compressed_members(repo):
    (repo / "log.gz").write_bytes(gzip.compress(SEARCH))
    (repo / "log.zip").write_bytes(archive(note=encoded_locator(LINUX)))
    assert sorted(check(repo, 1).splitlines(True)) == [
        increase("log.gz"), increase("log.zip", linux=1)
    ]


@pytest.mark.parametrize("root", [LINUX, MAC, WIN.replace(b"Users", b"uSeRs")])
def test_json_percent_is_one_escape_and_spelling_is_neutral(repo, root):
    escaped = encoded_locator(root)
    plain = escaped.replace(rb"\u0025", b"%")
    assert count(escaped + b"\n" + plain) == 2
    assert count(escaped.replace(rb"\u0025", rb"\u002525")) == 0
    assert count(escaped.replace(rb"\u0025", rb"\\u0025")) == 0
    path = repo / "log"
    path.write_bytes(escaped)
    commit(repo)
    path.write_bytes(plain)
    assert not check(repo, 0)
    commit(repo)
    assert not check(repo, 0, "HEAD^", "--head", "HEAD")


@pytest.mark.parametrize("root", [LINUX, MAC, WIN])
@pytest.mark.parametrize("reverse", [False, True])
def test_equivalent_command_quotes_and_leaf_changes(repo, root, reverse):
    sep = "\\" if root == WIN else "/"
    item = sep.join([root.decode(), "one project", "note.txt"])
    a = json.dumps({"cmd": 'cat "' + item + '"'})
    b = a.replace(r'\"', r'\u0022')
    assert json.loads(a) == json.loads(b)
    before, after = (b, a) if reverse else (a, b)
    path = repo / "log"
    path.write_text(before)
    commit(repo)
    path.write_text(after)
    assert not check(repo, 0)
    commit(repo)
    assert not check(repo, 0, "HEAD^", "--head", "HEAD")
    path.write_text(before.replace("note.txt", "other.txt"))
    assert not check(repo, 0)


def test_escaped_literal_backslash_keeps_the_count(repo):
    path = repo / "log"
    value = 'cat "' + LINUX.decode() + '/one project/note.txt'
    path.write_text(json.dumps({"cmd": value + '"'}))
    commit(repo)
    path.write_text(json.dumps({"cmd": value + '\\' + '"'}).replace(r'\"', r'\u0022'))
    assert not check(repo, 0)


def test_help_names_counting_limits():
    help_text = subprocess.check_output([sys.executable, str(CHECK), "--help"], text=True)
    for gap in ("Same-count replacements", "nested escapes", "case-insensitive",
                "web route", "dot segments", "one pass"):
        assert gap in " ".join(help_text.split())


def test_duplicate_json_keys_preserve_the_first_prefix(repo):
    path = repo / "log"
    command = json.dumps('cat "' + LINUX.decode() + '/one project/old.txt"')
    first = '{"cmd": ' + command + ', "cmd": "unchanged"}'
    second = first.replace("old.txt", "new.txt").replace(r'\"', r'\u0022')
    assert json.loads(first) == json.loads(second)
    path.write_text(first)
    assert check(repo, 1) == increase("log", linux=1)
    commit(repo)
    path.write_text(second)
    assert not check(repo, 0)


def test_quote_spelling_is_neutral_outside_json_too(repo):
    path = repo / "log"
    raw = b'cat \\"' + LINUX + b'/one project/note.txt\\"'
    path.write_bytes(raw)
    commit(repo)
    path.write_bytes(raw.replace(rb'\"', rb'\u0022'))
    assert not check(repo, 0)
