# Scientific self-review of E. coli ornithine biosynthesis

- Review: 20261212T030825Z-ornithine-biosynthesis-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T02:14:58Z
- Finished UTC: 2026-12-12T03:08:25Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

59 evidence-scoped edges retain exact source chemistry and qualify catalysis, inhibition and assembly by experimental preparation; source-access and physiological limits remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 62ebe82d5944b1aafdb6098687657caaba3593be.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:GLUTORN-PWY | data/pathways/l-ornithine-biosynthesis-i.yaml | maintained | L-ornithine biosynthesis I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:GLUTORN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:GLUTORN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:GLUTORN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:GLUTORN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:GLUTORN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:GLUTORN-PWY | ========== 8251 passed, 3 skipped, 12 warnings in 2897.29s (0:48:17) =========== |
| just lint | passed | True | MetaCyc:GLUTORN-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:GLUTORN-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:GLUTORN-PWY | Sixteen original mapping pairs retained with refreshed native locators. All unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch53/kgx | passed | True | MetaCyc:GLUTORN-PWY | All 59 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:GLUTORN-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:GLUTORN-PWY.

Five native enzyme identities retain exact E. coli K-12 mappings. Native ArgA hexamer is condition-dependent; ArgB dimer and ArgE dimer have separately scoped experimental support. ArgC historical E. coli W experiments do not establish a K-12 construct or oligomer. ArgD assembly is unresolved; the misleading historical SerC-associated citation is not used as an ArgD assembly measurement.

### Balanced chemistry and material handoffs

graph: supported. Targets: MetaCyc:GLUTORN-PWY.

Five native reactions and 23 formal material roles independently balance against Rhea142 and ChEBI255. Four exact intermediate handoffs and five native memberships preserve the glutamate-to-ornithine route. Native reaction ordering is cited separately from exact Rhea identity. ArgB magnesium is a source cofactor, separate from consumed ATP; no microscopic ion occupancy is inferred.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: MetaCyc:GLUTORN-PWY.

Complete original 2014 aminotransferase redundancy, 2019 ArgA feedback, 1992 ArgE purification and 2012 ArgE EXAFS papers were inspected with their main figures and tables. ArgA H15Y genomic MG1655 and purified BL21 preparations remain separate. ArgD, AstC, GabT and PuuE reverse assays are distinct from W3110 genetic rescue and native forward flux. ArgE zinc/cobalt loading and temperature-specific EXAFS are distinct from intracellular occupancy.

### Source and graph coverage

completeness: supported. Targets: MetaCyc:GLUTORN-PWY.

All47 baseline edges have explicit dispositions, producing59 scoped edges. Five native memberships, four exact handoffs, three source-defined assembly memberships and three alternative aminotransferase activities are supported. Five original protein mappings remain exact. Complete native core, regulator and chemical projections were inspected selectively; unsubstantiated additional regulation and ambiguous complexes were not introduced.

### Remaining source and physiological limits

evidence: unknown. Targets: MetaCyc:GLUTORN-PWY.

ArgA assay pH and temperature are unreported. Full ArgB/ArgC and glutathione-activation Methods remain unavailable. PuuE rescue depends on derepression or suppressor context. ArgE glutathione cofactor retains HAMAP inference; an assay additive without omission/rescue does not establish necessity. The primary ArgE Km is1.56mM versus a reviewed1.56uM entry; the discrepancy is retained. Native ArgD assembly, universal metal occupancy, exact historical preparations and complete cellular flux remain unresolved.

### Native and generated agreement

