# Microbial carbon assimilation: calvin-cycle

- Review: 20261214T120535Z-calvin-aldolase-scope-evidence-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T12:04:25.183205Z
- Finished UTC: 2026-12-14T12:05:35Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 116-edge candidate preserves the complete 13-reaction cycle, all 48 material roles and 19 directed handoffs. Two unverified aldolase complex memberships and two exact mappings are withheld. Four activity associations use inspected current UniProt BioCyc links, MetaCyc22.5 activity frames and primary gene-specific cleavage assays, with preparation-specific oligomeric observations kept in qualifiers.

## Scope And Provenance

Complete maintained microbial pathway and final generated projection, with explicit successor finding history.

Selection: One exact target in the nineteen-record coordinated follow-up from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7db529a2124263baf50f773640415f8621ab223e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:CALVIN-PWY | data/pathways/calvin-cycle.yaml | maintained | Calvin-Benson-Bassham cycle |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:CALVIN-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just sssom-export | passed | True | MetaCyc:CALVIN-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx | passed | True | MetaCyc:CALVIN-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just lint | passed | True | MetaCyc:CALVIN-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate-strict | passed | True | MetaCyc:CALVIN-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:CALVIN-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate-history | passed | True | MetaCyc:CALVIN-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just check-pages | passed | True | MetaCyc:CALVIN-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just validate | passed | True | MetaCyc:CALVIN-PWY | Recorded repository-wide command exited zero; scientific support is assessed separately. |
| just test | passed | True | MetaCyc:CALVIN-PWY | ========== 8331 passed, 3 skipped, 12 warnings in 3192.07s (0:53:12) =========== |
| git diff --check | passed | True | MetaCyc:CALVIN-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Directed chemistry and assembly scope

graph: supported. Targets: MetaCyc:CALVIN-PWY.

Thirteen local reactions and 116 edges preserve all 48 material coefficients and 19 directed handoffs. Five retained assembly coefficients remain source-specific after withholding two unsupported aldolase membership assertions; primary aldolase oligomer observations remain preparation qualifiers. Formal balance does not establish physiological flux.

### Experimental preparations and source scope

evidence: supported. Targets: MetaCyc:CALVIN-PWY.

Retained endpoint qualifiers distinguish tested constructs, conditional assemblies, metal use and genetic complementation. CP12 binding is separate from direct enzyme inhibition. Aldolase activity associations retain current source links and primary cleavage direction; PCC6803 preparations, current Kazusa accessions and short N-terminal matches do not establish full-sequence or culture equivalence.

### Native and generated agreement

representation: supported. Targets: MetaCyc:CALVIN-PWY.

The final maintained page and KGX export preserve all 116 target edges, all 53 declared coefficients, exact evidence, endpoint qualifiers and reference metadata. Every final projection change was inspected. These representation checks do not close the separately stated scientific gaps.

### Corrected reaction and annotation scope

evidence: supported. Targets: MetaCyc:CALVIN-PWY.

The 116-edge candidate preserves the complete 13-reaction cycle, all 48 material roles and 19 directed handoffs. Two unverified aldolase complex memberships and two exact mappings are withheld. Four activity associations use inspected current UniProt BioCyc links, MetaCyc22.5 activity frames and primary gene-specific cleavage assays, with preparation-specific oligomeric observations kept in qualifiers. Historical source recovery is not claimed; current annotation links, cleavage assays and preparation-level oligomer observations remain distinct.

## Findings

### aldolase-source-recovery: Recover the historical aldolase complex and accession sources

major / resolved / confirmed; issue key: calvin-cycle-20261213-aldolase-source-recovery.

The maintained graph withholds the two unsupported historical aldolase complexes, their membership assertions and two exact mappings. Four activity associations are scoped to inspected current annotation links, older activity frames and primary cleavage assays. The four original historical bodies remain unrecovered.

Disposition: The applied native graph and verified final exports remove the unsupported dependency on unrecovered historical identifiers and ground the retained activity scope in inspected replacements. This does not claim recovery of the historical bodies or exact experimental full-sequence equivalence.

