# Scientific self-review of microbial catechol degradation II (meta-cleavage pathway)

- Review: 20261213T054057Z-catechol-oxidative-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-13T04:55:35Z
- Finished UTC: 2026-12-13T05:40:57Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

247 evidence-scoped edges preserve balanced chemistry and organism-specific component evidence; unsupported catalytic strength is narrowed and unresolved source details remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 188bc7adb94436ce7ed2e7171fe301f7a90114a8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-5420 | data/pathways/catechol-degradation-ii.yaml | maintained | catechol degradation II (meta-cleavage pathway) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY-5420 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-5420 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-5420 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-5420 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY-5420 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY-5420 | ========== 8251 passed, 3 skipped, 12 warnings in 2552.47s (0:42:32) =========== |
| just lint | passed | True | MetaCyc:PWY-5420 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY-5420 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY-5420 | Neither record declares a source mapping. All existing parsed export rows remain unchanged. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch83/kgx | passed | True | MetaCyc:PWY-5420 | All 247 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY-5420 | No whitespace errors. |

## Scientific And Domain Assessments

### Source participants and experimental preparations

identity: supported. Targets: MetaCyc:PWY-5420.

Thirty-three encoding links are replayed against reciprocal native gene and protein objects with local organism scopes. They establish source identity, not engineered construct sequence or whole-route occurrence in each donor. CnbE/F coupled chlorinated-substrate support is retained as enables, without isolated unsubstituted catalytic sufficiency.

### Directed chemistry and material connections

graph: supported. Targets: MetaCyc:PWY-5420.

Seven transformations retain 28 material roles and six existing shared-intermediate connections. All selected equations independently balance by elements and charge. RHEA:22582 runs right-to-left relative to its master equation; its displayed directional equation and graph hydration roles agree. Formal charge and geometry are distinct from unresolved historical assay pools.

### Catalysis, assemblies and conditional effects

evidence: supported. Targets: MetaCyc:PWY-5420.

Freshly inspected DmpFG biochemical and structural main texts support the two-DmpF/two-DmpG biological unit. The unidentified ligand, proposed channel gating and residue mechanism remain hypotheses. XylI/XylJ copurification and separate recombinant activities retain preparation-specific instability and substrate-tautomer limitations. Tbu deletion/extract and oxygen-dependent expression studies are separated from isolated enzymes and direct regulator binding. The recovered Bordetella original exactly matches the historical reference hash. Its complete transformed text and original pages 5–7 corroborate partial dehydrogenase enrichment, tautomerase characterization, decarboxylase/hydratase copurification and assay-specific metal effects; apparent native masses do not fix subunit copy numbers.

### Source and graph coverage

completeness: supported. Targets: MetaCyc:PWY-5420.

All 214 baseline causal assertions remain traceable, with narrowed predicates or clarified descriptions where needed; the final draft has 247 edges. Participant, reaction, source-mapping and historical reference objects are preserved. Native scientific source fields, complete baseline and successor draft changes, chemical roles and reference identities have been inspected.

### Remaining scope and access limitations

evidence: unknown. Targets: MetaCyc:PWY-5420.

