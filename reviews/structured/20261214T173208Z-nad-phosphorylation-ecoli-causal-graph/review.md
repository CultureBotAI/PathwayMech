# Scientific self-review of NAD phosphorylation and dephosphorylation

- Review: 20261214T173208Z-nad-phosphorylation-ecoli-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T16:24:57Z
- Finished UTC: 2026-12-14T17:32:08Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 104-edge graph has source-scoped improvements, but 10 historical reference bodies remain unrecovered. Nineteen material-role and six assembly coefficients are explicit. Proton transport preserves the two membrane sides. PntAB and SthA carry distinct reactions and preparations, while CysQ/PhoA assays do not identify the physiological NADP phosphatase.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d2df9bf535f5853fdc6835265f0e3ba23c949af2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:NADPHOS-DEPHOS-PWY | data/pathways/nad-phosphorylation-and-dephosphorylation.yaml | maintained | NAD phosphorylation and dephosphorylation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | ========== 8341 passed, 3 skipped, 22 warnings in 3272.53s (0:54:32) =========== |
| just lint | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | One existing Nac mapping locator refreshed; all fifteen mapping identities and all unrelated export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch119/kgx | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | All 104 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reaction chemistry and biological scope

graph: supported. Targets: MetaCyc:NADPHOS-DEPHOS-PWY.

Nineteen material-role and six assembly coefficients are explicit. Proton transport preserves the two membrane sides. PntAB and SthA carry distinct reactions and preparations, while CysQ/PhoA assays do not identify the physiological NADP phosphatase.

### Historical evidence recovery

evidence: unknown. Targets: MetaCyc:NADPHOS-DEPHOS-PWY.

Historical source bindings remain provisional: DOI:10.1099/mic.0.000346, EcoCyc:REG0-15526, EcoCyc:REG0-15529, EcoCyc:REG0-15570, EcoCyc:REG0-14088, EcoCyc:REG0-14089, EcoCyc:REG0-14101, EcoCyc:REG0-14102, EcoCyc:REG0-14103, PathBank:SMP0002093. Access failure does not establish that their prior assertions are false; their full bodies were not verified in this pass.

### Recovered transhydrogenase physiology study

evidence: supported. Targets: MetaCyc:NADPHOS-DEPHOS-PWY.

The PMID14660605 original-body gap is closed. Its MG1655 marker-free deletions differ from the 2001 W3110-derived pgi insertion study. Model-derived NADPH contributions, crude-extract activity and semiquantitative transcript measurements retain separate scopes. Ten other historical reference bodies remain unrecovered.

### Native and generated agreement

representation: supported. Targets: MetaCyc:NADPHOS-DEPHOS-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### historical-source-gaps: Recover or replace the unresolved historical evidence bodies

major / open / confirmed; issue key: nad-phosphorylation-ecoli-20261213-source-recovery.

Historical source bindings remain provisional: DOI:10.1099/mic.0.000346, EcoCyc:REG0-15526, EcoCyc:REG0-15529, EcoCyc:REG0-15570, EcoCyc:REG0-14088, EcoCyc:REG0-14089, EcoCyc:REG0-14101, EcoCyc:REG0-14102, EcoCyc:REG0-14103, PathBank:SMP0002093. Access failure does not establish that their prior assertions are false; their full bodies were not verified in this pass.

## Recommended Actions And Acceptance Checks

### resolve-source-gaps

Recover and inspect the enumerated original sources or authoritative replacements, then reconcile every dependent assertion. Retain true biological uncertainties and construct/strain distinctions.

