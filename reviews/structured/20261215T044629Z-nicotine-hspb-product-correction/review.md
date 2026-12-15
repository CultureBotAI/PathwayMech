# Scientific successor review of nicotine degradation II (pyrrolidine pathway)

- Review: 20261215T044629Z-nicotine-hspb-product-correction
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T04:45:25.995704Z
- Finished UTC: 2026-12-15T04:46:29.146339Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 99-edge source graph now distinguishes its historical HspB/SSA assertions from a nine-edge detailed interpretation grounded in the 2014 His6-HspB experiment. Direct succinate formation is supported; exact ionic cofactor quantities are inferred. SpmABC physiological acceptor/cofactor and the exact S16 aldehyde-oxidation catalyst remain unresolved.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected primary-evidence correction and all predecessor findings.

Selection: One of three source-supported corrections in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 2aa086101789491cfff9fcc875be9f133b159016.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-6993 | data/pathways/nicotine-degradation-ii.yaml | maintained | nicotine degradation II (pyrrolidine pathway) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:PWY-6993 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:PWY-6993 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/hspb-myx3/kgx | passed | True | MetaCyc:PWY-6993 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:PWY-6993 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:PWY-6993 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-6993 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-6993 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-6993 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:PWY-6993 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:PWY-6993 | 8398 passed, 3 skipped, 22 warnings in 2282.57s (0:38:02) |
| git diff --check | passed | True | MetaCyc:PWY-6993 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:PWY-6993.

The 99-edge source graph now distinguishes its historical HspB/SSA assertions from a nine-edge detailed interpretation grounded in the 2014 His6-HspB experiment. Direct succinate formation is supported; exact ionic cofactor quantities are inferred. SpmABC physiological acceptor/cofactor and the exact S16 aldehyde-oxidation catalyst remain unresolved.

### Experimental scope and causal interpretation

evidence: supported. Targets: MetaCyc:PWY-6993.

The complete original PMC scientific text and original Figures 4 and 12 were inspected. Recombinant His6-HspB product analysis detects succinate without SSA; SSA-addition controls and solvent-oxygen labeling distinguish the products. Figure 4 and the proposed catalytic cycle support a formal one-NADH interpretation, independently balanced using pinned ChEBI 255 formulas and charges. That quantity is not a newly measured turnover ratio. Water participates on both sides before net cancellation. Four explicit quantity changes and one supported product-identity conflict preserve the issued RHEA:33928 equation without relabeling it. Tight protein-bound FAD is grounded separately from free-flavin turnover and qualified to the recombinant preparation. Proposed substrate intermediates have no graph nodes.

### Explicit predecessor finding reassessment

completeness: concern. Targets: MetaCyc:PWY-6993.

The SpmABC finding remains open. The prior two-oxidation finding narrows to the NADP-linked 3-succinoylsemialdehyde-pyridine oxidation: the exact S16 protein/cofactor-specific assay is still unassigned. Direct succinate production by HspB removes the need for a separate SSA-dehydrogenase step in the experimentally supported route. The historical SSA branch remains explicitly source-scoped rather than silently becoming experimental evidence. Formal HspB quantity inference is disclosed and does not establish direct stoichiometric measurement.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:PWY-6993.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### spmabc-physiological-support: SpmABC acceptor and cofactor require direct support

major / open / confirmed; issue key: nicotine-bacteria-20261213-spmabc-physiological-support.

The physiological SpmABC electron acceptor and directly purified cofactor identity remain unresolved. Native CPD0-1882 and its ChEBI cross-reference differ in formula/charge and remain distinct. The new HspB experiment does not resolve these upstream assignments.

### s16-oxidation-catalysts: The S16 NADP-linked aldehyde oxidation lacks a verified catalyst assignment

major / open / confirmed; issue key: nicotine-bacteria-20261213-s16-oxidation-catalysts.

The exact S16 catalyst and cofactor specificity for NADP-dependent 3-succinoylsemialdehyde-pyridine oxidation remain unassigned. HZN6 purification does not resolve this. The separate SSA-oxidation requirement is superseded for the experimentally supported HspB route by direct succinate product identification in PMID:25172510; the retained source SSA branch is explicitly historical.

## Recommended Actions And Acceptance Checks

### resolve-spmabc-physiological-support

Inspect physiological partner and purified SpmABC cofactor evidence; retain the distinction between the conflicting cofactor identities.

