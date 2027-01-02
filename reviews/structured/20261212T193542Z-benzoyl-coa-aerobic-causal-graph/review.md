# Scientific self-review of Bacterial aerobic benzoyl-CoA degradation I

- Review: 20261212T193542Z-benzoyl-coa-aerobic-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T18:56:11Z
- Finished UTC: 2026-12-12T19:35:42Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

67 evidence-scoped edges preserve exact chemistry, source identities and preparation-specific support; downstream catalyst and historical source limits remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d34fa5bb4a13a7fdf6b6729c135116ec3c7ae677.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-1361 | data/pathways/benzoyl-coa-degradation-i-aerobic.yaml | maintained | benzoyl-CoA degradation I (aerobic) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY-1361 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-1361 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-1361 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-1361 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY-1361 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY-1361 | ========== 8251 passed, 3 skipped, 12 warnings in 2358.09s (0:39:18) =========== |
| just lint | passed | True | MetaCyc:PWY-1361 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY-1361 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY-1361 | All four original Box protein mappings preserved; four reciprocal Xyl mappings added. All unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch81/kgx | passed | True | MetaCyc:PWY-1361 | All 67 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY-1361 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:PWY-1361.

Four existing KB740 gene/product identities and exact CDS translations remain preserved, with all four original protein mappings unchanged. Native, His/Strep-tagged and MBP-fused Box preparations remain distinct. CIB BoxR/BzdR regulation and LB400 aldehyde-dehydrogenase mutagenesis are not transferred to KB740. Source strain-number disagreements remain unresolved.

### Balanced chemistry and material handoffs

graph: supported. Targets: MetaCyc:PWY-1361.

Seven source-defined reactions retain 32 material roles and exact ionic element/charge balance, including the isomerase formula equivalence. Six exact intermediate handoffs preserve the source route. Balanced lower-route chemistry and pathway membership do not identify the KB740 enzymes responsible.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: MetaCyc:PWY-1361.

Original 2004 native BoxA/BoxB experiments support their functional cooperation without a stable isolated assembly ratio; their historical dihydrodiol product interpretation is superseded by the 2010 epoxide experiments. Original 2005 BoxC native masses and preparation purity support the bounded dimer assignment. Tagged BoxC/BoxD catalysis, BoxB diiron evidence and CIB regulator assays retain construct-specific qualifiers. EbN1 systems-biology expression supports contextual pathway use rather than each KB740 catalyst.

### Source and graph coverage

completeness: unknown. Targets: MetaCyc:PWY-1361.

All 67 baseline edges and reference objects remain preserved. Three primary references supplement BoxAB and BoxC evidence, and the record description distinguishes early characterized chemistry from the incompletely characterized lower route. The isomerase, hydratase, dehydrogenase and thiolase catalyst assignments in KB740 remain an explicit major evidence gap.

### Remaining source and physiological limits

evidence: unknown. Targets: MetaCyc:PWY-1361.

The source route after BoxD remains incompletely characterized in KB740. Database links to enzymes from other pathways or organisms do not close this gap. BoxA cofactor recovery does not establish native occupancy; modeled docking, absolute epoxide stereochemistry and proposed oxepin intermediates remain hypotheses. Original figure inspection was bounded and supplementary files for the EbN1 study were not inspected.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-1361.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### box-lower-catalysts: Lower Box-route catalysts lack inspected KB740 primary support

major / open / confirmed; issue key: box-20261212-kb740-lower-catalysts.

The retained seven-step source route has balanced chemistry and exact material handoffs, but no inspected primary evidence assigns the lower isomerase, hydratase, dehydrogenase and thiolase activities to specific KB740 catalysts. Native links to enzymes characterized in other pathways and expression in EbN1 do not establish these assignments. This is an evidence gap, not evidence that the activities are absent.

## Recommended Actions And Acceptance Checks

### verify-box-lower-catalysts

Find and inspect preparation- or strain-specific primary characterization of the lower KB740 Box route. Add supported catalyst identities and causal edges with exact constructs and assay scope; preserve the current explicit gap wherever evidence remains insufficient.

