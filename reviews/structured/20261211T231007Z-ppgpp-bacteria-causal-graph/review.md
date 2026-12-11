# Scientific self-review of Bacterial ppGpp metabolism

- Review: 20261211T231007Z-ppgpp-bacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T22:14:21Z
- Finished UTC: 2026-12-11T23:10:07Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

60 evidence-scoped edges retain exact source chemistry and qualify catalysis, inhibition and assembly by experimental preparation; source-access and physiological limits remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base ed50f21627c14c52154f94fa8ee0f3aa479ba498.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PPGPPMET-PWY | data/pathways/ppgpp-metabolism.yaml | maintained | ppGpp metabolism |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PPGPPMET-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PPGPPMET-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PPGPPMET-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PPGPPMET-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PPGPPMET-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PPGPPMET-PWY | ========== 8251 passed, 3 skipped, 12 warnings in 3320.47s (0:55:20) =========== |
| just lint | passed | True | MetaCyc:PPGPPMET-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:PPGPPMET-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PPGPPMET-PWY | Seven original mapping pairs retained with refreshed locators and five verified mappings added; unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch48/kgx | passed | True | MetaCyc:PPGPPMET-PWY | All 60 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PPGPPMET-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:PPGPPMET-PWY.

Four exact E. coli K12 reference proteins, RelA, SpoT, Ndk and GppA, have native MG1655 unification support. This does not make Bacteria-wide pathway scope an assertion that every bacterium has these proteins. GppA CA10 native purification, partial peptide matches and apparent masses differ from exact full reference sequence evidence; other selected primary preparations remain abstract-only.

### Balanced chemistry and material handoffs

graph: supported. Targets: MetaCyc:PPGPPMET-PWY.

Six directed net equations and 27 material roles independently balance against Rhea 142/ChEBI 255. Eight exact material handoffs describe a cycle without implying channeling, obligatory temporal order or unique flux control. GDP pyrophosphokinase EC 2.7.6.5 is supported by the native reaction, because its Rhea master lacks an EC assertion.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: MetaCyc:PPGPPMET-PWY.

RelA GDP/GTP synthesis has separate substrate assays and ribosome-dependent versus ethanol activation contexts. SpoT primary abstract supports manganese-dependent 3-prime hydrolysis of both alarmones. Ndk tetramer and GDP kinase capacity are distinguished from unestablished unique control of alarmone pools. Original GppA paper supports pppGpp phosphate release, conditional native apparent dimer mass and partial peptide identity; polyphosphate salt effects are not transferred.

### Source and graph coverage

completeness: supported. Targets: MetaCyc:PPGPPMET-PWY.

All 41 baseline edges are accounted for, with eight precedence links refined to material handoffs. Added six memberships, four protein examples, two native assembly relations and scoped catalytic/cofactor support yield 60 edges. Ndk 4-copy and GppA 2-copy coefficients and four native protein mappings are verified. Tentative SpoT GTP synthesis and weaker GDP-synthesis attribution are not promoted to new direct experimental edges.

### Remaining source and physiological limits

evidence: unknown. Targets: MetaCyc:PPGPPMET-PWY.

