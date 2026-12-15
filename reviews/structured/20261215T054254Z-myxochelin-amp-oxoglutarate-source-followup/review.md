# Scientific successor review of myxochelin A and B biosynthesis

- Review: 20261215T054254Z-myxochelin-amp-oxoglutarate-source-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T05:42:49.199730Z
- Finished UTC: 2026-12-15T05:42:54.917776Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 78-edge myxochelin graph adds exact-original AMP and 2-KETOGLUTARATE chemical verification to the previous PPI/NADP/NADPH recovery. Three edge descriptions distinguish confirmed chemical identities from retained historical reaction roles and coefficients. Twenty-seven of the original 32 missing source bodies remain outside these recoveries.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected primary-evidence correction and all predecessor findings.

Selection: One source-supported correction in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 87460190c04c36f399065cd1f2ae56563f3f93a6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-8383 | data/pathways/myxochelin-a-and-b-biosynthesis.yaml | maintained | myxochelin A and B biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:PWY-8383 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:PWY-8383 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/enzyme-scope-source5/kgx | passed | True | MetaCyc:PWY-8383 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:PWY-8383 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:PWY-8383 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-8383 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-8383 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-8383 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:PWY-8383 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:PWY-8383 | 8398 passed, 3 skipped, 22 warnings in 2397.33s (0:39:57) |
| git diff --check | passed | True | MetaCyc:PWY-8383 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:PWY-8383.

The 78-edge myxochelin graph adds exact-original AMP and 2-KETOGLUTARATE chemical verification to the previous PPI/NADP/NADPH recovery. Three edge descriptions distinguish confirmed chemical identities from retained historical reaction roles and coefficients. Twenty-seven of the original 32 missing source bodies remain outside these recoveries.

### Experimental scope and causal interpretation

evidence: supported. Targets: MetaCyc:PWY-8383.

Original AMP CML formula C10H12N5O7P, charge minus 2 and complete Standard InChI match CHEBI:456215. Original 2-KETOGLUTARATE CML formula C5H4O5, charge minus 2 and complete Standard InChI match CHEBI:16810. Both source SMILES contain generic substitutions and are not independent exact confirmations. The original byte hashes match the maintained references and local catalog objects. All 78 triples, evidence arrays, fourteen construct qualifiers, reaction identities and carrier-state conventions are unchanged.

### Explicit predecessor finding reassessment

completeness: concern. Targets: MetaCyc:PWY-8383.

The predecessor native-originals finding narrows by two more recovered chemical objects, bringing the five recovered originals to PPI, NADP, NADPH, AMP and 2-KETOGLUTARATE. Eight reaction equations and carrier-state chemistry remain unreplayed; the chemical comparisons do not independently verify RXN-23310, RXN-23308 or RXN-23315 participant roles or coefficients. Forty-one of 46 material roles remain incompletely reverified. The finding therefore stays open.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:PWY-8383.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### native-originals: Native reaction and carrier-state originals require recovery

major / open / confirmed; issue key: myxochelin-bacteria-20261212-native-originals.

Five of the original 32 missing chemical/source bodies have now been recovered across the linked followups: PPI, NADP, NADPH, AMP and 2-KETOGLUTARATE. Twenty-seven remain outside these recoveries. The newly checked AMP and 2-oxoglutarate identities support three retained chemical mappings but do not replay their reaction definitions. Eight reaction equations, carrier-state identities and 41 of 46 material roles remain incompletely reverified. This is a bounded verification gap, not global source absence or a claim that historical chemistry is false.

## Recommended Actions And Acceptance Checks

### resolve-native-originals

Recover and inspect the remaining 27 selected original bodies or independently replace their dependent claims with inspected evidence. Replay all 46 material roles and carrier-state identities. Preserve the five recovered chemical objects, their exact ionic identities and the explicit generic-SMILES/source-cross-reference distinctions.

