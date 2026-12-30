# Scientific successor review of ethanol degradation

- Review: 20261215T054254Z-ald2-catalyst-scope-correction
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T05:42:49.199730Z
- Finished UTC: 2026-12-15T05:42:54.917776Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 68-edge ethanol-degradation graph retains the supported ADH-to-ALD3-to-ACS chemical route while withholding the unverified additional ALD2 acetaldehyde catalyst pairing. All 33 material coefficients and the original source assertion remain; physiological isozyme contributions and compartment transfer remain qualified.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected primary-evidence correction and all predecessor findings.

Selection: One source-supported correction in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 87460190c04c36f399065cd1f2ae56563f3f93a6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-4300 | data/pathways/ethanol-degradation.yaml | maintained | ethanol degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-4300 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-4300 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/enzyme-scope-source5/kgx | passed | True | gomodel:YeastPathways_PWY3O-4300 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-4300 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-4300 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-4300 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-4300 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-4300 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-4300 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-4300 | 8398 passed, 3 skipped, 22 warnings in 2397.33s (0:39:57) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-4300 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY3O-4300.

The 68-edge ethanol-degradation graph retains the supported ADH-to-ALD3-to-ACS chemical route while withholding the unverified additional ALD2 acetaldehyde catalyst pairing. All 33 material coefficients and the original source assertion remain; physiological isozyme contributions and compartment transfer remain qualified.

### Experimental scope and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-4300.

The exact archived GO-CAM fact 43 identifies current ALD2/SGD:S000004780 through automatically integrated combinatorial evidence, GO_REF:0000123 and SGD_PWY:PWY3O-4300. Current P47771 retains generic aldehyde-dehydrogenase and ethanol-function annotations. The inspected 1999 original explicitly purifies recombinant Ald3 from a copper-induced GST construct in DY150 and measures acetaldehyde/NAD turnover after thrombin cleavage. Its ethanol-growth and stress-extract comparisons delete ALD2 and ALD3 together; its suggestion of similar enzymatic properties is based on 92% sequence identity. These results do not isolate current ALD2 acetaldehyde turnover. Printed p.830 also distinguishes the historical mitochondrial ALD2/YOR374W name from current ALD2/YMR170C. Original annotations and unresolved activity remain traceable; all retained ALD3 assay qualifiers are unchanged.

### Explicit predecessor finding reassessment

completeness: supported. Targets: gomodel:YeastPathways_PWY3O-4300.

The positive ALD2 enzyme/activity pairing that motivated the finding is withheld, while the supported ALD3 catalyst supplies the same retained balanced activity. This removes an unsupported extra catalyst claim without deleting a pathway reaction or declaring ALD2 inactive. Its exact source assertion, protein identity, location annotation and generic enzyme evidence remain documented. Supported ADH1/ADH2, ALD3 and ACS1/ACS2 activities provide a conditional connected route; this does not establish exclusive physiological flux, direct transport or exact S288C equivalence for every assayed preparation. The graph representation defect is resolved at that narrowed scope, while the ALD2-specific biological question remains a limitation.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-4300.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### ald2-specificity: Resolve ald2 specificity evidence

major / resolved / confirmed; issue key: ethanol-degradation-20261212-ald2-specificity.

The unsupported individual ALD2 enables edge for acetaldehyde oxidation is withheld, and the exact GO-CAM assertion and generic annotation remain traceable source history. Purified ALD3 evidence and the complete formal route remain intact. The 1999 double deletion and homology statement are no longer presented as a positive individual ALD2 catalyst pairing. ALD2 turnover and its physiological contribution remain unresolved; inactivity is not inferred.

Disposition: Native curation removes edge-044, preserves its exact source provenance, retains the supported ALD3 activity and clarifies the joint deletion and historical gene-name scopes. No positive ALD2/acetaldehyde edge remains.

## Recommended Actions And Acceptance Checks

### resolve-ald2-specificity

Completed for the current representation by checking exact gene identity, primary preparation and substrate evidence, withholding the unverified ALD2 pairing and retaining the supported ALD3 route. A future ALD2 edge requires independently inspected individual substrate/cofactor-specific support; historical mitochondrial ALD2 studies must not be assigned to current YMR170C.

