# Yeast isoleucine catabolic chemistry and enzyme evidence

- Review: 20261214T001049Z-isoleucine-degradation-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-13T23:27:13Z
- Finished UTC: 2026-12-14T00:10:49Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The60-edge graph has13 independently balanced material roles,12 exact protein mappings and two conditional cytosolic connections. Four decarboxylases have direct extract evidence; two aminotransferase and six aldehyde-reductase assignments retain exact-pair gaps.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base b3ce91bbda4d82d5b8a337231ca402a3ca8549a4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| WikiPathways:WP178 | data/pathways/isoleucine-degradation.yaml | maintained | Isoleucine degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | WikiPathways:WP178 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | WikiPathways:WP178 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | WikiPathways:WP178 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | WikiPathways:WP178 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | WikiPathways:WP178 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | WikiPathways:WP178 | ========== 8291 passed, 3 skipped, 12 warnings in 2488.61s (0:41:28) =========== |
| just lint | passed | True | WikiPathways:WP178 | All checks passed. |
| just render-pages | passed | True | WikiPathways:WP178 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | WikiPathways:WP178 | Fifteen existing mapping locators refreshed and four verified protein mapping pairs added; all unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch103/kgx | passed | True | WikiPathways:WP178 | All 60 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | WikiPathways:WP178 | No whitespace errors. |

## Scientific And Domain Assessments

### Balanced material roles and conditional intermediate supply

graph: supported. Targets: WikiPathways:WP178.

All 13 material roles in this record independently balance elements and charge; its two conditional cytosolic connections do not assert mitochondrial transport.

### Direct catalyst evidence with construct scope

evidence: supported. Targets: WikiPathways:WP178.

Four isoleucine decarboxylases have direct extract evidence. Source strain and assay scope remain explicit; two aminotransferase and six aldehyde-reductase assignments retain exact-pair gaps.

### Native and generated agreement

representation: supported. Targets: WikiPathways:WP178.

The selected page graph retains declared coefficients. KGX endpoints, predicates, descriptions, evidence, references and qualifiers match the native record; the missing separate coefficient column remains a known technical limitation.

## Findings

### aminotransferase: Resolve aminotransferase evidence

major / open / confirmed; issue key: isoleucine-degradation-20261212-aminotransferase.

Mixed branched-amino-acid growth and reverse-direction enzyme assays support BAT catabolism, but inspected experiments do not isolate exact forward isoleucine turnover for each protein. BAT1 mitochondrial transfer remains unresolved.

### aldehyde-reductase: Resolve aldehyde reductase evidence

major / open / confirmed; issue key: isoleucine-degradation-20261212-aldehyde-reductase.

Six curated enzyme links specify NADH-dependent 2-methylbutanal reduction; inspected whole-cell genetics does not isolate all six exact substrate/isozyme/cofactor combinations. ADH3/ADH4 mitochondrial flux is unresolved.

## Recommended Actions And Acceptance Checks

### resolve-aminotransferase

Inspect exact enzyme/substrate/cofactor experiments and construct context; retain source assertions in history and refine unsupported individual assignments without inferring missing transport.

- Find primary evidence for each exact enzyme/material pair.
- Distinguish whole-cell genetics, extract activity and purified assays.
- Verify donor, expression host, tag, reaction direction and compartment scope.

### resolve-aldehyde-reductase

Inspect exact enzyme/substrate/cofactor experiments and construct context; retain source assertions in history and refine unsupported individual assignments without inferring missing transport.