- Verify selected original identity, version and source locations rather than assuming equivalent bytes.
- Do not infer physiological flux or direct binding from an isolated enzyme assay or expression response.
- Apply supported corrections through native history, run required gates, read generated projections and save a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Selected native MetaCyc/EcoCyc frames; UniProt/Gene; Rhea142; ChEBI255; selected-source-files.json; native-core-reading-receipt.json; protein-biological-reading-receipt.json; gene-identity-reading.json | supports | Exact selected source identities, native fields, protein chains and gene scope inspected; historical source versions distinguished. |
| chemistry | MetaCyc:NADPHOS-DEPHOS-PWY; formal-chemistry-proof.json; material-draft-checks.json; rhea-reading-receipt.json; chemical-authority-reading-receipt.json | supports | Nineteen material-role and six assembly coefficients are explicit. Proton transport preserves the two membrane sides. PntAB and SthA carry distinct reactions and preparations, while CysQ/PhoA assays do not identify the physiological NADP phosphatase. |
| primary | PMID:11488932,21545646,17616624,24699140,28061857,3025169,35933012; primary-reading-progress.json; selected-pdf-reading-receipt.json; supplement-raw-cell-proof.json; exact evidence source locations; nadk1987-recovery/full-reading-receipt.json; cloud-supplement-recovery/reading-receipt.json | supports | Publisher NadK2001 and SthA2011 PDFs and selected figure/table pixels support two new feedback edges and five corrected protocol-dependent metal effects. ArcA publisher supplement rows and Nac/CsiR original spreadsheets were inspected; Nac binding/expression and potentially indirect CsiR responses remain distinct. The transcription2016 supplementary original remains unavailable. The complete 2004 transhydrogenase paper was subsequently recovered and read, with MG1655 genotype and model-derived flux scope retained. The complete1987 NadK article was recovered as five original PMC scans, independently read and bound; its nonhomogeneous preparation remains distinct from the2001 enzyme. The exact2022 supplementary original was recovered and matched to its historical hash; full tables/captions and Figure4 pixels confirm the adenylate and salt assertions with separate construct baselines. |
| source-gap | Bounded source recovery via literature CLI, LBNL full-text access, publisher endpoints and retained workspace originals; draft-report.json unrecovered_historical_sources; source-refresh-summary.json; selected acquisition receipts | supports | Historical source bindings remain provisional: DOI:10.1099/mic.0.000346, EcoCyc:REG0-15526, EcoCyc:REG0-15529, EcoCyc:REG0-15570, EcoCyc:REG0-14088, EcoCyc:REG0-14089, EcoCyc:REG0-14101, EcoCyc:REG0-14102, EcoCyc:REG0-14103, PathBank:SMP0002093. Access failure does not establish that their prior assertions are false; their full bodies were not verified in this pass. |
| primary-2004-recovered | PMID:14660605; DOI:10.1074/jbc.M311657200; Publisher article pp6613–6619, Table I, Figures1–7 and full Methods; PDF SHA256 025c0ec5a5a9f50e379ba4acf12e68f4c709d4691f477f728fc6e14449cc5e34; transhydrogenase2004-followup/original-reading.json | supports | The complete publisher PDF was read from a public mirror, distinct from the metadata-only ETH catalog. MG1655 deletion phenotypes and modeled carbon flux support condition-specific transhydrogenase roles; no direct intracellular redox measurement or NADPH-binding regulatory mechanism is established. The selected object and catalog are locally verified; Drive publication is pending. |
| projection | data/pathways/nad-phosphorylation-and-dephosphorylation.yaml; pages/records/MetaCyc_NADPHOS-DEPHOS-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 104 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/nad-phosphorylation-ecoli-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Periplasmic PhoA activity and CysQ NADP phosphatase assays do not establish the physiological cytosolic dephosphorylation route.
- The 2011 SthA metal effects depend on assay/preincubation protocol; adenylate table/prose order conflicts and substrate/product-inhibition terminology remain explicit.
- FLAG-Nac binding and expression support condition-qualified target regulation; CsiR pntA/pntB changes are potentially indirect.
- Lrp2019 native regulatory frames and the transcription2016 supplementary original remain unrecovered. Primary abstracts and old review assertions do not substitute for a full new reading.
- Historical source bindings remain provisional: DOI:10.1099/mic.0.000346, EcoCyc:REG0-15526, EcoCyc:REG0-15529, EcoCyc:REG0-15570, EcoCyc:REG0-14088, EcoCyc:REG0-14089, EcoCyc:REG0-14101, EcoCyc:REG0-14102, EcoCyc:REG0-14103, PathBank:SMP0002093. Access failure does not establish that their prior assertions are false; their full bodies were not verified in this pass.
- The 2004 flux shares are model-derived, plasmid rescue is reported with data not shown, and transcript associations do not identify a direct NADPH-sensing regulatory mechanism. This source does not identify the physiological NADP phosphatase.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Add one MG material handoff and two preparation-qualified NadK feedback edges. Correct five SthA metal inhibition claims, add19 material and6 assembly coefficients, refresh selected source bindings and one Nac mapping locator, and retain 13 unrecovered historical reference bodies after recovery of the complete 2004 transhydrogenase paper.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T173208Z-nad-phosphorylation-ecoli-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of NAD phosphorylation and dephosphorylation
started_at: '2026-12-14T16:24:57Z'
finished_at: '2026-12-14T17:32:08Z'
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
summary: The 104-edge graph has source-scoped improvements, but 10 historical reference
  bodies remain unrecovered. Nineteen material-role and six assembly coefficients
  are explicit. Proton transport preserves the two membrane sides. PntAB and SthA
  carry distinct reactions and preparations, while CysQ/PhoA assays do not identify
  the physiological NADP phosphatase.
