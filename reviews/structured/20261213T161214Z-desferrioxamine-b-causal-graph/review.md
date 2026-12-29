# Scientific self-review of desferrioxamine B biosynthesis

- Review: 20261213T161214Z-desferrioxamine-b-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-13T15:22:13Z
- Finished UTC: 2026-12-13T16:12:14Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

50 microbial graph edges retain explicit stoichiometry and scoped primary support. The coelicolor DesB inference remains an open scientific gap.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d5ecb3f82c314d8c793345c73c9c64b1bf0c7bcf.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-6376 | data/pathways/desferrioxamine-b-biosynthesis.yaml | maintained | desferrioxamine B biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY-6376 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-6376 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-6376 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-6376 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY-6376 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY-6376 | ========== 8291 passed, 3 skipped, 12 warnings in 2609.56s (0:43:29) =========== |
| just lint | passed | True | MetaCyc:PWY-6376 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY-6376 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY-6376 | Original target mappings and all other parsed export rows remain unchanged. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch93/kgx | passed | True | MetaCyc:PWY-6376 | All 50 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY-6376 | No whitespace errors. |

## Scientific And Domain Assessments

### Native proteins and assayed constructs

identity: supported. Targets: MetaCyc:PWY-6376.

The 2012 DesA NP_627012.1 core exactly equals the 480-aa Q9L072 sequence; its T7 tag remains explicit. M145 His6-DesC has a reported 517-bp versus 184-aa discrepancy. ScDesD ortholog identity is supported, but the earlier exact 2022 construct comparison could not be replayed. The three 2023 upstream DesABC cores are not exact coelicolor matches.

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

The exact coelicolor DesB catalytic and physiological donor assignments remain inferred; S. sviceus assays and sequence-distinct 2023 DesABC constructs do not resolve them. The 2022 DesD supplement was not recovered; its previous exact-construct comparison remains historical, not newly verified evidence. DesC 517-bp gene versus 184-aa native-entry discrepancy remains unresolved. The final two-ATP net is supported by successive-adenylation models and formal balance, not a direct ATP:product coupling measurement. DesA primary PDF is represented by inspected indexed results/methods, not original PDF bytes.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-6376.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### coelicolor-desb: Selected coelicolor DesB activity and physiological donor remain inferred

major / open / confirmed; issue key: dfob-20261212-coelicolor-desb.

The retained SCO2783 enables edge is a proposed native assignment. The directly inspected S. sviceus study uses a different protein, and the 2023 upstream synthetic DesB core differs from Q9L071. These sources do not directly establish the selected coelicolor catalyst or physiological electron donor.

## Recommended Actions And Acceptance Checks

### resolve-coelicolor-desb

Find and inspect exact SCO2783/Q9L071 catalytic and donor experiments, or document an evidence-supported alternative implementation under the record contract. Recover the 2022 DesD supplement separately before restoring its exact-construct assertion.

