# Scientific self-review of Pseudomonas putida catechol ortho cleavage

- Review: 20261212T161317Z-catechol-ortho-putida-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T15:30:02Z
- Finished UTC: 2026-12-12T16:13:17Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

40 evidence-scoped edges connect four balanced activities and three exact intermediates; unresolved historical assembly evidence prevents a clean scientific assessment.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base a97ab0a409b70158738cf700ae0423dea9a50514.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | data/pathways/catechol-degradation-to-beta-ketoadipate.yaml | maintained | catechol degradation to β-ketoadipate |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | ========== 8251 passed, 3 skipped, 12 warnings in 2454.43s (0:40:54) =========== |
| just lint | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | Two reciprocal CatB/C mappings added; no baseline mapping objects existed in these records. All unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch76/kgx | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | All 40 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY.

Native catA/catB/catC/pcaD gene and product identities are explicit. Exact reciprocal reviewed mappings support CatB P08310 and CatC P00948. The mt-2 CatA dimer preparation is separate from the C1 beta-beta crystal structure and its deposited sequence conflicts. Unreviewed C1 Q51433 is not substituted for the deleted historical protein accession. PRS2000-lineage regulatory observations remain separate from purified structural preparations.

### Balanced chemistry and material handoffs

graph: supported. Targets: MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY.

Four record activities and thirteen material roles independently balance; three exact intermediates link ring cleavage, cycloisomerization, isomerization and hydrolase steps. The muconolactone isomerase direction is reverse to its Rhea master, with exact R-lactone identity preserved. The downstream PWY-2361 interface carries no unsupported extra catalytic chemistry.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY.

Inspected primary abstracts support the mt-2 CatA dimer, CatB octamer with required manganese and CatC decamer. The C1 deposited Fe(III) model is scoped to its crystal preparation. Selected 1976 Methods/Results support adipate-associated CatB/C and hydrolase enzyme production in specified growth assays, not direct individual transcripts or inducer binding. The 1984 abstract reports about 50 percent P. putida hydrolase inhibition at 10 mM oxoadipate and explicitly questions physiological relevance.

### Source and graph coverage

completeness: unknown. Targets: MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY.

All 32 baseline edges remain with revised evidence and scope; four encoding edges, three adipate-response edges and one hydrolase inhibition edge yield 40. Whole baselines, generated baseline content, native source objects, primary representations and all private draft changes were inspected. Two reviewed reciprocal protein mappings are added. Assembly evidence gaps remain open.

### Remaining source and physiological limits

evidence: unknown. Targets: MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY.

The historical PcaD preparation gave approximately 30–33 kDa native protein and an 11 kDa species only under stronger denaturation; its trimer interpretation is retained with unresolved assembly status. A secondary later-monomer lead has not been verified in the original primary source. The modern KT2440 263-residue protein is not an exact mapping to that historical preparation. Original PDF and figure pixels for the selected 1976 regulation and 1980 hydrolase text were unavailable; abstract-only sources retain their limited scope.

### Native and generated agreement

representation: supported. Targets: MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### pcad-assembly: Historical hydrolase assembly remains unresolved

major / open / confirmed; issue key: aromatic-cleavage-20261212-pcad-assembly.

The historical PcaD preparation gave approximately 30–33 kDa native protein and an 11 kDa species only under stronger denaturation; its trimer interpretation is retained with unresolved assembly status. A secondary later-monomer lead has not been verified in the original primary source. The modern KT2440 263-residue protein is not an exact mapping to that historical preparation. Original PDF and figure pixels for the selected 1976 regulation and 1980 hydrolase text were unavailable; abstract-only sources retain their limited scope.

## Recommended Actions And Acceptance Checks

### resolve-pcad-assembly

Recover the original 1984 oligomer evidence and compare it with the 1980 preparation, denaturation conditions, sequence and strain. Resolve the historical assembly only to the scope directly supported by inspected primary measurements.

