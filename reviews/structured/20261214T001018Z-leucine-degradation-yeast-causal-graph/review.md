# Yeast leucine Ehrlich chemistry and enzyme evidence scope

- Review: 20261214T001018Z-leucine-degradation-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-13T23:26:59Z
- Finished UTC: 2026-12-14T00:10:18Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 107-edge graph verifies 42 balanced material roles, 5 cytosolic shared-intermediate dependencies and four alternative decarboxylase gene products. Host/donor and deletion-genetic scope is explicit. Six exact isozyme-specific aldehyde-reduction assignments retain unresolved biochemical and compartmental evidence.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base b3ce91bbda4d82d5b8a337231ca402a3ca8549a4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-4112 | data/pathways/leucine-degradation.yaml | maintained | leucine degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-4112 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-4112 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-4112 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-4112 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-4112 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-4112 | ========== 8291 passed, 3 skipped, 12 warnings in 2488.61s (0:41:28) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-4112 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-4112 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-4112 | Twenty existing mapping locators refreshed and four verified protein mapping pairs added; all unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch101/kgx | passed | True | gomodel:YeastPathways_PWY3O-4112 | All 107 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-4112 | No whitespace errors. |

## Scientific And Domain Assessments

### Reaction chemistry and intermediate transfer

graph: supported. Targets: gomodel:YeastPathways_PWY3O-4112.

All material coefficients and orientations balance. Direct cross-compartment connections without a transport mechanism are omitted; remaining chemical dependencies are conditional on enzyme evidence.

### Decarboxylase and transaminase scope

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-4112.

S288C PDC donors, CEN.PK ARO10 donor, CEN.PK expression host and CLA1-2 BAT genetic backgrounds are explicitly distinguished.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-4112.

The selected page graph retains declared coefficients. KGX endpoints, predicates, descriptions, evidence, references and qualifiers match the native record; the missing separate coefficient column remains a known technical limitation.

## Findings

### isozyme-aldehyde-reduction: Exact aldehyde-reducing isozyme activities remain unresolved

major / open / confirmed; issue key: leucine-20261212-isozyme-aldehyde-reduction.

Whole-cell deletion genetics supports alcohol formation, but the selected evidence does not resolve all six purified isozyme/substrate/cofactor combinations or their compartmental flux. UniProt substrate exclusions and an ADH1 mutagenesis citation require exact assay reconciliation. Selected primary text reports no detectable wild-type ScADH I oxidation of 3-methyl-1-butanol under the tested conditions; engineered-mutant activity cannot establish the wild-type assignment, and the reverse reduction direction remains untested in that selected evidence.

## Recommended Actions And Acceptance Checks

### resolve-aldehyde-reduction

Inspect isozyme-specific aldehyde-reduction experiments, preparations and NADH/NADPH specificity; reconcile the ADH4 substrate exclusion and ADH1 mutagenesis citation. Refine the six assignments to the support available while preserving source history.