Historical original bytes remain unavailable for some paper and protein references; replacement text transformations have distinct provenance and are not represented as original PDFs. Source-curated component assignments and adjacent-pathway assays do not establish the complete catechol route in every listed taxon. Exact transient substrate geometry, physiological flux, some construct boundaries and native assembly stoichiometries remain unresolved. AP3 REG-12603 explicitly names Cu2+, whereas its protein prose has a nonexhaustive list including Hg2+. This difference does not prove mutually exclusive effects. The Cu2+ relation remains a database assertion without fresh primary assay confirmation. AP3 naming conflicts and the inferred MhpE metal-site versus class-I description are retained without homolog-based adjudication.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-5420.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:PWY-5420; RHEA:22582; Exact native reaction participants, directional Rhea family closure and independent element/charge replay in chemistry-check.json. | supports | Seven transformations retain 28 material roles and six existing shared-intermediate connections. All selected equations independently balance by elements and charge. RHEA:22582 runs right-to-left relative to its master equation; its displayed directional equation and graph hydration roles agree. Formal charge and geometry are distinct from unresolved historical assay pools. |
| identity | MetaCyc:AADCLOS-MONOMER; MetaCyc:C23OALCAL-MONOMER; MetaCyc:CPLX-2841; MetaCyc:CPLX-7237; MetaCyc:CPLX-7239; MetaCyc:CPLX-7240; MetaCyc:CPLX-7241; MetaCyc:CPLX-7245; MetaCyc:CPLX-7250; MetaCyc:CPLX-7822; MetaCyc:CPLX-8450; MetaCyc:CPLX-8452; MetaCyc:CPLX0-7951; MetaCyc:G7285-MONOMER; MetaCyc:GIO2-535-MONOMER; MetaCyc:MHPDHYDROL-MONOMER; MetaCyc:MHPELY-MONOMER; MetaCyc:MHPF-MONOMER; MetaCyc:MONOMER-11225; MetaCyc:MONOMER-11226; MetaCyc:MONOMER-11384; MetaCyc:MONOMER-11388; MetaCyc:MONOMER-11390; MetaCyc:MONOMER-12750; MetaCyc:MONOMER-12752; MetaCyc:MONOMER-12778; MetaCyc:MONOMER-12780; MetaCyc:MONOMER-13299; MetaCyc:MONOMER-13363; MetaCyc:MONOMER-14712; MetaCyc:MONOMER-14737; MetaCyc:MONOMER-14738; MetaCyc:MONOMER-14743; MetaCyc:MONOMER-15108; MetaCyc:MONOMER-15109; MetaCyc:MONOMER-15110; MetaCyc:MONOMER-17212; MetaCyc:MONOMER-17213; MetaCyc:MONOMER-17214; MetaCyc:MONOMER-17215; MetaCyc:MONOMER-17253; MetaCyc:MONOMER-17646; MetaCyc:MONOMER-20853; MetaCyc:MONOMER-3402; MetaCyc:MONOMER-3403; MetaCyc:MONOMER-3404; MetaCyc:MONOMER-3421; MetaCyc:MONOMER-352; MetaCyc:MONOMER-353; MetaCyc:MONOMER-354; MetaCyc:STM2463-MONOMER; MetaCyc:G-101; MetaCyc:G-10165; MetaCyc:G-107488; MetaCyc:G-107489; MetaCyc:G-11245; MetaCyc:G-11246; MetaCyc:G-11247; MetaCyc:G-11252; MetaCyc:G-11543; MetaCyc:G-11544; MetaCyc:G-11545; MetaCyc:G-15004; MetaCyc:G-2481; MetaCyc:G-2482; MetaCyc:G-2483; MetaCyc:G-2484; MetaCyc:G-519; MetaCyc:G-520; MetaCyc:G-521; MetaCyc:G-80416; MetaCyc:G-8863; MetaCyc:G-8866; MetaCyc:G-8867; MetaCyc:G-9772; MetaCyc:G-9773; MetaCyc:G-9791; MetaCyc:G-9793; Exact hash-verified native protein and gene XML; evidence codes and reciprocal product pointers; gene-pairs.json where applicable. | supports | Thirty-three encoding links are replayed against reciprocal native gene and protein objects with local organism scopes. They establish source identity, not engineered construct sequence or whole-route occurrence in each donor. CnbE/F coupled chlorinated-substrate support is retained as enables, without isolated unsubstituted catalytic sufficiency. |
| primary | PMID:8419288; PMID:12764229; PMID:16517619; PMID:2681159; PMID:1856161; PMID:8633871; PMID:17090920; Bounded main-text, table and figure readings in selected-primary-reading-receipts.json, older-primary-reading-receipt.json and bordetella-reading-receipt.json; preserved historical scopes remain separate. | supports | Freshly inspected DmpFG biochemical and structural main texts support the two-DmpF/two-DmpG biological unit. The unidentified ligand, proposed channel gating and residue mechanism remain hypotheses. XylI/XylJ copurification and separate recombinant activities retain preparation-specific instability and substrate-tautomer limitations. Tbu deletion/extract and oxygen-dependent expression studies are separated from isolated enzymes and direct regulator binding. The recovered Bordetella original exactly matches the historical reference hash. Its complete transformed text and original pages 5–7 corroborate partial dehydrogenase enrichment, tautomerase characterization, decarboxylase/hydratase copurification and assay-specific metal effects; apparent native masses do not fix subunit copy numbers. |
| boundaries | MetaCyc:PWY-5420; MetaCyc:CPLX-7822; MetaCyc:REG-12603; MetaCyc:MHPELY-MONOMER; Historical-source gap snapshots and exact-hash recovery supplement; original source fields and explicit graph qualifiers; AP3 primary access follow-up yielded abstract only. | supports | Historical original bytes remain unavailable for some paper and protein references; replacement text transformations have distinct provenance and are not represented as original PDFs. Source-curated component assignments and adjacent-pathway assays do not establish the complete catechol route in every listed taxon. Exact transient substrate geometry, physiological flux, some construct boundaries and native assembly stoichiometries remain unresolved. AP3 REG-12603 explicitly names Cu2+, whereas its protein prose has a nonexhaustive list including Hg2+. This difference does not prove mutually exclusive effects. The Cu2+ relation remains a database assertion without fresh primary assay confirmation. AP3 naming conflicts and the inferred MhpE metal-site versus class-I description are retained without homolog-based adjudication. |
| projection | data/pathways/catechol-degradation-ii.yaml; pages/records/MetaCyc_PWY-5420.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 247 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/catechol-oxidative-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Historical original bytes remain unavailable for some paper and protein references; replacement text transformations have distinct provenance and are not represented as original PDFs. Source-curated component assignments and adjacent-pathway assays do not establish the complete catechol route in every listed taxon. Exact transient substrate geometry, physiological flux, some construct boundaries and native assembly stoichiometries remain unresolved. AP3 REG-12603 explicitly names Cu2+, whereas its protein prose has a nonexhaustive list including Hg2+. This difference does not prove mutually exclusive effects. The Cu2+ relation remains a database assertion without fresh primary assay confirmation. AP3 naming conflicts and the inferred MhpE metal-site versus class-I description are retained without homolog-based adjudication.
- No independent or human approval is claimed; source-level evidence does not establish whole-pathway physiological flux in each participant taxon.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Their 379 edges retain 49 material roles across 12 independently balanced reactions. Four hydrolytic material connections and 33 reciprocal oxidative gene links are added. Eleven hydrolytic catalyst predicates are narrowed to enables. DmpFG assembly gains fresh primary support; AP3 database assertions and historical assay uncertainties remain explicitly bounded. The exact Bordetella historical PDF was recovered separately from the initial source package.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T054057Z-catechol-oxidative-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of microbial catechol degradation II (meta-cleavage
  pathway)