- Inspect original preparation-specific oligomer measurements and exact sequence or strain identity.
- Preserve competing historical evidence and source-access limits; write supported corrections through native history and save a successor assessment after required checks.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY; MetaCyc:CATECHOL-12-DIOXYGENASE-RXN; RHEA:23853; MetaCyc:MUCONATE-CYCLOISOMERASE-RXN; RHEA:30033; MetaCyc:MUCONOLACTONE-DELTA-ISOMERASE-RXN; RHEA:12349; MetaCyc:3-OXOADIPATE-ENOL-LACTONASE-RXN; RHEA:10185; MetaCyc:CPLX-2842; MetaCyc:MONOMER-3422; MetaCyc:ENZRXN-3585; MetaCyc:CPLX-2843; MetaCyc:MONOMER-3423; MetaCyc:ENZRXN-3586; MetaCyc:CPLX-2844; MetaCyc:MONOMER-3424; MetaCyc:ENZRXN-3587; MetaCyc:CPLX-2761; MetaCyc:MONOMER-3221; MetaCyc:ENZRXN-3368; MetaCyc:PWY-2361; PMID:7391022; DOI:10.2210/pdb2azq/pdb; RHEA:10184; RHEA:12348; RHEA:23852; RHEA:30031; MetaCyc:G-2485; MetaCyc:G-2486; UniProtKB:P08310; MetaCyc:G-2487; UniProtKB:P00948; MetaCyc:G-2289; PMID:3214177; PMID:16171781; PMID:3999146; PMID:3612800; PMID:2926818; PMID:2449420; PMID:6591865; PMID:1262305; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Four record activities and thirteen material roles independently balance; three exact intermediates link ring cleavage, cycloisomerization, isomerization and hydrolase steps. The muconolactone isomerase direction is reverse to its Rhea master, with exact R-lactone identity preserved. The downstream PWY-2361 interface carries no unsupported extra catalytic chemistry. |
| identity | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY; MetaCyc:CATECHOL-12-DIOXYGENASE-RXN; RHEA:23853; MetaCyc:MUCONATE-CYCLOISOMERASE-RXN; RHEA:30033; MetaCyc:MUCONOLACTONE-DELTA-ISOMERASE-RXN; RHEA:12349; MetaCyc:3-OXOADIPATE-ENOL-LACTONASE-RXN; RHEA:10185; MetaCyc:CPLX-2842; MetaCyc:MONOMER-3422; MetaCyc:ENZRXN-3585; MetaCyc:CPLX-2843; MetaCyc:MONOMER-3423; MetaCyc:ENZRXN-3586; MetaCyc:CPLX-2844; MetaCyc:MONOMER-3424; MetaCyc:ENZRXN-3587; MetaCyc:CPLX-2761; MetaCyc:MONOMER-3221; MetaCyc:ENZRXN-3368; MetaCyc:PWY-2361; PMID:7391022; DOI:10.2210/pdb2azq/pdb; RHEA:10184; RHEA:12348; RHEA:23852; RHEA:30031; MetaCyc:G-2485; MetaCyc:G-2486; UniProtKB:P08310; MetaCyc:G-2487; UniProtKB:P00948; MetaCyc:G-2289; PMID:3214177; PMID:16171781; PMID:3999146; PMID:3612800; PMID:2926818; PMID:2449420; PMID:6591865; PMID:1262305; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Native catA/catB/catC/pcaD gene and product identities are explicit. Exact reciprocal reviewed mappings support CatB P08310 and CatC P00948. The mt-2 CatA dimer preparation is separate from the C1 beta-beta crystal structure and its deposited sequence conflicts. Unreviewed C1 Q51433 is not substituted for the deleted historical protein accession. PRS2000-lineage regulatory observations remain separate from purified structural preparations. |
| primary | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY; MetaCyc:CATECHOL-12-DIOXYGENASE-RXN; RHEA:23853; MetaCyc:MUCONATE-CYCLOISOMERASE-RXN; RHEA:30033; MetaCyc:MUCONOLACTONE-DELTA-ISOMERASE-RXN; RHEA:12349; MetaCyc:3-OXOADIPATE-ENOL-LACTONASE-RXN; RHEA:10185; MetaCyc:CPLX-2842; MetaCyc:MONOMER-3422; MetaCyc:ENZRXN-3585; MetaCyc:CPLX-2843; MetaCyc:MONOMER-3423; MetaCyc:ENZRXN-3586; MetaCyc:CPLX-2844; MetaCyc:MONOMER-3424; MetaCyc:ENZRXN-3587; MetaCyc:CPLX-2761; MetaCyc:MONOMER-3221; MetaCyc:ENZRXN-3368; MetaCyc:PWY-2361; PMID:7391022; DOI:10.2210/pdb2azq/pdb; RHEA:10184; RHEA:12348; RHEA:23852; RHEA:30031; MetaCyc:G-2485; MetaCyc:G-2486; UniProtKB:P08310; MetaCyc:G-2487; UniProtKB:P00948; MetaCyc:G-2289; PMID:3214177; PMID:16171781; PMID:3999146; PMID:3612800; PMID:2926818; PMID:2449420; PMID:6591865; PMID:1262305; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Inspected primary abstracts support the mt-2 CatA dimer, CatB octamer with required manganese and CatC decamer. The C1 deposited Fe(III) model is scoped to its crystal preparation. Selected 1976 Methods/Results support adipate-associated CatB/C and hydrolase enzyme production in specified growth assays, not direct individual transcripts or inducer binding. The 1984 abstract reports about 50 percent P. putida hydrolase inhibition at 10 mM oxoadipate and explicitly questions physiological relevance. |
| boundaries | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY; MetaCyc:CATECHOL-12-DIOXYGENASE-RXN; RHEA:23853; MetaCyc:MUCONATE-CYCLOISOMERASE-RXN; RHEA:30033; MetaCyc:MUCONOLACTONE-DELTA-ISOMERASE-RXN; RHEA:12349; MetaCyc:3-OXOADIPATE-ENOL-LACTONASE-RXN; RHEA:10185; MetaCyc:CPLX-2842; MetaCyc:MONOMER-3422; MetaCyc:ENZRXN-3585; MetaCyc:CPLX-2843; MetaCyc:MONOMER-3423; MetaCyc:ENZRXN-3586; MetaCyc:CPLX-2844; MetaCyc:MONOMER-3424; MetaCyc:ENZRXN-3587; MetaCyc:CPLX-2761; MetaCyc:MONOMER-3221; MetaCyc:ENZRXN-3368; MetaCyc:PWY-2361; PMID:7391022; DOI:10.2210/pdb2azq/pdb; RHEA:10184; RHEA:12348; RHEA:23852; RHEA:30031; MetaCyc:G-2485; MetaCyc:G-2486; UniProtKB:P08310; MetaCyc:G-2487; UniProtKB:P00948; MetaCyc:G-2289; PMID:3214177; PMID:16171781; PMID:3999146; PMID:3612800; PMID:2926818; PMID:2449420; PMID:6591865; PMID:1262305; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The historical PcaD preparation gave approximately 30–33 kDa native protein and an 11 kDa species only under stronger denaturation; its trimer interpretation is retained with unresolved assembly status. A secondary later-monomer lead has not been verified in the original primary source. The modern KT2440 263-residue protein is not an exact mapping to that historical preparation. Original PDF and figure pixels for the selected 1976 regulation and 1980 hydrolase text were unavailable; abstract-only sources retain their limited scope. |
| projection | data/pathways/catechol-degradation-to-beta-ketoadipate.yaml; pages/records/MetaCyc_CATECHOL-ORTHO-CLEAVAGE-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 40 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/catechol-ortho-putida-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The historical PcaD preparation gave approximately 30–33 kDa native protein and an 11 kDa species only under stronger denaturation; its trimer interpretation is retained with unresolved assembly status. A secondary later-monomer lead has not been verified in the original primary source. The modern KT2440 263-residue protein is not an exact mapping to that historical preparation. Original PDF and figure pixels for the selected 1976 regulation and 1980 hydrolase text were unavailable; abstract-only sources retain their limited scope.
- No direct inducer binding, universal native oligomer, physiological inhibitor concentration or independent/human approval is claimed. Growth-associated enzyme activity is not equated with a direct transcript measurement.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Their 86 edges contain eight independently balanced record activities, 28 material roles and six internal chemical connections. All 69 baseline edges retain dispositions. Nine gene/product edges, six assay-scoped adipate responses and two hydrolase inhibition edges are added. Two exact CatB/C protein mappings are added. Hydrolase assembly remains unresolved; PcaB tetramer remains a database assertion. Gene regulation, purified inhibition and metal/assembly observations retain separate experimental scopes.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T161317Z-catechol-ortho-putida-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Pseudomonas putida catechol ortho cleavage
started_at: '2026-12-12T15:30:02Z'
finished_at: '2026-12-12T16:13:17Z'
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
summary: 40 evidence-scoped edges connect four balanced activities and three exact
  intermediates; unresolved historical assembly evidence prevents a clean scientific
  assessment.
