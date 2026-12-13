# Bacillibactin causal graph scientific assessment

- Review: 20261213T161720Z-bacillibactin-bacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-13T15:22:22Z
- Finished UTC: 2026-12-13T16:17:20Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

All 89 original bacillibactin graph edges are retained with 52 explicit material coefficients and 11 verified intermediate handoffs. The corrected threonyl carrier state, native protein identities, recombinant preparation scope and upstream annotation-only roles are explicit. This bounded assessment does not establish complete experimental characterization.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d5ecb3f82c314d8c793345c73c9c64b1bf0c7bcf.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-5903 | data/pathways/bacillibactin-biosynthesis.yaml | maintained | bacillibactin biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY-5903 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-5903 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-5903 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-5903 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY-5903 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY-5903 | ========== 8291 passed, 3 skipped, 12 warnings in 2609.56s (0:43:29) =========== |
| just lint | passed | True | MetaCyc:PWY-5903 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY-5903 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY-5903 | Original target mappings and all other parsed export rows remain unchanged. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch95/kgx | passed | True | MetaCyc:PWY-5903 | All 89 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY-5903 | No whitespace errors. |

## Scientific And Domain Assessments

### Native and experimental identities

identity: supported. Targets: MetaCyc:PWY-5903.

The six selected native KH3-4 gene products retain their exact GenPept source identities. The separately present MbtH/YbdZ source entry does not establish a missing necessity relation or a native stable complex. Source organism and expression host remain distinct.

### Material roles and intermediate handoffs

graph: supported. Targets: MetaCyc:PWY-5903.

Twelve source transformations retain all 52 native material roles. The terminal three carrier states count reactive-site events, not three complete DhbF polypeptides. The threonyl state is independently supported; the incorrect arginyl alias and six-ATP composite are not adopted. Eleven exact intermediate handoffs are preserved; full formula balancing of all twelve activities is not claimed.

### Catalyst and preparation scope

evidence: supported. Targets: MetaCyc:PWY-5903.

The upstream DhbA/C/B roles remain annotation-supported. The downstream reconstitution and direct DhbB modification measurement support bounded gene-product assignments. Full-length and truncated DhbF preparations, unmeasured DhbF occupancy, included MbtH and the unresolved printed DhbB primer discrepancy remain explicit.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-5903.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Selected native MetaCyc XML, ChEBI 255 and MetaNetX source statements; native-source-index.json; native-reading-receipt.json; chemical-reading-receipt.json; rhea-replay.json; graph-role-checks.json | supports | Twelve source transformations retain all 52 native material roles. The terminal three carrier states count reactive-site events, not three complete DhbF polypeptides. The threonyl state is independently supported; the incorrect arginyl alias and six-ATP composite are not adopted. Eleven exact intermediate handoffs are preserved; full formula balancing of all twelve activities is not claimed. |
| identity | Selected KH3-4 GenPept and NCBI taxonomy sources; protein-identity-reading.jsonl; protein-reading-receipt.json; uniprot-scientific-reading.jsonl | supports | The six selected native KH3-4 gene products retain their exact GenPept source identities. The separately present MbtH/YbdZ source entry does not establish a missing necessity relation or a native stable complex. Source organism and expression host remain distinct. |
| primary | PMID:39870587; primary-reading-progress.json; selected original PDF/HTML and Figure 1 | supports | The upstream DhbA/C/B roles remain annotation-supported. The downstream reconstitution and direct DhbB modification measurement support bounded gene-product assignments. Full-length and truncated DhbF preparations, unmeasured DhbF occupancy, included MbtH and the unresolved printed DhbB primer discrepancy remain explicit. |
| projection | data/pathways/bacillibactin-biosynthesis.yaml; pages/records/MetaCyc_PWY-5903.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 89 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/bacillibactin-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The three upstream KH3-4 enzyme roles remain annotation-supported, without direct individual assays in the selected paper.
- DhbF carrier-site occupancies, fixed native assembly and an isolated MbtH requirement are not established.
- The printed DhbB coexpression-primer discrepancy remains unresolved; it does not prove use of an incorrect plasmid.
- Native material roles were checked; complete formula balancing of all 12 native activities is not claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. All 183 original edge triples are preserved. Existing 106 material coefficients, the AsbF dimer count and 23 intermediate handoffs were checked. Nine selected Rhea activities have formal balances; a full formula-balance claim for twelve native bacillibactin activities is not made. Tagged preparations, upstream annotation-only roles, current UniProt consolidation, distinct protein starts and the petrobactin product connectivity conflict remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T161720Z-bacillibactin-bacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Bacillibactin causal graph scientific assessment
started_at: '2026-12-13T15:22:22Z'
finished_at: '2026-12-13T16:17:20Z'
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
summary: All 89 original bacillibactin graph edges are retained with 52 explicit material
  coefficients and 11 verified intermediate handoffs. The corrected threonyl carrier
  state, native protein identities, recombinant preparation scope and upstream annotation-only
  roles are explicit. This bounded assessment does not establish complete experimental
  characterization.
