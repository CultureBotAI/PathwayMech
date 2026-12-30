"""PR 1024, 2026-12-30. Build an inspection and unsigned review input, never save it.

Inputs: worker scratch directory containing audit_1024.py results, issue export,
before inspection and gate logs. Compare corrected records with pinned Git blobs.
Outputs: inspection, changed field index and review draft under that directory.
Use scripts/record_review.py for validation, canonical save and append-only check.
"""

import argparse
import hashlib
import json
import subprocess
import sys
from datetime import UTC, datetime
from pathlib import Path

import yaml
from audit_1024 import EXCLUDED, PIN, targets

SOURCES = [
    "data/identifier_authorities/sources.json",
    "data/identifier_authorities/ontology.json",
    "research/causal_graphs/2026-12-10/acetoacetate-bacteria-curation.json",
]
CONTEXT = [
    "conf/identifier_sources.json",
    "conf/rhea_identifier_updates.json",
    "docs/CURATION.md",
    "docs/HARMONIZATION.md",
    "docs/record-review-profile.md",
    "docs/record-reviews.md",
    "conf/record_review.yaml",
    "research/causal_graphs/2026-12-10/sedo-bypass-ecoli-curation.json",
]


def read(path):
    return json.loads(path.read_bytes())


def quoted(node):
    if isinstance(node, list):
        for item in node:
            yield from quoted(item)
    if isinstance(node, dict):
        if "quote" in node:
            yield (node["reference_id"], node["quote"])
        for item in node.values():
            yield from quoted(item)


def compare(path):
    loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
    raw = subprocess.check_output(["git", "show", f"{PIN}:{path}"])
    current = path.read_bytes()
    if raw == current:
        return {}
    assert path.stem not in EXCLUDED
    old, new = (yaml.load(buf, Loader=loader) for buf in (raw, current))
    assert set(quoted(new)) <= set(quoted(old)), path
    changes = {}
    for field in old.keys() | new.keys():
        if old.get(field) == new.get(field):
            continue
        if field == "description" and path.stem == "7-cyano-7-deazaguanine-biosynthesis":
            changes["record"] = [field]
            continue
        assert field in {"references", "mechanistic_edges", "participants"}, (path, field)
        for a, b in zip(old[field], new[field], strict=True):
            assert a["id"] == b["id"], (path, a["id"])
            if a == b:
                continue
            keys = sorted(k for k in a.keys() | b.keys() if a.get(k) != b.get(k))
            changes[f"{field}[{a['id']}]"] = keys
    assert changes
    return dict(sorted(changes.items()))


def inspect(root):
    initial = read(root / "before.json")
    assert initial["source"]["git_revision"] == PIN
    records = [t["path"] for t in initial["targets"]]
    relevant = [i["path"] for i in initial["source"]["inputs"] if i["role"] != "target"]
    updated = (
        subprocess.check_output(
            [
                "git",
                "diff",
                "--name-only",
                PIN,
                "--",
                "src",
                "scripts/build_source_identifier_snapshot.py",
                "tests",
            ]
        )
        .decode()
        .splitlines()
    )
    paths = records + sorted(set(relevant + updated + SOURCES))
    selection = targets(paths)["targets"]
    for t in selection:
        if t["path"] in SOURCES:
            t["kind"] = "source"
            t["owner_paths"][0]["role"] = "source"
        if not t["path"].startswith("data/pathways/"):
            t["target_id"] = t["path"]
    spec = root / "final-targets.json"
    spec.write_text(json.dumps({"targets": selection}))
    command = [sys.executable, "scripts/record_review.py", "inspect", "--targets", str(spec)]
    for name in CONTEXT:
        command.extend(["--input", name])
    inspection = subprocess.check_output(command)
    (root / "after.json").write_bytes(inspection)
    delta = {}
    for name in records:
        changes = compare(Path(name))
        if changes:
            delta[Path(name).stem] = changes
    edited = (
        subprocess.check_output(["git", "diff", "--name-only", PIN, "--", "data/pathways"])
        .decode()
        .splitlines()
    )
    assert set(delta) == {Path(p).stem for p in edited}
    (root / "delta.json").write_text(json.dumps(delta, indent=2))
    print(
        len(selection),
        "targets,",
        len(delta),
        "changed records,",
        sum(len(row) for row in delta.values()),
        "changed entries",
    )


