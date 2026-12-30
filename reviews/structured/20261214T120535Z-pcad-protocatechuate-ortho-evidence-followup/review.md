# Scientific self-review of Pseudomonas putida protocatechuate ortho cleavage

- Review: 20261214T120535Z-pcad-protocatechuate-ortho-evidence-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T12:04:25.183205Z
- Finished UTC: 2026-12-14T12:05:35Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The candidate retains 45 edges and withholds the historical PcaD trimer membership. Complete 1984 primary evidence strengthens the coupled product-inhibition scope; unresolved assembly and controller identity prevent a passing scientific verdict.

## Scope And Provenance

Complete maintained microbial pathway and final generated projection, with explicit successor finding history.

Selection: One exact target in the nineteen-record coordinated follow-up from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7db529a2124263baf50f773640415f8621ab223e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| GO:0019618 | data/pathways/protocatechuate-ortho-cleavage.yaml | maintained | protocatechuate catabolic process, ortho-cleavage |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | GO:0019618 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just sssom-export | passed | True | GO:0019618 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx | passed | True | GO:0019618 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just lint | passed | True | GO:0019618 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate-strict | passed | True | GO:0019618 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just check-identifiers | passed | True | GO:0019618 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate-history | passed | True | GO:0019618 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just check-pages | passed | True | GO:0019618 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate | passed | True | GO:0019618 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just test | passed | True | GO:0019618 | ========== 8331 passed, 3 skipped, 12 warnings in 3192.07s (0:53:12) =========== |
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

The candidate retains 45 edges after withholding one PcaD three-subunit membership assertion. All material coefficients, reaction directions, exact intermediate handoffs, source identities and remaining gene/regulatory scope are preserved. The legacy controller identity and historical assembly remain unresolved.

### Remaining source and physiological limits

evidence: unknown. Targets: GO:0019618.

The 1980 PRS2260 hydrolase trimer interpretation is based on apparent native and strongly denatured masses. The complete 1984 paper instead reports a monomer interpretation attributed to unpublished sequence evidence, whose underlying experiment is not supplied. The candidate removes the explicit three-subunit membership edge and retains the conflicting interpretations as limitations. The legacy MetaCyc CPLX-2761 controller and complex category remain source-scoped; physical assembly and exact identity with modern KT2440 Q88N36 remain unresolved. Original 1984 product-inhibition Methods and Results are now inspected and do not establish physiological feedback. The PcaB tetramer remains database-only, and the linked 1982 PcaGH correction remains uninspected.

### Native and generated agreement

representation: supported. Targets: GO:0019618.

The final maintained page and KGX export preserve all 45 target edges, all 19 declared coefficients, exact evidence, endpoint qualifiers and reference metadata. Every final projection change was inspected. These representation checks do not close the separately stated scientific gaps.

### New preparation-specific primary evidence

evidence: supported. Targets: GO:0019618.

The 1980 PRS2260 hydrolase trimer interpretation is based on apparent native and strongly denatured masses. The complete 1984 paper instead reports a monomer interpretation attributed to unpublished sequence evidence, whose underlying experiment is not supplied. The candidate removes the explicit three-subunit membership edge and retains the conflicting interpretations as limitations. The legacy MetaCyc CPLX-2761 controller and complex category remain source-scoped; physical assembly and exact identity with modern KT2440 Q88N36 remain unresolved. Original 1984 product-inhibition Methods and Results are now inspected and do not establish physiological feedback.

## Findings

### pcad-assembly: Historical hydrolase assembly remains unresolved

major / open / confirmed; issue key: aromatic-cleavage-20261212-pcad-assembly.

The 1980 PRS2260 hydrolase trimer interpretation is based on apparent native and strongly denatured masses. The complete 1984 paper instead reports a monomer interpretation attributed to unpublished sequence evidence, whose underlying experiment is not supplied. The candidate removes the explicit three-subunit membership edge and retains the conflicting interpretations as limitations. The legacy MetaCyc CPLX-2761 controller and complex category remain source-scoped; physical assembly and exact identity with modern KT2440 Q88N36 remain unresolved. Original 1984 product-inhibition Methods and Results are now inspected and do not establish physiological feedback.

### pcab-assembly: PcaB tetramer remains a database assertion

