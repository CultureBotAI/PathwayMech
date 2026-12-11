# Scientific self-review of source-defined yeast NAD degradation model

- Review: 20261211T051301Z-nad-degradation-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T03:45:46Z
- Finished UTC: 2026-12-11T05:13:01Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The source-defined two-step model has twenty evidence-bearing edges and nine balanced material roles. Npy1's contextual activity label is reconciled with its native NAD+ equation and endpoints despite a conflicting NADH type. Primary abstracts support Npy1 NAD+ hydrolysis; Smn1's AMP assignment remains an inference from genetics, metabolomics and similarity. A continuous periplasmic pathway is not established.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 4f87113d33a56757c2d422ef64d80597e66bd149.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PERIPLASMA-NAD-DEGRADATION | data/pathways/periplasmic-nad-degradation.yaml | maintained | periplasmic NAD degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PERIPLASMA-NAD-DEGRADATION | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PERIPLASMA-NAD-DEGRADATION | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PERIPLASMA-NAD-DEGRADATION | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PERIPLASMA-NAD-DEGRADATION | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PERIPLASMA-NAD-DEGRADATION | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PERIPLASMA-NAD-DEGRADATION | ========== 8252 passed, 3 skipped, 12 warnings in 3858.77s (1:04:18) =========== |
| just lint | passed | True | gomodel:YeastPathways_PERIPLASMA-NAD-DEGRADATION | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PERIPLASMA-NAD-DEGRADATION | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PERIPLASMA-NAD-DEGRADATION | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch23/kgx | passed | True | gomodel:YeastPathways_PERIPLASMA-NAD-DEGRADATION | All 20 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PERIPLASMA-NAD-DEGRADATION | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_PERIPLASMA-NAD-DEGRADATION.

Reviewed S288c Npy1 P53164 and Smn1 P38887 map exactly to existing SGD nodes. The Npy1 modern NAD-RNA name includes homology-based function distinct from this free-NAD reaction. Recombinant Npy1 characterization, N-terminal GFP-Npy1 localization, Smn1 deletion/overexpression metabolomics and GAL-induced C-terminal Smn1-GFP secretion are distinct experimental preparations.

### Complete material chemistry

graph: supported. Targets: gomodel:YeastPathways_PERIPLASMA-NAD-DEGRADATION.

All fifteen original GO-CAM facts and four available YeastCyc frames were inspected. Thirteen facts remain represented, with both prior generic cytosolic activity exclusions retained. Rhea11801 NAD+ hydrolysis produces two formal hydrons; Rhea29376 represents AMP hydrolysis. All nine roles balance atoms and charge. The historical pathway frame cautions that extracellular NAD metabolism in yeast is unestablished, and its membership is not promoted to a shared-compartment causal route.

### Catalytic and cofactor evidence

evidence: supported. Targets: gomodel:YeastPathways_PERIPLASMA-NAD-DEGRADATION.

Xu2000 and AbdelRaheim2001 abstracts support purified or recombinant Npy1 use of NAD+ as well as preferred NADH; their substrate-activity comparisons are not pooled across preparations. The latter reports GFP-Npy1 colocalization with peroxisomal thiolase. Cohen2022 cellular metabolomics after Smn1 deletion versus overexpression supports an inferred metabolic role, and medium/cell GFP immunoblot with mCherry control supports secretion under induction. Neither experiment directly assays purified Smn1 AMP turnover.

### Bidirectional source coverage

completeness: supported. Targets: gomodel:YeastPathways_PERIPLASMA-NAD-DEGRADATION.

The complete maintained and generated baselines, all native facts, four frames, both full protein annotation projections and two full balanced Rhea families were read. All represented source facts remain accounted for and one abstract-supported Npy1 catalytic relation is added. Missing purified Smn1 biochemistry, native extracellular flux and shared-compartment evidence remain unresolved scientific limitations rather than assumed completed mechanisms.

### Unresolved experimental scope

