# Scientific successor review of myo-inositol biosynthesis

- Review: 20261215T054254Z-inm2-biosynthetic-substrate-scope-correction
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T05:42:49.199730Z
- Finished UTC: 2026-12-15T05:42:54.917776Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 26-edge graph retains the INO1-to-INM1 route and all ten material coefficients while withholding the unsupported INM2 pairing with the biosynthetic L-1/D-3 substrate. The duplicate issued activity retains formal chemistry with unassigned catalyst, and the original GO-CAM pairing remains explicit source history.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected primary-evidence correction and all predecessor findings.

Selection: One source-supported correction in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 87460190c04c36f399065cd1f2ae56563f3f93a6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY-2301 | data/pathways/myo-inositol-biosynthesis.yaml | maintained | myo-inositol biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY-2301 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY-2301 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/enzyme-scope-source5/kgx | passed | True | gomodel:YeastPathways_PWY-2301 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY-2301 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY-2301 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY-2301 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY-2301 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY-2301 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY-2301 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY-2301 | 8398 passed, 3 skipped, 22 warnings in 2397.33s (0:39:57) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY-2301 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY-2301.

The 26-edge graph retains the INO1-to-INM1 route and all ten material coefficients while withholding the unsupported INM2 pairing with the biosynthetic L-1/D-3 substrate. The duplicate issued activity retains formal chemistry with unassigned catalyst, and the original GO-CAM pairing remains explicit source history.

### Experimental scope and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY-2301.

The exact GO-CAM catalyst fact 17 resolves through an ECO:0000245 evidence node to GO_REF:0000123 and SGD_PWY:PWY-2301, rather than a direct stereospecific primary assay. The inspected 1999 original pages 1257 and 1262 describe S288C YDR287W expressed as a GST fusion in DY150, thrombin cleavage and a D-myo-inositol 1-phosphate assay. The current reviewed Q05533 catalytic annotation uses the generic myo-inositol-phosphate class. The independently inspected 2000 original page 652 reports purified INM1 hydrolysis of both enantiomers, explicitly data not shown; its INM1-deletion prototrophy does not identify the alternative enzyme. These sources support retaining the INM1 route and the preparation-specific INM2 magnesium observation, but do not establish the removed INM2 biosynthetic-substrate pairing.

### Explicit predecessor finding reassessment

completeness: supported. Targets: gomodel:YeastPathways_PWY-2301.

The unsupported positive enzyme/activity pairing is removed rather than represented as experimentally established. All three issued activity IDs, chemical roles, source pathway and location assertions, protein mappings and source hashes remain. The duplicate source activity now has no INM2 catalyst assignment; it does not add a distinct demonstrated biological route beyond the supported INM1 hydrolysis. The original pairing and its exact provenance remain in source metadata, the curation report and immutable review history. INM2 activity on the biosynthetic stereoisomer remains a biological question, and no inactivity claim is made. The narrower positive graph has a supported path from glucose 6-phosphate to myo-inositol without requiring that unresolved alternative assignment.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY-2301.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### inm2-stereospecific-substrate: Direct INM2 L-1/D-3 substrate evidence remains uninspected

major / resolved / confirmed; issue key: inositol-yeast-20261212-inm2-l1-d3.

The unsupported INM2 enables edge for biosynthetic L-1/D-3 phosphate is withheld. Exact GO-CAM provenance is retained as unresolved source history, and the preparation-specific D-1 assay remains attached to the INM2 magnesium-cofactor observation. The supported INM1 branch remains intact. This resolves the unsupported positive graph representation at a narrower scope; it does not establish INM2 inactivity or recover a new biosynthetic-substrate experiment.

Disposition: The sole INM2 biosynthetic catalyst edge is removed through native curation history, its source assertion remains traceable, and its experimental qualifier is preserved on the supported D-1-assay magnesium observation. A complete supported INO1-to-INM1 chemical route remains; no unsupported INM2-specific branch is asserted.

## Recommended Actions And Acceptance Checks

### resolve-inm2-substrate-evidence

Completed for the present graph by inspecting original source provenance and exact primary substrate/preparation evidence, withholding the unsupported INM2 L-1/D-3 pairing and preserving the supported INM1 route. Future reinstatement requires direct INM2 biosynthetic-substrate evidence with exact preparation, stereochemistry, product detection and controls.

