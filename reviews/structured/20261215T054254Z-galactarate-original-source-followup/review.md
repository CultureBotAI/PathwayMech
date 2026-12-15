# Scientific successor review of D-galactarate degradation I

- Review: 20261215T054254Z-galactarate-original-source-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T05:42:49.199730Z
- Finished UTC: 2026-12-15T05:42:54.917776Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 61-edge galactarate graph now distinguishes freshly recovered middle-reaction and GarD assembly source definitions from the still-unrecovered CPD-26279 chemical structure. All eleven coefficients, experimental qualifiers and material roles remain unchanged.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected primary-evidence correction and all predecessor findings.

Selection: One source-supported correction in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 87460190c04c36f399065cd1f2ae56563f3f93a6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:GALACTARDEG-PWY | data/pathways/d-galactarate-degradation-i.yaml | maintained | D-galactarate degradation I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:GALACTARDEG-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:GALACTARDEG-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/enzyme-scope-source5/kgx | passed | True | MetaCyc:GALACTARDEG-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:GALACTARDEG-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:GALACTARDEG-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:GALACTARDEG-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:GALACTARDEG-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:GALACTARDEG-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:GALACTARDEG-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:GALACTARDEG-PWY | 8398 passed, 3 skipped, 22 warnings in 2397.33s (0:39:57) |
| git diff --check | passed | True | MetaCyc:GALACTARDEG-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:GALACTARDEG-PWY.

The 61-edge galactarate graph now distinguishes freshly recovered middle-reaction and GarD assembly source definitions from the still-unrecovered CPD-26279 chemical structure. All eleven coefficients, experimental qualifiers and material roles remain unchanged.

### Experimental scope and causal interpretation

evidence: supported. Targets: MetaCyc:GALACTARDEG-PWY.

The exact original MetaCyc 27.0 KDGALDOL-RXN object places 5-KETO-4-DEOXY-D-GLUCARATE on the left and CPD-26279 plus pyruvate on the right, with a reversible definition. The exact TSA-REDUCT-RXN object defines right-to-left reduction from CPD-26279, NADH-P-OR-NOP and proton to glycerate and NAD-P-OR-NOP; generic NAD(P) alternatives remain explicit. CPLX0-8537 specifies two GALACTARDEHYDRA-MONOMER components, MG1655 source context and the GALACTARDEHYDRA-ENZRXN/GALACTARDEHYDRA-RXN catalyst linkage. Previously inspected monomer and reaction sources separately establish the retained P39829 and RHEA:16006 mappings. Database assembly annotations remain distinct from preparation-qualified recombinant dimer and activity observations.

### Explicit predecessor finding reassessment

completeness: concern. Targets: MetaCyc:GALACTARDEG-PWY.

Three of the four exact originals named by the prior finding are recovered and inspected with matching historical hashes. Their reaction definitions and assembly linkage can now be replayed. The CPD-26279 original remains unrecovered after the documented hidden-inclusive worktree and archive searches; its precise chemical stereochemistry is therefore still a retained historical assertion. Generic tartronate semialdehyde is not silently substituted, and the central exact-identity finding remains open.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:GALACTARDEG-PWY.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### historical-source-gap: Exact middle-step evidence cannot yet be independently replayed

major / open / confirmed; issue key: galactarate-20261210-unrecovered-exact-native-evidence.

Exact 27.0 KDGALDOL-RXN, TSA-REDUCT-RXN and CPLX0-8537 source objects are recovered and inspected. Their reaction roles, directions, NAD(P) classes and GarD component/catalyst links are corroborated. The separate CPD-26279 source object is still unrecovered, so its full (2R) chemical identity cannot be independently replayed. This remaining verification gap does not establish that historical stereochemistry is false.

## Recommended Actions And Acceptance Checks

### recover-exact-native-evidence

Recover the exact CPD-26279 original or independently inspect a source that establishes the complete chemical identity at the retained reaction endpoints. Preserve the now-replayed 27.0 reaction direction, NAD(P) alternatives and GarD assembly scope. Run native curation, final checks and a successor assessment after a supported change.

