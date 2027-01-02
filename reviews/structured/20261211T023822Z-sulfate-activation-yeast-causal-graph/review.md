# Scientific self-review of yeast sulfate activation causal graph

- Review: 20261211T023822Z-sulfate-activation-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T01:24:59Z
- Finished UTC: 2026-12-11T02:38:22Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Two issued activities have 22 evidence-bearing edges and ten balanced material roles. Exact native assertions, protein identities and pathway membership are retained; ATP sulfurylase catalysis and magnesium use have preparation-specific primary support.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base a74be8934256305dee1dbfb48564287a3cd2141a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY-5340 | data/pathways/sulfate-activation-for-sulfonation.yaml | maintained | sulfate activation (for sulfonation) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY-5340 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY-5340 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY-5340 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY-5340 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY-5340 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY-5340 | ========== 8252 passed, 3 skipped, 12 warnings in 4370.62s (1:12:50) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWY-5340 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWY-5340 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY-5340 | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch19/kgx | passed | True | gomodel:YeastPathways_PWY-5340 | All 22 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY-5340 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_PWY-5340.

Reviewed Met3 P08536 and Met14 Q02196 map exactly to the native SGD participants. Historical commercial baker yeast, native enzyme used for crystallography, recombinant full-length protein and C-terminal truncation are distinguished from modern reference sequences. S288c/FY1679 was the structural modeling sequence basis, not a stated purification strain.

### Complete material chemistry

graph: supported. Targets: gomodel:YeastPathways_PWY-5340.

All 17 native facts and five original YeastCyc frames were inspected. Diphosphoric acid was normalized to diphosphate(3-) with the original assertion retained. Both forward equations balance ten material roles, and two memberships connect the exact record. Native ordering and reaction locations remain integrated source assertions.

### Catalytic and cofactor evidence

evidence: supported. Targets: gomodel:YeastPathways_PWY-5340.

Hawes 1973 direct radiolabeled APS electrophoresis supports sulfate activation by fraction V, which still had three protein bands. MgATP substrate evidence is separated from routine molybdate/pyrophosphatase assays. Ullrich 2001 native structures show sulfate and product binding; ATP geometry and in-line attack were modeled. Karamohamed 1999, Lalor 2003, Schriek 1986 and Korch 1991 were inspected at abstract scope only.

### Bidirectional source coverage

completeness: supported. Targets: gomodel:YeastPathways_PWY-5340.

All 17 original facts, both source reaction equations, both source proteins and every reviewed cofactor/location annotation were checked in both directions. Ten balanced material roles and two exact record memberships are covered. Primary measurements and modeled structural interpretations remain distinct.

### Unresolved experimental scope

evidence: unknown. Targets: gomodel:YeastPathways_PWY-5340.

Neither molybdate-assay inhibition nor expression repression is generalized into physiological feedback. Native hexamer, recombinant apparent octamer and truncated active monomer are preparation-specific. No crystal magnesium, catalytic intermediate, direct channeling or universal assembly is claimed. Met14 exact kinetics and thiol regulation remain unresolved.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY-5340.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Original gomodel:YeastPathways_PWY-5340; five YeastCyc22.5 frames; Rhea142 and ChEBI255; Complete original source objects, exact endpoint identity and evidence annotations. | supports | All 17 native facts and five original YeastCyc frames were inspected. Diphosphoric acid was normalized to diphosphate(3-) with the original assertion retained. Both forward equations balance ten material roles, and two memberships connect the exact record. Native ordering and reaction locations remain integrated source assertions. |
| identity | UniProtKB:P08536 and Q02196; exact SGD mappings; Complete original source objects, exact endpoint identity and evidence annotations. | supports | Reviewed Met3 P08536 and Met14 Q02196 map exactly to the native SGD participants. Historical commercial baker yeast, native enzyme used for crystallography, recombinant full-length protein and C-terminal truncation are distinguished from modern reference sequences. S288c/FY1679 was the structural modeling sequence basis, not a stated purification strain. |
| primary | PMID:4582048; PMID:11157739; PMID:10092498; PMID:14983089; PMID:3019265; PMID:1654509; Hawes all ten original pages, figures and Table1; Ullrich complete scientific main text, TablesI–II, all captions and original Figures2/5/8; four remaining primary abstracts. | supports | Hawes 1973 direct radiolabeled APS electrophoresis supports sulfate activation by fraction V, which still had three protein bands. MgATP substrate evidence is separated from routine molybdate/pyrophosphatase assays. Ullrich 2001 native structures show sulfate and product binding; ATP geometry and in-line attack were modeled. Karamohamed 1999, Lalor 2003, Schriek 1986 and Korch 1991 were inspected at abstract scope only. |
| boundaries | PMID:4582048; PMID:11157739; PMID:10092498; PMID:14983089; PMID:3019265; PMID:1654509; Hawes all ten original pages, figures and Table1; Ullrich complete scientific main text, TablesI–II, all captions and original Figures2/5/8; four remaining primary abstracts. | supports | Neither molybdate-assay inhibition nor expression repression is generalized into physiological feedback. Native hexamer, recombinant apparent octamer and truncated active monomer are preparation-specific. No crystal magnesium, catalytic intermediate, direct channeling or universal assembly is claimed. Met14 exact kinetics and thiol regulation remain unresolved. |
| projection | data/pathways/sulfate-activation-for-sulfonation.yaml; pages/records/gomodel_YeastPathways_PWY-5340.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 22 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/sulfate-activation-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The 1973 native fraction was about 140-fold enriched and still showed three protein bands; neither strain nor sequence was identified. Direct APS product detection and routine molybdate assays are distinct.
- The crystallographic preparation strain is unspecified. ATP geometry, transition-state chemistry and channeling are proposals. Cadmium was a crystallization additive; magnesium was not located in the crystal.
- Recombinant apparent octamer, native hexamer and truncated monomer are not reconciled into one physiological oligomer.
- Four primary studies were available only as verified abstracts. Exact Met14 assay conditions, kinetic constants and direct thiol regulation are not imported.
- Pathway ordering and reaction compartmentation remain native database assertions, not independent flux or localization experiments.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All two selected microbial records were held unchanged during the required full suite. Four Rhea identities were added from independently inspected pinned ontology and matched to the balanced current Rhea source; the native hydrogen-sulfide product and five-proton stoichiometry remain distinguished from the Rhea hydrogensulfide form. All previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T023822Z-sulfate-activation-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of yeast sulfate activation causal graph
started_at: '2026-12-11T01:24:59Z'
finished_at: '2026-12-11T02:38:22Z'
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
summary: Two issued activities have 22 evidence-bearing edges and ten balanced material
  roles. Exact native assertions, protein identities and pathway membership are retained;
  ATP sulfurylase catalysis and magnesium use have preparation-specific primary support.
