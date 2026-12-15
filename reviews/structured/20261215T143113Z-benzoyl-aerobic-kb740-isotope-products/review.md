# Scientific successor review of benzoyl-CoA degradation I (aerobic)

- Review: 20261215T143113Z-benzoyl-aerobic-kb740-isotope-products
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T14:30:40.269880Z
- Finished UTC: 2026-12-15T14:31:13.280409Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The record now includes the labeled trans and hydroxy intermediates from KB740 and qualifies the terminal ORF 14 thiolase prediction.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 55efc0b5d23d60b71dfcc3681438f9ff54771012.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-1361 | data/pathways/benzoyl-coa-degradation-i-aerobic.yaml | maintained | benzoyl-CoA degradation I (aerobic) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:PWY-1361 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:PWY-1361 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx | passed | True | MetaCyc:PWY-1361 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:PWY-1361 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:PWY-1361 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-1361 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-1361 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-1361 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:PWY-1361 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:PWY-1361 | 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43) |
| git diff --check | passed | True | MetaCyc:PWY-1361 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:PWY-1361.

The record now includes the labeled trans and hydroxy intermediates from KB740 and qualifies the terminal ORF 14 thiolase prediction.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:PWY-1361.

The record attributes the trans and open-chain hydroxy intermediates to the KB740 extract and distinguishes ORF 14 sequence evidence from direct thiolase activity. The 2001 paper names KB740 and prints DSM6869. KB740 extract product 2 had H-2 at 6.10 ppm and a 15 Hz coupling, supporting trans-2,3-dehydroadipyl-CoA. Under the separate thermophile conditions, product 4 had 7 Hz couplings supporting the cis-3,4 assignment. KB740 fraction 1 contained 3-hydroxyadipyl-CoA and a tentatively assigned 3,6-lactone in an estimated 1:2 open-chain-to-lactone ratio after isolation. The two possible routes and C3 absolute configuration were unresolved by the reported experiment. The authors identify ORF 14 as a candidate based on sequence similarity. Table 4 includes a 68% identity comparison to the Acinetobacter thiolase. The KB740 ORF was not assayed for catalytic activity in this study.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: MetaCyc:PWY-1361.

KB740 extracts yield the trans enoyl and 3-hydroxyadipyl intermediates. The cis enoyl NMR measurement in the 2001 paper used the thermophile comparator. The open-chain product’s absolute configuration and order of formation relative to the lactone remain uncertain. ORF 14 has sequence support. Lower isomerase, hydratase, dehydrogenase and thiolase activities remain unassigned to directly tested KB740 catalysts.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:PWY-1361.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### box-lower-catalysts: KB740 tracer products and an ORF 14 candidate narrow the four unresolved lower Box enzyme assignments

major / open / confirmed; issue key: box-20261212-kb740-lower-catalysts.

KB740 extracts yield the trans enoyl and 3-hydroxyadipyl intermediates. The cis enoyl NMR measurement in the 2001 paper used the thermophile comparator. The open-chain product’s absolute configuration and order of formation relative to the lactone remain uncertain. ORF 14 has sequence support. Lower isomerase, hydratase, dehydrogenase and thiolase activities remain unassigned to directly tested KB740 catalysts.

## Recommended Actions And Acceptance Checks

### verify-box-lower-catalysts

Retain the predecessor action for direct activity or genetic evidence on each lower enzyme. Preserve the observed KB740 intermediates, the possible interconversion during workup and the ORF 14 homology prediction as distinct observations.

