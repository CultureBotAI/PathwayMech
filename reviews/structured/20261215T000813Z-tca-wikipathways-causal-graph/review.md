# Scientific self-review of TCA cycle - detailed

- Review: 20261215T000813Z-tca-wikipathways-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T23:17:18Z
- Finished UTC: 2026-12-15T00:08:13Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 121-edge microbial graph has exact source bindings and scoped causal support. The nine-event yeast TCA core is represented at the source pathway level with assembled catalysts and exact material roles. This pooled isoenzyme diagram does not establish one exclusive compartmental realization or a transport network.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 883c9f39848def85955b6fd1e14c25b887eb9e61.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| WikiPathways:WP296 | data/pathways/tca-cycle-detailed.yaml | maintained | TCA cycle - detailed |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | WikiPathways:WP296 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | WikiPathways:WP296 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | WikiPathways:WP296 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | WikiPathways:WP296 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | WikiPathways:WP296 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | WikiPathways:WP296 | ========== 8344 passed, 3 skipped, 22 warnings in 2482.26s (0:41:22) =========== |
| just lint | passed | True | WikiPathways:WP296 | All checks passed. |
| just render-pages | passed | True | WikiPathways:WP296 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | WikiPathways:WP296 | All21 exact source mappings and all other parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch130/kgx | passed | True | WikiPathways:WP296 | All 121 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | WikiPathways:WP296 | No whitespace errors. |

## Scientific And Domain Assessments

### Exact source and molecular identities

identity: supported. Targets: WikiPathways:WP296.

All 65 reference hashes bind retained exact source files. All issued reaction IDs, taxa, source mappings and original GPML assertions remain; corrected chemical interpretations are explicitly distinguished.

### Material roles and direction

graph: supported. Targets: WikiPathways:WP296.

All nine represented chemical equations have complete coefficients and zero elemental/charge residuals. Three NADH outputs are restored; NADH labels are not equated with conflicting source CAS identifiers. The KGDH net equation is derived from inspected component equations with carrier states canceled.

### Experimental scope and assembly

evidence: supported. Targets: WikiPathways:WP296.

Aco1/Aco2 recombinant assays distinguish physiological role from weak side activity. Kgd4 primary evidence supports assembly of Kgd1/Kgd2/Lpd1 without fixed copies; Sdh1 flavination evidence does not make Sdh5 a stable complex-II subunit. Four assembled catalysts are separate from their gene-product members.

### Mechanistic coverage

completeness: supported. Targets: WikiPathways:WP296.

The nine-event yeast TCA core is represented at the source pathway level with assembled catalysts and exact material roles. This pooled isoenzyme diagram does not establish one exclusive compartmental realization or a transport network.

### Native and generated agreement

