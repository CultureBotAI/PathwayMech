# Scientific successor review of 2-methylcitrate cycle I

- Review: 20261214T083509Z-methylcitrate-evidence-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T08:34:21Z
- Finished UTC: 2026-12-14T08:35:09Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Three primary abstract paraphrases become short exact quotations with precise locations. All 41 triples, generic stereochemistry and preparation qualifications are preserved.

## Scope And Provenance

Complete maintained microbial pathway and generated projection, with exact-source reuse and the bounded follow-up changes.

Selection: One exact microbial pathway from the285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 01a1a641329c0e2240571388f59244dd63e941d8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY0-42 | data/pathways/2-methylcitrate-cycle-i.yaml | maintained | 2-methylcitrate cycle I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:PWY0-42 | Actual check exited0 at 2026-12-14T07:42:13.172806+00:00. Scientific support is assessed separately. |
| just sssom-export | passed | True | MetaCyc:PWY0-42 | Actual check exited0 at 2026-12-14T07:42:47.510817+00:00. Scientific support is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/evidence-format-three-followup/kgx | passed | True | MetaCyc:PWY0-42 | Actual check exited0 at 2026-12-14T07:43:26.759578+00:00. Scientific support is assessed separately. |
| just lint | passed | True | MetaCyc:PWY0-42 | Actual check exited0 at 2026-12-14T07:43:27.186699+00:00. Scientific support is assessed separately. |
| just validate-strict | passed | True | MetaCyc:PWY0-42 | Actual check exited0 at 2026-12-14T07:44:15.574485+00:00. Scientific support is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY0-42 | Actual check exited0 at 2026-12-14T07:45:04.942888+00:00. Scientific support is assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY0-42 | Actual check exited0 at 2026-12-14T07:45:20.536890+00:00. Scientific support is assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY0-42 | Actual check exited0 at 2026-12-14T07:46:56.452820+00:00. Scientific support is assessed separately. |
| just validate | passed | True | MetaCyc:PWY0-42 | Actual check exited0 at 2026-12-14T07:52:31.467794+00:00. Scientific support is assessed separately. |
| just test | passed | True | MetaCyc:PWY0-42 | ========== 8294 passed, 3 skipped, 12 warnings in 2476.46s (0:41:16) =========== |
| git diff --check | passed | True | MetaCyc:PWY0-42 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:PWY0-42.

Six reviewed K-12 reference proteins and all thirteen native frames were inspected. Native W3350 PrpB/AcnB, TOP10 N-terminal His-tagged PrpB, tagged PrpD and W3110/JRG3259 PrpD preparations retain their separate scope. Source organism annotations were removed from assay_taxon fields. Current accessions do not establish full historical construct sequence identity.

### Material chemistry and pathway direction

graph: supported. Targets: MetaCyc:PWY0-42.

All forty-one baseline edges have explicit dispositions. The generic methylcitrate intermediates are not equated with stereospecific children. Rhea family directions and ChEBI ionic balances were replayed. Ten of thirteen freshly retrieved native frames exactly match historical hashes, including PWY0-42; three protein frames differ and are treated as current inspected objects. Four source mappings are unchanged.

### Bounded primary causal evidence

evidence: supported. Targets: MetaCyc:PWY0-42.

Complete original PMID11422389 and PMID12473114 scientific bodies, methods, tables and original figures were inspected. These support the tested PrpB assembly/activity and PrpD/AcnB coupled conversion. The complete PMID11782506 scientific body reports a distinct PrpD preparation with incompletely characterized products and disputed iron-sulfur interpretation. PMID22834299 abstract and reviewed IDA annotations provide bounded PrpE activation support; Acs propionate activity is not inferred from its acetate-only catalytic annotation.

### Bidirectional source coverage

completeness: supported. Targets: MetaCyc:PWY0-42.

Both the whole baseline and complete final draft were read: twenty-four participants, five reactions, forty-one edges, thirty-five references and four mappings. The predecessor had fifteen quotation instances; the current evidence-format follow-up has eighteen matching inspected source text. All baseline facts have dispositions, with no added physiological-flux or exact historical-sequence claims.

### Unresolved primary and preparation scope

evidence: unknown. Targets: MetaCyc:PWY0-42.