major / open / confirmed; issue key: aromatic-cleavage-20261212-pcab-assembly.

Native source records describe a tetramer, but inspected primary abstracts support function without establishing that assembly for the exact preparation.

## Recommended Actions And Acceptance Checks

### resolve-pcad-assembly

Seek preparation-specific assembly and sequence evidence that can reconcile the 1980 mass interpretation, the 1984 unpublished-sequence monomer statement and the legacy MetaCyc complex controller. Retain the open limitation unless inspected evidence supports a narrower identity or assembly correction.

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
| native | MetaCyc:PROTOCATECHUATE-ORTHO-CLEAVAGE-PWY; MetaCyc:PROTOCATECHUATE-34-DIOXYGENASE-RXN; RHEA:10085; MetaCyc:5.5.1.2-RXN; MetaCyc:PROTON; MetaCyc:CPD-245; MetaCyc:CPD-7737; MetaCyc:4-CARBOXYMUCONOLACTONE-DECARBOXYLASE-RXN; RHEA:23349; MetaCyc:3-OXOADIPATE-ENOL-LACTONASE-RXN; RHEA:10185; MetaCyc:ENZRXN-3343; MetaCyc:ENZRXN-3366; MetaCyc:ENZRXN-3367; MetaCyc:ENZRXN-3368; MetaCyc:CPLX-2721; MetaCyc:CPLX-2762; MetaCyc:CPLX-2745; MetaCyc:CPLX-2761; MetaCyc:PWY-2361; GO:0019618; RHEA:10084; RHEA:10184; RHEA:23348; MetaCyc:G-2285; MetaCyc:MONOMER-3185; MetaCyc:G-2286; MetaCyc:MONOMER-3186; MetaCyc:G-2287; MetaCyc:MONOMER-3222; MetaCyc:G-2288; MetaCyc:MONOMER-3206; MetaCyc:G-2289; MetaCyc:MONOMER-3221; PMID:6273403; PMID:1390752; PMID:7391024; PMID:7391022; PMID:6591865; PMID:1262305; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. Batch76 inspection and reading receipts are inherited by exact record/source equality; batch85 rebase and affected descriptions were independently compared. | supports | Four record activities and fifteen material roles independently balance; three exact chemical intermediates connect the steps. The issued 5.5.1.2 reaction is used right-to-left with its proton and exact ChEBI identities. Six distinct Rhea master families across the paired records are verified independently; the native cycloisomerization reaction is preserved separately. The downstream oxoadipate pathway remains an interface. |
| identity | MetaCyc:PROTOCATECHUATE-ORTHO-CLEAVAGE-PWY; MetaCyc:PROTOCATECHUATE-34-DIOXYGENASE-RXN; RHEA:10085; MetaCyc:5.5.1.2-RXN; MetaCyc:PROTON; MetaCyc:CPD-245; MetaCyc:CPD-7737; MetaCyc:4-CARBOXYMUCONOLACTONE-DECARBOXYLASE-RXN; RHEA:23349; MetaCyc:3-OXOADIPATE-ENOL-LACTONASE-RXN; RHEA:10185; MetaCyc:ENZRXN-3343; MetaCyc:ENZRXN-3366; MetaCyc:ENZRXN-3367; MetaCyc:ENZRXN-3368; MetaCyc:CPLX-2721; MetaCyc:CPLX-2762; MetaCyc:CPLX-2745; MetaCyc:CPLX-2761; MetaCyc:PWY-2361; GO:0019618; RHEA:10084; RHEA:10184; RHEA:23348; MetaCyc:G-2285; MetaCyc:MONOMER-3185; MetaCyc:G-2286; MetaCyc:MONOMER-3186; MetaCyc:G-2287; MetaCyc:MONOMER-3222; MetaCyc:G-2288; MetaCyc:MONOMER-3206; MetaCyc:G-2289; MetaCyc:MONOMER-3221; PMID:6273403; PMID:1390752; PMID:7391024; PMID:7391022; PMID:6591865; PMID:1262305; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. Batch76 inspection and reading receipts are inherited by exact record/source equality; batch85 rebase and affected descriptions were independently compared. | supports | Five exact pcaH/pcaG/pcaB/pcaC/pcaD gene/product links are established from native objects. The 1981 PcaGH alpha4beta4, four-iron preparation is distinguished from other species and ATCC 23975 assemblies. Recombinant PcaB N4830/pMG27NS and the 13.3 kDa PcaC hexamer preparation retain their separate provenance. No modern reference sequence is assigned to the historical 11 kDa hydrolase species. |
| primary | MetaCyc:PROTOCATECHUATE-ORTHO-CLEAVAGE-PWY; MetaCyc:PROTOCATECHUATE-34-DIOXYGENASE-RXN; RHEA:10085; MetaCyc:5.5.1.2-RXN; MetaCyc:PROTON; MetaCyc:CPD-245; MetaCyc:CPD-7737; MetaCyc:4-CARBOXYMUCONOLACTONE-DECARBOXYLASE-RXN; RHEA:23349; MetaCyc:3-OXOADIPATE-ENOL-LACTONASE-RXN; RHEA:10185; MetaCyc:ENZRXN-3343; MetaCyc:ENZRXN-3366; MetaCyc:ENZRXN-3367; MetaCyc:ENZRXN-3368; MetaCyc:CPLX-2721; MetaCyc:CPLX-2762; MetaCyc:CPLX-2745; MetaCyc:CPLX-2761; MetaCyc:PWY-2361; GO:0019618; RHEA:10084; RHEA:10184; RHEA:23348; MetaCyc:G-2285; MetaCyc:MONOMER-3185; MetaCyc:G-2286; MetaCyc:MONOMER-3186; MetaCyc:G-2287; MetaCyc:MONOMER-3222; MetaCyc:G-2288; MetaCyc:MONOMER-3206; MetaCyc:G-2289; MetaCyc:MONOMER-3221; PMID:6273403; PMID:1390752; PMID:7391024; PMID:7391022; PMID:6591865; PMID:1262305; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. Batch76 inspection and reading receipts are inherited by exact record/source equality; batch85 rebase and affected descriptions were independently compared. | supports | The 1981 primary abstract supports PcaGH alpha4beta4 with four active ferric ions; the PcaC abstract supports the hexamer. PcaB function has native and recombinant primary support, while its tetramer remains database-only. Four existing regulatory endpoints now address pca genes, whereas protocatechuate induction of PcaGH retains an enzyme-production qualifier because individual pcaG/H transcript induction was not measured. Adipate responses and product inhibition retain the distinct growth and purified-enzyme assay scopes. |
| boundaries | MetaCyc:PROTOCATECHUATE-ORTHO-CLEAVAGE-PWY; MetaCyc:PROTOCATECHUATE-34-DIOXYGENASE-RXN; RHEA:10085; MetaCyc:5.5.1.2-RXN; MetaCyc:PROTON; MetaCyc:CPD-245; MetaCyc:CPD-7737; MetaCyc:4-CARBOXYMUCONOLACTONE-DECARBOXYLASE-RXN; RHEA:23349; MetaCyc:3-OXOADIPATE-ENOL-LACTONASE-RXN; RHEA:10185; MetaCyc:ENZRXN-3343; MetaCyc:ENZRXN-3366; MetaCyc:ENZRXN-3367; MetaCyc:ENZRXN-3368; MetaCyc:CPLX-2721; MetaCyc:CPLX-2762; MetaCyc:CPLX-2745; MetaCyc:CPLX-2761; MetaCyc:PWY-2361; GO:0019618; RHEA:10084; RHEA:10184; RHEA:23348; MetaCyc:G-2285; MetaCyc:MONOMER-3185; MetaCyc:G-2286; MetaCyc:MONOMER-3186; MetaCyc:G-2287; MetaCyc:MONOMER-3222; MetaCyc:G-2288; MetaCyc:MONOMER-3206; MetaCyc:G-2289; MetaCyc:MONOMER-3221; PMID:6273403; PMID:1390752; PMID:7391024; PMID:7391022; PMID:6591865; PMID:1262305; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. Batch76 inspection and reading receipts are inherited by exact record/source equality; batch85 rebase and affected descriptions were independently compared. | supports | The 1980 PRS2260 hydrolase trimer interpretation is based on apparent native and strongly denatured masses. The complete 1984 paper instead reports a monomer interpretation attributed to unpublished sequence evidence, whose underlying experiment is not supplied. The candidate removes the explicit three-subunit membership edge and retains the conflicting interpretations as limitations. The legacy MetaCyc CPLX-2761 controller and complex category remain source-scoped; physical assembly and exact identity with modern KT2440 Q88N36 remain unresolved. Original 1984 product-inhibition Methods and Results are now inspected and do not establish physiological feedback. The PcaB tetramer remains database-only, and the linked 1982 PcaGH correction remains uninspected. |
| correction-access | PMID:6273403; JBC 257:4010 (1982 correction); batch85 correction-library-get/list and publisher access receipts; protocatechuate-rebase.json | supports | The indexed link to the correction is recorded, but its contents could not be inspected. Historical alpha/beta assembly and iron claims remain reports of the 1981 abstract, not correction-verified conclusions. |
| projection | data/pathways/protocatechuate-ortho-cleavage.yaml; pages/records/GO_0019618.html; Complete maintained graph and generated projection, reconstructed from the fully read private projection plus every final residual change; final-projection-reading.json and final-projection-checks.json. | supports | The final maintained page and KGX export preserve all 45 target edges, all 19 declared coefficients, exact evidence, endpoint qualifiers and reference metadata. Every final projection change was inspected. These representation checks do not close the separately stated scientific gaps. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/protocatechuate-ortho-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |
| pcad-followup | PMID:6591865; DOI:10.1007/BF00413008; Complete original publisher PDF, printed pp.102–105, especially Methods and Results p.103; exact source/object/catalog hashes in the follow-up curation ledger. | supports | The 1980 PRS2260 hydrolase trimer interpretation is based on apparent native and strongly denatured masses. The complete 1984 paper instead reports a monomer interpretation attributed to unpublished sequence evidence, whose underlying experiment is not supplied. The candidate removes the explicit three-subunit membership edge and retains the conflicting interpretations as limitations. The legacy MetaCyc CPLX-2761 controller and complex category remain source-scoped; physical assembly and exact identity with modern KT2440 Q88N36 remain unresolved. Original 1984 product-inhibition Methods and Results are now inspected and do not establish physiological feedback. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The 1980 PRS2260 hydrolase trimer interpretation is based on apparent native and strongly denatured masses. The complete 1984 paper instead reports a monomer interpretation attributed to unpublished sequence evidence, whose underlying experiment is not supplied. The candidate removes the explicit three-subunit membership edge and retains the conflicting interpretations as limitations. The legacy MetaCyc CPLX-2761 controller and complex category remain source-scoped; physical assembly and exact identity with modern KT2440 Q88N36 remain unresolved. Original 1984 product-inhibition Methods and Results are now inspected and do not establish physiological feedback. The PcaB tetramer remains database-only, and the linked 1982 PcaGH correction remains uninspected.
- No direct inducer binding, universal native oligomer, physiological inhibitor concentration or independent/human approval is claimed. Growth-associated enzyme activity is not equated with a direct transcript measurement.
- The 1982 correction to PMID:6273403 has not been read. This supplemental edit does not resolve the existing PcaB or PcaD assembly findings.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- This successor assessment is bound to the applied native record, complete final projection reading, required checks and current canonical inspection. Historical source-access dates and predecessor finding links are preserved.
- Historical reviews remain immutable. Scientific uncertainties and unavailable evidence remain explicit; this review does not establish whole-corpus completion.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T120535Z-pcad-protocatechuate-ortho-evidence-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Pseudomonas putida protocatechuate ortho cleavage
started_at: '2026-12-14T12:04:25.183205Z'
finished_at: '2026-12-14T12:05:35Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent curated and reassessed the pathway; no independent
    or human approval is claimed.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: needs_curation
