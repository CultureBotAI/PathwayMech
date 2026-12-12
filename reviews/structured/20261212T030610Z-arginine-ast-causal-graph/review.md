# Scientific self-review of Pseudomonas arginine succinyltransferase pathway

- Review: 20261212T030610Z-arginine-ast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T02:14:52Z
- Finished UTC: 2026-12-12T03:06:10Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

56 evidence-scoped edges retain exact source chemistry and qualify catalysis, inhibition and assembly by experimental preparation; source-access and physiological limits remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 62ebe82d5944b1aafdb6098687657caaba3593be.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:AST-PWY | data/pathways/l-arginine-degradation-ii-ast-pathway.yaml | maintained | L-arginine degradation II (AST pathway) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:AST-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:AST-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:AST-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:AST-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:AST-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:AST-PWY | ========== 8251 passed, 3 skipped, 12 warnings in 2897.29s (0:48:17) =========== |
| just lint | passed | True | MetaCyc:AST-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:AST-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:AST-PWY | Three original mapping pairs retained with refreshed native locators. All unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch52/kgx | passed | True | MetaCyc:AST-PWY | All 56 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:AST-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:AST-PWY.

AruF/P80357 and AruG/P80358 form the native alpha2-beta2 assembly. Two published N-terminal peptides match the reference sequences despite reversed apparent band-mass assignments in the database. AruC has a native dimer assignment and historical mass support; complete historical protein sequences remain unresolved. Exact native HTML titles establish the two assembly names independently of their XML component facts.

### Balanced chemistry and material handoffs

graph: supported. Targets: MetaCyc:AST-PWY.

Five native directed equations and 25 material roles independently balance against Rhea 142 and ChEBI 255. Four exact intermediate handoffs and five pathway memberships preserve the AST route. Dihydrolase uses two waters/two protons and produces two ammoniums; aldehyde oxidation produces two protons. Net equations do not establish elementary chemistry or measured protonation.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: MetaCyc:AST-PWY.

Complete original 1975, 1986 and 1994 papers were read, including their tables and figures. Purification, PLP-dependent reactivation, metabolite identification and crude-extract or purified-ACOAT assays have distinct scope. Six succinyltransferase inhibitors are supported by the arginine-reaction Table 3 conditions; D-arginine has an opposite effect on ornithine activity, which is not transferred to this route. The 1997 abstract supports gene assignments and separate aruE transcription.

### Source and graph coverage

completeness: supported. Targets: MetaCyc:AST-PWY.

All 43 baseline edges have explicit dispositions, yielding 56 scoped edges. The isolated beta-subunit activity is merged into assembly catalysis with its two-copy membership retained. Four precedence edges become material handoffs; five memberships, three assembly relations and six preparation-scoped inhibitor edges are added. All three original exact native protein mappings are retained with current locators. Unsupported assay taxonomy and repeated long quotations are removed.

### Remaining source and physiological limits

evidence: unknown. Targets: MetaCyc:AST-PWY.

The full 1997 Methods remain unavailable. Genetic assignment is distinct from purified-enzyme sufficiency; current reference sequences are not assumed identical to historical preparations. AruC localization and AruE zinc annotations retain inference limits. Physiological polyamine feedback, exact assay microspecies, invariant oligomer occupancy and elementary mechanism are unmeasured. Aru mutants can still use arginine nitrogen; succinylcitrulline did not serve as a dihydrolase substrate, and its intermediate/byproduct role remains proposed.

### Native and generated agreement

