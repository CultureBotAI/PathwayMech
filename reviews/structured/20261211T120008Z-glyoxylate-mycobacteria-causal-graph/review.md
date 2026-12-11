# Scientific self-review of the evidence-limited mycobacterial glyoxylate graph

- Review: 20261211T120008Z-glyoxylate-mycobacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T11:15:36Z
- Finished UTC: 2026-12-11T12:00:08Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Fifty-two edges represent six balanced reaction components, twenty-six material roles, six chemical handoffs and six explicit memberships. Four disputed split-ICL2 activity/cofactor edges were removed. Lysate assays, WT and C619A GlcB activity, shortened GlcB crystal constructs and Icl1 assembly annotations are separately scoped. Exact primary malate-inhibition and manganese-substitution provenance remains unresolved.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 0ee0d412b4b55c0fc59d80da810dff79c1551178.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:GLYOXYLATE-BYPASS | data/pathways/glyoxylate-cycle.yaml | maintained | glyoxylate cycle |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:GLYOXYLATE-BYPASS | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:GLYOXYLATE-BYPASS | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:GLYOXYLATE-BYPASS | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:GLYOXYLATE-BYPASS | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:GLYOXYLATE-BYPASS | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:GLYOXYLATE-BYPASS | ========== 8252 passed, 3 skipped, 12 warnings in 2633.46s (0:43:53) =========== |
| just lint | passed | True | MetaCyc:GLYOXYLATE-BYPASS | All checks passed. |
| just render-pages | passed | True | MetaCyc:GLYOXYLATE-BYPASS | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:GLYOXYLATE-BYPASS | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch30/kgx | passed | True | MetaCyc:GLYOXYLATE-BYPASS | All 52 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:GLYOXYLATE-BYPASS | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:GLYOXYLATE-BYPASS.

All five reviewed protein projections and twelve native frames were inspected. H37Rv split Rv1915/Rv1916 is distinct from CSU93 intact AceA. Icl1 native tetramer context supports a gene-product role without isolated-monomer sufficiency. GlcB crystallography used residues 1-727 with a cleaved N-terminal tag; WT PDH-coupled activity and C619A DTNB measurements are separate preparations.

### Material chemistry and pathway direction

graph: supported. Targets: MetaCyc:GLYOXYLATE-BYPASS.

All fifty baseline edges have explicit dispositions: forty-six remain qualified and four disputed split-ICL2 assertions were removed. Six memberships were added with exact native-reaction-to-Rhea-family links. All six equations independently balance; the complete cycle is formal chemistry, not a measured cellular flux claim. The pathway XML exactly matches its historical hash; eleven further native frames are newly inspected references. Three source mappings remain unchanged.

### Bounded primary causal evidence

evidence: supported. Targets: MetaCyc:GLYOXYLATE-BYPASS.

PMID10572116 scientific body and original figures support CSU93 heterologous Icl/intact AceA activity, not H37Rv split-ICL2 activity. PMID16027371 selected Methods/Table1 support lysate activities; malate dehydrogenase was assayed opposite to the formal cycle direction. PMID16877713 original PDF and Figure1/Tables1-2 support Mg coordination in shortened GlcB. PMID23261599 selected enzyme Methods/Results distinguish WT and C619A. PMID37211532 complete original scientific body and Figures2-5 document negative full-length Rv1916 activity; positive 2019/2022 abstracts remain a conflict, not universal inactivity proof.

### Bidirectional source coverage

completeness: unknown. Targets: MetaCyc:GLYOXYLATE-BYPASS.

Whole baseline and complete final draft were read: twenty-four participants, six reactions, fifty-two edges, thirty-seven references and three mappings. Ten quotation instances match inspected texts. All fifty baseline facts have dispositions. Two retained regulatory/cofactor annotations prevent a fully supported complete-graph verdict because their exact primary observations remain unverified.

### Unresolved primary and preparation scope

evidence: unknown. Targets: MetaCyc:GLYOXYLATE-BYPASS.