started_at: '2026-12-13T04:55:35Z'
finished_at: '2026-12-13T05:40:57Z'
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
summary: 247 evidence-scoped edges preserve balanced chemistry and organism-specific
  component evidence; unsupported catalytic strength is narrowed and unresolved source
  details remain explicit.
source:
  git_revision: 188bc7adb94436ce7ed2e7171fe301f7a90114a8
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 2680908ef1c61dd4b335982065e22cd87ebd5d2c8e7b130691fd294c93a401e4
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: aeb1b1afa69d64ffcbcf10f0ac953d09f1f9501261ccd5ad7cc464d7af5c71a5
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 29961821ea8167402b8272535d33d05c850d42b84d17477074da459a29175532
    role: context
  - path: data/pathways/catechol-degradation-ii.yaml
    sha256: 4801dd67ba9345ca9739b44821ffbe79d25d91164446bd0ea3d0ea56985b757f
    role: target
  - path: research/causal_graphs/2026-12-10/catechol-oxidative-sources.json
    sha256: 5e6e61a08cbcf1e8716114a924dcb91bb5e7cf09cd385ef03d4f9cadc4df5169
    role: context
  - path: research/causal_graphs/2026-12-10/eighty-third-batch-authority-additions.json
    sha256: 26723044d426412c03ac05b96f894a9be4b938c0ca62af64302738caeec6ff1c
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY-5420
  path: data/pathways/catechol-degradation-ii.yaml
  label: catechol degradation II (meta-cleavage pathway)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/catechol-degradation-ii.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-5420
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5420
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5420
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5420
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5420
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5420
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2552.47s (0:42:32) ===========
  target_ids:
  - MetaCyc:PWY-5420
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY-5420
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY-5420
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Neither record declares a source mapping. All existing parsed export rows
    remain unchanged.
  target_ids:
  - MetaCyc:PWY-5420
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch83/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch83/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 247 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY-5420
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-5420
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:PWY-5420; RHEA:22582
  locator: Exact native reaction participants, directional Rhea family closure and
    independent element/charge replay in chemistry-check.json.
  summary: Seven transformations retain 28 material roles and six existing shared-intermediate
    connections. All selected equations independently balance by elements and charge.
    RHEA:22582 runs right-to-left relative to its master equation; its displayed directional
    equation and graph hydration roles agree. Formal charge and geometry are distinct
    from unresolved historical assay pools.
  accessed_at: '2026-12-13T05:40:57Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc:AADCLOS-MONOMER; MetaCyc:C23OALCAL-MONOMER; MetaCyc:CPLX-2841;
    MetaCyc:CPLX-7237; MetaCyc:CPLX-7239; MetaCyc:CPLX-7240; MetaCyc:CPLX-7241; MetaCyc:CPLX-7245;
    MetaCyc:CPLX-7250; MetaCyc:CPLX-7822; MetaCyc:CPLX-8450; MetaCyc:CPLX-8452; MetaCyc:CPLX0-7951;
    MetaCyc:G7285-MONOMER; MetaCyc:GIO2-535-MONOMER; MetaCyc:MHPDHYDROL-MONOMER; MetaCyc:MHPELY-MONOMER;
    MetaCyc:MHPF-MONOMER; MetaCyc:MONOMER-11225; MetaCyc:MONOMER-11226; MetaCyc:MONOMER-11384;
    MetaCyc:MONOMER-11388; MetaCyc:MONOMER-11390; MetaCyc:MONOMER-12750; MetaCyc:MONOMER-12752;
    MetaCyc:MONOMER-12778; MetaCyc:MONOMER-12780; MetaCyc:MONOMER-13299; MetaCyc:MONOMER-13363;
    MetaCyc:MONOMER-14712; MetaCyc:MONOMER-14737; MetaCyc:MONOMER-14738; MetaCyc:MONOMER-14743;
    MetaCyc:MONOMER-15108; MetaCyc:MONOMER-15109; MetaCyc:MONOMER-15110; MetaCyc:MONOMER-17212;
    MetaCyc:MONOMER-17213; MetaCyc:MONOMER-17214; MetaCyc:MONOMER-17215; MetaCyc:MONOMER-17253;
    MetaCyc:MONOMER-17646; MetaCyc:MONOMER-20853; MetaCyc:MONOMER-3402; MetaCyc:MONOMER-3403;
    MetaCyc:MONOMER-3404; MetaCyc:MONOMER-3421; MetaCyc:MONOMER-352; MetaCyc:MONOMER-353;
    MetaCyc:MONOMER-354; MetaCyc:STM2463-MONOMER; MetaCyc:G-101; MetaCyc:G-10165;
    MetaCyc:G-107488; MetaCyc:G-107489; MetaCyc:G-11245; MetaCyc:G-11246; MetaCyc:G-11247;
    MetaCyc:G-11252; MetaCyc:G-11543; MetaCyc:G-11544; MetaCyc:G-11545; MetaCyc:G-15004;
    MetaCyc:G-2481; MetaCyc:G-2482; MetaCyc:G-2483; MetaCyc:G-2484; MetaCyc:G-519;
    MetaCyc:G-520; MetaCyc:G-521; MetaCyc:G-80416; MetaCyc:G-8863; MetaCyc:G-8866;
    MetaCyc:G-8867; MetaCyc:G-9772; MetaCyc:G-9773; MetaCyc:G-9791; MetaCyc:G-9793
  locator: Exact hash-verified native protein and gene XML; evidence codes and reciprocal
    product pointers; gene-pairs.json where applicable.
  summary: Thirty-three encoding links are replayed against reciprocal native gene
    and protein objects with local organism scopes. They establish source identity,
    not engineered construct sequence or whole-route occurrence in each donor. CnbE/F
    coupled chlorinated-substrate support is retained as enables, without isolated
    unsubstituted catalytic sufficiency.
  accessed_at: '2026-12-13T05:40:57Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:8419288; PMID:12764229; PMID:16517619; PMID:2681159; PMID:1856161;
    PMID:8633871; PMID:17090920
  locator: Bounded main-text, table and figure readings in selected-primary-reading-receipts.json,
    older-primary-reading-receipt.json and bordetella-reading-receipt.json; preserved
    historical scopes remain separate.
  summary: Freshly inspected DmpFG biochemical and structural main texts support the
    two-DmpF/two-DmpG biological unit. The unidentified ligand, proposed channel gating
    and residue mechanism remain hypotheses. XylI/XylJ copurification and separate
    recombinant activities retain preparation-specific instability and substrate-tautomer
    limitations. Tbu deletion/extract and oxygen-dependent expression studies are
    separated from isolated enzymes and direct regulator binding. The recovered Bordetella
    original exactly matches the historical reference hash. Its complete transformed
    text and original pages 5–7 corroborate partial dehydrogenase enrichment, tautomerase
    characterization, decarboxylase/hydratase copurification and assay-specific metal
    effects; apparent native masses do not fix subunit copy numbers.
  accessed_at: '2026-12-13T05:40:57Z'
  support: supports
