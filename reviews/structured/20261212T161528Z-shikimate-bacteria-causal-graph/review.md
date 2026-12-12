# Scientific self-review of Bacterial shikimate degradation I

- Review: 20261212T161528Z-shikimate-bacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T15:30:12Z
- Finished UTC: 2026-12-12T16:15:28Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

33 evidence-scoped edges preserve exact source identities, gene products, shared intermediates and preparation-specific evidence; generic carrier balance remains conditional.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base a97ab0a409b70158738cf700ae0423dea9a50514.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:SHIKIMATEDEG-PWY | data/pathways/shikimate-degradation-i.yaml | maintained | shikimate degradation I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:SHIKIMATEDEG-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:SHIKIMATEDEG-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:SHIKIMATEDEG-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:SHIKIMATEDEG-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:SHIKIMATEDEG-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:SHIKIMATEDEG-PWY | ========== 8251 passed, 3 skipped, 12 warnings in 2454.43s (0:40:54) =========== |
| just lint | passed | True | MetaCyc:SHIKIMATEDEG-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:SHIKIMATEDEG-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:SHIKIMATEDEG-PWY | All five original protein mapping objects and all unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch77/kgx | passed | True | MetaCyc:SHIKIMATEDEG-PWY | All 33 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:SHIKIMATEDEG-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:SHIKIMATEDEG-PWY.

ADP1 QuiA and QuiC retain exact reviewed reference identities and two original mappings. LMD79.41 growth phenotypes are independently verified in the exact historical authorized reprint, distinct from ADP1 and unsequenced IFO3244 preparations. The PcaU Met1/Met5 initiation uncertainty remains explicit.

### Balanced chemistry and material handoffs

graph: supported. Targets: MetaCyc:SHIKIMATEDEG-PWY.

Two record activities and seven material roles retain the source shikimate-to-protocatechuate boundary. DHS dehydration has exact ionic balance; initial oxidation has conditional matched Q/QH2 carrier balance. The exact DHS intermediate connects the activities. Generic quinone classes are not narrowed to Rhea 1,4-benzoquinone classes.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: MetaCyc:SHIKIMATEDEG-PWY.

ADP1 genetics, crude-extract activity and current reviewed annotations support the QuiA/QuiC route. Native LMD79.41 growth, PQQ-mutant rescue and extract reconstitution are confirmed in original Tables 1–3; periplasmic localization remains an assumption. The quiA transcript probe is direct, whereas the 1522 bp quiC–quiX probe supports operon-level quiC regulation. IFO3244 shikimate specificity still depends on the native ENZRXN-68 comment rather than an inspected primary acceptor assay.

### Source and graph coverage

completeness: unknown. Targets: MetaCyc:SHIKIMATEDEG-PWY.

All 31 baseline edges retain dispositions; one ordering edge becomes an exact DHS material connection and two encoding edges yield 33. Original gene, protein, reaction and primary-source contexts were inspected, including the exact dissertation reprint and the final private draft. The IFO3244 shikimate/quinone catalyst claim retains an explicit evidence gap.

### Remaining source and physiological limits

evidence: unknown. Targets: MetaCyc:SHIKIMATEDEG-PWY.

Four original publication PDFs or authorized reprints were inspected with bounded page-image coverage. Publisher web text supplied the 1994/1995 ADP1 studies and 2005 transcription study; their original figure pixels were unavailable. The 2004 IFO3244 QDH study remains indexed-abstract only. Native quinone classes remain broader than Rhea analogues; two oxidations have conditional matched-carrier balance, not exact generic-class atom identities. The 25 percent relative shikimate rate and artificial-acceptor panel are database assertions; they do not independently establish IFO3244 quinone-linked shikimate activity in a primary assay.

### Native and generated agreement

representation: supported. Targets: MetaCyc:SHIKIMATEDEG-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### gox-shikimate-acceptor: IFO3244 shikimate oxidation lacks inspected primary acceptor evidence

major / open / confirmed; issue key: shikimate-20261212-gox-acceptor.

The retained ENZRXN-68 comment reports shikimate activity at 25 percent of quinate activity and artificial acceptors, while its formal reaction slot is quinate oxidation. The 2004 primary abstract does not establish the shikimate/quinone pairing. This is a source-verification gap, not a demonstrated absence of biological activity.

