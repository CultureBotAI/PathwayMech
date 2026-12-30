# Scientific self-review of E. coli arginine biosynthesis

- Review: 20261212T050430Z-arginine-biosynthesis-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T04:05:57Z
- Finished UTC: 2026-12-12T05:04:30Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

109 evidence-scoped edges retain exact source chemistry and qualify catalysis, inhibition and assembly by experimental preparation; source-access and physiological limits remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 774a12b4424f94193cef56a8c8a25c110f2f08fe.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:ARGSYN-PWY | data/pathways/l-arginine-biosynthesis-i.yaml | maintained | L-arginine biosynthesis I (via L-ornithine) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:ARGSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:ARGSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:ARGSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:ARGSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:ARGSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:ARGSYN-PWY | ========== 8251 passed, 3 skipped, 12 warnings in 3399.14s (0:56:39) =========== |
| just lint | passed | True | MetaCyc:ARGSYN-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:ARGSYN-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:ARGSYN-PWY | Eighteen original mapping pairs retained with refreshed native locators. All unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch54/kgx | passed | True | MetaCyc:ARGSYN-PWY | All 109 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:ARGSYN-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:ARGSYN-PWY.

Ten original exact native protein mappings remain within the ARGSYN pathway context. Five source-defined assemblies distinguish conditional ArgA hexamer, ArgB and ArgE dimers, and separate ArgI/ArgF homotrimers. Mixed FFI/FII trimers remain explicit alternatives. CarA/CarB require joint function without forcing a universal 2:2 or 4:4 assembly. Native ArgG identity frame was inaccessible and ArgH denotes a polypeptide; no invented complex identity or reaction RELATED-TO exact match is introduced.

### Balanced chemistry and material handoffs

graph: supported. Targets: MetaCyc:ARGSYN-PWY.

Nine reactions and 47 formal material roles independently balance against Rhea142 and ChEBI255. Four top-level reactions and the explicitly nested five-step ornithine route connect through eight material handoffs. Nine pathway memberships distinguish direct from nested membership. Native diphosphate has an inconsistent neutral-parent ChEBI cross-reference; its exact InChI supports the graph diphosphate(3-) entity. Equation normalization is distinct from measured physiological protonation or flux.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: MetaCyc:ARGSYN-PWY.

Original ArgI/ArgF 1972 PDF supports three-chain homotrimers and mixed trimers, with excess-crosslinking hexamers recognized as artifacts. Original CPS1971 scans and CPS1997 author PDF distinguish functional heterodimer, conditional higher assembly and a hypothetical tunnel. Exact previously inspected ArgA, ArgE and aminotransferase evidence is reused with verified hashes and ARGSYN-specific context. Genomic MG1655 H15Y, purified BL21 ArgA, W3110 genetic rescue, reverse ACOAT assays and metal-loaded ArgE preparations remain separate.

### Source and graph coverage

completeness: supported. Targets: MetaCyc:ARGSYN-PWY.

All 91 original edges have explicit dispositions, producing 109 scoped edges. Nine memberships, five assembly memberships, ArgB magnesium and three subsidiary aminotransferase activities extend the native graph. All ten original mapping pairs retain identity and refreshed locators. Native pathway, reaction, component, chemical and regulator evidence was selectively inspected; unsupported extra activities, fixed CPS stoichiometry and ambiguous new identifiers are excluded.

### Remaining source and physiological limits

evidence: unknown. Targets: MetaCyc:ARGSYN-PWY.

ArgG and ArgH structural studies, ArgB full Methods and some historical activity studies remain abstract-only. ArgG donor/host and full ArgH preparation identity remain unresolved. ArgD assembly is not grounded in the historical likely-SerC preparation. PuuE rescue requires expression or suppressor context. ArgE glutathione retains HAMAP inference; an assay additive does not prove necessity. Mixed OTC trimers are described without unsupported complex identifiers. No complete cellular flux, universal assembly population or native metal occupancy is established.

### Native and generated agreement

