# Scientific successor review of L-threonine degradation III (to methylglyoxal)

- Review: 20261215T184330Z-threonine-sbd76-aminoacetone
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T18:43:15.650707Z
- Finished UTC: 2026-12-15T18:43:30.030763Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The threonine III graph now places the historical TynA hypothesis on reaction membership and removes its unsupported affirmative catalyst triple. The original K-12 growth curves and extract assays distinguish a trace extracellular aminoacetone pool from demonstrated terminal turnover.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 8d16bfe68a3c27297fe81cd5b11a8676d5192330.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:THRDLCTCAT-PWY | data/pathways/l-threonine-degradation-iii.yaml | maintained | L-threonine degradation III (to methylglyoxal) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:THRDLCTCAT-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:THRDLCTCAT-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/kgx | passed | True | MetaCyc:THRDLCTCAT-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:THRDLCTCAT-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:THRDLCTCAT-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:THRDLCTCAT-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:THRDLCTCAT-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:THRDLCTCAT-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:THRDLCTCAT-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:THRDLCTCAT-PWY | 8405 passed, 3 skipped, 22 warnings in 5736.90s (1:35:36) |
| git diff --check | passed | True | MetaCyc:THRDLCTCAT-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:THRDLCTCAT-PWY.

The threonine III graph now places the historical TynA hypothesis on reaction membership and removes its unsupported affirmative catalyst triple. The original K-12 growth curves and extract assays distinguish a trace extracellular aminoacetone pool from demonstrated terminal turnover.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:THRDLCTCAT-PWY.

All three formal reactions, all material coefficients, all other graph triples, the source mappings, and all construct qualifiers are preserved. Four retained edges carry preparation-specific evidence or corrected source scope. The original eight-page paper and one-page correction identify the SBD-76 strain, medium observations, extract measurements and conditional negative tests. EcoCyc’s enzyme source and pathway comment unambiguously qualify the terminal association.

### Explicit predecessor finding reassessment

completeness: concern. Targets: MetaCyc:THRDLCTCAT-PWY.

Retain the major terminal-pathway finding. The new observations establish threonine-associated aminoacetone production and extracellular occurrence in the mutant. An identified E. coli oxidase, direct relevant product measurements, and substrate transfer to the periplasm remain unresolved.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:THRDLCTCAT-PWY.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### terminal-pathway-evidence: The source-defined terminal step remains experimentally unverified in E. coli

major / open / confirmed; issue key: threonine-degradation-iii-terminal-evidence-20261213.

The affirmative TynA catalyst triple is removed, and EcoCyc’s hypothesis and evidence code remain attached to the terminal reaction’s membership. The SBD-76 medium accumulated a small aminoacetone pool during threonine consumption. W-1485 and mutant growth and extract experiments provide no direct TynA substrate, oxidation product or periplasmic-transfer measurement. The complete terminal route remains unresolved.

## Recommended Actions And Acceptance Checks

### resolve-terminal-step

Seek a strain-identified E. coli enzyme/substrate assay with directly measured terminal products and evidence of substrate delivery. Preserve both the measured SBD-76 observations and the EcoCyc hypothesis at their actual scopes.

