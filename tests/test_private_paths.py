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

from scripts.check_private_paths import paths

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
    assert b"macOS=1" in check(repo, 1)
    path.unlink()
    (repo / "checks with spaces").write_bytes(LINUX + b"/db")
    assert b"checks with spaces" in check(repo, 1)
    git(repo, "add", "-A")
    assert b"Linux=1" in check(repo, 1)


def test_explicit_commits_and_per_path_counts(repo):
    receipt = repo / "receipt"
    receipt.write_bytes(b"\n".join([MAC + b"/old"] * 2 + [LINUX + b"/x"]))
    commit(repo)
    receipt.write_bytes(b"clean")
    output = check(repo, 1, "HEAD^", "--head", "HEAD")
    assert b"receipt" in output and b"macOS=1" in output and b"Linux=1" in output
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
    assert b"macOS=3" in out and b"Linux=2" in out


def test_public_links_ci_and_examples(repo):
    # The CI transcripts and web links use these shapes.
    (repo / "notes").write_bytes(
        b"file:///home/runner/work/project\n/Users/runner/work/project\n"
        b"/home/<account>/doc /Users/username/repo <home>/work\n"
        b"https://example.invalid" + LINUX + b"/page\n"
        b"https%3A%2F%2Fexample.invalid%2FUsers%2F" + ACCOUNT + b"/repo"
    )
    assert not check(repo, 0)


def test_compressed_deltas_and_zip_names(repo):
    path = repo / "evidence.zip"
    path.write_bytes(archive(log=MAC + b"/old"))
    commit(repo)
    path.write_bytes(archive(log=MAC + b"/old", extra=b"clean"))
    assert not check(repo, 0)
    path.write_bytes(archive(log=MAC + b"/old", **{LINUX.decode() + "/file": MAC}))
    (repo / "trace.gz").write_bytes(gzip.compress(LINUX))
    out = check(repo, 1)
    assert b"evidence.zip" in out and b"trace.gz" in out
    assert out.count(b"Linux=1") == 2 and out.count(b"macOS=1") == 1


def test_unreadable_inputs_warn_and_other_members_still_count(repo):
    (repo / "partial.zip.part-001").write_bytes(b"PK")
    (repo / "other.xz").write_bytes(b"invalid")
    (repo / "broken.gz").write_bytes(b"invalid")
    (repo / "large.gz").write_bytes(gzip.compress(b"x" * (8 * 1024 * 1024 + 1)))
    (repo / "nested.zip").write_bytes(archive(log=gzip.compress(MAC)))
    assert check(repo, 0).count(b"not inspected") == 5
    (repo / "nested.zip").write_bytes(archive(log=gzip.compress(MAC), plain=LINUX))
    out = check(repo, 1)
    assert out.count(b"not inspected") == 5 and b"Linux=1" in out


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
    assert b"macOS=1" in check(repo, 1)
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
    assert b"Linux=1" in check(repo, 1)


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
        "csv": b'"fields.csv" Linux=1 macOS=1\n',
        "quoted": b'"fields.csv" macOS=1\n',
        "query": b'"fields.csv" macOS=1\n',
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
    expected = b"" if style == "ordinary" else b'"trace" Windows=1\n'
    assert check(repo, int(bool(expected)), "HEAD^", "--head", "HEAD") == expected


def test_windows_serialization_change_is_not_a_new_locator(repo):
    value = b"Q:/Users/" + ACCOUNT + b"/old"
    path = repo / "trace"
    path.write_bytes(value)
    commit(repo)
    path.write_bytes(value.replace(b"/", b"\\\\"))
    assert not check(repo, 0)
    path.write_bytes(value.replace(b"/", b"\\").replace(b"old", b"new"))
    assert check(repo, 1) == b'"trace" Windows=1\n'