PENDING = {
    1025: [SOURCES[2]],
    1036: [SOURCES[0]],
    1037: [SOURCES[0]],
    1039: [SOURCES[1]],
    1041: [SOURCES[0], "acetogenesis"],
    1042: ["sedoheptulose-bisphosphate-bypass"],
    1055: ["shikimate-degradation-ii"],
    1056: ["nad-biosynthesis-from-2-amino-3-carboxymuconate-semialdehyde"],
    1067: ["l-tyrosine-degradation-iii", "tryptophan-degradation"],
    1075: ["amino-sugar-superpathway"],
    1082: ["l-ascorbate-degradation-i"],
    1083: ["threonine-biosynthesis-from-aspartate-escherichia-coli"],
    1084: ["staphyloferrin-b-biosynthesis"],
    1085: ["leucine-degradation"],
}


def draft(root):
    inspection = read(root / "after.json")
    assert inspection.pop("status") == "inspection_only"
    delta = read(root / "delta.json")
    issues = {i["number"]: i for i in read(root / "issues-final.json")}
    assert sorted(issues) == list(range(1025, 1092))
    names = [t["target_id"] for t in inspection["targets"]]
    records = [name for name in names if "/" not in name]
    assert len(records) == 285 and len(delta) == 76
    assert len(list((root / "queue/jobs").glob("*.rc"))) == 125
    assert all(p.read_text().split()[0] == "0" for p in (root / "queue/jobs").glob("*.rc"))
    assert "collected 8528, accounted for 8528" in (root / "pytest.log").read_text()
    now = datetime.now(UTC)
    stamp = now.strftime("%Y-%m-%dT%H:%M:%SZ")
    evidence, assessments, checks, findings, actions = [], [], [], [], []

    def link(key, kind, ref, summary, **extra):
        evidence.append(
            dict(
                evidence_id=key,
                kind=kind,
                reference=ref,
                summary=summary,
                support="supports",
                accessed_at=stamp,
                **extra,
            )
        )

    def assess(key, area, topic, summary, ids, refs, outcome="supported", **extra):
        assessments.append(
            dict(
                assessment_id=key,
                topic=topic,
                area=area,
                summary=summary,
                target_ids=ids,
                evidence_ids=refs,
                outcome=outcome,
                **extra,
            )
        )

    link(
        "comparison",
        "record_content",
        f"CultureBotAI/PathwayMech at {PIN}",
        "The field index compares each maintained YAML with its pinned blob. Every surviving "
        "quotation and reference pair occurred together in that same original record.",
        locator="data/pathways and scripts/adhoc/reconcile_1024.py compare",
    )
    link(
        "gates",
        "validation",
        "PR 1024 worker gate logs",
        "The full suite ran in 125 parts. A one-test queue canary wrote a nonempty log and "
        "return-code file. Final supplemental tests covered the last packet edits, export, "
        "history, LinkML and rendering. The three skips were empty command-file parameters.",
    )
    for key, command, result in [
        (
            "pytest",
            "run_pytest_queue_20261229.sh with 3 workers and CHUNK=28",
            "All 8,528 collected tests accounted for. 8,525 passed, three skipped, zero failures.",
        ),
        (
            "validate",
            "just validate",
            "330 records passed, including identifier and page checks. "
            "Checked 72,017 evidence blocks and 1,800 history records.",
        ),
        ("lint", "just lint", "Repository Ruff check passed."),
        ("diff-check", "git diff --check", "No whitespace errors in tracked corrections."),
        (
            "final-focus",
            "uv run --frozen --extra dev pytest -q tests/test_curation_publication.py "
            "tests/test_gocam_chemical_identities.py tests/test_kgx_export.py "
            "tests/test_linkml_schema.py "
            "tests/test_graph_view.py",
            "275 passed after processing parts 09 and 10.",
        ),
        (
            "final-pages",
            "uv run --frozen --extra dev pytest -q -rs tests/test_render_pages.py "
            "tests/test_new_history_record.py",
            "69 page and history tests passed on the final records.",
        ),
    ]:
        assert int((root / f"{key}.rc").read_text()) == 0
        checks.append(
            dict(
                check_id=key,
                name=key,
                status="passed",
                required=True,
                command=command,
                exit_code=0,
                summary=result,
                target_ids=names
                if key in {"pytest", "validate", "lint", "diff-check"}
                else sorted(delta),
                evidence_ids=["gates"],
            )
        )
    paths = sorted(root.glob("audit-*.json"))
    assert len(paths) == 24
    assigned = {}
    for path in paths:
        part = path.stem.split("-")[1]
        report = read(path)
        key = f"packet-{part}"
        tag = f"part-{part}" if part.isdigit() else part
        link(
            key,
            "prior_review",
            f"pr1024-agy-review-20261230/findings-{tag}.txt",
            f"Reviewed {len(report['findings'])} reported items as leads against {PIN[:10]}.",
            locator="Numbered FINDING blocks and COVERAGE lines",
            snapshot_sha256=report["digest"],
        )
        for item in report["findings"].values():
            for slug in item["observed"]:
                assigned[slug] = key
    link(
        "coverage",
        "prior_review",
        "pr1024-agy-review-20261230/expected.tsv",
        "All 285 names and final evidence numbers agree across the 22 packet reports. "
        "All 22 footer counts match the parsed findings.",
        locator="Record, last evidence number and part checked by scripts/adhoc/audit_1024.py",
    )
    assess(
        "packet-coverage",
        "scope",
        "Reconciled packet boundaries",
        "285 records checked against the original head. The review includes unchanged records "
        "for coverage only. The seven concurrent M5 records were excluded from edits.",
        records,
        ["coverage", "comparison"],
    )
    pending = dict(PENDING)
    for n in range(1086, 1092):
        pending[n] = [
            line[2:].split(" — ")[0]
            for line in issues[n]["body"].splitlines()
            if line.startswith("- ")
        ]
        assert set(pending[n]) <= set(records) and pending[n]
    open_targets = {t for ids in pending.values() for t in ids}
    for slug, entries in delta.items():
        refs = ["comparison", "gates", assigned.get(slug, "coverage")]
        details = " | ".join(f"{e} ({', '.join(fields)})" for e, fields in entries.items())
        assess(
            "edit-" + slug,
            "consistency",
            slug,
            "Compared the corrected fields with their source record and validated the result."
            + (" Further evidence checks remain open." if slug in open_targets else ""),
            [slug],
            refs,
            details=details,
        )
    assess(
        "interfaces",
        "schema",
        "Schema, authority producer, graph and export changes",
        "Issues 1026–1035, 1038 and 1040 cover nested evidence fields, explicit coefficients, "
        "accessible prediction labels, KGX column order, source context and request identity. "
        "Tests exercise the production paths and rendered outputs.",
        [name for name in names if "/" in name],
        ["packet-code", "packet-merge", "gates"],
    )
    assess(
        "record-triage",
        "evidence",
        "Indirect assignments and evidence scope",
        "Issues 1042–1082 track corrections to assay attribution, locators, copied text, "
        "qualifiers, coefficients, reaction roles and 57 knowledge levels. For issue 1048, "
        "hphb-edge-132 was already a prediction at the pinned revision. No change was needed "
        "there. Source-specific uncertainty stays in the descriptions.",
        sorted(delta) + ["hydroxypropionate-hydroxybutyrate-cycle"],
        ["comparison", "coverage"],
    )
    assess(
        "boundaries",
        "graph",
        "Claims retained after checking their context",
        "Pathway interfaces can link steps without a shared explicit material. A negative "
        "control or a phenotype can qualify an otherwise supported edge. For example, "
        "native-ne053 keeps the conflicting cofactor assertions. The MtrA qualifier explicitly "
        "describes the subunit within the intact complex. The nuclear Rnr2 and Rnr4 assignments "
        "separate normal localization from redistribution. The model supplies the coefficient "
        "on nla-edge-016 independently of the similarity annotation.",
        [
            "methanogenesis-from-h2-and-co2",
            "adenosine-deoxyribonucleotides-de-novo-biosynthesis-ii",
            "adenosylcobalamin-biosynthesis-from-adenosylcobinamide-gdp-i",
        ],
        ["packet-09", "packet-10", "comparison"],
    )
    for n, ids in sorted(pending.items()):
        issue = issues[n]
        uid = f"issue-{n}"
        authority = n in (1025, 1036, 1037, 1039, 1041)
        owner = "Repository and authority maintainers" if authority else "M5 causal curation"
        link(
            uid,
            "prior_review",
            issue["url"],
            issue["title"],
            locator="Issue body and affected record or source identifiers",
            snapshot_sha256=hashlib.sha256(issue["body"].encode()).hexdigest(),
        )
        refs = [uid, "packet-merge" if authority else "comparison"]
        description = issue["body"].split("\n\n")[0]
        if n >= 1086:
            description += (
                f" The linked inventory identifies {len(ids)} records with edge coordinates."
            )
        if n in (1042, 1055, 1082):
            description += (
                " The local correction is in place. The original passage still needs checking."
            )
        findings.append(
            dict(
                finding_id=uid,
                issue_key=f"pr1024-{n}",
                status="open",
                title=issue["title"],
                category="provenance" if authority else "evidence",
                severity="blocker" if n == 1036 else "major",
                certainty="provisional" if n >= 1086 else "confirmed",
                description=description,
                target_ids=ids,
                evidence_ids=refs,
                field_paths=["source metadata"]
                if authority
                else ["mechanistic_edges", "references"],
                ownership_note=owner,
                external_issues=[issue["url"]],
            )
        )
        actions.append(
            dict(
                action_id=f"follow-{n}",
                description=issue["title"],
                target_ids=ids,
                finding_ids=[uid],
                ownership_note=owner,
                acceptance_checks=[
                    "Record privacy and redistribution decisions before publishing originals."
                    if n == 1036
                    else "Verify the retained original and document a reproducible source locator.",
                    "Validate any correction and preserve historical evidence and review lineage.",
                ],
            )
        )
    content = dict(
        **inspection,
        schema_version="1.0.0",
        review_id=now.strftime("%Y%m%dT%H%M%SZ-pr1024-reconciliation"),
        kind="repository",
        title="PR 1024 evidence and implementation reconciliation",
        started_at="2026-12-30T05:27:38Z",
        finished_at=stamp,
        reviewer=dict(
            identity="Codex worker 1",
            kind="agent",
            model="gpt-6",
            independence="self_review",
            independence_basis="Separate reviewers produced "
            "the packet reports. This worker applied and checked the corrections.",
        ),
        skill="pathwaymech-resolve-reviews",
        completion="partial",
        verdict="needs_curation",
        scientific_review=False,
        summary="The 22 record reports and two special reports contained 400 leads. "
        "Corrections affect 395 edges, one participant, six references and one record "
        "description in 76 records. Issues 1025–1091 document the triage. Twenty items "
        "still need source or ownership decisions, including three with partial fixes.",
        scope=dict(
            description="Verification against the committed PR evidence and corrected files.",
            selection="All expected packets and the affected implementation and authority inputs.",
            coverage="full",
            population_size=len(names),
            reviewed_target_ids=names,
        ),
        checks=checks,
        evidence=evidence,
        assessments=assessments,
        findings=findings,
        actions=actions,
        limitations=[
            "No fresh primary literature review or scientific status renewal. Source-dependent "
            "findings require verification before changing the remaining claims.",
            "The code and merge reports end with specialized coverage lines for 57 files and five "
            "records. Neither has a REVIEWED footer. They were assessed separately.",
            "The existing 846 reviews passed the shared checker. An ignored-file-inclusive search "
            "found no competing pr1024 keys. The prose reports have no structured predecessors.",
            "The first vendored check rejected the disabled push URL. Its retry and remote CI are "
            "separate release checks outside this observation.",
        ],
    )
    assert len(findings) == 20
    (root / "review-input.json").write_text(json.dumps(content, ensure_ascii=False, indent=2))
    print(content["review_id"], len(assessments), "assessments,", len(findings), "open")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--draft", action="store_true")
    args = parser.parse_args()
    (draft if args.draft else inspect)(args.root)