representation: supported. Targets: MetaCyc:GLUTORN-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:GLUTORN-PWY; RHEA:24292; RHEA:24293; RHEA:14629; RHEA:14630; RHEA:21588; RHEA:21590; RHEA:18049; RHEA:18051; RHEA:15941; RHEA:15942; UniProtKB:P0A6C5; UniProtKB:P0A6C8; UniProtKB:P11446; UniProtKB:P18335; UniProtKB:P23908; MetaCyc:ACETYLORNTRANSAM-RXN; MetaCyc:ACETYLGLUTKIN-RXN; MetaCyc:N-ACETYLTRANSFER-RXN; MetaCyc:N-ACETYLGLUTPREDUCT-RXN; MetaCyc:ACETYLORNDEACET-RXN; PMID:25243376; PMID:30638812; PMID:1551850; PMID:22459917; PMID:10393305; PMID:10074354; PMID:10684608; MetaCyc:N-ACETYLTRANSFER-CPLX; MetaCyc:N-ACETYLTRANSFER-MONOMER; MetaCyc:N-ACETYLTRANSFER-ENZRXN; MetaCyc:REG0-6950; MetaCyc:ACETYLGLUTKIN-CPLX; MetaCyc:ACETYLGLUTKIN-MONOMER; MetaCyc:ACETYLGLUTKIN-ENZRXN; MetaCyc:MG+2; MetaCyc:N-ACETYLGLUTPREDUCT-ENZRXN; MetaCyc:ACETYLORNTRANSAM-ENZRXN; UniProtKB:P77581; UniProtKB:P22256; UniProtKB:P50457; MetaCyc:ACETYLORNDEACET-CPLX; MetaCyc:ACETYLORNDEACET-MONOMER; MetaCyc:ACETYLORNDEACET-ENZRXN; PMID:1628835; MetaCyc:REG0-8090; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Five native reactions and 23 formal material roles independently balance against Rhea142 and ChEBI255. Four exact intermediate handoffs and five native memberships preserve the glutamate-to-ornithine route. Native reaction ordering is cited separately from exact Rhea identity. ArgB magnesium is a source cofactor, separate from consumed ATP; no microscopic ion occupancy is inferred. |
| identity | MetaCyc:GLUTORN-PWY; RHEA:24292; RHEA:24293; RHEA:14629; RHEA:14630; RHEA:21588; RHEA:21590; RHEA:18049; RHEA:18051; RHEA:15941; RHEA:15942; UniProtKB:P0A6C5; UniProtKB:P0A6C8; UniProtKB:P11446; UniProtKB:P18335; UniProtKB:P23908; MetaCyc:ACETYLORNTRANSAM-RXN; MetaCyc:ACETYLGLUTKIN-RXN; MetaCyc:N-ACETYLTRANSFER-RXN; MetaCyc:N-ACETYLGLUTPREDUCT-RXN; MetaCyc:ACETYLORNDEACET-RXN; PMID:25243376; PMID:30638812; PMID:1551850; PMID:22459917; PMID:10393305; PMID:10074354; PMID:10684608; MetaCyc:N-ACETYLTRANSFER-CPLX; MetaCyc:N-ACETYLTRANSFER-MONOMER; MetaCyc:N-ACETYLTRANSFER-ENZRXN; MetaCyc:REG0-6950; MetaCyc:ACETYLGLUTKIN-CPLX; MetaCyc:ACETYLGLUTKIN-MONOMER; MetaCyc:ACETYLGLUTKIN-ENZRXN; MetaCyc:MG+2; MetaCyc:N-ACETYLGLUTPREDUCT-ENZRXN; MetaCyc:ACETYLORNTRANSAM-ENZRXN; UniProtKB:P77581; UniProtKB:P22256; UniProtKB:P50457; MetaCyc:ACETYLORNDEACET-CPLX; MetaCyc:ACETYLORNDEACET-MONOMER; MetaCyc:ACETYLORNDEACET-ENZRXN; PMID:1628835; MetaCyc:REG0-8090; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Five native enzyme identities retain exact E. coli K-12 mappings. Native ArgA hexamer is condition-dependent; ArgB dimer and ArgE dimer have separately scoped experimental support. ArgC historical E. coli W experiments do not establish a K-12 construct or oligomer. ArgD assembly is unresolved; the misleading historical SerC-associated citation is not used as an ArgD assembly measurement. |
| primary | MetaCyc:GLUTORN-PWY; RHEA:24292; RHEA:24293; RHEA:14629; RHEA:14630; RHEA:21588; RHEA:21590; RHEA:18049; RHEA:18051; RHEA:15941; RHEA:15942; UniProtKB:P0A6C5; UniProtKB:P0A6C8; UniProtKB:P11446; UniProtKB:P18335; UniProtKB:P23908; MetaCyc:ACETYLORNTRANSAM-RXN; MetaCyc:ACETYLGLUTKIN-RXN; MetaCyc:N-ACETYLTRANSFER-RXN; MetaCyc:N-ACETYLGLUTPREDUCT-RXN; MetaCyc:ACETYLORNDEACET-RXN; PMID:25243376; PMID:30638812; PMID:1551850; PMID:22459917; PMID:10393305; PMID:10074354; PMID:10684608; MetaCyc:N-ACETYLTRANSFER-CPLX; MetaCyc:N-ACETYLTRANSFER-MONOMER; MetaCyc:N-ACETYLTRANSFER-ENZRXN; MetaCyc:REG0-6950; MetaCyc:ACETYLGLUTKIN-CPLX; MetaCyc:ACETYLGLUTKIN-MONOMER; MetaCyc:ACETYLGLUTKIN-ENZRXN; MetaCyc:MG+2; MetaCyc:N-ACETYLGLUTPREDUCT-ENZRXN; MetaCyc:ACETYLORNTRANSAM-ENZRXN; UniProtKB:P77581; UniProtKB:P22256; UniProtKB:P50457; MetaCyc:ACETYLORNDEACET-CPLX; MetaCyc:ACETYLORNDEACET-MONOMER; MetaCyc:ACETYLORNDEACET-ENZRXN; PMID:1628835; MetaCyc:REG0-8090; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Complete original 2014 aminotransferase redundancy, 2019 ArgA feedback, 1992 ArgE purification and 2012 ArgE EXAFS papers were inspected with their main figures and tables. ArgA H15Y genomic MG1655 and purified BL21 preparations remain separate. ArgD, AstC, GabT and PuuE reverse assays are distinct from W3110 genetic rescue and native forward flux. ArgE zinc/cobalt loading and temperature-specific EXAFS are distinct from intracellular occupancy. |
| boundaries | MetaCyc:GLUTORN-PWY; RHEA:24292; RHEA:24293; RHEA:14629; RHEA:14630; RHEA:21588; RHEA:21590; RHEA:18049; RHEA:18051; RHEA:15941; RHEA:15942; UniProtKB:P0A6C5; UniProtKB:P0A6C8; UniProtKB:P11446; UniProtKB:P18335; UniProtKB:P23908; MetaCyc:ACETYLORNTRANSAM-RXN; MetaCyc:ACETYLGLUTKIN-RXN; MetaCyc:N-ACETYLTRANSFER-RXN; MetaCyc:N-ACETYLGLUTPREDUCT-RXN; MetaCyc:ACETYLORNDEACET-RXN; PMID:25243376; PMID:30638812; PMID:1551850; PMID:22459917; PMID:10393305; PMID:10074354; PMID:10684608; MetaCyc:N-ACETYLTRANSFER-CPLX; MetaCyc:N-ACETYLTRANSFER-MONOMER; MetaCyc:N-ACETYLTRANSFER-ENZRXN; MetaCyc:REG0-6950; MetaCyc:ACETYLGLUTKIN-CPLX; MetaCyc:ACETYLGLUTKIN-MONOMER; MetaCyc:ACETYLGLUTKIN-ENZRXN; MetaCyc:MG+2; MetaCyc:N-ACETYLGLUTPREDUCT-ENZRXN; MetaCyc:ACETYLORNTRANSAM-ENZRXN; UniProtKB:P77581; UniProtKB:P22256; UniProtKB:P50457; MetaCyc:ACETYLORNDEACET-CPLX; MetaCyc:ACETYLORNDEACET-MONOMER; MetaCyc:ACETYLORNDEACET-ENZRXN; PMID:1628835; MetaCyc:REG0-8090; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | ArgA assay pH and temperature are unreported. Full ArgB/ArgC and glutathione-activation Methods remain unavailable. PuuE rescue depends on derepression or suppressor context. ArgE glutathione cofactor retains HAMAP inference; an assay additive without omission/rescue does not establish necessity. The primary ArgE Km is1.56mM versus a reviewed1.56uM entry; the discrepancy is retained. Native ArgD assembly, universal metal occupancy, exact historical preparations and complete cellular flux remain unresolved. |
| projection | data/pathways/l-ornithine-biosynthesis-i.yaml; pages/records/MetaCyc_GLUTORN-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 59 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/ornithine-biosynthesis-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- ArgA assay pH and temperature are unreported. Full ArgB/ArgC and glutathione-activation Methods remain unavailable. PuuE rescue depends on derepression or suppressor context. ArgE glutathione cofactor retains HAMAP inference; an assay additive without omission/rescue does not establish necessity. The primary ArgE Km is1.56mM versus a reviewed1.56uM entry; the discrepancy is retained. Native ArgD assembly, universal metal occupancy, exact historical preparations and complete cellular flux remain unresolved.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. All137 baseline edges have explicit dispositions, producing169 scoped edges. Fifteen donor-specific equations across fourteen native steps and69 material roles independently balance; fourteen handoffs, eleven assembly coefficients and fifteen native memberships are supported. Original primary evidence, abstract-only statements and reviewed-source inferences remain separate. Native assembly conflicts, DapB donor alternatives and source-specific experimental constructs are explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T030825Z-ornithine-biosynthesis-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of E. coli ornithine biosynthesis
started_at: '2026-12-12T02:14:58Z'
finished_at: '2026-12-12T03:08:25Z'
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
summary: 59 evidence-scoped edges retain exact source chemistry and qualify catalysis,
  inhibition and assembly by experimental preparation; source-access and physiological
  limits remain explicit.
