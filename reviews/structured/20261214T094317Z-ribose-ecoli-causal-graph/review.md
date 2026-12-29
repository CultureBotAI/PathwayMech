# E. coli ribose phosphorylation causal graph

- Review: 20261214T094317Z-ribose-ecoli-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T09:02:05Z
- Finished UTC: 2026-12-14T09:43:17Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The66-edge E. coli ribose graph makes16 material coefficients and the one-chain RbsA membership explicit, preserves native anomer refinement and snapshot conflicts, and replaces unavailable frame support with inspected complex/protein and primary RNA-seq evidence.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 53edfb1c9f9fc309c4b36aa2074c99006ffcd607.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:RIBOKIN-PWY | data/pathways/ribose-phosphorylation.yaml | maintained | ribose phosphorylation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:RIBOKIN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:RIBOKIN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:RIBOKIN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:RIBOKIN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:RIBOKIN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:RIBOKIN-PWY | ========== 8294 passed, 3 skipped, 12 warnings in 2434.49s (0:40:34) =========== |
| just lint | passed | True | MetaCyc:RIBOKIN-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:RIBOKIN-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:RIBOKIN-PWY | Seven exact protein mapping pairs preserved; one old batch pointer refreshed to its complete original entry. All other parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch111/kgx | passed | True | MetaCyc:RIBOKIN-PWY | All 66 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:RIBOKIN-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Chemical identity, direction and pathway scope

graph: supported. Targets: MetaCyc:RIBOKIN-PWY.

This record contains 6 local reaction nodes and 66 edges, with 16 explicit material-role coefficients. Exact directed source roles and the recorded chemical-form, carrier and interface limits remain scoped; local node counts do not establish complete physiological flux.

### Source strength, assemblies and experimental preparations

evidence: supported. Targets: MetaCyc:RIBOKIN-PWY.

Ribose anomer and snapshot distinctions, tagged transporter preparations, gel-filtration estimates and YidZ deletion/RNA-seq evidence retain their source scope. Generic versus alpha-furanose kinase and furanose versus pyranose transport definitions remain distinct; downstream pathways remain interfaces.

### Native and generated agreement

representation: supported. Targets: MetaCyc:RIBOKIN-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Target-specific source objects and exact provenance in research/causal_graphs/2026-12-10/ribose-ecoli-sources.json; selected identifier authority objects; native-reading-receipt.json; protein-reading-receipt.json; additional-reading-receipt.json; draft-identifier-check.json | supports | The selected ribose source objects, chemical forms, transport direction and assembly claims were inspected. The one-chain RbsA membership is explicit. Two unavailable historical EcoCyc originals provide no active edge support; retained and older snapshots remain distinct. |
| primary | https://doi.org/10.1074/jbc.M402016200; https://doi.org/10.1128/jb.185.17.5234-5239.2003; https://doi.org/10.1093/nar/gkab735; primary-reading-progress.json; additional-reading-receipt.json; exact edge source locators | supports | Ryu author-hosted full tool projection and RbsC main text read; YidZ methods/results inspected. Tagged constructs, gel-filtration estimates and deletion/RNA-seq are separated. |
| projection | data/pathways/ribose-phosphorylation.yaml; pages/records/MetaCyc_RIBOKIN-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 66 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/ribose-ecoli-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Two historical EcoCyc originals remain unavailable; no active edge relies on them. Selected22.5 and retained27.0 snapshots are not equated.
- The Ryu source is a complete author-hosted web-tool text projection rather than a publisher PDF.
- Generic versus alpha-furanose kinase and furanose versus pyranose transport definitions remain distinct; downstream pathways are opaque interfaces.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Preserve all122 baseline edges and add one preparation-qualified Shb17 catalysis edge. Make all35 material coefficients and RbsA single-chain membership explicit. Remove113 unsupported database assay-strain assignments. Rebind selected original evidence, preserve snapshot conflicts, replace support from two unavailable frames, and scope full primary yeast assays to their actual direction and strains.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T094317Z-ribose-ecoli-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: E. coli ribose phosphorylation causal graph
started_at: '2026-12-14T09:02:05Z'
finished_at: '2026-12-14T09:43:17Z'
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
summary: The66-edge E. coli ribose graph makes16 material coefficients and the one-chain
  RbsA membership explicit, preserves native anomer refinement and snapshot conflicts,
  and replaces unavailable frame support with inspected complex/protein and primary
  RNA-seq evidence.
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
  - path: data/pathways/ribose-phosphorylation.yaml
    sha256: ec690c8ff84d3e8bcc484d0ffcf30e2e885e8b47084540194c849f3129993035
    role: target
  - path: research/causal_graphs/2026-12-10/hundred-and-eleventh-batch-authority-additions.json
    sha256: e933194071063c41e46c17ad423cd5255e20e4587d1ebbaad5f38f67655f5d7d
    role: context
  - path: research/causal_graphs/2026-12-10/ribose-ecoli-sources.json
    sha256: 9eec227ecd0f9c611221bca5de4d1c5233b2acf98413ad286359e2201cc565f0
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:RIBOKIN-PWY
  path: data/pathways/ribose-phosphorylation.yaml
  label: ribose phosphorylation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ribose-phosphorylation.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:RIBOKIN-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:RIBOKIN-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:RIBOKIN-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:RIBOKIN-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:RIBOKIN-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:RIBOKIN-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8294 passed, 3 skipped, 12 warnings in 2434.49s (0:40:34) ===========
  target_ids:
  - MetaCyc:RIBOKIN-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:RIBOKIN-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:RIBOKIN-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Seven exact protein mapping pairs preserved; one old batch pointer refreshed
    to its complete original entry. All other parsed export rows preserved.
  target_ids:
  - MetaCyc:RIBOKIN-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch111/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch111/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 66 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:RIBOKIN-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:RIBOKIN-PWY
