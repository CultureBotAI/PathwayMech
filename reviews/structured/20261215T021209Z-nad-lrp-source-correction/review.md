# Scientific successor review of NAD phosphorylation and dephosphorylation

- Review: 20261215T021209Z-nad-lrp-source-correction
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T02:12:06.046718Z
- Finished UTC: 2026-12-15T02:12:09.767949Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The current 104-edge E. coli graph replaces three missing Lrp regulatory-object citations with inspected deposited expression and binding evidence in exact growth conditions. Seven other historical source bindings remain unresolved, so the source-recovery finding stays open.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected primary-evidence correction and all predecessor findings.

Selection: One of two source-supported corrections in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d75e50e54299b17e57329b8c6e19c9d077226f7a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:NADPHOS-DEPHOS-PWY | data/pathways/nad-phosphorylation-and-dephosphorylation.yaml | maintained | NAD phosphorylation and dephosphorylation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/carnitine-lrp2/kgx | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | 8344 passed, 3 skipped, 22 warnings in 2332.66s (0:38:52) |
| git diff --check | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:NADPHOS-DEPHOS-PWY.

The current 104-edge E. coli graph replaces three missing Lrp regulatory-object citations with inspected deposited expression and binding evidence in exact growth conditions. Seven other historical source bindings remain unresolved, so the source-recovery finding stays open.

### Experimental scope and causal interpretation

evidence: supported. Targets: MetaCyc:NADPHOS-DEPHOS-PWY.

GSE111874 deposited processed expression ratios, Wald-test results and ChIP peak coordinates support Lrp activation of phoA during MIN transition phase, activation of pntA during MIN logarithmic phase, and repression of sthA during MIN logarithmic phase. The graph records native MG1655 ATCC 47076 versus lrp::kanR, MOPS 0.2% glycerol at 37 C and 200 rpm, two biological replicates, and phase-specific OD ranges. The source thresholds and the authors' padded regulatory regions support the explicitly derived peak-to-gene assignments. No raw-read reanalysis, purified promoter-binding assay, universal regulation or pathway flux is claimed.

### Explicit predecessor finding reassessment

completeness: concern. Targets: MetaCyc:NADPHOS-DEPHOS-PWY.

EcoCyc:REG0-15526, REG0-15529 and REG0-15570 have been replaced by source-bound deposited evidence. The current maintained version still retains seven provisional historical bindings: DOI:10.1099/mic.0.000346, EcoCyc:REG0-14088, REG0-14089, REG0-14101, REG0-14102, REG0-14103 and PathBank:SMP0002093. Private later candidates are outside this committed assessment. The physiological cytosolic NADP dephosphorylation route remains unidentified.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:NADPHOS-DEPHOS-PWY.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### historical-source-gaps: Recover or replace the unresolved historical evidence bodies

major / open / confirmed; issue key: nad-phosphorylation-ecoli-20261213-source-recovery.

Three Lrp regulatory-object dependencies have been replaced with inspected deposited expression, statistical and ChIP evidence. Seven historical bindings remain provisional in this exact maintained version: DOI:10.1099/mic.0.000346, EcoCyc:REG0-14088, EcoCyc:REG0-14089, EcoCyc:REG0-14101, EcoCyc:REG0-14102, EcoCyc:REG0-14103 and PathBank:SMP0002093. Access failure does not establish that their prior assertions are false. Unapplied later candidates do not close the present finding.

## Recommended Actions And Acceptance Checks

### resolve-source-gaps

Recover or replace the seven remaining source bindings and inspect every dependent assertion. Preserve the exact Lrp phase-specific evidence, strain and construct qualifications, and the distinction between physiological pathway flux and isolated or expression assays.

- Verify selected original identity, version and source locations rather than assuming equivalent bytes.
- Do not infer physiological flux or direct binding from an isolated enzyme assay or expression response.
- Apply supported corrections through native history, run required gates, read generated projections and save a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/nad-phosphorylation-and-dephosphorylation.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record contains 104 edges and 97 references. The complete prior reading plus all source-bound changes and final projection residuals cover the exact current record. |
| primary | research/causal_graphs/2026-12-10/carnitine-lrp-primary-corrections.json; Record-specific source bindings, source locations, exact before/after hashes and scientific scope; primary reading receipts identified there. | supports | GSE111874 deposited processed expression ratios, Wald-test results and ChIP peak coordinates support Lrp activation of phoA during MIN transition phase, activation of pntA during MIN logarithmic phase, and repression of sthA during MIN logarithmic phase. The graph records native MG1655 ATCC 47076 versus lrp::kanR, MOPS 0.2% glycerol at 37 C and 200 rpm, two biological replicates, and phase-specific OD ranges. The source thresholds and the authors' padded regulatory regions support the explicitly derived peak-to-gene assignments. No raw-read reanalysis, purified promoter-binding assay, universal regulation or pathway flux is claimed. |
| predecessor | reviews/structured/20261215T011152Z-nad-primary-followup/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | EcoCyc:REG0-15526, REG0-15529 and REG0-15570 have been replaced by source-bound deposited evidence. The current maintained version still retains seven provisional historical bindings: DOI:10.1099/mic.0.000346, EcoCyc:REG0-14088, REG0-14089, REG0-14101, REG0-14102, REG0-14103 and PathBank:SMP0002093. Private later candidates are outside this committed assessment. The physiological cytosolic NADP dephosphorylation route remains unidentified. |
| projection | Final generated record page and KGX export for MetaCyc:NADPHOS-DEPHOS-PWY; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/carnitine-lrp2/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/carnitine-lrp2/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by reading every final residual and new history. All target KGX edges and contexts match the native record, including coefficients; unrelated records, authorities and mappings remain unchanged. |