PrpE full Methods, PMID12706720 full text and some historical exact donor/construct sequences remain unavailable. The two PrpD reports differ in preparation and iron-sulfur interpretation; no constitutive cluster requirement is inferred. The absolute configuration of the generic methylcitrate intermediate is not resolved by these source objects. Database localization, cofactor and some alternative activation annotations retain their evidence tier. The 2001 PrpD original figure assets could not be retrieved.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY0-42.

The selected generated components and graph export preserve the curated biological and experimental scope.

### Source representation and unchanged biological scope

evidence: supported. Targets: MetaCyc:PWY0-42.

Three primary abstract paraphrases become short exact quotations with precise locations. All 41 triples, generic stereochemistry and preparation qualifications are preserved.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:PWY0-42 and twelve selected native frames; Rhea142; ChEBI255; six reviewed UniProtKB entries; Complete selected original source objects and pinned source replay. | supports | All forty-one baseline edges have explicit dispositions. The generic methylcitrate intermediates are not equated with stereospecific children. Rhea family directions and ChEBI ionic balances were replayed. Ten of thirteen freshly retrieved native frames exactly match historical hashes, including PWY0-42; three protein frames differ and are treated as current inspected objects. Four source mappings are unchanged. |
| identity | MetaCyc:PWY0-42 and twelve selected native frames; Rhea142; ChEBI255; six reviewed UniProtKB entries; Complete selected original source objects and pinned source replay. | supports | Six reviewed K-12 reference proteins and all thirteen native frames were inspected. Native W3350 PrpB/AcnB, TOP10 N-terminal His-tagged PrpB, tagged PrpD and W3110/JRG3259 PrpD preparations retain their separate scope. Source organism annotations were removed from assay_taxon fields. Current accessions do not establish full historical construct sequence identity. |
| primary | PMID:11422389; PMID:12473114; PMID:11782506; PMID:22834299; Original Wiley PDFs, all selected figures/tables and Methods; attributed primary-page transcription for PMID11782506; original Europe PMC abstract for PMID22834299. | supports | Complete original PMID11422389 and PMID12473114 scientific bodies, methods, tables and original figures were inspected. These support the tested PrpB assembly/activity and PrpD/AcnB coupled conversion. The complete PMID11782506 scientific body reports a distinct PrpD preparation with incompletely characterized products and disputed iron-sulfur interpretation. PMID22834299 abstract and reviewed IDA annotations provide bounded PrpE activation support; Acs propionate activity is not inferred from its acetate-only catalytic annotation. |
| boundaries | PMID:11422389; PMID:12473114; PMID:11782506; PMID:22834299; Original Wiley PDFs, all selected figures/tables and Methods; attributed primary-page transcription for PMID11782506; original Europe PMC abstract for PMID22834299. | supports | PrpE full Methods, PMID12706720 full text and some historical exact donor/construct sequences remain unavailable. The two PrpD reports differ in preparation and iron-sulfur interpretation; no constitutive cluster requirement is inferred. The absolute configuration of the generic methylcitrate intermediate is not resolved by these source objects. Database localization, cofactor and some alternative activation annotations retain their evidence tier. The 2001 PrpD original figure assets could not be retrieved. |
| projection | data/pathways/2-methylcitrate-cycle-i.yaml; pages/records/MetaCyc_PWY0-42.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 41 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/methylcitrate-ecoli-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |
| followup | PMID:12706720; PMID:28956599; Source-specific fields in research/causal_graphs/2026-12-10/evidence-format-three-followup-curation.json for MetaCyc:PWY0-42; exact original/library-object/catalog hashes and candidate reading receipt retained. | supports | Three primary abstract paraphrases become short exact quotations with precise locations. All 41 triples, generic stereochemistry and preparation qualifications are preserved. Absolute methylcitrate stereochemistry, PrpD cluster disagreement, preparation-specific metal responses and exact historical sequence equivalence remain unresolved. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- PrpE full Methods, PMID12706720 full text and some historical exact donor/construct sequences remain unavailable. The two PrpD reports differ in preparation and iron-sulfur interpretation; no constitutive cluster requirement is inferred. The absolute configuration of the generic methylcitrate intermediate is not resolved by these source objects. Database localization, cofactor and some alternative activation annotations retain their evidence tier. The 2001 PrpD original figure assets could not be retrieved.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- Absolute methylcitrate stereochemistry, PrpD cluster disagreement, preparation-specific metal responses and exact historical sequence equivalence remain unresolved.
- Unchanged scientific assessments reuse the exact previously read native/source baseline and immutable prior review. All bounded candidate changes and final rendered differences require explicit reading; no unavailable full Methods or new biological experiment is inferred.
- All285 native files and all frozen technical inputs remained unchanged throughout the full test run.
- Earlier complete source/record/projection readings are reused only through exact baseline hashes, with all bounded candidate and final rendered changes read.
- Finding dispositions concern the maintained assertions and do not resolve unavailable primary experiments or imply whole-corpus completion.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T083509Z-methylcitrate-evidence-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of 2-methylcitrate cycle I
started_at: '2026-12-14T08:34:21Z'
finished_at: '2026-12-14T08:35:09Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same agent curated and reassessed the complete target; no independent
    or human approval.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Three primary abstract paraphrases become short exact quotations with precise
  locations. All 41 triples, generic stereochemistry and preparation qualifications
  are preserved.
