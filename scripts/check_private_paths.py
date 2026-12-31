"""Check added home paths relative to a trusted Git commit (issue 1025).

Run from the repository root. With no --head, include nonignored untracked files.
Exit 1 for additions, 2 for Git errors. Uninspectable files produce warnings.
Each reader compares its own path counts with the base. An increase seen
by either reader is reported, so ambiguous paths can give false alarms.
Known gaps include the macOS Data volume, WSL and Git Bash mounts.
"""

import argparse
import gzip
import io
import json
import lzma
import os
import posixpath
import re
import subprocess
import sys
import urllib.parse
import zipfile
import zlib
from collections import Counter
from pathlib import Path

STORED = 64 * 1024 * 1024  # accommodate large plain exports
EXPANDED = 8 * 1024 * 1024  # cumulative per compressed file
READ_ERRORS = (OSError, EOFError, ValueError, RuntimeError, zipfile.BadZipFile,
               zlib.error, lzma.LZMAError)
# Find absolute profile roots first. Only the root spelling is folded. Never
# case-fold an account or filename, even on a case-insensitive volume.
USERS = r"(?ai:users)"
DRIVE_PROFILE = rf"(?P<drive>[A-Za-z]:)[\\/]+{USERS}"
ROOT = re.compile(rf"{DRIVE_PROFILE}[\\/]+|/(?P<mac>{USERS})/|/home/")
# A single native separator after the Windows root makes that locator
# literal, including a u-prefixed component. In serialized text a doubled
# backslash quotes itself and adjacent Unicode escapes can be a surrogate pair.
ESCAPE = re.compile(
    rf"""(?P<quote>["'])?{DRIVE_PROFILE}\\(?!\\)"""
    r"""(?(quote)[^\r\n]*?(?P=quote)|[^\s"'<>,;|]*)"""
    r"|\\\\|(?:\\u[0-9a-fA-F]{4})+"
)
# Drop local file URI prefixes and remote routes. Keep query parameters
# and neighbouring table fields available for independent matching.
URI = re.compile(
    r"""(?i)\b(?:file:(?://(?:localhost)?)?(?=/)|(?:https?|ftp|s3)://[^\s<>"'?,;|#()]+)"""
)
OPTION = re.compile(r"(?<![\w-])(?:-[ILFB]|-isystem|-iquote|-idirafter|-include|-imacros|/I)$")
TOKEN = re.compile(r"""[^\s"'<>?,;:|()\[\]{}\x00]+""")
UNSUPPORTED = re.compile(r"\.(part(-?\d+)?|z\d\d|zip\.\d+|tar|tgz|bz2|xz|zst|7z|rar|pdf)$", re.I)


# Keep the fa29962a62 interpretation independent. Its token boundaries,
# exclusions and two readings of an escape are part of its comparison keys.
EARLIER_HOME = re.compile(
    r"(?:(?<![\w-])|(?<=(?i:file://localhost)))"
    r"""(?:(?P<drive>[A-Za-z]:)[\\/]+(?i:Users)[\\/]+|/(?P<root>Users|home)/)"""
    r"""(?P<account>[\w.-](?:[\w.-]|[^\x00-\x7f\s])*)"""
    r"""(?(drive)(?:[\\/][^\s"'<>,;:()\[\]{}]*)?|(?:/[^\s"'<>\\?,;:()\[\]{}]*)?)"""
)
EARLIER_EXAMPLES = {"user", "username", "example", "your_user", "shared", "public"}
EARLIER_REMOTE = re.compile(rb"""(?i)\b(?:https?|ftp|s3)://[^\s<>"'?,;|#()]+""")
EARLIER_ESCAPE = re.compile(rb"\\\\|(?:\\u[\da-fA-F]{4})+")


def earlier_escape(match):
    if match[0] == rb"\\":
        return match[0]
    return json.loads(b'"' + match[0] + b'"').encode("utf-8", "surrogatepass")


def earlier_matches(data):
    if b"/home/" not in data and b"users" not in data.lower():
        return
    if b"://" in data:
        data = EARLIER_REMOTE.sub(b" ", data)
    text = data.decode("utf-8", errors="surrogateescape")
    for match in root_matches(EARLIER_HOME, text):
        account = match["account"]
        if not account.strip(".") or account == "runner" or account.lower() in EARLIER_EXAMPLES:
            continue
        if match["drive"]:
            yield "Windows", re.sub(r"[\\/]+", "/", match[0])
        else:
            yield "macOS" if match["root"] == "Users" else "Linux", match[0]


# Both grammars require a separator just before the profile root. Searching
# for these positions first avoids running two anchored grammars at every
# character in a large export. Try the drive and the POSIX start separately.
ROOT_SEPARATOR = re.compile(r"[\\/](?=(?i:users)[\\/]|home/)")


