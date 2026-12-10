# Scientific self-review of bacterial 4-aminobenzoate synthesis causal graph

- Review: 20261210T214934Z-paba-ecoli-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T21:22:53Z
- Finished UTC: 2026-12-10T21:49:34Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Two reactions have 34 evidence-bearing edges covering balanced chemistry, an aminodeoxychorismate handoff, native PabAB and PabC assemblies, and preparation-qualified catalytic, cofactor and inhibitor evidence. Ammonia-dependent isolated PabB is distinguished from the glutamine-dependent assembled reaction.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 31dd7ef825b3fb15792ed95ccb86b8dde243768b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-6543 | data/pathways/4-aminobenzoate-biosynthesis-i.yaml | maintained | 4-aminobenzoate biosynthesis I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY-6543 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-6543 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-6543 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-6543 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY-6543 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY-6543 | ========== 8252 passed, 3 skipped, 12 warnings in 1981.74s (0:33:01) =========== |
| just lint | passed | True | MetaCyc:PWY-6543 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY-6543 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY-6543 | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch15/kgx | passed | True | MetaCyc:PWY-6543 | All 34 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY-6543 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:PWY-6543.

Reference identities and source-defined assemblies remain distinct from historical preparations. PabB N-terminal Pro12 differs from the modern reference Leu12; no complete sequence equivalence is assumed. Cytosol annotations are source-scoped, not assay-host localization measurements.

### Complete material chemistry

graph: supported. Targets: MetaCyc:PWY-6543.

Two equations balance with eight material roles. Native PabAB and PabC composition and activity links are explicit. ADC chemical identity and active authority coverage are independently grounded; source reaction order is represented as material handoff, not channeling.

### Catalytic and regulatory evidence

evidence: supported. Targets: MetaCyc:PWY-6543.

Assembled glutamine-dependent synthase catalysis and DON inhibition, PabB magnesium dependence, PabC lyase catalysis, PLP observations and gene disruption support six qualified primary edges. Ye1990 ammonia-dependent isolated PabB assays are not relabeled as glutamine-dependent PabAB assays.

### Bidirectional source coverage

completeness: supported. Targets: MetaCyc:PWY-6543.

Both issued reactions, eight balanced material roles, one intermediate handoff, two memberships, PabAB/PabC assemblies, their exact component links, source catalytic/cofactor assignments and three cytosol annotations are represented. Six primary edges retain construct and assay scope.

### Unresolved experimental scope

evidence: unknown. Targets: MetaCyc:PWY-6543.