representation: supported. Targets: WikiPathways:WP296.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Exact original WikiPathways GPML and current UniProt sources; private-source-bindings.json; gpml-scientific-reading-receipt.json; annotation-reading receipts | supports | All 65 reference hashes bind retained exact source files. All issued reaction IDs, taxa, source mappings and original GPML assertions remain; corrected chemical interpretations are explicitly distinguished. |
| chemistry | Inspected Rhea142 and ChEBI255 source roles and chemical states; tca-equation-checks.json; chemical-reading-receipt.json; rhea-role-reading-receipt.json | supports | All nine represented chemical equations have complete coefficients and zero elemental/charge residuals. Three NADH outputs are restored; NADH labels are not equated with conflicting source CAS identifiers. The KGDH net equation is derived from inspected component equations with carrier states canceled. |
| primary | Claim-specific original primary texts and selected supplementary evidence; primary-*-reading-receipt.json; native reference source_version and edge locators | supports | Aco1/Aco2 recombinant assays distinguish physiological role from weak side activity. Kgd4 primary evidence supports assembly of Kgd1/Kgd2/Lpd1 without fixed copies; Sdh1 flavination evidence does not make Sdh5 a stable complex-II subunit. Four assembled catalysts are separate from their gene-product members. |
| boundaries | Qualified source pathway and remaining completeness limits; Native description and edge-specific qualifications | supports | The nine-event yeast TCA core is represented at the source pathway level with assembled catalysts and exact material roles. This pooled isoenzyme diagram does not establish one exclusive compartmental realization or a transport network. |
| projection | data/pathways/tca-cycle-detailed.yaml; pages/records/WikiPathways_WP296.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 121 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/tca-wikipathways-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The source pools isoenzymes across compartments; intercompartment transport is not modeled.
- Exact copies of KGDH components and an IDH 4:4 ratio are not inferred.
- Some locations/cofactor assignments rely on reviewed annotations; source evidence codes remain explicit.
- Aco2 is retained only as weak in-vitro side activity under the inspected recombinant preparation; its physiological role is lysine biosynthesis.
- Kgd4 is a structural adaptor, Sdh5 is not an assembled complex-II subunit, and assay-buffer metals do not establish binding occupancy.
- Only selected primary texts and figure captions were inspected; original SDH study supplement and unselected figure pixels were not.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Restore missing material roles and exact chemical states in E. coli peptidoglycan synthesis/recycling and yeast TCA, distinguish AmpG compartments and assembled TCA catalysts, retain experimental preparation scope, and preserve unresolved periplasmic and phosphotransfer mechanisms.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T000813Z-tca-wikipathways-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of TCA cycle - detailed
started_at: '2026-12-14T23:17:18Z'
finished_at: '2026-12-15T00:08:13Z'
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
summary: The 121-edge microbial graph has exact source bindings and scoped causal
  support. The nine-event yeast TCA core is represented at the source pathway level
  with assembled catalysts and exact material roles. This pooled isoenzyme diagram
  does not establish one exclusive compartmental realization or a transport network.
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
  - path: data/pathways/tca-cycle-detailed.yaml
    sha256: b78fe2e3e1584b242eedd21b165facf26ace97bdeca070786793a63246408551
    role: target
  - path: research/causal_graphs/2026-12-10/hundred-and-thirtieth-batch-authority-additions.json
    sha256: 656bd5f817d3be0926cdc2777368b6049c588b96d5c08e1882ba46b9a4081079
    role: context
  - path: research/causal_graphs/2026-12-10/tca-wikipathways-sources.json
    sha256: f66c8b910bd9cda87cf5c7c124ee776cb3179699a807e377e80df4f7059a1b7c
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 3eef4b6b8ed55f6ed6f021abb4328084d1cc45a408f9d9f9badb2314151668ff
    role: context
targets:
- target_id: WikiPathways:WP296
  path: data/pathways/tca-cycle-detailed.yaml
  label: TCA cycle - detailed
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/tca-cycle-detailed.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - WikiPathways:WP296
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP296
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP296
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP296
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP296
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP296
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8344 passed, 3 skipped, 22 warnings in 2482.26s (0:41:22) ===========
  target_ids:
  - WikiPathways:WP296
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - WikiPathways:WP296
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - WikiPathways:WP296
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All21 exact source mappings and all other parsed export rows preserved.
  target_ids:
  - WikiPathways:WP296
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch130/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch130/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 121 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - WikiPathways:WP296
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - WikiPathways:WP296
evidence:
- evidence_id: native
  kind: database
  reference: Exact original WikiPathways GPML and current UniProt sources
  locator: private-source-bindings.json; gpml-scientific-reading-receipt.json; annotation-reading
    receipts
  summary: All 65 reference hashes bind retained exact source files. All issued reaction
    IDs, taxa, source mappings and original GPML assertions remain; corrected chemical
    interpretations are explicitly distinguished.
  accessed_at: '2026-12-15T00:08:13Z'
  support: supports
