# Scientific self-review of fatty acid elongation

- Review: 20261214T172336Z-fatty-elongation-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T16:24:39Z
- Finished UTC: 2026-12-14T17:23:36Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The70-edge yeast graph now distinguishes cytosolic ACP chemistry from an incomplete mitochondrial fragment, adds39 coefficients and seven experimental qualifications, and removes five unsupported links. Mitochondrial completion, TES1 substrate specificity and the FAS cofactor conflict remain open.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d2df9bf535f5853fdc6835265f0e3ba23c949af2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_FASYN-ELONG2-PWY | data/pathways/fatty-acid-elongation.yaml | maintained | fatty acid elongation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_FASYN-ELONG2-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_FASYN-ELONG2-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_FASYN-ELONG2-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_FASYN-ELONG2-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_FASYN-ELONG2-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_FASYN-ELONG2-PWY | ========== 8341 passed, 3 skipped, 22 warnings in 3272.53s (0:54:32) =========== |
| just lint | passed | True | gomodel:YeastPathways_FASYN-ELONG2-PWY | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_FASYN-ELONG2-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_FASYN-ELONG2-PWY | Twelve Rhea mappings added and ten existing protein mappings refreshed to inspected per-entry originals; all unrelated parsed rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch117/kgx | passed | True | gomodel:YeastPathways_FASYN-ELONG2-PWY | All 70 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_FASYN-ELONG2-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Directional reactions and carrier-state bookkeeping

graph: supported. Targets: gomodel:YeastPathways_FASYN-ELONG2-PWY.

Eight record-scoped ACP or thioesterase activities have exact Rhea roles and independently balanced element, charge, acyl-remainder and carrier-backbone bookkeeping. The terminal palmitoyl-ACP transfer retains four explicit source coefficients but is excluded from this balance claim because the carrier representation differs.

### Source identity and experimental preparation scope

identity: supported. Targets: gomodel:YeastPathways_FASYN-ELONG2-PWY.

Five fresh UniProt entries replace all historical bulk-response references and locators. Whole ACP states remain distinct from reactive amino-acid fragments; seven experimental qualifications preserve the alpha6beta6 structural assembly, FMN observation and TES1 GFP preparation. The 2007 structure is available only as selected author-uploaded web text.

### Compartment-specific pathway coverage

completeness: unknown. Targets: gomodel:YeastPathways_FASYN-ELONG2-PWY.

The mitochondrial CEM1/OAR1 branch remains a two-step source-assigned fragment. TES1 palmitoyl-specific turnover is not established by the inspected decanoyl-CoA assay, and a FAS beta-subunit NADH catalytic cross-reference conflicts with the native NADPH equation. Five unsupported cross-compartment or ancillary synthesis links were removed, but these gaps prevent a complete scientific pass.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_FASYN-ELONG2-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### branch-and-specificity-gaps: Mitochondrial branch and source-specific catalytic assignments remain incomplete

major / open / confirmed; issue key: fatty-elongation-20261213-branch-specificity.

The mitochondrial CEM1/OAR1 branch remains a two-step source-assigned fragment. TES1 palmitoyl-specific turnover is not established by the inspected decanoyl-CoA assay, and a FAS beta-subunit NADH catalytic cross-reference conflicts with the native NADPH equation. Five unsupported cross-compartment or ancillary synthesis links were removed, but these gaps prevent a complete scientific pass.

## Recommended Actions And Acceptance Checks

### resolve-branch-and-specificity

Inspect organism-specific mitochondrial cycle evidence and complete supported native activities; find TES1 substrate-specific evidence or narrow its assigned reaction; reconcile the FAS beta-subunit NADH cross-reference against the original NADPH enzyme evidence.