representation: supported. Targets: MetaCyc:ARGSYN-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:ARGSYN-PWY; RHEA:24292; RHEA:24293; RHEA:14629; RHEA:14630; RHEA:21588; RHEA:21590; RHEA:18049; RHEA:18051; RHEA:15941; RHEA:15942; RHEA:19513; RHEA:19514; RHEA:10932; RHEA:10933; RHEA:24020; RHEA:24021; RHEA:18634; RHEA:18633; UniProtKB:P00968; UniProtKB:P04391; UniProtKB:P06960; UniProtKB:P0A6C5; UniProtKB:P0A6C8; UniProtKB:P0A6E4; UniProtKB:P0A6F1; UniProtKB:P11446; UniProtKB:P11447; UniProtKB:P18335; UniProtKB:P23908; MetaCyc:PPI; MetaCyc:GLUTORN-PWY; MetaCyc:ACETYLGLUTKIN-RXN; MetaCyc:CARBPSYN-RXN; MetaCyc:ARGSUCCINLYA-RXN; MetaCyc:ACETYLORNTRANSAM-RXN; MetaCyc:ARGSUCCINSYN-RXN; MetaCyc:ACETYLORNDEACET-RXN; MetaCyc:N-ACETYLGLUTPREDUCT-RXN; MetaCyc:ORNCARBAMTRANSFER-RXN; MetaCyc:N-ACETYLTRANSFER-RXN; PMID:25243376; PMID:30638812; PMID:1551850; PMID:22459917; PMID:10393305; PMID:10074354; MetaCyc:N-ACETYLTRANSFER-CPLX; MetaCyc:N-ACETYLTRANSFER-ENZRXN; MetaCyc:REG0-6950; MetaCyc:ACETYLGLUTKIN-CPLX; MetaCyc:ACETYLGLUTKIN-ENZRXN; MetaCyc:MG+2; MetaCyc:N-ACETYLGLUTPREDUCT-ENZRXN; MetaCyc:ACETYLORNTRANSAM-ENZRXN; UniProtKB:P77581; UniProtKB:P22256; UniProtKB:P50457; MetaCyc:ACETYLORNDEACET-CPLX; MetaCyc:ACETYLORNDEACET-ENZRXN; MetaCyc:REG0-8090; MetaCyc:N-ACETYLTRANSFER-MONOMER; MetaCyc:ACETYLGLUTKIN-MONOMER; MetaCyc:N-ACETYLGLUTPREDUCT-MONOMER; MetaCyc:ACETYLORNTRANSAM-MONOMER; MetaCyc:ACETYLORNDEACET-MONOMER; PMID:4944634; PMID:9174345; MetaCyc:CARBPSYN-LARGE; MetaCyc:CARBPSYN-SMALL; MetaCyc:CHAINI-MONOMER; MetaCyc:CHAINF-MONOMER; MetaCyc:ARGSUCCINLYA-MONOMER; PMID:4558857; PMID:340922; PMID:7048313; PMID:789338; PMID:11738042; PMID:11809762; PMID:15502303; MetaCyc:ORNCARBAMTRANSFERI-CPLX; MetaCyc:ORNCARBAMTRANSFERI-ENZRXN; MetaCyc:ORNCARBAMTRANSFERF-CPLX; MetaCyc:ORNCARBAMTRANSFERF-ENZRXN; MetaCyc:CARBPSYN-CPLX; MetaCyc:ARGSUCCINLYA-ENZRXN; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Nine reactions and 47 formal material roles independently balance against Rhea142 and ChEBI255. Four top-level reactions and the explicitly nested five-step ornithine route connect through eight material handoffs. Nine pathway memberships distinguish direct from nested membership. Native diphosphate has an inconsistent neutral-parent ChEBI cross-reference; its exact InChI supports the graph diphosphate(3-) entity. Equation normalization is distinct from measured physiological protonation or flux. |
| identity | MetaCyc:ARGSYN-PWY; RHEA:24292; RHEA:24293; RHEA:14629; RHEA:14630; RHEA:21588; RHEA:21590; RHEA:18049; RHEA:18051; RHEA:15941; RHEA:15942; RHEA:19513; RHEA:19514; RHEA:10932; RHEA:10933; RHEA:24020; RHEA:24021; RHEA:18634; RHEA:18633; UniProtKB:P00968; UniProtKB:P04391; UniProtKB:P06960; UniProtKB:P0A6C5; UniProtKB:P0A6C8; UniProtKB:P0A6E4; UniProtKB:P0A6F1; UniProtKB:P11446; UniProtKB:P11447; UniProtKB:P18335; UniProtKB:P23908; MetaCyc:PPI; MetaCyc:GLUTORN-PWY; MetaCyc:ACETYLGLUTKIN-RXN; MetaCyc:CARBPSYN-RXN; MetaCyc:ARGSUCCINLYA-RXN; MetaCyc:ACETYLORNTRANSAM-RXN; MetaCyc:ARGSUCCINSYN-RXN; MetaCyc:ACETYLORNDEACET-RXN; MetaCyc:N-ACETYLGLUTPREDUCT-RXN; MetaCyc:ORNCARBAMTRANSFER-RXN; MetaCyc:N-ACETYLTRANSFER-RXN; PMID:25243376; PMID:30638812; PMID:1551850; PMID:22459917; PMID:10393305; PMID:10074354; MetaCyc:N-ACETYLTRANSFER-CPLX; MetaCyc:N-ACETYLTRANSFER-ENZRXN; MetaCyc:REG0-6950; MetaCyc:ACETYLGLUTKIN-CPLX; MetaCyc:ACETYLGLUTKIN-ENZRXN; MetaCyc:MG+2; MetaCyc:N-ACETYLGLUTPREDUCT-ENZRXN; MetaCyc:ACETYLORNTRANSAM-ENZRXN; UniProtKB:P77581; UniProtKB:P22256; UniProtKB:P50457; MetaCyc:ACETYLORNDEACET-CPLX; MetaCyc:ACETYLORNDEACET-ENZRXN; MetaCyc:REG0-8090; MetaCyc:N-ACETYLTRANSFER-MONOMER; MetaCyc:ACETYLGLUTKIN-MONOMER; MetaCyc:N-ACETYLGLUTPREDUCT-MONOMER; MetaCyc:ACETYLORNTRANSAM-MONOMER; MetaCyc:ACETYLORNDEACET-MONOMER; PMID:4944634; PMID:9174345; MetaCyc:CARBPSYN-LARGE; MetaCyc:CARBPSYN-SMALL; MetaCyc:CHAINI-MONOMER; MetaCyc:CHAINF-MONOMER; MetaCyc:ARGSUCCINLYA-MONOMER; PMID:4558857; PMID:340922; PMID:7048313; PMID:789338; PMID:11738042; PMID:11809762; PMID:15502303; MetaCyc:ORNCARBAMTRANSFERI-CPLX; MetaCyc:ORNCARBAMTRANSFERI-ENZRXN; MetaCyc:ORNCARBAMTRANSFERF-CPLX; MetaCyc:ORNCARBAMTRANSFERF-ENZRXN; MetaCyc:CARBPSYN-CPLX; MetaCyc:ARGSUCCINLYA-ENZRXN; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Ten original exact native protein mappings remain within the ARGSYN pathway context. Five source-defined assemblies distinguish conditional ArgA hexamer, ArgB and ArgE dimers, and separate ArgI/ArgF homotrimers. Mixed FFI/FII trimers remain explicit alternatives. CarA/CarB require joint function without forcing a universal 2:2 or 4:4 assembly. Native ArgG identity frame was inaccessible and ArgH denotes a polypeptide; no invented complex identity or reaction RELATED-TO exact match is introduced. |
| primary | MetaCyc:ARGSYN-PWY; RHEA:24292; RHEA:24293; RHEA:14629; RHEA:14630; RHEA:21588; RHEA:21590; RHEA:18049; RHEA:18051; RHEA:15941; RHEA:15942; RHEA:19513; RHEA:19514; RHEA:10932; RHEA:10933; RHEA:24020; RHEA:24021; RHEA:18634; RHEA:18633; UniProtKB:P00968; UniProtKB:P04391; UniProtKB:P06960; UniProtKB:P0A6C5; UniProtKB:P0A6C8; UniProtKB:P0A6E4; UniProtKB:P0A6F1; UniProtKB:P11446; UniProtKB:P11447; UniProtKB:P18335; UniProtKB:P23908; MetaCyc:PPI; MetaCyc:GLUTORN-PWY; MetaCyc:ACETYLGLUTKIN-RXN; MetaCyc:CARBPSYN-RXN; MetaCyc:ARGSUCCINLYA-RXN; MetaCyc:ACETYLORNTRANSAM-RXN; MetaCyc:ARGSUCCINSYN-RXN; MetaCyc:ACETYLORNDEACET-RXN; MetaCyc:N-ACETYLGLUTPREDUCT-RXN; MetaCyc:ORNCARBAMTRANSFER-RXN; MetaCyc:N-ACETYLTRANSFER-RXN; PMID:25243376; PMID:30638812; PMID:1551850; PMID:22459917; PMID:10393305; PMID:10074354; MetaCyc:N-ACETYLTRANSFER-CPLX; MetaCyc:N-ACETYLTRANSFER-ENZRXN; MetaCyc:REG0-6950; MetaCyc:ACETYLGLUTKIN-CPLX; MetaCyc:ACETYLGLUTKIN-ENZRXN; MetaCyc:MG+2; MetaCyc:N-ACETYLGLUTPREDUCT-ENZRXN; MetaCyc:ACETYLORNTRANSAM-ENZRXN; UniProtKB:P77581; UniProtKB:P22256; UniProtKB:P50457; MetaCyc:ACETYLORNDEACET-CPLX; MetaCyc:ACETYLORNDEACET-ENZRXN; MetaCyc:REG0-8090; MetaCyc:N-ACETYLTRANSFER-MONOMER; MetaCyc:ACETYLGLUTKIN-MONOMER; MetaCyc:N-ACETYLGLUTPREDUCT-MONOMER; MetaCyc:ACETYLORNTRANSAM-MONOMER; MetaCyc:ACETYLORNDEACET-MONOMER; PMID:4944634; PMID:9174345; MetaCyc:CARBPSYN-LARGE; MetaCyc:CARBPSYN-SMALL; MetaCyc:CHAINI-MONOMER; MetaCyc:CHAINF-MONOMER; MetaCyc:ARGSUCCINLYA-MONOMER; PMID:4558857; PMID:340922; PMID:7048313; PMID:789338; PMID:11738042; PMID:11809762; PMID:15502303; MetaCyc:ORNCARBAMTRANSFERI-CPLX; MetaCyc:ORNCARBAMTRANSFERI-ENZRXN; MetaCyc:ORNCARBAMTRANSFERF-CPLX; MetaCyc:ORNCARBAMTRANSFERF-ENZRXN; MetaCyc:CARBPSYN-CPLX; MetaCyc:ARGSUCCINLYA-ENZRXN; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Original ArgI/ArgF 1972 PDF supports three-chain homotrimers and mixed trimers, with excess-crosslinking hexamers recognized as artifacts. Original CPS1971 scans and CPS1997 author PDF distinguish functional heterodimer, conditional higher assembly and a hypothetical tunnel. Exact previously inspected ArgA, ArgE and aminotransferase evidence is reused with verified hashes and ARGSYN-specific context. Genomic MG1655 H15Y, purified BL21 ArgA, W3110 genetic rescue, reverse ACOAT assays and metal-loaded ArgE preparations remain separate. |
| boundaries | MetaCyc:ARGSYN-PWY; RHEA:24292; RHEA:24293; RHEA:14629; RHEA:14630; RHEA:21588; RHEA:21590; RHEA:18049; RHEA:18051; RHEA:15941; RHEA:15942; RHEA:19513; RHEA:19514; RHEA:10932; RHEA:10933; RHEA:24020; RHEA:24021; RHEA:18634; RHEA:18633; UniProtKB:P00968; UniProtKB:P04391; UniProtKB:P06960; UniProtKB:P0A6C5; UniProtKB:P0A6C8; UniProtKB:P0A6E4; UniProtKB:P0A6F1; UniProtKB:P11446; UniProtKB:P11447; UniProtKB:P18335; UniProtKB:P23908; MetaCyc:PPI; MetaCyc:GLUTORN-PWY; MetaCyc:ACETYLGLUTKIN-RXN; MetaCyc:CARBPSYN-RXN; MetaCyc:ARGSUCCINLYA-RXN; MetaCyc:ACETYLORNTRANSAM-RXN; MetaCyc:ARGSUCCINSYN-RXN; MetaCyc:ACETYLORNDEACET-RXN; MetaCyc:N-ACETYLGLUTPREDUCT-RXN; MetaCyc:ORNCARBAMTRANSFER-RXN; MetaCyc:N-ACETYLTRANSFER-RXN; PMID:25243376; PMID:30638812; PMID:1551850; PMID:22459917; PMID:10393305; PMID:10074354; MetaCyc:N-ACETYLTRANSFER-CPLX; MetaCyc:N-ACETYLTRANSFER-ENZRXN; MetaCyc:REG0-6950; MetaCyc:ACETYLGLUTKIN-CPLX; MetaCyc:ACETYLGLUTKIN-ENZRXN; MetaCyc:MG+2; MetaCyc:N-ACETYLGLUTPREDUCT-ENZRXN; MetaCyc:ACETYLORNTRANSAM-ENZRXN; UniProtKB:P77581; UniProtKB:P22256; UniProtKB:P50457; MetaCyc:ACETYLORNDEACET-CPLX; MetaCyc:ACETYLORNDEACET-ENZRXN; MetaCyc:REG0-8090; MetaCyc:N-ACETYLTRANSFER-MONOMER; MetaCyc:ACETYLGLUTKIN-MONOMER; MetaCyc:N-ACETYLGLUTPREDUCT-MONOMER; MetaCyc:ACETYLORNTRANSAM-MONOMER; MetaCyc:ACETYLORNDEACET-MONOMER; PMID:4944634; PMID:9174345; MetaCyc:CARBPSYN-LARGE; MetaCyc:CARBPSYN-SMALL; MetaCyc:CHAINI-MONOMER; MetaCyc:CHAINF-MONOMER; MetaCyc:ARGSUCCINLYA-MONOMER; PMID:4558857; PMID:340922; PMID:7048313; PMID:789338; PMID:11738042; PMID:11809762; PMID:15502303; MetaCyc:ORNCARBAMTRANSFERI-CPLX; MetaCyc:ORNCARBAMTRANSFERI-ENZRXN; MetaCyc:ORNCARBAMTRANSFERF-CPLX; MetaCyc:ORNCARBAMTRANSFERF-ENZRXN; MetaCyc:CARBPSYN-CPLX; MetaCyc:ARGSUCCINLYA-ENZRXN; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | ArgG and ArgH structural studies, ArgB full Methods and some historical activity studies remain abstract-only. ArgG donor/host and full ArgH preparation identity remain unresolved. ArgD assembly is not grounded in the historical likely-SerC preparation. PuuE rescue requires expression or suppressor context. ArgE glutathione retains HAMAP inference; an assay additive does not prove necessity. Mixed OTC trimers are described without unsupported complex identifiers. No complete cellular flux, universal assembly population or native metal occupancy is established. |
| projection | data/pathways/l-arginine-biosynthesis-i.yaml; pages/records/MetaCyc_ARGSYN-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 109 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/arginine-biosynthesis-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- ArgG and ArgH structural studies, ArgB full Methods and some historical activity studies remain abstract-only. ArgG donor/host and full ArgH preparation identity remain unresolved. ArgD assembly is not grounded in the historical likely-SerC preparation. PuuE rescue requires expression or suppressor context. ArgE glutathione retains HAMAP inference; an assay additive does not prove necessity. Mixed OTC trimers are described without unsupported complex identifiers. No complete cellular flux, universal assembly population or native metal occupancy is established.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. All 176 baseline edges have explicit dispositions, producing 207 scoped edges. Nineteen equations and 89 material roles independently balance; seventeen handoffs, seven assembly memberships and nineteen pathway memberships are supported. Native microspecies discrepancies, conditional assemblies, partner-dependent catalysis and source-specific constructs are explicit. Primary original text, selected visual readings, abstracts and inferred annotations retain distinct scopes.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T050430Z-arginine-biosynthesis-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of E. coli arginine biosynthesis
started_at: '2026-12-12T04:05:57Z'
finished_at: '2026-12-12T05:04:30Z'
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
summary: 109 evidence-scoped edges retain exact source chemistry and qualify catalysis,
  inhibition and assembly by experimental preparation; source-access and physiological
  limits remain explicit.