source:
  git_revision: 01a1a641329c0e2240571388f59244dd63e941d8
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 1770d8e79533c12a76ec91dde25c39d4c0f99f5026a096e5e0d7d1e4c93504ba
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 002627dbcd699eb32e8fd4b0ac227f503173d48d824ab880a2353af6d95e6d48
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: c45701a0915b598520699f180426a808e1ae96ba402e5ba09188c72df131e44f
    role: context
  - path: data/pathways/2-methylcitrate-cycle-i.yaml
    sha256: e073606a8660d779b86ab850b78c3d8def12c9bf3b15277f3eb26146101ff9c7
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 04a914058eed153260c681f4f131cb9aff7063693d7f36b18a4d088b01659ba9
    role: context
  - path: research/causal_graphs/2026-12-10/evidence-format-three-followup-curation.json
    sha256: 5e25c4382e887e06244ef6654a87163a521e0f7afa9b8bd35c75cc62bf500f01
    role: context
  - path: reviews/structured/20261211T120008Z-methylcitrate-ecoli-causal-graph/review.yaml
    sha256: c6c4eecb1fa4562dcef047de77d09ebb62192dcc20e47f29bff7ce65d53968f0
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: 2e45ba21ec5df6232a0675cc4e09e9442fd10abec7185bf55e842a296f2a3a64
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY0-42
  path: data/pathways/2-methylcitrate-cycle-i.yaml
  label: 2-methylcitrate cycle I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/2-methylcitrate-cycle-i.yaml
    role: maintained pathway record
scope:
  description: Complete maintained microbial pathway and generated projection, with
    exact-source reuse and the bounded follow-up changes.
  selection: One exact microbial pathway from the285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY0-42
