# Scientific successor review of desferrioxamine B biosynthesis

- Review: 20261215T214147Z-desferrioxamine-b-biosynthesis-knowledge-level
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T21:41:42.436852Z
- Finished UTC: 2026-12-15T21:41:47.405889Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The coelicolor DesB hydroxylase and bound-FAD assignments are inferred. The primary FAD experiments used the S. sviceus protein. Comparison of the synthetic construct with the selected coelicolor protein also leaves direct activity and the physiological donor open.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7e93a88214a2a1c81f38f44eff803bf5368e6e35.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-6376 | data/pathways/desferrioxamine-b-biosynthesis.yaml | maintained | desferrioxamine B biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:PWY-6376 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:PWY-6376 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx | passed | True | MetaCyc:PWY-6376 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:PWY-6376 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:PWY-6376 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-6376 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-6376 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-6376 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:PWY-6376 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:PWY-6376 | 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04) |
| git diff --check | passed | True | MetaCyc:PWY-6376 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:PWY-6376.

The coelicolor DesB hydroxylase and bound-FAD assignments are inferred. The primary FAD experiments used the S. sviceus protein. Comparison of the synthetic construct with the selected coelicolor protein also leaves direct activity and the physiological donor open.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:PWY-6376.

The 2012 DesA NP_627012.1 core exactly equals the 480-aa Q9L072 sequence; its T7 tag remains explicit. M145 His6-DesC has a reported 517-bp versus 184-aa discrepancy. The recovered byte-identical 2022 supplement verifies the reported 595-residue Q9L069 core, independently translated optimized coding sequence and 615-residue tagged ScDesD construct. This is a synthetic pET28a construct expressed in E. coli BL21(DE3), not native coelicolor purification or proof of tag cleavage. The three 2023 upstream DesABC cores are not exact coelicolor matches. Original coelicolor model and reviewed identity were compared with the primary S. sviceus construct and assay.

### Explicit predecessor finding reassessment

completeness: concern. Targets: MetaCyc:PWY-6376.

The pathway page and KGX export now distinguish 2 indirect assignments as predictions. The open DesB finding retains both organism and donor scope.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:PWY-6376.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### coelicolor-desb: Selected coelicolor DesB activity and physiological donor remain inferred

major / open / confirmed; issue key: dfob-20261212-coelicolor-desb.

The retained SCO2783 enables edge is a proposed native assignment. The directly inspected S. sviceus study uses a different protein, and the 2023 upstream synthetic DesB core differs from Q9L071. These sources do not directly establish the selected coelicolor catalyst or physiological electron donor.

## Recommended Actions And Acceptance Checks

### resolve-coelicolor-desb

Find and inspect exact SCO2783/Q9L071 catalytic and donor experiments, or document an evidence-supported alternative implementation under the record contract. The recovered 2022 ScDesD construct evidence does not resolve this distinct DesB assignment.

- Retain original source or truthfully described extraction with exact organism, construct and claim locators.
- Do not transfer S. sviceus specificity or sequence-distinct synthetic DesABC properties to coelicolor.
- Write supported changes through native history and save a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/desferrioxamine-b-biosynthesis.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 50 top-level edges, 0 detailed contexts, and 45 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261214T120535Z-desd-2022-construct-evidence-evidence-followup/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The pathway page and KGX export now distinguish 2 indirect assignments as predictions. The open DesB finding retains both organism and donor scope. |
| projection | Final generated record page and KGX export for MetaCyc:PWY-6376; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The 2012 DesA NP_627012.1 core exactly equals the 480-aa Q9L072 sequence; its T7 tag remains explicit. M145 His6-DesC has a reported 517-bp versus 184-aa discrepancy. The recovered byte-identical 2022 supplement verifies the reported 595-residue Q9L069 core, independently translated optimized coding sequence and 615-residue tagged ScDesD construct. This is a synthetic pET28a construct expressed in E. coli BL21(DE3), not native coelicolor purification or proof of tag cleavage. The three 2023 upstream DesABC cores are not exact coelicolor matches. |
| desb-2026-sviceus-boundary | PMID:43135642; DOI:10.1021/acsomega.6c10965; PMC13832135.1; Original Europe PMC XML abstract, sec4.2, sec4.4, sec4.9, sec4.14, sec2.6 and coelicolor context in Introduction; original SHA256 6df38ec2f0a4cd635573be52a473d0839018575ab6ee579a42c232b704fbe31b | supports | The 2026 study tests S. sviceus DesB/variants and S. sviceus substrate-feeding cultures. NADPH-containing in vitro assays and tag-cleaved constructs therefore do not resolve the selected coelicolor Q9L071 catalytic or physiological-donor assignment. |
| sviceus-tag-cleavage | PMID:33784308; Original article methods and results, sections sec003 and sec011. The sequence and preparation are identified as SSEG_08523. | supports | The experiments identify a S. sviceus enzyme and its preparation. This distinguishes the primary construct from the proposed coelicolor protein. |

