# Scientific successor review of superpathway of N-acetylglucosamine, N-acetylmannosamine and N-acetylneuraminate degradation

- Review: 20261215T070100Z-amino-sugar-structure-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T07:00:45.654315Z
- Finished UTC: 2026-12-15T07:01:00.364409Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 134-edge microbial amino-sugar graph retains its existing supported scope and exact material roles. New PubChem and ChEBI structure evidence identifies the imported BiGG substrate conflict as an enantiomer mismatch. The source model input remains evidence-limited; no physiological L-ManNAc uptake, stereochemical conversion or replacement endpoint is asserted.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 27d60480d59d447390b28e128b828da7fffc1241.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:GLCMANNANAUT-PWY | data/pathways/amino-sugar-superpathway.yaml | maintained | superpathway of N-acetylglucosamine, N-acetylmannosamine and N-acetylneuraminate degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| uv run pytest -q tests/test_reaction_mechanisms.py tests/test_mechanism_quantity_changes.py tests/test_linkml_schema.py | passed | True | MetaCyc:GLCMANNANAUT-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just render-pages | passed | True | MetaCyc:GLCMANNANAUT-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:GLCMANNANAUT-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/isph-amino3/kgx | passed | True | MetaCyc:GLCMANNANAUT-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:GLCMANNANAUT-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:GLCMANNANAUT-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:GLCMANNANAUT-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:GLCMANNANAUT-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:GLCMANNANAUT-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:GLCMANNANAUT-PWY | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:GLCMANNANAUT-PWY | 8405 passed, 3 skipped, 22 warnings in 2464.47s (0:41:04) |
| git diff --check | passed | True | MetaCyc:GLCMANNANAUT-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:GLCMANNANAUT-PWY.

The 134-edge microbial amino-sugar graph retains its existing supported scope and exact material roles. New PubChem and ChEBI structure evidence identifies the imported BiGG substrate conflict as an enantiomer mismatch. The source model input remains evidence-limited; no physiological L-ManNAc uptake, stereochemical conversion or replacement endpoint is asserted.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:GLCMANNANAUT-PWY.

The selected original PubChem property response identifies CID22952041 with the exact BiGG InChIKey MBLBDJOUHNCFQT-XAMCCFCMSA-N. Its full Standard InChI and that of the selected aldehydo-D-ManNAc CHEBI:17122 have identical connectivity and relative stereochemistry but opposite m0/m1 inversion layers. This supports the explicit enantiomer-conflict interpretation, not an anomeric or protonation-state explanation. The original model direction, coefficient and substrate identity are preserved as source assertions with the evidence limitation stated locally. Existing protein, regulatory, preparation and chemistry claims retain the reading and access scope recorded in the immutable predecessor.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: MetaCyc:GLCMANNANAUT-PWY.

The predecessor input-identity finding remains open at major severity. The new source resolves what kind of structural conflict exists, but neither the issuing model annotation nor the inspected transport evidence establishes an exact corrected molecular input. No original 1964 or 1971 source was acquired in the bounded follow-up, and the separate K1/K92 or unpublished-observation leads do not close the K-12 substrate-identity gap.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:GLCMANNANAUT-PWY.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### bigg-input-stereochemistry: Imported ManNAc substrate structure is the opposite enantiomer of the selected D-ManNAc identity

major / open / confirmed; issue key: amino-sugar-bacteria-20261213-bigg-input-stereochemistry.

The complete PubChem structure carrying BiGG acmana InChIKey MBLBDJOUHNCFQT-XAMCCFCMSA-N is the enantiomer of selected CHEBI:17122, whose key is MBLBDJOUHNCFQT-WCTZXXKLSA-N. Their Standard InChIs differ only in the m0/m1 inversion layer. This is not an anomer or protonation variant. Exact physiological input identity and a justified corrected model endpoint remain unresolved; a verified product does not supply an intervening stereochemical conversion.

## Recommended Actions And Acceptance Checks

### resolve-bigg-input-stereochemistry

Continue tracing the issuing BiGG structure provenance and exact K-12 ManNAc PTS substrate evidence. The full enantiomer comparison is now recorded, but a corrected input requires independently verified stereochemical and experimental identity. Do not substitute a generic ManNAc class, undefined anomer or aldehydo-D structure solely from the pathway name.