scientific_review: true
summary: The candidate retains 45 edges and withholds the historical PcaD trimer membership.
  Complete 1984 primary evidence strengthens the coupled product-inhibition scope;
  unresolved assembly and controller identity prevent a passing scientific verdict.
source:
  git_revision: 7db529a2124263baf50f773640415f8621ab223e
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 1770d8e79533c12a76ec91dde25c39d4c0f99f5026a096e5e0d7d1e4c93504ba
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: d84c3f3a3030d35762ab0cb318bcbec6b166019c6ccf47bcce96d533bfef5040
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: c45701a0915b598520699f180426a808e1ae96ba402e5ba09188c72df131e44f
    role: context
  - path: data/pathways/protocatechuate-ortho-cleavage.yaml
    sha256: e8459be7453282cc67aa7aef2f37fd386d4ba0cbf48ba57b06c6540fe494ebfc
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 04a914058eed153260c681f4f131cb9aff7063693d7f36b18a4d088b01659ba9
    role: context
  - path: research/causal_graphs/2026-12-10/coordinated-primary-followups-curation.json
    sha256: 4ef21176855d1f313ea2f844ee31a3565f65deb455982609d65ed8b8569214c5
    role: context
  - path: reviews/structured/20261213T054726Z-protocatechuate-ortho-causal-graph/review.yaml
    sha256: 3453ed27970fef89ad5ca9be336a122c32aa5525c87f78ebf42e10274550ea2c
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: 2e45ba21ec5df6232a0675cc4e09e9442fd10abec7185bf55e842a296f2a3a64
    role: context
  - path: src/pathwaymech/schema.py
    sha256: 2cccc606f5e21deacf581271dc542b15f9c46200a2ec5da259815d1a925cb3ed
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 3eef4b6b8ed55f6ed6f021abb4328084d1cc45a408f9d9f9badb2314151668ff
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
  description: Complete maintained microbial pathway and final generated projection,
    with explicit successor finding history.
  selection: One exact target in the nineteen-record coordinated follow-up from the
    frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - GO:0019618
