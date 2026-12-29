# Scientific self-review of yeast tetrapyrrole biosynthesis causal graph

- Review: 20261211T050804Z-tetrapyrrole-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T03:45:22Z
- Finished UTC: 2026-12-11T05:08:04Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Four issued reactions have 34 evidence-bearing edges and seventeen balanced material roles. Native Hem1 catalysis, inhibitor-bound Hem2 zinc and recombinant Mcx1 activation are scoped to inspected preparations. Hem3 cofactor inference and Hem4 genetic evidence retain explicit limitations.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 4f87113d33a56757c2d422ef64d80597e66bd149.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-50 | data/pathways/tetrapyrrole-biosynthesis.yaml | maintained | tetrapyrrole biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-50 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-50 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-50 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-50 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-50 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-50 | ========== 8252 passed, 3 skipped, 12 warnings in 3858.77s (1:04:18) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-50 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-50 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-50 | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch21/kgx | passed | True | gomodel:YeastPathways_PWY3O-50 | All 34 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-50 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_PWY3O-50.

Reviewed Hem1 P09950, Hem2 P05373, Hem3 P28789 and Hem4 P06174 map exactly to existing SGD nodes. Mcx1 is a new exact UniProtKB:P38323 participant. The 2026 proteins are Mcx1 residues 4-520 and Hem1 residues 35-548 with His6-SUMO removed; historical Hem4 encodes 240 rather than current 275 residues and is not assumed identical.

### Complete material chemistry

graph: supported. Targets: gomodel:YeastPathways_PWY3O-50.

All 29 native facts and nine original YeastCyc frames were read. Twenty-eight facts are retained and the prior cytosolic Hem1 exclusion remains. Four Rhea families balance seventeen material roles; four native biological-process memberships remain. No transport or physical handoff is inferred across mitochondrial and cytosolic steps.

### Catalytic and cofactor evidence

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-50.

Volland1984 native Hem1 purification and PLP depletion/rescue support catalysis and cofactor dependence. Erskine1999 inhibitor-bound ALAD structure supports zinc coordination and an inhibitor Schiff base. Amillet1995 genetics and cell-extract products support Hem4 function. Kardon2015/2020 and DeCosta2026 support Mcx1-mediated ATP-dependent Hem1 activation through PLP loading/exchange and limited unfolding.

### Bidirectional source coverage

completeness: supported. Targets: gomodel:YeastPathways_PWY3O-50.

All native facts, four full reaction families, five complete reviewed protein annotations and all baseline/generated components were checked. Native source-order transport is not invented. New direct evidence is limited to source-scoped Hem1 catalysis and Mcx1 activation; absence of direct Hem3/Hem4 atomic evidence remains explicit.

### Unresolved experimental scope

evidence: unknown. Targets: gomodel:YeastPathways_PWY3O-50.

