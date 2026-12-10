# E. coli cysteine synthesis: balanced route and condition-specific CysE-CysK regulation

- Review: 20261210T163825Z-cysteine-ecoli-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T16:07:43Z
- Finished UTC: 2026-12-10T16:38:25Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

All 18 original endpoints are retained with eight balanced material coefficients, two memberships and an O-acetylserine handoff. Qualified primary CysE/CysK activities, PLP support and reciprocal regulation separate measured effects from annotations and physiological interpretations.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 03f40c4c1c07e8ed2d0ac1b2ab6e6ad3fe8c985b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:CYSTSYN-PWY | data/pathways/l-cysteine-biosynthesis-i.yaml | maintained | L-cysteine biosynthesis I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:CYSTSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:CYSTSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:CYSTSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:CYSTSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:CYSTSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:CYSTSYN-PWY | ========== 8252 passed, 3 skipped, 12 warnings in 2366.30s (0:39:26) =========== |
| just lint | passed | True | MetaCyc:CYSTSYN-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:CYSTSYN-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:CYSTSYN-PWY | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch9/kgx | passed | True | MetaCyc:CYSTSYN-PWY | All 27 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:CYSTSYN-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:CYSTSYN-PWY.

CysE/CysK/CysM reference activities retain evidence tiers. Exact complete recombinant sequences are unresolved; no unsupported CysM or CysK localization is added.

### Complete material chemistry

graph: supported. Targets: MetaCyc:CYSTSYN-PWY.

Both reactions balance using hydrosulfide. Neutral sulfide/proton source conventions are distinguished from the Rhea equation; the intermediate handoff is not channeling.

### Catalytic and regulatory evidence

evidence: supported. Targets: MetaCyc:CYSTSYN-PWY.

Cleaved CysE acetyltransferase and recombinant CysK cysteine formation support catalysis. CysK relieves serine substrate inhibition of CysE, while CysE partially inhibits CysK. Cysteine feedback potency depends on complex and substrate conditions.

### Bidirectional source coverage

completeness: supported. Targets: MetaCyc:CYSTSYN-PWY.

All source reactions and original endpoints retained. Source oligomer annotations and schematic models are assessed without adding fixed assemblies or atomic causal steps.

### Unresolved experimental scope

evidence: unknown. Targets: MetaCyc:CYSTSYN-PWY.

No fixed physiological complex stoichiometry, universal catalytic activation or channeling is inferred. Tag cleavage is specific to the preparation described; Salmonella CysM negative-comparator results are not E. coli evidence.

### Native and generated agreement

representation: supported. Targets: MetaCyc:CYSTSYN-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:CYSTSYN-PWY; RHEA:24561; RHEA:14830; ChEBI255; Complete native pathway/reaction/protein/complex XML; Rhea142 families and independent chemical authority checks. | supports | Both reactions balance using hydrosulfide. Neutral sulfide/proton source conventions are distinguished from the Rhea equation; the intermediate handoff is not channeling. |
| identity | UniProtKB:P0A9D4; UniProtKB:P0ABK5; UniProtKB:P16703; Complete reviewed entries, exact BioCyc links, reaction-family/cofactor/regulation/location comments. | supports | CysE/CysK/CysM reference activities retain evidence tiers. Exact complete recombinant sequences are unresolved; no unsupported CysM or CysK localization is added. |
| primary | PMID:28337759; DOI:10.1002/1873-3468.12630; Original thirteen-page Wiley PDF, complete main scientific text, all seven figures and two tables; supplementary captions only. | supports | Cleaved CysE acetyltransferase and recombinant CysK cysteine formation support catalysis. CysK relieves serine substrate inhibition of CysE, while CysE partially inhibits CysK. Cysteine feedback potency depends on complex and substrate conditions. |
| boundaries | Benoni2017; metadata/abstracts for PMID:12627979 and PMID:16546401; Purification and assay methods, Fig1 complex models, Figs3-7 and Tables1-2. | supports | No fixed physiological complex stoichiometry, universal catalytic activation or channeling is inferred. Tag cleavage is specific to the preparation described; Salmonella CysM negative-comparator results are not E. coli evidence. |
| projection | data/pathways/l-cysteine-biosynthesis-i.yaml; pages/records/MetaCyc_CYSTSYN-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 27 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/cysteine-ecoli-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- No complete experimental construct sequence independently verified.
- Salmonella CysM comparator results are not assigned to E. coli CysM.
- Fixed physiological assembly stoichiometry, substrate channeling and cellular regulatory constants are not inferred.
- 2003 and2006 original full articles and2017 supplements unavailable; retained historical references are clearly scoped.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All four selected microbial records were held unchanged during the required full suite. One ChEBI term was added from the independent ChEBI255 snapshot; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T163825Z-cysteine-ecoli-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'E. coli cysteine synthesis: balanced route and condition-specific CysE-CysK
  regulation'
