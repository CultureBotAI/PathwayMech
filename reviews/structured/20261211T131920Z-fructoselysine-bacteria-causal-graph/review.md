# Scientific self-review of bacterial fructoselysine catabolism

- Review: 20261211T131920Z-fructoselysine-bacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T12:37:29Z
- Finished UTC: 2026-12-11T13:19:20Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Seventeen edges retain the two-step core route with balanced chemistry and explicit reference-versus-preparation scope. Direct biochemical and growth evidence supports the pathway; assembly, zinc inhibition and alternative-route boundaries remain qualified.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 47230fa206965a0ec48751e3ae89703311ba6ba2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| GO:1901281 | data/pathways/fructoselysine-catabolic-process.yaml | maintained | fructoselysine catabolic process |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | GO:1901281 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | GO:1901281 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | GO:1901281 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | GO:1901281 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | GO:1901281 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | GO:1901281 | ========== 8252 passed, 3 skipped, 12 warnings in 2128.53s (0:35:28) =========== |
| just lint | passed | True | GO:1901281 | All checks passed. |
| just render-pages | passed | True | GO:1901281 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | GO:1901281 | Regenerated mapping export is byte-identical; neither target carries source mappings. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch33/kgx | passed | True | GO:1901281 | All 17 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | GO:1901281 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: GO:1901281.

Current K-12 entries P45543 v157/sequence1 and P0AC00 v127/sequence1 are distinct from the BL21-derived DNA and BL21(DE3)pLysS expression preparations. FrlB first-AUG activity and shorter insoluble construct remain separate; sequence caution prevents assuming complete historical/current identity.

### Material chemistry and pathway direction

graph: supported. Targets: GO:1901281.

Nine material roles balance across both directed reactions. Exact fructoselysine6-phosphate identity connects FrlD to FrlB. Active GO1901281 gives UniPathwayUPA00784, matching source step1/2 and2/2 annotations; primary Figure5 independently shows the route.

### Bounded primary causal evidence

evidence: supported. Targets: GO:1901281.

The complete2002 indexed scientific text and all nine figure captions were read, including expression, product NMR, coupled assays and radiochemical reversibility. Original pixels unavailable. The complete2004 institutional PDF and five figures were inspected, including FrlB/FrlA Tn5 growth defects and explicit tentative transport.

### Bidirectional source coverage

completeness: supported. Targets: GO:1901281.

All fourteen baseline edges have dispositions. Seventeen final edges include nine balanced roles, two source memberships, one exact handoff and three added preparation-specific activity/inhibition edges. Eleven participants and two reactions; eleven quote instances verified. No source mappings.

### Unresolved primary and preparation scope

evidence: unknown. Targets: GO:1901281.

FrlB dodecamer is inferred from gel filtration. Zinc inhibition is measured in a coupled assay without independent binding or reporter-interference exclusion. Tn5 growth defects lack a complementation control resolving polar effects. Regulation, transport and psicoselysine extension remain outside this core graph.

### Native and generated agreement

representation: supported. Targets: GO:1901281.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | GO:1901281; UniProtKB:P45543/P0AC00; Rhea28378/28382 families; ChEBI255; PMID:12147680,14641112,32979851,16153181; Current original QuickGO and UniProt objects; exact Rhea/ChEBI replay; complete attributed2002 indexed text and captions;2004 institutional original PDF/figures; contextual primary abstracts. | supports | Nine material roles balance across both directed reactions. Exact fructoselysine6-phosphate identity connects FrlD to FrlB. Active GO1901281 gives UniPathwayUPA00784, matching source step1/2 and2/2 annotations; primary Figure5 independently shows the route. |
| identity | GO:1901281; UniProtKB:P45543/P0AC00; Rhea28378/28382 families; ChEBI255; PMID:12147680,14641112,32979851,16153181; Current original QuickGO and UniProt objects; exact Rhea/ChEBI replay; complete attributed2002 indexed text and captions;2004 institutional original PDF/figures; contextual primary abstracts. | supports | Current K-12 entries P45543 v157/sequence1 and P0AC00 v127/sequence1 are distinct from the BL21-derived DNA and BL21(DE3)pLysS expression preparations. FrlB first-AUG activity and shorter insoluble construct remain separate; sequence caution prevents assuming complete historical/current identity. |
| primary | GO:1901281; UniProtKB:P45543/P0AC00; Rhea28378/28382 families; ChEBI255; PMID:12147680,14641112,32979851,16153181; Current original QuickGO and UniProt objects; exact Rhea/ChEBI replay; complete attributed2002 indexed text and captions;2004 institutional original PDF/figures; contextual primary abstracts. | supports | The complete2002 indexed scientific text and all nine figure captions were read, including expression, product NMR, coupled assays and radiochemical reversibility. Original pixels unavailable. The complete2004 institutional PDF and five figures were inspected, including FrlB/FrlA Tn5 growth defects and explicit tentative transport. |
| boundaries | GO:1901281; UniProtKB:P45543/P0AC00; Rhea28378/28382 families; ChEBI255; PMID:12147680,14641112,32979851,16153181; Current original QuickGO and UniProt objects; exact Rhea/ChEBI replay; complete attributed2002 indexed text and captions;2004 institutional original PDF/figures; contextual primary abstracts. | supports | FrlB dodecamer is inferred from gel filtration. Zinc inhibition is measured in a coupled assay without independent binding or reporter-interference exclusion. Tn5 growth defects lack a complementation control resolving polar effects. Regulation, transport and psicoselysine extension remain outside this core graph. |
| projection | data/pathways/fructoselysine-catabolic-process.yaml; pages/records/GO_1901281.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 17 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/fructoselysine-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- FrlB dodecamer is inferred from gel filtration. Zinc inhibition is measured in a coupled assay without independent binding or reporter-interference exclusion. Tn5 growth defects lack a complementation control resolving polar effects. Regulation, transport and psicoselysine extension remain outside this core graph.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Thirty-four edges include eighteen balanced material roles across four reactions and two exact chemical handoffs. Four exact Rhea master authorities were added while all prior terms and mappings were preserved. K-12 annotations versus BL21 preparations, historical PhnX sequence differences and PhnW SeMet structural limits remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T131920Z-fructoselysine-bacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of bacterial fructoselysine catabolism
started_at: '2026-12-11T12:37:29Z'
finished_at: '2026-12-11T13:19:20Z'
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
summary: Seventeen edges retain the two-step core route with balanced chemistry and
  explicit reference-versus-preparation scope. Direct biochemical and growth evidence
  supports the pathway; assembly, zinc inhibition and alternative-route boundaries
  remain qualified.
