# Scientific self-review of Bacterial shikimate degradation I

- Review: 20261214T120535Z-shikimate-acceptor-evidence-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T12:04:25.183205Z
- Finished UTC: 2026-12-14T12:05:35Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Retain 32 edges and withhold shikimate-022, the unsupported exact IFO3244 preparation/physiological-quinone catalytic assertion. Add the later preparation interpretation without converting it into a positive substrate/acceptor or sequence-identity claim.

## Scope And Provenance

Complete maintained microbial pathway and final generated projection, with explicit successor finding history.

Selection: One exact target in the nineteen-record coordinated follow-up from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7db529a2124263baf50f773640415f8621ab223e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:SHIKIMATEDEG-PWY | data/pathways/shikimate-degradation-i.yaml | maintained | shikimate degradation I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:SHIKIMATEDEG-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just sssom-export | passed | True | MetaCyc:SHIKIMATEDEG-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx | passed | True | MetaCyc:SHIKIMATEDEG-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just lint | passed | True | MetaCyc:SHIKIMATEDEG-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate-strict | passed | True | MetaCyc:SHIKIMATEDEG-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:SHIKIMATEDEG-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate-history | passed | True | MetaCyc:SHIKIMATEDEG-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just check-pages | passed | True | MetaCyc:SHIKIMATEDEG-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate | passed | True | MetaCyc:SHIKIMATEDEG-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just test | passed | True | MetaCyc:SHIKIMATEDEG-PWY | ========== 8331 passed, 3 skipped, 12 warnings in 3192.07s (0:53:12) =========== |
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

ADP1 genetics, crude-extract activity and current reviewed annotations support the QuiA/QuiC route. Native LMD79.41 growth, PQQ-mutant rescue and extract reconstitution are confirmed in original Tables 1–3; periplasmic localization remains an assumption. The quiA transcript probe is direct, whereas the 1522 bp quiC–quiX probe supports operon-level quiC regulation. The exact IFO3244 shikimate/physiological-quinone catalytic assertion is withheld. Its historical source comment and later recombinant artificial-acceptor assay do not establish the native preparation pairing.

### Source and graph coverage

completeness: unknown. Targets: MetaCyc:SHIKIMATEDEG-PWY.

Thirty-two edges retain local endpoints after withholding shikimate-022. Seven material coefficients, two source reaction directions, all participant/taxon identities and existing mappings remain. The withdrawn assertion is traceable in immutable history. The native IFO3244 substrate/physiological-acceptor gap remains open.

### Remaining source and physiological limits

evidence: unknown. Targets: MetaCyc:SHIKIMATEDEG-PWY.

Four original publication PDFs or authorized reprints were inspected with bounded page-image coverage. Publisher web text supplied the 1994/1995 ADP1 studies and 2005 transcription study; their original figure pixels were unavailable. The 2004 IFO3244 QDH study remains indexed-abstract only. Native quinone classes remain broader than Rhea analogues; two oxidations have conditional matched-carrier balance, not exact generic-class atom identities. The 25 percent relative shikimate rate and artificial-acceptor panel are database assertions; they do not independently establish IFO3244 quinone-linked shikimate activity in a primary assay.

### Native and generated agreement

representation: supported. Targets: MetaCyc:SHIKIMATEDEG-PWY.

The final maintained page and KGX export preserve all 32 target edges, all 7 declared coefficients, exact evidence, endpoint qualifiers and reference metadata. Every final projection change was inspected. These representation checks do not close the separately stated scientific gaps.

### Scoped follow-up evidence

evidence: supported. Targets: MetaCyc:SHIKIMATEDEG-PWY.

Partial attributed 2010 article text, scientific lines 0–57, separates native purification from recombinant shikimate/PMS-DCIP assays and offers a possible-contaminant interpretation of the smaller band. Original PDF and figure pixels were unavailable; neither exact historical sequence equivalence nor native physiological quinone specificity is established.

## Findings

### gox-shikimate-acceptor: IFO3244 shikimate oxidation lacks inspected primary acceptor evidence

major / open / confirmed; issue key: shikimate-20261212-gox-acceptor.