- Verify enzyme identity, strain, reaction substrates/products and primary assay or genetic evidence for each proposed lower activity.
- Keep KB740, EbN1, CIB and LB400 evidence separate and save any supported change through native history with a successor assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:PWY-1361; CHEBI:132183; CHEBI:57348; CHEBI:57288; CHEBI:57369; CHEBI:58786; CHEBI:57287; CHEBI:58787; CHEBI:88118; CHEBI:15740; CHEBI:57540; CHEBI:57945; CHEBI:58349; CHEBI:57783; CHEBI:15379; CHEBI:15378; CHEBI:57292; CHEBI:195329; CHEBI:15377; MetaCyc:RXN-2401; RHEA:48313; MetaCyc:RXN-11054; RHEA:48309; MetaCyc:RXN-11053; RHEA:25392; MetaCyc:RXN-2424; MetaCyc:RXN-2425; RHEA:76649; MetaCyc:RXN0-2044; RHEA:34852; MetaCyc:RXN-3641; RHEA:19483; PMID:20452977; PMID:16585753; PMID:21632537; PMID:12399500; PMID:21495107; PMID:11222587; PMID:22303008; UniProtKB:Q9AIX6; MetaCyc:G-2241; MetaCyc:MONOMER-3142; UniProtKB:Q9AIX7; MetaCyc:G-2242; MetaCyc:MONOMER-3143; UniProtKB:Q84HH6; MetaCyc:G-11804; MetaCyc:MONOMER-15412; UniProtKB:Q84HH8; MetaCyc:G-11807; MetaCyc:MONOMER-15415; MetaCyc:CPLX-2681; MetaCyc:CPLX-2682; MetaCyc:CPLX-8006; MetaCyc:CPLX-8007; MetaCyc:CCO-CYTOSOL; CHEBI:57692; MetaCyc:CPD-7; NCBIProtein:CCD33120.1; NCBIProtein:AAQ08805.1; MetaCyc:ENZRXN-3327; MetaCyc:ENZRXN-17467; MetaCyc:ENZRXN-17474; MetaCyc:FAD; NCBITaxon:59406; NCBITaxon:1422; NCBITaxon:266265; NCBITaxon:198107; PMID:15458418; PMID:15916608; PMID:36445109; Exact retained source hashes, original and transformed primary-text reading receipts, reciprocal gene/product links, Rhea-family chemistry and complete draft-change projections. | supports | Seven source-defined reactions retain 32 material roles and exact ionic element/charge balance, including the isomerase formula equivalence. Six exact intermediate handoffs preserve the source route. Balanced lower-route chemistry and pathway membership do not identify the KB740 enzymes responsible. |
| identity | MetaCyc:PWY-1361; CHEBI:132183; CHEBI:57348; CHEBI:57288; CHEBI:57369; CHEBI:58786; CHEBI:57287; CHEBI:58787; CHEBI:88118; CHEBI:15740; CHEBI:57540; CHEBI:57945; CHEBI:58349; CHEBI:57783; CHEBI:15379; CHEBI:15378; CHEBI:57292; CHEBI:195329; CHEBI:15377; MetaCyc:RXN-2401; RHEA:48313; MetaCyc:RXN-11054; RHEA:48309; MetaCyc:RXN-11053; RHEA:25392; MetaCyc:RXN-2424; MetaCyc:RXN-2425; RHEA:76649; MetaCyc:RXN0-2044; RHEA:34852; MetaCyc:RXN-3641; RHEA:19483; PMID:20452977; PMID:16585753; PMID:21632537; PMID:12399500; PMID:21495107; PMID:11222587; PMID:22303008; UniProtKB:Q9AIX6; MetaCyc:G-2241; MetaCyc:MONOMER-3142; UniProtKB:Q9AIX7; MetaCyc:G-2242; MetaCyc:MONOMER-3143; UniProtKB:Q84HH6; MetaCyc:G-11804; MetaCyc:MONOMER-15412; UniProtKB:Q84HH8; MetaCyc:G-11807; MetaCyc:MONOMER-15415; MetaCyc:CPLX-2681; MetaCyc:CPLX-2682; MetaCyc:CPLX-8006; MetaCyc:CPLX-8007; MetaCyc:CCO-CYTOSOL; CHEBI:57692; MetaCyc:CPD-7; NCBIProtein:CCD33120.1; NCBIProtein:AAQ08805.1; MetaCyc:ENZRXN-3327; MetaCyc:ENZRXN-17467; MetaCyc:ENZRXN-17474; MetaCyc:FAD; NCBITaxon:59406; NCBITaxon:1422; NCBITaxon:266265; NCBITaxon:198107; PMID:15458418; PMID:15916608; PMID:36445109; Exact retained source hashes, original and transformed primary-text reading receipts, reciprocal gene/product links, Rhea-family chemistry and complete draft-change projections. | supports | Four existing KB740 gene/product identities and exact CDS translations remain preserved, with all four original protein mappings unchanged. Native, His/Strep-tagged and MBP-fused Box preparations remain distinct. CIB BoxR/BzdR regulation and LB400 aldehyde-dehydrogenase mutagenesis are not transferred to KB740. Source strain-number disagreements remain unresolved. |
| primary | MetaCyc:PWY-1361; CHEBI:132183; CHEBI:57348; CHEBI:57288; CHEBI:57369; CHEBI:58786; CHEBI:57287; CHEBI:58787; CHEBI:88118; CHEBI:15740; CHEBI:57540; CHEBI:57945; CHEBI:58349; CHEBI:57783; CHEBI:15379; CHEBI:15378; CHEBI:57292; CHEBI:195329; CHEBI:15377; MetaCyc:RXN-2401; RHEA:48313; MetaCyc:RXN-11054; RHEA:48309; MetaCyc:RXN-11053; RHEA:25392; MetaCyc:RXN-2424; MetaCyc:RXN-2425; RHEA:76649; MetaCyc:RXN0-2044; RHEA:34852; MetaCyc:RXN-3641; RHEA:19483; PMID:20452977; PMID:16585753; PMID:21632537; PMID:12399500; PMID:21495107; PMID:11222587; PMID:22303008; UniProtKB:Q9AIX6; MetaCyc:G-2241; MetaCyc:MONOMER-3142; UniProtKB:Q9AIX7; MetaCyc:G-2242; MetaCyc:MONOMER-3143; UniProtKB:Q84HH6; MetaCyc:G-11804; MetaCyc:MONOMER-15412; UniProtKB:Q84HH8; MetaCyc:G-11807; MetaCyc:MONOMER-15415; MetaCyc:CPLX-2681; MetaCyc:CPLX-2682; MetaCyc:CPLX-8006; MetaCyc:CPLX-8007; MetaCyc:CCO-CYTOSOL; CHEBI:57692; MetaCyc:CPD-7; NCBIProtein:CCD33120.1; NCBIProtein:AAQ08805.1; MetaCyc:ENZRXN-3327; MetaCyc:ENZRXN-17467; MetaCyc:ENZRXN-17474; MetaCyc:FAD; NCBITaxon:59406; NCBITaxon:1422; NCBITaxon:266265; NCBITaxon:198107; PMID:15458418; PMID:15916608; PMID:36445109; Exact retained source hashes, original and transformed primary-text reading receipts, reciprocal gene/product links, Rhea-family chemistry and complete draft-change projections. | supports | Original 2004 native BoxA/BoxB experiments support their functional cooperation without a stable isolated assembly ratio; their historical dihydrodiol product interpretation is superseded by the 2010 epoxide experiments. Original 2005 BoxC native masses and preparation purity support the bounded dimer assignment. Tagged BoxC/BoxD catalysis, BoxB diiron evidence and CIB regulator assays retain construct-specific qualifiers. EbN1 systems-biology expression supports contextual pathway use rather than each KB740 catalyst. |
| boundaries | MetaCyc:PWY-1361; CHEBI:132183; CHEBI:57348; CHEBI:57288; CHEBI:57369; CHEBI:58786; CHEBI:57287; CHEBI:58787; CHEBI:88118; CHEBI:15740; CHEBI:57540; CHEBI:57945; CHEBI:58349; CHEBI:57783; CHEBI:15379; CHEBI:15378; CHEBI:57292; CHEBI:195329; CHEBI:15377; MetaCyc:RXN-2401; RHEA:48313; MetaCyc:RXN-11054; RHEA:48309; MetaCyc:RXN-11053; RHEA:25392; MetaCyc:RXN-2424; MetaCyc:RXN-2425; RHEA:76649; MetaCyc:RXN0-2044; RHEA:34852; MetaCyc:RXN-3641; RHEA:19483; PMID:20452977; PMID:16585753; PMID:21632537; PMID:12399500; PMID:21495107; PMID:11222587; PMID:22303008; UniProtKB:Q9AIX6; MetaCyc:G-2241; MetaCyc:MONOMER-3142; UniProtKB:Q9AIX7; MetaCyc:G-2242; MetaCyc:MONOMER-3143; UniProtKB:Q84HH6; MetaCyc:G-11804; MetaCyc:MONOMER-15412; UniProtKB:Q84HH8; MetaCyc:G-11807; MetaCyc:MONOMER-15415; MetaCyc:CPLX-2681; MetaCyc:CPLX-2682; MetaCyc:CPLX-8006; MetaCyc:CPLX-8007; MetaCyc:CCO-CYTOSOL; CHEBI:57692; MetaCyc:CPD-7; NCBIProtein:CCD33120.1; NCBIProtein:AAQ08805.1; MetaCyc:ENZRXN-3327; MetaCyc:ENZRXN-17467; MetaCyc:ENZRXN-17474; MetaCyc:FAD; NCBITaxon:59406; NCBITaxon:1422; NCBITaxon:266265; NCBITaxon:198107; PMID:15458418; PMID:15916608; PMID:36445109; Exact retained source hashes, original and transformed primary-text reading receipts, reciprocal gene/product links, Rhea-family chemistry and complete draft-change projections. | supports | The source route after BoxD remains incompletely characterized in KB740. Database links to enzymes from other pathways or organisms do not close this gap. BoxA cofactor recovery does not establish native occupancy; modeled docking, absolute epoxide stereochemistry and proposed oxepin intermediates remain hypotheses. Original figure inspection was bounded and supplementary files for the EbN1 study were not inspected. |
| projection | data/pathways/benzoyl-coa-degradation-i-aerobic.yaml; pages/records/MetaCyc_PWY-1361.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 67 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/benzoyl-coa-aerobic-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The source route after BoxD remains incompletely characterized in KB740. Database links to enzymes from other pathways or organisms do not close this gap. BoxA cofactor recovery does not establish native occupancy; modeled docking, absolute epoxide stereochemistry and proposed oxepin intermediates remain hypotheses. Original figure inspection was bounded and supplementary files for the EbN1 study were not inspected.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. The 129 edges include 43 explicit material roles and seven exact handoffs across nine balanced reactions. Eight encoding edges and four reciprocal Xyl mappings are added; four original Box mappings are preserved. Original BoxAB and BoxC preparations support bounded functional and assembly claims. Lower KB740 catalysts remain evidence-limited, and source taxa, constructs and protein evidence tiers stay explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T193542Z-benzoyl-coa-aerobic-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Bacterial aerobic benzoyl-CoA degradation I
started_at: '2026-12-12T18:56:11Z'
finished_at: '2026-12-12T19:35:42Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent curated and reassessed this record; no independent
    or human approval is claimed.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: needs_curation
