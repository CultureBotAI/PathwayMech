# Yeast tyrosine Ehrlich chemistry and enzyme evidence scope

- Review: 20261214T120535Z-tyrosine-aromatic-aminotransferase-genetics-evidence-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T12:04:25.183205Z
- Finished UTC: 2026-12-14T12:05:35Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Retain 119 edges while adding construct-scoped genetic-complementation evidence to the two aminotransferase edges. All three reaction-specific findings remain open because complementation does not identify the exact enzyme/acceptor combination.

## Scope And Provenance

Complete maintained microbial pathway and final generated projection, with explicit successor finding history.

Selection: One exact target in the nineteen-record coordinated follow-up from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7db529a2124263baf50f773640415f8621ab223e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-4108 | data/pathways/l-tyrosine-degradation-iii.yaml | maintained | L-tyrosine degradation III |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-4108 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-4108 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx | passed | True | gomodel:YeastPathways_PWY3O-4108 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-4108 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-4108 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-4108 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-4108 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-4108 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-4108 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-4108 | ========== 8331 passed, 3 skipped, 12 warnings in 3192.07s (0:53:12) =========== |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-4108 | No whitespace errors. |

## Scientific And Domain Assessments

### Material roles and intermediate supply

graph: supported. Targets: gomodel:YeastPathways_PWY3O-4108.

The 45 material roles in this record have unit coefficients and exact directional sources. Conditional cytosolic dependencies avoid unsupported mitochondrial transfer.

### Recombinant Aro10 substrate capability

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-4108.

Purified C-terminal6His Aro10 supports the selected aromatic ketoacid with explicit unspecified yeast donor, bacterial expression host, N-terminal processing and assay scope.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-4108.

The final maintained page and KGX export preserve all 119 target edges, all 45 declared coefficients, exact evidence, endpoint qualifiers and reference metadata. Every final projection change was inspected. These representation checks do not close the separately stated scientific gaps.

### Scoped follow-up evidence

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-4108.

Selected 2021 original PMC text and Figure 1 pixels support W303 ARO8/ARO9 ORFs expressed from p415 GPD in an aro8/aro9 deletion background. Growth complementation does not identify the exact amino-group acceptor, establish recipient-background details absent from the inspected scope, or prove S288C allele equivalence. Supplements and exact insert sequences remain unread.

## Findings

### aminotransferase: Resolve aminotransferase substrate-specific support

major / open / confirmed; issue key: tyrosine-20261212-aminotransferase.

Aro8/Aro9 source annotations and exact balanced reactions remain incompletely tied to inspected pair-specific primary assays. Aro9 functional text and generic 2-oxoglutarate annotation conflict; the imported acceptor is preserved.

### pdc-decarboxylase: Resolve pdc decarboxylase substrate-specific support

major / open / confirmed; issue key: tyrosine-20261212-pdc-decarboxylase.

Individual PDC assignments retain computational support; the inspected recombinant Aro10 assay cannot establish PDC turnover of the tyrosine-derived ketoacid.

### aldehyde-reductase: Resolve aldehyde reductase substrate-specific support

major / open / confirmed; issue key: tyrosine-20261212-aldehyde-reductase.

