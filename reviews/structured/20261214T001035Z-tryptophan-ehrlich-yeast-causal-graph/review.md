# Yeast tryptophan Ehrlich chemistry and enzyme evidence scope

- Review: 20261214T001035Z-tryptophan-ehrlich-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-13T23:27:10Z
- Finished UTC: 2026-12-14T00:10:35Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 145-edge graph verifies 54 material roles and 24 conditional cytosolic dependencies. Recombinant Aro10 evidence has explicit construct scope. Two aminotransferase, three PDC and 6 aldehyde-reductase assignments remain evidence-limited.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base b3ce91bbda4d82d5b8a337231ca402a3ca8549a4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-214 | data/pathways/tryptophan-degradation.yaml | maintained | tryptophan degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-214 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-214 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-214 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-214 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-214 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-214 | ========== 8291 passed, 3 skipped, 12 warnings in 2488.61s (0:41:28) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-214 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-214 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-214 | Twenty-two existing mapping locators refreshed and one verified protein mapping pair added; all unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch102/kgx | passed | True | gomodel:YeastPathways_PWY3O-214 | All 145 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-214 | No whitespace errors. |

## Scientific And Domain Assessments

### Material roles and intermediate supply

graph: supported. Targets: gomodel:YeastPathways_PWY3O-214.

The 54 material roles in this record have unit coefficients and exact directional sources. Conditional cytosolic dependencies avoid unsupported mitochondrial transfer.

### Recombinant Aro10 substrate capability

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-214.

Purified C-terminal6His Aro10 supports the selected aromatic ketoacid with explicit unspecified yeast donor, bacterial expression host, N-terminal processing and assay scope.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-214.

The selected page graph retains declared coefficients. KGX endpoints, predicates, descriptions, evidence, references and qualifiers match the native record; the missing separate coefficient column remains a known technical limitation.

## Findings

### aminotransferase: Resolve aminotransferase substrate-specific support

major / open / confirmed; issue key: tryptophan-20261212-aminotransferase.

Aro8/Aro9 source annotations and exact balanced reactions remain incompletely tied to inspected pair-specific primary assays. Aro9 functional text and generic 2-oxoglutarate annotation conflict; the imported acceptor is preserved.

### pdc-decarboxylase: Resolve pdc decarboxylase substrate-specific support

major / open / confirmed; issue key: tryptophan-20261212-pdc-decarboxylase.

Whole-cell PDC-family/ARO10 redundancy is supported, but TableIII does not isolate PDC1/PDC5/PDC6 individually and does not prove every purified indolepyruvate-decaboxylating isozyme assignment.

### aldehyde-reductase: Resolve aldehyde reductase substrate-specific support

major / open / confirmed; issue key: tryptophan-20261212-aldehyde-reductase.

General whole-cell ADH redundancy and the imported pathway do not resolve all six exact indolacetaldehyde/isozyme/cofactor combinations; TableIV tests leucine, and other amino-acid results are described collectively.

## Recommended Actions And Acceptance Checks

### resolve-aminotransferase

Inspect exact enzyme/substrate/cofactor experiments and donor/host constructs; reconcile source conflicts and refine the listed assignments to their support. Preserve original source assertions in history and do not infer missing transport.

- Identify primary evidence for each exact enzyme and material pair.
- Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
- Verify direction, cofactor, construct and compartmental scope.

### resolve-pdc-decarboxylase

Inspect exact enzyme/substrate/cofactor experiments and donor/host constructs; reconcile source conflicts and refine the listed assignments to their support. Preserve original source assertions in history and do not infer missing transport.

- Identify primary evidence for each exact enzyme and material pair.
- Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
- Verify direction, cofactor, construct and compartmental scope.

### resolve-aldehyde-reductase

Inspect exact enzyme/substrate/cofactor experiments and donor/host constructs; reconcile source conflicts and refine the listed assignments to their support. Preserve original source assertions in history and do not infer missing transport.

