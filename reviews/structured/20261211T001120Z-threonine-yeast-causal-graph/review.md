# Scientific self-review of parallel yeast threonine degradation causal graph

- Review: 20261211T001120Z-threonine-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T23:31:16Z
- Finished UTC: 2026-12-11T00:11:20Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Two parallel threonine-cleaving activities have 19 evidence-bearing edges and six balanced material roles. The ammonia endpoint and cancelling waters are corrected with source dispositions. Historical Cha1, recombinant Gly1, genetic complementation, PLP and engineered localization evidence remain preparation-specific.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base ce78eb1ddf4f214417ca97756e61d4cbfbc79fe6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_THREOCAT2-PWY | data/pathways/threonine-degradation.yaml | maintained | threonine degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_THREOCAT2-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_THREOCAT2-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_THREOCAT2-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_THREOCAT2-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_THREOCAT2-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_THREOCAT2-PWY | ========== 8252 passed, 3 skipped, 12 warnings in 2329.17s (0:38:49) =========== |
| just lint | passed | True | gomodel:YeastPathways_THREOCAT2-PWY | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_THREOCAT2-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_THREOCAT2-PWY | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch17/kgx | passed | True | gomodel:YeastPathways_THREOCAT2-PWY | All 19 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_THREOCAT2-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_THREOCAT2-PWY.

Reviewed S288c Cha1 and Gly1 map to exact SGD loci. Historical Sigma1278b cha mutants are linked through later cloning/complementation and sequence-homology primary abstracts, without asserting current-sequence identity. Recombinant S288C GLY1 in pUC118/pGLY differs from YM13 complementation and engineered M5-derived GLY1 overexpression in CEN.PK.

### Complete material chemistry

graph: supported. Targets: gomodel:YeastPathways_THREOCAT2-PWY.

All 81 original facts are accounted for:five Cha1 assertions retained with ammonia normalized to ammonium, two cancelling water roles removed, and74 prior exclusions preserved. Six net material roles balance in the cleavage direction. Exact memberships distinguish native Cha1 from the Gly1 extension supported by pathway commentary and reviewed annotation. No serial handoff connects the parallel routes.

### Catalytic and regulatory evidence

evidence: supported. Targets: gomodel:YeastPathways_THREOCAT2-PWY.

Cha-dependent yeast extracts support threonine deamination; purified recombinant Gly1 supports aldol cleavage. PLP evidence distinguishes catabolic enzyme reconstitution assayed with serine from recombinant Gly1 spectroscopy and apoenzyme restoration. YM13 triple-mutant complementation supports threonine cleavage for glycine biosynthesis. Fractionation supports cytosolic overproduced Gly1 in the specified engineered strain.

### Bidirectional source coverage

completeness: supported. Targets: gomodel:YeastPathways_THREOCAT2-PWY.

Both selected activities, six net material roles, two exact memberships and all protein/cofactor/location edges are reviewed. All 81 native assertions have explicit dispositions. Three added primary edges distinguish historical catalysis, recombinant catalysis and yeast genetic contribution; no unsupported reaction compartment or transport is added.

### Unresolved experimental scope

evidence: unknown. Targets: gomodel:YeastPathways_THREOCAT2-PWY.

