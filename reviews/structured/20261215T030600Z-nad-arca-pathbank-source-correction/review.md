# Scientific successor review of NAD phosphorylation and dephosphorylation

- Review: 20261215T030600Z-nad-arca-pathbank-source-correction
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T03:05:59.257559Z
- Finished UTC: 2026-12-15T03:06:00.213211Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 104-edge E. coli graph replaces five provisional ArcA regulatory sources with inspected primary condition-specific expression and occupancy results and recovers the exact PathBank BioPAX original. The 2016 TyrR/sthA supplemental result remains unrecovered, so the historical-source finding remains open.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected primary-evidence correction and all predecessor findings.

Selection: One of two source-supported corrections in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 74cdf6f82a2a3434ef6fae492ea4f9c753a7e3e4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:NADPHOS-DEPHOS-PWY | data/pathways/nad-phosphorylation-and-dephosphorylation.yaml | maintained | NAD phosphorylation and dephosphorylation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/nad-mng2/kgx | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | 8344 passed, 3 skipped, 22 warnings in 2288.63s (0:38:08) |
| git diff --check | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:NADPHOS-DEPHOS-PWY.

The 104-edge E. coli graph replaces five provisional ArcA regulatory sources with inspected primary condition-specific expression and occupancy results and recovers the exact PathBank BioPAX original. The 2016 TyrR/sthA supplemental result remains unrecovered, so the historical-source finding remains open.

### Experimental scope and causal interpretation

evidence: supported. Targets: MetaCyc:NADPHOS-DEPHOS-PWY.

The 2014 MG1655 study separates anaerobic fermentation and nitrate respiration in M9 medium with 0.2% glucose and 0.1% ammonium chloride at 37 C, with 20 mM nitrate where stated. ArcA-8myc ChIP supports pntAB and sthA promoter occupancy; matched deletion expression supports pntAB activation and sthA repression. Occupancy values are log2 ChIP signals, not transcript fold changes. Phosphorylated regulator identity remains separately grounded. The exact 45885-byte PathBank PW002081.owl member for SMP0002093 was recovered from the verified archive and its scientific fields inspected. Lrp growth-phase-specific deposited evidence from the preceding correction is preserved.

### Explicit predecessor finding reassessment

completeness: concern. Targets: MetaCyc:NADPHOS-DEPHOS-PWY.

The five ArcA historical-object dependencies and PathBank source gap are resolved by inspected replacements or exact recovery. DOI:10.1099/mic.0.000346 still depends on an unrecovered Table S4 comparison for TyrR/sthA. The article main text and unsuccessful source recovery do not independently establish the precise retained supplemental values. The source-recovery finding narrows from seven bindings to one. Physiological cytosolic NADP dephosphorylation remains unidentified.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:NADPHOS-DEPHOS-PWY.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### historical-source-gaps: Recover or replace the unresolved historical evidence bodies

major / open / confirmed; issue key: nad-phosphorylation-ecoli-20261213-source-recovery.

Five ArcA regulatory-object dependencies have been replaced with inspected primary expression and ChIP evidence, and the exact PathBank:SMP0002093 member has been recovered. The remaining provisional binding is DOI:10.1099/mic.0.000346: Table S4 for the TyrR/sthA comparison has not been independently recovered. Main-article access does not verify the supplemental quantitative result. Access failure does not establish its falsity.

## Recommended Actions And Acceptance Checks

### resolve-source-gaps

Recover and inspect the exact 2016 Table S4 TyrR/sthA result, or replace/narrow that dependent assertion with independently inspected primary evidence. Preserve the current ArcA condition distinctions, Lrp growth-phase scope and the separation of measured expression, binding, isolated catalysis and physiological flux.

