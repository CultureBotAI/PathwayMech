# Scientific successor review of nitrate reduction VIII (dissimilatory)

- Review: 20261215T044629Z-nrz-assembly-scope-correction
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T04:45:25.995704Z
- Finished UTC: 2026-12-15T04:46:29.146339Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 100-edge E. coli nitrate graph gains eight preparation-scoped 1987 evidence updates and leaves three disputed NRZ membership coefficients unspecified. Exact conflicting source counts remain evidence, while the graph no longer selects one as a physical assembly ratio. The prior graph quantity defect is resolved at this narrowed scope; biological stoichiometry remains uncertain.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected primary-evidence correction and all predecessor findings.

Selection: One of three source-supported corrections in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 2aa086101789491cfff9fcc875be9f133b159016.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY0-1352 | data/pathways/nitrate-reduction-viii.yaml | maintained | nitrate reduction VIII (dissimilatory) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:PWY0-1352 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:PWY0-1352 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/hspb-myx3/kgx | passed | True | MetaCyc:PWY0-1352 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:PWY0-1352 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:PWY0-1352 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY0-1352 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY0-1352 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY0-1352 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:PWY0-1352 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:PWY0-1352 | 8398 passed, 3 skipped, 22 warnings in 2282.57s (0:38:02) |
| git diff --check | passed | True | MetaCyc:PWY0-1352 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:PWY0-1352.

The 100-edge E. coli nitrate graph gains eight preparation-scoped 1987 evidence updates and leaves three disputed NRZ membership coefficients unspecified. Exact conflicting source counts remain evidence, while the graph no longer selects one as a physical assembly ratio. The prior graph quantity defect is resolved at this narrowed scope; biological stoichiometry remains uncertain.

### Experimental scope and causal interpretation

evidence: supported. Targets: MetaCyc:PWY0-1352.

The original 1987 nine-page article was read completely as extracted text, with five selected page images inspected for preparation, tables and subunit figures. LCB79/pLCB14 membrane activity and whole-cell formate-linked nitrate reduction support distinct preparations. The explicit 1 alpha:1 beta calculation concerns parental nitrate reductase A, not NRZ. Approximately 150-kDa and 60-kDa NRZ species and absent gamma under preparation conditions do not establish whole-complex multiplicity. Bulk membrane cytochrome and HQNO inhibition likewise do not measure NarV copy number or direct inhibitor binding. Previously inspected 1990 purification/FNR and 1999 RpoS evidence are preserved, with their assay differences explicit.

### Explicit predecessor finding reassessment

completeness: supported. Targets: MetaCyc:PWY0-1352.

The conflicting native 1:1:1, NarZ 1:1:2 and NarY/V dimer-of-trimers annotations remain accurately attributed. The three NRZ has_part edges now assert constituent membership without coefficients; blank coefficients mean unspecified, not one. This removes the selected graph ratio that motivated the quantity finding. Original source assertions and their provenance remain intact. Primary mass, gel and spectral evidence are disclosed as insufficient to settle the biological ratio; that uncertainty is no longer encoded as a positive quantitative graph assertion.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:PWY0-1352.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### nrz-assembly-conflict: NRZ assembly annotations do not establish one measured component ratio

major / resolved / confirmed; issue key: nitrate-viii-20261213-nrz-assembly.

The graph no longer selects coefficient one for each NRZ subunit. All three membership coefficients are unspecified, while the conflicting exact source annotations remain in evidence and explanatory text. Inspected 1987 and 1990 composition data do not resolve a measured whole-complex ratio; the representation is repaired by narrowing the graph claim to supported membership, not by claiming that the biological disagreement is experimentally settled.

Disposition: The three curated NRZ membership edges no longer assign copy numbers. Exact conflicting annotations are preserved as attributed evidence, and inspected primary composition results support the explicit measurement limits. This resolves the graph quantity defect without claiming that the biological assembly ratio is known.

## Recommended Actions And Acceptance Checks

### resolve-nrz-assembly-conflict

Completed for the graph representation: inspect original preparation/composition evidence, retain exact source assertions, and leave all three NRZ assembly coefficients unspecified. Assign a future whole-complex ratio only with appropriate direct evidence; do not transfer nitrate-reductase-A ratios or heat-solubilized apparent masses.

