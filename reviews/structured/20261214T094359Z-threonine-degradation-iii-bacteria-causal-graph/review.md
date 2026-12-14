# Microbial threonine degradation III causal graph

- Review: 20261214T094359Z-threonine-degradation-iii-bacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T09:02:22Z
- Finished UTC: 2026-12-14T09:43:59Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The111-edge threonine graph preserves exact chemistry, inward transport and qualified regulatory/assay evidence. The terminal E. coli TynA assignment and intervening transport remain unresolved, so the complete organism-level mechanism is evidence-limited.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 53edfb1c9f9fc309c4b36aa2074c99006ffcd607.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:THRDLCTCAT-PWY | data/pathways/l-threonine-degradation-iii.yaml | maintained | L-threonine degradation III (to methylglyoxal) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:THRDLCTCAT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:THRDLCTCAT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:THRDLCTCAT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:THRDLCTCAT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:THRDLCTCAT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:THRDLCTCAT-PWY | ========== 8294 passed, 3 skipped, 12 warnings in 2434.49s (0:40:34) =========== |
| just lint | passed | True | MetaCyc:THRDLCTCAT-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:THRDLCTCAT-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:THRDLCTCAT-PWY | All 24 exact protein mapping pairs and their locators preserved; all other parsed export rows unchanged. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch114/kgx | passed | True | MetaCyc:THRDLCTCAT-PWY | All 111 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:THRDLCTCAT-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Exact chemistry, direction and source boundaries

graph: supported. Targets: MetaCyc:THRDLCTCAT-PWY.

This record contains 9 local reaction nodes and 111 edges, with 23 explicit material-role coefficients. Exact directed source roles and the recorded chemical-form, carrier and interface limits remain scoped; local node counts do not establish complete physiological flux.

### Experimental preparations and regulatory interpretation

evidence: supported. Targets: MetaCyc:THRDLCTCAT-PWY.

The 10 endpoint qualifiers preserve tagged enzymes, mutants, reporter constructs, extract assays and uptake preparations. Tdh metal and regulatory conflicts remain explicit. Hypothetical TynA aminoacetone oxidation and the cytoplasm-to-periplasm transfer gap prevent an established complete E. coli mechanism.

### Native and generated agreement

representation: supported. Targets: MetaCyc:THRDLCTCAT-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### terminal-pathway-evidence: Complete E. coli terminal pathway remains hypothetical

major / open / confirmed; issue key: threonine-degradation-iii-terminal-evidence-20261213.

The source itself assigns TynA aminoacetone oxidation as hypothetical EV-AS-NAS. Available microbial washed-cell observations concern a different unnamed isolate, and do not identify an E. coli oxidase. Cytoplasmic Tdh and periplasmic TynA also leave the intervening transport unresolved. The graph correctly labels these limitations but cannot support a complete experimentally established E. coli route.

## Recommended Actions And Acceptance Checks

### resolve-terminal-step

Find direct E. coli aminoacetone-oxidation and substrate-transfer evidence, or retain the source-defined hypothetical route with explicit evidence-limited status. Do not treat negative observations in particular preparations as proof of universal absence.

