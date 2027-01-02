"""The review gate must not fall back to the modified HEAD on missing event data."""
import importlib.util
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def test_review_workflow_requires_a_trusted_event_base():
    workflow = yaml.safe_load((ROOT / ".github/workflows/main.yaml").read_text())
    events = workflow[True]  # PyYAML reads "on" as True.
    assert events["pull_request"] is None
    assert events["merge_group"] == {"types": ["checks_requested"]}
    job = workflow["jobs"]["checks"]
    assert "if" not in job and not job.get("continue-on-error")
    assert job["env"]["RECORD_REVIEW_BASE"] == (
        "${{ github.event.pull_request.base.sha || "
        "github.event.merge_group.base_sha || github.event.before }}"
    )
    checkout = next(
        step for step in job["steps"] if step.get("uses", "").startswith("actions/checkout@")
    )
    assert checkout["with"]["fetch-depth"] == 0
    steps = job["steps"]
    preparation = next(
        i for i, step in enumerate(steps)
        if step.get("run") == "uv run --locked python scripts/fetch_review_revisions.py"
    )
    dependencies = next(i for i, step in enumerate(steps) if step["name"] == "Install dependencies")
    tests = next(i for i, step in enumerate(steps) if step["name"] == "Test")
    assert dependencies < preparation < tests
    assert steps[preparation]["if"] == "matrix.part == 'reviews'"
    assert all(not s.get("continue-on-error") for s in steps)
    _check_test_parts(job, workflow["jobs"]["qc"])


def _check_test_parts(job, qc):
    parts = ["early", "late", "reviews"]
    assert job["strategy"] == {"fail-fast": False, "matrix": {"part": parts}}
    steps = {s["name"]: s for s in job["steps"]}
    assert steps["Lint"]["if"] == "matrix.part == 'late'"
    assert steps["Run the quality gate"]["if"] == "matrix.part == 'early'"
    test = steps["Test"]
    assert "if" not in test and test["id"] == "tests"
    assert [line.strip() for line in test["run"].splitlines()] == [
        "uv run --locked --extra dev pytest -q --ci-part=${{ matrix.part }} &&",
        'echo "${{ matrix.part }}=passed" >> "$GITHUB_OUTPUT"',
    ]
    assert job["outputs"] == {p: "${{ steps.tests.outputs." + p + " }}" for p in parts}

    assert qc.get("name", "qc") == "qc"
    assert qc["needs"] == "checks" and qc["if"] == "${{ always() }}"
    assert not qc.get("continue-on-error")
    (require,) = qc["steps"]
    assert "if" not in require and not require.get("continue-on-error")
    assert require["env"] == {
        "RESULT": "${{ needs.checks.result }}",
        **{p.upper(): "${{ needs.checks.outputs." + p + " }}" for p in parts},
    }
    checks = ['test "$RESULT" = success', *(f'test "${p.upper()}" = passed' for p in parts)]
    assert require["run"].strip() == " &&\n".join(checks)


def test_missing_review_base_fails_even_with_no_reports():
    spec = importlib.util.spec_from_file_location(
        "record_review_ci", ROOT / "scripts/record_review.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    assert module.main(["--repo-root", str(ROOT), "check", "--base", ""]) == 1