- Verify selected original identity, version and source locations rather than assuming equivalent bytes.
- Do not infer physiological flux or direct binding from an isolated enzyme assay or expression response.
- Apply supported corrections through native history, run required gates, read generated projections and save a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/nad-phosphorylation-and-dephosphorylation.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record contains 104 edges and 92 references. The complete prior reading plus all source-bound changes and final projection residuals cover the exact current record. |
| primary | research/causal_graphs/2026-12-10/nad-mannosylglycerate-source-followups.json; Record-specific source bindings, source locations, exact before/after hashes and scientific scope; primary reading receipts identified there. | supports | The 2014 MG1655 study separates anaerobic fermentation and nitrate respiration in M9 medium with 0.2% glucose and 0.1% ammonium chloride at 37 C, with 20 mM nitrate where stated. ArcA-8myc ChIP supports pntAB and sthA promoter occupancy; matched deletion expression supports pntAB activation and sthA repression. Occupancy values are log2 ChIP signals, not transcript fold changes. Phosphorylated regulator identity remains separately grounded. The exact 45885-byte PathBank PW002081.owl member for SMP0002093 was recovered from the verified archive and its scientific fields inspected. Lrp growth-phase-specific deposited evidence from the preceding correction is preserved. |
| predecessor | reviews/structured/20261215T021209Z-nad-lrp-source-correction/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The five ArcA historical-object dependencies and PathBank source gap are resolved by inspected replacements or exact recovery. DOI:10.1099/mic.0.000346 still depends on an unrecovered Table S4 comparison for TyrR/sthA. The article main text and unsuccessful source recovery do not independently establish the precise retained supplemental values. The source-recovery finding narrows from seven bindings to one. Physiological cytosolic NADP dephosphorylation remains unidentified. |
| projection | Final generated record page and KGX export for MetaCyc:NADPHOS-DEPHOS-PWY; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/nad-mng2/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/nad-mng2/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by reading every final residual and new history. All target KGX edges and contexts match the native record, including coefficients; unrelated records, authorities and mappings remain unchanged. |

## Limits And Additional Notes

- Agent self-review; no independent or human approval.
- The 2016 TyrR/sthA supplemental result remains provisionally bound; the physiological cytosolic NADP-dephosphorylation route remains unidentified.
- ArcA occupancy does not itself establish transcriptional direction or phosphorylation occupancy. The complementary expression and separately grounded regulator-state evidence are explicit.
- The Lrp evidence uses deposited processed files and a transparent peak-to-regulatory-region overlap, not raw-read reanalysis or recovered Data File S1.
- The 2011 SthA assay/preincubation dependence and adenylate table/prose conflict, potentially indirect CsiR expression effects, and preparation-specific PhoA/CysQ activity limits remain explicit.
- The exact NAD PathBank member has a successful publication receipt. Other source registration or historical remote availability is not inferred.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T030600Z-nad-arca-pathbank-source-correction
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of NAD phosphorylation and dephosphorylation
started_at: '2026-12-15T03:05:59.257559Z'
finished_at: '2026-12-15T03:06:00.213211Z'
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
summary: The 104-edge E. coli graph replaces five provisional ArcA regulatory sources
  with inspected primary condition-specific expression and occupancy results and recovers
  the exact PathBank BioPAX original. The 2016 TyrR/sthA supplemental result remains
  unrecovered, so the historical-source finding remains open.
source:
  git_revision: 74cdf6f82a2a3434ef6fae492ea4f9c753a7e3e4
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: db56ff7ab31244928e68075cc7f43fbff4e1bae2a436459ab84ed878b4e26fac
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 9e62dcdfb3e1d9453bceecf37abbf5e9d9eeaab5582d6b8e05226c0aea42ea7e
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: d17d8449012eff692edff30ac44decb859bca9e4b961d6c96f9fe408e7d5612a
    role: context
  - path: data/pathways/nad-phosphorylation-and-dephosphorylation.yaml
    sha256: 0dea4a62cf6dc244a4a9f4b57934ba9b5743ab639e5fd15fb7adcddf337a2861
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 04a914058eed153260c681f4f131cb9aff7063693d7f36b18a4d088b01659ba9
    role: context
  - path: research/causal_graphs/2026-12-10/nad-mannosylglycerate-source-followups.json
    sha256: fb5488972fda7fbdc91044d32992d4b5f0747bae850426e39c8c18d34df45fbf
    role: context
  - path: reviews/structured/20261215T021209Z-nad-lrp-source-correction/review.yaml
    sha256: 0950c1a568f05a076f272f7e2877f650467184e6c53fd8b556eb7f37d15ca381
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: 2e45ba21ec5df6232a0675cc4e09e9442fd10abec7185bf55e842a296f2a3a64
    role: context
  - path: src/pathwaymech/reaction_mechanisms.py
    sha256: bb3b43f2ec8d7129f26faae8faeffd2311cda490ad380052c971323de12d26af
    role: context
  - path: src/pathwaymech/schema.py
    sha256: 2cccc606f5e21deacf581271dc542b15f9c46200a2ec5da259815d1a925cb3ed
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 3eef4b6b8ed55f6ed6f021abb4328084d1cc45a408f9d9f9badb2314151668ff
    role: context