- Preserve cytosolic, mitochondrial and peroxisomal distinctions and exact experimental preparations.
- Resolve or explicitly narrow each unsupported catalytic assignment using inspected primary or traceable structured evidence.
- Save supported changes through native history, run required gates, inspect generated projections and persist a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Pinned Noctua archive; exact UniProt entries; ChEBI255 and Rhea142; selected-source-files.json; draft-report.json; quote-checks.json; draft-identifier-check.json; draft-reading-receipt.json | supports | Five fresh UniProt entries replace all historical bulk-response references and locators. Whole ACP states remain distinct from reactive amino-acid fragments; seven experimental qualifications preserve the alpha6beta6 structural assembly, FMN observation and TES1 GFP preparation. The 2007 structure is available only as selected author-uploaded web text. |
| chemistry | gomodel:YeastPathways_FASYN-ELONG2-PWY; formal-chemistry-proof.json; rhea-reading-receipt.json; rhea-chemical-authority.json; source-authority-additions.json | supports | Eight record-scoped ACP or thioesterase activities have exact Rhea roles and independently balanced element, charge, acyl-remainder and carrier-backbone bookkeeping. The terminal palmitoyl-ACP transfer retains four explicit source coefficients but is excluded from this balance claim because the carrier representation differs. |
| primary | PMID:10092594,17448991,9388293,8412701; Selected primary text and figure reading receipts; quote-checks.json; retained original files and author-uploaded web-text response captures | supports | TES1 original PDF scientific text was read, including the recombinant MBP fusion decanoyl-CoA assay and GFP localization. FAS structure selected Results, pathway discussion and Methods were inspected through author-uploaded web text. CEM1 and OAR1 primary evidence remains indexed-abstract scope; no purified mitochondrial turnover or modern residue mapping is asserted. |
| projection | data/pathways/fatty-acid-elongation.yaml; pages/records/gomodel_YeastPathways_FASYN-ELONG2-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 70 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/fatty-elongation-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Mitochondrial CEM1/OAR1 is a two-step source-assigned fragment, not a complete independently characterized mitochondrial cycle.
- TES1 palmitoyl-specific turnover remains a database assignment; the inspected recombinant assay used decanoyl-CoA. Its ancillary branch is not claimed to be fatty-acid synthesis.
- The FAS beta-subunit NADH catalytic cross-reference conflicts with the native NADPH equation and other inspected evidence.
- The 2007 structure is available as selected author-uploaded web text only; no uninspected supplementary methods or modern residue mapping is claimed.
- Historical UniProt batch bytes were not recovered; fresh per-entry originals replace every affected reference, edge locator and protein mapping. The old source remains preserved in the frozen baseline and curation history.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Distinguish whole ACP and CoA intermediate states, add64 explicit source-scoped coefficients and12 Rhea mappings, refresh ten protein source locators, and qualify13 experimental preparations. Remove five unsupported FAS cross-compartment or ancillary pathway links. Connect the four ER elongation steps with chain-range-qualified iteration while preserving incomplete mitochondrial coverage, TES1 substrate-specific uncertainty and the FAS cofactor annotation conflict.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T172336Z-fatty-elongation-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of fatty acid elongation
started_at: '2026-12-14T16:24:39Z'
finished_at: '2026-12-14T17:23:36Z'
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
summary: The70-edge yeast graph now distinguishes cytosolic ACP chemistry from an
  incomplete mitochondrial fragment, adds39 coefficients and seven experimental qualifications,
  and removes five unsupported links. Mitochondrial completion, TES1 substrate specificity
  and the FAS cofactor conflict remain open.
source:
  git_revision: d2df9bf535f5853fdc6835265f0e3ba23c949af2
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 49621e6342ab2be09c45166e21287ecf8878b9b51d3d7844be96643e47c9fde4
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: aa90b69c0967e1f414910de940147bf324bcbb65cd03d685810b395824ed9858
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 2c1b4ebb3acd3f662de93b9a25fe5553cea05808049f279dcdcf6cdd14180064
    role: context
  - path: data/pathways/fatty-acid-elongation.yaml
    sha256: 12a0faaf2f66547742200ca8a7dcff6cf226651570d13ffb2f8e0c1e828891e8
    role: target
  - path: research/causal_graphs/2026-12-10/fatty-elongation-yeast-sources.json
    sha256: 2cc58e1f18069e8115c8495758f7a569759e12b39731591ff43aac78c06def82
    role: context
  - path: research/causal_graphs/2026-12-10/hundred-and-seventeenth-batch-authority-additions.json
    sha256: 84ed370f2f4a1305957436b47a372e78d391b1ad9d3f04a352b24c5117f2d61a
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 3eef4b6b8ed55f6ed6f021abb4328084d1cc45a408f9d9f9badb2314151668ff
    role: context
