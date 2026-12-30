# Scientific successor review of Mycobacterium tuberculosis trehalose biosynthesis

- Review: 20261215T054254Z-otsb2-manganese-scope-correction
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T05:42:49.199730Z
- Finished UTC: 2026-12-15T05:42:54.917776Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 52-edge trehalose graph withholds the unsupported positive OtsB2 manganese-cofactor assertion and preserves its exact source annotation and unresolved experimental scope. Magnesium support remains preparation-specific. All retained reaction roles, 20 coefficients and other graph assertions are unchanged.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected primary-evidence correction and all predecessor findings.

Selection: One source-supported correction in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 87460190c04c36f399065cd1f2ae56563f3f93a6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| Reactome:R-MTU-868688 | data/pathways/mycobacterium-trehalose-biosynthesis.yaml | maintained | Mycobacterium tuberculosis trehalose biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | Reactome:R-MTU-868688 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | Reactome:R-MTU-868688 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/enzyme-scope-source5/kgx | passed | True | Reactome:R-MTU-868688 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | Reactome:R-MTU-868688 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | Reactome:R-MTU-868688 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | Reactome:R-MTU-868688 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | Reactome:R-MTU-868688 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | Reactome:R-MTU-868688 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | Reactome:R-MTU-868688 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | Reactome:R-MTU-868688 | 8398 passed, 3 skipped, 22 warnings in 2397.33s (0:39:57) |
| git diff --check | passed | True | Reactome:R-MTU-868688 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: Reactome:R-MTU-868688.

The 52-edge trehalose graph withholds the unsupported positive OtsB2 manganese-cofactor assertion and preserves its exact source annotation and unresolved experimental scope. Magnesium support remains preparation-specific. All retained reaction roles, 20 coefficients and other graph assertions are unchanged.

### Experimental scope and causal interpretation

evidence: supported. Targets: Reactome:R-MTU-868688.

The inspected 2005 cation-panel Methods, Table III labels, values and caption report 2 mM added cations and phosphate release after 5 min at 37 C: manganese and no added cation both give 26% of the magnesium control. This comparison does not isolate manganese-specific stimulation. The exact UniProt collection does annotate manganese and magnesium with both 2004 and 2005 citations; that annotation is preserved without converting it into an experimentally resolved Mn edge. The 2004 abstract does not expose the required cation comparison. The previously inspected 2016 original separately supports a WT magnesium assay and magnesium modeling in SeMet L29M/L133M M1 crystals, without testing manganese replacement. Those preparations and occupancy limits remain distinct.

### Explicit predecessor finding reassessment

completeness: supported. Targets: Reactome:R-MTU-868688.

The positive graph assertion that motivated the manganese-support finding is removed, along with its now-unused manganese participant. Its original source, exact locator and unresolved biological question remain in the reference, magnesium-edge explanation, curation report and immutable predecessor. The graph asserts supported magnesium association without concluding that manganese is inactive. This resolves the representation defect at a narrower supported scope; it does not recover the full 2004 experiment or settle manganese biochemistry.

### Native and generated graph agreement

representation: supported. Targets: Reactome:R-MTU-868688.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### otsb2-manganese-support: Manganese cofactor assignment lacks resolved primary support

major / resolved / confirmed; issue key: mtu-trehalose-20261213-manganese-support.

The positive OtsB2 has_cofactor manganese edge is withheld because the inspected 2005 panel reports the same activity with manganese and with no added cation, while the full 2004 cation experiments remain unavailable. Exact UniProt annotation and source provenance are preserved as unresolved context. Magnesium evidence and its preparation qualifiers remain intact. The graph no longer asserts manganese-specific support that the inspected controls do not establish; manganese inactivity is not claimed.

Disposition: The single positive manganese-cofactor edge and its unused participant are removed through native curation history. Current explanation preserves the original annotation, the equal manganese/no-added-cation result and the missing full 2004 evidence. No unsupported manganese activation or inactivity assertion remains in the positive graph.

## Recommended Actions And Acceptance Checks

