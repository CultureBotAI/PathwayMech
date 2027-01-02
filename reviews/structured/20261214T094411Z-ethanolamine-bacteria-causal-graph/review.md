# Bacterial ethanolamine-utilization causal graph

- Review: 20261214T094411Z-ethanolamine-bacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T09:02:30Z
- Finished UTC: 2026-12-14T09:44:11Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The97-edge graph preserves five balanced core reactions and scoped microbial enzyme/compartment evidence, adds41 explicit native coefficients and binds exact reference objects. The ancillary EutT equation remains evidence-limited because its generic donor/proton representation is not reconciled.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 53edfb1c9f9fc309c4b36aa2074c99006ffcd607.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY0-1477 | data/pathways/ethanolamine-utilization.yaml | maintained | ethanolamine utilization |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY0-1477 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY0-1477 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY0-1477 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY0-1477 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY0-1477 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY0-1477 | ========== 8294 passed, 3 skipped, 12 warnings in 2434.49s (0:40:34) =========== |
| just lint | passed | True | MetaCyc:PWY0-1477 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY0-1477 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY0-1477 | Correct the one BtuR mapping from MetaCyc to the issued EcoCyc identity and exact native locator; all other parsed export rows unchanged. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch115/kgx | passed | True | MetaCyc:PWY0-1477 | All 97 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY0-1477 | No whitespace errors. |

## Scientific And Domain Assessments

### Core reaction identity, direction and material stoichiometry

graph: supported. Targets: MetaCyc:PWY0-1477.

This record contains 6 local reaction nodes and 97 edges, with 31 explicit material-role coefficients. Exact directed source roles and the recorded chemical-form, carrier and interface limits remain scoped; local node counts do not establish complete physiological flux.

### Identity and preparation-specific evidence

evidence: supported. Targets: MetaCyc:PWY0-1477.

The 24 endpoint qualifiers preserve exact enzyme preparations, molecular states, reporter constructs and genetic readouts. Refreshed UniProt selected fields retain their source comparisons. Native shell counts, cargo positions and cofactor pools are not established by reporter phenotypes; ancillary EutT donor/proton chemistry remains unresolved.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY0-1477.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### eutt-ancillary-chemistry: Ancillary EutT donor/proton representation remains unresolved

major / open / confirmed; issue key: ethanolamine-20261213-eutt-ancillary-chemistry.

RXN-19336 supplies two product protons, while independently balanced Rhea66829 supplies three under its generic flavoprotein representation. The native carrier formulas are not independently assigned, and the PPI cross-reference names a neutral acid while the native structure is3-minus. Native coefficients remain truthful database assertions, but a fully reconciled ancillary reaction mechanism is not established.

## Recommended Actions And Acceptance Checks

### resolve-eutt-ancillary-chemistry

Find source-specific EutT reactant/product and donor-state evidence that resolves the native proton bookkeeping and PPI identity, or retain the explicit unresolved source representation. Preserve Co(I)/Co(II) substrate distinctions and do not infer a donor protein from generic carrier classes.

