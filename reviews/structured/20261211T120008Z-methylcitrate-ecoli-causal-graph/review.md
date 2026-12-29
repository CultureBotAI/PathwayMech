# Scientific self-review of the E. coli methylcitrate graph

- Review: 20261211T120008Z-methylcitrate-ecoli-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T11:15:33Z
- Finished UTC: 2026-12-11T12:00:08Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Forty-one edges retain five source pathway reactions, twenty-one balanced material roles, four exact chemical handoffs and five memberships. PrpC dimer and PrpB tetramer annotations remain distinct from recombinant preparations. Alternative propionate activation and conflicting PrpD iron-sulfur interpretations retain their source scope.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 0ee0d412b4b55c0fc59d80da810dff79c1551178.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY0-42 | data/pathways/2-methylcitrate-cycle-i.yaml | maintained | 2-methylcitrate cycle I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY0-42 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY0-42 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY0-42 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY0-42 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY0-42 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY0-42 | ========== 8252 passed, 3 skipped, 12 warnings in 2633.46s (0:43:53) =========== |
| just lint | passed | True | MetaCyc:PWY0-42 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY0-42 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY0-42 | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch30/kgx | passed | True | MetaCyc:PWY0-42 | All 41 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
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

Both the whole baseline and complete final draft were read: twenty-four participants, five reactions, forty-one edges, thirty-five references and four mappings. Fifteen quotation instances match inspected source text. All baseline facts have dispositions, with no added physiological-flux or exact historical-sequence claims.

### Unresolved primary and preparation scope

evidence: unknown. Targets: MetaCyc:PWY0-42.

PrpE full Methods, PMID12706720 full text and some historical exact donor/construct sequences remain unavailable. The two PrpD reports differ in preparation and iron-sulfur interpretation; no constitutive cluster requirement is inferred. The absolute configuration of the generic methylcitrate intermediate is not resolved by these source objects. Database localization, cofactor and some alternative activation annotations retain their evidence tier. The 2001 PrpD original figure assets could not be retrieved.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY0-42.

The selected generated components and graph export preserve the curated biological and experimental scope.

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

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- PrpE full Methods, PMID12706720 full text and some historical exact donor/construct sequences remain unavailable. The two PrpD reports differ in preparation and iron-sulfur interpretation; no constitutive cluster requirement is inferred. The absolute configuration of the generic methylcitrate intermediate is not resolved by these source objects. Database localization, cofactor and some alternative activation annotations retain their evidence tier. The 2001 PrpD original figure assets could not be retrieved.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Ninety-three edges include forty-seven balanced material roles, ten exact chemical handoffs and eleven memberships. Four disputed split-ICL2 edges were removed with explicit dispositions. Seven source mappings and all authority snapshots are unchanged. Glyoxylate malate-inhibition and manganese-substitution provenance remains evidence-limited.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T120008Z-methylcitrate-ecoli-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of the E. coli methylcitrate graph
started_at: '2026-12-11T11:15:33Z'
finished_at: '2026-12-11T12:00:08Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent curated and reassessed this record; no independent
    or human approval is claimed.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Forty-one edges retain five source pathway reactions, twenty-one balanced
  material roles, four exact chemical handoffs and five memberships. PrpC dimer and
  PrpB tetramer annotations remain distinct from recombinant preparations. Alternative
  propionate activation and conflicting PrpD iron-sulfur interpretations retain their
  source scope.
source:
  git_revision: 0ee0d412b4b55c0fc59d80da810dff79c1551178
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 88036715a12291b357d603b338ff84b71be4aa7a85f20b12116aeb27c605d157
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: a48b1ce36419ea8efc813d6ea3f7393bf01da6292f30070e8de0362a1c5bc5d4
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 4d0bd1cd6c31e02d1936472f1f82befcd93d09f8166463b7bda8161dfbf6f150
    role: context
  - path: data/pathways/2-methylcitrate-cycle-i.yaml
    sha256: 8db39a20237c0df4750ded357cec8e8ceadd4f437967d2e554dc94eea0fc5dfd
    role: target
  - path: research/causal_graphs/2026-12-10/methylcitrate-ecoli-sources.json
    sha256: 3dd42806bdbd23b99ad93114f346fcfb9dee31a0076ac3eb9f7380cd01f30cfb
    role: context
  - path: research/causal_graphs/2026-12-10/thirtieth-batch-authority-additions.json
    sha256: e79a716a67e4d3c79035660577b606257b37efadf90974ce620cf8952c72e8f0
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
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY0-42
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-42
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-42
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-42
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-42
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-42
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2633.46s (0:43:53) ===========
  target_ids:
  - MetaCyc:PWY0-42
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY0-42
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY0-42
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - MetaCyc:PWY0-42
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch30/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch30/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 41 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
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
  accessed_at: '2026-12-11T12:00:08Z'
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
    mappings. Fifteen quotation instances match inspected source text. All baseline
    facts have dispositions, with no added physiological-flux or exact historical-sequence
    claims.'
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
      mappings. Fifteen quotation instances match inspected source text. All baseline
      facts have dispositions, with no added physiological-flux or exact historical-sequence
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
  target_ids:
  - MetaCyc:PWY0-42
  evidence_ids:
  - projection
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
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Ninety-three edges
  include forty-seven balanced material roles, ten exact chemical handoffs and eleven
  memberships. Four disputed split-ICL2 edges were removed with explicit dispositions.
  Seven source mappings and all authority snapshots are unchanged. Glyoxylate malate-inhibition
  and manganese-substitution provenance remains evidence-limited.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
