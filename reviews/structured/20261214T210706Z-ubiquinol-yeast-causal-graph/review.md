# Scientific self-review of Ubiquinol-6 biosynthesis from 4-hydroxybenzoate

- Review: 20261214T210706Z-ubiquinol-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T20:17:28Z
- Finished UTC: 2026-12-14T21:07:06Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

57-edge yeast CoQ graph has corrected chemistry and evidence scopes but retains an unresolved C1 region.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 107d293c779152d0c68c45a911bd7f99ee53f38e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| WikiPathways:WP287 | data/pathways/ubiquinol-6-biosynthesis-from-4-hydroxybenzoate.yaml | maintained | Ubiquinol-6 biosynthesis from 4-hydroxybenzoate |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | WikiPathways:WP287 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | WikiPathways:WP287 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | WikiPathways:WP287 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | WikiPathways:WP287 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | WikiPathways:WP287 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | WikiPathways:WP287 | ========== 8341 passed, 3 skipped, 22 warnings in 2401.53s (0:40:01) =========== |
| just lint | passed | True | WikiPathways:WP287 | All checks passed. |
| just render-pages | passed | True | WikiPathways:WP287 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | WikiPathways:WP287 | Thirteen exact protein mapping pairs retained with refreshed original-source locators; all other parsed rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch125/kgx | passed | True | WikiPathways:WP287 | All 57 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | WikiPathways:WP287 | No whitespace errors. |

## Scientific And Domain Assessments

### Formal chemistry and causal boundaries

graph: supported. Targets: WikiPathways:WP287.

Eight represented CoQ equations balance after correcting 4-hydroxybenzoate, adding the two-electron C5 ferredoxin pair and using a paired Coq7 hydrogen acceptor. Four undisputed material connections were added. Formal balance does not validate the historical C1 model.

### Exact source and protein identity

identity: supported. Targets: WikiPathways:WP287.

All26 reference bindings are hash-verified; GPML geometry, 5 target-specific SGD/UniProt mappings and exact chemical authority were inspected. Historical and refreshed source versions remain distinct.

### Pathway coverage and unresolved evidence

completeness: unknown. Targets: WikiPathways:WP287.

Yeast genetic/mitochondrial assays, recombinant MBP-Coq6 FAD measurements, heterologous yeast-Coq4 oxidative decarboxylation and ancestral tetrapod reconstruction retain distinct scope. The unsupported direct yeast-Coq6 C1 edge was removed.

### Native and generated agreement

representation: supported. Targets: WikiPathways:WP287.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### c1-mechanism: Native yeast C1 chemistry and ordering remain unresolved

major / open / confirmed; issue key: ubiquinol-20261213-c1-mechanism.

The retained diagram separates decarboxylation and NADPH-coupled C1 hydroxylation. Inspected yeast-Coq4 heterologous oxidative-decarboxylation evidence challenges that model, while the separate-step reconstruction uses ancestral tetrapod proteins and short-chain analogs. Neither establishes native yeast hexaprenyl chemistry, direct donor or order. Removing the unsupported Coq6 catalyst does not close this pathway gap.

## Recommended Actions And Acceptance Checks

### resolve-native-c1

Inspect direct native yeast or validated yeast-protein substrate/product and donor experiments; resolve whether oxidative decarboxylation replaces the two historical steps, preserving issued source IDs and explicit conflicts.

