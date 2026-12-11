# Scientific self-review of methylthiopropanoate degradation I (cleavage)

- Review: 20261211T155035Z-methylthiopropanoate-bacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T14:54:22Z
- Finished UTC: 2026-12-11T15:50:35Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Twenty-nine bacterial edges retain the exact three-reaction pathway while adding preparation-specific primary and structural evidence. Residual mutant activity, artificial redox assays and composite spontaneous chemistry are explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 239e694c01207d4d69a62aeb278c3ebda333de06.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-6048 | data/pathways/methylthiopropanoate-degradation-i.yaml | maintained | methylthiopropanoate degradation I (cleavage) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY-6048 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-6048 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-6048 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-6048 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY-6048 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY-6048 | ========== 8251 passed, 3 skipped, 12 warnings in 2886.44s (0:48:06) =========== |
| just lint | passed | True | MetaCyc:PWY-6048 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY-6048 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY-6048 | 4 exact source-element locator comments refreshed; all mapping identities and every other export byte preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch37/kgx | passed | True | MetaCyc:PWY-6048 | All 29 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY-6048 | No whitespace errors. |

## Scientific And Domain Assessments

### Exact identity and experimental scope

identity: supported. Targets: MetaCyc:PWY-6048.

Three current DSS3 protein entries retain exact locus and sequence scope. DmdB2 is SPO2045 and DmdC1 is SPO3804. The 2022 overview figure swaps the DmdB1/DmdB2 locus labels; dedicated 2014 evidence and the exact protein records determine the assignment. Both DmdD depositions retain full Q5LLW6 plus LEHHHHHH; 4IZB is wild type and 4IZC is E121A.

### Material chemistry and source correspondence

graph: supported. Targets: MetaCyc:PWY-6048.

All seventeen material roles and three issued directional Rhea reactions remain. Two molecular equations balance; the DmdC whole-ETF equation is limited to a reactive-part formal balance and does not identify its physiological carrier. Original directional RDF hashes and locators are retained. The DmdD net reaction combines enzyme-dependent hydration/hydrolysis with spontaneous product chemistry.

### Edge-specific experimental support

evidence: supported. Targets: MetaCyc:PWY-6048.

Primary genetics, recombinant purified assays and exact structure constructs are distinguished. DmdB2 DMSP inhibition and MMPA relief do not inherit the DmdB1 ADP-relief result. DmdC1 assays used artificial PMS/DCPIP or INT, and free FAD alone did not replace the unknown physiological acceptor. DmdD E141A retains weak MeSH release but has no detected hydrolysis; E121A and the double mutant lack detected activity.

### Bidirectional source coverage

completeness: supported. Targets: MetaCyc:PWY-6048.

All 29 baseline edge endpoints and predicates, twenty participants, three reactions and three mappings are preserved. All source facts and original reaction assertions were reconciled. Twenty-two mixed database/primary assay-taxon qualifiers were replaced with explicit recombinant preparation contexts; two original DmdD structures add exact sequence, mutation and assembly provenance. There is no additional pathway or taxon inference.

### Unresolved biochemical and source scope

evidence: unknown. Targets: MetaCyc:PWY-6048.

