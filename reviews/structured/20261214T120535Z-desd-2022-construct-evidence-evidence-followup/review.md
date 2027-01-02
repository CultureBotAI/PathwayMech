# Scientific self-review of desferrioxamine B biosynthesis

- Review: 20261214T120535Z-desd-2022-construct-evidence-evidence-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T12:04:25.183205Z
- Finished UTC: 2026-12-14T12:05:35Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The byte-identical original 2022 supplement verifies the reported ScDesD 595-aa Q9L069 core, independently translated optimized coding sequence and 615-aa tagged protein. It closes the earlier source-access and construct-comparison limitation. It does not establish the selected coelicolor DesB activity or physiological electron donor.

## Scope And Provenance

Complete maintained microbial pathway and final generated projection, with explicit successor finding history.

Selection: One exact target in the nineteen-record coordinated follow-up from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7db529a2124263baf50f773640415f8621ab223e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-6376 | data/pathways/desferrioxamine-b-biosynthesis.yaml | maintained | desferrioxamine B biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:PWY-6376 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just sssom-export | passed | True | MetaCyc:PWY-6376 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx | passed | True | MetaCyc:PWY-6376 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just lint | passed | True | MetaCyc:PWY-6376 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate-strict | passed | True | MetaCyc:PWY-6376 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-6376 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-6376 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-6376 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate | passed | True | MetaCyc:PWY-6376 | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just test | passed | True | MetaCyc:PWY-6376 | ========== 8331 passed, 3 skipped, 12 warnings in 3192.07s (0:53:12) =========== |
| git diff --check | passed | True | MetaCyc:PWY-6376 | No whitespace errors. |

## Scientific And Domain Assessments

### Native proteins and assayed constructs

identity: supported. Targets: MetaCyc:PWY-6376.

The 2012 DesA NP_627012.1 core exactly equals the 480-aa Q9L072 sequence; its T7 tag remains explicit. M145 His6-DesC has a reported 517-bp versus 184-aa discrepancy. The recovered byte-identical 2022 supplement verifies the reported 595-residue Q9L069 core, independently translated optimized coding sequence and 615-residue tagged ScDesD construct. This is a synthetic pET28a construct expressed in E. coli BL21(DE3), not native coelicolor purification or proof of tag cleavage. The three 2023 upstream DesABC cores are not exact coelicolor matches.

### Chemical stoichiometry and pathway connections

graph: supported. Targets: MetaCyc:PWY-6376.

Five equations and 26 typed material coefficients balance by elements and charge; five shared-intermediate connections and the native DesD dimer count are explicit. The DesB donor pair is symbolic. The final two-ATP net comes from successive-adenylation models, differs from native one-ATP/water stoichiometry and is not a measured coupling ratio.

### Experimental catalysis versus inference

evidence: unknown. Targets: MetaCyc:PWY-6376.

Inspected 2012 DesA methods/results support direct lysine decarboxylation in a PLP-containing preparation. DesC 2018 product/CoA assays support both acylation branches, and 2023 ScDesD assays support B formation from HSC-HSC plus HAC. Exact coelicolor DesB activity and physiological donor remain inferred; the direct S. sviceus assays cannot establish them.

### Bidirectional source and graph coverage

completeness: supported. Targets: MetaCyc:PWY-6376.

All 50 baseline edges retain explicit dispositions; all native values and changed draft values were read. Source identity, material roles, compound forms, organism scope, construct context and the limits of each cited primary representation were assessed.

### Remaining scientific and access limits

evidence: unknown. Targets: MetaCyc:PWY-6376.

The exact coelicolor DesB catalytic and physiological donor assignments remain inferred; S. sviceus assays and sequence-distinct 2023 DesABC constructs do not resolve them. The recovered byte-identical 2022 supplement verifies the reported 595-residue Q9L069 core, independently translated optimized coding sequence and 615-residue tagged ScDesD construct. This is a synthetic pET28a construct expressed in E. coli BL21(DE3), not native coelicolor purification or proof of tag cleavage. DesC 517-bp gene versus 184-aa native-entry discrepancy remains unresolved. The final two-ATP net is supported by successive-adenylation models and formal balance, not a direct ATP:product coupling measurement. DesA primary PDF is represented by inspected indexed results/methods, not original PDF bytes.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-6376.

