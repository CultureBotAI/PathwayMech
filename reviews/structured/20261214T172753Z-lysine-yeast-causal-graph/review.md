# Scientific self-review of L-lysine biosynthesis IV

- Review: 20261214T172753Z-lysine-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T16:24:50Z
- Finished UTC: 2026-12-14T17:27:53Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The100-edge yeast lysine graph now has49 formal chemical coefficients, corrected Lys2 ATP activation, nine Rhea mappings, Lys5 maturation and supported local handoffs. Native homocitrate localization and intercompartment transfers remain unresolved.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d2df9bf535f5853fdc6835265f0e3ba23c949af2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | data/pathways/l-lysine-biosynthesis-iv.yaml | maintained | L-lysine biosynthesis IV |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | ========== 8341 passed, 3 skipped, 22 warnings in 3272.53s (0:54:32) =========== |
| just lint | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | Nineteen Rhea mappings added and nineteen existing protein mappings refreshed to inspected per-entry originals; all unrelated parsed rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch118/kgx | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | All 100 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | No whitespace errors. |

## Scientific And Domain Assessments

### Directional chemical roles and independent balance

graph: supported. Targets: gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2.

Nine chemical activities contain49 exact Rhea material-role coefficients with independent element and charge balance. Lys2 now consumes ATP and produces AMP and diphosphate; the unsupported water output is removed.

### Source identity and experimental preparation scope

identity: supported. Targets: gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2.

Ten existing protein mappings now resolve to exact per-entry originals. Lys5 has a separately verified yeast UniProt identity. ACO1/ACO2 dehydration is distinguished from Lys4 hydration, and enzyme, compartment and experimental preparation scopes remain explicit.

### Compartment-specific pathway coverage

completeness: unknown. Targets: gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2.

The graph contains supported local segments, but native homocitrate flux location and homocitrate, oxoadipate and saccharopine transfers between compartments remain unresolved. Shared metabolite identity does not support missing transport edges. These gaps prevent a complete pathway-level scientific pass.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### compartment-transport-gaps: Native homocitrate location and intercompartment pathway transfers remain unresolved

major / open / confirmed; issue key: lysine-yeast-20261213-compartment-transport.

The graph contains supported local segments, but native homocitrate flux location and homocitrate, oxoadipate and saccharopine transfers between compartments remain unresolved. Shared metabolite identity does not support missing transport edges. These gaps prevent a complete pathway-level scientific pass.

## Recommended Actions And Acceptance Checks

### resolve-compartment-transfers

Inspect organism-specific native homocitrate-synthesis localization and transport evidence for homocitrate, oxoadipate and saccharopine; add only supported compartment-specific activities and transfers or narrow the pathway scope.

