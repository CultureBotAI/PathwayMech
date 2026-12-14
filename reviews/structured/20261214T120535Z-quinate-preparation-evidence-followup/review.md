# Scientific self-review of Bacterial quinate degradation I

- Review: 20261214T120535Z-quinate-preparation-evidence-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T12:04:25.183205Z
- Finished UTC: 2026-12-14T12:05:35Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Retain 47 edges and add the 2010 possible-contaminant interpretation to two preparation qualifiers. Earlier proteolysis and later contaminant explanations remain attributed hypotheses.

## Scope And Provenance

Complete maintained microbial pathway and final generated projection, with explicit successor finding history.

Selection: One exact target in the nineteen-record coordinated follow-up from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7db529a2124263baf50f773640415f8621ab223e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:QUINATEDEG-PWY | data/pathways/quinate-degradation-i.yaml | maintained | quinate degradation I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:QUINATEDEG-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just sssom-export | passed | True | MetaCyc:QUINATEDEG-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx | passed | True | MetaCyc:QUINATEDEG-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just lint | passed | True | MetaCyc:QUINATEDEG-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate-strict | passed | True | MetaCyc:QUINATEDEG-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:QUINATEDEG-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate-history | passed | True | MetaCyc:QUINATEDEG-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just check-pages | passed | True | MetaCyc:QUINATEDEG-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate | passed | True | MetaCyc:QUINATEDEG-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just test | passed | True | MetaCyc:QUINATEDEG-PWY | ========== 8331 passed, 3 skipped, 12 warnings in 3192.07s (0:53:12) =========== |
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

The final maintained page and KGX export preserve all 47 target edges, all 11 declared coefficients, exact evidence, endpoint qualifiers and reference metadata. Every final projection change was inspected. These representation checks do not close the separately stated scientific gaps.

### Scoped follow-up evidence

evidence: supported. Targets: MetaCyc:QUINATEDEG-PWY.

Partial attributed 2010 article text, scientific lines 0–57, adds a possible-contaminant interpretation to two QDH preparation qualifiers. Earlier proteolysis and later contamination remain attributed hypotheses. The original PDF and figures were unavailable; band identity, complete historical sequence and physiological quinone specificity remain unresolved.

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
| projection | data/pathways/quinate-degradation-i.yaml; pages/records/MetaCyc_QUINATEDEG-PWY.html; Complete maintained graph and generated projection, reconstructed from the fully read private projection plus every final residual change; final-projection-reading.json and final-projection-checks.json. | supports | The final maintained page and KGX export preserve all 47 target edges, all 11 declared coefficients, exact evidence, endpoint qualifiers and reference metadata. Every final projection change was inspected. These representation checks do not close the separately stated scientific gaps. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/quinate-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |
| followup | PMID:20618134; .temp/causal-graphs-2026-12-10/quinate-preparation-followup/candidate-reading-receipt.json; SHA256 0b7f28cf7c82ad48db2f85f7f26e1a70347c3e4d20b3bd7196cd0cfc60596050 | supports | Partial attributed 2010 article text, scientific lines 0–57, adds a possible-contaminant interpretation to two QDH preparation qualifiers. Earlier proteolysis and later contamination remain attributed hypotheses. The original PDF and figures were unavailable; band identity, complete historical sequence and physiological quinone specificity remain unresolved. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Four original publication PDFs or authorized reprints were inspected with bounded page-image coverage. Publisher web text supplied the 1994/1995 ADP1 studies and 2005 transcription study; their original figure pixels were unavailable. The 2004 IFO3244 QDH study remains indexed-abstract only. Native quinone classes remain broader than Rhea analogues; two oxidations have conditional matched-carrier balance, not exact generic-class atom identities. The pDQD assembly is explicitly proposed from mass measurements, not a solved structure. Membrane orientation, complete IFO3244 sequence and the physiological carrier species remain unassigned.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- The new 2010 evidence is partial attributed web extraction. Neither the disputed band identity nor exact native quinone specificity is resolved.
- Whole-current-native refresh is complete in whole-native-refresh-reading.json; its earlier pending note is superseded.
- Neither disputed band identity, full IFO3244 sequence, membrane topology nor physiological quinone specificity is resolved; the 2010 evidence is partial extracted text, not original figure pixels.
- This successor assessment is bound to the applied native record, complete final projection reading, required checks and current canonical inspection. Historical source-access dates and predecessor finding links are preserved.
- Historical reviews remain immutable. Scientific uncertainties and unavailable evidence remain explicit; this review does not establish whole-corpus completion.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T120535Z-quinate-preparation-evidence-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Bacterial quinate degradation I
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
verdict: pass_with_limitations
scientific_review: true
summary: Retain 47 edges and add the 2010 possible-contaminant interpretation to two
  preparation qualifiers. Earlier proteolysis and later contaminant explanations remain
  attributed hypotheses.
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
  - path: data/pathways/quinate-degradation-i.yaml
    sha256: 137f675e590aa8904a0e029645ac30d68fadc8444831138730b2dd0df6458ced
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 04a914058eed153260c681f4f131cb9aff7063693d7f36b18a4d088b01659ba9
    role: context
  - path: research/causal_graphs/2026-12-10/coordinated-primary-followups-curation.json
    sha256: 4ef21176855d1f313ea2f844ee31a3565f65deb455982609d65ed8b8569214c5
    role: context
  - path: reviews/structured/20261212T161528Z-quinate-bacteria-causal-graph/review.yaml
    sha256: 1a679a47c7393de9b47fd66b904ce2dc16b91208ec7b91b896534d0ce6f51f90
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
- target_id: MetaCyc:QUINATEDEG-PWY
  path: data/pathways/quinate-degradation-i.yaml
  label: quinate degradation I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/quinate-degradation-i.yaml
    role: maintained pathway record