RelA, SpoT and Ndk exact assay strains and full constructs are unresolved from indexed abstracts. GppA five partial peptides do not prove exact 494-residue correspondence, and different purification-dependent masses do not fix an all-condition oligomer population. Mg/Mn and alternative NH4/K support does not measure intracellular occupancy or flux. No independent review or complete cell-wide alarmone model is claimed.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PPGPPMET-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:PPGPPMET-PWY; RHEA:27686; RHEA:27687; RHEA:33055; RHEA:33056; RHEA:28099; MetaCyc:GDPPYPHOSKIN-RXN; RHEA:22088; RHEA:22089; RHEA:14253; RHEA:14254; RHEA:13073; RHEA:13074; RHEA:28098; UniProtKB:P0AG20; MetaCyc:RELA-MONOMER; UniProtKB:P0AG24; MetaCyc:SPOT-MONOMER; UniProtKB:P0A763; MetaCyc:NUCLEOSIDE-DIP-KIN-MONOMER; UniProtKB:P25552; MetaCyc:PPPGPPHYDRO-MONOMER; PMID:3015258; PMID:365225; PMID:6130093; PMID:8394006; PMID:7730286; MetaCyc:NUCLEOSIDE-DIP-KIN-CPLX; MetaCyc:PPPGPPHYDRO-CPLX; MetaCyc:GDPKIN-RXN; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Six directed net equations and 27 material roles independently balance against Rhea 142/ChEBI 255. Eight exact material handoffs describe a cycle without implying channeling, obligatory temporal order or unique flux control. GDP pyrophosphokinase EC 2.7.6.5 is supported by the native reaction, because its Rhea master lacks an EC assertion. |
| identity | MetaCyc:PPGPPMET-PWY; RHEA:27686; RHEA:27687; RHEA:33055; RHEA:33056; RHEA:28099; MetaCyc:GDPPYPHOSKIN-RXN; RHEA:22088; RHEA:22089; RHEA:14253; RHEA:14254; RHEA:13073; RHEA:13074; RHEA:28098; UniProtKB:P0AG20; MetaCyc:RELA-MONOMER; UniProtKB:P0AG24; MetaCyc:SPOT-MONOMER; UniProtKB:P0A763; MetaCyc:NUCLEOSIDE-DIP-KIN-MONOMER; UniProtKB:P25552; MetaCyc:PPPGPPHYDRO-MONOMER; PMID:3015258; PMID:365225; PMID:6130093; PMID:8394006; PMID:7730286; MetaCyc:NUCLEOSIDE-DIP-KIN-CPLX; MetaCyc:PPPGPPHYDRO-CPLX; MetaCyc:GDPKIN-RXN; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Four exact E. coli K12 reference proteins, RelA, SpoT, Ndk and GppA, have native MG1655 unification support. This does not make Bacteria-wide pathway scope an assertion that every bacterium has these proteins. GppA CA10 native purification, partial peptide matches and apparent masses differ from exact full reference sequence evidence; other selected primary preparations remain abstract-only. |
| primary | MetaCyc:PPGPPMET-PWY; RHEA:27686; RHEA:27687; RHEA:33055; RHEA:33056; RHEA:28099; MetaCyc:GDPPYPHOSKIN-RXN; RHEA:22088; RHEA:22089; RHEA:14253; RHEA:14254; RHEA:13073; RHEA:13074; RHEA:28098; UniProtKB:P0AG20; MetaCyc:RELA-MONOMER; UniProtKB:P0AG24; MetaCyc:SPOT-MONOMER; UniProtKB:P0A763; MetaCyc:NUCLEOSIDE-DIP-KIN-MONOMER; UniProtKB:P25552; MetaCyc:PPPGPPHYDRO-MONOMER; PMID:3015258; PMID:365225; PMID:6130093; PMID:8394006; PMID:7730286; MetaCyc:NUCLEOSIDE-DIP-KIN-CPLX; MetaCyc:PPPGPPHYDRO-CPLX; MetaCyc:GDPKIN-RXN; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | RelA GDP/GTP synthesis has separate substrate assays and ribosome-dependent versus ethanol activation contexts. SpoT primary abstract supports manganese-dependent 3-prime hydrolysis of both alarmones. Ndk tetramer and GDP kinase capacity are distinguished from unestablished unique control of alarmone pools. Original GppA paper supports pppGpp phosphate release, conditional native apparent dimer mass and partial peptide identity; polyphosphate salt effects are not transferred. |
| boundaries | MetaCyc:PPGPPMET-PWY; RHEA:27686; RHEA:27687; RHEA:33055; RHEA:33056; RHEA:28099; MetaCyc:GDPPYPHOSKIN-RXN; RHEA:22088; RHEA:22089; RHEA:14253; RHEA:14254; RHEA:13073; RHEA:13074; RHEA:28098; UniProtKB:P0AG20; MetaCyc:RELA-MONOMER; UniProtKB:P0AG24; MetaCyc:SPOT-MONOMER; UniProtKB:P0A763; MetaCyc:NUCLEOSIDE-DIP-KIN-MONOMER; UniProtKB:P25552; MetaCyc:PPPGPPHYDRO-MONOMER; PMID:3015258; PMID:365225; PMID:6130093; PMID:8394006; PMID:7730286; MetaCyc:NUCLEOSIDE-DIP-KIN-CPLX; MetaCyc:PPPGPPHYDRO-CPLX; MetaCyc:GDPKIN-RXN; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | RelA, SpoT and Ndk exact assay strains and full constructs are unresolved from indexed abstracts. GppA five partial peptides do not prove exact 494-residue correspondence, and different purification-dependent masses do not fix an all-condition oligomer population. Mg/Mn and alternative NH4/K support does not measure intracellular occupancy or flux. No independent review or complete cell-wide alarmone model is claimed. |
| projection | data/pathways/ppgpp-metabolism.yaml; pages/records/MetaCyc_PPGPPMET-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 60 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/ppgpp-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- RelA, SpoT and Ndk exact assay strains and full constructs are unresolved from indexed abstracts. GppA five partial peptides do not prove exact 494-residue correspondence, and different purification-dependent masses do not fix an all-condition oligomer population. Mg/Mn and alternative NH4/K support does not measure intracellular occupancy or flux. No independent review or complete cell-wide alarmone model is claimed.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. All95 original edges are retained or explicitly refined, producing126 scoped edges. Twelve net equations and57material roles independently balance; thirteen handoffs and six assembly coefficients have exact source support. Twelve native protein unifications distinguish MG1655 source records, K12 reference proteins and historical assay strains. RelA synthesis, SpoT hydrolysis, Ndk capacity and GppA substrate-specific chemistry remain separate. CPS subunit co-dependence, conditional assemblies, PyrI regulation and quinone-parent cross-reference scope are explicit. Primary full texts, selected figure pixels, abstracts and reviewed annotations retain their evidence tiers.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T231007Z-ppgpp-bacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Bacterial ppGpp metabolism
started_at: '2026-12-11T22:14:21Z'
finished_at: '2026-12-11T23:10:07Z'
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
summary: 60 evidence-scoped edges retain exact source chemistry and qualify catalysis,
  inhibition and assembly by experimental preparation; source-access and physiological
  limits remain explicit.
