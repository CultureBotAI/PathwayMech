# Scientific self-review of Pseudomonas putida protocatechuate ortho cleavage

- Review: 20261212T161317Z-protocatechuate-ortho-putida-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T15:30:05Z
- Finished UTC: 2026-12-12T16:13:17Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

46 evidence-scoped edges connect four balanced activities and three exact intermediates; unresolved historical assembly evidence prevents a clean scientific assessment.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base a97ab0a409b70158738cf700ae0423dea9a50514.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| GO:0019618 | data/pathways/protocatechuate-ortho-cleavage.yaml | maintained | protocatechuate catabolic process, ortho-cleavage |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | GO:0019618 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | GO:0019618 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | GO:0019618 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | GO:0019618 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | GO:0019618 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | GO:0019618 | ========== 8251 passed, 3 skipped, 12 warnings in 2454.43s (0:40:54) =========== |
| just lint | passed | True | GO:0019618 | All checks passed. |
| just render-pages | passed | True | GO:0019618 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | GO:0019618 | Two reciprocal CatB/C mappings added; no baseline mapping objects existed in these records. All unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch76/kgx | passed | True | GO:0019618 | All 46 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | GO:0019618 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: GO:0019618.

Five exact pcaH/pcaG/pcaB/pcaC/pcaD gene/product links are established from native objects. The 1981 PcaGH alpha4beta4, four-iron preparation is distinguished from other species and ATCC 23975 assemblies. Recombinant PcaB N4830/pMG27NS and the 13.3 kDa PcaC hexamer preparation retain their separate provenance. No modern reference sequence is assigned to the historical 11 kDa hydrolase species.

### Balanced chemistry and material handoffs

graph: supported. Targets: GO:0019618.

Four record activities and fifteen material roles independently balance; three exact chemical intermediates connect the steps. The issued 5.5.1.2 reaction is used right-to-left with its proton and exact ChEBI identities. Six distinct Rhea master families across the paired records are verified independently; the native cycloisomerization reaction is preserved separately. The downstream oxoadipate pathway remains an interface.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: GO:0019618.

The 1981 primary abstract supports PcaGH alpha4beta4 with four active ferric ions; the PcaC abstract supports the hexamer. PcaB function has native and recombinant primary support, while its tetramer remains database-only. Four existing regulatory endpoints now address pca genes, whereas protocatechuate induction of PcaGH retains an enzyme-production qualifier because individual pcaG/H transcript induction was not measured. Adipate responses and product inhibition retain the distinct growth and purified-enzyme assay scopes.

### Source and graph coverage

completeness: unknown. Targets: GO:0019618.

All 37 baseline edges remain with revised evidence and scope; five encoding edges, three adipate-response edges and one hydrolase inhibition edge yield 46. Four exact issuing gene pages supplement XML gene/product evidence. Whole baseline, generated content, native objects and final draft changes were inspected. No exact historical protein mapping or missing assembly measurement is inferred.

### Remaining source and physiological limits

evidence: unknown. Targets: GO:0019618.

The historical PcaD preparation gave approximately 30–33 kDa native protein and an 11 kDa species only under stronger denaturation; its trimer interpretation is retained with unresolved assembly status. A secondary later-monomer lead has not been verified in the original primary source. The modern KT2440 263-residue protein is not an exact mapping to that historical preparation. Original PDF and figure pixels for the selected 1976 regulation and 1980 hydrolase text were unavailable; abstract-only sources retain their limited scope. PcaB tetramer has not been independently verified in an inspected primary oligomer measurement. Older publication metadata without abstracts establishes bibliographic identity only.

### Native and generated agreement

representation: supported. Targets: GO:0019618.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### pcad-assembly: Historical hydrolase assembly remains unresolved

major / open / confirmed; issue key: aromatic-cleavage-20261212-pcad-assembly.

The historical PcaD preparation gave approximately 30–33 kDa native protein and an 11 kDa species only under stronger denaturation; its trimer interpretation is retained with unresolved assembly status. A secondary later-monomer lead has not been verified in the original primary source. The modern KT2440 263-residue protein is not an exact mapping to that historical preparation. Original PDF and figure pixels for the selected 1976 regulation and 1980 hydrolase text were unavailable; abstract-only sources retain their limited scope.