source:
  git_revision: d5ecb3f82c314d8c793345c73c9c64b1bf0c7bcf
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 496a7f9ef88e99a8a5eac8f1604faaae9849b75210e8b45974537d26ff16a694
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: aeb1b1afa69d64ffcbcf10f0ac953d09f1f9501261ccd5ad7cc464d7af5c71a5
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 2bc418432f0af6454951ba766f7ec53bc454ca66a9e3177f69a0823f9ddffcec
    role: context
  - path: data/pathways/bacillibactin-biosynthesis.yaml
    sha256: 493561be17ed5af81af31c07bc32d1178ce1fc153b6ea22077adb9e7cdcccbe5
    role: target
  - path: research/causal_graphs/2026-12-10/bacillibactin-bacteria-sources.json
    sha256: 47ca16c1e958914107fc38973854807fc1c7e736144289c00b06a8dda8914470
    role: context
  - path: research/causal_graphs/2026-12-10/ninety-fifth-batch-authority-additions.json
    sha256: 28e2b7b412441ab5da75c2f9c728cdf83b224b39db5271dc8fff26ae6b834019
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY-5903
  path: data/pathways/bacillibactin-biosynthesis.yaml
  label: bacillibactin biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/bacillibactin-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-5903
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5903
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5903
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5903
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5903
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5903
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8291 passed, 3 skipped, 12 warnings in 2609.56s (0:43:29) ===========
  target_ids:
  - MetaCyc:PWY-5903
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY-5903
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY-5903
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Original target mappings and all other parsed export rows remain unchanged.
  target_ids:
  - MetaCyc:PWY-5903
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch95/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch95/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 89 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY-5903
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-5903
evidence:
- evidence_id: native
  kind: database
  reference: Selected native MetaCyc XML, ChEBI 255 and MetaNetX source statements
  locator: native-source-index.json; native-reading-receipt.json; chemical-reading-receipt.json;
    rhea-replay.json; graph-role-checks.json
  summary: Twelve source transformations retain all 52 native material roles. The
    terminal three carrier states count reactive-site events, not three complete DhbF
    polypeptides. The threonyl state is independently supported; the incorrect arginyl
    alias and six-ATP composite are not adopted. Eleven exact intermediate handoffs
    are preserved; full formula balancing of all twelve activities is not claimed.
  accessed_at: '2026-12-13T16:17:20Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: Selected KH3-4 GenPept and NCBI taxonomy sources
  locator: protein-identity-reading.jsonl; protein-reading-receipt.json; uniprot-scientific-reading.jsonl
  summary: The six selected native KH3-4 gene products retain their exact GenPept
    source identities. The separately present MbtH/YbdZ source entry does not establish
    a missing necessity relation or a native stable complex. Source organism and expression
    host remain distinct.
  accessed_at: '2026-12-13T16:17:20Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:39870587
  locator: primary-reading-progress.json; selected original PDF/HTML and Figure 1
  summary: The upstream DhbA/C/B roles remain annotation-supported. The downstream
    reconstitution and direct DhbB modification measurement support bounded gene-product
    assignments. Full-length and truncated DhbF preparations, unmeasured DhbF occupancy,
    included MbtH and the unresolved printed DhbB primer discrepancy remain explicit.
  accessed_at: '2026-12-13T16:17:20Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/bacillibactin-biosynthesis.yaml; pages/records/MetaCyc_PWY-5903.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-13T16:17:20Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 89 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/bacillibactin-bacteria-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-13T16:17:20Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Native and experimental identities
  outcome: supported
  summary: The six selected native KH3-4 gene products retain their exact GenPept
    source identities. The separately present MbtH/YbdZ source entry does not establish
    a missing necessity relation or a native stable complex. Source organism and expression
    host remain distinct.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:PWY-5903
- assessment_id: material
  area: graph
  topic: Material roles and intermediate handoffs
  outcome: supported
  summary: Twelve source transformations retain all 52 native material roles. The
    terminal three carrier states count reactive-site events, not three complete DhbF
    polypeptides. The threonyl state is independently supported; the incorrect arginyl
    alias and six-ATP composite are not adopted. Eleven exact intermediate handoffs
    are preserved; full formula balancing of all twelve activities is not claimed.
  evidence_ids:
  - native
  - primary
  target_ids:
  - MetaCyc:PWY-5903
- assessment_id: function
  area: evidence
  topic: Catalyst and preparation scope
  outcome: supported
  summary: The upstream DhbA/C/B roles remain annotation-supported. The downstream
    reconstitution and direct DhbB modification measurement support bounded gene-product
    assignments. Full-length and truncated DhbF preparations, unmeasured DhbF occupancy,
    included MbtH and the unresolved printed DhbB primer discrepancy remain explicit.
  evidence_ids:
  - identity
  - primary
  - native
  target_ids:
  - MetaCyc:PWY-5903
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY-5903
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The three upstream KH3-4 enzyme roles remain annotation-supported, without direct
  individual assays in the selected paper.
- DhbF carrier-site occupancies, fixed native assembly and an isolated MbtH requirement
  are not established.
- The printed DhbB coexpression-primer discrepancy remains unresolved; it does not
  prove use of an incorrect plasmid.
- Native material roles were checked; complete formula balancing of all 12 native
  activities is not claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. All 183 original edge triples
  are preserved. Existing 106 material coefficients, the AsbF dimer count and 23 intermediate
  handoffs were checked. Nine selected Rhea activities have formal balances; a full
  formula-balance claim for twelve native bacillibactin activities is not made. Tagged
  preparations, upstream annotation-only roles, current UniProt consolidation, distinct
  protein starts and the petrobactin product connectivity conflict remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
