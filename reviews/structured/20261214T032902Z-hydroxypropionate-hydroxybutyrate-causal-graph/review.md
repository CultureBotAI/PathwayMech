# Hydroxypropionate/hydroxybutyrate carbon fixation: native and recombinant enzyme scope

- Review: 20261214T032902Z-hydroxypropionate-hydroxybutyrate-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T02:36:38Z
- Finished UTC: 2026-12-14T03:29:02Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The164-edge M. sedula graph now encodes78 material coefficients,11 assembly counts and51 endpoint qualifiers. Exact deposited carboxylase CDS identities resolve the database naming conflict. Native and recombinant assembly estimates, alternative enzyme activities and cofactor annotations remain explicitly scoped.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 138d3e628cc5e6184bebfd46bf18f3c9f293bd09.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-5789 | data/pathways/hydroxypropionate-hydroxybutyrate-cycle.yaml | maintained | 3-hydroxypropanoate/4-hydroxybutanate cycle |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY-5789 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-5789 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-5789 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-5789 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY-5789 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY-5789 | ========== 8294 passed, 3 skipped, 12 warnings in 3115.10s (0:51:55) =========== |
| just lint | passed | True | MetaCyc:PWY-5789 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY-5789 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY-5789 | All ten existing protein mappings and all unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch106/kgx | passed | True | MetaCyc:PWY-5789 | All 164 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY-5789 | No whitespace errors. |

## Scientific And Domain Assessments

### Directed material and assembly coefficients

graph: supported. Targets: MetaCyc:PWY-5789.

This record contains 17 local reactions and 164 edges, with 78 explicit material coefficients and 11 preparation-specific assembly coefficients. Directed source roles and the recorded chemical-form or carrier limits are preserved; formal balance does not establish measured physiological flux.

### Native, recombinant, extract and inferred evidence

evidence: supported. Targets: MetaCyc:PWY-5789.

The 51 endpoint qualifiers preserve native and recombinant preparations, alternative enzyme activities and assay-specific cofactor evidence. MCR locus/purification conflicts and preparation-dependent Msed assembly estimates remain explicit.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-5789.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:PWY-5789; exact Rhea, KEGG, MetaCyc, ChEBI and UniProt source objects; native-scientific-reading-receipt.json; sequence-chemistry-reading-receipt.json; material-coefficient-plan.json; baseline-record-reading-receipt.json | supports | Complete selected baselines and generated projections read. Native scientific fields, selected issuer identities and directed reaction roles inspected; exact sequence and source hashes checked. |
| primary | https://doi.org/10.1046/j.1432-1033.2003.03434.x; PMID-specific complete-main reading receipts and exact edge locators | supports | Selected full primary main texts, tables and captions inspected. Explicit construct, strain, assay, oligomer and cofactor limits are retained; figure-pixel reading is limited to the separately recorded images. |
| projection | data/pathways/hydroxypropionate-hydroxybutyrate-cycle.yaml; pages/records/MetaCyc_PWY-5789.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 164 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/hydroxypropionate-hydroxybutyrate-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Final scientific assessment must be saved only after maintained application, generated projection reading, required gates and full suite.
- The2016 MCR locus and purification descriptions conflict internally; its trimer estimate is not silently transferred to the native enzyme.
- Msed2001 and Msed1424 oligomer estimates differ across recombinant preparations; no universal count is established.
- The2007 Science full text was not acquired. Later protein experiments and native FAD/iron-sulfur annotations are distinguished.
- Proteomic/kinetic contribution estimates and model-derived control predictions are not native flux or knockout measurements.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Encode145 material coefficients and11 preparation-specific assembly counts. Preserve all280 original triples and ten mappings; strengthen primary evidence, correct purification and stale annotation claims, and separate native, recombinant, extract and inferred functions.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T032902Z-hydroxypropionate-hydroxybutyrate-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'Hydroxypropionate/hydroxybutyrate carbon fixation: native and recombinant
  enzyme scope'
started_at: '2026-12-14T02:36:38Z'
finished_at: '2026-12-14T03:29:02Z'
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
summary: The164-edge M. sedula graph now encodes78 material coefficients,11 assembly
  counts and51 endpoint qualifiers. Exact deposited carboxylase CDS identities resolve
  the database naming conflict. Native and recombinant assembly estimates, alternative
  enzyme activities and cofactor annotations remain explicitly scoped.