targets:
- target_id: MetaCyc:NADPHOS-DEPHOS-PWY
  path: data/pathways/nad-phosphorylation-and-dephosphorylation.yaml
  label: NAD phosphorylation and dephosphorylation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nad-phosphorylation-and-dephosphorylation.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected primary-evidence correction and all predecessor findings.
  selection: One of two source-supported corrections in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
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
  - MetaCyc:NADPHOS-DEPHOS-PWY
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/nad-mng2/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/nad-mng2/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8344 passed, 3 skipped, 22 warnings in 2288.63s (0:38:08)
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/nad-phosphorylation-and-dephosphorylation.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T03:06:00.213211Z'
  support: supports
  snapshot_sha256: 0dea4a62cf6dc244a4a9f4b57934ba9b5743ab639e5fd15fb7adcddf337a2861
  summary: The current native record contains 104 edges and 92 references. The complete
    prior reading plus all source-bound changes and final projection residuals cover
    the exact current record.
- evidence_id: primary
  kind: record_content
  reference: research/causal_graphs/2026-12-10/nad-mannosylglycerate-source-followups.json
  locator: Record-specific source bindings, source locations, exact before/after hashes
    and scientific scope; primary reading receipts identified there.
  accessed_at: '2026-12-15T03:06:00.213211Z'
  support: supports
  snapshot_sha256: fb5488972fda7fbdc91044d32992d4b5f0747bae850426e39c8c18d34df45fbf
  summary: The 2014 MG1655 study separates anaerobic fermentation and nitrate respiration
    in M9 medium with 0.2% glucose and 0.1% ammonium chloride at 37 C, with 20 mM
    nitrate where stated. ArcA-8myc ChIP supports pntAB and sthA promoter occupancy;
    matched deletion expression supports pntAB activation and sthA repression. Occupancy
    values are log2 ChIP signals, not transcript fold changes. Phosphorylated regulator
    identity remains separately grounded. The exact 45885-byte PathBank PW002081.owl
    member for SMP0002093 was recovered from the verified archive and its scientific
    fields inspected. Lrp growth-phase-specific deposited evidence from the preceding
    correction is preserved.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T021209Z-nad-lrp-source-correction/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T03:06:00.213211Z'
  support: context_only
  snapshot_sha256: 0950c1a568f05a076f272f7e2877f650467184e6c53fd8b556eb7f37d15ca381
  summary: The five ArcA historical-object dependencies and PathBank source gap are
    resolved by inspected replacements or exact recovery. DOI:10.1099/mic.0.000346
    still depends on an unrecovered Table S4 comparison for TyrR/sthA. The article
    main text and unsuccessful source recovery do not independently establish the
    precise retained supplemental values. The source-recovery finding narrows from
    seven bindings to one. Physiological cytosolic NADP dephosphorylation remains
    unidentified.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:NADPHOS-DEPHOS-PWY
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/nad-mng2/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/nad-mng2/final-output-checks.json
  accessed_at: '2026-12-15T03:06:00.213211Z'
  support: supports
  summary: Complete candidate projection reading and lossless comparison followed
    by reading every final residual and new history. All target KGX edges and contexts
    match the native record, including coefficients; unrelated records, authorities
    and mappings remain unchanged.
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The 104-edge E. coli graph replaces five provisional ArcA regulatory sources
    with inspected primary condition-specific expression and occupancy results and
    recovers the exact PathBank BioPAX original. The 2016 TyrR/sthA supplemental result
    remains unrecovered, so the historical-source finding remains open.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
  evidence_ids:
  - native
  - primary