def test_site_link_and_adjacent_locators_all_count(repo):
    folder = repo / "home" / ACCOUNT.decode()
    folder.mkdir(parents=True)
    (folder / "help").write_text("page")
    commit(repo)
    (repo / "links").write_bytes(
        b'<a href="' + LINUX + b'/help?locator=' + MAC + b'/db">help</a>\n'
        b'<img src="file://' + LINUX + b'/avatar">'
    )
    assert check(repo, 1) == b'"links" Linux=2 macOS=1\n'


@pytest.mark.parametrize("prefix,platform", [
    (b"/Users/", b"macOS"), (b"/home/", b"Linux"), (b"Q:\\Users\\", b"Windows"),
])
def test_unicode_profile_and_malformed_neighbor(repo, prefix, platform):
    login = "試験".encode()
    (repo / "trace").write_bytes(b"\xff\n" + prefix + login + b"/work\n\x80")
    commit(repo)
    expected = b'"trace" ' + platform + b"=1\n"
    assert check(repo, 1, "HEAD^", "--head", "HEAD") == expected


def test_distinct_unicode_account_tails_are_not_collapsed(repo):
    trace = repo / "trace"
    prefix = b"/home/" + ACCOUNT
    trace.write_bytes(prefix + "試験".encode() + b"/work")
    commit(repo)
    trace.write_bytes(prefix + "試作".encode() + b"/work")
    assert check(repo, 1) == b'"trace" Linux=1\n'
    trace.write_bytes(b"unrelated \xff bytes")
    assert not check(repo, 0)


@pytest.mark.parametrize("root,platform", [("home", b"Linux"), ("Users", b"macOS")])
def test_local_links_are_independent_of_site_files(repo, root, platform):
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
    # The current reader excludes the three relative references. The earlier
    # reader reports them, so the conservative gate retains all seven.
    assert len(list(paths((repo / "report.md").read_bytes()))) == 4
    expected = b'"report.md" ' + platform + b"=7\n"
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
    assert check(repo, 1) == b'"trace" Linux=1 macOS=1\n'


@pytest.mark.parametrize("root,platform", [("home", b"Linux"), ("Users", b"macOS")])
@pytest.mark.parametrize("account,leaf,changed", [
    (ACCOUNT.decode(), "測", "試"),
    ("試験", "測", "試"),
    (ACCOUNT.decode(), "𐐀", "𐐁"),
])
def test_json_unicode_escapes_compare_complete_paths(repo, root, platform, account, leaf, changed):
    path = repo / "trace"
    value = {"where": "/".join(("", root, account, f"report-{leaf}.txt"))}
    path.write_text(json.dumps(value))
    commit(repo)
    value["where"] = value["where"].replace(leaf, changed)
    path.write_text(json.dumps(value))
    commit(repo)
    assert check(repo, 1, "HEAD^", "--head", "HEAD") == b'"trace" ' + platform + b"=1\n"
    path.write_text(json.dumps(value, ensure_ascii=False), encoding="utf-8")
    assert not check(repo, 0)


@pytest.mark.parametrize("style", ["native", "json", "changed"])
def test_windows_numeric_u_account(repo, style):
    native = "Q:\\Users\\" + "u123456" + r"\Documents\notes.txt"
    trace = repo / "trace"
    trace.write_text(native)
    if style == "native":
        assert check(repo, 1) == b'"trace" Windows=1\n'
    else:
        commit(repo)
        trace.write_text(json.dumps(native if style == "json" else native + ".new"))
        expected = b"" if style == "json" else b'"trace" Windows=1\n'
        assert check(repo, int(bool(expected))) == expected


def test_json_escaped_backslash_is_not_a_unicode_escape(repo):
    prefix = "Q:\\Users\\" + ACCOUNT.decode()
    path = repo / "trace"
    path.write_text(json.dumps(prefix + r"\u0061"))
    commit(repo)
    path.write_text(json.dumps(prefix + r"\a"))
    assert check(repo, 1) == b'"trace" Windows=1\n'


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
    assert check(repo, 1) == b'"partial.zip" not inspected\n"partial.zip" Linux=1\n'