PabAB association is condition-dependent and no stable ternary PabABC complex or intracellular channel is established. Definitive ADC NMR assignment was deferred in Ye1990. PLP reconstitution failed; estimated occupancy and proposed atomic intermediates remain qualified. DON kinetics do not establish isolated PabB inhibition. Ambiguous micro-unit values in the1995 extraction are omitted.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-6543.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:PWY-6543 and exact native pathway, reaction, protein, complex and activity frames; Rhea142; ChEBI255; Exact native reaction/fact fields, independent ionic formulas and charge balance. | supports | Two equations balance with eight material roles. Native PabAB and PabC composition and activity links are explicit. ADC chemical identity and active authority coverage are independently grounded; source reaction order is represented as material handoff, not channeling. |
| identity | Three reviewed UniProt entries, exact native PabAB/PabC complex and protein frames; Exact source identifiers, versions, component coefficients, reciprocal mappings and preparation qualifiers. | supports | Reference identities and source-defined assemblies remain distinct from historical preparations. PabB N-terminal Pro12 differs from the modern reference Leu12; no complete sequence equivalence is assumed. Cytosol annotations are source-scoped, not assay-host localization measurements. |
| primary | PMID:2251281; PMID:1644759; PMID:7592344; All Ye1990 and Green1992 original scans; Viswanathan1995 complete derived publisher-PDF text with explicit damaged-symbol limits. | supports | Assembled glutamine-dependent synthase catalysis and DON inhibition, PabB magnesium dependence, PabC lyase catalysis, PLP observations and gene disruption support six qualified primary edges. Ye1990 ammonia-dependent isolated PabB assays are not relabeled as glutamine-dependent PabAB assays. |
| boundaries | PMID:2251281; PMID:1644759; PMID:7592344; original source annotations; Actual constructs, assay conditions, original conflicting statements and evidence-access limits. | supports | PabAB association is condition-dependent and no stable ternary PabABC complex or intracellular channel is established. Definitive ADC NMR assignment was deferred in Ye1990. PLP reconstitution failed; estimated occupancy and proposed atomic intermediates remain qualified. DON kinetics do not establish isolated PabB inhibition. Ambiguous micro-unit values in the1995 extraction are omitted. |
| projection | data/pathways/4-aminobenzoate-biosynthesis-i.yaml; pages/records/MetaCyc_PWY-6543.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 34 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/paba-ecoli-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Historical preparation sequences are not equated to complete modern UniProt reference sequences; PabB Pro12 differs from current Leu12.
- Ye1990 used ammonia with isolated PabB and did not sequence-identify enzyme X. Definitive ADC NMR structure was deferred.
- PabAB association is condition-dependent; no stable ternary PabABC complex or intracellular channel is established.
- PLP reconstitution failed; the estimated occupancy and proposed Lys140/atomic mechanism are not treated as fixed measured facts.
- DON kinetics concern the assembled reaction with excess PabA, not isolated PabB inhibition; product-release order and a unique kinetic mechanism remain unresolved.
- The 1995 derived PDF text damages micro symbols; ambiguous numerical values are omitted. Other cited primary papers remain metadata-only.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All three selected microbial records were held unchanged during the required full suite. Three MetaCyc complex identities and three ChEBI chemical identities were added from independently inspected native XML and ontology sources; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T214934Z-paba-ecoli-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of bacterial 4-aminobenzoate synthesis causal graph
started_at: '2026-12-10T21:22:53Z'
finished_at: '2026-12-10T21:49:34Z'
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
summary: Two reactions have 34 evidence-bearing edges covering balanced chemistry,
  an aminodeoxychorismate handoff, native PabAB and PabC assemblies, and preparation-qualified
  catalytic, cofactor and inhibitor evidence. Ammonia-dependent isolated PabB is distinguished
  from the glutamine-dependent assembled reaction.