- Retain exact inspected sources, claim-specific locators and preparation or chemical identity.
- Write supported changes through native history and save a successor scientific review.

### resolve-s16-oxidation-catalysts

Identify the exact S16 aldehyde-oxidation protein and cofactor specificity with inspected biochemical evidence. Keep HZN6 measurements separate and preserve the corrected direct-succinate HspB route.

- Retain exact inspected sources, claim-specific locators and preparation or chemical identity.
- Write supported changes through native history and save a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/nicotine-degradation-ii.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record contains 99 edges and 55 references. The complete prior reading plus all source-bound changes and final projection residuals cover the exact current record. |
| primary | research/causal_graphs/2026-12-10/nicotine-myxochelin-nrz-source-followups.json; Record-specific source bindings, source locations, exact before/after hashes and scientific scope; primary reading receipts identified there. | supports | The complete original PMC scientific text and original Figures 4 and 12 were inspected. Recombinant His6-HspB product analysis detects succinate without SSA; SSA-addition controls and solvent-oxygen labeling distinguish the products. Figure 4 and the proposed catalytic cycle support a formal one-NADH interpretation, independently balanced using pinned ChEBI 255 formulas and charges. That quantity is not a newly measured turnover ratio. Water participates on both sides before net cancellation. Four explicit quantity changes and one supported product-identity conflict preserve the issued RHEA:33928 equation without relabeling it. Tight protein-bound FAD is grounded separately from free-flavin turnover and qualified to the recombinant preparation. Proposed substrate intermediates have no graph nodes. |
| predecessor | reviews/structured/20261215T000329Z-nicotine-bacteria-causal-graph/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The SpmABC finding remains open. The prior two-oxidation finding narrows to the NADP-linked 3-succinoylsemialdehyde-pyridine oxidation: the exact S16 protein/cofactor-specific assay is still unassigned. Direct succinate production by HspB removes the need for a separate SSA-dehydrogenase step in the experimentally supported route. The historical SSA branch remains explicitly source-scoped rather than silently becoming experimental evidence. Formal HspB quantity inference is disclosed and does not establish direct stoichiometric measurement. |
| projection | Final generated record page and KGX export for MetaCyc:PWY-6993; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/hspb-myx3/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/hspb-myx3/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by reading every final residual and new history. All target KGX edges and contexts match the native record, including coefficients; unrelated records, authorities and mappings remain unchanged. |

## Limits And Additional Notes