- Verify original identity and hash, complete stereochemistry, reaction orientation, NAD(P) alternatives and assembly-to-protein link.
- Compare every affected material, membership and catalyst edge against inspected exact source objects; preserve distinctions from stereounspecified Rhea chemistry.
- Publish any supported changes through the native curation and history paths, regenerate projections, run required gates and save a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/d-galactarate-degradation-i.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record contains 61 edges and 35 references. The complete prior reading plus all source-bound changes and final projection residuals cover the exact current record. |
| primary | research/causal_graphs/2026-12-10/enzyme-scope-source-followup.json; Record-specific source bindings, source locations, exact before/after hashes and scientific scope; primary reading receipts identified there. | supports | The exact original MetaCyc 27.0 KDGALDOL-RXN object places 5-KETO-4-DEOXY-D-GLUCARATE on the left and CPD-26279 plus pyruvate on the right, with a reversible definition. The exact TSA-REDUCT-RXN object defines right-to-left reduction from CPD-26279, NADH-P-OR-NOP and proton to glycerate and NAD-P-OR-NOP; generic NAD(P) alternatives remain explicit. CPLX0-8537 specifies two GALACTARDEHYDRA-MONOMER components, MG1655 source context and the GALACTARDEHYDRA-ENZRXN/GALACTARDEHYDRA-RXN catalyst linkage. Previously inspected monomer and reaction sources separately establish the retained P39829 and RHEA:16006 mappings. Database assembly annotations remain distinct from preparation-qualified recombinant dimer and activity observations. |
| predecessor | reviews/structured/20261211T092647Z-galactarate-bacteria-causal-graph/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Three of the four exact originals named by the prior finding are recovered and inspected with matching historical hashes. Their reaction definitions and assembly linkage can now be replayed. The CPD-26279 original remains unrecovered after the documented hidden-inclusive worktree and archive searches; its precise chemical stereochemistry is therefore still a retained historical assertion. Generic tartronate semialdehyde is not silently substituted, and the central exact-identity finding remains open. |
| projection | Final generated record page and KGX export for MetaCyc:GALACTARDEG-PWY; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/enzyme-scope-source5/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/enzyme-scope-source5/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by reading every final residual and new history. All target KGX edges and contexts match the native record, including coefficients; unrelated records, authorities and mappings remain unchanged. |

## Limits And Additional Notes

- Agent self-review; no independent or human approval.
- Exact CPD-26279 stereochemistry remains evidence-limited; recovery of its reaction references does not recover its structure.
- GarL alternative-metal annotations and unresolved historical construct/donor details retain their prior qualified scopes; no new primary metal experiment is claimed.
- Recombinant GarD, MC4100 reporters, engineered GarK selection and BW25113 complementation remain distinct preparations.
- Three original objects and local catalog hashes are verified; their latest Drive publication attempts returned pending.
- Archive search includes hidden and ignored files in inventoried worktrees, with recorded size and depth exclusions; no whole-filesystem absence or corpus completion is claimed.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T054254Z-galactarate-original-source-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of D-galactarate degradation I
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
verdict: needs_curation
scientific_review: true
summary: The 61-edge galactarate graph now distinguishes freshly recovered middle-reaction
  and GarD assembly source definitions from the still-unrecovered CPD-26279 chemical
  structure. All eleven coefficients, experimental qualifiers and material roles remain
  unchanged.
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
  - path: data/pathways/d-galactarate-degradation-i.yaml
    sha256: 8090324f0aff5d7c4fe8b9c28e4ec31eb06671d0294e029f04d7d4cf2ef74ac0
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 1ee8a89207729b9637806db258f33e5f9acc43cf8ec539f92c4027f5b84b27a2
    role: context
  - path: research/causal_graphs/2026-12-10/enzyme-scope-source-followup.json
    sha256: 7604f5ea2cb6fa2e978ab5c9aa39efd341043e740762df2d4c3dae88ee29ec43
    role: context
  - path: reviews/structured/20261211T092647Z-galactarate-bacteria-causal-graph/review.yaml
    sha256: 984ca3de5bd3bff26f17540f6f2553038791069fedc1b5edf8c570db715f9085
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
- target_id: MetaCyc:GALACTARDEG-PWY
  path: data/pathways/d-galactarate-degradation-i.yaml
  label: D-galactarate degradation I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/d-galactarate-degradation-i.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected primary-evidence correction and all predecessor findings.
  selection: One source-supported correction in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:GALACTARDEG-PWY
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
  - MetaCyc:GALACTARDEG-PWY
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/enzyme-scope-source5/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/enzyme-scope-source5/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8398 passed, 3 skipped, 22 warnings in 2397.33s (0:39:57)
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/d-galactarate-degradation-i.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T05:42:54.917776Z'
  support: supports
  snapshot_sha256: 8090324f0aff5d7c4fe8b9c28e4ec31eb06671d0294e029f04d7d4cf2ef74ac0
  summary: The current native record contains 61 edges and 35 references. The complete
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
  summary: The exact original MetaCyc 27.0 KDGALDOL-RXN object places 5-KETO-4-DEOXY-D-GLUCARATE
    on the left and CPD-26279 plus pyruvate on the right, with a reversible definition.
    The exact TSA-REDUCT-RXN object defines right-to-left reduction from CPD-26279,
    NADH-P-OR-NOP and proton to glycerate and NAD-P-OR-NOP; generic NAD(P) alternatives
    remain explicit. CPLX0-8537 specifies two GALACTARDEHYDRA-MONOMER components,
    MG1655 source context and the GALACTARDEHYDRA-ENZRXN/GALACTARDEHYDRA-RXN catalyst
    linkage. Previously inspected monomer and reaction sources separately establish
    the retained P39829 and RHEA:16006 mappings. Database assembly annotations remain
    distinct from preparation-qualified recombinant dimer and activity observations.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261211T092647Z-galactarate-bacteria-causal-graph/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T05:42:54.917776Z'
  support: context_only
  snapshot_sha256: 984ca3de5bd3bff26f17540f6f2553038791069fedc1b5edf8c570db715f9085
  summary: Three of the four exact originals named by the prior finding are recovered
    and inspected with matching historical hashes. Their reaction definitions and
    assembly linkage can now be replayed. The CPD-26279 original remains unrecovered
    after the documented hidden-inclusive worktree and archive searches; its precise
    chemical stereochemistry is therefore still a retained historical assertion. Generic
    tartronate semialdehyde is not silently substituted, and the central exact-identity
    finding remains open.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:GALACTARDEG-PWY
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
  summary: The 61-edge galactarate graph now distinguishes freshly recovered middle-reaction
    and GarD assembly source definitions from the still-unrecovered CPD-26279 chemical
    structure. All eleven coefficients, experimental qualifiers and material roles
    remain unchanged.
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
  evidence_ids:
  - native
  - primary
