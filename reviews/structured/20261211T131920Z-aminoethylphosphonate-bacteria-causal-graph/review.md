# Scientific self-review of bacterial aminoethylphosphonate catabolism

- Review: 20261211T131920Z-aminoethylphosphonate-bacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T12:37:31Z
- Finished UTC: 2026-12-11T13:19:20Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Seventeen edges retain the Salmonella phosphonatase route with balanced chemistry, direct original experimental support and explicit sequence and construct limits. Recovered full texts establish pathway order; PhnW structural observations remain separate from proposed intermediates.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 47230fa206965a0ec48751e3ae89703311ba6ba2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| GO:0019635 | data/pathways/2-aminoethylphosphonate-catabolic-process.yaml | maintained | 2-aminoethylphosphonate catabolic process |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | GO:0019635 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | GO:0019635 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | GO:0019635 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | GO:0019635 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | GO:0019635 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | GO:0019635 | ========== 8252 passed, 3 skipped, 12 warnings in 2128.53s (0:35:28) =========== |
| just lint | passed | True | GO:0019635 | All checks passed. |
| just render-pages | passed | True | GO:0019635 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | GO:0019635 | Regenerated mapping export is byte-identical; neither target carries source mappings. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch33/kgx | passed | True | GO:0019635 | All 17 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | GO:0019635 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: GO:0019635.

P96060 v140/sequence1 and Q7ZAP3 v127/sequence2 retain LT2 source identity. The PhnX high-expression N2A construct and historical254/255-residue account differ from the current269-residue sequence; old Lys53 is not automatically current Lys52. PhnW kinetic and SeMet crystal preparations are distinct.

### Material chemistry and pathway direction

graph: supported. Targets: GO:0019635.

Nine material roles balance across transamination and hydrolysis. Phosphonoacetaldehyde58383 is the exact shared product/substrate. Both primary full texts explicitly place PhnW before PhnX, replacing the earlier abstract-only indirect membership join. GO0019635 is broader than this route.

### Bounded primary causal evidence

evidence: supported. Targets: GO:0019635.

Complete original12107130 scientific text, three tables, four figures and four equations were read. Original9649311 eleven-page and12403617 eight-page PDFs were fully inspected, with all main figures/schemes. Coupled kinetics, borohydride inactivation and PLP/functional-dimer structure support bounded causal claims.

### Bidirectional source coverage

completeness: supported. Targets: GO:0019635.

All fifteen baseline edges have dispositions. Seventeen final edges include nine balanced roles, two memberships, one exact handoff, one qualified PLP relation and two added preparation-specific activities. Eleven participants and two reactions; seventeen quote instances verified. No source mappings.

### Unresolved primary and preparation scope

evidence: unknown. Targets: GO:0019635.

PhnW crystal lacks expected Schiff-base density and C4-prime; radiation damage and external-aldimine models remain hypotheses. Weak Pald density is not uniform ligand occupancy. PhnX Mg/dimer annotations remain by similarity. Historical locus regulation is abstract-only; no transport or broader route is added.

### Native and generated agreement