scientific_review: true
summary: 67 evidence-scoped edges preserve exact chemistry, source identities and
  preparation-specific support; downstream catalyst and historical source limits remain
  explicit.
source:
  git_revision: d34fa5bb4a13a7fdf6b6729c135116ec3c7ae677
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
  - path: data/pathways/benzoyl-coa-degradation-i-aerobic.yaml
    sha256: 0df39f3ec63f1e478cb353c367759935f5d0679ac04fe05fcd8cfa31944684c1
    role: target
  - path: research/causal_graphs/2026-12-10/benzoyl-coa-aerobic-sources.json
    sha256: b8c6185fc9cc93987720cd18e7fa14229cb78f05c996ed1ecd11ab881f437ea6
    role: context
  - path: research/causal_graphs/2026-12-10/eighty-first-batch-authority-additions.json
    sha256: 5bd1d3797ff3ab13c3aa7b6cb9754a0ad99490476ccd409457a5e63e4d68462d
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY-1361
  path: data/pathways/benzoyl-coa-degradation-i-aerobic.yaml
  label: benzoyl-CoA degradation I (aerobic)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/benzoyl-coa-degradation-i-aerobic.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-1361
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-1361
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-1361
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-1361
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-1361
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-1361
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2358.09s (0:39:18) ===========
  target_ids:
  - MetaCyc:PWY-1361
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY-1361
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY-1361
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All four original Box protein mappings preserved; four reciprocal Xyl mappings
    added. All unrelated parsed export rows preserved.
  target_ids:
  - MetaCyc:PWY-1361
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch81/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch81/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 67 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY-1361
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-1361
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:PWY-1361; CHEBI:132183; CHEBI:57348; CHEBI:57288; CHEBI:57369;
    CHEBI:58786; CHEBI:57287; CHEBI:58787; CHEBI:88118; CHEBI:15740; CHEBI:57540;
    CHEBI:57945; CHEBI:58349; CHEBI:57783; CHEBI:15379; CHEBI:15378; CHEBI:57292;
    CHEBI:195329; CHEBI:15377; MetaCyc:RXN-2401; RHEA:48313; MetaCyc:RXN-11054; RHEA:48309;
    MetaCyc:RXN-11053; RHEA:25392; MetaCyc:RXN-2424; MetaCyc:RXN-2425; RHEA:76649;
    MetaCyc:RXN0-2044; RHEA:34852; MetaCyc:RXN-3641; RHEA:19483; PMID:20452977; PMID:16585753;
    PMID:21632537; PMID:12399500; PMID:21495107; PMID:11222587; PMID:22303008; UniProtKB:Q9AIX6;
    MetaCyc:G-2241; MetaCyc:MONOMER-3142; UniProtKB:Q9AIX7; MetaCyc:G-2242; MetaCyc:MONOMER-3143;
    UniProtKB:Q84HH6; MetaCyc:G-11804; MetaCyc:MONOMER-15412; UniProtKB:Q84HH8; MetaCyc:G-11807;
    MetaCyc:MONOMER-15415; MetaCyc:CPLX-2681; MetaCyc:CPLX-2682; MetaCyc:CPLX-8006;
    MetaCyc:CPLX-8007; MetaCyc:CCO-CYTOSOL; CHEBI:57692; MetaCyc:CPD-7; NCBIProtein:CCD33120.1;
    NCBIProtein:AAQ08805.1; MetaCyc:ENZRXN-3327; MetaCyc:ENZRXN-17467; MetaCyc:ENZRXN-17474;
    MetaCyc:FAD; NCBITaxon:59406; NCBITaxon:1422; NCBITaxon:266265; NCBITaxon:198107;
    PMID:15458418; PMID:15916608; PMID:36445109
  locator: Exact retained source hashes, original and transformed primary-text reading
    receipts, reciprocal gene/product links, Rhea-family chemistry and complete draft-change
    projections.
  summary: Seven source-defined reactions retain 32 material roles and exact ionic
    element/charge balance, including the isomerase formula equivalence. Six exact
    intermediate handoffs preserve the source route. Balanced lower-route chemistry
    and pathway membership do not identify the KB740 enzymes responsible.
  accessed_at: '2026-12-12T19:35:42Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc:PWY-1361; CHEBI:132183; CHEBI:57348; CHEBI:57288; CHEBI:57369;
    CHEBI:58786; CHEBI:57287; CHEBI:58787; CHEBI:88118; CHEBI:15740; CHEBI:57540;
    CHEBI:57945; CHEBI:58349; CHEBI:57783; CHEBI:15379; CHEBI:15378; CHEBI:57292;
    CHEBI:195329; CHEBI:15377; MetaCyc:RXN-2401; RHEA:48313; MetaCyc:RXN-11054; RHEA:48309;
    MetaCyc:RXN-11053; RHEA:25392; MetaCyc:RXN-2424; MetaCyc:RXN-2425; RHEA:76649;
    MetaCyc:RXN0-2044; RHEA:34852; MetaCyc:RXN-3641; RHEA:19483; PMID:20452977; PMID:16585753;
    PMID:21632537; PMID:12399500; PMID:21495107; PMID:11222587; PMID:22303008; UniProtKB:Q9AIX6;
    MetaCyc:G-2241; MetaCyc:MONOMER-3142; UniProtKB:Q9AIX7; MetaCyc:G-2242; MetaCyc:MONOMER-3143;
    UniProtKB:Q84HH6; MetaCyc:G-11804; MetaCyc:MONOMER-15412; UniProtKB:Q84HH8; MetaCyc:G-11807;
    MetaCyc:MONOMER-15415; MetaCyc:CPLX-2681; MetaCyc:CPLX-2682; MetaCyc:CPLX-8006;
    MetaCyc:CPLX-8007; MetaCyc:CCO-CYTOSOL; CHEBI:57692; MetaCyc:CPD-7; NCBIProtein:CCD33120.1;
    NCBIProtein:AAQ08805.1; MetaCyc:ENZRXN-3327; MetaCyc:ENZRXN-17467; MetaCyc:ENZRXN-17474;
    MetaCyc:FAD; NCBITaxon:59406; NCBITaxon:1422; NCBITaxon:266265; NCBITaxon:198107;
    PMID:15458418; PMID:15916608; PMID:36445109
  locator: Exact retained source hashes, original and transformed primary-text reading
    receipts, reciprocal gene/product links, Rhea-family chemistry and complete draft-change
    projections.
  summary: Four existing KB740 gene/product identities and exact CDS translations
    remain preserved, with all four original protein mappings unchanged. Native, His/Strep-tagged
    and MBP-fused Box preparations remain distinct. CIB BoxR/BzdR regulation and LB400
    aldehyde-dehydrogenase mutagenesis are not transferred to KB740. Source strain-number
    disagreements remain unresolved.
  accessed_at: '2026-12-12T19:35:42Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: MetaCyc:PWY-1361; CHEBI:132183; CHEBI:57348; CHEBI:57288; CHEBI:57369;
    CHEBI:58786; CHEBI:57287; CHEBI:58787; CHEBI:88118; CHEBI:15740; CHEBI:57540;
    CHEBI:57945; CHEBI:58349; CHEBI:57783; CHEBI:15379; CHEBI:15378; CHEBI:57292;
    CHEBI:195329; CHEBI:15377; MetaCyc:RXN-2401; RHEA:48313; MetaCyc:RXN-11054; RHEA:48309;
    MetaCyc:RXN-11053; RHEA:25392; MetaCyc:RXN-2424; MetaCyc:RXN-2425; RHEA:76649;
    MetaCyc:RXN0-2044; RHEA:34852; MetaCyc:RXN-3641; RHEA:19483; PMID:20452977; PMID:16585753;
    PMID:21632537; PMID:12399500; PMID:21495107; PMID:11222587; PMID:22303008; UniProtKB:Q9AIX6;
    MetaCyc:G-2241; MetaCyc:MONOMER-3142; UniProtKB:Q9AIX7; MetaCyc:G-2242; MetaCyc:MONOMER-3143;
    UniProtKB:Q84HH6; MetaCyc:G-11804; MetaCyc:MONOMER-15412; UniProtKB:Q84HH8; MetaCyc:G-11807;
    MetaCyc:MONOMER-15415; MetaCyc:CPLX-2681; MetaCyc:CPLX-2682; MetaCyc:CPLX-8006;
    MetaCyc:CPLX-8007; MetaCyc:CCO-CYTOSOL; CHEBI:57692; MetaCyc:CPD-7; NCBIProtein:CCD33120.1;
    NCBIProtein:AAQ08805.1; MetaCyc:ENZRXN-3327; MetaCyc:ENZRXN-17467; MetaCyc:ENZRXN-17474;
    MetaCyc:FAD; NCBITaxon:59406; NCBITaxon:1422; NCBITaxon:266265; NCBITaxon:198107;
    PMID:15458418; PMID:15916608; PMID:36445109
  locator: Exact retained source hashes, original and transformed primary-text reading
    receipts, reciprocal gene/product links, Rhea-family chemistry and complete draft-change
    projections.
  summary: Original 2004 native BoxA/BoxB experiments support their functional cooperation
    without a stable isolated assembly ratio; their historical dihydrodiol product
    interpretation is superseded by the 2010 epoxide experiments. Original 2005 BoxC
    native masses and preparation purity support the bounded dimer assignment. Tagged
    BoxC/BoxD catalysis, BoxB diiron evidence and CIB regulator assays retain construct-specific
    qualifiers. EbN1 systems-biology expression supports contextual pathway use rather
    than each KB740 catalyst.
  accessed_at: '2026-12-12T19:35:42Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: MetaCyc:PWY-1361; CHEBI:132183; CHEBI:57348; CHEBI:57288; CHEBI:57369;
    CHEBI:58786; CHEBI:57287; CHEBI:58787; CHEBI:88118; CHEBI:15740; CHEBI:57540;
    CHEBI:57945; CHEBI:58349; CHEBI:57783; CHEBI:15379; CHEBI:15378; CHEBI:57292;
    CHEBI:195329; CHEBI:15377; MetaCyc:RXN-2401; RHEA:48313; MetaCyc:RXN-11054; RHEA:48309;
    MetaCyc:RXN-11053; RHEA:25392; MetaCyc:RXN-2424; MetaCyc:RXN-2425; RHEA:76649;
    MetaCyc:RXN0-2044; RHEA:34852; MetaCyc:RXN-3641; RHEA:19483; PMID:20452977; PMID:16585753;
    PMID:21632537; PMID:12399500; PMID:21495107; PMID:11222587; PMID:22303008; UniProtKB:Q9AIX6;
    MetaCyc:G-2241; MetaCyc:MONOMER-3142; UniProtKB:Q9AIX7; MetaCyc:G-2242; MetaCyc:MONOMER-3143;
    UniProtKB:Q84HH6; MetaCyc:G-11804; MetaCyc:MONOMER-15412; UniProtKB:Q84HH8; MetaCyc:G-11807;
    MetaCyc:MONOMER-15415; MetaCyc:CPLX-2681; MetaCyc:CPLX-2682; MetaCyc:CPLX-8006;
    MetaCyc:CPLX-8007; MetaCyc:CCO-CYTOSOL; CHEBI:57692; MetaCyc:CPD-7; NCBIProtein:CCD33120.1;
    NCBIProtein:AAQ08805.1; MetaCyc:ENZRXN-3327; MetaCyc:ENZRXN-17467; MetaCyc:ENZRXN-17474;
    MetaCyc:FAD; NCBITaxon:59406; NCBITaxon:1422; NCBITaxon:266265; NCBITaxon:198107;
    PMID:15458418; PMID:15916608; PMID:36445109
  locator: Exact retained source hashes, original and transformed primary-text reading
    receipts, reciprocal gene/product links, Rhea-family chemistry and complete draft-change
    projections.
  summary: The source route after BoxD remains incompletely characterized in KB740.
    Database links to enzymes from other pathways or organisms do not close this gap.
    BoxA cofactor recovery does not establish native occupancy; modeled docking, absolute
    epoxide stereochemistry and proposed oxepin intermediates remain hypotheses. Original
    figure inspection was bounded and supplementary files for the EbN1 study were
    not inspected.
  accessed_at: '2026-12-12T19:35:42Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/benzoyl-coa-degradation-i-aerobic.yaml; pages/records/MetaCyc_PWY-1361.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T19:35:42Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 67 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/benzoyl-coa-aerobic-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T19:35:42Z'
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
  summary: Four existing KB740 gene/product identities and exact CDS translations
    remain preserved, with all four original protein mappings unchanged. Native, His/Strep-tagged
    and MBP-fused Box preparations remain distinct. CIB BoxR/BzdR regulation and LB400
    aldehyde-dehydrogenase mutagenesis are not transferred to KB740. Source strain-number
    disagreements remain unresolved.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:PWY-1361
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Seven source-defined reactions retain 32 material roles and exact ionic
    element/charge balance, including the isomerase formula equivalence. Six exact
    intermediate handoffs preserve the source route. Balanced lower-route chemistry
    and pathway membership do not identify the KB740 enzymes responsible.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:PWY-1361
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: Original 2004 native BoxA/BoxB experiments support their functional cooperation
    without a stable isolated assembly ratio; their historical dihydrodiol product
    interpretation is superseded by the 2010 epoxide experiments. Original 2005 BoxC
    native masses and preparation purity support the bounded dimer assignment. Tagged
    BoxC/BoxD catalysis, BoxB diiron evidence and CIB regulator assays retain construct-specific
    qualifiers. EbN1 systems-biology expression supports contextual pathway use rather
    than each KB740 catalyst.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:PWY-1361
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: unknown
  summary: All 67 baseline edges and reference objects remain preserved. Three primary
    references supplement BoxAB and BoxC evidence, and the record description distinguishes
    early characterized chemistry from the incompletely characterized lower route.
    The isomerase, hydratase, dehydrogenase and thiolase catalyst assignments in KB740
    remain an explicit major evidence gap.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Four existing KB740 gene/product identities and exact CDS translations
      remain preserved, with all four original protein mappings unchanged. Native,
      His/Strep-tagged and MBP-fused Box preparations remain distinct. CIB BoxR/BzdR
      regulation and LB400 aldehyde-dehydrogenase mutagenesis are not transferred
      to KB740. Source strain-number disagreements remain unresolved.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Seven source-defined reactions retain 32 material roles and exact ionic
      element/charge balance, including the isomerase formula equivalence. Six exact
      intermediate handoffs preserve the source route. Balanced lower-route chemistry
      and pathway membership do not identify the KB740 enzymes responsible.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 67 baseline edges and reference objects remain preserved. Three primary
      references supplement BoxAB and BoxC evidence, and the record description distinguishes
      early characterized chemistry from the incompletely characterized lower route.
      The isomerase, hydratase, dehydrogenase and thiolase catalyst assignments in
      KB740 remain an explicit major evidence gap.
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
  - MetaCyc:PWY-1361
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: The source route after BoxD remains incompletely characterized in KB740.
    Database links to enzymes from other pathways or organisms do not close this gap.
    BoxA cofactor recovery does not establish native occupancy; modeled docking, absolute
    epoxide stereochemistry and proposed oxepin intermediates remain hypotheses. Original
    figure inspection was bounded and supplementary files for the EbN1 study were
    not inspected.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:PWY-1361
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY-1361
  evidence_ids:
  - projection