- Identify primary evidence for each exact enzyme and material pair.
- Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
- Verify direction, cofactor, construct and compartmental scope.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_PWY3O-214; UniProtKB:P07246; UniProtKB:P10127; UniProtKB:P00331; UniProtKB:P38113; UniProtKB:P00330; UniProtKB:P16467; UniProtKB:P38840; UniProtKB:P32771; UniProtKB:Q06408; UniProtKB:P26263; UniProtKB:P06169; UniProtKB:P53090; RHEA:14093; RHEA:13741; RHEA:18017; RHEA:14873; protein-reading-receipt.json; gomodel-reading-receipt.json; native-chemistry-reading-receipt.json; rhea-replay.json; yeastcyc-replay.json | supports | The selected target source model, selected UniProt scientific fields, applicable chemical reaction families and independent ChEBI balances were inspected. Computational assertions and annotation conflicts remain explicit for this record. |
| primary | https://doi.org/10.1111/j.1742-4658.2011.08103.x; https://doi.org/10.1002/pro.2315; https://doi.org/10.1074/jbc.M211914200; PMID-specific reading receipts; original Wiley PDF and PMC HTML; derived JBC retrieval where used | supports | Purified recombinant Aro10 aromatic substrate profile and Aro8 PLP structure inspected. Tryptophan whole-cell genetics is distinguished from isozyme-isolated assays. |
| projection | data/pathways/tryptophan-degradation.yaml; pages/records/gomodel_YeastPathways_PWY3O-214.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 145 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/tryptophan-ehrlich-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Exact S288C allele equivalence to the commercial Aro10 DNA donor is not established.
- Mitochondrial Adh3/Adh4 flux and transport are unresolved; Sfa1 has both cytoplasmic and mitochondrial annotations.
- Aro9 functional text conflicts with its generic reaction annotation; no acceptor substitution is inferred.
- Primary reading is limited to the scopes in the receipts; the1958 tyrosol paper remains unavailable.
- JBC evidence is derived text, not original PDF bytes; supplements and unselected original Aro10 pages remain unread.
- The current KGX export omits the separate native coefficient field. Native YAML and SVG diagrams retain declared coefficients; numeric source assertions remain in exported evidence. A guarded technical correction is prepared but not applied. Export agreement here covers endpoints, predicates, descriptions, evidence, references and qualifiers, not a numeric coefficient column.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Verify 99 material roles and 23 protein mappings, add Aro10 to tyrosine degradation, connect the tryptophan cytosolic route and remove six unsupported mitochondrial handoffs. Preserve unresolved isozyme assignments and exact recombinant Aro10 construct scope.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T001035Z-tryptophan-ehrlich-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Yeast tryptophan Ehrlich chemistry and enzyme evidence scope
started_at: '2026-12-13T23:27:10Z'
finished_at: '2026-12-14T00:10:35Z'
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
summary: The 145-edge graph verifies 54 material roles and 24 conditional cytosolic
  dependencies. Recombinant Aro10 evidence has explicit construct scope. Two aminotransferase,
  three PDC and 6 aldehyde-reductase assignments remain evidence-limited.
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
  - path: data/pathways/tryptophan-degradation.yaml
    sha256: 05e81e71118ab75eda06925b6e0f83097a43145ab63ff799fdf95f1c20957877
    role: target
  - path: research/causal_graphs/2026-12-10/hundred-and-second-batch-authority-additions.json
    sha256: dec698944828a91a8639c3aa929b6072feef7e5fb5994487149d2310a7419bcb
    role: context
  - path: research/causal_graphs/2026-12-10/tryptophan-ehrlich-yeast-sources.json
    sha256: 481308f29ff26026ad949d8696367272c1b80c6a0f0260ea47d6b1254bbcfc44
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY3O-214
  path: data/pathways/tryptophan-degradation.yaml
  label: tryptophan degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/tryptophan-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-214
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8291 passed, 3 skipped, 12 warnings in 2488.61s (0:41:28) ===========
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Twenty-two existing mapping locators refreshed and one verified protein
    mapping pair added; all unrelated parsed export rows preserved.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch102/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch102/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 145 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_PWY3O-214; UniProtKB:P07246; UniProtKB:P10127;
    UniProtKB:P00331; UniProtKB:P38113; UniProtKB:P00330; UniProtKB:P16467; UniProtKB:P38840;
    UniProtKB:P32771; UniProtKB:Q06408; UniProtKB:P26263; UniProtKB:P06169; UniProtKB:P53090;
    RHEA:14093; RHEA:13741; RHEA:18017; RHEA:14873
  locator: protein-reading-receipt.json; gomodel-reading-receipt.json; native-chemistry-reading-receipt.json;
    rhea-replay.json; yeastcyc-replay.json
  summary: The selected target source model, selected UniProt scientific fields, applicable
    chemical reaction families and independent ChEBI balances were inspected. Computational
    assertions and annotation conflicts remain explicit for this record.
  accessed_at: '2026-12-14T00:10:35Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: https://doi.org/10.1111/j.1742-4658.2011.08103.x; https://doi.org/10.1002/pro.2315;
    https://doi.org/10.1074/jbc.M211914200
  locator: PMID-specific reading receipts; original Wiley PDF and PMC HTML; derived
    JBC retrieval where used
  summary: Purified recombinant Aro10 aromatic substrate profile and Aro8 PLP structure
    inspected. Tryptophan whole-cell genetics is distinguished from isozyme-isolated
    assays.
  accessed_at: '2026-12-14T00:10:35Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/tryptophan-degradation.yaml; pages/records/gomodel_YeastPathways_PWY3O-214.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T00:10:35Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 145 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/tryptophan-ehrlich-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-14T00:10:35Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: chemistry
  area: graph
  topic: Material roles and intermediate supply
  outcome: supported
  summary: The 54 material roles in this record have unit coefficients and exact directional
    sources. Conditional cytosolic dependencies avoid unsupported mitochondrial transfer.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- assessment_id: aro10
  area: evidence
  topic: Recombinant Aro10 substrate capability
  outcome: supported
  summary: Purified C-terminal6His Aro10 supports the selected aromatic ketoacid with
    explicit unspecified yeast donor, bacterial expression host, N-terminal processing
    and assay scope.
  evidence_ids:
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected page graph retains declared coefficients. KGX endpoints, predicates,
    descriptions, evidence, references and qualifiers match the native record; the
    missing separate coefficient column remains a known technical limitation.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
  evidence_ids:
  - projection