def root_matches(pattern, text):
    end = 0
    for separator in ROOT_SEPARATOR.finditer(text):
        pos = separator.start()
        if pos < end:
            continue
        first = pos
        while first > end and text[first - 1] in "/\\":
            first -= 1
        match = None
        if first >= end + 2 and text[first - 1] == ":":
            match = pattern.match(text, first - 2)
        if match is None:
            match = pattern.match(text, pos)
        if match:
            end = match.end()
            yield match


def unquote(data, *, unicode_escapes=False):
    for _ in range(3):
        if b"%" not in data and b"\\/" not in data and not (unicode_escapes and b"\\u" in data):
            break
        data = urllib.parse.unquote_to_bytes(data).replace(b"\\/", b"/")
        if unicode_escapes and b"\\u" in data:
            data = EARLIER_ESCAPE.sub(earlier_escape, data)
    return data


def readings(data):
    """Return independent counters. Only the ordinary byte decoding is shared."""
    plain = unquote(data)
    earlier = Counter(earlier_matches(plain))
    if b"\\u" in plain:
        decoded = unquote(data, unicode_escapes=True)
        if decoded != plain:
            earlier |= Counter(earlier_matches(decoded))
    return earlier, Counter(current_matches(plain))


def decode_escape(match):
    if match["drive"] or match[0] == r"\\":
        return match[0]
    return json.loads('"' + match[0] + '"')


def locator_start(text, start):
    """Return the start of an absolute argument or None for a relative reference."""
    if not start:
        return start
    before = text[max(0, start - 32):start]
    option = OPTION.search(before)
    if option:
        return start - len(option[0])
    previous = text[start - 1]
    if previous == ".":
        # A parent step inside an absolute locator can lead back to the root.
        # A dot-relative documentation reference has no absolute origin.
        pos = start
        while pos and text[pos - 1] not in " \t\r\n\"'<>=(,;":
            pos -= 1
        prefix = text[pos:start]
        if posixpath.normpath(prefix) == "/":
            return pos
        return None
    if previous.isalnum() or previous in "_-":
        return None
    return start


def paths(data):
    """Yield one (platform, canonical locator) per personal path occurrence.

    A local locator needs an absolute profile root and an account. Linux
    uses lowercase home. macOS and drive-qualified Windows use Users in any
    case. Preserve the spelling of the account and every following component.
    Only the runner work tree and the username/repo example are exempt.

    Count file URIs, absolute link destinations, attached compiler arguments
    and query values. Ignore remote routes and relative references. Quotes
    delimit paths with spaces. A serialization change alone adds nothing.
    """
    yield from current_matches(unquote(data))


def current_matches(data):
    if b"\\u" not in data and b"/home/" not in data and b"users" not in data.lower():
        return
    text = data.decode("utf-8", errors="surrogateescape")
    if r"\u" in text:
        text = ESCAPE.sub(decode_escape, text)
    if ":/" in text:
        text = URI.sub("", text)
    for root in root_matches(ROOT, text):
        start = locator_start(text, root.start())
        if start is None:
            continue
        token = TOKEN.match(text, root.end())
        if not token:
            continue
        tail = token[0]
        quote = text[start - 1] if start else ""
        if quote in ('"', "'"):
            end = text.find(quote, root.end())
            if end >= 0 and "\n" not in text[root.end():end]:
                tail = text[root.end():end].partition("?")[0]
        if root["drive"]:
            platform = "Windows"
            base = root["drive"] + "/Users/"
            tail = re.sub(r"[\\/]+", "/", tail)
        elif root["mac"]:
            platform, base = "macOS", "/Users/"
        else:
            platform, base = "Linux", "/home/"
        account, _, rest = tail.partition("/")
        if not account.strip(".") or not (account[0].isalnum() or account[0] in "_.-"):
            continue
        first = rest.partition("/")[0]
        if (account, first) in {("runner", "work"), ("username", "repo")}:
            continue
        yield platform, base + tail


def kind(name, data):
    if UNSUPPORTED.search(name) or data[257:262] == b"ustar":
        return "unknown"
    if data.startswith(b"\x1f\x8b") or name.lower().endswith(".gz"):
        return "gzip"
    if data.startswith((b"PK\x03\x04", b"PK\x05\x06")) or name.lower().endswith(".zip"):
        return "zip"
    return "unknown" if b"\0" in data else "text"