started_at: '2026-12-10T16:07:43Z'
finished_at: '2026-12-10T16:38:25Z'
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
summary: All 18 original endpoints are retained with eight balanced material coefficients,
  two memberships and an O-acetylserine handoff. Qualified primary CysE/CysK activities,
  PLP support and reciprocal regulation separate measured effects from annotations
  and physiological interpretations.
source:
  git_revision: 03f40c4c1c07e8ed2d0ac1b2ab6e6ad3fe8c985b
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 9f83c5b114091ede47136d190133c0cd5f108fdf31f7344a87a01d986271401c
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: d963ee557fa1f612f89e262a30c3565d5e47859b61f825fe9aa232d3409f8ea8
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 406acd8400c8235d12fcf13480fe08b0adf6b11d57c567134f191a5f6cfd39e2
    role: context
  - path: data/pathways/l-cysteine-biosynthesis-i.yaml
    sha256: b612c5089c52789a7e9677dd8bdbe8467a382d77a298b2863ff08df0103393b3
    role: target
  - path: research/causal_graphs/2026-12-10/cysteine-ecoli-sources.json
    sha256: a8a2c4fa09c3007a785b04f0ed2f6c2939d20bb80827f6200c8c078e1ee62cfb
    role: context
  - path: research/causal_graphs/2026-12-10/ninth-batch-authority-additions.json
    sha256: 323718cefbb581a3fec9a00cbd82cce6b29873b8a174cd9c3fb43982b60c7624
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:CYSTSYN-PWY
  path: data/pathways/l-cysteine-biosynthesis-i.yaml
  label: L-cysteine biosynthesis I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-cysteine-biosynthesis-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:CYSTSYN-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:CYSTSYN-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:CYSTSYN-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:CYSTSYN-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:CYSTSYN-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:CYSTSYN-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2366.30s (0:39:26) ===========
  target_ids:
  - MetaCyc:CYSTSYN-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:CYSTSYN-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:CYSTSYN-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - MetaCyc:CYSTSYN-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch9/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch9/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 27 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:CYSTSYN-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:CYSTSYN-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:CYSTSYN-PWY; RHEA:24561; RHEA:14830; ChEBI255
  locator: Complete native pathway/reaction/protein/complex XML; Rhea142 families
    and independent chemical authority checks.
  summary: Both reactions balance using hydrosulfide. Neutral sulfide/proton source
    conventions are distinguished from the Rhea equation; the intermediate handoff
    is not channeling.
  accessed_at: '2026-12-10T16:38:25Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P0A9D4; UniProtKB:P0ABK5; UniProtKB:P16703
  locator: Complete reviewed entries, exact BioCyc links, reaction-family/cofactor/regulation/location
    comments.
  summary: CysE/CysK/CysM reference activities retain evidence tiers. Exact complete
    recombinant sequences are unresolved; no unsupported CysM or CysK localization
    is added.
  accessed_at: '2026-12-10T16:38:25Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:28337759; DOI:10.1002/1873-3468.12630
  locator: Original thirteen-page Wiley PDF, complete main scientific text, all seven
    figures and two tables; supplementary captions only.
  summary: Cleaved CysE acetyltransferase and recombinant CysK cysteine formation
    support catalysis. CysK relieves serine substrate inhibition of CysE, while CysE
    partially inhibits CysK. Cysteine feedback potency depends on complex and substrate
    conditions.
  accessed_at: '2026-12-10T16:38:25Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: Benoni2017; metadata/abstracts for PMID:12627979 and PMID:16546401
  locator: Purification and assay methods, Fig1 complex models, Figs3-7 and Tables1-2.
  summary: No fixed physiological complex stoichiometry, universal catalytic activation
    or channeling is inferred. Tag cleavage is specific to the preparation described;
    Salmonella CysM negative-comparator results are not E. coli evidence.
  accessed_at: '2026-12-10T16:38:25Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/l-cysteine-biosynthesis-i.yaml; pages/records/MetaCyc_CYSTSYN-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-10T16:38:25Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 27 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/cysteine-ecoli-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-10T16:38:25Z'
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
  summary: CysE/CysK/CysM reference activities retain evidence tiers. Exact complete
    recombinant sequences are unresolved; no unsupported CysM or CysK localization
    is added.
  evidence_ids:
  - identity
  - primary
  dimensions:
  - name: taxon_condition
    value: Reference E. coli proteins are separate from recombinant CysE in BL21(DE3)
      Tuner and CysK in BL21(DE3). The study CysM comparator is Salmonella Typhimurium
      and is not assigned to E. coli CysM.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Both reactions balance using hydrosulfide. Neutral sulfide/proton source
      conventions are distinguished from the Rhea equation; the intermediate handoff
      is not channeling.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All source reactions and original endpoints retained. Source oligomer annotations
      and schematic models are assessed without adding fixed assemblies or atomic
      causal steps.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, direct experiments, curator inference and unresolved
      physiological interpretation remain distinct.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:CYSTSYN-PWY
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: Both reactions balance using hydrosulfide. Neutral sulfide/proton source
    conventions are distinguished from the Rhea equation; the intermediate handoff
    is not channeling.
  evidence_ids:
  - native
  dimensions:
  - name: taxon_condition
    value: Reference E. coli proteins are separate from recombinant CysE in BL21(DE3)
      Tuner and CysK in BL21(DE3). The study CysM comparator is Salmonella Typhimurium
      and is not assigned to E. coli CysM.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Both reactions balance using hydrosulfide. Neutral sulfide/proton source
      conventions are distinguished from the Rhea equation; the intermediate handoff
      is not channeling.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All source reactions and original endpoints retained. Source oligomer annotations
      and schematic models are assessed without adding fixed assemblies or atomic
      causal steps.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, direct experiments, curator inference and unresolved
      physiological interpretation remain distinct.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:CYSTSYN-PWY
