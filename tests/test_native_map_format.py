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


@pytest.mark.parametrize("status", [200, 304, 404])
def test_marker_reports_the_observed_document_status(status, capsys):
    from unittest.mock import MagicMock

    from scripts.adhoc import check_text_map_coverage as coverage

    page = MagicMock()
    point = {"id": coverage.GLYCOLYSIS, "url": "records/yeast.html"}
    page.locator.return_value.locator.return_value = page.locator.return_value
    page.locator.return_value.evaluate.return_value = [point]
    page.locator.return_value.evaluate_all.return_value = [point["id"]]
    page.locator.return_value.inner_text.return_value = f"1 of 1 pathways {point['id']}"
    response = page.expect_response.return_value.__enter__.return_value.value
    response.status = status
    if status == 404:
        with pytest.raises(AssertionError):
            coverage.check(page, "https://fixture.invalid/pages/")
        return

    coverage.check(page, "https://fixture.invalid/pages/")
    assert f"selected record HTTP {status}" in capsys.readouterr().out
    matches = page.expect_response.call_args.args[0]
    response.url = "https://fixture.invalid/pages/records/yeast.html"
    response.frame = page.main_frame
    response.request.is_navigation_request.return_value = True
    assert matches(response)
    response.request.is_navigation_request.return_value = False
    assert not matches(response)