findings:
- finding_id: box-lower-catalysts
  issue_key: box-20261212-kb740-lower-catalysts
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Lower Box-route catalysts lack inspected KB740 primary support
  description: The retained seven-step source route has balanced chemistry and exact
    material handoffs, but no inspected primary evidence assigns the lower isomerase,
    hydratase, dehydrogenase and thiolase activities to specific KB740 catalysts.
    Native links to enzymes characterized in other pathways and expression in EbN1
    do not establish these assignments. This is an evidence gap, not evidence that
    the activities are absent.
  target_ids:
  - MetaCyc:PWY-1361
  field_paths:
  - reactions
  - mechanistic_edges[chem024]
  - mechanistic_edges[chem028]
  - mechanistic_edges[chem034]
  - mechanistic_edges[chem039]
  evidence_ids:
  - native
  - primary
  - boundaries
  normalization_reason: Balanced source chemistry and pathway membership do not independently
    establish organism-specific enzyme causality.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/benzoyl-coa-degradation-i-aerobic.yaml
    role: maintained pathway record
actions:
- action_id: verify-box-lower-catalysts
  description: Find and inspect preparation- or strain-specific primary characterization
    of the lower KB740 Box route. Add supported catalyst identities and causal edges
    with exact constructs and assay scope; preserve the current explicit gap wherever
    evidence remains insufficient.
  finding_ids:
  - box-lower-catalysts
  target_ids:
  - MetaCyc:PWY-1361
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/benzoyl-coa-degradation-i-aerobic.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify enzyme identity, strain, reaction substrates/products and primary assay
    or genetic evidence for each proposed lower activity.
  - Keep KB740, EbN1, CIB and LB400 evidence separate and save any supported change
    through native history with a successor assessment.
limitations:
- Agent self-review, not independent or human approval.
- The source route after BoxD remains incompletely characterized in KB740. Database
  links to enzymes from other pathways or organisms do not close this gap. BoxA cofactor
  recovery does not establish native occupancy; modeled docking, absolute epoxide
  stereochemistry and proposed oxepin intermediates remain hypotheses. Original figure
  inspection was bounded and supplementary files for the EbN1 study were not inspected.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. The 129 edges include 43
  explicit material roles and seven exact handoffs across nine balanced reactions.
  Eight encoding edges and four reciprocal Xyl mappings are added; four original Box
  mappings are preserved. Original BoxAB and BoxC preparations support bounded functional
  and assembly claims. Lower KB740 catalysts remain evidence-limited, and source taxa,
  constructs and protein evidence tiers stay explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
native_verdict: evidence_limited
```