- evidence_id: chemistry
  kind: record_content
  reference: Inspected Rhea142 and ChEBI255 source roles and chemical states
  locator: tca-equation-checks.json; chemical-reading-receipt.json; rhea-role-reading-receipt.json
  summary: All nine represented chemical equations have complete coefficients and
    zero elemental/charge residuals. Three NADH outputs are restored; NADH labels
    are not equated with conflicting source CAS identifiers. The KGDH net equation
    is derived from inspected component equations with carrier states canceled.
  accessed_at: '2026-12-15T00:08:13Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: Claim-specific original primary texts and selected supplementary evidence
  locator: primary-*-reading-receipt.json; native reference source_version and edge
    locators
  summary: Aco1/Aco2 recombinant assays distinguish physiological role from weak side
    activity. Kgd4 primary evidence supports assembly of Kgd1/Kgd2/Lpd1 without fixed
    copies; Sdh1 flavination evidence does not make Sdh5 a stable complex-II subunit.
    Four assembled catalysts are separate from their gene-product members.
  accessed_at: '2026-12-15T00:08:13Z'
  support: supports
- evidence_id: boundaries
  kind: record_content
  reference: Qualified source pathway and remaining completeness limits
  locator: Native description and edge-specific qualifications
  summary: The nine-event yeast TCA core is represented at the source pathway level
    with assembled catalysts and exact material roles. This pooled isoenzyme diagram
    does not establish one exclusive compartmental realization or a transport network.
  accessed_at: '2026-12-15T00:08:13Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/tca-cycle-detailed.yaml; pages/records/WikiPathways_WP296.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-15T00:08:13Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 121 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/tca-wikipathways-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-15T00:08:13Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Exact source and molecular identities
  outcome: supported
  summary: All 65 reference hashes bind retained exact source files. All issued reaction
    IDs, taxa, source mappings and original GPML assertions remain; corrected chemical
    interpretations are explicitly distinguished.
  evidence_ids:
  - native
  target_ids:
  - WikiPathways:WP296
- assessment_id: chemistry
  area: graph
  topic: Material roles and direction
  outcome: supported
  summary: All nine represented chemical equations have complete coefficients and
    zero elemental/charge residuals. Three NADH outputs are restored; NADH labels
    are not equated with conflicting source CAS identifiers. The KGDH net equation
    is derived from inspected component equations with carrier states canceled.
  evidence_ids:
  - native
  - chemistry
  target_ids:
  - WikiPathways:WP296
- assessment_id: causality
  area: evidence
  topic: Experimental scope and assembly
  outcome: supported
  summary: Aco1/Aco2 recombinant assays distinguish physiological role from weak side
    activity. Kgd4 primary evidence supports assembly of Kgd1/Kgd2/Lpd1 without fixed
    copies; Sdh1 flavination evidence does not make Sdh5 a stable complex-II subunit.
    Four assembled catalysts are separate from their gene-product members.
  evidence_ids:
  - primary
  - native
  target_ids:
  - WikiPathways:WP296
- assessment_id: coverage
  area: completeness
  topic: Mechanistic coverage
  outcome: supported
  summary: The nine-event yeast TCA core is represented at the source pathway level
    with assembled catalysts and exact material roles. This pooled isoenzyme diagram
    does not establish one exclusive compartmental realization or a transport network.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - WikiPathways:WP296
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - WikiPathways:WP296
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The source pools isoenzymes across compartments; intercompartment transport is not
  modeled.
- Exact copies of KGDH components and an IDH 4:4 ratio are not inferred.
- Some locations/cofactor assignments rely on reviewed annotations; source evidence
  codes remain explicit.
- Aco2 is retained only as weak in-vitro side activity under the inspected recombinant
  preparation; its physiological role is lysine biosynthesis.
- Kgd4 is a structural adaptor, Sdh5 is not an assembled complex-II subunit, and assay-buffer
  metals do not establish binding occupancy.
- Only selected primary texts and figure captions were inspected; original SDH study
  supplement and unselected figure pixels were not.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Restore missing material roles
  and exact chemical states in E. coli peptidoglycan synthesis/recycling and yeast
  TCA, distinguish AmpG compartments and assembled TCA catalysts, retain experimental
  preparation scope, and preserve unresolved periplasmic and phosphotransfer mechanisms.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