- evidence_id: boundaries
  kind: database
  reference: MetaCyc:PWY-5420; MetaCyc:CPLX-7822; MetaCyc:REG-12603; MetaCyc:MHPELY-MONOMER
  locator: Historical-source gap snapshots and exact-hash recovery supplement; original
    source fields and explicit graph qualifiers; AP3 primary access follow-up yielded
    abstract only.
  summary: Historical original bytes remain unavailable for some paper and protein
    references; replacement text transformations have distinct provenance and are
    not represented as original PDFs. Source-curated component assignments and adjacent-pathway
    assays do not establish the complete catechol route in every listed taxon. Exact
    transient substrate geometry, physiological flux, some construct boundaries and
    native assembly stoichiometries remain unresolved. AP3 REG-12603 explicitly names
    Cu2+, whereas its protein prose has a nonexhaustive list including Hg2+. This
    difference does not prove mutually exclusive effects. The Cu2+ relation remains
    a database assertion without fresh primary assay confirmation. AP3 naming conflicts
    and the inferred MhpE metal-site versus class-I description are retained without
    homolog-based adjudication.
  accessed_at: '2026-12-13T05:40:57Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/catechol-degradation-ii.yaml; pages/records/MetaCyc_PWY-5420.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-13T05:40:57Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 247 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/catechol-oxidative-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-13T05:40:57Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Source participants and experimental preparations
  outcome: supported
  summary: Thirty-three encoding links are replayed against reciprocal native gene
    and protein objects with local organism scopes. They establish source identity,
    not engineered construct sequence or whole-route occurrence in each donor. CnbE/F
    coupled chlorinated-substrate support is retained as enables, without isolated
    unsubstituted catalytic sufficiency.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:PWY-5420
