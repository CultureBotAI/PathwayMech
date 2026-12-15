# Scientific self-review of Superpathway of menaquinol-8 biosynthesis I

- Review: 20261214T235850Z-menaquinol-bacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T23:16:55Z
- Finished UTC: 2026-12-14T23:58:50Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 85-edge E. coli menaquinol graph has verified material coefficients and primary evidence with explicit assembly and assay limits.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 883c9f39848def85955b6fd1e14c25b887eb9e61.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-5838 | data/pathways/superpathway-of-menaquinol-8-biosynthesis-i.yaml | maintained | superpathway of menaquinol-8 biosynthesis I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY-5838 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-5838 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-5838 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-5838 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY-5838 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY-5838 | ========== 8344 passed, 3 skipped, 22 warnings in 2482.26s (0:41:22) =========== |
| just lint | passed | True | MetaCyc:PWY-5838 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY-5838 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY-5838 | All sixteen exact source mappings and all other parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch126/kgx | passed | True | MetaCyc:PWY-5838 | All 85 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY-5838 | No whitespace errors. |

## Scientific And Domain Assessments

### Exact source and protein identity

identity: supported. Targets: MetaCyc:PWY-5838.

All 68 reference bindings are hash-verified. Ten historical Rhea objects, refreshed native XML with its actual META22.5 version, current UniProt records and assembly1 structural records remain distinguished. Five exact protein mappings are retained.

### Reaction chemistry and causal boundaries

graph: supported. Targets: MetaCyc:PWY-5838.

Ten selected Rhea reactions and corresponding native material roles balance by elements and charge. Forty-three material coefficients and five source-supported assembly coefficients are explicit; the IspB elongation step uses five IPP molecules and releases five diphosphates.

### Pathway coverage and experimental scope

completeness: supported. Targets: MetaCyc:PWY-5838.

Primary evidence distinguishes MenB construct-dependent activity and bicarbonate activation, MenI deletion and purified DHNA-CoA hydrolysis, monomeric tagged MenH in solution, MenE engineered inhibitor complexes, reversible tagged MenF and older irreversible reports, and MenA complementation with a farnesyl-diphosphate membrane assay.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-5838.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc/EcoCyc, UniProt, Rhea and RCSB source objects; native-source-reading-receipt.json; protein-reading-receipt.json; private-source-bindings.json | supports | All 68 reference bindings are hash-verified. Ten historical Rhea objects, refreshed native XML with its actual META22.5 version, current UniProt records and assembly1 structural records remain distinguished. Five exact protein mappings are retained. |
| chemistry | Selected native and Rhea material roles with ChEBI formula and charge authority; chemistry-reading-receipt.json; private-checks.json; chemical-properties.json | supports | Ten selected Rhea reactions and corresponding native material roles balance by elements and charge. Forty-three material coefficients and five source-supported assembly coefficients are explicit; the IspB elongation step uses five IPP molecules and releases five diphosphates. |
| primary | Selected primary scientific texts and indexed abstracts; Primary reading receipts; selected originals and derived text with source hashes | supports | Primary evidence distinguishes MenB construct-dependent activity and bicarbonate activation, MenI deletion and purified DHNA-CoA hydrolysis, monomeric tagged MenH in solution, MenE engineered inhibitor complexes, reversible tagged MenF and older irreversible reports, and MenA complementation with a farnesyl-diphosphate membrane assay. |
| projection | data/pathways/superpathway-of-menaquinol-8-biosynthesis-i.yaml; pages/records/MetaCyc_PWY-5838.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 85 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/menaquinol-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Original bytes, refreshed source versions and indexed abstracts remain separately attributed.
- Several older primary studies were inspected only as indexed abstracts; figure pixels and supplements were not inspected.
- Only successful library publication receipts establish shared availability.
- The physiological MenE oligomer is unresolved across the native tetramer annotation, similarity-based dimer annotation and deposited monomer assembly; functional edges do not assert isolated monomer sufficiency.
- PMID:30912442 was inspected in selected scientific sections only; its full Methods, figure pixels and supplement were not inspected.
- MenA experiments with farnesyl diphosphate do not directly establish every octaprenyl-substrate property or the cellular quinone reduction state.
- YdiI experiments with other acyl-CoA substrates do not settle the unique DHNA-CoA catalytic route; a deletion phenotype is not complete elimination of menaquinone.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Verify twelve selected Rhea equations and native material roles; add explicit material and assembly coefficients and assay-scoped primary evidence; preserve MenE assembly uncertainty and respiratory preparation limits.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T235850Z-menaquinol-bacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Superpathway of menaquinol-8 biosynthesis I
started_at: '2026-12-14T23:16:55Z'
finished_at: '2026-12-14T23:58:50Z'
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
summary: The 85-edge E. coli menaquinol graph has verified material coefficients and
  primary evidence with explicit assembly and assay limits.