source:
  git_revision: a97ab0a409b70158738cf700ae0423dea9a50514
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 1612398e6832a2af9bb791fc0c40ecd0d45fd659cb6b74023ddf6474a0d6b195
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: ab4e2206c5f9ec637c6e98f4a5d3493bcded175a21ac5622530f0669c357b82a
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 5f6770e292fb076656b16b75ba968a966c5488bee6aa0ae194abaad2009be630
    role: context
  - path: data/pathways/catechol-degradation-to-beta-ketoadipate.yaml
    sha256: ef91894ed74ec2038b2615baa957976c597f159abf81e490bad8c4cfd0e1e39e
    role: target
  - path: research/causal_graphs/2026-12-10/catechol-ortho-putida-sources.json
    sha256: ec8295a801da7a0b7d7999aba0be3f4c2615b5eb2f9ca5a532497c421396b3c0
    role: context
  - path: research/causal_graphs/2026-12-10/seventy-sixth-batch-authority-additions.json
    sha256: cebd7ac3a18c3d0526d8a09b4b3fef3fd2d52a86aca294b428550b4c9c1c8e91
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
  path: data/pathways/catechol-degradation-to-beta-ketoadipate.yaml
  label: catechol degradation to β-ketoadipate
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/catechol-degradation-to-beta-ketoadipate.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2454.43s (0:40:54) ===========
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Two reciprocal CatB/C mappings added; no baseline mapping objects existed
    in these records. All unrelated parsed export rows preserved.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch76/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch76/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 40 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY; MetaCyc:CATECHOL-12-DIOXYGENASE-RXN;
    RHEA:23853; MetaCyc:MUCONATE-CYCLOISOMERASE-RXN; RHEA:30033; MetaCyc:MUCONOLACTONE-DELTA-ISOMERASE-RXN;
    RHEA:12349; MetaCyc:3-OXOADIPATE-ENOL-LACTONASE-RXN; RHEA:10185; MetaCyc:CPLX-2842;
    MetaCyc:MONOMER-3422; MetaCyc:ENZRXN-3585; MetaCyc:CPLX-2843; MetaCyc:MONOMER-3423;
    MetaCyc:ENZRXN-3586; MetaCyc:CPLX-2844; MetaCyc:MONOMER-3424; MetaCyc:ENZRXN-3587;
    MetaCyc:CPLX-2761; MetaCyc:MONOMER-3221; MetaCyc:ENZRXN-3368; MetaCyc:PWY-2361;
    PMID:7391022; DOI:10.2210/pdb2azq/pdb; RHEA:10184; RHEA:12348; RHEA:23852; RHEA:30031;
    MetaCyc:G-2485; MetaCyc:G-2486; UniProtKB:P08310; MetaCyc:G-2487; UniProtKB:P00948;
    MetaCyc:G-2289; PMID:3214177; PMID:16171781; PMID:3999146; PMID:3612800; PMID:2926818;
    PMID:2449420; PMID:6591865; PMID:1262305
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Four record activities and thirteen material roles independently balance;
    three exact intermediates link ring cleavage, cycloisomerization, isomerization
    and hydrolase steps. The muconolactone isomerase direction is reverse to its Rhea
    master, with exact R-lactone identity preserved. The downstream PWY-2361 interface
    carries no unsupported extra catalytic chemistry.
  accessed_at: '2026-12-12T16:13:17Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY; MetaCyc:CATECHOL-12-DIOXYGENASE-RXN;
    RHEA:23853; MetaCyc:MUCONATE-CYCLOISOMERASE-RXN; RHEA:30033; MetaCyc:MUCONOLACTONE-DELTA-ISOMERASE-RXN;
    RHEA:12349; MetaCyc:3-OXOADIPATE-ENOL-LACTONASE-RXN; RHEA:10185; MetaCyc:CPLX-2842;
    MetaCyc:MONOMER-3422; MetaCyc:ENZRXN-3585; MetaCyc:CPLX-2843; MetaCyc:MONOMER-3423;
    MetaCyc:ENZRXN-3586; MetaCyc:CPLX-2844; MetaCyc:MONOMER-3424; MetaCyc:ENZRXN-3587;
    MetaCyc:CPLX-2761; MetaCyc:MONOMER-3221; MetaCyc:ENZRXN-3368; MetaCyc:PWY-2361;
    PMID:7391022; DOI:10.2210/pdb2azq/pdb; RHEA:10184; RHEA:12348; RHEA:23852; RHEA:30031;
    MetaCyc:G-2485; MetaCyc:G-2486; UniProtKB:P08310; MetaCyc:G-2487; UniProtKB:P00948;
    MetaCyc:G-2289; PMID:3214177; PMID:16171781; PMID:3999146; PMID:3612800; PMID:2926818;
    PMID:2449420; PMID:6591865; PMID:1262305
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Native catA/catB/catC/pcaD gene and product identities are explicit. Exact
    reciprocal reviewed mappings support CatB P08310 and CatC P00948. The mt-2 CatA
    dimer preparation is separate from the C1 beta-beta crystal structure and its
    deposited sequence conflicts. Unreviewed C1 Q51433 is not substituted for the
    deleted historical protein accession. PRS2000-lineage regulatory observations
    remain separate from purified structural preparations.
  accessed_at: '2026-12-12T16:13:17Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY; MetaCyc:CATECHOL-12-DIOXYGENASE-RXN;
    RHEA:23853; MetaCyc:MUCONATE-CYCLOISOMERASE-RXN; RHEA:30033; MetaCyc:MUCONOLACTONE-DELTA-ISOMERASE-RXN;
    RHEA:12349; MetaCyc:3-OXOADIPATE-ENOL-LACTONASE-RXN; RHEA:10185; MetaCyc:CPLX-2842;
    MetaCyc:MONOMER-3422; MetaCyc:ENZRXN-3585; MetaCyc:CPLX-2843; MetaCyc:MONOMER-3423;
    MetaCyc:ENZRXN-3586; MetaCyc:CPLX-2844; MetaCyc:MONOMER-3424; MetaCyc:ENZRXN-3587;
    MetaCyc:CPLX-2761; MetaCyc:MONOMER-3221; MetaCyc:ENZRXN-3368; MetaCyc:PWY-2361;
    PMID:7391022; DOI:10.2210/pdb2azq/pdb; RHEA:10184; RHEA:12348; RHEA:23852; RHEA:30031;
    MetaCyc:G-2485; MetaCyc:G-2486; UniProtKB:P08310; MetaCyc:G-2487; UniProtKB:P00948;
    MetaCyc:G-2289; PMID:3214177; PMID:16171781; PMID:3999146; PMID:3612800; PMID:2926818;
    PMID:2449420; PMID:6591865; PMID:1262305
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Inspected primary abstracts support the mt-2 CatA dimer, CatB octamer with
    required manganese and CatC decamer. The C1 deposited Fe(III) model is scoped
    to its crystal preparation. Selected 1976 Methods/Results support adipate-associated
    CatB/C and hydrolase enzyme production in specified growth assays, not direct
    individual transcripts or inducer binding. The 1984 abstract reports about 50
    percent P. putida hydrolase inhibition at 10 mM oxoadipate and explicitly questions
    physiological relevance.
  accessed_at: '2026-12-12T16:13:17Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY; MetaCyc:CATECHOL-12-DIOXYGENASE-RXN;
    RHEA:23853; MetaCyc:MUCONATE-CYCLOISOMERASE-RXN; RHEA:30033; MetaCyc:MUCONOLACTONE-DELTA-ISOMERASE-RXN;
    RHEA:12349; MetaCyc:3-OXOADIPATE-ENOL-LACTONASE-RXN; RHEA:10185; MetaCyc:CPLX-2842;
    MetaCyc:MONOMER-3422; MetaCyc:ENZRXN-3585; MetaCyc:CPLX-2843; MetaCyc:MONOMER-3423;
    MetaCyc:ENZRXN-3586; MetaCyc:CPLX-2844; MetaCyc:MONOMER-3424; MetaCyc:ENZRXN-3587;
    MetaCyc:CPLX-2761; MetaCyc:MONOMER-3221; MetaCyc:ENZRXN-3368; MetaCyc:PWY-2361;
    PMID:7391022; DOI:10.2210/pdb2azq/pdb; RHEA:10184; RHEA:12348; RHEA:23852; RHEA:30031;
    MetaCyc:G-2485; MetaCyc:G-2486; UniProtKB:P08310; MetaCyc:G-2487; UniProtKB:P00948;
    MetaCyc:G-2289; PMID:3214177; PMID:16171781; PMID:3999146; PMID:3612800; PMID:2926818;
    PMID:2449420; PMID:6591865; PMID:1262305
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: The historical PcaD preparation gave approximately 30–33 kDa native protein
    and an 11 kDa species only under stronger denaturation; its trimer interpretation
    is retained with unresolved assembly status. A secondary later-monomer lead has
    not been verified in the original primary source. The modern KT2440 263-residue
    protein is not an exact mapping to that historical preparation. Original PDF and
    figure pixels for the selected 1976 regulation and 1980 hydrolase text were unavailable;
    abstract-only sources retain their limited scope.
  accessed_at: '2026-12-12T16:13:17Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/catechol-degradation-to-beta-ketoadipate.yaml; pages/records/MetaCyc_CATECHOL-ORTHO-CLEAVAGE-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T16:13:17Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 40 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/catechol-ortho-putida-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T16:13:17Z'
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
  summary: Native catA/catB/catC/pcaD gene and product identities are explicit. Exact
    reciprocal reviewed mappings support CatB P08310 and CatC P00948. The mt-2 CatA
    dimer preparation is separate from the C1 beta-beta crystal structure and its
    deposited sequence conflicts. Unreviewed C1 Q51433 is not substituted for the
    deleted historical protein accession. PRS2000-lineage regulatory observations
    remain separate from purified structural preparations.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Four record activities and thirteen material roles independently balance;
    three exact intermediates link ring cleavage, cycloisomerization, isomerization
    and hydrolase steps. The muconolactone isomerase direction is reverse to its Rhea
    master, with exact R-lactone identity preserved. The downstream PWY-2361 interface
    carries no unsupported extra catalytic chemistry.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: Inspected primary abstracts support the mt-2 CatA dimer, CatB octamer with
    required manganese and CatC decamer. The C1 deposited Fe(III) model is scoped
    to its crystal preparation. Selected 1976 Methods/Results support adipate-associated
    CatB/C and hydrolase enzyme production in specified growth assays, not direct
    individual transcripts or inducer binding. The 1984 abstract reports about 50
    percent P. putida hydrolase inhibition at 10 mM oxoadipate and explicitly questions
    physiological relevance.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: unknown
  summary: All 32 baseline edges remain with revised evidence and scope; four encoding
    edges, three adipate-response edges and one hydrolase inhibition edge yield 40.
    Whole baselines, generated baseline content, native source objects, primary representations
    and all private draft changes were inspected. Two reviewed reciprocal protein
    mappings are added. Assembly evidence gaps remain open.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Native catA/catB/catC/pcaD gene and product identities are explicit. Exact
      reciprocal reviewed mappings support CatB P08310 and CatC P00948. The mt-2 CatA
      dimer preparation is separate from the C1 beta-beta crystal structure and its
      deposited sequence conflicts. Unreviewed C1 Q51433 is not substituted for the
      deleted historical protein accession. PRS2000-lineage regulatory observations
      remain separate from purified structural preparations.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Four record activities and thirteen material roles independently balance;
      three exact intermediates link ring cleavage, cycloisomerization, isomerization
      and hydrolase steps. The muconolactone isomerase direction is reverse to its
      Rhea master, with exact R-lactone identity preserved. The downstream PWY-2361
      interface carries no unsupported extra catalytic chemistry.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 32 baseline edges remain with revised evidence and scope; four encoding
      edges, three adipate-response edges and one hydrolase inhibition edge yield
      40. Whole baselines, generated baseline content, native source objects, primary
      representations and all private draft changes were inspected. Two reviewed reciprocal
      protein mappings are added. Assembly evidence gaps remain open.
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
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: The historical PcaD preparation gave approximately 30–33 kDa native protein
    and an 11 kDa species only under stronger denaturation; its trimer interpretation
    is retained with unresolved assembly status. A secondary later-monomer lead has
    not been verified in the original primary source. The modern KT2440 263-residue
    protein is not an exact mapping to that historical preparation. Original PDF and
    figure pixels for the selected 1976 regulation and 1980 hydrolase text were unavailable;
    abstract-only sources retain their limited scope.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
  evidence_ids:
  - projection