- Verify enzyme identity, strain, reaction substrates/products and primary assay or genetic evidence for each proposed lower activity.
- Keep KB740, EbN1, CIB and LB400 evidence separate and save any supported change through native history with a successor assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/benzoyl-coa-degradation-i-aerobic.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 67 top-level edges, 0 detailed contexts, and 72 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261212T193542Z-benzoyl-coa-aerobic-causal-graph/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | KB740 extracts yield the trans enoyl and 3-hydroxyadipyl intermediates. The cis enoyl NMR measurement in the 2001 paper used the thermophile comparator. The open-chain product’s absolute configuration and order of formation relative to the lactone remain uncertain. ORF 14 has sequence support. Lower isomerase, hydratase, dehydrogenase and thiolase activities remain unassigned to directly tested KB740 catalysts. |
| projection | Final generated record page and KGX export for MetaCyc:PWY-1361; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The record attributes the trans and open-chain hydroxy intermediates to the KB740 extract and distinguishes ORF 14 sequence evidence from direct thiolase activity. |
| kb740-trans-product | PMID:11306574; Zaar et al., JBC 276, p. 24997 bacterial cultures; p. 25000 Fig. 4A; p. 25001 Table II compound 20 H-2 and text; p. 25002 separate thermophile experiment. | supports | The 2001 paper names KB740 and prints DSM6869. KB740 extract product 2 had H-2 at 6.10 ppm and a 15 Hz coupling, supporting trans-2,3-dehydroadipyl-CoA. Under the separate thermophile conditions, product 4 had 7 Hz couplings supporting the cis-3,4 assignment. |
| kb740-hydroxy-product | PMID:11306574; Zaar et al., pp. 25000–25001, KB740 product fraction 1, Table II compounds 21 and 22 and Results; pp. 25003–25004 Fig. 8 and discussion. | supports | KB740 fraction 1 contained 3-hydroxyadipyl-CoA and a tentatively assigned 3,6-lactone in an estimated 1:2 open-chain-to-lactone ratio after isolation. The two possible routes and C3 absolute configuration were unresolved by the reported experiment. |
| kb740-orf14 | PMID:12399500; Gescher et al., J. Bacteriol. 184, Table 4, ORF 14 and following thiolase comparison row; Results on the predicted ORF 14 product. | supports | The authors identify ORF 14 as a candidate based on sequence similarity. Table 4 includes a 68% identity comparison to the Acinetobacter thiolase. The KB740 ORF was not assayed for catalytic activity in this study. |

## Limits And Additional Notes

- The review used the applied record. The regenerated pathway page and KGX export were checked, and the required repository checks passed.
- The native source equation retains the (3S) hydroxy product. The tracer experiment measured the carbon skeleton without assigning C3 absolute configuration. The final thiolysis was outside this product measurement.
- The 2001 authors print DSM6869 for KB740. The issuer identifier discrepancy, separate CIB regulatory evidence, EbN1 context and remaining historical-access gaps retain the predecessor boundaries.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T143113Z-benzoyl-aerobic-kb740-isotope-products
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of benzoyl-CoA degradation I (aerobic)
started_at: '2026-12-15T14:30:40.269880Z'
finished_at: '2026-12-15T14:31:13.280409Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent curated and reassessed this record; no independent
    or human approval is claimed.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: needs_curation
scientific_review: true
summary: The record now includes the labeled trans and hydroxy intermediates from
  KB740 and qualifies the terminal ORF 14 thiolase prediction.
source:
  git_revision: 55efc0b5d23d60b71dfcc3681438f9ff54771012
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 38dc8dd0f81b9809c1825bdf76c95073783616eaaffd4b5466e46342bbf9af97
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: e51da6a8a7b52f3eb58b316a5f4ce1e3582dad89180e97674028061bd132f2c0
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: a22108341dfec5720b243e7ee1b1750bc8ecbda1f953d9929648eb5cffe0b67c
    role: context
  - path: data/pathways/benzoyl-coa-degradation-i-aerobic.yaml
    sha256: 38a07cdc871dfbe9b01117ee27b16db567223c1c75d195afa23a2ce487b3a691
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: e72f447ca03b947a1f9176a72c3fed1f6e7592ace95007b2a74c115c58d6a6d9
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json
    sha256: e1aea8e288fa8f0c740aef564725c06560b3eec3a5b4525a28e69ac3a168926e
    role: context
  - path: reviews/structured/20261212T193542Z-benzoyl-coa-aerobic-causal-graph/review.yaml
    sha256: be5d53999c9b56e96f667f61c39ada659e3025858a38c8c31213e178eeca4509
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: 2e45ba21ec5df6232a0675cc4e09e9442fd10abec7185bf55e842a296f2a3a64
    role: context
  - path: src/pathwaymech/reaction_mechanisms.py
    sha256: 6b9efe0e147ba6356fd7a686bbc8f6325902224f15bcf62ee08a974c37a28d07
    role: context
  - path: src/pathwaymech/schema.py
    sha256: 2cccc606f5e21deacf581271dc542b15f9c46200a2ec5da259815d1a925cb3ed
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 6b405883e9f4acc68a659cc2f880510cf522294f664a2fcfe1d513af97851484
    role: context
targets:
- target_id: MetaCyc:PWY-1361
  path: data/pathways/benzoyl-coa-degradation-i-aerobic.yaml
  label: benzoyl-CoA degradation I (aerobic)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/benzoyl-coa-degradation-i-aerobic.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-1361
