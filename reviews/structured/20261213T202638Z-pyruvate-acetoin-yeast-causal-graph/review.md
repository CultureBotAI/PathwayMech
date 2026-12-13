# Yeast acetoin reaction coefficients and isozyme evidence limits

- Review: 20261213T202638Z-pyruvate-acetoin-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-13T19:40:53Z
- Finished UTC: 2026-12-13T20:26:38Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 89-edge graph has 33 verified material roles, coefficient-two acetaldehyde condensation and 18 shared-acetaldehyde dependencies. Construct-qualified primary evidence supports pyruvate decarboxylation by each of the three PDC isozymes. Six isozyme-specific acetoin side-reaction assignments remain database-scoped and lack resolved individual-catalyst experiments.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 6bee2af582cd6802190b2cedf2f973328d2f9063.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-440 | data/pathways/pyruvate-fermentation-to-acetoin-iii.yaml | maintained | pyruvate fermentation to acetoin III |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-440 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-440 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-440 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-440 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-440 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-440 | ========== 8291 passed, 3 skipped, 12 warnings in 2313.59s (0:38:33) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-440 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-440 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-440 | Seven mapping source locators are refreshed; mapping pairs and all unrelated parsed export rows are preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch100/kgx | passed | True | gomodel:YeastPathways_PWY3O-440 | All 89 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-440 | No whitespace errors. |

## Scientific And Domain Assessments

### Reaction chemistry and causal connections

graph: supported. Targets: gomodel:YeastPathways_PWY3O-440.

All retained material roles have exact directions, coefficients and independently checked chemical balances. Carrier or shared-pool dependencies preserve their stated scope.

### Protein and experimental scope

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-440.

Native sequence identifiers, source annotations and tested preparations are distinguished. E1 assembly or PDC expression qualifiers prevent isolated-monomer or native-strain overclaims.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-440.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### isozyme-carboligation: Individual acetoin-forming isozyme activities remain unresolved

major / open / confirmed; issue key: acetoin-20261212-isozyme-carboligation.

Six retained enables edges assign two acetoin-forming side reactions to each PDC isozyme. UniProt and GO-CAM assert them, but the inspected historical abstracts do not identify each catalyst separately. The newer controlled study tests pyruvate decarboxylation, not carboligation. Additional 1993 and 2025-2026 evidence distinguishes brewer-yeast isozyme preparations and compound-deletion pathway context; it does not resolve the six exact S.cerevisiae catalyst-specific side reactions.

## Recommended Actions And Acceptance Checks

### resolve-carboligation

Inspect catalyst-specific acetoin experiments and exact preparations. Support the six assignments individually or replace unsupported catalyst specificity with an evidence-backed reaction representation while retaining source history.

- Separate PDC isozyme decarboxylation from acetoin carboligation evidence.
- Persist justified changes through native history and save a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_PWY3O-440; UniProtKB:P06169; UniProtKB:P26263; UniProtKB:P16467; RHEA:45484; RHEA:54364; RHEA:54368; protein-reading-receipt.json; native-chemistry-reading-receipt.json; rhea-replay.json; gomodel-replay.json | supports | Exact native model scientific payloads, selected complete UniProt annotations and Rhea equations were inspected. Material roles independently balance in elements and charge; whole carrier classes are not equated with reactive fragments. Historical original-byte recovery limits are recorded. |
| primary | https://pubmed.ncbi.nlm.nih.gov/6383467/; https://pubmed.ncbi.nlm.nih.gov/11141278/; https://doi.org/10.1128/AEM.01675-12; pmid22904058-reading-receipt.json; primary-reading-progress.json | supports | Printed pages 7538-7543, Tables 1-4 and Figure 1 of PMID22904058 distinguish S288C donor genes from CEN.PK assay hosts and directly support individual pyruvate decarboxylases. Historical acetoin abstracts do not identify separate isozyme preparations. |
| additional-isozyme-scope | https://pubmed.ncbi.nlm.nih.gov/8257682/; https://doi.org/10.1007/s12257-025-00255-1; https://pubmed.ncbi.nlm.nih.gov/40473137/; https://doi.org/10.1016/j.biortech.2025.133909; acetoin-isozyme-followup/reading-receipt.json; complete 1993/2025 abstracts; Moon 2026 original PDF pp.131-133, Figure 1 and Tables 2-3; author-institution corrigendum text | supports | The 1993 S.carlsbergensis mixture/alpha4 assay cannot be assigned to all three S.cerevisiae accessions. The 2026 CEN.PK compound-deletion strains and pathway diagram provide Pdc1/Pdc5 context, while the 2025 parent abstract reports PDC disruption; individual carboligation assignments remain unresolved. The inspected corrigendum concerns co-first authorship only. |
| projection | data/pathways/pyruvate-fermentation-to-acetoin-iii.yaml; pages/records/gomodel_YeastPathways_PWY3O-440.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 89 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/pyruvate-acetoin-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- All 6 isozyme-specific acetoin side-reaction assignments remain database-scoped; historical abstracts do not resolve the individual catalysts.
- Acetoin absolute stereochemistry and condition-specific fluxes remain unassigned.
- Two GO-CAM part_of facts have no evidence individual.
- PDC5/PDC6 cofactor and selected residue annotations are based on similarity; this is not direct occupancy evidence.
- The 2026 study was inspected only for the abstract, selected original pages 131-133, Figure 1 and Tables 2-3; the 2025 parent was abstract-only. Compound-deletion phenotypes do not isolate each catalyst, and bacterial engineered ALDC stereospecificity is not transferred to native PDC.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Verify 52 material roles, refine whole lipoyl-carrier identities, add 18 causal or compartment edges, qualify E1 assembly and PDC assay constructs, and retain unresolved acetoin isozyme assignments.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T202638Z-pyruvate-acetoin-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Yeast acetoin reaction coefficients and isozyme evidence limits
started_at: '2026-12-13T19:40:53Z'
finished_at: '2026-12-13T20:26:38Z'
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
summary: The 89-edge graph has 33 verified material roles, coefficient-two acetaldehyde
  condensation and 18 shared-acetaldehyde dependencies. Construct-qualified primary
  evidence supports pyruvate decarboxylation by each of the three PDC isozymes. Six
  isozyme-specific acetoin side-reaction assignments remain database-scoped and lack
  resolved individual-catalyst experiments.