- assessment_id: material
  area: graph
  topic: Directed chemistry and material connections
  outcome: supported
  summary: Seven transformations retain 28 material roles and six existing shared-intermediate
    connections. All selected equations independently balance by elements and charge.
    RHEA:22582 runs right-to-left relative to its master equation; its displayed directional
    equation and graph hydration roles agree. Formal charge and geometry are distinct
    from unresolved historical assay pools.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:PWY-5420
- assessment_id: causality
  area: evidence
  topic: Catalysis, assemblies and conditional effects
  outcome: supported
  summary: Freshly inspected DmpFG biochemical and structural main texts support the
    two-DmpF/two-DmpG biological unit. The unidentified ligand, proposed channel gating
    and residue mechanism remain hypotheses. XylI/XylJ copurification and separate
    recombinant activities retain preparation-specific instability and substrate-tautomer
    limitations. Tbu deletion/extract and oxygen-dependent expression studies are
    separated from isolated enzymes and direct regulator binding. The recovered Bordetella
    original exactly matches the historical reference hash. Its complete transformed
    text and original pages 5–7 corroborate partial dehydrogenase enrichment, tautomerase
    characterization, decarboxylase/hydratase copurification and assay-specific metal
    effects; apparent native masses do not fix subunit copy numbers.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:PWY-5420
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All 214 baseline causal assertions remain traceable, with narrowed predicates
    or clarified descriptions where needed; the final draft has 247 edges. Participant,
    reaction, source-mapping and historical reference objects are preserved. Native
    scientific source fields, complete baseline and successor draft changes, chemical
    roles and reference identities have been inspected.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Thirty-three encoding links are replayed against reciprocal native gene
      and protein objects with local organism scopes. They establish source identity,
      not engineered construct sequence or whole-route occurrence in each donor. CnbE/F
      coupled chlorinated-substrate support is retained as enables, without isolated
      unsubstituted catalytic sufficiency.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Seven transformations retain 28 material roles and six existing shared-intermediate
      connections. All selected equations independently balance by elements and charge.
      RHEA:22582 runs right-to-left relative to its master equation; its displayed
      directional equation and graph hydration roles agree. Formal charge and geometry
      are distinct from unresolved historical assay pools.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 214 baseline causal assertions remain traceable, with narrowed predicates
      or clarified descriptions where needed; the final draft has 247 edges. Participant,
      reaction, source-mapping and historical reference objects are preserved. Native
      scientific source fields, complete baseline and successor draft changes, chemical
      roles and reference identities have been inspected.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Original database assertions, primary experimental results, models, genetic
      evidence and access-limited claims retain distinct evidence levels.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PWY-5420
