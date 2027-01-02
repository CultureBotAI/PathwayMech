# Yeast ethanol catabolic chemistry and enzyme evidence

- Review: 20261214T001049Z-ethanol-degradation-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-13T23:27:17Z
- Finished UTC: 2026-12-14T00:10:49Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The69-edge graph corrects two diphosphate endpoints and the aldehyde-oxidation proton coefficient across33 material roles. ALD3 gains purified activity evidence; individual ALD2 specificity remains unresolved. One unsupported mitochondrial handoff is removed.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base b3ce91bbda4d82d5b8a337231ca402a3ca8549a4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-4300 | data/pathways/ethanol-degradation.yaml | maintained | ethanol degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-4300 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-4300 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-4300 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-4300 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-4300 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-4300 | ========== 8291 passed, 3 skipped, 12 warnings in 2488.61s (0:41:28) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-4300 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-4300 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-4300 | Fifteen existing mapping locators refreshed and four verified protein mapping pairs added; all unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch103/kgx | passed | True | gomodel:YeastPathways_PWY3O-4300 | All 69 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-4300 | No whitespace errors. |

## Scientific And Domain Assessments

### Balanced material roles and conditional intermediate supply

graph: supported. Targets: gomodel:YeastPathways_PWY3O-4300.

All 33 material roles in this record independently balance elements and charge. Four conditional cytosolic connections remain; an unsupported mitochondrial handoff is removed.

### Direct catalyst evidence with construct scope

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-4300.

Ethanol-route ALD3 has purified activity evidence, and ACS1/ACS2 have isozyme-resolved extract activity. Source strain and assay scope remain explicit; no exact ALD2 specificity is inferred from shared annotation.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-4300.

The selected page graph retains declared coefficients. KGX endpoints, predicates, descriptions, evidence, references and qualifiers match the native record; the missing separate coefficient column remains a known technical limitation.

## Findings

### ald2-specificity: Resolve ald2 specificity evidence

major / open / confirmed; issue key: ethanol-degradation-20261212-ald2-specificity.

The imported ALD2 assignment has generic aldehyde-dehydrogenase and family-level deletion support. The inspected purified acetaldehyde assay is ALD3, not ALD2. Individual ALD2 acetaldehyde turnover and its physiological contribution remain unresolved.

## Recommended Actions And Acceptance Checks

### resolve-ald2-specificity

Inspect exact enzyme/substrate/cofactor experiments and construct context; retain source assertions in history and refine unsupported individual assignments without inferring missing transport.