- Retain exact inspected source bytes, claim-specific locators and preparation or structure identity.
- Write supported changes through native history and save a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/amino-sugar-superpathway.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 134 top-level edges, 0 detailed contexts, and 79 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261215T000111Z-amino-sugar-bacteria-causal-graph/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The predecessor input-identity finding remains open at major severity. The new source resolves what kind of structural conflict exists, but neither the issuing model annotation nor the inspected transport evidence establishes an exact corrected molecular input. No original 1964 or 1971 source was acquired in the bounded follow-up, and the separate K1/K92 or unpublished-observation leads do not close the K-12 substrate-identity gap. |
| projection | Final generated record page and KGX export for MetaCyc:GLCMANNANAUT-PWY; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/isph-amino3/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/isph-amino3/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records, authorities and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/isph-amino-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The selected original PubChem property response identifies CID22952041 with the exact BiGG InChIKey MBLBDJOUHNCFQT-XAMCCFCMSA-N. Its full Standard InChI and that of the selected aldehydo-D-ManNAc CHEBI:17122 have identical connectivity and relative stereochemistry but opposite m0/m1 inversion layers. This supports the explicit enantiomer-conflict interpretation, not an anomeric or protonation-state explanation. The original model direction, coefficient and substrate identity are preserved as source assertions with the evidence limitation stated locally. Existing protein, regulatory, preparation and chemistry claims retain the reading and access scope recorded in the immutable predecessor. |
| primary | reviews/structured/20261215T000111Z-amino-sugar-bacteria-causal-graph/review.yaml; Immutable predecessor evidence entries primary, native and boundaries, with the retained claim-specific reading receipts; amino-sugar-structure-followup/bibliography-recheck-20261215.json. | context_only | The prior complete graph reading and its claim-specific source scope remain authoritative for unchanged claims. The bounded 1999 transport Methods recheck did not establish the exact transported microstate; unsuccessful 1964/1971 retrievals and other bibliographic leads are not new primary support. |
| source-definition | PubChem:22952041; CHEBI:17122; BiGG:acmana; Original PUG REST PropertyTable.Properties[CID=22952041] and selected ChEBI release 255 complete Standard InChI, InChIKey, formula and charge; source/catalog bindings in research/causal_graphs/2026-12-10/isph-amino-followup.json. | supports | The full structures carrying the imported BiGG key and selected aldehydo-D-ManNAc ChEBI identity differ only in the Standard InChI m0/m1 inversion layer. The opposite configurations support an enantiomer conflict; no biological replacement follows from that structural comparison. |
| chebi-structure | CHEBI:17122; Selected structure-property object from the pinned ChEBI authority snapshot; original database and query provenance retained in the object. | supports | The selected aldehydo-N-acetyl-D-mannosamine object has formula C8H15NO6, charge zero, key MBLBDJOUHNCFQT-WCTZXXKLSA-N and complete Standard InChI ending /t5-,6-,7-,8-/m1/s1. |

## Limits And Additional Notes

- Agent self-review; no independent or human approval.
- The imported BiGG substrate identity remains unresolved and its material role is evidence-limited. No replacement endpoint or inferred stereochemical conversion is supplied.
- Exact structure disagreement does not establish physiological L-ManNAc uptake or identify the transported D-ManNAc open-chain/anomeric microstate.
- Existing claims retain the immutable predecessor’s claim-specific primary-text, indexed-abstract, native-source, preparation and taxon limits. This narrow follow-up does not expand those access claims.
- The selected 1964 and 1971 original sources remain unread after unsuccessful acquisition attempts. Search leads and unpublished observations are not substituted for inspected primary evidence.
- Selected source and catalog hashes are verified locally. Latest publication attempts remain pending; no new successful shared availability is claimed.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T070100Z-amino-sugar-structure-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of superpathway of N-acetylglucosamine, N-acetylmannosamine
  and N-acetylneuraminate degradation
started_at: '2026-12-15T07:00:45.654315Z'
finished_at: '2026-12-15T07:01:00.364409Z'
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
summary: The 134-edge microbial amino-sugar graph retains its existing supported scope
  and exact material roles. New PubChem and ChEBI structure evidence identifies the
  imported BiGG substrate conflict as an enantiomer mismatch. The source model input
  remains evidence-limited; no physiological L-ManNAc uptake, stereochemical conversion
  or replacement endpoint is asserted.