- Verify exact substrate oxidation state, donor state, product identity and protonation convention.
- Inspect primary preparation and assay evidence; do not substitute balanced Rhea chemistry for experimental specificity.
- Apply supported changes through native history and repeat required validation plus successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Target-specific source objects and exact provenance in research/causal_graphs/2026-12-10/ethanolamine-bacteria-sources.json; selected identifier authority objects; selected-source-files.json; draft-identifier-check.json; source-join-replay.json; ethanolamine-native-replay.json; ethanolamine-core-chemical-replay.json; eutt-chemical-replay.json | supports | The five core ethanolamine reactions retain independently checked chemistry. The ancillary native EutT reaction is excluded from that balanced-core claim because generic-donor, proton and PPI identity discrepancies remain unresolved. Refreshed target-specific UniProt selected fields were compared to retained objects. |
| primary | PMID:14996820,26448059,22731523,22428024,21803884,15466038,24336938,10464203,27063436,15466042,15516577,25914129,35785499,16291677,23585538,16585748; DOI:10.1128/JB.174.20.6634-6643.1992; DOI:10.1128/JB.176.5.1287-1296.1994; primary-reading-progress.json; target-specific primary Methods/Results and exact edge locators | supports | Selected ethanolamine primary evidence distinguishes main-text, introductory, transformed-text and abstract-only scopes. Enzyme and shell constructs, oxidation states, reporter targeting, assay conditions and genetic readouts remain explicit; uninspected figures or supplements are not claimed read. |
| projection | data/pathways/ethanolamine-utilization.yaml; pages/records/MetaCyc_PWY0-1477.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 97 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/ethanolamine-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The ancillary native EutT equation retains unresolved proton and generic-donor chemistry; its PPI ChEBI cross-reference conflicts with its depicted ionic state.
- EutT Co(I)/Co(II) cobinamide activity and direct EutT-to-EAL transfer remain distinct unresolved or proposed claims.
- Fixed native shell stoichiometry, all cargo positions and confined cofactor pools are not demonstrated by reporter or genetic phenotypes.
- Some historical/structural enzyme studies remain abstract-only; the2006 EutT main and2015 supporting PDF remain inaccessible.
- No universal organism-level growth requirement, branch ratio or complete native flux is inferred.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- The shared count of 35 evidence representations in both 2026-12-14 history entries is a batch total: one salvage citation consolidation and 34 ethanolamine evidence corrections. A further 39 qualifier-evidence corrections apply only to ethanolamine. The counts come from the enumerated private change ledgers; the unchanged historical event text does not mean 35 corrections were made separately in each record.
- Both records were held unchanged during verification. Their 135 edges preserve ten checked core equations, 54 typed material roles, one corrected reciprocal BtuR mapping and 24 existing ethanolamine construct/state qualifiers. All305 reference hashes resolve to selected retained files. Nineteen bounded primary reading receipts distinguish main-body, introductory, abstract and derived-text scopes. Ancillary EutT chemistry, cofactor specificity and compartment model uncertainties remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T094411Z-ethanolamine-bacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Bacterial ethanolamine-utilization causal graph
started_at: '2026-12-14T09:02:30Z'
finished_at: '2026-12-14T09:44:11Z'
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
summary: The97-edge graph preserves five balanced core reactions and scoped microbial
  enzyme/compartment evidence, adds41 explicit native coefficients and binds exact
  reference objects. The ancillary EutT equation remains evidence-limited because
  its generic donor/proton representation is not reconciled.
source:
  git_revision: 53edfb1c9f9fc309c4b36aa2074c99006ffcd607
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 1770d8e79533c12a76ec91dde25c39d4c0f99f5026a096e5e0d7d1e4c93504ba
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 002627dbcd699eb32e8fd4b0ac227f503173d48d824ab880a2353af6d95e6d48
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: c45701a0915b598520699f180426a808e1ae96ba402e5ba09188c72df131e44f
    role: context
  - path: data/pathways/ethanolamine-utilization.yaml
    sha256: 833a299362c1c0973d4144944496fa7ceb9e150f34a0ff7cd5c890ed86b0098d
    role: target
  - path: research/causal_graphs/2026-12-10/ethanolamine-bacteria-sources.json
    sha256: 59f4db37b7f5fb1ef9413281f56e645711d8ced5ecf4f87ef13a037743c460b2
    role: context
  - path: research/causal_graphs/2026-12-10/hundred-and-fifteenth-batch-authority-additions.json
    sha256: b0464361bf40340d345a907ccafb120ec4de1db82b5f34f52f5dddbda0009e6d
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY0-1477
  path: data/pathways/ethanolamine-utilization.yaml
  label: ethanolamine utilization
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ethanolamine-utilization.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY0-1477
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1477
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1477
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1477
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1477
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1477
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8294 passed, 3 skipped, 12 warnings in 2434.49s (0:40:34) ===========
  target_ids:
  - MetaCyc:PWY0-1477
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY0-1477
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY0-1477
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Correct the one BtuR mapping from MetaCyc to the issued EcoCyc identity
    and exact native locator; all other parsed export rows unchanged.
  target_ids:
  - MetaCyc:PWY0-1477
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch115/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch115/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 97 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY0-1477
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY0-1477
evidence:
- evidence_id: native
  kind: database
  reference: Target-specific source objects and exact provenance in research/causal_graphs/2026-12-10/ethanolamine-bacteria-sources.json;
    selected identifier authority objects
  locator: selected-source-files.json; draft-identifier-check.json; source-join-replay.json;
    ethanolamine-native-replay.json; ethanolamine-core-chemical-replay.json; eutt-chemical-replay.json
  summary: The five core ethanolamine reactions retain independently checked chemistry.
    The ancillary native EutT reaction is excluded from that balanced-core claim because
    generic-donor, proton and PPI identity discrepancies remain unresolved. Refreshed
    target-specific UniProt selected fields were compared to retained objects.
  accessed_at: '2026-12-14T09:44:11Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:14996820,26448059,22731523,22428024,21803884,15466038,24336938,10464203,27063436,15466042,15516577,25914129,35785499,16291677,23585538,16585748;
    DOI:10.1128/JB.174.20.6634-6643.1992; DOI:10.1128/JB.176.5.1287-1296.1994
  locator: primary-reading-progress.json; target-specific primary Methods/Results
    and exact edge locators
  summary: Selected ethanolamine primary evidence distinguishes main-text, introductory,
    transformed-text and abstract-only scopes. Enzyme and shell constructs, oxidation
    states, reporter targeting, assay conditions and genetic readouts remain explicit;
    uninspected figures or supplements are not claimed read.
  accessed_at: '2026-12-14T09:44:11Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/ethanolamine-utilization.yaml; pages/records/MetaCyc_PWY0-1477.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T09:44:11Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 97 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/ethanolamine-bacteria-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-14T09:44:11Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: core-chemistry
  area: graph
  topic: Core reaction identity, direction and material stoichiometry
  outcome: supported
  summary: This record contains 6 local reaction nodes and 97 edges, with 31 explicit
    material-role coefficients. Exact directed source roles and the recorded chemical-form,
    carrier and interface limits remain scoped; local node counts do not establish
    complete physiological flux.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:PWY0-1477
