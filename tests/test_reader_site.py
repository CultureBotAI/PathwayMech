"""Reader-facing website contracts."""
import re
from dataclasses import replace
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

import pathwaymech.cli as cli
from pathwaymech.cli import SITE_URL, _record_page
from pathwaymech.schema import PathwayRecord

ROOT = Path(__file__).resolve().parents[1]


def record(**changes) -> PathwayRecord:
    base = PathwayRecord(
        id="MetaCyc:PWY-TEST", label="Test pathway", description="Recorded description",
        pathway_type="cofactor-biosynthesis", taxa=[{"id": "NCBITaxon:562", "label": "E. coli"}],
        participants=[], reactions=[], mechanistic_edges=[], references=[],
    )
    return replace(base, **changes)


def between(text: str, start: str, end: str) -> str:
    """The first stretch of `text` from `start` up to the next `end`."""
    head = text.index(start)
    return text[head:text.index(end, head)]


def hrefs(fragment: str) -> list[str]:
    return [value.replace("&amp;", "&") for value in re.findall(r'href="([^"]*)"', fragment)]


def test_every_record_page_links_a_prefilled_issue_for_that_record():
    page = _record_page(record(), "data/pathways/test.yaml")
    actions = between(page, '<p class="record-actions">', "</p>")
    issue = next(link for link in hrefs(actions) if "/issues/new?" in link)
    query = parse_qs(urlsplit(issue).query)
    assert urlsplit(issue)._replace(query="").geturl() == f"{cli.GITHUB_REPO}/issues/new"
    assert query["title"] == ["Problem with MetaCyc:PWY-TEST"]
    assert query["body"] == [f"{SITE_URL}records/MetaCyc_PWY-TEST.html"]
    assert f"{cli.GITHUB_BLOB}/data/pathways/test.yaml" in hrefs(actions)
    assert f"{cli.GITHUB_REPO}/edit/main/data/pathways/test.yaml" in hrefs(actions)
