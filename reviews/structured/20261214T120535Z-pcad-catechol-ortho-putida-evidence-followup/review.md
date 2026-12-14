# Scientific self-review of Pseudomonas putida catechol ortho cleavage

- Review: 20261214T120535Z-pcad-catechol-ortho-putida-evidence-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T12:04:25.183205Z
- Finished UTC: 2026-12-14T12:05:35Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The candidate retains 39 edges and withholds the historical PcaD trimer membership. Complete 1984 primary evidence strengthens the coupled product-inhibition scope; unresolved assembly and controller identity prevent a passing scientific verdict.

## Scope And Provenance

Complete maintained microbial pathway and final generated projection, with explicit successor finding history.

Selection: One exact target in the nineteen-record coordinated follow-up from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7db529a2124263baf50f773640415f8621ab223e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | data/pathways/catechol-degradation-to-beta-ketoadipate.yaml | maintained | catechol degradation to β-ketoadipate |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just sssom-export | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just lint | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate-strict | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate-history | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just check-pages | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just test | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | ========== 8331 passed, 3 skipped, 12 warnings in 3192.07s (0:53:12) =========== |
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

The candidate retains 39 edges after withholding one PcaD three-subunit membership assertion. All material coefficients, reaction directions, exact intermediate handoffs, source identities and remaining gene/regulatory scope are preserved. The legacy controller identity and historical assembly remain unresolved.

### Remaining source and physiological limits

evidence: unknown. Targets: MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY.

The 1980 PRS2260 hydrolase trimer interpretation is based on apparent native and strongly denatured masses. The complete 1984 paper instead reports a monomer interpretation attributed to unpublished sequence evidence, whose underlying experiment is not supplied. The candidate removes the explicit three-subunit membership edge and retains the conflicting interpretations as limitations. The legacy MetaCyc CPLX-2761 controller and complex category remain source-scoped; physical assembly and exact identity with modern KT2440 Q88N36 remain unresolved. Original 1984 product-inhibition Methods and Results are now inspected and do not establish physiological feedback.

### Native and generated agreement

representation: supported. Targets: MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY.

The final maintained page and KGX export preserve all 39 target edges, all 16 declared coefficients, exact evidence, endpoint qualifiers and reference metadata. Every final projection change was inspected. These representation checks do not close the separately stated scientific gaps.

### New preparation-specific primary evidence

evidence: supported. Targets: MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY.

The 1980 PRS2260 hydrolase trimer interpretation is based on apparent native and strongly denatured masses. The complete 1984 paper instead reports a monomer interpretation attributed to unpublished sequence evidence, whose underlying experiment is not supplied. The candidate removes the explicit three-subunit membership edge and retains the conflicting interpretations as limitations. The legacy MetaCyc CPLX-2761 controller and complex category remain source-scoped; physical assembly and exact identity with modern KT2440 Q88N36 remain unresolved. Original 1984 product-inhibition Methods and Results are now inspected and do not establish physiological feedback.

## Findings

### pcad-assembly: Historical hydrolase assembly remains unresolved

major / open / confirmed; issue key: aromatic-cleavage-20261212-pcad-assembly.

The 1980 PRS2260 hydrolase trimer interpretation is based on apparent native and strongly denatured masses. The complete 1984 paper instead reports a monomer interpretation attributed to unpublished sequence evidence, whose underlying experiment is not supplied. The candidate removes the explicit three-subunit membership edge and retains the conflicting interpretations as limitations. The legacy MetaCyc CPLX-2761 controller and complex category remain source-scoped; physical assembly and exact identity with modern KT2440 Q88N36 remain unresolved. Original 1984 product-inhibition Methods and Results are now inspected and do not establish physiological feedback.

## Recommended Actions And Acceptance Checks

### resolve-pcad-assembly