- Find primary evidence for each exact enzyme/material pair.
- Distinguish whole-cell genetics, extract activity and purified assays.
- Verify donor, expression host, tag, reaction direction and compartment scope.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_PWY3O-4300; UniProtKB:P52910; UniProtKB:P00331; UniProtKB:P10127; UniProtKB:P47771; UniProtKB:P00330; UniProtKB:P07246; UniProtKB:Q01574; UniProtKB:P38113; UniProtKB:P54114; RHEA:23176; RHEA:25290; RHEA:25294; native-chemistry-reading-receipt.json; protein-reading-receipt.json; gpml-reading-receipt.json; gomodel-reading-receipt.json | supports | The exact archived ethanol model, native chemical/enzymatic assertions and selected UniProt fields were inspected; material balance was independently checked. The added aldehyde-oxidation proton and two corrected diphosphate endpoints are explicit curator corrections. |
| primary | https://doi.org/10.1074/jbc.271.46.28953; https://doi.org/10.1002/(SICI)1097-0061(199907)15:10A&lt;829::AID-YEA423&gt;3.0.CO;2-9; https://doi.org/10.1111/j.1567-1364.2011.00760.x; PMID-specific reading receipts and primary-reading-reuse.json; original PDFs/XML and separately identified derived publisher text | supports | ADH deletion physiology, purified ALD3 and isozyme-resolved ACS extracts for ethanol were inspected. Exact assay and reading scopes are retained; individual ALD2 specificity remains unresolved. |
| projection | data/pathways/ethanol-degradation.yaml; pages/records/gomodel_YeastPathways_PWY3O-4300.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 69 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/ethanol-degradation-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Exact source S288C allele equivalence is not established for every non-S288C assay.
- Mitochondrial transport and native isozyme flux remain unresolved.
- Primary-source reading scopes are explicit; uninspected figures and supplements are not counted.
- ALD4/ALD5/ALD6 routes are not an exhaustive part of this record and require separate curation.
- The current KGX export omits the separate native coefficient field. Native YAML and SVG diagrams retain declared coefficients; numeric source assertions remain in exported evidence. A guarded technical correction is prepared but not applied. Export agreement here covers endpoints, predicates, descriptions, evidence, references and qualifiers, not a numeric coefficient column.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Verify46 material roles and19 protein mappings; correct phosphate/proton chemistry, add ALD3 purified activity and isoleucine reductase source links, and remove one unsupported mitochondrial handoff. Preserve unresolved exact enzyme/substrate scope.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T001049Z-ethanol-degradation-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Yeast ethanol catabolic chemistry and enzyme evidence
started_at: '2026-12-13T23:27:17Z'
finished_at: '2026-12-14T00:10:49Z'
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
summary: The69-edge graph corrects two diphosphate endpoints and the aldehyde-oxidation
  proton coefficient across33 material roles. ALD3 gains purified activity evidence;
  individual ALD2 specificity remains unresolved. One unsupported mitochondrial handoff
  is removed.
source:
  git_revision: b3ce91bbda4d82d5b8a337231ca402a3ca8549a4
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 1770d8e79533c12a76ec91dde25c39d4c0f99f5026a096e5e0d7d1e4c93504ba
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 0d358ac1e5569ccbcdb8276c1c58f8e1742558aafc8611d83696186c7c20c250
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: c45701a0915b598520699f180426a808e1ae96ba402e5ba09188c72df131e44f
    role: context
  - path: data/pathways/ethanol-degradation.yaml
    sha256: 1873c2f9d0d4bc8f301cf9ae0f73a57b762208d0dcb233cdadc9d55f4bce6465
    role: target
  - path: research/causal_graphs/2026-12-10/ethanol-degradation-yeast-sources.json
    sha256: 01d494c107e29118775dc63eaa0ed9fd21c84c99d4e0d8d185d461899d8e770d
    role: context
  - path: research/causal_graphs/2026-12-10/hundred-and-third-batch-authority-additions.json
    sha256: a4e05c1af246a698f3ac2a76a86fdd683c8c47a02ca299ebbbeec62bc4bd13f4
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY3O-4300
  path: data/pathways/ethanol-degradation.yaml
  label: ethanol degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ethanol-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-4300
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8291 passed, 3 skipped, 12 warnings in 2488.61s (0:41:28) ===========
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Fifteen existing mapping locators refreshed and four verified protein mapping
    pairs added; all unrelated parsed export rows preserved.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch103/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch103/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 69 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_PWY3O-4300; UniProtKB:P52910; UniProtKB:P00331;
    UniProtKB:P10127; UniProtKB:P47771; UniProtKB:P00330; UniProtKB:P07246; UniProtKB:Q01574;
    UniProtKB:P38113; UniProtKB:P54114; RHEA:23176; RHEA:25290; RHEA:25294
  locator: native-chemistry-reading-receipt.json; protein-reading-receipt.json; gpml-reading-receipt.json;
    gomodel-reading-receipt.json
  summary: The exact archived ethanol model, native chemical/enzymatic assertions
    and selected UniProt fields were inspected; material balance was independently
    checked. The added aldehyde-oxidation proton and two corrected diphosphate endpoints
    are explicit curator corrections.
  accessed_at: '2026-12-14T00:10:49Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: https://doi.org/10.1074/jbc.271.46.28953; https://doi.org/10.1002/(SICI)1097-0061(199907)15:10A<829::AID-YEA423>3.0.CO;2-9;
    https://doi.org/10.1111/j.1567-1364.2011.00760.x
  locator: PMID-specific reading receipts and primary-reading-reuse.json; original
    PDFs/XML and separately identified derived publisher text
  summary: ADH deletion physiology, purified ALD3 and isozyme-resolved ACS extracts
    for ethanol were inspected. Exact assay and reading scopes are retained; individual
    ALD2 specificity remains unresolved.
  accessed_at: '2026-12-14T00:10:49Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/ethanol-degradation.yaml; pages/records/gomodel_YeastPathways_PWY3O-4300.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T00:10:49Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 69 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/ethanol-degradation-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-14T00:10:49Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: chemistry
  area: graph
  topic: Balanced material roles and conditional intermediate supply
  outcome: supported
  summary: All 33 material roles in this record independently balance elements and
    charge. Four conditional cytosolic connections remain; an unsupported mitochondrial
    handoff is removed.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