source:
  git_revision: 31dd7ef825b3fb15792ed95ccb86b8dde243768b
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 9f83c5b114091ede47136d190133c0cd5f108fdf31f7344a87a01d986271401c
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: dc7b7ec4ffc797c5e8b3b4ed0550c294bea6af7c48a2ee7daf5ca1ffc24a3323
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: f113b647198c6a24fbdb6c91e8064553a2db1470ab9935699b195b011a5b0293
    role: context
  - path: data/pathways/4-aminobenzoate-biosynthesis-i.yaml
    sha256: 04bc95c8e66456da547d2c0903686c9b015b528f9d0bed603abf3599e08ed0bf
    role: target
  - path: research/causal_graphs/2026-12-10/fifteenth-batch-authority-additions.json
    sha256: 55d8e9f3e7832314287332f8b430d21fabcf89181e20d3b8eca98aaee6147a86
    role: context
  - path: research/causal_graphs/2026-12-10/paba-ecoli-sources.json
    sha256: e5a68ca96d345673c98ce11af659644a61f86fa983af9380e29e51a133a487b7
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY-6543
  path: data/pathways/4-aminobenzoate-biosynthesis-i.yaml
  label: 4-aminobenzoate biosynthesis I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/4-aminobenzoate-biosynthesis-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-6543
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6543
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6543
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6543
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6543
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6543
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 1981.74s (0:33:01) ===========
  target_ids:
  - MetaCyc:PWY-6543
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY-6543
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY-6543
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - MetaCyc:PWY-6543
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch15/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch15/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 34 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY-6543
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-6543
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:PWY-6543 and exact native pathway, reaction, protein, complex
    and activity frames; Rhea142; ChEBI255
  locator: Exact native reaction/fact fields, independent ionic formulas and charge
    balance.
  summary: Two equations balance with eight material roles. Native PabAB and PabC
    composition and activity links are explicit. ADC chemical identity and active
    authority coverage are independently grounded; source reaction order is represented
    as material handoff, not channeling.
  accessed_at: '2026-12-10T21:49:34Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: Three reviewed UniProt entries, exact native PabAB/PabC complex and protein
    frames
  locator: Exact source identifiers, versions, component coefficients, reciprocal
    mappings and preparation qualifiers.
  summary: Reference identities and source-defined assemblies remain distinct from
    historical preparations. PabB N-terminal Pro12 differs from the modern reference
    Leu12; no complete sequence equivalence is assumed. Cytosol annotations are source-scoped,
    not assay-host localization measurements.
  accessed_at: '2026-12-10T21:49:34Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:2251281; PMID:1644759; PMID:7592344
  locator: All Ye1990 and Green1992 original scans; Viswanathan1995 complete derived
    publisher-PDF text with explicit damaged-symbol limits.
  summary: Assembled glutamine-dependent synthase catalysis and DON inhibition, PabB
    magnesium dependence, PabC lyase catalysis, PLP observations and gene disruption
    support six qualified primary edges. Ye1990 ammonia-dependent isolated PabB assays
    are not relabeled as glutamine-dependent PabAB assays.
  accessed_at: '2026-12-10T21:49:34Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PMID:2251281; PMID:1644759; PMID:7592344; original source annotations
  locator: Actual constructs, assay conditions, original conflicting statements and
    evidence-access limits.
  summary: PabAB association is condition-dependent and no stable ternary PabABC complex
    or intracellular channel is established. Definitive ADC NMR assignment was deferred
    in Ye1990. PLP reconstitution failed; estimated occupancy and proposed atomic
    intermediates remain qualified. DON kinetics do not establish isolated PabB inhibition.
    Ambiguous micro-unit values in the1995 extraction are omitted.
  accessed_at: '2026-12-10T21:49:34Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/4-aminobenzoate-biosynthesis-i.yaml; pages/records/MetaCyc_PWY-6543.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-10T21:49:34Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 34 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/paba-ecoli-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-10T21:49:34Z'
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
  summary: Reference identities and source-defined assemblies remain distinct from
    historical preparations. PabB N-terminal Pro12 differs from the modern reference
    Leu12; no complete sequence equivalence is assumed. Cytosol annotations are source-scoped,
    not assay-host localization measurements.
  evidence_ids:
  - identity
  - primary
  dimensions:
  - name: taxon_condition
    value: Modern E. coli reference accessions are distinguished from the actual historical
      overexpression, native purification and gene-disruption preparations. No historical
      full sequence or invariant assembly composition is inferred from a source mapping.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Two equations balance with eight material roles. Native PabAB and PabC
      composition and activity links are explicit. ADC chemical identity and active
      authority coverage are independently grounded; source reaction order is represented
      as material handoff, not channeling.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Both issued reactions, eight balanced material roles, one intermediate
      handoff, two memberships, PabAB/PabC assemblies, their exact component links,
      source catalytic/cofactor assignments and three cytosol annotations are represented.
      Six primary edges retain construct and assay scope.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, reviewed annotations, inspected primary experiments
      and unmeasured interpretations are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PWY-6543
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: Two equations balance with eight material roles. Native PabAB and PabC
    composition and activity links are explicit. ADC chemical identity and active
    authority coverage are independently grounded; source reaction order is represented
    as material handoff, not channeling.
  evidence_ids:
  - native
  dimensions:
  - name: taxon_condition
    value: Modern E. coli reference accessions are distinguished from the actual historical
      overexpression, native purification and gene-disruption preparations. No historical
      full sequence or invariant assembly composition is inferred from a source mapping.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Two equations balance with eight material roles. Native PabAB and PabC
      composition and activity links are explicit. ADC chemical identity and active
      authority coverage are independently grounded; source reaction order is represented
      as material handoff, not channeling.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Both issued reactions, eight balanced material roles, one intermediate
      handoff, two memberships, PabAB/PabC assemblies, their exact component links,
      source catalytic/cofactor assignments and three cytosol annotations are represented.
      Six primary edges retain construct and assay scope.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, reviewed annotations, inspected primary experiments
      and unmeasured interpretations are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PWY-6543
