# Scientific self-review of aerobactin biosynthetic process

- Review: 20261213T161214Z-aerobactin-bacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-13T15:22:11Z
- Finished UTC: 2026-12-13T16:12:14Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

43 microbial graph edges retain explicit stoichiometry and scoped primary support. Conditional construct and source-access limits remain.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d5ecb3f82c314d8c793345c73c9c64b1bf0c7bcf.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| GO:0019270 | data/pathways/aerobactin-biosynthesis.yaml | maintained | aerobactin biosynthetic process |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | GO:0019270 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | GO:0019270 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | GO:0019270 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | GO:0019270 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | GO:0019270 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | GO:0019270 | ========== 8291 passed, 3 skipped, 12 warnings in 2609.56s (0:43:29) =========== |
| just lint | passed | True | GO:0019270 | All checks passed. |
| just render-pages | passed | True | GO:0019270 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | GO:0019270 | Original target mappings and all other parsed export rows remain unchanged. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch93/kgx | passed | True | GO:0019270 | All 43 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | GO:0019270 | No whitespace errors. |

## Scientific And Domain Assessments

### Native proteins and assayed constructs

identity: supported. Targets: GO:0019270.

Four native hvKP1 GenPept proteins retain exact source identities. The 574-aa IucA construct has a post-TEV GH remnant; IucB fusion removal and IucD detergent preparation remain scoped. WT IucC solution assemblies are distinct from the five-substitution M5 crystal construct.

### Chemical stoichiometry and pathway connections

graph: supported. Targets: GO:0019270.

Four directed Rhea equations and 24 typed material coefficients balance by elements and charge; four shared-intermediate connections are explicit. The issued citryl-ahLys chemical class has an unspecified citrate stereocenter; the measured 3S,2-prime-S member is separately described. The IUBMB ADP equation conflicts with its AMP-forming name and selected primary/Rhea chemistry.

### Experimental catalysis versus inference

evidence: supported. Targets: GO:0019270.

The 2018 reconstruction and stereoselectivity experiments support the four-enzyme route. IucD-only hydroxylysine was not detected. Native-substrate evidence is distinguished from 2016 surrogate nucleophiles and 2020 ordered-binding kinetics. WT IucC assembly populations shift with ATP/Mg under the reported solution conditions.

### Bidirectional source and graph coverage

completeness: supported. Targets: GO:0019270.

All 43 baseline edges retain explicit dispositions; all native values and changed draft values were read. Source identity, material roles, compound forms, organism scope, construct context and the limits of each cited primary representation were assessed.

### Remaining scientific and access limits

evidence: unknown. Targets: GO:0019270.

The 2018 original PDF and supplementary construct table were not recovered; main scientific text was inspected through web-indexed extraction. IucD-only free hydroxylysine was not detected; its role is supported in the complete reconstitution. CHEBI:63796 is a class with unspecified citrate stereocenter; the 3S,2-prime-S experimentally selected member remains explicit. Conditional recombinant assemblies and assay metal/protonation conventions do not establish every intracellular state.

### Native and generated agreement