- Agent self-review; no independent or human approval.
- SpmABC physiological acceptor/cofactor and exact S16 NADP-linked aldehyde-oxidation catalyst remain unresolved.
- The one-NADH ionic equation and net proton accounting are inferred from the depicted cycle and chemical forms; atom/charge balance is not a turnover-stoichiometry measurement.
- Observed succinate and tightly bound FAD refer to recombinant His6-HspB; native oligomer occupancy and native flux are not newly measured.
- Approximately 400 nm transient absorption is consistent with a C4a-(hydro)peroxyflavin. Proposed downstream substrate intermediates are not directly identified.
- CycN recycling and native S16 periplasmic localization remain unresolved or predicted.
- Only original Figures 4 and 12 were visually inspected in the new article; other captions and complete scientific text were read without claiming every figure pixel.
- Selected HTML, two figure originals and chemical derivative are durably registered locally; their recorded publication attempts returned exit 2 with Drive pending.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T044629Z-nicotine-hspb-product-correction
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of nicotine degradation II (pyrrolidine pathway)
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
verdict: needs_curation
scientific_review: true
summary: The 99-edge source graph now distinguishes its historical HspB/SSA assertions
  from a nine-edge detailed interpretation grounded in the 2014 His6-HspB experiment.
  Direct succinate formation is supported; exact ionic cofactor quantities are inferred.
  SpmABC physiological acceptor/cofactor and the exact S16 aldehyde-oxidation catalyst
  remain unresolved.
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
  - path: data/pathways/nicotine-degradation-ii.yaml
    sha256: a01fb8646a5721565c0b312aa84ebf25a20df73e0163e766530c4b542ee8ebdb
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 1ee8a89207729b9637806db258f33e5f9acc43cf8ec539f92c4027f5b84b27a2
    role: context
  - path: research/causal_graphs/2026-12-10/nicotine-myxochelin-nrz-source-followups.json
    sha256: d36db90c3e8b130be26f941b11616ee8b17054502ff073bf4a924a670faf5391
    role: context
  - path: reviews/structured/20261215T000329Z-nicotine-bacteria-causal-graph/review.yaml
    sha256: d5ba0117dd99c488538a2b96353426d85fe4091f258ae432efa4d1c1d5979597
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
- target_id: MetaCyc:PWY-6993
  path: data/pathways/nicotine-degradation-ii.yaml
  label: nicotine degradation II (pyrrolidine pathway)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nicotine-degradation-ii.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected primary-evidence correction and all predecessor findings.
  selection: One of three source-supported corrections in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-6993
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
  - MetaCyc:PWY-6993
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6993
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/hspb-myx3/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/hspb-myx3/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6993
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6993
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6993
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6993
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6993
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6993
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-6993
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8398 passed, 3 skipped, 22 warnings in 2282.57s (0:38:02)
  target_ids:
  - MetaCyc:PWY-6993
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-6993
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/nicotine-degradation-ii.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T04:45:29.842754Z'
  support: supports
  snapshot_sha256: a01fb8646a5721565c0b312aa84ebf25a20df73e0163e766530c4b542ee8ebdb
  summary: The current native record contains 99 edges and 55 references. The complete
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
  summary: The complete original PMC scientific text and original Figures 4 and 12
    were inspected. Recombinant His6-HspB product analysis detects succinate without
    SSA; SSA-addition controls and solvent-oxygen labeling distinguish the products.
    Figure 4 and the proposed catalytic cycle support a formal one-NADH interpretation,
    independently balanced using pinned ChEBI 255 formulas and charges. That quantity
    is not a newly measured turnover ratio. Water participates on both sides before
    net cancellation. Four explicit quantity changes and one supported product-identity
    conflict preserve the issued RHEA:33928 equation without relabeling it. Tight
    protein-bound FAD is grounded separately from free-flavin turnover and qualified
    to the recombinant preparation. Proposed substrate intermediates have no graph
    nodes.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T000329Z-nicotine-bacteria-causal-graph/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T04:45:29.842754Z'
  support: context_only
  snapshot_sha256: d5ba0117dd99c488538a2b96353426d85fe4091f258ae432efa4d1c1d5979597
  summary: 'The SpmABC finding remains open. The prior two-oxidation finding narrows
    to the NADP-linked 3-succinoylsemialdehyde-pyridine oxidation: the exact S16 protein/cofactor-specific
    assay is still unassigned. Direct succinate production by HspB removes the need
    for a separate SSA-dehydrogenase step in the experimentally supported route. The
    historical SSA branch remains explicitly source-scoped rather than silently becoming
    experimental evidence. Formal HspB quantity inference is disclosed and does not
    establish direct stoichiometric measurement.'
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:PWY-6993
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
  summary: The 99-edge source graph now distinguishes its historical HspB/SSA assertions
    from a nine-edge detailed interpretation grounded in the 2014 His6-HspB experiment.
    Direct succinate formation is supported; exact ionic cofactor quantities are inferred.
    SpmABC physiological acceptor/cofactor and the exact S16 aldehyde-oxidation catalyst
    remain unresolved.
  target_ids:
  - MetaCyc:PWY-6993
  evidence_ids:
  - native
  - primary
- assessment_id: source-specific-support
  area: evidence
  topic: Experimental scope and causal interpretation
  outcome: supported
  summary: The complete original PMC scientific text and original Figures 4 and 12
    were inspected. Recombinant His6-HspB product analysis detects succinate without
    SSA; SSA-addition controls and solvent-oxygen labeling distinguish the products.
    Figure 4 and the proposed catalytic cycle support a formal one-NADH interpretation,
    independently balanced using pinned ChEBI 255 formulas and charges. That quantity
    is not a newly measured turnover ratio. Water participates on both sides before
    net cancellation. Four explicit quantity changes and one supported product-identity
    conflict preserve the issued RHEA:33928 equation without relabeling it. Tight
    protein-bound FAD is grounded separately from free-flavin turnover and qualified
    to the recombinant preparation. Proposed substrate intermediates have no graph
    nodes.
  target_ids:
  - MetaCyc:PWY-6993
  evidence_ids:
  - native
  - primary
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: 'The SpmABC finding remains open. The prior two-oxidation finding narrows
    to the NADP-linked 3-succinoylsemialdehyde-pyridine oxidation: the exact S16 protein/cofactor-specific
    assay is still unassigned. Direct succinate production by HspB removes the need
    for a separate SSA-dehydrogenase step in the experimentally supported route. The
    historical SSA branch remains explicitly source-scoped rather than silently becoming
    experimental evidence. Formal HspB quantity inference is disclosed and does not
    establish direct stoichiometric measurement.'
  target_ids:
  - MetaCyc:PWY-6993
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
  - MetaCyc:PWY-6993
  evidence_ids:
  - projection