- Preserve exact source versions, organism and preparation boundaries; do not replace unavailable originals with older snapshots without documenting changes.
- Save supported record changes through native history, run required gates, inspect generated projections and persist a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/nitrate-reduction-viii.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record contains 100 edges and 110 references. The complete prior reading plus all source-bound changes and final projection residuals cover the exact current record. |
| primary | research/causal_graphs/2026-12-10/nicotine-myxochelin-nrz-source-followups.json; Record-specific source bindings, source locations, exact before/after hashes and scientific scope; primary reading receipts identified there. | supports | The original 1987 nine-page article was read completely as extracted text, with five selected page images inspected for preparation, tables and subunit figures. LCB79/pLCB14 membrane activity and whole-cell formate-linked nitrate reduction support distinct preparations. The explicit 1 alpha:1 beta calculation concerns parental nitrate reductase A, not NRZ. Approximately 150-kDa and 60-kDa NRZ species and absent gamma under preparation conditions do not establish whole-complex multiplicity. Bulk membrane cytochrome and HQNO inhibition likewise do not measure NarV copy number or direct inhibitor binding. Previously inspected 1990 purification/FNR and 1999 RpoS evidence are preserved, with their assay differences explicit. |
| predecessor | reviews/structured/20261215T011152Z-nrz-primary-followup/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The conflicting native 1:1:1, NarZ 1:1:2 and NarY/V dimer-of-trimers annotations remain accurately attributed. The three NRZ has_part edges now assert constituent membership without coefficients; blank coefficients mean unspecified, not one. This removes the selected graph ratio that motivated the quantity finding. Original source assertions and their provenance remain intact. Primary mass, gel and spectral evidence are disclosed as insufficient to settle the biological ratio; that uncertainty is no longer encoded as a positive quantitative graph assertion. |
| projection | Final generated record page and KGX export for MetaCyc:PWY0-1352; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/hspb-myx3/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/hspb-myx3/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by reading every final residual and new history. All target KGX edges and contexts match the native record, including coefficients; unrelated records, authorities and mappings remain unchanged. |

## Limits And Additional Notes

- Agent self-review; no independent or human approval.
- Whole-complex NRZ stoichiometry remains unresolved. The graph asserts membership without copy-number coefficients; it does not adjudicate the contradictory source annotations.
- Only 1987 page images 1, 2, 4, 7 and 8 were inspected in addition to the complete extracted text. Other figures were not visually rechecked in this acquisition.
- Artificial viologen assays, whole-cell formate respiration and purified/membrane preparations are not interchangeable. Generic quinone capability and source-defined proton accounting do not establish exclusive physiological preference or universally measured coupling.
- NRZ protein/cofactor assignments based on homology remain attributed as such. Preparation-dependent absence of gamma is not biological absence.
- The 1987 original is durably registered locally; its selected publication attempt returned exit 2, so Drive publication remains pending.
- Existing NDH-I construct, quinone-analogue, coupling-model and historical-source limitations remain explicit in the complete record.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T044629Z-nrz-assembly-scope-correction
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of nitrate reduction VIII (dissimilatory)
started_at: '2026-12-15T04:45:25.995704Z'
finished_at: '2026-12-15T04:46:29.146339Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent curated and reassessed this record; no independent
    or human approval is claimed.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: The 100-edge E. coli nitrate graph gains eight preparation-scoped 1987 evidence
  updates and leaves three disputed NRZ membership coefficients unspecified. Exact
  conflicting source counts remain evidence, while the graph no longer selects one
  as a physical assembly ratio. The prior graph quantity defect is resolved at this
  narrowed scope; biological stoichiometry remains uncertain.
source:
  git_revision: 2aa086101789491cfff9fcc875be9f133b159016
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
  - path: data/pathways/nitrate-reduction-viii.yaml
    sha256: 28036ee7398772999e4167569a44f5dd54540f8e4504869ac08b4e07556b6446
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 1ee8a89207729b9637806db258f33e5f9acc43cf8ec539f92c4027f5b84b27a2
    role: context
  - path: research/causal_graphs/2026-12-10/nicotine-myxochelin-nrz-source-followups.json
    sha256: d36db90c3e8b130be26f941b11616ee8b17054502ff073bf4a924a670faf5391
    role: context
  - path: reviews/structured/20261215T011152Z-nrz-primary-followup/review.yaml
    sha256: 8b819aae5f5a60adfab1299d02fcef116892e9723c26411e58a9c07fdb845393
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: 2e45ba21ec5df6232a0675cc4e09e9442fd10abec7185bf55e842a296f2a3a64
    role: context
  - path: src/pathwaymech/mechanism_view.py
    sha256: 1fed78e501ec4587c04786f5ade04fb61e42ee8f9120082a6b8144f5c988c644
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
  - path: tests/test_linkml_schema.py
    sha256: 5879f97ae326b65db8284cfe7867fd23970afe59d318b5bb93a6fc5ecf65b81f
    role: context
  - path: tests/test_mechanism_quantity_changes.py
    sha256: 614c878311db355aa13834ed91397fa927345dd13e0394ccf83d33efa3b30a85
    role: context