### resolve-otsb2-manganese

Completed for the current graph: inspect the cation-panel control comparison, retain exact source history and withhold the unsupported positive manganese edge. Any future reinstatement requires direct, preparation-specific metal-defined evidence that distinguishes manganese-dependent activity from residual activity without added cation.

- Distinguish residual activity without added cation from manganese-dependent activity and document assay controls.
- Write any supported edge change through native history, regenerate and validate, then save a successor assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/mycobacterium-trehalose-biosynthesis.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record contains 52 edges and 20 references. The complete prior reading plus all source-bound changes and final projection residuals cover the exact current record. |
| primary | research/causal_graphs/2026-12-10/enzyme-scope-source-followup.json; Record-specific source bindings, source locations, exact before/after hashes and scientific scope; primary reading receipts identified there. | supports | The inspected 2005 cation-panel Methods, Table III labels, values and caption report 2 mM added cations and phosphate release after 5 min at 37 C: manganese and no added cation both give 26% of the magnesium control. This comparison does not isolate manganese-specific stimulation. The exact UniProt collection does annotate manganese and magnesium with both 2004 and 2005 citations; that annotation is preserved without converting it into an experimentally resolved Mn edge. The 2004 abstract does not expose the required cation comparison. The previously inspected 2016 original separately supports a WT magnesium assay and magnesium modeling in SeMet L29M/L133M M1 crystals, without testing manganese replacement. Those preparations and occupancy limits remain distinct. |
| predecessor | reviews/structured/20261215T011152Z-otsb2-primary-followup/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The positive graph assertion that motivated the manganese-support finding is removed, along with its now-unused manganese participant. Its original source, exact locator and unresolved biological question remain in the reference, magnesium-edge explanation, curation report and immutable predecessor. The graph asserts supported magnesium association without concluding that manganese is inactive. This resolves the representation defect at a narrower supported scope; it does not recover the full 2004 experiment or settle manganese biochemistry. |
| projection | Final generated record page and KGX export for Reactome:R-MTU-868688; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/enzyme-scope-source5/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/enzyme-scope-source5/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by reading every final residual and new history. All target KGX edges and contexts match the native record, including coefficients; unrelated records, authorities and mappings remain unchanged. |

## Limits And Additional Notes