Seek preparation-specific assembly and sequence evidence that can reconcile the 1980 mass interpretation, the 1984 unpublished-sequence monomer statement and the legacy MetaCyc complex controller. Retain the open limitation unless inspected evidence supports a narrower identity or assembly correction.

- Inspect original preparation-specific oligomer measurements and exact sequence or strain identity.
- Preserve competing historical evidence and source-access limits; write supported corrections through native history and save a successor assessment after required checks.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY; MetaCyc:CATECHOL-12-DIOXYGENASE-RXN; RHEA:23853; MetaCyc:MUCONATE-CYCLOISOMERASE-RXN; RHEA:30033; MetaCyc:MUCONOLACTONE-DELTA-ISOMERASE-RXN; RHEA:12349; MetaCyc:3-OXOADIPATE-ENOL-LACTONASE-RXN; RHEA:10185; MetaCyc:CPLX-2842; MetaCyc:MONOMER-3422; MetaCyc:ENZRXN-3585; MetaCyc:CPLX-2843; MetaCyc:MONOMER-3423; MetaCyc:ENZRXN-3586; MetaCyc:CPLX-2844; MetaCyc:MONOMER-3424; MetaCyc:ENZRXN-3587; MetaCyc:CPLX-2761; MetaCyc:MONOMER-3221; MetaCyc:ENZRXN-3368; MetaCyc:PWY-2361; PMID:7391022; DOI:10.2210/pdb2azq/pdb; RHEA:10184; RHEA:12348; RHEA:23852; RHEA:30031; MetaCyc:G-2485; MetaCyc:G-2486; UniProtKB:P08310; MetaCyc:G-2487; UniProtKB:P00948; MetaCyc:G-2289; PMID:3214177; PMID:16171781; PMID:3999146; PMID:3612800; PMID:2926818; PMID:2449420; PMID:6591865; PMID:1262305; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Four record activities and thirteen material roles independently balance; three exact intermediates link ring cleavage, cycloisomerization, isomerization and hydrolase steps. The muconolactone isomerase direction is reverse to its Rhea master, with exact R-lactone identity preserved. The downstream PWY-2361 interface carries no unsupported extra catalytic chemistry. |
| identity | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY; MetaCyc:CATECHOL-12-DIOXYGENASE-RXN; RHEA:23853; MetaCyc:MUCONATE-CYCLOISOMERASE-RXN; RHEA:30033; MetaCyc:MUCONOLACTONE-DELTA-ISOMERASE-RXN; RHEA:12349; MetaCyc:3-OXOADIPATE-ENOL-LACTONASE-RXN; RHEA:10185; MetaCyc:CPLX-2842; MetaCyc:MONOMER-3422; MetaCyc:ENZRXN-3585; MetaCyc:CPLX-2843; MetaCyc:MONOMER-3423; MetaCyc:ENZRXN-3586; MetaCyc:CPLX-2844; MetaCyc:MONOMER-3424; MetaCyc:ENZRXN-3587; MetaCyc:CPLX-2761; MetaCyc:MONOMER-3221; MetaCyc:ENZRXN-3368; MetaCyc:PWY-2361; PMID:7391022; DOI:10.2210/pdb2azq/pdb; RHEA:10184; RHEA:12348; RHEA:23852; RHEA:30031; MetaCyc:G-2485; MetaCyc:G-2486; UniProtKB:P08310; MetaCyc:G-2487; UniProtKB:P00948; MetaCyc:G-2289; PMID:3214177; PMID:16171781; PMID:3999146; PMID:3612800; PMID:2926818; PMID:2449420; PMID:6591865; PMID:1262305; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Native catA/catB/catC/pcaD gene and product identities are explicit. Exact reciprocal reviewed mappings support CatB P08310 and CatC P00948. The mt-2 CatA dimer preparation is separate from the C1 beta-beta crystal structure and its deposited sequence conflicts. Unreviewed C1 Q51433 is not substituted for the deleted historical protein accession. PRS2000-lineage regulatory observations remain separate from purified structural preparations. |
| primary | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY; MetaCyc:CATECHOL-12-DIOXYGENASE-RXN; RHEA:23853; MetaCyc:MUCONATE-CYCLOISOMERASE-RXN; RHEA:30033; MetaCyc:MUCONOLACTONE-DELTA-ISOMERASE-RXN; RHEA:12349; MetaCyc:3-OXOADIPATE-ENOL-LACTONASE-RXN; RHEA:10185; MetaCyc:CPLX-2842; MetaCyc:MONOMER-3422; MetaCyc:ENZRXN-3585; MetaCyc:CPLX-2843; MetaCyc:MONOMER-3423; MetaCyc:ENZRXN-3586; MetaCyc:CPLX-2844; MetaCyc:MONOMER-3424; MetaCyc:ENZRXN-3587; MetaCyc:CPLX-2761; MetaCyc:MONOMER-3221; MetaCyc:ENZRXN-3368; MetaCyc:PWY-2361; PMID:7391022; DOI:10.2210/pdb2azq/pdb; RHEA:10184; RHEA:12348; RHEA:23852; RHEA:30031; MetaCyc:G-2485; MetaCyc:G-2486; UniProtKB:P08310; MetaCyc:G-2487; UniProtKB:P00948; MetaCyc:G-2289; PMID:3214177; PMID:16171781; PMID:3999146; PMID:3612800; PMID:2926818; PMID:2449420; PMID:6591865; PMID:1262305; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Inspected primary abstracts support the mt-2 CatA dimer, CatB octamer with required manganese and CatC decamer. The C1 deposited Fe(III) model is scoped to its crystal preparation. Selected 1976 Methods/Results support adipate-associated CatB/C and hydrolase enzyme production in specified growth assays, not direct individual transcripts or inducer binding. The 1984 abstract reports about 50 percent P. putida hydrolase inhibition at 10 mM oxoadipate and explicitly questions physiological relevance. |
| boundaries | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY; MetaCyc:CATECHOL-12-DIOXYGENASE-RXN; RHEA:23853; MetaCyc:MUCONATE-CYCLOISOMERASE-RXN; RHEA:30033; MetaCyc:MUCONOLACTONE-DELTA-ISOMERASE-RXN; RHEA:12349; MetaCyc:3-OXOADIPATE-ENOL-LACTONASE-RXN; RHEA:10185; MetaCyc:CPLX-2842; MetaCyc:MONOMER-3422; MetaCyc:ENZRXN-3585; MetaCyc:CPLX-2843; MetaCyc:MONOMER-3423; MetaCyc:ENZRXN-3586; MetaCyc:CPLX-2844; MetaCyc:MONOMER-3424; MetaCyc:ENZRXN-3587; MetaCyc:CPLX-2761; MetaCyc:MONOMER-3221; MetaCyc:ENZRXN-3368; MetaCyc:PWY-2361; PMID:7391022; DOI:10.2210/pdb2azq/pdb; RHEA:10184; RHEA:12348; RHEA:23852; RHEA:30031; MetaCyc:G-2485; MetaCyc:G-2486; UniProtKB:P08310; MetaCyc:G-2487; UniProtKB:P00948; MetaCyc:G-2289; PMID:3214177; PMID:16171781; PMID:3999146; PMID:3612800; PMID:2926818; PMID:2449420; PMID:6591865; PMID:1262305; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The 1980 PRS2260 hydrolase trimer interpretation is based on apparent native and strongly denatured masses. The complete 1984 paper instead reports a monomer interpretation attributed to unpublished sequence evidence, whose underlying experiment is not supplied. The candidate removes the explicit three-subunit membership edge and retains the conflicting interpretations as limitations. The legacy MetaCyc CPLX-2761 controller and complex category remain source-scoped; physical assembly and exact identity with modern KT2440 Q88N36 remain unresolved. Original 1984 product-inhibition Methods and Results are now inspected and do not establish physiological feedback. |
| projection | data/pathways/catechol-degradation-to-beta-ketoadipate.yaml; pages/records/MetaCyc_CATECHOL-ORTHO-CLEAVAGE-PWY.html; Complete maintained graph and generated projection, reconstructed from the fully read private projection plus every final residual change; final-projection-reading.json and final-projection-checks.json. | supports | The final maintained page and KGX export preserve all 39 target edges, all 16 declared coefficients, exact evidence, endpoint qualifiers and reference metadata. Every final projection change was inspected. These representation checks do not close the separately stated scientific gaps. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/catechol-ortho-putida-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |
| pcad-followup | PMID:6591865; DOI:10.1007/BF00413008; Complete original publisher PDF, printed pp.102–105, especially Methods and Results p.103; exact source/object/catalog hashes in the follow-up curation ledger. | supports | The 1980 PRS2260 hydrolase trimer interpretation is based on apparent native and strongly denatured masses. The complete 1984 paper instead reports a monomer interpretation attributed to unpublished sequence evidence, whose underlying experiment is not supplied. The candidate removes the explicit three-subunit membership edge and retains the conflicting interpretations as limitations. The legacy MetaCyc CPLX-2761 controller and complex category remain source-scoped; physical assembly and exact identity with modern KT2440 Q88N36 remain unresolved. Original 1984 product-inhibition Methods and Results are now inspected and do not establish physiological feedback. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The 1980 PRS2260 hydrolase trimer interpretation is based on apparent native and strongly denatured masses. The complete 1984 paper instead reports a monomer interpretation attributed to unpublished sequence evidence, whose underlying experiment is not supplied. The candidate removes the explicit three-subunit membership edge and retains the conflicting interpretations as limitations. The legacy MetaCyc CPLX-2761 controller and complex category remain source-scoped; physical assembly and exact identity with modern KT2440 Q88N36 remain unresolved. Original 1984 product-inhibition Methods and Results are now inspected and do not establish physiological feedback.
- No direct inducer binding, universal native oligomer, physiological inhibitor concentration or independent/human approval is claimed. Growth-associated enzyme activity is not equated with a direct transcript measurement.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- This successor assessment is bound to the applied native record, complete final projection reading, required checks and current canonical inspection. Historical source-access dates and predecessor finding links are preserved.
- Historical reviews remain immutable. Scientific uncertainties and unavailable evidence remain explicit; this review does not establish whole-corpus completion.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T120535Z-pcad-catechol-ortho-putida-evidence-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Pseudomonas putida catechol ortho cleavage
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
summary: The candidate retains 39 edges and withholds the historical PcaD trimer membership.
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
  - path: data/pathways/catechol-degradation-to-beta-ketoadipate.yaml
    sha256: a8a4874a5d49024c907bf1af313c09bc234427db9df0ec93f85974390b47e124
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 04a914058eed153260c681f4f131cb9aff7063693d7f36b18a4d088b01659ba9
    role: context
  - path: research/causal_graphs/2026-12-10/coordinated-primary-followups-curation.json
    sha256: 4ef21176855d1f313ea2f844ee31a3565f65deb455982609d65ed8b8569214c5
    role: context
  - path: reviews/structured/20261212T161317Z-catechol-ortho-putida-causal-graph/review.yaml
    sha256: 776bbf1fb14efdabe32dbf31b1c3122cace3576fc181745b5e6e2ba6f5b4719a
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
- target_id: MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
  path: data/pathways/catechol-degradation-to-beta-ketoadipate.yaml
  label: catechol degradation to β-ketoadipate
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/catechol-degradation-to-beta-ketoadipate.yaml
    role: maintained pathway record