- Retain original source and distinguish yeast protein assays from ancestral or heterologous inferences.
- Document exact substrate, product, electron donor and construct; do not infer step order from pathway layout.
- Apply supported changes through native history and save a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | WikiPathways, UniProt, Rhea142, ChEBI255; private-source-bindings.json; gpml-replay.json; source-reading-progress.json | supports | All26 reference bindings are hash-verified; GPML geometry, 5 target-specific SGD/UniProt mappings and exact chemical authority were inspected. Historical and refreshed source versions remain distinct. |
| chemistry | WikiPathways:WP287; draft-formal-chemistry-check.json; private-checks.json | supports | Eight represented CoQ equations balance after correcting 4-hydroxybenzoate, adding the two-electron C5 ferredoxin pair and using a paired Coq7 hydrogen acceptor. Four undisputed material connections were added. Formal balance does not validate the historical C1 model. |
| primary | PMID:38295803,38425362,26808124,21944752,10419476,9083049,16624818; primary-reading receipts; selected originals and derived primary text | supports | Yeast genetic/mitochondrial assays, recombinant MBP-Coq6 FAD measurements, heterologous yeast-Coq4 oxidative decarboxylation and ancestral tetrapod reconstruction retain distinct scope. The unsupported direct yeast-Coq6 C1 edge was removed. |
| projection | data/pathways/ubiquinol-6-biosynthesis-from-4-hydroxybenzoate.yaml; pages/records/WikiPathways_WP287.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 57 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/ubiquinol-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Original source bytes, derived web renderings and indexed abstracts are explicitly distinguished.
- Drive publication is pending until a successful receipt; retrieval failures do not establish source absence.
- The historical C1 sequence remains scientifically unresolved; the unsupported direct yeast-Coq6 C1 edge was removed.
- Ancestral tetrapod reconstruction and heterologous yeast-Coq4 experiments do not directly resolve native yeast hexaprenyl reaction order.
- The original September GPML object was not recovered; a separately versioned October official GPML was replayed.
- Mg/iron inference, FAD binding and consumed electron carriers have different evidence scopes.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Correct ionic endpoints and material coefficients in13 yeast reactions; add eight material handoffs and Pah1 inhibition; remove unsupported yeast-Coq6 C1 catalysis while preserving the unresolved model and exact evidence boundaries.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T210706Z-ubiquinol-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Ubiquinol-6 biosynthesis from 4-hydroxybenzoate
started_at: '2026-12-14T20:17:28Z'
finished_at: '2026-12-14T21:07:06Z'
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
summary: 57-edge yeast CoQ graph has corrected chemistry and evidence scopes but retains
  an unresolved C1 region.
source:
  git_revision: 107d293c779152d0c68c45a911bd7f99ee53f38e
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 49621e6342ab2be09c45166e21287ecf8878b9b51d3d7844be96643e47c9fde4
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 6b42b9167bd92cd0a999aa491ae053c571c0a4603902bd643f2339f1d2b4422e
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 7b84a91f7d80e63a3fba2e9de3b7a93c6737e20ad6b10d60fa22851317a0a18d
    role: context
  - path: data/pathways/ubiquinol-6-biosynthesis-from-4-hydroxybenzoate.yaml
    sha256: 329ade62019e0aae3dfd532a630dd551e1611b1bd8c83bec94439903216cd4a7
    role: target
  - path: research/causal_graphs/2026-12-10/hundred-and-twenty-fifth-batch-authority-additions.json
    sha256: 576cf60439cf079ac8391eef14a23c46f596567bff1cc2c36e50aee8dd883607
    role: context
  - path: research/causal_graphs/2026-12-10/ubiquinol-yeast-sources.json
    sha256: 6677d3cb0d6f549ce80881dc13d2ebe02d384f814e984885e7ca8e9e94dbf958
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 3eef4b6b8ed55f6ed6f021abb4328084d1cc45a408f9d9f9badb2314151668ff
    role: context
targets:
- target_id: WikiPathways:WP287
  path: data/pathways/ubiquinol-6-biosynthesis-from-4-hydroxybenzoate.yaml
  label: Ubiquinol-6 biosynthesis from 4-hydroxybenzoate
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ubiquinol-6-biosynthesis-from-4-hydroxybenzoate.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - WikiPathways:WP287
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP287
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP287
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP287
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP287
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP287
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8341 passed, 3 skipped, 22 warnings in 2401.53s (0:40:01) ===========
  target_ids:
  - WikiPathways:WP287
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - WikiPathways:WP287
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - WikiPathways:WP287
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Thirteen exact protein mapping pairs retained with refreshed original-source
    locators; all other parsed rows preserved.
  target_ids:
  - WikiPathways:WP287
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch125/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch125/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 57 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - WikiPathways:WP287
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - WikiPathways:WP287
evidence:
- evidence_id: native
  kind: database
  reference: WikiPathways, UniProt, Rhea142, ChEBI255
  locator: private-source-bindings.json; gpml-replay.json; source-reading-progress.json
  summary: All26 reference bindings are hash-verified; GPML geometry, 5 target-specific
    SGD/UniProt mappings and exact chemical authority were inspected. Historical and
    refreshed source versions remain distinct.
  accessed_at: '2026-12-14T21:07:06Z'
  support: supports
