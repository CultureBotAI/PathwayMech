# Scientific self-review of E. coli UMP biosynthesis I

- Review: 20261211T231007Z-ump-bacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T22:14:25Z
- Finished UTC: 2026-12-11T23:10:07Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

66 evidence-scoped edges retain exact source chemistry and qualify catalysis, inhibition and assembly by experimental preparation; source-access and physiological limits remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base ed50f21627c14c52154f94fa8ee0f3aa479ba498.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-5686 | data/pathways/ump-biosynthesis-i.yaml | maintained | UMP biosynthesis I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY-5686 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-5686 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-5686 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-5686 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY-5686 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY-5686 | ========== 8251 passed, 3 skipped, 12 warnings in 3320.47s (0:55:20) =========== |
| just lint | passed | True | MetaCyc:PWY-5686 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY-5686 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY-5686 | Seven original mapping pairs retained with refreshed locators and five verified mappings added; unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch48/kgx | passed | True | MetaCyc:PWY-5686 | All 66 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY-5686 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:PWY-5686.

Eight exact K12 reference proteins have native MG1655 unifications. Original 1971 CPS assays use E. coli B, not a matching K12 construct. CarA/CarB pairing, native 2:2 assembly annotation and ornithine-containing 4:4 crystals are distinguished. PyrB catalytic trimers and PyrI regulatory context retain C6R6 holoenzyme scope without asserting active isolated monomers.

### Balanced chemistry and material handoffs

graph: supported. Targets: MetaCyc:PWY-5686.

Six directed net equations and 30 material roles independently balance, including two ATP, ADP and proton coefficients for CPS. Five chemical handoffs connect the net steps. The native dihydroorotate reaction has quinone/quinol materials while its Rhea cross-reference 18074 denotes a generic acceptor parent; the retained 30188 is its supported quinone-specific child. No particular physiological quinone or elementary half-reaction is invented.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: MetaCyc:PWY-5686.

Full original CPS reconstitution, ATCase structure and CPS 1997 structural text support complementary subunit roles and conditional assemblies; selected original figures retain their recorded reading scope. PyrC zinc occupancy differs between crystal binuclear centers and earlier tightly-bound metal measurement. PyrD monomer/dimer observations remain preparation-dependent. PyrE/PyrF native dimers and abstract-level structural support justify scoped catalytic assemblies. PyrI regulates and associates with Zn without catalyzing the reaction.

### Source and graph coverage

completeness: supported. Targets: MetaCyc:PWY-5686.

All 54 baseline edges are accounted for; five order links become handoffs and four protein catalytic links move onto verified native assemblies. Six memberships, four subunit coefficients and two PyrI relations yield 66 edges. Seven original protein mappings are refreshed from exact native unifications, an eighth is added, and 13 unsupported assay-taxonomy fields are removed. Reference identities and all 57 pairwise material roles are checked separately from assay scope.

### Remaining source and physiological limits

evidence: unknown. Targets: MetaCyc:PWY-5686.