## Limits And Additional Notes

- A second software agent independently checked the revised scientific claims and graph projection.
- The exact coelicolor DesB catalytic and physiological donor assignments remain inferred; S. sviceus assays and sequence-distinct 2023 DesABC constructs do not resolve them.
- The recovered byte-identical 2022 supplement verifies the reported 595-residue Q9L069 core, independently translated optimized coding sequence and 615-residue tagged ScDesD construct. This is a synthetic pET28a construct expressed in E. coli BL21(DE3), not native coelicolor purification or proof of tag cleavage.
- DesC 517-bp gene versus 184-aa native-entry discrepancy remains unresolved.
- The final two-ATP net is supported by successive-adenylation models and formal balance, not a direct ATP:product coupling measurement.
- DesA primary PDF is represented by inspected indexed results/methods, not original PDF bytes.
- Only explicitly successful library receipts establish shared publication.
- Retain the open DesB finding and distinguish the sviceus protein and the sequence-distinct 2023 upstream DesABC preparation.
- Retain the DesC 517-bp versus 184-aa discrepancy and source-scoped assembly limits.
- The two-ATP net remains a model-supported formal equation, not a direct coupling measurement.
- The synthetic construct and E. coli host do not establish native coelicolor purification or tag cleavage.
- The selected 2026 SsDesB source was read for organism, preparation and assay boundaries; other Results, original figure pixels, supplementary files and full construct sequences were not examined or transferred to coelicolor.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214147Z-desferrioxamine-b-biosynthesis-knowledge-level
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of desferrioxamine B biosynthesis
started_at: '2026-12-15T21:41:42.436852Z'
finished_at: '2026-12-15T21:41:47.405889Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent curated and reassessed the pathway; no independent
    or human approval is claimed.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: needs_curation
scientific_review: true
summary: The coelicolor DesB hydroxylase and bound-FAD assignments are inferred. The
  primary FAD experiments used the S. sviceus protein. Comparison of the synthetic
  construct with the selected coelicolor protein also leaves direct activity and the
  physiological donor open.
source:
  git_revision: 7e93a88214a2a1c81f38f44eff803bf5368e6e35
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: c495577457528ccae271d3648fed8d33a6f695d29c10f37876f6f9ab7cb02a39
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 18d280aa3c0d9dc6d5b7c49419e117bc7b524739a0deba7835ab42a7b8ee80c2
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 01dac66c338590c04b9cdb43d6a148ceae7e189c0d6e703bfea5cad34f99b1b9
    role: context
  - path: data/pathways/desferrioxamine-b-biosynthesis.yaml
    sha256: e1bed79c9c18c3d23dbf097b52c742eccf105d922005d98864eb8ad024a8d938
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
    sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
    role: context
  - path: reviews/structured/20261214T120535Z-desd-2022-construct-evidence-evidence-followup/review.yaml
    sha256: 81a8ed3592133a7210ef0e1c03f902093b36c1d5a58d56e3b0460a6c8c771b37
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: d74a41ee95659b8c2beab578e29f63568b8dfe761f050faabde27c1c4a9f9856
    role: context
  - path: src/pathwaymech/reaction_mechanisms.py
    sha256: 6b9efe0e147ba6356fd7a686bbc8f6325902224f15bcf62ee08a974c37a28d07
    role: context
  - path: src/pathwaymech/schema.py
    sha256: 6bb972fb00127699599edb26c21c5b5115dc5bbb8e20597e218c0e34fa5fba17
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: d34c1af555125f17f65b91beb47fd16d3ecf69cbaa7ebda5acbacf0d1d28077b
    role: context
