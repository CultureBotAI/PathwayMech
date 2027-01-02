"""Escaped presentation of recorded metadata; never adds biological assertions."""
from __future__ import annotations

import html
import json
import re
from datetime import UTC, datetime
from pathlib import Path
from urllib.parse import quote, urlsplit

import yaml

_FORMAT = re.compile(r"(</?(?:sup|sub|i|em)>)", re.IGNORECASE)
_JSON_STRING_FIELD = re.compile(r'"([^"\\]+)"\s*:\s*("(?:[^"\\]|\\.)*")')


# Short Rhea and ChEBI release numbers occur in prose alongside longer accession numbers.
_SOURCE_TEXT_TOKEN = re.compile(
    r"\b(?:https?://|[a-z][\w.-]*:[a-z0-9_])\S*"
    # A DOI directly after its label starts between two word characters.
    r"|(?:\b|(?<=\bDOI))10\.\d{4,9}/\S*"
    r"|(?<![\w:.-])(?P<label>retrieved|released?|inspected|(?:Last-)?Modified|"
    r"PGDB|UniProt|MetaCyc|Tools|taxon|HTTP|DOI|(?:Rhea|ChEBI)(?=[0-9]{1,3}\b))(?=[0-9])",
    re.IGNORECASE,
)


def space_source_words(text: str) -> str:
    """Separate release labels from numbers outside URLs, DOIs and CURIEs."""
    return _SOURCE_TEXT_TOKEN.sub(lambda m: m[0] + " " if m["label"] else m[0], text)


# Citation tokens inside record prose. URLs come first so that a DOI inside a
# URL stays part of that URL. Matching runs on the raw text and every piece is
# escaped on the way out, so record text never becomes markup. A URL or DOI
# never contains whitespace, angle brackets, quotes, backticks or square
# brackets, so markup written around one -- `[10.1/x](https://...)`, `10.1/x`
# in backticks -- ends the token instead of joining it.
_TOKEN_CHARS = r"[^\s<>\"'`\\\[\]]"
_CITATION_TOKEN = re.compile(
    rf"(?P<url>\b(?i:https?)://{_TOKEN_CHARS}+)"
    rf"|(?P<doi>(?:\b(?i:doi)(?::\s?|=|\s))?(?<![\w./])10\.[0-9]{{4,9}}/{_TOKEN_CHARS}+)"
    r"|(?P<pmid>\b(?i:pmid)(?::\s?|\s)(?P<pmid_number>[0-9]{1,9})\b)"
    r"|(?P<pmcid>\bPMC[0-9]{4,9}\b)"
)
_CLOSERS = {")": "(", "}": "{"}


def plain_label(value: str) -> str:
    return _FORMAT.sub("", html.unescape(value))


def label_html(value: str) -> str:
    """Permit only attribute-free scientific formatting; escape everything else."""
    return "".join(part.lower() if _FORMAT.fullmatch(part) else html.escape(part)
                   for part in _FORMAT.split(html.unescape(value)))


# These exact archived source addresses returned HTTP 404 or 410 on 2027-01-02.
# Preserve the recorded text. Neighbouring accessions and supplement suffixes can resolve.
_UNAVAILABLE_SOURCE_URLS = frozenset({
    "https://biocyc.org/META/NEW-IMAGE?type=OBJECT&object=RXN-15012",
    "https://biocyc.org/META/NEW-IMAGE?type=OBJECT&object=RXN-15013",
    "https://biocyc.org/META/NEW-IMAGE?type=OBJECT&object=RXN-2462",
    "https://biocyc.org/META/NEW-IMAGE?type=OBJECT&object=RXN-2463",
    "https://biocyc.org/META/NEW-IMAGE?type=OBJECT&object=RXN-2464",
    "https://biocyc.org/META/NEW-IMAGE?type=OBJECT&object=RXN-8032",
    "https://biocyc.org/META/NEW-IMAGE?type=OBJECT&object=RXN-9983",
    "https://biocyc.org/META/NEW-IMAGE?type=OBJECT&object=WATER",
    "https://doi.org/10.1021/acscentsci.0c01285.s001",
    "https://doi.org/10.1021/bi100317m.s001",
    "https://doi.org/10.1021/bi102033a.s001",
    "https://doi.org/10.1021/ja101721e.s001",
    "https://doi.org/10.1021/ja3012963.s001",
    "https://doi.org/10.1021/ja309036q.s001",
    "https://doi.org/10.1021/ja312510m.s001",
    "https://doi.org/10.1021/jacs.5b04557.s001",
    "https://doi.org/10.1128/aem.00557-22.1",
    "https://w3id.org/biopragmatics/resources/chebi/255/chebi.ofn",
})