checks:
- check_id: gate-1
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T07:42:13.172806+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:PWY0-42
- check_id: gate-2
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T07:42:47.510817+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:PWY0-42
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/evidence-format-three-followup/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/evidence-format-three-followup/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T07:43:26.759578+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:PWY0-42
- check_id: gate-4
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T07:43:27.186699+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:PWY0-42
- check_id: gate-5
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T07:44:15.574485+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:PWY0-42
- check_id: gate-6
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T07:45:04.942888+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:PWY0-42
- check_id: gate-7
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T07:45:20.536890+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:PWY0-42
- check_id: gate-8
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T07:46:56.452820+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:PWY0-42
- check_id: gate-9
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T07:52:31.467794+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:PWY0-42
- check_id: gate-10
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8294 passed, 3 skipped, 12 warnings in 2476.46s (0:41:16) ===========
  target_ids:
  - MetaCyc:PWY0-42
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY0-42
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:PWY0-42 and twelve selected native frames; Rhea142; ChEBI255;
    six reviewed UniProtKB entries
  locator: Complete selected original source objects and pinned source replay.
  summary: All forty-one baseline edges have explicit dispositions. The generic methylcitrate
    intermediates are not equated with stereospecific children. Rhea family directions
    and ChEBI ionic balances were replayed. Ten of thirteen freshly retrieved native
    frames exactly match historical hashes, including PWY0-42; three protein frames
    differ and are treated as current inspected objects. Four source mappings are
    unchanged.
  accessed_at: '2026-12-11T12:00:08Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc:PWY0-42 and twelve selected native frames; Rhea142; ChEBI255;
    six reviewed UniProtKB entries
  locator: Complete selected original source objects and pinned source replay.
  summary: Six reviewed K-12 reference proteins and all thirteen native frames were
    inspected. Native W3350 PrpB/AcnB, TOP10 N-terminal His-tagged PrpB, tagged PrpD
    and W3110/JRG3259 PrpD preparations retain their separate scope. Source organism
    annotations were removed from assay_taxon fields. Current accessions do not establish
    full historical construct sequence identity.
  accessed_at: '2026-12-11T12:00:08Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:11422389; PMID:12473114; PMID:11782506; PMID:22834299
  locator: Original Wiley PDFs, all selected figures/tables and Methods; attributed
    primary-page transcription for PMID11782506; original Europe PMC abstract for
    PMID22834299.
  summary: Complete original PMID11422389 and PMID12473114 scientific bodies, methods,
    tables and original figures were inspected. These support the tested PrpB assembly/activity
    and PrpD/AcnB coupled conversion. The complete PMID11782506 scientific body reports
    a distinct PrpD preparation with incompletely characterized products and disputed
    iron-sulfur interpretation. PMID22834299 abstract and reviewed IDA annotations
    provide bounded PrpE activation support; Acs propionate activity is not inferred
    from its acetate-only catalytic annotation.
  accessed_at: '2026-12-11T12:00:08Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PMID:11422389; PMID:12473114; PMID:11782506; PMID:22834299
  locator: Original Wiley PDFs, all selected figures/tables and Methods; attributed
    primary-page transcription for PMID11782506; original Europe PMC abstract for
    PMID22834299.
  summary: PrpE full Methods, PMID12706720 full text and some historical exact donor/construct
    sequences remain unavailable. The two PrpD reports differ in preparation and iron-sulfur
    interpretation; no constitutive cluster requirement is inferred. The absolute
    configuration of the generic methylcitrate intermediate is not resolved by these
    source objects. Database localization, cofactor and some alternative activation
    annotations retain their evidence tier. The 2001 PrpD original figure assets could
    not be retrieved.
  accessed_at: '2026-12-11T12:00:08Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/2-methylcitrate-cycle-i.yaml; pages/records/MetaCyc_PWY0-42.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T07:45:52Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 41 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/methylcitrate-ecoli-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T12:00:08Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
- evidence_id: followup
  kind: primary_source
  reference: PMID:12706720; PMID:28956599
  locator: Source-specific fields in research/causal_graphs/2026-12-10/evidence-format-three-followup-curation.json
    for MetaCyc:PWY0-42; exact original/library-object/catalog hashes and candidate
    reading receipt retained.
  summary: Three primary abstract paraphrases become short exact quotations with precise
    locations. All 41 triples, generic stereochemistry and preparation qualifications
    are preserved. Absolute methylcitrate stereochemistry, PrpD cluster disagreement,
    preparation-specific metal responses and exact historical sequence equivalence
    remain unresolved.
  support: supports
  accessed_at: '2026-12-13T18:24:31Z'
assessments:
- assessment_id: identity
  area: identity
  topic: Reference and experimental identity
  outcome: supported
  summary: Six reviewed K-12 reference proteins and all thirteen native frames were
    inspected. Native W3350 PrpB/AcnB, TOP10 N-terminal His-tagged PrpB, tagged PrpD
    and W3110/JRG3259 PrpD preparations retain their separate scope. Source organism
    annotations were removed from assay_taxon fields. Current accessions do not establish
    full historical construct sequence identity.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:PWY0-42
- assessment_id: material
  area: graph
  topic: Material chemistry and pathway direction
  outcome: supported
  summary: All forty-one baseline edges have explicit dispositions. The generic methylcitrate
    intermediates are not equated with stereospecific children. Rhea family directions
    and ChEBI ionic balances were replayed. Ten of thirteen freshly retrieved native
    frames exactly match historical hashes, including PWY0-42; three protein frames
    differ and are treated as current inspected objects. Four source mappings are
    unchanged.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:PWY0-42