Edge045 malate inhibition and edge048 manganese substitution remain reviewed annotations with unresolved original primary evidence. The inspected 2012 and 2006 sources do not verify the exact observations; BRENDA638507 points to Smith2003/PMID12393860, whose full text was unavailable. The 2019/2022 positive ICL2 full Methods and 2023 supplementary conditions remain inaccessible. Primary Icl1 metal experiments and some other localization/cofactor annotations were not directly re-reviewed. No whole-cell or animal optimization claims were selected.

### Native and generated agreement

representation: supported. Targets: MetaCyc:GLYOXYLATE-BYPASS.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### primary-provenance-gap: Two GlcB causal annotations lack verified original primary support

major / open / confirmed; issue key: glyoxylate-20261211-glcb-inhibition-manganese-provenance.

Edge045 malate inhibition and edge048 manganese substitution remain reviewed annotations with unresolved original primary evidence. The inspected 2012 and 2006 sources do not verify the exact observations; BRENDA638507 points to Smith2003/PMID12393860, whose full text was unavailable. The 2019/2022 positive ICL2 full Methods and 2023 supplementary conditions remain inaccessible. Primary Icl1 metal experiments and some other localization/cofactor annotations were not directly re-reviewed. No whole-cell or animal optimization claims were selected. This is a verification and attribution gap, not a conclusion that the observations are false.

## Recommended Actions And Acceptance Checks

### recover-glcb-primary-evidence

Recover the original Smith2003 article or another exact primary source, verify the malate-inhibition and manganese-substitution observations, then revise or remove unsupported assertions through native curation.

