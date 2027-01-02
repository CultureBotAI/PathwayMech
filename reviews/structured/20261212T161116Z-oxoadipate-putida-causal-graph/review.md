# Scientific self-review of Pseudomonas putida oxoadipate degradation

- Review: 20261212T161116Z-oxoadipate-putida-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T15:29:59Z
- Finished UTC: 2026-12-12T16:11:16Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

28 edges connect two balanced reactions, exact pca gene/product identities and gene-level regulation, with oligomer and abstract-only evidence explicitly qualified.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base a97ab0a409b70158738cf700ae0423dea9a50514.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-2361 | data/pathways/3-oxoadipate-degradation.yaml | maintained | 3-oxoadipate degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY-2361 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-2361 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-2361 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-2361 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY-2361 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY-2361 | ========== 8251 passed, 3 skipped, 12 warnings in 2454.43s (0:40:54) =========== |
| just lint | passed | True | MetaCyc:PWY-2361 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY-2361 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY-2361 | Three original mapping pairs preserved and three reciprocal native-UniProt mappings added. All unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch75/kgx | passed | True | MetaCyc:PWY-2361 | All 28 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY-2361 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:PWY-2361.

Three native pcaI/pcaJ/pcaF gene objects reciprocally identify their protein products and exact UniProt mappings. PRS2000 experimental lineage is distinguished from other database genome links. PcaR full-length versus truncated preparations remain separate; precise translation start was not established by N-terminal sequencing.

### Balanced chemistry and material handoffs

graph: supported. Targets: MetaCyc:PWY-2361.

Two source-issued reactions and all eight material roles independently balance. Transferase produces the exact 3-oxoadipyl-CoA substrate for thiolysis, which regenerates succinyl-CoA. Native reversible chemistry remains distinct from the selected degradation direction and from measured cellular flux.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: MetaCyc:PWY-2361.

Complete retained OCR and selected original pages from the 1993 and 1994 studies support pcaIJ cotranscription, inducer-dependent reporter expression, PcaR-promoter binding in crude extracts and pcaF-mutant thiolase activity. The 1981 purification abstract supports alpha2beta2 transferase. The 1995 author abstract supports separately transcribed, PcaR-dependent pcaF induction by beta-ketoadipate. Adipate-associated PcaF expression remains an inference from mutant/extract activity, not a direct transcript measurement.

### Source and graph coverage

completeness: supported. Targets: MetaCyc:PWY-2361.

All 22 baseline edges retain dispositions. Six regulation endpoints now address gene expression, three encoding edges and three pcaJ operon-regulation edges yield28 total. Three new reciprocal protein mappings connect the native products. Complete native gene/protein objects, current protein scientific annotations, both reaction families and every draft change were inspected.

### Remaining source and physiological limits

evidence: unknown. Targets: MetaCyc:PWY-2361.