def inspect(name, data):
    """Return counters per readable part. None marks an unknown file or member."""
    if data is None or len(data) > STORED:
        return None, True
    format_ = kind(name, data)
    try:
        if format_ == "text":
            return {None: readings(data)}, False
        if format_ == "gzip":
            with gzip.GzipFile(fileobj=io.BytesIO(data)) as stream:
                body = stream.read(EXPANDED + 1)
            if len(body) <= EXPANDED and kind("", body) == "text":
                return {None: readings(body)}, False
        if format_ == "zip":
            remaining = EXPANDED
            with zipfile.ZipFile(io.BytesIO(data)) as archive:
                metadata = readings(archive.comment)
                parts = {None: metadata}
                occurrences = Counter()
                for member in archive.infolist():
                    for field in (member.filename.encode(), member.comment):
                        for total, extra in zip(metadata, readings(field), strict=True):
                            total.update(extra)
                    # Names can repeat. A damaged or nested member makes only
                    # its own earlier contents unknown, not those of its peers.
                    key = (member.filename, occurrences[member.filename])
                    occurrences[member.filename] += 1
                    parts[key] = None
                    if member.file_size > remaining or member.flag_bits & 1:
                        continue
                    remaining -= member.file_size
                    try:
                        body = archive.read(member)
                    except READ_ERRORS:
                        continue
                    if kind(member.filename, body) == "text":
                        parts[key] = readings(body)
            return parts, None in parts.values()
    except READ_ERRORS:
        pass
    return None, True


def git(*args):
    return subprocess.check_output(["git", *args], stderr=subprocess.DEVNULL)


def revision(ref):
    return git("rev-parse", "--verify", "--end-of-options", ref + "^{commit}").strip()


def changes(base, head):
    refs = [revision(base)] + ([revision(head)] if head is not None else [])
    raw = git("diff", "--raw", "-z", "--no-abbrev", "--find-renames",
              "--diff-filter=AMTR", *refs, "--")
    entries = iter(raw.split(b"\0")[:-1])
    for line in entries:
        _, _, old, new, status = line.split()
        source = os.fsdecode(next(entries))
        name = os.fsdecode(next(entries)) if status.startswith(b"R") else source
        if status != b"R100":
            yield name, source, None if status == b"A" else old, new if head is not None else None
    if head is None:
        for name in git("ls-files", "-z", "--others", "--exclude-standard").split(b"\0")[:-1]:
            yield os.fsdecode(name), "", None, None


def blob(process, oid):
    # Ask for size before requesting contents, using one Git process for large diffs.
    for command in (b"info ", b"contents "):
        process.stdin.write(command + oid + b"\n")
        process.stdin.flush()
        header = process.stdout.readline().split()
        if len(header) != 3:
            raise ValueError
        if header[1] != b"blob" or int(header[2]) > STORED:
            return None
    body = process.stdout.read(int(header[2]))
    if process.stdout.read(1) != b"\n":
        raise OSError
    return body


def working_file(name):
    path = Path(name)
    try:
        if path.is_symlink():
            return os.fsencode(os.readlink(path))
        if path.is_file() and path.stat().st_size <= STORED:
            with path.open("rb") as f:
                return f.read(STORED + 1)
    except OSError:
        pass
    return None


QUOTES = re.compile(rb"\\\\|\\u0022")


def only_quote_spelling_changed(before, after):
    """Prove that only the spelling of JSON quote delimiters changed (#1111)."""
    if not before or not after or (b"\\u0022" not in before and b"\\u0022" not in after):
        return False

    def canonical(data):
        # Skip doubled backslashes. A literal backslash followed by u0022
        # must not turn into a quote. Compare bytes to keep duplicate keys.
        return QUOTES.sub(lambda m: m[0] if m[0] == rb"\\" else rb'\"', data)

    if canonical(before) != canonical(after):
        return False
    try:
        json.loads(before)
        json.loads(after)
    except (ValueError, RecursionError):
        return False
    return True


def additions(before, after, original, updated):
    """Subtract within each reader first. Neither reader can mask the other."""
    earlier, current = Counter(), Counter()
    for part, readings_after in after.items():
        readings_before = before.get(part, (Counter(), Counter()))
        if readings_after is None or readings_before is None:
            continue
        for totals, new, old in zip(
            (earlier, current), readings_after, readings_before, strict=True
        ):
            for (platform, _), count in (new - old).items():
                totals[platform] += count
    if current and only_quote_spelling_changed(original, updated):
        return earlier
    # Report the larger increase per platform, not the sum of overlapping readings.
    return earlier | current


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", required=True)
    parser.add_argument("--head")
    args = parser.parse_args()
    failed = False
    if git("rev-parse", "--show-prefix").strip():
        raise ValueError
    with subprocess.Popen(["git", "cat-file", "--batch-command"], stdin=subprocess.PIPE,
                          stdout=subprocess.PIPE, stderr=subprocess.DEVNULL) as process:
        for name, source, old, new in changes(args.base, args.head):
            data = working_file(name) if new is None else blob(process, new)
            after, skipped = inspect(name, data)
            original = blob(process, old) if old else None
            before, incomplete = inspect(source, original) if old else ({}, False)
            label = json.dumps(name)
            if skipped or incomplete:
                print(label, "not inspected")
            if before is None or after is None:
                continue
            counts = additions(before, after, original, data)
            if counts:
                print(label, *(f"{key}={value}" for key, value in sorted(counts.items())))
                failed = True
    return int(failed)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, subprocess.CalledProcessError):
        print("Check the base, head, Git version and repository root.", file=sys.stderr)
        sys.exit(2)
