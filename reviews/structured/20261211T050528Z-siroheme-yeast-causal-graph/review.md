# Scientific self-review of yeast siroheme biosynthesis causal graph

- Review: 20261211T050528Z-siroheme-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T03:45:11Z
- Finished UTC: 2026-12-11T05:05:28Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Three issued activities have 29 evidence-bearing edges and fourteen balanced material roles. Met1 genetic evidence, variant Met8 NAD-dependent dehydrogenation and cobalt chelation are distinguished from physiological iron insertion. Native source order and cytosolic placement remain integrated assertions.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 4f87113d33a56757c2d422ef64d80597e66bd149.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY-5194-1 | data/pathways/siroheme-biosynthesis.yaml | maintained | siroheme biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY-5194-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY-5194-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY-5194-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY-5194-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY-5194-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY-5194-1 | ========== 8252 passed, 3 skipped, 12 warnings in 3858.77s (1:04:18) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWY-5194-1 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWY-5194-1 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY-5194-1 | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch20/kgx | passed | True | gomodel:YeastPathways_PWY-5194-1 | All 29 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY-5194-1 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_PWY-5194-1.

Reviewed Met1 P36150 and Met8 P15807 map exactly to the native SGD participants. The Schubert2002 Met8 preparation has a retained20-residue N-terminal His6 extension and K15R/I33M/E61K/D102N relative to the reference. Genetic complementation, purified dehydrogenase assay, cobalt assay and Mn-soaked crystals are distinct experimental contexts.

### Complete material chemistry

graph: supported. Targets: gomodel:YeastPathways_PWY-5194-1.

All25 native facts and six original YeastCyc frames were inspected. Three complete Rhea families balance fourteen material roles with explicit SAM/SAH and proton coefficients. Three exact record memberships were added. Native forward iron insertion corresponds to RHEA24362, right-to-left relative to master24360; the opposite UniProt physiological direction is explicitly not adopted.

### Catalytic and cofactor evidence

evidence: supported. Targets: gomodel:YeastPathways_PWY-5194-1.

Hansen1997 and Raux1999 primary abstracts support genetic complementation and Met1 transmethylase/Met8 bifunctional assignments with limited construct resolution. Schubert2002 complete scientific text, TablesI-II, Methods and seven original figures support purified variant Met8 NAD-dependent precorrin oxidation and cobalt chelation. E.coli302Delta-a cysG complementation with MET8 and P.denitrificans cobA supports a cellular siroheme role; it is not direct iron turnover.

### Bidirectional source coverage

completeness: supported. Targets: gomodel:YeastPathways_PWY-5194-1.

All25 original facts, all three reactions, both proteins and complete reviewed scientific annotations were checked in both directions. Fourteen balanced material roles and three record memberships are explicit. The direct experimental edge is limited to variant Met8 dehydrogenation.

### Unresolved experimental scope

evidence: unknown. Targets: gomodel:YeastPathways_PWY-5194-1.