- Verify exact organism, enzyme identity, substrate/product measurement and preparation.
- Distinguish named enzyme activity from washed-cell oxygen consumption in another organism.
- Resolve or explicitly retain the compartment-transfer gap.
- Repeat native curation, required gates and scientific review after any supported change.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Target-specific source objects and exact provenance in research/causal_graphs/2026-12-10/threonine-degradation-iii-bacteria-sources.json; selected identifier authority objects; native-reading-receipt.json; protein-reading-receipt.json; protein-identity-replay.json; pathbank-reading-receipt.json; chemical-reading-receipt.json; downstream-reading-receipt.json; draft-identifier-check.json; locator-replay.json | supports | The selected threonine source identities, versions, chemical roles and inward transport equations were inspected. Spatial tags and downstream interfaces remain explicit; hypothetical terminal activity and missing transport are retained as unresolved findings. |
| primary | PMID24651643,22411989,24013633,9852024,2115866,1729203,1917830 and explicitly limited abstracts; primary-reading-progress.json; threonine-abstract-reading-receipt.json; exact threonine edge-level assay locators | supports | Target-specific primary receipts distinguish complete bodies, selected Methods/Results, page scans, transformed text and abstract-only access. Tdh, YiaY, transport and regulatory preparations retain their assay scope; none establishes the unresolved E. coli terminal TynA mechanism. |
| projection | data/pathways/l-threonine-degradation-iii.yaml; pages/records/MetaCyc_THRDLCTCAT-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 111 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/threonine-degradation-iii-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The E. coli TynA aminoacetone-oxidation assignment remains hypothetical EV-AS-NAS; a well-supported complete E. coli threonine-to-methylglyoxal mechanism is not established.
- Cytoplasmic Tdh and periplasmic TynA do not identify the necessary intervening transport. TdcC anaerobic induction does not establish simultaneous aerobic terminal flux.
- YiaY NADH formation does not identify the chemical product, and Figure3 conflicts with its abstract substrate-preference statement.
- Tdh metal use, NsrR cluster assignment and regulatory polarity retain source/preparation conflicts. Several older Tdh/SstT primary bodies remain unavailable; evidence is explicitly abstract or native annotation.
- The original PathBank PWML is unrecovered; its unused historical reference remains, while the interface is supported by independently inspected BioPAX.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Preserve all 193 baseline edge identities and endpoints. Add eleven exact ethylene-glycol material coefficients, remove an unsupported NsrR assay-strain assignment, and rebind selected sources with explicit primary-article, abstract and native-version scope. Correct reporter versus extract-activity interpretation, retain quantitative TdcC assay conflicts, and distinguish source-defined downstream chemical compatibility from measured coupled flux.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T094359Z-threonine-degradation-iii-bacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Microbial threonine degradation III causal graph
started_at: '2026-12-14T09:02:22Z'
finished_at: '2026-12-14T09:43:59Z'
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
summary: The111-edge threonine graph preserves exact chemistry, inward transport and
  qualified regulatory/assay evidence. The terminal E. coli TynA assignment and intervening
  transport remain unresolved, so the complete organism-level mechanism is evidence-limited.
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
  - path: data/pathways/l-threonine-degradation-iii.yaml
    sha256: a8bbf8bc5d41691925bdc333b60b092f687ab911c41418e8347d02f114b1c18d
    role: target
  - path: research/causal_graphs/2026-12-10/hundred-and-fourteenth-batch-authority-additions.json
    sha256: 82ff4a5e816bbe1f0f77a93bccd6049829231cfc0c5a5b14013a36808f2a425d
    role: context
  - path: research/causal_graphs/2026-12-10/threonine-degradation-iii-bacteria-sources.json
    sha256: 0d05e836270d6af9fa4fe64283bdc3bb8f3c36a9dbe86c834091dc5b7e92bd16
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:THRDLCTCAT-PWY
  path: data/pathways/l-threonine-degradation-iii.yaml
  label: L-threonine degradation III (to methylglyoxal)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-threonine-degradation-iii.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:THRDLCTCAT-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8294 passed, 3 skipped, 12 warnings in 2434.49s (0:40:34) ===========
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All 24 exact protein mapping pairs and their locators preserved; all other
    parsed export rows unchanged.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch114/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch114/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 111 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
evidence:
- evidence_id: native
  kind: database
  reference: Target-specific source objects and exact provenance in research/causal_graphs/2026-12-10/threonine-degradation-iii-bacteria-sources.json;
    selected identifier authority objects
  locator: native-reading-receipt.json; protein-reading-receipt.json; protein-identity-replay.json;
    pathbank-reading-receipt.json; chemical-reading-receipt.json; downstream-reading-receipt.json;
    draft-identifier-check.json; locator-replay.json
  summary: The selected threonine source identities, versions, chemical roles and
    inward transport equations were inspected. Spatial tags and downstream interfaces
    remain explicit; hypothetical terminal activity and missing transport are retained
    as unresolved findings.
  accessed_at: '2026-12-14T09:43:59Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID24651643,22411989,24013633,9852024,2115866,1729203,1917830 and explicitly
    limited abstracts
  locator: primary-reading-progress.json; threonine-abstract-reading-receipt.json;
    exact threonine edge-level assay locators
  summary: Target-specific primary receipts distinguish complete bodies, selected
    Methods/Results, page scans, transformed text and abstract-only access. Tdh, YiaY,
    transport and regulatory preparations retain their assay scope; none establishes
    the unresolved E. coli terminal TynA mechanism.
  accessed_at: '2026-12-14T09:43:59Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/l-threonine-degradation-iii.yaml; pages/records/MetaCyc_THRDLCTCAT-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T09:43:59Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 111 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/threonine-degradation-iii-bacteria-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-14T09:43:59Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: chemistry
  area: graph
  topic: Exact chemistry, direction and source boundaries
  outcome: supported
  summary: This record contains 9 local reaction nodes and 111 edges, with 23 explicit
    material-role coefficients. Exact directed source roles and the recorded chemical-form,
    carrier and interface limits remain scoped; local node counts do not establish
    complete physiological flux.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