- Agent self-review; no independent or human approval.
- Manganese activity under other conditions remains unresolved. Removing a positive edge does not establish inactivity.
- The 2005 paper was inspected through an author-mirror transcription, not an original PDF. The 2004 source remains abstract-only.
- The 2016 original WT assay used magnesium without a manganese comparison; SeMet M1 crystal conditions do not measure native metal occupancy or binding stoichiometry.
- TreY/TreZ isolated H37Rv primary methods remain unavailable; retained catalytic assignments remain source-scoped.
- Polymer chain lengths, organisms, protein preparations and assay conditions remain distinct. No measured substrate channeling, universal essentiality or exclusive compartment is asserted.
- The four selected existing source objects and catalog records were reverified locally. No new shared-publication success is inferred from local presence.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T054254Z-otsb2-manganese-scope-correction
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of Mycobacterium tuberculosis trehalose biosynthesis
started_at: '2026-12-15T05:42:49.199730Z'
finished_at: '2026-12-15T05:42:54.917776Z'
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
summary: The 52-edge trehalose graph withholds the unsupported positive OtsB2 manganese-cofactor
  assertion and preserves its exact source annotation and unresolved experimental
  scope. Magnesium support remains preparation-specific. All retained reaction roles,
  20 coefficients and other graph assertions are unchanged.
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
  - path: data/pathways/mycobacterium-trehalose-biosynthesis.yaml
    sha256: fdfbfe7f598b0d1af5f652a5ef96f8c002a42763ee3d2ca3b1a81a91a2561013
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 1ee8a89207729b9637806db258f33e5f9acc43cf8ec539f92c4027f5b84b27a2
    role: context
  - path: research/causal_graphs/2026-12-10/enzyme-scope-source-followup.json
    sha256: 7604f5ea2cb6fa2e978ab5c9aa39efd341043e740762df2d4c3dae88ee29ec43
    role: context
  - path: reviews/structured/20261215T011152Z-otsb2-primary-followup/review.yaml
    sha256: f76b1b173c56cf4c36974cd1b03e7827a9580f3c1d58ca957392d26cdb7cf136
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
- target_id: Reactome:R-MTU-868688
  path: data/pathways/mycobacterium-trehalose-biosynthesis.yaml
  label: Mycobacterium tuberculosis trehalose biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mycobacterium-trehalose-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected primary-evidence correction and all predecessor findings.
  selection: One source-supported correction in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - Reactome:R-MTU-868688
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
  - Reactome:R-MTU-868688
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - Reactome:R-MTU-868688
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/enzyme-scope-source5/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/enzyme-scope-source5/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - Reactome:R-MTU-868688
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - Reactome:R-MTU-868688
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - Reactome:R-MTU-868688
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - Reactome:R-MTU-868688
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - Reactome:R-MTU-868688
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - Reactome:R-MTU-868688
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - Reactome:R-MTU-868688
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8398 passed, 3 skipped, 22 warnings in 2397.33s (0:39:57)
  target_ids:
  - Reactome:R-MTU-868688
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - Reactome:R-MTU-868688
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/mycobacterium-trehalose-biosynthesis.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T05:42:54.917776Z'
  support: supports
  snapshot_sha256: fdfbfe7f598b0d1af5f652a5ef96f8c002a42763ee3d2ca3b1a81a91a2561013
  summary: The current native record contains 52 edges and 20 references. The complete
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
  summary: 'The inspected 2005 cation-panel Methods, Table III labels, values and
    caption report 2 mM added cations and phosphate release after 5 min at 37 C: manganese
    and no added cation both give 26% of the magnesium control. This comparison does
    not isolate manganese-specific stimulation. The exact UniProt collection does
    annotate manganese and magnesium with both 2004 and 2005 citations; that annotation
    is preserved without converting it into an experimentally resolved Mn edge. The
    2004 abstract does not expose the required cation comparison. The previously inspected
    2016 original separately supports a WT magnesium assay and magnesium modeling
    in SeMet L29M/L133M M1 crystals, without testing manganese replacement. Those
    preparations and occupancy limits remain distinct.'
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T011152Z-otsb2-primary-followup/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T05:42:54.917776Z'
  support: context_only
  snapshot_sha256: f76b1b173c56cf4c36974cd1b03e7827a9580f3c1d58ca957392d26cdb7cf136
  summary: The positive graph assertion that motivated the manganese-support finding
    is removed, along with its now-unused manganese participant. Its original source,
    exact locator and unresolved biological question remain in the reference, magnesium-edge
    explanation, curation report and immutable predecessor. The graph asserts supported
    magnesium association without concluding that manganese is inactive. This resolves
    the representation defect at a narrower supported scope; it does not recover the
    full 2004 experiment or settle manganese biochemistry.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for Reactome:R-MTU-868688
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
  summary: The 52-edge trehalose graph withholds the unsupported positive OtsB2 manganese-cofactor
    assertion and preserves its exact source annotation and unresolved experimental
    scope. Magnesium support remains preparation-specific. All retained reaction roles,
    20 coefficients and other graph assertions are unchanged.
  target_ids:
  - Reactome:R-MTU-868688
  evidence_ids:
  - native
  - primary