targets:
- target_id: gomodel:YeastPathways_FASYN-ELONG2-PWY
  path: data/pathways/fatty-acid-elongation.yaml
  label: fatty acid elongation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/fatty-acid-elongation.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_FASYN-ELONG2-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_FASYN-ELONG2-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_FASYN-ELONG2-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_FASYN-ELONG2-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_FASYN-ELONG2-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_FASYN-ELONG2-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8341 passed, 3 skipped, 22 warnings in 3272.53s (0:54:32) ===========
  target_ids:
  - gomodel:YeastPathways_FASYN-ELONG2-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_FASYN-ELONG2-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_FASYN-ELONG2-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Twelve Rhea mappings added and ten existing protein mappings refreshed
    to inspected per-entry originals; all unrelated parsed rows preserved.
  target_ids:
  - gomodel:YeastPathways_FASYN-ELONG2-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch117/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch117/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 70 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_FASYN-ELONG2-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_FASYN-ELONG2-PWY
evidence:
- evidence_id: native
  kind: database
  reference: Pinned Noctua archive; exact UniProt entries; ChEBI255 and Rhea142
  locator: selected-source-files.json; draft-report.json; quote-checks.json; draft-identifier-check.json;
    draft-reading-receipt.json
  summary: Five fresh UniProt entries replace all historical bulk-response references
    and locators. Whole ACP states remain distinct from reactive amino-acid fragments;
    seven experimental qualifications preserve the alpha6beta6 structural assembly,
    FMN observation and TES1 GFP preparation. The 2007 structure is available only
    as selected author-uploaded web text.
  accessed_at: '2026-12-14T17:23:36Z'
  support: supports
- evidence_id: chemistry
  kind: record_content
  reference: gomodel:YeastPathways_FASYN-ELONG2-PWY
  locator: formal-chemistry-proof.json; rhea-reading-receipt.json; rhea-chemical-authority.json;
    source-authority-additions.json
  summary: Eight record-scoped ACP or thioesterase activities have exact Rhea roles
    and independently balanced element, charge, acyl-remainder and carrier-backbone
    bookkeeping. The terminal palmitoyl-ACP transfer retains four explicit source
    coefficients but is excluded from this balance claim because the carrier representation
    differs.
  accessed_at: '2026-12-14T17:23:36Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:10092594,17448991,9388293,8412701
  locator: Selected primary text and figure reading receipts; quote-checks.json; retained
    original files and author-uploaded web-text response captures
  summary: TES1 original PDF scientific text was read, including the recombinant MBP
    fusion decanoyl-CoA assay and GFP localization. FAS structure selected Results,
    pathway discussion and Methods were inspected through author-uploaded web text.
    CEM1 and OAR1 primary evidence remains indexed-abstract scope; no purified mitochondrial
    turnover or modern residue mapping is asserted.
  accessed_at: '2026-12-14T17:23:36Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/fatty-acid-elongation.yaml; pages/records/gomodel_YeastPathways_FASYN-ELONG2-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T17:23:36Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 70 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/fatty-elongation-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-14T17:23:36Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: formal-chemistry
  area: graph
  topic: Directional reactions and carrier-state bookkeeping
  outcome: supported
  summary: Eight record-scoped ACP or thioesterase activities have exact Rhea roles
    and independently balanced element, charge, acyl-remainder and carrier-backbone
    bookkeeping. The terminal palmitoyl-ACP transfer retains four explicit source
    coefficients but is excluded from this balance claim because the carrier representation
    differs.
  evidence_ids:
  - chemistry
  target_ids:
  - gomodel:YeastPathways_FASYN-ELONG2-PWY
- assessment_id: identity
  area: identity
  topic: Source identity and experimental preparation scope
  outcome: supported
  summary: Five fresh UniProt entries replace all historical bulk-response references
    and locators. Whole ACP states remain distinct from reactive amino-acid fragments;
    seven experimental qualifications preserve the alpha6beta6 structural assembly,
    FMN observation and TES1 GFP preparation. The 2007 structure is available only
    as selected author-uploaded web text.
  evidence_ids:
  - native
  - primary
  target_ids:
  - gomodel:YeastPathways_FASYN-ELONG2-PWY