representation: supported. Targets: MetaCyc:AST-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:AST-PWY; RHEA:15185; RHEA:15186; RHEA:19533; RHEA:19534; RHEA:16953; RHEA:16954; RHEA:10812; RHEA:10813; RHEA:15169; RHEA:15170; PMID:16593724; PMID:9393691; UniProtKB:O30508; UniProtKB:O50174; UniProtKB:O50175; UniProtKB:O50177; UniProtKB:P80357; UniProtKB:P80358; MetaCyc:ARGININE-N-SUCCINYLTRANSFERASE-RXN; MetaCyc:SUCCARGDIHYDRO-RXN; MetaCyc:SUCCORNTRANSAM-RXN; MetaCyc:SUCCGLUALDDEHYD-RXN; MetaCyc:SUCCGLUDESUCC-RXN; PMID:7523119; PMID:238949; MetaCyc:CPLX-6861; MetaCyc:MONOMER-11524; MetaCyc:MONOMER-11525; MetaCyc:ENZRXN-11846; MetaCyc:CPLX-6881; MetaCyc:MONOMER-11526; MetaCyc:ENZRXN-11848; CHEBI:32689; MetaCyc:CPD-220; MetaCyc:REG-8642; CHEBI:57668; MetaCyc:CPD-217; MetaCyc:REG-8646; CHEBI:58384; MetaCyc:CADAVERINE; MetaCyc:REG-8643; CHEBI:326268; MetaCyc:PUTRESCINE; MetaCyc:REG-8644; CHEBI:58145; MetaCyc:AGMATHINE; MetaCyc:REG-8645; CHEBI:57834; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Five native directed equations and 25 material roles independently balance against Rhea 142 and ChEBI 255. Four exact intermediate handoffs and five pathway memberships preserve the AST route. Dihydrolase uses two waters/two protons and produces two ammoniums; aldehyde oxidation produces two protons. Net equations do not establish elementary chemistry or measured protonation. |
| identity | MetaCyc:AST-PWY; RHEA:15185; RHEA:15186; RHEA:19533; RHEA:19534; RHEA:16953; RHEA:16954; RHEA:10812; RHEA:10813; RHEA:15169; RHEA:15170; PMID:16593724; PMID:9393691; UniProtKB:O30508; UniProtKB:O50174; UniProtKB:O50175; UniProtKB:O50177; UniProtKB:P80357; UniProtKB:P80358; MetaCyc:ARGININE-N-SUCCINYLTRANSFERASE-RXN; MetaCyc:SUCCARGDIHYDRO-RXN; MetaCyc:SUCCORNTRANSAM-RXN; MetaCyc:SUCCGLUALDDEHYD-RXN; MetaCyc:SUCCGLUDESUCC-RXN; PMID:7523119; PMID:238949; MetaCyc:CPLX-6861; MetaCyc:MONOMER-11524; MetaCyc:MONOMER-11525; MetaCyc:ENZRXN-11846; MetaCyc:CPLX-6881; MetaCyc:MONOMER-11526; MetaCyc:ENZRXN-11848; CHEBI:32689; MetaCyc:CPD-220; MetaCyc:REG-8642; CHEBI:57668; MetaCyc:CPD-217; MetaCyc:REG-8646; CHEBI:58384; MetaCyc:CADAVERINE; MetaCyc:REG-8643; CHEBI:326268; MetaCyc:PUTRESCINE; MetaCyc:REG-8644; CHEBI:58145; MetaCyc:AGMATHINE; MetaCyc:REG-8645; CHEBI:57834; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | AruF/P80357 and AruG/P80358 form the native alpha2-beta2 assembly. Two published N-terminal peptides match the reference sequences despite reversed apparent band-mass assignments in the database. AruC has a native dimer assignment and historical mass support; complete historical protein sequences remain unresolved. Exact native HTML titles establish the two assembly names independently of their XML component facts. |
| primary | MetaCyc:AST-PWY; RHEA:15185; RHEA:15186; RHEA:19533; RHEA:19534; RHEA:16953; RHEA:16954; RHEA:10812; RHEA:10813; RHEA:15169; RHEA:15170; PMID:16593724; PMID:9393691; UniProtKB:O30508; UniProtKB:O50174; UniProtKB:O50175; UniProtKB:O50177; UniProtKB:P80357; UniProtKB:P80358; MetaCyc:ARGININE-N-SUCCINYLTRANSFERASE-RXN; MetaCyc:SUCCARGDIHYDRO-RXN; MetaCyc:SUCCORNTRANSAM-RXN; MetaCyc:SUCCGLUALDDEHYD-RXN; MetaCyc:SUCCGLUDESUCC-RXN; PMID:7523119; PMID:238949; MetaCyc:CPLX-6861; MetaCyc:MONOMER-11524; MetaCyc:MONOMER-11525; MetaCyc:ENZRXN-11846; MetaCyc:CPLX-6881; MetaCyc:MONOMER-11526; MetaCyc:ENZRXN-11848; CHEBI:32689; MetaCyc:CPD-220; MetaCyc:REG-8642; CHEBI:57668; MetaCyc:CPD-217; MetaCyc:REG-8646; CHEBI:58384; MetaCyc:CADAVERINE; MetaCyc:REG-8643; CHEBI:326268; MetaCyc:PUTRESCINE; MetaCyc:REG-8644; CHEBI:58145; MetaCyc:AGMATHINE; MetaCyc:REG-8645; CHEBI:57834; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Complete original 1975, 1986 and 1994 papers were read, including their tables and figures. Purification, PLP-dependent reactivation, metabolite identification and crude-extract or purified-ACOAT assays have distinct scope. Six succinyltransferase inhibitors are supported by the arginine-reaction Table 3 conditions; D-arginine has an opposite effect on ornithine activity, which is not transferred to this route. The 1997 abstract supports gene assignments and separate aruE transcription. |
| boundaries | MetaCyc:AST-PWY; RHEA:15185; RHEA:15186; RHEA:19533; RHEA:19534; RHEA:16953; RHEA:16954; RHEA:10812; RHEA:10813; RHEA:15169; RHEA:15170; PMID:16593724; PMID:9393691; UniProtKB:O30508; UniProtKB:O50174; UniProtKB:O50175; UniProtKB:O50177; UniProtKB:P80357; UniProtKB:P80358; MetaCyc:ARGININE-N-SUCCINYLTRANSFERASE-RXN; MetaCyc:SUCCARGDIHYDRO-RXN; MetaCyc:SUCCORNTRANSAM-RXN; MetaCyc:SUCCGLUALDDEHYD-RXN; MetaCyc:SUCCGLUDESUCC-RXN; PMID:7523119; PMID:238949; MetaCyc:CPLX-6861; MetaCyc:MONOMER-11524; MetaCyc:MONOMER-11525; MetaCyc:ENZRXN-11846; MetaCyc:CPLX-6881; MetaCyc:MONOMER-11526; MetaCyc:ENZRXN-11848; CHEBI:32689; MetaCyc:CPD-220; MetaCyc:REG-8642; CHEBI:57668; MetaCyc:CPD-217; MetaCyc:REG-8646; CHEBI:58384; MetaCyc:CADAVERINE; MetaCyc:REG-8643; CHEBI:326268; MetaCyc:PUTRESCINE; MetaCyc:REG-8644; CHEBI:58145; MetaCyc:AGMATHINE; MetaCyc:REG-8645; CHEBI:57834; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The full 1997 Methods remain unavailable. Genetic assignment is distinct from purified-enzyme sufficiency; current reference sequences are not assumed identical to historical preparations. AruC localization and AruE zinc annotations retain inference limits. Physiological polyamine feedback, exact assay microspecies, invariant oligomer occupancy and elementary mechanism are unmeasured. Aru mutants can still use arginine nitrogen; succinylcitrulline did not serve as a dihydrolase substrate, and its intermediate/byproduct role remains proposed. |
| projection | data/pathways/l-arginine-degradation-ii-ast-pathway.yaml; pages/records/MetaCyc_AST-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 56 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/arginine-ast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The full 1997 Methods remain unavailable. Genetic assignment is distinct from purified-enzyme sufficiency; current reference sequences are not assumed identical to historical preparations. AruC localization and AruE zinc annotations retain inference limits. Physiological polyamine feedback, exact assay microspecies, invariant oligomer occupancy and elementary mechanism are unmeasured. Aru mutants can still use arginine nitrogen; succinylcitrulline did not serve as a dihydrolase substrate, and its intermediate/byproduct role remains proposed.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. All 81 baseline edges have explicit dispositions, producing 94 scoped edges. Nine native equations and 48 material roles independently balance; seven handoffs, five assembly coefficients and six arginine-specific inhibitor measurements are supported. Full primary purification, PLP reactivation and PuuD complementation evidence retain exact preparation boundaries. Native PathBank structure discrepancies and the alternative PuuC coenzyme remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T030610Z-arginine-ast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Pseudomonas arginine succinyltransferase pathway
started_at: '2026-12-12T02:14:52Z'
finished_at: '2026-12-12T03:06:10Z'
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
summary: 56 evidence-scoped edges retain exact source chemistry and qualify catalysis,
  inhibition and assembly by experimental preparation; source-access and physiological
  limits remain explicit.
