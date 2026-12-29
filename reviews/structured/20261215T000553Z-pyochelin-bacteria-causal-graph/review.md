# Scientific self-review of pyochelin biosynthetic process

- Review: 20261215T000553Z-pyochelin-bacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T23:17:11Z
- Finished UTC: 2026-12-15T00:05:53Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 91-edge microbial graph has verified source bindings and qualified causal context. The complete selected eleven-object thiotemplate assembly route is represented with source-specific carrier and construct boundaries. Exact engineered sequence identity, whole-protein balance and universal product stereoselectivity remain outside the supported claims.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 883c9f39848def85955b6fd1e14c25b887eb9e61.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| GO:0042864 | data/pathways/pyochelin-biosynthesis.yaml | maintained | pyochelin biosynthetic process |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | GO:0042864 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | GO:0042864 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | GO:0042864 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | GO:0042864 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | GO:0042864 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | GO:0042864 | ========== 8344 passed, 3 skipped, 22 warnings in 2482.26s (0:41:22) =========== |
| just lint | passed | True | GO:0042864 | All checks passed. |
| just render-pages | passed | True | GO:0042864 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | GO:0042864 | All four exact source mappings and all other parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch129/kgx | passed | True | GO:0042864 | All 91 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | GO:0042864 | No whitespace errors. |

## Scientific And Domain Assessments

### Exact source and protein scope

identity: supported. Targets: GO:0042864.

All 67 references bind retained source files with explicit original or derived representation. Existing taxa and source mappings remain unchanged; 149 original edge endpoints across the pair are preserved.

### Material roles and molecular state

graph: supported. Targets: GO:0042864.

All 54 material coefficients and 11 shared-intermediate handoffs match inspected native reaction objects. Thirteen exact small-molecule mappings match ChEBI formula, charge and InChI; two adenylation equations balance. Carrier sites are not whole-protein counts.

### Experimental causal scope

evidence: supported. Targets: GO:0042864.

Complete scientific text of the 2022 PchE, 2018 PchF, 2016 PchG and 2001 reconstitution studies separates tagged proteins, SrfD-assisted release, free analogues and gene-product assignments. Exact historical ENA sequence and selected supplementary pages resolve identity limits without inferring temporal order or mutant sequence identity.

### Mechanistic coverage

completeness: supported. Targets: GO:0042864.

The complete selected eleven-object thiotemplate assembly route is represented with source-specific carrier and construct boundaries. Exact engineered sequence identity, whole-protein balance and universal product stereoselectivity remain outside the supported claims.

### Native and generated agreement