- assessment_id: source-specific-support
  area: evidence
  topic: Experimental scope and causal interpretation
  outcome: supported
  summary: The exact original MetaCyc 27.0 KDGALDOL-RXN object places 5-KETO-4-DEOXY-D-GLUCARATE
    on the left and CPD-26279 plus pyruvate on the right, with a reversible definition.
    The exact TSA-REDUCT-RXN object defines right-to-left reduction from CPD-26279,
    NADH-P-OR-NOP and proton to glycerate and NAD-P-OR-NOP; generic NAD(P) alternatives
    remain explicit. CPLX0-8537 specifies two GALACTARDEHYDRA-MONOMER components,
    MG1655 source context and the GALACTARDEHYDRA-ENZRXN/GALACTARDEHYDRA-RXN catalyst
    linkage. Previously inspected monomer and reaction sources separately establish
    the retained P39829 and RHEA:16006 mappings. Database assembly annotations remain
    distinct from preparation-qualified recombinant dimer and activity observations.
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
  evidence_ids:
  - native
  - primary
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Three of the four exact originals named by the prior finding are recovered
    and inspected with matching historical hashes. Their reaction definitions and
    assembly linkage can now be replayed. The CPD-26279 original remains unrecovered
    after the documented hidden-inclusive worktree and archive searches; its precise
    chemical stereochemistry is therefore still a retained historical assertion. Generic
    tartronate semialdehyde is not silently substituted, and the central exact-identity
    finding remains open.
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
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
  - MetaCyc:GALACTARDEG-PWY
  evidence_ids:
  - projection
findings:
- finding_id: historical-source-gap
  issue_key: galactarate-20261210-unrecovered-exact-native-evidence
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Exact middle-step evidence cannot yet be independently replayed
  description: Exact 27.0 KDGALDOL-RXN, TSA-REDUCT-RXN and CPLX0-8537 source objects
    are recovered and inspected. Their reaction roles, directions, NAD(P) classes
    and GarD component/catalyst links are corroborated. The separate CPD-26279 source
    object is still unrecovered, so its full (2R) chemical identity cannot be independently
    replayed. This remaining verification gap does not establish that historical stereochemistry
    is false.
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
  field_paths:
  - references[id=MetaCyc:CPD-26279]
  - mechanistic_edges[id=galactarate-014]
  - mechanistic_edges[id=galactarate-016]
  evidence_ids:
  - native
  - primary
  - predecessor
  normalization_reason: Recovered reaction participant references do not independently
    supply the missing chemical object and its stereochemical structure; two central
    material roles still depend on that exact identity.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/d-galactarate-degradation-i.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261211T092647Z-galactarate-bacteria-causal-graph
    finding_id: historical-source-gap
actions:
- action_id: recover-exact-native-evidence
  description: Recover the exact CPD-26279 original or independently inspect a source
    that establishes the complete chemical identity at the retained reaction endpoints.
    Preserve the now-replayed 27.0 reaction direction, NAD(P) alternatives and GarD
    assembly scope. Run native curation, final checks and a successor assessment after
    a supported change.
  finding_ids:
  - historical-source-gap
  target_ids:
  - MetaCyc:GALACTARDEG-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/d-galactarate-degradation-i.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify original identity and hash, complete stereochemistry, reaction orientation,
    NAD(P) alternatives and assembly-to-protein link.
  - Compare every affected material, membership and catalyst edge against inspected
    exact source objects; preserve distinctions from stereounspecified Rhea chemistry.
  - Publish any supported changes through the native curation and history paths, regenerate
    projections, run required gates and save a successor scientific assessment.
limitations:
- Agent self-review; no independent or human approval.
- Exact CPD-26279 stereochemistry remains evidence-limited; recovery of its reaction
  references does not recover its structure.
- GarL alternative-metal annotations and unresolved historical construct/donor details
  retain their prior qualified scopes; no new primary metal experiment is claimed.
- Recombinant GarD, MC4100 reporters, engineered GarK selection and BW25113 complementation
  remain distinct preparations.
- Three original objects and local catalog hashes are verified; their latest Drive
  publication attempts returned pending.
- Archive search includes hidden and ignored files in inventoried worktrees, with
  recorded size and depth exclusions; no whole-filesystem absence or corpus completion
  is claimed.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261211T092647Z-galactarate-bacteria-causal-graph
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