The final maintained page and KGX export preserve all 50 target edges, all 27 declared coefficients, exact evidence, endpoint qualifiers and reference metadata. Every final projection change was inspected. These representation checks do not close the separately stated scientific gaps.

### New preparation-specific primary evidence

evidence: supported. Targets: MetaCyc:PWY-6376.

The byte-identical original 2022 supplement verifies the reported ScDesD 595-aa Q9L069 core, independently translated optimized coding sequence and 615-aa tagged protein. It closes the earlier source-access and construct-comparison limitation. It does not establish the selected coelicolor DesB activity or physiological electron donor.

### Organism scope of the 2026 DesB study

evidence: supported. Targets: MetaCyc:PWY-6376.

The 2026 study tests S. sviceus DesB/variants and S. sviceus substrate-feeding cultures. NADPH-containing in vitro assays and tag-cleaved constructs therefore do not resolve the selected coelicolor Q9L071 catalytic or physiological-donor assignment.

## Findings

### coelicolor-desb: Selected coelicolor DesB activity and physiological donor remain inferred

major / open / confirmed; issue key: dfob-20261212-coelicolor-desb.

The retained SCO2783 enables edge is a proposed native assignment. The directly inspected S. sviceus study uses a different protein, and the 2023 upstream synthetic DesB core differs from Q9L071. These sources do not directly establish the selected coelicolor catalyst or physiological electron donor.

## Recommended Actions And Acceptance Checks

### resolve-coelicolor-desb

Find and inspect exact SCO2783/Q9L071 catalytic and donor experiments, or document an evidence-supported alternative implementation under the record contract. The recovered 2022 ScDesD construct evidence does not resolve this distinct DesB assignment.

