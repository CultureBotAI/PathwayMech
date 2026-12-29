# Scientific self-review of Cupriavidus PHB biosynthesis

- Review: 20261211T120339Z-phb-cupriavidus-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T11:15:46Z
- Finished UTC: 2026-12-11T12:03:39Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Twenty-four edges preserve the core H16 pathway and distinguish formal polymer extension from experimentally tested native and tagged enzyme preparations. Native thiolase inhibition is added with explicit physiological limits; polymer initiation and granule assembly remain outside the established mechanism.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 0ee0d412b4b55c0fc59d80da810dff79c1551178.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY1-3 | data/pathways/polyhydroxybutanoate-biosynthesis.yaml | maintained | polyhydroxybutanoate biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY1-3 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY1-3 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY1-3 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY1-3 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY1-3 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY1-3 | ========== 8252 passed, 3 skipped, 12 warnings in 2633.46s (0:43:53) =========== |
| just lint | passed | True | MetaCyc:PWY1-3 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY1-3 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY1-3 | Regenerated mapping export is byte-identical; neither target carries source mappings. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch32/kgx | passed | True | MetaCyc:PWY1-3 | All 24 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY1-3 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:PWY1-3.

Current reviewed P14611/P14697/P23608 identity, sequence and functional annotations were inspected for taxon381666. Source organism differs from recombinant expression host. PhaB reaction versus FUNCTION evidence codes and similarity-derived PhaC reaction annotation remain distinct. The1973 thiolase paper does not establish subunit number; PhaB tetramer and PhaC mixed assemblies are preparation-specific.

### Material chemistry and pathway direction

graph: supported. Targets: MetaCyc:PWY1-3.

The exact original MetaCyc 22.5 pathway matches its historical hash. All three native memberships and two orders were inspected and matched to Rhea 142, including the bidirectional thiolase cross-reference and reverse PhaB direction. Twelve roles balance against ChEBI 255; polymer14464/14465 retain n/n+1 states, with affine n terms cancelling and one C4H6O2 increment accounted for.

### Bounded primary causal evidence

evidence: supported. Targets: MetaCyc:PWY1-3.

PMID4198758 all ten original pages239-248 were visually read. Complete primary bodies, Methods and original figures were read for PMID23913421 and22369488: four and six figures respectively. Native thiolase condensation/CoA inhibition, tagged PhaB turnover and tagged H16 PhaC polymerization are represented separately. PMID2670935 remains an inspected cloning/activity abstract.

### Bidirectional source coverage

completeness: supported. Targets: MetaCyc:PWY1-3.

Whole baseline and complete final draft read. All20baseline facts have explicit dispositions, twelve chemical roles are balanced, two exact handoffs refined and four preparation-specific edges added. Eleven participants and three reactions retained. Nine primary quote instances verified. Neither target nor export introduces a new source mapping.

### Unresolved primary and preparation scope

evidence: unknown. Targets: MetaCyc:PWY1-3.

