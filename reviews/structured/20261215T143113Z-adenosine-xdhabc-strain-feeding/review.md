# Scientific successor review of adenosine nucleotides degradation II

- Review: 20261215T143113Z-adenosine-xdhabc-strain-feeding
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T14:30:40.269880Z
- Finished UTC: 2026-12-15T14:31:13.280409Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The two putative XdhABC assignments now distinguish hypoxanthine feeding in a recombinant BW25113(F′) host from endogenous xanthine consumption in MG1655. All 106 directed edges and 30 explicit coefficients persist. Physiological electron acceptor and purified cofactor identity remain unresolved.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 55efc0b5d23d60b71dfcc3681438f9ff54771012.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:SALVADEHYPOX-PWY | data/pathways/adenosine-nucleotides-degradation-ii.yaml | maintained | adenosine nucleotides degradation II |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:SALVADEHYPOX-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:SALVADEHYPOX-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx | passed | True | MetaCyc:SALVADEHYPOX-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:SALVADEHYPOX-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:SALVADEHYPOX-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:SALVADEHYPOX-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:SALVADEHYPOX-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:SALVADEHYPOX-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:SALVADEHYPOX-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:SALVADEHYPOX-PWY | 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43) |
| git diff --check | passed | True | MetaCyc:SALVADEHYPOX-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:SALVADEHYPOX-PWY.

The two putative XdhABC assignments now distinguish hypoxanthine feeding in a recombinant BW25113(F′) host from endogenous xanthine consumption in MG1655. All 106 directed edges and 30 explicit coefficients persist. Physiological electron acceptor and purified cofactor identity remain unresolved.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:SALVADEHYPOX-PWY.

Zhang et al. identify MG1655 as the gene donor and BW25113(F′) as the whole-cell assay host. The three test constructs with little conversion gave 63.6–75.0 mg/L xanthine against an empty-vector result of 68.7 mg/L. The authors report appreciable urate production for the KT2440 comparator alone. These observations bound the assigned E. coli activities without identifying an individual enzyme rate. The 2022 experiment starts with hypoxanthine. The earlier W3110 genetics, the 2025 native MG1655 xanthine-feeding deletion comparison, and the MocA cofactor genetics in the predecessor answer different questions. The source-defined oxidative equations retain their exact material roles.

### Explicit predecessor finding reassessment

completeness: concern. Targets: MetaCyc:SALVADEHYPOX-PWY.

Keep the prior XdhABC issue open. The controlled feeding assay supplies comparative strain-level evidence for one plausible route and does not resolve acceptor preference, complex assembly or cofactor identity.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:SALVADEHYPOX-PWY.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### xdhabc-physiological-support: Physiological acceptor and cofactor of E. coli XdhABC remain unresolved

major / open / confirmed; issue key: adenosine-degradation-bacteria-20261213-xdhabc-physiological-support.

Evidence now distinguishes a negative whole-cell MG1655-gene construct comparison in hypoxanthine-fed BW25113(F′) from positive xdhA-dependent xanthine consumption in anaerobic MG1655. Neither isolates the active complex, tests its electron acceptor or establishes its bound molybdenum cofactor.

## Recommended Actions And Acceptance Checks

### resolve-xdhabc-physiological-support

Find a direct acceptor or cofactor measurement on native or verified reconstituted E. coli XdhABC. Keep strain, input substrate and readout explicit when comparing purified-protein, feeding and deletion experiments.