- assessment_id: coverage
  area: completeness
  topic: Compartment-specific pathway coverage
  outcome: unknown
  summary: The mitochondrial CEM1/OAR1 branch remains a two-step source-assigned fragment.
    TES1 palmitoyl-specific turnover is not established by the inspected decanoyl-CoA
    assay, and a FAS beta-subunit NADH catalytic cross-reference conflicts with the
    native NADPH equation. Five unsupported cross-compartment or ancillary synthesis
    links were removed, but these gaps prevent a complete scientific pass.
  evidence_ids:
  - native
  - chemistry
  - primary
  target_ids:
  - gomodel:YeastPathways_FASYN-ELONG2-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_FASYN-ELONG2-PWY
  evidence_ids:
  - projection
findings:
- finding_id: branch-and-specificity-gaps
  issue_key: fatty-elongation-20261213-branch-specificity
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: Mitochondrial branch and source-specific catalytic assignments remain incomplete
  description: The mitochondrial CEM1/OAR1 branch remains a two-step source-assigned
    fragment. TES1 palmitoyl-specific turnover is not established by the inspected
    decanoyl-CoA assay, and a FAS beta-subunit NADH catalytic cross-reference conflicts
    with the native NADPH equation. Five unsupported cross-compartment or ancillary
    synthesis links were removed, but these gaps prevent a complete scientific pass.
  target_ids:
  - gomodel:YeastPathways_FASYN-ELONG2-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/fatty-acid-elongation.yaml
    role: maintained pathway record
  field_paths:
  - mechanistic_edges
  - references
  evidence_ids:
  - native
  - chemistry
  - primary
  normalization_reason: Formal reaction balance and source assignment do not independently
    establish a complete organism-specific pathway or substrate/cofactor specificity.
actions:
- action_id: resolve-branch-and-specificity
  description: Inspect organism-specific mitochondrial cycle evidence and complete
    supported native activities; find TES1 substrate-specific evidence or narrow its
    assigned reaction; reconcile the FAS beta-subunit NADH cross-reference against
    the original NADPH enzyme evidence.
  finding_ids:
  - branch-and-specificity-gaps
  target_ids:
  - gomodel:YeastPathways_FASYN-ELONG2-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/fatty-acid-elongation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Preserve cytosolic, mitochondrial and peroxisomal distinctions and exact experimental
    preparations.
  - Resolve or explicitly narrow each unsupported catalytic assignment using inspected
    primary or traceable structured evidence.
  - Save supported changes through native history, run required gates, inspect generated
    projections and persist a successor scientific assessment.
limitations:
- Agent self-review, not independent or human approval.
- Mitochondrial CEM1/OAR1 is a two-step source-assigned fragment, not a complete independently
  characterized mitochondrial cycle.
- TES1 palmitoyl-specific turnover remains a database assignment; the inspected recombinant
  assay used decanoyl-CoA. Its ancillary branch is not claimed to be fatty-acid synthesis.
- The FAS beta-subunit NADH catalytic cross-reference conflicts with the native NADPH
  equation and other inspected evidence.
- The 2007 structure is available as selected author-uploaded web text only; no uninspected
  supplementary methods or modern residue mapping is claimed.
- Historical UniProt batch bytes were not recovered; fresh per-entry originals replace
  every affected reference, edge locator and protein mapping. The old source remains
  preserved in the frozen baseline and curation history.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Distinguish whole ACP and
  CoA intermediate states, add64 explicit source-scoped coefficients and12 Rhea mappings,
  refresh ten protein source locators, and qualify13 experimental preparations. Remove
  five unsupported FAS cross-compartment or ancillary pathway links. Connect the four
  ER elongation steps with chain-range-qualified iteration while preserving incomplete
  mitochondrial coverage, TES1 substrate-specific uncertainty and the FAS cofactor
  annotation conflict.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
native_verdict: evidence_limited
```