source:
  git_revision: d2df9bf535f5853fdc6835265f0e3ba23c949af2
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 49621e6342ab2be09c45166e21287ecf8878b9b51d3d7844be96643e47c9fde4
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: aa90b69c0967e1f414910de940147bf324bcbb65cd03d685810b395824ed9858
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 2c1b4ebb3acd3f662de93b9a25fe5553cea05808049f279dcdcf6cdd14180064
    role: context
  - path: data/pathways/nad-phosphorylation-and-dephosphorylation.yaml
    sha256: 63e3ea9cb0ea12ea925e70c00f6e4daa3c7734b2bbfab338a9eaf066ab64e685
    role: target
  - path: research/causal_graphs/2026-12-10/hundred-and-nineteenth-batch-authority-additions.json
    sha256: ef1f7a20f7ab4d0b2e33181f06a76d674a660689711d2521a036a8847290d3b2
    role: context
  - path: research/causal_graphs/2026-12-10/nad-phosphorylation-ecoli-sources.json
    sha256: dbc03d19aa3180458019b979ad418cdd3073bdc993243b00839cb2b09d38d551
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 3eef4b6b8ed55f6ed6f021abb4328084d1cc45a408f9d9f9badb2314151668ff
    role: context
targets:
- target_id: MetaCyc:NADPHOS-DEPHOS-PWY
  path: data/pathways/nad-phosphorylation-and-dephosphorylation.yaml
  label: NAD phosphorylation and dephosphorylation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nad-phosphorylation-and-dephosphorylation.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8341 passed, 3 skipped, 22 warnings in 3272.53s (0:54:32) ===========
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: One existing Nac mapping locator refreshed; all fifteen mapping identities
    and all unrelated export rows preserved.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch119/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch119/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 104 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
evidence:
- evidence_id: native
  kind: database
  reference: Selected native MetaCyc/EcoCyc frames; UniProt/Gene; Rhea142; ChEBI255
  locator: selected-source-files.json; native-core-reading-receipt.json; protein-biological-reading-receipt.json;
    gene-identity-reading.json
  summary: Exact selected source identities, native fields, protein chains and gene
    scope inspected; historical source versions distinguished.
  accessed_at: '2026-12-14T17:32:08Z'
  support: supports
- evidence_id: chemistry
  kind: record_content
  reference: MetaCyc:NADPHOS-DEPHOS-PWY
  locator: formal-chemistry-proof.json; material-draft-checks.json; rhea-reading-receipt.json;
    chemical-authority-reading-receipt.json
  summary: Nineteen material-role and six assembly coefficients are explicit. Proton
    transport preserves the two membrane sides. PntAB and SthA carry distinct reactions
    and preparations, while CysQ/PhoA assays do not identify the physiological NADP
    phosphatase.
  accessed_at: '2026-12-14T17:32:08Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:11488932,21545646,17616624,24699140,28061857,3025169,35933012
  locator: primary-reading-progress.json; selected-pdf-reading-receipt.json; supplement-raw-cell-proof.json;
    exact evidence source locations; nadk1987-recovery/full-reading-receipt.json;
    cloud-supplement-recovery/reading-receipt.json
  summary: Publisher NadK2001 and SthA2011 PDFs and selected figure/table pixels support
    two new feedback edges and five corrected protocol-dependent metal effects. ArcA
    publisher supplement rows and Nac/CsiR original spreadsheets were inspected; Nac
    binding/expression and potentially indirect CsiR responses remain distinct. The
    transcription2016 supplementary original remains unavailable. The complete 2004
    transhydrogenase paper was subsequently recovered and read, with MG1655 genotype
    and model-derived flux scope retained. The complete1987 NadK article was recovered
    as five original PMC scans, independently read and bound; its nonhomogeneous preparation
    remains distinct from the2001 enzyme. The exact2022 supplementary original was
    recovered and matched to its historical hash; full tables/captions and Figure4
    pixels confirm the adenylate and salt assertions with separate construct baselines.
  accessed_at: '2026-12-14T17:32:08Z'
  support: supports
