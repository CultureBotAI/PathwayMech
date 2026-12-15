# Scientific successor review of NAD phosphorylation and dephosphorylation

- Review: 20261215T011152Z-nad-primary-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T01:11:45.802689Z
- Finished UTC: 2026-12-15T01:11:52.320725Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 104-edge E. coli graph gains distinct 2001 UdhA preparation and metabolic-context evidence. The previously integrated 2004 study remains separately attributed. Ten enumerated historical source bodies and the physiological NADP phosphatase remain unresolved.

## Scope And Provenance

Complete current microbial record and generated projection; source-specific followup and explicit predecessor finding reassessment.

Selection: One exact record from the thirteen applied primary-evidence followups.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 825efba96231630de7b4173074d13bceb224ada7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:NADPHOS-DEPHOS-PWY | data/pathways/nad-phosphorylation-and-dephosphorylation.yaml | maintained | NAD phosphorylation and dephosphorylation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just sssom-export | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/kgx | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just lint | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just validate-strict | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just validate-history | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just check-pages | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just validate | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just test | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | 8344 passed, 3 skipped, 22 warnings in 2449.30s (0:40:49) |
| git diff --check | passed | True | MetaCyc:NADPHOS-DEPHOS-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Current microbial pathway and source-scoped causal representation

graph: supported. Targets: MetaCyc:NADPHOS-DEPHOS-PWY.

The 104-edge E. coli graph gains distinct 2001 UdhA preparation and metabolic-context evidence. The previously integrated 2004 study remains separately attributed. Ten enumerated historical source bodies and the physiological NADP phosphatase remain unresolved.

### Followup experiments, identity and preparation limits

evidence: supported. Targets: MetaCyc:NADPHOS-DEPHOS-PWY.

The 2001 original adds UdhA preparation and metabolic-context evidence. Already integrated 2004 evidence remains separately attributed and is not counted as newly recovered.

### Finding disposition and remaining scientific limits

completeness: concern. Targets: MetaCyc:NADPHOS-DEPHOS-PWY.

Continue the ten enumerated historical-source gaps. The new UdhA paper does not verify the absent EcoCyc regulatory objects, PathBank body, or unrelated historical article.

### Native and generated agreement

representation: supported. Targets: MetaCyc:NADPHOS-DEPHOS-PWY.