- Retain original source or truthfully described extraction with exact organism, construct and claim locators.
- Do not transfer S. sviceus specificity or sequence-distinct synthetic DesABC properties to coelicolor.
- Write supported changes through native history and save a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:PWY-6376; MetaCyc:LYSDECARBOX-RXN; MetaCyc:RXN-10995; MetaCyc:RXN-10996; MetaCyc:RXN-10999; MetaCyc:RXN-11001; MetaCyc:LYS; MetaCyc:CADAVERINE; MetaCyc:CARBON-DIOXIDE; MetaCyc:PROTON; MetaCyc:OXYGEN-MOLECULE; MetaCyc:WATER; MetaCyc:ACETYL-COA; MetaCyc:SUC-COA; MetaCyc:CO-A; MetaCyc:ATP; MetaCyc:AMP; MetaCyc:PPI; MetaCyc:CPD-11953; MetaCyc:CPD-11955; MetaCyc:CPD-11959; MetaCyc:CPD-3764; MetaCyc:Donor-H2; MetaCyc:Acceptor; MetaCyc:SCO2782-MONOMER; MetaCyc:SCO2783-MONOMER; MetaCyc:SCO2784-MONOMER; MetaCyc:SCO2785-MONOMER; MetaCyc:CPLX-7949; UniProtKB:Q9L072; UniProtKB:Q9L071; UniProtKB:Q9L070; UniProtKB:Q9L069; NCBITaxon:100226; CHEBI:30616; native-source-index.json; rhea-replay.json; desferrioxamine-chemistry-check.json; chemical-selected-statements.json | supports | Five equations and 26 typed material coefficients balance by elements and charge; five shared-intermediate connections and the native DesD dimer count are explicit. The DesB donor pair is symbolic. The final two-ATP net comes from successive-adenylation models, differs from native one-ATP/water stoichiometry and is not a measured coupling ratio. |
| identity | construct-sequence-check.json; source-specific reading receipts; Exact source-native sequences and explicitly qualified experimental preparations | supports | The 2012 DesA NP_627012.1 core exactly equals the 480-aa Q9L072 sequence; its T7 tag remains explicit. M145 His6-DesC has a reported 517-bp versus 184-aa discrepancy. The recovered byte-identical 2022 supplement verifies the reported 595-residue Q9L069 core, independently translated optimized coding sequence and 615-residue tagged ScDesD construct. This is a synthetic pET28a construct expressed in E. coli BL21(DE3), not native coelicolor purification or proof of tag cleavage. The three 2023 upstream DesABC cores are not exact coelicolor matches. |
| primary | PMID:22906379; PMID:29685972; DOI:10.6084/m9.figshare.5965882.v2; PMID:37207292; DOI:10.1021/acschembio.3c00167.s001; PMID:35750210; PMID:42630954; PMID:33784308; primary-reading-receipts-in-progress.json; selected-primary-reading-receipt.json; retained originals and indexed text | supports | Inspected 2012 DesA methods/results support direct lysine decarboxylation in a PLP-containing preparation. DesC 2018 product/CoA assays support both acylation branches, and 2023 ScDesD assays support B formation from HSC-HSC plus HAC. Exact coelicolor DesB activity and physiological donor remain inferred; the direct S. sviceus assays cannot establish them. |
| boundaries | Historical source recovery and acquisition receipts; source-gap report; Bounded catalog/workspace recovery, primary source ladder and selected-reading scopes | supports | The exact coelicolor DesB catalytic and physiological donor assignments remain inferred; S. sviceus assays and sequence-distinct 2023 DesABC constructs do not resolve them. The recovered byte-identical 2022 supplement verifies the reported 595-residue Q9L069 core, independently translated optimized coding sequence and 615-residue tagged ScDesD construct. This is a synthetic pET28a construct expressed in E. coli BL21(DE3), not native coelicolor purification or proof of tag cleavage. DesC 517-bp gene versus 184-aa native-entry discrepancy remains unresolved. The final two-ATP net is supported by successive-adenylation models and formal balance, not a direct ATP:product coupling measurement. DesA primary PDF is represented by inspected indexed results/methods, not original PDF bytes. |
| projection | data/pathways/desferrioxamine-b-biosynthesis.yaml; pages/records/MetaCyc_PWY-6376.html; Complete maintained graph and generated projection, reconstructed from the fully read private projection plus every final residual change; final-projection-reading.json and final-projection-checks.json. | supports | The final maintained page and KGX export preserve all 50 target edges, all 27 declared coefficients, exact evidence, endpoint qualifiers and reference metadata. Every final projection change was inspected. These representation checks do not close the separately stated scientific gaps. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/desferrioxamine-b-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |
| desd-supplement | PMID:35750210; original 2022 supporting information; Original 59-page supplement: selected text pages 1,3,44,46,52–53,55–57 and images 3,44,46,52–53,55–56; Tables S7–S9 and independent sequence translation. /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/desd-2022-supplement-followup/candidate-reading-receipt.json | supports | The byte-identical original 2022 supplement verifies the reported ScDesD 595-aa Q9L069 core, independently translated optimized coding sequence and 615-aa tagged protein. It closes the earlier source-access and construct-comparison limitation. It does not establish the selected coelicolor DesB activity or physiological electron donor. |
| desb-2026-sviceus-boundary | PMID:43135642; DOI:10.1021/acsomega.6c10965; PMC13832135.1; Original Europe PMC XML abstract, sec4.2, sec4.4, sec4.9, sec4.14, sec2.6 and coelicolor context in Introduction; original SHA256 6df38ec2f0a4cd635573be52a473d0839018575ab6ee579a42c232b704fbe31b | supports | The 2026 study tests S. sviceus DesB/variants and S. sviceus substrate-feeding cultures. NADPH-containing in vitro assays and tag-cleaved constructs therefore do not resolve the selected coelicolor Q9L071 catalytic or physiological-donor assignment. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The exact coelicolor DesB catalytic and physiological donor assignments remain inferred; S. sviceus assays and sequence-distinct 2023 DesABC constructs do not resolve them.
- The recovered byte-identical 2022 supplement verifies the reported 595-residue Q9L069 core, independently translated optimized coding sequence and 615-residue tagged ScDesD construct. This is a synthetic pET28a construct expressed in E. coli BL21(DE3), not native coelicolor purification or proof of tag cleavage.
- DesC 517-bp gene versus 184-aa native-entry discrepancy remains unresolved.
- The final two-ATP net is supported by successive-adenylation models and formal balance, not a direct ATP:product coupling measurement.
- DesA primary PDF is represented by inspected indexed results/methods, not original PDF bytes.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- Retain the open DesB finding and distinguish the sviceus protein and the sequence-distinct 2023 upstream DesABC preparation.
- Retain the DesC 517-bp versus 184-aa discrepancy and source-scoped assembly limits.
- The two-ATP net remains a model-supported formal equation, not a direct coupling measurement.
- The synthetic construct and E. coli host do not establish native coelicolor purification or tag cleavage.
- The selected 2026 SsDesB source was read for organism, preparation and assay boundaries; other Results, original figure pixels, supplementary files and full construct sequences were not examined or transferred to coelicolor.
- This successor assessment is bound to the applied native record, complete final projection reading, required checks and current canonical inspection. Historical source-access dates and predecessor finding links are preserved.
- Historical reviews remain immutable. Scientific uncertainties and unavailable evidence remain explicit; this review does not establish whole-corpus completion.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T120535Z-desd-2022-construct-evidence-evidence-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of desferrioxamine B biosynthesis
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
summary: The byte-identical original 2022 supplement verifies the reported ScDesD
  595-aa Q9L069 core, independently translated optimized coding sequence and 615-aa
  tagged protein. It closes the earlier source-access and construct-comparison limitation.
  It does not establish the selected coelicolor DesB activity or physiological electron
  donor.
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
  - path: data/pathways/desferrioxamine-b-biosynthesis.yaml
    sha256: ef5cad97c8748b2028e51f38af9299350615992d9679d1cb3bd94df13ac55f1e
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 04a914058eed153260c681f4f131cb9aff7063693d7f36b18a4d088b01659ba9
    role: context
  - path: research/causal_graphs/2026-12-10/coordinated-primary-followups-curation.json
    sha256: 4ef21176855d1f313ea2f844ee31a3565f65deb455982609d65ed8b8569214c5
    role: context
  - path: reviews/structured/20261213T161214Z-desferrioxamine-b-causal-graph/review.yaml
    sha256: a450ef6ff5786a8b7e2d50a111c14e7421bd8535ddcfd0f94229edd2839d3686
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
- target_id: MetaCyc:PWY-6376
  path: data/pathways/desferrioxamine-b-biosynthesis.yaml
  label: desferrioxamine B biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/desferrioxamine-b-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete maintained microbial pathway and final generated projection,
    with explicit successor finding history.
  selection: One exact target in the nineteen-record coordinated follow-up from the
    frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-6376