findings:
- finding_id: aminotransferase
  issue_key: tryptophan-20261212-aminotransferase
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Resolve aminotransferase substrate-specific support
  description: Aro8/Aro9 source annotations and exact balanced reactions remain incompletely
    tied to inspected pair-specific primary assays. Aro9 functional text and generic
    2-oxoglutarate annotation conflict; the imported acceptor is preserved.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
  field_paths:
  - mechanistic_edges[edge-043]
  - mechanistic_edges[edge-087]
  evidence_ids:
  - native
  - primary
  normalization_reason: Verified chemistry and gene identity do not establish each
    assigned direct enzyme mechanism.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/tryptophan-degradation.yaml
    role: maintained pathway record
- finding_id: pdc-decarboxylase
  issue_key: tryptophan-20261212-pdc-decarboxylase
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Resolve pdc decarboxylase substrate-specific support
  description: Whole-cell PDC-family/ARO10 redundancy is supported, but TableIII does
    not isolate PDC1/PDC5/PDC6 individually and does not prove every purified indolepyruvate-decaboxylating
    isozyme assignment.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
  field_paths:
  - mechanistic_edges[edge-037]
  - mechanistic_edges[edge-082]
  - mechanistic_edges[edge-085]
  evidence_ids:
  - native
  - primary
  normalization_reason: Verified chemistry and gene identity do not establish each
    assigned direct enzyme mechanism.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/tryptophan-degradation.yaml
    role: maintained pathway record
