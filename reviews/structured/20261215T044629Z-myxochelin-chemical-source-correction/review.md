# Scientific successor review of myxochelin A and B biosynthesis

- Review: 20261215T044629Z-myxochelin-chemical-source-correction
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T04:45:25.995704Z
- Finished UTC: 2026-12-15T04:46:29.146339Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 78-edge graph now has exact-original PPI/NADP/NADPH provenance and six better-supported chemical mappings. Twenty-nine of the 32 source bindings flagged by the predecessor remain outside this correction; eight reaction equations and carrier-state identities remain incompletely reverified.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected primary-evidence correction and all predecessor findings.

Selection: One of three source-supported corrections in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 2aa086101789491cfff9fcc875be9f133b159016.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-8383 | data/pathways/myxochelin-a-and-b-biosynthesis.yaml | maintained | myxochelin A and B biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:PWY-8383 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:PWY-8383 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/hspb-myx3/kgx | passed | True | MetaCyc:PWY-8383 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:PWY-8383 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:PWY-8383 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-8383 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-8383 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-8383 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:PWY-8383 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:PWY-8383 | 8398 passed, 3 skipped, 22 warnings in 2282.57s (0:38:02) |
| git diff --check | passed | True | MetaCyc:PWY-8383 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:PWY-8383.

The 78-edge graph now has exact-original PPI/NADP/NADPH provenance and six better-supported chemical mappings. Twenty-nine of the 32 source bindings flagged by the predecessor remain outside this correction; eight reaction equations and carrier-state identities remain incompletely reverified.

### Experimental scope and causal interpretation

evidence: supported. Targets: MetaCyc:PWY-8383.

Recovered original PPI formula HO7P2, charge minus 3 and full InChI agree with CHEBI:33019; the direct CHEBI:29888 cross-reference denotes a different neutral form. NADP C21H25N7O17P3 charge minus 3 and NADPH C21H26N7O17P3 charge minus 4, with their full Standard InChIs, agree with CHEBI:58349 and CHEBI:57783. The source NADP/NADPH SMILES contain R groups and are not independent exact-structure confirmation. Six evidence updates preserve all 78 triples, coefficients and the existing 14 construct qualifiers.

### Explicit predecessor finding reassessment

completeness: concern. Targets: MetaCyc:PWY-8383.

The native-originals finding narrows by three recovered chemical objects but stays open. These chemical-field comparisons do not replay the eight reaction equations or the carrier-state originals; 41 of 46 material roles remain incompletely reverified. Historical claims remain distinguishable from the freshly inspected evidence.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:PWY-8383.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### native-originals: Native reaction and carrier-state originals require recovery

major / open / confirmed; issue key: myxochelin-bacteria-20261212-native-originals.

Three additional original PPI/NADP/NADPH bodies now corroborate six retained chemical mappings. Twenty-nine of the previous 32 source bindings remain outside this correction, and eight reaction equations, carrier-state identities and 41 of 46 material roles remain incompletely reverified. The current result does not establish global source absence or invalidate the historical chemistry.

## Recommended Actions And Acceptance Checks

### resolve-native-originals

Integrate verified source bodies for the 29 bindings outside this correction, recover unavailable originals, or replace their dependent claims with independently inspected evidence. Replay all 46 material roles and carrier-state identities; preserve the recovered PPI/NADP/NADPH chemical-form distinctions.

- Inspect exact original-source evidence and preserve organism, chemical and construct scope.
- Save supported changes through native history and a successor scientific assessment; do not infer source absence from failed retrieval.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/myxochelin-a-and-b-biosynthesis.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record contains 78 edges and 62 references. The complete prior reading plus all source-bound changes and final projection residuals cover the exact current record. |
| primary | research/causal_graphs/2026-12-10/nicotine-myxochelin-nrz-source-followups.json; Record-specific source bindings, source locations, exact before/after hashes and scientific scope; primary reading receipts identified there. | supports | Recovered original PPI formula HO7P2, charge minus 3 and full InChI agree with CHEBI:33019; the direct CHEBI:29888 cross-reference denotes a different neutral form. NADP C21H25N7O17P3 charge minus 3 and NADPH C21H26N7O17P3 charge minus 4, with their full Standard InChIs, agree with CHEBI:58349 and CHEBI:57783. The source NADP/NADPH SMILES contain R groups and are not independent exact-structure confirmation. Six evidence updates preserve all 78 triples, coefficients and the existing 14 construct qualifiers. |
| predecessor | reviews/structured/20261213T201934Z-myxochelin-bacteria-causal-graph/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The native-originals finding narrows by three recovered chemical objects but stays open. These chemical-field comparisons do not replay the eight reaction equations or the carrier-state originals; 41 of 46 material roles remain incompletely reverified. Historical claims remain distinguishable from the freshly inspected evidence. |
| projection | Final generated record page and KGX export for MetaCyc:PWY-8383; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/hspb-myx3/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/hspb-myx3/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by reading every final residual and new history. All target KGX edges and contexts match the native record, including coefficients; unrelated records, authorities and mappings remain unchanged. |