findings:
- finding_id: pcad-assembly
  issue_key: aromatic-cleavage-20261212-pcad-assembly
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Historical hydrolase assembly remains unresolved
  description: The historical PcaD preparation gave approximately 30–33 kDa native
    protein and an 11 kDa species only under stronger denaturation; its trimer interpretation
    is retained with unresolved assembly status. A secondary later-monomer lead has
    not been verified in the original primary source. The modern KT2440 263-residue
    protein is not an exact mapping to that historical preparation. Original PDF and
    figure pixels for the selected 1976 regulation and 1980 hydrolase text were unavailable;
    abstract-only sources retain their limited scope.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
  field_paths:
  - participants
  - mechanistic_edges
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  normalization_reason: Exact chemical balance and database component coefficients
    do not independently resolve historical protein assembly.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/catechol-degradation-to-beta-ketoadipate.yaml
    role: maintained pathway record
actions:
- action_id: resolve-pcad-assembly
  description: Recover the original 1984 oligomer evidence and compare it with the
    1980 preparation, denaturation conditions, sequence and strain. Resolve the historical
    assembly only to the scope directly supported by inspected primary measurements.
  finding_ids:
  - pcad-assembly
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/catechol-degradation-to-beta-ketoadipate.yaml
    role: maintained pathway record
  acceptance_checks:
  - Inspect original preparation-specific oligomer measurements and exact sequence
    or strain identity.
  - Preserve competing historical evidence and source-access limits; write supported
    corrections through native history and save a successor assessment after required
    checks.
limitations:
- Agent self-review, not independent or human approval.
- The historical PcaD preparation gave approximately 30–33 kDa native protein and
  an 11 kDa species only under stronger denaturation; its trimer interpretation is
  retained with unresolved assembly status. A secondary later-monomer lead has not
  been verified in the original primary source. The modern KT2440 263-residue protein
  is not an exact mapping to that historical preparation. Original PDF and figure
  pixels for the selected 1976 regulation and 1980 hydrolase text were unavailable;
  abstract-only sources retain their limited scope.
- No direct inducer binding, universal native oligomer, physiological inhibitor concentration
  or independent/human approval is claimed. Growth-associated enzyme activity is not
  equated with a direct transcript measurement.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Their 86 edges contain eight
  independently balanced record activities, 28 material roles and six internal chemical
  connections. All 69 baseline edges retain dispositions. Nine gene/product edges,
  six assay-scoped adipate responses and two hydrolase inhibition edges are added.
  Two exact CatB/C protein mappings are added. Hydrolase assembly remains unresolved;
  PcaB tetramer remains a database assertion. Gene regulation, purified inhibition
  and metal/assembly observations retain separate experimental scopes.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
native_verdict: evidence_limited
```
