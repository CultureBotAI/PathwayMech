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
