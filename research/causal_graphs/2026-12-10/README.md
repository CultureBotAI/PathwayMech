# Microbial causal-graph curation, 2026-12-10

All 285 microbial pathway records have completed scientific self-reviews. The [review coverage report](review-coverage.md) links each remaining finding to its pathway and scientific assessment.

Scope: all 285 maintained pathway YAML records, recursively inventoried including hidden and ignored inputs, at Git revision `71e8736400914857013ea95acaeb014741d3fca4`.

`inventory.json.gz` is the immutable starting inventory of record IDs, paths, SHA-256 hashes, taxa, participants, reactions, edge IDs, mechanism keys and references. Its triage counts are not scientific quality verdicts. `checkpoint.json` records subsequent dispositions and inspected sources. Pending rows remain unreviewed; absence of an empty graph does not establish adequate causal support.

The first curation corrects `MetaCyc:DARABCAT-PWY` from D-arabinose degradation I to II and strengthens the physiological handoff and pathway membership. Its filename is retained to preserve historical paths. Source scans and acquisition receipts remain in private `.temp/causal-graphs-2026-12-10/`; copyright-protected full text is not committed.

Continue with the unresolved records in the checkpoint. Sparse graphs and records with database-only support are triage priorities, not automatic failures. Each target requires source-level checking of the complete record and generated projection, native curation history for changes, scientific review persistence, and the skill's required gates. Never mark the corpus complete from counts or validation alone.

Current checkpoint: six records have completed scientific self-reviews with explicit limitations. The latest four cover phospholipid degradation, ectoine biosynthesis, glycogen catabolism and xylose utilization. Their full test run passed 8,252 tests with three skips; `second-batch-checks.json` retains the check receipt. Four further records now have native curations under validation, and275 remain pending. Actinorhodin intermediate identities and parts of the yeast route remain evidence-limited. An edited record is not a completed scientific review.