checks:
- check_id: check-1
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - GO:0019618
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-2
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - GO:0019618
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - GO:0019618
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-4
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - GO:0019618
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-5
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - GO:0019618
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-6
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - GO:0019618
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-7
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - GO:0019618
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-8
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - GO:0019618
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-9
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - GO:0019618
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-10
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - GO:0019618
  summary: ========== 8331 passed, 3 skipped, 12 warnings in 3192.07s (0:53:12) ===========
- check_id: check-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - GO:0019618
  summary: No whitespace errors.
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
    receipts. Batch76 inspection and reading receipts are inherited by exact record/source
    equality; batch85 rebase and affected descriptions were independently compared.
  summary: Four record activities and fifteen material roles independently balance;
    three exact chemical intermediates connect the steps. The issued 5.5.1.2 reaction
    is used right-to-left with its proton and exact ChEBI identities. Six distinct
    Rhea master families across the paired records are verified independently; the
    native cycloisomerization reaction is preserved separately. The downstream oxoadipate
    pathway remains an interface.
  accessed_at: '2026-12-13T05:47:26Z'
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
    receipts. Batch76 inspection and reading receipts are inherited by exact record/source
    equality; batch85 rebase and affected descriptions were independently compared.
  summary: Five exact pcaH/pcaG/pcaB/pcaC/pcaD gene/product links are established
    from native objects. The 1981 PcaGH alpha4beta4, four-iron preparation is distinguished
    from other species and ATCC 23975 assemblies. Recombinant PcaB N4830/pMG27NS and
    the 13.3 kDa PcaC hexamer preparation retain their separate provenance. No modern
    reference sequence is assigned to the historical 11 kDa hydrolase species.
  accessed_at: '2026-12-13T05:47:26Z'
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
    receipts. Batch76 inspection and reading receipts are inherited by exact record/source
    equality; batch85 rebase and affected descriptions were independently compared.
  summary: The 1981 primary abstract supports PcaGH alpha4beta4 with four active ferric
    ions; the PcaC abstract supports the hexamer. PcaB function has native and recombinant
    primary support, while its tetramer remains database-only. Four existing regulatory
    endpoints now address pca genes, whereas protocatechuate induction of PcaGH retains
    an enzyme-production qualifier because individual pcaG/H transcript induction
    was not measured. Adipate responses and product inhibition retain the distinct
    growth and purified-enzyme assay scopes.
  accessed_at: '2026-12-13T05:47:26Z'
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
    receipts. Batch76 inspection and reading receipts are inherited by exact record/source
    equality; batch85 rebase and affected descriptions were independently compared.
  summary: The 1980 PRS2260 hydrolase trimer interpretation is based on apparent native
    and strongly denatured masses. The complete 1984 paper instead reports a monomer
    interpretation attributed to unpublished sequence evidence, whose underlying experiment
    is not supplied. The candidate removes the explicit three-subunit membership edge
    and retains the conflicting interpretations as limitations. The legacy MetaCyc
    CPLX-2761 controller and complex category remain source-scoped; physical assembly
    and exact identity with modern KT2440 Q88N36 remain unresolved. Original 1984
    product-inhibition Methods and Results are now inspected and do not establish
    physiological feedback. The PcaB tetramer remains database-only, and the linked
    1982 PcaGH correction remains uninspected.
  accessed_at: '2026-12-14T02:45:40.409794Z'
  support: supports
