# Scientific self-review of yeast sphingolipid biosynthesis

- Review: 20261215T001050Z-sphingolipid-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T23:17:21Z
- Finished UTC: 2026-12-15T00:10:50Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The217-edge graph has explicit chemistry and experimental assembly scope. Exact alpha-hydroxylated acyl substrate turnover by Ydc1/Ypc1 and isolated Ysr3 PHS-phosphatase activity remain unsupported by independently inspected primary experiments. Formal source equations and qualified assignments do not resolve these specific enzyme-substrate claims.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 883c9f39848def85955b6fd1e14c25b887eb9e61.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | data/pathways/sphingolipid-biosynthesis-yeast.yaml | maintained | sphingolipid biosynthesis (yeast) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | ========== 8344 passed, 3 skipped, 22 warnings in 2482.26s (0:41:22) =========== |
| just lint | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | All14 source mapping pairs preserved, with current individual-source locators; all other parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch131/kgx | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | All 217 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1 | No whitespace errors. |

## Scientific And Domain Assessments

### Source and molecular identities

identity: supported. Targets: gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1.

All 20 issued activity identifiers and 14 source-mapping pairs are preserved; current individual UniProt selectors replace old bulk selectors. Exact source assertions survive in active edges or the explicit four-edge rejection report. All93 references bind selected source bytes.

### Chemical roles and distinct hydroxylation sites

graph: supported. Targets: gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1.

All20 source activities have explicit material coefficients. Eighteen equations balance symbolic elements/charge; the two hydroxylase equations require protein-bound redox carriers and are not claimed to have whole-protein formula checks. Scs7 input and product and downstream charged lipid classes are distinct.

### Experimental assembly and construct scope

evidence: supported. Targets: gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1.

SPT/SPOTS and Aur1-Kei1 assemblies, Orm1 inhibition and Lcb3/Lcb4/Dpl1 assays have source-specific construct context. Alternative ceramide synthase oligomers and crystallographic Scs7 zinc are not generalized to fixed native states.

### Exact substrate assignments

completeness: unknown. Targets: gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1.

Exact alpha-hydroxylated acyl substrate turnover by Ydc1/Ypc1 and isolated Ysr3 PHS-phosphatase activity remain unsupported by independently inspected primary experiments. Formal source equations and qualified assignments do not resolve these specific enzyme-substrate claims.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### ceramidase-alpha-hydroxy-substrates: Exact alpha-hydroxylated ceramidase substrates remain unresolved

major / open / confirmed; issue key: sphingolipid-yeast-20261213-ceramidase-alpha-hydroxy-substrates.

The source assigns Ydc1 and Ypc1 to alpha-hydroxylated phytoceramide cleavage. Inspected abstract/current annotations establish different DHS/PHS-ceramide preferences, without independently establishing this exact fatty-acyl hydroxylation state. Formal chemical correction does not prove the specific turnover.

### ysr3-phytosphingosine-phosphate: Isolated Ysr3 PHS-phosphatase specificity remains unresolved

major / open / confirmed; issue key: sphingolipid-yeast-20261213-ysr3-phytosphingosine-phosphate.

The current Ysr3 catalytic annotation explicitly describes DHS-phosphate. PMID25345524 directly tests Lcb3 PHS-phosphate turnover, while Ysr3 is part of a multiple-deletion comparison. That comparison does not isolate the assigned Ysr3 reaction.

## Recommended Actions And Acceptance Checks

### resolve-ceramidase-alpha-hydroxy-substrates

Inspect exact primary enzyme-substrate assays and source chemical composition; support the specific assignment or revise its native scope through recorded curation while preserving the issued source event and original assertions.

- Verify enzyme, substrate hydroxylation/base state, organism, construct and assay direction.
- Bind exact inspected source evidence, regenerate outputs and save a successor scientific assessment.

### resolve-ysr3-phytosphingosine-phosphate

Inspect exact primary enzyme-substrate assays and source chemical composition; support the specific assignment or revise its native scope through recorded curation while preserving the issued source event and original assertions.

