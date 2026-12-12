"""Execute the shipped browse script under a non-English casing locale."""
import re
import shutil
import subprocess
from pathlib import Path

import pytest
import yaml

from scripts.adhoc.check_record_content_browser import source_vectors


def test_source_check_discovers_nested_records(tmp_path):
    nested = tmp_path / "group"
    nested.mkdir()
    (tmp_path / "empty.yaml").mkdir()
    for folder, identifier in [(tmp_path, "example:root"), (nested, "example:nested")]:
        (folder / "record.yaml").write_text(yaml.safe_dump({
            "id": identifier, "participants": [], "references": [],
        }))
    vectors = source_vectors(tmp_path)
    assert set(vectors) == {"example:root", "example:nested"}
    assert all(state == "missing" for vector in vectors.values() for state in vector.values())


@pytest.mark.skipif(shutil.which("node") is None, reason="Node is needed to execute browser logic")
def test_shipped_search_matches_ascii_identifiers_in_any_locale(tmp_path):
    page = (Path(__file__).resolve().parents[1] / "pages/browse.html").read_text()
    scripts = re.findall(r"<script>(.*?)</script>", page, re.S)
    assert len(scripts) == 1
    script = tmp_path / "browse.js"
    script.write_text(scripts[0])
    harness = Path(__file__).with_name("browse_interaction_harness.cjs")
    result = subprocess.run(["node", str(harness), str(script)], capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
    assert "Literal locale-independent search and reset passed" in result.stdout