representation: supported. Targets: GO:0042864.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Selected MetaCyc or PathBank originals and exact UniProt and taxonomy objects; private-source-bindings.json; source-reading receipts; source manifest | supports | All 67 references bind retained source files with explicit original or derived representation. Existing taxa and source mappings remain unchanged; 149 original edge endpoints across the pair are preserved. |
| chemistry | Inspected native reaction roles, Rhea 142 and ChEBI 255 identities; pyochelin-role-replay.json; current-rhea-chemical-balances.json; chemical-and-identity-reading-receipt.json | supports | All 54 material coefficients and 11 shared-intermediate handoffs match inspected native reaction objects. Thirteen exact small-molecule mappings match ChEBI formula, charge and InChI; two adenylation equations balance. Carrier sites are not whole-protein counts. |
| primary | Claim-specific primary full texts and separately identified indexed abstracts; completed-source-reading-receipt.json; retained-primary-reading-receipt.json; cambridge-supplement-reading-receipt.json; jats-bioc-reading-replay.json | supports | Complete scientific text of the 2022 PchE, 2018 PchF, 2016 PchG and 2001 reconstitution studies separates tagged proteins, SrfD-assisted release, free analogues and gene-product assignments. Exact historical ENA sequence and selected supplementary pages resolve identity limits without inferring temporal order or mutant sequence identity. |
| boundaries | Qualified native graph and remaining limits; Native descriptions, edge qualifiers and source versions | supports | The complete selected eleven-object thiotemplate assembly route is represented with source-specific carrier and construct boundaries. Exact engineered sequence identity, whole-protein balance and universal product stereoselectivity remain outside the supported claims. |
| projection | data/pathways/pyochelin-biosynthesis.yaml; pages/records/GO_0042864.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 91 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/pyochelin-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- PchF historical and current sequences differ at six positions within residues 799-805; exact engineered full-length construct correspondence is unresolved and is not asserted.
- Carrier-bound species denote reactive-domain states and lack complete molecular formulas; no whole-protein atom balance or enzyme-assembly stoichiometry is claimed.
- Pyochelin I is the selected native product projection within interconverting I/II products, not exclusive enzymatic I formation.
- Several older studies are indexed-abstract evidence only. Main pyochelin figure pixels and unselected supplementary figures were not inspected.
- Free-analogue methylation and reduction assays do not establish native carrier-substrate kinetic constants; cryo-EM conformations do not establish temporal order.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Verify 54 pyochelin material roles and 11 handoffs, qualify engineered proteins and carrier states, resolve the SpeD processed-pair count, add the independent Gss amidase branch with assay-scoped peroxide inhibition, and retain the unresolved MTR transport mechanism.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T000553Z-pyochelin-bacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of pyochelin biosynthetic process
started_at: '2026-12-14T23:17:11Z'
finished_at: '2026-12-15T00:05:53Z'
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
summary: The 91-edge microbial graph has verified source bindings and qualified causal
  context. The complete selected eleven-object thiotemplate assembly route is represented
  with source-specific carrier and construct boundaries. Exact engineered sequence
  identity, whole-protein balance and universal product stereoselectivity remain outside
  the supported claims.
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
  - path: data/pathways/pyochelin-biosynthesis.yaml
    sha256: 06d77a15756e2443b9e522ffae9090db8ac36ebc5680f6fc74f6229fcb8bf031
    role: target
  - path: research/causal_graphs/2026-12-10/hundred-and-twenty-ninth-batch-authority-additions.json
    sha256: d0231376c79498763a97a66b89fbc6d9524565a8b96b05c68f9a303ac49b95fb
    role: context
  - path: research/causal_graphs/2026-12-10/pyochelin-bacteria-sources.json
    sha256: 8572eef989f6daca9c4273c9af014762c53b303efe5841286214b336630a1edb
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 3eef4b6b8ed55f6ed6f021abb4328084d1cc45a408f9d9f9badb2314151668ff
    role: context
targets:
- target_id: GO:0042864
  path: data/pathways/pyochelin-biosynthesis.yaml
  label: pyochelin biosynthetic process
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/pyochelin-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - GO:0042864
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0042864
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0042864
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0042864
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0042864
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0042864
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8344 passed, 3 skipped, 22 warnings in 2482.26s (0:41:22) ===========
  target_ids:
  - GO:0042864
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - GO:0042864
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - GO:0042864
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All four exact source mappings and all other parsed export rows preserved.
  target_ids:
  - GO:0042864
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch129/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch129/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 91 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - GO:0042864
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - GO:0042864
evidence:
- evidence_id: native
  kind: database
  reference: Selected MetaCyc or PathBank originals and exact UniProt and taxonomy
    objects
  locator: private-source-bindings.json; source-reading receipts; source manifest
  summary: All 67 references bind retained source files with explicit original or
    derived representation. Existing taxa and source mappings remain unchanged; 149
    original edge endpoints across the pair are preserved.
  accessed_at: '2026-12-15T00:05:53Z'
  support: supports