WIN = b"Q:\\Users\\" + ACCOUNT
MIXED = MAC.replace(b"Users", b"uSeRS")


@pytest.mark.parametrize(("value", "platform"), [
    (MAC.lower(), "macOS"),
    (MAC.upper(), "macOS"),
    (MIXED + b"/Documents/report", "macOS"),
    (b'{"location":"' + MIXED + b'/file"}', "macOS"),
    (b"file://" + MIXED, "macOS"),
    (b"file://localhost" + MIXED, "macOS"),
    (b"https://example.invalid" + MIXED + b"/route", None),
    (b"https://example.invalid/page?location=" + MIXED, "macOS"),
    (LINUX.upper(), None),
    (b"./docs" + LINUX + b"/readme", None),
    (b"." + LINUX + b"/readme", None),
    (b".." + MAC + b"/readme", None),
    (b"[link](../.." + LINUX + b"/help)", None),
    (b"file:///var/.." + LINUX + b"/info", "Linux"),
    (b"file:///var/%2e%2e" + MAC + b"/info", "macOS"),
    (b"-I" + LINUX + b"/include", "Linux"),
    (b"cc -isystem" + MAC + b"/include", "macOS"),
    (b"-L" + WIN + b"\\lib", "Windows"),
    (b"relative-I" + MAC, None),
    (b"file://" + LINUX.replace(ACCOUNT, b"runner") + b"/work/project", None),
    (LINUX.replace(ACCOUNT, b"runner") + b"/notes", "Linux"),
    (MAC.replace(ACCOUNT, b"username") + b"/Documents", "macOS"),
    (MAC.replace(ACCOUNT, b"example") + b"/private", "macOS"),
    (WIN.replace(ACCOUNT, b"u123456") + b"\\u0001\\notes", "Windows"),
])
def test_personal_locator_policy(value, platform):
    assert [kind for kind, _ in paths(value)] == ([] if platform is None else [platform])


def test_case_changes_are_compared_independently(repo):
    log = repo / "log"
    log.write_bytes(MIXED + b"/Data\n" + MAC.lower() + b"/Data")
    expected = b'"log" macOS=2\n'
    assert check(repo, 1) == expected
    commit(repo)
    assert check(repo, 1, "HEAD^", "--head", "HEAD") == expected
    # Only the earlier reader sees the change back to its exact root spelling.
    previous = list(paths(log.read_bytes()))
    log.write_bytes((MAC + b"/Data\n") * 2)
    assert list(paths(log.read_bytes())) == previous
    assert check(repo, 1) == expected
    log.write_bytes(MAC.upper() + b"/Data\n" + MAC + b"/data")
    assert check(repo, 1) == expected


@pytest.mark.parametrize(("root", "platform"), [(LINUX, "Linux"), (MAC, "macOS"), (WIN, "Windows")])
def test_one_key_per_serialized_occurrence(repo, root, platform):
    log = repo / "log"
    prefix = root.decode() + (r"\report-" if root == WIN else "/report-")
    value = {"where": prefix + "測.txt"}
    literal = json.dumps(value, ensure_ascii=False)
    escaped = json.dumps(value)
    one = f'"log" {platform}=1\n'.encode()
    # Keep the single-key invariant for the current reader. The earlier
    # reader sees both a truncated and a full key per escaped occurrence.
    log.write_text(escaped + "\n" + escaped, encoding="utf-8")
    assert list(paths(log.read_bytes())) == 2 * list(paths(literal.encode()))
    assert check(repo, 1) == f'"log" {platform}=4\n'.encode()
    log.write_text(literal, encoding="utf-8")
    commit(repo)
    log.write_text(escaped, encoding="utf-8")
    commit(repo)
    assert list(paths(log.read_bytes())) == list(paths(literal.encode()))
    assert check(repo, 1, "HEAD^", "--head", "HEAD") == one
    log.write_text(literal, encoding="utf-8")
    assert not check(repo, 0)
    log.write_text(literal + "\n" + escaped, encoding="utf-8")
    assert check(repo, 1) == one
    log.write_text(json.dumps({"where": prefix}), encoding="utf-8")
    assert check(repo, 1) == one


