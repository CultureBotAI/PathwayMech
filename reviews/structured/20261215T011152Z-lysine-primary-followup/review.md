# Scientific successor review of L-lysine biosynthesis IV

- Review: 20261215T011152Z-lysine-primary-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T01:11:45.802689Z
- Finished UTC: 2026-12-15T01:11:52.320725Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 102-edge yeast lysine graph adds scoped Pls1/Lys1 abundance and localization relations. Tag and construct limits remain explicit. These protein observations do not identify homocitrate localization or the intercompartment metabolite-transfer mechanisms.

## Scope And Provenance

Complete current microbial record and generated projection; source-specific followup and explicit predecessor finding reassessment.

Selection: One exact record from the thirteen applied primary-evidence followups.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 825efba96231630de7b4173074d13bceb224ada7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | data/pathways/l-lysine-biosynthesis-iv.yaml | maintained | L-lysine biosynthesis IV |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/kgx | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | 8344 passed, 3 skipped, 22 warnings in 2449.30s (0:40:49) |
| git diff --check | passed | True | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2 | No whitespace errors. |

## Scientific And Domain Assessments

### Current microbial pathway and source-scoped causal representation

graph: supported. Targets: gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2.

The 102-edge yeast lysine graph adds scoped Pls1/Lys1 abundance and localization relations. Tag and construct limits remain explicit. These protein observations do not identify homocitrate localization or the intercompartment metabolite-transfer mechanisms.

### Followup experiments, identity and preparation limits

evidence: supported. Targets: gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2.

Pls1 abundance and Lys1 localization experiments support a scoped regulatory relation with tag and construct boundaries. Peroxisomal protein effects do not identify the pathway metabolite transporter.

### Finding disposition and remaining scientific limits

completeness: concern. Targets: gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2.

Continue native homocitrate-location and intercompartment-transfer findings. Do not infer homocitrate, oxoadipate or saccharopine transport from protein abundance or shared chemical identity.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2.

Complete final projection reading and all target edge comparisons preserve the current biological assertions and their qualifications.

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
| native | Pinned Noctua archive; exact UniProt entries; ChEBI255, GO2026-07-26 and Rhea142; selected-source-files.json; draft-report.json; quote-checks.json; draft-identifier-check.json; draft-reading-receipt.json | supports | Historical observation preserved from predecessor 20261214T172753Z-lysine-yeast-causal-graph: Ten existing protein mappings now resolve to exact per-entry originals. Lys5 has a separately verified yeast UniProt identity. ACO1/ACO2 dehydration is distinguished from Lys4 hydration, and enzyme, compartment and experimental preparation scopes remain explicit. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| chemistry | gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2; formal-chemistry-proof.json; rhea-reading-receipt.json; chemical-authority-reading-receipt.json | supports | Historical observation preserved from predecessor 20261214T172753Z-lysine-yeast-causal-graph: Nine chemical activities contain49 exact Rhea material-role coefficients with independent element and charge balance. Lys2 now consumes ATP and produces AMP and diphosphate; the unsupported water output is removed. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| primary | PMID:10103047,23106124,17223711,19342587,23893908,10320345,28928432; primary-reading-progress.json; selected-pdf-figure-reading-receipt.json; exact source originals and quote-checks.json | supports | Historical observation preserved from predecessor 20261214T172753Z-lysine-yeast-causal-graph: Selected homocitrate-synthase, aconitase/Lys4, Lys12, Aro8 and Lys1 scientific text, tables and figures were inspected. Nuclear GFP, mitochondrial or cytoplasmic annotations and tag-sensitive peroxisomal location remain distinct. The Aro8 coupled assay is reverse-direction evidence; biosynthetic assignment also uses independent structured protein evidence. Lys5/Lys2 maturation remains indexed-abstract scope with full-length and fragment experiments distinguished. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| projection | data/pathways/l-lysine-biosynthesis-iv.yaml; pages/records/gomodel_YeastPathways_LYSINE-AMINOAD-PWY-2.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Historical observation preserved from predecessor 20261214T172753Z-lysine-yeast-causal-graph: Complete target and generated semantic projection read; all 100 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/lysine-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Historical observation preserved from predecessor 20261214T172753Z-lysine-yeast-causal-graph: Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| current-native | data/pathways/l-lysine-biosynthesis-iv.yaml; Complete applied native record, including all participants, reactions, edge evidence, source references and qualifiers. | supports | The current record has 102 edges and 29 references. Exact final inputs were inspected; new claims retain the source and preparation limits documented in the current curation report. |
| current-followup | research/causal_graphs/2026-12-10/final-primary-followups-curation.json; The lysine record, exact source-specific candidate and primary-evidence bindings; corresponding native edge and nested-mechanism evidence locators. | supports | Pls1 abundance and Lys1 localization experiments support a scoped regulatory relation with tag and construct boundaries. Peroxisomal protein effects do not identify the pathway metabolite transporter. |
| current-projection | Final generated page and KGX export for gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/final-output-checks.json | supports | The full candidate projection and all final residual changes and new history were read. Final edge endpoints, predicates, coefficients, references, evidence and qualifiers agree with the native record. |
| predecessor-lineage | reviews/structured/20261214T172753Z-lysine-yeast-causal-graph/review.yaml; Exact immutable predecessor and its linked finding history. | context_only | Continue native homocitrate-location and intercompartment-transfer findings. Do not infer homocitrate, oxoadipate or saccharopine transport from protein abundance or shared chemical identity. |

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
- Inherited evidence entries retain their original inspection dates and describe predecessor observations. Current native and followup entries identify the changed representation; historical counts and access statements are not asserted as current facts.
- Continue native homocitrate-location and intercompartment-transfer findings. Do not infer homocitrate, oxoadipate or saccharopine transport from protein abundance or shared chemical identity.
- The native correction and fresh full verification precede this assessment. This document does not establish independent approval or completion of the entire corpus.
- Saved review files still require complete reading before checkpoint finalization.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T011152Z-lysine-primary-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of L-lysine biosynthesis IV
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
summary: The 102-edge yeast lysine graph adds scoped Pls1/Lys1 abundance and localization
  relations. Tag and construct limits remain explicit. These protein observations
  do not identify homocitrate localization or the intercompartment metabolite-transfer
  mechanisms.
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
  - path: data/pathways/l-lysine-biosynthesis-iv.yaml
    sha256: 4b4ad81bebaa6ed862f09fe579a3d8d8a5106a11ecc6c0be93b4cc009fb26e73
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 04a914058eed153260c681f4f131cb9aff7063693d7f36b18a4d088b01659ba9
    role: context
  - path: research/causal_graphs/2026-12-10/final-primary-followups-curation.json
    sha256: 799cdff39608e9fae06eb062cb3ef6f364d7fac5f8b9e1cba72dacb225c69eeb
    role: context
  - path: reviews/structured/20261214T172753Z-lysine-yeast-causal-graph/review.yaml
    sha256: b8de1d0f207d81d144c9dfd362500064ee063a41f5cbdefca6c36476850c3b47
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
- target_id: gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
  path: data/pathways/l-lysine-biosynthesis-iv.yaml
  label: L-lysine biosynthesis IV
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-lysine-biosynthesis-iv.yaml
    role: maintained pathway record
