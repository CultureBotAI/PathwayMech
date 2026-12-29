# Scientific self-review of yeast asparagine degradation causal graph

- Review: 20261211T001120Z-asparagine-degradation-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T23:31:13Z
- Finished UTC: 2026-12-11T00:11:20Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Seven issued activities have 68 evidence-bearing edges,28 balanced material roles, seven exact memberships and one supported cytosolic Asp1-to-Aat2 handoff. Historical Asp3 class evidence and modern locus assignments remain distinct; the reported recombinant Asp1 construct discrepancy is explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base ce78eb1ddf4f214417ca97756e61d4cbfbc79fe6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_ASPARAGINE-DEG2-PWY | data/pathways/l-asparagine-degradation.yaml | maintained | asparagine degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_ASPARAGINE-DEG2-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_ASPARAGINE-DEG2-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_ASPARAGINE-DEG2-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_ASPARAGINE-DEG2-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_ASPARAGINE-DEG2-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_ASPARAGINE-DEG2-PWY | ========== 8252 passed, 3 skipped, 12 warnings in 2329.17s (0:38:49) =========== |
| just lint | passed | True | gomodel:YeastPathways_ASPARAGINE-DEG2-PWY | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_ASPARAGINE-DEG2-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_ASPARAGINE-DEG2-PWY | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch17/kgx | passed | True | gomodel:YeastPathways_ASPARAGINE-DEG2-PWY | All 68 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_ASPARAGINE-DEG2-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_ASPARAGINE-DEG2-PWY.

Seven reviewed S288c protein identities map exactly to the native SGD participants. The four current Asp3 reference sequences are identical, but historical asparaginaseII purification and ASP3 cloning do not distinguish the modern loci. Asp1 is linked by reviewed/native annotation and historical ASP1 cloning; the 2016 printed primer is inconsistent with the reported full-length protein. Aat historical preparation identity remains bounded.

### Complete material chemistry

graph: supported. Targets: gomodel:YeastPathways_ASPARAGINE-DEG2-PWY.

All 49 native facts accounted for:44 retained and five previous cytosol exclusions preserved for Aat1 and Asp3. The asparaginase and aminotransferase equations balance in the forward degradative direction.28 material roles have coefficient1. Seven exact memberships and a handoff through the identical native aspartate individual are represented; no extracellular-to-cytosol or cytosol-to-matrix transport is inferred.

### Catalytic and regulatory evidence

evidence: supported. Targets: gomodel:YeastPathways_ASPARAGINE-DEG2-PWY.

Reported recombinant Asp1 released ammonia from L-asparagine in protein-dose assays, qualified by the unresolved construct sequence. Whole-cell hydrolysis and uptake-deficient mutants support historical extracellular asparaginase activity; they do not directly resolve periplasmic anatomy or four modern ASP3 loci. Purified historical Aat2 activity, conditional localization and PLP evidence retain their original preparation and access limits.

### Bidirectional source coverage

completeness: supported. Targets: gomodel:YeastPathways_ASPARAGINE-DEG2-PWY.

All five asparaginase and both aminotransferase activities,28 material roles, seven exact memberships and the single qualified handoff are accounted for. Modern locus annotation and historical enzyme-class evidence are separated. Added catalytic edges for reported recombinant Asp1 and historical purified Aat2 retain construct limits; all existing cofactor and protein-location claims are reassessed.

### Unresolved experimental scope

evidence: unknown. Targets: gomodel:YeastPathways_ASPARAGINE-DEG2-PWY.