- finding_id: aldehyde-reductase
  issue_key: tryptophan-20261212-aldehyde-reductase
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Resolve aldehyde reductase substrate-specific support
  description: General whole-cell ADH redundancy and the imported pathway do not resolve
    all six exact indolacetaldehyde/isozyme/cofactor combinations; TableIV tests leucine,
    and other amino-acid results are described collectively.
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
  field_paths:
  - mechanistic_edges[edge-007]
  - mechanistic_edges[edge-012]
  - mechanistic_edges[edge-017]
  - mechanistic_edges[edge-035]
  - mechanistic_edges[edge-036]
  - mechanistic_edges[edge-066]
  evidence_ids:
  - native
  - primary
  normalization_reason: Verified chemistry and gene identity do not establish each
    assigned direct enzyme mechanism.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/tryptophan-degradation.yaml
    role: maintained pathway record
actions:
- action_id: resolve-aminotransferase
  description: Inspect exact enzyme/substrate/cofactor experiments and donor/host
    constructs; reconcile source conflicts and refine the listed assignments to their
    support. Preserve original source assertions in history and do not infer missing
    transport.
  finding_ids:
  - aminotransferase
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/tryptophan-degradation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Identify primary evidence for each exact enzyme and material pair.
  - Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
  - Verify direction, cofactor, construct and compartmental scope.
- action_id: resolve-pdc-decarboxylase
  description: Inspect exact enzyme/substrate/cofactor experiments and donor/host
    constructs; reconcile source conflicts and refine the listed assignments to their
    support. Preserve original source assertions in history and do not infer missing
    transport.
  finding_ids:
  - pdc-decarboxylase
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/tryptophan-degradation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Identify primary evidence for each exact enzyme and material pair.
  - Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
  - Verify direction, cofactor, construct and compartmental scope.
- action_id: resolve-aldehyde-reductase
  description: Inspect exact enzyme/substrate/cofactor experiments and donor/host
    constructs; reconcile source conflicts and refine the listed assignments to their
    support. Preserve original source assertions in history and do not infer missing
    transport.
  finding_ids:
  - aldehyde-reductase
  target_ids:
  - gomodel:YeastPathways_PWY3O-214
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/tryptophan-degradation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Identify primary evidence for each exact enzyme and material pair.
  - Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
  - Verify direction, cofactor, construct and compartmental scope.
limitations:
- Agent self-review, not independent or human approval.
- Exact S288C allele equivalence to the commercial Aro10 DNA donor is not established.
- Mitochondrial Adh3/Adh4 flux and transport are unresolved; Sfa1 has both cytoplasmic
  and mitochondrial annotations.
- Aro9 functional text conflicts with its generic reaction annotation; no acceptor
  substitution is inferred.
- Primary reading is limited to the scopes in the receipts; the1958 tyrosol paper
  remains unavailable.
- JBC evidence is derived text, not original PDF bytes; supplements and unselected
  original Aro10 pages remain unread.
- The current KGX export omits the separate native coefficient field. Native YAML
  and SVG diagrams retain declared coefficients; numeric source assertions remain
  in exported evidence. A guarded technical correction is prepared but not applied.
  Export agreement here covers endpoints, predicates, descriptions, evidence, references
  and qualifiers, not a numeric coefficient column.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Verify 99 material roles
  and 23 protein mappings, add Aro10 to tyrosine degradation, connect the tryptophan
  cytosolic route and remove six unsupported mitochondrial handoffs. Preserve unresolved
  isozyme assignments and exact recombinant Aro10 construct scope.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
native_verdict: evidence_limited
```