targets:
- target_id: MetaCyc:PWY-6376
  path: data/pathways/desferrioxamine-b-biosynthesis.yaml
  label: desferrioxamine B biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/desferrioxamine-b-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-6376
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
  - MetaCyc:PWY-6376
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6376
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6376
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6376
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6376
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6376
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6376
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6376
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6376
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04)
  target_ids:
  - MetaCyc:PWY-6376
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-6376
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/desferrioxamine-b-biosynthesis.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: e1bed79c9c18c3d23dbf097b52c742eccf105d922005d98864eb8ad024a8d938
  summary: The current native record has 50 top-level edges, 0 detailed contexts,
    and 45 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261214T120535Z-desd-2022-construct-evidence-evidence-followup/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: context_only
  snapshot_sha256: 81a8ed3592133a7210ef0e1c03f902093b36c1d5a58d56e3b0460a6c8c771b37
  summary: The pathway page and KGX export now distinguish 2 indirect assignments
    as predictions. The open DesB finding retains both organism and donor scope.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:PWY-6376
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  summary: Complete candidate projection reading and lossless comparison followed
    by every final residual and new history. Target KGX edges, nested contexts, evidence,
    qualifiers and coefficients match the native record; unrelated records and mappings
    remain unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings; implementation scope and source-access limits.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
  summary: The 2012 DesA NP_627012.1 core exactly equals the 480-aa Q9L072 sequence;
    its T7 tag remains explicit. M145 His6-DesC has a reported 517-bp versus 184-aa
    discrepancy. The recovered byte-identical 2022 supplement verifies the reported
    595-residue Q9L069 core, independently translated optimized coding sequence and
    615-residue tagged ScDesD construct. This is a synthetic pET28a construct expressed
    in E. coli BL21(DE3), not native coelicolor purification or proof of tag cleavage.
    The three 2023 upstream DesABC cores are not exact coelicolor matches.
- evidence_id: desb-2026-sviceus-boundary
  kind: primary_source
  reference: PMID:43135642; DOI:10.1021/acsomega.6c10965; PMC13832135.1
  locator: Original Europe PMC XML abstract, sec4.2, sec4.4, sec4.9, sec4.14, sec2.6
    and coelicolor context in Introduction; original SHA256 6df38ec2f0a4cd635573be52a473d0839018575ab6ee579a42c232b704fbe31b
  support: supports
  summary: The 2026 study tests S. sviceus DesB/variants and S. sviceus substrate-feeding
    cultures. NADPH-containing in vitro assays and tag-cleaved constructs therefore
    do not resolve the selected coelicolor Q9L071 catalytic or physiological-donor
    assignment.
  snapshot_sha256: 6df38ec2f0a4cd635573be52a473d0839018575ab6ee579a42c232b704fbe31b
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: sviceus-tag-cleavage
  kind: primary_source
  reference: PMID:33784308
  locator: Original article methods and results, sections sec003 and sec011. The sequence
    and preparation are identified as SSEG_08523.
  snapshot_sha256: 65eff35c4cf612dc2cba832e64932c93ef3653471f4d755ef7417da4f203c9bb
  support: supports
  summary: The experiments identify a S. sviceus enzyme and its preparation. This
    distinguishes the primary construct from the proposed coelicolor protein.
  accessed_at: '2026-12-15T21:41:47.405889Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The coelicolor DesB hydroxylase and bound-FAD assignments are inferred.
    The primary FAD experiments used the S. sviceus protein. Comparison of the synthetic
    construct with the selected coelicolor protein also leaves direct activity and
    the physiological donor open.
  target_ids:
  - MetaCyc:PWY-6376
  evidence_ids:
  - native
  - desb-2026-sviceus-boundary
  - sviceus-tag-cleavage
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The 2012 DesA NP_627012.1 core exactly equals the 480-aa Q9L072 sequence;
    its T7 tag remains explicit. M145 His6-DesC has a reported 517-bp versus 184-aa
    discrepancy. The recovered byte-identical 2022 supplement verifies the reported
    595-residue Q9L069 core, independently translated optimized coding sequence and
    615-residue tagged ScDesD construct. This is a synthetic pET28a construct expressed
    in E. coli BL21(DE3), not native coelicolor purification or proof of tag cleavage.
    The three 2023 upstream DesABC cores are not exact coelicolor matches. Original
    coelicolor model and reviewed identity were compared with the primary S. sviceus
    construct and assay.
  target_ids:
  - MetaCyc:PWY-6376
  evidence_ids:
  - native
  - desb-2026-sviceus-boundary
  - sviceus-tag-cleavage
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: The pathway page and KGX export now distinguish 2 indirect assignments
    as predictions. The open DesB finding retains both organism and donor scope.
  target_ids:
  - MetaCyc:PWY-6376
  evidence_ids:
  - native
  - desb-2026-sviceus-boundary
  - sviceus-tag-cleavage
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - MetaCyc:PWY-6376
  evidence_ids:
  - projection