- assessment_id: limits
  area: evidence
  topic: Remaining scope and access limitations
  outcome: unknown
  summary: Historical original bytes remain unavailable for some paper and protein
    references; replacement text transformations have distinct provenance and are
    not represented as original PDFs. Source-curated component assignments and adjacent-pathway
    assays do not establish the complete catechol route in every listed taxon. Exact
    transient substrate geometry, physiological flux, some construct boundaries and
    native assembly stoichiometries remain unresolved. AP3 REG-12603 explicitly names
    Cu2+, whereas its protein prose has a nonexhaustive list including Hg2+. This
    difference does not prove mutually exclusive effects. The Cu2+ relation remains
    a database assertion without fresh primary assay confirmation. AP3 naming conflicts
    and the inferred MhpE metal-site versus class-I description are retained without
    homolog-based adjudication.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:PWY-5420
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY-5420
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Historical original bytes remain unavailable for some paper and protein references;
  replacement text transformations have distinct provenance and are not represented
  as original PDFs. Source-curated component assignments and adjacent-pathway assays
  do not establish the complete catechol route in every listed taxon. Exact transient
  substrate geometry, physiological flux, some construct boundaries and native assembly
  stoichiometries remain unresolved. AP3 REG-12603 explicitly names Cu2+, whereas
  its protein prose has a nonexhaustive list including Hg2+. This difference does
  not prove mutually exclusive effects. The Cu2+ relation remains a database assertion
  without fresh primary assay confirmation. AP3 naming conflicts and the inferred
  MhpE metal-site versus class-I description are retained without homolog-based adjudication.
- No independent or human approval is claimed; source-level evidence does not establish
  whole-pathway physiological flux in each participant taxon.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Their 379 edges retain 49
  material roles across 12 independently balanced reactions. Four hydrolytic material
  connections and 33 reciprocal oxidative gene links are added. Eleven hydrolytic
  catalyst predicates are narrowed to enables. DmpFG assembly gains fresh primary
  support; AP3 database assertions and historical assay uncertainties remain explicitly
  bounded. The exact Bordetella historical PDF was recovered separately from the initial
  source package.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