checks:
- check_id: check-1
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:PWY-6376
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-2
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:PWY-6376
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:PWY-6376
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-4
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:PWY-6376
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-5
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:PWY-6376
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-6
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:PWY-6376
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-7
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:PWY-6376
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-8
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:PWY-6376
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-9
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:PWY-6376
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-10
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:PWY-6376
  summary: ========== 8331 passed, 3 skipped, 12 warnings in 3192.07s (0:53:12) ===========
- check_id: check-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:PWY-6376
  summary: No whitespace errors.
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:PWY-6376; MetaCyc:LYSDECARBOX-RXN; MetaCyc:RXN-10995; MetaCyc:RXN-10996;
    MetaCyc:RXN-10999; MetaCyc:RXN-11001; MetaCyc:LYS; MetaCyc:CADAVERINE; MetaCyc:CARBON-DIOXIDE;
    MetaCyc:PROTON; MetaCyc:OXYGEN-MOLECULE; MetaCyc:WATER; MetaCyc:ACETYL-COA; MetaCyc:SUC-COA;
    MetaCyc:CO-A; MetaCyc:ATP; MetaCyc:AMP; MetaCyc:PPI; MetaCyc:CPD-11953; MetaCyc:CPD-11955;
    MetaCyc:CPD-11959; MetaCyc:CPD-3764; MetaCyc:Donor-H2; MetaCyc:Acceptor; MetaCyc:SCO2782-MONOMER;
    MetaCyc:SCO2783-MONOMER; MetaCyc:SCO2784-MONOMER; MetaCyc:SCO2785-MONOMER; MetaCyc:CPLX-7949;
    UniProtKB:Q9L072; UniProtKB:Q9L071; UniProtKB:Q9L070; UniProtKB:Q9L069; NCBITaxon:100226;
    CHEBI:30616
  locator: native-source-index.json; rhea-replay.json; desferrioxamine-chemistry-check.json;
    chemical-selected-statements.json
  summary: Five equations and 26 typed material coefficients balance by elements and
    charge; five shared-intermediate connections and the native DesD dimer count are
    explicit. The DesB donor pair is symbolic. The final two-ATP net comes from successive-adenylation
    models, differs from native one-ATP/water stoichiometry and is not a measured
    coupling ratio.
  accessed_at: '2026-12-13T16:12:14Z'
  support: supports