source:
  git_revision: 47230fa206965a0ec48751e3ae89703311ba6ba2
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 88036715a12291b357d603b338ff84b71be4aa7a85f20b12116aeb27c605d157
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 851ef0af1be291a882f0ab2a8c1a73975cb0f7b839157edd999e534859666271
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 4d0bd1cd6c31e02d1936472f1f82befcd93d09f8166463b7bda8161dfbf6f150
    role: context
  - path: data/pathways/fructoselysine-catabolic-process.yaml
    sha256: c2cdce7648692112fc218e2a879a2bad2c236e74ac7a56c3d7f99ae081d44775
    role: target
  - path: research/causal_graphs/2026-12-10/fructoselysine-bacteria-sources.json
    sha256: 996797718db012977e0c6e462a8e9678908dcaab9b015f88672a08527459377f
    role: context
  - path: research/causal_graphs/2026-12-10/thirty-third-batch-authority-additions.json
    sha256: 377ce3a616d3b5ce1c2b249ed98d96d101889e7299515547647062fa33436fd3
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: GO:1901281
  path: data/pathways/fructoselysine-catabolic-process.yaml
  label: fructoselysine catabolic process
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/fructoselysine-catabolic-process.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - GO:1901281
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:1901281
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:1901281
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:1901281
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:1901281
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:1901281
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2128.53s (0:35:28) ===========
  target_ids:
  - GO:1901281
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - GO:1901281
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - GO:1901281
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated mapping export is byte-identical; neither target carries source
    mappings.
  target_ids:
  - GO:1901281
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch33/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch33/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 17 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - GO:1901281
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - GO:1901281
evidence:
- evidence_id: native
  kind: database
  reference: GO:1901281; UniProtKB:P45543/P0AC00; Rhea28378/28382 families; ChEBI255;
    PMID:12147680,14641112,32979851,16153181
  locator: Current original QuickGO and UniProt objects; exact Rhea/ChEBI replay;
    complete attributed2002 indexed text and captions;2004 institutional original
    PDF/figures; contextual primary abstracts.
  summary: Nine material roles balance across both directed reactions. Exact fructoselysine6-phosphate
    identity connects FrlD to FrlB. Active GO1901281 gives UniPathwayUPA00784, matching
    source step1/2 and2/2 annotations; primary Figure5 independently shows the route.
  accessed_at: '2026-12-11T13:19:20Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: GO:1901281; UniProtKB:P45543/P0AC00; Rhea28378/28382 families; ChEBI255;
    PMID:12147680,14641112,32979851,16153181
  locator: Current original QuickGO and UniProt objects; exact Rhea/ChEBI replay;
    complete attributed2002 indexed text and captions;2004 institutional original
    PDF/figures; contextual primary abstracts.
  summary: Current K-12 entries P45543 v157/sequence1 and P0AC00 v127/sequence1 are
    distinct from the BL21-derived DNA and BL21(DE3)pLysS expression preparations.
    FrlB first-AUG activity and shorter insoluble construct remain separate; sequence
    caution prevents assuming complete historical/current identity.
  accessed_at: '2026-12-11T13:19:20Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: GO:1901281; UniProtKB:P45543/P0AC00; Rhea28378/28382 families; ChEBI255;
    PMID:12147680,14641112,32979851,16153181
  locator: Current original QuickGO and UniProt objects; exact Rhea/ChEBI replay;
    complete attributed2002 indexed text and captions;2004 institutional original
    PDF/figures; contextual primary abstracts.
  summary: The complete2002 indexed scientific text and all nine figure captions were
    read, including expression, product NMR, coupled assays and radiochemical reversibility.
    Original pixels unavailable. The complete2004 institutional PDF and five figures
    were inspected, including FrlB/FrlA Tn5 growth defects and explicit tentative
    transport.
  accessed_at: '2026-12-11T13:19:20Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: GO:1901281; UniProtKB:P45543/P0AC00; Rhea28378/28382 families; ChEBI255;
    PMID:12147680,14641112,32979851,16153181
  locator: Current original QuickGO and UniProt objects; exact Rhea/ChEBI replay;
    complete attributed2002 indexed text and captions;2004 institutional original
    PDF/figures; contextual primary abstracts.
  summary: FrlB dodecamer is inferred from gel filtration. Zinc inhibition is measured
    in a coupled assay without independent binding or reporter-interference exclusion.
    Tn5 growth defects lack a complementation control resolving polar effects. Regulation,
    transport and psicoselysine extension remain outside this core graph.
  accessed_at: '2026-12-11T13:19:20Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/fructoselysine-catabolic-process.yaml; pages/records/GO_1901281.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T13:19:20Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 17 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/fructoselysine-bacteria-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T13:19:20Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Reference and experimental identity
  outcome: supported
  summary: Current K-12 entries P45543 v157/sequence1 and P0AC00 v127/sequence1 are
    distinct from the BL21-derived DNA and BL21(DE3)pLysS expression preparations.
    FrlB first-AUG activity and shorter insoluble construct remain separate; sequence
    caution prevents assuming complete historical/current identity.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - GO:1901281