Physiological electron acceptor and direct DmdC1 FAD occupancy remain unresolved. The DmdD CO2 assignment includes expected spontaneous decarboxylation. Original 2014 figure pixels and bacterial supplements were not inspected. Current original PMC HTML replaces two unrecovered historical HTML hashes; eighteen other baseline reference objects were recovered byte-identically. No independent crystallographic refinement was performed.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-6048.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:PWY-6048 and exact native XML; UniProtKB:Q5LRT0/Q5LLW7/Q5LLW6; original Rhea142/ChEBI255; PMID:21562561,23704947,24443527,34818101; original PDB4IZB/4IZC; Exact registered source bytes; hash-bound primary/native/protein reading receipts; original structure metadata; ten Rhea family replays and independent native molecular balances. | supports | All seventeen material roles and three issued directional Rhea reactions remain. Two molecular equations balance; the DmdC whole-ETF equation is limited to a reactive-part formal balance and does not identify its physiological carrier. Original directional RDF hashes and locators are retained. The DmdD net reaction combines enzyme-dependent hydration/hydrolysis with spontaneous product chemistry. |
| identity | MetaCyc:PWY-6048 and exact native XML; UniProtKB:Q5LRT0/Q5LLW7/Q5LLW6; original Rhea142/ChEBI255; PMID:21562561,23704947,24443527,34818101; original PDB4IZB/4IZC; Exact registered source bytes; hash-bound primary/native/protein reading receipts; original structure metadata; ten Rhea family replays and independent native molecular balances. | supports | Three current DSS3 protein entries retain exact locus and sequence scope. DmdB2 is SPO2045 and DmdC1 is SPO3804. The 2022 overview figure swaps the DmdB1/DmdB2 locus labels; dedicated 2014 evidence and the exact protein records determine the assignment. Both DmdD depositions retain full Q5LLW6 plus LEHHHHHH; 4IZB is wild type and 4IZC is E121A. |
| primary | MetaCyc:PWY-6048 and exact native XML; UniProtKB:Q5LRT0/Q5LLW7/Q5LLW6; original Rhea142/ChEBI255; PMID:21562561,23704947,24443527,34818101; original PDB4IZB/4IZC; Exact registered source bytes; hash-bound primary/native/protein reading receipts; original structure metadata; ten Rhea family replays and independent native molecular balances. | supports | Primary genetics, recombinant purified assays and exact structure constructs are distinguished. DmdB2 DMSP inhibition and MMPA relief do not inherit the DmdB1 ADP-relief result. DmdC1 assays used artificial PMS/DCPIP or INT, and free FAD alone did not replace the unknown physiological acceptor. DmdD E141A retains weak MeSH release but has no detected hydrolysis; E121A and the double mutant lack detected activity. |
| boundaries | MetaCyc:PWY-6048 and exact native XML; UniProtKB:Q5LRT0/Q5LLW7/Q5LLW6; original Rhea142/ChEBI255; PMID:21562561,23704947,24443527,34818101; original PDB4IZB/4IZC; Exact registered source bytes; hash-bound primary/native/protein reading receipts; original structure metadata; ten Rhea family replays and independent native molecular balances. | supports | Physiological electron acceptor and direct DmdC1 FAD occupancy remain unresolved. The DmdD CO2 assignment includes expected spontaneous decarboxylation. Original 2014 figure pixels and bacterial supplements were not inspected. Current original PMC HTML replaces two unrecovered historical HTML hashes; eighteen other baseline reference objects were recovered byte-identically. No independent crystallographic refinement was performed. |
| projection | data/pathways/methylthiopropanoate-degradation-i.yaml; pages/records/MetaCyc_PWY-6048.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 29 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/methylthiopropanoate-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Physiological DmdC1 electron acceptor is uncharacterized; ETF is a database class and free FAD alone did not support the reported assay.
- DmdD net CO2 release includes expected spontaneous decarboxylation; neither primary mutant assays nor crystal structures isolate every elementary step.
- DmdB2 magnesium occupancy and DmdC1 FAD occupancy are not directly measured here. Original 2014 figure pixels and the bacterial supplements were not inspected.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Eighty edges retain all baseline biological claims with two explicitly documented yeast ionic-endpoint corrections and six new shared-intermediate handoffs. Forty-two material roles retain molecular, generic or carrier limits. One exact Rhea master authority was added. All original directional bacterial Rhea source hashes and locators remain intact.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T155035Z-methylthiopropanoate-bacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of methylthiopropanoate degradation I (cleavage)
started_at: '2026-12-11T14:54:22Z'
finished_at: '2026-12-11T15:50:35Z'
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
summary: Twenty-nine bacterial edges retain the exact three-reaction pathway while
  adding preparation-specific primary and structural evidence. Residual mutant activity,
  artificial redox assays and composite spontaneous chemistry are explicit.