checks:
- check_id: gate-1
  name: just render-pages
  command: just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-1361
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-1361
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-1361
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-1361
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-1361
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-1361
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-1361
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-1361
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-1361
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43)
  target_ids:
  - MetaCyc:PWY-1361
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-1361
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/benzoyl-coa-degradation-i-aerobic.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: supports
  snapshot_sha256: 38a07cdc871dfbe9b01117ee27b16db567223c1c75d195afa23a2ce487b3a691
  summary: The current native record has 67 top-level edges, 0 detailed contexts,
    and 72 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261212T193542Z-benzoyl-coa-aerobic-causal-graph/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: context_only
  snapshot_sha256: be5d53999c9b56e96f667f61c39ada659e3025858a38c8c31213e178eeca4509
  summary: KB740 extracts yield the trans enoyl and 3-hydroxyadipyl intermediates.
    The cis enoyl NMR measurement in the 2001 paper used the thermophile comparator.
    The open-chain product’s absolute configuration and order of formation relative
    to the lactone remain uncertain. ORF 14 has sequence support. Lower isomerase,
    hydratase, dehydrogenase and thiolase activities remain unassigned to directly
    tested KB740 catalysts.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:PWY-1361
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-output-checks.json
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: supports
  summary: Complete candidate projection reading and lossless comparison followed
    by every final residual and new history. Target KGX edges, nested contexts, evidence,
    qualifiers and coefficients match the native record; unrelated records and mappings
    remain unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings; implementation scope and source-access limits.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: supports
  snapshot_sha256: e1aea8e288fa8f0c740aef564725c06560b3eec3a5b4525a28e69ac3a168926e
  summary: The record attributes the trans and open-chain hydroxy intermediates to
    the KB740 extract and distinguishes ORF 14 sequence evidence from direct thiolase
    activity.
- evidence_id: kb740-trans-product
  kind: primary_source
  reference: PMID:11306574
  locator: Zaar et al., JBC 276, p. 24997 bacterial cultures; p. 25000 Fig. 4A; p.
    25001 Table II compound 20 H-2 and text; p. 25002 separate thermophile experiment.
  summary: The 2001 paper names KB740 and prints DSM6869. KB740 extract product 2
    had H-2 at 6.10 ppm and a 15 Hz coupling, supporting trans-2,3-dehydroadipyl-CoA.
    Under the separate thermophile conditions, product 4 had 7 Hz couplings supporting
    the cis-3,4 assignment.
  snapshot_sha256: 1c4ee55f3ad3767cf71cf02144ece5effb5110d3503dae3ce17b275134b8c5bb
  support: supports
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: kb740-hydroxy-product
  kind: primary_source
  reference: PMID:11306574
  locator: Zaar et al., pp. 25000–25001, KB740 product fraction 1, Table II compounds
    21 and 22 and Results; pp. 25003–25004 Fig. 8 and discussion.
  summary: KB740 fraction 1 contained 3-hydroxyadipyl-CoA and a tentatively assigned
    3,6-lactone in an estimated 1:2 open-chain-to-lactone ratio after isolation. The
    two possible routes and C3 absolute configuration were unresolved by the reported
    experiment.
  snapshot_sha256: 1c4ee55f3ad3767cf71cf02144ece5effb5110d3503dae3ce17b275134b8c5bb
  support: supports
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: kb740-orf14
  kind: primary_source
  reference: PMID:12399500
  locator: Gescher et al., J. Bacteriol. 184, Table 4, ORF 14 and following thiolase
    comparison row; Results on the predicted ORF 14 product.
  summary: The authors identify ORF 14 as a candidate based on sequence similarity.
    Table 4 includes a 68% identity comparison to the Acinetobacter thiolase. The
    KB740 ORF was not assayed for catalytic activity in this study.
  snapshot_sha256: ed2e8090407ef04071f6849ae83e8065e68d6981f0bc324cb8a0a7ff39144e99
  support: supports
  accessed_at: '2026-12-15T14:31:13.280409Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The record now includes the labeled trans and hydroxy intermediates from
    KB740 and qualifies the terminal ORF 14 thiolase prediction.
  target_ids:
  - MetaCyc:PWY-1361
  evidence_ids:
  - native
  - kb740-trans-product
  - kb740-hydroxy-product
  - kb740-orf14
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The record attributes the trans and open-chain hydroxy intermediates to
    the KB740 extract and distinguishes ORF 14 sequence evidence from direct thiolase
    activity. The 2001 paper names KB740 and prints DSM6869. KB740 extract product
    2 had H-2 at 6.10 ppm and a 15 Hz coupling, supporting trans-2,3-dehydroadipyl-CoA.
    Under the separate thermophile conditions, product 4 had 7 Hz couplings supporting
    the cis-3,4 assignment. KB740 fraction 1 contained 3-hydroxyadipyl-CoA and a tentatively
    assigned 3,6-lactone in an estimated 1:2 open-chain-to-lactone ratio after isolation.
    The two possible routes and C3 absolute configuration were unresolved by the reported
    experiment. The authors identify ORF 14 as a candidate based on sequence similarity.
    Table 4 includes a 68% identity comparison to the Acinetobacter thiolase. The
    KB740 ORF was not assayed for catalytic activity in this study.
  target_ids:
  - MetaCyc:PWY-1361
  evidence_ids:
  - native
  - kb740-trans-product
  - kb740-hydroxy-product
  - kb740-orf14
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: KB740 extracts yield the trans enoyl and 3-hydroxyadipyl intermediates.
    The cis enoyl NMR measurement in the 2001 paper used the thermophile comparator.
    The open-chain product’s absolute configuration and order of formation relative
    to the lactone remain uncertain. ORF 14 has sequence support. Lower isomerase,
    hydratase, dehydrogenase and thiolase activities remain unassigned to directly
    tested KB740 catalysts.
  target_ids:
  - MetaCyc:PWY-1361
  evidence_ids:
  - native
  - kb740-trans-product
  - kb740-hydroxy-product
  - kb740-orf14
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - MetaCyc:PWY-1361
  evidence_ids:
  - projection