- Find primary evidence for each exact enzyme/material pair.
- Distinguish whole-cell genetics, extract activity and purified assays.
- Verify donor, expression host, tag, reaction direction and compartment scope.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/ethanol-degradation.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record contains 68 edges and 16 references. The complete prior reading plus all source-bound changes and final projection residuals cover the exact current record. |
| primary | research/causal_graphs/2026-12-10/enzyme-scope-source-followup.json; Record-specific source bindings, source locations, exact before/after hashes and scientific scope; primary reading receipts identified there. | supports | The exact archived GO-CAM fact 43 identifies current ALD2/SGD:S000004780 through automatically integrated combinatorial evidence, GO_REF:0000123 and SGD_PWY:PWY3O-4300. Current P47771 retains generic aldehyde-dehydrogenase and ethanol-function annotations. The inspected 1999 original explicitly purifies recombinant Ald3 from a copper-induced GST construct in DY150 and measures acetaldehyde/NAD turnover after thrombin cleavage. Its ethanol-growth and stress-extract comparisons delete ALD2 and ALD3 together; its suggestion of similar enzymatic properties is based on 92% sequence identity. These results do not isolate current ALD2 acetaldehyde turnover. Printed p.830 also distinguishes the historical mitochondrial ALD2/YOR374W name from current ALD2/YMR170C. Original annotations and unresolved activity remain traceable; all retained ALD3 assay qualifiers are unchanged. |
| predecessor | reviews/structured/20261215T011152Z-ald3-primary-followup/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The positive ALD2 enzyme/activity pairing that motivated the finding is withheld, while the supported ALD3 catalyst supplies the same retained balanced activity. This removes an unsupported extra catalyst claim without deleting a pathway reaction or declaring ALD2 inactive. Its exact source assertion, protein identity, location annotation and generic enzyme evidence remain documented. Supported ADH1/ADH2, ALD3 and ACS1/ACS2 activities provide a conditional connected route; this does not establish exclusive physiological flux, direct transport or exact S288C equivalence for every assayed preparation. The graph representation defect is resolved at that narrowed scope, while the ALD2-specific biological question remains a limitation. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-4300; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/enzyme-scope-source5/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/enzyme-scope-source5/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by reading every final residual and new history. All target KGX edges and contexts match the native record, including coefficients; unrelated records, authorities and mappings remain unchanged. |

## Limits And Additional Notes