scope:
  description: Complete maintained microbial pathway and final generated projection,
    with explicit successor finding history.
  selection: One exact target in the nineteen-record coordinated follow-up from the
    frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
checks:
- check_id: check-1
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-2
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-4
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-5
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-6
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-7
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-8
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-9
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-10
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
  summary: ========== 8331 passed, 3 skipped, 12 warnings in 3192.07s (0:53:12) ===========
- check_id: check-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
  summary: No whitespace errors.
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
  summary: The 1980 PRS2260 hydrolase trimer interpretation is based on apparent native
    and strongly denatured masses. The complete 1984 paper instead reports a monomer
    interpretation attributed to unpublished sequence evidence, whose underlying experiment
    is not supplied. The candidate removes the explicit three-subunit membership edge
    and retains the conflicting interpretations as limitations. The legacy MetaCyc
    CPLX-2761 controller and complex category remain source-scoped; physical assembly
    and exact identity with modern KT2440 Q88N36 remain unresolved. Original 1984
    product-inhibition Methods and Results are now inspected and do not establish
    physiological feedback.
  accessed_at: '2026-12-14T02:45:40.409794Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/catechol-degradation-to-beta-ketoadipate.yaml; pages/records/MetaCyc_CATECHOL-ORTHO-CLEAVAGE-PWY.html
  locator: Complete maintained graph and generated projection, reconstructed from
    the fully read private projection plus every final residual change; final-projection-reading.json
    and final-projection-checks.json.
  accessed_at: '2026-12-14T10:06:01.624306Z'
  support: supports
  summary: The final maintained page and KGX export preserve all 39 target edges,
    all 16 declared coefficients, exact evidence, endpoint qualifiers and reference
    metadata. Every final projection change was inspected. These representation checks
    do not close the separately stated scientific gaps.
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
  summary: The candidate retains 39 edges after withholding one PcaD three-subunit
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
    value: The candidate retains 39 edges after withholding one PcaD three-subunit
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
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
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
    physiological feedback.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The final maintained page and KGX export preserve all 39 target edges,
    all 16 declared coefficients, exact evidence, endpoint qualifiers and reference
    metadata. Every final projection change was inspected. These representation checks
    do not close the separately stated scientific gaps.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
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
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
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
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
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
    path: data/pathways/catechol-degradation-to-beta-ketoadipate.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T161317Z-catechol-ortho-putida-causal-graph
    finding_id: pcad-assembly