The exact IFO3244 shikimate/physiological-quinone catalytic assertion is withheld from the positive graph. The retained source comment and later recombinant shikimate assay do not identify the physiological acceptor for the original native preparation. This remaining experimental gap does not imply biochemical inactivity.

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
| primary | MetaCyc:SHIKIMATEDEG-PWY; MetaCyc:Quinones; MetaCyc:Reduced-Quinones; MetaCyc:SHIKIMATE-PQQ-RXN; MetaCyc:SHIKIMATE; MetaCyc:3-DEHYDRO-SHIKIMATE; MetaCyc:DHSHIKIMATE-DEHYDRO-RXN; RHEA:24849; MetaCyc:3-4-DIHYDROXYBENZOATE; MetaCyc:WATER; MetaCyc:ENZRXN-11861; MetaCyc:MONOMER-28; MetaCyc:ENZRXN-38; MetaCyc:MONOMER-37; MetaCyc:ENZRXN-3; MetaCyc:MONOMER-1; UniProtKB:Q59086; MetaCyc:ENZRXN-68; MetaCyc:MONOMER-67; UniProtKB:O83046; MetaCyc:G-27; MetaCyc:G-36; PMID:7592351; PMID:14586099; PMID:15598527; PMID:3044290; PMID:15691962; RHEA:24848; PMID:8002591; PMID:14586098; UniProtKB:Q43922; PMID:9515921; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | ADP1 genetics, crude-extract activity and current reviewed annotations support the QuiA/QuiC route. Native LMD79.41 growth, PQQ-mutant rescue and extract reconstitution are confirmed in original Tables 1–3; periplasmic localization remains an assumption. The quiA transcript probe is direct, whereas the 1522 bp quiC–quiX probe supports operon-level quiC regulation. The exact IFO3244 shikimate/physiological-quinone catalytic assertion is withheld. Its historical source comment and later recombinant artificial-acceptor assay do not establish the native preparation pairing. |
| boundaries | MetaCyc:SHIKIMATEDEG-PWY; MetaCyc:Quinones; MetaCyc:Reduced-Quinones; MetaCyc:SHIKIMATE-PQQ-RXN; MetaCyc:SHIKIMATE; MetaCyc:3-DEHYDRO-SHIKIMATE; MetaCyc:DHSHIKIMATE-DEHYDRO-RXN; RHEA:24849; MetaCyc:3-4-DIHYDROXYBENZOATE; MetaCyc:WATER; MetaCyc:ENZRXN-11861; MetaCyc:MONOMER-28; MetaCyc:ENZRXN-38; MetaCyc:MONOMER-37; MetaCyc:ENZRXN-3; MetaCyc:MONOMER-1; UniProtKB:Q59086; MetaCyc:ENZRXN-68; MetaCyc:MONOMER-67; UniProtKB:O83046; MetaCyc:G-27; MetaCyc:G-36; PMID:7592351; PMID:14586099; PMID:15598527; PMID:3044290; PMID:15691962; RHEA:24848; PMID:8002591; PMID:14586098; UniProtKB:Q43922; PMID:9515921; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Four original publication PDFs or authorized reprints were inspected with bounded page-image coverage. Publisher web text supplied the 1994/1995 ADP1 studies and 2005 transcription study; their original figure pixels were unavailable. The 2004 IFO3244 QDH study remains indexed-abstract only. Native quinone classes remain broader than Rhea analogues; two oxidations have conditional matched-carrier balance, not exact generic-class atom identities. The 25 percent relative shikimate rate and artificial-acceptor panel are database assertions; they do not independently establish IFO3244 quinone-linked shikimate activity in a primary assay. |
| projection | data/pathways/shikimate-degradation-i.yaml; pages/records/MetaCyc_SHIKIMATEDEG-PWY.html; Complete maintained graph and generated projection, reconstructed from the fully read private projection plus every final residual change; final-projection-reading.json and final-projection-checks.json. | supports | The final maintained page and KGX export preserve all 32 target edges, all 7 declared coefficients, exact evidence, endpoint qualifiers and reference metadata. Every final projection change was inspected. These representation checks do not close the separately stated scientific gaps. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/shikimate-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |
| followup | PMID:20618134; .temp/causal-graphs-2026-12-10/shikimate-acceptor-conservative-followup/candidate-reading-receipt.json; SHA256 a49d9e4c89400f0bcbf7ac1ce2fccff23d7b088bfe7447940632c3ef6abfc5df | supports | Partial attributed 2010 article text, scientific lines 0–57, separates native purification from recombinant shikimate/PMS-DCIP assays and offers a possible-contaminant interpretation of the smaller band. Original PDF and figure pixels were unavailable; neither exact historical sequence equivalence nor native physiological quinone specificity is established. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Four original publication PDFs or authorized reprints were inspected with bounded page-image coverage. Publisher web text supplied the 1994/1995 ADP1 studies and 2005 transcription study; their original figure pixels were unavailable. The 2004 IFO3244 QDH study remains indexed-abstract only. Native quinone classes remain broader than Rhea analogues; two oxidations have conditional matched-carrier balance, not exact generic-class atom identities. The 25 percent relative shikimate rate and artificial-acceptor panel are database assertions; they do not independently establish IFO3244 quinone-linked shikimate activity in a primary assay.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- The 2010 source is partial attributed web extraction; the original paper and figures remain unavailable. Withholding one unsupported assertion does not resolve the biological evidence gap.
- Preserve all seven material coefficients and the two native reaction directions; the removed assertion remains documented by prior immutable history.
- The native 2004 full methods and 2010 original PDF remain unavailable; later recombinant evidence does not establish the native physiological-acceptor pairing. Keep the scientific gap open in the proposed successor.
- This successor assessment is bound to the applied native record, complete final projection reading, required checks and current canonical inspection. Historical source-access dates and predecessor finding links are preserved.
- Historical reviews remain immutable. Scientific uncertainties and unavailable evidence remain explicit; this review does not establish whole-corpus completion.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T120535Z-shikimate-acceptor-evidence-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Bacterial shikimate degradation I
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
summary: Retain 32 edges and withhold shikimate-022, the unsupported exact IFO3244
  preparation/physiological-quinone catalytic assertion. Add the later preparation
  interpretation without converting it into a positive substrate/acceptor or sequence-identity
  claim.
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
  - path: data/pathways/shikimate-degradation-i.yaml
    sha256: 69509a2eefa644b25fc8b29e2680a1edb57960f1c7cc026b6e18f62dee09ecfb
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 04a914058eed153260c681f4f131cb9aff7063693d7f36b18a4d088b01659ba9
    role: context
  - path: research/causal_graphs/2026-12-10/coordinated-primary-followups-curation.json
    sha256: 4ef21176855d1f313ea2f844ee31a3565f65deb455982609d65ed8b8569214c5
    role: context
  - path: reviews/structured/20261212T161528Z-shikimate-bacteria-causal-graph/review.yaml
    sha256: 9bab7c5cda5c518a6f44739f9018edbaaef60358891a9ffeabf615d0c3c2b076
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
- target_id: MetaCyc:SHIKIMATEDEG-PWY
  path: data/pathways/shikimate-degradation-i.yaml
  label: shikimate degradation I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/shikimate-degradation-i.yaml
    role: maintained pathway record