- assessment_id: causality
  area: evidence
  topic: Bounded primary causal evidence
  outcome: supported
  summary: Complete original PMID11422389 and PMID12473114 scientific bodies, methods,
    tables and original figures were inspected. These support the tested PrpB assembly/activity
    and PrpD/AcnB coupled conversion. The complete PMID11782506 scientific body reports
    a distinct PrpD preparation with incompletely characterized products and disputed
    iron-sulfur interpretation. PMID22834299 abstract and reviewed IDA annotations
    provide bounded PrpE activation support; Acs propionate activity is not inferred
    from its acetate-only catalytic annotation.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:PWY0-42
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: 'Both the whole baseline and complete final draft were read: twenty-four
    participants, five reactions, forty-one edges, thirty-five references and four
    mappings. The predecessor had fifteen quotation instances; the current evidence-format
    follow-up has eighteen matching inspected source text. All baseline facts have
    dispositions, with no added physiological-flux or exact historical-sequence claims.'
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: K-12 reference annotations, W3350 native purification, TOP10 heterologous
      PrpB and W3110/JRG3259 PrpD preparations are separately scoped.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All forty-one baseline edges have explicit dispositions. The generic methylcitrate
      intermediates are not equated with stereospecific children. Rhea family directions
      and ChEBI ionic balances were replayed. Ten of thirteen freshly retrieved native
      frames exactly match historical hashes, including PWY0-42; three protein frames
      differ and are treated as current inspected objects. Four source mappings are
      unchanged.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: 'Both the whole baseline and complete final draft were read: twenty-four
      participants, five reactions, forty-one edges, thirty-five references and four
      mappings. The predecessor had fifteen quotation instances; the current evidence-format
      follow-up has eighteen matching inspected source text. All baseline facts have
      dispositions, with no added physiological-flux or exact historical-sequence
      claims.'
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Direct experiments, reviewed annotations, formal chemistry and unresolved
      provenance remain distinguishable.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PWY0-42
- assessment_id: limits
  area: evidence
  topic: Unresolved primary and preparation scope
  outcome: unknown
  summary: PrpE full Methods, PMID12706720 full text and some historical exact donor/construct
    sequences remain unavailable. The two PrpD reports differ in preparation and iron-sulfur
    interpretation; no constitutive cluster requirement is inferred. The absolute
    configuration of the generic methylcitrate intermediate is not resolved by these
    source objects. Database localization, cofactor and some alternative activation
    annotations retain their evidence tier. The 2001 PrpD original figure assets could
    not be retrieved.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:PWY0-42
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  evidence_ids:
  - projection
  target_ids:
  - MetaCyc:PWY0-42
- assessment_id: evidence-followup
  area: evidence
  topic: Source representation and unchanged biological scope
  outcome: supported
  summary: Three primary abstract paraphrases become short exact quotations with precise
    locations. All 41 triples, generic stereochemistry and preparation qualifications
    are preserved.
  evidence_ids:
  - followup
  dimensions:
  - name: evidence_tier
    value: Primary prose is quoted briefly; table, figure and deposited-structure
      observations remain traceable assertions. Interpretation and unresolved limits
      stay in descriptions.
    definition: Source representation checked separately from biological support.
    evidence_ids:
    - followup
  - name: taxon_condition
    value: Absolute methylcitrate stereochemistry, PrpD cluster disagreement, preparation-specific
      metal responses and exact historical sequence equivalence remain unresolved.
    definition: Exact experimental preparation and unresolved scope retained.
    evidence_ids:
    - followup
  target_ids:
  - MetaCyc:PWY0-42
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- PrpE full Methods, PMID12706720 full text and some historical exact donor/construct
  sequences remain unavailable. The two PrpD reports differ in preparation and iron-sulfur
  interpretation; no constitutive cluster requirement is inferred. The absolute configuration
  of the generic methylcitrate intermediate is not resolved by these source objects.
  Database localization, cofactor and some alternative activation annotations retain
  their evidence tier. The 2001 PrpD original figure assets could not be retrieved.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- Absolute methylcitrate stereochemistry, PrpD cluster disagreement, preparation-specific
  metal responses and exact historical sequence equivalence remain unresolved.
- Unchanged scientific assessments reuse the exact previously read native/source baseline
  and immutable prior review. All bounded candidate changes and final rendered differences
  require explicit reading; no unavailable full Methods or new biological experiment
  is inferred.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261211T120008Z-methylcitrate-ecoli-causal-graph
  relationship: Successor observation of the updated complete target. The prior observation
    had no findings; its limitations are preserved. Immutable history is preserved.
notes:
- All285 native files and all frozen technical inputs remained unchanged throughout
  the full test run.
- Earlier complete source/record/projection readings are reused only through exact
  baseline hashes, with all bounded candidate and final rendered changes read.
- Finding dispositions concern the maintained assertions and do not resolve unavailable
  primary experiments or imply whole-corpus completion.
```