- Inspect source identity, full Methods, actual protein construct, metal comparison and malate-inhibition measurement.
- Correct each affected edge citation, preparation qualifier and strength of claim using directly inspected evidence.
- Publish through native curation and history, regenerate projections, run required checks and save a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:GLYOXYLATE-BYPASS and eleven selected native frames; Rhea142; ChEBI255; reviewed UniProtKB:P9WKK7/P9WK17/P9WK13/O07717/O07718; Complete selected original source objects and pinned source replay. | supports | All fifty baseline edges have explicit dispositions: forty-six remain qualified and four disputed split-ICL2 assertions were removed. Six memberships were added with exact native-reaction-to-Rhea-family links. All six equations independently balance; the complete cycle is formal chemistry, not a measured cellular flux claim. The pathway XML exactly matches its historical hash; eleven further native frames are newly inspected references. Three source mappings remain unchanged. |
| identity | MetaCyc:GLYOXYLATE-BYPASS and eleven selected native frames; Rhea142; ChEBI255; reviewed UniProtKB:P9WKK7/P9WK17/P9WK13/O07717/O07718; Complete selected original source objects and pinned source replay. | supports | All five reviewed protein projections and twelve native frames were inspected. H37Rv split Rv1915/Rv1916 is distinct from CSU93 intact AceA. Icl1 native tetramer context supports a gene-product role without isolated-monomer sufficiency. GlcB crystallography used residues 1-727 with a cleaved N-terminal tag; WT PDH-coupled activity and C619A DTNB measurements are separate preparations. |
| primary | PMID:10572116; PMID:12393860; PMID:16027371; PMID:16877713; PMID:23261599; PMID:37211532; PMID:31505209; PMID:35307510; Original Wiley PDFs and selected original figures/tables; attributed PMC scientific-body transcriptions with exact reading scopes; original Europe PMC identity/abstract responses for abstract-only studies. | supports | PMID10572116 scientific body and original figures support CSU93 heterologous Icl/intact AceA activity, not H37Rv split-ICL2 activity. PMID16027371 selected Methods/Table1 support lysate activities; malate dehydrogenase was assayed opposite to the formal cycle direction. PMID16877713 original PDF and Figure1/Tables1-2 support Mg coordination in shortened GlcB. PMID23261599 selected enzyme Methods/Results distinguish WT and C619A. PMID37211532 complete original scientific body and Figures2-5 document negative full-length Rv1916 activity; positive 2019/2022 abstracts remain a conflict, not universal inactivity proof. |
| boundaries | PMID:10572116; PMID:12393860; PMID:16027371; PMID:16877713; PMID:23261599; PMID:37211532; PMID:31505209; PMID:35307510; Original Wiley PDFs and selected original figures/tables; attributed PMC scientific-body transcriptions with exact reading scopes; original Europe PMC identity/abstract responses for abstract-only studies. | supports | Edge045 malate inhibition and edge048 manganese substitution remain reviewed annotations with unresolved original primary evidence. The inspected 2012 and 2006 sources do not verify the exact observations; BRENDA638507 points to Smith2003/PMID12393860, whose full text was unavailable. The 2019/2022 positive ICL2 full Methods and 2023 supplementary conditions remain inaccessible. Primary Icl1 metal experiments and some other localization/cofactor annotations were not directly re-reviewed. No whole-cell or animal optimization claims were selected. |
| secondary-provenance | https://brenda-enzymes.de/literature.php?r=638507; BRENDA2026.1 secondary literature link, retained provider-malate-primary-extract.json | supports | Secondary index attributes exact malate inhibition and manganese substitution to Smith2003. This supplies a primary-source lead, not primary verification. |
| projection | data/pathways/glyoxylate-cycle.yaml; pages/records/MetaCyc_GLYOXYLATE-BYPASS.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 52 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/glyoxylate-mycobacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Edge045 malate inhibition and edge048 manganese substitution remain reviewed annotations with unresolved original primary evidence. The inspected 2012 and 2006 sources do not verify the exact observations; BRENDA638507 points to Smith2003/PMID12393860, whose full text was unavailable. The 2019/2022 positive ICL2 full Methods and 2023 supplementary conditions remain inaccessible. Primary Icl1 metal experiments and some other localization/cofactor annotations were not directly re-reviewed. No whole-cell or animal optimization claims were selected.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Ninety-three edges include forty-seven balanced material roles, ten exact chemical handoffs and eleven memberships. Four disputed split-ICL2 edges were removed with explicit dispositions. Seven source mappings and all authority snapshots are unchanged. Glyoxylate malate-inhibition and manganese-substitution provenance remains evidence-limited.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T120008Z-glyoxylate-mycobacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of the evidence-limited mycobacterial glyoxylate graph
started_at: '2026-12-11T11:15:36Z'
finished_at: '2026-12-11T12:00:08Z'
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
summary: Fifty-two edges represent six balanced reaction components, twenty-six material
  roles, six chemical handoffs and six explicit memberships. Four disputed split-ICL2
  activity/cofactor edges were removed. Lysate assays, WT and C619A GlcB activity,
  shortened GlcB crystal constructs and Icl1 assembly annotations are separately scoped.
  Exact primary malate-inhibition and manganese-substitution provenance remains unresolved.