- evidence_id: correction-access
  kind: search
  reference: PMID:6273403; JBC 257:4010 (1982 correction)
  locator: batch85 correction-library-get/list and publisher access receipts; protocatechuate-rebase.json
  summary: The indexed link to the correction is recorded, but its contents could
    not be inspected. Historical alpha/beta assembly and iron claims remain reports
    of the 1981 abstract, not correction-verified conclusions.
  search_scope: Bounded to the correction linked to PMID:6273403, JBC volume257 page4010
    (1982), using the recorded literature catalog/get queries and publisher access
    attempts. This records unresolved access to that correction, not an exhaustive
    search of all protocatechuate literature or evidence that no correction exists.
  accessed_at: '2026-12-13T05:47:26Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/protocatechuate-ortho-cleavage.yaml; pages/records/GO_0019618.html
  locator: Complete maintained graph and generated projection, reconstructed from
    the fully read private projection plus every final residual change; final-projection-reading.json
    and final-projection-checks.json.
  accessed_at: '2026-12-14T10:06:01.624306Z'
  support: supports
  summary: The final maintained page and KGX export preserve all 45 target edges,
    all 19 declared coefficients, exact evidence, endpoint qualifiers and reference
    metadata. Every final projection change was inspected. These representation checks
    do not close the separately stated scientific gaps.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/protocatechuate-ortho-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-13T05:47:26Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
