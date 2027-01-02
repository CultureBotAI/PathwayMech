# Bacterial sedoheptulose bisphosphate bypass causal graph

- Review: 20261214T094332Z-sedo-bypass-ecoli-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T09:02:11Z
- Finished UTC: 2026-12-14T09:43:32Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The67-edge bacterial sedoheptulose bypass graph uses inspected native regulator containers and primary operon evidence, removes unsupported assay strains, and restricts pfkA deletion signs to N-rich conditions. Exact chemical directions and source-version conflicts remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 53edfb1c9f9fc309c4b36aa2074c99006ffcd607.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY0-1517 | data/pathways/sedoheptulose-bisphosphate-bypass.yaml | maintained | sedoheptulose bisphosphate bypass |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY0-1517 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY0-1517 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY0-1517 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY0-1517 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY0-1517 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY0-1517 | ========== 8294 passed, 3 skipped, 12 warnings in 2434.49s (0:40:34) =========== |
| just lint | passed | True | MetaCyc:PWY0-1517 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY0-1517 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY0-1517 | All12 exact protein mapping pairs and their locators preserved; all other parsed export rows unchanged. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch112/kgx | passed | True | MetaCyc:PWY0-1517 | All 67 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY0-1517 | No whitespace errors. |

## Scientific And Domain Assessments

### Chemical identity, material flow and source-defined pathway scope

graph: supported. Targets: MetaCyc:PWY0-1517.

This record contains 4 local reaction nodes and 67 edges, with 8 explicit material-role coefficients. Exact directed source roles and the recorded chemical-form, carrier and interface limits remain scoped; local node counts do not establish complete physiological flux.

### Experimental scope and source strength

evidence: supported. Targets: MetaCyc:PWY0-1517.