- Verify yeast protein identity, preparation, substrate stereochemistry, product detection, controls and conditions; distinguish generic D-1 activity from the biosynthetic L-1/D-3 reaction.
- Update through native curation/history, regenerate projections, pass required checks and save a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/myo-inositol-biosynthesis.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record contains 26 edges and 11 references. The complete prior reading plus all source-bound changes and final projection residuals cover the exact current record. |
| primary | research/causal_graphs/2026-12-10/enzyme-scope-source-followup.json; Record-specific source bindings, source locations, exact before/after hashes and scientific scope; primary reading receipts identified there. | supports | The exact GO-CAM catalyst fact 17 resolves through an ECO:0000245 evidence node to GO_REF:0000123 and SGD_PWY:PWY-2301, rather than a direct stereospecific primary assay. The inspected 1999 original pages 1257 and 1262 describe S288C YDR287W expressed as a GST fusion in DY150, thrombin cleavage and a D-myo-inositol 1-phosphate assay. The current reviewed Q05533 catalytic annotation uses the generic myo-inositol-phosphate class. The independently inspected 2000 original page 652 reports purified INM1 hydrolysis of both enantiomers, explicitly data not shown; its INM1-deletion prototrophy does not identify the alternative enzyme. These sources support retaining the INM1 route and the preparation-specific INM2 magnesium observation, but do not establish the removed INM2 biosynthetic-substrate pairing. |
| predecessor | reviews/structured/20261214T120535Z-inositol-evidence-format-evidence-followup/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The unsupported positive enzyme/activity pairing is removed rather than represented as experimentally established. All three issued activity IDs, chemical roles, source pathway and location assertions, protein mappings and source hashes remain. The duplicate source activity now has no INM2 catalyst assignment; it does not add a distinct demonstrated biological route beyond the supported INM1 hydrolysis. The original pairing and its exact provenance remain in source metadata, the curation report and immutable review history. INM2 activity on the biosynthetic stereoisomer remains a biological question, and no inactivity claim is made. The narrower positive graph has a supported path from glucose 6-phosphate to myo-inositol without requiring that unresolved alternative assignment. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY-2301; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/enzyme-scope-source5/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/enzyme-scope-source5/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by reading every final residual and new history. All target KGX edges and contexts match the native record, including coefficients; unrelated records, authorities and mappings remain unchanged. |

## Limits And Additional Notes

- Agent self-review; no independent or human approval.
- INM2 L-1/D-3 substrate turnover remains unresolved. Withholding its positive catalyst edge does not establish inactivity.
- The INM1 dual-enantiomer result is reported as data not shown. The 2000 PDF substrate-concentration ambiguity is not silently corrected or used for numerical inference.
- Historical IMPase sequence equivalence, the INM1 genomic donor and exact fusion boundaries remain unresolved; the S288c reference model is not equated with every experimental preparation.
- INO1 structural support remains indexed-abstract scoped. No elementary proton-transfer sequence or universal native metal occupancy is asserted.
- The duplicate source-defined phosphatase activity retains formal chemistry and source-scoped location/membership, without an INM2 catalyst claim. No measured physiological flux, obligatory channeling or unique INM1 essentiality is inferred.
- All seven reused source objects and catalogue records were reverified locally. Local presence does not establish successful shared publication.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T054254Z-inm2-biosynthetic-substrate-scope-correction
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of myo-inositol biosynthesis
started_at: '2026-12-15T05:42:49.199730Z'
finished_at: '2026-12-15T05:42:54.917776Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent curated and reassessed the pathway; no independent
    or human approval is claimed.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The 26-edge graph retains the INO1-to-INM1 route and all ten material coefficients
  while withholding the unsupported INM2 pairing with the biosynthetic L-1/D-3 substrate.
  The duplicate issued activity retains formal chemistry with unassigned catalyst,
  and the original GO-CAM pairing remains explicit source history.
source:
  git_revision: 87460190c04c36f399065cd1f2ae56563f3f93a6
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
  - path: data/pathways/myo-inositol-biosynthesis.yaml
    sha256: 8bcce9a9d35c33fc068a9ddca839cc8d52182adcc72387619c8870c755c38898
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 1ee8a89207729b9637806db258f33e5f9acc43cf8ec539f92c4027f5b84b27a2
    role: context
  - path: research/causal_graphs/2026-12-10/enzyme-scope-source-followup.json
    sha256: 7604f5ea2cb6fa2e978ab5c9aa39efd341043e740762df2d4c3dae88ee29ec43
    role: context
  - path: reviews/structured/20261214T120535Z-inositol-evidence-format-evidence-followup/review.yaml
    sha256: 9b72ebee5598e70f12c974ba42d170fae3923225323cb5e03f260e9feb4d637a
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: 2e45ba21ec5df6232a0675cc4e09e9442fd10abec7185bf55e842a296f2a3a64
    role: context
  - path: src/pathwaymech/reaction_mechanisms.py
    sha256: c074f61b297a36eecae67f61124a44b33c6d5c0750ce2e718d830dc0e01b9e84
    role: context
  - path: src/pathwaymech/schema.py
    sha256: 2cccc606f5e21deacf581271dc542b15f9c46200a2ec5da259815d1a925cb3ed
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 7492bb0d10ab069c044d0a3dc93984acf56e4a98518aff4802fdee7a7ae11ed3
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY-2301
  path: data/pathways/myo-inositol-biosynthesis.yaml
  label: myo-inositol biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/myo-inositol-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected primary-evidence correction and all predecessor findings.
  selection: One source-supported correction in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY-2301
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
  - gomodel:YeastPathways_PWY-2301
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-2301
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/enzyme-scope-source5/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/enzyme-scope-source5/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-2301
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-2301
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-2301
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-2301
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-2301
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-2301
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY-2301
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8398 passed, 3 skipped, 22 warnings in 2397.33s (0:39:57)
  target_ids:
  - gomodel:YeastPathways_PWY-2301
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY-2301
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/myo-inositol-biosynthesis.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T05:42:54.917776Z'
  support: supports
  snapshot_sha256: 8bcce9a9d35c33fc068a9ddca839cc8d52182adcc72387619c8870c755c38898
  summary: The current native record contains 26 edges and 11 references. The complete
    prior reading plus all source-bound changes and final projection residuals cover
    the exact current record.