findings:
- finding_id: coelicolor-desb
  issue_key: dfob-20261212-coelicolor-desb
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Selected coelicolor DesB activity and physiological donor remain inferred
  description: The retained SCO2783 enables edge is a proposed native assignment.
    The directly inspected S. sviceus study uses a different protein, and the 2023
    upstream synthetic DesB core differs from Q9L071. These sources do not directly
    establish the selected coelicolor catalyst or physiological electron donor.
  target_ids:
  - MetaCyc:PWY-6376
  field_paths:
  - mechanistic_edges
  - references
  evidence_ids:
  - native
  - desb-2026-sviceus-boundary
  - sviceus-tag-cleavage
  - predecessor
  normalization_reason: The coelicolor catalyst and cofactor assignments rest on indirect
    evidence.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/desferrioxamine-b-biosynthesis.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261213T161214Z-desferrioxamine-b-causal-graph
    finding_id: coelicolor-desb
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T120535Z-desd-2022-construct-evidence-evidence-followup
    finding_id: coelicolor-desb
actions:
- action_id: resolve-coelicolor-desb
  description: Find and inspect exact SCO2783/Q9L071 catalytic and donor experiments,
    or document an evidence-supported alternative implementation under the record
    contract. The recovered 2022 ScDesD construct evidence does not resolve this distinct
    DesB assignment.
  finding_ids:
  - coelicolor-desb
  target_ids:
  - MetaCyc:PWY-6376
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/desferrioxamine-b-biosynthesis.yaml
    role: maintained pathway record
  acceptance_checks:
  - Retain original source or truthfully described extraction with exact organism,
    construct and claim locators.
  - Do not transfer S. sviceus specificity or sequence-distinct synthetic DesABC properties
    to coelicolor.
  - Write supported changes through native history and save a successor scientific
    assessment.
limitations:
- A second software agent independently checked the revised scientific claims and
  graph projection.
- The exact coelicolor DesB catalytic and physiological donor assignments remain inferred;
  S. sviceus assays and sequence-distinct 2023 DesABC constructs do not resolve them.
- The recovered byte-identical 2022 supplement verifies the reported 595-residue Q9L069
  core, independently translated optimized coding sequence and 615-residue tagged
  ScDesD construct. This is a synthetic pET28a construct expressed in E. coli BL21(DE3),
  not native coelicolor purification or proof of tag cleavage.
- DesC 517-bp gene versus 184-aa native-entry discrepancy remains unresolved.
- The final two-ATP net is supported by successive-adenylation models and formal balance,
  not a direct ATP:product coupling measurement.
- DesA primary PDF is represented by inspected indexed results/methods, not original
  PDF bytes.
- Only explicitly successful library receipts establish shared publication.
- Retain the open DesB finding and distinguish the sviceus protein and the sequence-distinct
  2023 upstream DesABC preparation.
- Retain the DesC 517-bp versus 184-aa discrepancy and source-scoped assembly limits.
- The two-ATP net remains a model-supported formal equation, not a direct coupling
  measurement.
- The synthetic construct and E. coli host do not establish native coelicolor purification
  or tag cleavage.
- The selected 2026 SsDesB source was read for organism, preparation and assay boundaries;
  other Results, original figure pixels, supplementary files and full construct sequences
  were not examined or transferred to coelicolor.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261214T120535Z-desd-2022-construct-evidence-evidence-followup
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