The Hem2 inhibitor structure does not resolve elementary turnover chemistry. Hem3 dipyrromethane remains a reviewed curator inference and Cys251 is not independently demonstrated. Hem4 cell-extract/genetic evidence is not isolated catalysis. Mcx1 recruitment is inferred kinetically; AlphaFold contacts and fixed hexamer occupancy are not established. PLP-depleted Hem1 may retain oxime. The 2026 yeast strain background is unstated; human degradation is excluded.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-50.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_PWY3O-50; original YeastCyc22.5; Rhea142; ChEBI255; Complete exact source objects and evidence annotations. | supports | All 29 native facts and nine original YeastCyc frames were read. Twenty-eight facts are retained and the prior cytosolic Hem1 exclusion remains. Four Rhea families balance seventeen material roles; four native biological-process memberships remain. No transport or physical handoff is inferred across mitochondrial and cytosolic steps. |
| identity | UniProtKB:P09950; UniProtKB:P28789; UniProtKB:P05373; UniProtKB:P06174; UniProtKB:P38323; Complete exact source objects and evidence annotations. | supports | Reviewed Hem1 P09950, Hem2 P05373, Hem3 P28789 and Hem4 P06174 map exactly to existing SGD nodes. Mcx1 is a new exact UniProtKB:P38323 participant. The 2026 proteins are Mcx1 residues 4-520 and Hem1 residues 35-548 with His6-SUMO removed; historical Hem4 encodes 240 rather than current 275 residues and is not assumed identical. |
| primary | PMID:3023841; PMID:8973546; PMID:8792872; PMID:3548711; PMID:1508149; PMID:1817512; PMID:11545591; PMID:6381051; PMID:10386874; PMID:7597845; PMID:25957689; PMID:32091391; PMID:42710671; Volland1984, Erskine1999 and Amillet1995 complete scientific PDF text/tables/captions and relevant original figure pages; Kardon2015 Results/Discussion/Methods and Figure 3 pixels, Kardon2020 Results/Discussion/Methods plus all six figure pixels and supplementary construct table; DeCosta2026 scientific main text, yeast Figures 1-3 and supplementary S1 pixels. Other cited publications were inspected at primary-abstract scope. | supports | Volland1984 native Hem1 purification and PLP depletion/rescue support catalysis and cofactor dependence. Erskine1999 inhibitor-bound ALAD structure supports zinc coordination and an inhibitor Schiff base. Amillet1995 genetics and cell-extract products support Hem4 function. Kardon2015/2020 and DeCosta2026 support Mcx1-mediated ATP-dependent Hem1 activation through PLP loading/exchange and limited unfolding. |
| boundaries | PMID:3023841; PMID:8973546; PMID:8792872; PMID:3548711; PMID:1508149; PMID:1817512; PMID:11545591; PMID:6381051; PMID:10386874; PMID:7597845; PMID:25957689; PMID:32091391; PMID:42710671; Volland1984, Erskine1999 and Amillet1995 complete scientific PDF text/tables/captions and relevant original figure pages; Kardon2015 Results/Discussion/Methods and Figure 3 pixels, Kardon2020 Results/Discussion/Methods plus all six figure pixels and supplementary construct table; DeCosta2026 scientific main text, yeast Figures 1-3 and supplementary S1 pixels. Other cited publications were inspected at primary-abstract scope. | supports | The Hem2 inhibitor structure does not resolve elementary turnover chemistry. Hem3 dipyrromethane remains a reviewed curator inference and Cys251 is not independently demonstrated. Hem4 cell-extract/genetic evidence is not isolated catalysis. Mcx1 recruitment is inferred kinetically; AlphaFold contacts and fixed hexamer occupancy are not established. PLP-depleted Hem1 may retain oxime. The 2026 yeast strain background is unstated; human degradation is excluded. |
| projection | data/pathways/tetrapyrrole-biosynthesis.yaml; pages/records/gomodel_YeastPathways_PWY3O-50.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 34 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/tetrapyrrole-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Hem2 inhibitor structure does not establish an elementary catalytic sequence; detailed 1996 assay construct unresolved.
- Hem3 dipyrromethane remains reviewed curator inference; Cys251 is not directly demonstrated by inspected primary evidence.
- Hem4 historical 240-residue construct is not equated to current 275-residue reference; genetic/cell-extract evidence is not isolated catalysis.
- Mcx1 studies use distinct recombinant truncations/preparations; PLP depletion does not imply empty apoenzyme.
- No direct metabolite transport, substrate channeling, universal heme feedback or human degradation mechanism is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All eight cohort records were held unchanged during the shared required full suite. Eight Rhea identities were added from an independent pinned ontology and matched to complete current equations; exact Mcx1 identity was extracted from original reviewed UniProt. Hem1 activation retains exact recombinant construct and PLP-exchange context; Hem14 processing discordance and Hem15 mesoporphyrin-assay scope are explicit. All previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T050804Z-tetrapyrrole-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of yeast tetrapyrrole biosynthesis causal graph
started_at: '2026-12-11T03:45:22Z'
finished_at: '2026-12-11T05:08:04Z'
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
summary: Four issued reactions have 34 evidence-bearing edges and seventeen balanced
  material roles. Native Hem1 catalysis, inhibitor-bound Hem2 zinc and recombinant
  Mcx1 activation are scoped to inspected preparations. Hem3 cofactor inference and
  Hem4 genetic evidence retain explicit limitations.