- evidence_id: identity
  kind: record_content
  reference: construct-sequence-check.json; source-specific reading receipts
  locator: Exact source-native sequences and explicitly qualified experimental preparations
  summary: The 2012 DesA NP_627012.1 core exactly equals the 480-aa Q9L072 sequence;
    its T7 tag remains explicit. M145 His6-DesC has a reported 517-bp versus 184-aa
    discrepancy. The recovered byte-identical 2022 supplement verifies the reported
    595-residue Q9L069 core, independently translated optimized coding sequence and
    615-residue tagged ScDesD construct. This is a synthetic pET28a construct expressed
    in E. coli BL21(DE3), not native coelicolor purification or proof of tag cleavage.
    The three 2023 upstream DesABC cores are not exact coelicolor matches.
  accessed_at: '2026-12-14T04:36:45.015366Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:22906379; PMID:29685972; DOI:10.6084/m9.figshare.5965882.v2; PMID:37207292;
    DOI:10.1021/acschembio.3c00167.s001; PMID:35750210; PMID:42630954; PMID:33784308
  locator: primary-reading-receipts-in-progress.json; selected-primary-reading-receipt.json;
    retained originals and indexed text
  summary: Inspected 2012 DesA methods/results support direct lysine decarboxylation
    in a PLP-containing preparation. DesC 2018 product/CoA assays support both acylation
    branches, and 2023 ScDesD assays support B formation from HSC-HSC plus HAC. Exact
    coelicolor DesB activity and physiological donor remain inferred; the direct S.
    sviceus assays cannot establish them.
  accessed_at: '2026-12-13T16:12:14Z'
  support: supports
- evidence_id: boundaries
  kind: search
  reference: Historical source recovery and acquisition receipts; source-gap report
  locator: Bounded catalog/workspace recovery, primary source ladder and selected-reading
    scopes
  summary: The exact coelicolor DesB catalytic and physiological donor assignments
    remain inferred; S. sviceus assays and sequence-distinct 2023 DesABC constructs
    do not resolve them. The recovered byte-identical 2022 supplement verifies the
    reported 595-residue Q9L069 core, independently translated optimized coding sequence
    and 615-residue tagged ScDesD construct. This is a synthetic pET28a construct
    expressed in E. coli BL21(DE3), not native coelicolor purification or proof of
    tag cleavage. DesC 517-bp gene versus 184-aa native-entry discrepancy remains
    unresolved. The final two-ATP net is supported by successive-adenylation models
    and formal balance, not a direct ATP:product coupling measurement. DesA primary
    PDF is represented by inspected indexed results/methods, not original PDF bytes.
  search_scope: Named microbial pathway and exact source objects. Hidden and ignored
    local files included for bounded absence checks; failed access does not establish
    global source absence.
  accessed_at: '2026-12-14T04:36:45.015366Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/desferrioxamine-b-biosynthesis.yaml; pages/records/MetaCyc_PWY-6376.html
  locator: Complete maintained graph and generated projection, reconstructed from
    the fully read private projection plus every final residual change; final-projection-reading.json
    and final-projection-checks.json.
  accessed_at: '2026-12-14T10:06:01.624306Z'
  support: supports
  summary: The final maintained page and KGX export preserve all 50 target edges,
    all 27 declared coefficients, exact evidence, endpoint qualifiers and reference
    metadata. Every final projection change was inspected. These representation checks
    do not close the separately stated scientific gaps.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/desferrioxamine-b-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-13T16:12:14Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