PcaF tetramer remains a native assembly annotation without an independently verified oligomer measurement. The 1995 regulation paper remains abstract-only, and 1981 miniprint Methods/Results in the recovered web extraction were illegible. No direct inducer binding to PcaR, exact promoter-contact sequence, universal oligomer or purified PcaR sufficiency is asserted.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-2361.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:PWY-2361; MetaCyc:CPLX-2722; MetaCyc:MONOMER-3190; MetaCyc:MONOMER-3191; MetaCyc:CPLX-2746; MetaCyc:MONOMER-3207; MetaCyc:3-OXOADIPATE-COA-TRANSFERASE-RXN; RHEA:12049; MetaCyc:RXN-3641; RHEA:19483; MetaCyc:ENZRXN-3369; MetaCyc:ENZRXN-5295; PMID:8376330; PMID:7961399; PMID:8522507; UniProtKB:Q52154; UniProtKB:Q01103; UniProtKB:P0A102; RHEA:12048; RHEA:19481; UniProtKB:Q51956; PMID:6780551; PMID:1624453; PMID:8083169; MetaCyc:G-2290; MetaCyc:G-2291; MetaCyc:G-2292; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Two source-issued reactions and all eight material roles independently balance. Transferase produces the exact 3-oxoadipyl-CoA substrate for thiolysis, which regenerates succinyl-CoA. Native reversible chemistry remains distinct from the selected degradation direction and from measured cellular flux. |
| identity | MetaCyc:PWY-2361; MetaCyc:CPLX-2722; MetaCyc:MONOMER-3190; MetaCyc:MONOMER-3191; MetaCyc:CPLX-2746; MetaCyc:MONOMER-3207; MetaCyc:3-OXOADIPATE-COA-TRANSFERASE-RXN; RHEA:12049; MetaCyc:RXN-3641; RHEA:19483; MetaCyc:ENZRXN-3369; MetaCyc:ENZRXN-5295; PMID:8376330; PMID:7961399; PMID:8522507; UniProtKB:Q52154; UniProtKB:Q01103; UniProtKB:P0A102; RHEA:12048; RHEA:19481; UniProtKB:Q51956; PMID:6780551; PMID:1624453; PMID:8083169; MetaCyc:G-2290; MetaCyc:G-2291; MetaCyc:G-2292; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Three native pcaI/pcaJ/pcaF gene objects reciprocally identify their protein products and exact UniProt mappings. PRS2000 experimental lineage is distinguished from other database genome links. PcaR full-length versus truncated preparations remain separate; precise translation start was not established by N-terminal sequencing. |
| primary | MetaCyc:PWY-2361; MetaCyc:CPLX-2722; MetaCyc:MONOMER-3190; MetaCyc:MONOMER-3191; MetaCyc:CPLX-2746; MetaCyc:MONOMER-3207; MetaCyc:3-OXOADIPATE-COA-TRANSFERASE-RXN; RHEA:12049; MetaCyc:RXN-3641; RHEA:19483; MetaCyc:ENZRXN-3369; MetaCyc:ENZRXN-5295; PMID:8376330; PMID:7961399; PMID:8522507; UniProtKB:Q52154; UniProtKB:Q01103; UniProtKB:P0A102; RHEA:12048; RHEA:19481; UniProtKB:Q51956; PMID:6780551; PMID:1624453; PMID:8083169; MetaCyc:G-2290; MetaCyc:G-2291; MetaCyc:G-2292; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Complete retained OCR and selected original pages from the 1993 and 1994 studies support pcaIJ cotranscription, inducer-dependent reporter expression, PcaR-promoter binding in crude extracts and pcaF-mutant thiolase activity. The 1981 purification abstract supports alpha2beta2 transferase. The 1995 author abstract supports separately transcribed, PcaR-dependent pcaF induction by beta-ketoadipate. Adipate-associated PcaF expression remains an inference from mutant/extract activity, not a direct transcript measurement. |
| boundaries | MetaCyc:PWY-2361; MetaCyc:CPLX-2722; MetaCyc:MONOMER-3190; MetaCyc:MONOMER-3191; MetaCyc:CPLX-2746; MetaCyc:MONOMER-3207; MetaCyc:3-OXOADIPATE-COA-TRANSFERASE-RXN; RHEA:12049; MetaCyc:RXN-3641; RHEA:19483; MetaCyc:ENZRXN-3369; MetaCyc:ENZRXN-5295; PMID:8376330; PMID:7961399; PMID:8522507; UniProtKB:Q52154; UniProtKB:Q01103; UniProtKB:P0A102; RHEA:12048; RHEA:19481; UniProtKB:Q51956; PMID:6780551; PMID:1624453; PMID:8083169; MetaCyc:G-2290; MetaCyc:G-2291; MetaCyc:G-2292; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | PcaF tetramer remains a native assembly annotation without an independently verified oligomer measurement. The 1995 regulation paper remains abstract-only, and 1981 miniprint Methods/Results in the recovered web extraction were illegible. No direct inducer binding to PcaR, exact promoter-contact sequence, universal oligomer or purified PcaR sufficiency is asserted. |
| projection | data/pathways/3-oxoadipate-degradation.yaml; pages/records/MetaCyc_PWY-2361.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 28 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/oxoadipate-putida-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- PcaF tetramer remains a native assembly annotation without an independently verified oligomer measurement. The 1995 regulation paper remains abstract-only, and 1981 miniprint Methods/Results in the recovered web extraction were illegible. No direct inducer binding to PcaR, exact promoter-contact sequence, universal oligomer or purified PcaR sufficiency is asserted.
- No universal physiological flux, fixed cellular oligomer, exact intracellular inhibition threshold or independent/human approval is claimed. Partial channeling is claimed only where supported by the specified coupled assays.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Their53 edges contain five independently balanced reactions,19 material roles and three exact chemical connections. All45 baseline edges have dispositions; one unsupported whole-EntB magnesium annotation is quarantined. EntC metal stoichiometry and apo-EntB inhibition retain experimental scope. Oxoadipate regulation addresses verified genes with explicit operon, crude-extract and abstract-only evidence. Three original protein mappings are preserved and three reciprocal mappings added.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T161116Z-oxoadipate-putida-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Pseudomonas putida oxoadipate degradation
started_at: '2026-12-12T15:29:59Z'
finished_at: '2026-12-12T16:11:16Z'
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
summary: 28 edges connect two balanced reactions, exact pca gene/product identities
  and gene-level regulation, with oligomer and abstract-only evidence explicitly qualified.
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
  - path: data/pathways/3-oxoadipate-degradation.yaml
    sha256: 39acbc69d13ab661406c7761cb51dccc84fde63a90886e00bfe432a2a886721c
    role: target
  - path: research/causal_graphs/2026-12-10/oxoadipate-putida-sources.json
    sha256: c5a2b1e86dcd485f72770f346c22b8e803826960b5a5f94f2f0e0a9bfcc2e195
    role: context
  - path: research/causal_graphs/2026-12-10/seventy-fifth-batch-authority-additions.json
    sha256: b0977ca6f9a342061e41c65791510a5343c786afc199627ac736485fceb58a23
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY-2361
  path: data/pathways/3-oxoadipate-degradation.yaml
  label: 3-oxoadipate degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/3-oxoadipate-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-2361
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-2361
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-2361
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-2361
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-2361
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-2361
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2454.43s (0:40:54) ===========
  target_ids:
  - MetaCyc:PWY-2361
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY-2361
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY-2361
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Three original mapping pairs preserved and three reciprocal native-UniProt
    mappings added. All unrelated parsed export rows preserved.
  target_ids:
  - MetaCyc:PWY-2361
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch75/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch75/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 28 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY-2361
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-2361
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:PWY-2361; MetaCyc:CPLX-2722; MetaCyc:MONOMER-3190; MetaCyc:MONOMER-3191;
    MetaCyc:CPLX-2746; MetaCyc:MONOMER-3207; MetaCyc:3-OXOADIPATE-COA-TRANSFERASE-RXN;
    RHEA:12049; MetaCyc:RXN-3641; RHEA:19483; MetaCyc:ENZRXN-3369; MetaCyc:ENZRXN-5295;
    PMID:8376330; PMID:7961399; PMID:8522507; UniProtKB:Q52154; UniProtKB:Q01103;
    UniProtKB:P0A102; RHEA:12048; RHEA:19481; UniProtKB:Q51956; PMID:6780551; PMID:1624453;
    PMID:8083169; MetaCyc:G-2290; MetaCyc:G-2291; MetaCyc:G-2292
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Two source-issued reactions and all eight material roles independently
    balance. Transferase produces the exact 3-oxoadipyl-CoA substrate for thiolysis,
    which regenerates succinyl-CoA. Native reversible chemistry remains distinct from
    the selected degradation direction and from measured cellular flux.
  accessed_at: '2026-12-12T16:11:16Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc:PWY-2361; MetaCyc:CPLX-2722; MetaCyc:MONOMER-3190; MetaCyc:MONOMER-3191;
    MetaCyc:CPLX-2746; MetaCyc:MONOMER-3207; MetaCyc:3-OXOADIPATE-COA-TRANSFERASE-RXN;
    RHEA:12049; MetaCyc:RXN-3641; RHEA:19483; MetaCyc:ENZRXN-3369; MetaCyc:ENZRXN-5295;
    PMID:8376330; PMID:7961399; PMID:8522507; UniProtKB:Q52154; UniProtKB:Q01103;
    UniProtKB:P0A102; RHEA:12048; RHEA:19481; UniProtKB:Q51956; PMID:6780551; PMID:1624453;
    PMID:8083169; MetaCyc:G-2290; MetaCyc:G-2291; MetaCyc:G-2292
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Three native pcaI/pcaJ/pcaF gene objects reciprocally identify their protein
    products and exact UniProt mappings. PRS2000 experimental lineage is distinguished
    from other database genome links. PcaR full-length versus truncated preparations
    remain separate; precise translation start was not established by N-terminal sequencing.
  accessed_at: '2026-12-12T16:11:16Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: MetaCyc:PWY-2361; MetaCyc:CPLX-2722; MetaCyc:MONOMER-3190; MetaCyc:MONOMER-3191;
    MetaCyc:CPLX-2746; MetaCyc:MONOMER-3207; MetaCyc:3-OXOADIPATE-COA-TRANSFERASE-RXN;
    RHEA:12049; MetaCyc:RXN-3641; RHEA:19483; MetaCyc:ENZRXN-3369; MetaCyc:ENZRXN-5295;
    PMID:8376330; PMID:7961399; PMID:8522507; UniProtKB:Q52154; UniProtKB:Q01103;
    UniProtKB:P0A102; RHEA:12048; RHEA:19481; UniProtKB:Q51956; PMID:6780551; PMID:1624453;
    PMID:8083169; MetaCyc:G-2290; MetaCyc:G-2291; MetaCyc:G-2292
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Complete retained OCR and selected original pages from the 1993 and 1994
    studies support pcaIJ cotranscription, inducer-dependent reporter expression,
    PcaR-promoter binding in crude extracts and pcaF-mutant thiolase activity. The
    1981 purification abstract supports alpha2beta2 transferase. The 1995 author abstract
    supports separately transcribed, PcaR-dependent pcaF induction by beta-ketoadipate.
    Adipate-associated PcaF expression remains an inference from mutant/extract activity,
    not a direct transcript measurement.
  accessed_at: '2026-12-12T16:11:16Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: MetaCyc:PWY-2361; MetaCyc:CPLX-2722; MetaCyc:MONOMER-3190; MetaCyc:MONOMER-3191;
    MetaCyc:CPLX-2746; MetaCyc:MONOMER-3207; MetaCyc:3-OXOADIPATE-COA-TRANSFERASE-RXN;
    RHEA:12049; MetaCyc:RXN-3641; RHEA:19483; MetaCyc:ENZRXN-3369; MetaCyc:ENZRXN-5295;
    PMID:8376330; PMID:7961399; PMID:8522507; UniProtKB:Q52154; UniProtKB:Q01103;
    UniProtKB:P0A102; RHEA:12048; RHEA:19481; UniProtKB:Q51956; PMID:6780551; PMID:1624453;
    PMID:8083169; MetaCyc:G-2290; MetaCyc:G-2291; MetaCyc:G-2292
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: PcaF tetramer remains a native assembly annotation without an independently
    verified oligomer measurement. The 1995 regulation paper remains abstract-only,
    and 1981 miniprint Methods/Results in the recovered web extraction were illegible.
    No direct inducer binding to PcaR, exact promoter-contact sequence, universal
    oligomer or purified PcaR sufficiency is asserted.
  accessed_at: '2026-12-12T16:11:16Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/3-oxoadipate-degradation.yaml; pages/records/MetaCyc_PWY-2361.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T16:11:16Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 28 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/oxoadipate-putida-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T16:11:16Z'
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
  summary: Three native pcaI/pcaJ/pcaF gene objects reciprocally identify their protein
    products and exact UniProt mappings. PRS2000 experimental lineage is distinguished
    from other database genome links. PcaR full-length versus truncated preparations
    remain separate; precise translation start was not established by N-terminal sequencing.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:PWY-2361
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Two source-issued reactions and all eight material roles independently
    balance. Transferase produces the exact 3-oxoadipyl-CoA substrate for thiolysis,
    which regenerates succinyl-CoA. Native reversible chemistry remains distinct from
    the selected degradation direction and from measured cellular flux.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:PWY-2361
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: Complete retained OCR and selected original pages from the 1993 and 1994
    studies support pcaIJ cotranscription, inducer-dependent reporter expression,
    PcaR-promoter binding in crude extracts and pcaF-mutant thiolase activity. The
    1981 purification abstract supports alpha2beta2 transferase. The 1995 author abstract
    supports separately transcribed, PcaR-dependent pcaF induction by beta-ketoadipate.
    Adipate-associated PcaF expression remains an inference from mutant/extract activity,
    not a direct transcript measurement.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:PWY-2361
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All 22 baseline edges retain dispositions. Six regulation endpoints now
    address gene expression, three encoding edges and three pcaJ operon-regulation
    edges yield28 total. Three new reciprocal protein mappings connect the native
    products. Complete native gene/protein objects, current protein scientific annotations,
    both reaction families and every draft change were inspected.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Three native pcaI/pcaJ/pcaF gene objects reciprocally identify their protein
      products and exact UniProt mappings. PRS2000 experimental lineage is distinguished
      from other database genome links. PcaR full-length versus truncated preparations
      remain separate; precise translation start was not established by N-terminal
      sequencing.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Two source-issued reactions and all eight material roles independently
      balance. Transferase produces the exact 3-oxoadipyl-CoA substrate for thiolysis,
      which regenerates succinyl-CoA. Native reversible chemistry remains distinct
      from the selected degradation direction and from measured cellular flux.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 22 baseline edges retain dispositions. Six regulation endpoints now
      address gene expression, three encoding edges and three pcaJ operon-regulation
      edges yield28 total. Three new reciprocal protein mappings connect the native
      products. Complete native gene/protein objects, current protein scientific annotations,
      both reaction families and every draft change were inspected.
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
  - MetaCyc:PWY-2361
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: PcaF tetramer remains a native assembly annotation without an independently
    verified oligomer measurement. The 1995 regulation paper remains abstract-only,
    and 1981 miniprint Methods/Results in the recovered web extraction were illegible.
    No direct inducer binding to PcaR, exact promoter-contact sequence, universal
    oligomer or purified PcaR sufficiency is asserted.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:PWY-2361
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY-2361
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- PcaF tetramer remains a native assembly annotation without an independently verified
  oligomer measurement. The 1995 regulation paper remains abstract-only, and 1981
  miniprint Methods/Results in the recovered web extraction were illegible. No direct
  inducer binding to PcaR, exact promoter-contact sequence, universal oligomer or
  purified PcaR sufficiency is asserted.
- No universal physiological flux, fixed cellular oligomer, exact intracellular inhibition
  threshold or independent/human approval is claimed. Partial channeling is claimed
  only where supported by the specified coupled assays.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Their53 edges contain five
  independently balanced reactions,19 material roles and three exact chemical connections.
  All45 baseline edges have dispositions; one unsupported whole-EntB magnesium annotation
  is quarantined. EntC metal stoichiometry and apo-EntB inhibition retain experimental
  scope. Oxoadipate regulation addresses verified genes with explicit operon, crude-extract
  and abstract-only evidence. Three original protein mappings are preserved and three
  reciprocal mappings added.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