- Verify exact organism, enzyme identity, substrate/product measurement and preparation.
- Distinguish named enzyme activity from washed-cell oxygen consumption in another organism.
- Resolve or explicitly retain the compartment-transfer gap.
- Repeat native curation, required gates and scientific review after any supported change.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/l-threonine-degradation-iii.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 110 top-level edges, 0 detailed contexts, and 84 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261214T094359Z-threonine-degradation-iii-bacteria-causal-graph/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Retain the major terminal-pathway finding. The new observations establish threonine-associated aminoacetone production and extracellular occurrence in the mutant. An identified E. coli oxidase, direct relevant product measurements, and substrate transfer to the periplasm remain unresolved. |
| projection | Final generated record page and KGX export for MetaCyc:THRDLCTCAT-PWY; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post30-thirteen-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | All three formal reactions, all material coefficients, all other graph triples, the source mappings, and all construct qualifiers are preserved. Four retained edges carry preparation-specific evidence or corrected source scope. |
| sbd-p273 | PMID:6413491; Printed p. 273, abstract and bacterial strains. | supports | SBD-76 was selected from K-12 W-1485. The authors describe its extracellular aminoacetone observation separately from their extract conversion measurements. |
| sbd-p276 | PMID:6413491; Printed p. 276, Results and Table 3. | supports | SBD-76 culture media under two threonine conditions contained aminoacetone. The separate time-course narrative reports micromolar aminoacetone and millimolar glycine. |
| sbd-p277 | PMID:6413491; Printed p. 277, Fig. 1 caption, aminoacetone-utilization Results and Table 4. | supports | Figure 1 explicitly measures material in the medium. The separate parent and mutant preparations showed no detectable aminoacetone depletion. Omitting CoA from a mutant extract shifted product formation towards aminoacetone. |
| sbd-p278 | PMID:6413491; Printed p. 278, Discussion, threonine catabolism in SBD-76. | supports | The authors interpret the growth and extract results as evidence that aminoacetone accumulated as a by-product of threonine catabolism under the tested conditions. |
| sbd-correction | DOI:10.1128/jb.158.1.396-396.1984; Authors’ correction, p. 396, complete notice. | supports | The authors distinguish their mutant and quantitative extract assay from the separately derived cells in the earlier study. |
| sbd-enz | EcoCyc:AMACETOXID-ENZRXN; Enzymatic-Reaction/enzyme and evidence code EV-AS-NAS. | supports | EcoCyc records the TynA association as a hypothesis. This source assertion is retained on the pathway-membership edge. |
| sbd-pw | EcoCyc:THRDLCTCAT-PWY; Pathway/comment and AMACETOXID-RXN reaction entry. | supports | The source includes the terminal reaction in the proposed route and explicitly qualifies its E. coli enzyme assignment. |

## Limits And Additional Notes

- The aminoacetone measurements do not resolve protonation state, a transporter or the periplasmic pool. The charged chemical term comes from the formal Rhea equations.
- The negative growth and colorimetric extract results are limited to the tested material and conditions. They do not measure purified TynA activity.
- The complete E. coli route to methylglyoxal is source-defined and still lacks direct terminal enzymology.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T184330Z-threonine-sbd76-aminoacetone
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of L-threonine degradation III (to methylglyoxal)
started_at: '2026-12-15T18:43:15.650707Z'
finished_at: '2026-12-15T18:43:30.030763Z'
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
summary: The threonine III graph now places the historical TynA hypothesis on reaction
  membership and removes its unsupported affirmative catalyst triple. The original
  K-12 growth curves and extract assays distinguish a trace extracellular aminoacetone
  pool from demonstrated terminal turnover.
source:
  git_revision: 8d16bfe68a3c27297fe81cd5b11a8676d5192330
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 38dc8dd0f81b9809c1825bdf76c95073783616eaaffd4b5466e46342bbf9af97
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: c3b70421a052a02991122088f236e35bd4766cdbc5e3a7b6b7c0f6c5f81921d7
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: a22108341dfec5720b243e7ee1b1750bc8ecbda1f953d9929648eb5cffe0b67c
    role: context
  - path: data/pathways/l-threonine-degradation-iii.yaml
    sha256: 248d393f9061ee6e3c2c7b207bfa98c14bf4959c896615d49afb8d5e4536039b
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: e72f447ca03b947a1f9176a72c3fed1f6e7592ace95007b2a74c115c58d6a6d9
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post30-thirteen-followup.json
    sha256: 5b42c6dfa2186611eba1cc17fc3d5b363885a181769302d6cecff07e8c3f5bc6
    role: context
  - path: reviews/structured/20261214T094359Z-threonine-degradation-iii-bacteria-causal-graph/review.yaml
    sha256: caee60b37feb44d8a35ddf4f5ef00292cf37f20cf18e6da0062d09a26b24e86b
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
- target_id: MetaCyc:THRDLCTCAT-PWY
  path: data/pathways/l-threonine-degradation-iii.yaml
  label: L-threonine degradation III (to methylglyoxal)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-threonine-degradation-iii.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:THRDLCTCAT-PWY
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
  - MetaCyc:THRDLCTCAT-PWY
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8405 passed, 3 skipped, 22 warnings in 5736.90s (1:35:36)
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/l-threonine-degradation-iii.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T18:43:30.030763Z'
  support: supports
  snapshot_sha256: 248d393f9061ee6e3c2c7b207bfa98c14bf4959c896615d49afb8d5e4536039b
  summary: The current native record has 110 top-level edges, 0 detailed contexts,
    and 84 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261214T094359Z-threonine-degradation-iii-bacteria-causal-graph/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T18:43:30.030763Z'
  support: context_only
  snapshot_sha256: caee60b37feb44d8a35ddf4f5ef00292cf37f20cf18e6da0062d09a26b24e86b
  summary: Retain the major terminal-pathway finding. The new observations establish
    threonine-associated aminoacetone production and extracellular occurrence in the
    mutant. An identified E. coli oxidase, direct relevant product measurements, and
    substrate transfer to the periplasm remain unresolved.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:THRDLCTCAT-PWY
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post30-thirteen/final-output-checks.json
  accessed_at: '2026-12-15T18:43:30.030763Z'
  support: supports
  summary: Complete candidate projection reading and lossless comparison followed
    by every final residual and new history. Target KGX edges, nested contexts, evidence,
    qualifiers and coefficients match the native record; unrelated records and mappings
    remain unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/microbial-evidence-post30-thirteen-followup.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings; implementation scope and source-access limits.
  accessed_at: '2026-12-15T18:43:30.030763Z'
  support: supports
  snapshot_sha256: 5b42c6dfa2186611eba1cc17fc3d5b363885a181769302d6cecff07e8c3f5bc6
  summary: All three formal reactions, all material coefficients, all other graph
    triples, the source mappings, and all construct qualifiers are preserved. Four
    retained edges carry preparation-specific evidence or corrected source scope.