Complete final projection reading and all target edge comparisons preserve the current biological assertions and their qualifications.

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
| native | Selected native MetaCyc/EcoCyc frames; UniProt/Gene; Rhea142; ChEBI255; selected-source-files.json; native-core-reading-receipt.json; protein-biological-reading-receipt.json; gene-identity-reading.json | supports | Historical observation preserved from predecessor 20261214T173208Z-nad-phosphorylation-ecoli-causal-graph: Exact selected source identities, native fields, protein chains and gene scope inspected; historical source versions distinguished. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| chemistry | MetaCyc:NADPHOS-DEPHOS-PWY; formal-chemistry-proof.json; material-draft-checks.json; rhea-reading-receipt.json; chemical-authority-reading-receipt.json | supports | Historical observation preserved from predecessor 20261214T173208Z-nad-phosphorylation-ecoli-causal-graph: Nineteen material-role and six assembly coefficients are explicit. Proton transport preserves the two membrane sides. PntAB and SthA carry distinct reactions and preparations, while CysQ/PhoA assays do not identify the physiological NADP phosphatase. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| primary | PMID:11488932,21545646,17616624,24699140,28061857,3025169,35933012; primary-reading-progress.json; selected-pdf-reading-receipt.json; supplement-raw-cell-proof.json; exact evidence source locations; nadk1987-recovery/full-reading-receipt.json; cloud-supplement-recovery/reading-receipt.json | supports | Historical observation preserved from predecessor 20261214T173208Z-nad-phosphorylation-ecoli-causal-graph: Publisher NadK2001 and SthA2011 PDFs and selected figure/table pixels support two new feedback edges and five corrected protocol-dependent metal effects. ArcA publisher supplement rows and Nac/CsiR original spreadsheets were inspected; Nac binding/expression and potentially indirect CsiR responses remain distinct. The transcription2016 supplementary original remains unavailable. The complete 2004 transhydrogenase paper was subsequently recovered and read, with MG1655 genotype and model-derived flux scope retained. The complete1987 NadK article was recovered as five original PMC scans, independently read and bound; its nonhomogeneous preparation remains distinct from the2001 enzyme. The exact2022 supplementary original was recovered and matched to its historical hash; full tables/captions and Figure4 pixels confirm the adenylate and salt assertions with separate construct baselines. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| source-gap | Bounded source recovery via literature CLI, LBNL full-text access, publisher endpoints and retained workspace originals; draft-report.json unrecovered_historical_sources; source-refresh-summary.json; selected acquisition receipts | supports | Historical observation preserved from predecessor 20261214T173208Z-nad-phosphorylation-ecoli-causal-graph: Historical source bindings remain provisional: DOI:10.1099/mic.0.000346, EcoCyc:REG0-15526, EcoCyc:REG0-15529, EcoCyc:REG0-15570, EcoCyc:REG0-14088, EcoCyc:REG0-14089, EcoCyc:REG0-14101, EcoCyc:REG0-14102, EcoCyc:REG0-14103, PathBank:SMP0002093. Access failure does not establish that their prior assertions are false; their full bodies were not verified in this pass. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| primary-2004-recovered | PMID:14660605; DOI:10.1074/jbc.M311657200; Publisher article pp6613–6619, Table I, Figures1–7 and full Methods; PDF SHA256 025c0ec5a5a9f50e379ba4acf12e68f4c709d4691f477f728fc6e14449cc5e34; transhydrogenase2004-followup/original-reading.json | supports | Historical observation preserved from predecessor 20261214T173208Z-nad-phosphorylation-ecoli-causal-graph: The complete publisher PDF was read from a public mirror, distinct from the metadata-only ETH catalog. MG1655 deletion phenotypes and modeled carbon flux support condition-specific transhydrogenase roles; no direct intracellular redox measurement or NADPH-binding regulatory mechanism is established. The selected object and catalog are locally verified; Drive publication is pending. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| projection | data/pathways/nad-phosphorylation-and-dephosphorylation.yaml; pages/records/MetaCyc_NADPHOS-DEPHOS-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Historical observation preserved from predecessor 20261214T173208Z-nad-phosphorylation-ecoli-causal-graph: Complete target and generated semantic projection read; all 104 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/nad-phosphorylation-ecoli-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Historical observation preserved from predecessor 20261214T173208Z-nad-phosphorylation-ecoli-causal-graph: Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| current-native | data/pathways/nad-phosphorylation-and-dephosphorylation.yaml; Complete applied native record, including all participants, reactions, edge evidence, source references and qualifiers. | supports | The current record has 104 edges and 99 references. Exact final inputs were inspected; new claims retain the source and preparation limits documented in the current curation report. |
| current-followup | research/causal_graphs/2026-12-10/final-primary-followups-curation.json; The nad record, exact source-specific candidate and primary-evidence bindings; corresponding native edge and nested-mechanism evidence locators. | supports | The 2001 original adds UdhA preparation and metabolic-context evidence. Already integrated 2004 evidence remains separately attributed and is not counted as newly recovered. |
| current-projection | Final generated page and KGX export for MetaCyc:NADPHOS-DEPHOS-PWY; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/final-output-checks.json | supports | The full candidate projection and all final residual changes and new history were read. Final edge endpoints, predicates, coefficients, references, evidence and qualifiers agree with the native record. |
| predecessor-lineage | reviews/structured/20261214T173208Z-nad-phosphorylation-ecoli-causal-graph/review.yaml; Exact immutable predecessor and its linked finding history. | context_only | Continue the ten enumerated historical-source gaps. The new UdhA paper does not verify the absent EcoCyc regulatory objects, PathBank body, or unrelated historical article. |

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
- Inherited evidence entries retain their original inspection dates and describe predecessor observations. Current native and followup entries identify the changed representation; historical counts and access statements are not asserted as current facts.
- Continue the ten enumerated historical-source gaps. The new UdhA paper does not verify the absent EcoCyc regulatory objects, PathBank body, or unrelated historical article.
- The native correction and fresh full verification precede this assessment. This document does not establish independent approval or completion of the entire corpus.
- Saved review files still require complete reading before checkpoint finalization.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T011152Z-nad-primary-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of NAD phosphorylation and dephosphorylation
started_at: '2026-12-15T01:11:45.802689Z'
finished_at: '2026-12-15T01:11:52.320725Z'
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
summary: The 104-edge E. coli graph gains distinct 2001 UdhA preparation and metabolic-context
  evidence. The previously integrated 2004 study remains separately attributed. Ten
  enumerated historical source bodies and the physiological NADP phosphatase remain
  unresolved.