Reference organisms are distinguished from assay strains. The 24 endpoint qualifiers retain construct and culture scope; pfkA deletion signs apply to the reported N-rich conditions. Inspected nested regulator assertions and primary operon evidence support the selected claims despite unavailable standalone frames.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY0-1517.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Target-specific source objects and exact provenance in research/causal_graphs/2026-12-10/sedo-bypass-ecoli-sources.json; selected identifier authority objects; native-reading-receipt.json; protein-reading-receipt.json; chemical-authority-reading-receipt.json; draft-identifier-check.json; locator-replay.json | supports | The selected sedoheptulose-bypass source versions, native regulatory signs and chemical species were inspected. Nested regulation containers and primary operon evidence replace unsupported standalone support; direction and culture-condition distinctions remain explicit. |
| primary | PMID19756045,22014167,31464375,19838295,21272324,31871051 and36286488; DOI10.18174/510683; Source-specific main/supplement reading receipts in batch112; edge-level selected original locators | supports | Full and bounded primary assays, selected supplementary cells/pages, tagged constructs, knockout conditions and exact access limitations inspected. Abstract-only studies are explicitly distinguished from full primary body access. |
| projection | data/pathways/sedoheptulose-bisphosphate-bypass.yaml; pages/records/MetaCyc_PWY0-1517.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 67 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/sedo-bypass-ecoli-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Seven historical standalone frame originals remain unavailable; nested regulation bodies and primary operon evidence replace active support.
- Older22.5 and retained27.0 reaction orientations are not merged.
- Several older studies remain abstract/native-annotation scope;2019 ASKA expression strain unresolved.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Preserve all178 baseline edge identities and endpoints. Add15 unit material and7 native assembly coefficients. Remove77 unsupported assay-strain assignments. Rebind source originals and stale locators, replace unavailable operon/regulation support with inspected sources, restrict pfkA deletion effects to N-rich conditions, and retain tentative SgbU function and assay-specific scope.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T094332Z-sedo-bypass-ecoli-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Bacterial sedoheptulose bisphosphate bypass causal graph
started_at: '2026-12-14T09:02:11Z'
finished_at: '2026-12-14T09:43:32Z'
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
summary: The67-edge bacterial sedoheptulose bypass graph uses inspected native regulator
  containers and primary operon evidence, removes unsupported assay strains, and restricts
  pfkA deletion signs to N-rich conditions. Exact chemical directions and source-version
  conflicts remain explicit.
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
  - path: data/pathways/sedoheptulose-bisphosphate-bypass.yaml
    sha256: 2e2049ba780bda89129c7911820cae1effd8bbb37f89da000b580f290f21d9cb
    role: target
  - path: research/causal_graphs/2026-12-10/hundred-and-twelfth-batch-authority-additions.json
    sha256: 198c3704ebae76d36e67dfca6b5f22c4f2d7ab6841d41584b5bd3c284769c0ca
    role: context
  - path: research/causal_graphs/2026-12-10/sedo-bypass-ecoli-sources.json
    sha256: f43f57122b9a7c7254165efe9d618461b9672e0db6c791a8fe0c9aa9fac3720c
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY0-1517
  path: data/pathways/sedoheptulose-bisphosphate-bypass.yaml
  label: sedoheptulose bisphosphate bypass
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/sedoheptulose-bisphosphate-bypass.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY0-1517
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1517
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1517
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1517
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1517
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1517
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8294 passed, 3 skipped, 12 warnings in 2434.49s (0:40:34) ===========
  target_ids:
  - MetaCyc:PWY0-1517
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY0-1517
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY0-1517
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All12 exact protein mapping pairs and their locators preserved; all other
    parsed export rows unchanged.
  target_ids:
  - MetaCyc:PWY0-1517
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch112/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch112/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 67 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY0-1517
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY0-1517
evidence:
- evidence_id: native
  kind: database
  reference: Target-specific source objects and exact provenance in research/causal_graphs/2026-12-10/sedo-bypass-ecoli-sources.json;
    selected identifier authority objects
  locator: native-reading-receipt.json; protein-reading-receipt.json; chemical-authority-reading-receipt.json;
    draft-identifier-check.json; locator-replay.json
  summary: The selected sedoheptulose-bypass source versions, native regulatory signs
    and chemical species were inspected. Nested regulation containers and primary
    operon evidence replace unsupported standalone support; direction and culture-condition
    distinctions remain explicit.
  accessed_at: '2026-12-14T09:43:32Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID19756045,22014167,31464375,19838295,21272324,31871051 and36286488;
    DOI10.18174/510683
  locator: Source-specific main/supplement reading receipts in batch112; edge-level
    selected original locators
  summary: Full and bounded primary assays, selected supplementary cells/pages, tagged
    constructs, knockout conditions and exact access limitations inspected. Abstract-only
    studies are explicitly distinguished from full primary body access.
  accessed_at: '2026-12-14T09:43:32Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/sedoheptulose-bisphosphate-bypass.yaml; pages/records/MetaCyc_PWY0-1517.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T09:43:32Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 67 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/sedo-bypass-ecoli-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-14T09:43:32Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: chemistry
  area: graph
  topic: Chemical identity, material flow and source-defined pathway scope
  outcome: supported
  summary: This record contains 4 local reaction nodes and 67 edges, with 8 explicit
    material-role coefficients. Exact directed source roles and the recorded chemical-form,
    carrier and interface limits remain scoped; local node counts do not establish
    complete physiological flux.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:PWY0-1517
- assessment_id: scope
  area: evidence
  topic: Experimental scope and source strength
  outcome: supported
  summary: Reference organisms are distinguished from assay strains. The 24 endpoint
    qualifiers retain construct and culture scope; pfkA deletion signs apply to the
    reported N-rich conditions. Inspected nested regulator assertions and primary
    operon evidence support the selected claims despite unavailable standalone frames.
  evidence_ids:
  - native
  - primary
  target_ids:
  - MetaCyc:PWY0-1517
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY0-1517
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Seven historical standalone frame originals remain unavailable; nested regulation
  bodies and primary operon evidence replace active support.
- Older22.5 and retained27.0 reaction orientations are not merged.
- Several older studies remain abstract/native-annotation scope;2019 ASKA expression
  strain unresolved.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Preserve all178 baseline
  edge identities and endpoints. Add15 unit material and7 native assembly coefficients.
  Remove77 unsupported assay-strain assignments. Rebind source originals and stale
  locators, replace unavailable operon/regulation support with inspected sources,
  restrict pfkA deletion effects to N-rich conditions, and retain tentative SgbU function
  and assay-specific scope.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