def available_source_url(url: str | None) -> str | None:
    """Use a verified equivalent retrieval URL or keep an unavailable source as text."""
    if url == "https://pathway.yeastgenome.org/getxml?id=META:MG+2&detail=full":
        return url.replace("MG+2", "MG%2B2")
    return None if url in _UNAVAILABLE_SOURCE_URLS else url


def _trim_token(token: str) -> str:
    """Cut a token at a closing parenthesis it never opened, then drop the
    sentence punctuation, emphasis marks and unbalanced closers that end it.

    `(see 10.1016/0005-2744(70)90044-4)` keeps the DOI's own parentheses, and
    `(https://doi.org/10.1/x)` loses the one that closes the sentence's.
    """
    depth = 0
    for index, char in enumerate(token):
        depth += {"(": 1, ")": -1}.get(char, 0)
        if depth < 0:
            token = token[:index]
            break
    while token:
        last = token[-1]
        if last in ".,;:!?*" or (last in _CLOSERS
                                 and token.count(last) > token.count(_CLOSERS[last])):
            token = token[:-1]
            continue
        break
    return token


def _web_url(value: str) -> str | None:
    """An http(s) URL with a host and no credentials, else None."""
    if any(ord(char) < 32 or ord(char) == 127 for char in value):
        return None
    try:
        parts = urlsplit(value)
        _ = parts.port  # rejects a malformed port
    except ValueError:
        return None
    if (parts.scheme.lower() in {"http", "https"} and parts.hostname
            and parts.username is None and parts.password is None):
        return value
    return None


def _token_url(kind: str, token: str, match: re.Match[str]) -> str | None:
    if kind == "url":
        return _web_url(token)
    if kind == "doi":
        doi = token[token.index("10."):]
        return "https://doi.org/" + quote(doi, safe="/") if "/" in doi else None
    if kind == "pmid":
        return f"https://pubmed.ncbi.nlm.nih.gov/{match.group('pmid_number')}/"
    return f"https://pmc.ncbi.nlm.nih.gov/articles/{token}/"


def autolink_html(value: str) -> str:
    """Escape record prose and link the PMID, PMCID, DOI and http(s) URL tokens in it.

    Only the token becomes the anchor and its visible text is unchanged, so a
    citation inside a source assertion, an edge description or a curation note
    can be followed without the sentence around it being reworded.
    """
    text = str(value)
    out: list[str] = []
    position = scan = 0
    while match := _CITATION_TOKEN.search(text, scan):
        kind = match.lastgroup if match.lastgroup != "pmid_number" else "pmid"
        token = match.group(0)
        if kind in {"url", "doi"}:
            token = _trim_token(token)
        url = _token_url(kind, token, match) if token else None
        url = available_source_url(url)
        if not url:
            scan = match.end()
            continue
        out.append(html.escape(text[position:match.start()]))
        out.append(f'<a href="{html.escape(url)}">{html.escape(token)}</a>')
        # Resume after the token, not the match: what trimming cut off may hold
        # the next citation, as in "(https://a.org/x)-(https://b.org/y)".
        position = scan = match.start() + len(token)
    out.append(html.escape(text[position:]))
    return "".join(out)


def rich_text_html(value: str) -> str:
    """label_html() for record prose: the same formatting, with citations linked."""
    return "".join(part.lower() if _FORMAT.fullmatch(part) else autolink_html(part)
                   for part in _FORMAT.split(html.unescape(value)))


GITHUB_REPO = "https://github.com/CultureBotAI/PathwayMech"
GITHUB_BLOB = f"{GITHUB_REPO}/blob/main"


def site_footer(provenance: str = "") -> str:
    dated = f'<p class="site-version">{html.escape(provenance)}</p>' if provenance else ""
    return f'''<footer class="site-footer">
    <p>Project data: <a href="{GITHUB_BLOB}/LICENSE-DATA">CC BY 4.0</a>.
    Code: <a href="{GITHUB_BLOB}/LICENSE-CODE">BSD-3-Clause</a>.
    Third-party source material keeps its own terms
    (<a href="{GITHUB_BLOB}/LICENSE">licence scope</a>).</p>{dated}
    <p>Part of the CultureBotAI Mech knowledge bases.
    <a href="https://culturebotai.github.io/mechs/">Explore all Mech projects</a></p>
  </footer>'''


def record_kind(record: object) -> str:
    if not record.mechanistic_edges and getattr(record, "gene_clusters", []):
        return "Source cluster summary; no mechanistic edges curated"
    return f"{len(record.mechanistic_edges)} mechanistic edges"