- Verify enzyme, substrate hydroxylation/base state, organism, construct and assay direction.
- Bind exact inspected source evidence, regenerate outputs and save a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Exact historical GO-CAM archive and selected current UniProt/ComplexPortal originals; native-model-reading-receipt.json; private-source-bindings.json; current-sgd-mapping-replay.json | supports | All 20 issued activity identifiers and 14 source-mapping pairs are preserved; current individual UniProt selectors replace old bulk selectors. Exact source assertions survive in active edges or the explicit four-edge rejection report. All93 references bind selected source bytes. |
| chemistry | Inspected Rhea142 and independently hash-verified ChEBI255; equation-role-checks.json; chemical-balance-checks.json; chemical-reading-receipt.json | supports | All20 source activities have explicit material coefficients. Eighteen equations balance symbolic elements/charge; the two hydroxylase equations require protein-bound redox carriers and are not claimed to have whole-protein formula checks. Scs7 input and product and downstream charged lipid classes are distinct. |
| primary | Selected yeast primary studies and explicitly scoped supplementary originals; primary-*-reading-receipt.json; supplement-reading-receipt.json; native edge locators | supports | SPT/SPOTS and Aur1-Kei1 assemblies, Orm1 inhibition and Lcb3/Lcb4/Dpl1 assays have source-specific construct context. Alternative ceramide synthase oligomers and crystallographic Scs7 zinc are not generalized to fixed native states. |
| boundaries | Exact enzyme-substrate and physiological boundary limitations; Native description, edge-055, edge-132 and edge-165 | supports | Exact alpha-hydroxylated acyl substrate turnover by Ydc1/Ypc1 and isolated Ysr3 PHS-phosphatase activity remain unsupported by independently inspected primary experiments. Formal source equations and qualified assignments do not resolve these specific enzyme-substrate claims. |
| projection | data/pathways/sphingolipid-biosynthesis-yeast.yaml; pages/records/gomodel_YeastPathways_SPHINGOLIPID-SYN-PWY-1.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 217 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/sphingolipid-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Exact alpha-hydroxylated ceramidase substrates and isolated Ysr3 PHS-phosphatase specificity require targeted primary evidence.
- Transport between ER and Golgi and redox-carrier regeneration are outside graph boundary.
- Native oligomer equilibria and physiological Scs7 metal occupancy remain unresolved.
- Hydroxylated VLC lipid classes and fixed t18 phytoceramide classes overlap contextually but are not exact chemical synonyms.
- Final PMID39528796 full text was not recovered; the 2023 preprint is not substituted. A reviewer-comments PDF returned for PMID37953642 is rejected.
- Selected supplementary inspection covers SPOTS strain/plasmid tables, IPC pages1-7/page4 image, and ceramide synthase page13 Table2; other figure pixels are not claimed inspected.
- The 2015 corrigendum affects unselected Figure6e labels in PMID25345524; selected yeast Figure3 and Methods claims are separate.
- Twenty-one historical reference snapshots remain unrecovered; refreshed current protein/complex originals are explicitly distinguished, while the historical GO-CAM archive is recovered exactly.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- The record was held unchanged during verification. Correct yeast sphingolipid chemical states and direct material transfers, add experimentally scoped SPT and Aur1-Kei1 assemblies and Orm1 inhibition, refresh exact protein selectors, and retain unresolved specific ceramidase and Ysr3 substrate assignments.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T001050Z-sphingolipid-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of yeast sphingolipid biosynthesis
started_at: '2026-12-14T23:17:21Z'
finished_at: '2026-12-15T00:10:50Z'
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
summary: The217-edge graph has explicit chemistry and experimental assembly scope.
  Exact alpha-hydroxylated acyl substrate turnover by Ydc1/Ypc1 and isolated Ysr3
  PHS-phosphatase activity remain unsupported by independently inspected primary experiments.
  Formal source equations and qualified assignments do not resolve these specific
  enzyme-substrate claims.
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
  - path: data/pathways/sphingolipid-biosynthesis-yeast.yaml
    sha256: e45284d3bc5f41c406b90a07b302576380582384b24df86055f35a62198d65f1
    role: target
  - path: research/causal_graphs/2026-12-10/hundred-and-thirty-first-batch-authority-additions.json
    sha256: a8e23434365b8c280294e8b51fdbc27ad8a2c87c3071424712b480aaca4507df
    role: context
  - path: research/causal_graphs/2026-12-10/sphingolipid-yeast-sources.json
    sha256: 77cf56c2c4d73213c7f483fd8bfb329a57ce11e1f47094424319f70dd334505f
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 3eef4b6b8ed55f6ed6f021abb4328084d1cc45a408f9d9f9badb2314151668ff
    role: context