scope:
  description: Complete maintained microbial pathway and final generated projection,
    with explicit successor finding history.
  selection: One exact target in the nineteen-record coordinated follow-up from the
    frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
checks:
- check_id: check-1
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-2
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-4
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-5
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-6
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-7
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-8
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-9
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-10
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
  summary: ========== 8331 passed, 3 skipped, 12 warnings in 3192.07s (0:53:12) ===========
- check_id: check-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
  summary: No whitespace errors.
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
    quiC–quiX probe supports operon-level quiC regulation. The exact IFO3244 shikimate/physiological-quinone
    catalytic assertion is withheld. Its historical source comment and later recombinant
    artificial-acceptor assay do not establish the native preparation pairing.
  accessed_at: '2026-12-13T23:07:32.520011Z'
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
  locator: Complete maintained graph and generated projection, reconstructed from
    the fully read private projection plus every final residual change; final-projection-reading.json
    and final-projection-checks.json.
  accessed_at: '2026-12-14T10:06:01.624306Z'
  support: supports
  summary: The final maintained page and KGX export preserve all 32 target edges,
    all 7 declared coefficients, exact evidence, endpoint qualifiers and reference
    metadata. Every final projection change was inspected. These representation checks
    do not close the separately stated scientific gaps.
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
- evidence_id: followup
  kind: primary_source
  reference: PMID:20618134
  locator: .temp/causal-graphs-2026-12-10/shikimate-acceptor-conservative-followup/candidate-reading-receipt.json;
    SHA256 a49d9e4c89400f0bcbf7ac1ce2fccff23d7b088bfe7447940632c3ef6abfc5df
  accessed_at: '2026-12-13T23:07:32.520011Z'
  support: supports
  summary: Partial attributed 2010 article text, scientific lines 0–57, separates
    native purification from recombinant shikimate/PMS-DCIP assays and offers a possible-contaminant
    interpretation of the smaller band. Original PDF and figure pixels were unavailable;
    neither exact historical sequence equivalence nor native physiological quinone
    specificity is established.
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
    quiC–quiX probe supports operon-level quiC regulation. The exact IFO3244 shikimate/physiological-quinone
    catalytic assertion is withheld. Its historical source comment and later recombinant
    artificial-acceptor assay do not establish the native preparation pairing.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: unknown
  summary: Thirty-two edges retain local endpoints after withholding shikimate-022.
    Seven material coefficients, two source reaction directions, all participant/taxon
    identities and existing mappings remain. The withdrawn assertion is traceable
    in immutable history. The native IFO3244 substrate/physiological-acceptor gap
    remains open.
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
    value: Thirty-two edges retain local endpoints after withholding shikimate-022.
      Seven material coefficients, two source reaction directions, all participant/taxon
      identities and existing mappings remain. The withdrawn assertion is traceable
      in immutable history. The native IFO3244 substrate/physiological-acceptor gap
      remains open.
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
  summary: The final maintained page and KGX export preserve all 32 target edges,
    all 7 declared coefficients, exact evidence, endpoint qualifiers and reference
    metadata. Every final projection change was inspected. These representation checks
    do not close the separately stated scientific gaps.
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
  evidence_ids:
  - projection