The auxiliary thiolase assay enzyme does not prove PhaB association, and magnesium added to that assay does not establish a bound cofactor. PhaB mutant labels conflict internally; no mutation-specific claim is added. PhaC replacement is tagged and overexpressing; PHB/PhaP1 association does not establish a mandatory granule precursor. Supplementary files unavailable; proposed mechanisms remain models.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY1-3.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:PWY1-3; UniProtKB:P14611/P14697/P23608; Rhea142/ChEBI255; PMID:4198758,2670935,23913421,22369488; Original native pathway and exact Rhea family closure; current protein functional projections;4198758 original scans;23913421/22369488 original HTML and figures;2670935 original abstract. | supports | The exact original MetaCyc 22.5 pathway matches its historical hash. All three native memberships and two orders were inspected and matched to Rhea 142, including the bidirectional thiolase cross-reference and reverse PhaB direction. Twelve roles balance against ChEBI 255; polymer14464/14465 retain n/n+1 states, with affine n terms cancelling and one C4H6O2 increment accounted for. |
| identity | MetaCyc:PWY1-3; UniProtKB:P14611/P14697/P23608; Rhea142/ChEBI255; PMID:4198758,2670935,23913421,22369488; Original native pathway and exact Rhea family closure; current protein functional projections;4198758 original scans;23913421/22369488 original HTML and figures;2670935 original abstract. | supports | Current reviewed P14611/P14697/P23608 identity, sequence and functional annotations were inspected for taxon381666. Source organism differs from recombinant expression host. PhaB reaction versus FUNCTION evidence codes and similarity-derived PhaC reaction annotation remain distinct. The1973 thiolase paper does not establish subunit number; PhaB tetramer and PhaC mixed assemblies are preparation-specific. |
| primary | MetaCyc:PWY1-3; UniProtKB:P14611/P14697/P23608; Rhea142/ChEBI255; PMID:4198758,2670935,23913421,22369488; Original native pathway and exact Rhea family closure; current protein functional projections;4198758 original scans;23913421/22369488 original HTML and figures;2670935 original abstract. | supports | PMID4198758 all ten original pages239-248 were visually read. Complete primary bodies, Methods and original figures were read for PMID23913421 and22369488: four and six figures respectively. Native thiolase condensation/CoA inhibition, tagged PhaB turnover and tagged H16 PhaC polymerization are represented separately. PMID2670935 remains an inspected cloning/activity abstract. |
| boundaries | MetaCyc:PWY1-3; UniProtKB:P14611/P14697/P23608; Rhea142/ChEBI255; PMID:4198758,2670935,23913421,22369488; Original native pathway and exact Rhea family closure; current protein functional projections;4198758 original scans;23913421/22369488 original HTML and figures;2670935 original abstract. | supports | The auxiliary thiolase assay enzyme does not prove PhaB association, and magnesium added to that assay does not establish a bound cofactor. PhaB mutant labels conflict internally; no mutation-specific claim is added. PhaC replacement is tagged and overexpressing; PHB/PhaP1 association does not establish a mandatory granule precursor. Supplementary files unavailable; proposed mechanisms remain models. |
| projection | data/pathways/polyhydroxybutanoate-biosynthesis.yaml; pages/records/MetaCyc_PWY1-3.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 24 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/phb-cupriavidus-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The auxiliary thiolase assay enzyme does not prove PhaB association, and magnesium added to that assay does not establish a bound cofactor. PhaB mutant labels conflict internally; no mutation-specific claim is added. PhaC replacement is tagged and overexpressing; PHB/PhaP1 association does not establish a mandatory granule precursor. Supplementary files unavailable; proposed mechanisms remain models.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Forty-five edges include twenty balanced material roles across five reactions, with explicit polymer n/n+1 states and formyl-CoA recycling. Five exact Rhea master authorities were added while all prior terms and mappings were preserved. Native, recombinant and indexed-text evidence retains experimental and access limitations.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T120339Z-phb-cupriavidus-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Cupriavidus PHB biosynthesis
started_at: '2026-12-11T11:15:46Z'
finished_at: '2026-12-11T12:03:39Z'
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
summary: Twenty-four edges preserve the core H16 pathway and distinguish formal polymer
  extension from experimentally tested native and tagged enzyme preparations. Native
  thiolase inhibition is added with explicit physiological limits; polymer initiation
  and granule assembly remain outside the established mechanism.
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
  - path: data/pathways/polyhydroxybutanoate-biosynthesis.yaml
    sha256: db0e81129f88ca27b4af5c17a2dba9ea2be285c27b00719eb0054f2fcb7623e1
    role: target
  - path: research/causal_graphs/2026-12-10/cohort-thirty-to-thirty-two-regressions.json
    sha256: 8fcc427638b0cbabb31e4ab398854ab9be07315fd8ec1724a616fbb647ac73d8
    role: context
  - path: research/causal_graphs/2026-12-10/oxalate-source-provenance-repair.json
    sha256: 5a051f9ecced59a9ea40d8530a039e373a52d2b03b286954e3304f75e40dde94
    role: context
  - path: research/causal_graphs/2026-12-10/phb-cupriavidus-sources.json
    sha256: c1f52955563a78cafbfd041704e214225b2247c46956a952be86747ff9bf2bfd
    role: context
  - path: research/causal_graphs/2026-12-10/thirty-second-batch-authority-additions.json
    sha256: 98fc8330b9f1cebd2486a3f0ab5101815fa5905bcdc46e8ac5b40c54cbeddfa1
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY1-3
  path: data/pathways/polyhydroxybutanoate-biosynthesis.yaml
  label: polyhydroxybutanoate biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/polyhydroxybutanoate-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY1-3
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY1-3
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY1-3
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY1-3
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY1-3
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY1-3
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2633.46s (0:43:53) ===========
  target_ids:
  - MetaCyc:PWY1-3
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY1-3
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY1-3
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated mapping export is byte-identical; neither target carries source
    mappings.
  target_ids:
  - MetaCyc:PWY1-3
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch32/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch32/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 24 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY1-3
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY1-3
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:PWY1-3; UniProtKB:P14611/P14697/P23608; Rhea142/ChEBI255; PMID:4198758,2670935,23913421,22369488
  locator: Original native pathway and exact Rhea family closure; current protein
    functional projections;4198758 original scans;23913421/22369488 original HTML
    and figures;2670935 original abstract.
  summary: The exact original MetaCyc 22.5 pathway matches its historical hash. All
    three native memberships and two orders were inspected and matched to Rhea 142,
    including the bidirectional thiolase cross-reference and reverse PhaB direction.
    Twelve roles balance against ChEBI 255; polymer14464/14465 retain n/n+1 states,
    with affine n terms cancelling and one C4H6O2 increment accounted for.
  accessed_at: '2026-12-11T12:03:39Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc:PWY1-3; UniProtKB:P14611/P14697/P23608; Rhea142/ChEBI255; PMID:4198758,2670935,23913421,22369488
  locator: Original native pathway and exact Rhea family closure; current protein
    functional projections;4198758 original scans;23913421/22369488 original HTML
    and figures;2670935 original abstract.
  summary: Current reviewed P14611/P14697/P23608 identity, sequence and functional
    annotations were inspected for taxon381666. Source organism differs from recombinant
    expression host. PhaB reaction versus FUNCTION evidence codes and similarity-derived
    PhaC reaction annotation remain distinct. The1973 thiolase paper does not establish
    subunit number; PhaB tetramer and PhaC mixed assemblies are preparation-specific.
  accessed_at: '2026-12-11T12:03:39Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: MetaCyc:PWY1-3; UniProtKB:P14611/P14697/P23608; Rhea142/ChEBI255; PMID:4198758,2670935,23913421,22369488
  locator: Original native pathway and exact Rhea family closure; current protein
    functional projections;4198758 original scans;23913421/22369488 original HTML
    and figures;2670935 original abstract.
  summary: 'PMID4198758 all ten original pages239-248 were visually read. Complete
    primary bodies, Methods and original figures were read for PMID23913421 and22369488:
    four and six figures respectively. Native thiolase condensation/CoA inhibition,
    tagged PhaB turnover and tagged H16 PhaC polymerization are represented separately.
    PMID2670935 remains an inspected cloning/activity abstract.'
  accessed_at: '2026-12-11T12:03:39Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: MetaCyc:PWY1-3; UniProtKB:P14611/P14697/P23608; Rhea142/ChEBI255; PMID:4198758,2670935,23913421,22369488
  locator: Original native pathway and exact Rhea family closure; current protein
    functional projections;4198758 original scans;23913421/22369488 original HTML
    and figures;2670935 original abstract.
  summary: The auxiliary thiolase assay enzyme does not prove PhaB association, and
    magnesium added to that assay does not establish a bound cofactor. PhaB mutant
    labels conflict internally; no mutation-specific claim is added. PhaC replacement
    is tagged and overexpressing; PHB/PhaP1 association does not establish a mandatory
    granule precursor. Supplementary files unavailable; proposed mechanisms remain
    models.
  accessed_at: '2026-12-11T12:03:39Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/polyhydroxybutanoate-biosynthesis.yaml; pages/records/MetaCyc_PWY1-3.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T12:03:39Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 24 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/phb-cupriavidus-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T12:03:39Z'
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
  summary: Current reviewed P14611/P14697/P23608 identity, sequence and functional
    annotations were inspected for taxon381666. Source organism differs from recombinant
    expression host. PhaB reaction versus FUNCTION evidence codes and similarity-derived
    PhaC reaction annotation remain distinct. The1973 thiolase paper does not establish
    subunit number; PhaB tetramer and PhaC mixed assemblies are preparation-specific.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:PWY1-3