- Find primary evidence for each exact enzyme/material pair.
- Distinguish whole-cell genetics, extract activity and purified assays.
- Verify donor, expression host, tag, reaction direction and compartment scope.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | WikiPathways:WP178; UniProtKB:P47176; UniProtKB:P38891; UniProtKB:P06169; UniProtKB:Q06408; UniProtKB:P26263; UniProtKB:P16467; UniProtKB:P32771; UniProtKB:P38113; UniProtKB:P10127; gomodel:RXN3O-4117; CHEBI:16182; CHEBI:48945; UniProtKB:P00330; UniProtKB:P00331; UniProtKB:P07246; RHEA:10736; RHEA:21108; RHEA:24801; native-chemistry-reading-receipt.json; protein-reading-receipt.json; gpml-reading-receipt.json; gomodel-reading-receipt.json | supports | The exact archived isoleucine model, native chemical/enzymatic assertions and selected UniProt fields were inspected; its material balance was independently checked. Twelve exact protein mappings and two conditional cytosolic connections are retained. |
| primary | https://doi.org/10.1128/AEM.01675-12; https://doi.org/10.1371/journal.pone.0016099; https://doi.org/10.1128/AEM.71.6.3276-3284.2005; https://doi.org/10.1074/jbc.M211914200; PMID-specific reading receipts and primary-reading-reuse.json; original PDFs/XML and separately identified derived publisher text | supports | Single-decarboxylase extract and BAT/ADH genetic studies for the isoleucine route were inspected. Exact isozyme-specific aldehyde reduction is not inferred from broad deletion phenotypes or other substrates. |
| projection | data/pathways/isoleucine-degradation.yaml; pages/records/WikiPathways_WP178.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 60 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/isoleucine-degradation-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Exact source S288C allele equivalence is not established for every non-S288C assay.
- Mitochondrial transport and native isozyme flux remain unresolved.
- Primary-source reading scopes are explicit; uninspected figures and supplements are not counted.
- Isoleucine reduced aldehyde/alcohol source identities omit stereochemistry; quantitative2012 decarboxylase Vmax units are inconsistent.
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
review_id: 20261214T001049Z-isoleucine-degradation-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Yeast isoleucine catabolic chemistry and enzyme evidence
started_at: '2026-12-13T23:27:13Z'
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
summary: The60-edge graph has13 independently balanced material roles,12 exact protein
  mappings and two conditional cytosolic connections. Four decarboxylases have direct
  extract evidence; two aminotransferase and six aldehyde-reductase assignments retain
  exact-pair gaps.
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
  - path: data/pathways/isoleucine-degradation.yaml
    sha256: 7b6e5df81b2e9b957989e27740bd428990b9c727b842c1dd6a24641ba219d725
    role: target
  - path: research/causal_graphs/2026-12-10/hundred-and-third-batch-authority-additions.json
    sha256: a4e05c1af246a698f3ac2a76a86fdd683c8c47a02ca299ebbbeec62bc4bd13f4
    role: context
  - path: research/causal_graphs/2026-12-10/isoleucine-degradation-yeast-sources.json
    sha256: 62bf6f03fb828e477864e6d1cb2056238fb74631787906088743939a4d771ec0
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: WikiPathways:WP178
  path: data/pathways/isoleucine-degradation.yaml
  label: Isoleucine degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/isoleucine-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - WikiPathways:WP178
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8291 passed, 3 skipped, 12 warnings in 2488.61s (0:41:28) ===========
  target_ids:
  - WikiPathways:WP178
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Fifteen existing mapping locators refreshed and four verified protein mapping
    pairs added; all unrelated parsed export rows preserved.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch103/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch103/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 60 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - WikiPathways:WP178
evidence:
- evidence_id: native
  kind: database
  reference: WikiPathways:WP178; UniProtKB:P47176; UniProtKB:P38891; UniProtKB:P06169;
    UniProtKB:Q06408; UniProtKB:P26263; UniProtKB:P16467; UniProtKB:P32771; UniProtKB:P38113;
    UniProtKB:P10127; gomodel:RXN3O-4117; CHEBI:16182; CHEBI:48945; UniProtKB:P00330;
    UniProtKB:P00331; UniProtKB:P07246; RHEA:10736; RHEA:21108; RHEA:24801
  locator: native-chemistry-reading-receipt.json; protein-reading-receipt.json; gpml-reading-receipt.json;
    gomodel-reading-receipt.json
  summary: The exact archived isoleucine model, native chemical/enzymatic assertions
    and selected UniProt fields were inspected; its material balance was independently
    checked. Twelve exact protein mappings and two conditional cytosolic connections
    are retained.
  accessed_at: '2026-12-14T00:10:49Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.01675-12; https://doi.org/10.1371/journal.pone.0016099;
    https://doi.org/10.1128/AEM.71.6.3276-3284.2005; https://doi.org/10.1074/jbc.M211914200
  locator: PMID-specific reading receipts and primary-reading-reuse.json; original
    PDFs/XML and separately identified derived publisher text
  summary: Single-decarboxylase extract and BAT/ADH genetic studies for the isoleucine
    route were inspected. Exact isozyme-specific aldehyde reduction is not inferred
    from broad deletion phenotypes or other substrates.
  accessed_at: '2026-12-14T00:10:49Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/isoleucine-degradation.yaml; pages/records/WikiPathways_WP178.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T00:10:49Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 60 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/isoleucine-degradation-yeast-sources.json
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
  summary: All 13 material roles in this record independently balance elements and
    charge; its two conditional cytosolic connections do not assert mitochondrial
    transport.
  evidence_ids:
  - native
  target_ids:
  - WikiPathways:WP178