source:
  git_revision: a74be8934256305dee1dbfb48564287a3cd2141a
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 653e31962b1999fccef220f90d87980486c99a0c44d0495b7486b0991611c6e1
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: ba467c4f400a696ad26668f1589e5370eb9166e54e90af39268c9a9d526fd220
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 556a0740b7e176840742838a64f1e68287610b682cbe7b9defd9f7aa271531c6
    role: context
  - path: data/pathways/sulfate-activation-for-sulfonation.yaml
    sha256: c4405e8156d18ca51c6c1baf8a19f96e2b2a7ce5a5c6b27d6de0aca81b1c9a0d
    role: target
  - path: research/causal_graphs/2026-12-10/nineteenth-batch-authority-additions.json
    sha256: 77f9021b29748bb3d8289d45d1c243a41d2f7272e57a8dacf3427ee29e2373ef
    role: context
  - path: research/causal_graphs/2026-12-10/sulfate-activation-yeast-sources.json
    sha256: 4e4269780973f1ef876293e4c1133253a9603e260325845f68a472cf62d1f911
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY-5340
  path: data/pathways/sulfate-activation-for-sulfonation.yaml
  label: sulfate activation (for sulfonation)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/sulfate-activation-for-sulfonation.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY-5340
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5340
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5340
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5340
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5340
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5340
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 4370.62s (1:12:50) ===========
  target_ids:
  - gomodel:YeastPathways_PWY-5340
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY-5340
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWY-5340
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - gomodel:YeastPathways_PWY-5340
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch19/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch19/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 22 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWY-5340
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY-5340
evidence:
- evidence_id: native
  kind: database
  reference: Original gomodel:YeastPathways_PWY-5340; five YeastCyc22.5 frames; Rhea142
    and ChEBI255
  locator: Complete original source objects, exact endpoint identity and evidence
    annotations.
  summary: All 17 native facts and five original YeastCyc frames were inspected. Diphosphoric
    acid was normalized to diphosphate(3-) with the original assertion retained. Both
    forward equations balance ten material roles, and two memberships connect the
    exact record. Native ordering and reaction locations remain integrated source
    assertions.
  accessed_at: '2026-12-11T02:38:22Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P08536 and Q02196; exact SGD mappings
  locator: Complete original source objects, exact endpoint identity and evidence
    annotations.
  summary: Reviewed Met3 P08536 and Met14 Q02196 map exactly to the native SGD participants.
    Historical commercial baker yeast, native enzyme used for crystallography, recombinant
    full-length protein and C-terminal truncation are distinguished from modern reference
    sequences. S288c/FY1679 was the structural modeling sequence basis, not a stated
    purification strain.
  accessed_at: '2026-12-11T02:38:22Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:4582048; PMID:11157739; PMID:10092498; PMID:14983089; PMID:3019265;
    PMID:1654509
  locator: Hawes all ten original pages, figures and Table1; Ullrich complete scientific
    main text, TablesI–II, all captions and original Figures2/5/8; four remaining
    primary abstracts.
  summary: Hawes 1973 direct radiolabeled APS electrophoresis supports sulfate activation
    by fraction V, which still had three protein bands. MgATP substrate evidence is
    separated from routine molybdate/pyrophosphatase assays. Ullrich 2001 native structures
    show sulfate and product binding; ATP geometry and in-line attack were modeled.
    Karamohamed 1999, Lalor 2003, Schriek 1986 and Korch 1991 were inspected at abstract
    scope only.
  accessed_at: '2026-12-11T02:38:22Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PMID:4582048; PMID:11157739; PMID:10092498; PMID:14983089; PMID:3019265;
    PMID:1654509
  locator: Hawes all ten original pages, figures and Table1; Ullrich complete scientific
    main text, TablesI–II, all captions and original Figures2/5/8; four remaining
    primary abstracts.
  summary: Neither molybdate-assay inhibition nor expression repression is generalized
    into physiological feedback. Native hexamer, recombinant apparent octamer and
    truncated active monomer are preparation-specific. No crystal magnesium, catalytic
    intermediate, direct channeling or universal assembly is claimed. Met14 exact
    kinetics and thiol regulation remain unresolved.
  accessed_at: '2026-12-11T02:38:22Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/sulfate-activation-for-sulfonation.yaml; pages/records/gomodel_YeastPathways_PWY-5340.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T02:38:22Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 22 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/sulfate-activation-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T02:38:22Z'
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
  summary: Reviewed Met3 P08536 and Met14 Q02196 map exactly to the native SGD participants.
    Historical commercial baker yeast, native enzyme used for crystallography, recombinant
    full-length protein and C-terminal truncation are distinguished from modern reference
    sequences. S288c/FY1679 was the structural modeling sequence basis, not a stated
    purification strain.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY-5340
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: All 17 native facts and five original YeastCyc frames were inspected. Diphosphoric
    acid was normalized to diphosphate(3-) with the original assertion retained. Both
    forward equations balance ten material roles, and two memberships connect the
    exact record. Native ordering and reaction locations remain integrated source
    assertions.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_PWY-5340