scope:
  description: Complete current microbial record and generated projection; source-specific
    followup and explicit predecessor finding reassessment.
  selection: One exact record from the thirteen applied primary-evidence followups.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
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
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/kgx
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8344 passed, 3 skipped, 22 warnings in 2449.30s (0:40:49)
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
- check_id: diff-check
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
  summary: 'Historical observation preserved from predecessor 20261214T172753Z-lysine-yeast-causal-graph:
    Ten existing protein mappings now resolve to exact per-entry originals. Lys5 has
    a separately verified yeast UniProt identity. ACO1/ACO2 dehydration is distinguished
    from Lys4 hydration, and enzyme, compartment and experimental preparation scopes
    remain explicit. The current followup assessment below supersedes any changed
    source availability, counts or mechanistic scope.'
  accessed_at: '2026-12-14T17:27:53Z'
  support: supports
- evidence_id: chemistry
  kind: record_content
  reference: gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
  locator: formal-chemistry-proof.json; rhea-reading-receipt.json; chemical-authority-reading-receipt.json
  summary: 'Historical observation preserved from predecessor 20261214T172753Z-lysine-yeast-causal-graph:
    Nine chemical activities contain49 exact Rhea material-role coefficients with
    independent element and charge balance. Lys2 now consumes ATP and produces AMP
    and diphosphate; the unsupported water output is removed. The current followup
    assessment below supersedes any changed source availability, counts or mechanistic
    scope.'
  accessed_at: '2026-12-14T17:27:53Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:10103047,23106124,17223711,19342587,23893908,10320345,28928432
  locator: primary-reading-progress.json; selected-pdf-figure-reading-receipt.json;
    exact source originals and quote-checks.json
  summary: 'Historical observation preserved from predecessor 20261214T172753Z-lysine-yeast-causal-graph:
    Selected homocitrate-synthase, aconitase/Lys4, Lys12, Aro8 and Lys1 scientific
    text, tables and figures were inspected. Nuclear GFP, mitochondrial or cytoplasmic
    annotations and tag-sensitive peroxisomal location remain distinct. The Aro8 coupled
    assay is reverse-direction evidence; biosynthetic assignment also uses independent
    structured protein evidence. Lys5/Lys2 maturation remains indexed-abstract scope
    with full-length and fragment experiments distinguished. The current followup
    assessment below supersedes any changed source availability, counts or mechanistic
    scope.'
  accessed_at: '2026-12-14T17:27:53Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/l-lysine-biosynthesis-iv.yaml; pages/records/gomodel_YeastPathways_LYSINE-AMINOAD-PWY-2.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T17:27:53Z'
  support: supports
  summary: 'Historical observation preserved from predecessor 20261214T172753Z-lysine-yeast-causal-graph:
    Complete target and generated semantic projection read; all 100 KGX edges compared
    against maintained endpoints, evidence arrays and construct qualifiers. The current
    followup assessment below supersedes any changed source availability, counts or
    mechanistic scope.'
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/lysine-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-14T17:27:53Z'
  support: supports
  summary: 'Historical observation preserved from predecessor 20261214T172753Z-lysine-yeast-causal-graph:
    Selected evidence files and truthful provenance are retained. A pending Drive
    publication is not claimed as shared availability. The current followup assessment
    below supersedes any changed source availability, counts or mechanistic scope.'
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
- evidence_id: current-native
  kind: record_content
  reference: data/pathways/l-lysine-biosynthesis-iv.yaml
  locator: Complete applied native record, including all participants, reactions,
    edge evidence, source references and qualifiers.
  accessed_at: '2026-12-15T01:11:52.320725Z'
  support: supports
  snapshot_sha256: 4b4ad81bebaa6ed862f09fe579a3d8d8a5106a11ecc6c0be93b4cc009fb26e73
  summary: The current record has 102 edges and 29 references. Exact final inputs
    were inspected; new claims retain the source and preparation limits documented
    in the current curation report.