targets:
- target_id: gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  path: data/pathways/sphingolipid-biosynthesis-yeast.yaml
  label: sphingolipid biosynthesis (yeast)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/sphingolipid-biosynthesis-yeast.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8344 passed, 3 skipped, 22 warnings in 2482.26s (0:41:22) ===========
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All14 source mapping pairs preserved, with current individual-source locators;
    all other parsed export rows preserved.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch131/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch131/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 217 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
evidence:
- evidence_id: native
  kind: database
  reference: Exact historical GO-CAM archive and selected current UniProt/ComplexPortal
    originals
  locator: native-model-reading-receipt.json; private-source-bindings.json; current-sgd-mapping-replay.json
  summary: All 20 issued activity identifiers and 14 source-mapping pairs are preserved;
    current individual UniProt selectors replace old bulk selectors. Exact source
    assertions survive in active edges or the explicit four-edge rejection report.
    All93 references bind selected source bytes.
  accessed_at: '2026-12-15T00:10:50Z'
  support: supports
- evidence_id: chemistry
  kind: record_content
  reference: Inspected Rhea142 and independently hash-verified ChEBI255
  locator: equation-role-checks.json; chemical-balance-checks.json; chemical-reading-receipt.json
  summary: All20 source activities have explicit material coefficients. Eighteen equations
    balance symbolic elements/charge; the two hydroxylase equations require protein-bound
    redox carriers and are not claimed to have whole-protein formula checks. Scs7
    input and product and downstream charged lipid classes are distinct.
  accessed_at: '2026-12-15T00:10:50Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: Selected yeast primary studies and explicitly scoped supplementary originals
  locator: primary-*-reading-receipt.json; supplement-reading-receipt.json; native
    edge locators
  summary: SPT/SPOTS and Aur1-Kei1 assemblies, Orm1 inhibition and Lcb3/Lcb4/Dpl1
    assays have source-specific construct context. Alternative ceramide synthase oligomers
    and crystallographic Scs7 zinc are not generalized to fixed native states.
  accessed_at: '2026-12-15T00:10:50Z'
  support: supports
- evidence_id: boundaries
  kind: record_content
  reference: Exact enzyme-substrate and physiological boundary limitations
  locator: Native description, edge-055, edge-132 and edge-165
  summary: Exact alpha-hydroxylated acyl substrate turnover by Ydc1/Ypc1 and isolated
    Ysr3 PHS-phosphatase activity remain unsupported by independently inspected primary
    experiments. Formal source equations and qualified assignments do not resolve
    these specific enzyme-substrate claims.
  accessed_at: '2026-12-15T00:10:50Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/sphingolipid-biosynthesis-yeast.yaml; pages/records/gomodel_YeastPathways_SPHINGOLIPID-SYN-PWY-1.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-15T00:10:50Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 217 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/sphingolipid-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-15T00:10:50Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Source and molecular identities
  outcome: supported
  summary: All 20 issued activity identifiers and 14 source-mapping pairs are preserved;
    current individual UniProt selectors replace old bulk selectors. Exact source
    assertions survive in active edges or the explicit four-edge rejection report.
    All93 references bind selected source bytes.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- assessment_id: chemistry
  area: graph
  topic: Chemical roles and distinct hydroxylation sites
  outcome: supported
  summary: All20 source activities have explicit material coefficients. Eighteen equations
    balance symbolic elements/charge; the two hydroxylase equations require protein-bound
    redox carriers and are not claimed to have whole-protein formula checks. Scs7
    input and product and downstream charged lipid classes are distinct.
  evidence_ids:
  - chemistry
  - native
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- assessment_id: causality
  area: evidence
  topic: Experimental assembly and construct scope
  outcome: supported
  summary: SPT/SPOTS and Aur1-Kei1 assemblies, Orm1 inhibition and Lcb3/Lcb4/Dpl1
    assays have source-specific construct context. Alternative ceramide synthase oligomers
    and crystallographic Scs7 zinc are not generalized to fixed native states.
  evidence_ids:
  - primary
  - native
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- assessment_id: coverage
  area: completeness
  topic: Exact substrate assignments
  outcome: unknown
  summary: Exact alpha-hydroxylated acyl substrate turnover by Ydc1/Ypc1 and isolated
    Ysr3 PHS-phosphatase activity remain unsupported by independently inspected primary
    experiments. Formal source equations and qualified assignments do not resolve
    these specific enzyme-substrate claims.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  evidence_ids:
  - projection
