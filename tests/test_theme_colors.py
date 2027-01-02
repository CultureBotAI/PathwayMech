"""Exercise the maintained stylesheet in a browser, including the sequence plot legend."""

import json
import os
import re
import shutil
import subprocess
from types import SimpleNamespace

import pytest

from pathwaymech import cli


def luminance(css_color):
    channels = [int(part) / 255 for part in re.findall(r"\d+", css_color)]
    linear = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return sum(c * weight for c, weight in zip(linear, (0.2126, 0.7152, 0.0722), strict=True))


def browser_results(tmp_path, system, page, probe, route="sequence-map.html"):
    chrome = (os.environ.get("CHROMIUM_BIN") or shutil.which("chrome-headless-shell")
              or shutil.which("chromium") or shutil.which("google-chrome"))
    if not chrome:
        pytest.skip("Install Chromium or set CHROMIUM_BIN for computed color checks")

    source = tmp_path / route
    source.write_text(page.replace("</body>", probe + "</body>"))
    shutil.copyfile(cli.ROOT / "pages/style.css", tmp_path / "style.css")
    (tmp_path / "assets").mkdir(exist_ok=True)
    shutil.copyfile(cli.ROOT / "src/pathwaymech/assets/theme.js", tmp_path / "assets/theme.js")
    args = [chrome, "--headless", "--disable-gpu", "--no-first-run",
            "--disable-background-networking", f"--user-data-dir={tmp_path / 'profile'}"]
    if os.environ.get("CI"):
        # GitHub's Linux runners deny Chromium its sandbox; the page is this test's own file.
        args.append("--no-sandbox")
    # Blink defines PreferredColorScheme as dark=0, light=1.
    args.append(f"--blink-settings=preferredColorScheme={0 if system == 'dark' else 1}")
    result = subprocess.run([*args, "--dump-dom", source.as_uri()],
                            capture_output=True, text=True, timeout=45)
    assert result.returncode == 0, result.stderr
    rendered = re.search(r'<output id="colors">([^<]+)</output>', result.stdout)
    assert rendered, "The browser did not report the rendered colors"
    return json.loads(rendered.group(1))


@pytest.mark.parametrize("system", ["light", "dark"])
def test_manual_theme_controls_rendered_map_colors(tmp_path, monkeypatch, system):
    monkeypatch.setattr(cli, "_load_or_fallback_sequence_map", lambda records, root: {
        "pathways": [{"id": "one", "x": 0, "y": 0, "pathway_type": "example"}],
    })
    record = SimpleNamespace(id="A", label="A", participants=[{"id": "B", "category": "protein"}],
                             mechanistic_edges=[{"subject": "A", "predicate": "precedes",
                                                 "object": "B"}])
    graph = cli.graph_html(record, {}, {})
    page = cli._sequence_map_page([]).replace(
        "</head>", '<link rel="stylesheet" href="pathway-network.css"></head>')
    page = page.replace("</main>", graph + "</main>")
    shutil.copyfile(cli.ROOT / "src/pathwaymech/assets/pathway-network.css",
                    tmp_path / "pathway-network.css")
    probe = """<output id="colors"></output><script>
    document.addEventListener('DOMContentLoaded', () => {
      const style = selector => getComputedStyle(document.querySelector(selector));
      const osDark = matchMedia('(prefers-color-scheme: dark)').matches;
      const results = {system: osDark ? 'dark' : 'light'};
      for (let i = 0; i < 2; i++) {
        document.getElementById('theme-toggle').click();
        results[document.documentElement.dataset.theme] = {
          page: style('body').backgroundColor,
          panel: style('.facet-sidebar').backgroundColor,
          text: style('body').color,
          link: style('header a').color,
          legend: style('.legend-label').color,
          graph: style('.pathway-network').backgroundColor,
          graphText: style('.pathway-network').color,
          node: style('.graph-node[data-kind="protein"] .graph-node-shape').fill,
          nodeText: style('.graph-node text').fill
        };
      }
      document.getElementById('colors').textContent = JSON.stringify(results);
    });
    </script>"""
    colors = browser_results(tmp_path, system, page, probe)
    assert colors.pop("system") == system
    assert set(colors) == {"dark", "light"}
    for manual, sample in colors.items():
        for surface in ("page", "panel", "graph", "node"):
            assert (luminance(sample[surface]) > 0.5) == (manual == "light"), surface
        for ink, surface in (("text", "page"), ("link", "page"), ("legend", "panel"),
                             ("graphText", "graph"), ("nodeText", "node")):
            low, high = sorted((luminance(sample[ink]), luminance(sample[surface])))
            assert (high + 0.05) / (low + 0.05) >= 4.5


@pytest.mark.parametrize("route", ["index.html", "browse.html", "map.html", "sequence-map.html"])
@pytest.mark.parametrize("system", ["light", "dark"])
def test_first_click_reverses_system_theme_before_saving_a_choice(tmp_path, system, route):
    page = cli.render_site([], root=tmp_path)[route]
    probe = """<output id="colors"></output><script>
    document.addEventListener('DOMContentLoaded', () => {
      const state = () => ({
        choice: document.documentElement.getAttribute('data-theme'),
        saved: localStorage.getItem('mech-theme'),
        background: getComputedStyle(document.body).backgroundColor
      });
      const before = state();
      const button = document.getElementById('theme-toggle');
      button.click();
      const first = state();
      button.click();
      document.getElementById('colors').textContent = JSON.stringify([before, first, state()]);
    });
    </script>"""
    before, first, second = browser_results(tmp_path, system, page, probe, route)
    opposite = "light" if system == "dark" else "dark"
    assert before["choice"] is None and before["saved"] is None
    assert first["choice"] == first["saved"] == opposite
    assert second["choice"] == second["saved"] == system
    for state, scheme in ((before, system), (first, opposite), (second, system)):
        assert (luminance(state["background"]) > 0.5) == (scheme == "light")