CPS 1971 source strain differs from reference entries; 1997 purification is cited without full construct details. Most PyrC/PyrD/PyrE/PyrF primary sources remain abstract-only. PyrC hydrolysis cooperativity is not a biosynthetic measurement; four-ion CPS annotation is not equated with three Mn plus one unidentified metal in the 1997 model. Native ion occupancy, particular quinone species, complete transcriptional regulation and physiological flux remain unresolved.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-5686.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:PWY-5686; RHEA:18633; RHEA:18634; RHEA:20013; RHEA:20014; RHEA:24296; RHEA:24298; RHEA:30187; RHEA:30188; RHEA:10380; RHEA:10382; RHEA:11596; RHEA:11597; UniProtKB:P00968; UniProtKB:P05020; UniProtKB:P08244; UniProtKB:P0A6F1; UniProtKB:P0A786; UniProtKB:P0A7E1; UniProtKB:P0A7E3; MetaCyc:CARBPSYN-LARGE; MetaCyc:CARBPSYN-SMALL; MetaCyc:ASPCARBCAT-MONOMER; MetaCyc:DIHYDROOROT-MONOMER; MetaCyc:DIHYDROOROTOX-MONOMER; MetaCyc:OROPRIBTRANS-MONOMER; MetaCyc:OROTPDECARB-MONOMER; UniProtKB:P0A7F3; MetaCyc:ASPCARBREG-MONOMER; PMID:4944634; PMID:9174345; PMID:10428826; PMID:6377306; PMID:11401542; PMID:15826651; PMID:6142052; PMID:10074342; PMID:12220493; PMID:8620002; PMID:10757968; MetaCyc:ASPCARBCAT-TRIMER; MetaCyc:DIHYDROOROT-CPLX; MetaCyc:OROPRIBTRANS-CPLX; MetaCyc:OROTPDECARB-CPLX; MetaCyc:DIHYDROOROTATE-DEHYDROGENASE-RXN; MetaCyc:ASPCARBREG-DIMER; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Six directed net equations and 30 material roles independently balance, including two ATP, ADP and proton coefficients for CPS. Five chemical handoffs connect the net steps. The native dihydroorotate reaction has quinone/quinol materials while its Rhea cross-reference 18074 denotes a generic acceptor parent; the retained 30188 is its supported quinone-specific child. No particular physiological quinone or elementary half-reaction is invented. |
| identity | MetaCyc:PWY-5686; RHEA:18633; RHEA:18634; RHEA:20013; RHEA:20014; RHEA:24296; RHEA:24298; RHEA:30187; RHEA:30188; RHEA:10380; RHEA:10382; RHEA:11596; RHEA:11597; UniProtKB:P00968; UniProtKB:P05020; UniProtKB:P08244; UniProtKB:P0A6F1; UniProtKB:P0A786; UniProtKB:P0A7E1; UniProtKB:P0A7E3; MetaCyc:CARBPSYN-LARGE; MetaCyc:CARBPSYN-SMALL; MetaCyc:ASPCARBCAT-MONOMER; MetaCyc:DIHYDROOROT-MONOMER; MetaCyc:DIHYDROOROTOX-MONOMER; MetaCyc:OROPRIBTRANS-MONOMER; MetaCyc:OROTPDECARB-MONOMER; UniProtKB:P0A7F3; MetaCyc:ASPCARBREG-MONOMER; PMID:4944634; PMID:9174345; PMID:10428826; PMID:6377306; PMID:11401542; PMID:15826651; PMID:6142052; PMID:10074342; PMID:12220493; PMID:8620002; PMID:10757968; MetaCyc:ASPCARBCAT-TRIMER; MetaCyc:DIHYDROOROT-CPLX; MetaCyc:OROPRIBTRANS-CPLX; MetaCyc:OROTPDECARB-CPLX; MetaCyc:DIHYDROOROTATE-DEHYDROGENASE-RXN; MetaCyc:ASPCARBREG-DIMER; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Eight exact K12 reference proteins have native MG1655 unifications. Original 1971 CPS assays use E. coli B, not a matching K12 construct. CarA/CarB pairing, native 2:2 assembly annotation and ornithine-containing 4:4 crystals are distinguished. PyrB catalytic trimers and PyrI regulatory context retain C6R6 holoenzyme scope without asserting active isolated monomers. |
| primary | MetaCyc:PWY-5686; RHEA:18633; RHEA:18634; RHEA:20013; RHEA:20014; RHEA:24296; RHEA:24298; RHEA:30187; RHEA:30188; RHEA:10380; RHEA:10382; RHEA:11596; RHEA:11597; UniProtKB:P00968; UniProtKB:P05020; UniProtKB:P08244; UniProtKB:P0A6F1; UniProtKB:P0A786; UniProtKB:P0A7E1; UniProtKB:P0A7E3; MetaCyc:CARBPSYN-LARGE; MetaCyc:CARBPSYN-SMALL; MetaCyc:ASPCARBCAT-MONOMER; MetaCyc:DIHYDROOROT-MONOMER; MetaCyc:DIHYDROOROTOX-MONOMER; MetaCyc:OROPRIBTRANS-MONOMER; MetaCyc:OROTPDECARB-MONOMER; UniProtKB:P0A7F3; MetaCyc:ASPCARBREG-MONOMER; PMID:4944634; PMID:9174345; PMID:10428826; PMID:6377306; PMID:11401542; PMID:15826651; PMID:6142052; PMID:10074342; PMID:12220493; PMID:8620002; PMID:10757968; MetaCyc:ASPCARBCAT-TRIMER; MetaCyc:DIHYDROOROT-CPLX; MetaCyc:OROPRIBTRANS-CPLX; MetaCyc:OROTPDECARB-CPLX; MetaCyc:DIHYDROOROTATE-DEHYDROGENASE-RXN; MetaCyc:ASPCARBREG-DIMER; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Full original CPS reconstitution, ATCase structure and CPS 1997 structural text support complementary subunit roles and conditional assemblies; selected original figures retain their recorded reading scope. PyrC zinc occupancy differs between crystal binuclear centers and earlier tightly-bound metal measurement. PyrD monomer/dimer observations remain preparation-dependent. PyrE/PyrF native dimers and abstract-level structural support justify scoped catalytic assemblies. PyrI regulates and associates with Zn without catalyzing the reaction. |
| boundaries | MetaCyc:PWY-5686; RHEA:18633; RHEA:18634; RHEA:20013; RHEA:20014; RHEA:24296; RHEA:24298; RHEA:30187; RHEA:30188; RHEA:10380; RHEA:10382; RHEA:11596; RHEA:11597; UniProtKB:P00968; UniProtKB:P05020; UniProtKB:P08244; UniProtKB:P0A6F1; UniProtKB:P0A786; UniProtKB:P0A7E1; UniProtKB:P0A7E3; MetaCyc:CARBPSYN-LARGE; MetaCyc:CARBPSYN-SMALL; MetaCyc:ASPCARBCAT-MONOMER; MetaCyc:DIHYDROOROT-MONOMER; MetaCyc:DIHYDROOROTOX-MONOMER; MetaCyc:OROPRIBTRANS-MONOMER; MetaCyc:OROTPDECARB-MONOMER; UniProtKB:P0A7F3; MetaCyc:ASPCARBREG-MONOMER; PMID:4944634; PMID:9174345; PMID:10428826; PMID:6377306; PMID:11401542; PMID:15826651; PMID:6142052; PMID:10074342; PMID:12220493; PMID:8620002; PMID:10757968; MetaCyc:ASPCARBCAT-TRIMER; MetaCyc:DIHYDROOROT-CPLX; MetaCyc:OROPRIBTRANS-CPLX; MetaCyc:OROTPDECARB-CPLX; MetaCyc:DIHYDROOROTATE-DEHYDROGENASE-RXN; MetaCyc:ASPCARBREG-DIMER; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | CPS 1971 source strain differs from reference entries; 1997 purification is cited without full construct details. Most PyrC/PyrD/PyrE/PyrF primary sources remain abstract-only. PyrC hydrolysis cooperativity is not a biosynthetic measurement; four-ion CPS annotation is not equated with three Mn plus one unidentified metal in the 1997 model. Native ion occupancy, particular quinone species, complete transcriptional regulation and physiological flux remain unresolved. |
| projection | data/pathways/ump-biosynthesis-i.yaml; pages/records/MetaCyc_PWY-5686.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 66 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/ump-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- CPS 1971 source strain differs from reference entries; 1997 purification is cited without full construct details. Most PyrC/PyrD/PyrE/PyrF primary sources remain abstract-only. PyrC hydrolysis cooperativity is not a biosynthetic measurement; four-ion CPS annotation is not equated with three Mn plus one unidentified metal in the 1997 model. Native ion occupancy, particular quinone species, complete transcriptional regulation and physiological flux remain unresolved.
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
review_id: 20261211T231007Z-ump-bacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of E. coli UMP biosynthesis I
started_at: '2026-12-11T22:14:25Z'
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
summary: 66 evidence-scoped edges retain exact source chemistry and qualify catalysis,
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
  - path: data/pathways/ump-biosynthesis-i.yaml
    sha256: a98268890b6b6d306f86b85ac08d2bcf4f3494ca87e636f12a87b2de84c58e03
    role: target
  - path: research/causal_graphs/2026-12-10/forty-eighth-batch-authority-additions.json
    sha256: 365bb76eaf3493b816607e24e56d528b64f1186288240902e94e0d14ba0e5294
    role: context
  - path: research/causal_graphs/2026-12-10/ump-bacteria-sources.json
    sha256: c1cf63aeaa9aa76122690f7b54872cfc9a067a79e1889e1a900e670e69e57cd3
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY-5686
  path: data/pathways/ump-biosynthesis-i.yaml
  label: UMP biosynthesis I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ump-biosynthesis-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-5686
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5686
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5686
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5686
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5686
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5686
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 3320.47s (0:55:20) ===========
  target_ids:
  - MetaCyc:PWY-5686
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY-5686
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY-5686
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Seven original mapping pairs retained with refreshed locators and five
    verified mappings added; unrelated parsed export rows preserved.
  target_ids:
  - MetaCyc:PWY-5686
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch48/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch48/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 66 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY-5686
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-5686
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:PWY-5686; RHEA:18633; RHEA:18634; RHEA:20013; RHEA:20014; RHEA:24296;
    RHEA:24298; RHEA:30187; RHEA:30188; RHEA:10380; RHEA:10382; RHEA:11596; RHEA:11597;
    UniProtKB:P00968; UniProtKB:P05020; UniProtKB:P08244; UniProtKB:P0A6F1; UniProtKB:P0A786;
    UniProtKB:P0A7E1; UniProtKB:P0A7E3; MetaCyc:CARBPSYN-LARGE; MetaCyc:CARBPSYN-SMALL;
    MetaCyc:ASPCARBCAT-MONOMER; MetaCyc:DIHYDROOROT-MONOMER; MetaCyc:DIHYDROOROTOX-MONOMER;
    MetaCyc:OROPRIBTRANS-MONOMER; MetaCyc:OROTPDECARB-MONOMER; UniProtKB:P0A7F3; MetaCyc:ASPCARBREG-MONOMER;
    PMID:4944634; PMID:9174345; PMID:10428826; PMID:6377306; PMID:11401542; PMID:15826651;
    PMID:6142052; PMID:10074342; PMID:12220493; PMID:8620002; PMID:10757968; MetaCyc:ASPCARBCAT-TRIMER;
    MetaCyc:DIHYDROOROT-CPLX; MetaCyc:OROPRIBTRANS-CPLX; MetaCyc:OROTPDECARB-CPLX;
    MetaCyc:DIHYDROOROTATE-DEHYDROGENASE-RXN; MetaCyc:ASPCARBREG-DIMER
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Six directed net equations and 30 material roles independently balance,
    including two ATP, ADP and proton coefficients for CPS. Five chemical handoffs
    connect the net steps. The native dihydroorotate reaction has quinone/quinol materials
    while its Rhea cross-reference 18074 denotes a generic acceptor parent; the retained
    30188 is its supported quinone-specific child. No particular physiological quinone
    or elementary half-reaction is invented.
  accessed_at: '2026-12-11T23:10:07Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc:PWY-5686; RHEA:18633; RHEA:18634; RHEA:20013; RHEA:20014; RHEA:24296;
    RHEA:24298; RHEA:30187; RHEA:30188; RHEA:10380; RHEA:10382; RHEA:11596; RHEA:11597;
    UniProtKB:P00968; UniProtKB:P05020; UniProtKB:P08244; UniProtKB:P0A6F1; UniProtKB:P0A786;
    UniProtKB:P0A7E1; UniProtKB:P0A7E3; MetaCyc:CARBPSYN-LARGE; MetaCyc:CARBPSYN-SMALL;
    MetaCyc:ASPCARBCAT-MONOMER; MetaCyc:DIHYDROOROT-MONOMER; MetaCyc:DIHYDROOROTOX-MONOMER;
    MetaCyc:OROPRIBTRANS-MONOMER; MetaCyc:OROTPDECARB-MONOMER; UniProtKB:P0A7F3; MetaCyc:ASPCARBREG-MONOMER;
    PMID:4944634; PMID:9174345; PMID:10428826; PMID:6377306; PMID:11401542; PMID:15826651;
    PMID:6142052; PMID:10074342; PMID:12220493; PMID:8620002; PMID:10757968; MetaCyc:ASPCARBCAT-TRIMER;
    MetaCyc:DIHYDROOROT-CPLX; MetaCyc:OROPRIBTRANS-CPLX; MetaCyc:OROTPDECARB-CPLX;
    MetaCyc:DIHYDROOROTATE-DEHYDROGENASE-RXN; MetaCyc:ASPCARBREG-DIMER
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Eight exact K12 reference proteins have native MG1655 unifications. Original
    1971 CPS assays use E. coli B, not a matching K12 construct. CarA/CarB pairing,
    native 2:2 assembly annotation and ornithine-containing 4:4 crystals are distinguished.
    PyrB catalytic trimers and PyrI regulatory context retain C6R6 holoenzyme scope
    without asserting active isolated monomers.
  accessed_at: '2026-12-11T23:10:07Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: MetaCyc:PWY-5686; RHEA:18633; RHEA:18634; RHEA:20013; RHEA:20014; RHEA:24296;
    RHEA:24298; RHEA:30187; RHEA:30188; RHEA:10380; RHEA:10382; RHEA:11596; RHEA:11597;
    UniProtKB:P00968; UniProtKB:P05020; UniProtKB:P08244; UniProtKB:P0A6F1; UniProtKB:P0A786;
    UniProtKB:P0A7E1; UniProtKB:P0A7E3; MetaCyc:CARBPSYN-LARGE; MetaCyc:CARBPSYN-SMALL;
    MetaCyc:ASPCARBCAT-MONOMER; MetaCyc:DIHYDROOROT-MONOMER; MetaCyc:DIHYDROOROTOX-MONOMER;
    MetaCyc:OROPRIBTRANS-MONOMER; MetaCyc:OROTPDECARB-MONOMER; UniProtKB:P0A7F3; MetaCyc:ASPCARBREG-MONOMER;
    PMID:4944634; PMID:9174345; PMID:10428826; PMID:6377306; PMID:11401542; PMID:15826651;
    PMID:6142052; PMID:10074342; PMID:12220493; PMID:8620002; PMID:10757968; MetaCyc:ASPCARBCAT-TRIMER;
    MetaCyc:DIHYDROOROT-CPLX; MetaCyc:OROPRIBTRANS-CPLX; MetaCyc:OROTPDECARB-CPLX;
    MetaCyc:DIHYDROOROTATE-DEHYDROGENASE-RXN; MetaCyc:ASPCARBREG-DIMER
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Full original CPS reconstitution, ATCase structure and CPS 1997 structural
    text support complementary subunit roles and conditional assemblies; selected
    original figures retain their recorded reading scope. PyrC zinc occupancy differs
    between crystal binuclear centers and earlier tightly-bound metal measurement.
    PyrD monomer/dimer observations remain preparation-dependent. PyrE/PyrF native
    dimers and abstract-level structural support justify scoped catalytic assemblies.
    PyrI regulates and associates with Zn without catalyzing the reaction.
  accessed_at: '2026-12-11T23:10:07Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: MetaCyc:PWY-5686; RHEA:18633; RHEA:18634; RHEA:20013; RHEA:20014; RHEA:24296;
    RHEA:24298; RHEA:30187; RHEA:30188; RHEA:10380; RHEA:10382; RHEA:11596; RHEA:11597;
    UniProtKB:P00968; UniProtKB:P05020; UniProtKB:P08244; UniProtKB:P0A6F1; UniProtKB:P0A786;
    UniProtKB:P0A7E1; UniProtKB:P0A7E3; MetaCyc:CARBPSYN-LARGE; MetaCyc:CARBPSYN-SMALL;
    MetaCyc:ASPCARBCAT-MONOMER; MetaCyc:DIHYDROOROT-MONOMER; MetaCyc:DIHYDROOROTOX-MONOMER;
    MetaCyc:OROPRIBTRANS-MONOMER; MetaCyc:OROTPDECARB-MONOMER; UniProtKB:P0A7F3; MetaCyc:ASPCARBREG-MONOMER;
    PMID:4944634; PMID:9174345; PMID:10428826; PMID:6377306; PMID:11401542; PMID:15826651;
    PMID:6142052; PMID:10074342; PMID:12220493; PMID:8620002; PMID:10757968; MetaCyc:ASPCARBCAT-TRIMER;
    MetaCyc:DIHYDROOROT-CPLX; MetaCyc:OROPRIBTRANS-CPLX; MetaCyc:OROTPDECARB-CPLX;
    MetaCyc:DIHYDROOROTATE-DEHYDROGENASE-RXN; MetaCyc:ASPCARBREG-DIMER
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: CPS 1971 source strain differs from reference entries; 1997 purification
    is cited without full construct details. Most PyrC/PyrD/PyrE/PyrF primary sources
    remain abstract-only. PyrC hydrolysis cooperativity is not a biosynthetic measurement;
    four-ion CPS annotation is not equated with three Mn plus one unidentified metal
    in the 1997 model. Native ion occupancy, particular quinone species, complete
    transcriptional regulation and physiological flux remain unresolved.
  accessed_at: '2026-12-11T23:10:07Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/ump-biosynthesis-i.yaml; pages/records/MetaCyc_PWY-5686.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T23:10:07Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 66 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/ump-bacteria-sources.json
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
  summary: Eight exact K12 reference proteins have native MG1655 unifications. Original
    1971 CPS assays use E. coli B, not a matching K12 construct. CarA/CarB pairing,
    native 2:2 assembly annotation and ornithine-containing 4:4 crystals are distinguished.
    PyrB catalytic trimers and PyrI regulatory context retain C6R6 holoenzyme scope
    without asserting active isolated monomers.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:PWY-5686
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Six directed net equations and 30 material roles independently balance,
    including two ATP, ADP and proton coefficients for CPS. Five chemical handoffs
    connect the net steps. The native dihydroorotate reaction has quinone/quinol materials
    while its Rhea cross-reference 18074 denotes a generic acceptor parent; the retained
    30188 is its supported quinone-specific child. No particular physiological quinone
    or elementary half-reaction is invented.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:PWY-5686
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: Full original CPS reconstitution, ATCase structure and CPS 1997 structural
    text support complementary subunit roles and conditional assemblies; selected
    original figures retain their recorded reading scope. PyrC zinc occupancy differs
    between crystal binuclear centers and earlier tightly-bound metal measurement.
    PyrD monomer/dimer observations remain preparation-dependent. PyrE/PyrF native
    dimers and abstract-level structural support justify scoped catalytic assemblies.
    PyrI regulates and associates with Zn without catalyzing the reaction.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:PWY-5686
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All 54 baseline edges are accounted for; five order links become handoffs
    and four protein catalytic links move onto verified native assemblies. Six memberships,
    four subunit coefficients and two PyrI relations yield 66 edges. Seven original
    protein mappings are refreshed from exact native unifications, an eighth is added,
    and 13 unsupported assay-taxonomy fields are removed. Reference identities and
    all 57 pairwise material roles are checked separately from assay scope.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Eight exact K12 reference proteins have native MG1655 unifications. Original
      1971 CPS assays use E. coli B, not a matching K12 construct. CarA/CarB pairing,
      native 2:2 assembly annotation and ornithine-containing 4:4 crystals are distinguished.
      PyrB catalytic trimers and PyrI regulatory context retain C6R6 holoenzyme scope
      without asserting active isolated monomers.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Six directed net equations and 30 material roles independently balance,
      including two ATP, ADP and proton coefficients for CPS. Five chemical handoffs
      connect the net steps. The native dihydroorotate reaction has quinone/quinol
      materials while its Rhea cross-reference 18074 denotes a generic acceptor parent;
      the retained 30188 is its supported quinone-specific child. No particular physiological
      quinone or elementary half-reaction is invented.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 54 baseline edges are accounted for; five order links become handoffs
      and four protein catalytic links move onto verified native assemblies. Six memberships,
      four subunit coefficients and two PyrI relations yield 66 edges. Seven original
      protein mappings are refreshed from exact native unifications, an eighth is
      added, and 13 unsupported assay-taxonomy fields are removed. Reference identities
      and all 57 pairwise material roles are checked separately from assay scope.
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
  - MetaCyc:PWY-5686
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: CPS 1971 source strain differs from reference entries; 1997 purification
    is cited without full construct details. Most PyrC/PyrD/PyrE/PyrF primary sources
    remain abstract-only. PyrC hydrolysis cooperativity is not a biosynthetic measurement;
    four-ion CPS annotation is not equated with three Mn plus one unidentified metal
    in the 1997 model. Native ion occupancy, particular quinone species, complete
    transcriptional regulation and physiological flux remain unresolved.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:PWY-5686
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY-5686
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- CPS 1971 source strain differs from reference entries; 1997 purification is cited
  without full construct details. Most PyrC/PyrD/PyrE/PyrF primary sources remain
  abstract-only. PyrC hydrolysis cooperativity is not a biosynthetic measurement;
  four-ion CPS annotation is not equated with three Mn plus one unidentified metal
  in the 1997 model. Native ion occupancy, particular quinone species, complete transcriptional
  regulation and physiological flux remain unresolved.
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