## Limits And Additional Notes

- Agent self-review; no independent or human approval.
- Twenty-nine selected source bindings and 41 of 46 material roles were not reverified by this correction; three recovered compound bodies do not supply missing reaction coefficients or carrier states.
- Source PPI cross-reference and NADP/NADPH R-group SMILES conflicts remain explicit. Exact matches use the selected formula, charge and full InChI.
- The 2008 main article remains abstract-only; complete MxcL engineered sequence, first amidated nitrogen and physiological PPTase remain unresolved.
- Local catalog and object hashes were verified. No new acquisition or remote publication success is inferred from local presence.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T044629Z-myxochelin-chemical-source-correction
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of myxochelin A and B biosynthesis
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
summary: The 78-edge graph now has exact-original PPI/NADP/NADPH provenance and six
  better-supported chemical mappings. Twenty-nine of the 32 source bindings flagged
  by the predecessor remain outside this correction; eight reaction equations and
  carrier-state identities remain incompletely reverified.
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
  - path: data/pathways/myxochelin-a-and-b-biosynthesis.yaml
    sha256: afd6603da282de6e7b96ee0ae1432e28659c82c24dece8c904dc666cace4ddd1
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 1ee8a89207729b9637806db258f33e5f9acc43cf8ec539f92c4027f5b84b27a2
    role: context
  - path: research/causal_graphs/2026-12-10/nicotine-myxochelin-nrz-source-followups.json
    sha256: d36db90c3e8b130be26f941b11616ee8b17054502ff073bf4a924a670faf5391
    role: context
  - path: reviews/structured/20261213T201934Z-myxochelin-bacteria-causal-graph/review.yaml
    sha256: f5779fd940eb794b5845b721bc09fcf234b2549c1afdcb9a9c77a181e4e18050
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
- target_id: MetaCyc:PWY-8383
  path: data/pathways/myxochelin-a-and-b-biosynthesis.yaml
  label: myxochelin A and B biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/myxochelin-a-and-b-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected primary-evidence correction and all predecessor findings.
  selection: One of three source-supported corrections in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-8383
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
  - MetaCyc:PWY-8383
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-8383
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/hspb-myx3/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/hspb-myx3/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-8383
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-8383
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-8383
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-8383
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-8383
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-8383
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY-8383
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8398 passed, 3 skipped, 22 warnings in 2282.57s (0:38:02)
  target_ids:
  - MetaCyc:PWY-8383
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-8383
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/myxochelin-a-and-b-biosynthesis.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T04:45:29.842754Z'
  support: supports
  snapshot_sha256: afd6603da282de6e7b96ee0ae1432e28659c82c24dece8c904dc666cace4ddd1
  summary: The current native record contains 78 edges and 62 references. The complete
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
  summary: Recovered original PPI formula HO7P2, charge minus 3 and full InChI agree
    with CHEBI:33019; the direct CHEBI:29888 cross-reference denotes a different neutral
    form. NADP C21H25N7O17P3 charge minus 3 and NADPH C21H26N7O17P3 charge minus 4,
    with their full Standard InChIs, agree with CHEBI:58349 and CHEBI:57783. The source
    NADP/NADPH SMILES contain R groups and are not independent exact-structure confirmation.
    Six evidence updates preserve all 78 triples, coefficients and the existing 14
    construct qualifiers.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261213T201934Z-myxochelin-bacteria-causal-graph/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T04:45:29.842754Z'
  support: context_only
  snapshot_sha256: f5779fd940eb794b5845b721bc09fcf234b2549c1afdcb9a9c77a181e4e18050
  summary: The native-originals finding narrows by three recovered chemical objects
    but stays open. These chemical-field comparisons do not replay the eight reaction
    equations or the carrier-state originals; 41 of 46 material roles remain incompletely
    reverified. Historical claims remain distinguishable from the freshly inspected
    evidence.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:PWY-8383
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
  summary: The 78-edge graph now has exact-original PPI/NADP/NADPH provenance and
    six better-supported chemical mappings. Twenty-nine of the 32 source bindings
    flagged by the predecessor remain outside this correction; eight reaction equations
    and carrier-state identities remain incompletely reverified.
  target_ids:
  - MetaCyc:PWY-8383
  evidence_ids:
  - native
  - primary
