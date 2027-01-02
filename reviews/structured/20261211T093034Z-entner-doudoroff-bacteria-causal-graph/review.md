# Scientific self-review of the complete bacterial Entner–Doudoroff module

- Review: 20261211T093034Z-entner-doudoroff-bacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T08:31:50Z
- Finished UTC: 2026-12-11T09:30:34Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Thirty-eight edges retain all37 baseline facts,20balanced material roles,four exact handoffs,five module memberships and Eda trimer composition, while adding preparation-specific NADPH inhibition. Source beta specificity, alternative coenzymes and historical protein preparations remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base bbfbe94655ba936a3ab9730d6d0ccc5187c09f1a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| KEGG:M00008 | data/pathways/entner-doudoroff-pathway.yaml | maintained | Entner-Doudoroff pathway, glucose-6P =&gt; glyceraldehyde-3P + pyruvate |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | KEGG:M00008 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | KEGG:M00008 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | KEGG:M00008 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | KEGG:M00008 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | KEGG:M00008 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | KEGG:M00008 | ========== 8252 passed, 3 skipped, 12 warnings in 2737.68s (0:45:37) =========== |
| just lint | passed | True | KEGG:M00008 | All checks passed. |
| just render-pages | passed | True | KEGG:M00008 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | KEGG:M00008 | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch29/kgx | passed | True | KEGG:M00008 | All 38 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | KEGG:M00008 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and preparation identity

identity: supported. Targets: KEGG:M00008.

All four current reviewed K12 protein entries, selected native Eda complex/monomer22.5 frames and the exact chemical structures were inspected. Annotation taxon fields were removed from assay_taxon slots. Current sequences are not asserted identical to historical clones; Edd sequence conflict remains qualified.

### Complete material chemistry

graph: supported. Targets: KEGG:M00008.

All37 baseline facts and the unchanged Eda identity mapping are preserved. Two beta-specific KEGG alternatives independently balance and converge on three Rhea reactions; exact20material roles and four handoffs are retained. Module ORTHOLOGY includes both alternatives although REACTION summary/inverse MODULE differ; R02736 equation/comment reversibility differences remain explicit.

### Catalysis and inhibition scope

evidence: supported. Targets: KEGG:M00008.

Original full scientific bodies and all selected original figures support preparation-specific Zwf,Pgl,Edd and Eda evidence. The2012 thrombin-cleaved Zwf supports NADPH inhibition;2016 TEV/mutant analysis and sequence supplement are separate. Edd coupled-lysate sensitivity is not direct Edd EPR. Eda WT comparator, explicit mutant-expression Methods and earlier pKK223 trimer are kept distinct; LDH/NADH is a reporter.

### Bidirectional source coverage

completeness: supported. Targets: KEGG:M00008.

Complete119-line lossless draft projection,38edges,51references and all qualifiers read. Twelve exact quote instances verified. Chemistry, order, all four proteins, Eda trimer, Edd annotation-level cofactor and Eda location remain; one direct NADPH inhibition edge added with its preparation boundary.

### Unresolved preparation and source scope

evidence: unknown. Targets: KEGG:M00008.

KEGG source-field differences remain explicit. Edd cluster type/count retain annotation inference; other enzymes EPR/iron-release measurements are not transferred. Eda WT preparation is not independently specified by mutant-expression Methods. Original historical donor/full sequences, direct physiological donor flux and2012 supplement remain unresolved. CsrA positive indirect expression results conflict with a negative heading/current annotation; no direct Eda inhibition edge is inferred.

### Native and generated agreement