source:
  git_revision: 825efba96231630de7b4173074d13bceb224ada7
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: db56ff7ab31244928e68075cc7f43fbff4e1bae2a436459ab84ed878b4e26fac
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 9e62dcdfb3e1d9453bceecf37abbf5e9d9eeaab5582d6b8e05226c0aea42ea7e
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: d17d8449012eff692edff30ac44decb859bca9e4b961d6c96f9fe408e7d5612a
    role: context
  - path: data/pathways/nad-phosphorylation-and-dephosphorylation.yaml
    sha256: 94f4b3a07a1a5679012c548627e61643c8e95795cf619109bbd8fd9c77768085
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 04a914058eed153260c681f4f131cb9aff7063693d7f36b18a4d088b01659ba9
    role: context
  - path: research/causal_graphs/2026-12-10/final-primary-followups-curation.json
    sha256: 799cdff39608e9fae06eb062cb3ef6f364d7fac5f8b9e1cba72dacb225c69eeb
    role: context
  - path: reviews/structured/20261214T173208Z-nad-phosphorylation-ecoli-causal-graph/review.yaml
    sha256: 83ed042160a73ca18fe349f3447582a030fab444a30987a4da9a620c15238fa3
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: 2e45ba21ec5df6232a0675cc4e09e9442fd10abec7185bf55e842a296f2a3a64
    role: context
  - path: src/pathwaymech/reaction_mechanisms.py
    sha256: bb3b43f2ec8d7129f26faae8faeffd2311cda490ad380052c971323de12d26af
    role: context
  - path: src/pathwaymech/schema.py
    sha256: 2cccc606f5e21deacf581271dc542b15f9c46200a2ec5da259815d1a925cb3ed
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
  description: Complete current microbial record and generated projection; source-specific
    followup and explicit predecessor finding reassessment.
  selection: One exact record from the thirteen applied primary-evidence followups.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
checks:
- check_id: gate-1
  name: just render-pages
  command: just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/kgx
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8344 passed, 3 skipped, 22 warnings in 2449.30s (0:40:49)
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
- check_id: diff-check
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
  summary: 'Historical observation preserved from predecessor 20261214T173208Z-nad-phosphorylation-ecoli-causal-graph:
    Exact selected source identities, native fields, protein chains and gene scope
    inspected; historical source versions distinguished. The current followup assessment
    below supersedes any changed source availability, counts or mechanistic scope.'
  accessed_at: '2026-12-14T17:32:08Z'
  support: supports