source:
  git_revision: 4f87113d33a56757c2d422ef64d80597e66bd149
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: d1ce64aa12ed4105e2f63b5bec8f23ae56171f0a3fdeb24dff69c12bd4671f60
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: cfc56fea9648e6541f762dd8d909899c9988f51324fddd8265e847eac27980cb
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 813989937d0f4485c3203562591fcfc64758f81567630510c7d2ac8361cc3916
    role: context
  - path: data/pathways/tetrapyrrole-biosynthesis.yaml
    sha256: df654d2493b51c0b7e51c28b671f46f43a340144977facd69fd3931c96675bfd
    role: target
  - path: research/causal_graphs/2026-12-10/tetrapyrrole-yeast-sources.json
    sha256: 56e55786afaa604479821c9a70aaf8dcbcb4fd88126b12f85d0324e00c15f794
    role: context
  - path: research/causal_graphs/2026-12-10/twenty-first-batch-authority-additions.json
    sha256: 76d522eee1a278ecb841e178717f143f0c7cdc2a96566acb83749576790a65b1
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY3O-50
  path: data/pathways/tetrapyrrole-biosynthesis.yaml
  label: tetrapyrrole biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/tetrapyrrole-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-50
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-50
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-50
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-50
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-50
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-50
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 3858.77s (1:04:18) ===========
  target_ids:
  - gomodel:YeastPathways_PWY3O-50
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY3O-50
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWY3O-50
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - gomodel:YeastPathways_PWY3O-50
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch21/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch21/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 34 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWY3O-50
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-50
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_PWY3O-50; original YeastCyc22.5; Rhea142; ChEBI255
  locator: Complete exact source objects and evidence annotations.
  summary: All 29 native facts and nine original YeastCyc frames were read. Twenty-eight
    facts are retained and the prior cytosolic Hem1 exclusion remains. Four Rhea families
    balance seventeen material roles; four native biological-process memberships remain.
    No transport or physical handoff is inferred across mitochondrial and cytosolic
    steps.
  accessed_at: '2026-12-11T05:08:04Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P09950; UniProtKB:P28789; UniProtKB:P05373; UniProtKB:P06174;
    UniProtKB:P38323
  locator: Complete exact source objects and evidence annotations.
  summary: Reviewed Hem1 P09950, Hem2 P05373, Hem3 P28789 and Hem4 P06174 map exactly
    to existing SGD nodes. Mcx1 is a new exact UniProtKB:P38323 participant. The 2026
    proteins are Mcx1 residues 4-520 and Hem1 residues 35-548 with His6-SUMO removed;
    historical Hem4 encodes 240 rather than current 275 residues and is not assumed
    identical.
  accessed_at: '2026-12-11T05:08:04Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:3023841; PMID:8973546; PMID:8792872; PMID:3548711; PMID:1508149;
    PMID:1817512; PMID:11545591; PMID:6381051; PMID:10386874; PMID:7597845; PMID:25957689;
    PMID:32091391; PMID:42710671
  locator: Volland1984, Erskine1999 and Amillet1995 complete scientific PDF text/tables/captions
    and relevant original figure pages; Kardon2015 Results/Discussion/Methods and
    Figure 3 pixels, Kardon2020 Results/Discussion/Methods plus all six figure pixels
    and supplementary construct table; DeCosta2026 scientific main text, yeast Figures
    1-3 and supplementary S1 pixels. Other cited publications were inspected at primary-abstract
    scope.
  summary: Volland1984 native Hem1 purification and PLP depletion/rescue support catalysis
    and cofactor dependence. Erskine1999 inhibitor-bound ALAD structure supports zinc
    coordination and an inhibitor Schiff base. Amillet1995 genetics and cell-extract
    products support Hem4 function. Kardon2015/2020 and DeCosta2026 support Mcx1-mediated
    ATP-dependent Hem1 activation through PLP loading/exchange and limited unfolding.
  accessed_at: '2026-12-11T05:08:04Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PMID:3023841; PMID:8973546; PMID:8792872; PMID:3548711; PMID:1508149;
    PMID:1817512; PMID:11545591; PMID:6381051; PMID:10386874; PMID:7597845; PMID:25957689;
    PMID:32091391; PMID:42710671
  locator: Volland1984, Erskine1999 and Amillet1995 complete scientific PDF text/tables/captions
    and relevant original figure pages; Kardon2015 Results/Discussion/Methods and
    Figure 3 pixels, Kardon2020 Results/Discussion/Methods plus all six figure pixels
    and supplementary construct table; DeCosta2026 scientific main text, yeast Figures
    1-3 and supplementary S1 pixels. Other cited publications were inspected at primary-abstract
    scope.
  summary: The Hem2 inhibitor structure does not resolve elementary turnover chemistry.
    Hem3 dipyrromethane remains a reviewed curator inference and Cys251 is not independently
    demonstrated. Hem4 cell-extract/genetic evidence is not isolated catalysis. Mcx1
    recruitment is inferred kinetically; AlphaFold contacts and fixed hexamer occupancy
    are not established. PLP-depleted Hem1 may retain oxime. The 2026 yeast strain
    background is unstated; human degradation is excluded.
  accessed_at: '2026-12-11T05:08:04Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/tetrapyrrole-biosynthesis.yaml; pages/records/gomodel_YeastPathways_PWY3O-50.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T05:08:04Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 34 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/tetrapyrrole-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T05:08:04Z'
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
  summary: Reviewed Hem1 P09950, Hem2 P05373, Hem3 P28789 and Hem4 P06174 map exactly
    to existing SGD nodes. Mcx1 is a new exact UniProtKB:P38323 participant. The 2026
    proteins are Mcx1 residues 4-520 and Hem1 residues 35-548 with His6-SUMO removed;
    historical Hem4 encodes 240 rather than current 275 residues and is not assumed
    identical.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY3O-50
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: All 29 native facts and nine original YeastCyc frames were read. Twenty-eight
    facts are retained and the prior cytosolic Hem1 exclusion remains. Four Rhea families
    balance seventeen material roles; four native biological-process memberships remain.
    No transport or physical handoff is inferred across mitochondrial and cytosolic
    steps.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_PWY3O-50
