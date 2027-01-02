"""PR 1024, 2026-12-30. Check read-only packet reports against expected.tsv and
the integration checkout. Write review targets and local finding/edge excerpts
under the supplied scratch directory. Never execute text from a report.
"""

import argparse
import hashlib
import json
import re
import subprocess
from collections import Counter, defaultdict
from pathlib import Path

import yaml

PIN = "3026a2e737e4d8278896712f138ff1c1d9706c61"

EXCLUDED = {
    "6-hydroxymethyl-dihydropterin-diphosphate-biosynthesis-i",
    "carnitine-shuttle",
    "fatty-acid-oxidation-pathway",
    "l-lysine-biosynthesis-iv",
    "salvage-pathways-of-pyrimidine-ribonucleotides",
    "sphingolipid-biosynthesis-yeast",
    "ubiquinol-6-biosynthesis-from-4-hydroxybenzoate",
}


def targets(paths):
    return {
        "targets": [
            {
                "target_id": Path(path).stem,
                "path": path,
                "label": Path(path).name,
                "kind": "maintained",
                "owner_paths": [
                    {"repository": "CultureBotAI/PathwayMech", "path": path, "role": "maintained"}
                ],
            }
            for path in paths
        ]
    }


def audit(run, out, parts):
    expected = defaultdict(list)
    for row in (run / "expected.tsv").read_text().splitlines():
        slug, number, part = row.split("\t")
        expected[part].append((slug, number))
    assert len({s for rows in expected.values() for s, _ in rows}) == 285
    files = [f"data/pathways/{s}.yaml" for rows in expected.values() for s, _ in rows]
    (out / "targets.json").write_text(json.dumps(targets(files), indent=2))
    counts = Counter()
    for part in [*expected, "code", "merge"]:
        if parts and part not in parts:
            continue
        name = f"part-{part}" if part in expected else part
        path = run / f"findings-{name}.txt"
        raw = path.read_text() if path.exists() else ""
        footer = re.findall(r"^REVIEWED (.+)", raw, re.M)
        coverage = re.findall(r"^COVERAGE (.+)", raw, re.M)
        if not footer and (part in expected or not coverage):
            print(part, "pending")
            continue
        if part in expected:
            want = Counter(f"{s} last-evidence={e}" for s, e in expected[part])
            got = Counter(coverage)
            if got != want:
                print(part, "MISSING", want - got, "UNEXPECTED", got - want)
            else:
                counts["matched"] += len(got)
        blocks = re.split(r"^FINDING\s*$", raw, flags=re.M)[1:]
        if part in expected:
            assert got == want and footer == [
                f"{len(want)} packets, {len(blocks)} findings"
            ], part
        print(
            part,
            len(coverage),
            len(blocks),
            footer or "missing REVIEWED",
            "" if part in expected else coverage,
        )
        counts["reports"] += bool(footer)
        report = {"digest": hashlib.sha256(raw.encode()).hexdigest(), "findings": {}}
        records = {}
        for slug, _ in expected.get(part, []):
            if not re.fullmatch(r"[a-z0-9-]+", slug):
                raise ValueError(slug)
            data = subprocess.check_output(
                ["git", "show", f"{PIN}:data/pathways/{slug}.yaml"]
            ).decode()
            edges = yaml.load(data, Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))
            records[slug] = (data.splitlines(), edges["mechanistic_edges"])
        for i, block in enumerate(blocks, 1):
            key = f"{part}.{i:02d}"
            fields = dict(re.findall(r"^(\w+): (.*)", block, re.M))
            counts[fields.get("severity")] += 1
            locations = defaultdict(list)
            for slug, start, end in re.findall(
                r"([\w-]+)\.yaml:(\d+)(?:[-–](\d+))?", fields.get("where", "")
            ):
                locations[slug].append((int(start), int(end or start)))
            fields["observed"] = {}
            for slug, (lines, edges) in records.items():
                if not re.search(r"(?<![\w-])" + re.escape(slug) + r"(?![\w-])", block):
                    continue
                spans = locations.get(slug, [])
                hits = {}
                for edge in edges:
                    if re.search(r"(?<![\w-])" + re.escape(edge["id"]) + r"(?![\w-])", block):
                        hits[edge["id"]] = edge
                excerpts = []
                for start, end in spans:
                    excerpts.append("\n".join(lines[max(0, start - 2) : end + 1]))
                    for n in range(min(len(lines), start) - 1, -1, -1):
                        if lines[n].startswith("- id: "):
                            label = lines[n][6:]
                            hits.update({e["id"]: e for e in edges if e["id"] == label})
                            break
                fields["observed"][slug] = dict(edges=hits, excerpts=excerpts)
            report["findings"][key] = fields
        (out / f"audit-{part}.json").write_text(json.dumps(report, ensure_ascii=False))
    print(counts)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("parts", nargs="*")
    args = parser.parse_args()
    audit(args.run, args.out, args.parts)