- evidence_id: chemistry
  kind: record_content
  reference: MetaCyc:NADPHOS-DEPHOS-PWY
  locator: formal-chemistry-proof.json; material-draft-checks.json; rhea-reading-receipt.json;
    chemical-authority-reading-receipt.json
  summary: 'Historical observation preserved from predecessor 20261214T173208Z-nad-phosphorylation-ecoli-causal-graph:
    Nineteen material-role and six assembly coefficients are explicit. Proton transport
    preserves the two membrane sides. PntAB and SthA carry distinct reactions and
    preparations, while CysQ/PhoA assays do not identify the physiological NADP phosphatase.
    The current followup assessment below supersedes any changed source availability,
    counts or mechanistic scope.'
  accessed_at: '2026-12-14T17:32:08Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:11488932,21545646,17616624,24699140,28061857,3025169,35933012
  locator: primary-reading-progress.json; selected-pdf-reading-receipt.json; supplement-raw-cell-proof.json;
    exact evidence source locations; nadk1987-recovery/full-reading-receipt.json;
    cloud-supplement-recovery/reading-receipt.json
  summary: 'Historical observation preserved from predecessor 20261214T173208Z-nad-phosphorylation-ecoli-causal-graph:
    Publisher NadK2001 and SthA2011 PDFs and selected figure/table pixels support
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
    The current followup assessment below supersedes any changed source availability,
    counts or mechanistic scope.'
  accessed_at: '2026-12-14T17:32:08Z'
  support: supports
- evidence_id: source-gap
  kind: search
  reference: Bounded source recovery via literature CLI, LBNL full-text access, publisher
    endpoints and retained workspace originals
  locator: draft-report.json unrecovered_historical_sources; source-refresh-summary.json;
    selected acquisition receipts
  summary: 'Historical observation preserved from predecessor 20261214T173208Z-nad-phosphorylation-ecoli-causal-graph:
    Historical source bindings remain provisional: DOI:10.1099/mic.0.000346, EcoCyc:REG0-15526,
    EcoCyc:REG0-15529, EcoCyc:REG0-15570, EcoCyc:REG0-14088, EcoCyc:REG0-14089, EcoCyc:REG0-14101,
    EcoCyc:REG0-14102, EcoCyc:REG0-14103, PathBank:SMP0002093. Access failure does
    not establish that their prior assertions are false; their full bodies were not
    verified in this pass. The current followup assessment below supersedes any changed
    source availability, counts or mechanistic scope.'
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
  summary: 'Historical observation preserved from predecessor 20261214T173208Z-nad-phosphorylation-ecoli-causal-graph:
    The complete publisher PDF was read from a public mirror, distinct from the metadata-only
    ETH catalog. MG1655 deletion phenotypes and modeled carbon flux support condition-specific
    transhydrogenase roles; no direct intracellular redox measurement or NADPH-binding
    regulatory mechanism is established. The selected object and catalog are locally
    verified; Drive publication is pending. The current followup assessment below
    supersedes any changed source availability, counts or mechanistic scope.'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/nad-phosphorylation-and-dephosphorylation.yaml; pages/records/MetaCyc_NADPHOS-DEPHOS-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T17:32:08Z'
  support: supports
  summary: 'Historical observation preserved from predecessor 20261214T173208Z-nad-phosphorylation-ecoli-causal-graph:
    Complete target and generated semantic projection read; all 104 KGX edges compared
    against maintained endpoints, evidence arrays and construct qualifiers. The current
    followup assessment below supersedes any changed source availability, counts or
    mechanistic scope.'
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/nad-phosphorylation-ecoli-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-14T17:32:08Z'
  support: supports
  summary: 'Historical observation preserved from predecessor 20261214T173208Z-nad-phosphorylation-ecoli-causal-graph:
    Selected evidence files and truthful provenance are retained. A pending Drive
    publication is not claimed as shared availability. The current followup assessment
    below supersedes any changed source availability, counts or mechanistic scope.'
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
- evidence_id: current-native
  kind: record_content
  reference: data/pathways/nad-phosphorylation-and-dephosphorylation.yaml
  locator: Complete applied native record, including all participants, reactions,
    edge evidence, source references and qualifiers.
  accessed_at: '2026-12-15T01:11:52.320725Z'
  support: supports
  snapshot_sha256: 94f4b3a07a1a5679012c548627e61643c8e95795cf619109bbd8fd9c77768085
  summary: The current record has 104 edges and 99 references. Exact final inputs
    were inspected; new claims retain the source and preparation limits documented
    in the current curation report.