- Retain exact inspected source bytes, claim-specific locators and preparation or structure identity.
- Write supported changes through native history and save a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/adenosine-nucleotides-degradation-ii.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 106 top-level edges, 0 detailed contexts, and 50 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261215T000111Z-adenosine-degradation-bacteria-causal-graph/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Keep the prior XdhABC issue open. The controlled feeding assay supplies comparative strain-level evidence for one plausible route and does not resolve acceptor preference, complex assembly or cofactor identity. |
| projection | Final generated record page and KGX export for MetaCyc:SALVADEHYPOX-PWY; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | Zhang et al. identify MG1655 as the gene donor and BW25113(F′) as the whole-cell assay host. The three test constructs with little conversion gave 63.6–75.0 mg/L xanthine against an empty-vector result of 68.7 mg/L. The authors report appreciable urate production for the KT2440 comparator alone. These observations bound the assigned E. coli activities without identifying an individual enzyme rate. |
| mg1655-feeding | PMID:35488433; DOI:10.1002/bit.28126; Wiley original publisher PDF, Methods §§2.2–2.3, strain and plasmid entries in Table 1, Results §3.1 on pp. 2523–2524, and original Figure 3 pixels. | supports | The MG1655 xdhABC construct gave control-level xanthine in a whole-cell hypoxanthine-feeding assay. The positive comparator used P. putida genes. The overall readout did not isolate the second reaction or test the physiological electron acceptor. |

## Limits And Additional Notes

- Scientific self-review. Supplementary Figure S4 was not available for direct inspection. The range for the three constructs comes from the main text, so an individual value is not assigned to ZFJ13.
- The whole-cell experiment did not assay purified XdhABC, an isolated xanthine-fed second step, assembly, cofactors, NAD preference or a physiological electron partner.
- The 2022 result does not measure all culture conditions. Protein and cofactor assignments in the immutable predecessor retain their original evidence grades.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T143113Z-adenosine-xdhabc-strain-feeding
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of adenosine nucleotides degradation II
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
summary: The two putative XdhABC assignments now distinguish hypoxanthine feeding
  in a recombinant BW25113(F′) host from endogenous xanthine consumption in MG1655.
  All 106 directed edges and 30 explicit coefficients persist. Physiological electron
  acceptor and purified cofactor identity remain unresolved.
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
  - path: data/pathways/adenosine-nucleotides-degradation-ii.yaml
    sha256: 574efd50f99214894f2c1d7b0470a7c7a54cfb8c78553a7c75336b6247ce2dc1
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: e72f447ca03b947a1f9176a72c3fed1f6e7592ace95007b2a74c115c58d6a6d9
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json
    sha256: e1aea8e288fa8f0c740aef564725c06560b3eec3a5b4525a28e69ac3a168926e
    role: context
  - path: reviews/structured/20261215T000111Z-adenosine-degradation-bacteria-causal-graph/review.yaml
    sha256: 373db9fa36f0ab53837b3a0a08d63851a9f6e13779e71b9709c8569c0da22078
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
- target_id: MetaCyc:SALVADEHYPOX-PWY
  path: data/pathways/adenosine-nucleotides-degradation-ii.yaml
  label: adenosine nucleotides degradation II
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/adenosine-nucleotides-degradation-ii.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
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
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43)
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/adenosine-nucleotides-degradation-ii.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: supports
  snapshot_sha256: 574efd50f99214894f2c1d7b0470a7c7a54cfb8c78553a7c75336b6247ce2dc1
  summary: The current native record has 106 top-level edges, 0 detailed contexts,
    and 50 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T000111Z-adenosine-degradation-bacteria-causal-graph/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: context_only
  snapshot_sha256: 373db9fa36f0ab53837b3a0a08d63851a9f6e13779e71b9709c8569c0da22078
  summary: Keep the prior XdhABC issue open. The controlled feeding assay supplies
    comparative strain-level evidence for one plausible route and does not resolve
    acceptor preference, complex assembly or cofactor identity.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:SALVADEHYPOX-PWY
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
  summary: Zhang et al. identify MG1655 as the gene donor and BW25113(F′) as the whole-cell
    assay host. The three test constructs with little conversion gave 63.6–75.0 mg/L
    xanthine against an empty-vector result of 68.7 mg/L. The authors report appreciable
    urate production for the KT2440 comparator alone. These observations bound the
    assigned E. coli activities without identifying an individual enzyme rate.
