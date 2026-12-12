# Scientific self-review of Bacterial NAD-linked shikimate degradation II

- Review: 20261212T174053Z-shikimate-nad-bacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T16:53:41Z
- Finished UTC: 2026-12-12T17:40:53Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

33 evidence-scoped edges retain exact source chemistry and qualify catalysis, inhibition and assembly by experimental preparation; source-access and physiological limits remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 4d1b5fd176e9caf430911057c9e168f8d55416ef.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-6419 | data/pathways/shikimate-degradation-ii.yaml | maintained | shikimate degradation II |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY-6419 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-6419 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-6419 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-6419 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY-6419 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY-6419 | ========== 8251 passed, 3 skipped, 12 warnings in 2703.04s (0:45:03) =========== |
| just lint | passed | True | MetaCyc:PWY-6419 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY-6419 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY-6419 | All three original protein mapping objects and all unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch79/kgx | passed | True | MetaCyc:PWY-6419 | All 33 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY-6419 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:PWY-6419.

Strain R QsuD, QsuB and QsuR identities are distinguished from purified ATCC 13032 QsuD and ATCC 13869 QsuB. Original source sequences, NCBI coded_by intervals, QsuB primer boundaries and the later structural QsuD construct were checked. The qsuB strain R gene-product link is exact while its catalytic assignment remains an operon/homology inference. The original protein mapping object is preserved.

### Balanced chemistry and material handoffs

graph: supported. Targets: MetaCyc:PWY-6419.

The NAD-specific shikimate oxidation and DHS dehydration have eight exact material roles, each reaction balanced by elements and charge. Their shared DHS intermediate supports the internal handoff. A separately inspected 32-statement GO closure supports the downstream protocatechuate process interface. MetaCyc 22.5 RXN-11174 is the inspected native reaction; unrecovered historical RXN-20484 is not presented as current source evidence.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: MetaCyc:PWY-6419.

Original QsuD supplementary Figure S1 shows loss of shikimate growth and restoration by a lac-promoter qsuD construct. ATCC 13032 kinetic and structural evidence remains preparation-specific, and ATCC 13869 QsuB UV/HPLC verifies its product under the reported assay conditions. QsuR binding is localized to the qsuA upstream promoter and downstream effects remain operon-level. ShiA uptake and ShiR transcription support are retained at the inspected primary-abstract scope.

### Source and graph coverage

completeness: supported. Targets: MetaCyc:PWY-6419.

All 32 baseline edges have reviewed dispositions. One exact strain R qsuB encoding edge yields 33 edges. Original source versions, reaction coefficients, regulator and enzyme contexts, source proteins and the downstream GO interface were rechecked. Complete baseline and all changed draft values were read; pre-existing preparation-specific catalytic assertions remain separately scoped.

### Remaining source and physiological limits

evidence: unknown. Targets: MetaCyc:PWY-6419.