targets:
- target_id: MetaCyc:PWY0-1352
  path: data/pathways/nitrate-reduction-viii.yaml
  label: nitrate reduction VIII (dissimilatory)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nitrate-reduction-viii.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected primary-evidence correction and all predecessor findings.
  selection: One of three source-supported corrections in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY0-1352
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
  - MetaCyc:PWY0-1352
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY0-1352
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/hspb-myx3/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/hspb-myx3/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY0-1352
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY0-1352
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY0-1352
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY0-1352
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY0-1352
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY0-1352
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY0-1352
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8398 passed, 3 skipped, 22 warnings in 2282.57s (0:38:02)
  target_ids:
  - MetaCyc:PWY0-1352
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY0-1352
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/nitrate-reduction-viii.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T04:45:29.842754Z'
  support: supports
  snapshot_sha256: 28036ee7398772999e4167569a44f5dd54540f8e4504869ac08b4e07556b6446
  summary: The current native record contains 100 edges and 110 references. The complete
    prior reading plus all source-bound changes and final projection residuals cover
    the exact current record.
- evidence_id: primary
  kind: record_content
  reference: research/causal_graphs/2026-12-10/nicotine-myxochelin-nrz-source-followups.json
  locator: Record-specific source bindings, source locations, exact before/after hashes
    and scientific scope; primary reading receipts identified there.
  accessed_at: '2026-12-15T04:45:29.842754Z'
  support: supports
  snapshot_sha256: d36db90c3e8b130be26f941b11616ee8b17054502ff073bf4a924a670faf5391
  summary: The original 1987 nine-page article was read completely as extracted text,
    with five selected page images inspected for preparation, tables and subunit figures.
    LCB79/pLCB14 membrane activity and whole-cell formate-linked nitrate reduction
    support distinct preparations. The explicit 1 alpha:1 beta calculation concerns
    parental nitrate reductase A, not NRZ. Approximately 150-kDa and 60-kDa NRZ species
    and absent gamma under preparation conditions do not establish whole-complex multiplicity.
    Bulk membrane cytochrome and HQNO inhibition likewise do not measure NarV copy
    number or direct inhibitor binding. Previously inspected 1990 purification/FNR
    and 1999 RpoS evidence are preserved, with their assay differences explicit.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T011152Z-nrz-primary-followup/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T04:45:29.842754Z'
  support: context_only
  snapshot_sha256: 8b819aae5f5a60adfab1299d02fcef116892e9723c26411e58a9c07fdb845393
  summary: The conflicting native 1:1:1, NarZ 1:1:2 and NarY/V dimer-of-trimers annotations
    remain accurately attributed. The three NRZ has_part edges now assert constituent
    membership without coefficients; blank coefficients mean unspecified, not one.
    This removes the selected graph ratio that motivated the quantity finding. Original
    source assertions and their provenance remain intact. Primary mass, gel and spectral
    evidence are disclosed as insufficient to settle the biological ratio; that uncertainty
    is no longer encoded as a positive quantitative graph assertion.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:PWY0-1352
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/hspb-myx3/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/hspb-myx3/final-output-checks.json
  accessed_at: '2026-12-15T04:45:29.842754Z'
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
  summary: The 100-edge E. coli nitrate graph gains eight preparation-scoped 1987
    evidence updates and leaves three disputed NRZ membership coefficients unspecified.
    Exact conflicting source counts remain evidence, while the graph no longer selects
    one as a physical assembly ratio. The prior graph quantity defect is resolved
    at this narrowed scope; biological stoichiometry remains uncertain.
  target_ids:
  - MetaCyc:PWY0-1352
  evidence_ids:
  - native
  - primary