- assessment_id: material
  area: graph
  topic: Material chemistry and pathway direction
  outcome: supported
  summary: Nine material roles balance across both directed reactions. Exact fructoselysine6-phosphate
    identity connects FrlD to FrlB. Active GO1901281 gives UniPathwayUPA00784, matching
    source step1/2 and2/2 annotations; primary Figure5 independently shows the route.
  evidence_ids:
  - native
  target_ids:
  - GO:1901281
- assessment_id: causality
  area: evidence
  topic: Bounded primary causal evidence
  outcome: supported
  summary: The complete2002 indexed scientific text and all nine figure captions were
    read, including expression, product NMR, coupled assays and radiochemical reversibility.
    Original pixels unavailable. The complete2004 institutional PDF and five figures
    were inspected, including FrlB/FrlA Tn5 growth defects and explicit tentative
    transport.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - GO:1901281
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All fourteen baseline edges have dispositions. Seventeen final edges include
    nine balanced roles, two source memberships, one exact handoff and three added
    preparation-specific activity/inhibition edges. Eleven participants and two reactions;
    eleven quote instances verified. No source mappings.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: K-12 reference annotations; BL21 genomic donor and recombinant assays;
      Tn5 mutant growth source context is kept separate.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Nine material roles balance across both directed reactions. Exact fructoselysine6-phosphate
      identity connects FrlD to FrlB. Active GO1901281 gives UniPathwayUPA00784, matching
      source step1/2 and2/2 annotations; primary Figure5 independently shows the route.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All fourteen baseline edges have dispositions. Seventeen final edges include
      nine balanced roles, two source memberships, one exact handoff and three added
      preparation-specific activity/inhibition edges. Eleven participants and two
      reactions; eleven quote instances verified. No source mappings.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Original experimental data, indexed primary text, formal chemistry and
      reviewed annotations retain distinct evidence strength.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - GO:1901281
- assessment_id: limits
  area: evidence
  topic: Unresolved primary and preparation scope
  outcome: unknown
  summary: FrlB dodecamer is inferred from gel filtration. Zinc inhibition is measured
    in a coupled assay without independent binding or reporter-interference exclusion.
    Tn5 growth defects lack a complementation control resolving polar effects. Regulation,
    transport and psicoselysine extension remain outside this core graph.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - GO:1901281
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - GO:1901281
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- FrlB dodecamer is inferred from gel filtration. Zinc inhibition is measured in a
  coupled assay without independent binding or reporter-interference exclusion. Tn5
  growth defects lack a complementation control resolving polar effects. Regulation,
  transport and psicoselysine extension remain outside this core graph.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Thirty-four edges
  include eighteen balanced material roles across four reactions and two exact chemical
  handoffs. Four exact Rhea master authorities were added while all prior terms and
  mappings were preserved. K-12 annotations versus BL21 preparations, historical PhnX
  sequence differences and PhnW SeMet structural limits remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