### pcab-assembly: PcaB tetramer remains a database assertion

major / open / confirmed; issue key: aromatic-cleavage-20261212-pcab-assembly.

Native source records describe a tetramer, but inspected primary abstracts support function without establishing that assembly for the exact preparation.

## Recommended Actions And Acceptance Checks

### resolve-pcad-assembly

Recover the original 1984 oligomer evidence and compare it with the 1980 preparation, denaturation conditions, sequence and strain. Resolve the historical assembly only to the scope directly supported by inspected primary measurements.

- Inspect original preparation-specific oligomer measurements and exact sequence or strain identity.
- Preserve competing historical evidence and source-access limits; write supported corrections through native history and save a successor assessment after required checks.

### resolve-pcab-assembly

Recover an exact P. putida PcaB oligomer measurement, including preparation and strain, or retain an explicit unverified assembly annotation.

- Inspect original preparation-specific oligomer measurements and exact sequence or strain identity.
- Preserve competing historical evidence and source-access limits; write supported corrections through native history and save a successor assessment after required checks.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:PROTOCATECHUATE-ORTHO-CLEAVAGE-PWY; MetaCyc:PROTOCATECHUATE-34-DIOXYGENASE-RXN; RHEA:10085; MetaCyc:5.5.1.2-RXN; MetaCyc:PROTON; MetaCyc:CPD-245; MetaCyc:CPD-7737; MetaCyc:4-CARBOXYMUCONOLACTONE-DECARBOXYLASE-RXN; RHEA:23349; MetaCyc:3-OXOADIPATE-ENOL-LACTONASE-RXN; RHEA:10185; MetaCyc:ENZRXN-3343; MetaCyc:ENZRXN-3366; MetaCyc:ENZRXN-3367; MetaCyc:ENZRXN-3368; MetaCyc:CPLX-2721; MetaCyc:CPLX-2762; MetaCyc:CPLX-2745; MetaCyc:CPLX-2761; MetaCyc:PWY-2361; GO:0019618; RHEA:10084; RHEA:10184; RHEA:23348; MetaCyc:G-2285; MetaCyc:MONOMER-3185; MetaCyc:G-2286; MetaCyc:MONOMER-3186; MetaCyc:G-2287; MetaCyc:MONOMER-3222; MetaCyc:G-2288; MetaCyc:MONOMER-3206; MetaCyc:G-2289; MetaCyc:MONOMER-3221; PMID:6273403; PMID:1390752; PMID:7391024; PMID:7391022; PMID:6591865; PMID:1262305; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Four record activities and fifteen material roles independently balance; three exact chemical intermediates connect the steps. The issued 5.5.1.2 reaction is used right-to-left with its proton and exact ChEBI identities. Six distinct Rhea master families across the paired records are verified independently; the native cycloisomerization reaction is preserved separately. The downstream oxoadipate pathway remains an interface. |
| identity | MetaCyc:PROTOCATECHUATE-ORTHO-CLEAVAGE-PWY; MetaCyc:PROTOCATECHUATE-34-DIOXYGENASE-RXN; RHEA:10085; MetaCyc:5.5.1.2-RXN; MetaCyc:PROTON; MetaCyc:CPD-245; MetaCyc:CPD-7737; MetaCyc:4-CARBOXYMUCONOLACTONE-DECARBOXYLASE-RXN; RHEA:23349; MetaCyc:3-OXOADIPATE-ENOL-LACTONASE-RXN; RHEA:10185; MetaCyc:ENZRXN-3343; MetaCyc:ENZRXN-3366; MetaCyc:ENZRXN-3367; MetaCyc:ENZRXN-3368; MetaCyc:CPLX-2721; MetaCyc:CPLX-2762; MetaCyc:CPLX-2745; MetaCyc:CPLX-2761; MetaCyc:PWY-2361; GO:0019618; RHEA:10084; RHEA:10184; RHEA:23348; MetaCyc:G-2285; MetaCyc:MONOMER-3185; MetaCyc:G-2286; MetaCyc:MONOMER-3186; MetaCyc:G-2287; MetaCyc:MONOMER-3222; MetaCyc:G-2288; MetaCyc:MONOMER-3206; MetaCyc:G-2289; MetaCyc:MONOMER-3221; PMID:6273403; PMID:1390752; PMID:7391024; PMID:7391022; PMID:6591865; PMID:1262305; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Five exact pcaH/pcaG/pcaB/pcaC/pcaD gene/product links are established from native objects. The 1981 PcaGH alpha4beta4, four-iron preparation is distinguished from other species and ATCC 23975 assemblies. Recombinant PcaB N4830/pMG27NS and the 13.3 kDa PcaC hexamer preparation retain their separate provenance. No modern reference sequence is assigned to the historical 11 kDa hydrolase species. |
| primary | MetaCyc:PROTOCATECHUATE-ORTHO-CLEAVAGE-PWY; MetaCyc:PROTOCATECHUATE-34-DIOXYGENASE-RXN; RHEA:10085; MetaCyc:5.5.1.2-RXN; MetaCyc:PROTON; MetaCyc:CPD-245; MetaCyc:CPD-7737; MetaCyc:4-CARBOXYMUCONOLACTONE-DECARBOXYLASE-RXN; RHEA:23349; MetaCyc:3-OXOADIPATE-ENOL-LACTONASE-RXN; RHEA:10185; MetaCyc:ENZRXN-3343; MetaCyc:ENZRXN-3366; MetaCyc:ENZRXN-3367; MetaCyc:ENZRXN-3368; MetaCyc:CPLX-2721; MetaCyc:CPLX-2762; MetaCyc:CPLX-2745; MetaCyc:CPLX-2761; MetaCyc:PWY-2361; GO:0019618; RHEA:10084; RHEA:10184; RHEA:23348; MetaCyc:G-2285; MetaCyc:MONOMER-3185; MetaCyc:G-2286; MetaCyc:MONOMER-3186; MetaCyc:G-2287; MetaCyc:MONOMER-3222; MetaCyc:G-2288; MetaCyc:MONOMER-3206; MetaCyc:G-2289; MetaCyc:MONOMER-3221; PMID:6273403; PMID:1390752; PMID:7391024; PMID:7391022; PMID:6591865; PMID:1262305; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The 1981 primary abstract supports PcaGH alpha4beta4 with four active ferric ions; the PcaC abstract supports the hexamer. PcaB function has native and recombinant primary support, while its tetramer remains database-only. Four existing regulatory endpoints now address pca genes, whereas protocatechuate induction of PcaGH retains an enzyme-production qualifier because individual pcaG/H transcript induction was not measured. Adipate responses and product inhibition retain the distinct growth and purified-enzyme assay scopes. |
| boundaries | MetaCyc:PROTOCATECHUATE-ORTHO-CLEAVAGE-PWY; MetaCyc:PROTOCATECHUATE-34-DIOXYGENASE-RXN; RHEA:10085; MetaCyc:5.5.1.2-RXN; MetaCyc:PROTON; MetaCyc:CPD-245; MetaCyc:CPD-7737; MetaCyc:4-CARBOXYMUCONOLACTONE-DECARBOXYLASE-RXN; RHEA:23349; MetaCyc:3-OXOADIPATE-ENOL-LACTONASE-RXN; RHEA:10185; MetaCyc:ENZRXN-3343; MetaCyc:ENZRXN-3366; MetaCyc:ENZRXN-3367; MetaCyc:ENZRXN-3368; MetaCyc:CPLX-2721; MetaCyc:CPLX-2762; MetaCyc:CPLX-2745; MetaCyc:CPLX-2761; MetaCyc:PWY-2361; GO:0019618; RHEA:10084; RHEA:10184; RHEA:23348; MetaCyc:G-2285; MetaCyc:MONOMER-3185; MetaCyc:G-2286; MetaCyc:MONOMER-3186; MetaCyc:G-2287; MetaCyc:MONOMER-3222; MetaCyc:G-2288; MetaCyc:MONOMER-3206; MetaCyc:G-2289; MetaCyc:MONOMER-3221; PMID:6273403; PMID:1390752; PMID:7391024; PMID:7391022; PMID:6591865; PMID:1262305; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The historical PcaD preparation gave approximately 30–33 kDa native protein and an 11 kDa species only under stronger denaturation; its trimer interpretation is retained with unresolved assembly status. A secondary later-monomer lead has not been verified in the original primary source. The modern KT2440 263-residue protein is not an exact mapping to that historical preparation. Original PDF and figure pixels for the selected 1976 regulation and 1980 hydrolase text were unavailable; abstract-only sources retain their limited scope. PcaB tetramer has not been independently verified in an inspected primary oligomer measurement. Older publication metadata without abstracts establishes bibliographic identity only. |
| projection | data/pathways/protocatechuate-ortho-cleavage.yaml; pages/records/GO_0019618.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 46 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/protocatechuate-ortho-putida-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The historical PcaD preparation gave approximately 30–33 kDa native protein and an 11 kDa species only under stronger denaturation; its trimer interpretation is retained with unresolved assembly status. A secondary later-monomer lead has not been verified in the original primary source. The modern KT2440 263-residue protein is not an exact mapping to that historical preparation. Original PDF and figure pixels for the selected 1976 regulation and 1980 hydrolase text were unavailable; abstract-only sources retain their limited scope. PcaB tetramer has not been independently verified in an inspected primary oligomer measurement. Older publication metadata without abstracts establishes bibliographic identity only.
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
review_id: 20261212T161317Z-protocatechuate-ortho-putida-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Pseudomonas putida protocatechuate ortho cleavage
started_at: '2026-12-12T15:30:05Z'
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
summary: 46 evidence-scoped edges connect four balanced activities and three exact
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
  - path: data/pathways/protocatechuate-ortho-cleavage.yaml
    sha256: 5bfdb234d8b5b5c5d86653ec1a589f4437bf4c9e4f8352001c84ffba2b7eb06b
    role: target
  - path: research/causal_graphs/2026-12-10/protocatechuate-ortho-putida-sources.json
    sha256: 3a96749cd63000b1349cef7db4246992c8ec6e7c7669a41a603ff32d5e1c0cb9
    role: context
  - path: research/causal_graphs/2026-12-10/seventy-sixth-batch-authority-additions.json
    sha256: cebd7ac3a18c3d0526d8a09b4b3fef3fd2d52a86aca294b428550b4c9c1c8e91
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: GO:0019618
  path: data/pathways/protocatechuate-ortho-cleavage.yaml
  label: protocatechuate catabolic process, ortho-cleavage
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/protocatechuate-ortho-cleavage.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - GO:0019618
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0019618
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0019618
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0019618
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0019618
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0019618
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2454.43s (0:40:54) ===========
  target_ids:
  - GO:0019618
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - GO:0019618
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - GO:0019618
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Two reciprocal CatB/C mappings added; no baseline mapping objects existed
    in these records. All unrelated parsed export rows preserved.
  target_ids:
  - GO:0019618
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch76/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch76/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 46 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - GO:0019618
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - GO:0019618
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:PROTOCATECHUATE-ORTHO-CLEAVAGE-PWY; MetaCyc:PROTOCATECHUATE-34-DIOXYGENASE-RXN;
    RHEA:10085; MetaCyc:5.5.1.2-RXN; MetaCyc:PROTON; MetaCyc:CPD-245; MetaCyc:CPD-7737;
    MetaCyc:4-CARBOXYMUCONOLACTONE-DECARBOXYLASE-RXN; RHEA:23349; MetaCyc:3-OXOADIPATE-ENOL-LACTONASE-RXN;
    RHEA:10185; MetaCyc:ENZRXN-3343; MetaCyc:ENZRXN-3366; MetaCyc:ENZRXN-3367; MetaCyc:ENZRXN-3368;
    MetaCyc:CPLX-2721; MetaCyc:CPLX-2762; MetaCyc:CPLX-2745; MetaCyc:CPLX-2761; MetaCyc:PWY-2361;
    GO:0019618; RHEA:10084; RHEA:10184; RHEA:23348; MetaCyc:G-2285; MetaCyc:MONOMER-3185;
    MetaCyc:G-2286; MetaCyc:MONOMER-3186; MetaCyc:G-2287; MetaCyc:MONOMER-3222; MetaCyc:G-2288;
    MetaCyc:MONOMER-3206; MetaCyc:G-2289; MetaCyc:MONOMER-3221; PMID:6273403; PMID:1390752;
    PMID:7391024; PMID:7391022; PMID:6591865; PMID:1262305
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Four record activities and fifteen material roles independently balance;
    three exact chemical intermediates connect the steps. The issued 5.5.1.2 reaction
    is used right-to-left with its proton and exact ChEBI identities. Six distinct
    Rhea master families across the paired records are verified independently; the
    native cycloisomerization reaction is preserved separately. The downstream oxoadipate
    pathway remains an interface.
  accessed_at: '2026-12-12T16:13:17Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc:PROTOCATECHUATE-ORTHO-CLEAVAGE-PWY; MetaCyc:PROTOCATECHUATE-34-DIOXYGENASE-RXN;
    RHEA:10085; MetaCyc:5.5.1.2-RXN; MetaCyc:PROTON; MetaCyc:CPD-245; MetaCyc:CPD-7737;
    MetaCyc:4-CARBOXYMUCONOLACTONE-DECARBOXYLASE-RXN; RHEA:23349; MetaCyc:3-OXOADIPATE-ENOL-LACTONASE-RXN;
    RHEA:10185; MetaCyc:ENZRXN-3343; MetaCyc:ENZRXN-3366; MetaCyc:ENZRXN-3367; MetaCyc:ENZRXN-3368;
    MetaCyc:CPLX-2721; MetaCyc:CPLX-2762; MetaCyc:CPLX-2745; MetaCyc:CPLX-2761; MetaCyc:PWY-2361;
    GO:0019618; RHEA:10084; RHEA:10184; RHEA:23348; MetaCyc:G-2285; MetaCyc:MONOMER-3185;
    MetaCyc:G-2286; MetaCyc:MONOMER-3186; MetaCyc:G-2287; MetaCyc:MONOMER-3222; MetaCyc:G-2288;
    MetaCyc:MONOMER-3206; MetaCyc:G-2289; MetaCyc:MONOMER-3221; PMID:6273403; PMID:1390752;
    PMID:7391024; PMID:7391022; PMID:6591865; PMID:1262305
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Five exact pcaH/pcaG/pcaB/pcaC/pcaD gene/product links are established
    from native objects. The 1981 PcaGH alpha4beta4, four-iron preparation is distinguished
    from other species and ATCC 23975 assemblies. Recombinant PcaB N4830/pMG27NS and
    the 13.3 kDa PcaC hexamer preparation retain their separate provenance. No modern
    reference sequence is assigned to the historical 11 kDa hydrolase species.
  accessed_at: '2026-12-12T16:13:17Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: MetaCyc:PROTOCATECHUATE-ORTHO-CLEAVAGE-PWY; MetaCyc:PROTOCATECHUATE-34-DIOXYGENASE-RXN;
    RHEA:10085; MetaCyc:5.5.1.2-RXN; MetaCyc:PROTON; MetaCyc:CPD-245; MetaCyc:CPD-7737;
    MetaCyc:4-CARBOXYMUCONOLACTONE-DECARBOXYLASE-RXN; RHEA:23349; MetaCyc:3-OXOADIPATE-ENOL-LACTONASE-RXN;
    RHEA:10185; MetaCyc:ENZRXN-3343; MetaCyc:ENZRXN-3366; MetaCyc:ENZRXN-3367; MetaCyc:ENZRXN-3368;
    MetaCyc:CPLX-2721; MetaCyc:CPLX-2762; MetaCyc:CPLX-2745; MetaCyc:CPLX-2761; MetaCyc:PWY-2361;
    GO:0019618; RHEA:10084; RHEA:10184; RHEA:23348; MetaCyc:G-2285; MetaCyc:MONOMER-3185;
    MetaCyc:G-2286; MetaCyc:MONOMER-3186; MetaCyc:G-2287; MetaCyc:MONOMER-3222; MetaCyc:G-2288;
    MetaCyc:MONOMER-3206; MetaCyc:G-2289; MetaCyc:MONOMER-3221; PMID:6273403; PMID:1390752;
    PMID:7391024; PMID:7391022; PMID:6591865; PMID:1262305
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: The 1981 primary abstract supports PcaGH alpha4beta4 with four active ferric
    ions; the PcaC abstract supports the hexamer. PcaB function has native and recombinant
    primary support, while its tetramer remains database-only. Four existing regulatory
    endpoints now address pca genes, whereas protocatechuate induction of PcaGH retains
    an enzyme-production qualifier because individual pcaG/H transcript induction
    was not measured. Adipate responses and product inhibition retain the distinct
    growth and purified-enzyme assay scopes.
  accessed_at: '2026-12-12T16:13:17Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: MetaCyc:PROTOCATECHUATE-ORTHO-CLEAVAGE-PWY; MetaCyc:PROTOCATECHUATE-34-DIOXYGENASE-RXN;
    RHEA:10085; MetaCyc:5.5.1.2-RXN; MetaCyc:PROTON; MetaCyc:CPD-245; MetaCyc:CPD-7737;
    MetaCyc:4-CARBOXYMUCONOLACTONE-DECARBOXYLASE-RXN; RHEA:23349; MetaCyc:3-OXOADIPATE-ENOL-LACTONASE-RXN;
    RHEA:10185; MetaCyc:ENZRXN-3343; MetaCyc:ENZRXN-3366; MetaCyc:ENZRXN-3367; MetaCyc:ENZRXN-3368;
    MetaCyc:CPLX-2721; MetaCyc:CPLX-2762; MetaCyc:CPLX-2745; MetaCyc:CPLX-2761; MetaCyc:PWY-2361;
    GO:0019618; RHEA:10084; RHEA:10184; RHEA:23348; MetaCyc:G-2285; MetaCyc:MONOMER-3185;
    MetaCyc:G-2286; MetaCyc:MONOMER-3186; MetaCyc:G-2287; MetaCyc:MONOMER-3222; MetaCyc:G-2288;
    MetaCyc:MONOMER-3206; MetaCyc:G-2289; MetaCyc:MONOMER-3221; PMID:6273403; PMID:1390752;
    PMID:7391024; PMID:7391022; PMID:6591865; PMID:1262305
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: The historical PcaD preparation gave approximately 30–33 kDa native protein
    and an 11 kDa species only under stronger denaturation; its trimer interpretation
    is retained with unresolved assembly status. A secondary later-monomer lead has
    not been verified in the original primary source. The modern KT2440 263-residue
    protein is not an exact mapping to that historical preparation. Original PDF and
    figure pixels for the selected 1976 regulation and 1980 hydrolase text were unavailable;
    abstract-only sources retain their limited scope. PcaB tetramer has not been independently
    verified in an inspected primary oligomer measurement. Older publication metadata
    without abstracts establishes bibliographic identity only.
  accessed_at: '2026-12-12T16:13:17Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/protocatechuate-ortho-cleavage.yaml; pages/records/GO_0019618.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T16:13:17Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 46 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/protocatechuate-ortho-putida-sources.json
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
  summary: Five exact pcaH/pcaG/pcaB/pcaC/pcaD gene/product links are established
    from native objects. The 1981 PcaGH alpha4beta4, four-iron preparation is distinguished
    from other species and ATCC 23975 assemblies. Recombinant PcaB N4830/pMG27NS and
    the 13.3 kDa PcaC hexamer preparation retain their separate provenance. No modern
    reference sequence is assigned to the historical 11 kDa hydrolase species.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - GO:0019618
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Four record activities and fifteen material roles independently balance;
    three exact chemical intermediates connect the steps. The issued 5.5.1.2 reaction
    is used right-to-left with its proton and exact ChEBI identities. Six distinct
    Rhea master families across the paired records are verified independently; the
    native cycloisomerization reaction is preserved separately. The downstream oxoadipate
    pathway remains an interface.
  evidence_ids:
  - native
  target_ids:
  - GO:0019618
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: The 1981 primary abstract supports PcaGH alpha4beta4 with four active ferric
    ions; the PcaC abstract supports the hexamer. PcaB function has native and recombinant
    primary support, while its tetramer remains database-only. Four existing regulatory
    endpoints now address pca genes, whereas protocatechuate induction of PcaGH retains
    an enzyme-production qualifier because individual pcaG/H transcript induction
    was not measured. Adipate responses and product inhibition retain the distinct
    growth and purified-enzyme assay scopes.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - GO:0019618
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: unknown
  summary: All 37 baseline edges remain with revised evidence and scope; five encoding
    edges, three adipate-response edges and one hydrolase inhibition edge yield 46.
    Four exact issuing gene pages supplement XML gene/product evidence. Whole baseline,
    generated content, native objects and final draft changes were inspected. No exact
    historical protein mapping or missing assembly measurement is inferred.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Five exact pcaH/pcaG/pcaB/pcaC/pcaD gene/product links are established
      from native objects. The 1981 PcaGH alpha4beta4, four-iron preparation is distinguished
      from other species and ATCC 23975 assemblies. Recombinant PcaB N4830/pMG27NS
      and the 13.3 kDa PcaC hexamer preparation retain their separate provenance.
      No modern reference sequence is assigned to the historical 11 kDa hydrolase
      species.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Four record activities and fifteen material roles independently balance;
      three exact chemical intermediates connect the steps. The issued 5.5.1.2 reaction
      is used right-to-left with its proton and exact ChEBI identities. Six distinct
      Rhea master families across the paired records are verified independently; the
      native cycloisomerization reaction is preserved separately. The downstream oxoadipate
      pathway remains an interface.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 37 baseline edges remain with revised evidence and scope; five encoding
      edges, three adipate-response edges and one hydrolase inhibition edge yield
      46. Four exact issuing gene pages supplement XML gene/product evidence. Whole
      baseline, generated content, native objects and final draft changes were inspected.
      No exact historical protein mapping or missing assembly measurement is inferred.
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
  - GO:0019618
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
    abstract-only sources retain their limited scope. PcaB tetramer has not been independently
    verified in an inspected primary oligomer measurement. Older publication metadata
    without abstracts establishes bibliographic identity only.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - GO:0019618
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - GO:0019618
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
  - GO:0019618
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
    path: data/pathways/protocatechuate-ortho-cleavage.yaml
    role: maintained pathway record