- evidence_id: primary
  kind: record_content
  reference: research/causal_graphs/2026-12-10/enzyme-scope-source-followup.json
  locator: Record-specific source bindings, source locations, exact before/after hashes
    and scientific scope; primary reading receipts identified there.
  accessed_at: '2026-12-15T05:42:54.917776Z'
  support: supports
  snapshot_sha256: 7604f5ea2cb6fa2e978ab5c9aa39efd341043e740762df2d4c3dae88ee29ec43
  summary: The exact GO-CAM catalyst fact 17 resolves through an ECO:0000245 evidence
    node to GO_REF:0000123 and SGD_PWY:PWY-2301, rather than a direct stereospecific
    primary assay. The inspected 1999 original pages 1257 and 1262 describe S288C
    YDR287W expressed as a GST fusion in DY150, thrombin cleavage and a D-myo-inositol
    1-phosphate assay. The current reviewed Q05533 catalytic annotation uses the generic
    myo-inositol-phosphate class. The independently inspected 2000 original page 652
    reports purified INM1 hydrolysis of both enantiomers, explicitly data not shown;
    its INM1-deletion prototrophy does not identify the alternative enzyme. These
    sources support retaining the INM1 route and the preparation-specific INM2 magnesium
    observation, but do not establish the removed INM2 biosynthetic-substrate pairing.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261214T120535Z-inositol-evidence-format-evidence-followup/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T05:42:54.917776Z'
  support: context_only
  snapshot_sha256: 9b72ebee5598e70f12c974ba42d170fae3923225323cb5e03f260e9feb4d637a
  summary: The unsupported positive enzyme/activity pairing is removed rather than
    represented as experimentally established. All three issued activity IDs, chemical
    roles, source pathway and location assertions, protein mappings and source hashes
    remain. The duplicate source activity now has no INM2 catalyst assignment; it
    does not add a distinct demonstrated biological route beyond the supported INM1
    hydrolysis. The original pairing and its exact provenance remain in source metadata,
    the curation report and immutable review history. INM2 activity on the biosynthetic
    stereoisomer remains a biological question, and no inactivity claim is made. The
    narrower positive graph has a supported path from glucose 6-phosphate to myo-inositol
    without requiring that unresolved alternative assignment.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY-2301
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/enzyme-scope-source5/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/enzyme-scope-source5/final-output-checks.json
  accessed_at: '2026-12-15T05:42:54.917776Z'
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
  summary: The 26-edge graph retains the INO1-to-INM1 route and all ten material coefficients
    while withholding the unsupported INM2 pairing with the biosynthetic L-1/D-3 substrate.
    The duplicate issued activity retains formal chemistry with unassigned catalyst,
    and the original GO-CAM pairing remains explicit source history.
  target_ids:
  - gomodel:YeastPathways_PWY-2301
  evidence_ids:
  - native
  - primary