YeastCyc and GO-CAM assign ADH1-5 to tyrosol formation, but exact substrate/cofactor-specific biochemical activity and mitochondrial flux remain unresolved. The1958 paper was not retrieved.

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
| native | gomodel:YeastPathways_PWY3O-4108; UniProtKB:P53090; UniProtKB:P07246; UniProtKB:P38113; UniProtKB:P00331; UniProtKB:P38840; UniProtKB:P00330; UniProtKB:P06169; UniProtKB:P10127; UniProtKB:P26263; UniProtKB:P16467; UniProtKB:Q06408; RHEA:15093; gomodel:RXN3O-4157; RHEA:18697; gomodel:RXN3O-4113; CHEBI:1879; CHEBI:15621; protein-reading-receipt.json; gomodel-reading-receipt.json; native-chemistry-reading-receipt.json; rhea-replay.json; yeastcyc-replay.json | supports | The selected target source model, selected UniProt scientific fields, applicable chemical reaction families and independent ChEBI balances were inspected. Computational assertions and annotation conflicts remain explicit for this record. |
| primary | https://doi.org/10.1111/j.1742-4658.2011.08103.x; https://doi.org/10.1002/pro.2315; PMID-specific reading receipts; original Wiley PDF and PMC HTML; derived JBC retrieval where used | supports | Purified recombinant Aro10 aromatic-substrate profiles and the Aro8 PLP structure were inspected. A substrate profile or bound PLP does not identify every aminotransferase, PDC or aldehyde-reductase preparation for the selected tyrosine branch. |
| projection | data/pathways/l-tyrosine-degradation-iii.yaml; pages/records/gomodel_YeastPathways_PWY3O-4108.html; Complete maintained graph and generated projection, reconstructed from the fully read private projection plus every final residual change; final-projection-reading.json and final-projection-checks.json. | supports | The final maintained page and KGX export preserve all 119 target edges, all 45 declared coefficients, exact evidence, endpoint qualifiers and reference metadata. Every final projection change was inspected. These representation checks do not close the separately stated scientific gaps. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/tyrosine-degradation-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |
| followup | PMID:33862086; .temp/causal-graphs-2026-12-10/aromatic-aminotransferase-followup/candidate-reading-receipt.json; SHA256 32c13f43c9d35df6f0fb5e02c8ae6578bec8cd4a43e17dbb2a47c45e04b601a5 | supports | Selected 2021 original PMC text and Figure 1 pixels support W303 ARO8/ARO9 ORFs expressed from p415 GPD in an aro8/aro9 deletion background. Growth complementation does not identify the exact amino-group acceptor, establish recipient-background details absent from the inspected scope, or prove S288C allele equivalence. Supplements and exact insert sequences remain unread. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Exact S288C allele equivalence to the commercial Aro10 DNA donor is not established.
- Mitochondrial Adh3/Adh4 flux and transport are unresolved; Sfa1 has both cytoplasmic and mitochondrial annotations.
- Aro9 functional text conflicts with its generic reaction annotation; no acceptor substitution is inferred.
- Primary reading is limited to the scopes in the receipts; the1958 tyrosol paper remains unavailable.
- JBC evidence is derived text, not original PDF bytes; supplements and unselected original Aro10 pages remain unread.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- Preserve unresolved recipient-background and S288C allele equivalence.
- The maintained KGX export preserves all 45 declared coefficients for this target; the earlier exporter limitation is superseded by the verified final export.
- This successor assessment is bound to the applied native record, complete final projection reading, required checks and current canonical inspection. Historical source-access dates and predecessor finding links are preserved.
- Historical reviews remain immutable. Scientific uncertainties and unavailable evidence remain explicit; this review does not establish whole-corpus completion.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T120535Z-tyrosine-aromatic-aminotransferase-genetics-evidence-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Yeast tyrosine Ehrlich chemistry and enzyme evidence scope
started_at: '2026-12-14T12:04:25.183205Z'
finished_at: '2026-12-14T12:05:35Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent curated and reassessed the pathway; no independent
    or human approval is claimed.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: needs_curation
scientific_review: true
summary: Retain 119 edges while adding construct-scoped genetic-complementation evidence
  to the two aminotransferase edges. All three reaction-specific findings remain open
  because complementation does not identify the exact enzyme/acceptor combination.
source:
  git_revision: 7db529a2124263baf50f773640415f8621ab223e
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 1770d8e79533c12a76ec91dde25c39d4c0f99f5026a096e5e0d7d1e4c93504ba
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: d84c3f3a3030d35762ab0cb318bcbec6b166019c6ccf47bcce96d533bfef5040
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: c45701a0915b598520699f180426a808e1ae96ba402e5ba09188c72df131e44f
    role: context
  - path: data/pathways/l-tyrosine-degradation-iii.yaml
    sha256: 41a6712e672ec6f372b523e29f42893a78365383d7021a516240d27a39246c0e
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 04a914058eed153260c681f4f131cb9aff7063693d7f36b18a4d088b01659ba9
    role: context
  - path: research/causal_graphs/2026-12-10/coordinated-primary-followups-curation.json
    sha256: 4ef21176855d1f313ea2f844ee31a3565f65deb455982609d65ed8b8569214c5
    role: context
  - path: reviews/structured/20261214T001035Z-tyrosine-degradation-yeast-causal-graph/review.yaml
    sha256: 165614ea989f3e7793380d94e1273d716a17212150cc23514cf0fbdb1a5885fd
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: 2e45ba21ec5df6232a0675cc4e09e9442fd10abec7185bf55e842a296f2a3a64
    role: context
  - path: src/pathwaymech/schema.py
    sha256: 2cccc606f5e21deacf581271dc542b15f9c46200a2ec5da259815d1a925cb3ed
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 3eef4b6b8ed55f6ed6f021abb4328084d1cc45a408f9d9f9badb2314151668ff
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY3O-4108
  path: data/pathways/l-tyrosine-degradation-iii.yaml
  label: L-tyrosine degradation III
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tyrosine-degradation-iii.yaml
    role: maintained pathway record