No purified Met1 substrate-specific turnover, direct iron-insertion assay, resolved hydride/proton mechanism or substrate channeling is asserted. NAD is a consumed cosubstrate, not a fixed prosthetic cofactor. Asp141 general-base chemistry is proposed; nicotinamide was modeled. G22D/D141A phenotypes and indirect folding checks do not resolve atomic chemistry. Crystal-soak Mn at His237 is not a physiological cofactor.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY-5194-1.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_PWY-5194-1; six original YeastCyc22.5 frames; Rhea142; ChEBI255; Complete original source objects, exact endpoint identity and evidence annotations. | supports | All25 native facts and six original YeastCyc frames were inspected. Three complete Rhea families balance fourteen material roles with explicit SAM/SAH and proton coefficients. Three exact record memberships were added. Native forward iron insertion corresponds to RHEA24362, right-to-left relative to master24360; the opposite UniProt physiological direction is explicitly not adopted. |
| identity | UniProtKB:P36150 and P15807; exact SGD mappings; Schubert2002 purification/sequence descriptions; Complete original source objects, exact endpoint identity and evidence annotations. | supports | Reviewed Met1 P36150 and Met8 P15807 map exactly to the native SGD participants. The Schubert2002 Met8 preparation has a retained20-residue N-terminal His6 extension and K15R/I33M/E61K/D102N relative to the reference. Genetic complementation, purified dehydrogenase assay, cobalt assay and Mn-soaked crystals are distinct experimental contexts. |
| primary | PMID:9003798; PMID:10051442; PMID:11980703; Hansen1997/Raux1999 primary abstracts only. Schubert2002 complete scientific text, Methods, TablesI-II, captions and all seven original figure images. | supports | Hansen1997 and Raux1999 primary abstracts support genetic complementation and Met1 transmethylase/Met8 bifunctional assignments with limited construct resolution. Schubert2002 complete scientific text, TablesI-II, Methods and seven original figures support purified variant Met8 NAD-dependent precorrin oxidation and cobalt chelation. E.coli302Delta-a cysG complementation with MET8 and P.denitrificans cobA supports a cellular siroheme role; it is not direct iron turnover. |
| boundaries | PMID:9003798; PMID:10051442; PMID:11980703; Hansen1997/Raux1999 primary abstracts only. Schubert2002 complete scientific text, Methods, TablesI-II, captions and all seven original figure images. | supports | No purified Met1 substrate-specific turnover, direct iron-insertion assay, resolved hydride/proton mechanism or substrate channeling is asserted. NAD is a consumed cosubstrate, not a fixed prosthetic cofactor. Asp141 general-base chemistry is proposed; nicotinamide was modeled. G22D/D141A phenotypes and indirect folding checks do not resolve atomic chemistry. Crystal-soak Mn at His237 is not a physiological cofactor. |
| projection | data/pathways/siroheme-biosynthesis.yaml; pages/records/gomodel_YeastPathways_PWY-5194-1.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 29 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/siroheme-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Met1 primary evidence remains abstract-limited genetic complementation; isolated Met1 turnover and elementary chemistry are not established.
- The Met8 preparation differs at four residues and retains a20-residue N-terminal extension; exact modern-reference kinetics are not imported.
- Both cited purified chelation studies used cobalt. Physiological iron insertion is supported genetically and by integrated pathway evidence, not a direct iron assay.
- Current UniProt physiological RHEA24361 points opposite to native iron insertion and its own forward function text. This unresolved source conflict is explicit.
- Nicotinamide placement and Asp141 general-base chemistry are proposals; indirect mutant folding evidence does not resolve atomic chemistry. Mn/His237 crystal binding is not a physiological metal assignment.
- Cytosolic reaction placement and native order remain integrated source assertions; no exclusive compartment, channeling or fixed cellular oligomer is inferred.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All eight cohort records were held unchanged during the shared required full suite. Four Rhea identities were added from an independent pinned ontology and matched to complete current source equations. Met8 cobalt assays remain distinct from iron-insertion complementation; Str2 O-acetyl substrate assignment remains integrated and evidence-limited. All previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T050528Z-siroheme-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of yeast siroheme biosynthesis causal graph
started_at: '2026-12-11T03:45:11Z'
finished_at: '2026-12-11T05:05:28Z'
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
summary: Three issued activities have 29 evidence-bearing edges and fourteen balanced
  material roles. Met1 genetic evidence, variant Met8 NAD-dependent dehydrogenation
  and cobalt chelation are distinguished from physiological iron insertion. Native
  source order and cytosolic placement remain integrated assertions.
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
  - path: data/pathways/siroheme-biosynthesis.yaml
    sha256: fdd41f6e4fd835727f571f5e6cdfd7c80a16e2cff0ac785c0785d28e328cb415
    role: target
  - path: research/causal_graphs/2026-12-10/siroheme-yeast-sources.json
    sha256: 87d7b447de9f903fcde95c0fd33ce19799c44dde008900f94a447c5dafeeb0ab
    role: context
  - path: research/causal_graphs/2026-12-10/twentieth-batch-authority-additions.json
    sha256: 5308570f896a6a0504b691735b01db8a5fc3e8c8675270be4900c2175e59848e
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY-5194-1
  path: data/pathways/siroheme-biosynthesis.yaml
  label: siroheme biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/siroheme-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY-5194-1
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5194-1
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5194-1
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5194-1
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5194-1
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5194-1
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 3858.77s (1:04:18) ===========
  target_ids:
  - gomodel:YeastPathways_PWY-5194-1
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY-5194-1
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWY-5194-1
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - gomodel:YeastPathways_PWY-5194-1
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch20/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch20/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 29 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWY-5194-1
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY-5194-1
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_PWY-5194-1; six original YeastCyc22.5 frames; Rhea142;
    ChEBI255
  locator: Complete original source objects, exact endpoint identity and evidence
    annotations.
  summary: All25 native facts and six original YeastCyc frames were inspected. Three
    complete Rhea families balance fourteen material roles with explicit SAM/SAH and
    proton coefficients. Three exact record memberships were added. Native forward
    iron insertion corresponds to RHEA24362, right-to-left relative to master24360;
    the opposite UniProt physiological direction is explicitly not adopted.
  accessed_at: '2026-12-11T05:05:28Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P36150 and P15807; exact SGD mappings; Schubert2002 purification/sequence
    descriptions
  locator: Complete original source objects, exact endpoint identity and evidence
    annotations.
  summary: Reviewed Met1 P36150 and Met8 P15807 map exactly to the native SGD participants.
    The Schubert2002 Met8 preparation has a retained20-residue N-terminal His6 extension
    and K15R/I33M/E61K/D102N relative to the reference. Genetic complementation, purified
    dehydrogenase assay, cobalt assay and Mn-soaked crystals are distinct experimental
    contexts.
  accessed_at: '2026-12-11T05:05:28Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:9003798; PMID:10051442; PMID:11980703
  locator: Hansen1997/Raux1999 primary abstracts only. Schubert2002 complete scientific
    text, Methods, TablesI-II, captions and all seven original figure images.
  summary: Hansen1997 and Raux1999 primary abstracts support genetic complementation
    and Met1 transmethylase/Met8 bifunctional assignments with limited construct resolution.
    Schubert2002 complete scientific text, TablesI-II, Methods and seven original
    figures support purified variant Met8 NAD-dependent precorrin oxidation and cobalt
    chelation. E.coli302Delta-a cysG complementation with MET8 and P.denitrificans
    cobA supports a cellular siroheme role; it is not direct iron turnover.
  accessed_at: '2026-12-11T05:05:28Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PMID:9003798; PMID:10051442; PMID:11980703
  locator: Hansen1997/Raux1999 primary abstracts only. Schubert2002 complete scientific
    text, Methods, TablesI-II, captions and all seven original figure images.
  summary: No purified Met1 substrate-specific turnover, direct iron-insertion assay,
    resolved hydride/proton mechanism or substrate channeling is asserted. NAD is
    a consumed cosubstrate, not a fixed prosthetic cofactor. Asp141 general-base chemistry
    is proposed; nicotinamide was modeled. G22D/D141A phenotypes and indirect folding
    checks do not resolve atomic chemistry. Crystal-soak Mn at His237 is not a physiological
    cofactor.
  accessed_at: '2026-12-11T05:05:28Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/siroheme-biosynthesis.yaml; pages/records/gomodel_YeastPathways_PWY-5194-1.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T05:05:28Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 29 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/siroheme-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T05:05:28Z'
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
  summary: Reviewed Met1 P36150 and Met8 P15807 map exactly to the native SGD participants.
    The Schubert2002 Met8 preparation has a retained20-residue N-terminal His6 extension
    and K15R/I33M/E61K/D102N relative to the reference. Genetic complementation, purified
    dehydrogenase assay, cobalt assay and Mn-soaked crystals are distinct experimental
    contexts.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY-5194-1
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: All25 native facts and six original YeastCyc frames were inspected. Three
    complete Rhea families balance fourteen material roles with explicit SAM/SAH and
    proton coefficients. Three exact record memberships were added. Native forward
    iron insertion corresponds to RHEA24362, right-to-left relative to master24360;
    the opposite UniProt physiological direction is explicitly not adopted.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_PWY-5194-1