- Inspect exact original-source evidence and preserve organism, chemical and construct scope.
- Save supported changes through native history and a successor scientific assessment; do not infer source absence from failed retrieval.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/myxochelin-a-and-b-biosynthesis.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record contains 78 edges and 62 references. The complete prior reading plus all source-bound changes and final projection residuals cover the exact current record. |
| primary | research/causal_graphs/2026-12-10/enzyme-scope-source-followup.json; Record-specific source bindings, source locations, exact before/after hashes and scientific scope; primary reading receipts identified there. | supports | Original AMP CML formula C10H12N5O7P, charge minus 2 and complete Standard InChI match CHEBI:456215. Original 2-KETOGLUTARATE CML formula C5H4O5, charge minus 2 and complete Standard InChI match CHEBI:16810. Both source SMILES contain generic substitutions and are not independent exact confirmations. The original byte hashes match the maintained references and local catalog objects. All 78 triples, evidence arrays, fourteen construct qualifiers, reaction identities and carrier-state conventions are unchanged. |
| predecessor | reviews/structured/20261215T044629Z-myxochelin-chemical-source-correction/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The predecessor native-originals finding narrows by two more recovered chemical objects, bringing the five recovered originals to PPI, NADP, NADPH, AMP and 2-KETOGLUTARATE. Eight reaction equations and carrier-state chemistry remain unreplayed; the chemical comparisons do not independently verify RXN-23310, RXN-23308 or RXN-23315 participant roles or coefficients. Forty-one of 46 material roles remain incompletely reverified. The finding therefore stays open. |
| projection | Final generated record page and KGX export for MetaCyc:PWY-8383; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/enzyme-scope-source5/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/enzyme-scope-source5/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by reading every final residual and new history. All target KGX edges and contexts match the native record, including coefficients; unrelated records, authorities and mappings remain unchanged. |

## Limits And Additional Notes

- Agent self-review; no independent or human approval.
- Twenty-seven selected originals and 41 of 46 material roles remain incompletely reverified; chemical-source recovery does not supply missing reaction equations or carrier states.
- Generic AMP and 2-KETOGLUTARATE SMILES do not independently confirm identity. Exact matches use formula, charge and full Standard InChI from the inspected sources.
- The 2008 main article remains abstract-only; complete MxcL engineered sequence, first amidated nitrogen and physiological PPTase remain unresolved.
- Both exact recovered originals and local catalog hashes are verified. Latest publication attempts returned pending, so shared availability is not asserted.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T054254Z-myxochelin-amp-oxoglutarate-source-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of myxochelin A and B biosynthesis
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
summary: The 78-edge myxochelin graph adds exact-original AMP and 2-KETOGLUTARATE
  chemical verification to the previous PPI/NADP/NADPH recovery. Three edge descriptions
  distinguish confirmed chemical identities from retained historical reaction roles
  and coefficients. Twenty-seven of the original 32 missing source bodies remain outside
  these recoveries.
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
  - path: data/pathways/myxochelin-a-and-b-biosynthesis.yaml
    sha256: adf22e369e819e8fdfefeb7b091e62e86064e7865b939cedb5b74b84f7313b7b
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 1ee8a89207729b9637806db258f33e5f9acc43cf8ec539f92c4027f5b84b27a2
    role: context
  - path: research/causal_graphs/2026-12-10/enzyme-scope-source-followup.json
    sha256: 7604f5ea2cb6fa2e978ab5c9aa39efd341043e740762df2d4c3dae88ee29ec43
    role: context
  - path: reviews/structured/20261215T044629Z-myxochelin-chemical-source-correction/review.yaml
    sha256: 7fa4810569bab5fa9c3e75f88a2e10fa8e90f91635d03bf89d50c4bc59e44a79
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
  selection: One source-supported correction in the current curation commit.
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
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/enzyme-scope-source5/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/enzyme-scope-source5/kgx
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
  summary: 8398 passed, 3 skipped, 22 warnings in 2397.33s (0:39:57)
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
  accessed_at: '2026-12-15T05:42:54.917776Z'
  support: supports
  snapshot_sha256: adf22e369e819e8fdfefeb7b091e62e86064e7865b939cedb5b74b84f7313b7b
  summary: The current native record contains 78 edges and 62 references. The complete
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
  summary: Original AMP CML formula C10H12N5O7P, charge minus 2 and complete Standard
    InChI match CHEBI:456215. Original 2-KETOGLUTARATE CML formula C5H4O5, charge
    minus 2 and complete Standard InChI match CHEBI:16810. Both source SMILES contain
    generic substitutions and are not independent exact confirmations. The original
    byte hashes match the maintained references and local catalog objects. All 78
    triples, evidence arrays, fourteen construct qualifiers, reaction identities and
    carrier-state conventions are unchanged.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T044629Z-myxochelin-chemical-source-correction/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T05:42:54.917776Z'
  support: context_only
  snapshot_sha256: 7fa4810569bab5fa9c3e75f88a2e10fa8e90f91635d03bf89d50c4bc59e44a79
  summary: The predecessor native-originals finding narrows by two more recovered
    chemical objects, bringing the five recovered originals to PPI, NADP, NADPH, AMP
    and 2-KETOGLUTARATE. Eight reaction equations and carrier-state chemistry remain
    unreplayed; the chemical comparisons do not independently verify RXN-23310, RXN-23308
    or RXN-23315 participant roles or coefficients. Forty-one of 46 material roles
    remain incompletely reverified. The finding therefore stays open.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:PWY-8383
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
  summary: The 78-edge myxochelin graph adds exact-original AMP and 2-KETOGLUTARATE
    chemical verification to the previous PPI/NADP/NADPH recovery. Three edge descriptions
    distinguish confirmed chemical identities from retained historical reaction roles
    and coefficients. Twenty-seven of the original 32 missing source bodies remain
    outside these recoveries.
  target_ids:
  - MetaCyc:PWY-8383
  evidence_ids:
  - native
  - primary