source:
  git_revision: 6bee2af582cd6802190b2cedf2f973328d2f9063
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 496a7f9ef88e99a8a5eac8f1604faaae9849b75210e8b45974537d26ff16a694
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: aeb1b1afa69d64ffcbcf10f0ac953d09f1f9501261ccd5ad7cc464d7af5c71a5
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 10ad69a05cb4345e38845aca1f22b771b3eb5405a2df76b3cb55a1acb9269889
    role: context
  - path: data/pathways/pyruvate-fermentation-to-acetoin-iii.yaml
    sha256: 942ba19eb6b3d87e44c6e5a8f5008ce87adac2ec00caa8b8fed48fcf9bb3c5a8
    role: target
  - path: research/causal_graphs/2026-12-10/hundredth-batch-authority-additions.json
    sha256: 0d3708cd90032826e09500ca3e185e262ed6723c2c19be94f5d2e6435d38ab70
    role: context
  - path: research/causal_graphs/2026-12-10/pyruvate-acetoin-yeast-sources.json
    sha256: 96a2b940e685bdd31015bc2973c1fa2b6a14df6cc3a3bfd7263d7e84dae4f63e
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY3O-440
  path: data/pathways/pyruvate-fermentation-to-acetoin-iii.yaml
  label: pyruvate fermentation to acetoin III
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/pyruvate-fermentation-to-acetoin-iii.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-440
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8291 passed, 3 skipped, 12 warnings in 2313.59s (0:38:33) ===========
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Seven mapping source locators are refreshed; mapping pairs and all unrelated
    parsed export rows are preserved.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch100/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch100/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 89 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_PWY3O-440; UniProtKB:P06169; UniProtKB:P26263;
    UniProtKB:P16467; RHEA:45484; RHEA:54364; RHEA:54368
  locator: protein-reading-receipt.json; native-chemistry-reading-receipt.json; rhea-replay.json;
    gomodel-replay.json
  summary: Exact native model scientific payloads, selected complete UniProt annotations
    and Rhea equations were inspected. Material roles independently balance in elements
    and charge; whole carrier classes are not equated with reactive fragments. Historical
    original-byte recovery limits are recorded.
  accessed_at: '2026-12-13T20:26:38Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/6383467/; https://pubmed.ncbi.nlm.nih.gov/11141278/;
    https://doi.org/10.1128/AEM.01675-12
  locator: pmid22904058-reading-receipt.json; primary-reading-progress.json
  summary: Printed pages 7538-7543, Tables 1-4 and Figure 1 of PMID22904058 distinguish
    S288C donor genes from CEN.PK assay hosts and directly support individual pyruvate
    decarboxylases. Historical acetoin abstracts do not identify separate isozyme
    preparations.
  accessed_at: '2026-12-13T20:26:38Z'
  support: supports