- evidence_id: source-gap
  kind: search
  reference: Bounded source recovery via literature CLI, LBNL full-text access, publisher
    endpoints and retained workspace originals
  locator: draft-report.json unrecovered_historical_sources; source-refresh-summary.json;
    selected acquisition receipts
  summary: 'Historical source bindings remain provisional: DOI:10.1099/mic.0.000346,
    EcoCyc:REG0-15526, EcoCyc:REG0-15529, EcoCyc:REG0-15570, EcoCyc:REG0-14088, EcoCyc:REG0-14089,
    EcoCyc:REG0-14101, EcoCyc:REG0-14102, EcoCyc:REG0-14103, PathBank:SMP0002093.
    Access failure does not establish that their prior assertions are false; their
    full bodies were not verified in this pass.'
  search_scope: Recovery was bounded to DOI:10.1099/mic.0.000346, EcoCyc:REG0-15526,
    REG0-15529, REG0-15570, REG0-14088, REG0-14089, REG0-14101, REG0-14102, REG0-14103
    and PathBank:SMP0002093 for the selected E. coli NAD phosphorylation record, using
    literature CLI catalog/get, inspected LBNL full-text access routes, publisher
    endpoints and retained workspace originals. Local absence checks included hidden
    and ignored inputs. Failed retrieval does not establish global unavailability
    or falsity of the historical assertions.
  accessed_at: '2026-12-14T17:32:08Z'
  support: supports
- evidence_id: primary-2004-recovered
  kind: primary_source
  reference: PMID:14660605; DOI:10.1074/jbc.M311657200
  locator: Publisher article pp6613–6619, Table I, Figures1–7 and full Methods; PDF
    SHA256 025c0ec5a5a9f50e379ba4acf12e68f4c709d4691f477f728fc6e14449cc5e34; transhydrogenase2004-followup/original-reading.json
  accessed_at: '2026-12-14T14:45:20Z'
  summary: The complete publisher PDF was read from a public mirror, distinct from
    the metadata-only ETH catalog. MG1655 deletion phenotypes and modeled carbon flux
    support condition-specific transhydrogenase roles; no direct intracellular redox
    measurement or NADPH-binding regulatory mechanism is established. The selected
    object and catalog are locally verified; Drive publication is pending.
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/nad-phosphorylation-and-dephosphorylation.yaml; pages/records/MetaCyc_NADPHOS-DEPHOS-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T17:32:08Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 104 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/nad-phosphorylation-ecoli-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-14T17:32:08Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: roles
  area: graph
  topic: Reaction chemistry and biological scope
  outcome: supported
  summary: Nineteen material-role and six assembly coefficients are explicit. Proton
    transport preserves the two membrane sides. PntAB and SthA carry distinct reactions
    and preparations, while CysQ/PhoA assays do not identify the physiological NADP
    phosphatase.
  evidence_ids:
  - native
  - chemistry
  - primary
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
- assessment_id: source-coverage
  area: evidence
  topic: Historical evidence recovery
  outcome: unknown
  summary: 'Historical source bindings remain provisional: DOI:10.1099/mic.0.000346,
    EcoCyc:REG0-15526, EcoCyc:REG0-15529, EcoCyc:REG0-15570, EcoCyc:REG0-14088, EcoCyc:REG0-14089,
    EcoCyc:REG0-14101, EcoCyc:REG0-14102, EcoCyc:REG0-14103, PathBank:SMP0002093.
    Access failure does not establish that their prior assertions are false; their
    full bodies were not verified in this pass.'
  evidence_ids:
  - source-gap
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
- assessment_id: historical-2004-recovery
  area: evidence
  topic: Recovered transhydrogenase physiology study
  outcome: supported
  summary: The PMID14660605 original-body gap is closed. Its MG1655 marker-free deletions
    differ from the 2001 W3110-derived pgi insertion study. Model-derived NADPH contributions,
    crude-extract activity and semiquantitative transcript measurements retain separate
    scopes. Ten other historical reference bodies remain unrecovered.
  evidence_ids:
  - primary-2004-recovered
  - source-gap
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
  evidence_ids:
  - projection