- assessment_id: scope
  area: evidence
  topic: Experimental preparations and regulatory interpretation
  outcome: supported
  summary: The 10 endpoint qualifiers preserve tagged enzymes, mutants, reporter constructs,
    extract assays and uptake preparations. Tdh metal and regulatory conflicts remain
    explicit. Hypothetical TynA aminoacetone oxidation and the cytoplasm-to-periplasm
    transfer gap prevent an established complete E. coli mechanism.
  evidence_ids:
  - native
  - primary
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
  evidence_ids:
  - projection
findings:
- finding_id: terminal-pathway-evidence
  issue_key: threonine-degradation-iii-terminal-evidence-20261213
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Complete E. coli terminal pathway remains hypothetical
  description: The source itself assigns TynA aminoacetone oxidation as hypothetical
    EV-AS-NAS. Available microbial washed-cell observations concern a different unnamed
    isolate, and do not identify an E. coli oxidase. Cytoplasmic Tdh and periplasmic
    TynA also leave the intervening transport unresolved. The graph correctly labels
    these limitations but cannot support a complete experimentally established E.
    coli route.
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
  field_paths:
  - mechanistic_edges[thr-iii-038]
  - description
  evidence_ids:
  - native
  - primary
  normalization_reason: A curated hypothetical database association and cross-organism
    observations do not demonstrate the named E. coli enzymatic step or whole pathway.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-threonine-degradation-iii.yaml
    role: maintained pathway record
actions:
- action_id: resolve-terminal-step
  description: Find direct E. coli aminoacetone-oxidation and substrate-transfer evidence,
    or retain the source-defined hypothetical route with explicit evidence-limited
    status. Do not treat negative observations in particular preparations as proof
    of universal absence.
  finding_ids:
  - terminal-pathway-evidence
  target_ids:
  - MetaCyc:THRDLCTCAT-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-threonine-degradation-iii.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify exact organism, enzyme identity, substrate/product measurement and preparation.
  - Distinguish named enzyme activity from washed-cell oxygen consumption in another
    organism.
  - Resolve or explicitly retain the compartment-transfer gap.
  - Repeat native curation, required gates and scientific review after any supported
    change.
limitations:
- Agent self-review, not independent or human approval.
- The E. coli TynA aminoacetone-oxidation assignment remains hypothetical EV-AS-NAS;
  a well-supported complete E. coli threonine-to-methylglyoxal mechanism is not established.
- Cytoplasmic Tdh and periplasmic TynA do not identify the necessary intervening transport.
  TdcC anaerobic induction does not establish simultaneous aerobic terminal flux.
- YiaY NADH formation does not identify the chemical product, and Figure3 conflicts
  with its abstract substrate-preference statement.
- Tdh metal use, NsrR cluster assignment and regulatory polarity retain source/preparation
  conflicts. Several older Tdh/SstT primary bodies remain unavailable; evidence is
  explicitly abstract or native annotation.
- The original PathBank PWML is unrecovered; its unused historical reference remains,
  while the interface is supported by independently inspected BioPAX.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Preserve all 193 baseline
  edge identities and endpoints. Add eleven exact ethylene-glycol material coefficients,
  remove an unsupported NsrR assay-strain assignment, and rebind selected sources
  with explicit primary-article, abstract and native-version scope. Correct reporter
  versus extract-activity interpretation, retain quantitative TdcC assay conflicts,
  and distinguish source-defined downstream chemical compatibility from measured coupled
  flux.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