## Limits And Additional Notes

- Agent self-review; no independent or human approval.
- Periplasmic PhoA activity and CysQ NADP phosphatase assays do not establish the physiological cytosolic dephosphorylation route.
- The 2011 SthA metal effects depend on assay/preincubation protocol; adenylate table/prose order conflicts and substrate/product-inhibition terminology remain explicit.
- FLAG-Nac binding and expression support condition-qualified target regulation; CsiR pntA/pntB changes are potentially indirect.
- The 2004 flux shares are model-derived, plasmid rescue is reported with data not shown, and transcript associations do not identify a direct NADPH-sensing mechanism.
- The Lrp evidence uses original deposited processed files plus the authors' regulatory-region definition. The peak-to-region overlap is a transparent derived assignment, not raw-read reanalysis or a recovered Data File S1 spreadsheet.
- Seven historical source bindings remain provisional in this reviewed revision; later private source-replacement candidates are not part of this assessment.
- The selected GEO source bundle is verified locally; Drive publication remains pending.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T021209Z-nad-lrp-source-correction
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of NAD phosphorylation and dephosphorylation
started_at: '2026-12-15T02:12:06.046718Z'
finished_at: '2026-12-15T02:12:09.767949Z'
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
summary: The current 104-edge E. coli graph replaces three missing Lrp regulatory-object
  citations with inspected deposited expression and binding evidence in exact growth
  conditions. Seven other historical source bindings remain unresolved, so the source-recovery
  finding stays open.
source:
  git_revision: d75e50e54299b17e57329b8c6e19c9d077226f7a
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
    sha256: 6d62ec07aa82baf944b6e8d6e9d85444639cf9145e1ec1d050f1f738493d4be3
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 04a914058eed153260c681f4f131cb9aff7063693d7f36b18a4d088b01659ba9
    role: context
  - path: research/causal_graphs/2026-12-10/carnitine-lrp-primary-corrections.json
    sha256: c31beaffd48c4737d64ab30dc21c08a8c38f5359512d672b3759c296cb3a870f
    role: context
  - path: reviews/structured/20261215T011152Z-nad-primary-followup/review.yaml
    sha256: f22744b7509a4a4d219c95cc75e21df86ef250f91b8ce0fc98e09ca4be0d1f89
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
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/carnitine-lrp2/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/carnitine-lrp2/kgx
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
  summary: 8344 passed, 3 skipped, 22 warnings in 2332.66s (0:38:52)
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
  accessed_at: '2026-12-15T02:12:09.767949Z'
  support: supports
  snapshot_sha256: 6d62ec07aa82baf944b6e8d6e9d85444639cf9145e1ec1d050f1f738493d4be3
  summary: The current native record contains 104 edges and 97 references. The complete
    prior reading plus all source-bound changes and final projection residuals cover
    the exact current record.
