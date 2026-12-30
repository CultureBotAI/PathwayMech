"""PR 1024, 2026-12-30. From audit_1024 extracts, collect actual edge coordinates
and evidence signals in a local TSV for manual triage. No source files are written.
"""

import json
import re
import sys
from collections import defaultdict
from pathlib import Path

import yaml
from audit_1024 import EXCLUDED

# These packet coordinates identify topics for source review. The edge
# evidence is checked below before inclusion. Keep the seven M5 files visible.
TOPICS = {
    "scope": {
        "09.12",
        "09.18",
        "10.14",
        "00.11",
        "00.12",
        "00.13",
        "00.14",
        "01.11",
        "03.03",
        "05.03",
        "05.04",
        "05.12",
        "06.05",
        "08.15",
        "11.02",
        "12.15",
        "13.12",
        "13.14",
        "13.16",
        "14.13",
        "15.02",
        "16.08",
        "16.09",
        "17.08",
        "17.17",
        "17.18",
        "18.09",
        "20.06",
        "20.12",
        "21.03",
        "21.04",
        "21.09",
        "21.11",
    },
    "source": {
        "00.04",
        "03.04",
        "05.10",
        "08.13",
        "11.13",
        "13.13",
        "16.17",
        "21.02",
    },
    "mismatch": {
        "00.05",
        "02.03",
        "06.02",
        "06.09",
        "07.07",
        "11.08",
        "11.10",
        "13.08",
        "14.01",
        "14.04",
        "14.06",
        "16.01",
        "16.10",
        "17.14",
        "18.01",
        "18.04",
        "19.05",
        "19.17",
        "20.03",
        "20.04",
        "20.05",
    },
}


def scan(root):
    grouped = defaultdict(lambda: defaultdict(set))
    current = {}
    for path in sorted(root.glob("audit-[0-9][0-9].json")):
        report = json.loads(path.read_text())
        for key, item in report["findings"].items():
            claim = item["claim"]
            names = []
            for slug, hit in item["observed"].items():
                if slug not in current:
                    data = yaml.load(
                        Path(f"data/pathways/{slug}.yaml").read_bytes(),
                        Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader),
                    )
                    current[slug] = {e["id"]: e for e in data["mechanistic_edges"]}
                examples = []
                for ident, edge in hit["edges"].items():
                    examples.append(ident)
                    if current[slug][ident] != edge:
                        # Changed evidence is adjudicated in the issue for its correction.
                        continue
                    quals = edge.get("endpoint_qualifiers", [])
                    refs = edge["evidence"] + [e for q in quals for e in q["evidence"]]
                    desc = edge.get("description", "")
                    for topic, relevant in TOPICS.items():
                        if key not in relevant or ident not in item["evidence"]:
                            continue
                        if topic == "scope" and not quals and key != "09.12":
                            continue
                        if topic == "source" and not any(ev.get("source_locator") for ev in refs):
                            continue
                        grouped[topic][slug].add(ident)
                    for ev in refs:
                        quote = ev.get("quote", "")
                        if (
                            quote
                            and len(quote.split()) <= 4
                            and quote in item["evidence"]
                            and re.search(
                                r"fragment|stub|token|non-evid|keyword|bare number", claim, re.I
                            )
                            and not re.search(r"\b(no|not|never|without|unable)\b", quote, re.I)
                        ):
                            grouped["short"][slug].add(ident)
                        assertion = ev.get("source_assertion", "")
                        if assertion and any(assertion == q["description"] for q in quals):
                            if (
                                key != "04.02"
                                and re.search(r"qualifier|attribut|curator|cop(y|ie)", claim, re.I)
                                and re.search(
                                    r"unavailable|separate|assum|reference|elsewhere|unresolved|"
                                    r"curat|database|access|PMID|unverified|"
                                    r"inspected|not establish",
                                    assertion,
                                    re.I,
                                )
                            ):
                                grouped["copy"][slug].add(ident)
                        if (
                            ev.get("reference_id", "").startswith("UniProtKB:")
                            and re.search(
                                r"reviewed (entry|source|record|protein entry) "
                                r"(retains|records|lists)"
                                r"|source annotations|source annotation only",
                                assertion,
                                re.I,
                            )
                            and re.search("UniProt|provenance|boilerplate", claim)
                        ):
                            grouped["generic"][slug].add(ident)
                    if (
                        edge.get("knowledge_level") != "prediction"
                        and re.search(
                            "inferen|unqualified|prediction|inferred|similarity", claim, re.I
                        )
                        and re.search(
                            "infer|propos|tentative|similarity|predic|homolog", desc, re.I
                        )
                    ):
                        grouped["infer"][slug].add(ident)
                names.append(("*" if slug in EXCLUDED else "") + slug + " " + ",".join(examples))
            print(key, item["severity"][0], claim[:56], " | ".join(names)[:170], sep="\t")
    for pattern, rows in grouped.items():
        (root / f"{pattern}.txt").write_text(
            "".join(f"- {slug} — {', '.join(sorted(ids))}\n" for slug, ids in sorted(rows.items()))
        )


if __name__ == "__main__":
    scan(Path(sys.argv[1]))