source:
  git_revision: 883c9f39848def85955b6fd1e14c25b887eb9e61
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 12b516a9f9d5ba968a92378be8e1d69c566810fd774d9dc9540ce86c8a775e91
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 9e62dcdfb3e1d9453bceecf37abbf5e9d9eeaab5582d6b8e05226c0aea42ea7e
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: c85b8f813102596f36881bc6f377bdedca2c5c8db492e4904a3603954d60c292
    role: context
  - path: data/pathways/superpathway-of-menaquinol-8-biosynthesis-i.yaml
    sha256: 59733b9a74eaa34e0148d1e9ffb2a717dfd12b36881b094125bc1817ff2d6c91
    role: target
  - path: research/causal_graphs/2026-12-10/hundred-and-twenty-sixth-batch-authority-additions.json
    sha256: 9401fbbf0f6feb9f5a252d66dd0a06b86536b201f4656a5593fce46b502ed506
    role: context
  - path: research/causal_graphs/2026-12-10/menaquinol-bacteria-sources.json
    sha256: 7dcf070025e614a471b25476695d6d34b669dbe2c76c293a94b0fc7fe83fd78e
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 3eef4b6b8ed55f6ed6f021abb4328084d1cc45a408f9d9f9badb2314151668ff
    role: context
targets:
- target_id: MetaCyc:PWY-5838
  path: data/pathways/superpathway-of-menaquinol-8-biosynthesis-i.yaml
  label: superpathway of menaquinol-8 biosynthesis I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/superpathway-of-menaquinol-8-biosynthesis-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-5838
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5838
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5838
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5838
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5838
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5838
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8344 passed, 3 skipped, 22 warnings in 2482.26s (0:41:22) ===========
  target_ids:
  - MetaCyc:PWY-5838
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY-5838
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY-5838
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All sixteen exact source mappings and all other parsed export rows preserved.
  target_ids:
  - MetaCyc:PWY-5838
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch126/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch126/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 85 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY-5838
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-5838
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc/EcoCyc, UniProt, Rhea and RCSB source objects
  locator: native-source-reading-receipt.json; protein-reading-receipt.json; private-source-bindings.json
  summary: All 68 reference bindings are hash-verified. Ten historical Rhea objects,
    refreshed native XML with its actual META22.5 version, current UniProt records
    and assembly1 structural records remain distinguished. Five exact protein mappings
    are retained.
  accessed_at: '2026-12-14T23:58:50Z'
  support: supports
- evidence_id: chemistry
  kind: record_content
  reference: Selected native and Rhea material roles with ChEBI formula and charge
    authority
  locator: chemistry-reading-receipt.json; private-checks.json; chemical-properties.json
  summary: Ten selected Rhea reactions and corresponding native material roles balance
    by elements and charge. Forty-three material coefficients and five source-supported
    assembly coefficients are explicit; the IspB elongation step uses five IPP molecules
    and releases five diphosphates.
  accessed_at: '2026-12-14T23:58:50Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: Selected primary scientific texts and indexed abstracts
  locator: Primary reading receipts; selected originals and derived text with source
    hashes
  summary: Primary evidence distinguishes MenB construct-dependent activity and bicarbonate
    activation, MenI deletion and purified DHNA-CoA hydrolysis, monomeric tagged MenH
    in solution, MenE engineered inhibitor complexes, reversible tagged MenF and older
    irreversible reports, and MenA complementation with a farnesyl-diphosphate membrane
    assay.
  accessed_at: '2026-12-14T23:58:50Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/superpathway-of-menaquinol-8-biosynthesis-i.yaml; pages/records/MetaCyc_PWY-5838.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T23:58:50Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 85 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/menaquinol-bacteria-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-14T23:58:50Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Exact source and protein identity
  outcome: supported
  summary: All 68 reference bindings are hash-verified. Ten historical Rhea objects,
    refreshed native XML with its actual META22.5 version, current UniProt records
    and assembly1 structural records remain distinguished. Five exact protein mappings
    are retained.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:PWY-5838
- assessment_id: chemistry
  area: graph
  topic: Reaction chemistry and causal boundaries
  outcome: supported
  summary: Ten selected Rhea reactions and corresponding native material roles balance
    by elements and charge. Forty-three material coefficients and five source-supported
    assembly coefficients are explicit; the IspB elongation step uses five IPP molecules
    and releases five diphosphates.
  evidence_ids:
  - native
  - chemistry
  target_ids:
  - MetaCyc:PWY-5838
- assessment_id: coverage
  area: completeness
  topic: Pathway coverage and experimental scope
  outcome: supported
  summary: Primary evidence distinguishes MenB construct-dependent activity and bicarbonate
    activation, MenI deletion and purified DHNA-CoA hydrolysis, monomeric tagged MenH
    in solution, MenE engineered inhibitor complexes, reversible tagged MenF and older
    irreversible reports, and MenA complementation with a farnesyl-diphosphate membrane
    assay.
  evidence_ids:
  - native
  - primary
  target_ids:
  - MetaCyc:PWY-5838
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY-5838
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Original bytes, refreshed source versions and indexed abstracts remain separately
  attributed.
- Several older primary studies were inspected only as indexed abstracts; figure pixels
  and supplements were not inspected.
- Only successful library publication receipts establish shared availability.
- The physiological MenE oligomer is unresolved across the native tetramer annotation,
  similarity-based dimer annotation and deposited monomer assembly; functional edges
  do not assert isolated monomer sufficiency.
- PMID:30912442 was inspected in selected scientific sections only; its full Methods,
  figure pixels and supplement were not inspected.
- MenA experiments with farnesyl diphosphate do not directly establish every octaprenyl-substrate
  property or the cellular quinone reduction state.
- YdiI experiments with other acyl-CoA substrates do not settle the unique DHNA-CoA
  catalytic route; a deletion phenotype is not complete elimination of menaquinone.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Verify twelve selected Rhea
  equations and native material roles; add explicit material and assembly coefficients
  and assay-scoped primary evidence; preserve MenE assembly uncertainty and respiratory
  preparation limits.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