findings:
- finding_id: box-lower-catalysts
  issue_key: box-20261212-kb740-lower-catalysts
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: KB740 tracer products and an ORF 14 candidate narrow the four unresolved
    lower Box enzyme assignments
  description: KB740 extracts yield the trans enoyl and 3-hydroxyadipyl intermediates.
    The cis enoyl NMR measurement in the 2001 paper used the thermophile comparator.
    The open-chain product’s absolute configuration and order of formation relative
    to the lactone remain uncertain. ORF 14 has sequence support. Lower isomerase,
    hydratase, dehydrogenase and thiolase activities remain unassigned to directly
    tested KB740 catalysts.
  target_ids:
  - MetaCyc:PWY-1361
  field_paths:
  - reactions
  - mechanistic_edges[chem024]
  - mechanistic_edges[chem028]
  - mechanistic_edges[chem034]
  - mechanistic_edges[chem039]
  evidence_ids:
  - native
  - predecessor
  - kb740-trans-product
  - kb740-hydroxy-product
  - kb740-orf14
  normalization_reason: Retain the predecessor action for direct activity or genetic
    evidence on each lower enzyme. Preserve the observed KB740 intermediates, the
    possible interconversion during workup and the ORF 14 homology prediction as distinct
    observations.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/benzoyl-coa-degradation-i-aerobic.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T193542Z-benzoyl-coa-aerobic-causal-graph
    finding_id: box-lower-catalysts
actions:
- action_id: verify-box-lower-catalysts
  description: Retain the predecessor action for direct activity or genetic evidence
    on each lower enzyme. Preserve the observed KB740 intermediates, the possible
    interconversion during workup and the ORF 14 homology prediction as distinct observations.
  finding_ids:
  - box-lower-catalysts
  target_ids:
  - MetaCyc:PWY-1361
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/benzoyl-coa-degradation-i-aerobic.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify enzyme identity, strain, reaction substrates/products and primary assay
    or genetic evidence for each proposed lower activity.
  - Keep KB740, EbN1, CIB and LB400 evidence separate and save any supported change
    through native history with a successor assessment.
limitations:
- The review used the applied record. The regenerated pathway page and KGX export
  were checked, and the required repository checks passed.
- The native source equation retains the (3S) hydroxy product. The tracer experiment
  measured the carbon skeleton without assigning C3 absolute configuration. The final
  thiolysis was outside this product measurement.
- The 2001 authors print DSM6869 for KB740. The issuer identifier discrepancy, separate
  CIB regulatory evidence, EbN1 context and remaining historical-access gaps retain
  the predecessor boundaries.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261212T193542Z-benzoyl-coa-aerobic-causal-graph
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