Asp1 primer maps near reference residue 53 despite claimed 381-residue product; no exact-reference kinetics or atom-level mechanism follows. Figure2 product-inhibition concentrations and metal-assay methods differ across source statements; no regulatory edge imported. Historical external enzyme localization is indirect, and protoplast isolation was still future work. Nitrogen-starvation and glucose effects concern synthesis/appearance, not direct enzyme activation. Aat1 protein matrix annotation does not establish reaction compartment or transport.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_ASPARAGINE-DEG2-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Original gomodel:YeastPathways_ASPARAGINE-DEG2-PWY member; ten exact YeastCyc22.5 frames; Rhea142; ChEBI255; Exact native reaction/fact fields, independent ionic formulas and charge balance. | supports | All 49 native facts accounted for:44 retained and five previous cytosol exclusions preserved for Aat1 and Asp3. The asparaginase and aminotransferase equations balance in the forward degradative direction.28 material roles have coefficient1. Seven exact memberships and a handoff through the identical native aspartate individual are represented; no extracellular-to-cytosol or cytosol-to-matrix transport is inferred. |
| identity | UniProtKB:P38986, P0CZ17, P0CX77, P0CX78, P0CX79, Q01802, P23542; exact SGD mappings; original reaction identities; Exact source identifiers, versions, component coefficients, reciprocal mappings and preparation qualifiers. | supports | Seven reviewed S288c protein identities map exactly to the native SGD participants. The four current Asp3 reference sequences are identical, but historical asparaginaseII purification and ASP3 cloning do not distinguish the modern loci. Asp1 is linked by reviewed/native annotation and historical ASP1 cloning; the 2016 printed primer is inconsistent with the reported full-length protein. Aat historical preparation identity remains bounded. |
| primary | PMID:27824095;PMID:238936;PMID:342521;PMID:3042786;PMID:8026756;PMID:1859361;PMID:9288922;PMID:6811576; Costa2016 complete original main text, tables, captions and Figures 1-3; all eight Dunlop1975 scans1017-1024; original primary abstracts for historical Asp1/Asp3; byte-verified previously inspected Aat evidence. | supports | Reported recombinant Asp1 released ammonia from L-asparagine in protein-dose assays, qualified by the unresolved construct sequence. Whole-cell hydrolysis and uptake-deficient mutants support historical extracellular asparaginase activity; they do not directly resolve periplasmic anatomy or four modern ASP3 loci. Purified historical Aat2 activity, conditional localization and PLP evidence retain their original preparation and access limits. |
| boundaries | PMID:27824095;PMID:238936;PMID:342521;PMID:3042786;PMID:8026756;PMID:1859361;PMID:9288922;PMID:6811576; original source annotations; Actual constructs, assay conditions, original conflicting statements and evidence-access limits. | supports | Asp1 primer maps near reference residue 53 despite claimed 381-residue product; no exact-reference kinetics or atom-level mechanism follows. Figure2 product-inhibition concentrations and metal-assay methods differ across source statements; no regulatory edge imported. Historical external enzyme localization is indirect, and protoplast isolation was still future work. Nitrogen-starvation and glucose effects concern synthesis/appearance, not direct enzyme activation. Aat1 protein matrix annotation does not establish reaction compartment or transport. |
| projection | data/pathways/l-asparagine-degradation.yaml; pages/records/gomodel_YeastPathways_ASPARAGINE-DEG2-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 68 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/asparagine-degradation-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- All 44 retained native facts have integrated ECO:0000245/GO_REF:0000123 evidence; no direct primary assays inferred from import.
- Historical Asp3 preparations do not resolve the four current loci; identical present reference sequences do not identify historical strains or constructs.
- 1975 extracellular assignment is strong indirect evidence, not a completed protoplast localization assay; periplasm specificity remains reviewed annotation.
- Asp1 printed primer versus reported full-length product unresolved; no native kinetic constant, residue mechanism, oligomer coefficient or metal regulatory edge imported.
- Nitrogen starvation, glucose and cycloheximide affect synthesis/appearance, not proven direct catalytic modulation.
- Aat2 historical preparation sequence and strain differ in resolution from modern reference; PLP occupancy not fixed.
- Aat1 matrix and PLP evidence remain reviewed annotation; no transported-aspartate or reaction-matrix inference.
- Biological direction-specific flux, an essential redox shuttle and substrate channeling were not established.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All six selected microbial records were held unchanged during the required full suite. Seven Rhea identities were added from independently inspected pinned ontology and matched to the balanced current Rhea source; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T001120Z-asparagine-degradation-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of yeast asparagine degradation causal graph
started_at: '2026-12-10T23:31:13Z'
finished_at: '2026-12-11T00:11:20Z'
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
summary: Seven issued activities have 68 evidence-bearing edges,28 balanced material
  roles, seven exact memberships and one supported cytosolic Asp1-to-Aat2 handoff.
  Historical Asp3 class evidence and modern locus assignments remain distinct; the
  reported recombinant Asp1 construct discrepancy is explicit.