actions:
- action_id: resolve-pcad-assembly
  description: Seek preparation-specific assembly and sequence evidence that can reconcile
    the 1980 mass interpretation, the 1984 unpublished-sequence monomer statement
    and the legacy MetaCyc complex controller. Retain the open limitation unless inspected
    evidence supports a narrower identity or assembly correction.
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
- The 1980 PRS2260 hydrolase trimer interpretation is based on apparent native and
  strongly denatured masses. The complete 1984 paper instead reports a monomer interpretation
  attributed to unpublished sequence evidence, whose underlying experiment is not
  supplied. The candidate removes the explicit three-subunit membership edge and retains
  the conflicting interpretations as limitations. The legacy MetaCyc CPLX-2761 controller
  and complex category remain source-scoped; physical assembly and exact identity
  with modern KT2440 Q88N36 remain unresolved. Original 1984 product-inhibition Methods
  and Results are now inspected and do not establish physiological feedback.
- No direct inducer binding, universal native oligomer, physiological inhibitor concentration
  or independent/human approval is claimed. Growth-associated enzyme activity is not
  equated with a direct transcript measurement.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261212T161317Z-catechol-ortho-putida-causal-graph
  relationship: Successor observation of the complete updated target; all predecessor
    findings have explicit linked observations and immutable history is preserved.
notes:
- This successor assessment is bound to the applied native record, complete final
  projection reading, required checks and current canonical inspection. Historical
  source-access dates and predecessor finding links are preserved.
- Historical reviews remain immutable. Scientific uncertainties and unavailable evidence
  remain explicit; this review does not establish whole-corpus completion.
```