evidence:
- evidence_id: native
  kind: database
  reference: Target-specific source objects and exact provenance in research/causal_graphs/2026-12-10/ribose-ecoli-sources.json;
    selected identifier authority objects
  locator: native-reading-receipt.json; protein-reading-receipt.json; additional-reading-receipt.json;
    draft-identifier-check.json
  summary: The selected ribose source objects, chemical forms, transport direction
    and assembly claims were inspected. The one-chain RbsA membership is explicit.
    Two unavailable historical EcoCyc originals provide no active edge support; retained
    and older snapshots remain distinct.
  accessed_at: '2026-12-14T09:43:17Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: https://doi.org/10.1074/jbc.M402016200; https://doi.org/10.1128/jb.185.17.5234-5239.2003;
    https://doi.org/10.1093/nar/gkab735
  locator: primary-reading-progress.json; additional-reading-receipt.json; exact edge
    source locators
  summary: Ryu author-hosted full tool projection and RbsC main text read; YidZ methods/results
    inspected. Tagged constructs, gel-filtration estimates and deletion/RNA-seq are
    separated.
  accessed_at: '2026-12-14T09:43:17Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/ribose-phosphorylation.yaml; pages/records/MetaCyc_RIBOKIN-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T09:43:17Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 66 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/ribose-ecoli-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-14T09:43:17Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: chemistry
  area: graph
  topic: Chemical identity, direction and pathway scope
  outcome: supported
  summary: This record contains 6 local reaction nodes and 66 edges, with 16 explicit
    material-role coefficients. Exact directed source roles and the recorded chemical-form,
    carrier and interface limits remain scoped; local node counts do not establish
    complete physiological flux.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:RIBOKIN-PWY
- assessment_id: assay-scope
  area: evidence
  topic: Source strength, assemblies and experimental preparations
  outcome: supported
  summary: Ribose anomer and snapshot distinctions, tagged transporter preparations,
    gel-filtration estimates and YidZ deletion/RNA-seq evidence retain their source
    scope. Generic versus alpha-furanose kinase and furanose versus pyranose transport
    definitions remain distinct; downstream pathways remain interfaces.
  evidence_ids:
  - native
  - primary
  target_ids:
  - MetaCyc:RIBOKIN-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:RIBOKIN-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Two historical EcoCyc originals remain unavailable; no active edge relies on them.
  Selected22.5 and retained27.0 snapshots are not equated.
- The Ryu source is a complete author-hosted web-tool text projection rather than
  a publisher PDF.
- Generic versus alpha-furanose kinase and furanose versus pyranose transport definitions
  remain distinct; downstream pathways are opaque interfaces.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Preserve all122 baseline
  edges and add one preparation-qualified Shb17 catalysis edge. Make all35 material
  coefficients and RbsA single-chain membership explicit. Remove113 unsupported database
  assay-strain assignments. Rebind selected original evidence, preserve snapshot conflicts,
  replace support from two unavailable frames, and scope full primary yeast assays
  to their actual direction and strains.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