Complete QsuB main article, original primer and UV/HPLC supplementary figures, selected original QsuD complementation images, original source proteins and database objects were inspected. Other primary studies have bounded indexed-text or abstract-only scopes. Exact internal sequence of each assayed clone, universal native metal occupancy, enzyme channeling and whole-pathway flux are not established. ShiA/ShiR full primary Methods were not accessible. Transport coupling stoichiometry, direct ShiR ligand binding and purified strain R QsuB catalysis are not established. The QsuD complementation supplement was read for its growth figure and captions, not its kinetic plot pixels.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-6419.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:PWY-6419; MetaCyc:SHIKIMATE; MetaCyc:3-DEHYDRO-SHIKIMATE; MetaCyc:3-4-DIHYDROXYBENZOATE; MetaCyc:WATER; MetaCyc:PROTON; MetaCyc:NAD; MetaCyc:NADH; RHEA:17742; MetaCyc:DHSHIKIMATE-DEHYDRO-RXN; RHEA:24849; GO:0019618; UniProtKB:Q9X5C9; MetaCyc:CPLX-7981; MetaCyc:MONOMER-15330; MetaCyc:G-11733; DOI:10.2210/pdb2nlo/pdb; MetaCyc:ENZRXN-17383; MetaCyc:MONOMER-15334; MetaCyc:ENZRXN-17385; MetaCyc:G-11737; UniProtKB:A4QH18; MetaCyc:PROTOCATECHUATE-ORTHO-CLEAVAGE-PWY; PMID:19376919; PMID:24674055; PMID:32822353; PMID:23929881; PMID:23306642; PMID:25406451; UniProtKB:A4QH19; RHEA:17741; RHEA:24848; MetaCyc:RXN-11174; NCBIProtein:ANU32720.1; NCBIProtein:BAF53458.1; NCBIProtein:BAF53460.1; UniProtKB:A4QB65; Exact source hashes, edge-specific locators, original supplementary images, sequence replay and bounded indexed-text/abstract receipts. | supports | The NAD-specific shikimate oxidation and DHS dehydration have eight exact material roles, each reaction balanced by elements and charge. Their shared DHS intermediate supports the internal handoff. A separately inspected 32-statement GO closure supports the downstream protocatechuate process interface. MetaCyc 22.5 RXN-11174 is the inspected native reaction; unrecovered historical RXN-20484 is not presented as current source evidence. |
| identity | MetaCyc:PWY-6419; MetaCyc:SHIKIMATE; MetaCyc:3-DEHYDRO-SHIKIMATE; MetaCyc:3-4-DIHYDROXYBENZOATE; MetaCyc:WATER; MetaCyc:PROTON; MetaCyc:NAD; MetaCyc:NADH; RHEA:17742; MetaCyc:DHSHIKIMATE-DEHYDRO-RXN; RHEA:24849; GO:0019618; UniProtKB:Q9X5C9; MetaCyc:CPLX-7981; MetaCyc:MONOMER-15330; MetaCyc:G-11733; DOI:10.2210/pdb2nlo/pdb; MetaCyc:ENZRXN-17383; MetaCyc:MONOMER-15334; MetaCyc:ENZRXN-17385; MetaCyc:G-11737; UniProtKB:A4QH18; MetaCyc:PROTOCATECHUATE-ORTHO-CLEAVAGE-PWY; PMID:19376919; PMID:24674055; PMID:32822353; PMID:23929881; PMID:23306642; PMID:25406451; UniProtKB:A4QH19; RHEA:17741; RHEA:24848; MetaCyc:RXN-11174; NCBIProtein:ANU32720.1; NCBIProtein:BAF53458.1; NCBIProtein:BAF53460.1; UniProtKB:A4QB65; Exact source hashes, edge-specific locators, original supplementary images, sequence replay and bounded indexed-text/abstract receipts. | supports | Strain R QsuD, QsuB and QsuR identities are distinguished from purified ATCC 13032 QsuD and ATCC 13869 QsuB. Original source sequences, NCBI coded_by intervals, QsuB primer boundaries and the later structural QsuD construct were checked. The qsuB strain R gene-product link is exact while its catalytic assignment remains an operon/homology inference. The original protein mapping object is preserved. |
| primary | MetaCyc:PWY-6419; MetaCyc:SHIKIMATE; MetaCyc:3-DEHYDRO-SHIKIMATE; MetaCyc:3-4-DIHYDROXYBENZOATE; MetaCyc:WATER; MetaCyc:PROTON; MetaCyc:NAD; MetaCyc:NADH; RHEA:17742; MetaCyc:DHSHIKIMATE-DEHYDRO-RXN; RHEA:24849; GO:0019618; UniProtKB:Q9X5C9; MetaCyc:CPLX-7981; MetaCyc:MONOMER-15330; MetaCyc:G-11733; DOI:10.2210/pdb2nlo/pdb; MetaCyc:ENZRXN-17383; MetaCyc:MONOMER-15334; MetaCyc:ENZRXN-17385; MetaCyc:G-11737; UniProtKB:A4QH18; MetaCyc:PROTOCATECHUATE-ORTHO-CLEAVAGE-PWY; PMID:19376919; PMID:24674055; PMID:32822353; PMID:23929881; PMID:23306642; PMID:25406451; UniProtKB:A4QH19; RHEA:17741; RHEA:24848; MetaCyc:RXN-11174; NCBIProtein:ANU32720.1; NCBIProtein:BAF53458.1; NCBIProtein:BAF53460.1; UniProtKB:A4QB65; Exact source hashes, edge-specific locators, original supplementary images, sequence replay and bounded indexed-text/abstract receipts. | supports | Original QsuD supplementary Figure S1 shows loss of shikimate growth and restoration by a lac-promoter qsuD construct. ATCC 13032 kinetic and structural evidence remains preparation-specific, and ATCC 13869 QsuB UV/HPLC verifies its product under the reported assay conditions. QsuR binding is localized to the qsuA upstream promoter and downstream effects remain operon-level. ShiA uptake and ShiR transcription support are retained at the inspected primary-abstract scope. |
| boundaries | MetaCyc:PWY-6419; MetaCyc:SHIKIMATE; MetaCyc:3-DEHYDRO-SHIKIMATE; MetaCyc:3-4-DIHYDROXYBENZOATE; MetaCyc:WATER; MetaCyc:PROTON; MetaCyc:NAD; MetaCyc:NADH; RHEA:17742; MetaCyc:DHSHIKIMATE-DEHYDRO-RXN; RHEA:24849; GO:0019618; UniProtKB:Q9X5C9; MetaCyc:CPLX-7981; MetaCyc:MONOMER-15330; MetaCyc:G-11733; DOI:10.2210/pdb2nlo/pdb; MetaCyc:ENZRXN-17383; MetaCyc:MONOMER-15334; MetaCyc:ENZRXN-17385; MetaCyc:G-11737; UniProtKB:A4QH18; MetaCyc:PROTOCATECHUATE-ORTHO-CLEAVAGE-PWY; PMID:19376919; PMID:24674055; PMID:32822353; PMID:23929881; PMID:23306642; PMID:25406451; UniProtKB:A4QH19; RHEA:17741; RHEA:24848; MetaCyc:RXN-11174; NCBIProtein:ANU32720.1; NCBIProtein:BAF53458.1; NCBIProtein:BAF53460.1; UniProtKB:A4QB65; Exact source hashes, edge-specific locators, original supplementary images, sequence replay and bounded indexed-text/abstract receipts. | supports | Complete QsuB main article, original primer and UV/HPLC supplementary figures, selected original QsuD complementation images, original source proteins and database objects were inspected. Other primary studies have bounded indexed-text or abstract-only scopes. Exact internal sequence of each assayed clone, universal native metal occupancy, enzyme channeling and whole-pathway flux are not established. ShiA/ShiR full primary Methods were not accessible. Transport coupling stoichiometry, direct ShiR ligand binding and purified strain R QsuB catalysis are not established. The QsuD complementation supplement was read for its growth figure and captions, not its kinetic plot pixels. |
| projection | data/pathways/shikimate-degradation-ii.yaml; pages/records/MetaCyc_PWY-6419.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 33 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/shikimate-nad-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Complete QsuB main article, original primer and UV/HPLC supplementary figures, selected original QsuD complementation images, original source proteins and database objects were inspected. Other primary studies have bounded indexed-text or abstract-only scopes. Exact internal sequence of each assayed clone, universal native metal occupancy, enzyme channeling and whole-pathway flux are not established. ShiA/ShiR full primary Methods were not accessible. Transport coupling stoichiometry, direct ShiR ligand binding and purified strain R QsuB catalysis are not established. The QsuD complementation supplement was read for its growth figure and captions, not its kinetic plot pixels.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. The 96 edges include 24 material roles, four internal chemical handoffs and a distinct downstream process interface. Four exact reaction families and the generic matched-cofactor equation were independently balanced. Three encoding edges and the alternative NAD-specific handoff are added. All three original protein mapping objects are retained. Exact strain identity, experimental constructs, inferred annotations and source-access limitations remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T174053Z-shikimate-nad-bacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Bacterial NAD-linked shikimate degradation II
started_at: '2026-12-12T16:53:41Z'
finished_at: '2026-12-12T17:40:53Z'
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
summary: 33 evidence-scoped edges retain exact source chemistry and qualify catalysis,
  inhibition and assembly by experimental preparation; source-access and physiological
  limits remain explicit.
