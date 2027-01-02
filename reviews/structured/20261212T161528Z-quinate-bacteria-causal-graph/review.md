# Scientific self-review of Bacterial quinate degradation I

- Review: 20261212T161528Z-quinate-bacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T15:30:08Z
- Finished UTC: 2026-12-12T16:15:28Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

47 evidence-scoped edges preserve exact source identities, gene products, shared intermediates and preparation-specific evidence; generic carrier balance remains conditional.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base a97ab0a409b70158738cf700ae0423dea9a50514.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:QUINATEDEG-PWY | data/pathways/quinate-degradation-i.yaml | maintained | quinate degradation I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:QUINATEDEG-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:QUINATEDEG-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:QUINATEDEG-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:QUINATEDEG-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:QUINATEDEG-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:QUINATEDEG-PWY | ========== 8251 passed, 3 skipped, 12 warnings in 2454.43s (0:40:54) =========== |
| just lint | passed | True | MetaCyc:QUINATEDEG-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:QUINATEDEG-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:QUINATEDEG-PWY | All five original protein mapping objects and all unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch77/kgx | passed | True | MetaCyc:QUINATEDEG-PWY | All 47 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:QUINATEDEG-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:QUINATEDEG-PWY.

ADP1 quiA/quiB/quiC gene and protein identities are supported by reciprocal native and reviewed UniProt links. Legacy quiB coordinates imply 274 residues, the historical construct annotation has 290, and the current reviewed protein has 272; encoding identity does not resolve experimental initiation. IFO3244 pDQD is separate from unreviewed strain 621H GOX0437. All three original protein mapping objects are preserved.

### Balanced chemistry and material handoffs

graph: supported. Targets: MetaCyc:QUINATEDEG-PWY.

Three record activities and ten material roles retain exact source direction. Two dehydration equations have exact ionic balance; quinate oxidation has conditional matched-carrier Q/QH2 balance. Reversible Rhea 21099 uses substratesOrProducts and forward family member 21097 for the selected catabolic side. Two exact shared intermediates connect the route without asserting physical channeling.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: MetaCyc:QUINATEDEG-PWY.

The 1994 and 1995 ADP1 cloning/activity experiments support QuiA, QuiB and QuiC with host and construct limits. SA1/AC3 purified QDH kinetics are not assigned to ADP1. Original IFO3244 pDQD data support 191 kDa versus16 kDa as a proposed dodecamer, membrane association without topology measurements, and a disputed N-terminal residue. The partially purified cytoplasmic DHS-dehydratase was assayed through qualitative protocatechuate formation. Direct quiA Northern evidence is separated from quiB/quiC operon-level regulation.

### Source and graph coverage

completeness: supported. Targets: MetaCyc:QUINATEDEG-PWY.

All 37 baseline edges retain dispositions; two ordering edges become exact material connections. Three encoding edges, six PcaU/protocatechuate regulation edges and one PcaU taxon-context edge give 47. Whole records, baseline projections, source scientific content and all private draft changes were read; original evidence and mappings remain traceable.

### Remaining source and physiological limits

evidence: unknown. Targets: MetaCyc:QUINATEDEG-PWY.

Four original publication PDFs or authorized reprints were inspected with bounded page-image coverage. Publisher web text supplied the 1994/1995 ADP1 studies and 2005 transcription study; their original figure pixels were unavailable. The 2004 IFO3244 QDH study remains indexed-abstract only. Native quinone classes remain broader than Rhea analogues; two oxidations have conditional matched-carrier balance, not exact generic-class atom identities. The pDQD assembly is explicitly proposed from mass measurements, not a solved structure. Membrane orientation, complete IFO3244 sequence and the physiological carrier species remain unassigned.

### Native and generated agreement