source:
  git_revision: 774a12b4424f94193cef56a8c8a25c110f2f08fe
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 3358c270f3e889392b19c7e111a7846706f29d1bcfd772c4ff237814c763fab7
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: ed7493fba2da9e874a8d6d7565220d225e9474cd10b0a8880d45576ad3d81551
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 31f48390b00504b9ae64f7ffd22381430e8a302c305d05a5f5b0e19e226cccd3
    role: context
  - path: data/pathways/l-arginine-biosynthesis-i.yaml
    sha256: d095344eb179bcff24d437626bd40fac26438ee4a7371bfbbf04fa7669a13ff3
    role: target
  - path: research/causal_graphs/2026-12-10/arginine-biosynthesis-sources.json
    sha256: 51218dcedbe0677c2a8147820d396d70df0a84a716d132128918128daca30cb9
    role: context
  - path: research/causal_graphs/2026-12-10/fifty-fourth-batch-authority-additions.json
    sha256: fc905ac735ebcd195f7e7ea8c998bcb63e246543c1852166b5dadaf580233150
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:ARGSYN-PWY
  path: data/pathways/l-arginine-biosynthesis-i.yaml
  label: L-arginine biosynthesis I (via L-ornithine)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-arginine-biosynthesis-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:ARGSYN-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:ARGSYN-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:ARGSYN-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:ARGSYN-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:ARGSYN-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:ARGSYN-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 3399.14s (0:56:39) ===========
  target_ids:
  - MetaCyc:ARGSYN-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:ARGSYN-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:ARGSYN-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Eighteen original mapping pairs retained with refreshed native locators.
    All unrelated parsed export rows preserved.
  target_ids:
  - MetaCyc:ARGSYN-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch54/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch54/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 109 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:ARGSYN-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:ARGSYN-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:ARGSYN-PWY; RHEA:24292; RHEA:24293; RHEA:14629; RHEA:14630; RHEA:21588;
    RHEA:21590; RHEA:18049; RHEA:18051; RHEA:15941; RHEA:15942; RHEA:19513; RHEA:19514;
    RHEA:10932; RHEA:10933; RHEA:24020; RHEA:24021; RHEA:18634; RHEA:18633; UniProtKB:P00968;
    UniProtKB:P04391; UniProtKB:P06960; UniProtKB:P0A6C5; UniProtKB:P0A6C8; UniProtKB:P0A6E4;
    UniProtKB:P0A6F1; UniProtKB:P11446; UniProtKB:P11447; UniProtKB:P18335; UniProtKB:P23908;
    MetaCyc:PPI; MetaCyc:GLUTORN-PWY; MetaCyc:ACETYLGLUTKIN-RXN; MetaCyc:CARBPSYN-RXN;
    MetaCyc:ARGSUCCINLYA-RXN; MetaCyc:ACETYLORNTRANSAM-RXN; MetaCyc:ARGSUCCINSYN-RXN;
    MetaCyc:ACETYLORNDEACET-RXN; MetaCyc:N-ACETYLGLUTPREDUCT-RXN; MetaCyc:ORNCARBAMTRANSFER-RXN;
    MetaCyc:N-ACETYLTRANSFER-RXN; PMID:25243376; PMID:30638812; PMID:1551850; PMID:22459917;
    PMID:10393305; PMID:10074354; MetaCyc:N-ACETYLTRANSFER-CPLX; MetaCyc:N-ACETYLTRANSFER-ENZRXN;
    MetaCyc:REG0-6950; MetaCyc:ACETYLGLUTKIN-CPLX; MetaCyc:ACETYLGLUTKIN-ENZRXN; MetaCyc:MG+2;
    MetaCyc:N-ACETYLGLUTPREDUCT-ENZRXN; MetaCyc:ACETYLORNTRANSAM-ENZRXN; UniProtKB:P77581;
    UniProtKB:P22256; UniProtKB:P50457; MetaCyc:ACETYLORNDEACET-CPLX; MetaCyc:ACETYLORNDEACET-ENZRXN;
    MetaCyc:REG0-8090; MetaCyc:N-ACETYLTRANSFER-MONOMER; MetaCyc:ACETYLGLUTKIN-MONOMER;
    MetaCyc:N-ACETYLGLUTPREDUCT-MONOMER; MetaCyc:ACETYLORNTRANSAM-MONOMER; MetaCyc:ACETYLORNDEACET-MONOMER;
    PMID:4944634; PMID:9174345; MetaCyc:CARBPSYN-LARGE; MetaCyc:CARBPSYN-SMALL; MetaCyc:CHAINI-MONOMER;
    MetaCyc:CHAINF-MONOMER; MetaCyc:ARGSUCCINLYA-MONOMER; PMID:4558857; PMID:340922;
    PMID:7048313; PMID:789338; PMID:11738042; PMID:11809762; PMID:15502303; MetaCyc:ORNCARBAMTRANSFERI-CPLX;
    MetaCyc:ORNCARBAMTRANSFERI-ENZRXN; MetaCyc:ORNCARBAMTRANSFERF-CPLX; MetaCyc:ORNCARBAMTRANSFERF-ENZRXN;
    MetaCyc:CARBPSYN-CPLX; MetaCyc:ARGSUCCINLYA-ENZRXN
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Nine reactions and 47 formal material roles independently balance against
    Rhea142 and ChEBI255. Four top-level reactions and the explicitly nested five-step
    ornithine route connect through eight material handoffs. Nine pathway memberships
    distinguish direct from nested membership. Native diphosphate has an inconsistent
    neutral-parent ChEBI cross-reference; its exact InChI supports the graph diphosphate(3-)
    entity. Equation normalization is distinct from measured physiological protonation
    or flux.
  accessed_at: '2026-12-12T05:04:30Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc:ARGSYN-PWY; RHEA:24292; RHEA:24293; RHEA:14629; RHEA:14630; RHEA:21588;
    RHEA:21590; RHEA:18049; RHEA:18051; RHEA:15941; RHEA:15942; RHEA:19513; RHEA:19514;
    RHEA:10932; RHEA:10933; RHEA:24020; RHEA:24021; RHEA:18634; RHEA:18633; UniProtKB:P00968;
    UniProtKB:P04391; UniProtKB:P06960; UniProtKB:P0A6C5; UniProtKB:P0A6C8; UniProtKB:P0A6E4;
    UniProtKB:P0A6F1; UniProtKB:P11446; UniProtKB:P11447; UniProtKB:P18335; UniProtKB:P23908;
    MetaCyc:PPI; MetaCyc:GLUTORN-PWY; MetaCyc:ACETYLGLUTKIN-RXN; MetaCyc:CARBPSYN-RXN;
    MetaCyc:ARGSUCCINLYA-RXN; MetaCyc:ACETYLORNTRANSAM-RXN; MetaCyc:ARGSUCCINSYN-RXN;
    MetaCyc:ACETYLORNDEACET-RXN; MetaCyc:N-ACETYLGLUTPREDUCT-RXN; MetaCyc:ORNCARBAMTRANSFER-RXN;
    MetaCyc:N-ACETYLTRANSFER-RXN; PMID:25243376; PMID:30638812; PMID:1551850; PMID:22459917;
    PMID:10393305; PMID:10074354; MetaCyc:N-ACETYLTRANSFER-CPLX; MetaCyc:N-ACETYLTRANSFER-ENZRXN;
    MetaCyc:REG0-6950; MetaCyc:ACETYLGLUTKIN-CPLX; MetaCyc:ACETYLGLUTKIN-ENZRXN; MetaCyc:MG+2;
    MetaCyc:N-ACETYLGLUTPREDUCT-ENZRXN; MetaCyc:ACETYLORNTRANSAM-ENZRXN; UniProtKB:P77581;
    UniProtKB:P22256; UniProtKB:P50457; MetaCyc:ACETYLORNDEACET-CPLX; MetaCyc:ACETYLORNDEACET-ENZRXN;
    MetaCyc:REG0-8090; MetaCyc:N-ACETYLTRANSFER-MONOMER; MetaCyc:ACETYLGLUTKIN-MONOMER;
    MetaCyc:N-ACETYLGLUTPREDUCT-MONOMER; MetaCyc:ACETYLORNTRANSAM-MONOMER; MetaCyc:ACETYLORNDEACET-MONOMER;
    PMID:4944634; PMID:9174345; MetaCyc:CARBPSYN-LARGE; MetaCyc:CARBPSYN-SMALL; MetaCyc:CHAINI-MONOMER;
    MetaCyc:CHAINF-MONOMER; MetaCyc:ARGSUCCINLYA-MONOMER; PMID:4558857; PMID:340922;
    PMID:7048313; PMID:789338; PMID:11738042; PMID:11809762; PMID:15502303; MetaCyc:ORNCARBAMTRANSFERI-CPLX;
    MetaCyc:ORNCARBAMTRANSFERI-ENZRXN; MetaCyc:ORNCARBAMTRANSFERF-CPLX; MetaCyc:ORNCARBAMTRANSFERF-ENZRXN;
    MetaCyc:CARBPSYN-CPLX; MetaCyc:ARGSUCCINLYA-ENZRXN
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Ten original exact native protein mappings remain within the ARGSYN pathway
    context. Five source-defined assemblies distinguish conditional ArgA hexamer,
    ArgB and ArgE dimers, and separate ArgI/ArgF homotrimers. Mixed FFI/FII trimers
    remain explicit alternatives. CarA/CarB require joint function without forcing
    a universal 2:2 or 4:4 assembly. Native ArgG identity frame was inaccessible and
    ArgH denotes a polypeptide; no invented complex identity or reaction RELATED-TO
    exact match is introduced.
  accessed_at: '2026-12-12T05:04:30Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: MetaCyc:ARGSYN-PWY; RHEA:24292; RHEA:24293; RHEA:14629; RHEA:14630; RHEA:21588;
    RHEA:21590; RHEA:18049; RHEA:18051; RHEA:15941; RHEA:15942; RHEA:19513; RHEA:19514;
    RHEA:10932; RHEA:10933; RHEA:24020; RHEA:24021; RHEA:18634; RHEA:18633; UniProtKB:P00968;
    UniProtKB:P04391; UniProtKB:P06960; UniProtKB:P0A6C5; UniProtKB:P0A6C8; UniProtKB:P0A6E4;
    UniProtKB:P0A6F1; UniProtKB:P11446; UniProtKB:P11447; UniProtKB:P18335; UniProtKB:P23908;
    MetaCyc:PPI; MetaCyc:GLUTORN-PWY; MetaCyc:ACETYLGLUTKIN-RXN; MetaCyc:CARBPSYN-RXN;
    MetaCyc:ARGSUCCINLYA-RXN; MetaCyc:ACETYLORNTRANSAM-RXN; MetaCyc:ARGSUCCINSYN-RXN;
    MetaCyc:ACETYLORNDEACET-RXN; MetaCyc:N-ACETYLGLUTPREDUCT-RXN; MetaCyc:ORNCARBAMTRANSFER-RXN;
    MetaCyc:N-ACETYLTRANSFER-RXN; PMID:25243376; PMID:30638812; PMID:1551850; PMID:22459917;
    PMID:10393305; PMID:10074354; MetaCyc:N-ACETYLTRANSFER-CPLX; MetaCyc:N-ACETYLTRANSFER-ENZRXN;
    MetaCyc:REG0-6950; MetaCyc:ACETYLGLUTKIN-CPLX; MetaCyc:ACETYLGLUTKIN-ENZRXN; MetaCyc:MG+2;
    MetaCyc:N-ACETYLGLUTPREDUCT-ENZRXN; MetaCyc:ACETYLORNTRANSAM-ENZRXN; UniProtKB:P77581;
    UniProtKB:P22256; UniProtKB:P50457; MetaCyc:ACETYLORNDEACET-CPLX; MetaCyc:ACETYLORNDEACET-ENZRXN;
    MetaCyc:REG0-8090; MetaCyc:N-ACETYLTRANSFER-MONOMER; MetaCyc:ACETYLGLUTKIN-MONOMER;
    MetaCyc:N-ACETYLGLUTPREDUCT-MONOMER; MetaCyc:ACETYLORNTRANSAM-MONOMER; MetaCyc:ACETYLORNDEACET-MONOMER;
    PMID:4944634; PMID:9174345; MetaCyc:CARBPSYN-LARGE; MetaCyc:CARBPSYN-SMALL; MetaCyc:CHAINI-MONOMER;
    MetaCyc:CHAINF-MONOMER; MetaCyc:ARGSUCCINLYA-MONOMER; PMID:4558857; PMID:340922;
    PMID:7048313; PMID:789338; PMID:11738042; PMID:11809762; PMID:15502303; MetaCyc:ORNCARBAMTRANSFERI-CPLX;
    MetaCyc:ORNCARBAMTRANSFERI-ENZRXN; MetaCyc:ORNCARBAMTRANSFERF-CPLX; MetaCyc:ORNCARBAMTRANSFERF-ENZRXN;
    MetaCyc:CARBPSYN-CPLX; MetaCyc:ARGSUCCINLYA-ENZRXN
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Original ArgI/ArgF 1972 PDF supports three-chain homotrimers and mixed
    trimers, with excess-crosslinking hexamers recognized as artifacts. Original CPS1971
    scans and CPS1997 author PDF distinguish functional heterodimer, conditional higher
    assembly and a hypothetical tunnel. Exact previously inspected ArgA, ArgE and
    aminotransferase evidence is reused with verified hashes and ARGSYN-specific context.
    Genomic MG1655 H15Y, purified BL21 ArgA, W3110 genetic rescue, reverse ACOAT assays
    and metal-loaded ArgE preparations remain separate.
  accessed_at: '2026-12-12T05:04:30Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: MetaCyc:ARGSYN-PWY; RHEA:24292; RHEA:24293; RHEA:14629; RHEA:14630; RHEA:21588;
    RHEA:21590; RHEA:18049; RHEA:18051; RHEA:15941; RHEA:15942; RHEA:19513; RHEA:19514;
    RHEA:10932; RHEA:10933; RHEA:24020; RHEA:24021; RHEA:18634; RHEA:18633; UniProtKB:P00968;
    UniProtKB:P04391; UniProtKB:P06960; UniProtKB:P0A6C5; UniProtKB:P0A6C8; UniProtKB:P0A6E4;
    UniProtKB:P0A6F1; UniProtKB:P11446; UniProtKB:P11447; UniProtKB:P18335; UniProtKB:P23908;
    MetaCyc:PPI; MetaCyc:GLUTORN-PWY; MetaCyc:ACETYLGLUTKIN-RXN; MetaCyc:CARBPSYN-RXN;
    MetaCyc:ARGSUCCINLYA-RXN; MetaCyc:ACETYLORNTRANSAM-RXN; MetaCyc:ARGSUCCINSYN-RXN;
    MetaCyc:ACETYLORNDEACET-RXN; MetaCyc:N-ACETYLGLUTPREDUCT-RXN; MetaCyc:ORNCARBAMTRANSFER-RXN;
    MetaCyc:N-ACETYLTRANSFER-RXN; PMID:25243376; PMID:30638812; PMID:1551850; PMID:22459917;
    PMID:10393305; PMID:10074354; MetaCyc:N-ACETYLTRANSFER-CPLX; MetaCyc:N-ACETYLTRANSFER-ENZRXN;
    MetaCyc:REG0-6950; MetaCyc:ACETYLGLUTKIN-CPLX; MetaCyc:ACETYLGLUTKIN-ENZRXN; MetaCyc:MG+2;
    MetaCyc:N-ACETYLGLUTPREDUCT-ENZRXN; MetaCyc:ACETYLORNTRANSAM-ENZRXN; UniProtKB:P77581;
    UniProtKB:P22256; UniProtKB:P50457; MetaCyc:ACETYLORNDEACET-CPLX; MetaCyc:ACETYLORNDEACET-ENZRXN;
    MetaCyc:REG0-8090; MetaCyc:N-ACETYLTRANSFER-MONOMER; MetaCyc:ACETYLGLUTKIN-MONOMER;
    MetaCyc:N-ACETYLGLUTPREDUCT-MONOMER; MetaCyc:ACETYLORNTRANSAM-MONOMER; MetaCyc:ACETYLORNDEACET-MONOMER;
    PMID:4944634; PMID:9174345; MetaCyc:CARBPSYN-LARGE; MetaCyc:CARBPSYN-SMALL; MetaCyc:CHAINI-MONOMER;
    MetaCyc:CHAINF-MONOMER; MetaCyc:ARGSUCCINLYA-MONOMER; PMID:4558857; PMID:340922;
    PMID:7048313; PMID:789338; PMID:11738042; PMID:11809762; PMID:15502303; MetaCyc:ORNCARBAMTRANSFERI-CPLX;
    MetaCyc:ORNCARBAMTRANSFERI-ENZRXN; MetaCyc:ORNCARBAMTRANSFERF-CPLX; MetaCyc:ORNCARBAMTRANSFERF-ENZRXN;
    MetaCyc:CARBPSYN-CPLX; MetaCyc:ARGSUCCINLYA-ENZRXN
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: ArgG and ArgH structural studies, ArgB full Methods and some historical
    activity studies remain abstract-only. ArgG donor/host and full ArgH preparation
    identity remain unresolved. ArgD assembly is not grounded in the historical likely-SerC
    preparation. PuuE rescue requires expression or suppressor context. ArgE glutathione
    retains HAMAP inference; an assay additive does not prove necessity. Mixed OTC
    trimers are described without unsupported complex identifiers. No complete cellular
    flux, universal assembly population or native metal occupancy is established.
  accessed_at: '2026-12-12T05:04:30Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/l-arginine-biosynthesis-i.yaml; pages/records/MetaCyc_ARGSYN-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T05:04:30Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 109 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/arginine-biosynthesis-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T05:04:30Z'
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
  summary: Ten original exact native protein mappings remain within the ARGSYN pathway
    context. Five source-defined assemblies distinguish conditional ArgA hexamer,
    ArgB and ArgE dimers, and separate ArgI/ArgF homotrimers. Mixed FFI/FII trimers
    remain explicit alternatives. CarA/CarB require joint function without forcing
    a universal 2:2 or 4:4 assembly. Native ArgG identity frame was inaccessible and
    ArgH denotes a polypeptide; no invented complex identity or reaction RELATED-TO
    exact match is introduced.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:ARGSYN-PWY
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Nine reactions and 47 formal material roles independently balance against
    Rhea142 and ChEBI255. Four top-level reactions and the explicitly nested five-step
    ornithine route connect through eight material handoffs. Nine pathway memberships
    distinguish direct from nested membership. Native diphosphate has an inconsistent
    neutral-parent ChEBI cross-reference; its exact InChI supports the graph diphosphate(3-)
    entity. Equation normalization is distinct from measured physiological protonation
    or flux.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:ARGSYN-PWY
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: Original ArgI/ArgF 1972 PDF supports three-chain homotrimers and mixed
    trimers, with excess-crosslinking hexamers recognized as artifacts. Original CPS1971
    scans and CPS1997 author PDF distinguish functional heterodimer, conditional higher
    assembly and a hypothetical tunnel. Exact previously inspected ArgA, ArgE and
    aminotransferase evidence is reused with verified hashes and ARGSYN-specific context.
    Genomic MG1655 H15Y, purified BL21 ArgA, W3110 genetic rescue, reverse ACOAT assays
    and metal-loaded ArgE preparations remain separate.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:ARGSYN-PWY
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All 91 original edges have explicit dispositions, producing 109 scoped
    edges. Nine memberships, five assembly memberships, ArgB magnesium and three subsidiary
    aminotransferase activities extend the native graph. All ten original mapping
    pairs retain identity and refreshed locators. Native pathway, reaction, component,
    chemical and regulator evidence was selectively inspected; unsupported extra activities,
    fixed CPS stoichiometry and ambiguous new identifiers are excluded.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Ten original exact native protein mappings remain within the ARGSYN pathway
      context. Five source-defined assemblies distinguish conditional ArgA hexamer,
      ArgB and ArgE dimers, and separate ArgI/ArgF homotrimers. Mixed FFI/FII trimers
      remain explicit alternatives. CarA/CarB require joint function without forcing
      a universal 2:2 or 4:4 assembly. Native ArgG identity frame was inaccessible
      and ArgH denotes a polypeptide; no invented complex identity or reaction RELATED-TO
      exact match is introduced.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Nine reactions and 47 formal material roles independently balance against
      Rhea142 and ChEBI255. Four top-level reactions and the explicitly nested five-step
      ornithine route connect through eight material handoffs. Nine pathway memberships
      distinguish direct from nested membership. Native diphosphate has an inconsistent
      neutral-parent ChEBI cross-reference; its exact InChI supports the graph diphosphate(3-)
      entity. Equation normalization is distinct from measured physiological protonation
      or flux.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 91 original edges have explicit dispositions, producing 109 scoped
      edges. Nine memberships, five assembly memberships, ArgB magnesium and three
      subsidiary aminotransferase activities extend the native graph. All ten original
      mapping pairs retain identity and refreshed locators. Native pathway, reaction,
      component, chemical and regulator evidence was selectively inspected; unsupported
      extra activities, fixed CPS stoichiometry and ambiguous new identifiers are
      excluded.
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
  - MetaCyc:ARGSYN-PWY
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: ArgG and ArgH structural studies, ArgB full Methods and some historical
    activity studies remain abstract-only. ArgG donor/host and full ArgH preparation
    identity remain unresolved. ArgD assembly is not grounded in the historical likely-SerC
    preparation. PuuE rescue requires expression or suppressor context. ArgE glutathione
    retains HAMAP inference; an assay additive does not prove necessity. Mixed OTC
    trimers are described without unsupported complex identifiers. No complete cellular
    flux, universal assembly population or native metal occupancy is established.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:ARGSYN-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:ARGSYN-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- ArgG and ArgH structural studies, ArgB full Methods and some historical activity
  studies remain abstract-only. ArgG donor/host and full ArgH preparation identity
  remain unresolved. ArgD assembly is not grounded in the historical likely-SerC preparation.
  PuuE rescue requires expression or suppressor context. ArgE glutathione retains
  HAMAP inference; an assay additive does not prove necessity. Mixed OTC trimers are
  described without unsupported complex identifiers. No complete cellular flux, universal
  assembly population or native metal occupancy is established.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. All 176 baseline
  edges have explicit dispositions, producing 207 scoped edges. Nineteen equations
  and 89 material roles independently balance; seventeen handoffs, seven assembly
  memberships and nineteen pathway memberships are supported. Native microspecies
  discrepancies, conditional assemblies, partner-dependent catalysis and source-specific
  constructs are explicit. Primary original text, selected visual readings, abstracts
  and inferred annotations retain distinct scopes.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