source:
  git_revision: ed50f21627c14c52154f94fa8ee0f3aa479ba498
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: e01250707b85f64a015b9c989402b9ecdb55ed455e6bdab12f2d6b6c4e263e20
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: f3b09fb142a33d42638d2a97af510a556e010f62f413058b107936f9cec9bafd
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 6c8314bb5fb9263d71aa712bcbdbf96938ddb853fdba3f90e6407670254158cc
    role: context
  - path: data/pathways/ppgpp-metabolism.yaml
    sha256: a268b721dcb48627e85f7eaf10e3694c12bdd2fa15095f9d73ffc645f85d1d78
    role: target
  - path: research/causal_graphs/2026-12-10/forty-eighth-batch-authority-additions.json
    sha256: 365bb76eaf3493b816607e24e56d528b64f1186288240902e94e0d14ba0e5294
    role: context
  - path: research/causal_graphs/2026-12-10/ppgpp-bacteria-sources.json
    sha256: 649978483efc2418f60000574dfc48ab0b208fd7b1da86ee9a8fd660066c63ad
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PPGPPMET-PWY
  path: data/pathways/ppgpp-metabolism.yaml
  label: ppGpp metabolism
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ppgpp-metabolism.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PPGPPMET-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PPGPPMET-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PPGPPMET-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PPGPPMET-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PPGPPMET-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PPGPPMET-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 3320.47s (0:55:20) ===========
  target_ids:
  - MetaCyc:PPGPPMET-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PPGPPMET-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PPGPPMET-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Seven original mapping pairs retained with refreshed locators and five
    verified mappings added; unrelated parsed export rows preserved.
  target_ids:
  - MetaCyc:PPGPPMET-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch48/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch48/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 60 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PPGPPMET-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PPGPPMET-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:PPGPPMET-PWY; RHEA:27686; RHEA:27687; RHEA:33055; RHEA:33056;
    RHEA:28099; MetaCyc:GDPPYPHOSKIN-RXN; RHEA:22088; RHEA:22089; RHEA:14253; RHEA:14254;
    RHEA:13073; RHEA:13074; RHEA:28098; UniProtKB:P0AG20; MetaCyc:RELA-MONOMER; UniProtKB:P0AG24;
    MetaCyc:SPOT-MONOMER; UniProtKB:P0A763; MetaCyc:NUCLEOSIDE-DIP-KIN-MONOMER; UniProtKB:P25552;
    MetaCyc:PPPGPPHYDRO-MONOMER; PMID:3015258; PMID:365225; PMID:6130093; PMID:8394006;
    PMID:7730286; MetaCyc:NUCLEOSIDE-DIP-KIN-CPLX; MetaCyc:PPPGPPHYDRO-CPLX; MetaCyc:GDPKIN-RXN
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Six directed net equations and 27 material roles independently balance
    against Rhea 142/ChEBI 255. Eight exact material handoffs describe a cycle without
    implying channeling, obligatory temporal order or unique flux control. GDP pyrophosphokinase
    EC 2.7.6.5 is supported by the native reaction, because its Rhea master lacks
    an EC assertion.
  accessed_at: '2026-12-11T23:10:07Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc:PPGPPMET-PWY; RHEA:27686; RHEA:27687; RHEA:33055; RHEA:33056;
    RHEA:28099; MetaCyc:GDPPYPHOSKIN-RXN; RHEA:22088; RHEA:22089; RHEA:14253; RHEA:14254;
    RHEA:13073; RHEA:13074; RHEA:28098; UniProtKB:P0AG20; MetaCyc:RELA-MONOMER; UniProtKB:P0AG24;
    MetaCyc:SPOT-MONOMER; UniProtKB:P0A763; MetaCyc:NUCLEOSIDE-DIP-KIN-MONOMER; UniProtKB:P25552;
    MetaCyc:PPPGPPHYDRO-MONOMER; PMID:3015258; PMID:365225; PMID:6130093; PMID:8394006;
    PMID:7730286; MetaCyc:NUCLEOSIDE-DIP-KIN-CPLX; MetaCyc:PPPGPPHYDRO-CPLX; MetaCyc:GDPKIN-RXN
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Four exact E. coli K12 reference proteins, RelA, SpoT, Ndk and GppA, have
    native MG1655 unification support. This does not make Bacteria-wide pathway scope
    an assertion that every bacterium has these proteins. GppA CA10 native purification,
    partial peptide matches and apparent masses differ from exact full reference sequence
    evidence; other selected primary preparations remain abstract-only.
  accessed_at: '2026-12-11T23:10:07Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: MetaCyc:PPGPPMET-PWY; RHEA:27686; RHEA:27687; RHEA:33055; RHEA:33056;
    RHEA:28099; MetaCyc:GDPPYPHOSKIN-RXN; RHEA:22088; RHEA:22089; RHEA:14253; RHEA:14254;
    RHEA:13073; RHEA:13074; RHEA:28098; UniProtKB:P0AG20; MetaCyc:RELA-MONOMER; UniProtKB:P0AG24;
    MetaCyc:SPOT-MONOMER; UniProtKB:P0A763; MetaCyc:NUCLEOSIDE-DIP-KIN-MONOMER; UniProtKB:P25552;
    MetaCyc:PPPGPPHYDRO-MONOMER; PMID:3015258; PMID:365225; PMID:6130093; PMID:8394006;
    PMID:7730286; MetaCyc:NUCLEOSIDE-DIP-KIN-CPLX; MetaCyc:PPPGPPHYDRO-CPLX; MetaCyc:GDPKIN-RXN
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: RelA GDP/GTP synthesis has separate substrate assays and ribosome-dependent
    versus ethanol activation contexts. SpoT primary abstract supports manganese-dependent
    3-prime hydrolysis of both alarmones. Ndk tetramer and GDP kinase capacity are
    distinguished from unestablished unique control of alarmone pools. Original GppA
    paper supports pppGpp phosphate release, conditional native apparent dimer mass
    and partial peptide identity; polyphosphate salt effects are not transferred.
  accessed_at: '2026-12-11T23:10:07Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: MetaCyc:PPGPPMET-PWY; RHEA:27686; RHEA:27687; RHEA:33055; RHEA:33056;
    RHEA:28099; MetaCyc:GDPPYPHOSKIN-RXN; RHEA:22088; RHEA:22089; RHEA:14253; RHEA:14254;
    RHEA:13073; RHEA:13074; RHEA:28098; UniProtKB:P0AG20; MetaCyc:RELA-MONOMER; UniProtKB:P0AG24;
    MetaCyc:SPOT-MONOMER; UniProtKB:P0A763; MetaCyc:NUCLEOSIDE-DIP-KIN-MONOMER; UniProtKB:P25552;
    MetaCyc:PPPGPPHYDRO-MONOMER; PMID:3015258; PMID:365225; PMID:6130093; PMID:8394006;
    PMID:7730286; MetaCyc:NUCLEOSIDE-DIP-KIN-CPLX; MetaCyc:PPPGPPHYDRO-CPLX; MetaCyc:GDPKIN-RXN
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: RelA, SpoT and Ndk exact assay strains and full constructs are unresolved
    from indexed abstracts. GppA five partial peptides do not prove exact 494-residue
    correspondence, and different purification-dependent masses do not fix an all-condition
    oligomer population. Mg/Mn and alternative NH4/K support does not measure intracellular
    occupancy or flux. No independent review or complete cell-wide alarmone model
    is claimed.
  accessed_at: '2026-12-11T23:10:07Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/ppgpp-metabolism.yaml; pages/records/MetaCyc_PPGPPMET-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T23:10:07Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 60 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/ppgpp-bacteria-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T23:10:07Z'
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
  summary: Four exact E. coli K12 reference proteins, RelA, SpoT, Ndk and GppA, have
    native MG1655 unification support. This does not make Bacteria-wide pathway scope
    an assertion that every bacterium has these proteins. GppA CA10 native purification,
    partial peptide matches and apparent masses differ from exact full reference sequence
    evidence; other selected primary preparations remain abstract-only.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:PPGPPMET-PWY
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Six directed net equations and 27 material roles independently balance
    against Rhea 142/ChEBI 255. Eight exact material handoffs describe a cycle without
    implying channeling, obligatory temporal order or unique flux control. GDP pyrophosphokinase
    EC 2.7.6.5 is supported by the native reaction, because its Rhea master lacks
    an EC assertion.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:PPGPPMET-PWY
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: RelA GDP/GTP synthesis has separate substrate assays and ribosome-dependent
    versus ethanol activation contexts. SpoT primary abstract supports manganese-dependent
    3-prime hydrolysis of both alarmones. Ndk tetramer and GDP kinase capacity are
    distinguished from unestablished unique control of alarmone pools. Original GppA
    paper supports pppGpp phosphate release, conditional native apparent dimer mass
    and partial peptide identity; polyphosphate salt effects are not transferred.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:PPGPPMET-PWY
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All 41 baseline edges are accounted for, with eight precedence links refined
    to material handoffs. Added six memberships, four protein examples, two native
    assembly relations and scoped catalytic/cofactor support yield 60 edges. Ndk 4-copy
    and GppA 2-copy coefficients and four native protein mappings are verified. Tentative
    SpoT GTP synthesis and weaker GDP-synthesis attribution are not promoted to new
    direct experimental edges.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Four exact E. coli K12 reference proteins, RelA, SpoT, Ndk and GppA, have
      native MG1655 unification support. This does not make Bacteria-wide pathway
      scope an assertion that every bacterium has these proteins. GppA CA10 native
      purification, partial peptide matches and apparent masses differ from exact
      full reference sequence evidence; other selected primary preparations remain
      abstract-only.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Six directed net equations and 27 material roles independently balance
      against Rhea 142/ChEBI 255. Eight exact material handoffs describe a cycle without
      implying channeling, obligatory temporal order or unique flux control. GDP pyrophosphokinase
      EC 2.7.6.5 is supported by the native reaction, because its Rhea master lacks
      an EC assertion.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 41 baseline edges are accounted for, with eight precedence links refined
      to material handoffs. Added six memberships, four protein examples, two native
      assembly relations and scoped catalytic/cofactor support yield 60 edges. Ndk
      4-copy and GppA 2-copy coefficients and four native protein mappings are verified.
      Tentative SpoT GTP synthesis and weaker GDP-synthesis attribution are not promoted
      to new direct experimental edges.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Primary full texts, inspected figures/scans, abstracts, original database
      assertions and inferred annotations retain their distinct scopes.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PPGPPMET-PWY
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: RelA, SpoT and Ndk exact assay strains and full constructs are unresolved
    from indexed abstracts. GppA five partial peptides do not prove exact 494-residue
    correspondence, and different purification-dependent masses do not fix an all-condition
    oligomer population. Mg/Mn and alternative NH4/K support does not measure intracellular
    occupancy or flux. No independent review or complete cell-wide alarmone model
    is claimed.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:PPGPPMET-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PPGPPMET-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- RelA, SpoT and Ndk exact assay strains and full constructs are unresolved from indexed
  abstracts. GppA five partial peptides do not prove exact 494-residue correspondence,
  and different purification-dependent masses do not fix an all-condition oligomer
  population. Mg/Mn and alternative NH4/K support does not measure intracellular occupancy
  or flux. No independent review or complete cell-wide alarmone model is claimed.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. All95 original
  edges are retained or explicitly refined, producing126 scoped edges. Twelve net
  equations and57material roles independently balance; thirteen handoffs and six assembly
  coefficients have exact source support. Twelve native protein unifications distinguish
  MG1655 source records, K12 reference proteins and historical assay strains. RelA
  synthesis, SpoT hydrolysis, Ndk capacity and GppA substrate-specific chemistry remain
  separate. CPS subunit co-dependence, conditional assemblies, PyrI regulation and
  quinone-parent cross-reference scope are explicit. Primary full texts, selected
  figure pixels, abstracts and reviewed annotations retain their evidence tiers.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