- assessment_id: source-specific-support
  area: evidence
  topic: Experimental scope and causal interpretation
  outcome: supported
  summary: Original AMP CML formula C10H12N5O7P, charge minus 2 and complete Standard
    InChI match CHEBI:456215. Original 2-KETOGLUTARATE CML formula C5H4O5, charge
    minus 2 and complete Standard InChI match CHEBI:16810. Both source SMILES contain
    generic substitutions and are not independent exact confirmations. The original
    byte hashes match the maintained references and local catalog objects. All 78
    triples, evidence arrays, fourteen construct qualifiers, reaction identities and
    carrier-state conventions are unchanged.
  target_ids:
  - MetaCyc:PWY-8383
  evidence_ids:
  - native
  - primary
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: The predecessor native-originals finding narrows by two more recovered
    chemical objects, bringing the five recovered originals to PPI, NADP, NADPH, AMP
    and 2-KETOGLUTARATE. Eight reaction equations and carrier-state chemistry remain
    unreplayed; the chemical comparisons do not independently verify RXN-23310, RXN-23308
    or RXN-23315 participant roles or coefficients. Forty-one of 46 material roles
    remain incompletely reverified. The finding therefore stays open.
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
  description: 'Five of the original 32 missing chemical/source bodies have now been
    recovered across the linked followups: PPI, NADP, NADPH, AMP and 2-KETOGLUTARATE.
    Twenty-seven remain outside these recoveries. The newly checked AMP and 2-oxoglutarate
    identities support three retained chemical mappings but do not replay their reaction
    definitions. Eight reaction equations, carrier-state identities and 41 of 46 material
    roles remain incompletely reverified. This is a bounded verification gap, not
    global source absence or a claim that historical chemistry is false.'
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
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T044629Z-myxochelin-chemical-source-correction
    finding_id: native-originals
actions:
- action_id: resolve-native-originals
  description: Recover and inspect the remaining 27 selected original bodies or independently
    replace their dependent claims with inspected evidence. Replay all 46 material
    roles and carrier-state identities. Preserve the five recovered chemical objects,
    their exact ionic identities and the explicit generic-SMILES/source-cross-reference
    distinctions.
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
- Twenty-seven selected originals and 41 of 46 material roles remain incompletely
  reverified; chemical-source recovery does not supply missing reaction equations
  or carrier states.
- Generic AMP and 2-KETOGLUTARATE SMILES do not independently confirm identity. Exact
  matches use formula, charge and full Standard InChI from the inspected sources.
- The 2008 main article remains abstract-only; complete MxcL engineered sequence,
  first amidated nitrogen and physiological PPTase remain unresolved.
- Both exact recovered originals and local catalog hashes are verified. Latest publication
  attempts returned pending, so shared availability is not asserted.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T044629Z-myxochelin-chemical-source-correction
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