@pytest.mark.parametrize("root", [LINUX, MAC, WIN])
def test_literal_and_escaped_unicode_share_a_key_in_mixed_text(root):
    prefix = root.decode() + "/report-"
    leaf = prefix + "𐐀.txt"
    serialized = json.dumps(leaf).encode()
    literal = leaf.encode()
    assert list(paths(serialized)) == list(paths(literal))
    native = b"Q:\\Users\\" + b"u123456" + b"\\u0001\\notes"
    assert list(paths(native)) == list(paths(json.dumps(native.decode()).encode()))
    assert list(paths(native + b"\n" + serialized)) == list(paths(native)) + list(paths(literal))


@pytest.mark.parametrize("quote,root", [(b'"', LINUX), (b"'", MAC), (b'"', WIN)])
def test_quoted_locator_only_changes_after_space(repo, quote, root):
    log = repo / "log"
    directory = root + b"/Project Files/"
    log.write_bytes(quote + directory + b"old.txt" + quote)
    commit(repo)
    log.write_bytes(quote + directory + b"new.txt" + quote)
    assert check(repo, 1).count(b"=1") == 1


def test_partial_zip_compares_new_and_readable_members_independently(repo):
    path = repo / "partial.zip"
    nested = gzip.compress(MAC)
    path.write_bytes(archive(nested=nested, log=MAC + b"/old"))
    commit(repo)
    warning = b'"partial.zip" not inspected\n'
    path.write_bytes(archive(nested=nested, log=MAC + b"/old", extra=b"clean"))
    assert check(repo, 0) == warning
    path.write_bytes(archive(nested=nested, log=MAC + b"/new", extra=LINUX))
    assert check(repo, 1) == warning + b'"partial.zip" Linux=1 macOS=1\n'
    commit(repo)
    assert check(repo, 1, "HEAD^", "--head", "HEAD") == warning + b'"partial.zip" Linux=1 macOS=1\n'


@pytest.mark.parametrize("authority", [b"file:", b"file://", b"file://localhost"])
def test_local_uri_and_absolute_path_use_one_identity(authority):
    for root in (MIXED, LINUX):
        direct = list(paths(root))
        assert len(direct) == 1
        assert list(paths(authority + root)) == direct
        assert list(paths(authority + b"/var/%2e%2e" + root)) == direct
        assert not list(paths(authority + b"/var/sub/.." + root))


def test_native_windows_separator_after_a_quoted_space_is_literal():
    native = WIN + rb"\Project Files\u123456\log"
    quoted = b'"' + native + b'"'
    assert list(paths(quoted)) == list(paths(json.dumps(native.decode()).encode()))


def test_incomplete_member_does_not_create_a_false_addition_when_readable(repo):
    path = repo / "partial.zip"
    path.write_bytes(archive(old=gzip.compress(MAC), good=LINUX))
    commit(repo)
    path.write_bytes(archive(old=MAC, good=LINUX, new=MAC))
    assert check(repo, 1) == b'"partial.zip" not inspected\n"partial.zip" macOS=1\n'


def encoded_locator(root):
    item = quote_from_bytes(root + b"/one", safe="")
    return json.dumps({"locator": item}).replace("%", r"\u0025").encode()


SEARCH = b"PYTHONPATH=/opt/lib:" + MAC + b"/one"
RUNNER_TOOL = LINUX.replace(ACCOUNT, b"runner") + b"/.local/bin"
BUILD_HEADER = (MAC.replace(ACCOUNT, b"runner") +
                b"/miniforge3/conda-bld/rdkit-meta_123/work/Code/GraphMol/PeriodicTable.h")