findings:
- finding_id: spmabc-physiological-support
  issue_key: nicotine-bacteria-20261213-spmabc-physiological-support
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: SpmABC acceptor and cofactor require direct support
  description: The physiological SpmABC electron acceptor and directly purified cofactor
    identity remain unresolved. Native CPD0-1882 and its ChEBI cross-reference differ
    in formula/charge and remain distinct. The new HspB experiment does not resolve
    these upstream assignments.
  target_ids:
  - MetaCyc:PWY-6993
  field_paths:
  - mechanistic_edges
  - references
  evidence_ids:
  - native
  - primary
  - predecessor
  normalization_reason: Retaining an explicitly limited source assertion does not
    resolve its missing mechanistic support.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nicotine-degradation-ii.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T000329Z-nicotine-bacteria-causal-graph
    finding_id: spmabc-physiological-support
- finding_id: s16-oxidation-catalysts
  issue_key: nicotine-bacteria-20261213-s16-oxidation-catalysts
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: The S16 NADP-linked aldehyde oxidation lacks a verified catalyst assignment
  description: The exact S16 catalyst and cofactor specificity for NADP-dependent
    3-succinoylsemialdehyde-pyridine oxidation remain unassigned. HZN6 purification
    does not resolve this. The separate SSA-oxidation requirement is superseded for
    the experimentally supported HspB route by direct succinate product identification
    in PMID:25172510; the retained source SSA branch is explicitly historical.
  target_ids:
  - MetaCyc:PWY-6993
  field_paths:
  - mechanistic_edges
  - references
  evidence_ids:
  - native
  - primary
  - predecessor
  normalization_reason: Primary product analysis resolves the SSA-branch portion without
    identifying the remaining aldehyde-oxidation catalyst; the stable predecessor
    finding continues with narrower scope.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nicotine-degradation-ii.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T000329Z-nicotine-bacteria-causal-graph
    finding_id: s16-oxidation-catalysts
actions:
- action_id: resolve-spmabc-physiological-support
  description: Inspect physiological partner and purified SpmABC cofactor evidence;
    retain the distinction between the conflicting cofactor identities.
  finding_ids:
  - spmabc-physiological-support
  target_ids:
  - MetaCyc:PWY-6993
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nicotine-degradation-ii.yaml
    role: maintained pathway record
  acceptance_checks:
  - Retain exact inspected sources, claim-specific locators and preparation or chemical
    identity.
  - Write supported changes through native history and save a successor scientific
    review.
- action_id: resolve-s16-oxidation-catalysts
  description: Identify the exact S16 aldehyde-oxidation protein and cofactor specificity
    with inspected biochemical evidence. Keep HZN6 measurements separate and preserve
    the corrected direct-succinate HspB route.
  finding_ids:
  - s16-oxidation-catalysts
  target_ids:
  - MetaCyc:PWY-6993
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nicotine-degradation-ii.yaml
    role: maintained pathway record
  acceptance_checks:
  - Retain exact inspected sources, claim-specific locators and preparation or chemical
    identity.
  - Write supported changes through native history and save a successor scientific
    review.
limitations:
- Agent self-review; no independent or human approval.
- SpmABC physiological acceptor/cofactor and exact S16 NADP-linked aldehyde-oxidation
  catalyst remain unresolved.
- The one-NADH ionic equation and net proton accounting are inferred from the depicted
  cycle and chemical forms; atom/charge balance is not a turnover-stoichiometry measurement.
- Observed succinate and tightly bound FAD refer to recombinant His6-HspB; native
  oligomer occupancy and native flux are not newly measured.
- Approximately 400 nm transient absorption is consistent with a C4a-(hydro)peroxyflavin.
  Proposed downstream substrate intermediates are not directly identified.
- CycN recycling and native S16 periplasmic localization remain unresolved or predicted.
- Only original Figures 4 and 12 were visually inspected in the new article; other
  captions and complete scientific text were read without claiming every figure pixel.
- Selected HTML, two figure originals and chemical derivative are durably registered
  locally; their recorded publication attempts returned exit 2 with Drive pending.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T000329Z-nicotine-bacteria-causal-graph
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