def record_metadata(record: object) -> str:
    pathway_type = getattr(record, "pathway_type", "")
    kind = html.escape(pathway_type.replace("-", " ")) if pathway_type else "Not recorded"
    taxa = []
    for taxon in getattr(record, "taxa", []):
        identifier = taxon["id"]
        content = (f'{label_html(taxon.get("label", identifier))} '
                   f'<code>{html.escape(identifier)}</code>')
        prefix, _, local = identifier.partition(":")
        if prefix == "NCBITaxon" and local.isdigit():
            content = ('<a href="https://www.ncbi.nlm.nih.gov/Taxonomy/Browser/wwwtax.cgi?id='
                       f'{local}">{content}</a>')
        taxa.append(f"<li>{content}</li>")
    organisms = f'<ul>{"".join(taxa)}</ul>' if taxa else "Not recorded"
    return (f"<dl><dt>Pathway type</dt><dd>{kind}</dd>"
            f"<dt>Organism scope</dt><dd>{organisms}</dd></dl>")


def evidence_html(reference: str, fragment: str) -> str:
    if not reference.startswith("gomodel:") or not _JSON_STRING_FIELD.search(fragment):
        return f"<blockquote>{autolink_html(fragment)}</blockquote>"
    # Some original extracts are deliberately partial JSON. Decode only complete
    # string fields and retain the exact extract; do not repair or invent facts.
    fields = []
    for key, value in _JSON_STRING_FIELD.findall(fragment):
        try:
            fields.append((key, json.loads(value)))
        except json.JSONDecodeError:
            continue
    displayed = [(key, value) for key, value in fields
                 if key in {"subject", "property", "property-label", "object", "id"}]
    facts = "".join(f"<li>{html.escape(key)}: <code>{html.escape(value)}</code></li>"
                    for key, value in displayed)
    return ('<p>GO-CAM source assertion (machine-readable model evidence, '
            'not a quotation from an experimental publication).</p>'
            f'<ul>{facts}</ul><details><summary>Exact source fragment</summary>'
            f'<pre>{html.escape(fragment)}</pre></details>')


def _as_utc(value: object) -> datetime | None:
    """A timezone-aware timestamp in UTC; None for anything else."""
    if isinstance(value, datetime):
        moment = value
    else:
        try:
            moment = datetime.fromisoformat(str(value).strip())
        except ValueError:
            return None
    return moment.astimezone(UTC) if moment.tzinfo else None


def corpus_as_of(records: list, sessions: list[list[dict]]) -> str:
    """The latest curation event or session recorded for the published records.

    Taken from the records themselves, never from the clock, so rendering
    unchanged records twice gives the same bytes and `pages/` stays checkable.
    `sessions` holds each record's matched history sessions; a session whose
    target is not a published record does not date the corpus. Empty when
    nothing carries a usable timestamp: there is then no date to claim.
    """
    moments = [_as_utc(event.get("timestamp"))
               for record in records for event in getattr(record, "curation_history", [])]
    moments += [_as_utc(item["session"].get("timestamp"))
                for matched in sessions for item in matched]
    known = [moment for moment in moments if moment is not None]
    return max(known).strftime("%Y-%m-%d %H:%M UTC") if known else ""


def load_site_history(root: Path) -> dict[str, list[dict]]:
    """Associate sessions only by their recorded target path, never by similarity."""
    result: dict[str, list[dict]] = {}
    for path in sorted((root / "history" / "records").glob("*/*.yaml")):
        item = yaml.safe_load(path.read_text())
        item = {**item, "source_path": path.relative_to(root).as_posix()}
        result.setdefault(item["target"]["path"], []).append(item)
    return result


def history_html(record: object, sessions: list[dict]) -> str:
    entries = []
    for event in getattr(record, "curation_history", []):
        details = "; ".join(str(event[key]) for key in ("curator", "action", "changes")
                            if event.get(key))
        entries.append(f'<li><time>{html.escape(str(event["timestamp"]))}</time> '
                       f'{autolink_html(details)}</li>')
    for item in sessions:
        session = item["session"]
        actors = ", ".join(actor.get("name", actor["type"])
                           for actor in session.get("actors", []))
        events = "".join(f'<li>{html.escape(event["type"])} — '
                         f'{autolink_html(event["summary"])}'
                         f'<p>{autolink_html(event.get("details", ""))}</p></li>'
                         for event in item["events"])
        source = quote(item["source_path"], safe="/")
        entries.append(f'<li><time>{html.escape(str(session["timestamp"]))}</time> '
                       f'{html.escape(actors)}<ul>{events}</ul>'
                       f'<a href="https://github.com/CultureBotAI/PathwayMech/blob/main/{source}">'
                       'Read this curation session</a></li>')
    content = (f'<ul>{"".join(entries)}</ul>' if entries else
               '<p>No curation history recorded for this pathway. '
               'This does not imply that no curation occurred.</p>')
    return ('<section aria-labelledby="history-title">'
            f'<h2 id="history-title">Curation history</h2>{content}</section>')