## Recommended Actions And Acceptance Checks

### recover-aldolase-sources

Recover and inspect the four exact historical bodies or a current authoritative replacement; reconcile components, coefficients, enzyme links and UniProt accessions before treating these edges and mappings as fully verified.

- Retain the historical hashes and acquisition failures.
- Inspect exact complex component coefficients and monomer accession links with strain scope.
- Update dependent edges and mappings through native curation history; rerun required gates and scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Selected Rhea142, MetaCyc22.5 and current UniProt sources; historical MetaCyc27 gaps distinguished; baseline-record-reading-receipt.json; native-scientific-reading-receipt.json; rhea-directed-material-roles.json; sequence-bridge-checks.json; chemical-balance-checks.json | supports | The complete thirteen-reaction Calvin cycle retains all forty-eight material roles and nineteen directed handoffs. Two unverified historical aldolase complex memberships and two exact mappings are withheld. Four activity associations use inspected current UniProt BioCyc links, MetaCyc22.5 activity frames and source-scoped gene-specific cleavage assays. The four historical MetaCyc27 bodies remain unrecovered. |
| primary | https://pubmed.ncbi.nlm.nih.gov/24286336/; https://pubmed.ncbi.nlm.nih.gov/36330266/; Target-specific PMID reading receipts; CP12 supplement and RCSB construct alignment; exact edge locators | supports | Selected Calvin-cycle primary evidence includes CP12 and FBP/SBPase construct checks, bounded Gap2 evidence, and transformed aldolase/RPE text. Assay, construct, metal and assembly limitations remain explicit; the unavailable historical aldolase database objects are a separate provenance gap. |
| projection | data/pathways/calvin-cycle.yaml; pages/records/MetaCyc_CALVIN-PWY.html; Complete maintained graph and generated projection, reconstructed from the fully read private projection plus every final residual change; final-projection-reading.json and final-projection-checks.json. | supports | The final maintained page and KGX export preserve all 116 target edges, all 53 declared coefficients, exact evidence, endpoint qualifiers and reference metadata. Every final projection change was inspected. These representation checks do not close the separately stated scientific gaps. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/calvin-cycle-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |
| followup | UniProtKB:Q55664; UniProtKB:P74309; MetaCyc:ENZRXN-163; MetaCyc:ENZRXN-164; MetaCyc:ENZRXN-165; MetaCyc:ENZRXN-166; PMID:12668779; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/calvin-aldolase-scope-followup/candidate-reading-receipt.json; SHA256 c3aae1d0e21a06ec7e377f6fc3ef09b3e66833d9b4de52ca12e86733e5483543 | supports | The 116-edge candidate preserves the complete 13-reaction cycle, all 48 material roles and 19 directed handoffs. Two unverified aldolase complex memberships and two exact mappings are withheld. Four activity associations use inspected current UniProt BioCyc links, MetaCyc22.5 activity frames and primary gene-specific cleavage assays, with preparation-specific oligomeric observations kept in qualifiers. Historical source recovery is not claimed; current annotation links, cleavage assays and preparation-level oligomer observations remain distinct. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Final assessment requires maintained application, generated projection reading, required gates and full suite.
- MetaCyc27 CPLX-9465/CPLX-9466 and FBAASYN/FBABSYN exact accession bridges are historical assertions whose original bytes could not be re-fetched.
- The accessible MetaCyc22.5 mirror names aldolase monomers in the activity frames and cannot verify the newer complexes or accession mappings.
- Gap2 full methods remain unavailable; aldolase and RPE main text was read through provider transforms.
- Inferred metal occupancy, native transketolase accession equivalence, crystal-versus-solution RPE assembly and direct CP12 enzyme inhibition remain limited.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- The four historical MetaCyc27 bodies remain unrecovered. Their assertions are retained in prior history and the curation delta.
- Native PCC6803 preparations and current Kazusa accessions are separately scoped; gene matching and short N-terminal peptides do not prove full-sequence or culture equivalence.
- Primary oligomeric states are preparation-specific, and cleavage assays do not measure physiological cycle flux.
- Other inherited assay, metal, crystal-versus-solution assembly, Gap2 access and CP12 system-level regulation limits remain explicit.
- This successor assessment is bound to the applied native record, complete final projection reading, required checks and current canonical inspection. Historical source-access dates and predecessor finding links are preserved.
- Historical reviews remain immutable. Scientific uncertainties and unavailable evidence remain explicit; this review does not establish whole-corpus completion.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T120535Z-calvin-aldolase-scope-evidence-followup
kind: record
repository: CultureBotAI/PathwayMech
title: 'Microbial carbon assimilation: calvin-cycle'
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
summary: The 116-edge candidate preserves the complete 13-reaction cycle, all 48 material
  roles and 19 directed handoffs. Two unverified aldolase complex memberships and
  two exact mappings are withheld. Four activity associations use inspected current
  UniProt BioCyc links, MetaCyc22.5 activity frames and primary gene-specific cleavage
  assays, with preparation-specific oligomeric observations kept in qualifiers.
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
  - path: data/pathways/calvin-cycle.yaml
    sha256: 802c992037afecee66a562844ec24e2a51b862f136b6247f75804b2c479f758f
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 04a914058eed153260c681f4f131cb9aff7063693d7f36b18a4d088b01659ba9
    role: context
  - path: research/causal_graphs/2026-12-10/coordinated-primary-followups-curation.json
    sha256: 4ef21176855d1f313ea2f844ee31a3565f65deb455982609d65ed8b8569214c5
    role: context
  - path: reviews/structured/20261214T032932Z-calvin-cycle-causal-graph/review.yaml
    sha256: e6d341eff794d35701f2882608cac26fc4137195060b87f3fb2b1d16f1849755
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
- target_id: MetaCyc:CALVIN-PWY
  path: data/pathways/calvin-cycle.yaml
  label: Calvin-Benson-Bassham cycle
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/calvin-cycle.yaml
    role: maintained pathway record