source:
  git_revision: 0ee0d412b4b55c0fc59d80da810dff79c1551178
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 88036715a12291b357d603b338ff84b71be4aa7a85f20b12116aeb27c605d157
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: a48b1ce36419ea8efc813d6ea3f7393bf01da6292f30070e8de0362a1c5bc5d4
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 4d0bd1cd6c31e02d1936472f1f82befcd93d09f8166463b7bda8161dfbf6f150
    role: context
  - path: data/pathways/glyoxylate-cycle.yaml
    sha256: 397b5a3bd73c7e1e97df119c34f3010b040a20479da5d662a7a357d120cd7e88
    role: target
  - path: research/causal_graphs/2026-12-10/glyoxylate-mycobacteria-sources.json
    sha256: a0e418abe4fca53c72058c9d78b04ea192f6605fa4236785b5497b28e15fd188
    role: context
  - path: research/causal_graphs/2026-12-10/thirtieth-batch-authority-additions.json
    sha256: e79a716a67e4d3c79035660577b606257b37efadf90974ce620cf8952c72e8f0
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:GLYOXYLATE-BYPASS
  path: data/pathways/glyoxylate-cycle.yaml
  label: glyoxylate cycle
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/glyoxylate-cycle.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:GLYOXYLATE-BYPASS
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:GLYOXYLATE-BYPASS
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:GLYOXYLATE-BYPASS
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:GLYOXYLATE-BYPASS
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:GLYOXYLATE-BYPASS
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:GLYOXYLATE-BYPASS
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2633.46s (0:43:53) ===========
  target_ids:
  - MetaCyc:GLYOXYLATE-BYPASS
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:GLYOXYLATE-BYPASS
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:GLYOXYLATE-BYPASS
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - MetaCyc:GLYOXYLATE-BYPASS
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch30/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch30/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 52 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:GLYOXYLATE-BYPASS
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:GLYOXYLATE-BYPASS
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:GLYOXYLATE-BYPASS and eleven selected native frames; Rhea142;
    ChEBI255; reviewed UniProtKB:P9WKK7/P9WK17/P9WK13/O07717/O07718
  locator: Complete selected original source objects and pinned source replay.
  summary: 'All fifty baseline edges have explicit dispositions: forty-six remain
    qualified and four disputed split-ICL2 assertions were removed. Six memberships
    were added with exact native-reaction-to-Rhea-family links. All six equations
    independently balance; the complete cycle is formal chemistry, not a measured
    cellular flux claim. The pathway XML exactly matches its historical hash; eleven
    further native frames are newly inspected references. Three source mappings remain
    unchanged.'
  accessed_at: '2026-12-11T12:00:08Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc:GLYOXYLATE-BYPASS and eleven selected native frames; Rhea142;
    ChEBI255; reviewed UniProtKB:P9WKK7/P9WK17/P9WK13/O07717/O07718
  locator: Complete selected original source objects and pinned source replay.
  summary: All five reviewed protein projections and twelve native frames were inspected.
    H37Rv split Rv1915/Rv1916 is distinct from CSU93 intact AceA. Icl1 native tetramer
    context supports a gene-product role without isolated-monomer sufficiency. GlcB
    crystallography used residues 1-727 with a cleaved N-terminal tag; WT PDH-coupled
    activity and C619A DTNB measurements are separate preparations.
  accessed_at: '2026-12-11T12:00:08Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:10572116; PMID:12393860; PMID:16027371; PMID:16877713; PMID:23261599;
    PMID:37211532; PMID:31505209; PMID:35307510
  locator: Original Wiley PDFs and selected original figures/tables; attributed PMC
    scientific-body transcriptions with exact reading scopes; original Europe PMC
    identity/abstract responses for abstract-only studies.
  summary: PMID10572116 scientific body and original figures support CSU93 heterologous
    Icl/intact AceA activity, not H37Rv split-ICL2 activity. PMID16027371 selected
    Methods/Table1 support lysate activities; malate dehydrogenase was assayed opposite
    to the formal cycle direction. PMID16877713 original PDF and Figure1/Tables1-2
    support Mg coordination in shortened GlcB. PMID23261599 selected enzyme Methods/Results
    distinguish WT and C619A. PMID37211532 complete original scientific body and Figures2-5
    document negative full-length Rv1916 activity; positive 2019/2022 abstracts remain
    a conflict, not universal inactivity proof.
  accessed_at: '2026-12-11T12:00:08Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PMID:10572116; PMID:12393860; PMID:16027371; PMID:16877713; PMID:23261599;
    PMID:37211532; PMID:31505209; PMID:35307510
  locator: Original Wiley PDFs and selected original figures/tables; attributed PMC
    scientific-body transcriptions with exact reading scopes; original Europe PMC
    identity/abstract responses for abstract-only studies.
  summary: Edge045 malate inhibition and edge048 manganese substitution remain reviewed
    annotations with unresolved original primary evidence. The inspected 2012 and
    2006 sources do not verify the exact observations; BRENDA638507 points to Smith2003/PMID12393860,
    whose full text was unavailable. The 2019/2022 positive ICL2 full Methods and
    2023 supplementary conditions remain inaccessible. Primary Icl1 metal experiments
    and some other localization/cofactor annotations were not directly re-reviewed.
    No whole-cell or animal optimization claims were selected.
  accessed_at: '2026-12-11T12:00:08Z'
  support: supports