source:
  git_revision: ce78eb1ddf4f214417ca97756e61d4cbfbc79fe6
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 9f83c5b114091ede47136d190133c0cd5f108fdf31f7344a87a01d986271401c
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 2e0b98802cd9d9fc2f667538bc731e680309194ce64e6a11a2effdb27d1b9f5a
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 265b6880f4bf44d70804f7ce929029b3fe80ad1e6d9d4be38ef58f196ff0af76
    role: context
  - path: data/pathways/l-asparagine-degradation.yaml
    sha256: b80327d5817ec17b56f6aa65686730c6a691d39fa7714f64090a22b667615fa2
    role: target
  - path: research/causal_graphs/2026-12-10/asparagine-degradation-yeast-sources.json
    sha256: 581ba114d203f10b29132385b224ecbd42aa144511ca364112a5e701e548237f
    role: context
  - path: research/causal_graphs/2026-12-10/seventeenth-batch-authority-additions.json
    sha256: db5542267565740b59665b346be0dbf00c497cded203cd6949f9e7e20ecf7295
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_ASPARAGINE-DEG2-PWY
  path: data/pathways/l-asparagine-degradation.yaml
  label: asparagine degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-asparagine-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_ASPARAGINE-DEG2-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_ASPARAGINE-DEG2-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_ASPARAGINE-DEG2-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_ASPARAGINE-DEG2-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_ASPARAGINE-DEG2-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_ASPARAGINE-DEG2-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2329.17s (0:38:49) ===========
  target_ids:
  - gomodel:YeastPathways_ASPARAGINE-DEG2-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_ASPARAGINE-DEG2-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_ASPARAGINE-DEG2-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - gomodel:YeastPathways_ASPARAGINE-DEG2-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch17/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch17/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 68 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_ASPARAGINE-DEG2-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_ASPARAGINE-DEG2-PWY