source:
  git_revision: 62ebe82d5944b1aafdb6098687657caaba3593be
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: f26c2f7bc2e258a64b2b6f84c5b4993e941ce029853649de7bb52298ba9966c6
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 660ae82fc62445fb6cca93a861913b13f03294617146da36b6ed7c41bc718182
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: c39a98e5e9f758db217c64b34ba6ba25f21366616f3e3c352f1142be0ab72967
    role: context
  - path: data/pathways/l-ornithine-biosynthesis-i.yaml
    sha256: ff8b5a59fd7d43485bf7bb2918387096604003058b48cab257c349107e84436c
    role: target
  - path: research/causal_graphs/2026-12-10/fifty-third-batch-authority-additions.json
    sha256: 7232b0b5de590d64f7b7b365ae39cc8e784121435f927da1463614a8d6a94518
    role: context
  - path: research/causal_graphs/2026-12-10/ornithine-biosynthesis-sources.json
    sha256: abb8daf141a2abb9947bb10e58c7755bcfaf40f6551895bf0b7289fea4d38f48
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:GLUTORN-PWY
  path: data/pathways/l-ornithine-biosynthesis-i.yaml
  label: L-ornithine biosynthesis I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-ornithine-biosynthesis-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:GLUTORN-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:GLUTORN-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:GLUTORN-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:GLUTORN-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:GLUTORN-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:GLUTORN-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2897.29s (0:48:17) ===========
  target_ids:
  - MetaCyc:GLUTORN-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:GLUTORN-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:GLUTORN-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Sixteen original mapping pairs retained with refreshed native locators.
    All unrelated parsed export rows preserved.
  target_ids:
  - MetaCyc:GLUTORN-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch53/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch53/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 59 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:GLUTORN-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:GLUTORN-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:GLUTORN-PWY; RHEA:24292; RHEA:24293; RHEA:14629; RHEA:14630;
    RHEA:21588; RHEA:21590; RHEA:18049; RHEA:18051; RHEA:15941; RHEA:15942; UniProtKB:P0A6C5;
    UniProtKB:P0A6C8; UniProtKB:P11446; UniProtKB:P18335; UniProtKB:P23908; MetaCyc:ACETYLORNTRANSAM-RXN;
    MetaCyc:ACETYLGLUTKIN-RXN; MetaCyc:N-ACETYLTRANSFER-RXN; MetaCyc:N-ACETYLGLUTPREDUCT-RXN;
    MetaCyc:ACETYLORNDEACET-RXN; PMID:25243376; PMID:30638812; PMID:1551850; PMID:22459917;
    PMID:10393305; PMID:10074354; PMID:10684608; MetaCyc:N-ACETYLTRANSFER-CPLX; MetaCyc:N-ACETYLTRANSFER-MONOMER;
    MetaCyc:N-ACETYLTRANSFER-ENZRXN; MetaCyc:REG0-6950; MetaCyc:ACETYLGLUTKIN-CPLX;
    MetaCyc:ACETYLGLUTKIN-MONOMER; MetaCyc:ACETYLGLUTKIN-ENZRXN; MetaCyc:MG+2; MetaCyc:N-ACETYLGLUTPREDUCT-ENZRXN;
    MetaCyc:ACETYLORNTRANSAM-ENZRXN; UniProtKB:P77581; UniProtKB:P22256; UniProtKB:P50457;
    MetaCyc:ACETYLORNDEACET-CPLX; MetaCyc:ACETYLORNDEACET-MONOMER; MetaCyc:ACETYLORNDEACET-ENZRXN;
    PMID:1628835; MetaCyc:REG0-8090
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Five native reactions and 23 formal material roles independently balance
    against Rhea142 and ChEBI255. Four exact intermediate handoffs and five native
    memberships preserve the glutamate-to-ornithine route. Native reaction ordering
    is cited separately from exact Rhea identity. ArgB magnesium is a source cofactor,
    separate from consumed ATP; no microscopic ion occupancy is inferred.
  accessed_at: '2026-12-12T03:08:25Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc:GLUTORN-PWY; RHEA:24292; RHEA:24293; RHEA:14629; RHEA:14630;
    RHEA:21588; RHEA:21590; RHEA:18049; RHEA:18051; RHEA:15941; RHEA:15942; UniProtKB:P0A6C5;
    UniProtKB:P0A6C8; UniProtKB:P11446; UniProtKB:P18335; UniProtKB:P23908; MetaCyc:ACETYLORNTRANSAM-RXN;
    MetaCyc:ACETYLGLUTKIN-RXN; MetaCyc:N-ACETYLTRANSFER-RXN; MetaCyc:N-ACETYLGLUTPREDUCT-RXN;
    MetaCyc:ACETYLORNDEACET-RXN; PMID:25243376; PMID:30638812; PMID:1551850; PMID:22459917;
    PMID:10393305; PMID:10074354; PMID:10684608; MetaCyc:N-ACETYLTRANSFER-CPLX; MetaCyc:N-ACETYLTRANSFER-MONOMER;
    MetaCyc:N-ACETYLTRANSFER-ENZRXN; MetaCyc:REG0-6950; MetaCyc:ACETYLGLUTKIN-CPLX;
    MetaCyc:ACETYLGLUTKIN-MONOMER; MetaCyc:ACETYLGLUTKIN-ENZRXN; MetaCyc:MG+2; MetaCyc:N-ACETYLGLUTPREDUCT-ENZRXN;
    MetaCyc:ACETYLORNTRANSAM-ENZRXN; UniProtKB:P77581; UniProtKB:P22256; UniProtKB:P50457;
    MetaCyc:ACETYLORNDEACET-CPLX; MetaCyc:ACETYLORNDEACET-MONOMER; MetaCyc:ACETYLORNDEACET-ENZRXN;
    PMID:1628835; MetaCyc:REG0-8090
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Five native enzyme identities retain exact E. coli K-12 mappings. Native
    ArgA hexamer is condition-dependent; ArgB dimer and ArgE dimer have separately
    scoped experimental support. ArgC historical E. coli W experiments do not establish
    a K-12 construct or oligomer. ArgD assembly is unresolved; the misleading historical
    SerC-associated citation is not used as an ArgD assembly measurement.
  accessed_at: '2026-12-12T03:08:25Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: MetaCyc:GLUTORN-PWY; RHEA:24292; RHEA:24293; RHEA:14629; RHEA:14630;
    RHEA:21588; RHEA:21590; RHEA:18049; RHEA:18051; RHEA:15941; RHEA:15942; UniProtKB:P0A6C5;
    UniProtKB:P0A6C8; UniProtKB:P11446; UniProtKB:P18335; UniProtKB:P23908; MetaCyc:ACETYLORNTRANSAM-RXN;
    MetaCyc:ACETYLGLUTKIN-RXN; MetaCyc:N-ACETYLTRANSFER-RXN; MetaCyc:N-ACETYLGLUTPREDUCT-RXN;
    MetaCyc:ACETYLORNDEACET-RXN; PMID:25243376; PMID:30638812; PMID:1551850; PMID:22459917;
    PMID:10393305; PMID:10074354; PMID:10684608; MetaCyc:N-ACETYLTRANSFER-CPLX; MetaCyc:N-ACETYLTRANSFER-MONOMER;
    MetaCyc:N-ACETYLTRANSFER-ENZRXN; MetaCyc:REG0-6950; MetaCyc:ACETYLGLUTKIN-CPLX;
    MetaCyc:ACETYLGLUTKIN-MONOMER; MetaCyc:ACETYLGLUTKIN-ENZRXN; MetaCyc:MG+2; MetaCyc:N-ACETYLGLUTPREDUCT-ENZRXN;
    MetaCyc:ACETYLORNTRANSAM-ENZRXN; UniProtKB:P77581; UniProtKB:P22256; UniProtKB:P50457;
    MetaCyc:ACETYLORNDEACET-CPLX; MetaCyc:ACETYLORNDEACET-MONOMER; MetaCyc:ACETYLORNDEACET-ENZRXN;
    PMID:1628835; MetaCyc:REG0-8090
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Complete original 2014 aminotransferase redundancy, 2019 ArgA feedback,
    1992 ArgE purification and 2012 ArgE EXAFS papers were inspected with their main
    figures and tables. ArgA H15Y genomic MG1655 and purified BL21 preparations remain
    separate. ArgD, AstC, GabT and PuuE reverse assays are distinct from W3110 genetic
    rescue and native forward flux. ArgE zinc/cobalt loading and temperature-specific
    EXAFS are distinct from intracellular occupancy.
  accessed_at: '2026-12-12T03:08:25Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: MetaCyc:GLUTORN-PWY; RHEA:24292; RHEA:24293; RHEA:14629; RHEA:14630;
    RHEA:21588; RHEA:21590; RHEA:18049; RHEA:18051; RHEA:15941; RHEA:15942; UniProtKB:P0A6C5;
    UniProtKB:P0A6C8; UniProtKB:P11446; UniProtKB:P18335; UniProtKB:P23908; MetaCyc:ACETYLORNTRANSAM-RXN;
    MetaCyc:ACETYLGLUTKIN-RXN; MetaCyc:N-ACETYLTRANSFER-RXN; MetaCyc:N-ACETYLGLUTPREDUCT-RXN;
    MetaCyc:ACETYLORNDEACET-RXN; PMID:25243376; PMID:30638812; PMID:1551850; PMID:22459917;
    PMID:10393305; PMID:10074354; PMID:10684608; MetaCyc:N-ACETYLTRANSFER-CPLX; MetaCyc:N-ACETYLTRANSFER-MONOMER;
    MetaCyc:N-ACETYLTRANSFER-ENZRXN; MetaCyc:REG0-6950; MetaCyc:ACETYLGLUTKIN-CPLX;
    MetaCyc:ACETYLGLUTKIN-MONOMER; MetaCyc:ACETYLGLUTKIN-ENZRXN; MetaCyc:MG+2; MetaCyc:N-ACETYLGLUTPREDUCT-ENZRXN;
    MetaCyc:ACETYLORNTRANSAM-ENZRXN; UniProtKB:P77581; UniProtKB:P22256; UniProtKB:P50457;
    MetaCyc:ACETYLORNDEACET-CPLX; MetaCyc:ACETYLORNDEACET-MONOMER; MetaCyc:ACETYLORNDEACET-ENZRXN;
    PMID:1628835; MetaCyc:REG0-8090
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: ArgA assay pH and temperature are unreported. Full ArgB/ArgC and glutathione-activation
    Methods remain unavailable. PuuE rescue depends on derepression or suppressor
    context. ArgE glutathione cofactor retains HAMAP inference; an assay additive
    without omission/rescue does not establish necessity. The primary ArgE Km is1.56mM
    versus a reviewed1.56uM entry; the discrepancy is retained. Native ArgD assembly,
    universal metal occupancy, exact historical preparations and complete cellular
    flux remain unresolved.
  accessed_at: '2026-12-12T03:08:25Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/l-ornithine-biosynthesis-i.yaml; pages/records/MetaCyc_GLUTORN-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T03:08:25Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 59 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/ornithine-biosynthesis-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T03:08:25Z'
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
  summary: Five native enzyme identities retain exact E. coli K-12 mappings. Native
    ArgA hexamer is condition-dependent; ArgB dimer and ArgE dimer have separately
    scoped experimental support. ArgC historical E. coli W experiments do not establish
    a K-12 construct or oligomer. ArgD assembly is unresolved; the misleading historical
    SerC-associated citation is not used as an ArgD assembly measurement.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:GLUTORN-PWY
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Five native reactions and 23 formal material roles independently balance
    against Rhea142 and ChEBI255. Four exact intermediate handoffs and five native
    memberships preserve the glutamate-to-ornithine route. Native reaction ordering
    is cited separately from exact Rhea identity. ArgB magnesium is a source cofactor,
    separate from consumed ATP; no microscopic ion occupancy is inferred.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:GLUTORN-PWY
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: Complete original 2014 aminotransferase redundancy, 2019 ArgA feedback,
    1992 ArgE purification and 2012 ArgE EXAFS papers were inspected with their main
    figures and tables. ArgA H15Y genomic MG1655 and purified BL21 preparations remain
    separate. ArgD, AstC, GabT and PuuE reverse assays are distinct from W3110 genetic
    rescue and native forward flux. ArgE zinc/cobalt loading and temperature-specific
    EXAFS are distinct from intracellular occupancy.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:GLUTORN-PWY
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All47 baseline edges have explicit dispositions, producing59 scoped edges.
    Five native memberships, four exact handoffs, three source-defined assembly memberships
    and three alternative aminotransferase activities are supported. Five original
    protein mappings remain exact. Complete native core, regulator and chemical projections
    were inspected selectively; unsubstantiated additional regulation and ambiguous
    complexes were not introduced.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Five native enzyme identities retain exact E. coli K-12 mappings. Native
      ArgA hexamer is condition-dependent; ArgB dimer and ArgE dimer have separately
      scoped experimental support. ArgC historical E. coli W experiments do not establish
      a K-12 construct or oligomer. ArgD assembly is unresolved; the misleading historical
      SerC-associated citation is not used as an ArgD assembly measurement.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Five native reactions and 23 formal material roles independently balance
      against Rhea142 and ChEBI255. Four exact intermediate handoffs and five native
      memberships preserve the glutamate-to-ornithine route. Native reaction ordering
      is cited separately from exact Rhea identity. ArgB magnesium is a source cofactor,
      separate from consumed ATP; no microscopic ion occupancy is inferred.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All47 baseline edges have explicit dispositions, producing59 scoped edges.
      Five native memberships, four exact handoffs, three source-defined assembly
      memberships and three alternative aminotransferase activities are supported.
      Five original protein mappings remain exact. Complete native core, regulator
      and chemical projections were inspected selectively; unsubstantiated additional
      regulation and ambiguous complexes were not introduced.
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
  - MetaCyc:GLUTORN-PWY
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: ArgA assay pH and temperature are unreported. Full ArgB/ArgC and glutathione-activation
    Methods remain unavailable. PuuE rescue depends on derepression or suppressor
    context. ArgE glutathione cofactor retains HAMAP inference; an assay additive
    without omission/rescue does not establish necessity. The primary ArgE Km is1.56mM
    versus a reviewed1.56uM entry; the discrepancy is retained. Native ArgD assembly,
    universal metal occupancy, exact historical preparations and complete cellular
    flux remain unresolved.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:GLUTORN-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:GLUTORN-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- ArgA assay pH and temperature are unreported. Full ArgB/ArgC and glutathione-activation
  Methods remain unavailable. PuuE rescue depends on derepression or suppressor context.
  ArgE glutathione cofactor retains HAMAP inference; an assay additive without omission/rescue
  does not establish necessity. The primary ArgE Km is1.56mM versus a reviewed1.56uM
  entry; the discrepancy is retained. Native ArgD assembly, universal metal occupancy,
  exact historical preparations and complete cellular flux remain unresolved.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. All137 baseline
  edges have explicit dispositions, producing169 scoped edges. Fifteen donor-specific
  equations across fourteen native steps and69 material roles independently balance;
  fourteen handoffs, eleven assembly coefficients and fifteen native memberships are
  supported. Original primary evidence, abstract-only statements and reviewed-source
  inferences remain separate. Native assembly conflicts, DapB donor alternatives and
  source-specific experimental constructs are explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