scope:
  description: Complete maintained microbial pathway and final generated projection,
    with explicit successor finding history.
  selection: One exact target in the nineteen-record coordinated follow-up from the
    frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-4108
checks:
- check_id: check-1
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-2
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-4
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-5
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-6
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-7
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-8
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-9
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-10
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  summary: ========== 8331 passed, 3 skipped, 12 warnings in 3192.07s (0:53:12) ===========
- check_id: check-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  summary: No whitespace errors.
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_PWY3O-4108; UniProtKB:P53090; UniProtKB:P07246;
    UniProtKB:P38113; UniProtKB:P00331; UniProtKB:P38840; UniProtKB:P00330; UniProtKB:P06169;
    UniProtKB:P10127; UniProtKB:P26263; UniProtKB:P16467; UniProtKB:Q06408; RHEA:15093;
    gomodel:RXN3O-4157; RHEA:18697; gomodel:RXN3O-4113; CHEBI:1879; CHEBI:15621
  locator: protein-reading-receipt.json; gomodel-reading-receipt.json; native-chemistry-reading-receipt.json;
    rhea-replay.json; yeastcyc-replay.json
  summary: The selected target source model, selected UniProt scientific fields, applicable
    chemical reaction families and independent ChEBI balances were inspected. Computational
    assertions and annotation conflicts remain explicit for this record.
  accessed_at: '2026-12-14T00:10:35Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: https://doi.org/10.1111/j.1742-4658.2011.08103.x; https://doi.org/10.1002/pro.2315
  locator: PMID-specific reading receipts; original Wiley PDF and PMC HTML; derived
    JBC retrieval where used
  summary: Purified recombinant Aro10 aromatic-substrate profiles and the Aro8 PLP
    structure were inspected. A substrate profile or bound PLP does not identify every
    aminotransferase, PDC or aldehyde-reductase preparation for the selected tyrosine
    branch.
  accessed_at: '2026-12-14T00:10:35Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/l-tyrosine-degradation-iii.yaml; pages/records/gomodel_YeastPathways_PWY3O-4108.html
  locator: Complete maintained graph and generated projection, reconstructed from
    the fully read private projection plus every final residual change; final-projection-reading.json
    and final-projection-checks.json.
  accessed_at: '2026-12-14T10:06:01.624306Z'
  support: supports
  summary: The final maintained page and KGX export preserve all 119 target edges,
    all 45 declared coefficients, exact evidence, endpoint qualifiers and reference
    metadata. Every final projection change was inspected. These representation checks
    do not close the separately stated scientific gaps.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/tyrosine-degradation-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-14T00:10:35Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
- evidence_id: followup
  kind: primary_source
  reference: PMID:33862086
  locator: .temp/causal-graphs-2026-12-10/aromatic-aminotransferase-followup/candidate-reading-receipt.json;
    SHA256 32c13f43c9d35df6f0fb5e02c8ae6578bec8cd4a43e17dbb2a47c45e04b601a5
  accessed_at: '2026-12-13T20:44:40.371020Z'
  support: supports
  summary: Selected 2021 original PMC text and Figure 1 pixels support W303 ARO8/ARO9
    ORFs expressed from p415 GPD in an aro8/aro9 deletion background. Growth complementation
    does not identify the exact amino-group acceptor, establish recipient-background
    details absent from the inspected scope, or prove S288C allele equivalence. Supplements
    and exact insert sequences remain unread.
assessments:
- assessment_id: chemistry
  area: graph
  topic: Material roles and intermediate supply
  outcome: supported
  summary: The 45 material roles in this record have unit coefficients and exact directional
    sources. Conditional cytosolic dependencies avoid unsupported mitochondrial transfer.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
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
  - gomodel:YeastPathways_PWY3O-4108
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The final maintained page and KGX export preserve all 119 target edges,
    all 45 declared coefficients, exact evidence, endpoint qualifiers and reference
    metadata. Every final projection change was inspected. These representation checks
    do not close the separately stated scientific gaps.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  evidence_ids:
  - projection