representation: supported. Targets: KEGG:M00008.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | KEGG:M00008 and18native KEGG entries; Rhea142; ChEBI255; four reviewed UniProt entries; exact native Eda frames; Complete selected original source objects and pinned replay. | supports | All37 baseline facts and the unchanged Eda identity mapping are preserved. Two beta-specific KEGG alternatives independently balance and converge on three Rhea reactions; exact20material roles and four handoffs are retained. Module ORTHOLOGY includes both alternatives although REACTION summary/inverse MODULE differ; R02736 equation/comment reversibility differences remain explicit. |
| identity | KEGG:M00008 and18native KEGG entries; Rhea142; ChEBI255; four reviewed UniProt entries; exact native Eda frames; Complete selected original source objects and pinned replay. | supports | All four current reviewed K12 protein entries, selected native Eda complex/monomer22.5 frames and the exact chemical structures were inspected. Annotation taxon fields were removed from assay_taxon slots. Current sequences are not asserted identical to historical clones; Edd sequence conflict remains qualified. |
| primary | PMID:22519976; PMID:27010804; PMID:15576773; PMID:17962400; PMID:17102132; PMID:11274385; PMID:15659677; Original14-page Wiley PDF; original PMC4807051 JATS/seven figures/S1Table; original PMC532434/PMC2211689/PMC5136138/PMC31111/PMC545716 full scientific bodies, tables and figures. | supports | Original full scientific bodies and all selected original figures support preparation-specific Zwf,Pgl,Edd and Eda evidence. The2012 thrombin-cleaved Zwf supports NADPH inhibition;2016 TEV/mutant analysis and sequence supplement are separate. Edd coupled-lysate sensitivity is not direct Edd EPR. Eda WT comparator, explicit mutant-expression Methods and earlier pKK223 trimer are kept distinct; LDH/NADH is a reporter. |
| boundaries | PMID:22519976; PMID:27010804; PMID:15576773; PMID:17962400; PMID:17102132; PMID:11274385; PMID:15659677; Original14-page Wiley PDF; original PMC4807051 JATS/seven figures/S1Table; original PMC532434/PMC2211689/PMC5136138/PMC31111/PMC545716 full scientific bodies, tables and figures. | supports | KEGG source-field differences remain explicit. Edd cluster type/count retain annotation inference; other enzymes EPR/iron-release measurements are not transferred. Eda WT preparation is not independently specified by mutant-expression Methods. Original historical donor/full sequences, direct physiological donor flux and2012 supplement remain unresolved. CsrA positive indirect expression results conflict with a negative heading/current annotation; no direct Eda inhibition edge is inferred. |
| projection | data/pathways/entner-doudoroff-pathway.yaml; pages/records/KEGG_M00008.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 38 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/entner-doudoroff-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- KEGG source-field differences remain explicit. Edd cluster type/count retain annotation inference; other enzymes EPR/iron-release measurements are not transferred. Eda WT preparation is not independently specified by mutant-expression Methods. Original historical donor/full sequences, direct physiological donor flux and2012 supplement remain unresolved. CsrA positive indirect expression results conflict with a negative heading/current annotation; no direct Eda inhibition edge is inferred.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Sixty-seven graph edges preserve generic versus beta-specific glucose chemistry, thirty-four balanced material roles, six handoffs and four unchanged source mappings. No new authority terms were needed. All primary preparation and inference limits remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T093034Z-entner-doudoroff-bacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of the complete bacterial Entner–Doudoroff module
started_at: '2026-12-11T08:31:50Z'
finished_at: '2026-12-11T09:30:34Z'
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
summary: Thirty-eight edges retain all37 baseline facts,20balanced material roles,four
  exact handoffs,five module memberships and Eda trimer composition, while adding
  preparation-specific NADPH inhibition. Source beta specificity, alternative coenzymes
  and historical protein preparations remain explicit.