evidence:
- evidence_id: native
  kind: database
  reference: Original gomodel:YeastPathways_ASPARAGINE-DEG2-PWY member; ten exact
    YeastCyc22.5 frames; Rhea142; ChEBI255
  locator: Exact native reaction/fact fields, independent ionic formulas and charge
    balance.
  summary: All 49 native facts accounted for:44 retained and five previous cytosol
    exclusions preserved for Aat1 and Asp3. The asparaginase and aminotransferase
    equations balance in the forward degradative direction.28 material roles have
    coefficient1. Seven exact memberships and a handoff through the identical native
    aspartate individual are represented; no extracellular-to-cytosol or cytosol-to-matrix
    transport is inferred.
  accessed_at: '2026-12-11T00:11:20Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P38986, P0CZ17, P0CX77, P0CX78, P0CX79, Q01802, P23542; exact
    SGD mappings; original reaction identities
  locator: Exact source identifiers, versions, component coefficients, reciprocal
    mappings and preparation qualifiers.
  summary: Seven reviewed S288c protein identities map exactly to the native SGD participants.
    The four current Asp3 reference sequences are identical, but historical asparaginaseII
    purification and ASP3 cloning do not distinguish the modern loci. Asp1 is linked
    by reviewed/native annotation and historical ASP1 cloning; the 2016 printed primer
    is inconsistent with the reported full-length protein. Aat historical preparation
    identity remains bounded.
  accessed_at: '2026-12-11T00:11:20Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:27824095;PMID:238936;PMID:342521;PMID:3042786;PMID:8026756;PMID:1859361;PMID:9288922;PMID:6811576
  locator: Costa2016 complete original main text, tables, captions and Figures 1-3;
    all eight Dunlop1975 scans1017-1024; original primary abstracts for historical
    Asp1/Asp3; byte-verified previously inspected Aat evidence.
  summary: Reported recombinant Asp1 released ammonia from L-asparagine in protein-dose
    assays, qualified by the unresolved construct sequence. Whole-cell hydrolysis
    and uptake-deficient mutants support historical extracellular asparaginase activity;
    they do not directly resolve periplasmic anatomy or four modern ASP3 loci. Purified
    historical Aat2 activity, conditional localization and PLP evidence retain their
    original preparation and access limits.
  accessed_at: '2026-12-11T00:11:20Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PMID:27824095;PMID:238936;PMID:342521;PMID:3042786;PMID:8026756;PMID:1859361;PMID:9288922;PMID:6811576;
    original source annotations
  locator: Actual constructs, assay conditions, original conflicting statements and
    evidence-access limits.
  summary: Asp1 primer maps near reference residue 53 despite claimed 381-residue
    product; no exact-reference kinetics or atom-level mechanism follows. Figure2
    product-inhibition concentrations and metal-assay methods differ across source
    statements; no regulatory edge imported. Historical external enzyme localization
    is indirect, and protoplast isolation was still future work. Nitrogen-starvation
    and glucose effects concern synthesis/appearance, not direct enzyme activation.
    Aat1 protein matrix annotation does not establish reaction compartment or transport.
  accessed_at: '2026-12-11T00:11:20Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/l-asparagine-degradation.yaml; pages/records/gomodel_YeastPathways_ASPARAGINE-DEG2-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T00:11:20Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 68 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/asparagine-degradation-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T00:11:20Z'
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
  summary: Seven reviewed S288c protein identities map exactly to the native SGD participants.
    The four current Asp3 reference sequences are identical, but historical asparaginaseII
    purification and ASP3 cloning do not distinguish the modern loci. Asp1 is linked
    by reviewed/native annotation and historical ASP1 cloning; the 2016 printed primer
    is inconsistent with the reported full-length protein. Aat historical preparation
    identity remains bounded.
  evidence_ids:
  - identity
  - primary
  dimensions:
  - name: taxon_condition
    value: S288c native/reference graph is distinguished from X-2180-A2 whole-cell
      external activity, X2180-1A historical purified asparaginases, reported BY4741
      ASP1 in E.coli BL21(DE3), historical commercial baker yeast Aat2 and BJ1991
      localization.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All 49 native facts accounted for:44 retained and five previous cytosol
      exclusions preserved for Aat1 and Asp3. The asparaginase and aminotransferase
      equations balance in the forward degradative direction.28 material roles have
      coefficient1. Seven exact memberships and a handoff through the identical native
      aspartate individual are represented; no extracellular-to-cytosol or cytosol-to-matrix
      transport is inferred.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All five asparaginase and both aminotransferase activities,28 material
      roles, seven exact memberships and the single qualified handoff are accounted
      for. Modern locus annotation and historical enzyme-class evidence are separated.
      Added catalytic edges for reported recombinant Asp1 and historical purified
      Aat2 retain construct limits; all existing cofactor and protein-location claims
      are reassessed.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, reviewed annotations, inspected primary experiments
      and unmeasured interpretations are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - gomodel:YeastPathways_ASPARAGINE-DEG2-PWY
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: All 49 native facts accounted for:44 retained and five previous cytosol
    exclusions preserved for Aat1 and Asp3. The asparaginase and aminotransferase
    equations balance in the forward degradative direction.28 material roles have
    coefficient1. Seven exact memberships and a handoff through the identical native
    aspartate individual are represented; no extracellular-to-cytosol or cytosol-to-matrix
    transport is inferred.
  evidence_ids:
  - native
  dimensions:
  - name: taxon_condition
    value: S288c native/reference graph is distinguished from X-2180-A2 whole-cell
      external activity, X2180-1A historical purified asparaginases, reported BY4741
      ASP1 in E.coli BL21(DE3), historical commercial baker yeast Aat2 and BJ1991
      localization.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All 49 native facts accounted for:44 retained and five previous cytosol
      exclusions preserved for Aat1 and Asp3. The asparaginase and aminotransferase
      equations balance in the forward degradative direction.28 material roles have
      coefficient1. Seven exact memberships and a handoff through the identical native
      aspartate individual are represented; no extracellular-to-cytosol or cytosol-to-matrix
      transport is inferred.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All five asparaginase and both aminotransferase activities,28 material
      roles, seven exact memberships and the single qualified handoff are accounted
      for. Modern locus annotation and historical enzyme-class evidence are separated.
      Added catalytic edges for reported recombinant Asp1 and historical purified
      Aat2 retain construct limits; all existing cofactor and protein-location claims
      are reassessed.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, reviewed annotations, inspected primary experiments
      and unmeasured interpretations are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - gomodel:YeastPathways_ASPARAGINE-DEG2-PWY
