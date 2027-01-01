"""Directory checks must finish before any acquisition or replay starts."""

import sys
import tempfile
from pathlib import Path

import pytest

from scripts.adhoc import fetch_oxalate_catabolism_sources_20261201 as fetch
from scripts.adhoc import replay_actinorhodin_authorities_20261116 as actinorhodin
from scripts.adhoc import replay_oxalate_catabolism_authorities_20261201 as oxalate


class ReachedWork(Exception):
    """The command accepted its directory and is ready to do work."""


def stop_before_work(*args, **kwargs):
    raise ReachedWork


@pytest.mark.parametrize(
    ("command", "flags", "expected_error"),
    [
        (actinorhodin, ["--cache-dir", ".", "--scratch-dir"], "system temporary directory"),
        (
            oxalate,
            ["--oak-dir", ".", "--cache-dir", ".", "--scratch-dir"],
            "system temporary directory",
        ),
        (fetch, ["--out-dir"], "existing durable directory"),
    ],
    ids=["actinorhodin-replay", "oxalate-replay", "oxalate-fetch"],
)
@pytest.mark.parametrize(
    "location", ["system-root", "runtime-root", "runtime-root-link", "durable"]
)
def test_directory_check_precedes_work(
    command, flags, expected_error, location, tmp_path, monkeypatch, capsys
):
    runtime = Path(tempfile.gettempdir())
    link = tmp_path / "redirect"
    link.symlink_to(runtime, target_is_directory=True)
    directory = {
        "system-root": Path("/tmp"),
        "runtime-root": runtime,
        "runtime-root-link": link,
        "durable": Path.cwd().anchor,
    }[location]
    monkeypatch.setattr(sys, "argv", ["command", *flags, str(directory)])
    monkeypatch.setattr(tempfile, "TemporaryDirectory", stop_before_work)
    monkeypatch.setattr(fetch, "fetch", stop_before_work)
    if location == "durable":
        with pytest.raises(ReachedWork):
            command.main()
    else:
        with pytest.raises(SystemExit) as error:
            command.main()
        assert error.value.code == 2
        assert expected_error in capsys.readouterr().err


def test_resolved_directory_boundaries(tmp_path, monkeypatch):
    # Model a complete filesystem layout even when pytest itself runs under /tmp.
    fixed = tmp_path / "system"
    runtime = tmp_path / "scratch"
    sibling = tmp_path / "scratch-old"
    for directory in (fixed, runtime, sibling):
        directory.mkdir()
    configured = tmp_path / "configured-temp"
    configured.symlink_to(runtime, target_is_directory=True)
    child = runtime / "child"
    child.mkdir()
    redirect = sibling / "redirect"
    redirect.symlink_to(child, target_is_directory=True)
    monkeypatch.setattr(fetch, "SYSTEM_TEMP_ROOTS", (fixed,))
    monkeypatch.setattr(tempfile, "tempdir", str(configured))

    for directory in (fixed, fixed / "child", runtime, child, configured, redirect):
        assert fetch.is_temporary(directory)
    assert not fetch.is_temporary(sibling)