- evidence_id: sbd-p273
  kind: primary_source
  reference: PMID:6413491
  locator: Printed p. 273, abstract and bacterial strains.
  summary: SBD-76 was selected from K-12 W-1485. The authors describe its extracellular
    aminoacetone observation separately from their extract conversion measurements.
  support: supports
  snapshot_sha256: eb47b1920a2f3114860209ce63416e1b2a141d795718dc88dd48b4e514f8d8bb
  accessed_at: '2026-12-15T18:43:30.030763Z'
- evidence_id: sbd-p276
  kind: primary_source
  reference: PMID:6413491
  locator: Printed p. 276, Results and Table 3.
  summary: SBD-76 culture media under two threonine conditions contained aminoacetone.
    The separate time-course narrative reports micromolar aminoacetone and millimolar
    glycine.
  support: supports
  snapshot_sha256: dfc3a688f9f7c4f8554e1cf9f958a67574843a27a4016219b38837263cd357b0
  accessed_at: '2026-12-15T18:43:30.030763Z'
- evidence_id: sbd-p277
  kind: primary_source
  reference: PMID:6413491
  locator: Printed p. 277, Fig. 1 caption, aminoacetone-utilization Results and Table
    4.
  summary: Figure 1 explicitly measures material in the medium. The separate parent
    and mutant preparations showed no detectable aminoacetone depletion. Omitting
    CoA from a mutant extract shifted product formation towards aminoacetone.
  support: supports
  snapshot_sha256: 9d22c6d3409d808e83165ea01b3a06749a418df3325f9050c3185054e999adc6
  accessed_at: '2026-12-15T18:43:30.030763Z'
- evidence_id: sbd-p278
  kind: primary_source
  reference: PMID:6413491
  locator: Printed p. 278, Discussion, threonine catabolism in SBD-76.
  summary: The authors interpret the growth and extract results as evidence that aminoacetone
    accumulated as a by-product of threonine catabolism under the tested conditions.
  support: supports
  snapshot_sha256: 21c04478709c33d67c1437fbd3c0993d4424f4d832ca55dcf8a394c05e14d7b0
  accessed_at: '2026-12-15T18:43:30.030763Z'
- evidence_id: sbd-correction
  kind: primary_source
  reference: DOI:10.1128/jb.158.1.396-396.1984
  locator: Authors’ correction, p. 396, complete notice.
  summary: The authors distinguish their mutant and quantitative extract assay from
    the separately derived cells in the earlier study.
  support: supports
  snapshot_sha256: 41a73c7c7a8e28bcc7f27fb9aeb1a5083ba8bc9dcc2197e0c36e6f92061d4f95
  accessed_at: '2026-12-15T18:43:30.030763Z'
- evidence_id: sbd-enz
  kind: database
  reference: EcoCyc:AMACETOXID-ENZRXN
  locator: Enzymatic-Reaction/enzyme and evidence code EV-AS-NAS.
  summary: EcoCyc records the TynA association as a hypothesis. This source assertion
    is retained on the pathway-membership edge.
  support: supports
  snapshot_sha256: 97bbbc8306cb29a7d719b868b2a190ae6bfc6d23363fcfcd1b6ffa3c1d4f7717
  accessed_at: '2026-12-15T18:43:30.030763Z'