- assessment_id: causality
  area: evidence
  topic: Catalytic and regulatory evidence
  outcome: supported
  summary: Cleaved CysE acetyltransferase and recombinant CysK cysteine formation
    support catalysis. CysK relieves serine substrate inhibition of CysE, while CysE
    partially inhibits CysK. Cysteine feedback potency depends on complex and substrate
    conditions.
  evidence_ids:
  - primary
  - identity
  dimensions:
  - name: taxon_condition
    value: Reference E. coli proteins are separate from recombinant CysE in BL21(DE3)
      Tuner and CysK in BL21(DE3). The study CysM comparator is Salmonella Typhimurium
      and is not assigned to E. coli CysM.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Both reactions balance using hydrosulfide. Neutral sulfide/proton source
      conventions are distinguished from the Rhea equation; the intermediate handoff
      is not channeling.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All source reactions and original endpoints retained. Source oligomer annotations
      and schematic models are assessed without adding fixed assemblies or atomic
      causal steps.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, direct experiments, curator inference and unresolved
      physiological interpretation remain distinct.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:CYSTSYN-PWY
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All source reactions and original endpoints retained. Source oligomer annotations
    and schematic models are assessed without adding fixed assemblies or atomic causal
    steps.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Reference E. coli proteins are separate from recombinant CysE in BL21(DE3)
      Tuner and CysK in BL21(DE3). The study CysM comparator is Salmonella Typhimurium
      and is not assigned to E. coli CysM.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Both reactions balance using hydrosulfide. Neutral sulfide/proton source
      conventions are distinguished from the Rhea equation; the intermediate handoff
      is not channeling.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All source reactions and original endpoints retained. Source oligomer annotations
      and schematic models are assessed without adding fixed assemblies or atomic
      causal steps.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, direct experiments, curator inference and unresolved
      physiological interpretation remain distinct.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:CYSTSYN-PWY
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: No fixed physiological complex stoichiometry, universal catalytic activation
    or channeling is inferred. Tag cleavage is specific to the preparation described;
    Salmonella CysM negative-comparator results are not E. coli evidence.
  evidence_ids:
  - boundaries
  - primary
  dimensions:
  - name: taxon_condition
    value: Reference E. coli proteins are separate from recombinant CysE in BL21(DE3)
      Tuner and CysK in BL21(DE3). The study CysM comparator is Salmonella Typhimurium
      and is not assigned to E. coli CysM.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Both reactions balance using hydrosulfide. Neutral sulfide/proton source
      conventions are distinguished from the Rhea equation; the intermediate handoff
      is not channeling.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All source reactions and original endpoints retained. Source oligomer annotations
      and schematic models are assessed without adding fixed assemblies or atomic
      causal steps.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, direct experiments, curator inference and unresolved
      physiological interpretation remain distinct.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:CYSTSYN-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:CYSTSYN-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- No complete experimental construct sequence independently verified.
- Salmonella CysM comparator results are not assigned to E. coli CysM.
- Fixed physiological assembly stoichiometry, substrate channeling and cellular regulatory
  constants are not inferred.
- 2003 and2006 original full articles and2017 supplements unavailable; retained historical
  references are clearly scoped.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- All four selected microbial records were held unchanged during the required full
  suite. One ChEBI term was added from the independent ChEBI255 snapshot; all previous
  authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