source:
  git_revision: 138d3e628cc5e6184bebfd46bf18f3c9f293bd09
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 1770d8e79533c12a76ec91dde25c39d4c0f99f5026a096e5e0d7d1e4c93504ba
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 002627dbcd699eb32e8fd4b0ac227f503173d48d824ab880a2353af6d95e6d48
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: c45701a0915b598520699f180426a808e1ae96ba402e5ba09188c72df131e44f
    role: context
  - path: data/pathways/hydroxypropionate-hydroxybutyrate-cycle.yaml
    sha256: bc247af2e93c821230d5fb508862982cc0eb0601268d40724ab51e8e371ba7b0
    role: target
  - path: research/causal_graphs/2026-12-10/hundred-and-sixth-batch-authority-additions.json
    sha256: ec03342f261d5530bee3f2eb8f6615d7f1c12041090551ce3fcbe90d653abcae
    role: context
  - path: research/causal_graphs/2026-12-10/hydroxypropionate-hydroxybutyrate-sources.json
    sha256: 258744182f9f355ef49a388b6ad1c289951e3d533b70bd19ec44423e14a16f78
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY-5789
  path: data/pathways/hydroxypropionate-hydroxybutyrate-cycle.yaml
  label: 3-hydroxypropanoate/4-hydroxybutanate cycle
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/hydroxypropionate-hydroxybutyrate-cycle.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-5789
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5789
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5789
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5789
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5789
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5789
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8294 passed, 3 skipped, 12 warnings in 3115.10s (0:51:55) ===========
  target_ids:
  - MetaCyc:PWY-5789
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY-5789
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY-5789
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All ten existing protein mappings and all unrelated parsed export rows
    preserved.
  target_ids:
  - MetaCyc:PWY-5789
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch106/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch106/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 164 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY-5789
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-5789
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:PWY-5789; exact Rhea, KEGG, MetaCyc, ChEBI and UniProt source
    objects
  locator: native-scientific-reading-receipt.json; sequence-chemistry-reading-receipt.json;
    material-coefficient-plan.json; baseline-record-reading-receipt.json
  summary: Complete selected baselines and generated projections read. Native scientific
    fields, selected issuer identities and directed reaction roles inspected; exact
    sequence and source hashes checked.
  accessed_at: '2026-12-14T03:29:02Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: https://doi.org/10.1046/j.1432-1033.2003.03434.x
  locator: PMID-specific complete-main reading receipts and exact edge locators
  summary: Selected full primary main texts, tables and captions inspected. Explicit
    construct, strain, assay, oligomer and cofactor limits are retained; figure-pixel
    reading is limited to the separately recorded images.
  accessed_at: '2026-12-14T03:29:02Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/hydroxypropionate-hydroxybutyrate-cycle.yaml; pages/records/MetaCyc_PWY-5789.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T03:29:02Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 164 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/hydroxypropionate-hydroxybutyrate-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-14T03:29:02Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: reaction-roles
  area: graph
  topic: Directed material and assembly coefficients
  outcome: supported
  summary: This record contains 17 local reactions and 164 edges, with 78 explicit
    material coefficients and 11 preparation-specific assembly coefficients. Directed
    source roles and the recorded chemical-form or carrier limits are preserved; formal
    balance does not establish measured physiological flux.
  evidence_ids:
  - native
  - primary
  target_ids:
  - MetaCyc:PWY-5789
- assessment_id: experimental-scope
  area: evidence
  topic: Native, recombinant, extract and inferred evidence
  outcome: supported
  summary: The 51 endpoint qualifiers preserve native and recombinant preparations,
    alternative enzyme activities and assay-specific cofactor evidence. MCR locus/purification
    conflicts and preparation-dependent Msed assembly estimates remain explicit.
  evidence_ids:
  - native
  - primary
  target_ids:
  - MetaCyc:PWY-5789
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY-5789
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Final scientific assessment must be saved only after maintained application, generated
  projection reading, required gates and full suite.
- The2016 MCR locus and purification descriptions conflict internally; its trimer
  estimate is not silently transferred to the native enzyme.
- Msed2001 and Msed1424 oligomer estimates differ across recombinant preparations;
  no universal count is established.
- The2007 Science full text was not acquired. Later protein experiments and native
  FAD/iron-sulfur annotations are distinguished.
- Proteomic/kinetic contribution estimates and model-derived control predictions are
  not native flux or knockout measurements.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Encode145 material coefficients
  and11 preparation-specific assembly counts. Preserve all280 original triples and
  ten mappings; strengthen primary evidence, correct purification and stale annotation
  claims, and separate native, recombinant, extract and inferred functions.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
