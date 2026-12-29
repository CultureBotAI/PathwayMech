# Scientific self-review of E. coli histidine biosynthesis

- Review: 20261212T050430Z-histidine-biosynthesis-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T04:06:05Z
- Finished UTC: 2026-12-12T05:04:30Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

98 evidence-scoped edges retain exact source chemistry and qualify catalysis, inhibition and assembly by experimental preparation; source-access and physiological limits remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 774a12b4424f94193cef56a8c8a25c110f2f08fe.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:HISTSYN-PWY | data/pathways/l-histidine-biosynthesis.yaml | maintained | L-histidine biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:HISTSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:HISTSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:HISTSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:HISTSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:HISTSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:HISTSYN-PWY | ========== 8251 passed, 3 skipped, 12 warnings in 3399.14s (0:56:39) =========== |
| just lint | passed | True | MetaCyc:HISTSYN-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:HISTSYN-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:HISTSYN-PWY | Eighteen original mapping pairs retained with refreshed native locators. All unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch54/kgx | passed | True | MetaCyc:HISTSYN-PWY | All 98 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:HISTSYN-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:HISTSYN-PWY.

Eight native exact K-12 protein mappings distinguish reference identities from experimental constructs. HisG active dimer and inhibitor-associated hexamer are conditional states; HisC has a source-defined homodimer. HisH/HisF require 1:1 cooperation, while HisD is dimeric with both chains contributing active-site context. O157:H7 Q9S5G5 isolated HisB N-domain structures do not establish full-length K-12 P06987 assembly or metal occupancy.

### Balanced chemistry and material handoffs

graph: supported. Targets: MetaCyc:HISTSYN-PWY.

Ten directed net equations and 42 material roles independently balance against Rhea142 and ChEBI255, with nine exact handoffs and ten memberships. Native PR-ATP(5-) differs from Rhea PR-ATP(6-); connectivity and stereochemistry match after explicit one-proton normalization in HisG and PR-ATP hydrolysis. The diphosphate neutral-parent cross-reference is corrected by its exact ionic InChI. HisD component reactions have no direct EC cross-reference: retained EC1.1.1.23 edges are qualified overall-enzyme classifications supported by native decomposition and UniProt overall RHEA:20641.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: MetaCyc:HISTSYN-PWY.

Complete original HisHF2001 and HisD2002 article bodies, Methods, tables and captions were read; figure pixels were not inspected. HisHF mixing recipe 1.5:1 is distinct from the approximately 1:1 titration, and high-glutamine ammonia contamination is controlled separately. HisD MC1061 donor, DL41 host, cleaved GST with residual Gly-Ser-His, SeMet crystals and concentrated DLS preparation remain explicit. Four original RCSB structure entries and their polymer/assembly objects were read in targeted scope. Other primary sources remain abstract-level, including HisG coupled PR-ATP pyrophosphohydrolase kinetics.

### Source and graph coverage

completeness: supported. Targets: MetaCyc:HISTSYN-PWY.

All 85 original edges have explicit dispositions, producing 98 scoped edges. Ten native memberships, two exact assembly memberships and PR-ATP product inhibition are added. Eight mapping pairs retain exact identity. HisI pyrophosphatase complementation and inferred cyclohydrolase evidence remain distinct. HisA Thermotoga mutagenesis is not transferred to E. coli. HisHF AICAR is a purine branch product; HisD histidinal is a formal enzyme-retained intermediate, without a claim of free release or proven intersubunit transfer.

### Remaining source and physiological limits

evidence: unknown. Targets: MetaCyc:HISTSYN-PWY.

HisG full kinetic Methods, HisC full structural papers, historical HisB cloning and HisA comparative experiments remain abstract-only. Native HisHF and HisD lack an unambiguous accepted complex label, so scoped partner-dependent protein contributions are retained. Full-length K-12 HisB oligomerization remains unresolved. HisC 1FG7 entry PLP wording and primary-abstract PMP wording remain an unresolved ligand distinction. Earlier E. coli B Mn-dependent HisD activity is separate from the K-12-related Zn structural preparation. Proposed acid/base residues and tunnel mechanisms are not direct kinetic proof; native occupancy and whole-pathway flux remain unmeasured.

### Native and generated agreement