representation: supported. Targets: GO:0019270.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | GO:0019270; MetaCyc:AEROBACTINSYN-PWY; MetaCyc:1.14.13.59-RXN; RHEA:23229; MetaCyc:N6-HYDROXYLYSINE-O-ACETYLTRANSFERASE-RXN; RHEA:22389; MetaCyc:RXN-13054; RHEA:32164; MetaCyc:RXN-13056; RHEA:32168; NCBIProtein:EMB09144.1; NCBIProtein:EMB09145.1; NCBIProtein:EMB09146.1; NCBIProtein:EMB09147.1; NCBITaxon:1267897; EC:6.3.2.38; MetaCyc:CPD-14069; CHEBI:63796; native-source-index.json; rhea-replay.json; desferrioxamine-chemistry-check.json; chemical-selected-statements.json | supports | Four directed Rhea equations and 24 typed material coefficients balance by elements and charge; four shared-intermediate connections are explicit. The issued citryl-ahLys chemical class has an unspecified citrate stereocenter; the measured 3S,2-prime-S member is separately described. The IUBMB ADP equation conflicts with its AMP-forming name and selected primary/Rhea chemistry. |
| identity | construct-sequence-check.json; source-specific reading receipts; Exact source-native sequences and explicitly qualified experimental preparations | supports | Four native hvKP1 GenPept proteins retain exact source identities. The 574-aa IucA construct has a post-TEV GH remnant; IucB fusion removal and IucD detergent preparation remain scoped. WT IucC solution assemblies are distinct from the five-substitution M5 crystal construct. |
| primary | PMID:29618511; PMID:27253399; PMID:32432457; primary-reading-receipts-in-progress.json; selected-primary-reading-receipt.json; retained originals and indexed text | supports | The 2018 reconstruction and stereoselectivity experiments support the four-enzyme route. IucD-only hydroxylysine was not detected. Native-substrate evidence is distinguished from 2016 surrogate nucleophiles and 2020 ordered-binding kinetics. WT IucC assembly populations shift with ATP/Mg under the reported solution conditions. |
| boundaries | Historical source recovery and acquisition receipts; source-gap report; Bounded catalog/workspace recovery, primary source ladder and selected-reading scopes | supports | The 2018 original PDF and supplementary construct table were not recovered; main scientific text was inspected through web-indexed extraction. IucD-only free hydroxylysine was not detected; its role is supported in the complete reconstitution. CHEBI:63796 is a class with unspecified citrate stereocenter; the 3S,2-prime-S experimentally selected member remains explicit. Conditional recombinant assemblies and assay metal/protonation conventions do not establish every intracellular state. |
| projection | data/pathways/aerobactin-biosynthesis.yaml; pages/records/GO_0019270.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 43 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/aerobactin-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The 2018 original PDF and supplementary construct table were not recovered; main scientific text was inspected through web-indexed extraction.
- IucD-only free hydroxylysine was not detected; its role is supported in the complete reconstitution.
- CHEBI:63796 is a class with unspecified citrate stereocenter; the 3S,2-prime-S experimentally selected member remains explicit.
- Conditional recombinant assemblies and assay metal/protonation conventions do not establish every intracellular state.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. All 93 edges retain local endpoints and scoped evidence. Fifty material coefficients, nine balanced equations and nine material handoffs were checked. The DesB carrier pair remains symbolic. DesA primary preparation and its native protein core are verified; IucC conditional assemblies and mutant structures are distinct. The unrecovered 2022 DesD supplement claim remains in historical provenance. Original data and indexed-text derivatives have explicit reading limits.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T161214Z-aerobactin-bacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of aerobactin biosynthetic process
started_at: '2026-12-13T15:22:11Z'
finished_at: '2026-12-13T16:12:14Z'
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
summary: 43 microbial graph edges retain explicit stoichiometry and scoped primary
  support. Conditional construct and source-access limits remain.