- assessment_id: source-specific-support
  area: evidence
  topic: Experimental scope and causal interpretation
  outcome: supported
  summary: 'The inspected 2005 cation-panel Methods, Table III labels, values and
    caption report 2 mM added cations and phosphate release after 5 min at 37 C: manganese
    and no added cation both give 26% of the magnesium control. This comparison does
    not isolate manganese-specific stimulation. The exact UniProt collection does
    annotate manganese and magnesium with both 2004 and 2005 citations; that annotation
    is preserved without converting it into an experimentally resolved Mn edge. The
    2004 abstract does not expose the required cation comparison. The previously inspected
    2016 original separately supports a WT magnesium assay and magnesium modeling
    in SeMet L29M/L133M M1 crystals, without testing manganese replacement. Those
    preparations and occupancy limits remain distinct.'
  target_ids:
  - Reactome:R-MTU-868688
  evidence_ids:
  - native
  - primary
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: supported
  summary: The positive graph assertion that motivated the manganese-support finding
    is removed, along with its now-unused manganese participant. Its original source,
    exact locator and unresolved biological question remain in the reference, magnesium-edge
    explanation, curation report and immutable predecessor. The graph asserts supported
    magnesium association without concluding that manganese is inactive. This resolves
    the representation defect at a narrower supported scope; it does not recover the
    full 2004 experiment or settle manganese biochemistry.
  target_ids:
  - Reactome:R-MTU-868688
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
  - Reactome:R-MTU-868688
  evidence_ids:
  - projection
findings:
- finding_id: otsb2-manganese-support
  issue_key: mtu-trehalose-20261213-manganese-support
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Manganese cofactor assignment lacks resolved primary support
  description: The positive OtsB2 has_cofactor manganese edge is withheld because
    the inspected 2005 panel reports the same activity with manganese and with no
    added cation, while the full 2004 cation experiments remain unavailable. Exact
    UniProt annotation and source provenance are preserved as unresolved context.
    Magnesium evidence and its preparation qualifiers remain intact. The graph no
    longer asserts manganese-specific support that the inspected controls do not establish;
    manganese inactivity is not claimed.
  target_ids:
  - Reactome:R-MTU-868688
  field_paths:
  - mechanistic_edges
  evidence_ids:
  - native
  - primary
  - predecessor
  normalization_reason: The unsupported positive representation is removed while the
    competing source annotation and unresolved experimental question remain visible.
    This is a graph-scope correction, not a negative biochemical conclusion.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mycobacterium-trehalose-biosynthesis.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T210219Z-mtu-trehalose-causal-graph
    finding_id: otsb2-manganese-support
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T011152Z-otsb2-primary-followup
    finding_id: otsb2-manganese-support
  disposition_reason: The single positive manganese-cofactor edge and its unused participant
    are removed through native curation history. Current explanation preserves the
    original annotation, the equal manganese/no-added-cation result and the missing
    full 2004 evidence. No unsupported manganese activation or inactivity assertion
    remains in the positive graph.
actions:
- action_id: resolve-otsb2-manganese
  description: 'Completed for the current graph: inspect the cation-panel control
    comparison, retain exact source history and withhold the unsupported positive
    manganese edge. Any future reinstatement requires direct, preparation-specific
    metal-defined evidence that distinguishes manganese-dependent activity from residual
    activity without added cation.'
  finding_ids:
  - otsb2-manganese-support
  target_ids:
  - Reactome:R-MTU-868688
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mycobacterium-trehalose-biosynthesis.yaml
    role: maintained pathway record
  acceptance_checks:
  - Distinguish residual activity without added cation from manganese-dependent activity
    and document assay controls.
  - Write any supported edge change through native history, regenerate and validate,
    then save a successor assessment.
limitations:
- Agent self-review; no independent or human approval.
- Manganese activity under other conditions remains unresolved. Removing a positive
  edge does not establish inactivity.
- The 2005 paper was inspected through an author-mirror transcription, not an original
  PDF. The 2004 source remains abstract-only.
- The 2016 original WT assay used magnesium without a manganese comparison; SeMet
  M1 crystal conditions do not measure native metal occupancy or binding stoichiometry.
- TreY/TreZ isolated H37Rv primary methods remain unavailable; retained catalytic
  assignments remain source-scoped.
- Polymer chain lengths, organisms, protein preparations and assay conditions remain
  distinct. No measured substrate channeling, universal essentiality or exclusive
  compartment is asserted.
- The four selected existing source objects and catalog records were reverified locally.
  No new shared-publication success is inferred from local presence.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T011152Z-otsb2-primary-followup
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