## Recommended Actions And Acceptance Checks

### verify-gox-shikimate

Inspect the original2004 IFO3244 QDH substrate and electron-acceptor assays, including concentrations, coupled reactions and strain. Retain the exact supported scope, or qualify/quarantine the causal pairing if the primary paper supports only an artificial-acceptor reaction.

- Recover and inspect the original preparation-specific substrate and acceptor measurements.
- Keep ADP1, LMD79.41, SA1/AC3 and IFO3244 evidence separate; save supported changes through native history and a successor assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:SHIKIMATEDEG-PWY; MetaCyc:Quinones; MetaCyc:Reduced-Quinones; MetaCyc:SHIKIMATE-PQQ-RXN; MetaCyc:SHIKIMATE; MetaCyc:3-DEHYDRO-SHIKIMATE; MetaCyc:DHSHIKIMATE-DEHYDRO-RXN; RHEA:24849; MetaCyc:3-4-DIHYDROXYBENZOATE; MetaCyc:WATER; MetaCyc:ENZRXN-11861; MetaCyc:MONOMER-28; MetaCyc:ENZRXN-38; MetaCyc:MONOMER-37; MetaCyc:ENZRXN-3; MetaCyc:MONOMER-1; UniProtKB:Q59086; MetaCyc:ENZRXN-68; MetaCyc:MONOMER-67; UniProtKB:O83046; MetaCyc:G-27; MetaCyc:G-36; PMID:7592351; PMID:14586099; PMID:15598527; PMID:3044290; PMID:15691962; RHEA:24848; PMID:8002591; PMID:14586098; UniProtKB:Q43922; PMID:9515921; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Two record activities and seven material roles retain the source shikimate-to-protocatechuate boundary. DHS dehydration has exact ionic balance; initial oxidation has conditional matched Q/QH2 carrier balance. The exact DHS intermediate connects the activities. Generic quinone classes are not narrowed to Rhea 1,4-benzoquinone classes. |
| identity | MetaCyc:SHIKIMATEDEG-PWY; MetaCyc:Quinones; MetaCyc:Reduced-Quinones; MetaCyc:SHIKIMATE-PQQ-RXN; MetaCyc:SHIKIMATE; MetaCyc:3-DEHYDRO-SHIKIMATE; MetaCyc:DHSHIKIMATE-DEHYDRO-RXN; RHEA:24849; MetaCyc:3-4-DIHYDROXYBENZOATE; MetaCyc:WATER; MetaCyc:ENZRXN-11861; MetaCyc:MONOMER-28; MetaCyc:ENZRXN-38; MetaCyc:MONOMER-37; MetaCyc:ENZRXN-3; MetaCyc:MONOMER-1; UniProtKB:Q59086; MetaCyc:ENZRXN-68; MetaCyc:MONOMER-67; UniProtKB:O83046; MetaCyc:G-27; MetaCyc:G-36; PMID:7592351; PMID:14586099; PMID:15598527; PMID:3044290; PMID:15691962; RHEA:24848; PMID:8002591; PMID:14586098; UniProtKB:Q43922; PMID:9515921; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | ADP1 QuiA and QuiC retain exact reviewed reference identities and two original mappings. LMD79.41 growth phenotypes are independently verified in the exact historical authorized reprint, distinct from ADP1 and unsequenced IFO3244 preparations. The PcaU Met1/Met5 initiation uncertainty remains explicit. |
| primary | MetaCyc:SHIKIMATEDEG-PWY; MetaCyc:Quinones; MetaCyc:Reduced-Quinones; MetaCyc:SHIKIMATE-PQQ-RXN; MetaCyc:SHIKIMATE; MetaCyc:3-DEHYDRO-SHIKIMATE; MetaCyc:DHSHIKIMATE-DEHYDRO-RXN; RHEA:24849; MetaCyc:3-4-DIHYDROXYBENZOATE; MetaCyc:WATER; MetaCyc:ENZRXN-11861; MetaCyc:MONOMER-28; MetaCyc:ENZRXN-38; MetaCyc:MONOMER-37; MetaCyc:ENZRXN-3; MetaCyc:MONOMER-1; UniProtKB:Q59086; MetaCyc:ENZRXN-68; MetaCyc:MONOMER-67; UniProtKB:O83046; MetaCyc:G-27; MetaCyc:G-36; PMID:7592351; PMID:14586099; PMID:15598527; PMID:3044290; PMID:15691962; RHEA:24848; PMID:8002591; PMID:14586098; UniProtKB:Q43922; PMID:9515921; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | ADP1 genetics, crude-extract activity and current reviewed annotations support the QuiA/QuiC route. Native LMD79.41 growth, PQQ-mutant rescue and extract reconstitution are confirmed in original Tables 1–3; periplasmic localization remains an assumption. The quiA transcript probe is direct, whereas the 1522 bp quiC–quiX probe supports operon-level quiC regulation. IFO3244 shikimate specificity still depends on the native ENZRXN-68 comment rather than an inspected primary acceptor assay. |
| boundaries | MetaCyc:SHIKIMATEDEG-PWY; MetaCyc:Quinones; MetaCyc:Reduced-Quinones; MetaCyc:SHIKIMATE-PQQ-RXN; MetaCyc:SHIKIMATE; MetaCyc:3-DEHYDRO-SHIKIMATE; MetaCyc:DHSHIKIMATE-DEHYDRO-RXN; RHEA:24849; MetaCyc:3-4-DIHYDROXYBENZOATE; MetaCyc:WATER; MetaCyc:ENZRXN-11861; MetaCyc:MONOMER-28; MetaCyc:ENZRXN-38; MetaCyc:MONOMER-37; MetaCyc:ENZRXN-3; MetaCyc:MONOMER-1; UniProtKB:Q59086; MetaCyc:ENZRXN-68; MetaCyc:MONOMER-67; UniProtKB:O83046; MetaCyc:G-27; MetaCyc:G-36; PMID:7592351; PMID:14586099; PMID:15598527; PMID:3044290; PMID:15691962; RHEA:24848; PMID:8002591; PMID:14586098; UniProtKB:Q43922; PMID:9515921; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Four original publication PDFs or authorized reprints were inspected with bounded page-image coverage. Publisher web text supplied the 1994/1995 ADP1 studies and 2005 transcription study; their original figure pixels were unavailable. The 2004 IFO3244 QDH study remains indexed-abstract only. Native quinone classes remain broader than Rhea analogues; two oxidations have conditional matched-carrier balance, not exact generic-class atom identities. The 25 percent relative shikimate rate and artificial-acceptor panel are database assertions; they do not independently establish IFO3244 quinone-linked shikimate activity in a primary assay. |
| projection | data/pathways/shikimate-degradation-i.yaml; pages/records/MetaCyc_SHIKIMATEDEG-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 33 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/shikimate-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Four original publication PDFs or authorized reprints were inspected with bounded page-image coverage. Publisher web text supplied the 1994/1995 ADP1 studies and 2005 transcription study; their original figure pixels were unavailable. The 2004 IFO3244 QDH study remains indexed-abstract only. Native quinone classes remain broader than Rhea analogues; two oxidations have conditional matched-carrier balance, not exact generic-class atom identities. The 25 percent relative shikimate rate and artificial-acceptor panel are database assertions; they do not independently establish IFO3244 quinone-linked shikimate activity in a primary assay.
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
review_id: 20261212T161528Z-shikimate-bacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Bacterial shikimate degradation I
started_at: '2026-12-12T15:30:12Z'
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
verdict: needs_curation
scientific_review: true
summary: 33 evidence-scoped edges preserve exact source identities, gene products,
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
  - path: data/pathways/shikimate-degradation-i.yaml
    sha256: 307b2b5f77ba8e3726a210c7dc148fae28850a2fac23491d9f3db6d2b6825700
    role: target
  - path: research/causal_graphs/2026-12-10/seventy-seventh-batch-authority-additions.json
    sha256: 3fca1302fee155ed771e76688f0377564b77dd623f9f3030f15a133b0839f1f3
    role: context
  - path: research/causal_graphs/2026-12-10/shikimate-bacteria-sources.json
    sha256: 5aad5258d70b6d8f66859fea398a6a0f2a7e40ca926e7316c97833f94fe215e8
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:SHIKIMATEDEG-PWY
  path: data/pathways/shikimate-degradation-i.yaml
  label: shikimate degradation I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/shikimate-degradation-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2454.43s (0:40:54) ===========
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All five original protein mapping objects and all unrelated parsed export
    rows preserved.
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch77/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch77/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 33 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:SHIKIMATEDEG-PWY; MetaCyc:Quinones; MetaCyc:Reduced-Quinones;
    MetaCyc:SHIKIMATE-PQQ-RXN; MetaCyc:SHIKIMATE; MetaCyc:3-DEHYDRO-SHIKIMATE; MetaCyc:DHSHIKIMATE-DEHYDRO-RXN;
    RHEA:24849; MetaCyc:3-4-DIHYDROXYBENZOATE; MetaCyc:WATER; MetaCyc:ENZRXN-11861;
    MetaCyc:MONOMER-28; MetaCyc:ENZRXN-38; MetaCyc:MONOMER-37; MetaCyc:ENZRXN-3; MetaCyc:MONOMER-1;
    UniProtKB:Q59086; MetaCyc:ENZRXN-68; MetaCyc:MONOMER-67; UniProtKB:O83046; MetaCyc:G-27;
    MetaCyc:G-36; PMID:7592351; PMID:14586099; PMID:15598527; PMID:3044290; PMID:15691962;
    RHEA:24848; PMID:8002591; PMID:14586098; UniProtKB:Q43922; PMID:9515921
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Two record activities and seven material roles retain the source shikimate-to-protocatechuate
    boundary. DHS dehydration has exact ionic balance; initial oxidation has conditional
    matched Q/QH2 carrier balance. The exact DHS intermediate connects the activities.
    Generic quinone classes are not narrowed to Rhea 1,4-benzoquinone classes.
  accessed_at: '2026-12-12T16:15:28Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc:SHIKIMATEDEG-PWY; MetaCyc:Quinones; MetaCyc:Reduced-Quinones;
    MetaCyc:SHIKIMATE-PQQ-RXN; MetaCyc:SHIKIMATE; MetaCyc:3-DEHYDRO-SHIKIMATE; MetaCyc:DHSHIKIMATE-DEHYDRO-RXN;
    RHEA:24849; MetaCyc:3-4-DIHYDROXYBENZOATE; MetaCyc:WATER; MetaCyc:ENZRXN-11861;
    MetaCyc:MONOMER-28; MetaCyc:ENZRXN-38; MetaCyc:MONOMER-37; MetaCyc:ENZRXN-3; MetaCyc:MONOMER-1;
    UniProtKB:Q59086; MetaCyc:ENZRXN-68; MetaCyc:MONOMER-67; UniProtKB:O83046; MetaCyc:G-27;
    MetaCyc:G-36; PMID:7592351; PMID:14586099; PMID:15598527; PMID:3044290; PMID:15691962;
    RHEA:24848; PMID:8002591; PMID:14586098; UniProtKB:Q43922; PMID:9515921
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: ADP1 QuiA and QuiC retain exact reviewed reference identities and two original
    mappings. LMD79.41 growth phenotypes are independently verified in the exact historical
    authorized reprint, distinct from ADP1 and unsequenced IFO3244 preparations. The
    PcaU Met1/Met5 initiation uncertainty remains explicit.
  accessed_at: '2026-12-12T16:15:28Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: MetaCyc:SHIKIMATEDEG-PWY; MetaCyc:Quinones; MetaCyc:Reduced-Quinones;
    MetaCyc:SHIKIMATE-PQQ-RXN; MetaCyc:SHIKIMATE; MetaCyc:3-DEHYDRO-SHIKIMATE; MetaCyc:DHSHIKIMATE-DEHYDRO-RXN;
    RHEA:24849; MetaCyc:3-4-DIHYDROXYBENZOATE; MetaCyc:WATER; MetaCyc:ENZRXN-11861;
    MetaCyc:MONOMER-28; MetaCyc:ENZRXN-38; MetaCyc:MONOMER-37; MetaCyc:ENZRXN-3; MetaCyc:MONOMER-1;
    UniProtKB:Q59086; MetaCyc:ENZRXN-68; MetaCyc:MONOMER-67; UniProtKB:O83046; MetaCyc:G-27;
    MetaCyc:G-36; PMID:7592351; PMID:14586099; PMID:15598527; PMID:3044290; PMID:15691962;
    RHEA:24848; PMID:8002591; PMID:14586098; UniProtKB:Q43922; PMID:9515921
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: ADP1 genetics, crude-extract activity and current reviewed annotations
    support the QuiA/QuiC route. Native LMD79.41 growth, PQQ-mutant rescue and extract
    reconstitution are confirmed in original Tables 1–3; periplasmic localization
    remains an assumption. The quiA transcript probe is direct, whereas the 1522 bp
    quiC–quiX probe supports operon-level quiC regulation. IFO3244 shikimate specificity
    still depends on the native ENZRXN-68 comment rather than an inspected primary
    acceptor assay.
  accessed_at: '2026-12-12T16:15:28Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: MetaCyc:SHIKIMATEDEG-PWY; MetaCyc:Quinones; MetaCyc:Reduced-Quinones;
    MetaCyc:SHIKIMATE-PQQ-RXN; MetaCyc:SHIKIMATE; MetaCyc:3-DEHYDRO-SHIKIMATE; MetaCyc:DHSHIKIMATE-DEHYDRO-RXN;
    RHEA:24849; MetaCyc:3-4-DIHYDROXYBENZOATE; MetaCyc:WATER; MetaCyc:ENZRXN-11861;
    MetaCyc:MONOMER-28; MetaCyc:ENZRXN-38; MetaCyc:MONOMER-37; MetaCyc:ENZRXN-3; MetaCyc:MONOMER-1;
    UniProtKB:Q59086; MetaCyc:ENZRXN-68; MetaCyc:MONOMER-67; UniProtKB:O83046; MetaCyc:G-27;
    MetaCyc:G-36; PMID:7592351; PMID:14586099; PMID:15598527; PMID:3044290; PMID:15691962;
    RHEA:24848; PMID:8002591; PMID:14586098; UniProtKB:Q43922; PMID:9515921
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Four original publication PDFs or authorized reprints were inspected with
    bounded page-image coverage. Publisher web text supplied the 1994/1995 ADP1 studies
    and 2005 transcription study; their original figure pixels were unavailable. The
    2004 IFO3244 QDH study remains indexed-abstract only. Native quinone classes remain
    broader than Rhea analogues; two oxidations have conditional matched-carrier balance,
    not exact generic-class atom identities. The 25 percent relative shikimate rate
    and artificial-acceptor panel are database assertions; they do not independently
    establish IFO3244 quinone-linked shikimate activity in a primary assay.
  accessed_at: '2026-12-12T16:15:28Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/shikimate-degradation-i.yaml; pages/records/MetaCyc_SHIKIMATEDEG-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T16:15:28Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 33 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/shikimate-bacteria-sources.json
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
  summary: ADP1 QuiA and QuiC retain exact reviewed reference identities and two original
    mappings. LMD79.41 growth phenotypes are independently verified in the exact historical
    authorized reprint, distinct from ADP1 and unsequenced IFO3244 preparations. The
    PcaU Met1/Met5 initiation uncertainty remains explicit.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Two record activities and seven material roles retain the source shikimate-to-protocatechuate
    boundary. DHS dehydration has exact ionic balance; initial oxidation has conditional
    matched Q/QH2 carrier balance. The exact DHS intermediate connects the activities.
    Generic quinone classes are not narrowed to Rhea 1,4-benzoquinone classes.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: ADP1 genetics, crude-extract activity and current reviewed annotations
    support the QuiA/QuiC route. Native LMD79.41 growth, PQQ-mutant rescue and extract
    reconstitution are confirmed in original Tables 1–3; periplasmic localization
    remains an assumption. The quiA transcript probe is direct, whereas the 1522 bp
    quiC–quiX probe supports operon-level quiC regulation. IFO3244 shikimate specificity
    still depends on the native ENZRXN-68 comment rather than an inspected primary
    acceptor assay.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: unknown
  summary: All 31 baseline edges retain dispositions; one ordering edge becomes an
    exact DHS material connection and two encoding edges yield 33. Original gene,
    protein, reaction and primary-source contexts were inspected, including the exact
    dissertation reprint and the final private draft. The IFO3244 shikimate/quinone
    catalyst claim retains an explicit evidence gap.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: ADP1 QuiA and QuiC retain exact reviewed reference identities and two original
      mappings. LMD79.41 growth phenotypes are independently verified in the exact
      historical authorized reprint, distinct from ADP1 and unsequenced IFO3244 preparations.
      The PcaU Met1/Met5 initiation uncertainty remains explicit.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Two record activities and seven material roles retain the source shikimate-to-protocatechuate
      boundary. DHS dehydration has exact ionic balance; initial oxidation has conditional
      matched Q/QH2 carrier balance. The exact DHS intermediate connects the activities.
      Generic quinone classes are not narrowed to Rhea 1,4-benzoquinone classes.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 31 baseline edges retain dispositions; one ordering edge becomes an
      exact DHS material connection and two encoding edges yield 33. Original gene,
      protein, reaction and primary-source contexts were inspected, including the
      exact dissertation reprint and the final private draft. The IFO3244 shikimate/quinone
      catalyst claim retains an explicit evidence gap.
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
  - MetaCyc:SHIKIMATEDEG-PWY
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: Four original publication PDFs or authorized reprints were inspected with
    bounded page-image coverage. Publisher web text supplied the 1994/1995 ADP1 studies
    and 2005 transcription study; their original figure pixels were unavailable. The
    2004 IFO3244 QDH study remains indexed-abstract only. Native quinone classes remain
    broader than Rhea analogues; two oxidations have conditional matched-carrier balance,
    not exact generic-class atom identities. The 25 percent relative shikimate rate
    and artificial-acceptor panel are database assertions; they do not independently
    establish IFO3244 quinone-linked shikimate activity in a primary assay.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
  evidence_ids:
  - projection