- evidence_id: secondary-provenance
  kind: database
  reference: https://brenda-enzymes.de/literature.php?r=638507
  locator: BRENDA2026.1 secondary literature link, retained provider-malate-primary-extract.json
  summary: Secondary index attributes exact malate inhibition and manganese substitution
    to Smith2003. This supplies a primary-source lead, not primary verification.
  accessed_at: '2026-12-11T12:00:08Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/glyoxylate-cycle.yaml; pages/records/MetaCyc_GLYOXYLATE-BYPASS.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T12:00:08Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 52 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/glyoxylate-mycobacteria-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T12:00:08Z'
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
  summary: All five reviewed protein projections and twelve native frames were inspected.
    H37Rv split Rv1915/Rv1916 is distinct from CSU93 intact AceA. Icl1 native tetramer
    context supports a gene-product role without isolated-monomer sufficiency. GlcB
    crystallography used residues 1-727 with a cleaved N-terminal tag; WT PDH-coupled
    activity and C619A DTNB measurements are separate preparations.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:GLYOXYLATE-BYPASS
- assessment_id: material
  area: graph
  topic: Material chemistry and pathway direction
  outcome: supported
  summary: 'All fifty baseline edges have explicit dispositions: forty-six remain
    qualified and four disputed split-ICL2 assertions were removed. Six memberships
    were added with exact native-reaction-to-Rhea-family links. All six equations
    independently balance; the complete cycle is formal chemistry, not a measured
    cellular flux claim. The pathway XML exactly matches its historical hash; eleven
    further native frames are newly inspected references. Three source mappings remain
    unchanged.'
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:GLYOXYLATE-BYPASS
- assessment_id: causality
  area: evidence
  topic: Bounded primary causal evidence
  outcome: supported
  summary: PMID10572116 scientific body and original figures support CSU93 heterologous
    Icl/intact AceA activity, not H37Rv split-ICL2 activity. PMID16027371 selected
    Methods/Table1 support lysate activities; malate dehydrogenase was assayed opposite
    to the formal cycle direction. PMID16877713 original PDF and Figure1/Tables1-2
    support Mg coordination in shortened GlcB. PMID23261599 selected enzyme Methods/Results
    distinguish WT and C619A. PMID37211532 complete original scientific body and Figures2-5
    document negative full-length Rv1916 activity; positive 2019/2022 abstracts remain
    a conflict, not universal inactivity proof.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:GLYOXYLATE-BYPASS
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: unknown
  summary: 'Whole baseline and complete final draft were read: twenty-four participants,
    six reactions, fifty-two edges, thirty-seven references and three mappings. Ten
    quotation instances match inspected texts. All fifty baseline facts have dispositions.
    Two retained regulatory/cofactor annotations prevent a fully supported complete-graph
    verdict because their exact primary observations remain unverified.'
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: H37Rv source records and lysates, CSU93 intact proteins, JM109(DE3) shortened
      GlcB and recombinant WT/C619A preparations retain separate taxon and construct
      scope.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: 'All fifty baseline edges have explicit dispositions: forty-six remain
      qualified and four disputed split-ICL2 assertions were removed. Six memberships
      were added with exact native-reaction-to-Rhea-family links. All six equations
      independently balance; the complete cycle is formal chemistry, not a measured
      cellular flux claim. The pathway XML exactly matches its historical hash; eleven
      further native frames are newly inspected references. Three source mappings
      remain unchanged.'
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: 'Whole baseline and complete final draft were read: twenty-four participants,
      six reactions, fifty-two edges, thirty-seven references and three mappings.
      Ten quotation instances match inspected texts. All fifty baseline facts have
      dispositions. Two retained regulatory/cofactor annotations prevent a fully supported
      complete-graph verdict because their exact primary observations remain unverified.'
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Direct experiments, reviewed annotations, formal chemistry and unresolved
      provenance remain distinguishable.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:GLYOXYLATE-BYPASS