- finding_id: pcab-assembly
  issue_key: aromatic-cleavage-20261212-pcab-assembly
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: PcaB tetramer remains a database assertion
  description: Native source records describe a tetramer, but inspected primary abstracts
    support function without establishing that assembly for the exact preparation.
  target_ids:
  - GO:0019618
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
    path: data/pathways/protocatechuate-ortho-cleavage.yaml
    role: maintained pathway record
actions:
- action_id: resolve-pcad-assembly
  description: Recover the original 1984 oligomer evidence and compare it with the
    1980 preparation, denaturation conditions, sequence and strain. Resolve the historical
    assembly only to the scope directly supported by inspected primary measurements.
  finding_ids:
  - pcad-assembly
  target_ids:
  - GO:0019618
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/protocatechuate-ortho-cleavage.yaml
    role: maintained pathway record
  acceptance_checks:
  - Inspect original preparation-specific oligomer measurements and exact sequence
    or strain identity.
  - Preserve competing historical evidence and source-access limits; write supported
    corrections through native history and save a successor assessment after required
    checks.
- action_id: resolve-pcab-assembly
  description: Recover an exact P. putida PcaB oligomer measurement, including preparation
    and strain, or retain an explicit unverified assembly annotation.
  finding_ids:
  - pcab-assembly
  target_ids:
  - GO:0019618
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/protocatechuate-ortho-cleavage.yaml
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
  abstract-only sources retain their limited scope. PcaB tetramer has not been independently
  verified in an inspected primary oligomer measurement. Older publication metadata
  without abstracts establishes bibliographic identity only.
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