- assessment_id: causality
  area: evidence
  topic: Catalytic and cofactor evidence
  outcome: supported
  summary: Hawes 1973 direct radiolabeled APS electrophoresis supports sulfate activation
    by fraction V, which still had three protein bands. MgATP substrate evidence is
    separated from routine molybdate/pyrophosphatase assays. Ullrich 2001 native structures
    show sulfate and product binding; ATP geometry and in-line attack were modeled.
    Karamohamed 1999, Lalor 2003, Schriek 1986 and Korch 1991 were inspected at abstract
    scope only.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_PWY-5340
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All 17 original facts, both source reaction equations, both source proteins
    and every reviewed cofactor/location annotation were checked in both directions.
    Ten balanced material roles and two exact record memberships are covered. Primary
    measurements and modeled structural interpretations remain distinct.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: S288c reference identities are distinguished from commercial dried baker
      yeast, unspecified native crystallographic preparation, heterologous recombinant
      protein and C-terminal truncation.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All 17 native facts and five original YeastCyc frames were inspected. Diphosphoric
      acid was normalized to diphosphate(3-) with the original assertion retained.
      Both forward equations balance ten material roles, and two memberships connect
      the exact record. Native ordering and reaction locations remain integrated source
      assertions.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 17 original facts, both source reaction equations, both source proteins
      and every reviewed cofactor/location annotation were checked in both directions.
      Ten balanced material roles and two exact record memberships are covered. Primary
      measurements and modeled structural interpretations remain distinct.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Integrated source assertions, inferred or similarity annotations, primary
      biochemical/genetic assays and structural proposals remain distinct.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - gomodel:YeastPathways_PWY-5340
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: Neither molybdate-assay inhibition nor expression repression is generalized
    into physiological feedback. Native hexamer, recombinant apparent octamer and
    truncated active monomer are preparation-specific. No crystal magnesium, catalytic
    intermediate, direct channeling or universal assembly is claimed. Met14 exact
    kinetics and thiol regulation remain unresolved.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY-5340
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_PWY-5340
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The 1973 native fraction was about 140-fold enriched and still showed three protein
  bands; neither strain nor sequence was identified. Direct APS product detection
  and routine molybdate assays are distinct.
- The crystallographic preparation strain is unspecified. ATP geometry, transition-state
  chemistry and channeling are proposals. Cadmium was a crystallization additive;
  magnesium was not located in the crystal.
- Recombinant apparent octamer, native hexamer and truncated monomer are not reconciled
  into one physiological oligomer.
- Four primary studies were available only as verified abstracts. Exact Met14 assay
  conditions, kinetic constants and direct thiol regulation are not imported.
- Pathway ordering and reaction compartmentation remain native database assertions,
  not independent flux or localization experiments.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- All two selected microbial records were held unchanged during the required full
  suite. Four Rhea identities were added from independently inspected pinned ontology
  and matched to the balanced current Rhea source; the native hydrogen-sulfide product
  and five-proton stoichiometry remain distinguished from the Rhea hydrogensulfide
  form. All previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