- evidence_id: chemistry
  kind: record_content
  reference: Inspected native reaction roles, Rhea 142 and ChEBI 255 identities
  locator: pyochelin-role-replay.json; current-rhea-chemical-balances.json; chemical-and-identity-reading-receipt.json
  summary: All 54 material coefficients and 11 shared-intermediate handoffs match
    inspected native reaction objects. Thirteen exact small-molecule mappings match
    ChEBI formula, charge and InChI; two adenylation equations balance. Carrier sites
    are not whole-protein counts.
  accessed_at: '2026-12-15T00:05:53Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: Claim-specific primary full texts and separately identified indexed abstracts
  locator: completed-source-reading-receipt.json; retained-primary-reading-receipt.json;
    cambridge-supplement-reading-receipt.json; jats-bioc-reading-replay.json
  summary: Complete scientific text of the 2022 PchE, 2018 PchF, 2016 PchG and 2001
    reconstitution studies separates tagged proteins, SrfD-assisted release, free
    analogues and gene-product assignments. Exact historical ENA sequence and selected
    supplementary pages resolve identity limits without inferring temporal order or
    mutant sequence identity.
  accessed_at: '2026-12-15T00:05:53Z'
  support: supports
- evidence_id: boundaries
  kind: record_content
  reference: Qualified native graph and remaining limits
  locator: Native descriptions, edge qualifiers and source versions
  summary: The complete selected eleven-object thiotemplate assembly route is represented
    with source-specific carrier and construct boundaries. Exact engineered sequence
    identity, whole-protein balance and universal product stereoselectivity remain
    outside the supported claims.
  accessed_at: '2026-12-15T00:05:53Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/pyochelin-biosynthesis.yaml; pages/records/GO_0042864.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-15T00:05:53Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 91 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/pyochelin-bacteria-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-15T00:05:53Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Exact source and protein scope
  outcome: supported
  summary: All 67 references bind retained source files with explicit original or
    derived representation. Existing taxa and source mappings remain unchanged; 149
    original edge endpoints across the pair are preserved.
  evidence_ids:
  - native
  target_ids:
  - GO:0042864
- assessment_id: chemistry
  area: graph
  topic: Material roles and molecular state
  outcome: supported
  summary: All 54 material coefficients and 11 shared-intermediate handoffs match
    inspected native reaction objects. Thirteen exact small-molecule mappings match
    ChEBI formula, charge and InChI; two adenylation equations balance. Carrier sites
    are not whole-protein counts.
  evidence_ids:
  - native
  - chemistry
  target_ids:
  - GO:0042864
- assessment_id: causality
  area: evidence
  topic: Experimental causal scope
  outcome: supported
  summary: Complete scientific text of the 2022 PchE, 2018 PchF, 2016 PchG and 2001
    reconstitution studies separates tagged proteins, SrfD-assisted release, free
    analogues and gene-product assignments. Exact historical ENA sequence and selected
    supplementary pages resolve identity limits without inferring temporal order or
    mutant sequence identity.
  evidence_ids:
  - primary
  - native
  target_ids:
  - GO:0042864
- assessment_id: coverage
  area: completeness
  topic: Mechanistic coverage
  outcome: supported
  summary: The complete selected eleven-object thiotemplate assembly route is represented
    with source-specific carrier and construct boundaries. Exact engineered sequence
    identity, whole-protein balance and universal product stereoselectivity remain
    outside the supported claims.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - GO:0042864
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - GO:0042864
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- PchF historical and current sequences differ at six positions within residues 799-805;
  exact engineered full-length construct correspondence is unresolved and is not asserted.
- Carrier-bound species denote reactive-domain states and lack complete molecular
  formulas; no whole-protein atom balance or enzyme-assembly stoichiometry is claimed.
- Pyochelin I is the selected native product projection within interconverting I/II
  products, not exclusive enzymatic I formation.
- Several older studies are indexed-abstract evidence only. Main pyochelin figure
  pixels and unselected supplementary figures were not inspected.
- Free-analogue methylation and reduction assays do not establish native carrier-substrate
  kinetic constants; cryo-EM conformations do not establish temporal order.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Verify 54 pyochelin material
  roles and 11 handoffs, qualify engineered proteins and carrier states, resolve the
  SpeD processed-pair count, add the independent Gss amidase branch with assay-scoped
  peroxide inhibition, and retain the unresolved MTR transport mechanism.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