- Distinguish whole-cell genetic support from direct enzyme assays.
- Verify each assigned substrate, cofactor, construct and compartment.
- Do not infer mitochondrial transport from chemical matching.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_PWY3O-4112; UniProtKB:P00330; UniProtKB:Q06408; UniProtKB:P47176; UniProtKB:P32771; UniProtKB:P38891; UniProtKB:P07246; UniProtKB:P10127; UniProtKB:P38113; UniProtKB:P00331; UniProtKB:P06169; UniProtKB:P26263; UniProtKB:P16467; RHEA:18321; RHEA:54360; RHEA:18529; protein-reading-receipt.json; native-chemistry-reading-receipt.json; gomodel-replay.json; rhea-replay.json | supports | The selected target source model, complete selected UniProt scientific fields, applicable Rhea families and independent ChEBI elemental/charge balances were inspected. Computational evidence and annotation conflicts remain explicit for this record. |
| primary | https://doi.org/10.1128/AEM.01675-12; https://doi.org/10.1128/AEM.71.6.3276-3284.2005; https://doi.org/10.1371/journal.pone.0016099; https://doi.org/10.1074/jbc.M211914200; Four PMID-specific reading receipts; selected original PDFs, EuropePMC full-text XML and truthful derived JBC web retrieval | supports | Controlled decarboxylase expression, exact ARO10 donor context, BAT genetic specialization and ADH deletion phenotypes inspected. Growth, reverse-direction enzyme assays and purified or cell-extract substrate assays are not conflated. |
| adh-primary-followup | https://doi.org/10.1016/S0021-9258(18)53028-3; https://doi.org/10.1016/0167-4781(88)90072-3; adh-isozyme-primary-followup/8463307-selected-reading.txt; two original Europe PMC core responses and per-source registration receipts | supports | Selected web-indexed 1993 methods and substrate-specificity text distinguish wild-type ScADH I from engineered variants and alcohol oxidation from Ehrlich aldehyde reduction. Original table pixels remain unavailable. The 1988 ADH4 study was inspected only at abstract scope. |
| projection | data/pathways/leucine-degradation.yaml; pages/records/gomodel_YeastPathways_PWY3O-4112.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 107 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/leucine-degradation-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The six ADH1-5/SFA1 assignments are supported by whole-cell genetics and computational annotations, not resolved purified assays of every exact substrate/cofactor pair.
- Valine-specific ADH outcomes are described collectively in the 2003 text rather than independently tabulated.
- Mitochondrial Bat1/Adh3/Adh4 contributions and intermediate transport remain unresolved.
- ARO10 experimental evidence transfers at the gene-product level; exact CEN.PK/S288C allele equivalence is not established.
- 2012 Figure4 strain-label and Table5 Vmax-unit inconsistencies are not imported.
- Declared reading scopes exclude the 2011 figure pixels, supplements and unselected 2005 sections. The JBC source is a derived text retrieval, not original PDF bytes.
- The additional 1993 reading is derived web-indexed text with selected methods and substrate-specificity scope; original PDF/table pixels and exact S288C allele equivalence were not verified. The 1988 ADH4 substrate table remains uninspected.
- The current KGX export omits the separate native coefficient field. Native YAML and SVG diagrams retain declared coefficients; numeric source assertions remain in exported evidence. A guarded technical correction is prepared but not applied. Export agreement here covers endpoints, predicates, descriptions, evidence, references and qualifiers, not a numeric coefficient column.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Verify 92 material roles and 24 protein mappings, add four alternative decarboxylase assignments, connect the cytosolic route and remove nine unsupported direct mitochondrial handoffs. Preserve whole-cell ADH evidence limits and exact experimental donor/host context.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T001018Z-leucine-degradation-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Yeast leucine Ehrlich chemistry and enzyme evidence scope
started_at: '2026-12-13T23:26:59Z'
finished_at: '2026-12-14T00:10:18Z'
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
summary: The 107-edge graph verifies 42 balanced material roles, 5 cytosolic shared-intermediate
  dependencies and four alternative decarboxylase gene products. Host/donor and deletion-genetic
  scope is explicit. Six exact isozyme-specific aldehyde-reduction assignments retain
  unresolved biochemical and compartmental evidence.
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
  - path: data/pathways/leucine-degradation.yaml
    sha256: 73178180c34ea06d53904e97535ac69af79307974fbaa54f4d355597788594ff
    role: target
  - path: research/causal_graphs/2026-12-10/hundred-and-first-batch-authority-additions.json
    sha256: 0ce5620a573177a9a8442a2f6bb87fc3f7bb4d608f7dcfbb93ccb0baadce15a0
    role: context
  - path: research/causal_graphs/2026-12-10/leucine-degradation-yeast-sources.json
    sha256: 72eb8ae378efdcb6d6bb3464ffdde8cd141061d4160566040ec3c65a85a68189
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY3O-4112
  path: data/pathways/leucine-degradation.yaml
  label: leucine degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/leucine-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-4112
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8291 passed, 3 skipped, 12 warnings in 2488.61s (0:41:28) ===========
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Twenty existing mapping locators refreshed and four verified protein mapping
    pairs added; all unrelated parsed export rows preserved.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch101/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch101/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 107 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_PWY3O-4112; UniProtKB:P00330; UniProtKB:Q06408;
    UniProtKB:P47176; UniProtKB:P32771; UniProtKB:P38891; UniProtKB:P07246; UniProtKB:P10127;
    UniProtKB:P38113; UniProtKB:P00331; UniProtKB:P06169; UniProtKB:P26263; UniProtKB:P16467;
    RHEA:18321; RHEA:54360; RHEA:18529
  locator: protein-reading-receipt.json; native-chemistry-reading-receipt.json; gomodel-replay.json;
    rhea-replay.json
  summary: The selected target source model, complete selected UniProt scientific
    fields, applicable Rhea families and independent ChEBI elemental/charge balances
    were inspected. Computational evidence and annotation conflicts remain explicit
    for this record.
  accessed_at: '2026-12-14T00:10:18Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: https://doi.org/10.1128/AEM.01675-12; https://doi.org/10.1128/AEM.71.6.3276-3284.2005;
    https://doi.org/10.1371/journal.pone.0016099; https://doi.org/10.1074/jbc.M211914200
  locator: Four PMID-specific reading receipts; selected original PDFs, EuropePMC
    full-text XML and truthful derived JBC web retrieval
  summary: Controlled decarboxylase expression, exact ARO10 donor context, BAT genetic
    specialization and ADH deletion phenotypes inspected. Growth, reverse-direction
    enzyme assays and purified or cell-extract substrate assays are not conflated.
  accessed_at: '2026-12-14T00:10:18Z'
  support: supports