evidence: unknown. Targets: gomodel:YeastPathways_PERIPLASMA-NAD-DEGRADATION.

Npy1 full Methods were inaccessible. Mg/Mn activation does not measure the homology-annotated three-Mg/one-Zn stoichiometry or physiological requirement. Smn1 zinc is inferred from human homology, and high-throughput vacuolar annotation has a separate scope from induced secretion. Smn1 original figure panels and SupplementaryTable7 were unavailable; full scientific main text and original preproof legends were read. Proposed feedback and limiting-step interpretations are not causal regulatory edges. Peroxisomal Npy1 and induced secreted Smn1 do not prove metabolite transfer or a contiguous periplasmic route.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PERIPLASMA-NAD-DEGRADATION.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_PERIPLASMA-NAD-DEGRADATION; original native source; Rhea142; ChEBI255; Complete exact source objects and evidence annotations. | supports | All fifteen original GO-CAM facts and four available YeastCyc frames were inspected. Thirteen facts remain represented, with both prior generic cytosolic activity exclusions retained. Rhea11801 NAD+ hydrolysis produces two formal hydrons; Rhea29376 represents AMP hydrolysis. All nine roles balance atoms and charge. The historical pathway frame cautions that extracellular NAD metabolism in yeast is unestablished, and its membership is not promoted to a shared-compartment causal route. |
| identity | UniProtKB:P53164; UniProtKB:P38887; Complete exact source objects and evidence annotations. | supports | Reviewed S288c Npy1 P53164 and Smn1 P38887 map exactly to existing SGD nodes. The Npy1 modern NAD-RNA name includes homology-based function distinct from this free-NAD reaction. Recombinant Npy1 characterization, N-terminal GFP-Npy1 localization, Smn1 deletion/overexpression metabolomics and GAL-induced C-terminal Smn1-GFP secretion are distinct experimental preparations. |
| primary | PMID:10873676; PMID:11361135; PMID:35123996; Both Npy1 primary abstracts read in original Europe PMC core responses. Cohen2022 full scientific main text and Methods read through retained Tavily PMC extraction; original institutional-repository Journal Pre-proofs PDF scientific content and all figure legends inspected, including original pages7,14,21 visually. The PDF contains no experimental figure panels; none are claimed inspected. | supports | Xu2000 and AbdelRaheim2001 abstracts support purified or recombinant Npy1 use of NAD+ as well as preferred NADH; their substrate-activity comparisons are not pooled across preparations. The latter reports GFP-Npy1 colocalization with peroxisomal thiolase. Cohen2022 cellular metabolomics after Smn1 deletion versus overexpression supports an inferred metabolic role, and medium/cell GFP immunoblot with mCherry control supports secretion under induction. Neither experiment directly assays purified Smn1 AMP turnover. |
| boundaries | PMID:10873676; PMID:11361135; PMID:35123996; Both Npy1 primary abstracts read in original Europe PMC core responses. Cohen2022 full scientific main text and Methods read through retained Tavily PMC extraction; original institutional-repository Journal Pre-proofs PDF scientific content and all figure legends inspected, including original pages7,14,21 visually. The PDF contains no experimental figure panels; none are claimed inspected. | supports | Npy1 full Methods were inaccessible. Mg/Mn activation does not measure the homology-annotated three-Mg/one-Zn stoichiometry or physiological requirement. Smn1 zinc is inferred from human homology, and high-throughput vacuolar annotation has a separate scope from induced secretion. Smn1 original figure panels and SupplementaryTable7 were unavailable; full scientific main text and original preproof legends were read. Proposed feedback and limiting-step interpretations are not causal regulatory edges. Peroxisomal Npy1 and induced secreted Smn1 do not prove metabolite transfer or a contiguous periplasmic route. |
| projection | data/pathways/periplasmic-nad-degradation.yaml; pages/records/gomodel_YeastPathways_PERIPLASMA-NAD-DEGRADATION.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 20 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/nad-degradation-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Full Npy1 Methods were inaccessible; its two primary abstracts have different relative substrate-activity descriptions and are not merged into one preparation.
- Smn1 function is inferred from similarity and genetic metabolomics, not a purified AMP assay; proposed feedback is not a demonstrated regulatory mechanism.
- Smn1 figure panels and Supplementary Table7 were unavailable; source-scoped main text and original preproof legends support bounded claims.
- Periplasmic pathway identity is source-defined; shared-compartment sequential flux, metabolite transfer and physiological metal stoichiometry remain unestablished.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All eight cohort records were held unchanged during the shared required full suite. Three independent Rhea identities were added and all four families matched the current balanced source. Twenty-four material roles and all represented native facts remain accounted for. Direct Nrk1/Nma1 and abstract-level Nma2/Npy1 evidence retain preparation scope; Smn1 AMP function remains inferred, and a continuous periplasmic route is unestablished. Previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T051301Z-nad-degradation-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of source-defined yeast NAD degradation model
started_at: '2026-12-11T03:45:46Z'
finished_at: '2026-12-11T05:13:01Z'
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
summary: The source-defined two-step model has twenty evidence-bearing edges and nine
  balanced material roles. Npy1's contextual activity label is reconciled with its
  native NAD+ equation and endpoints despite a conflicting NADH type. Primary abstracts
  support Npy1 NAD+ hydrolysis; Smn1's AMP assignment remains an inference from genetics,
  metabolomics and similarity. A continuous periplasmic pathway is not established.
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
  - path: data/pathways/periplasmic-nad-degradation.yaml
    sha256: 6895f055be42361bac5939b8f925ef7465d5b664fa12c7624c0b673db531de6e
    role: target
  - path: research/causal_graphs/2026-12-10/nad-degradation-yeast-sources.json
    sha256: e17fe9aa7ba7fba65ea2af6078598f2a9b6a23d00b4415ba909bb64d22247a15
    role: context
  - path: research/causal_graphs/2026-12-10/twenty-third-batch-authority-additions.json
    sha256: b3359ae6411cdcb86804e611849a81d4886f86f2b488a9cc11665357a831aedb
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PERIPLASMA-NAD-DEGRADATION
  path: data/pathways/periplasmic-nad-degradation.yaml
  label: periplasmic NAD degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/periplasmic-nad-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PERIPLASMA-NAD-DEGRADATION
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PERIPLASMA-NAD-DEGRADATION
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PERIPLASMA-NAD-DEGRADATION
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PERIPLASMA-NAD-DEGRADATION
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PERIPLASMA-NAD-DEGRADATION
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PERIPLASMA-NAD-DEGRADATION
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 3858.77s (1:04:18) ===========
  target_ids:
  - gomodel:YeastPathways_PERIPLASMA-NAD-DEGRADATION
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PERIPLASMA-NAD-DEGRADATION
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PERIPLASMA-NAD-DEGRADATION
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - gomodel:YeastPathways_PERIPLASMA-NAD-DEGRADATION
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch23/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch23/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 20 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PERIPLASMA-NAD-DEGRADATION
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PERIPLASMA-NAD-DEGRADATION
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_PERIPLASMA-NAD-DEGRADATION; original native source;
    Rhea142; ChEBI255
  locator: Complete exact source objects and evidence annotations.
  summary: All fifteen original GO-CAM facts and four available YeastCyc frames were
    inspected. Thirteen facts remain represented, with both prior generic cytosolic
    activity exclusions retained. Rhea11801 NAD+ hydrolysis produces two formal hydrons;
    Rhea29376 represents AMP hydrolysis. All nine roles balance atoms and charge.
    The historical pathway frame cautions that extracellular NAD metabolism in yeast
    is unestablished, and its membership is not promoted to a shared-compartment causal
    route.
  accessed_at: '2026-12-11T05:13:01Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P53164; UniProtKB:P38887
  locator: Complete exact source objects and evidence annotations.
  summary: Reviewed S288c Npy1 P53164 and Smn1 P38887 map exactly to existing SGD
    nodes. The Npy1 modern NAD-RNA name includes homology-based function distinct
    from this free-NAD reaction. Recombinant Npy1 characterization, N-terminal GFP-Npy1
    localization, Smn1 deletion/overexpression metabolomics and GAL-induced C-terminal
    Smn1-GFP secretion are distinct experimental preparations.
  accessed_at: '2026-12-11T05:13:01Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:10873676; PMID:11361135; PMID:35123996
  locator: Both Npy1 primary abstracts read in original Europe PMC core responses.
    Cohen2022 full scientific main text and Methods read through retained Tavily PMC
    extraction; original institutional-repository Journal Pre-proofs PDF scientific
    content and all figure legends inspected, including original pages7,14,21 visually.
    The PDF contains no experimental figure panels; none are claimed inspected.
  summary: Xu2000 and AbdelRaheim2001 abstracts support purified or recombinant Npy1
    use of NAD+ as well as preferred NADH; their substrate-activity comparisons are
    not pooled across preparations. The latter reports GFP-Npy1 colocalization with
    peroxisomal thiolase. Cohen2022 cellular metabolomics after Smn1 deletion versus
    overexpression supports an inferred metabolic role, and medium/cell GFP immunoblot
    with mCherry control supports secretion under induction. Neither experiment directly
    assays purified Smn1 AMP turnover.
  accessed_at: '2026-12-11T05:13:01Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PMID:10873676; PMID:11361135; PMID:35123996
  locator: Both Npy1 primary abstracts read in original Europe PMC core responses.
    Cohen2022 full scientific main text and Methods read through retained Tavily PMC
    extraction; original institutional-repository Journal Pre-proofs PDF scientific
    content and all figure legends inspected, including original pages7,14,21 visually.
    The PDF contains no experimental figure panels; none are claimed inspected.
  summary: Npy1 full Methods were inaccessible. Mg/Mn activation does not measure
    the homology-annotated three-Mg/one-Zn stoichiometry or physiological requirement.
    Smn1 zinc is inferred from human homology, and high-throughput vacuolar annotation
    has a separate scope from induced secretion. Smn1 original figure panels and SupplementaryTable7
    were unavailable; full scientific main text and original preproof legends were
    read. Proposed feedback and limiting-step interpretations are not causal regulatory
    edges. Peroxisomal Npy1 and induced secreted Smn1 do not prove metabolite transfer
    or a contiguous periplasmic route.
  accessed_at: '2026-12-11T05:13:01Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/periplasmic-nad-degradation.yaml; pages/records/gomodel_YeastPathways_PERIPLASMA-NAD-DEGRADATION.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T05:13:01Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 20 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/nad-degradation-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T05:13:01Z'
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
  summary: Reviewed S288c Npy1 P53164 and Smn1 P38887 map exactly to existing SGD
    nodes. The Npy1 modern NAD-RNA name includes homology-based function distinct
    from this free-NAD reaction. Recombinant Npy1 characterization, N-terminal GFP-Npy1
    localization, Smn1 deletion/overexpression metabolomics and GAL-induced C-terminal
    Smn1-GFP secretion are distinct experimental preparations.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_PERIPLASMA-NAD-DEGRADATION
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: All fifteen original GO-CAM facts and four available YeastCyc frames were
    inspected. Thirteen facts remain represented, with both prior generic cytosolic
    activity exclusions retained. Rhea11801 NAD+ hydrolysis produces two formal hydrons;
    Rhea29376 represents AMP hydrolysis. All nine roles balance atoms and charge.
    The historical pathway frame cautions that extracellular NAD metabolism in yeast
    is unestablished, and its membership is not promoted to a shared-compartment causal
    route.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_PERIPLASMA-NAD-DEGRADATION