- Retain original source or truthfully described extraction with exact organism, construct and claim locators.
- Do not transfer S. sviceus specificity or sequence-distinct synthetic DesABC properties to coelicolor.
- Write supported changes through native history and save a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:PWY-6376; MetaCyc:LYSDECARBOX-RXN; MetaCyc:RXN-10995; MetaCyc:RXN-10996; MetaCyc:RXN-10999; MetaCyc:RXN-11001; MetaCyc:LYS; MetaCyc:CADAVERINE; MetaCyc:CARBON-DIOXIDE; MetaCyc:PROTON; MetaCyc:OXYGEN-MOLECULE; MetaCyc:WATER; MetaCyc:ACETYL-COA; MetaCyc:SUC-COA; MetaCyc:CO-A; MetaCyc:ATP; MetaCyc:AMP; MetaCyc:PPI; MetaCyc:CPD-11953; MetaCyc:CPD-11955; MetaCyc:CPD-11959; MetaCyc:CPD-3764; MetaCyc:Donor-H2; MetaCyc:Acceptor; MetaCyc:SCO2782-MONOMER; MetaCyc:SCO2783-MONOMER; MetaCyc:SCO2784-MONOMER; MetaCyc:SCO2785-MONOMER; MetaCyc:CPLX-7949; UniProtKB:Q9L072; UniProtKB:Q9L071; UniProtKB:Q9L070; UniProtKB:Q9L069; NCBITaxon:100226; CHEBI:30616; native-source-index.json; rhea-replay.json; desferrioxamine-chemistry-check.json; chemical-selected-statements.json | supports | Five equations and 26 typed material coefficients balance by elements and charge; five shared-intermediate connections and the native DesD dimer count are explicit. The DesB donor pair is symbolic. The final two-ATP net comes from successive-adenylation models, differs from native one-ATP/water stoichiometry and is not a measured coupling ratio. |
| identity | construct-sequence-check.json; source-specific reading receipts; Exact source-native sequences and explicitly qualified experimental preparations | supports | The 2012 DesA NP_627012.1 core exactly equals the 480-aa Q9L072 sequence; its T7 tag remains explicit. M145 His6-DesC has a reported 517-bp versus 184-aa discrepancy. ScDesD ortholog identity is supported, but the earlier exact 2022 construct comparison could not be replayed. The three 2023 upstream DesABC cores are not exact coelicolor matches. |
| primary | PMID:22906379; PMID:29685972; DOI:10.6084/m9.figshare.5965882.v2; PMID:37207292; DOI:10.1021/acschembio.3c00167.s001; PMID:35750210; PMID:42630954; PMID:33784308; primary-reading-receipts-in-progress.json; selected-primary-reading-receipt.json; retained originals and indexed text | supports | Inspected 2012 DesA methods/results support direct lysine decarboxylation in a PLP-containing preparation. DesC 2018 product/CoA assays support both acylation branches, and 2023 ScDesD assays support B formation from HSC-HSC plus HAC. Exact coelicolor DesB activity and physiological donor remain inferred; the direct S. sviceus assays cannot establish them. |
| boundaries | Historical source recovery and acquisition receipts; source-gap report; Bounded catalog/workspace recovery, primary source ladder and selected-reading scopes | supports | The exact coelicolor DesB catalytic and physiological donor assignments remain inferred; S. sviceus assays and sequence-distinct 2023 DesABC constructs do not resolve them. The 2022 DesD supplement was not recovered; its previous exact-construct comparison remains historical, not newly verified evidence. DesC 517-bp gene versus 184-aa native-entry discrepancy remains unresolved. The final two-ATP net is supported by successive-adenylation models and formal balance, not a direct ATP:product coupling measurement. DesA primary PDF is represented by inspected indexed results/methods, not original PDF bytes. |
| projection | data/pathways/desferrioxamine-b-biosynthesis.yaml; pages/records/MetaCyc_PWY-6376.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 50 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/desferrioxamine-b-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The exact coelicolor DesB catalytic and physiological donor assignments remain inferred; S. sviceus assays and sequence-distinct 2023 DesABC constructs do not resolve them.
- The 2022 DesD supplement was not recovered; its previous exact-construct comparison remains historical, not newly verified evidence.
- DesC 517-bp gene versus 184-aa native-entry discrepancy remains unresolved.
- The final two-ATP net is supported by successive-adenylation models and formal balance, not a direct ATP:product coupling measurement.
- DesA primary PDF is represented by inspected indexed results/methods, not original PDF bytes.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. All 93 edges retain local endpoints and scoped evidence. Fifty material coefficients, nine balanced equations and nine material handoffs were checked. The DesB carrier pair remains symbolic. DesA primary preparation and its native protein core are verified; IucC conditional assemblies and mutant structures are distinct. The unrecovered 2022 DesD supplement claim remains in historical provenance. Original data and indexed-text derivatives have explicit reading limits.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T161214Z-desferrioxamine-b-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of desferrioxamine B biosynthesis
started_at: '2026-12-13T15:22:13Z'
finished_at: '2026-12-13T16:12:14Z'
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
summary: 50 microbial graph edges retain explicit stoichiometry and scoped primary
  support. The coelicolor DesB inference remains an open scientific gap.