source:
  git_revision: d5ecb3f82c314d8c793345c73c9c64b1bf0c7bcf
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 496a7f9ef88e99a8a5eac8f1604faaae9849b75210e8b45974537d26ff16a694
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: aeb1b1afa69d64ffcbcf10f0ac953d09f1f9501261ccd5ad7cc464d7af5c71a5
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 2bc418432f0af6454951ba766f7ec53bc454ca66a9e3177f69a0823f9ddffcec
    role: context
  - path: data/pathways/aerobactin-biosynthesis.yaml
    sha256: 774f05e13d18f04e1d5be597dc90438806f2c0ce4842b3c1d8b60b494dc718d0
    role: target
  - path: research/causal_graphs/2026-12-10/aerobactin-bacteria-sources.json
    sha256: 56a47a1afb59d08acdd98e98d4954275073f5a66964ebdb001b5eb4a8bd05832
    role: context
  - path: research/causal_graphs/2026-12-10/ninety-third-batch-authority-additions.json
    sha256: a871d2ee5cd040fbe7d9548dc85c73c1ae9915d658d3538afc4b30f37a58202c
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: GO:0019270
  path: data/pathways/aerobactin-biosynthesis.yaml
  label: aerobactin biosynthetic process
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/aerobactin-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - GO:0019270
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0019270
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0019270
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0019270
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0019270
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0019270
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8291 passed, 3 skipped, 12 warnings in 2609.56s (0:43:29) ===========
  target_ids:
  - GO:0019270
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - GO:0019270
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - GO:0019270
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Original target mappings and all other parsed export rows remain unchanged.
  target_ids:
  - GO:0019270
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch93/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch93/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 43 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - GO:0019270
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - GO:0019270
evidence:
- evidence_id: native
  kind: database
  reference: GO:0019270; MetaCyc:AEROBACTINSYN-PWY; MetaCyc:1.14.13.59-RXN; RHEA:23229;
    MetaCyc:N6-HYDROXYLYSINE-O-ACETYLTRANSFERASE-RXN; RHEA:22389; MetaCyc:RXN-13054;
    RHEA:32164; MetaCyc:RXN-13056; RHEA:32168; NCBIProtein:EMB09144.1; NCBIProtein:EMB09145.1;
    NCBIProtein:EMB09146.1; NCBIProtein:EMB09147.1; NCBITaxon:1267897; EC:6.3.2.38;
    MetaCyc:CPD-14069; CHEBI:63796
  locator: native-source-index.json; rhea-replay.json; desferrioxamine-chemistry-check.json;
    chemical-selected-statements.json
  summary: Four directed Rhea equations and 24 typed material coefficients balance
    by elements and charge; four shared-intermediate connections are explicit. The
    issued citryl-ahLys chemical class has an unspecified citrate stereocenter; the
    measured 3S,2-prime-S member is separately described. The IUBMB ADP equation conflicts
    with its AMP-forming name and selected primary/Rhea chemistry.
  accessed_at: '2026-12-13T16:12:14Z'
  support: supports
- evidence_id: identity
  kind: record_content
  reference: construct-sequence-check.json; source-specific reading receipts
  locator: Exact source-native sequences and explicitly qualified experimental preparations
  summary: Four native hvKP1 GenPept proteins retain exact source identities. The
    574-aa IucA construct has a post-TEV GH remnant; IucB fusion removal and IucD
    detergent preparation remain scoped. WT IucC solution assemblies are distinct
    from the five-substitution M5 crystal construct.
  accessed_at: '2026-12-13T16:12:14Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:29618511; PMID:27253399; PMID:32432457
  locator: primary-reading-receipts-in-progress.json; selected-primary-reading-receipt.json;
    retained originals and indexed text
  summary: The 2018 reconstruction and stereoselectivity experiments support the four-enzyme
    route. IucD-only hydroxylysine was not detected. Native-substrate evidence is
    distinguished from 2016 surrogate nucleophiles and 2020 ordered-binding kinetics.
    WT IucC assembly populations shift with ATP/Mg under the reported solution conditions.
  accessed_at: '2026-12-13T16:12:14Z'
  support: supports
- evidence_id: boundaries
  kind: search
  reference: Historical source recovery and acquisition receipts; source-gap report
  locator: Bounded catalog/workspace recovery, primary source ladder and selected-reading
    scopes
  summary: The 2018 original PDF and supplementary construct table were not recovered;
    main scientific text was inspected through web-indexed extraction. IucD-only free
    hydroxylysine was not detected; its role is supported in the complete reconstitution.
    CHEBI:63796 is a class with unspecified citrate stereocenter; the 3S,2-prime-S
    experimentally selected member remains explicit. Conditional recombinant assemblies
    and assay metal/protonation conventions do not establish every intracellular state.
  search_scope: Named microbial pathway and exact source objects. Hidden and ignored
    local files included for bounded absence checks; failed access does not establish
    global source absence.
  accessed_at: '2026-12-13T16:12:14Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/aerobactin-biosynthesis.yaml; pages/records/GO_0019270.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-13T16:12:14Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 43 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/aerobactin-bacteria-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-13T16:12:14Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Native proteins and assayed constructs
  outcome: supported
  summary: Four native hvKP1 GenPept proteins retain exact source identities. The
    574-aa IucA construct has a post-TEV GH remnant; IucB fusion removal and IucD
    detergent preparation remain scoped. WT IucC solution assemblies are distinct
    from the five-substitution M5 crystal construct.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  target_ids:
  - GO:0019270