- evidence_id: pcad-followup
  kind: primary_source
  reference: PMID:6591865; DOI:10.1007/BF00413008
  locator: Complete original publisher PDF, printed pp.102–105, especially Methods
    and Results p.103; exact source/object/catalog hashes in the follow-up curation
    ledger.
  accessed_at: '2026-12-14T02:45:40.409794Z'
  support: supports
  summary: The 1980 PRS2260 hydrolase trimer interpretation is based on apparent native
    and strongly denatured masses. The complete 1984 paper instead reports a monomer
    interpretation attributed to unpublished sequence evidence, whose underlying experiment
    is not supplied. The candidate removes the explicit three-subunit membership edge
    and retains the conflicting interpretations as limitations. The legacy MetaCyc
    CPLX-2761 controller and complex category remain source-scoped; physical assembly
    and exact identity with modern KT2440 Q88N36 remain unresolved. Original 1984
    product-inhibition Methods and Results are now inspected and do not establish
    physiological feedback.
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
  summary: The candidate retains 45 edges after withholding one PcaD three-subunit
    membership assertion. All material coefficients, reaction directions, exact intermediate
    handoffs, source identities and remaining gene/regulatory scope are preserved.
    The legacy controller identity and historical assembly remain unresolved.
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
    value: The candidate retains 45 edges after withholding one PcaD three-subunit
      membership assertion. All material coefficients, reaction directions, exact
      intermediate handoffs, source identities and remaining gene/regulatory scope
      are preserved. The legacy controller identity and historical assembly remain
      unresolved.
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
  summary: The 1980 PRS2260 hydrolase trimer interpretation is based on apparent native
    and strongly denatured masses. The complete 1984 paper instead reports a monomer
    interpretation attributed to unpublished sequence evidence, whose underlying experiment
    is not supplied. The candidate removes the explicit three-subunit membership edge
    and retains the conflicting interpretations as limitations. The legacy MetaCyc
    CPLX-2761 controller and complex category remain source-scoped; physical assembly
    and exact identity with modern KT2440 Q88N36 remain unresolved. Original 1984
    product-inhibition Methods and Results are now inspected and do not establish
    physiological feedback. The PcaB tetramer remains database-only, and the linked
    1982 PcaGH correction remains uninspected.
  evidence_ids:
  - boundaries
  - primary
  - correction-access
  target_ids:
  - GO:0019618
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The final maintained page and KGX export preserve all 45 target edges,
    all 19 declared coefficients, exact evidence, endpoint qualifiers and reference
    metadata. Every final projection change was inspected. These representation checks
    do not close the separately stated scientific gaps.
  target_ids:
  - GO:0019618
  evidence_ids:
  - projection