- evidence_id: primary
  kind: record_content
  reference: research/causal_graphs/2026-12-10/carnitine-lrp-primary-corrections.json
  locator: Record-specific source bindings, source locations, exact before/after hashes
    and scientific scope; primary reading receipts identified there.
  accessed_at: '2026-12-15T02:12:09.767949Z'
  support: supports
  snapshot_sha256: c31beaffd48c4737d64ab30dc21c08a8c38f5359512d672b3759c296cb3a870f
  summary: GSE111874 deposited processed expression ratios, Wald-test results and
    ChIP peak coordinates support Lrp activation of phoA during MIN transition phase,
    activation of pntA during MIN logarithmic phase, and repression of sthA during
    MIN logarithmic phase. The graph records native MG1655 ATCC 47076 versus lrp::kanR,
    MOPS 0.2% glycerol at 37 C and 200 rpm, two biological replicates, and phase-specific
    OD ranges. The source thresholds and the authors' padded regulatory regions support
    the explicitly derived peak-to-gene assignments. No raw-read reanalysis, purified
    promoter-binding assay, universal regulation or pathway flux is claimed.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T011152Z-nad-primary-followup/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T02:12:09.767949Z'
  support: context_only
  snapshot_sha256: f22744b7509a4a4d219c95cc75e21df86ef250f91b8ce0fc98e09ca4be0d1f89
  summary: 'EcoCyc:REG0-15526, REG0-15529 and REG0-15570 have been replaced by source-bound
    deposited evidence. The current maintained version still retains seven provisional
    historical bindings: DOI:10.1099/mic.0.000346, EcoCyc:REG0-14088, REG0-14089,
    REG0-14101, REG0-14102, REG0-14103 and PathBank:SMP0002093. Private later candidates
    are outside this committed assessment. The physiological cytosolic NADP dephosphorylation
    route remains unidentified.'
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:NADPHOS-DEPHOS-PWY
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/carnitine-lrp2/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/carnitine-lrp2/final-output-checks.json
  accessed_at: '2026-12-15T02:12:09.767949Z'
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
  summary: The current 104-edge E. coli graph replaces three missing Lrp regulatory-object
    citations with inspected deposited expression and binding evidence in exact growth
    conditions. Seven other historical source bindings remain unresolved, so the source-recovery
    finding stays open.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
  evidence_ids:
  - native
  - primary
- assessment_id: source-specific-support
  area: evidence
  topic: Experimental scope and causal interpretation
  outcome: supported
  summary: GSE111874 deposited processed expression ratios, Wald-test results and
    ChIP peak coordinates support Lrp activation of phoA during MIN transition phase,
    activation of pntA during MIN logarithmic phase, and repression of sthA during
    MIN logarithmic phase. The graph records native MG1655 ATCC 47076 versus lrp::kanR,
    MOPS 0.2% glycerol at 37 C and 200 rpm, two biological replicates, and phase-specific
    OD ranges. The source thresholds and the authors' padded regulatory regions support
    the explicitly derived peak-to-gene assignments. No raw-read reanalysis, purified
    promoter-binding assay, universal regulation or pathway flux is claimed.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
  evidence_ids:
  - native
  - primary
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: 'EcoCyc:REG0-15526, REG0-15529 and REG0-15570 have been replaced by source-bound
    deposited evidence. The current maintained version still retains seven provisional
    historical bindings: DOI:10.1099/mic.0.000346, EcoCyc:REG0-14088, REG0-14089,
    REG0-14101, REG0-14102, REG0-14103 and PathBank:SMP0002093. Private later candidates
    are outside this committed assessment. The physiological cytosolic NADP dephosphorylation
    route remains unidentified.'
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
  description: 'Three Lrp regulatory-object dependencies have been replaced with inspected
    deposited expression, statistical and ChIP evidence. Seven historical bindings
    remain provisional in this exact maintained version: DOI:10.1099/mic.0.000346,
    EcoCyc:REG0-14088, EcoCyc:REG0-14089, EcoCyc:REG0-14101, EcoCyc:REG0-14102, EcoCyc:REG0-14103
    and PathBank:SMP0002093. Access failure does not establish that their prior assertions
    are false. Unapplied later candidates do not close the present finding.'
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
actions:
- action_id: resolve-source-gaps
  description: Recover or replace the seven remaining source bindings and inspect
    every dependent assertion. Preserve the exact Lrp phase-specific evidence, strain
    and construct qualifications, and the distinction between physiological pathway
    flux and isolated or expression assays.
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
- Periplasmic PhoA activity and CysQ NADP phosphatase assays do not establish the
  physiological cytosolic dephosphorylation route.
- The 2011 SthA metal effects depend on assay/preincubation protocol; adenylate table/prose
  order conflicts and substrate/product-inhibition terminology remain explicit.
- FLAG-Nac binding and expression support condition-qualified target regulation; CsiR
  pntA/pntB changes are potentially indirect.
- The 2004 flux shares are model-derived, plasmid rescue is reported with data not
  shown, and transcript associations do not identify a direct NADPH-sensing mechanism.
- The Lrp evidence uses original deposited processed files plus the authors' regulatory-region
  definition. The peak-to-region overlap is a transparent derived assignment, not
  raw-read reanalysis or a recovered Data File S1 spreadsheet.
- Seven historical source bindings remain provisional in this reviewed revision; later
  private source-replacement candidates are not part of this assessment.
- The selected GEO source bundle is verified locally; Drive publication remains pending.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T011152Z-nad-primary-followup
  relationship: Scientific successor retaining all prior findings and exact lineage,
    with current source and representation updates.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