- assessment_id: primary-catalysts
  area: evidence
  topic: Direct catalyst evidence with construct scope
  outcome: supported
  summary: Four isoleucine decarboxylases have direct extract evidence. Source strain
    and assay scope remain explicit; two aminotransferase and six aldehyde-reductase
    assignments retain exact-pair gaps.
  evidence_ids:
  - primary
  target_ids:
  - WikiPathways:WP178
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected page graph retains declared coefficients. KGX endpoints, predicates,
    descriptions, evidence, references and qualifiers match the native record; the
    missing separate coefficient column remains a known technical limitation.
  target_ids:
  - WikiPathways:WP178
  evidence_ids:
  - projection
findings:
- finding_id: aminotransferase
  issue_key: isoleucine-degradation-20261212-aminotransferase
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Resolve aminotransferase evidence
  description: Mixed branched-amino-acid growth and reverse-direction enzyme assays
    support BAT catabolism, but inspected experiments do not isolate exact forward
    isoleucine turnover for each protein. BAT1 mitochondrial transfer remains unresolved.
  target_ids:
  - WikiPathways:WP178
  field_paths:
  - mechanistic_edges[causal-review-11]
  - mechanistic_edges[causal-review-12]
  evidence_ids:
  - native
  - primary
  normalization_reason: Exact chemistry and source identity do not establish every
    assigned direct enzyme mechanism.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/isoleucine-degradation.yaml
    role: maintained pathway record
- finding_id: aldehyde-reductase
  issue_key: isoleucine-degradation-20261212-aldehyde-reductase
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Resolve aldehyde reductase evidence
  description: Six curated enzyme links specify NADH-dependent 2-methylbutanal reduction;
    inspected whole-cell genetics does not isolate all six exact substrate/isozyme/cofactor
    combinations. ADH3/ADH4 mitochondrial flux is unresolved.
  target_ids:
  - WikiPathways:WP178
  field_paths:
  - mechanistic_edges[causal-review-8]
  - mechanistic_edges[causal-review-9]
  - mechanistic_edges[causal-review-10]
  - mechanistic_edges[added-P00330-catalysis]
  - mechanistic_edges[added-P00331-catalysis]
  - mechanistic_edges[added-P07246-catalysis]
  evidence_ids:
  - native
  - primary
  normalization_reason: Exact chemistry and source identity do not establish every
    assigned direct enzyme mechanism.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/isoleucine-degradation.yaml
    role: maintained pathway record
actions:
- action_id: resolve-aminotransferase
  description: Inspect exact enzyme/substrate/cofactor experiments and construct context;
    retain source assertions in history and refine unsupported individual assignments
    without inferring missing transport.
  finding_ids:
  - aminotransferase
  target_ids:
  - WikiPathways:WP178
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/isoleucine-degradation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Find primary evidence for each exact enzyme/material pair.
  - Distinguish whole-cell genetics, extract activity and purified assays.
  - Verify donor, expression host, tag, reaction direction and compartment scope.
- action_id: resolve-aldehyde-reductase
  description: Inspect exact enzyme/substrate/cofactor experiments and construct context;
    retain source assertions in history and refine unsupported individual assignments
    without inferring missing transport.
  finding_ids:
  - aldehyde-reductase
  target_ids:
  - WikiPathways:WP178
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/isoleucine-degradation.yaml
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
- Isoleucine reduced aldehyde/alcohol source identities omit stereochemistry; quantitative2012
  decarboxylase Vmax units are inconsistent.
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
