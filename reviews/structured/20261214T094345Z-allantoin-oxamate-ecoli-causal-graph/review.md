# Anaerobic bacterial allantoin-to-oxamate causal graph

- Review: 20261214T094345Z-allantoin-oxamate-ecoli-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T09:02:16Z
- Finished UTC: 2026-12-14T09:43:45Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 67-edge anaerobic bacterial allantoin graph adds six ordered handoffs and preparation-specific evidence. AllFGH whole-complex stoichiometry remains unresolved, partial complements retain low activity, and AllK capacity is distinguished from whole-cell necessity.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 53edfb1c9f9fc309c4b36aa2074c99006ffcd607.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY0-41 | data/pathways/allantoin-degradation-iv-anaerobic.yaml | maintained | allantoin degradation IV (anaerobic) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY0-41 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY0-41 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY0-41 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY0-41 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY0-41 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY0-41 | ========== 8294 passed, 3 skipped, 12 warnings in 2434.49s (0:40:34) =========== |
| just lint | passed | True | MetaCyc:PWY0-41 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY0-41 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY0-41 | Both exact protein mapping pairs and their locators preserved; all other parsed export rows unchanged. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch113/kgx | passed | True | MetaCyc:PWY0-41 | All 67 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY0-41 | No whitespace errors. |

## Scientific And Domain Assessments

### Chemical identity, direction and ordered material flow

graph: supported. Targets: MetaCyc:PWY0-41.

This record contains 7 local reaction nodes and 67 edges, with 31 explicit material-role coefficients. Exact directed source roles and the recorded chemical-form, carrier and interface limits remain scoped; local node counts do not establish complete physiological flux.

### Experimental preparations and inference limits

evidence: supported. Targets: MetaCyc:PWY0-41.