- evidence_id: current-followup
  kind: record_content
  reference: research/causal_graphs/2026-12-10/final-primary-followups-curation.json
  locator: The nad record, exact source-specific candidate and primary-evidence bindings;
    corresponding native edge and nested-mechanism evidence locators.
  accessed_at: '2026-12-15T01:11:52.320725Z'
  support: supports
  snapshot_sha256: 799cdff39608e9fae06eb062cb3ef6f364d7fac5f8b9e1cba72dacb225c69eeb
  summary: The 2001 original adds UdhA preparation and metabolic-context evidence.
    Already integrated 2004 evidence remains separately attributed and is not counted
    as newly recovered.
- evidence_id: current-projection
  kind: record_content
  reference: Final generated page and KGX export for MetaCyc:NADPHOS-DEPHOS-PWY
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/final-output-checks.json
  accessed_at: '2026-12-15T01:11:52.320725Z'
  support: supports
  summary: The full candidate projection and all final residual changes and new history
    were read. Final edge endpoints, predicates, coefficients, references, evidence
    and qualifiers agree with the native record.
- evidence_id: predecessor-lineage
  kind: record_content
  reference: reviews/structured/20261214T173208Z-nad-phosphorylation-ecoli-causal-graph/review.yaml
  locator: Exact immutable predecessor and its linked finding history.
  accessed_at: '2026-12-15T01:11:52.320725Z'
  support: context_only
  snapshot_sha256: 83ed042160a73ca18fe349f3447582a030fab444a30987a4da9a620c15238fa3
  summary: Continue the ten enumerated historical-source gaps. The new UdhA paper
    does not verify the absent EcoCyc regulatory objects, PathBank body, or unrelated
    historical article.
assessments:
- assessment_id: current-scope
  area: graph
  topic: Current microbial pathway and source-scoped causal representation
  outcome: supported
  summary: The 104-edge E. coli graph gains distinct 2001 UdhA preparation and metabolic-context
    evidence. The previously integrated 2004 study remains separately attributed.
    Ten enumerated historical source bodies and the physiological NADP phosphatase
    remain unresolved.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
  evidence_ids:
  - current-native
  - current-followup
  - predecessor-lineage
- assessment_id: current-evidence
  area: evidence
  topic: Followup experiments, identity and preparation limits
  outcome: supported
  summary: The 2001 original adds UdhA preparation and metabolic-context evidence.
    Already integrated 2004 evidence remains separately attributed and is not counted
    as newly recovered.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
  evidence_ids:
  - current-followup
  - current-native
- assessment_id: remaining-scope
  area: completeness
  topic: Finding disposition and remaining scientific limits
  outcome: concern
  summary: Continue the ten enumerated historical-source gaps. The new UdhA paper
    does not verify the absent EcoCyc regulatory objects, PathBank body, or unrelated
    historical article.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
  evidence_ids:
  - current-followup
  - predecessor-lineage
  - current-native
- assessment_id: current-projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: Complete final projection reading and all target edge comparisons preserve
    the current biological assertions and their qualifications.
  target_ids:
  - MetaCyc:NADPHOS-DEPHOS-PWY
  evidence_ids:
  - current-projection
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
  - current-native
  - current-followup
  - predecessor-lineage
  normalization_reason: Recovered sources support the scoped changes; uninspected
    historical bodies cannot establish a complete new scientific pass.
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T173208Z-nad-phosphorylation-ecoli-causal-graph
    finding_id: historical-source-gaps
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
- Inherited evidence entries retain their original inspection dates and describe predecessor
  observations. Current native and followup entries identify the changed representation;
  historical counts and access statements are not asserted as current facts.
- Continue the ten enumerated historical-source gaps. The new UdhA paper does not
  verify the absent EcoCyc regulatory objects, PathBank body, or unrelated historical
  article.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261214T173208Z-nad-phosphorylation-ecoli-causal-graph
  relationship: Scientific successor retaining every prior finding and its exact lineage.
notes:
- The native correction and fresh full verification precede this assessment. This
  document does not establish independent approval or completion of the entire corpus.
- Saved review files still require complete reading before checkpoint finalization.
```