- evidence_id: current-followup
  kind: record_content
  reference: research/causal_graphs/2026-12-10/final-primary-followups-curation.json
  locator: The lysine record, exact source-specific candidate and primary-evidence
    bindings; corresponding native edge and nested-mechanism evidence locators.
  accessed_at: '2026-12-15T01:11:52.320725Z'
  support: supports
  snapshot_sha256: 799cdff39608e9fae06eb062cb3ef6f364d7fac5f8b9e1cba72dacb225c69eeb
  summary: Pls1 abundance and Lys1 localization experiments support a scoped regulatory
    relation with tag and construct boundaries. Peroxisomal protein effects do not
    identify the pathway metabolite transporter.
- evidence_id: current-projection
  kind: record_content
  reference: Final generated page and KGX export for gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/final-output-checks.json
  accessed_at: '2026-12-15T01:11:52.320725Z'
  support: supports
  summary: The full candidate projection and all final residual changes and new history
    were read. Final edge endpoints, predicates, coefficients, references, evidence
    and qualifiers agree with the native record.
- evidence_id: predecessor-lineage
  kind: record_content
  reference: reviews/structured/20261214T172753Z-lysine-yeast-causal-graph/review.yaml
  locator: Exact immutable predecessor and its linked finding history.
  accessed_at: '2026-12-15T01:11:52.320725Z'
  support: context_only
  snapshot_sha256: b8de1d0f207d81d144c9dfd362500064ee063a41f5cbdefca6c36476850c3b47
  summary: Continue native homocitrate-location and intercompartment-transfer findings.
    Do not infer homocitrate, oxoadipate or saccharopine transport from protein abundance
    or shared chemical identity.
assessments:
- assessment_id: current-scope
  area: graph
  topic: Current microbial pathway and source-scoped causal representation
  outcome: supported
  summary: The 102-edge yeast lysine graph adds scoped Pls1/Lys1 abundance and localization
    relations. Tag and construct limits remain explicit. These protein observations
    do not identify homocitrate localization or the intercompartment metabolite-transfer
    mechanisms.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
  evidence_ids:
  - current-native
  - current-followup
  - predecessor-lineage
- assessment_id: current-evidence
  area: evidence
  topic: Followup experiments, identity and preparation limits
  outcome: supported
  summary: Pls1 abundance and Lys1 localization experiments support a scoped regulatory
    relation with tag and construct boundaries. Peroxisomal protein effects do not
    identify the pathway metabolite transporter.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
  evidence_ids:
  - current-followup
  - current-native
- assessment_id: remaining-scope
  area: completeness
  topic: Finding disposition and remaining scientific limits
  outcome: concern
  summary: Continue native homocitrate-location and intercompartment-transfer findings.
    Do not infer homocitrate, oxoadipate or saccharopine transport from protein abundance
    or shared chemical identity.
  target_ids:
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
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
  - gomodel:YeastPathways_LYSINE-AMINOAD-PWY-2
  evidence_ids:
  - current-projection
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
  - current-native
  - current-followup
  - predecessor-lineage
  normalization_reason: Formal reaction balance and compartment annotations do not
    establish a connected organism-specific pathway without supported material transfer.
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T172753Z-lysine-yeast-causal-graph
    finding_id: compartment-transport-gaps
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
- Inherited evidence entries retain their original inspection dates and describe predecessor
  observations. Current native and followup entries identify the changed representation;
  historical counts and access statements are not asserted as current facts.
- Continue native homocitrate-location and intercompartment-transfer findings. Do
  not infer homocitrate, oxoadipate or saccharopine transport from protein abundance
  or shared chemical identity.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261214T172753Z-lysine-yeast-causal-graph
  relationship: Scientific successor retaining every prior finding and its exact lineage.
notes:
- The native correction and fresh full verification precede this assessment. This
  document does not establish independent approval or completion of the entire corpus.
- Saved review files still require complete reading before checkpoint finalization.
```