- Preserve tag, promoter, strain, assay direction and inferred annotation scope.
- Support each new transfer with an inspected primary or traceable structured assertion; shared chemical identity alone is insufficient.
- Save supported changes through native history, run required gates, inspect generated projections and persist a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Pinned Noctua archive; exact UniProt entries; ChEBI255, GO2026-07-26 and Rhea142; selected-source-files.json; draft-report.json; quote-checks.json; draft-identifier-check.json; draft-reading-receipt.json | supports | Ten existing protein mappings now resolve to exact per-entry originals. Lys5 has a separately verified yeast UniProt identity. ACO1/ACO2 dehydration is distinguished from Lys4 hydration, and enzyme, compartment and experimental preparation scopes remain explicit. |
| chemistry | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2; formal-chemistry-proof.json; rhea-reading-receipt.json; chemical-authority-reading-receipt.json | supports | Nine chemical activities contain49 exact Rhea material-role coefficients with independent element and charge balance. Lys2 now consumes ATP and produces AMP and diphosphate; the unsupported water output is removed. |
| primary | PMID:10103047,23106124,17223711,19342587,23893908,10320345,28928432; primary-reading-progress.json; selected-pdf-figure-reading-receipt.json; exact source originals and quote-checks.json | supports | Selected homocitrate-synthase, aconitase/Lys4, Lys12, Aro8 and Lys1 scientific text, tables and figures were inspected. Nuclear GFP, mitochondrial or cytoplasmic annotations and tag-sensitive peroxisomal location remain distinct. The Aro8 coupled assay is reverse-direction evidence; biosynthetic assignment also uses independent structured protein evidence. Lys5/Lys2 maturation remains indexed-abstract scope with full-length and fragment experiments distinguished. |
| projection | data/pathways/l-lysine-biosynthesis-iv.yaml; pages/records/gomodel_YeastPathways_LYSINE-AMINOAD-PWY-2.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 100 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/lysine-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- LYS20/LYS21 nuclear GFP evidence and imported cytosolic/mitochondrial annotations differ in construct and source scope. Native homocitrate flux compartment remains unresolved.
- Homocitrate, oxoadipate and saccharopine transfers between compartments are not established by shared metabolite identity. No unsupported transporter or direct cross-compartment handoff was added.
- Lys5/Lys2 activation evidence is abstract-level; full-length and PCP-fragment experiments remain distinguished.
- ARO8 direct assay uses the reverse reaction; biosynthetic direction and nonexclusive enzyme assignment retain their independent source evidence.
- Lys1 peroxisomal location is tag-sensitive. The 2017 primary experiment is used; the retracted older report is not used as support.
- Exact fresh protein originals replace the historical bulk response; this does not retroactively establish recovery of the old bytes.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Correct101 source-scoped material roles across19 chemical activities, add19 Rhea mappings and refresh19 protein source locators. Add ORT1 transport without fixed proton coupling, Lys5-dependent Lys2 maturation, feedback and within-compartment handoffs. Preserve ARG5,6 processing and direction uncertainty, assay-specific ARG7 secondary activity, and unresolved lysine localization and intercompartment transport.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T172753Z-lysine-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of L-lysine biosynthesis IV
started_at: '2026-12-14T16:24:50Z'
finished_at: '2026-12-14T17:27:53Z'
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
summary: The100-edge yeast lysine graph now has49 formal chemical coefficients, corrected
  Lys2 ATP activation, nine Rhea mappings, Lys5 maturation and supported local handoffs.
  Native homocitrate localization and intercompartment transfers remain unresolved.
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
  - path: data/pathways/l-lysine-biosynthesis-iv.yaml
    sha256: cd15293df6f9f67be7e33012a00b33faaa45aa539d9625733c9892cf026a52d6
    role: target
  - path: research/causal_graphs/2026-12-10/hundred-and-eighteenth-batch-authority-additions.json
    sha256: 0258a7a22df79dfc6c697de4df338c1d0c6bcbb7e56ee673de4bc4d095907f51
    role: context
  - path: research/causal_graphs/2026-12-10/lysine-yeast-sources.json
    sha256: fab31b58ebaa519a1625342238a1315981006825821ea35acabb4425691edc86
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 3eef4b6b8ed55f6ed6f021abb4328084d1cc45a408f9d9f9badb2314151668ff
    role: context
targets:
- target_id: gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
  path: data/pathways/l-lysine-biosynthesis-iv.yaml
  label: L-lysine biosynthesis IV
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-lysine-biosynthesis-iv.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8341 passed, 3 skipped, 22 warnings in 3272.53s (0:54:32) ===========
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Nineteen Rhea mappings added and nineteen existing protein mappings refreshed
    to inspected per-entry originals; all unrelated parsed rows preserved.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch118/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch118/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 100 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
evidence:
- evidence_id: native
  kind: database
  reference: Pinned Noctua archive; exact UniProt entries; ChEBI255, GO2026-07-26
    and Rhea142
  locator: selected-source-files.json; draft-report.json; quote-checks.json; draft-identifier-check.json;
    draft-reading-receipt.json
  summary: Ten existing protein mappings now resolve to exact per-entry originals.
    Lys5 has a separately verified yeast UniProt identity. ACO1/ACO2 dehydration is
    distinguished from Lys4 hydration, and enzyme, compartment and experimental preparation
    scopes remain explicit.
  accessed_at: '2026-12-14T17:27:53Z'
  support: supports