source:
  git_revision: 239e694c01207d4d69a62aeb278c3ebda333de06
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 88036715a12291b357d603b338ff84b71be4aa7a85f20b12116aeb27c605d157
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: dd3b900424421d56f34b8b2b32d2b0221ad3fc127faf6fdbef84774d6de80628
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 4d0bd1cd6c31e02d1936472f1f82befcd93d09f8166463b7bda8161dfbf6f150
    role: context
  - path: data/pathways/methylthiopropanoate-degradation-i.yaml
    sha256: a4925b7a1388936cd46262e9e5c41e7a5f07a2f55a03f32fe80ef3caf2d9a80d
    role: target
  - path: research/causal_graphs/2026-12-10/methylthiopropanoate-bacteria-sources.json
    sha256: 8b00743d71f4ff7f0bf54fbe25c61cf94abd8ff5d352674b05a33f16b97dda3c
    role: context
  - path: research/causal_graphs/2026-12-10/thirty-seventh-batch-authority-additions.json
    sha256: f01b9d2e79ee4a2068c699039290fb2acf00944bd461f256256d9031970f35b3
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY-6048
  path: data/pathways/methylthiopropanoate-degradation-i.yaml
  label: methylthiopropanoate degradation I (cleavage)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methylthiopropanoate-degradation-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-6048
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6048
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6048
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6048
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6048
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6048
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2886.44s (0:48:06) ===========
  target_ids:
  - MetaCyc:PWY-6048
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY-6048
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY-6048
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: 4 exact source-element locator comments refreshed; all mapping identities
    and every other export byte preserved.
  target_ids:
  - MetaCyc:PWY-6048
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch37/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch37/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 29 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY-6048
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-6048
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:PWY-6048 and exact native XML; UniProtKB:Q5LRT0/Q5LLW7/Q5LLW6;
    original Rhea142/ChEBI255; PMID:21562561,23704947,24443527,34818101; original
    PDB4IZB/4IZC
  locator: Exact registered source bytes; hash-bound primary/native/protein reading
    receipts; original structure metadata; ten Rhea family replays and independent
    native molecular balances.
  summary: All seventeen material roles and three issued directional Rhea reactions
    remain. Two molecular equations balance; the DmdC whole-ETF equation is limited
    to a reactive-part formal balance and does not identify its physiological carrier.
    Original directional RDF hashes and locators are retained. The DmdD net reaction
    combines enzyme-dependent hydration/hydrolysis with spontaneous product chemistry.
  accessed_at: '2026-12-11T15:50:35Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc:PWY-6048 and exact native XML; UniProtKB:Q5LRT0/Q5LLW7/Q5LLW6;
    original Rhea142/ChEBI255; PMID:21562561,23704947,24443527,34818101; original
    PDB4IZB/4IZC
  locator: Exact registered source bytes; hash-bound primary/native/protein reading
    receipts; original structure metadata; ten Rhea family replays and independent
    native molecular balances.
  summary: Three current DSS3 protein entries retain exact locus and sequence scope.
    DmdB2 is SPO2045 and DmdC1 is SPO3804. The 2022 overview figure swaps the DmdB1/DmdB2
    locus labels; dedicated 2014 evidence and the exact protein records determine
    the assignment. Both DmdD depositions retain full Q5LLW6 plus LEHHHHHH; 4IZB is
    wild type and 4IZC is E121A.
  accessed_at: '2026-12-11T15:50:35Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: MetaCyc:PWY-6048 and exact native XML; UniProtKB:Q5LRT0/Q5LLW7/Q5LLW6;
    original Rhea142/ChEBI255; PMID:21562561,23704947,24443527,34818101; original
    PDB4IZB/4IZC
  locator: Exact registered source bytes; hash-bound primary/native/protein reading
    receipts; original structure metadata; ten Rhea family replays and independent
    native molecular balances.
  summary: Primary genetics, recombinant purified assays and exact structure constructs
    are distinguished. DmdB2 DMSP inhibition and MMPA relief do not inherit the DmdB1
    ADP-relief result. DmdC1 assays used artificial PMS/DCPIP or INT, and free FAD
    alone did not replace the unknown physiological acceptor. DmdD E141A retains weak
    MeSH release but has no detected hydrolysis; E121A and the double mutant lack
    detected activity.
  accessed_at: '2026-12-11T15:50:35Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: MetaCyc:PWY-6048 and exact native XML; UniProtKB:Q5LRT0/Q5LLW7/Q5LLW6;
    original Rhea142/ChEBI255; PMID:21562561,23704947,24443527,34818101; original
    PDB4IZB/4IZC
  locator: Exact registered source bytes; hash-bound primary/native/protein reading
    receipts; original structure metadata; ten Rhea family replays and independent
    native molecular balances.
  summary: Physiological electron acceptor and direct DmdC1 FAD occupancy remain unresolved.
    The DmdD CO2 assignment includes expected spontaneous decarboxylation. Original
    2014 figure pixels and bacterial supplements were not inspected. Current original
    PMC HTML replaces two unrecovered historical HTML hashes; eighteen other baseline
    reference objects were recovered byte-identically. No independent crystallographic
    refinement was performed.
  accessed_at: '2026-12-11T15:50:35Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/methylthiopropanoate-degradation-i.yaml; pages/records/MetaCyc_PWY-6048.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T15:50:35Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 29 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/methylthiopropanoate-bacteria-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T15:50:35Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Exact identity and experimental scope
  outcome: supported
  summary: Three current DSS3 protein entries retain exact locus and sequence scope.
    DmdB2 is SPO2045 and DmdC1 is SPO3804. The 2022 overview figure swaps the DmdB1/DmdB2
    locus labels; dedicated 2014 evidence and the exact protein records determine
    the assignment. Both DmdD depositions retain full Q5LLW6 plus LEHHHHHH; 4IZB is
    wild type and 4IZC is E121A.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:PWY-6048