- assessment_id: material
  area: graph
  topic: Material chemistry and pathway direction
  outcome: supported
  summary: The exact original MetaCyc 22.5 pathway matches its historical hash. All
    three native memberships and two orders were inspected and matched to Rhea 142,
    including the bidirectional thiolase cross-reference and reverse PhaB direction.
    Twelve roles balance against ChEBI 255; polymer14464/14465 retain n/n+1 states,
    with affine n terms cancelling and one C4H6O2 increment accounted for.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:PWY1-3
- assessment_id: causality
  area: evidence
  topic: Bounded primary causal evidence
  outcome: supported
  summary: 'PMID4198758 all ten original pages239-248 were visually read. Complete
    primary bodies, Methods and original figures were read for PMID23913421 and22369488:
    four and six figures respectively. Native thiolase condensation/CoA inhibition,
    tagged PhaB turnover and tagged H16 PhaC polymerization are represented separately.
    PMID2670935 remains an inspected cloning/activity abstract.'
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:PWY1-3
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: Whole baseline and complete final draft read. All20baseline facts have
    explicit dispositions, twelve chemical roles are balanced, two exact handoffs
    refined and four preparation-specific edges added. Eleven participants and three
    reactions retained. Nine primary quote instances verified. Neither target nor
    export introduces a new source mapping.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Cupriavidus necator H16 reference scope; native1973 H16 preparation, recombinant
      E. coli PhaB and modified H16 Re2018 PhaC are separate experimental contexts.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: The exact original MetaCyc 22.5 pathway matches its historical hash. All
      three native memberships and two orders were inspected and matched to Rhea 142,
      including the bidirectional thiolase cross-reference and reverse PhaB direction.
      Twelve roles balance against ChEBI 255; polymer14464/14465 retain n/n+1 states,
      with affine n terms cancelling and one C4H6O2 increment accounted for.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Whole baseline and complete final draft read. All20baseline facts have
      explicit dispositions, twelve chemical roles are balanced, two exact handoffs
      refined and four preparation-specific edges added. Eleven participants and three
      reactions retained. Nine primary quote instances verified. Neither target nor
      export introduces a new source mapping.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Primary experiments, formal chemistry, source-model assertions and reviewed
      annotations retain distinct evidence strength.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PWY1-3
- assessment_id: limits
  area: evidence
  topic: Unresolved primary and preparation scope
  outcome: unknown
  summary: The auxiliary thiolase assay enzyme does not prove PhaB association, and
    magnesium added to that assay does not establish a bound cofactor. PhaB mutant
    labels conflict internally; no mutation-specific claim is added. PhaC replacement
    is tagged and overexpressing; PHB/PhaP1 association does not establish a mandatory
    granule precursor. Supplementary files unavailable; proposed mechanisms remain
    models.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:PWY1-3
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY1-3
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The auxiliary thiolase assay enzyme does not prove PhaB association, and magnesium
  added to that assay does not establish a bound cofactor. PhaB mutant labels conflict
  internally; no mutation-specific claim is added. PhaC replacement is tagged and
  overexpressing; PHB/PhaP1 association does not establish a mandatory granule precursor.
  Supplementary files unavailable; proposed mechanisms remain models.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Forty-five edges
  include twenty balanced material roles across five reactions, with explicit polymer
  n/n+1 states and formyl-CoA recycling. Five exact Rhea master authorities were added
  while all prior terms and mappings were preserved. Native, recombinant and indexed-text
  evidence retains experimental and access limitations.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