findings:
- finding_id: ceramidase-alpha-hydroxy-substrates
  issue_key: sphingolipid-yeast-20261213-ceramidase-alpha-hydroxy-substrates
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Exact alpha-hydroxylated ceramidase substrates remain unresolved
  description: The source assigns Ydc1 and Ypc1 to alpha-hydroxylated phytoceramide
    cleavage. Inspected abstract/current annotations establish different DHS/PHS-ceramide
    preferences, without independently establishing this exact fatty-acyl hydroxylation
    state. Formal chemical correction does not prove the specific turnover.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  field_paths:
  - mechanistic_edges.edge-132
  - mechanistic_edges.edge-165
  - mechanistic_edges.edge-052
  - mechanistic_edges.edge-160
  evidence_ids:
  - native
  - primary
  - boundaries
  normalization_reason: Qualified source assignments retain explicit uncertainty;
    qualification is not experimental confirmation.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/sphingolipid-biosynthesis-yeast.yaml
    role: maintained pathway record
- finding_id: ysr3-phytosphingosine-phosphate
  issue_key: sphingolipid-yeast-20261213-ysr3-phytosphingosine-phosphate
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Isolated Ysr3 PHS-phosphatase specificity remains unresolved
  description: The current Ysr3 catalytic annotation explicitly describes DHS-phosphate.
    PMID25345524 directly tests Lcb3 PHS-phosphate turnover, while Ysr3 is part of
    a multiple-deletion comparison. That comparison does not isolate the assigned
    Ysr3 reaction.
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  field_paths:
  - mechanistic_edges.edge-055
  evidence_ids:
  - native
  - primary
  - boundaries
  normalization_reason: Qualified source assignments retain explicit uncertainty;
    qualification is not experimental confirmation.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/sphingolipid-biosynthesis-yeast.yaml
    role: maintained pathway record
actions:
- action_id: resolve-ceramidase-alpha-hydroxy-substrates
  description: Inspect exact primary enzyme-substrate assays and source chemical composition;
    support the specific assignment or revise its native scope through recorded curation
    while preserving the issued source event and original assertions.
  finding_ids:
  - ceramidase-alpha-hydroxy-substrates
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/sphingolipid-biosynthesis-yeast.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify enzyme, substrate hydroxylation/base state, organism, construct and assay
    direction.
  - Bind exact inspected source evidence, regenerate outputs and save a successor
    scientific assessment.
- action_id: resolve-ysr3-phytosphingosine-phosphate
  description: Inspect exact primary enzyme-substrate assays and source chemical composition;
    support the specific assignment or revise its native scope through recorded curation
    while preserving the issued source event and original assertions.
  finding_ids:
  - ysr3-phytosphingosine-phosphate
  target_ids:
  - gomodel:YeastPathways_SPHINGOLIPID-SYN-PWY-1
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/sphingolipid-biosynthesis-yeast.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify enzyme, substrate hydroxylation/base state, organism, construct and assay
    direction.
  - Bind exact inspected source evidence, regenerate outputs and save a successor
    scientific assessment.
limitations:
- Agent self-review, not independent or human approval.
- Exact alpha-hydroxylated ceramidase substrates and isolated Ysr3 PHS-phosphatase
  specificity require targeted primary evidence.
- Transport between ER and Golgi and redox-carrier regeneration are outside graph
  boundary.
- Native oligomer equilibria and physiological Scs7 metal occupancy remain unresolved.
- Hydroxylated VLC lipid classes and fixed t18 phytoceramide classes overlap contextually
  but are not exact chemical synonyms.
- Final PMID39528796 full text was not recovered; the 2023 preprint is not substituted.
  A reviewer-comments PDF returned for PMID37953642 is rejected.
- Selected supplementary inspection covers SPOTS strain/plasmid tables, IPC pages1-7/page4
  image, and ceramide synthase page13 Table2; other figure pixels are not claimed
  inspected.
- The 2015 corrigendum affects unselected Figure6e labels in PMID25345524; selected
  yeast Figure3 and Methods claims are separate.
- Twenty-one historical reference snapshots remain unrecovered; refreshed current
  protein/complex originals are explicitly distinguished, while the historical GO-CAM
  archive is recovered exactly.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- The record was held unchanged during verification. Correct yeast sphingolipid chemical
  states and direct material transfers, add experimentally scoped SPT and Aur1-Kei1
  assemblies and Orm1 inhibition, refresh exact protein selectors, and retain unresolved
  specific ceramidase and Ysr3 substrate assignments.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