- assessment_id: limits
  area: evidence
  topic: Unresolved primary and preparation scope
  outcome: unknown
  summary: Edge045 malate inhibition and edge048 manganese substitution remain reviewed
    annotations with unresolved original primary evidence. The inspected 2012 and
    2006 sources do not verify the exact observations; BRENDA638507 points to Smith2003/PMID12393860,
    whose full text was unavailable. The 2019/2022 positive ICL2 full Methods and
    2023 supplementary conditions remain inaccessible. Primary Icl1 metal experiments
    and some other localization/cofactor annotations were not directly re-reviewed.
    No whole-cell or animal optimization claims were selected.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:GLYOXYLATE-BYPASS
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:GLYOXYLATE-BYPASS
  evidence_ids:
  - projection
findings:
- finding_id: primary-provenance-gap
  issue_key: glyoxylate-20261211-glcb-inhibition-manganese-provenance
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Two GlcB causal annotations lack verified original primary support
  description: Edge045 malate inhibition and edge048 manganese substitution remain
    reviewed annotations with unresolved original primary evidence. The inspected
    2012 and 2006 sources do not verify the exact observations; BRENDA638507 points
    to Smith2003/PMID12393860, whose full text was unavailable. The 2019/2022 positive
    ICL2 full Methods and 2023 supplementary conditions remain inaccessible. Primary
    Icl1 metal experiments and some other localization/cofactor annotations were not
    directly re-reviewed. No whole-cell or animal optimization claims were selected.
    This is a verification and attribution gap, not a conclusion that the observations
    are false.
  target_ids:
  - MetaCyc:GLYOXYLATE-BYPASS
  field_paths:
  - mechanistic_edges[id=edge-045]
  - mechanistic_edges[id=edge-048]
  evidence_ids:
  - identity
  - primary
  - boundaries
  - secondary-provenance
  - acquisition
  normalization_reason: The unresolved observations directly support two retained
    causal edges and prevent the requested fully supported whole-graph assessment.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/glyoxylate-cycle.yaml
    role: maintained pathway record
actions:
- action_id: recover-glcb-primary-evidence
  description: Recover the original Smith2003 article or another exact primary source,
    verify the malate-inhibition and manganese-substitution observations, then revise
    or remove unsupported assertions through native curation.
  finding_ids:
  - primary-provenance-gap
  target_ids:
  - MetaCyc:GLYOXYLATE-BYPASS
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/glyoxylate-cycle.yaml
    role: maintained pathway record
  acceptance_checks:
  - Inspect source identity, full Methods, actual protein construct, metal comparison
    and malate-inhibition measurement.
  - Correct each affected edge citation, preparation qualifier and strength of claim
    using directly inspected evidence.
  - Publish through native curation and history, regenerate projections, run required
    checks and save a successor scientific assessment.
limitations:
- Agent self-review, not independent or human approval.
- Edge045 malate inhibition and edge048 manganese substitution remain reviewed annotations
  with unresolved original primary evidence. The inspected 2012 and 2006 sources do
  not verify the exact observations; BRENDA638507 points to Smith2003/PMID12393860,
  whose full text was unavailable. The 2019/2022 positive ICL2 full Methods and 2023
  supplementary conditions remain inaccessible. Primary Icl1 metal experiments and
  some other localization/cofactor annotations were not directly re-reviewed. No whole-cell
  or animal optimization claims were selected.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Ninety-three edges
  include forty-seven balanced material roles, ten exact chemical handoffs and eleven
  memberships. Four disputed split-ICL2 edges were removed with explicit dispositions.
  Seven source mappings and all authority snapshots are unchanged. Glyoxylate malate-inhibition
  and manganese-substitution provenance remains evidence-limited.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
native_verdict: evidence_limited
```