representation: supported. Targets: GO:0019635.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | GO:0019635; UniProtKB:P96060/Q7ZAP3; Rhea17021/18905 families; ChEBI255; PMID:12107130,9649311,12403617,7592415; Current QuickGO/UniProt objects; exact Rhea/ChEBI replay;12107130 original PMC HTML/figures;9649311 and12403617 original author PDFs;7592415 primary abstract;RCSB1M32 context. | supports | Nine material roles balance across transamination and hydrolysis. Phosphonoacetaldehyde58383 is the exact shared product/substrate. Both primary full texts explicitly place PhnW before PhnX, replacing the earlier abstract-only indirect membership join. GO0019635 is broader than this route. |
| identity | GO:0019635; UniProtKB:P96060/Q7ZAP3; Rhea17021/18905 families; ChEBI255; PMID:12107130,9649311,12403617,7592415; Current QuickGO/UniProt objects; exact Rhea/ChEBI replay;12107130 original PMC HTML/figures;9649311 and12403617 original author PDFs;7592415 primary abstract;RCSB1M32 context. | supports | P96060 v140/sequence1 and Q7ZAP3 v127/sequence2 retain LT2 source identity. The PhnX high-expression N2A construct and historical254/255-residue account differ from the current269-residue sequence; old Lys53 is not automatically current Lys52. PhnW kinetic and SeMet crystal preparations are distinct. |
| primary | GO:0019635; UniProtKB:P96060/Q7ZAP3; Rhea17021/18905 families; ChEBI255; PMID:12107130,9649311,12403617,7592415; Current QuickGO/UniProt objects; exact Rhea/ChEBI replay;12107130 original PMC HTML/figures;9649311 and12403617 original author PDFs;7592415 primary abstract;RCSB1M32 context. | supports | Complete original12107130 scientific text, three tables, four figures and four equations were read. Original9649311 eleven-page and12403617 eight-page PDFs were fully inspected, with all main figures/schemes. Coupled kinetics, borohydride inactivation and PLP/functional-dimer structure support bounded causal claims. |
| boundaries | GO:0019635; UniProtKB:P96060/Q7ZAP3; Rhea17021/18905 families; ChEBI255; PMID:12107130,9649311,12403617,7592415; Current QuickGO/UniProt objects; exact Rhea/ChEBI replay;12107130 original PMC HTML/figures;9649311 and12403617 original author PDFs;7592415 primary abstract;RCSB1M32 context. | supports | PhnW crystal lacks expected Schiff-base density and C4-prime; radiation damage and external-aldimine models remain hypotheses. Weak Pald density is not uniform ligand occupancy. PhnX Mg/dimer annotations remain by similarity. Historical locus regulation is abstract-only; no transport or broader route is added. |
| projection | data/pathways/2-aminoethylphosphonate-catabolic-process.yaml; pages/records/GO_0019635.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 17 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/aminoethylphosphonate-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- PhnW crystal lacks expected Schiff-base density and C4-prime; radiation damage and external-aldimine models remain hypotheses. Weak Pald density is not uniform ligand occupancy. PhnX Mg/dimer annotations remain by similarity. Historical locus regulation is abstract-only; no transport or broader route is added.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Thirty-four edges include eighteen balanced material roles across four reactions and two exact chemical handoffs. Four exact Rhea master authorities were added while all prior terms and mappings were preserved. K-12 annotations versus BL21 preparations, historical PhnX sequence differences and PhnW SeMet structural limits remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T131920Z-aminoethylphosphonate-bacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of bacterial aminoethylphosphonate catabolism
started_at: '2026-12-11T12:37:31Z'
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
summary: Seventeen edges retain the Salmonella phosphonatase route with balanced chemistry,
  direct original experimental support and explicit sequence and construct limits.
  Recovered full texts establish pathway order; PhnW structural observations remain
  separate from proposed intermediates.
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
  - path: data/pathways/2-aminoethylphosphonate-catabolic-process.yaml
    sha256: e281a1f662ace5134504035a775b872fc53fe10bd875c54714dd21f31edf88b7
    role: target
  - path: research/causal_graphs/2026-12-10/aminoethylphosphonate-bacteria-sources.json
    sha256: 5d8d2d726c02ee61209fd25903e91f359c2ef26b7d56a7874ee2165cbd737fd4
    role: context
  - path: research/causal_graphs/2026-12-10/thirty-third-batch-authority-additions.json
    sha256: 377ce3a616d3b5ce1c2b249ed98d96d101889e7299515547647062fa33436fd3
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: GO:0019635
  path: data/pathways/2-aminoethylphosphonate-catabolic-process.yaml
  label: 2-aminoethylphosphonate catabolic process
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/2-aminoethylphosphonate-catabolic-process.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - GO:0019635
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0019635
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0019635
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0019635
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0019635
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0019635
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2128.53s (0:35:28) ===========
  target_ids:
  - GO:0019635
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - GO:0019635
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - GO:0019635
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated mapping export is byte-identical; neither target carries source
    mappings.
  target_ids:
  - GO:0019635
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch33/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch33/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 17 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - GO:0019635
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - GO:0019635
evidence:
- evidence_id: native
  kind: database
  reference: GO:0019635; UniProtKB:P96060/Q7ZAP3; Rhea17021/18905 families; ChEBI255;
    PMID:12107130,9649311,12403617,7592415
  locator: Current QuickGO/UniProt objects; exact Rhea/ChEBI replay;12107130 original
    PMC HTML/figures;9649311 and12403617 original author PDFs;7592415 primary abstract;RCSB1M32
    context.
  summary: Nine material roles balance across transamination and hydrolysis. Phosphonoacetaldehyde58383
    is the exact shared product/substrate. Both primary full texts explicitly place
    PhnW before PhnX, replacing the earlier abstract-only indirect membership join.
    GO0019635 is broader than this route.
  accessed_at: '2026-12-11T13:19:20Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: GO:0019635; UniProtKB:P96060/Q7ZAP3; Rhea17021/18905 families; ChEBI255;
    PMID:12107130,9649311,12403617,7592415
  locator: Current QuickGO/UniProt objects; exact Rhea/ChEBI replay;12107130 original
    PMC HTML/figures;9649311 and12403617 original author PDFs;7592415 primary abstract;RCSB1M32
    context.
  summary: P96060 v140/sequence1 and Q7ZAP3 v127/sequence2 retain LT2 source identity.
    The PhnX high-expression N2A construct and historical254/255-residue account differ
    from the current269-residue sequence; old Lys53 is not automatically current Lys52.
    PhnW kinetic and SeMet crystal preparations are distinct.
  accessed_at: '2026-12-11T13:19:20Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: GO:0019635; UniProtKB:P96060/Q7ZAP3; Rhea17021/18905 families; ChEBI255;
    PMID:12107130,9649311,12403617,7592415
  locator: Current QuickGO/UniProt objects; exact Rhea/ChEBI replay;12107130 original
    PMC HTML/figures;9649311 and12403617 original author PDFs;7592415 primary abstract;RCSB1M32
    context.
  summary: Complete original12107130 scientific text, three tables, four figures and
    four equations were read. Original9649311 eleven-page and12403617 eight-page PDFs
    were fully inspected, with all main figures/schemes. Coupled kinetics, borohydride
    inactivation and PLP/functional-dimer structure support bounded causal claims.
  accessed_at: '2026-12-11T13:19:20Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: GO:0019635; UniProtKB:P96060/Q7ZAP3; Rhea17021/18905 families; ChEBI255;
    PMID:12107130,9649311,12403617,7592415
  locator: Current QuickGO/UniProt objects; exact Rhea/ChEBI replay;12107130 original
    PMC HTML/figures;9649311 and12403617 original author PDFs;7592415 primary abstract;RCSB1M32
    context.
  summary: PhnW crystal lacks expected Schiff-base density and C4-prime; radiation
    damage and external-aldimine models remain hypotheses. Weak Pald density is not
    uniform ligand occupancy. PhnX Mg/dimer annotations remain by similarity. Historical
    locus regulation is abstract-only; no transport or broader route is added.
  accessed_at: '2026-12-11T13:19:20Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/2-aminoethylphosphonate-catabolic-process.yaml; pages/records/GO_0019635.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T13:19:20Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 17 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/aminoethylphosphonate-bacteria-sources.json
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
  summary: P96060 v140/sequence1 and Q7ZAP3 v127/sequence2 retain LT2 source identity.
    The PhnX high-expression N2A construct and historical254/255-residue account differ
    from the current269-residue sequence; old Lys53 is not automatically current Lys52.
    PhnW kinetic and SeMet crystal preparations are distinct.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - GO:0019635