- assessment_id: pcad-followup
  area: evidence
  topic: New preparation-specific primary evidence
  outcome: supported
  summary: The 1980 PRS2260 hydrolase trimer interpretation is based on apparent native
    and strongly denatured masses. The complete 1984 paper instead reports a monomer
    interpretation attributed to unpublished sequence evidence, whose underlying experiment
    is not supplied. The candidate removes the explicit three-subunit membership edge
    and retains the conflicting interpretations as limitations. The legacy MetaCyc
    CPLX-2761 controller and complex category remain source-scoped; physical assembly
    and exact identity with modern KT2440 Q88N36 remain unresolved. Original 1984
    product-inhibition Methods and Results are now inspected and do not establish
    physiological feedback.
  evidence_ids:
  - pcad-followup
  target_ids:
  - GO:0019618
findings:
- finding_id: pcad-assembly
  issue_key: aromatic-cleavage-20261212-pcad-assembly
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Historical hydrolase assembly remains unresolved
  description: The 1980 PRS2260 hydrolase trimer interpretation is based on apparent
    native and strongly denatured masses. The complete 1984 paper instead reports
    a monomer interpretation attributed to unpublished sequence evidence, whose underlying
    experiment is not supplied. The candidate removes the explicit three-subunit membership
    edge and retains the conflicting interpretations as limitations. The legacy MetaCyc
    CPLX-2761 controller and complex category remain source-scoped; physical assembly
    and exact identity with modern KT2440 Q88N36 remain unresolved. Original 1984
    product-inhibition Methods and Results are now inspected and do not establish
    physiological feedback.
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
  - pcad-followup
  normalization_reason: Recovering the 1984 original closes the access gap but does
    not expose its unpublished sequence evidence or settle the legacy complex controller
    identity.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/protocatechuate-ortho-cleavage.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261213T054726Z-protocatechuate-ortho-causal-graph
    finding_id: pcad-assembly
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T161317Z-protocatechuate-ortho-putida-causal-graph
    finding_id: pcad-assembly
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
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261213T054726Z-protocatechuate-ortho-causal-graph
    finding_id: pcab-assembly
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T161317Z-protocatechuate-ortho-putida-causal-graph
    finding_id: pcab-assembly
actions:
- action_id: resolve-pcad-assembly
  description: Seek preparation-specific assembly and sequence evidence that can reconcile
    the 1980 mass interpretation, the 1984 unpublished-sequence monomer statement
    and the legacy MetaCyc complex controller. Retain the open limitation unless inspected
    evidence supports a narrower identity or assembly correction.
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
- The 1980 PRS2260 hydrolase trimer interpretation is based on apparent native and
  strongly denatured masses. The complete 1984 paper instead reports a monomer interpretation
  attributed to unpublished sequence evidence, whose underlying experiment is not
  supplied. The candidate removes the explicit three-subunit membership edge and retains
  the conflicting interpretations as limitations. The legacy MetaCyc CPLX-2761 controller
  and complex category remain source-scoped; physical assembly and exact identity
  with modern KT2440 Q88N36 remain unresolved. Original 1984 product-inhibition Methods
  and Results are now inspected and do not establish physiological feedback. The PcaB
  tetramer remains database-only, and the linked 1982 PcaGH correction remains uninspected.
- No direct inducer binding, universal native oligomer, physiological inhibitor concentration
  or independent/human approval is claimed. Growth-associated enzyme activity is not
  equated with a direct transcript measurement.
- The 1982 correction to PMID:6273403 has not been read. This supplemental edit does
  not resolve the existing PcaB or PcaD assembly findings.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261213T054726Z-protocatechuate-ortho-causal-graph
  relationship: Successor observation of the complete updated target; all predecessor
    findings have explicit linked observations and immutable history is preserved.
notes:
- This successor assessment is bound to the applied native record, complete final
  projection reading, required checks and current canonical inspection. Historical
  source-access dates and predecessor finding links are preserved.
- Historical reviews remain immutable. Scientific uncertainties and unavailable evidence
  remain explicit; this review does not establish whole-corpus completion.
```