- assessment_id: causality
  area: evidence
  topic: Catalytic and cofactor evidence
  outcome: supported
  summary: Hansen1997 and Raux1999 primary abstracts support genetic complementation
    and Met1 transmethylase/Met8 bifunctional assignments with limited construct resolution.
    Schubert2002 complete scientific text, TablesI-II, Methods and seven original
    figures support purified variant Met8 NAD-dependent precorrin oxidation and cobalt
    chelation. E.coli302Delta-a cysG complementation with MET8 and P.denitrificans
    cobA supports a cellular siroheme role; it is not direct iron turnover.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_PWY-5194-1
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All25 original facts, all three reactions, both proteins and complete reviewed
    scientific annotations were checked in both directions. Fourteen balanced material
    roles and three record memberships are explicit. The direct experimental edge
    is limited to variant Met8 dehydrogenation.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: S288c reference identities are distinguished from yeast genes expressed
      in bacterial cysG complementation backgrounds, P.denitrificans CobA and purified
      recombinant variant Met8 with a retained His extension.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All25 native facts and six original YeastCyc frames were inspected. Three
      complete Rhea families balance fourteen material roles with explicit SAM/SAH
      and proton coefficients. Three exact record memberships were added. Native forward
      iron insertion corresponds to RHEA24362, right-to-left relative to master24360;
      the opposite UniProt physiological direction is explicitly not adopted.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All25 original facts, all three reactions, both proteins and complete reviewed
      scientific annotations were checked in both directions. Fourteen balanced material
      roles and three record memberships are explicit. The direct experimental edge
      is limited to variant Met8 dehydrogenation.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Integrated assertions, homology annotations, primary biochemical/genetic
      assays and proposed mechanisms remain distinct.
    definition: Scope checked against exact inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - gomodel:YeastPathways_PWY-5194-1
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: No purified Met1 substrate-specific turnover, direct iron-insertion assay,
    resolved hydride/proton mechanism or substrate channeling is asserted. NAD is
    a consumed cosubstrate, not a fixed prosthetic cofactor. Asp141 general-base chemistry
    is proposed; nicotinamide was modeled. G22D/D141A phenotypes and indirect folding
    checks do not resolve atomic chemistry. Crystal-soak Mn at His237 is not a physiological
    cofactor.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY-5194-1
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_PWY-5194-1
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Met1 primary evidence remains abstract-limited genetic complementation; isolated
  Met1 turnover and elementary chemistry are not established.
- The Met8 preparation differs at four residues and retains a20-residue N-terminal
  extension; exact modern-reference kinetics are not imported.
- Both cited purified chelation studies used cobalt. Physiological iron insertion
  is supported genetically and by integrated pathway evidence, not a direct iron assay.
- Current UniProt physiological RHEA24361 points opposite to native iron insertion
  and its own forward function text. This unresolved source conflict is explicit.
- Nicotinamide placement and Asp141 general-base chemistry are proposals; indirect
  mutant folding evidence does not resolve atomic chemistry. Mn/His237 crystal binding
  is not a physiological metal assignment.
- Cytosolic reaction placement and native order remain integrated source assertions;
  no exclusive compartment, channeling or fixed cellular oligomer is inferred.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- All eight cohort records were held unchanged during the shared required full suite.
  Four Rhea identities were added from an independent pinned ontology and matched
  to complete current source equations. Met8 cobalt assays remain distinct from iron-insertion
  complementation; Str2 O-acetyl substrate assignment remains integrated and evidence-limited.
  All previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