- assessment_id: causality
  area: evidence
  topic: Catalytic and regulatory evidence
  outcome: supported
  summary: Reported recombinant Asp1 released ammonia from L-asparagine in protein-dose
    assays, qualified by the unresolved construct sequence. Whole-cell hydrolysis
    and uptake-deficient mutants support historical extracellular asparaginase activity;
    they do not directly resolve periplasmic anatomy or four modern ASP3 loci. Purified
    historical Aat2 activity, conditional localization and PLP evidence retain their
    original preparation and access limits.
  evidence_ids:
  - primary
  - identity
  dimensions:
  - name: taxon_condition
    value: S288c native/reference graph is distinguished from X-2180-A2 whole-cell
      external activity, X2180-1A historical purified asparaginases, reported BY4741
      ASP1 in E.coli BL21(DE3), historical commercial baker yeast Aat2 and BJ1991
      localization.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All 49 native facts accounted for:44 retained and five previous cytosol
      exclusions preserved for Aat1 and Asp3. The asparaginase and aminotransferase
      equations balance in the forward degradative direction.28 material roles have
      coefficient1. Seven exact memberships and a handoff through the identical native
      aspartate individual are represented; no extracellular-to-cytosol or cytosol-to-matrix
      transport is inferred.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All five asparaginase and both aminotransferase activities,28 material
      roles, seven exact memberships and the single qualified handoff are accounted
      for. Modern locus annotation and historical enzyme-class evidence are separated.
      Added catalytic edges for reported recombinant Asp1 and historical purified
      Aat2 retain construct limits; all existing cofactor and protein-location claims
      are reassessed.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, reviewed annotations, inspected primary experiments
      and unmeasured interpretations are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - gomodel:YeastPathways_ASPARAGINE-DEG2-PWY
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All five asparaginase and both aminotransferase activities,28 material
    roles, seven exact memberships and the single qualified handoff are accounted
    for. Modern locus annotation and historical enzyme-class evidence are separated.
    Added catalytic edges for reported recombinant Asp1 and historical purified Aat2
    retain construct limits; all existing cofactor and protein-location claims are
    reassessed.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: S288c native/reference graph is distinguished from X-2180-A2 whole-cell
      external activity, X2180-1A historical purified asparaginases, reported BY4741
      ASP1 in E.coli BL21(DE3), historical commercial baker yeast Aat2 and BJ1991
      localization.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All 49 native facts accounted for:44 retained and five previous cytosol
      exclusions preserved for Aat1 and Asp3. The asparaginase and aminotransferase
      equations balance in the forward degradative direction.28 material roles have
      coefficient1. Seven exact memberships and a handoff through the identical native
      aspartate individual are represented; no extracellular-to-cytosol or cytosol-to-matrix
      transport is inferred.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All five asparaginase and both aminotransferase activities,28 material
      roles, seven exact memberships and the single qualified handoff are accounted
      for. Modern locus annotation and historical enzyme-class evidence are separated.
      Added catalytic edges for reported recombinant Asp1 and historical purified
      Aat2 retain construct limits; all existing cofactor and protein-location claims
      are reassessed.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, reviewed annotations, inspected primary experiments
      and unmeasured interpretations are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - gomodel:YeastPathways_ASPARAGINE-DEG2-PWY
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: Asp1 primer maps near reference residue 53 despite claimed 381-residue
    product; no exact-reference kinetics or atom-level mechanism follows. Figure2
    product-inhibition concentrations and metal-assay methods differ across source
    statements; no regulatory edge imported. Historical external enzyme localization
    is indirect, and protoplast isolation was still future work. Nitrogen-starvation
    and glucose effects concern synthesis/appearance, not direct enzyme activation.
    Aat1 protein matrix annotation does not establish reaction compartment or transport.
  evidence_ids:
  - boundaries
  - primary
  dimensions:
  - name: taxon_condition
    value: S288c native/reference graph is distinguished from X-2180-A2 whole-cell
      external activity, X2180-1A historical purified asparaginases, reported BY4741
      ASP1 in E.coli BL21(DE3), historical commercial baker yeast Aat2 and BJ1991
      localization.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All 49 native facts accounted for:44 retained and five previous cytosol
      exclusions preserved for Aat1 and Asp3. The asparaginase and aminotransferase
      equations balance in the forward degradative direction.28 material roles have
      coefficient1. Seven exact memberships and a handoff through the identical native
      aspartate individual are represented; no extracellular-to-cytosol or cytosol-to-matrix
      transport is inferred.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All five asparaginase and both aminotransferase activities,28 material
      roles, seven exact memberships and the single qualified handoff are accounted
      for. Modern locus annotation and historical enzyme-class evidence are separated.
      Added catalytic edges for reported recombinant Asp1 and historical purified
      Aat2 retain construct limits; all existing cofactor and protein-location claims
      are reassessed.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, reviewed annotations, inspected primary experiments
      and unmeasured interpretations are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - gomodel:YeastPathways_ASPARAGINE-DEG2-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_ASPARAGINE-DEG2-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- All 44 retained native facts have integrated ECO:0000245/GO_REF:0000123 evidence;
  no direct primary assays inferred from import.
- Historical Asp3 preparations do not resolve the four current loci; identical present
  reference sequences do not identify historical strains or constructs.
- 1975 extracellular assignment is strong indirect evidence, not a completed protoplast
  localization assay; periplasm specificity remains reviewed annotation.
- Asp1 printed primer versus reported full-length product unresolved; no native kinetic
  constant, residue mechanism, oligomer coefficient or metal regulatory edge imported.
- Nitrogen starvation, glucose and cycloheximide affect synthesis/appearance, not
  proven direct catalytic modulation.
- Aat2 historical preparation sequence and strain differ in resolution from modern
  reference; PLP occupancy not fixed.
- Aat1 matrix and PLP evidence remain reviewed annotation; no transported-aspartate
  or reaction-matrix inference.
- Biological direction-specific flux, an essential redox shuttle and substrate channeling
  were not established.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- All six selected microbial records were held unchanged during the required full
  suite. Seven Rhea identities were added from independently inspected pinned ontology
  and matched to the balanced current Rhea source; all previous authority terms and
  sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