source:
  git_revision: bbfbe94655ba936a3ab9730d6d0ccc5187c09f1a
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 88036715a12291b357d603b338ff84b71be4aa7a85f20b12116aeb27c605d157
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 75190db148fa17fbe6806ccf02890661ba3f2c61310f2919d1912ee07828a695
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 4d0bd1cd6c31e02d1936472f1f82befcd93d09f8166463b7bda8161dfbf6f150
    role: context
  - path: data/pathways/entner-doudoroff-pathway.yaml
    sha256: 0ed8fca3c4045314a04eddb7ba114ad80d7125829145e06e588ba2ee06928fee
    role: target
  - path: research/causal_graphs/2026-12-10/entner-doudoroff-bacteria-sources.json
    sha256: a96a045a526c5a847ae9966847777a7def7ccbd1b8748dcc0d4d06050d8dd138
    role: context
  - path: research/causal_graphs/2026-12-10/twenty-ninth-batch-authority-additions.json
    sha256: e79a716a67e4d3c79035660577b606257b37efadf90974ce620cf8952c72e8f0
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: KEGG:M00008
  path: data/pathways/entner-doudoroff-pathway.yaml
  label: Entner-Doudoroff pathway, glucose-6P => glyceraldehyde-3P + pyruvate
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/entner-doudoroff-pathway.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - KEGG:M00008
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - KEGG:M00008
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - KEGG:M00008
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - KEGG:M00008
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - KEGG:M00008
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - KEGG:M00008
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2737.68s (0:45:37) ===========
  target_ids:
  - KEGG:M00008
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - KEGG:M00008
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - KEGG:M00008
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - KEGG:M00008
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch29/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch29/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 38 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - KEGG:M00008
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - KEGG:M00008
evidence:
- evidence_id: native
  kind: database
  reference: KEGG:M00008 and18native KEGG entries; Rhea142; ChEBI255; four reviewed
    UniProt entries; exact native Eda frames
  locator: Complete selected original source objects and pinned replay.
  summary: All37 baseline facts and the unchanged Eda identity mapping are preserved.
    Two beta-specific KEGG alternatives independently balance and converge on three
    Rhea reactions; exact20material roles and four handoffs are retained. Module ORTHOLOGY
    includes both alternatives although REACTION summary/inverse MODULE differ; R02736
    equation/comment reversibility differences remain explicit.
  accessed_at: '2026-12-11T09:30:34Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: KEGG:M00008 and18native KEGG entries; Rhea142; ChEBI255; four reviewed
    UniProt entries; exact native Eda frames
  locator: Complete selected original source objects and pinned replay.
  summary: All four current reviewed K12 protein entries, selected native Eda complex/monomer22.5
    frames and the exact chemical structures were inspected. Annotation taxon fields
    were removed from assay_taxon slots. Current sequences are not asserted identical
    to historical clones; Edd sequence conflict remains qualified.
  accessed_at: '2026-12-11T09:30:34Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:22519976; PMID:27010804; PMID:15576773; PMID:17962400; PMID:17102132;
    PMID:11274385; PMID:15659677
  locator: Original14-page Wiley PDF; original PMC4807051 JATS/seven figures/S1Table;
    original PMC532434/PMC2211689/PMC5136138/PMC31111/PMC545716 full scientific bodies,
    tables and figures.
  summary: Original full scientific bodies and all selected original figures support
    preparation-specific Zwf,Pgl,Edd and Eda evidence. The2012 thrombin-cleaved Zwf
    supports NADPH inhibition;2016 TEV/mutant analysis and sequence supplement are
    separate. Edd coupled-lysate sensitivity is not direct Edd EPR. Eda WT comparator,
    explicit mutant-expression Methods and earlier pKK223 trimer are kept distinct;
    LDH/NADH is a reporter.
  accessed_at: '2026-12-11T09:30:34Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PMID:22519976; PMID:27010804; PMID:15576773; PMID:17962400; PMID:17102132;
    PMID:11274385; PMID:15659677
  locator: Original14-page Wiley PDF; original PMC4807051 JATS/seven figures/S1Table;
    original PMC532434/PMC2211689/PMC5136138/PMC31111/PMC545716 full scientific bodies,
    tables and figures.
  summary: KEGG source-field differences remain explicit. Edd cluster type/count retain
    annotation inference; other enzymes EPR/iron-release measurements are not transferred.
    Eda WT preparation is not independently specified by mutant-expression Methods.
    Original historical donor/full sequences, direct physiological donor flux and2012
    supplement remain unresolved. CsrA positive indirect expression results conflict
    with a negative heading/current annotation; no direct Eda inhibition edge is inferred.
  accessed_at: '2026-12-11T09:30:34Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/entner-doudoroff-pathway.yaml; pages/records/KEGG_M00008.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T09:30:34Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 38 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/entner-doudoroff-bacteria-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T09:30:34Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Reference and preparation identity
  outcome: supported
  summary: All four current reviewed K12 protein entries, selected native Eda complex/monomer22.5
    frames and the exact chemical structures were inspected. Annotation taxon fields
    were removed from assay_taxon slots. Current sequences are not asserted identical
    to historical clones; Edd sequence conflict remains qualified.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - KEGG:M00008
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: All37 baseline facts and the unchanged Eda identity mapping are preserved.
    Two beta-specific KEGG alternatives independently balance and converge on three
    Rhea reactions; exact20material roles and four handoffs are retained. Module ORTHOLOGY
    includes both alternatives although REACTION summary/inverse MODULE differ; R02736
    equation/comment reversibility differences remain explicit.
  evidence_ids:
  - native
  target_ids:
  - KEGG:M00008