findings:
- finding_id: historical-source-gaps
  issue_key: nad-phosphorylation-ecoli-20261213-source-recovery
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Recover or replace the unresolved historical evidence bodies
  description: 'Historical source bindings remain provisional: DOI:10.1099/mic.0.000346,
    EcoCyc:REG0-15526, EcoCyc:REG0-15529, EcoCyc:REG0-15570, EcoCyc:REG0-14088, EcoCyc:REG0-14089,
    EcoCyc:REG0-14101, EcoCyc:REG0-14102, EcoCyc:REG0-14103, PathBank:SMP0002093.
    Access failure does not establish that their prior assertions are false; their
    full bodies were not verified in this pass.'
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nad-phosphorylation-and-dephosphorylation.yaml
    role: maintained pathway record
  field_paths:
  - references
  - mechanistic_edges
  - description
  evidence_ids:
  - source-gap
  - primary
  normalization_reason: Recovered sources support the scoped changes; uninspected
    historical bodies cannot establish a complete new scientific pass.
actions:
- action_id: resolve-source-gaps
  description: Recover and inspect the enumerated original sources or authoritative
    replacements, then reconcile every dependent assertion. Retain true biological
    uncertainties and construct/strain distinctions.
  finding_ids:
  - historical-source-gaps
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nad-phosphorylation-and-dephosphorylation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify selected original identity, version and source locations rather than assuming
    equivalent bytes.
  - Do not infer physiological flux or direct binding from an isolated enzyme assay
    or expression response.
  - Apply supported corrections through native history, run required gates, read generated
    projections and save a successor scientific assessment.
limitations:
- Agent self-review, not independent or human approval.
- Periplasmic PhoA activity and CysQ NADP phosphatase assays do not establish the
  physiological cytosolic dephosphorylation route.
- The 2011 SthA metal effects depend on assay/preincubation protocol; adenylate table/prose
  order conflicts and substrate/product-inhibition terminology remain explicit.
- FLAG-Nac binding and expression support condition-qualified target regulation; CsiR
  pntA/pntB changes are potentially indirect.
- Lrp2019 native regulatory frames and the transcription2016 supplementary original
  remain unrecovered. Primary abstracts and old review assertions do not substitute
  for a full new reading.
- 'Historical source bindings remain provisional: DOI:10.1099/mic.0.000346, EcoCyc:REG0-15526,
  EcoCyc:REG0-15529, EcoCyc:REG0-15570, EcoCyc:REG0-14088, EcoCyc:REG0-14089, EcoCyc:REG0-14101,
  EcoCyc:REG0-14102, EcoCyc:REG0-14103, PathBank:SMP0002093. Access failure does not
  establish that their prior assertions are false; their full bodies were not verified
  in this pass.'
- The 2004 flux shares are model-derived, plasmid rescue is reported with data not
  shown, and transcript associations do not identify a direct NADPH-sensing regulatory
  mechanism. This source does not identify the physiological NADP phosphatase.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Add one MG material handoff
  and two preparation-qualified NadK feedback edges. Correct five SthA metal inhibition
  claims, add19 material and6 assembly coefficients, refresh selected source bindings
  and one Nac mapping locator, and retain 13 unrecovered historical reference bodies
  after recovery of the complete 2004 transhydrogenase paper.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
native_verdict: evidence_limited
```