- evidence_id: adh-primary-followup
  kind: primary_source
  reference: https://doi.org/10.1016/S0021-9258(18)53028-3; https://doi.org/10.1016/0167-4781(88)90072-3
  locator: adh-isozyme-primary-followup/8463307-selected-reading.txt; two original
    Europe PMC core responses and per-source registration receipts
  summary: Selected web-indexed 1993 methods and substrate-specificity text distinguish
    wild-type ScADH I from engineered variants and alcohol oxidation from Ehrlich
    aldehyde reduction. Original table pixels remain unavailable. The 1988 ADH4 study
    was inspected only at abstract scope.
  accessed_at: '2026-12-14T00:10:18Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/leucine-degradation.yaml; pages/records/gomodel_YeastPathways_PWY3O-4112.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T00:10:18Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 107 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/leucine-degradation-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-14T00:10:18Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: chemistry
  area: graph
  topic: Reaction chemistry and intermediate transfer
  outcome: supported
  summary: All material coefficients and orientations balance. Direct cross-compartment
    connections without a transport mechanism are omitted; remaining chemical dependencies
    are conditional on enzyme evidence.
  evidence_ids:
  - native
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
- assessment_id: constructs
  area: evidence
  topic: Decarboxylase and transaminase scope
  outcome: supported
  summary: S288C PDC donors, CEN.PK ARO10 donor, CEN.PK expression host and CLA1-2
    BAT genetic backgrounds are explicitly distinguished.
  evidence_ids:
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected page graph retains declared coefficients. KGX endpoints, predicates,
    descriptions, evidence, references and qualifiers match the native record; the
    missing separate coefficient column remains a known technical limitation.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
  evidence_ids:
  - projection
findings:
- finding_id: isozyme-aldehyde-reduction
  issue_key: leucine-20261212-isozyme-aldehyde-reduction
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Exact aldehyde-reducing isozyme activities remain unresolved
  description: Whole-cell deletion genetics supports alcohol formation, but the selected
    evidence does not resolve all six purified isozyme/substrate/cofactor combinations
    or their compartmental flux. UniProt substrate exclusions and an ADH1 mutagenesis
    citation require exact assay reconciliation. Selected primary text reports no
    detectable wild-type ScADH I oxidation of 3-methyl-1-butanol under the tested
    conditions; engineered-mutant activity cannot establish the wild-type assignment,
    and the reverse reduction direction remains untested in that selected evidence.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
  field_paths:
  - mechanistic_edges[edge-005]
  - mechanistic_edges[edge-036]
  - mechanistic_edges[edge-045]
  - mechanistic_edges[edge-054]
  - mechanistic_edges[edge-056]
  - mechanistic_edges[edge-061]
  evidence_ids:
  - native
  - primary
  - adh-primary-followup
  normalization_reason: A balanced reaction and whole-cell genetic phenotype do not
    establish every assigned direct enzyme mechanism.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/leucine-degradation.yaml
    role: maintained pathway record
actions:
- action_id: resolve-aldehyde-reduction
  description: Inspect isozyme-specific aldehyde-reduction experiments, preparations
    and NADH/NADPH specificity; reconcile the ADH4 substrate exclusion and ADH1 mutagenesis
    citation. Refine the six assignments to the support available while preserving
    source history.
  finding_ids:
  - isozyme-aldehyde-reduction
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/leucine-degradation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Distinguish whole-cell genetic support from direct enzyme assays.
  - Verify each assigned substrate, cofactor, construct and compartment.
  - Do not infer mitochondrial transport from chemical matching.
limitations:
- Agent self-review, not independent or human approval.
- The six ADH1-5/SFA1 assignments are supported by whole-cell genetics and computational
  annotations, not resolved purified assays of every exact substrate/cofactor pair.
- Valine-specific ADH outcomes are described collectively in the 2003 text rather
  than independently tabulated.
- Mitochondrial Bat1/Adh3/Adh4 contributions and intermediate transport remain unresolved.
- ARO10 experimental evidence transfers at the gene-product level; exact CEN.PK/S288C
  allele equivalence is not established.
- 2012 Figure4 strain-label and Table5 Vmax-unit inconsistencies are not imported.
- Declared reading scopes exclude the 2011 figure pixels, supplements and unselected
  2005 sections. The JBC source is a derived text retrieval, not original PDF bytes.
- The additional 1993 reading is derived web-indexed text with selected methods and
  substrate-specificity scope; original PDF/table pixels and exact S288C allele equivalence
  were not verified. The 1988 ADH4 substrate table remains uninspected.
- The current KGX export omits the separate native coefficient field. Native YAML
  and SVG diagrams retain declared coefficients; numeric source assertions remain
  in exported evidence. A guarded technical correction is prepared but not applied.
  Export agreement here covers endpoints, predicates, descriptions, evidence, references
  and qualifiers, not a numeric coefficient column.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Verify 92 material roles
  and 24 protein mappings, add four alternative decarboxylase assignments, connect
  the cytosolic route and remove nine unsupported direct mitochondrial handoffs. Preserve
  whole-cell ADH evidence limits and exact experimental donor/host context.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
native_verdict: evidence_limited
```