- assessment_id: source-specific-support
  area: evidence
  topic: Experimental scope and causal interpretation
  outcome: supported
  summary: The 2014 MG1655 study separates anaerobic fermentation and nitrate respiration
    in M9 medium with 0.2% glucose and 0.1% ammonium chloride at 37 C, with 20 mM
    nitrate where stated. ArcA-8myc ChIP supports pntAB and sthA promoter occupancy;
    matched deletion expression supports pntAB activation and sthA repression. Occupancy
    values are log2 ChIP signals, not transcript fold changes. Phosphorylated regulator
    identity remains separately grounded. The exact 45885-byte PathBank PW002081.owl
    member for SMP0002093 was recovered from the verified archive and its scientific
    fields inspected. Lrp growth-phase-specific deposited evidence from the preceding
    correction is preserved.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
  evidence_ids:
  - native
  - primary
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: The five ArcA historical-object dependencies and PathBank source gap are
    resolved by inspected replacements or exact recovery. DOI:10.1099/mic.0.000346
    still depends on an unrecovered Table S4 comparison for TyrR/sthA. The article
    main text and unsuccessful source recovery do not independently establish the
    precise retained supplemental values. The source-recovery finding narrows from
    seven bindings to one. Physiological cytosolic NADP dephosphorylation remains
    unidentified.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
  evidence_ids:
  - native
  - primary
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
  evidence_ids:
  - projection
findings:
- finding_id: historical-source-gaps
  issue_key: nad-phosphorylation-ecoli-20261213-source-recovery
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Recover or replace the unresolved historical evidence bodies
  description: 'Five ArcA regulatory-object dependencies have been replaced with inspected
    primary expression and ChIP evidence, and the exact PathBank:SMP0002093 member
    has been recovered. The remaining provisional binding is DOI:10.1099/mic.0.000346:
    Table S4 for the TyrR/sthA comparison has not been independently recovered. Main-article
    access does not verify the supplemental quantitative result. Access failure does
    not establish its falsity.'
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nad-phosphorylation-and-dephosphorylation.yaml
    role: maintained pathway record
  field_paths:
  - references
  - mechanistic_edges
  - description
  evidence_ids:
  - native
  - primary
  - predecessor
  normalization_reason: Recovered sources support the scoped changes; uninspected
    historical bodies cannot establish a complete new scientific pass.
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T173208Z-nad-phosphorylation-ecoli-causal-graph
    finding_id: historical-source-gaps
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T011152Z-nad-primary-followup
    finding_id: historical-source-gaps
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T021209Z-nad-lrp-source-correction
    finding_id: historical-source-gaps
actions:
- action_id: resolve-source-gaps
  description: Recover and inspect the exact 2016 Table S4 TyrR/sthA result, or replace/narrow
    that dependent assertion with independently inspected primary evidence. Preserve
    the current ArcA condition distinctions, Lrp growth-phase scope and the separation
    of measured expression, binding, isolated catalysis and physiological flux.
  finding_ids:
  - historical-source-gaps
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nad-phosphorylation-and-dephosphorylation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify selected original identity, version and source locations rather than assuming
    equivalent bytes.
  - Do not infer physiological flux or direct binding from an isolated enzyme assay
    or expression response.
  - Apply supported corrections through native history, run required gates, read generated
    projections and save a successor scientific assessment.
limitations:
- Agent self-review; no independent or human approval.
- The 2016 TyrR/sthA supplemental result remains provisionally bound; the physiological
  cytosolic NADP-dephosphorylation route remains unidentified.
- ArcA occupancy does not itself establish transcriptional direction or phosphorylation
  occupancy. The complementary expression and separately grounded regulator-state
  evidence are explicit.
- The Lrp evidence uses deposited processed files and a transparent peak-to-regulatory-region
  overlap, not raw-read reanalysis or recovered Data File S1.
- The 2011 SthA assay/preincubation dependence and adenylate table/prose conflict,
  potentially indirect CsiR expression effects, and preparation-specific PhoA/CysQ
  activity limits remain explicit.
- The exact NAD PathBank member has a successful publication receipt. Other source
  registration or historical remote availability is not inferred.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T021209Z-nad-lrp-source-correction
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