source:
  git_revision: d5ecb3f82c314d8c793345c73c9c64b1bf0c7bcf
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 496a7f9ef88e99a8a5eac8f1604faaae9849b75210e8b45974537d26ff16a694
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: aeb1b1afa69d64ffcbcf10f0ac953d09f1f9501261ccd5ad7cc464d7af5c71a5
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 2bc418432f0af6454951ba766f7ec53bc454ca66a9e3177f69a0823f9ddffcec
    role: context
  - path: data/pathways/desferrioxamine-b-biosynthesis.yaml
    sha256: 958bf4ec0afcda42db69feed77ed71a0a36f250121ba09678fa94ab01e8eaa08
    role: target
  - path: research/causal_graphs/2026-12-10/desferrioxamine-b-sources.json
    sha256: 71ef0e030e5259f17c991cbec56f419694bd941c3db9f4c7bbb45762d47776ee
    role: context
  - path: research/causal_graphs/2026-12-10/ninety-third-batch-authority-additions.json
    sha256: a871d2ee5cd040fbe7d9548dc85c73c1ae9915d658d3538afc4b30f37a58202c
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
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
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-6376
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6376
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6376
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6376
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6376
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6376
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8291 passed, 3 skipped, 12 warnings in 2609.56s (0:43:29) ===========
  target_ids:
  - MetaCyc:PWY-6376
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY-6376
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY-6376
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Original target mappings and all other parsed export rows remain unchanged.
  target_ids:
  - MetaCyc:PWY-6376
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch93/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch93/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 50 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY-6376
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-6376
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
    discrepancy. ScDesD ortholog identity is supported, but the earlier exact 2022
    construct comparison could not be replayed. The three 2023 upstream DesABC cores
    are not exact coelicolor matches.
  accessed_at: '2026-12-13T16:12:14Z'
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
    do not resolve them. The 2022 DesD supplement was not recovered; its previous
    exact-construct comparison remains historical, not newly verified evidence. DesC
    517-bp gene versus 184-aa native-entry discrepancy remains unresolved. The final
    two-ATP net is supported by successive-adenylation models and formal balance,
    not a direct ATP:product coupling measurement. DesA primary PDF is represented
    by inspected indexed results/methods, not original PDF bytes.
  search_scope: Named microbial pathway and exact source objects. Hidden and ignored
    local files included for bounded absence checks; failed access does not establish
    global source absence.
  accessed_at: '2026-12-13T16:12:14Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/desferrioxamine-b-biosynthesis.yaml; pages/records/MetaCyc_PWY-6376.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-13T16:12:14Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 50 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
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
assessments:
- assessment_id: identity
  area: identity
  topic: Native proteins and assayed constructs
  outcome: supported
  summary: The 2012 DesA NP_627012.1 core exactly equals the 480-aa Q9L072 sequence;
    its T7 tag remains explicit. M145 His6-DesC has a reported 517-bp versus 184-aa
    discrepancy. ScDesD ortholog identity is supported, but the earlier exact 2022
    construct comparison could not be replayed. The three 2023 upstream DesABC cores
    are not exact coelicolor matches.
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
      discrepancy. ScDesD ortholog identity is supported, but the earlier exact 2022
      construct comparison could not be replayed. The three 2023 upstream DesABC cores
      are not exact coelicolor matches.
    definition: Bounded scientific source and claim scope.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: The exact coelicolor DesB catalytic and physiological donor assignments
      remain inferred; S. sviceus assays and sequence-distinct 2023 DesABC constructs
      do not resolve them. The 2022 DesD supplement was not recovered; its previous
      exact-construct comparison remains historical, not newly verified evidence.
      DesC 517-bp gene versus 184-aa native-entry discrepancy remains unresolved.
      The final two-ATP net is supported by successive-adenylation models and formal
      balance, not a direct ATP:product coupling measurement. DesA primary PDF is
      represented by inspected indexed results/methods, not original PDF bytes.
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
    do not resolve them. The 2022 DesD supplement was not recovered; its previous
    exact-construct comparison remains historical, not newly verified evidence. DesC
    517-bp gene versus 184-aa native-entry discrepancy remains unresolved. The final
    two-ATP net is supported by successive-adenylation models and formal balance,
    not a direct ATP:product coupling measurement. DesA primary PDF is represented
    by inspected indexed results/methods, not original PDF bytes.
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
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY-6376
  evidence_ids:
  - projection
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
  normalization_reason: Explicit inference is preserved without counting it as a fully
    supported direct microbial implementation.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/desferrioxamine-b-biosynthesis.yaml
    role: maintained pathway record
actions:
- action_id: resolve-coelicolor-desb
  description: Find and inspect exact SCO2783/Q9L071 catalytic and donor experiments,
    or document an evidence-supported alternative implementation under the record
    contract. Recover the 2022 DesD supplement separately before restoring its exact-construct
    assertion.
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
- The 2022 DesD supplement was not recovered; its previous exact-construct comparison
  remains historical, not newly verified evidence.
- DesC 517-bp gene versus 184-aa native-entry discrepancy remains unresolved.
- The final two-ATP net is supported by successive-adenylation models and formal balance,
  not a direct ATP:product coupling measurement.
- DesA primary PDF is represented by inspected indexed results/methods, not original
  PDF bytes.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. All 93 edges retain local
  endpoints and scoped evidence. Fifty material coefficients, nine balanced equations
  and nine material handoffs were checked. The DesB carrier pair remains symbolic.
  DesA primary preparation and its native protein core are verified; IucC conditional
  assemblies and mutant structures are distinct. The unrecovered 2022 DesD supplement
  claim remains in historical provenance. Original data and indexed-text derivatives
  have explicit reading limits.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