scope:
  description: Complete maintained microbial pathway and final generated projection,
    with explicit successor finding history.
  selection: One exact target in the nineteen-record coordinated follow-up from the
    frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:CALVIN-PWY
checks:
- check_id: check-1
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:CALVIN-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-2
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:CALVIN-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-consolidation-preflight/kgx
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:CALVIN-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-4
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:CALVIN-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-5
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:CALVIN-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-6
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:CALVIN-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-7
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:CALVIN-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-8
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:CALVIN-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-9
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:CALVIN-PWY
  summary: Recorded repository-wide command exited zero; scientific support is assessed
    separately.
- check_id: check-10
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:CALVIN-PWY
  summary: ========== 8331 passed, 3 skipped, 12 warnings in 3192.07s (0:53:12) ===========
- check_id: check-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  target_ids:
  - MetaCyc:CALVIN-PWY
  summary: No whitespace errors.
evidence:
- evidence_id: native
  kind: database
  reference: Selected Rhea142, MetaCyc22.5 and current UniProt sources; historical
    MetaCyc27 gaps distinguished
  locator: baseline-record-reading-receipt.json; native-scientific-reading-receipt.json;
    rhea-directed-material-roles.json; sequence-bridge-checks.json; chemical-balance-checks.json
  summary: The complete thirteen-reaction Calvin cycle retains all forty-eight material
    roles and nineteen directed handoffs. Two unverified historical aldolase complex
    memberships and two exact mappings are withheld. Four activity associations use
    inspected current UniProt BioCyc links, MetaCyc22.5 activity frames and source-scoped
    gene-specific cleavage assays. The four historical MetaCyc27 bodies remain unrecovered.
  accessed_at: '2026-12-14T01:52:20.031013Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/24286336/; https://pubmed.ncbi.nlm.nih.gov/36330266/
  locator: Target-specific PMID reading receipts; CP12 supplement and RCSB construct
    alignment; exact edge locators
  summary: Selected Calvin-cycle primary evidence includes CP12 and FBP/SBPase construct
    checks, bounded Gap2 evidence, and transformed aldolase/RPE text. Assay, construct,
    metal and assembly limitations remain explicit; the unavailable historical aldolase
    database objects are a separate provenance gap.
  accessed_at: '2026-12-14T03:29:32Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/calvin-cycle.yaml; pages/records/MetaCyc_CALVIN-PWY.html
  locator: Complete maintained graph and generated projection, reconstructed from
    the fully read private projection plus every final residual change; final-projection-reading.json
    and final-projection-checks.json.
  accessed_at: '2026-12-14T10:06:01.624306Z'
  support: supports
  summary: The final maintained page and KGX export preserve all 116 target edges,
    all 53 declared coefficients, exact evidence, endpoint qualifiers and reference
    metadata. Every final projection change was inspected. These representation checks
    do not close the separately stated scientific gaps.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/calvin-cycle-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-14T03:29:32Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