representation: supported. Targets: MetaCyc:QUINATEDEG-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:QUINATEDEG-PWY; MetaCyc:Quinones; MetaCyc:Reduced-Quinones; MetaCyc:1.1.99.25-RXN; MetaCyc:QUINATE; MetaCyc:DEHYDROQUINATE; MetaCyc:3-DEHYDROQUINATE-DEHYDRATASE-RXN; RHEA:21099; MetaCyc:WATER; MetaCyc:3-DEHYDRO-SHIKIMATE; MetaCyc:DHSHIKIMATE-DEHYDRO-RXN; RHEA:24849; MetaCyc:3-4-DIHYDROXYBENZOATE; MetaCyc:ENZRXN-02; MetaCyc:ENZRXN-29; MetaCyc:ENZRXN-3; MetaCyc:ENZRXN-35; MetaCyc:ENZRXN-38; MetaCyc:ENZRXN-68; MetaCyc:MONOMER-0; MetaCyc:MONOMER-1; MetaCyc:MONOMER-28; MetaCyc:MONOMER-33; MetaCyc:MONOMER-37; MetaCyc:MONOMER-67; MetaCyc:MONOMER-15328; UniProtKB:Q59086; PMID:7592351; PMID:15598527; PMID:18540103; PMID:14586099; RHEA:21096; RHEA:24848; PMID:8002591; PMID:14586098; MetaCyc:G-27; MetaCyc:G-32; UniProtKB:Q59087; MetaCyc:G-36; UniProtKB:Q43922; PMID:15691962; PMID:9515921; UniProtKB:O83046; UniProtKB:Q5FTS6; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Three record activities and ten material roles retain exact source direction. Two dehydration equations have exact ionic balance; quinate oxidation has conditional matched-carrier Q/QH2 balance. Reversible Rhea 21099 uses substratesOrProducts and forward family member 21097 for the selected catabolic side. Two exact shared intermediates connect the route without asserting physical channeling. |
| identity | MetaCyc:QUINATEDEG-PWY; MetaCyc:Quinones; MetaCyc:Reduced-Quinones; MetaCyc:1.1.99.25-RXN; MetaCyc:QUINATE; MetaCyc:DEHYDROQUINATE; MetaCyc:3-DEHYDROQUINATE-DEHYDRATASE-RXN; RHEA:21099; MetaCyc:WATER; MetaCyc:3-DEHYDRO-SHIKIMATE; MetaCyc:DHSHIKIMATE-DEHYDRO-RXN; RHEA:24849; MetaCyc:3-4-DIHYDROXYBENZOATE; MetaCyc:ENZRXN-02; MetaCyc:ENZRXN-29; MetaCyc:ENZRXN-3; MetaCyc:ENZRXN-35; MetaCyc:ENZRXN-38; MetaCyc:ENZRXN-68; MetaCyc:MONOMER-0; MetaCyc:MONOMER-1; MetaCyc:MONOMER-28; MetaCyc:MONOMER-33; MetaCyc:MONOMER-37; MetaCyc:MONOMER-67; MetaCyc:MONOMER-15328; UniProtKB:Q59086; PMID:7592351; PMID:15598527; PMID:18540103; PMID:14586099; RHEA:21096; RHEA:24848; PMID:8002591; PMID:14586098; MetaCyc:G-27; MetaCyc:G-32; UniProtKB:Q59087; MetaCyc:G-36; UniProtKB:Q43922; PMID:15691962; PMID:9515921; UniProtKB:O83046; UniProtKB:Q5FTS6; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | ADP1 quiA/quiB/quiC gene and protein identities are supported by reciprocal native and reviewed UniProt links. Legacy quiB coordinates imply 274 residues, the historical construct annotation has 290, and the current reviewed protein has 272; encoding identity does not resolve experimental initiation. IFO3244 pDQD is separate from unreviewed strain 621H GOX0437. All three original protein mapping objects are preserved. |
| primary | MetaCyc:QUINATEDEG-PWY; MetaCyc:Quinones; MetaCyc:Reduced-Quinones; MetaCyc:1.1.99.25-RXN; MetaCyc:QUINATE; MetaCyc:DEHYDROQUINATE; MetaCyc:3-DEHYDROQUINATE-DEHYDRATASE-RXN; RHEA:21099; MetaCyc:WATER; MetaCyc:3-DEHYDRO-SHIKIMATE; MetaCyc:DHSHIKIMATE-DEHYDRO-RXN; RHEA:24849; MetaCyc:3-4-DIHYDROXYBENZOATE; MetaCyc:ENZRXN-02; MetaCyc:ENZRXN-29; MetaCyc:ENZRXN-3; MetaCyc:ENZRXN-35; MetaCyc:ENZRXN-38; MetaCyc:ENZRXN-68; MetaCyc:MONOMER-0; MetaCyc:MONOMER-1; MetaCyc:MONOMER-28; MetaCyc:MONOMER-33; MetaCyc:MONOMER-37; MetaCyc:MONOMER-67; MetaCyc:MONOMER-15328; UniProtKB:Q59086; PMID:7592351; PMID:15598527; PMID:18540103; PMID:14586099; RHEA:21096; RHEA:24848; PMID:8002591; PMID:14586098; MetaCyc:G-27; MetaCyc:G-32; UniProtKB:Q59087; MetaCyc:G-36; UniProtKB:Q43922; PMID:15691962; PMID:9515921; UniProtKB:O83046; UniProtKB:Q5FTS6; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The 1994 and 1995 ADP1 cloning/activity experiments support QuiA, QuiB and QuiC with host and construct limits. SA1/AC3 purified QDH kinetics are not assigned to ADP1. Original IFO3244 pDQD data support 191 kDa versus16 kDa as a proposed dodecamer, membrane association without topology measurements, and a disputed N-terminal residue. The partially purified cytoplasmic DHS-dehydratase was assayed through qualitative protocatechuate formation. Direct quiA Northern evidence is separated from quiB/quiC operon-level regulation. |
| boundaries | MetaCyc:QUINATEDEG-PWY; MetaCyc:Quinones; MetaCyc:Reduced-Quinones; MetaCyc:1.1.99.25-RXN; MetaCyc:QUINATE; MetaCyc:DEHYDROQUINATE; MetaCyc:3-DEHYDROQUINATE-DEHYDRATASE-RXN; RHEA:21099; MetaCyc:WATER; MetaCyc:3-DEHYDRO-SHIKIMATE; MetaCyc:DHSHIKIMATE-DEHYDRO-RXN; RHEA:24849; MetaCyc:3-4-DIHYDROXYBENZOATE; MetaCyc:ENZRXN-02; MetaCyc:ENZRXN-29; MetaCyc:ENZRXN-3; MetaCyc:ENZRXN-35; MetaCyc:ENZRXN-38; MetaCyc:ENZRXN-68; MetaCyc:MONOMER-0; MetaCyc:MONOMER-1; MetaCyc:MONOMER-28; MetaCyc:MONOMER-33; MetaCyc:MONOMER-37; MetaCyc:MONOMER-67; MetaCyc:MONOMER-15328; UniProtKB:Q59086; PMID:7592351; PMID:15598527; PMID:18540103; PMID:14586099; RHEA:21096; RHEA:24848; PMID:8002591; PMID:14586098; MetaCyc:G-27; MetaCyc:G-32; UniProtKB:Q59087; MetaCyc:G-36; UniProtKB:Q43922; PMID:15691962; PMID:9515921; UniProtKB:O83046; UniProtKB:Q5FTS6; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Four original publication PDFs or authorized reprints were inspected with bounded page-image coverage. Publisher web text supplied the 1994/1995 ADP1 studies and 2005 transcription study; their original figure pixels were unavailable. The 2004 IFO3244 QDH study remains indexed-abstract only. Native quinone classes remain broader than Rhea analogues; two oxidations have conditional matched-carrier balance, not exact generic-class atom identities. The pDQD assembly is explicitly proposed from mass measurements, not a solved structure. Membrane orientation, complete IFO3244 sequence and the physiological carrier species remain unassigned. |
| projection | data/pathways/quinate-degradation-i.yaml; pages/records/MetaCyc_QUINATEDEG-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 47 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/quinate-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Four original publication PDFs or authorized reprints were inspected with bounded page-image coverage. Publisher web text supplied the 1994/1995 ADP1 studies and 2005 transcription study; their original figure pixels were unavailable. The 2004 IFO3244 QDH study remains indexed-abstract only. Native quinone classes remain broader than Rhea analogues; two oxidations have conditional matched-carrier balance, not exact generic-class atom identities. The pDQD assembly is explicitly proposed from mass measurements, not a solved structure. Membrane orientation, complete IFO3244 sequence and the physiological carrier species remain unassigned.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Their 80 edges contain five record activities, seventeen material roles and three exact intermediate connections. Three dehydration activities have exact ionic balance; two oxidation activities have conditional matched-carrier balance. All 68 baseline edges and five original mapping objects retain provenance. Five encoding edges, six operon/probe-scoped regulation edges and one PcaU taxon-context edge are added. IFO3244 shikimate/acceptor evidence remains an explicit open gap.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T161528Z-quinate-bacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Bacterial quinate degradation I
started_at: '2026-12-12T15:30:08Z'
finished_at: '2026-12-12T16:15:28Z'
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
summary: 47 evidence-scoped edges preserve exact source identities, gene products,
  shared intermediates and preparation-specific evidence; generic carrier balance
  remains conditional.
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
  - path: data/pathways/quinate-degradation-i.yaml
    sha256: f91633d267b6862d461c3fa32a8f632697e814048ce3045f683eb6869d234e92
    role: target
  - path: research/causal_graphs/2026-12-10/quinate-bacteria-sources.json
    sha256: da26c9868a19b2ff1f260c468aac63a2edc1a214e7f76f1944462e5e0135fc14
    role: context
  - path: research/causal_graphs/2026-12-10/seventy-seventh-batch-authority-additions.json
    sha256: 3fca1302fee155ed771e76688f0377564b77dd623f9f3030f15a133b0839f1f3
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:QUINATEDEG-PWY
  path: data/pathways/quinate-degradation-i.yaml
  label: quinate degradation I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/quinate-degradation-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:QUINATEDEG-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:QUINATEDEG-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:QUINATEDEG-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:QUINATEDEG-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:QUINATEDEG-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:QUINATEDEG-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2454.43s (0:40:54) ===========
  target_ids:
  - MetaCyc:QUINATEDEG-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:QUINATEDEG-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:QUINATEDEG-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All five original protein mapping objects and all unrelated parsed export
    rows preserved.
  target_ids:
  - MetaCyc:QUINATEDEG-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch77/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch77/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 47 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:QUINATEDEG-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:QUINATEDEG-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:QUINATEDEG-PWY; MetaCyc:Quinones; MetaCyc:Reduced-Quinones; MetaCyc:1.1.99.25-RXN;
    MetaCyc:QUINATE; MetaCyc:DEHYDROQUINATE; MetaCyc:3-DEHYDROQUINATE-DEHYDRATASE-RXN;
    RHEA:21099; MetaCyc:WATER; MetaCyc:3-DEHYDRO-SHIKIMATE; MetaCyc:DHSHIKIMATE-DEHYDRO-RXN;
    RHEA:24849; MetaCyc:3-4-DIHYDROXYBENZOATE; MetaCyc:ENZRXN-02; MetaCyc:ENZRXN-29;
    MetaCyc:ENZRXN-3; MetaCyc:ENZRXN-35; MetaCyc:ENZRXN-38; MetaCyc:ENZRXN-68; MetaCyc:MONOMER-0;
    MetaCyc:MONOMER-1; MetaCyc:MONOMER-28; MetaCyc:MONOMER-33; MetaCyc:MONOMER-37;
    MetaCyc:MONOMER-67; MetaCyc:MONOMER-15328; UniProtKB:Q59086; PMID:7592351; PMID:15598527;
    PMID:18540103; PMID:14586099; RHEA:21096; RHEA:24848; PMID:8002591; PMID:14586098;
    MetaCyc:G-27; MetaCyc:G-32; UniProtKB:Q59087; MetaCyc:G-36; UniProtKB:Q43922;
    PMID:15691962; PMID:9515921; UniProtKB:O83046; UniProtKB:Q5FTS6
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Three record activities and ten material roles retain exact source direction.
    Two dehydration equations have exact ionic balance; quinate oxidation has conditional
    matched-carrier Q/QH2 balance. Reversible Rhea 21099 uses substratesOrProducts
    and forward family member 21097 for the selected catabolic side. Two exact shared
    intermediates connect the route without asserting physical channeling.
  accessed_at: '2026-12-12T16:15:28Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc:QUINATEDEG-PWY; MetaCyc:Quinones; MetaCyc:Reduced-Quinones; MetaCyc:1.1.99.25-RXN;
    MetaCyc:QUINATE; MetaCyc:DEHYDROQUINATE; MetaCyc:3-DEHYDROQUINATE-DEHYDRATASE-RXN;
    RHEA:21099; MetaCyc:WATER; MetaCyc:3-DEHYDRO-SHIKIMATE; MetaCyc:DHSHIKIMATE-DEHYDRO-RXN;
    RHEA:24849; MetaCyc:3-4-DIHYDROXYBENZOATE; MetaCyc:ENZRXN-02; MetaCyc:ENZRXN-29;
    MetaCyc:ENZRXN-3; MetaCyc:ENZRXN-35; MetaCyc:ENZRXN-38; MetaCyc:ENZRXN-68; MetaCyc:MONOMER-0;
    MetaCyc:MONOMER-1; MetaCyc:MONOMER-28; MetaCyc:MONOMER-33; MetaCyc:MONOMER-37;
    MetaCyc:MONOMER-67; MetaCyc:MONOMER-15328; UniProtKB:Q59086; PMID:7592351; PMID:15598527;
    PMID:18540103; PMID:14586099; RHEA:21096; RHEA:24848; PMID:8002591; PMID:14586098;
    MetaCyc:G-27; MetaCyc:G-32; UniProtKB:Q59087; MetaCyc:G-36; UniProtKB:Q43922;
    PMID:15691962; PMID:9515921; UniProtKB:O83046; UniProtKB:Q5FTS6
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: ADP1 quiA/quiB/quiC gene and protein identities are supported by reciprocal
    native and reviewed UniProt links. Legacy quiB coordinates imply 274 residues,
    the historical construct annotation has 290, and the current reviewed protein
    has 272; encoding identity does not resolve experimental initiation. IFO3244 pDQD
    is separate from unreviewed strain 621H GOX0437. All three original protein mapping
    objects are preserved.
  accessed_at: '2026-12-12T16:15:28Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: MetaCyc:QUINATEDEG-PWY; MetaCyc:Quinones; MetaCyc:Reduced-Quinones; MetaCyc:1.1.99.25-RXN;
    MetaCyc:QUINATE; MetaCyc:DEHYDROQUINATE; MetaCyc:3-DEHYDROQUINATE-DEHYDRATASE-RXN;
    RHEA:21099; MetaCyc:WATER; MetaCyc:3-DEHYDRO-SHIKIMATE; MetaCyc:DHSHIKIMATE-DEHYDRO-RXN;
    RHEA:24849; MetaCyc:3-4-DIHYDROXYBENZOATE; MetaCyc:ENZRXN-02; MetaCyc:ENZRXN-29;
    MetaCyc:ENZRXN-3; MetaCyc:ENZRXN-35; MetaCyc:ENZRXN-38; MetaCyc:ENZRXN-68; MetaCyc:MONOMER-0;
    MetaCyc:MONOMER-1; MetaCyc:MONOMER-28; MetaCyc:MONOMER-33; MetaCyc:MONOMER-37;
    MetaCyc:MONOMER-67; MetaCyc:MONOMER-15328; UniProtKB:Q59086; PMID:7592351; PMID:15598527;
    PMID:18540103; PMID:14586099; RHEA:21096; RHEA:24848; PMID:8002591; PMID:14586098;
    MetaCyc:G-27; MetaCyc:G-32; UniProtKB:Q59087; MetaCyc:G-36; UniProtKB:Q43922;
    PMID:15691962; PMID:9515921; UniProtKB:O83046; UniProtKB:Q5FTS6
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: The 1994 and 1995 ADP1 cloning/activity experiments support QuiA, QuiB
    and QuiC with host and construct limits. SA1/AC3 purified QDH kinetics are not
    assigned to ADP1. Original IFO3244 pDQD data support 191 kDa versus16 kDa as a
    proposed dodecamer, membrane association without topology measurements, and a
    disputed N-terminal residue. The partially purified cytoplasmic DHS-dehydratase
    was assayed through qualitative protocatechuate formation. Direct quiA Northern
    evidence is separated from quiB/quiC operon-level regulation.
  accessed_at: '2026-12-12T16:15:28Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: MetaCyc:QUINATEDEG-PWY; MetaCyc:Quinones; MetaCyc:Reduced-Quinones; MetaCyc:1.1.99.25-RXN;
    MetaCyc:QUINATE; MetaCyc:DEHYDROQUINATE; MetaCyc:3-DEHYDROQUINATE-DEHYDRATASE-RXN;
    RHEA:21099; MetaCyc:WATER; MetaCyc:3-DEHYDRO-SHIKIMATE; MetaCyc:DHSHIKIMATE-DEHYDRO-RXN;
    RHEA:24849; MetaCyc:3-4-DIHYDROXYBENZOATE; MetaCyc:ENZRXN-02; MetaCyc:ENZRXN-29;
    MetaCyc:ENZRXN-3; MetaCyc:ENZRXN-35; MetaCyc:ENZRXN-38; MetaCyc:ENZRXN-68; MetaCyc:MONOMER-0;
    MetaCyc:MONOMER-1; MetaCyc:MONOMER-28; MetaCyc:MONOMER-33; MetaCyc:MONOMER-37;
    MetaCyc:MONOMER-67; MetaCyc:MONOMER-15328; UniProtKB:Q59086; PMID:7592351; PMID:15598527;
    PMID:18540103; PMID:14586099; RHEA:21096; RHEA:24848; PMID:8002591; PMID:14586098;
    MetaCyc:G-27; MetaCyc:G-32; UniProtKB:Q59087; MetaCyc:G-36; UniProtKB:Q43922;
    PMID:15691962; PMID:9515921; UniProtKB:O83046; UniProtKB:Q5FTS6
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Four original publication PDFs or authorized reprints were inspected with
    bounded page-image coverage. Publisher web text supplied the 1994/1995 ADP1 studies
    and 2005 transcription study; their original figure pixels were unavailable. The
    2004 IFO3244 QDH study remains indexed-abstract only. Native quinone classes remain
    broader than Rhea analogues; two oxidations have conditional matched-carrier balance,
    not exact generic-class atom identities. The pDQD assembly is explicitly proposed
    from mass measurements, not a solved structure. Membrane orientation, complete
    IFO3244 sequence and the physiological carrier species remain unassigned.
  accessed_at: '2026-12-12T16:15:28Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/quinate-degradation-i.yaml; pages/records/MetaCyc_QUINATEDEG-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T16:15:28Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 47 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/quinate-bacteria-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T16:15:28Z'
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
  summary: ADP1 quiA/quiB/quiC gene and protein identities are supported by reciprocal
    native and reviewed UniProt links. Legacy quiB coordinates imply 274 residues,
    the historical construct annotation has 290, and the current reviewed protein
    has 272; encoding identity does not resolve experimental initiation. IFO3244 pDQD
    is separate from unreviewed strain 621H GOX0437. All three original protein mapping
    objects are preserved.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:QUINATEDEG-PWY
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Three record activities and ten material roles retain exact source direction.
    Two dehydration equations have exact ionic balance; quinate oxidation has conditional
    matched-carrier Q/QH2 balance. Reversible Rhea 21099 uses substratesOrProducts
    and forward family member 21097 for the selected catabolic side. Two exact shared
    intermediates connect the route without asserting physical channeling.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:QUINATEDEG-PWY
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: The 1994 and 1995 ADP1 cloning/activity experiments support QuiA, QuiB
    and QuiC with host and construct limits. SA1/AC3 purified QDH kinetics are not
    assigned to ADP1. Original IFO3244 pDQD data support 191 kDa versus16 kDa as a
    proposed dodecamer, membrane association without topology measurements, and a
    disputed N-terminal residue. The partially purified cytoplasmic DHS-dehydratase
    was assayed through qualitative protocatechuate formation. Direct quiA Northern
    evidence is separated from quiB/quiC operon-level regulation.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:QUINATEDEG-PWY
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All 37 baseline edges retain dispositions; two ordering edges become exact
    material connections. Three encoding edges, six PcaU/protocatechuate regulation
    edges and one PcaU taxon-context edge give 47. Whole records, baseline projections,
    source scientific content and all private draft changes were read; original evidence
    and mappings remain traceable.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: ADP1 quiA/quiB/quiC gene and protein identities are supported by reciprocal
      native and reviewed UniProt links. Legacy quiB coordinates imply 274 residues,
      the historical construct annotation has 290, and the current reviewed protein
      has 272; encoding identity does not resolve experimental initiation. IFO3244
      pDQD is separate from unreviewed strain 621H GOX0437. All three original protein
      mapping objects are preserved.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Three record activities and ten material roles retain exact source direction.
      Two dehydration equations have exact ionic balance; quinate oxidation has conditional
      matched-carrier Q/QH2 balance. Reversible Rhea 21099 uses substratesOrProducts
      and forward family member 21097 for the selected catabolic side. Two exact shared
      intermediates connect the route without asserting physical channeling.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 37 baseline edges retain dispositions; two ordering edges become exact
      material connections. Three encoding edges, six PcaU/protocatechuate regulation
      edges and one PcaU taxon-context edge give 47. Whole records, baseline projections,
      source scientific content and all private draft changes were read; original
      evidence and mappings remain traceable.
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
  - MetaCyc:QUINATEDEG-PWY
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: Four original publication PDFs or authorized reprints were inspected with
    bounded page-image coverage. Publisher web text supplied the 1994/1995 ADP1 studies
    and 2005 transcription study; their original figure pixels were unavailable. The
    2004 IFO3244 QDH study remains indexed-abstract only. Native quinone classes remain
    broader than Rhea analogues; two oxidations have conditional matched-carrier balance,
    not exact generic-class atom identities. The pDQD assembly is explicitly proposed
    from mass measurements, not a solved structure. Membrane orientation, complete
    IFO3244 sequence and the physiological carrier species remain unassigned.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:QUINATEDEG-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:QUINATEDEG-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Four original publication PDFs or authorized reprints were inspected with bounded
  page-image coverage. Publisher web text supplied the 1994/1995 ADP1 studies and
  2005 transcription study; their original figure pixels were unavailable. The 2004
  IFO3244 QDH study remains indexed-abstract only. Native quinone classes remain broader
  than Rhea analogues; two oxidations have conditional matched-carrier balance, not
  exact generic-class atom identities. The pDQD assembly is explicitly proposed from
  mass measurements, not a solved structure. Membrane orientation, complete IFO3244
  sequence and the physiological carrier species remain unassigned.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Their 80 edges contain five
  record activities, seventeen material roles and three exact intermediate connections.
  Three dehydration activities have exact ionic balance; two oxidation activities
  have conditional matched-carrier balance. All 68 baseline edges and five original
  mapping objects retain provenance. Five encoding edges, six operon/probe-scoped
  regulation edges and one PcaU taxon-context edge are added. IFO3244 shikimate/acceptor
  evidence remains an explicit open gap.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