- assessment_id: material
  area: graph
  topic: Chemical stoichiometry and pathway connections
  outcome: supported
  summary: Four directed Rhea equations and 24 typed material coefficients balance
    by elements and charge; four shared-intermediate connections are explicit. The
    issued citryl-ahLys chemical class has an unspecified citrate stereocenter; the
    measured 3S,2-prime-S member is separately described. The IUBMB ADP equation conflicts
    with its AMP-forming name and selected primary/Rhea chemistry.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  target_ids:
  - GO:0019270
- assessment_id: causality
  area: evidence
  topic: Experimental catalysis versus inference
  outcome: supported
  summary: The 2018 reconstruction and stereoselectivity experiments support the four-enzyme
    route. IucD-only hydroxylysine was not detected. Native-substrate evidence is
    distinguished from 2016 surrogate nucleophiles and 2020 ordered-binding kinetics.
    WT IucC assembly populations shift with ATP/Mg under the reported solution conditions.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  target_ids:
  - GO:0019270
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source and graph coverage
  outcome: supported
  summary: All 43 baseline edges retain explicit dispositions; all native values and
    changed draft values were read. Source identity, material roles, compound forms,
    organism scope, construct context and the limits of each cited primary representation
    were assessed.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Four native hvKP1 GenPept proteins retain exact source identities. The
      574-aa IucA construct has a post-TEV GH remnant; IucB fusion removal and IucD
      detergent preparation remain scoped. WT IucC solution assemblies are distinct
      from the five-substitution M5 crystal construct.
    definition: Bounded scientific source and claim scope.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: The 2018 original PDF and supplementary construct table were not recovered;
      main scientific text was inspected through web-indexed extraction. IucD-only
      free hydroxylysine was not detected; its role is supported in the complete reconstitution.
      CHEBI:63796 is a class with unspecified citrate stereocenter; the 3S,2-prime-S
      experimentally selected member remains explicit. Conditional recombinant assemblies
      and assay metal/protonation conventions do not establish every intracellular
      state.
    definition: Bounded scientific source and claim scope.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Four directed Rhea equations and 24 typed material coefficients balance
      by elements and charge; four shared-intermediate connections are explicit. The
      issued citryl-ahLys chemical class has an unspecified citrate stereocenter;
      the measured 3S,2-prime-S member is separately described. The IUBMB ADP equation
      conflicts with its AMP-forming name and selected primary/Rhea chemistry.
    definition: Bounded scientific source and claim scope.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: The 2018 reconstruction and stereoselectivity experiments support the four-enzyme
      route. IucD-only hydroxylysine was not detected. Native-substrate evidence is
      distinguished from 2016 surrogate nucleophiles and 2020 ordered-binding kinetics.
      WT IucC assembly populations shift with ATP/Mg under the reported solution conditions.
    definition: Bounded scientific source and claim scope.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - GO:0019270
- assessment_id: limits
  area: evidence
  topic: Remaining scientific and access limits
  outcome: unknown
  summary: The 2018 original PDF and supplementary construct table were not recovered;
    main scientific text was inspected through web-indexed extraction. IucD-only free
    hydroxylysine was not detected; its role is supported in the complete reconstitution.
    CHEBI:63796 is a class with unspecified citrate stereocenter; the 3S,2-prime-S
    experimentally selected member remains explicit. Conditional recombinant assemblies
    and assay metal/protonation conventions do not establish every intracellular state.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  target_ids:
  - GO:0019270
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - GO:0019270
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The 2018 original PDF and supplementary construct table were not recovered; main
  scientific text was inspected through web-indexed extraction.
- IucD-only free hydroxylysine was not detected; its role is supported in the complete
  reconstitution.
- CHEBI:63796 is a class with unspecified citrate stereocenter; the 3S,2-prime-S experimentally
  selected member remains explicit.
- Conditional recombinant assemblies and assay metal/protonation conventions do not
  establish every intracellular state.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. All 93 edges retain local
  endpoints and scoped evidence. Fifty material coefficients, nine balanced equations
  and nine material handoffs were checked. The DesB carrier pair remains symbolic.
  DesA primary preparation and its native protein core are verified; IucC conditional
  assemblies and mutant structures are distinct. The unrecovered 2022 DesD supplement
  claim remains in historical provenance. Original data and indexed-text derivatives
  have explicit reading limits.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