- evidence_id: additional-isozyme-scope
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/8257682/; https://doi.org/10.1007/s12257-025-00255-1;
    https://pubmed.ncbi.nlm.nih.gov/40473137/; https://doi.org/10.1016/j.biortech.2025.133909
  locator: acetoin-isozyme-followup/reading-receipt.json; complete 1993/2025 abstracts;
    Moon 2026 original PDF pp.131-133, Figure 1 and Tables 2-3; author-institution
    corrigendum text
  summary: The 1993 S.carlsbergensis mixture/alpha4 assay cannot be assigned to all
    three S.cerevisiae accessions. The 2026 CEN.PK compound-deletion strains and pathway
    diagram provide Pdc1/Pdc5 context, while the 2025 parent abstract reports PDC
    disruption; individual carboligation assignments remain unresolved. The inspected
    corrigendum concerns co-first authorship only.
  accessed_at: '2026-12-13T20:26:38Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/pyruvate-fermentation-to-acetoin-iii.yaml; pages/records/gomodel_YeastPathways_PWY3O-440.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-13T20:26:38Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 89 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/pyruvate-acetoin-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-13T20:26:38Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: chemistry
  area: graph
  topic: Reaction chemistry and causal connections
  outcome: supported
  summary: All retained material roles have exact directions, coefficients and independently
    checked chemical balances. Carrier or shared-pool dependencies preserve their
    stated scope.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- assessment_id: scope
  area: evidence
  topic: Protein and experimental scope
  outcome: supported
  summary: Native sequence identifiers, source annotations and tested preparations
    are distinguished. E1 assembly or PDC expression qualifiers prevent isolated-monomer
    or native-strain overclaims.
  evidence_ids:
  - native
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
  evidence_ids:
  - projection
findings:
- finding_id: isozyme-carboligation
  issue_key: acetoin-20261212-isozyme-carboligation
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Individual acetoin-forming isozyme activities remain unresolved
  description: Six retained enables edges assign two acetoin-forming side reactions
    to each PDC isozyme. UniProt and GO-CAM assert them, but the inspected historical
    abstracts do not identify each catalyst separately. The newer controlled study
    tests pyruvate decarboxylation, not carboligation. Additional 1993 and 2025-2026
    evidence distinguishes brewer-yeast isozyme preparations and compound-deletion
    pathway context; it does not resolve the six exact S.cerevisiae catalyst-specific
    side reactions.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
  field_paths:
  - mechanistic_edges[edge-014]
  - mechanistic_edges[edge-034]
  - mechanistic_edges[edge-045]
  - mechanistic_edges[edge-056]
  - mechanistic_edges[edge-062]
  - mechanistic_edges[edge-069]
  evidence_ids:
  - native
  - primary
  - additional-isozyme-scope
  normalization_reason: Individual catalyst support is unresolved for six mechanistic
    assignments, despite supported reaction chemistry.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/pyruvate-fermentation-to-acetoin-iii.yaml
    role: maintained pathway record
actions:
- action_id: resolve-carboligation
  description: Inspect catalyst-specific acetoin experiments and exact preparations.
    Support the six assignments individually or replace unsupported catalyst specificity
    with an evidence-backed reaction representation while retaining source history.
  finding_ids:
  - isozyme-carboligation
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/pyruvate-fermentation-to-acetoin-iii.yaml
    role: maintained pathway record
  acceptance_checks:
  - Separate PDC isozyme decarboxylation from acetoin carboligation evidence.
  - Persist justified changes through native history and save a successor scientific
    review.
limitations:
- Agent self-review, not independent or human approval.
- All 6 isozyme-specific acetoin side-reaction assignments remain database-scoped;
  historical abstracts do not resolve the individual catalysts.
- Acetoin absolute stereochemistry and condition-specific fluxes remain unassigned.
- Two GO-CAM part_of facts have no evidence individual.
- PDC5/PDC6 cofactor and selected residue annotations are based on similarity; this
  is not direct occupancy evidence.
- The 2026 study was inspected only for the abstract, selected original pages 131-133,
  Figure 1 and Tables 2-3; the 2025 parent was abstract-only. Compound-deletion phenotypes
  do not isolate each catalyst, and bacterial engineered ALDC stereospecificity is
  not transferred to native PDC.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Verify 52 material roles,
  refine whole lipoyl-carrier identities, add 18 causal or compartment edges, qualify
  E1 assembly and PDC assay constructs, and retain unresolved acetoin isozyme assignments.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
native_verdict: evidence_limited
```