No L-allo-threonine inhibition edge is transferred from a serine-substrate assay. Substrate-induced synthesis is not catalytic activation, and Ilv1 feedback inhibition is not Cha1 inhibition. Recombinant Gly1 subunit/PLP ratios do not fix native occupancy; Lys213 remains a homology inference. Apparent kinetic constants differ by preparation. Engineered chemostat rescue is not native cytosolic acetyl-CoA flux or sole-carbon threonine growth. Broad unassigned native branches remain open follow-up, not organism-wide absence.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_THREOCAT2-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Original gomodel:YeastPathways_THREOCAT2-PWY member; five exact YeastCyc22.5 frames; Rhea142; ChEBI255; Exact native reaction/fact fields, independent ionic formulas and charge balance. | supports | All 81 original facts are accounted for:five Cha1 assertions retained with ammonia normalized to ammonium, two cancelling water roles removed, and74 prior exclusions preserved. Six net material roles balance in the cleavage direction. Exact memberships distinguish native Cha1 from the Gly1 extension supported by pathway commentary and reviewed annotation. No serial handoff connects the parallel routes. |
| identity | UniProtKB:P25379, P37303; exact SGD identifiers; source THREDEHYD2-RXN and threonine aldolase identity; Exact source identifiers, versions, component coefficients, reciprocal mappings and preparation qualifiers. | supports | Reviewed S288c Cha1 and Gly1 map to exact SGD loci. Historical Sigma1278b cha mutants are linked through later cloning/complementation and sequence-homology primary abstracts, without asserting current-sequence identity. Recombinant S288C GLY1 in pUC118/pGLY differs from YM13 complementation and engineered M5-derived GLY1 overexpression in CEN.PK. |
| primary | PMID:7042346;PMID:9151955;PMID:9163906;PMID:12676688;PMID:2841185;PMID:1628804; Ramos1982, Liu1997 and Monschau1997 complete original PDFs and all figures/tables; vanMaris2003 complete original HTML, Tables 1-3 and both figures; two CHA1 genetic primary abstracts only. | supports | Cha-dependent yeast extracts support threonine deamination; purified recombinant Gly1 supports aldol cleavage. PLP evidence distinguishes catabolic enzyme reconstitution assayed with serine from recombinant Gly1 spectroscopy and apoenzyme restoration. YM13 triple-mutant complementation supports threonine cleavage for glycine biosynthesis. Fractionation supports cytosolic overproduced Gly1 in the specified engineered strain. |
| boundaries | PMID:7042346;PMID:9151955;PMID:9163906;PMID:12676688;PMID:2841185;PMID:1628804; original source annotations; Actual constructs, assay conditions, original conflicting statements and evidence-access limits. | supports | No L-allo-threonine inhibition edge is transferred from a serine-substrate assay. Substrate-induced synthesis is not catalytic activation, and Ilv1 feedback inhibition is not Cha1 inhibition. Recombinant Gly1 subunit/PLP ratios do not fix native occupancy; Lys213 remains a homology inference. Apparent kinetic constants differ by preparation. Engineered chemostat rescue is not native cytosolic acetyl-CoA flux or sole-carbon threonine growth. Broad unassigned native branches remain open follow-up, not organism-wide absence. |
| projection | data/pathways/threonine-degradation.yaml; pages/records/gomodel_YeastPathways_THREOCAT2-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 19 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/threonine-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- No complete physical transport, serial handoff or isotope-resolved flux established between the parallel routes.
- Historical Cha1 strain sequence, mitochondrial reaction flux and native cofactor occupancy unresolved; high-throughput protein localization remains reviewed annotation.
- L-allo-threonine inhibition measured with serine substrate is not transferred to the threonine activity. Substrate induction concerns expression, not direct catalytic activation.
- Gly1 oligomer and PLP ratios were measured in recombinant preparation; Lys213 is inferred by homology.
- Gly1 kinetic values differ by preparation and assay; no universal value or sole-carbon threonine-growth claim.
- Engineered localization and chemostat rescue do not establish native S288c exclusivity or direct acetyl-CoA flux.
- Two CHA1 genetic papers used at primary-abstract level; no full Methods claim.
- Unassigned broader source reactions remain open follow-up, not evidence of organism-wide absence.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All six selected microbial records were held unchanged during the required full suite. Seven Rhea identities were added from independently inspected pinned ontology and matched to the balanced current Rhea source; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T001120Z-threonine-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of parallel yeast threonine degradation causal graph
started_at: '2026-12-10T23:31:16Z'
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
summary: Two parallel threonine-cleaving activities have 19 evidence-bearing edges
  and six balanced material roles. The ammonia endpoint and cancelling waters are
  corrected with source dispositions. Historical Cha1, recombinant Gly1, genetic complementation,
  PLP and engineered localization evidence remain preparation-specific.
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
  - path: data/pathways/threonine-degradation.yaml
    sha256: d8239c248d55a1380ebe32f91223c3cb4ca7f531689abc8def84e016ad69397c
    role: target
  - path: research/causal_graphs/2026-12-10/seventeenth-batch-authority-additions.json
    sha256: db5542267565740b59665b346be0dbf00c497cded203cd6949f9e7e20ecf7295
    role: context
  - path: research/causal_graphs/2026-12-10/threonine-yeast-sources.json
    sha256: 7d1f98cf9e04eabb39eeccbbc71c1ad1a342bdef95689f0166202971a16250c1
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_THREOCAT2-PWY
  path: data/pathways/threonine-degradation.yaml
  label: threonine degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/threonine-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_THREOCAT2-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_THREOCAT2-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_THREOCAT2-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_THREOCAT2-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_THREOCAT2-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_THREOCAT2-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2329.17s (0:38:49) ===========
  target_ids:
  - gomodel:YeastPathways_THREOCAT2-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_THREOCAT2-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_THREOCAT2-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - gomodel:YeastPathways_THREOCAT2-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch17/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch17/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 19 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_THREOCAT2-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_THREOCAT2-PWY