The 17 endpoint qualifiers retain preparation, host and assay scope. AllFGH whole-complex stoichiometry remains unresolved, its purified assay runs in reverse, and partial complements retain low activity. AllK catalytic capacity is distinguished from necessity in the tested whole-cell culture.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY0-41.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Target-specific source objects and exact provenance in research/causal_graphs/2026-12-10/allantoin-oxamate-ecoli-sources.json; selected identifier authority objects; authority-reading-receipt.json; additional-reading-receipt.json; source-join-replay.json; draft-identifier-check.json; locator-replay.json | supports | The selected oxamate-branch chemistry, directed roles and complex membership were inspected. Six material handoffs are added. AllFGH membership does not resolve whole-complex stoichiometry, and formal CO2 chemistry is not silently converted to bicarbonate. |
| primary | PMID11092864,12486048,17362992,19935661,20038185,23284870,38888336 and36384810; primary-main-reading-receipt.json; pmid20038185-reading-receipt.json; additional-reading-receipt.json; target-specific edge locators | supports | The selected oxamate-branch primary evidence preserves AllD supplement scope, AllFGH reverse assays and partial complementation, AllK culture dependence, and upstream AllC/AllE limits. Original bodies, PMC rendering, selected reproduction text and abstract-only sources remain distinguished. |
| projection | data/pathways/allantoin-degradation-iv-anaerobic.yaml; pages/records/MetaCyc_PWY0-41.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 67 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/allantoin-oxamate-ecoli-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- AllFGH assembly stoichiometry unresolved; purified assay runs in reverse and genetics support the catabolic role.
- AllK is not shown to be obligatory for whole-cell allantoin turnover under the tested conditions.
- AllC 2007 and Werner 2010 primary bodies remain unavailable; inspected abstracts, native annotations and the selected Serventi 2010 reproduction delimit support.
- AllE bacterial localization is retained at the source annotation tier; actual expression host for 2010 ASKA constructs remains unresolved.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Preserve all 102 baseline edge identities and endpoints and add six ordered oxamate material handoffs. Remove 21 unsupported database assay-strain assignments. Add 30 preparation/construct qualifiers, bind inspected original evidence and bound AllFGH joint activity, AllK flux, AllD cofactor preference, AllC spontaneous breakdown and AllE localization claims.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T094345Z-allantoin-oxamate-ecoli-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Anaerobic bacterial allantoin-to-oxamate causal graph
started_at: '2026-12-14T09:02:16Z'
finished_at: '2026-12-14T09:43:45Z'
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
summary: The 67-edge anaerobic bacterial allantoin graph adds six ordered handoffs
  and preparation-specific evidence. AllFGH whole-complex stoichiometry remains unresolved,
  partial complements retain low activity, and AllK capacity is distinguished from
  whole-cell necessity.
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
  - path: data/pathways/allantoin-degradation-iv-anaerobic.yaml
    sha256: 2863fcea0434a3fc1448abfd015554635eef0456c2888c890f1763ffde17a5ac
    role: target
  - path: research/causal_graphs/2026-12-10/allantoin-oxamate-ecoli-sources.json
    sha256: 68f51da2fbf3060b2cfa808b0f43a7ae52d514fee16d2a0d860ccfd38771e360
    role: context
  - path: research/causal_graphs/2026-12-10/hundred-and-thirteenth-batch-authority-additions.json
    sha256: 46f46b7743ac7b3e67bebd61edc12607f01e686b0e15c1083a7822f7daf0a9b1
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY0-41
  path: data/pathways/allantoin-degradation-iv-anaerobic.yaml
  label: allantoin degradation IV (anaerobic)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/allantoin-degradation-iv-anaerobic.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY0-41
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-41
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-41
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-41
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-41
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-41
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8294 passed, 3 skipped, 12 warnings in 2434.49s (0:40:34) ===========
  target_ids:
  - MetaCyc:PWY0-41
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY0-41
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY0-41
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Both exact protein mapping pairs and their locators preserved; all other
    parsed export rows unchanged.
  target_ids:
  - MetaCyc:PWY0-41
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch113/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch113/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 67 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY0-41
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY0-41
evidence:
- evidence_id: native
  kind: database
  reference: Target-specific source objects and exact provenance in research/causal_graphs/2026-12-10/allantoin-oxamate-ecoli-sources.json;
    selected identifier authority objects
  locator: authority-reading-receipt.json; additional-reading-receipt.json; source-join-replay.json;
    draft-identifier-check.json; locator-replay.json
  summary: The selected oxamate-branch chemistry, directed roles and complex membership
    were inspected. Six material handoffs are added. AllFGH membership does not resolve
    whole-complex stoichiometry, and formal CO2 chemistry is not silently converted
    to bicarbonate.
  accessed_at: '2026-12-14T09:43:45Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID11092864,12486048,17362992,19935661,20038185,23284870,38888336 and36384810
  locator: primary-main-reading-receipt.json; pmid20038185-reading-receipt.json; additional-reading-receipt.json;
    target-specific edge locators
  summary: The selected oxamate-branch primary evidence preserves AllD supplement
    scope, AllFGH reverse assays and partial complementation, AllK culture dependence,
    and upstream AllC/AllE limits. Original bodies, PMC rendering, selected reproduction
    text and abstract-only sources remain distinguished.
  accessed_at: '2026-12-14T09:43:45Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/allantoin-degradation-iv-anaerobic.yaml; pages/records/MetaCyc_PWY0-41.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T09:43:45Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 67 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/allantoin-oxamate-ecoli-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-14T09:43:45Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: chemistry
  area: graph
  topic: Chemical identity, direction and ordered material flow
  outcome: supported
  summary: This record contains 7 local reaction nodes and 67 edges, with 31 explicit
    material-role coefficients. Exact directed source roles and the recorded chemical-form,
    carrier and interface limits remain scoped; local node counts do not establish
    complete physiological flux.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:PWY0-41
- assessment_id: scope
  area: evidence
  topic: Experimental preparations and inference limits
  outcome: supported
  summary: The 17 endpoint qualifiers retain preparation, host and assay scope. AllFGH
    whole-complex stoichiometry remains unresolved, its purified assay runs in reverse,
    and partial complements retain low activity. AllK catalytic capacity is distinguished
    from necessity in the tested whole-cell culture.
  evidence_ids:
  - native
  - primary
  target_ids:
  - MetaCyc:PWY0-41
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY0-41
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- AllFGH assembly stoichiometry unresolved; purified assay runs in reverse and genetics
  support the catabolic role.
- AllK is not shown to be obligatory for whole-cell allantoin turnover under the tested
  conditions.
- AllC 2007 and Werner 2010 primary bodies remain unavailable; inspected abstracts,
  native annotations and the selected Serventi 2010 reproduction delimit support.
- AllE bacterial localization is retained at the source annotation tier; actual expression
  host for 2010 ASKA constructs remains unresolved.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Preserve all 102 baseline
  edge identities and endpoints and add six ordered oxamate material handoffs. Remove
  21 unsupported database assay-strain assignments. Add 30 preparation/construct qualifiers,
  bind inspected original evidence and bound AllFGH joint activity, AllK flux, AllD
  cofactor preference, AllC spontaneous breakdown and AllE localization claims.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