scope:
  description: Complete maintained microbial pathway and final generated projection,
    with explicit successor finding history.
  selection: One exact target in the nineteen-record coordinated follow-up from the
    frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:QUINATEDEG-PWY
checks:
- check_id: check-1
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:QUINATEDEG-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-2
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:QUINATEDEG-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:QUINATEDEG-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-4
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:QUINATEDEG-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-5
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:QUINATEDEG-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-6
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:QUINATEDEG-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-7
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:QUINATEDEG-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-8
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:QUINATEDEG-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-9
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:QUINATEDEG-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-10
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:QUINATEDEG-PWY
  summary: ========== 8331 passed, 3 skipped, 12 warnings in 3192.07s (0:53:12) ===========
- check_id: check-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:QUINATEDEG-PWY
  summary: No whitespace errors.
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
  locator: Complete maintained graph and generated projection, reconstructed from
    the fully read private projection plus every final residual change; final-projection-reading.json
    and final-projection-checks.json.
  accessed_at: '2026-12-14T10:06:01.624306Z'
  support: supports
  summary: The final maintained page and KGX export preserve all 47 target edges,
    all 11 declared coefficients, exact evidence, endpoint qualifiers and reference
    metadata. Every final projection change was inspected. These representation checks
    do not close the separately stated scientific gaps.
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
- evidence_id: followup
  kind: primary_source
  reference: PMID:20618134
  locator: .temp/causal-graphs-2026-12-10/quinate-preparation-followup/candidate-reading-receipt.json;
    SHA256 0b7f28cf7c82ad48db2f85f7f26e1a70347c3e4d20b3bd7196cd0cfc60596050
  accessed_at: '2026-12-13T23:14:22.039138Z'
  support: supports
  summary: Partial attributed 2010 article text, scientific lines 0–57, adds a possible-contaminant
    interpretation to two QDH preparation qualifiers. Earlier proteolysis and later
    contamination remain attributed hypotheses. The original PDF and figures were
    unavailable; band identity, complete historical sequence and physiological quinone
    specificity remain unresolved.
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
  summary: The final maintained page and KGX export preserve all 47 target edges,
    all 11 declared coefficients, exact evidence, endpoint qualifiers and reference
    metadata. Every final projection change was inspected. These representation checks
    do not close the separately stated scientific gaps.
  target_ids:
  - MetaCyc:QUINATEDEG-PWY
  evidence_ids:
  - projection
- assessment_id: followup
  area: evidence
  topic: Scoped follow-up evidence
  outcome: supported
  summary: Partial attributed 2010 article text, scientific lines 0–57, adds a possible-contaminant
    interpretation to two QDH preparation qualifiers. Earlier proteolysis and later
    contamination remain attributed hypotheses. The original PDF and figures were
    unavailable; band identity, complete historical sequence and physiological quinone
    specificity remain unresolved.
  evidence_ids:
  - followup
  target_ids:
  - MetaCyc:QUINATEDEG-PWY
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
- The new 2010 evidence is partial attributed web extraction. Neither the disputed
  band identity nor exact native quinone specificity is resolved.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261212T161528Z-quinate-bacteria-causal-graph
  relationship: Successor observation of the complete updated target; all predecessor
    findings have explicit linked observations and immutable history is preserved.
notes:
- Whole-current-native refresh is complete in whole-native-refresh-reading.json; its
  earlier pending note is superseded.
- Neither disputed band identity, full IFO3244 sequence, membrane topology nor physiological
  quinone specificity is resolved; the 2010 evidence is partial extracted text, not
  original figure pixels.
- This successor assessment is bound to the applied native record, complete final
  projection reading, required checks and current canonical inspection. Historical
  source-access dates and predecessor finding links are preserved.
- Historical reviews remain immutable. Scientific uncertainties and unavailable evidence
  remain explicit; this review does not establish whole-corpus completion.
```