- evidence_id: desd-supplement
  kind: primary_source
  reference: PMID:35750210; original 2022 supporting information
  locator: 'Original 59-page supplement: selected text pages 1,3,44,46,52–53,55–57
    and images 3,44,46,52–53,55–56; Tables S7–S9 and independent sequence translation.
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/desd-2022-supplement-followup/candidate-reading-receipt.json'
  accessed_at: '2026-12-14T04:36:45.015366Z'
  support: supports
  summary: The byte-identical original 2022 supplement verifies the reported ScDesD
    595-aa Q9L069 core, independently translated optimized coding sequence and 615-aa
    tagged protein. It closes the earlier source-access and construct-comparison limitation.
    It does not establish the selected coelicolor DesB activity or physiological electron
    donor.
- evidence_id: desb-2026-sviceus-boundary
  kind: primary_source
  reference: PMID:43135642; DOI:10.1021/acsomega.6c10965; PMC13832135.1
  locator: Original Europe PMC XML abstract, sec4.2, sec4.4, sec4.9, sec4.14, sec2.6
    and coelicolor context in Introduction; original SHA256 6df38ec2f0a4cd635573be52a473d0839018575ab6ee579a42c232b704fbe31b
  accessed_at: '2026-12-14T10:30:18.840865Z'
  support: supports
  summary: The 2026 study tests S. sviceus DesB/variants and S. sviceus substrate-feeding
    cultures. NADPH-containing in vitro assays and tag-cleaved constructs therefore
    do not resolve the selected coelicolor Q9L071 catalytic or physiological-donor
    assignment.
assessments:
- assessment_id: identity
  area: identity
  topic: Native proteins and assayed constructs
  outcome: supported
  summary: The 2012 DesA NP_627012.1 core exactly equals the 480-aa Q9L072 sequence;
    its T7 tag remains explicit. M145 His6-DesC has a reported 517-bp versus 184-aa
    discrepancy. The recovered byte-identical 2022 supplement verifies the reported
    595-residue Q9L069 core, independently translated optimized coding sequence and
    615-residue tagged ScDesD construct. This is a synthetic pET28a construct expressed
    in E. coli BL21(DE3), not native coelicolor purification or proof of tag cleavage.
    The three 2023 upstream DesABC cores are not exact coelicolor matches.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  target_ids:
  - MetaCyc:PWY-6376
- assessment_id: material
  area: graph
  topic: Chemical stoichiometry and pathway connections
  outcome: supported
  summary: Five equations and 26 typed material coefficients balance by elements and
    charge; five shared-intermediate connections and the native DesD dimer count are
    explicit. The DesB donor pair is symbolic. The final two-ATP net comes from successive-adenylation
    models, differs from native one-ATP/water stoichiometry and is not a measured
    coupling ratio.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  target_ids:
  - MetaCyc:PWY-6376