evidence:
- evidence_id: native
  kind: database
  reference: Original gomodel:YeastPathways_THREOCAT2-PWY member; five exact YeastCyc22.5
    frames; Rhea142; ChEBI255
  locator: Exact native reaction/fact fields, independent ionic formulas and charge
    balance.
  summary: All 81 original facts are accounted for:five Cha1 assertions retained with
    ammonia normalized to ammonium, two cancelling water roles removed, and74 prior
    exclusions preserved. Six net material roles balance in the cleavage direction.
    Exact memberships distinguish native Cha1 from the Gly1 extension supported by
    pathway commentary and reviewed annotation. No serial handoff connects the parallel
    routes.
  accessed_at: '2026-12-11T00:11:20Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P25379, P37303; exact SGD identifiers; source THREDEHYD2-RXN
    and threonine aldolase identity
  locator: Exact source identifiers, versions, component coefficients, reciprocal
    mappings and preparation qualifiers.
  summary: Reviewed S288c Cha1 and Gly1 map to exact SGD loci. Historical Sigma1278b
    cha mutants are linked through later cloning/complementation and sequence-homology
    primary abstracts, without asserting current-sequence identity. Recombinant S288C
    GLY1 in pUC118/pGLY differs from YM13 complementation and engineered M5-derived
    GLY1 overexpression in CEN.PK.
  accessed_at: '2026-12-11T00:11:20Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:7042346;PMID:9151955;PMID:9163906;PMID:12676688;PMID:2841185;PMID:1628804
  locator: Ramos1982, Liu1997 and Monschau1997 complete original PDFs and all figures/tables;
    vanMaris2003 complete original HTML, Tables 1-3 and both figures; two CHA1 genetic
    primary abstracts only.
  summary: Cha-dependent yeast extracts support threonine deamination; purified recombinant
    Gly1 supports aldol cleavage. PLP evidence distinguishes catabolic enzyme reconstitution
    assayed with serine from recombinant Gly1 spectroscopy and apoenzyme restoration.
    YM13 triple-mutant complementation supports threonine cleavage for glycine biosynthesis.
    Fractionation supports cytosolic overproduced Gly1 in the specified engineered
    strain.
  accessed_at: '2026-12-11T00:11:20Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PMID:7042346;PMID:9151955;PMID:9163906;PMID:12676688;PMID:2841185;PMID:1628804;
    original source annotations
  locator: Actual constructs, assay conditions, original conflicting statements and
    evidence-access limits.
  summary: No L-allo-threonine inhibition edge is transferred from a serine-substrate
    assay. Substrate-induced synthesis is not catalytic activation, and Ilv1 feedback
    inhibition is not Cha1 inhibition. Recombinant Gly1 subunit/PLP ratios do not
    fix native occupancy; Lys213 remains a homology inference. Apparent kinetic constants
    differ by preparation. Engineered chemostat rescue is not native cytosolic acetyl-CoA
    flux or sole-carbon threonine growth. Broad unassigned native branches remain
    open follow-up, not organism-wide absence.
  accessed_at: '2026-12-11T00:11:20Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/threonine-degradation.yaml; pages/records/gomodel_YeastPathways_THREOCAT2-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T00:11:20Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 19 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/threonine-yeast-sources.json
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
  summary: Reviewed S288c Cha1 and Gly1 map to exact SGD loci. Historical Sigma1278b
    cha mutants are linked through later cloning/complementation and sequence-homology
    primary abstracts, without asserting current-sequence identity. Recombinant S288C
    GLY1 in pUC118/pGLY differs from YM13 complementation and engineered M5-derived
    GLY1 overexpression in CEN.PK.
  evidence_ids:
  - identity
  - primary
  dimensions:
  - name: taxon_condition
    value: S288c reference annotations are separated from Sigma1278b-derived mutants,
      recombinant Gly1 in E.coli XL1-Blue MRF, YM13 shm1/shm2/gly1 complementation
      versus DSM70452, and CEN.PK-derived Pdc-negative RWB893 with M5-derived GLY1.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All 81 original facts are accounted for:five Cha1 assertions retained with
      ammonia normalized to ammonium, two cancelling water roles removed, and74 prior
      exclusions preserved. Six net material roles balance in the cleavage direction.
      Exact memberships distinguish native Cha1 from the Gly1 extension supported
      by pathway commentary and reviewed annotation. No serial handoff connects the
      parallel routes.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Both selected activities, six net material roles, two exact memberships
      and all protein/cofactor/location edges are reviewed. All 81 native assertions
      have explicit dispositions. Three added primary edges distinguish historical
      catalysis, recombinant catalysis and yeast genetic contribution; no unsupported
      reaction compartment or transport is added.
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
  - gomodel:YeastPathways_THREOCAT2-PWY
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: All 81 original facts are accounted for:five Cha1 assertions retained with
    ammonia normalized to ammonium, two cancelling water roles removed, and74 prior
    exclusions preserved. Six net material roles balance in the cleavage direction.
    Exact memberships distinguish native Cha1 from the Gly1 extension supported by
    pathway commentary and reviewed annotation. No serial handoff connects the parallel
    routes.
  evidence_ids:
  - native
  dimensions:
  - name: taxon_condition
    value: S288c reference annotations are separated from Sigma1278b-derived mutants,
      recombinant Gly1 in E.coli XL1-Blue MRF, YM13 shm1/shm2/gly1 complementation
      versus DSM70452, and CEN.PK-derived Pdc-negative RWB893 with M5-derived GLY1.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All 81 original facts are accounted for:five Cha1 assertions retained with
      ammonia normalized to ammonium, two cancelling water roles removed, and74 prior
      exclusions preserved. Six net material roles balance in the cleavage direction.
      Exact memberships distinguish native Cha1 from the Gly1 extension supported
      by pathway commentary and reviewed annotation. No serial handoff connects the
      parallel routes.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Both selected activities, six net material roles, two exact memberships
      and all protein/cofactor/location edges are reviewed. All 81 native assertions
      have explicit dispositions. Three added primary edges distinguish historical
      catalysis, recombinant catalysis and yeast genetic contribution; no unsupported
      reaction compartment or transport is added.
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
  - gomodel:YeastPathways_THREOCAT2-PWY