- assessment_id: source-specific-support
  area: evidence
  topic: Experimental scope and causal interpretation
  outcome: supported
  summary: The original 1987 nine-page article was read completely as extracted text,
    with five selected page images inspected for preparation, tables and subunit figures.
    LCB79/pLCB14 membrane activity and whole-cell formate-linked nitrate reduction
    support distinct preparations. The explicit 1 alpha:1 beta calculation concerns
    parental nitrate reductase A, not NRZ. Approximately 150-kDa and 60-kDa NRZ species
    and absent gamma under preparation conditions do not establish whole-complex multiplicity.
    Bulk membrane cytochrome and HQNO inhibition likewise do not measure NarV copy
    number or direct inhibitor binding. Previously inspected 1990 purification/FNR
    and 1999 RpoS evidence are preserved, with their assay differences explicit.
  target_ids:
  - MetaCyc:PWY0-1352
  evidence_ids:
  - native
  - primary
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: supported
  summary: The conflicting native 1:1:1, NarZ 1:1:2 and NarY/V dimer-of-trimers annotations
    remain accurately attributed. The three NRZ has_part edges now assert constituent
    membership without coefficients; blank coefficients mean unspecified, not one.
    This removes the selected graph ratio that motivated the quantity finding. Original
    source assertions and their provenance remain intact. Primary mass, gel and spectral
    evidence are disclosed as insufficient to settle the biological ratio; that uncertainty
    is no longer encoded as a positive quantitative graph assertion.
  target_ids:
  - MetaCyc:PWY0-1352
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
  - MetaCyc:PWY0-1352
  evidence_ids:
  - projection
findings:
- finding_id: nrz-assembly-conflict
  issue_key: nitrate-viii-20261213-nrz-assembly
  category: quantity
  severity: major
  status: resolved
  certainty: confirmed
  title: NRZ assembly annotations do not establish one measured component ratio
  description: The graph no longer selects coefficient one for each NRZ subunit. All
    three membership coefficients are unspecified, while the conflicting exact source
    annotations remain in evidence and explanatory text. Inspected 1987 and 1990 composition
    data do not resolve a measured whole-complex ratio; the representation is repaired
    by narrowing the graph claim to supported membership, not by claiming that the
    biological disagreement is experimentally settled.
  target_ids:
  - MetaCyc:PWY0-1352
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nitrate-reduction-viii.yaml
    role: maintained pathway record
  field_paths:
  - mechanistic_edges
  - references
  evidence_ids:
  - native
  - primary
  - predecessor
  normalization_reason: The prior selected-count representation has been removed.
    Supported component membership remains, and explicit absence of a coefficient
    cannot be interpreted as one. Unresolved biological stoichiometry is retained
    as a limitation rather than a positive unsupported graph claim.
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T171951Z-nitrate-dissimilatory-ecoli-causal-graph
    finding_id: nrz-assembly-conflict
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T011152Z-nrz-primary-followup
    finding_id: nrz-assembly-conflict
  disposition_reason: The three curated NRZ membership edges no longer assign copy
    numbers. Exact conflicting annotations are preserved as attributed evidence, and
    inspected primary composition results support the explicit measurement limits.
    This resolves the graph quantity defect without claiming that the biological assembly
    ratio is known.
actions:
- action_id: resolve-nrz-assembly-conflict
  description: 'Completed for the graph representation: inspect original preparation/composition
    evidence, retain exact source assertions, and leave all three NRZ assembly coefficients
    unspecified. Assign a future whole-complex ratio only with appropriate direct
    evidence; do not transfer nitrate-reductase-A ratios or heat-solubilized apparent
    masses.'
  finding_ids:
  - nrz-assembly-conflict
  target_ids:
  - MetaCyc:PWY0-1352
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nitrate-reduction-viii.yaml
    role: maintained pathway record
  acceptance_checks:
  - Preserve exact source versions, organism and preparation boundaries; do not replace
    unavailable originals with older snapshots without documenting changes.
  - Save supported record changes through native history, run required gates, inspect
    generated projections and persist a successor scientific assessment.
limitations:
- Agent self-review; no independent or human approval.
- Whole-complex NRZ stoichiometry remains unresolved. The graph asserts membership
  without copy-number coefficients; it does not adjudicate the contradictory source
  annotations.
- Only 1987 page images 1, 2, 4, 7 and 8 were inspected in addition to the complete
  extracted text. Other figures were not visually rechecked in this acquisition.
- Artificial viologen assays, whole-cell formate respiration and purified/membrane
  preparations are not interchangeable. Generic quinone capability and source-defined
  proton accounting do not establish exclusive physiological preference or universally
  measured coupling.
- NRZ protein/cofactor assignments based on homology remain attributed as such. Preparation-dependent
  absence of gamma is not biological absence.
- The 1987 original is durably registered locally; its selected publication attempt
  returned exit 2, so Drive publication remains pending.
- Existing NDH-I construct, quinone-analogue, coupling-model and historical-source
  limitations remain explicit in the complete record.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T011152Z-nrz-primary-followup
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