- assessment_id: causality
  area: evidence
  topic: Catalytic and cofactor evidence
  outcome: supported
  summary: Volland1984 native Hem1 purification and PLP depletion/rescue support catalysis
    and cofactor dependence. Erskine1999 inhibitor-bound ALAD structure supports zinc
    coordination and an inhibitor Schiff base. Amillet1995 genetics and cell-extract
    products support Hem4 function. Kardon2015/2020 and DeCosta2026 support Mcx1-mediated
    ATP-dependent Hem1 activation through PLP loading/exchange and limited unfolding.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_PWY3O-50
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All native facts, four full reaction families, five complete reviewed protein
    annotations and all baseline/generated components were checked. Native source-order
    transport is not invented. New direct evidence is limited to source-scoped Hem1
    catalysis and Mcx1 activation; absence of direct Hem3/Hem4 atomic evidence remains
    explicit.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: S288c reference nodes are distinguished from commercial Yeast Foam, historical
      yeast genetic backgrounds, E. coli-expressed recombinant truncations and an
      unstated 2026 yeast background.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All 29 native facts and nine original YeastCyc frames were read. Twenty-eight
      facts are retained and the prior cytosolic Hem1 exclusion remains. Four Rhea
      families balance seventeen material roles; four native biological-process memberships
      remain. No transport or physical handoff is inferred across mitochondrial and
      cytosolic steps.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All native facts, four full reaction families, five complete reviewed protein
      annotations and all baseline/generated components were checked. Native source-order
      transport is not invented. New direct evidence is limited to source-scoped Hem1
      catalysis and Mcx1 activation; absence of direct Hem3/Hem4 atomic evidence remains
      explicit.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Integrated assertions, reviewed homology, primary genetics/biochemistry
      and proposed mechanisms remain distinct.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - gomodel:YeastPathways_PWY3O-50
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: The Hem2 inhibitor structure does not resolve elementary turnover chemistry.
    Hem3 dipyrromethane remains a reviewed curator inference and Cys251 is not independently
    demonstrated. Hem4 cell-extract/genetic evidence is not isolated catalysis. Mcx1
    recruitment is inferred kinetically; AlphaFold contacts and fixed hexamer occupancy
    are not established. PLP-depleted Hem1 may retain oxime. The 2026 yeast strain
    background is unstated; human degradation is excluded.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY3O-50
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_PWY3O-50
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Hem2 inhibitor structure does not establish an elementary catalytic sequence; detailed
  1996 assay construct unresolved.
- Hem3 dipyrromethane remains reviewed curator inference; Cys251 is not directly demonstrated
  by inspected primary evidence.
- Hem4 historical 240-residue construct is not equated to current 275-residue reference;
  genetic/cell-extract evidence is not isolated catalysis.
- Mcx1 studies use distinct recombinant truncations/preparations; PLP depletion does
  not imply empty apoenzyme.
- No direct metabolite transport, substrate channeling, universal heme feedback or
  human degradation mechanism is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- All eight cohort records were held unchanged during the shared required full suite.
  Eight Rhea identities were added from an independent pinned ontology and matched
  to complete current equations; exact Mcx1 identity was extracted from original reviewed
  UniProt. Hem1 activation retains exact recombinant construct and PLP-exchange context;
  Hem14 processing discordance and Hem15 mesoporphyrin-assay scope are explicit. All
  previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