- assessment_id: causality
  area: evidence
  topic: Catalysis and inhibition scope
  outcome: supported
  summary: Original full scientific bodies and all selected original figures support
    preparation-specific Zwf,Pgl,Edd and Eda evidence. The2012 thrombin-cleaved Zwf
    supports NADPH inhibition;2016 TEV/mutant analysis and sequence supplement are
    separate. Edd coupled-lysate sensitivity is not direct Edd EPR. Eda WT comparator,
    explicit mutant-expression Methods and earlier pKK223 trimer are kept distinct;
    LDH/NADH is a reporter.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - KEGG:M00008
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: Complete119-line lossless draft projection,38edges,51references and all
    qualifiers read. Twelve exact quote instances verified. Chemistry, order, all
    four proteins, Eda trimer, Edd annotation-level cofactor and Eda location remain;
    one direct NADPH inhibition edge added with its preparation boundary.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: K12 references, MG1655-derived Pgl and LC106 lysates, BL21(DE3) recombinant
      constructs and pKK223/native-versus-SeMet Eda crystals retain separate scope.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All37 baseline facts and the unchanged Eda identity mapping are preserved.
      Two beta-specific KEGG alternatives independently balance and converge on three
      Rhea reactions; exact20material roles and four handoffs are retained. Module
      ORTHOLOGY includes both alternatives although REACTION summary/inverse MODULE
      differ; R02736 equation/comment reversibility differences remain explicit.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Complete119-line lossless draft projection,38edges,51references and all
      qualifiers read. Twelve exact quote instances verified. Chemistry, order, all
      four proteins, Eda trimer, Edd annotation-level cofactor and Eda location remain;
      one direct NADPH inhibition edge added with its preparation boundary.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Reference annotations, direct biochemical/genetic observations, structure
      and kinetic models retain separate evidence levels.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - KEGG:M00008
- assessment_id: limits
  area: evidence
  topic: Unresolved preparation and source scope
  outcome: unknown
  summary: KEGG source-field differences remain explicit. Edd cluster type/count retain
    annotation inference; other enzymes EPR/iron-release measurements are not transferred.
    Eda WT preparation is not independently specified by mutant-expression Methods.
    Original historical donor/full sequences, direct physiological donor flux and2012
    supplement remain unresolved. CsrA positive indirect expression results conflict
    with a negative heading/current annotation; no direct Eda inhibition edge is inferred.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - KEGG:M00008
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - KEGG:M00008
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- KEGG source-field differences remain explicit. Edd cluster type/count retain annotation
  inference; other enzymes EPR/iron-release measurements are not transferred. Eda
  WT preparation is not independently specified by mutant-expression Methods. Original
  historical donor/full sequences, direct physiological donor flux and2012 supplement
  remain unresolved. CsrA positive indirect expression results conflict with a negative
  heading/current annotation; no direct Eda inhibition edge is inferred.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Sixty-seven graph
  edges preserve generic versus beta-specific glucose chemistry, thirty-four balanced
  material roles, six handoffs and four unchanged source mappings. No new authority
  terms were needed. All primary preparation and inference limits remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
