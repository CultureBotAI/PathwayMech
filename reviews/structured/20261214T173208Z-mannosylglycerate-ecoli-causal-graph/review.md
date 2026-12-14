# Scientific self-review of 2-O-alpha-mannosyl-D-glycerate degradation

- Review: 20261214T173208Z-mannosylglycerate-ecoli-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T16:24:54Z
- Finished UTC: 2026-12-14T17:32:08Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 76-edge graph has source-scoped improvements, but 3 historical reference bodies remain unrecovered. Seventeen material roles across four activities agree with the inspected source equations; generic histidyl-protein states retain explicit HPr identity and compartments. The MG-phosphate hydrolysis to glycerate-kinase handoff is now explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d2df9bf535f5853fdc6835265f0e3ba23c949af2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY0-1300 | data/pathways/mannosylglycerate-degradation.yaml | maintained | 2-O-alpha-mannosyl-D-glycerate degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY0-1300 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY0-1300 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY0-1300 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY0-1300 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY0-1300 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY0-1300 | ========== 8341 passed, 3 skipped, 22 warnings in 3272.53s (0:54:32) =========== |
| just lint | passed | True | MetaCyc:PWY0-1300 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY0-1300 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY0-1300 | One existing Nac mapping locator refreshed; all fifteen mapping identities and all unrelated export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch119/kgx | passed | True | MetaCyc:PWY0-1300 | All 76 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY0-1300 | No whitespace errors. |

## Scientific And Domain Assessments

### Reaction chemistry and biological scope

graph: supported. Targets: MetaCyc:PWY0-1300.

Seventeen material roles across four activities agree with the inspected source equations; generic histidyl-protein states retain explicit HPr identity and compartments. The MG-phosphate hydrolysis to glycerate-kinase handoff is now explicit.

### Historical evidence recovery

evidence: unknown. Targets: MetaCyc:PWY0-1300.

Historical source bindings remain provisional: PMID:14645248, PathBank:SMP0002108, EcoCyc:ENZRXN0-8621. Access failure does not establish that their prior assertions are false; their full bodies were not verified in this pass.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY0-1300.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### historical-source-gaps: Recover or replace the unresolved historical evidence bodies

major / open / confirmed; issue key: mannosylglycerate-ecoli-20261213-source-recovery.