- assessment_id: followup
  area: evidence
  topic: Scoped follow-up evidence
  outcome: supported
  summary: Partial attributed 2010 article text, scientific lines 0–57, separates
    native purification from recombinant shikimate/PMS-DCIP assays and offers a possible-contaminant
    interpretation of the smaller band. Original PDF and figure pixels were unavailable;
    neither exact historical sequence equivalence nor native physiological quinone
    specificity is established.
  evidence_ids:
  - followup
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
findings:
- finding_id: gox-shikimate-acceptor
  issue_key: shikimate-20261212-gox-acceptor
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: IFO3244 shikimate oxidation lacks inspected primary acceptor evidence
  description: The exact IFO3244 shikimate/physiological-quinone catalytic assertion
    is withheld from the positive graph. The retained source comment and later recombinant
    shikimate assay do not identify the physiological acceptor for the original native
    preparation. This remaining experimental gap does not imply biochemical inactivity.
  target_ids:
  - MetaCyc:SHIKIMATEDEG-PWY
  field_paths:
  - mechanistic_edges
  - references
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
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T161528Z-shikimate-bacteria-causal-graph
    finding_id: gox-shikimate-acceptor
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
- The 2010 source is partial attributed web extraction; the original paper and figures
  remain unavailable. Withholding one unsupported assertion does not resolve the biological
  evidence gap.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261212T161528Z-shikimate-bacteria-causal-graph
  relationship: Successor observation of the complete updated target; all predecessor
    findings have explicit linked observations and immutable history is preserved.
notes:
- Preserve all seven material coefficients and the two native reaction directions;
  the removed assertion remains documented by prior immutable history.
- The native 2004 full methods and 2010 original PDF remain unavailable; later recombinant
  evidence does not establish the native physiological-acceptor pairing. Keep the
  scientific gap open in the proposed successor.
- This successor assessment is bound to the applied native record, complete final
  projection reading, required checks and current canonical inspection. Historical
  source-access dates and predecessor finding links are preserved.
- Historical reviews remain immutable. Scientific uncertainties and unavailable evidence
  remain explicit; this review does not establish whole-corpus completion.
```