source:
  git_revision: 27d60480d59d447390b28e128b828da7fffc1241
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
  - path: data/pathways/amino-sugar-superpathway.yaml
    sha256: d891975ef2ce52fb90728487d2bf57b3930d0f8ff7cc15c19d7fd5d4cefe5e78
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: e72f447ca03b947a1f9176a72c3fed1f6e7592ace95007b2a74c115c58d6a6d9
    role: context
  - path: research/causal_graphs/2026-12-10/isph-amino-followup.json
    sha256: 73ff5c12ed00df7e436713f4b5764273f1e0c525d4ab2a2dfea78d0cf00ff994
    role: context
  - path: reviews/structured/20261215T000111Z-amino-sugar-bacteria-causal-graph/review.yaml
    sha256: 0364867dcca00e5b09fae3acfb97f5a295423502625e0e9c9ed8842edd9ea6e3
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: 2e45ba21ec5df6232a0675cc4e09e9442fd10abec7185bf55e842a296f2a3a64
    role: context
  - path: src/pathwaymech/mechanism_view.py
    sha256: f067f8ec37773c72055ee9d4dc3e123473ea7d0317471cedd1b75fbfce4e5c4e
    role: context
  - path: src/pathwaymech/reaction_mechanisms.py
    sha256: 6b9efe0e147ba6356fd7a686bbc8f6325902224f15bcf62ee08a974c37a28d07
    role: context
  - path: src/pathwaymech/schema.py
    sha256: 2cccc606f5e21deacf581271dc542b15f9c46200a2ec5da259815d1a925cb3ed
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 6b405883e9f4acc68a659cc2f880510cf522294f664a2fcfe1d513af97851484
    role: context
  - path: tests/test_mechanism_quantity_changes.py
    sha256: ee727aa0256dbe93584d9f29a0b81aa6c3e6a491ac7984ef93ee52a934d63c26
    role: context
  - path: tests/test_reaction_mechanisms.py
    sha256: aacd9f70c4093649586bf9b67907adeb0a44dfaa0a4b7c629e37b6f5b69caf29
    role: context
targets:
- target_id: MetaCyc:GLCMANNANAUT-PWY
  path: data/pathways/amino-sugar-superpathway.yaml
  label: superpathway of N-acetylglucosamine, N-acetylmannosamine and N-acetylneuraminate
    degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/amino-sugar-superpathway.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:GLCMANNANAUT-PWY
checks:
- check_id: gate-1
  name: uv run pytest -q tests/test_reaction_mechanisms.py tests/test_mechanism_quantity_changes.py
    tests/test_linkml_schema.py
  command: uv run pytest -q tests/test_reaction_mechanisms.py tests/test_mechanism_quantity_changes.py
    tests/test_linkml_schema.py
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GLCMANNANAUT-PWY
- check_id: gate-2
  name: just render-pages
  command: just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GLCMANNANAUT-PWY
- check_id: gate-3
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GLCMANNANAUT-PWY
- check_id: gate-4
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/isph-amino3/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/isph-amino3/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GLCMANNANAUT-PWY
- check_id: gate-5
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GLCMANNANAUT-PWY
- check_id: gate-6
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GLCMANNANAUT-PWY
- check_id: gate-7
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GLCMANNANAUT-PWY
- check_id: gate-8
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GLCMANNANAUT-PWY
- check_id: gate-9
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GLCMANNANAUT-PWY
- check_id: gate-10
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:GLCMANNANAUT-PWY
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8405 passed, 3 skipped, 22 warnings in 2464.47s (0:41:04)
  target_ids:
  - MetaCyc:GLCMANNANAUT-PWY
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:GLCMANNANAUT-PWY
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/amino-sugar-superpathway.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T07:01:00.364409Z'
  support: supports
  snapshot_sha256: d891975ef2ce52fb90728487d2bf57b3930d0f8ff7cc15c19d7fd5d4cefe5e78
  summary: The current native record has 134 top-level edges, 0 detailed contexts,
    and 79 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T000111Z-amino-sugar-bacteria-causal-graph/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T07:01:00.364409Z'
  support: context_only
  snapshot_sha256: 0364867dcca00e5b09fae3acfb97f5a295423502625e0e9c9ed8842edd9ea6e3
  summary: The predecessor input-identity finding remains open at major severity.
    The new source resolves what kind of structural conflict exists, but neither the
    issuing model annotation nor the inspected transport evidence establishes an exact
    corrected molecular input. No original 1964 or 1971 source was acquired in the
    bounded follow-up, and the separate K1/K92 or unpublished-observation leads do
    not close the K-12 substrate-identity gap.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:GLCMANNANAUT-PWY
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/isph-amino3/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/isph-amino3/final-output-checks.json
  accessed_at: '2026-12-15T07:01:00.364409Z'
  support: supports
  summary: Complete candidate projection reading and lossless comparison followed
    by every final residual and new history. Target KGX edges, nested contexts, evidence,
    qualifiers and coefficients match the native record; unrelated records, authorities
    and mappings remain unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/isph-amino-followup.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings; implementation scope and source-access limits.
  accessed_at: '2026-12-15T07:01:00.364409Z'
  support: supports
  snapshot_sha256: 73ff5c12ed00df7e436713f4b5764273f1e0c525d4ab2a2dfea78d0cf00ff994
  summary: The selected original PubChem property response identifies CID22952041
    with the exact BiGG InChIKey MBLBDJOUHNCFQT-XAMCCFCMSA-N. Its full Standard InChI
    and that of the selected aldehydo-D-ManNAc CHEBI:17122 have identical connectivity
    and relative stereochemistry but opposite m0/m1 inversion layers. This supports
    the explicit enantiomer-conflict interpretation, not an anomeric or protonation-state
    explanation. The original model direction, coefficient and substrate identity
    are preserved as source assertions with the evidence limitation stated locally.
    Existing protein, regulatory, preparation and chemistry claims retain the reading
    and access scope recorded in the immutable predecessor.