- assessment_id: material
  area: graph
  topic: Material chemistry and source correspondence
  outcome: supported
  summary: All seventeen material roles and three issued directional Rhea reactions
    remain. Two molecular equations balance; the DmdC whole-ETF equation is limited
    to a reactive-part formal balance and does not identify its physiological carrier.
    Original directional RDF hashes and locators are retained. The DmdD net reaction
    combines enzyme-dependent hydration/hydrolysis with spontaneous product chemistry.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:PWY-6048
- assessment_id: causality
  area: evidence
  topic: Edge-specific experimental support
  outcome: supported
  summary: Primary genetics, recombinant purified assays and exact structure constructs
    are distinguished. DmdB2 DMSP inhibition and MMPA relief do not inherit the DmdB1
    ADP-relief result. DmdC1 assays used artificial PMS/DCPIP or INT, and free FAD
    alone did not replace the unknown physiological acceptor. DmdD E141A retains weak
    MeSH release but has no detected hydrolysis; E121A and the double mutant lack
    detected activity.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:PWY-6048
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All 29 baseline edge endpoints and predicates, twenty participants, three
    reactions and three mappings are preserved. All source facts and original reaction
    assertions were reconciled. Twenty-two mixed database/primary assay-taxon qualifiers
    were replaced with explicit recombinant preparation contexts; two original DmdD
    structures add exact sequence, mutation and assembly provenance. There is no additional
    pathway or taxon inference.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Ruegeria pomeroyi DSS3 native pathway and gene identities; separate recombinant
      E. coli BL21(DE3) or BL21(DE3) Star preparations. Tags and growth observations
      are attached only to their inspected constructs.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All seventeen material roles and three issued directional Rhea reactions
      remain. Two molecular equations balance; the DmdC whole-ETF equation is limited
      to a reactive-part formal balance and does not identify its physiological carrier.
      Original directional RDF hashes and locators are retained. The DmdD net reaction
      combines enzyme-dependent hydration/hydrolysis with spontaneous product chemistry.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 29 baseline edge endpoints and predicates, twenty participants, three
      reactions and three mappings are preserved. All source facts and original reaction
      assertions were reconciled. Twenty-two mixed database/primary assay-taxon qualifiers
      were replaced with explicit recombinant preparation contexts; two original DmdD
      structures add exact sequence, mutation and assembly provenance. There is no
      additional pathway or taxon inference.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Primary genetics, purified or extract assays, structures, curated model
      assertions and inferred protein annotation retain distinct scope.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PWY-6048
- assessment_id: limits
  area: evidence
  topic: Unresolved biochemical and source scope
  outcome: unknown
  summary: Physiological electron acceptor and direct DmdC1 FAD occupancy remain unresolved.
    The DmdD CO2 assignment includes expected spontaneous decarboxylation. Original
    2014 figure pixels and bacterial supplements were not inspected. Current original
    PMC HTML replaces two unrecovered historical HTML hashes; eighteen other baseline
    reference objects were recovered byte-identically. No independent crystallographic
    refinement was performed.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:PWY-6048
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY-6048
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Physiological DmdC1 electron acceptor is uncharacterized; ETF is a database class
  and free FAD alone did not support the reported assay.
- DmdD net CO2 release includes expected spontaneous decarboxylation; neither primary
  mutant assays nor crystal structures isolate every elementary step.
- DmdB2 magnesium occupancy and DmdC1 FAD occupancy are not directly measured here.
  Original 2014 figure pixels and the bacterial supplements were not inspected.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Eighty edges retain
  all baseline biological claims with two explicitly documented yeast ionic-endpoint
  corrections and six new shared-intermediate handoffs. Forty-two material roles retain
  molecular, generic or carrier limits. One exact Rhea master authority was added.
  All original directional bacterial Rhea source hashes and locators remain intact.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