findings:
- finding_id: gox-shikimate-acceptor
  issue_key: shikimate-20261212-gox-acceptor
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: IFO3244 shikimate oxidation lacks inspected primary acceptor evidence
  description: The retained ENZRXN-68 comment reports shikimate activity at 25 percent
    of quinate activity and artificial acceptors, while its formal reaction slot is
    quinate oxidation. The 2004 primary abstract does not establish the shikimate/quinone
    pairing. This is a source-verification gap, not a demonstrated absence of biological
    activity.
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
  field_paths:
  - mechanistic_edges[shikimate-022]
  evidence_ids:
  - native
  - primary
  - boundaries
  normalization_reason: Source-pathway membership and an artificial-acceptor rate
    do not independently verify the exact physiological substrate/acceptor pair for
    this preparation.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/shikimate-degradation-i.yaml
    role: maintained pathway record
actions:
- action_id: verify-gox-shikimate
  description: Inspect the original2004 IFO3244 QDH substrate and electron-acceptor
    assays, including concentrations, coupled reactions and strain. Retain the exact
    supported scope, or qualify/quarantine the causal pairing if the primary paper
    supports only an artificial-acceptor reaction.
  finding_ids:
  - gox-shikimate-acceptor
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/shikimate-degradation-i.yaml
    role: maintained pathway record
  acceptance_checks:
  - Recover and inspect the original preparation-specific substrate and acceptor measurements.
  - Keep ADP1, LMD79.41, SA1/AC3 and IFO3244 evidence separate; save supported changes
    through native history and a successor assessment.
limitations:
- Agent self-review, not independent or human approval.
- Four original publication PDFs or authorized reprints were inspected with bounded
  page-image coverage. Publisher web text supplied the 1994/1995 ADP1 studies and
  2005 transcription study; their original figure pixels were unavailable. The 2004
  IFO3244 QDH study remains indexed-abstract only. Native quinone classes remain broader
  than Rhea analogues; two oxidations have conditional matched-carrier balance, not
  exact generic-class atom identities. The 25 percent relative shikimate rate and
  artificial-acceptor panel are database assertions; they do not independently establish
  IFO3244 quinone-linked shikimate activity in a primary assay.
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
native_verdict: evidence_limited
```