- assessment_id: material
  area: graph
  topic: Material chemistry and pathway direction
  outcome: supported
  summary: Nine material roles balance across transamination and hydrolysis. Phosphonoacetaldehyde58383
    is the exact shared product/substrate. Both primary full texts explicitly place
    PhnW before PhnX, replacing the earlier abstract-only indirect membership join.
    GO0019635 is broader than this route.
  evidence_ids:
  - native
  target_ids:
  - GO:0019635
- assessment_id: causality
  area: evidence
  topic: Bounded primary causal evidence
  outcome: supported
  summary: Complete original12107130 scientific text, three tables, four figures and
    four equations were read. Original9649311 eleven-page and12403617 eight-page PDFs
    were fully inspected, with all main figures/schemes. Coupled kinetics, borohydride
    inactivation and PLP/functional-dimer structure support bounded causal claims.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - GO:0019635
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All fifteen baseline edges have dispositions. Seventeen final edges include
    nine balanced roles, two memberships, one exact handoff, one qualified PLP relation
    and two added preparation-specific activities. Eleven participants and two reactions;
    seventeen quote instances verified. No source mappings.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: LT2 reference proteins; E. coli BL21(DE3) PhnW, TOP10 N2A PhnX and SeMet
      structural preparation explicitly separated.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Nine material roles balance across transamination and hydrolysis. Phosphonoacetaldehyde58383
      is the exact shared product/substrate. Both primary full texts explicitly place
      PhnW before PhnX, replacing the earlier abstract-only indirect membership join.
      GO0019635 is broader than this route.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All fifteen baseline edges have dispositions. Seventeen final edges include
      nine balanced roles, two memberships, one exact handoff, one qualified PLP relation
      and two added preparation-specific activities. Eleven participants and two reactions;
      seventeen quote instances verified. No source mappings.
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
  - GO:0019635
- assessment_id: limits
  area: evidence
  topic: Unresolved primary and preparation scope
  outcome: unknown
  summary: PhnW crystal lacks expected Schiff-base density and C4-prime; radiation
    damage and external-aldimine models remain hypotheses. Weak Pald density is not
    uniform ligand occupancy. PhnX Mg/dimer annotations remain by similarity. Historical
    locus regulation is abstract-only; no transport or broader route is added.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - GO:0019635
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - GO:0019635
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- PhnW crystal lacks expected Schiff-base density and C4-prime; radiation damage and
  external-aldimine models remain hypotheses. Weak Pald density is not uniform ligand
  occupancy. PhnX Mg/dimer annotations remain by similarity. Historical locus regulation
  is abstract-only; no transport or broader route is added.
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