source:
  git_revision: 62ebe82d5944b1aafdb6098687657caaba3593be
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: f26c2f7bc2e258a64b2b6f84c5b4993e941ce029853649de7bb52298ba9966c6
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 660ae82fc62445fb6cca93a861913b13f03294617146da36b6ed7c41bc718182
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: c39a98e5e9f758db217c64b34ba6ba25f21366616f3e3c352f1142be0ab72967
    role: context
  - path: data/pathways/l-arginine-degradation-ii-ast-pathway.yaml
    sha256: d5fad40bd970b7303d41627e54bac5a617a5452955f205f9b998562beff38952
    role: target
  - path: research/causal_graphs/2026-12-10/arginine-ast-sources.json
    sha256: a23d7d68c0bc1fa02f93aada9e87e840d776a9ae9d97f6e450152ca7e0a0136c
    role: context
  - path: research/causal_graphs/2026-12-10/fifty-second-batch-authority-additions.json
    sha256: c53cf7e9a759156eceb58d5cd8681961d62261bca86a39695197c3ba8180b5f7
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:AST-PWY
  path: data/pathways/l-arginine-degradation-ii-ast-pathway.yaml
  label: L-arginine degradation II (AST pathway)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-arginine-degradation-ii-ast-pathway.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:AST-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:AST-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:AST-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:AST-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:AST-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:AST-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2897.29s (0:48:17) ===========
  target_ids:
  - MetaCyc:AST-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:AST-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:AST-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Three original mapping pairs retained with refreshed native locators. All
    unrelated parsed export rows preserved.
  target_ids:
  - MetaCyc:AST-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch52/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch52/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 56 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:AST-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:AST-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:AST-PWY; RHEA:15185; RHEA:15186; RHEA:19533; RHEA:19534; RHEA:16953;
    RHEA:16954; RHEA:10812; RHEA:10813; RHEA:15169; RHEA:15170; PMID:16593724; PMID:9393691;
    UniProtKB:O30508; UniProtKB:O50174; UniProtKB:O50175; UniProtKB:O50177; UniProtKB:P80357;
    UniProtKB:P80358; MetaCyc:ARGININE-N-SUCCINYLTRANSFERASE-RXN; MetaCyc:SUCCARGDIHYDRO-RXN;
    MetaCyc:SUCCORNTRANSAM-RXN; MetaCyc:SUCCGLUALDDEHYD-RXN; MetaCyc:SUCCGLUDESUCC-RXN;
    PMID:7523119; PMID:238949; MetaCyc:CPLX-6861; MetaCyc:MONOMER-11524; MetaCyc:MONOMER-11525;
    MetaCyc:ENZRXN-11846; MetaCyc:CPLX-6881; MetaCyc:MONOMER-11526; MetaCyc:ENZRXN-11848;
    CHEBI:32689; MetaCyc:CPD-220; MetaCyc:REG-8642; CHEBI:57668; MetaCyc:CPD-217;
    MetaCyc:REG-8646; CHEBI:58384; MetaCyc:CADAVERINE; MetaCyc:REG-8643; CHEBI:326268;
    MetaCyc:PUTRESCINE; MetaCyc:REG-8644; CHEBI:58145; MetaCyc:AGMATHINE; MetaCyc:REG-8645;
    CHEBI:57834
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Five native directed equations and 25 material roles independently balance
    against Rhea 142 and ChEBI 255. Four exact intermediate handoffs and five pathway
    memberships preserve the AST route. Dihydrolase uses two waters/two protons and
    produces two ammoniums; aldehyde oxidation produces two protons. Net equations
    do not establish elementary chemistry or measured protonation.
  accessed_at: '2026-12-12T03:06:10Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc:AST-PWY; RHEA:15185; RHEA:15186; RHEA:19533; RHEA:19534; RHEA:16953;
    RHEA:16954; RHEA:10812; RHEA:10813; RHEA:15169; RHEA:15170; PMID:16593724; PMID:9393691;
    UniProtKB:O30508; UniProtKB:O50174; UniProtKB:O50175; UniProtKB:O50177; UniProtKB:P80357;
    UniProtKB:P80358; MetaCyc:ARGININE-N-SUCCINYLTRANSFERASE-RXN; MetaCyc:SUCCARGDIHYDRO-RXN;
    MetaCyc:SUCCORNTRANSAM-RXN; MetaCyc:SUCCGLUALDDEHYD-RXN; MetaCyc:SUCCGLUDESUCC-RXN;
    PMID:7523119; PMID:238949; MetaCyc:CPLX-6861; MetaCyc:MONOMER-11524; MetaCyc:MONOMER-11525;
    MetaCyc:ENZRXN-11846; MetaCyc:CPLX-6881; MetaCyc:MONOMER-11526; MetaCyc:ENZRXN-11848;
    CHEBI:32689; MetaCyc:CPD-220; MetaCyc:REG-8642; CHEBI:57668; MetaCyc:CPD-217;
    MetaCyc:REG-8646; CHEBI:58384; MetaCyc:CADAVERINE; MetaCyc:REG-8643; CHEBI:326268;
    MetaCyc:PUTRESCINE; MetaCyc:REG-8644; CHEBI:58145; MetaCyc:AGMATHINE; MetaCyc:REG-8645;
    CHEBI:57834
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: AruF/P80357 and AruG/P80358 form the native alpha2-beta2 assembly. Two
    published N-terminal peptides match the reference sequences despite reversed apparent
    band-mass assignments in the database. AruC has a native dimer assignment and
    historical mass support; complete historical protein sequences remain unresolved.
    Exact native HTML titles establish the two assembly names independently of their
    XML component facts.
  accessed_at: '2026-12-12T03:06:10Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: MetaCyc:AST-PWY; RHEA:15185; RHEA:15186; RHEA:19533; RHEA:19534; RHEA:16953;
    RHEA:16954; RHEA:10812; RHEA:10813; RHEA:15169; RHEA:15170; PMID:16593724; PMID:9393691;
    UniProtKB:O30508; UniProtKB:O50174; UniProtKB:O50175; UniProtKB:O50177; UniProtKB:P80357;
    UniProtKB:P80358; MetaCyc:ARGININE-N-SUCCINYLTRANSFERASE-RXN; MetaCyc:SUCCARGDIHYDRO-RXN;
    MetaCyc:SUCCORNTRANSAM-RXN; MetaCyc:SUCCGLUALDDEHYD-RXN; MetaCyc:SUCCGLUDESUCC-RXN;
    PMID:7523119; PMID:238949; MetaCyc:CPLX-6861; MetaCyc:MONOMER-11524; MetaCyc:MONOMER-11525;
    MetaCyc:ENZRXN-11846; MetaCyc:CPLX-6881; MetaCyc:MONOMER-11526; MetaCyc:ENZRXN-11848;
    CHEBI:32689; MetaCyc:CPD-220; MetaCyc:REG-8642; CHEBI:57668; MetaCyc:CPD-217;
    MetaCyc:REG-8646; CHEBI:58384; MetaCyc:CADAVERINE; MetaCyc:REG-8643; CHEBI:326268;
    MetaCyc:PUTRESCINE; MetaCyc:REG-8644; CHEBI:58145; MetaCyc:AGMATHINE; MetaCyc:REG-8645;
    CHEBI:57834
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Complete original 1975, 1986 and 1994 papers were read, including their
    tables and figures. Purification, PLP-dependent reactivation, metabolite identification
    and crude-extract or purified-ACOAT assays have distinct scope. Six succinyltransferase
    inhibitors are supported by the arginine-reaction Table 3 conditions; D-arginine
    has an opposite effect on ornithine activity, which is not transferred to this
    route. The 1997 abstract supports gene assignments and separate aruE transcription.
  accessed_at: '2026-12-12T03:06:10Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: MetaCyc:AST-PWY; RHEA:15185; RHEA:15186; RHEA:19533; RHEA:19534; RHEA:16953;
    RHEA:16954; RHEA:10812; RHEA:10813; RHEA:15169; RHEA:15170; PMID:16593724; PMID:9393691;
    UniProtKB:O30508; UniProtKB:O50174; UniProtKB:O50175; UniProtKB:O50177; UniProtKB:P80357;
    UniProtKB:P80358; MetaCyc:ARGININE-N-SUCCINYLTRANSFERASE-RXN; MetaCyc:SUCCARGDIHYDRO-RXN;
    MetaCyc:SUCCORNTRANSAM-RXN; MetaCyc:SUCCGLUALDDEHYD-RXN; MetaCyc:SUCCGLUDESUCC-RXN;
    PMID:7523119; PMID:238949; MetaCyc:CPLX-6861; MetaCyc:MONOMER-11524; MetaCyc:MONOMER-11525;
    MetaCyc:ENZRXN-11846; MetaCyc:CPLX-6881; MetaCyc:MONOMER-11526; MetaCyc:ENZRXN-11848;
    CHEBI:32689; MetaCyc:CPD-220; MetaCyc:REG-8642; CHEBI:57668; MetaCyc:CPD-217;
    MetaCyc:REG-8646; CHEBI:58384; MetaCyc:CADAVERINE; MetaCyc:REG-8643; CHEBI:326268;
    MetaCyc:PUTRESCINE; MetaCyc:REG-8644; CHEBI:58145; MetaCyc:AGMATHINE; MetaCyc:REG-8645;
    CHEBI:57834
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: The full 1997 Methods remain unavailable. Genetic assignment is distinct
    from purified-enzyme sufficiency; current reference sequences are not assumed
    identical to historical preparations. AruC localization and AruE zinc annotations
    retain inference limits. Physiological polyamine feedback, exact assay microspecies,
    invariant oligomer occupancy and elementary mechanism are unmeasured. Aru mutants
    can still use arginine nitrogen; succinylcitrulline did not serve as a dihydrolase
    substrate, and its intermediate/byproduct role remains proposed.
  accessed_at: '2026-12-12T03:06:10Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/l-arginine-degradation-ii-ast-pathway.yaml; pages/records/MetaCyc_AST-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T03:06:10Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 56 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/arginine-ast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T03:06:10Z'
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
  summary: AruF/P80357 and AruG/P80358 form the native alpha2-beta2 assembly. Two
    published N-terminal peptides match the reference sequences despite reversed apparent
    band-mass assignments in the database. AruC has a native dimer assignment and
    historical mass support; complete historical protein sequences remain unresolved.
    Exact native HTML titles establish the two assembly names independently of their
    XML component facts.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:AST-PWY
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Five native directed equations and 25 material roles independently balance
    against Rhea 142 and ChEBI 255. Four exact intermediate handoffs and five pathway
    memberships preserve the AST route. Dihydrolase uses two waters/two protons and
    produces two ammoniums; aldehyde oxidation produces two protons. Net equations
    do not establish elementary chemistry or measured protonation.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:AST-PWY
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: Complete original 1975, 1986 and 1994 papers were read, including their
    tables and figures. Purification, PLP-dependent reactivation, metabolite identification
    and crude-extract or purified-ACOAT assays have distinct scope. Six succinyltransferase
    inhibitors are supported by the arginine-reaction Table 3 conditions; D-arginine
    has an opposite effect on ornithine activity, which is not transferred to this
    route. The 1997 abstract supports gene assignments and separate aruE transcription.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:AST-PWY
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All 43 baseline edges have explicit dispositions, yielding 56 scoped edges.
    The isolated beta-subunit activity is merged into assembly catalysis with its
    two-copy membership retained. Four precedence edges become material handoffs;
    five memberships, three assembly relations and six preparation-scoped inhibitor
    edges are added. All three original exact native protein mappings are retained
    with current locators. Unsupported assay taxonomy and repeated long quotations
    are removed.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: AruF/P80357 and AruG/P80358 form the native alpha2-beta2 assembly. Two
      published N-terminal peptides match the reference sequences despite reversed
      apparent band-mass assignments in the database. AruC has a native dimer assignment
      and historical mass support; complete historical protein sequences remain unresolved.
      Exact native HTML titles establish the two assembly names independently of their
      XML component facts.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Five native directed equations and 25 material roles independently balance
      against Rhea 142 and ChEBI 255. Four exact intermediate handoffs and five pathway
      memberships preserve the AST route. Dihydrolase uses two waters/two protons
      and produces two ammoniums; aldehyde oxidation produces two protons. Net equations
      do not establish elementary chemistry or measured protonation.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 43 baseline edges have explicit dispositions, yielding 56 scoped edges.
      The isolated beta-subunit activity is merged into assembly catalysis with its
      two-copy membership retained. Four precedence edges become material handoffs;
      five memberships, three assembly relations and six preparation-scoped inhibitor
      edges are added. All three original exact native protein mappings are retained
      with current locators. Unsupported assay taxonomy and repeated long quotations
      are removed.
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
  - MetaCyc:AST-PWY
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: The full 1997 Methods remain unavailable. Genetic assignment is distinct
    from purified-enzyme sufficiency; current reference sequences are not assumed
    identical to historical preparations. AruC localization and AruE zinc annotations
    retain inference limits. Physiological polyamine feedback, exact assay microspecies,
    invariant oligomer occupancy and elementary mechanism are unmeasured. Aru mutants
    can still use arginine nitrogen; succinylcitrulline did not serve as a dihydrolase
    substrate, and its intermediate/byproduct role remains proposed.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:AST-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:AST-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The full 1997 Methods remain unavailable. Genetic assignment is distinct from purified-enzyme
  sufficiency; current reference sequences are not assumed identical to historical
  preparations. AruC localization and AruE zinc annotations retain inference limits.
  Physiological polyamine feedback, exact assay microspecies, invariant oligomer occupancy
  and elementary mechanism are unmeasured. Aru mutants can still use arginine nitrogen;
  succinylcitrulline did not serve as a dihydrolase substrate, and its intermediate/byproduct
  role remains proposed.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. All 81 baseline
  edges have explicit dispositions, producing 94 scoped edges. Nine native equations
  and 48 material roles independently balance; seven handoffs, five assembly coefficients
  and six arginine-specific inhibitor measurements are supported. Full primary purification,
  PLP reactivation and PuuD complementation evidence retain exact preparation boundaries.
  Native PathBank structure discrepancies and the alternative PuuC coenzyme remain
  explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