- evidence_id: chemistry
  kind: record_content
  reference: WikiPathways:WP287
  locator: draft-formal-chemistry-check.json; private-checks.json
  summary: Eight represented CoQ equations balance after correcting 4-hydroxybenzoate,
    adding the two-electron C5 ferredoxin pair and using a paired Coq7 hydrogen acceptor.
    Four undisputed material connections were added. Formal balance does not validate
    the historical C1 model.
  accessed_at: '2026-12-14T21:07:06Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:38295803,38425362,26808124,21944752,10419476,9083049,16624818
  locator: primary-reading receipts; selected originals and derived primary text
  summary: Yeast genetic/mitochondrial assays, recombinant MBP-Coq6 FAD measurements,
    heterologous yeast-Coq4 oxidative decarboxylation and ancestral tetrapod reconstruction
    retain distinct scope. The unsupported direct yeast-Coq6 C1 edge was removed.
  accessed_at: '2026-12-14T21:07:06Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/ubiquinol-6-biosynthesis-from-4-hydroxybenzoate.yaml; pages/records/WikiPathways_WP287.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T21:07:06Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 57 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/ubiquinol-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-14T21:07:06Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: chemistry
  area: graph
  topic: Formal chemistry and causal boundaries
  outcome: supported
  summary: Eight represented CoQ equations balance after correcting 4-hydroxybenzoate,
    adding the two-electron C5 ferredoxin pair and using a paired Coq7 hydrogen acceptor.
    Four undisputed material connections were added. Formal balance does not validate
    the historical C1 model.
  evidence_ids:
  - chemistry
  - primary
  target_ids:
  - WikiPathways:WP287
- assessment_id: identity
  area: identity
  topic: Exact source and protein identity
  outcome: supported
  summary: All26 reference bindings are hash-verified; GPML geometry, 5 target-specific
    SGD/UniProt mappings and exact chemical authority were inspected. Historical and
    refreshed source versions remain distinct.
  evidence_ids:
  - native
  target_ids:
  - WikiPathways:WP287
- assessment_id: coverage
  area: completeness
  topic: Pathway coverage and unresolved evidence
  outcome: unknown
  summary: Yeast genetic/mitochondrial assays, recombinant MBP-Coq6 FAD measurements,
    heterologous yeast-Coq4 oxidative decarboxylation and ancestral tetrapod reconstruction
    retain distinct scope. The unsupported direct yeast-Coq6 C1 edge was removed.
  evidence_ids:
  - native
  - primary
  target_ids:
  - WikiPathways:WP287
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - WikiPathways:WP287
  evidence_ids:
  - projection
findings:
- finding_id: c1-mechanism
  issue_key: ubiquinol-20261213-c1-mechanism
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Native yeast C1 chemistry and ordering remain unresolved
  description: The retained diagram separates decarboxylation and NADPH-coupled C1
    hydroxylation. Inspected yeast-Coq4 heterologous oxidative-decarboxylation evidence
    challenges that model, while the separate-step reconstruction uses ancestral tetrapod
    proteins and short-chain analogs. Neither establishes native yeast hexaprenyl
    chemistry, direct donor or order. Removing the unsupported Coq6 catalyst does
    not close this pathway gap.
  target_ids:
  - WikiPathways:WP287
  field_paths:
  - mechanistic_edges
  - description
  - references
  evidence_ids:
  - native
  - chemistry
  - primary
  normalization_reason: A balanced historical source model cannot substitute for exact
    organism- and substrate-scoped mechanistic support.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ubiquinol-6-biosynthesis-from-4-hydroxybenzoate.yaml
    role: maintained pathway record
actions:
- action_id: resolve-native-c1
  description: Inspect direct native yeast or validated yeast-protein substrate/product
    and donor experiments; resolve whether oxidative decarboxylation replaces the
    two historical steps, preserving issued source IDs and explicit conflicts.
  finding_ids:
  - c1-mechanism
  target_ids:
  - WikiPathways:WP287
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ubiquinol-6-biosynthesis-from-4-hydroxybenzoate.yaml
    role: maintained pathway record
  acceptance_checks:
  - Retain original source and distinguish yeast protein assays from ancestral or
    heterologous inferences.
  - Document exact substrate, product, electron donor and construct; do not infer
    step order from pathway layout.
  - Apply supported changes through native history and save a successor scientific
    review.
limitations:
- Agent self-review, not independent or human approval.
- Original source bytes, derived web renderings and indexed abstracts are explicitly
  distinguished.
- Drive publication is pending until a successful receipt; retrieval failures do not
  establish source absence.
- The historical C1 sequence remains scientifically unresolved; the unsupported direct
  yeast-Coq6 C1 edge was removed.
- Ancestral tetrapod reconstruction and heterologous yeast-Coq4 experiments do not
  directly resolve native yeast hexaprenyl reaction order.
- The original September GPML object was not recovered; a separately versioned October
  official GPML was replayed.
- Mg/iron inference, FAD binding and consumed electron carriers have different evidence
  scopes.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Correct ionic endpoints and
  material coefficients in13 yeast reactions; add eight material handoffs and Pah1
  inhibition; remove unsupported yeast-Coq6 C1 catalysis while preserving the unresolved
  model and exact evidence boundaries.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