- evidence_id: sbd-pw
  kind: database
  reference: EcoCyc:THRDLCTCAT-PWY
  locator: Pathway/comment and AMACETOXID-RXN reaction entry.
  summary: The source includes the terminal reaction in the proposed route and explicitly
    qualifies its E. coli enzyme assignment.
  support: supports
  snapshot_sha256: f42b5687ed3db643d4005f398107a2d1c6736963010bb8d53ead9934d9d65f0d
  accessed_at: '2026-12-15T18:43:30.030763Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The threonine III graph now places the historical TynA hypothesis on reaction
    membership and removes its unsupported affirmative catalyst triple. The original
    K-12 growth curves and extract assays distinguish a trace extracellular aminoacetone
    pool from demonstrated terminal turnover.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
  evidence_ids:
  - native
  - sbd-p273
  - sbd-p276
  - sbd-p277
  - sbd-p278
  - sbd-correction
  - sbd-enz
  - sbd-pw
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: All three formal reactions, all material coefficients, all other graph
    triples, the source mappings, and all construct qualifiers are preserved. Four
    retained edges carry preparation-specific evidence or corrected source scope.
    The original eight-page paper and one-page correction identify the SBD-76 strain,
    medium observations, extract measurements and conditional negative tests. EcoCyc’s
    enzyme source and pathway comment unambiguously qualify the terminal association.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
  evidence_ids:
  - native
  - sbd-p273
  - sbd-p276
  - sbd-p277
  - sbd-p278
  - sbd-correction
  - sbd-enz
  - sbd-pw
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Retain the major terminal-pathway finding. The new observations establish
    threonine-associated aminoacetone production and extracellular occurrence in the
    mutant. An identified E. coli oxidase, direct relevant product measurements, and
    substrate transfer to the periplasm remain unresolved.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
  evidence_ids:
  - native
  - sbd-p273
  - sbd-p276
  - sbd-p277
  - sbd-p278
  - sbd-correction
  - sbd-enz
  - sbd-pw
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
  evidence_ids:
  - projection
findings:
- finding_id: terminal-pathway-evidence
  issue_key: threonine-degradation-iii-terminal-evidence-20261213
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: The source-defined terminal step remains experimentally unverified in E.
    coli
  description: The affirmative TynA catalyst triple is removed, and EcoCyc’s hypothesis
    and evidence code remain attached to the terminal reaction’s membership. The SBD-76
    medium accumulated a small aminoacetone pool during threonine consumption. W-1485
    and mutant growth and extract experiments provide no direct TynA substrate, oxidation
    product or periplasmic-transfer measurement. The complete terminal route remains
    unresolved.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
  field_paths:
  - mechanistic_edges[thr-iii-026]
  - mechanistic_edges[thr-iii-028]
  - description
  evidence_ids:
  - native
  - sbd-p273
  - sbd-p276
  - sbd-p277
  - sbd-p278
  - sbd-correction
  - sbd-enz
  - sbd-pw
  - predecessor
  normalization_reason: The experimental pool and direct edit resolve the inaccurate
    affirmative catalyst representation. Source-defined reaction chemistry remains
    traceable, while native terminal oxidation and substrate delivery still require
    direct evidence.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-threonine-degradation-iii.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T094359Z-threonine-degradation-iii-bacteria-causal-graph
    finding_id: terminal-pathway-evidence
actions:
- action_id: resolve-terminal-step
  description: Seek a strain-identified E. coli enzyme/substrate assay with directly
    measured terminal products and evidence of substrate delivery. Preserve both the
    measured SBD-76 observations and the EcoCyc hypothesis at their actual scopes.
  finding_ids:
  - terminal-pathway-evidence
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-threonine-degradation-iii.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify exact organism, enzyme identity, substrate/product measurement and preparation.
  - Distinguish named enzyme activity from washed-cell oxygen consumption in another
    organism.
  - Resolve or explicitly retain the compartment-transfer gap.
  - Repeat native curation, required gates and scientific review after any supported
    change.
limitations:
- The aminoacetone measurements do not resolve protonation state, a transporter or
  the periplasmic pool. The charged chemical term comes from the formal Rhea equations.
- The negative growth and colorimetric extract results are limited to the tested material
  and conditions. They do not measure purified TynA activity.
- The complete E. coli route to methylglyoxal is source-defined and still lacks direct
  terminal enzymology.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261214T094359Z-threonine-degradation-iii-bacteria-causal-graph
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