- assessment_id: source-scope
  area: evidence
  topic: Identity and preparation-specific evidence
  outcome: supported
  summary: The 24 endpoint qualifiers preserve exact enzyme preparations, molecular
    states, reporter constructs and genetic readouts. Refreshed UniProt selected fields
    retain their source comparisons. Native shell counts, cargo positions and cofactor
    pools are not established by reporter phenotypes; ancillary EutT donor/proton
    chemistry remains unresolved.
  evidence_ids:
  - native
  - primary
  target_ids:
  - MetaCyc:PWY0-1477
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY0-1477
  evidence_ids:
  - projection
findings:
- finding_id: eutt-ancillary-chemistry
  issue_key: ethanolamine-20261213-eutt-ancillary-chemistry
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Ancillary EutT donor/proton representation remains unresolved
  description: RXN-19336 supplies two product protons, while independently balanced
    Rhea66829 supplies three under its generic flavoprotein representation. The native
    carrier formulas are not independently assigned, and the PPI cross-reference names
    a neutral acid while the native structure is3-minus. Native coefficients remain
    truthful database assertions, but a fully reconciled ancillary reaction mechanism
    is not established.
  target_ids:
  - MetaCyc:PWY0-1477
  field_paths:
  - mechanistic_edges[eutt-equation-right-5]
  - mechanistic_edges[eutt-equation-right-2]
  - description
  evidence_ids:
  - native
  - primary
  normalization_reason: Matching native material slots and chemical balance of an
    external Rhea representation do not establish identical carrier/protonation states
    or physiological donor identity.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ethanolamine-utilization.yaml
    role: maintained pathway record
actions:
- action_id: resolve-eutt-ancillary-chemistry
  description: Find source-specific EutT reactant/product and donor-state evidence
    that resolves the native proton bookkeeping and PPI identity, or retain the explicit
    unresolved source representation. Preserve Co(I)/Co(II) substrate distinctions
    and do not infer a donor protein from generic carrier classes.
  finding_ids:
  - eutt-ancillary-chemistry
  target_ids:
  - MetaCyc:PWY0-1477
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ethanolamine-utilization.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify exact substrate oxidation state, donor state, product identity and protonation
    convention.
  - Inspect primary preparation and assay evidence; do not substitute balanced Rhea
    chemistry for experimental specificity.
  - Apply supported changes through native history and repeat required validation
    plus successor scientific review.
limitations:
- Agent self-review, not independent or human approval.
- The ancillary native EutT equation retains unresolved proton and generic-donor chemistry;
  its PPI ChEBI cross-reference conflicts with its depicted ionic state.
- EutT Co(I)/Co(II) cobinamide activity and direct EutT-to-EAL transfer remain distinct
  unresolved or proposed claims.
- Fixed native shell stoichiometry, all cargo positions and confined cofactor pools
  are not demonstrated by reporter or genetic phenotypes.
- Some historical/structural enzyme studies remain abstract-only; the2006 EutT main
  and2015 supporting PDF remain inaccessible.
- No universal organism-level growth requirement, branch ratio or complete native
  flux is inferred.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- 'The shared count of 35 evidence representations in both 2026-12-14 history entries
  is a batch total: one salvage citation consolidation and 34 ethanolamine evidence
  corrections. A further 39 qualifier-evidence corrections apply only to ethanolamine.
  The counts come from the enumerated private change ledgers; the unchanged historical
  event text does not mean 35 corrections were made separately in each record.'
- Both records were held unchanged during verification. Their 135 edges preserve ten
  checked core equations, 54 typed material roles, one corrected reciprocal BtuR mapping
  and 24 existing ethanolamine construct/state qualifiers. All305 reference hashes
  resolve to selected retained files. Nineteen bounded primary reading receipts distinguish
  main-body, introductory, abstract and derived-text scopes. Ancillary EutT chemistry,
  cofactor specificity and compartment model uncertainties remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
native_verdict: evidence_limited
```