- assessment_id: causality
  area: evidence
  topic: Experimental catalysis versus inference
  outcome: unknown
  summary: Inspected 2012 DesA methods/results support direct lysine decarboxylation
    in a PLP-containing preparation. DesC 2018 product/CoA assays support both acylation
    branches, and 2023 ScDesD assays support B formation from HSC-HSC plus HAC. Exact
    coelicolor DesB activity and physiological donor remain inferred; the direct S.
    sviceus assays cannot establish them.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  target_ids:
  - MetaCyc:PWY-6376
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source and graph coverage
  outcome: supported
  summary: All 50 baseline edges retain explicit dispositions; all native values and
    changed draft values were read. Source identity, material roles, compound forms,
    organism scope, construct context and the limits of each cited primary representation
    were assessed.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: The 2012 DesA NP_627012.1 core exactly equals the 480-aa Q9L072 sequence;
      its T7 tag remains explicit. M145 His6-DesC has a reported 517-bp versus 184-aa
      discrepancy. The recovered byte-identical 2022 supplement verifies the reported
      595-residue Q9L069 core, independently translated optimized coding sequence
      and 615-residue tagged ScDesD construct. This is a synthetic pET28a construct
      expressed in E. coli BL21(DE3), not native coelicolor purification or proof
      of tag cleavage. The three 2023 upstream DesABC cores are not exact coelicolor
      matches.
    definition: Bounded scientific source and claim scope.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: The exact coelicolor DesB catalytic and physiological donor assignments
      remain inferred; S. sviceus assays and sequence-distinct 2023 DesABC constructs
      do not resolve them. The recovered byte-identical 2022 supplement verifies the
      reported 595-residue Q9L069 core, independently translated optimized coding
      sequence and 615-residue tagged ScDesD construct. This is a synthetic pET28a
      construct expressed in E. coli BL21(DE3), not native coelicolor purification
      or proof of tag cleavage. DesC 517-bp gene versus 184-aa native-entry discrepancy
      remains unresolved. The final two-ATP net is supported by successive-adenylation
      models and formal balance, not a direct ATP:product coupling measurement. DesA
      primary PDF is represented by inspected indexed results/methods, not original
      PDF bytes.
    definition: Bounded scientific source and claim scope.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Five equations and 26 typed material coefficients balance by elements and
      charge; five shared-intermediate connections and the native DesD dimer count
      are explicit. The DesB donor pair is symbolic. The final two-ATP net comes from
      successive-adenylation models, differs from native one-ATP/water stoichiometry
      and is not a measured coupling ratio.
    definition: Bounded scientific source and claim scope.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Inspected 2012 DesA methods/results support direct lysine decarboxylation
      in a PLP-containing preparation. DesC 2018 product/CoA assays support both acylation
      branches, and 2023 ScDesD assays support B formation from HSC-HSC plus HAC.
      Exact coelicolor DesB activity and physiological donor remain inferred; the
      direct S. sviceus assays cannot establish them.
    definition: Bounded scientific source and claim scope.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PWY-6376
- assessment_id: limits
  area: evidence
  topic: Remaining scientific and access limits
  outcome: unknown
  summary: The exact coelicolor DesB catalytic and physiological donor assignments
    remain inferred; S. sviceus assays and sequence-distinct 2023 DesABC constructs
    do not resolve them. The recovered byte-identical 2022 supplement verifies the
    reported 595-residue Q9L069 core, independently translated optimized coding sequence
    and 615-residue tagged ScDesD construct. This is a synthetic pET28a construct
    expressed in E. coli BL21(DE3), not native coelicolor purification or proof of
    tag cleavage. DesC 517-bp gene versus 184-aa native-entry discrepancy remains
    unresolved. The final two-ATP net is supported by successive-adenylation models
    and formal balance, not a direct ATP:product coupling measurement. DesA primary
    PDF is represented by inspected indexed results/methods, not original PDF bytes.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  target_ids:
  - MetaCyc:PWY-6376
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The final maintained page and KGX export preserve all 50 target edges,
    all 27 declared coefficients, exact evidence, endpoint qualifiers and reference
    metadata. Every final projection change was inspected. These representation checks
    do not close the separately stated scientific gaps.
  target_ids:
  - MetaCyc:PWY-6376
  evidence_ids:
  - projection
- assessment_id: desd-supplement
  area: evidence
  topic: New preparation-specific primary evidence
  outcome: supported
  summary: The byte-identical original 2022 supplement verifies the reported ScDesD
    595-aa Q9L069 core, independently translated optimized coding sequence and 615-aa
    tagged protein. It closes the earlier source-access and construct-comparison limitation.
    It does not establish the selected coelicolor DesB activity or physiological electron
    donor.
  evidence_ids:
  - desd-supplement
  target_ids:
  - MetaCyc:PWY-6376