- evidence_id: primary
  kind: record_content
  reference: reviews/structured/20261215T000111Z-amino-sugar-bacteria-causal-graph/review.yaml
  locator: Immutable predecessor evidence entries primary, native and boundaries,
    with the retained claim-specific reading receipts; amino-sugar-structure-followup/bibliography-recheck-20261215.json.
  support: context_only
  snapshot_sha256: 0364867dcca00e5b09fae3acfb97f5a295423502625e0e9c9ed8842edd9ea6e3
  summary: The prior complete graph reading and its claim-specific source scope remain
    authoritative for unchanged claims. The bounded 1999 transport Methods recheck
    did not establish the exact transported microstate; unsuccessful 1964/1971 retrievals
    and other bibliographic leads are not new primary support.
  accessed_at: '2026-12-15T07:01:00.364409Z'
- evidence_id: source-definition
  kind: database
  reference: PubChem:22952041; CHEBI:17122; BiGG:acmana
  locator: Original PUG REST PropertyTable.Properties[CID=22952041] and selected ChEBI
    release 255 complete Standard InChI, InChIKey, formula and charge; source/catalog
    bindings in research/causal_graphs/2026-12-10/isph-amino-followup.json.
  support: supports
  snapshot_sha256: 652d2eab7c31f8e8cf58320c19f30543bad2067fc1a7553f049813cca24b5485
  summary: The full structures carrying the imported BiGG key and selected aldehydo-D-ManNAc
    ChEBI identity differ only in the Standard InChI m0/m1 inversion layer. The opposite
    configurations support an enantiomer conflict; no biological replacement follows
    from that structural comparison.
  accessed_at: '2026-12-15T07:01:00.364409Z'