- assessment_id: causality
  area: evidence
  topic: Catalytic and cofactor evidence
  outcome: supported
  summary: Xu2000 and AbdelRaheim2001 abstracts support purified or recombinant Npy1
    use of NAD+ as well as preferred NADH; their substrate-activity comparisons are
    not pooled across preparations. The latter reports GFP-Npy1 colocalization with
    peroxisomal thiolase. Cohen2022 cellular metabolomics after Smn1 deletion versus
    overexpression supports an inferred metabolic role, and medium/cell GFP immunoblot
    with mCherry control supports secretion under induction. Neither experiment directly
    assays purified Smn1 AMP turnover.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_PERIPLASMA-NAD-DEGRADATION
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: The complete maintained and generated baselines, all native facts, four
    frames, both full protein annotation projections and two full balanced Rhea families
    were read. All represented source facts remain accounted for and one abstract-supported
    Npy1 catalytic relation is added. Missing purified Smn1 biochemistry, native extracellular
    flux and shared-compartment evidence remain unresolved scientific limitations
    rather than assumed completed mechanisms.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: S288c reference protein identities are distinct from BY4741-derived Smn1
      experiments and E. coli expression of yeast Npy1. Nematode and human homolog
      evidence is not treated as a direct yeast experiment.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All fifteen original GO-CAM facts and four available YeastCyc frames were
      inspected. Thirteen facts remain represented, with both prior generic cytosolic
      activity exclusions retained. Rhea11801 NAD+ hydrolysis produces two formal
      hydrons; Rhea29376 represents AMP hydrolysis. All nine roles balance atoms and
      charge. The historical pathway frame cautions that extracellular NAD metabolism
      in yeast is unestablished, and its membership is not promoted to a shared-compartment
      causal route.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: The complete maintained and generated baselines, all native facts, four
      frames, both full protein annotation projections and two full balanced Rhea
      families were read. All represented source facts remain accounted for and one
      abstract-supported Npy1 catalytic relation is added. Missing purified Smn1 biochemistry,
      native extracellular flux and shared-compartment evidence remain unresolved
      scientific limitations rather than assumed completed mechanisms.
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
  - gomodel:YeastPathways_PERIPLASMA-NAD-DEGRADATION
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: Npy1 full Methods were inaccessible. Mg/Mn activation does not measure
    the homology-annotated three-Mg/one-Zn stoichiometry or physiological requirement.
    Smn1 zinc is inferred from human homology, and high-throughput vacuolar annotation
    has a separate scope from induced secretion. Smn1 original figure panels and SupplementaryTable7
    were unavailable; full scientific main text and original preproof legends were
    read. Proposed feedback and limiting-step interpretations are not causal regulatory
    edges. Peroxisomal Npy1 and induced secreted Smn1 do not prove metabolite transfer
    or a contiguous periplasmic route.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_PERIPLASMA-NAD-DEGRADATION
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_PERIPLASMA-NAD-DEGRADATION
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Full Npy1 Methods were inaccessible; its two primary abstracts have different relative
  substrate-activity descriptions and are not merged into one preparation.
- Smn1 function is inferred from similarity and genetic metabolomics, not a purified
  AMP assay; proposed feedback is not a demonstrated regulatory mechanism.
- Smn1 figure panels and Supplementary Table7 were unavailable; source-scoped main
  text and original preproof legends support bounded claims.
- Periplasmic pathway identity is source-defined; shared-compartment sequential flux,
  metabolite transfer and physiological metal stoichiometry remain unestablished.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- All eight cohort records were held unchanged during the shared required full suite.
  Three independent Rhea identities were added and all four families matched the current
  balanced source. Twenty-four material roles and all represented native facts remain
  accounted for. Direct Nrk1/Nma1 and abstract-level Nma2/Npy1 evidence retain preparation
  scope; Smn1 AMP function remains inferred, and a continuous periplasmic route is
  unestablished. Previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