- evidence_id: mg1655-feeding
  kind: primary_source
  reference: PMID:35488433; DOI:10.1002/bit.28126
  snapshot_sha256: 60a8afafb8f2c0ba830e7294cb9e0bf0f888c559368a7943be61a8288e68dc9c
  locator: Wiley original publisher PDF, Methods §§2.2–2.3, strain and plasmid entries
    in Table 1, Results §3.1 on pp. 2523–2524, and original Figure 3 pixels.
  support: supports
  summary: The MG1655 xdhABC construct gave control-level xanthine in a whole-cell
    hypoxanthine-feeding assay. The positive comparator used P. putida genes. The
    overall readout did not isolate the second reaction or test the physiological
    electron acceptor.
  accessed_at: '2026-12-15T14:31:13.280409Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The two putative XdhABC assignments now distinguish hypoxanthine feeding
    in a recombinant BW25113(F′) host from endogenous xanthine consumption in MG1655.
    All 106 directed edges and 30 explicit coefficients persist. Physiological electron
    acceptor and purified cofactor identity remain unresolved.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
  evidence_ids:
  - native
  - mg1655-feeding
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Zhang et al. identify MG1655 as the gene donor and BW25113(F′) as the whole-cell
    assay host. The three test constructs with little conversion gave 63.6–75.0 mg/L
    xanthine against an empty-vector result of 68.7 mg/L. The authors report appreciable
    urate production for the KT2440 comparator alone. These observations bound the
    assigned E. coli activities without identifying an individual enzyme rate. The
    2022 experiment starts with hypoxanthine. The earlier W3110 genetics, the 2025
    native MG1655 xanthine-feeding deletion comparison, and the MocA cofactor genetics
    in the predecessor answer different questions. The source-defined oxidative equations
    retain their exact material roles.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
  evidence_ids:
  - native
  - mg1655-feeding
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Keep the prior XdhABC issue open. The controlled feeding assay supplies
    comparative strain-level evidence for one plausible route and does not resolve
    acceptor preference, complex assembly or cofactor identity.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
  evidence_ids:
  - native
  - mg1655-feeding
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
  evidence_ids:
  - projection
findings:
- finding_id: xdhabc-physiological-support
  issue_key: adenosine-degradation-bacteria-20261213-xdhabc-physiological-support
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Physiological acceptor and cofactor of E. coli XdhABC remain unresolved
  description: Evidence now distinguishes a negative whole-cell MG1655-gene construct
    comparison in hypoxanthine-fed BW25113(F′) from positive xdhA-dependent xanthine
    consumption in anaerobic MG1655. Neither isolates the active complex, tests its
    electron acceptor or establishes its bound molybdenum cofactor.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
  field_paths:
  - mechanistic_edges
  - references
  evidence_ids:
  - native
  - mg1655-feeding
  - predecessor
  normalization_reason: A strain-level product readout cannot determine turnover,
    acceptor identity or cofactor occupancy for the purified complex.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/adenosine-nucleotides-degradation-ii.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T000111Z-adenosine-degradation-bacteria-causal-graph
    finding_id: xdhabc-physiological-support
actions:
- action_id: resolve-xdhabc-physiological-support
  description: Find a direct acceptor or cofactor measurement on native or verified
    reconstituted E. coli XdhABC. Keep strain, input substrate and readout explicit
    when comparing purified-protein, feeding and deletion experiments.
  finding_ids:
  - xdhabc-physiological-support
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/adenosine-nucleotides-degradation-ii.yaml
    role: maintained pathway record
  acceptance_checks:
  - Retain exact inspected source bytes, claim-specific locators and preparation or
    structure identity.
  - Write supported changes through native history and save a successor scientific
    review.
limitations:
- Scientific self-review. Supplementary Figure S4 was not available for direct inspection.
  The range for the three constructs comes from the main text, so an individual value
  is not assigned to ZFJ13.
- The whole-cell experiment did not assay purified XdhABC, an isolated xanthine-fed
  second step, assembly, cofactors, NAD preference or a physiological electron partner.
- The 2022 result does not measure all culture conditions. Protein and cofactor assignments
  in the immutable predecessor retain their original evidence grades.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T000111Z-adenosine-degradation-bacteria-causal-graph
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
