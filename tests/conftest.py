from __future__ import annotations

import os
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"

if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))


def pytest_addoption(parser):
    parser.addoption("--ci-part", choices=("early", "late", "reviews"))


def pytest_ignore_collect(collection_path, config):
    """Give every test file one runner. Leave normal pytest discovery unchanged."""
    part = config.getoption("ci_part")
    if part is None or not collection_path.is_file():
        return None

    # Balance the quality gate on the early runner and history on the review runner.
    if collection_path.name == "test_record_review_contract.py":
        owner = "reviews"
    elif collection_path.name < "test_oxalate":
        owner = "early"
    else:
        owner = "late"
    if part != owner:
        return True
    return None


@pytest.fixture
def isolated_git(monkeypatch, tmp_path):
    """Keep local ignore rules, signing and hooks out of temporary Git repositories."""
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", os.devnull)
    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path / "config"))