- evidence_id: chebi-structure
  kind: database
  reference: CHEBI:17122
  locator: Selected structure-property object from the pinned ChEBI authority snapshot;
    original database and query provenance retained in the object.
  support: supports
  snapshot_sha256: 7883c54f14a048750d6e2c4a7a80d4dcf2167a97a6d0af95d162ef8ee7287ee2
  summary: The selected aldehydo-N-acetyl-D-mannosamine object has formula C8H15NO6,
    charge zero, key MBLBDJOUHNCFQT-WCTZXXKLSA-N and complete Standard InChI ending
    /t5-,6-,7-,8-/m1/s1.
  accessed_at: '2026-12-15T07:01:00.364409Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The 134-edge microbial amino-sugar graph retains its existing supported
    scope and exact material roles. New PubChem and ChEBI structure evidence identifies
    the imported BiGG substrate conflict as an enantiomer mismatch. The source model
    input remains evidence-limited; no physiological L-ManNAc uptake, stereochemical
    conversion or replacement endpoint is asserted.
  target_ids:
  - MetaCyc:GLCMANNANAUT-PWY
  evidence_ids:
  - native
  - primary
  - source-definition
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The selected original PubChem property response identifies CID22952041
    with the exact BiGG InChIKey MBLBDJOUHNCFQT-XAMCCFCMSA-N. Its full Standard InChI
    and that of the selected aldehydo-D-ManNAc CHEBI:17122 have identical connectivity
    and relative stereochemistry but opposite m0/m1 inversion layers. This supports
    the explicit enantiomer-conflict interpretation, not an anomeric or protonation-state
    explanation. The original model direction, coefficient and substrate identity
    are preserved as source assertions with the evidence limitation stated locally.
    Existing protein, regulatory, preparation and chemistry claims retain the reading
    and access scope recorded in the immutable predecessor.
  target_ids:
  - MetaCyc:GLCMANNANAUT-PWY
  evidence_ids:
  - native
  - primary
  - source-definition
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: The predecessor input-identity finding remains open at major severity.
    The new source resolves what kind of structural conflict exists, but neither the
    issuing model annotation nor the inspected transport evidence establishes an exact
    corrected molecular input. No original 1964 or 1971 source was acquired in the
    bounded follow-up, and the separate K1/K92 or unpublished-observation leads do
    not close the K-12 substrate-identity gap.
  target_ids:
  - MetaCyc:GLCMANNANAUT-PWY
  evidence_ids:
  - native
  - primary
  - source-definition
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - MetaCyc:GLCMANNANAUT-PWY
  evidence_ids:
  - projection
findings:
- finding_id: bigg-input-stereochemistry
  issue_key: amino-sugar-bacteria-20261213-bigg-input-stereochemistry
  category: identity
  severity: major
  status: open
  certainty: confirmed
  title: Imported ManNAc substrate structure is the opposite enantiomer of the selected
    D-ManNAc identity
  description: The complete PubChem structure carrying BiGG acmana InChIKey MBLBDJOUHNCFQT-XAMCCFCMSA-N
    is the enantiomer of selected CHEBI:17122, whose key is MBLBDJOUHNCFQT-WCTZXXKLSA-N.
    Their Standard InChIs differ only in the m0/m1 inversion layer. This is not an
    anomer or protonation variant. Exact physiological input identity and a justified
    corrected model endpoint remain unresolved; a verified product does not supply
    an intervening stereochemical conversion.
  target_ids:
  - MetaCyc:GLCMANNANAUT-PWY
  field_paths:
  - description
  - mechanistic_edges
  - references
  evidence_ids:
  - native
  - primary
  - source-definition
  - predecessor
  normalization_reason: The added exact structures strengthen the conflict finding
    while leaving the imported input and its physiological replacement unresolved.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/amino-sugar-superpathway.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T000111Z-amino-sugar-bacteria-causal-graph
    finding_id: bigg-input-stereochemistry
actions:
- action_id: resolve-bigg-input-stereochemistry
  description: Continue tracing the issuing BiGG structure provenance and exact K-12
    ManNAc PTS substrate evidence. The full enantiomer comparison is now recorded,
    but a corrected input requires independently verified stereochemical and experimental
    identity. Do not substitute a generic ManNAc class, undefined anomer or aldehydo-D
    structure solely from the pathway name.
  finding_ids:
  - bigg-input-stereochemistry
  target_ids:
  - MetaCyc:GLCMANNANAUT-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/amino-sugar-superpathway.yaml
    role: maintained pathway record
  acceptance_checks:
  - Retain exact inspected source bytes, claim-specific locators and preparation or
    structure identity.
  - Write supported changes through native history and save a successor scientific
    review.
limitations:
- Agent self-review; no independent or human approval.
- The imported BiGG substrate identity remains unresolved and its material role is
  evidence-limited. No replacement endpoint or inferred stereochemical conversion
  is supplied.
- Exact structure disagreement does not establish physiological L-ManNAc uptake or
  identify the transported D-ManNAc open-chain/anomeric microstate.
- Existing claims retain the immutable predecessor’s claim-specific primary-text,
  indexed-abstract, native-source, preparation and taxon limits. This narrow follow-up
  does not expand those access claims.
- The selected 1964 and 1971 original sources remain unread after unsuccessful acquisition
  attempts. Search leads and unpublished observations are not substituted for inspected
  primary evidence.
- Selected source and catalog hashes are verified locally. Latest publication attempts
  remain pending; no new successful shared availability is claimed.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T000111Z-amino-sugar-bacteria-causal-graph
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