- assessment_id: causality
  area: evidence
  topic: Catalytic and regulatory evidence
  outcome: supported
  summary: Cha-dependent yeast extracts support threonine deamination; purified recombinant
    Gly1 supports aldol cleavage. PLP evidence distinguishes catabolic enzyme reconstitution
    assayed with serine from recombinant Gly1 spectroscopy and apoenzyme restoration.
    YM13 triple-mutant complementation supports threonine cleavage for glycine biosynthesis.
    Fractionation supports cytosolic overproduced Gly1 in the specified engineered
    strain.
  evidence_ids:
  - primary
  - identity
  dimensions:
  - name: taxon_condition
    value: S288c reference annotations are separated from Sigma1278b-derived mutants,
      recombinant Gly1 in E.coli XL1-Blue MRF, YM13 shm1/shm2/gly1 complementation
      versus DSM70452, and CEN.PK-derived Pdc-negative RWB893 with M5-derived GLY1.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All 81 original facts are accounted for:five Cha1 assertions retained with
      ammonia normalized to ammonium, two cancelling water roles removed, and74 prior
      exclusions preserved. Six net material roles balance in the cleavage direction.
      Exact memberships distinguish native Cha1 from the Gly1 extension supported
      by pathway commentary and reviewed annotation. No serial handoff connects the
      parallel routes.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Both selected activities, six net material roles, two exact memberships
      and all protein/cofactor/location edges are reviewed. All 81 native assertions
      have explicit dispositions. Three added primary edges distinguish historical
      catalysis, recombinant catalysis and yeast genetic contribution; no unsupported
      reaction compartment or transport is added.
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
  - gomodel:YeastPathways_THREOCAT2-PWY
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: Both selected activities, six net material roles, two exact memberships
    and all protein/cofactor/location edges are reviewed. All 81 native assertions
    have explicit dispositions. Three added primary edges distinguish historical catalysis,
    recombinant catalysis and yeast genetic contribution; no unsupported reaction
    compartment or transport is added.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: S288c reference annotations are separated from Sigma1278b-derived mutants,
      recombinant Gly1 in E.coli XL1-Blue MRF, YM13 shm1/shm2/gly1 complementation
      versus DSM70452, and CEN.PK-derived Pdc-negative RWB893 with M5-derived GLY1.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All 81 original facts are accounted for:five Cha1 assertions retained with
      ammonia normalized to ammonium, two cancelling water roles removed, and74 prior
      exclusions preserved. Six net material roles balance in the cleavage direction.
      Exact memberships distinguish native Cha1 from the Gly1 extension supported
      by pathway commentary and reviewed annotation. No serial handoff connects the
      parallel routes.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Both selected activities, six net material roles, two exact memberships
      and all protein/cofactor/location edges are reviewed. All 81 native assertions
      have explicit dispositions. Three added primary edges distinguish historical
      catalysis, recombinant catalysis and yeast genetic contribution; no unsupported
      reaction compartment or transport is added.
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
  - gomodel:YeastPathways_THREOCAT2-PWY
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: No L-allo-threonine inhibition edge is transferred from a serine-substrate
    assay. Substrate-induced synthesis is not catalytic activation, and Ilv1 feedback
    inhibition is not Cha1 inhibition. Recombinant Gly1 subunit/PLP ratios do not
    fix native occupancy; Lys213 remains a homology inference. Apparent kinetic constants
    differ by preparation. Engineered chemostat rescue is not native cytosolic acetyl-CoA
    flux or sole-carbon threonine growth. Broad unassigned native branches remain
    open follow-up, not organism-wide absence.
  evidence_ids:
  - boundaries
  - primary
  dimensions:
  - name: taxon_condition
    value: S288c reference annotations are separated from Sigma1278b-derived mutants,
      recombinant Gly1 in E.coli XL1-Blue MRF, YM13 shm1/shm2/gly1 complementation
      versus DSM70452, and CEN.PK-derived Pdc-negative RWB893 with M5-derived GLY1.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All 81 original facts are accounted for:five Cha1 assertions retained with
      ammonia normalized to ammonium, two cancelling water roles removed, and74 prior
      exclusions preserved. Six net material roles balance in the cleavage direction.
      Exact memberships distinguish native Cha1 from the Gly1 extension supported
      by pathway commentary and reviewed annotation. No serial handoff connects the
      parallel routes.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Both selected activities, six net material roles, two exact memberships
      and all protein/cofactor/location edges are reviewed. All 81 native assertions
      have explicit dispositions. Three added primary edges distinguish historical
      catalysis, recombinant catalysis and yeast genetic contribution; no unsupported
      reaction compartment or transport is added.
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
  - gomodel:YeastPathways_THREOCAT2-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_THREOCAT2-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- No complete physical transport, serial handoff or isotope-resolved flux established
  between the parallel routes.
- Historical Cha1 strain sequence, mitochondrial reaction flux and native cofactor
  occupancy unresolved; high-throughput protein localization remains reviewed annotation.
- L-allo-threonine inhibition measured with serine substrate is not transferred to
  the threonine activity. Substrate induction concerns expression, not direct catalytic
  activation.
- Gly1 oligomer and PLP ratios were measured in recombinant preparation; Lys213 is
  inferred by homology.
- Gly1 kinetic values differ by preparation and assay; no universal value or sole-carbon
  threonine-growth claim.
- Engineered localization and chemostat rescue do not establish native S288c exclusivity
  or direct acetyl-CoA flux.
- Two CHA1 genetic papers used at primary-abstract level; no full Methods claim.
- Unassigned broader source reactions remain open follow-up, not evidence of organism-wide
  absence.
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