representation: supported. Targets: MetaCyc:HISTSYN-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:HISTSYN-PWY; RHEA:18473; RHEA:18475; RHEA:22828; RHEA:22829; RHEA:20049; RHEA:20050; RHEA:15469; RHEA:15470; RHEA:24793; RHEA:24794; RHEA:11040; RHEA:11041; RHEA:23744; RHEA:23746; RHEA:14465; RHEA:14466; RHEA:33799; RHEA:33800; RHEA:33803; RHEA:33804; PMID:11842181; UniProtKB:P06986; UniProtKB:P06987; UniProtKB:P06988; UniProtKB:P06989; UniProtKB:P10371; UniProtKB:P60595; UniProtKB:P60664; UniProtKB:P60757; MetaCyc:PHOSPHORIBOSYL-ATP; MetaCyc:PPI; MetaCyc:HISTCYCLOHYD-RXN; MetaCyc:HISTPRATPHYD-RXN; MetaCyc:ATPPHOSPHORIBOSYLTRANS-RXN; MetaCyc:IMIDPHOSDEHYD-RXN; MetaCyc:HISTAMINOTRANS-RXN; MetaCyc:HISTIDPHOS-RXN; MetaCyc:GLUTAMIDOTRANS-RXN; MetaCyc:HISTALDEHYD-RXN; MetaCyc:HISTOLDEHYD-RXN; MetaCyc:PRIBFAICARPISOM-RXN; MetaCyc:HISTDEHYD-CPLX; MetaCyc:HISTPHOSTRANS-MONOMER; MetaCyc:IMIDPHOSPHADEHYDHISTIDPHOSPHA-MONOMER; MetaCyc:HISTDEHYD-MONOMER; MetaCyc:HISTCYCLOPRATPPHOS; MetaCyc:PRIBFAICARPISOM-MONOMER; MetaCyc:GLUTAMIDOTRANS-MONOMER; MetaCyc:CYCLASE-MONOMER; MetaCyc:ATPPHOSRIBOSTRANS-MONOMER; PMID:11208798; PMID:8494895; PMID:7042909; PMID:14741209; PMID:781521; PMID:16966333; PMID:11294630; PMID:11518529; PMID:2999081; PMID:6284708; PMID:12356303; MetaCyc:CPLX0-7614; MetaCyc:ENZRXN0-6423; MetaCyc:HISTPRATPHYD-ENZRXN; MetaCyc:HISTCYCLOHYD-ENZRXN; MetaCyc:PRIBFAICARPISOM-ENZRXN; MetaCyc:IMIDPHOSDEHYD-ENZRXN; MetaCyc:HISTIDPHOS-ENZRXN; MetaCyc:GLUTAMIDOTRANS-CPLX; MetaCyc:GLUTAMIDOTRANS-ENZRXN; MetaCyc:HISTPHOSTRANS-CPLX; MetaCyc:HISTAMINOTRANS-ENZRXN; MetaCyc:HISTOLDEHYD-ENZRXN; MetaCyc:HISTALDEHYD-ENZRXN; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Ten directed net equations and 42 material roles independently balance against Rhea142 and ChEBI255, with nine exact handoffs and ten memberships. Native PR-ATP(5-) differs from Rhea PR-ATP(6-); connectivity and stereochemistry match after explicit one-proton normalization in HisG and PR-ATP hydrolysis. The diphosphate neutral-parent cross-reference is corrected by its exact ionic InChI. HisD component reactions have no direct EC cross-reference: retained EC1.1.1.23 edges are qualified overall-enzyme classifications supported by native decomposition and UniProt overall RHEA:20641. |
| identity | MetaCyc:HISTSYN-PWY; RHEA:18473; RHEA:18475; RHEA:22828; RHEA:22829; RHEA:20049; RHEA:20050; RHEA:15469; RHEA:15470; RHEA:24793; RHEA:24794; RHEA:11040; RHEA:11041; RHEA:23744; RHEA:23746; RHEA:14465; RHEA:14466; RHEA:33799; RHEA:33800; RHEA:33803; RHEA:33804; PMID:11842181; UniProtKB:P06986; UniProtKB:P06987; UniProtKB:P06988; UniProtKB:P06989; UniProtKB:P10371; UniProtKB:P60595; UniProtKB:P60664; UniProtKB:P60757; MetaCyc:PHOSPHORIBOSYL-ATP; MetaCyc:PPI; MetaCyc:HISTCYCLOHYD-RXN; MetaCyc:HISTPRATPHYD-RXN; MetaCyc:ATPPHOSPHORIBOSYLTRANS-RXN; MetaCyc:IMIDPHOSDEHYD-RXN; MetaCyc:HISTAMINOTRANS-RXN; MetaCyc:HISTIDPHOS-RXN; MetaCyc:GLUTAMIDOTRANS-RXN; MetaCyc:HISTALDEHYD-RXN; MetaCyc:HISTOLDEHYD-RXN; MetaCyc:PRIBFAICARPISOM-RXN; MetaCyc:HISTDEHYD-CPLX; MetaCyc:HISTPHOSTRANS-MONOMER; MetaCyc:IMIDPHOSPHADEHYDHISTIDPHOSPHA-MONOMER; MetaCyc:HISTDEHYD-MONOMER; MetaCyc:HISTCYCLOPRATPPHOS; MetaCyc:PRIBFAICARPISOM-MONOMER; MetaCyc:GLUTAMIDOTRANS-MONOMER; MetaCyc:CYCLASE-MONOMER; MetaCyc:ATPPHOSRIBOSTRANS-MONOMER; PMID:11208798; PMID:8494895; PMID:7042909; PMID:14741209; PMID:781521; PMID:16966333; PMID:11294630; PMID:11518529; PMID:2999081; PMID:6284708; PMID:12356303; MetaCyc:CPLX0-7614; MetaCyc:ENZRXN0-6423; MetaCyc:HISTPRATPHYD-ENZRXN; MetaCyc:HISTCYCLOHYD-ENZRXN; MetaCyc:PRIBFAICARPISOM-ENZRXN; MetaCyc:IMIDPHOSDEHYD-ENZRXN; MetaCyc:HISTIDPHOS-ENZRXN; MetaCyc:GLUTAMIDOTRANS-CPLX; MetaCyc:GLUTAMIDOTRANS-ENZRXN; MetaCyc:HISTPHOSTRANS-CPLX; MetaCyc:HISTAMINOTRANS-ENZRXN; MetaCyc:HISTOLDEHYD-ENZRXN; MetaCyc:HISTALDEHYD-ENZRXN; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Eight native exact K-12 protein mappings distinguish reference identities from experimental constructs. HisG active dimer and inhibitor-associated hexamer are conditional states; HisC has a source-defined homodimer. HisH/HisF require 1:1 cooperation, while HisD is dimeric with both chains contributing active-site context. O157:H7 Q9S5G5 isolated HisB N-domain structures do not establish full-length K-12 P06987 assembly or metal occupancy. |
| primary | MetaCyc:HISTSYN-PWY; RHEA:18473; RHEA:18475; RHEA:22828; RHEA:22829; RHEA:20049; RHEA:20050; RHEA:15469; RHEA:15470; RHEA:24793; RHEA:24794; RHEA:11040; RHEA:11041; RHEA:23744; RHEA:23746; RHEA:14465; RHEA:14466; RHEA:33799; RHEA:33800; RHEA:33803; RHEA:33804; PMID:11842181; UniProtKB:P06986; UniProtKB:P06987; UniProtKB:P06988; UniProtKB:P06989; UniProtKB:P10371; UniProtKB:P60595; UniProtKB:P60664; UniProtKB:P60757; MetaCyc:PHOSPHORIBOSYL-ATP; MetaCyc:PPI; MetaCyc:HISTCYCLOHYD-RXN; MetaCyc:HISTPRATPHYD-RXN; MetaCyc:ATPPHOSPHORIBOSYLTRANS-RXN; MetaCyc:IMIDPHOSDEHYD-RXN; MetaCyc:HISTAMINOTRANS-RXN; MetaCyc:HISTIDPHOS-RXN; MetaCyc:GLUTAMIDOTRANS-RXN; MetaCyc:HISTALDEHYD-RXN; MetaCyc:HISTOLDEHYD-RXN; MetaCyc:PRIBFAICARPISOM-RXN; MetaCyc:HISTDEHYD-CPLX; MetaCyc:HISTPHOSTRANS-MONOMER; MetaCyc:IMIDPHOSPHADEHYDHISTIDPHOSPHA-MONOMER; MetaCyc:HISTDEHYD-MONOMER; MetaCyc:HISTCYCLOPRATPPHOS; MetaCyc:PRIBFAICARPISOM-MONOMER; MetaCyc:GLUTAMIDOTRANS-MONOMER; MetaCyc:CYCLASE-MONOMER; MetaCyc:ATPPHOSRIBOSTRANS-MONOMER; PMID:11208798; PMID:8494895; PMID:7042909; PMID:14741209; PMID:781521; PMID:16966333; PMID:11294630; PMID:11518529; PMID:2999081; PMID:6284708; PMID:12356303; MetaCyc:CPLX0-7614; MetaCyc:ENZRXN0-6423; MetaCyc:HISTPRATPHYD-ENZRXN; MetaCyc:HISTCYCLOHYD-ENZRXN; MetaCyc:PRIBFAICARPISOM-ENZRXN; MetaCyc:IMIDPHOSDEHYD-ENZRXN; MetaCyc:HISTIDPHOS-ENZRXN; MetaCyc:GLUTAMIDOTRANS-CPLX; MetaCyc:GLUTAMIDOTRANS-ENZRXN; MetaCyc:HISTPHOSTRANS-CPLX; MetaCyc:HISTAMINOTRANS-ENZRXN; MetaCyc:HISTOLDEHYD-ENZRXN; MetaCyc:HISTALDEHYD-ENZRXN; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Complete original HisHF2001 and HisD2002 article bodies, Methods, tables and captions were read; figure pixels were not inspected. HisHF mixing recipe 1.5:1 is distinct from the approximately 1:1 titration, and high-glutamine ammonia contamination is controlled separately. HisD MC1061 donor, DL41 host, cleaved GST with residual Gly-Ser-His, SeMet crystals and concentrated DLS preparation remain explicit. Four original RCSB structure entries and their polymer/assembly objects were read in targeted scope. Other primary sources remain abstract-level, including HisG coupled PR-ATP pyrophosphohydrolase kinetics. |
| boundaries | MetaCyc:HISTSYN-PWY; RHEA:18473; RHEA:18475; RHEA:22828; RHEA:22829; RHEA:20049; RHEA:20050; RHEA:15469; RHEA:15470; RHEA:24793; RHEA:24794; RHEA:11040; RHEA:11041; RHEA:23744; RHEA:23746; RHEA:14465; RHEA:14466; RHEA:33799; RHEA:33800; RHEA:33803; RHEA:33804; PMID:11842181; UniProtKB:P06986; UniProtKB:P06987; UniProtKB:P06988; UniProtKB:P06989; UniProtKB:P10371; UniProtKB:P60595; UniProtKB:P60664; UniProtKB:P60757; MetaCyc:PHOSPHORIBOSYL-ATP; MetaCyc:PPI; MetaCyc:HISTCYCLOHYD-RXN; MetaCyc:HISTPRATPHYD-RXN; MetaCyc:ATPPHOSPHORIBOSYLTRANS-RXN; MetaCyc:IMIDPHOSDEHYD-RXN; MetaCyc:HISTAMINOTRANS-RXN; MetaCyc:HISTIDPHOS-RXN; MetaCyc:GLUTAMIDOTRANS-RXN; MetaCyc:HISTALDEHYD-RXN; MetaCyc:HISTOLDEHYD-RXN; MetaCyc:PRIBFAICARPISOM-RXN; MetaCyc:HISTDEHYD-CPLX; MetaCyc:HISTPHOSTRANS-MONOMER; MetaCyc:IMIDPHOSPHADEHYDHISTIDPHOSPHA-MONOMER; MetaCyc:HISTDEHYD-MONOMER; MetaCyc:HISTCYCLOPRATPPHOS; MetaCyc:PRIBFAICARPISOM-MONOMER; MetaCyc:GLUTAMIDOTRANS-MONOMER; MetaCyc:CYCLASE-MONOMER; MetaCyc:ATPPHOSRIBOSTRANS-MONOMER; PMID:11208798; PMID:8494895; PMID:7042909; PMID:14741209; PMID:781521; PMID:16966333; PMID:11294630; PMID:11518529; PMID:2999081; PMID:6284708; PMID:12356303; MetaCyc:CPLX0-7614; MetaCyc:ENZRXN0-6423; MetaCyc:HISTPRATPHYD-ENZRXN; MetaCyc:HISTCYCLOHYD-ENZRXN; MetaCyc:PRIBFAICARPISOM-ENZRXN; MetaCyc:IMIDPHOSDEHYD-ENZRXN; MetaCyc:HISTIDPHOS-ENZRXN; MetaCyc:GLUTAMIDOTRANS-CPLX; MetaCyc:GLUTAMIDOTRANS-ENZRXN; MetaCyc:HISTPHOSTRANS-CPLX; MetaCyc:HISTAMINOTRANS-ENZRXN; MetaCyc:HISTOLDEHYD-ENZRXN; MetaCyc:HISTALDEHYD-ENZRXN; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | HisG full kinetic Methods, HisC full structural papers, historical HisB cloning and HisA comparative experiments remain abstract-only. Native HisHF and HisD lack an unambiguous accepted complex label, so scoped partner-dependent protein contributions are retained. Full-length K-12 HisB oligomerization remains unresolved. HisC 1FG7 entry PLP wording and primary-abstract PMP wording remain an unresolved ligand distinction. Earlier E. coli B Mn-dependent HisD activity is separate from the K-12-related Zn structural preparation. Proposed acid/base residues and tunnel mechanisms are not direct kinetic proof; native occupancy and whole-pathway flux remain unmeasured. |
| projection | data/pathways/l-histidine-biosynthesis.yaml; pages/records/MetaCyc_HISTSYN-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 98 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/histidine-biosynthesis-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- HisG full kinetic Methods, HisC full structural papers, historical HisB cloning and HisA comparative experiments remain abstract-only. Native HisHF and HisD lack an unambiguous accepted complex label, so scoped partner-dependent protein contributions are retained. Full-length K-12 HisB oligomerization remains unresolved. HisC 1FG7 entry PLP wording and primary-abstract PMP wording remain an unresolved ligand distinction. Earlier E. coli B Mn-dependent HisD activity is separate from the K-12-related Zn structural preparation. Proposed acid/base residues and tunnel mechanisms are not direct kinetic proof; native occupancy and whole-pathway flux remain unmeasured.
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
review_id: 20261212T050430Z-histidine-biosynthesis-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of E. coli histidine biosynthesis
started_at: '2026-12-12T04:06:05Z'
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
summary: 98 evidence-scoped edges retain exact source chemistry and qualify catalysis,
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
  - path: data/pathways/l-histidine-biosynthesis.yaml
    sha256: dc5ef51c91348bf2c01fbbefb340a637b4a1cae8a9c5549147e4ac978be6eb46
    role: target
  - path: research/causal_graphs/2026-12-10/fifty-fourth-batch-authority-additions.json
    sha256: fc905ac735ebcd195f7e7ea8c998bcb63e246543c1852166b5dadaf580233150
    role: context
  - path: research/causal_graphs/2026-12-10/histidine-biosynthesis-sources.json
    sha256: 8ab6d8299c7f3f6855e34c3d64afec164fe4c793d0e29b3932fce0cb3a6b0377
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:HISTSYN-PWY
  path: data/pathways/l-histidine-biosynthesis.yaml
  label: L-histidine biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-histidine-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:HISTSYN-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:HISTSYN-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:HISTSYN-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:HISTSYN-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:HISTSYN-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:HISTSYN-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 3399.14s (0:56:39) ===========
  target_ids:
  - MetaCyc:HISTSYN-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:HISTSYN-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:HISTSYN-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Eighteen original mapping pairs retained with refreshed native locators.
    All unrelated parsed export rows preserved.
  target_ids:
  - MetaCyc:HISTSYN-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch54/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch54/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 98 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:HISTSYN-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:HISTSYN-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:HISTSYN-PWY; RHEA:18473; RHEA:18475; RHEA:22828; RHEA:22829;
    RHEA:20049; RHEA:20050; RHEA:15469; RHEA:15470; RHEA:24793; RHEA:24794; RHEA:11040;
    RHEA:11041; RHEA:23744; RHEA:23746; RHEA:14465; RHEA:14466; RHEA:33799; RHEA:33800;
    RHEA:33803; RHEA:33804; PMID:11842181; UniProtKB:P06986; UniProtKB:P06987; UniProtKB:P06988;
    UniProtKB:P06989; UniProtKB:P10371; UniProtKB:P60595; UniProtKB:P60664; UniProtKB:P60757;
    MetaCyc:PHOSPHORIBOSYL-ATP; MetaCyc:PPI; MetaCyc:HISTCYCLOHYD-RXN; MetaCyc:HISTPRATPHYD-RXN;
    MetaCyc:ATPPHOSPHORIBOSYLTRANS-RXN; MetaCyc:IMIDPHOSDEHYD-RXN; MetaCyc:HISTAMINOTRANS-RXN;
    MetaCyc:HISTIDPHOS-RXN; MetaCyc:GLUTAMIDOTRANS-RXN; MetaCyc:HISTALDEHYD-RXN; MetaCyc:HISTOLDEHYD-RXN;
    MetaCyc:PRIBFAICARPISOM-RXN; MetaCyc:HISTDEHYD-CPLX; MetaCyc:HISTPHOSTRANS-MONOMER;
    MetaCyc:IMIDPHOSPHADEHYDHISTIDPHOSPHA-MONOMER; MetaCyc:HISTDEHYD-MONOMER; MetaCyc:HISTCYCLOPRATPPHOS;
    MetaCyc:PRIBFAICARPISOM-MONOMER; MetaCyc:GLUTAMIDOTRANS-MONOMER; MetaCyc:CYCLASE-MONOMER;
    MetaCyc:ATPPHOSRIBOSTRANS-MONOMER; PMID:11208798; PMID:8494895; PMID:7042909;
    PMID:14741209; PMID:781521; PMID:16966333; PMID:11294630; PMID:11518529; PMID:2999081;
    PMID:6284708; PMID:12356303; MetaCyc:CPLX0-7614; MetaCyc:ENZRXN0-6423; MetaCyc:HISTPRATPHYD-ENZRXN;
    MetaCyc:HISTCYCLOHYD-ENZRXN; MetaCyc:PRIBFAICARPISOM-ENZRXN; MetaCyc:IMIDPHOSDEHYD-ENZRXN;
    MetaCyc:HISTIDPHOS-ENZRXN; MetaCyc:GLUTAMIDOTRANS-CPLX; MetaCyc:GLUTAMIDOTRANS-ENZRXN;
    MetaCyc:HISTPHOSTRANS-CPLX; MetaCyc:HISTAMINOTRANS-ENZRXN; MetaCyc:HISTOLDEHYD-ENZRXN;
    MetaCyc:HISTALDEHYD-ENZRXN
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: 'Ten directed net equations and 42 material roles independently balance
    against Rhea142 and ChEBI255, with nine exact handoffs and ten memberships. Native
    PR-ATP(5-) differs from Rhea PR-ATP(6-); connectivity and stereochemistry match
    after explicit one-proton normalization in HisG and PR-ATP hydrolysis. The diphosphate
    neutral-parent cross-reference is corrected by its exact ionic InChI. HisD component
    reactions have no direct EC cross-reference: retained EC1.1.1.23 edges are qualified
    overall-enzyme classifications supported by native decomposition and UniProt overall
    RHEA:20641.'
  accessed_at: '2026-12-12T05:04:30Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc:HISTSYN-PWY; RHEA:18473; RHEA:18475; RHEA:22828; RHEA:22829;
    RHEA:20049; RHEA:20050; RHEA:15469; RHEA:15470; RHEA:24793; RHEA:24794; RHEA:11040;
    RHEA:11041; RHEA:23744; RHEA:23746; RHEA:14465; RHEA:14466; RHEA:33799; RHEA:33800;
    RHEA:33803; RHEA:33804; PMID:11842181; UniProtKB:P06986; UniProtKB:P06987; UniProtKB:P06988;
    UniProtKB:P06989; UniProtKB:P10371; UniProtKB:P60595; UniProtKB:P60664; UniProtKB:P60757;
    MetaCyc:PHOSPHORIBOSYL-ATP; MetaCyc:PPI; MetaCyc:HISTCYCLOHYD-RXN; MetaCyc:HISTPRATPHYD-RXN;
    MetaCyc:ATPPHOSPHORIBOSYLTRANS-RXN; MetaCyc:IMIDPHOSDEHYD-RXN; MetaCyc:HISTAMINOTRANS-RXN;
    MetaCyc:HISTIDPHOS-RXN; MetaCyc:GLUTAMIDOTRANS-RXN; MetaCyc:HISTALDEHYD-RXN; MetaCyc:HISTOLDEHYD-RXN;
    MetaCyc:PRIBFAICARPISOM-RXN; MetaCyc:HISTDEHYD-CPLX; MetaCyc:HISTPHOSTRANS-MONOMER;
    MetaCyc:IMIDPHOSPHADEHYDHISTIDPHOSPHA-MONOMER; MetaCyc:HISTDEHYD-MONOMER; MetaCyc:HISTCYCLOPRATPPHOS;
    MetaCyc:PRIBFAICARPISOM-MONOMER; MetaCyc:GLUTAMIDOTRANS-MONOMER; MetaCyc:CYCLASE-MONOMER;
    MetaCyc:ATPPHOSRIBOSTRANS-MONOMER; PMID:11208798; PMID:8494895; PMID:7042909;
    PMID:14741209; PMID:781521; PMID:16966333; PMID:11294630; PMID:11518529; PMID:2999081;
    PMID:6284708; PMID:12356303; MetaCyc:CPLX0-7614; MetaCyc:ENZRXN0-6423; MetaCyc:HISTPRATPHYD-ENZRXN;
    MetaCyc:HISTCYCLOHYD-ENZRXN; MetaCyc:PRIBFAICARPISOM-ENZRXN; MetaCyc:IMIDPHOSDEHYD-ENZRXN;
    MetaCyc:HISTIDPHOS-ENZRXN; MetaCyc:GLUTAMIDOTRANS-CPLX; MetaCyc:GLUTAMIDOTRANS-ENZRXN;
    MetaCyc:HISTPHOSTRANS-CPLX; MetaCyc:HISTAMINOTRANS-ENZRXN; MetaCyc:HISTOLDEHYD-ENZRXN;
    MetaCyc:HISTALDEHYD-ENZRXN
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Eight native exact K-12 protein mappings distinguish reference identities
    from experimental constructs. HisG active dimer and inhibitor-associated hexamer
    are conditional states; HisC has a source-defined homodimer. HisH/HisF require
    1:1 cooperation, while HisD is dimeric with both chains contributing active-site
    context. O157:H7 Q9S5G5 isolated HisB N-domain structures do not establish full-length
    K-12 P06987 assembly or metal occupancy.
  accessed_at: '2026-12-12T05:04:30Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: MetaCyc:HISTSYN-PWY; RHEA:18473; RHEA:18475; RHEA:22828; RHEA:22829;
    RHEA:20049; RHEA:20050; RHEA:15469; RHEA:15470; RHEA:24793; RHEA:24794; RHEA:11040;
    RHEA:11041; RHEA:23744; RHEA:23746; RHEA:14465; RHEA:14466; RHEA:33799; RHEA:33800;
    RHEA:33803; RHEA:33804; PMID:11842181; UniProtKB:P06986; UniProtKB:P06987; UniProtKB:P06988;
    UniProtKB:P06989; UniProtKB:P10371; UniProtKB:P60595; UniProtKB:P60664; UniProtKB:P60757;
    MetaCyc:PHOSPHORIBOSYL-ATP; MetaCyc:PPI; MetaCyc:HISTCYCLOHYD-RXN; MetaCyc:HISTPRATPHYD-RXN;
    MetaCyc:ATPPHOSPHORIBOSYLTRANS-RXN; MetaCyc:IMIDPHOSDEHYD-RXN; MetaCyc:HISTAMINOTRANS-RXN;
    MetaCyc:HISTIDPHOS-RXN; MetaCyc:GLUTAMIDOTRANS-RXN; MetaCyc:HISTALDEHYD-RXN; MetaCyc:HISTOLDEHYD-RXN;
    MetaCyc:PRIBFAICARPISOM-RXN; MetaCyc:HISTDEHYD-CPLX; MetaCyc:HISTPHOSTRANS-MONOMER;
    MetaCyc:IMIDPHOSPHADEHYDHISTIDPHOSPHA-MONOMER; MetaCyc:HISTDEHYD-MONOMER; MetaCyc:HISTCYCLOPRATPPHOS;
    MetaCyc:PRIBFAICARPISOM-MONOMER; MetaCyc:GLUTAMIDOTRANS-MONOMER; MetaCyc:CYCLASE-MONOMER;
    MetaCyc:ATPPHOSRIBOSTRANS-MONOMER; PMID:11208798; PMID:8494895; PMID:7042909;
    PMID:14741209; PMID:781521; PMID:16966333; PMID:11294630; PMID:11518529; PMID:2999081;
    PMID:6284708; PMID:12356303; MetaCyc:CPLX0-7614; MetaCyc:ENZRXN0-6423; MetaCyc:HISTPRATPHYD-ENZRXN;
    MetaCyc:HISTCYCLOHYD-ENZRXN; MetaCyc:PRIBFAICARPISOM-ENZRXN; MetaCyc:IMIDPHOSDEHYD-ENZRXN;
    MetaCyc:HISTIDPHOS-ENZRXN; MetaCyc:GLUTAMIDOTRANS-CPLX; MetaCyc:GLUTAMIDOTRANS-ENZRXN;
    MetaCyc:HISTPHOSTRANS-CPLX; MetaCyc:HISTAMINOTRANS-ENZRXN; MetaCyc:HISTOLDEHYD-ENZRXN;
    MetaCyc:HISTALDEHYD-ENZRXN
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Complete original HisHF2001 and HisD2002 article bodies, Methods, tables
    and captions were read; figure pixels were not inspected. HisHF mixing recipe
    1.5:1 is distinct from the approximately 1:1 titration, and high-glutamine ammonia
    contamination is controlled separately. HisD MC1061 donor, DL41 host, cleaved
    GST with residual Gly-Ser-His, SeMet crystals and concentrated DLS preparation
    remain explicit. Four original RCSB structure entries and their polymer/assembly
    objects were read in targeted scope. Other primary sources remain abstract-level,
    including HisG coupled PR-ATP pyrophosphohydrolase kinetics.
  accessed_at: '2026-12-12T05:04:30Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: MetaCyc:HISTSYN-PWY; RHEA:18473; RHEA:18475; RHEA:22828; RHEA:22829;
    RHEA:20049; RHEA:20050; RHEA:15469; RHEA:15470; RHEA:24793; RHEA:24794; RHEA:11040;
    RHEA:11041; RHEA:23744; RHEA:23746; RHEA:14465; RHEA:14466; RHEA:33799; RHEA:33800;
    RHEA:33803; RHEA:33804; PMID:11842181; UniProtKB:P06986; UniProtKB:P06987; UniProtKB:P06988;
    UniProtKB:P06989; UniProtKB:P10371; UniProtKB:P60595; UniProtKB:P60664; UniProtKB:P60757;
    MetaCyc:PHOSPHORIBOSYL-ATP; MetaCyc:PPI; MetaCyc:HISTCYCLOHYD-RXN; MetaCyc:HISTPRATPHYD-RXN;
    MetaCyc:ATPPHOSPHORIBOSYLTRANS-RXN; MetaCyc:IMIDPHOSDEHYD-RXN; MetaCyc:HISTAMINOTRANS-RXN;
    MetaCyc:HISTIDPHOS-RXN; MetaCyc:GLUTAMIDOTRANS-RXN; MetaCyc:HISTALDEHYD-RXN; MetaCyc:HISTOLDEHYD-RXN;
    MetaCyc:PRIBFAICARPISOM-RXN; MetaCyc:HISTDEHYD-CPLX; MetaCyc:HISTPHOSTRANS-MONOMER;
    MetaCyc:IMIDPHOSPHADEHYDHISTIDPHOSPHA-MONOMER; MetaCyc:HISTDEHYD-MONOMER; MetaCyc:HISTCYCLOPRATPPHOS;
    MetaCyc:PRIBFAICARPISOM-MONOMER; MetaCyc:GLUTAMIDOTRANS-MONOMER; MetaCyc:CYCLASE-MONOMER;
    MetaCyc:ATPPHOSRIBOSTRANS-MONOMER; PMID:11208798; PMID:8494895; PMID:7042909;
    PMID:14741209; PMID:781521; PMID:16966333; PMID:11294630; PMID:11518529; PMID:2999081;
    PMID:6284708; PMID:12356303; MetaCyc:CPLX0-7614; MetaCyc:ENZRXN0-6423; MetaCyc:HISTPRATPHYD-ENZRXN;
    MetaCyc:HISTCYCLOHYD-ENZRXN; MetaCyc:PRIBFAICARPISOM-ENZRXN; MetaCyc:IMIDPHOSDEHYD-ENZRXN;
    MetaCyc:HISTIDPHOS-ENZRXN; MetaCyc:GLUTAMIDOTRANS-CPLX; MetaCyc:GLUTAMIDOTRANS-ENZRXN;
    MetaCyc:HISTPHOSTRANS-CPLX; MetaCyc:HISTAMINOTRANS-ENZRXN; MetaCyc:HISTOLDEHYD-ENZRXN;
    MetaCyc:HISTALDEHYD-ENZRXN
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: HisG full kinetic Methods, HisC full structural papers, historical HisB
    cloning and HisA comparative experiments remain abstract-only. Native HisHF and
    HisD lack an unambiguous accepted complex label, so scoped partner-dependent protein
    contributions are retained. Full-length K-12 HisB oligomerization remains unresolved.
    HisC 1FG7 entry PLP wording and primary-abstract PMP wording remain an unresolved
    ligand distinction. Earlier E. coli B Mn-dependent HisD activity is separate from
    the K-12-related Zn structural preparation. Proposed acid/base residues and tunnel
    mechanisms are not direct kinetic proof; native occupancy and whole-pathway flux
    remain unmeasured.
  accessed_at: '2026-12-12T05:04:30Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/l-histidine-biosynthesis.yaml; pages/records/MetaCyc_HISTSYN-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T05:04:30Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 98 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/histidine-biosynthesis-sources.json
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
  summary: Eight native exact K-12 protein mappings distinguish reference identities
    from experimental constructs. HisG active dimer and inhibitor-associated hexamer
    are conditional states; HisC has a source-defined homodimer. HisH/HisF require
    1:1 cooperation, while HisD is dimeric with both chains contributing active-site
    context. O157:H7 Q9S5G5 isolated HisB N-domain structures do not establish full-length
    K-12 P06987 assembly or metal occupancy.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:HISTSYN-PWY
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: 'Ten directed net equations and 42 material roles independently balance
    against Rhea142 and ChEBI255, with nine exact handoffs and ten memberships. Native
    PR-ATP(5-) differs from Rhea PR-ATP(6-); connectivity and stereochemistry match
    after explicit one-proton normalization in HisG and PR-ATP hydrolysis. The diphosphate
    neutral-parent cross-reference is corrected by its exact ionic InChI. HisD component
    reactions have no direct EC cross-reference: retained EC1.1.1.23 edges are qualified
    overall-enzyme classifications supported by native decomposition and UniProt overall
    RHEA:20641.'
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:HISTSYN-PWY
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: Complete original HisHF2001 and HisD2002 article bodies, Methods, tables
    and captions were read; figure pixels were not inspected. HisHF mixing recipe
    1.5:1 is distinct from the approximately 1:1 titration, and high-glutamine ammonia
    contamination is controlled separately. HisD MC1061 donor, DL41 host, cleaved
    GST with residual Gly-Ser-His, SeMet crystals and concentrated DLS preparation
    remain explicit. Four original RCSB structure entries and their polymer/assembly
    objects were read in targeted scope. Other primary sources remain abstract-level,
    including HisG coupled PR-ATP pyrophosphohydrolase kinetics.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:HISTSYN-PWY
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All 85 original edges have explicit dispositions, producing 98 scoped edges.
    Ten native memberships, two exact assembly memberships and PR-ATP product inhibition
    are added. Eight mapping pairs retain exact identity. HisI pyrophosphatase complementation
    and inferred cyclohydrolase evidence remain distinct. HisA Thermotoga mutagenesis
    is not transferred to E. coli. HisHF AICAR is a purine branch product; HisD histidinal
    is a formal enzyme-retained intermediate, without a claim of free release or proven
    intersubunit transfer.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Eight native exact K-12 protein mappings distinguish reference identities
      from experimental constructs. HisG active dimer and inhibitor-associated hexamer
      are conditional states; HisC has a source-defined homodimer. HisH/HisF require
      1:1 cooperation, while HisD is dimeric with both chains contributing active-site
      context. O157:H7 Q9S5G5 isolated HisB N-domain structures do not establish full-length
      K-12 P06987 assembly or metal occupancy.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: 'Ten directed net equations and 42 material roles independently balance
      against Rhea142 and ChEBI255, with nine exact handoffs and ten memberships.
      Native PR-ATP(5-) differs from Rhea PR-ATP(6-); connectivity and stereochemistry
      match after explicit one-proton normalization in HisG and PR-ATP hydrolysis.
      The diphosphate neutral-parent cross-reference is corrected by its exact ionic
      InChI. HisD component reactions have no direct EC cross-reference: retained
      EC1.1.1.23 edges are qualified overall-enzyme classifications supported by native
      decomposition and UniProt overall RHEA:20641.'
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 85 original edges have explicit dispositions, producing 98 scoped edges.
      Ten native memberships, two exact assembly memberships and PR-ATP product inhibition
      are added. Eight mapping pairs retain exact identity. HisI pyrophosphatase complementation
      and inferred cyclohydrolase evidence remain distinct. HisA Thermotoga mutagenesis
      is not transferred to E. coli. HisHF AICAR is a purine branch product; HisD
      histidinal is a formal enzyme-retained intermediate, without a claim of free
      release or proven intersubunit transfer.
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
  - MetaCyc:HISTSYN-PWY
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: HisG full kinetic Methods, HisC full structural papers, historical HisB
    cloning and HisA comparative experiments remain abstract-only. Native HisHF and
    HisD lack an unambiguous accepted complex label, so scoped partner-dependent protein
    contributions are retained. Full-length K-12 HisB oligomerization remains unresolved.
    HisC 1FG7 entry PLP wording and primary-abstract PMP wording remain an unresolved
    ligand distinction. Earlier E. coli B Mn-dependent HisD activity is separate from
    the K-12-related Zn structural preparation. Proposed acid/base residues and tunnel
    mechanisms are not direct kinetic proof; native occupancy and whole-pathway flux
    remain unmeasured.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:HISTSYN-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:HISTSYN-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- HisG full kinetic Methods, HisC full structural papers, historical HisB cloning
  and HisA comparative experiments remain abstract-only. Native HisHF and HisD lack
  an unambiguous accepted complex label, so scoped partner-dependent protein contributions
  are retained. Full-length K-12 HisB oligomerization remains unresolved. HisC 1FG7
  entry PLP wording and primary-abstract PMP wording remain an unresolved ligand distinction.
  Earlier E. coli B Mn-dependent HisD activity is separate from the K-12-related Zn
  structural preparation. Proposed acid/base residues and tunnel mechanisms are not
  direct kinetic proof; native occupancy and whole-pathway flux remain unmeasured.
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