- evidence_id: followup
  kind: record_content
  reference: UniProtKB:Q55664; UniProtKB:P74309; MetaCyc:ENZRXN-163; MetaCyc:ENZRXN-164;
    MetaCyc:ENZRXN-165; MetaCyc:ENZRXN-166; PMID:12668779
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/calvin-aldolase-scope-followup/candidate-reading-receipt.json;
    SHA256 c3aae1d0e21a06ec7e377f6fc3ef09b3e66833d9b4de52ca12e86733e5483543
  accessed_at: '2026-12-14T01:52:20.031013Z'
  support: supports
  summary: The 116-edge candidate preserves the complete 13-reaction cycle, all 48
    material roles and 19 directed handoffs. Two unverified aldolase complex memberships
    and two exact mappings are withheld. Four activity associations use inspected
    current UniProt BioCyc links, MetaCyc22.5 activity frames and primary gene-specific
    cleavage assays, with preparation-specific oligomeric observations kept in qualifiers.
    Historical source recovery is not claimed; current annotation links, cleavage
    assays and preparation-level oligomer observations remain distinct.
assessments:
- assessment_id: reaction-roles
  area: graph
  topic: Directed chemistry and assembly scope
  outcome: supported
  summary: Thirteen local reactions and 116 edges preserve all 48 material coefficients
    and 19 directed handoffs. Five retained assembly coefficients remain source-specific
    after withholding two unsupported aldolase membership assertions; primary aldolase
    oligomer observations remain preparation qualifiers. Formal balance does not establish
    physiological flux.
  evidence_ids:
  - native
  - primary
  target_ids:
  - MetaCyc:CALVIN-PWY
- assessment_id: preparation-scope
  area: evidence
  topic: Experimental preparations and source scope
  outcome: supported
  summary: Retained endpoint qualifiers distinguish tested constructs, conditional
    assemblies, metal use and genetic complementation. CP12 binding is separate from
    direct enzyme inhibition. Aldolase activity associations retain current source
    links and primary cleavage direction; PCC6803 preparations, current Kazusa accessions
    and short N-terminal matches do not establish full-sequence or culture equivalence.
  evidence_ids:
  - native
  - primary
  target_ids:
  - MetaCyc:CALVIN-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The final maintained page and KGX export preserve all 116 target edges,
    all 53 declared coefficients, exact evidence, endpoint qualifiers and reference
    metadata. Every final projection change was inspected. These representation checks
    do not close the separately stated scientific gaps.
  target_ids:
  - MetaCyc:CALVIN-PWY
  evidence_ids:
  - projection
- assessment_id: followup
  area: evidence
  topic: Corrected reaction and annotation scope
  outcome: supported
  summary: The 116-edge candidate preserves the complete 13-reaction cycle, all 48
    material roles and 19 directed handoffs. Two unverified aldolase complex memberships
    and two exact mappings are withheld. Four activity associations use inspected
    current UniProt BioCyc links, MetaCyc22.5 activity frames and primary gene-specific
    cleavage assays, with preparation-specific oligomeric observations kept in qualifiers.
    Historical source recovery is not claimed; current annotation links, cleavage
    assays and preparation-level oligomer observations remain distinct.
  evidence_ids:
  - followup
  target_ids:
  - MetaCyc:CALVIN-PWY