- assessment_id: primary-catalysts
  area: evidence
  topic: Direct catalyst evidence with construct scope
  outcome: supported
  summary: Ethanol-route ALD3 has purified activity evidence, and ACS1/ACS2 have isozyme-resolved
    extract activity. Source strain and assay scope remain explicit; no exact ALD2
    specificity is inferred from shared annotation.
  evidence_ids:
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected page graph retains declared coefficients. KGX endpoints, predicates,
    descriptions, evidence, references and qualifiers match the native record; the
    missing separate coefficient column remains a known technical limitation.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
  evidence_ids:
  - projection
findings:
- finding_id: ald2-specificity
  issue_key: ethanol-degradation-20261212-ald2-specificity
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Resolve ald2 specificity evidence
  description: The imported ALD2 assignment has generic aldehyde-dehydrogenase and
    family-level deletion support. The inspected purified acetaldehyde assay is ALD3,
    not ALD2. Individual ALD2 acetaldehyde turnover and its physiological contribution
    remain unresolved.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
  field_paths:
  - mechanistic_edges[edge-044]
  evidence_ids:
  - native
  - primary
  normalization_reason: Exact chemistry and source identity do not establish every
    assigned direct enzyme mechanism.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ethanol-degradation.yaml
    role: maintained pathway record
actions:
- action_id: resolve-ald2-specificity
  description: Inspect exact enzyme/substrate/cofactor experiments and construct context;
    retain source assertions in history and refine unsupported individual assignments
    without inferring missing transport.
  finding_ids:
  - ald2-specificity
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ethanol-degradation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Find primary evidence for each exact enzyme/material pair.
  - Distinguish whole-cell genetics, extract activity and purified assays.
  - Verify donor, expression host, tag, reaction direction and compartment scope.
limitations:
- Agent self-review, not independent or human approval.
- Exact source S288C allele equivalence is not established for every non-S288C assay.
- Mitochondrial transport and native isozyme flux remain unresolved.
- Primary-source reading scopes are explicit; uninspected figures and supplements
  are not counted.
- ALD4/ALD5/ALD6 routes are not an exhaustive part of this record and require separate
  curation.
- The current KGX export omits the separate native coefficient field. Native YAML
  and SVG diagrams retain declared coefficients; numeric source assertions remain
  in exported evidence. A guarded technical correction is prepared but not applied.
  Export agreement here covers endpoints, predicates, descriptions, evidence, references
  and qualifiers, not a numeric coefficient column.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Verify46 material roles
  and19 protein mappings; correct phosphate/proton chemistry, add ALD3 purified activity
  and isoleucine reductase source links, and remove one unsupported mitochondrial
  handoff. Preserve unresolved exact enzyme/substrate scope.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
native_verdict: evidence_limited
```