- assessment_id: followup
  area: evidence
  topic: Scoped follow-up evidence
  outcome: supported
  summary: Selected 2021 original PMC text and Figure 1 pixels support W303 ARO8/ARO9
    ORFs expressed from p415 GPD in an aro8/aro9 deletion background. Growth complementation
    does not identify the exact amino-group acceptor, establish recipient-background
    details absent from the inspected scope, or prove S288C allele equivalence. Supplements
    and exact insert sequences remain unread.
  evidence_ids:
  - followup
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
findings:
- finding_id: aminotransferase
  issue_key: tyrosine-20261212-aminotransferase
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Resolve aminotransferase substrate-specific support
  description: Aro8/Aro9 source annotations and exact balanced reactions remain incompletely
    tied to inspected pair-specific primary assays. Aro9 functional text and generic
    2-oxoglutarate annotation conflict; the imported acceptor is preserved.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  field_paths:
  - mechanistic_edges[edge-003]
  - mechanistic_edges[edge-030]
  evidence_ids:
  - native
  - primary
  normalization_reason: Verified chemistry and gene identity do not establish each
    assigned direct enzyme mechanism.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tyrosine-degradation-iii.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001035Z-tyrosine-degradation-yeast-causal-graph
    finding_id: aminotransferase
- finding_id: pdc-decarboxylase
  issue_key: tyrosine-20261212-pdc-decarboxylase
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Resolve pdc decarboxylase substrate-specific support
  description: Individual PDC assignments retain computational support; the inspected
    recombinant Aro10 assay cannot establish PDC turnover of the tyrosine-derived
    ketoacid.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  field_paths:
  - mechanistic_edges[edge-060]
  - mechanistic_edges[edge-064]
  - mechanistic_edges[edge-087]
  evidence_ids:
  - native
  - primary
  normalization_reason: Verified chemistry and gene identity do not establish each
    assigned direct enzyme mechanism.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tyrosine-degradation-iii.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001035Z-tyrosine-degradation-yeast-causal-graph
    finding_id: pdc-decarboxylase
- finding_id: aldehyde-reductase
  issue_key: tyrosine-20261212-aldehyde-reductase
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Resolve aldehyde reductase substrate-specific support
  description: YeastCyc and GO-CAM assign ADH1-5 to tyrosol formation, but exact substrate/cofactor-specific
    biochemical activity and mitochondrial flux remain unresolved. The1958 paper was
    not retrieved.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  field_paths:
  - mechanistic_edges[edge-011]
  - mechanistic_edges[edge-016]
  - mechanistic_edges[edge-025]
  - mechanistic_edges[edge-055]
  - mechanistic_edges[edge-063]
  evidence_ids:
  - native
  - primary
  normalization_reason: Verified chemistry and gene identity do not establish each
    assigned direct enzyme mechanism.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tyrosine-degradation-iii.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001035Z-tyrosine-degradation-yeast-causal-graph
    finding_id: aldehyde-reductase
actions:
- action_id: resolve-aminotransferase
  description: Inspect exact enzyme/substrate/cofactor experiments and donor/host
    constructs; reconcile source conflicts and refine the listed assignments to their
    support. Preserve original source assertions in history and do not infer missing
    transport.
  finding_ids:
  - aminotransferase
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tyrosine-degradation-iii.yaml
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
  - gomodel:YeastPathways_PWY3O-4108
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tyrosine-degradation-iii.yaml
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
  - gomodel:YeastPathways_PWY3O-4108
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tyrosine-degradation-iii.yaml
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
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261214T001035Z-tyrosine-degradation-yeast-causal-graph
  relationship: Successor observation of the complete updated target; all predecessor
    findings have explicit linked observations and immutable history is preserved.
notes:
- Preserve unresolved recipient-background and S288C allele equivalence.
- The maintained KGX export preserves all 45 declared coefficients for this target;
  the earlier exporter limitation is superseded by the verified final export.
- This successor assessment is bound to the applied native record, complete final
  projection reading, required checks and current canonical inspection. Historical
  source-access dates and predecessor finding links are preserved.
- Historical reviews remain immutable. Scientific uncertainties and unavailable evidence
  remain explicit; this review does not establish whole-corpus completion.
```