source:
  git_revision: 4d1b5fd176e9caf430911057c9e168f8d55416ef
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: f5768d7285998a6d3a4c7028cfbbd6f73f30493f9263d43cae41da82b7085eee
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: aeb1b1afa69d64ffcbcf10f0ac953d09f1f9501261ccd5ad7cc464d7af5c71a5
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: bef28fc772b6bd5958722b1db7271d45949957a7e45d1a9667da70480e110ac9
    role: context
  - path: data/pathways/shikimate-degradation-ii.yaml
    sha256: 0a88eaa50f93a22c8da75247195d7724eee03745ccff618f3ed3b5e2cd715896
    role: target
  - path: research/causal_graphs/2026-12-10/seventy-ninth-batch-authority-additions.json
    sha256: 6402fc1f3101d25568f49407eb87b89ba6949e7bf7f0cd15dc06ccb5e3a64ad9
    role: context
  - path: research/causal_graphs/2026-12-10/shikimate-nad-bacteria-sources.json
    sha256: af8099b9801fdad615a22cba80f3c5526a26e2b6db8ab9e1ed9954b2013bd839
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY-6419
  path: data/pathways/shikimate-degradation-ii.yaml
  label: shikimate degradation II
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/shikimate-degradation-ii.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-6419
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6419
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6419
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6419
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6419
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6419
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2703.04s (0:45:03) ===========
  target_ids:
  - MetaCyc:PWY-6419
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY-6419
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY-6419
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All three original protein mapping objects and all unrelated parsed export
    rows preserved.
  target_ids:
  - MetaCyc:PWY-6419
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch79/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch79/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 33 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY-6419
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-6419
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:PWY-6419; MetaCyc:SHIKIMATE; MetaCyc:3-DEHYDRO-SHIKIMATE; MetaCyc:3-4-DIHYDROXYBENZOATE;
    MetaCyc:WATER; MetaCyc:PROTON; MetaCyc:NAD; MetaCyc:NADH; RHEA:17742; MetaCyc:DHSHIKIMATE-DEHYDRO-RXN;
    RHEA:24849; GO:0019618; UniProtKB:Q9X5C9; MetaCyc:CPLX-7981; MetaCyc:MONOMER-15330;
    MetaCyc:G-11733; DOI:10.2210/pdb2nlo/pdb; MetaCyc:ENZRXN-17383; MetaCyc:MONOMER-15334;
    MetaCyc:ENZRXN-17385; MetaCyc:G-11737; UniProtKB:A4QH18; MetaCyc:PROTOCATECHUATE-ORTHO-CLEAVAGE-PWY;
    PMID:19376919; PMID:24674055; PMID:32822353; PMID:23929881; PMID:23306642; PMID:25406451;
    UniProtKB:A4QH19; RHEA:17741; RHEA:24848; MetaCyc:RXN-11174; NCBIProtein:ANU32720.1;
    NCBIProtein:BAF53458.1; NCBIProtein:BAF53460.1; UniProtKB:A4QB65
  locator: Exact source hashes, edge-specific locators, original supplementary images,
    sequence replay and bounded indexed-text/abstract receipts.
  summary: The NAD-specific shikimate oxidation and DHS dehydration have eight exact
    material roles, each reaction balanced by elements and charge. Their shared DHS
    intermediate supports the internal handoff. A separately inspected 32-statement
    GO closure supports the downstream protocatechuate process interface. MetaCyc
    22.5 RXN-11174 is the inspected native reaction; unrecovered historical RXN-20484
    is not presented as current source evidence.
  accessed_at: '2026-12-12T17:40:53Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc:PWY-6419; MetaCyc:SHIKIMATE; MetaCyc:3-DEHYDRO-SHIKIMATE; MetaCyc:3-4-DIHYDROXYBENZOATE;
    MetaCyc:WATER; MetaCyc:PROTON; MetaCyc:NAD; MetaCyc:NADH; RHEA:17742; MetaCyc:DHSHIKIMATE-DEHYDRO-RXN;
    RHEA:24849; GO:0019618; UniProtKB:Q9X5C9; MetaCyc:CPLX-7981; MetaCyc:MONOMER-15330;
    MetaCyc:G-11733; DOI:10.2210/pdb2nlo/pdb; MetaCyc:ENZRXN-17383; MetaCyc:MONOMER-15334;
    MetaCyc:ENZRXN-17385; MetaCyc:G-11737; UniProtKB:A4QH18; MetaCyc:PROTOCATECHUATE-ORTHO-CLEAVAGE-PWY;
    PMID:19376919; PMID:24674055; PMID:32822353; PMID:23929881; PMID:23306642; PMID:25406451;
    UniProtKB:A4QH19; RHEA:17741; RHEA:24848; MetaCyc:RXN-11174; NCBIProtein:ANU32720.1;
    NCBIProtein:BAF53458.1; NCBIProtein:BAF53460.1; UniProtKB:A4QB65
  locator: Exact source hashes, edge-specific locators, original supplementary images,
    sequence replay and bounded indexed-text/abstract receipts.
  summary: Strain R QsuD, QsuB and QsuR identities are distinguished from purified
    ATCC 13032 QsuD and ATCC 13869 QsuB. Original source sequences, NCBI coded_by
    intervals, QsuB primer boundaries and the later structural QsuD construct were
    checked. The qsuB strain R gene-product link is exact while its catalytic assignment
    remains an operon/homology inference. The original protein mapping object is preserved.
  accessed_at: '2026-12-12T17:40:53Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: MetaCyc:PWY-6419; MetaCyc:SHIKIMATE; MetaCyc:3-DEHYDRO-SHIKIMATE; MetaCyc:3-4-DIHYDROXYBENZOATE;
    MetaCyc:WATER; MetaCyc:PROTON; MetaCyc:NAD; MetaCyc:NADH; RHEA:17742; MetaCyc:DHSHIKIMATE-DEHYDRO-RXN;
    RHEA:24849; GO:0019618; UniProtKB:Q9X5C9; MetaCyc:CPLX-7981; MetaCyc:MONOMER-15330;
    MetaCyc:G-11733; DOI:10.2210/pdb2nlo/pdb; MetaCyc:ENZRXN-17383; MetaCyc:MONOMER-15334;
    MetaCyc:ENZRXN-17385; MetaCyc:G-11737; UniProtKB:A4QH18; MetaCyc:PROTOCATECHUATE-ORTHO-CLEAVAGE-PWY;
    PMID:19376919; PMID:24674055; PMID:32822353; PMID:23929881; PMID:23306642; PMID:25406451;
    UniProtKB:A4QH19; RHEA:17741; RHEA:24848; MetaCyc:RXN-11174; NCBIProtein:ANU32720.1;
    NCBIProtein:BAF53458.1; NCBIProtein:BAF53460.1; UniProtKB:A4QB65
  locator: Exact source hashes, edge-specific locators, original supplementary images,
    sequence replay and bounded indexed-text/abstract receipts.
  summary: Original QsuD supplementary Figure S1 shows loss of shikimate growth and
    restoration by a lac-promoter qsuD construct. ATCC 13032 kinetic and structural
    evidence remains preparation-specific, and ATCC 13869 QsuB UV/HPLC verifies its
    product under the reported assay conditions. QsuR binding is localized to the
    qsuA upstream promoter and downstream effects remain operon-level. ShiA uptake
    and ShiR transcription support are retained at the inspected primary-abstract
    scope.
  accessed_at: '2026-12-12T17:40:53Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: MetaCyc:PWY-6419; MetaCyc:SHIKIMATE; MetaCyc:3-DEHYDRO-SHIKIMATE; MetaCyc:3-4-DIHYDROXYBENZOATE;
    MetaCyc:WATER; MetaCyc:PROTON; MetaCyc:NAD; MetaCyc:NADH; RHEA:17742; MetaCyc:DHSHIKIMATE-DEHYDRO-RXN;
    RHEA:24849; GO:0019618; UniProtKB:Q9X5C9; MetaCyc:CPLX-7981; MetaCyc:MONOMER-15330;
    MetaCyc:G-11733; DOI:10.2210/pdb2nlo/pdb; MetaCyc:ENZRXN-17383; MetaCyc:MONOMER-15334;
    MetaCyc:ENZRXN-17385; MetaCyc:G-11737; UniProtKB:A4QH18; MetaCyc:PROTOCATECHUATE-ORTHO-CLEAVAGE-PWY;
    PMID:19376919; PMID:24674055; PMID:32822353; PMID:23929881; PMID:23306642; PMID:25406451;
    UniProtKB:A4QH19; RHEA:17741; RHEA:24848; MetaCyc:RXN-11174; NCBIProtein:ANU32720.1;
    NCBIProtein:BAF53458.1; NCBIProtein:BAF53460.1; UniProtKB:A4QB65
  locator: Exact source hashes, edge-specific locators, original supplementary images,
    sequence replay and bounded indexed-text/abstract receipts.
  summary: Complete QsuB main article, original primer and UV/HPLC supplementary figures,
    selected original QsuD complementation images, original source proteins and database
    objects were inspected. Other primary studies have bounded indexed-text or abstract-only
    scopes. Exact internal sequence of each assayed clone, universal native metal
    occupancy, enzyme channeling and whole-pathway flux are not established. ShiA/ShiR
    full primary Methods were not accessible. Transport coupling stoichiometry, direct
    ShiR ligand binding and purified strain R QsuB catalysis are not established.
    The QsuD complementation supplement was read for its growth figure and captions,
    not its kinetic plot pixels.
  accessed_at: '2026-12-12T17:40:53Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/shikimate-degradation-ii.yaml; pages/records/MetaCyc_PWY-6419.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T17:40:53Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 33 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/shikimate-nad-bacteria-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T17:40:53Z'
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
  summary: Strain R QsuD, QsuB and QsuR identities are distinguished from purified
    ATCC 13032 QsuD and ATCC 13869 QsuB. Original source sequences, NCBI coded_by
    intervals, QsuB primer boundaries and the later structural QsuD construct were
    checked. The qsuB strain R gene-product link is exact while its catalytic assignment
    remains an operon/homology inference. The original protein mapping object is preserved.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:PWY-6419
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: The NAD-specific shikimate oxidation and DHS dehydration have eight exact
    material roles, each reaction balanced by elements and charge. Their shared DHS
    intermediate supports the internal handoff. A separately inspected 32-statement
    GO closure supports the downstream protocatechuate process interface. MetaCyc
    22.5 RXN-11174 is the inspected native reaction; unrecovered historical RXN-20484
    is not presented as current source evidence.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:PWY-6419
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: Original QsuD supplementary Figure S1 shows loss of shikimate growth and
    restoration by a lac-promoter qsuD construct. ATCC 13032 kinetic and structural
    evidence remains preparation-specific, and ATCC 13869 QsuB UV/HPLC verifies its
    product under the reported assay conditions. QsuR binding is localized to the
    qsuA upstream promoter and downstream effects remain operon-level. ShiA uptake
    and ShiR transcription support are retained at the inspected primary-abstract
    scope.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:PWY-6419
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All 32 baseline edges have reviewed dispositions. One exact strain R qsuB
    encoding edge yields 33 edges. Original source versions, reaction coefficients,
    regulator and enzyme contexts, source proteins and the downstream GO interface
    were rechecked. Complete baseline and all changed draft values were read; pre-existing
    preparation-specific catalytic assertions remain separately scoped.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Strain R QsuD, QsuB and QsuR identities are distinguished from purified
      ATCC 13032 QsuD and ATCC 13869 QsuB. Original source sequences, NCBI coded_by
      intervals, QsuB primer boundaries and the later structural QsuD construct were
      checked. The qsuB strain R gene-product link is exact while its catalytic assignment
      remains an operon/homology inference. The original protein mapping object is
      preserved.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: The NAD-specific shikimate oxidation and DHS dehydration have eight exact
      material roles, each reaction balanced by elements and charge. Their shared
      DHS intermediate supports the internal handoff. A separately inspected 32-statement
      GO closure supports the downstream protocatechuate process interface. MetaCyc
      22.5 RXN-11174 is the inspected native reaction; unrecovered historical RXN-20484
      is not presented as current source evidence.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 32 baseline edges have reviewed dispositions. One exact strain R qsuB
      encoding edge yields 33 edges. Original source versions, reaction coefficients,
      regulator and enzyme contexts, source proteins and the downstream GO interface
      were rechecked. Complete baseline and all changed draft values were read; pre-existing
      preparation-specific catalytic assertions remain separately scoped.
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
  - MetaCyc:PWY-6419
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: Complete QsuB main article, original primer and UV/HPLC supplementary figures,
    selected original QsuD complementation images, original source proteins and database
    objects were inspected. Other primary studies have bounded indexed-text or abstract-only
    scopes. Exact internal sequence of each assayed clone, universal native metal
    occupancy, enzyme channeling and whole-pathway flux are not established. ShiA/ShiR
    full primary Methods were not accessible. Transport coupling stoichiometry, direct
    ShiR ligand binding and purified strain R QsuB catalysis are not established.
    The QsuD complementation supplement was read for its growth figure and captions,
    not its kinetic plot pixels.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:PWY-6419
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY-6419
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Complete QsuB main article, original primer and UV/HPLC supplementary figures, selected
  original QsuD complementation images, original source proteins and database objects
  were inspected. Other primary studies have bounded indexed-text or abstract-only
  scopes. Exact internal sequence of each assayed clone, universal native metal occupancy,
  enzyme channeling and whole-pathway flux are not established. ShiA/ShiR full primary
  Methods were not accessible. Transport coupling stoichiometry, direct ShiR ligand
  binding and purified strain R QsuB catalysis are not established. The QsuD complementation
  supplement was read for its growth figure and captions, not its kinetic plot pixels.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. The 96 edges include 24
  material roles, four internal chemical handoffs and a distinct downstream process
  interface. Four exact reaction families and the generic matched-cofactor equation
  were independently balanced. Three encoding edges and the alternative NAD-specific
  handoff are added. All three original protein mapping objects are retained. Exact
  strain identity, experimental constructs, inferred annotations and source-access
  limitations remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