findings:
- finding_id: aldolase-source-recovery
  issue_key: calvin-cycle-20261213-aldolase-source-recovery
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Recover the historical aldolase complex and accession sources
  description: The maintained graph withholds the two unsupported historical aldolase
    complexes, their membership assertions and two exact mappings. Four activity associations
    are scoped to inspected current annotation links, older activity frames and primary
    cleavage assays. The four original historical bodies remain unrecovered.
  target_ids:
  - MetaCyc:CALVIN-PWY
  field_paths:
  - source_mappings[4]
  - source_mappings[5]
  - mechanistic_edges[calvin-edge-085]
  - mechanistic_edges[calvin-edge-086]
  - mechanistic_edges[calvin-edge-092]
  - mechanistic_edges[calvin-edge-093]
  - mechanistic_edges[calvin-edge-094]
  - mechanistic_edges[calvin-edge-095]
  evidence_ids:
  - native
  - primary
  - followup
  - projection
  normalization_reason: Unavailable source bytes are not replaced with older frames
    that do not contain the claimed assertion.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/calvin-cycle.yaml
    role: maintained pathway record
  disposition_reason: The applied native graph and verified final exports remove the
    unsupported dependency on unrecovered historical identifiers and ground the retained
    activity scope in inspected replacements. This does not claim recovery of the
    historical bodies or exact experimental full-sequence equivalence.
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T032932Z-calvin-cycle-causal-graph
    finding_id: aldolase-source-recovery
actions:
- action_id: recover-aldolase-sources
  description: Recover and inspect the four exact historical bodies or a current authoritative
    replacement; reconcile components, coefficients, enzyme links and UniProt accessions
    before treating these edges and mappings as fully verified.
  finding_ids:
  - aldolase-source-recovery
  target_ids:
  - MetaCyc:CALVIN-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/calvin-cycle.yaml
    role: maintained pathway record
  acceptance_checks:
  - Retain the historical hashes and acquisition failures.
  - Inspect exact complex component coefficients and monomer accession links with
    strain scope.
  - Update dependent edges and mappings through native curation history; rerun required
    gates and scientific review.
limitations:
- Agent self-review, not independent or human approval.
- Final assessment requires maintained application, generated projection reading,
  required gates and full suite.
- MetaCyc27 CPLX-9465/CPLX-9466 and FBAASYN/FBABSYN exact accession bridges are historical
  assertions whose original bytes could not be re-fetched.
- The accessible MetaCyc22.5 mirror names aldolase monomers in the activity frames
  and cannot verify the newer complexes or accession mappings.
- Gap2 full methods remain unavailable; aldolase and RPE main text was read through
  provider transforms.
- Inferred metal occupancy, native transketolase accession equivalence, crystal-versus-solution
  RPE assembly and direct CP12 enzyme inhibition remain limited.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- The four historical MetaCyc27 bodies remain unrecovered. Their assertions are retained
  in prior history and the curation delta.
- Native PCC6803 preparations and current Kazusa accessions are separately scoped;
  gene matching and short N-terminal peptides do not prove full-sequence or culture
  equivalence.
- Primary oligomeric states are preparation-specific, and cleavage assays do not measure
  physiological cycle flux.
- Other inherited assay, metal, crystal-versus-solution assembly, Gap2 access and
  CP12 system-level regulation limits remain explicit.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261214T032932Z-calvin-cycle-causal-graph
  relationship: Successor observation of the complete updated target; all predecessor
    findings have explicit linked observations and immutable history is preserved.
notes:
- This successor assessment is bound to the applied native record, complete final
  projection reading, required checks and current canonical inspection. Historical
  source-access dates and predecessor finding links are preserved.
- Historical reviews remain immutable. Scientific uncertainties and unavailable evidence
  remain explicit; this review does not establish whole-corpus completion.
```