- evidence_id: chemistry
  kind: record_content
  reference: gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
  locator: formal-chemistry-proof.json; rhea-reading-receipt.json; chemical-authority-reading-receipt.json
  summary: Nine chemical activities contain49 exact Rhea material-role coefficients
    with independent element and charge balance. Lys2 now consumes ATP and produces
    AMP and diphosphate; the unsupported water output is removed.
  accessed_at: '2026-12-14T17:27:53Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:10103047,23106124,17223711,19342587,23893908,10320345,28928432
  locator: primary-reading-progress.json; selected-pdf-figure-reading-receipt.json;
    exact source originals and quote-checks.json
  summary: Selected homocitrate-synthase, aconitase/Lys4, Lys12, Aro8 and Lys1 scientific
    text, tables and figures were inspected. Nuclear GFP, mitochondrial or cytoplasmic
    annotations and tag-sensitive peroxisomal location remain distinct. The Aro8 coupled
    assay is reverse-direction evidence; biosynthetic assignment also uses independent
    structured protein evidence. Lys5/Lys2 maturation remains indexed-abstract scope
    with full-length and fragment experiments distinguished.
  accessed_at: '2026-12-14T17:27:53Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/l-lysine-biosynthesis-iv.yaml; pages/records/gomodel_YeastPathways_LYSINE-AMINOAD-PWY-2.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T17:27:53Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 100 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/lysine-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-14T17:27:53Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: formal-chemistry
  area: graph
  topic: Directional chemical roles and independent balance
  outcome: supported
  summary: Nine chemical activities contain49 exact Rhea material-role coefficients
    with independent element and charge balance. Lys2 now consumes ATP and produces
    AMP and diphosphate; the unsupported water output is removed.
  evidence_ids:
  - chemistry
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- assessment_id: identity
  area: identity
  topic: Source identity and experimental preparation scope
  outcome: supported
  summary: Ten existing protein mappings now resolve to exact per-entry originals.
    Lys5 has a separately verified yeast UniProt identity. ACO1/ACO2 dehydration is
    distinguished from Lys4 hydration, and enzyme, compartment and experimental preparation
    scopes remain explicit.
  evidence_ids:
  - native
  - primary
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- assessment_id: coverage
  area: completeness
  topic: Compartment-specific pathway coverage
  outcome: unknown
  summary: The graph contains supported local segments, but native homocitrate flux
    location and homocitrate, oxoadipate and saccharopine transfers between compartments
    remain unresolved. Shared metabolite identity does not support missing transport
    edges. These gaps prevent a complete pathway-level scientific pass.
  evidence_ids:
  - native
  - chemistry
  - primary
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
  evidence_ids:
  - projection
findings:
- finding_id: compartment-transport-gaps
  issue_key: lysine-yeast-20261213-compartment-transport
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: Native homocitrate location and intercompartment pathway transfers remain
    unresolved
  description: The graph contains supported local segments, but native homocitrate
    flux location and homocitrate, oxoadipate and saccharopine transfers between compartments
    remain unresolved. Shared metabolite identity does not support missing transport
    edges. These gaps prevent a complete pathway-level scientific pass.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-lysine-biosynthesis-iv.yaml
    role: maintained pathway record
  field_paths:
  - mechanistic_edges
  - references
  evidence_ids:
  - native
  - chemistry
  - primary
  normalization_reason: Formal reaction balance and compartment annotations do not
    establish a connected organism-specific pathway without supported material transfer.
actions:
- action_id: resolve-compartment-transfers
  description: Inspect organism-specific native homocitrate-synthesis localization
    and transport evidence for homocitrate, oxoadipate and saccharopine; add only
    supported compartment-specific activities and transfers or narrow the pathway
    scope.
  finding_ids:
  - compartment-transport-gaps
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-lysine-biosynthesis-iv.yaml
    role: maintained pathway record
  acceptance_checks:
  - Preserve tag, promoter, strain, assay direction and inferred annotation scope.
  - Support each new transfer with an inspected primary or traceable structured assertion;
    shared chemical identity alone is insufficient.
  - Save supported changes through native history, run required gates, inspect generated
    projections and persist a successor scientific assessment.
limitations:
- Agent self-review, not independent or human approval.
- LYS20/LYS21 nuclear GFP evidence and imported cytosolic/mitochondrial annotations
  differ in construct and source scope. Native homocitrate flux compartment remains
  unresolved.
- Homocitrate, oxoadipate and saccharopine transfers between compartments are not
  established by shared metabolite identity. No unsupported transporter or direct
  cross-compartment handoff was added.
- Lys5/Lys2 activation evidence is abstract-level; full-length and PCP-fragment experiments
  remain distinguished.
- ARO8 direct assay uses the reverse reaction; biosynthetic direction and nonexclusive
  enzyme assignment retain their independent source evidence.
- Lys1 peroxisomal location is tag-sensitive. The 2017 primary experiment is used;
  the retracted older report is not used as support.
- Exact fresh protein originals replace the historical bulk response; this does not
  retroactively establish recovery of the old bytes.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Correct101 source-scoped material
  roles across19 chemical activities, add19 Rhea mappings and refresh19 protein source
  locators. Add ORT1 transport without fixed proton coupling, Lys5-dependent Lys2
  maturation, feedback and within-compartment handoffs. Preserve ARG5,6 processing
  and direction uncertainty, assay-specific ARG7 secondary activity, and unresolved
  lysine localization and intercompartment transport.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
native_verdict: evidence_limited
```
