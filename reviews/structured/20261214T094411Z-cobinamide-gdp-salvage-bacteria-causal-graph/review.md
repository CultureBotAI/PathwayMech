# Bacterial adenosylcobinamide-GDP salvage causal graph

- Review: 20261214T094411Z-cobinamide-gdp-salvage-bacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T09:02:27Z
- Finished UTC: 2026-12-14T09:44:11Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The38-edge salvage graph preserves five balanced component reactions and four material handoffs, corrects BtuR issuing identity and source mapping, and removes six unsupported assay-strain assignments. Inferred E. coli activities and anaerobic bypass retain their scope.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 53edfb1c9f9fc309c4b36aa2074c99006ffcd607.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-7971 | data/pathways/adenosylcobinamide-gdp-salvage-i.yaml | maintained | adenosylcobinamide-GDP salvage from cobinamide I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY-7971 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-7971 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-7971 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-7971 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY-7971 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY-7971 | ========== 8294 passed, 3 skipped, 12 warnings in 2434.49s (0:40:34) =========== |
| just lint | passed | True | MetaCyc:PWY-7971 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY-7971 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY-7971 | Correct the one BtuR mapping from MetaCyc to the issued EcoCyc identity and exact native locator; all other parsed export rows unchanged. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch115/kgx | passed | True | MetaCyc:PWY-7971 | All 38 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY-7971 | No whitespace errors. |

## Scientific And Domain Assessments

### Core reaction identity, direction and material stoichiometry

graph: supported. Targets: MetaCyc:PWY-7971.

This record contains 5 local reaction nodes and 38 edges, with 23 explicit material-role coefficients. Exact directed source roles and the recorded chemical-form, carrier and interface limits remain scoped; local node counts do not establish complete physiological flux.

### Identity and preparation-specific evidence

evidence: supported. Targets: MetaCyc:PWY-7971.

The BtuR identity and reciprocal mapping are source-specific. Unsupported assay-strain labels are removed; inferred E. coli activities and the anaerobic bypass retain their scope. The retained 1995 web capture does not establish a purified E. coli reconstitution or the exact physiological donor.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-7971.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Target-specific source objects and exact provenance in research/causal_graphs/2026-12-10/cobinamide-gdp-salvage-bacteria-sources.json; selected identifier authority objects; selected-source-files.json; draft-identifier-check.json; source-join-replay.json; salvage-chemical-replay.json | supports | The five salvage component reactions and four material handoffs retain their directed chemistry. The BtuR issuing identity and reciprocal mapping are corrected; source-specific ionic forms, inferred E. coli activities and donor limits remain explicit. |
| primary | PMID:7592411; primary-reading-progress.json; PMID7592411 retained capture and exact edge locators | supports | The selected 1995 primary was inspected through retained derived web text. Organism, preparation, donor and strain-label limitations remain explicit; the evidence does not establish purified E. coli reconstitution of the complete route. |
| projection | data/pathways/adenosylcobinamide-gdp-salvage-i.yaml; pages/records/MetaCyc_PWY-7971.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 38 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/cobinamide-gdp-salvage-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- No purified E. coli reconstitution of the entire five-step activation route or exact physiological donor is established.
- Rhea charge forms differ from native proton bookkeeping; whole generic protein nodes remain generic.
- The1995 primary is a retained derived web capture, not an original PDF; source strain-label discrepancy remains explicit.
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
review_id: 20261214T094411Z-cobinamide-gdp-salvage-bacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Bacterial adenosylcobinamide-GDP salvage causal graph
started_at: '2026-12-14T09:02:27Z'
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
verdict: pass_with_limitations
scientific_review: true
summary: The38-edge salvage graph preserves five balanced component reactions and
  four material handoffs, corrects BtuR issuing identity and source mapping, and removes
  six unsupported assay-strain assignments. Inferred E. coli activities and anaerobic
  bypass retain their scope.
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
  - path: data/pathways/adenosylcobinamide-gdp-salvage-i.yaml
    sha256: 51785ab4e0ad1693c7459fe24e2b516914ad06d051595adfa7f19f4141d87407
    role: target
  - path: research/causal_graphs/2026-12-10/cobinamide-gdp-salvage-bacteria-sources.json
    sha256: a204d7545ffe89476610b678c5dfcf9ed1c5880c932b1af6574dc4eacddb6d02
    role: context
  - path: research/causal_graphs/2026-12-10/hundred-and-fifteenth-batch-authority-additions.json
    sha256: b0464361bf40340d345a907ccafb120ec4de1db82b5f34f52f5dddbda0009e6d
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY-7971
  path: data/pathways/adenosylcobinamide-gdp-salvage-i.yaml
  label: adenosylcobinamide-GDP salvage from cobinamide I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/adenosylcobinamide-gdp-salvage-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-7971
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-7971
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-7971
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-7971
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-7971
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-7971
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8294 passed, 3 skipped, 12 warnings in 2434.49s (0:40:34) ===========
  target_ids:
  - MetaCyc:PWY-7971
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY-7971
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY-7971
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Correct the one BtuR mapping from MetaCyc to the issued EcoCyc identity
    and exact native locator; all other parsed export rows unchanged.
  target_ids:
  - MetaCyc:PWY-7971
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch115/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch115/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 38 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY-7971
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-7971
evidence:
- evidence_id: native
  kind: database
  reference: Target-specific source objects and exact provenance in research/causal_graphs/2026-12-10/cobinamide-gdp-salvage-bacteria-sources.json;
    selected identifier authority objects
  locator: selected-source-files.json; draft-identifier-check.json; source-join-replay.json;
    salvage-chemical-replay.json
  summary: The five salvage component reactions and four material handoffs retain
    their directed chemistry. The BtuR issuing identity and reciprocal mapping are
    corrected; source-specific ionic forms, inferred E. coli activities and donor
    limits remain explicit.
  accessed_at: '2026-12-14T09:44:11Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:7592411
  locator: primary-reading-progress.json; PMID7592411 retained capture and exact edge
    locators
  summary: The selected 1995 primary was inspected through retained derived web text.
    Organism, preparation, donor and strain-label limitations remain explicit; the
    evidence does not establish purified E. coli reconstitution of the complete route.
  accessed_at: '2026-12-14T09:44:11Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/adenosylcobinamide-gdp-salvage-i.yaml; pages/records/MetaCyc_PWY-7971.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T09:44:11Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 38 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/cobinamide-gdp-salvage-bacteria-sources.json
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
  summary: This record contains 5 local reaction nodes and 38 edges, with 23 explicit
    material-role coefficients. Exact directed source roles and the recorded chemical-form,
    carrier and interface limits remain scoped; local node counts do not establish
    complete physiological flux.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:PWY-7971
- assessment_id: source-scope
  area: evidence
  topic: Identity and preparation-specific evidence
  outcome: supported
  summary: The BtuR identity and reciprocal mapping are source-specific. Unsupported
    assay-strain labels are removed; inferred E. coli activities and the anaerobic
    bypass retain their scope. The retained 1995 web capture does not establish a
    purified E. coli reconstitution or the exact physiological donor.
  evidence_ids:
  - native
  - primary
  target_ids:
  - MetaCyc:PWY-7971
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY-7971
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- No purified E. coli reconstitution of the entire five-step activation route or exact
  physiological donor is established.
- Rhea charge forms differ from native proton bookkeeping; whole generic protein nodes
  remain generic.
- The1995 primary is a retained derived web capture, not an original PDF; source strain-label
  discrepancy remains explicit.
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
```