- assessment_id: desb-2026-organism-scope
  area: evidence
  topic: Organism scope of the 2026 DesB study
  outcome: supported
  summary: The 2026 study tests S. sviceus DesB/variants and S. sviceus substrate-feeding
    cultures. NADPH-containing in vitro assays and tag-cleaved constructs therefore
    do not resolve the selected coelicolor Q9L071 catalytic or physiological-donor
    assignment.
  target_ids:
  - MetaCyc:PWY-6376
  evidence_ids:
  - desb-2026-sviceus-boundary
findings:
- finding_id: coelicolor-desb
  issue_key: dfob-20261212-coelicolor-desb
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Selected coelicolor DesB activity and physiological donor remain inferred
  description: The retained SCO2783 enables edge is a proposed native assignment.
    The directly inspected S. sviceus study uses a different protein, and the 2023
    upstream synthetic DesB core differs from Q9L071. These sources do not directly
    establish the selected coelicolor catalyst or physiological electron donor.
  target_ids:
  - MetaCyc:PWY-6376
  field_paths:
  - mechanistic_edges
  - references
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  - desb-2026-sviceus-boundary
  normalization_reason: Explicit inference is preserved without counting it as a fully
    supported direct microbial implementation.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/desferrioxamine-b-biosynthesis.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261213T161214Z-desferrioxamine-b-causal-graph
    finding_id: coelicolor-desb
actions:
- action_id: resolve-coelicolor-desb
  description: Find and inspect exact SCO2783/Q9L071 catalytic and donor experiments,
    or document an evidence-supported alternative implementation under the record
    contract. The recovered 2022 ScDesD construct evidence does not resolve this distinct
    DesB assignment.
  finding_ids:
  - coelicolor-desb
  target_ids:
  - MetaCyc:PWY-6376
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/desferrioxamine-b-biosynthesis.yaml
    role: maintained pathway record
  acceptance_checks:
  - Retain original source or truthfully described extraction with exact organism,
    construct and claim locators.
  - Do not transfer S. sviceus specificity or sequence-distinct synthetic DesABC properties
    to coelicolor.
  - Write supported changes through native history and save a successor scientific
    assessment.
limitations:
- Agent self-review, not independent or human approval.
- The exact coelicolor DesB catalytic and physiological donor assignments remain inferred;
  S. sviceus assays and sequence-distinct 2023 DesABC constructs do not resolve them.
- The recovered byte-identical 2022 supplement verifies the reported 595-residue Q9L069
  core, independently translated optimized coding sequence and 615-residue tagged
  ScDesD construct. This is a synthetic pET28a construct expressed in E. coli BL21(DE3),
  not native coelicolor purification or proof of tag cleavage.
- DesC 517-bp gene versus 184-aa native-entry discrepancy remains unresolved.
- The final two-ATP net is supported by successive-adenylation models and formal balance,
  not a direct ATP:product coupling measurement.
- DesA primary PDF is represented by inspected indexed results/methods, not original
  PDF bytes.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- Retain the open DesB finding and distinguish the sviceus protein and the sequence-distinct
  2023 upstream DesABC preparation.
- Retain the DesC 517-bp versus 184-aa discrepancy and source-scoped assembly limits.
- The two-ATP net remains a model-supported formal equation, not a direct coupling
  measurement.
- The synthetic construct and E. coli host do not establish native coelicolor purification
  or tag cleavage.
- The selected 2026 SsDesB source was read for organism, preparation and assay boundaries;
  other Results, original figure pixels, supplementary files and full construct sequences
  were not examined or transferred to coelicolor.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261213T161214Z-desferrioxamine-b-causal-graph
  relationship: Successor observation of the complete updated target; all predecessor
    findings have explicit linked observations and immutable history is preserved.
notes:
- This successor assessment is bound to the applied native record, complete final
  projection reading, required checks and current canonical inspection. Historical
  source-access dates and predecessor finding links are preserved.
- Historical reviews remain immutable. Scientific uncertainties and unavailable evidence
  remain explicit; this review does not establish whole-corpus completion.
```