- Agent self-review; no independent or human approval.
- Current ALD2 acetaldehyde turnover and physiological contribution remain unresolved. Withholding its edge does not establish inactivity or unique ALD3 essentiality.
- Exact S288C allele equivalence is not established for every W303, DY150 or T2-3D-derived preparation. Whole-cell genetics, extract assays and purified recombinant protein remain distinct.
- Mitochondrial/nuclear transport and native isozyme flux remain unresolved. Conditional cytosolic handoffs are not direct transport or channeling claims; ALD3 cytoplasmic localization remains similarity-supported.
- ALD4/ALD5/ALD6 routes are outside this record scope. The retained six activity instances and their chemical roles are unchanged.
- The original 1999 article was rechecked at printed pp.830, 832, 837-838; earlier complete text and selected pixel reading scopes remain as recorded. No new primary acquisition, uninspected supplement coverage or remote publication success is claimed.
- Four reused source objects and their local catalog hashes were verified. Their earlier publication state remains pending.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T054254Z-ald2-catalyst-scope-correction
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of ethanol degradation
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
summary: The 68-edge ethanol-degradation graph retains the supported ADH-to-ALD3-to-ACS
  chemical route while withholding the unverified additional ALD2 acetaldehyde catalyst
  pairing. All 33 material coefficients and the original source assertion remain;
  physiological isozyme contributions and compartment transfer remain qualified.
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
  - path: data/pathways/ethanol-degradation.yaml
    sha256: b4d7250f49d3cf9ef3267436f471567b4b7a74fb8510bb0531e445bc994f6244
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 1ee8a89207729b9637806db258f33e5f9acc43cf8ec539f92c4027f5b84b27a2
    role: context
  - path: research/causal_graphs/2026-12-10/enzyme-scope-source-followup.json
    sha256: 7604f5ea2cb6fa2e978ab5c9aa39efd341043e740762df2d4c3dae88ee29ec43
    role: context
  - path: reviews/structured/20261215T011152Z-ald3-primary-followup/review.yaml
    sha256: 9e868ec1bee0ce45bdd5b69da2a9e6b30da2ff2e038f772678f9130cf9f15a24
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
- target_id: gomodel:YeastPathways_PWY3O-4300
  path: data/pathways/ethanol-degradation.yaml
  label: ethanol degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ethanol-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected primary-evidence correction and all predecessor findings.
  selection: One source-supported correction in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-4300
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
  - gomodel:YeastPathways_PWY3O-4300
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/enzyme-scope-source5/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/enzyme-scope-source5/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8398 passed, 3 skipped, 22 warnings in 2397.33s (0:39:57)
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/ethanol-degradation.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T05:42:54.917776Z'
  support: supports
  snapshot_sha256: b4d7250f49d3cf9ef3267436f471567b4b7a74fb8510bb0531e445bc994f6244
  summary: The current native record contains 68 edges and 16 references. The complete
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
  summary: The exact archived GO-CAM fact 43 identifies current ALD2/SGD:S000004780
    through automatically integrated combinatorial evidence, GO_REF:0000123 and SGD_PWY:PWY3O-4300.
    Current P47771 retains generic aldehyde-dehydrogenase and ethanol-function annotations.
    The inspected 1999 original explicitly purifies recombinant Ald3 from a copper-induced
    GST construct in DY150 and measures acetaldehyde/NAD turnover after thrombin cleavage.
    Its ethanol-growth and stress-extract comparisons delete ALD2 and ALD3 together;
    its suggestion of similar enzymatic properties is based on 92% sequence identity.
    These results do not isolate current ALD2 acetaldehyde turnover. Printed p.830
    also distinguishes the historical mitochondrial ALD2/YOR374W name from current
    ALD2/YMR170C. Original annotations and unresolved activity remain traceable; all
    retained ALD3 assay qualifiers are unchanged.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T011152Z-ald3-primary-followup/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T05:42:54.917776Z'
  support: context_only
  snapshot_sha256: 9e868ec1bee0ce45bdd5b69da2a9e6b30da2ff2e038f772678f9130cf9f15a24
  summary: The positive ALD2 enzyme/activity pairing that motivated the finding is
    withheld, while the supported ALD3 catalyst supplies the same retained balanced
    activity. This removes an unsupported extra catalyst claim without deleting a
    pathway reaction or declaring ALD2 inactive. Its exact source assertion, protein
    identity, location annotation and generic enzyme evidence remain documented. Supported
    ADH1/ADH2, ALD3 and ACS1/ACS2 activities provide a conditional connected route;
    this does not establish exclusive physiological flux, direct transport or exact
    S288C equivalence for every assayed preparation. The graph representation defect
    is resolved at that narrowed scope, while the ALD2-specific biological question
    remains a limitation.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-4300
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
  summary: The 68-edge ethanol-degradation graph retains the supported ADH-to-ALD3-to-ACS
    chemical route while withholding the unverified additional ALD2 acetaldehyde catalyst
    pairing. All 33 material coefficients and the original source assertion remain;
    physiological isozyme contributions and compartment transfer remain qualified.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
  evidence_ids:
  - native
  - primary