- assessment_id: source-specific-support
  area: evidence
  topic: Experimental scope and causal interpretation
  outcome: supported
  summary: Recovered original PPI formula HO7P2, charge minus 3 and full InChI agree
    with CHEBI:33019; the direct CHEBI:29888 cross-reference denotes a different neutral
    form. NADP C21H25N7O17P3 charge minus 3 and NADPH C21H26N7O17P3 charge minus 4,
    with their full Standard InChIs, agree with CHEBI:58349 and CHEBI:57783. The source
    NADP/NADPH SMILES contain R groups and are not independent exact-structure confirmation.
    Six evidence updates preserve all 78 triples, coefficients and the existing 14
    construct qualifiers.
  target_ids:
  - MetaCyc:PWY-8383
  evidence_ids:
  - native
  - primary
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: The native-originals finding narrows by three recovered chemical objects
    but stays open. These chemical-field comparisons do not replay the eight reaction
    equations or the carrier-state originals; 41 of 46 material roles remain incompletely
    reverified. Historical claims remain distinguishable from the freshly inspected
    evidence.
  target_ids:
  - MetaCyc:PWY-8383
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
  - MetaCyc:PWY-8383
  evidence_ids:
  - projection
findings:
- finding_id: native-originals
  issue_key: myxochelin-bacteria-20261212-native-originals
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Native reaction and carrier-state originals require recovery
  description: Three additional original PPI/NADP/NADPH bodies now corroborate six
    retained chemical mappings. Twenty-nine of the previous 32 source bindings remain
    outside this correction, and eight reaction equations, carrier-state identities
    and 41 of 46 material roles remain incompletely reverified. The current result
    does not establish global source absence or invalidate the historical chemistry.
  target_ids:
  - MetaCyc:PWY-8383
  field_paths:
  - mechanistic_edges
  - references
  evidence_ids:
  - native
  - primary
  - predecessor
  normalization_reason: A bounded source or causal-identity gap prevents a completed
    evidence-backed graph assessment.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/myxochelin-a-and-b-biosynthesis.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261213T201934Z-myxochelin-bacteria-causal-graph
    finding_id: native-originals
actions:
- action_id: resolve-native-originals
  description: Integrate verified source bodies for the 29 bindings outside this correction,
    recover unavailable originals, or replace their dependent claims with independently
    inspected evidence. Replay all 46 material roles and carrier-state identities;
    preserve the recovered PPI/NADP/NADPH chemical-form distinctions.
  finding_ids:
  - native-originals
  target_ids:
  - MetaCyc:PWY-8383
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/myxochelin-a-and-b-biosynthesis.yaml
    role: maintained pathway record
  acceptance_checks:
  - Inspect exact original-source evidence and preserve organism, chemical and construct
    scope.
  - Save supported changes through native history and a successor scientific assessment;
    do not infer source absence from failed retrieval.
limitations:
- Agent self-review; no independent or human approval.
- Twenty-nine selected source bindings and 41 of 46 material roles were not reverified
  by this correction; three recovered compound bodies do not supply missing reaction
  coefficients or carrier states.
- Source PPI cross-reference and NADP/NADPH R-group SMILES conflicts remain explicit.
  Exact matches use the selected formula, charge and full InChI.
- The 2008 main article remains abstract-only; complete MxcL engineered sequence,
  first amidated nitrogen and physiological PPTase remain unresolved.
- Local catalog and object hashes were verified. No new acquisition or remote publication
  success is inferred from local presence.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261213T201934Z-myxochelin-bacteria-causal-graph
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