- assessment_id: source-specific-support
  area: evidence
  topic: Experimental scope and causal interpretation
  outcome: supported
  summary: The exact GO-CAM catalyst fact 17 resolves through an ECO:0000245 evidence
    node to GO_REF:0000123 and SGD_PWY:PWY-2301, rather than a direct stereospecific
    primary assay. The inspected 1999 original pages 1257 and 1262 describe S288C
    YDR287W expressed as a GST fusion in DY150, thrombin cleavage and a D-myo-inositol
    1-phosphate assay. The current reviewed Q05533 catalytic annotation uses the generic
    myo-inositol-phosphate class. The independently inspected 2000 original page 652
    reports purified INM1 hydrolysis of both enantiomers, explicitly data not shown;
    its INM1-deletion prototrophy does not identify the alternative enzyme. These
    sources support retaining the INM1 route and the preparation-specific INM2 magnesium
    observation, but do not establish the removed INM2 biosynthetic-substrate pairing.
  target_ids:
  - gomodel:YeastPathways_PWY-2301
  evidence_ids:
  - native
  - primary
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: supported
  summary: The unsupported positive enzyme/activity pairing is removed rather than
    represented as experimentally established. All three issued activity IDs, chemical
    roles, source pathway and location assertions, protein mappings and source hashes
    remain. The duplicate source activity now has no INM2 catalyst assignment; it
    does not add a distinct demonstrated biological route beyond the supported INM1
    hydrolysis. The original pairing and its exact provenance remain in source metadata,
    the curation report and immutable review history. INM2 activity on the biosynthetic
    stereoisomer remains a biological question, and no inactivity claim is made. The
    narrower positive graph has a supported path from glucose 6-phosphate to myo-inositol
    without requiring that unresolved alternative assignment.
  target_ids:
  - gomodel:YeastPathways_PWY-2301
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
  - gomodel:YeastPathways_PWY-2301
  evidence_ids:
  - projection
findings:
- finding_id: inm2-stereospecific-substrate
  issue_key: inositol-yeast-20261212-inm2-l1-d3
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Direct INM2 L-1/D-3 substrate evidence remains uninspected
  description: The unsupported INM2 enables edge for biosynthetic L-1/D-3 phosphate
    is withheld. Exact GO-CAM provenance is retained as unresolved source history,
    and the preparation-specific D-1 assay remains attached to the INM2 magnesium-cofactor
    observation. The supported INM1 branch remains intact. This resolves the unsupported
    positive graph representation at a narrower scope; it does not establish INM2
    inactivity or recover a new biosynthetic-substrate experiment.
  target_ids:
  - gomodel:YeastPathways_PWY-2301
  field_paths:
  - mechanistic_edges
  evidence_ids:
  - native
  - primary
  - predecessor
  normalization_reason: A generic phosphatase annotation and a D-1 assay are no longer
    used as a positive catalyst edge for the distinct L-1/D-3 biosynthetic substrate.
    Source-defined duplicate chemistry remains separately labeled with unassigned
    catalyst.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/myo-inositol-biosynthesis.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T122911Z-inositol-yeast-causal-graph
    finding_id: inm2-stereospecific-substrate
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T120535Z-inositol-evidence-format-evidence-followup
    finding_id: inm2-stereospecific-substrate
  disposition_reason: The sole INM2 biosynthetic catalyst edge is removed through
    native curation history, its source assertion remains traceable, and its experimental
    qualifier is preserved on the supported D-1-assay magnesium observation. A complete
    supported INO1-to-INM1 chemical route remains; no unsupported INM2-specific branch
    is asserted.
actions:
- action_id: resolve-inm2-substrate-evidence
  description: Completed for the present graph by inspecting original source provenance
    and exact primary substrate/preparation evidence, withholding the unsupported
    INM2 L-1/D-3 pairing and preserving the supported INM1 route. Future reinstatement
    requires direct INM2 biosynthetic-substrate evidence with exact preparation, stereochemistry,
    product detection and controls.
  finding_ids:
  - inm2-stereospecific-substrate
  target_ids:
  - gomodel:YeastPathways_PWY-2301
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/myo-inositol-biosynthesis.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify yeast protein identity, preparation, substrate stereochemistry, product
    detection, controls and conditions; distinguish generic D-1 activity from the
    biosynthetic L-1/D-3 reaction.
  - Update through native curation/history, regenerate projections, pass required
    checks and save a successor scientific assessment.
limitations:
- Agent self-review; no independent or human approval.
- INM2 L-1/D-3 substrate turnover remains unresolved. Withholding its positive catalyst
  edge does not establish inactivity.
- The INM1 dual-enantiomer result is reported as data not shown. The 2000 PDF substrate-concentration
  ambiguity is not silently corrected or used for numerical inference.
- Historical IMPase sequence equivalence, the INM1 genomic donor and exact fusion
  boundaries remain unresolved; the S288c reference model is not equated with every
  experimental preparation.
- INO1 structural support remains indexed-abstract scoped. No elementary proton-transfer
  sequence or universal native metal occupancy is asserted.
- The duplicate source-defined phosphatase activity retains formal chemistry and source-scoped
  location/membership, without an INM2 catalyst claim. No measured physiological flux,
  obligatory channeling or unique INM1 essentiality is inferred.
- All seven reused source objects and catalogue records were reverified locally. Local
  presence does not establish successful shared publication.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261214T120535Z-inositol-evidence-format-evidence-followup
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