- assessment_id: source-specific-support
  area: evidence
  topic: Experimental scope and causal interpretation
  outcome: supported
  summary: The exact archived GO-CAM fact 43 identifies current ALD2/SGD:S000004780
    through automatically integrated combinatorial evidence, GO_REF:0000123 and SGD_PWY:PWY3O-4300.
    Current P47771 retains generic aldehyde-dehydrogenase and ethanol-function annotations.
    The inspected 1999 original explicitly purifies recombinant Ald3 from a copper-induced
    GST construct in DY150 and measures acetaldehyde/NAD turnover after thrombin cleavage.
    Its ethanol-growth and stress-extract comparisons delete ALD2 and ALD3 together;
    its suggestion of similar enzymatic properties is based on 92% sequence identity.
    These results do not isolate current ALD2 acetaldehyde turnover. Printed p.830
    also distinguishes the historical mitochondrial ALD2/YOR374W name from current
    ALD2/YMR170C. Original annotations and unresolved activity remain traceable; all
    retained ALD3 assay qualifiers are unchanged.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
  evidence_ids:
  - native
  - primary
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: supported
  summary: The positive ALD2 enzyme/activity pairing that motivated the finding is
    withheld, while the supported ALD3 catalyst supplies the same retained balanced
    activity. This removes an unsupported extra catalyst claim without deleting a
    pathway reaction or declaring ALD2 inactive. Its exact source assertion, protein
    identity, location annotation and generic enzyme evidence remain documented. Supported
    ADH1/ADH2, ALD3 and ACS1/ACS2 activities provide a conditional connected route;
    this does not establish exclusive physiological flux, direct transport or exact
    S288C equivalence for every assayed preparation. The graph representation defect
    is resolved at that narrowed scope, while the ALD2-specific biological question
    remains a limitation.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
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
  - gomodel:YeastPathways_PWY3O-4300
  evidence_ids:
  - projection
findings:
- finding_id: ald2-specificity
  issue_key: ethanol-degradation-20261212-ald2-specificity
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Resolve ald2 specificity evidence
  description: The unsupported individual ALD2 enables edge for acetaldehyde oxidation
    is withheld, and the exact GO-CAM assertion and generic annotation remain traceable
    source history. Purified ALD3 evidence and the complete formal route remain intact.
    The 1999 double deletion and homology statement are no longer presented as a positive
    individual ALD2 catalyst pairing. ALD2 turnover and its physiological contribution
    remain unresolved; inactivity is not inferred.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
  field_paths:
  - mechanistic_edges[edge-044]
  evidence_ids:
  - native
  - primary
  - predecessor
  normalization_reason: The review finding identified a positive individual catalyst
    assertion exceeding the inspected experiment. Withdrawing that extra pairing resolves
    the graph defect without claiming a new experiment or settling ALD2 biochemistry.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ethanol-degradation.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001049Z-ethanol-degradation-yeast-causal-graph
    finding_id: ald2-specificity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T011152Z-ald3-primary-followup
    finding_id: ald2-specificity
  disposition_reason: Native curation removes edge-044, preserves its exact source
    provenance, retains the supported ALD3 activity and clarifies the joint deletion
    and historical gene-name scopes. No positive ALD2/acetaldehyde edge remains.
actions:
- action_id: resolve-ald2-specificity
  description: Completed for the current representation by checking exact gene identity,
    primary preparation and substrate evidence, withholding the unverified ALD2 pairing
    and retaining the supported ALD3 route. A future ALD2 edge requires independently
    inspected individual substrate/cofactor-specific support; historical mitochondrial
    ALD2 studies must not be assigned to current YMR170C.
  finding_ids:
  - ald2-specificity
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ethanol-degradation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Find primary evidence for each exact enzyme/material pair.
  - Distinguish whole-cell genetics, extract activity and purified assays.
  - Verify donor, expression host, tag, reaction direction and compartment scope.
limitations:
- Agent self-review; no independent or human approval.
- Current ALD2 acetaldehyde turnover and physiological contribution remain unresolved.
  Withholding its edge does not establish inactivity or unique ALD3 essentiality.
- Exact S288C allele equivalence is not established for every W303, DY150 or T2-3D-derived
  preparation. Whole-cell genetics, extract assays and purified recombinant protein
  remain distinct.
- Mitochondrial/nuclear transport and native isozyme flux remain unresolved. Conditional
  cytosolic handoffs are not direct transport or channeling claims; ALD3 cytoplasmic
  localization remains similarity-supported.
- ALD4/ALD5/ALD6 routes are outside this record scope. The retained six activity instances
  and their chemical roles are unchanged.
- The original 1999 article was rechecked at printed pp.830, 832, 837-838; earlier
  complete text and selected pixel reading scopes remain as recorded. No new primary
  acquisition, uninspected supplement coverage or remote publication success is claimed.
- Four reused source objects and their local catalog hashes were verified. Their earlier
  publication state remains pending.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T011152Z-ald3-primary-followup
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