Historical source bindings remain provisional: PMID:14645248, PathBank:SMP0002108, EcoCyc:ENZRXN0-8621. Access failure does not establish that their prior assertions are false; their full bodies were not verified in this pass.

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
| chemistry | MetaCyc:PWY0-1300; formal-chemistry-proof.json; material-draft-checks.json; rhea-reading-receipt.json; chemical-authority-reading-receipt.json | supports | Seventeen material roles across four activities agree with the inspected source equations; generic histidyl-protein states retain explicit HPr identity and compartments. The MG-phosphate hydrolysis to glycerate-kinase handoff is now explicit. |
| primary | PMID:14645248,25823014,22002719,23506042; primary-reading-progress.json; selected-pdf-reading-receipt.json; supplement-raw-cell-proof.json; exact evidence source locations; sampaio-remaining-prose-reading.json and selected-sampaio-uptake-salt-retained-excerpts.json | supports | The 2011 full-length EI and 2013 isolated EIC assays remain distinct; the latter is read through author-hosted PDF web renderings. Genetic MngA evidence is partly reread in retained primary excerpts; the original MngA article remains unrecovered. Four additional retained sugar-specificity and salt-induction windows were recovered and reread. MngB exact substrate/anomer and physiological metal remain limited. |
| source-gap | Bounded source recovery via literature CLI, LBNL full-text access, publisher endpoints and retained workspace originals; draft-report.json unrecovered_historical_sources; source-refresh-summary.json; selected acquisition receipts | supports | Historical source bindings remain provisional: PMID:14645248, PathBank:SMP0002108, EcoCyc:ENZRXN0-8621. Access failure does not establish that their prior assertions are false; their full bodies were not verified in this pass. |
| projection | data/pathways/mannosylglycerate-degradation.yaml; pages/records/MetaCyc_PWY0-1300.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 76 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/mannosylglycerate-ecoli-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- MngB physiological MG-phosphate hydrolysis is a native activity assignment with indirect primary support; the inspected primary used mannoside surrogates. Exact mannose-phosphate anomer remains unresolved.
- Full-length EI and isolated EIC inhibitor kinetics differ by preparation and assay; their disagreement is retained.
- The 2004 MngA paper remains partly reread through retained source excerpts. Four additional sugar-specificity and salt-induction windows were recovered and verified; the full original article/PDF remains unavailable.
- Historical source bindings remain provisional: PMID:14645248, PathBank:SMP0002108, EcoCyc:ENZRXN0-8621. Access failure does not establish that their prior assertions are false; their full bodies were not verified in this pass.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Add one MG material handoff and two preparation-qualified NadK feedback edges. Correct five SthA metal inhibition claims, add19 material and6 assembly coefficients, refresh selected source bindings and one Nac mapping locator, and retain 13 unrecovered historical reference bodies after recovery of the complete 2004 transhydrogenase paper.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T173208Z-mannosylglycerate-ecoli-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of 2-O-alpha-mannosyl-D-glycerate degradation
started_at: '2026-12-14T16:24:54Z'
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
summary: The 76-edge graph has source-scoped improvements, but 3 historical reference
  bodies remain unrecovered. Seventeen material roles across four activities agree
  with the inspected source equations; generic histidyl-protein states retain explicit
  HPr identity and compartments. The MG-phosphate hydrolysis to glycerate-kinase handoff
  is now explicit.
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
  - path: data/pathways/mannosylglycerate-degradation.yaml
    sha256: 10356207522c6c5bd4572bb655f127fdfab74040e755c250f123c6f01a4a843f
    role: target
  - path: research/causal_graphs/2026-12-10/hundred-and-nineteenth-batch-authority-additions.json
    sha256: ef1f7a20f7ab4d0b2e33181f06a76d674a660689711d2521a036a8847290d3b2
    role: context
  - path: research/causal_graphs/2026-12-10/mannosylglycerate-ecoli-sources.json
    sha256: 1aec5eb2a3efb5a04179362911b3336a0db9e3a6e1cea21cf9af231d6885f63f
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 3eef4b6b8ed55f6ed6f021abb4328084d1cc45a408f9d9f9badb2314151668ff
    role: context
targets:
- target_id: MetaCyc:PWY0-1300
  path: data/pathways/mannosylglycerate-degradation.yaml
  label: 2-O-alpha-mannosyl-D-glycerate degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mannosylglycerate-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY0-1300
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1300
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1300
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1300
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1300
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1300
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8341 passed, 3 skipped, 22 warnings in 3272.53s (0:54:32) ===========
  target_ids:
  - MetaCyc:PWY0-1300
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY0-1300
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY0-1300
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: One existing Nac mapping locator refreshed; all fifteen mapping identities
    and all unrelated export rows preserved.
  target_ids:
  - MetaCyc:PWY0-1300
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch119/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch119/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 76 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY0-1300
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY0-1300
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
  reference: MetaCyc:PWY0-1300
  locator: formal-chemistry-proof.json; material-draft-checks.json; rhea-reading-receipt.json;
    chemical-authority-reading-receipt.json
  summary: Seventeen material roles across four activities agree with the inspected
    source equations; generic histidyl-protein states retain explicit HPr identity
    and compartments. The MG-phosphate hydrolysis to glycerate-kinase handoff is now
    explicit.
  accessed_at: '2026-12-14T17:32:08Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:14645248,25823014,22002719,23506042
  locator: primary-reading-progress.json; selected-pdf-reading-receipt.json; supplement-raw-cell-proof.json;
    exact evidence source locations; sampaio-remaining-prose-reading.json and selected-sampaio-uptake-salt-retained-excerpts.json
  summary: The 2011 full-length EI and 2013 isolated EIC assays remain distinct; the
    latter is read through author-hosted PDF web renderings. Genetic MngA evidence
    is partly reread in retained primary excerpts; the original MngA article remains
    unrecovered. Four additional retained sugar-specificity and salt-induction windows
    were recovered and reread. MngB exact substrate/anomer and physiological metal
    remain limited.
  accessed_at: '2026-12-14T17:32:08Z'
  support: supports