@pytest.mark.parametrize(("value", "expected"), [
    (SEARCH, b"macOS=1"),
    (SEARCH + b":/opt/src:" + MAC + b"/two", b"macOS=2"),
    (WIN + b"\\one", b"Windows=1"),
    (encoded_locator(LINUX), b"Linux=1"),
    (encoded_locator(MAC), b"macOS=1"),
    (encoded_locator(WIN), b"Windows=1"),
    (b"-I" + MIXED + b"/include", b"macOS=1"),
    # These diagnostics may be hosted or local. Do not exempt a real account.
    (b"Runner Image Provisioner\nHosted Compute Agent\nAdded " + RUNNER_TOOL
     + b" to the path\n", b"Linux=1"),
    (b"Violation occurred on line 93 in file " + BUILD_HEADER, b"macOS=1"),
])
def test_reviewer_cases_in_both_git_modes(repo, value, expected):
    (repo / "log").write_bytes(value)
    output = b'"log" ' + expected + b"\n"
    assert check(repo, 1) == output
    commit(repo)
    assert check(repo, 1, "HEAD^", "--head", "HEAD") == output


@pytest.mark.parametrize(("before", "after"), [
    (b"-I" + MAC, MAC),  # Only the earlier reader sees an addition.
    (SEARCH, b"-I" + MAC + b"/one"),  # Only the newer reader sees an addition.
    (MAC + b"/old", MAC + b"/new"),  # Equal totals, different paths.
])
def test_compare_each_reader_before_combining_results(repo, before, after):
    path = repo / "log"
    path.write_bytes(before)
    commit(repo)
    path.write_bytes(after)
    assert check(repo, 1) == b'"log" macOS=1\n'


def test_earlier_reader_also_covers_compressed_members(repo):
    (repo / "log.gz").write_bytes(gzip.compress(SEARCH))
    (repo / "log.zip").write_bytes(archive(note=encoded_locator(LINUX)))
    assert sorted(check(repo, 1).splitlines()) == [b'"log.gz" macOS=1', b'"log.zip" Linux=1']


@pytest.mark.parametrize("root", [LINUX, MAC, WIN])
@pytest.mark.parametrize("reverse", [False, True])
def test_equivalent_command_quotes_and_real_changes(repo, root, reverse):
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
    assert b"=1" in check(repo, 1)


def test_escaped_literal_backslash_is_still_a_real_change(repo):
    path = repo / "log"
    value = 'cat "' + LINUX.decode() + '/one project/note.txt'
    path.write_text(json.dumps({"cmd": value + '"'}))
    commit(repo)
    path.write_text(json.dumps({"cmd": value + '\\' + '"'}).replace(r'\"', r'\u0022'))
    assert b"Linux=1" in check(repo, 1)


def test_help_names_uncovered_mounts():
    help_text = subprocess.check_output([sys.executable, str(CHECK), "--help"], text=True)
    for gap in ("Data volume", "WSL", "Git Bash"):
        assert gap in " ".join(help_text.split())


def test_changing_the_first_of_duplicate_json_keys_is_still_detected(repo):
    # Ordinary JSON object equality would discard the first command.
    path = repo / "log"
    command = json.dumps('cat "' + LINUX.decode() + '/one project/old.txt"')
    first = '{"cmd": ' + command + ', "cmd": "unchanged"}'
    second = first.replace("old.txt", "new.txt").replace(r'\"', r'\u0022')
    assert json.loads(first) == json.loads(second)
    path.write_text(first)
    commit(repo)
    path.write_text(second)
    assert check(repo, 1) == b'"log" Linux=1\n'


def test_quote_exception_requires_a_valid_json_document(repo):
    path = repo / "log"
    raw = b'cat \\"' + LINUX + b'/one project/note.txt\\"'
    path.write_bytes(raw)
    commit(repo)
    path.write_bytes(raw.replace(rb'\"', rb'\u0022'))
    assert check(repo, 1) == b'"log" Linux=1\n'