- assessment_id: causality
  area: evidence
  topic: Catalytic and regulatory evidence
  outcome: supported
  summary: Assembled glutamine-dependent synthase catalysis and DON inhibition, PabB
    magnesium dependence, PabC lyase catalysis, PLP observations and gene disruption
    support six qualified primary edges. Ye1990 ammonia-dependent isolated PabB assays
    are not relabeled as glutamine-dependent PabAB assays.
  evidence_ids:
  - primary
  - identity
  dimensions:
  - name: taxon_condition
    value: Modern E. coli reference accessions are distinguished from the actual historical
      overexpression, native purification and gene-disruption preparations. No historical
      full sequence or invariant assembly composition is inferred from a source mapping.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Two equations balance with eight material roles. Native PabAB and PabC
      composition and activity links are explicit. ADC chemical identity and active
      authority coverage are independently grounded; source reaction order is represented
      as material handoff, not channeling.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Both issued reactions, eight balanced material roles, one intermediate
      handoff, two memberships, PabAB/PabC assemblies, their exact component links,
      source catalytic/cofactor assignments and three cytosol annotations are represented.
      Six primary edges retain construct and assay scope.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, reviewed annotations, inspected primary experiments
      and unmeasured interpretations are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PWY-6543
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: Both issued reactions, eight balanced material roles, one intermediate
    handoff, two memberships, PabAB/PabC assemblies, their exact component links,
    source catalytic/cofactor assignments and three cytosol annotations are represented.
    Six primary edges retain construct and assay scope.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Modern E. coli reference accessions are distinguished from the actual historical
      overexpression, native purification and gene-disruption preparations. No historical
      full sequence or invariant assembly composition is inferred from a source mapping.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Two equations balance with eight material roles. Native PabAB and PabC
      composition and activity links are explicit. ADC chemical identity and active
      authority coverage are independently grounded; source reaction order is represented
      as material handoff, not channeling.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Both issued reactions, eight balanced material roles, one intermediate
      handoff, two memberships, PabAB/PabC assemblies, their exact component links,
      source catalytic/cofactor assignments and three cytosol annotations are represented.
      Six primary edges retain construct and assay scope.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, reviewed annotations, inspected primary experiments
      and unmeasured interpretations are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PWY-6543
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: PabAB association is condition-dependent and no stable ternary PabABC complex
    or intracellular channel is established. Definitive ADC NMR assignment was deferred
    in Ye1990. PLP reconstitution failed; estimated occupancy and proposed atomic
    intermediates remain qualified. DON kinetics do not establish isolated PabB inhibition.
    Ambiguous micro-unit values in the1995 extraction are omitted.
  evidence_ids:
  - boundaries
  - primary
  dimensions:
  - name: taxon_condition
    value: Modern E. coli reference accessions are distinguished from the actual historical
      overexpression, native purification and gene-disruption preparations. No historical
      full sequence or invariant assembly composition is inferred from a source mapping.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Two equations balance with eight material roles. Native PabAB and PabC
      composition and activity links are explicit. ADC chemical identity and active
      authority coverage are independently grounded; source reaction order is represented
      as material handoff, not channeling.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Both issued reactions, eight balanced material roles, one intermediate
      handoff, two memberships, PabAB/PabC assemblies, their exact component links,
      source catalytic/cofactor assignments and three cytosol annotations are represented.
      Six primary edges retain construct and assay scope.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, reviewed annotations, inspected primary experiments
      and unmeasured interpretations are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PWY-6543
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY-6543
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Historical preparation sequences are not equated to complete modern UniProt reference
  sequences; PabB Pro12 differs from current Leu12.
- Ye1990 used ammonia with isolated PabB and did not sequence-identify enzyme X. Definitive
  ADC NMR structure was deferred.
- PabAB association is condition-dependent; no stable ternary PabABC complex or intracellular
  channel is established.
- PLP reconstitution failed; the estimated occupancy and proposed Lys140/atomic mechanism
  are not treated as fixed measured facts.
- DON kinetics concern the assembled reaction with excess PabA, not isolated PabB
  inhibition; product-release order and a unique kinetic mechanism remain unresolved.
- The 1995 derived PDF text damages micro symbols; ambiguous numerical values are
  omitted. Other cited primary papers remain metadata-only.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- All three selected microbial records were held unchanged during the required full
  suite. Three MetaCyc complex identities and three ChEBI chemical identities were
  added from independently inspected native XML and ontology sources; all previous
  authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