- evidence_id: source-gap
  kind: search
  reference: Bounded source recovery via literature CLI, LBNL full-text access, publisher
    endpoints and retained workspace originals
  locator: draft-report.json unrecovered_historical_sources; source-refresh-summary.json;
    selected acquisition receipts
  summary: 'Historical source bindings remain provisional: PMID:14645248, PathBank:SMP0002108,
    EcoCyc:ENZRXN0-8621. Access failure does not establish that their prior assertions
    are false; their full bodies were not verified in this pass.'
  search_scope: Recovery was bounded to PMID:14645248, PathBank:SMP0002108 and EcoCyc:ENZRXN0-8621
    for the selected E. coli mannosylglycerate record, using literature CLI catalog/get,
    inspected LBNL full-text access routes, publisher endpoints and retained workspace
    originals. Local absence checks included hidden and ignored inputs. Failed retrieval
    does not establish global unavailability or falsity of the historical assertions.
  accessed_at: '2026-12-14T17:32:08Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/mannosylglycerate-degradation.yaml; pages/records/MetaCyc_PWY0-1300.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T17:32:08Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 76 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/mannosylglycerate-ecoli-sources.json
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
  summary: Seventeen material roles across four activities agree with the inspected
    source equations; generic histidyl-protein states retain explicit HPr identity
    and compartments. The MG-phosphate hydrolysis to glycerate-kinase handoff is now
    explicit.
  evidence_ids:
  - native
  - chemistry
  - primary
  target_ids:
  - MetaCyc:PWY0-1300
- assessment_id: source-coverage
  area: evidence
  topic: Historical evidence recovery
  outcome: unknown
  summary: 'Historical source bindings remain provisional: PMID:14645248, PathBank:SMP0002108,
    EcoCyc:ENZRXN0-8621. Access failure does not establish that their prior assertions
    are false; their full bodies were not verified in this pass.'
  evidence_ids:
  - source-gap
  target_ids:
  - MetaCyc:PWY0-1300
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY0-1300
  evidence_ids:
  - projection
findings:
- finding_id: historical-source-gaps
  issue_key: mannosylglycerate-ecoli-20261213-source-recovery
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Recover or replace the unresolved historical evidence bodies
  description: 'Historical source bindings remain provisional: PMID:14645248, PathBank:SMP0002108,
    EcoCyc:ENZRXN0-8621. Access failure does not establish that their prior assertions
    are false; their full bodies were not verified in this pass.'
  target_ids:
  - MetaCyc:PWY0-1300
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mannosylglycerate-degradation.yaml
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
  - MetaCyc:PWY0-1300
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mannosylglycerate-degradation.yaml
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
- MngB physiological MG-phosphate hydrolysis is a native activity assignment with
  indirect primary support; the inspected primary used mannoside surrogates. Exact
  mannose-phosphate anomer remains unresolved.
- Full-length EI and isolated EIC inhibitor kinetics differ by preparation and assay;
  their disagreement is retained.
- The 2004 MngA paper remains partly reread through retained source excerpts. Four
  additional sugar-specificity and salt-induction windows were recovered and verified;
  the full original article/PDF remains unavailable.
- 'Historical source bindings remain provisional: PMID:14645248, PathBank:SMP0002108,
  EcoCyc:ENZRXN0-8621. Access failure does not establish that their prior assertions
  are false; their full bodies were not verified in this pass.'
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
