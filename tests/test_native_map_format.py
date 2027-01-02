"""Check the historical browser probe against the two map host formats."""

import os
from shutil import which

import pytest


@pytest.fixture
def page():
    api = pytest.importorskip("playwright.sync_api")
    with api.sync_playwright() as playwright:
        chrome = os.environ.get("CHROMIUM_BIN") or which("chromium") or which("google-chrome")
        if not chrome and not os.path.isfile(playwright.chromium.executable_path):
            pytest.skip("Chromium is required for the native-map browser check")
        with playwright.chromium.launch(executable_path=chrome) as browser:
            tab = browser.new_page()
            tab.set_default_timeout(1000)
            yield tab


def test_shared_host_reports_native_format(page):
    from scripts.adhoc import check_text_map_coverage

    shared = (
        '<div id="map-host" data-index="map-preview/pathway-text-index.json"></div>'
        '<script type="module" src="map-preview/route.js"></script>'
    )
    page.route("**/*", lambda route: route.fulfill(content_type="text/html", body=shared))
    with pytest.raises(ValueError, match=r"map\.html.*corpus-map-data.*STAGE_SAVED_MAPS"):
        check_text_map_coverage.check(page, "https://fixture.invalid/pages/")


def test_native_host_returns_inline_points(page):
    from scripts.adhoc import check_text_map_coverage

    native = '<script id="corpus-map-data" type="application/json">{"points":[{"id":"P"}]}</script>'
    page.route("**/*", lambda route: route.fulfill(content_type="text/html", body=native))
    assert check_text_map_coverage.native_points(page, "https://fixture.invalid/pages/") == [
        {"id": "P"}
    ]


@pytest.mark.parametrize("statuses", [(200, 304), (304, 200), (404, 200), (200, 404)])
def test_text_marker_reports_both_document_responses(monkeypatch, capsys, statuses):
    from unittest.mock import MagicMock

    pytest.importorskip("playwright.sync_api")
    from scripts.adhoc import check_text_map_coverage as probe

    page = MagicMock()
    row = {"id": probe.GLYCOLYSIS, "url": "records/yeast.html"}
    node = page.locator.return_value
    node.locator.return_value = node
    node.evaluate_all.return_value = [row["id"]]
    node.inner_text.return_value = "1 of 1 pathways"
    page.viewport_size = {"width": 390}
    for helper in ("expect", "choose_filters", "check_bookmark", "cold_bookmark", "reset_controls"):
        monkeypatch.setattr(probe, helper, MagicMock())
    monkeypatch.setattr(probe, "native_points", lambda page, base: [row])
    responses = [MagicMock(), MagicMock()]
    for response, status in zip(responses, statuses, strict=True):
        response.__enter__.return_value.value.status = status
    page.expect_response.side_effect = responses

    base = "https://fixture.invalid/pages/"
    if 404 in statuses:
        with pytest.raises(AssertionError):
            probe.check(page, base)
        assert page.expect_response.call_count == statuses.index(404) + 1
        assert "selected record HTTP" not in capsys.readouterr().out
        return

    probe.check(page, base)
    report = f"selected record HTTP {statuses[0]}, then HTTP {statuses[1]}"
    assert report in capsys.readouterr().out
    assert page.go_back.call_count == 2
    assert page.expect_response.call_count == 2
    for call in page.expect_response.call_args_list:
        matches = call.args[0]
        response = MagicMock(url=base + row["url"], frame=page.main_frame)
        response.request.is_navigation_request.return_value = True
        assert matches(response)
        response.request.is_navigation_request.return_value = False
        assert not matches(response)
        response.request.is_navigation_request.return_value = True
        response.frame = MagicMock()
        assert not matches(response)
        response.frame = page.main_frame
        response.url = base + "records/other.html"
        assert not matches(response)


def test_shared_sequence_host_reports_native_format(page):
    from scripts.adhoc import check_sequence_map_views

    shared = (
        '<a href="sequence-map.html">Sequence map</a>'
        '<div id="map-host" data-index="map-preview/pathway-sequence-index.json"></div>'
    )
    page.route("**/*", lambda route: route.fulfill(content_type="text/html", body=shared))
    with pytest.raises(ValueError, match=r"sequence-map\.html.*seq-map-data.*STAGE_SAVED_MAPS"):
        check_sequence_map_views.check(page, "https://fixture.invalid/pages/")
