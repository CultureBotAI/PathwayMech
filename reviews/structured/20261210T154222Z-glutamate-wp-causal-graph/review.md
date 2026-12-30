# Yeast glutamate degradation: native GPML coverage and qualified GABA-shunt evidence

- Review: 20261210T154222Z-glutamate-wp-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T15:11:10Z
- Finished UTC: 2026-12-10T15:42:22Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The source-defined three-step glutamate-to-succinate route preserves all 17 original GPML assertions and two prior PLP relations, with 14 balanced material coefficients, three memberships and two intermediate handoffs. Exact reference identities are separated from NX1 Gad1, historical Uga1 and W303-derived Uga2 preparations; source and assay discrepancies remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 12993143150019923c77e820eeda9067a12ede32.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| WikiPathways:WP556 | data/pathways/glutamate-degradation-i.yaml | maintained | Glutamate degradation I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | WikiPathways:WP556 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | WikiPathways:WP556 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | WikiPathways:WP556 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | WikiPathways:WP556 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | WikiPathways:WP556 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | WikiPathways:WP556 | ========== 8252 passed, 3 skipped, 12 warnings in 2401.68s (0:40:01) =========== |
| just lint | passed | True | WikiPathways:WP556 | All checks passed. |
| just render-pages | passed | True | WikiPathways:WP556 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | WikiPathways:WP556 | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch8/kgx | passed | True | WikiPathways:WP556 | All 33 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | WikiPathways:WP556 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: WikiPathways:WP556.

Gad1, Uga1 and Uga2 identities are source annotations, not proof that historical preparations match complete reference sequences. PLP and cellular locations retain their source evidence tier.

### Complete material chemistry

graph: supported. Targets: WikiPathways:WP556.

All 17 original diagram assertions and two proton glyphs retained;14 molecular coefficients and three reaction memberships checked. Chemical flux is selected explicitly, without changing the diagram-defined pathway identity.

### Catalytic and cofactor support

evidence: supported. Targets: WikiPathways:WP556.

NX1 Gad1 heterologous extract/purified assays, distinct Uga1/Uga2 preparations and V5 gad1/uga2 genetics support scoped pathway activities. Xiong kinetic units and yield reports conflict; PLP or pyridoxal medium supplementation is not binding evidence.

### Bidirectional source coverage

completeness: supported. Targets: WikiPathways:WP556.

All original GPML relationships remain represented and all three biochemical activities have scoped support. Exact previously inspected GABA facts are reused without transferring unrelated experimental strains or treating medium additions as bound cofactors.

### Unresolved experimental scope

evidence: unknown. Targets: WikiPathways:WP556.

No reference-strain substitution, obligatory multienzyme assembly, direct transfer channel, universal flux fraction or unseen supplement-figure claim. Gad1 deletion did not eliminate baseline succinate; exogenous GABA conversion was condition-dependent.

### Native and generated agreement

representation: supported. Targets: WikiPathways:WP556.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | WikiPathways:WP556 revision140475; RHEA:17786; RHEA:23353; RHEA:13218; RHEA:13214; ChEBI255; Original GPML retained from pinned gzip, complete native interaction and participant scope; exact Rhea closures and independent chemical authority checks. | supports | All 17 original diagram assertions and two proton glyphs retained;14 molecular coefficients and three reaction memberships checked. Chemical flux is selected explicitly, without changing the diagram-defined pathway identity. |
| identity | UniProtKB:Q04792; UniProtKB:P17649; UniProtKB:P38067; exact SGD cross-references; Complete reviewed JSON entries, functional comments, protein features and exact native cross-references; reused original GABA source hashes. | supports | Gad1, Uga1 and Uga2 identities are source annotations, not proof that historical preparations match complete reference sequences. PLP and cellular locations retain their source evidence tier. |
| primary | PMID:28656550; PMID:19411412; PMID:17355287; PMID:25092794; PMID:3888627; Xiong2017 complete 11-page main article, original Figures2-5 and supplementary DOC text; Bach2009 complete main text and original Figures3/4; exact previously inspected GABA sources reused by verified hash. | supports | NX1 Gad1 heterologous extract/purified assays, distinct Uga1/Uga2 preparations and V5 gad1/uga2 genetics support scoped pathway activities. Xiong kinetic units and yield reports conflict; PLP or pyridoxal medium supplementation is not binding evidence. |
| boundaries | Xiong2017; Bach2009; exact reused GABA primary sources; Methods, genetic backgrounds, measured products and figure/table context. | supports | No reference-strain substitution, obligatory multienzyme assembly, direct transfer channel, universal flux fraction or unseen supplement-figure claim. Gad1 deletion did not eliminate baseline succinate; exogenous GABA conversion was condition-dependent. |
| projection | data/pathways/glutamate-degradation-i.yaml; pages/records/WikiPathways_WP556.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 33 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/glutamate-wp-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Xiong supplementary text was read but its embedded figure pixels were not inspected.
- NX1 complete issuing Gad1 sequence and experiment-specific tag state remain unresolved.
- Xiong kcat/Km printed units and medium/yield descriptions conflict and are not normalized into constants.
- V5 fermentative genetics do not imply all succinate is made through the GABA shunt.
- Exact contemporary reference sequences, physiological assemblies and direct channeling remain unresolved.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All five selected microbial records were held unchanged during the required full suite. Four authority terms were added from independent ChEBI/Rhea snapshots and exact native UniProt queries; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T154222Z-glutamate-wp-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'Yeast glutamate degradation: native GPML coverage and qualified GABA-shunt
  evidence'
started_at: '2026-12-10T15:11:10Z'
finished_at: '2026-12-10T15:42:22Z'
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
summary: The source-defined three-step glutamate-to-succinate route preserves all
  17 original GPML assertions and two prior PLP relations, with 14 balanced material
  coefficients, three memberships and two intermediate handoffs. Exact reference identities
  are separated from NX1 Gad1, historical Uga1 and W303-derived Uga2 preparations;
  source and assay discrepancies remain explicit.
source:
  git_revision: 12993143150019923c77e820eeda9067a12ede32
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 9f83c5b114091ede47136d190133c0cd5f108fdf31f7344a87a01d986271401c
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 241daa811cb6cffa7bd2e413a980652b1630c7a5b65ed4a1a4459fa953a55c7e
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 406acd8400c8235d12fcf13480fe08b0adf6b11d57c567134f191a5f6cfd39e2
    role: context
  - path: data/pathways/glutamate-degradation-i.yaml
    sha256: f0774758140d9a192a8ad34e5b3f0c1b6c1729805cd75f799177f7969678bfa8
    role: target
  - path: research/causal_graphs/2026-12-10/glutamate-wp-sources.json
    sha256: a60c09304eccc8c1eeeb1d5e118b7d3f1dab82f6d8fcb6edfde6bb367dcc40cc
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: WikiPathways:WP556
  path: data/pathways/glutamate-degradation-i.yaml
  kind: maintained
  label: Glutamate degradation I
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/glutamate-degradation-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - WikiPathways:WP556
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP556
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP556
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP556
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP556
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP556
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2401.68s (0:40:01) ===========
  target_ids:
  - WikiPathways:WP556
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - WikiPathways:WP556
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - WikiPathways:WP556
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - WikiPathways:WP556
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch8/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch8/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 33 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - WikiPathways:WP556
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - WikiPathways:WP556
evidence:
- evidence_id: native
  kind: database
  reference: WikiPathways:WP556 revision140475; RHEA:17786; RHEA:23353; RHEA:13218;
    RHEA:13214; ChEBI255
  locator: Original GPML retained from pinned gzip, complete native interaction and
    participant scope; exact Rhea closures and independent chemical authority checks.
  summary: All 17 original diagram assertions and two proton glyphs retained;14 molecular
    coefficients and three reaction memberships checked. Chemical flux is selected
    explicitly, without changing the diagram-defined pathway identity.
  accessed_at: '2026-12-10T15:42:22Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:Q04792; UniProtKB:P17649; UniProtKB:P38067; exact SGD cross-references
  locator: Complete reviewed JSON entries, functional comments, protein features and
    exact native cross-references; reused original GABA source hashes.
  summary: Gad1, Uga1 and Uga2 identities are source annotations, not proof that historical
    preparations match complete reference sequences. PLP and cellular locations retain
    their source evidence tier.
  accessed_at: '2026-12-10T15:42:22Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:28656550; PMID:19411412; PMID:17355287; PMID:25092794; PMID:3888627
  locator: Xiong2017 complete 11-page main article, original Figures2-5 and supplementary
    DOC text; Bach2009 complete main text and original Figures3/4; exact previously
    inspected GABA sources reused by verified hash.
  summary: NX1 Gad1 heterologous extract/purified assays, distinct Uga1/Uga2 preparations
    and V5 gad1/uga2 genetics support scoped pathway activities. Xiong kinetic units
    and yield reports conflict; PLP or pyridoxal medium supplementation is not binding
    evidence.
  accessed_at: '2026-12-10T15:42:22Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: Xiong2017; Bach2009; exact reused GABA primary sources
  locator: Methods, genetic backgrounds, measured products and figure/table context.
  summary: No reference-strain substitution, obligatory multienzyme assembly, direct
    transfer channel, universal flux fraction or unseen supplement-figure claim. Gad1
    deletion did not eliminate baseline succinate; exogenous GABA conversion was condition-dependent.
  accessed_at: '2026-12-10T15:42:22Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/glutamate-degradation-i.yaml; pages/records/WikiPathways_WP556.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-10T15:42:22Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 33 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/glutamate-wp-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-10T15:42:22Z'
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
  summary: Gad1, Uga1 and Uga2 identities are source annotations, not proof that historical
    preparations match complete reference sequences. PLP and cellular locations retain
    their source evidence tier.
  evidence_ids:
  - identity
  - primary
  dimensions:
  - name: taxon_condition
    value: S. cerevisiae reference entries; NX1 fruit isolate for Gad1, NRRL Y-12632
      Uga1 and W303-derived Uga2; V5 wine-fermentation genetics are separate conditions.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All 17 original diagram assertions and two proton glyphs retained;14 molecular
      coefficients and three reaction memberships checked. Chemical flux is selected
      explicitly, without changing the diagram-defined pathway identity.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All original GPML relationships remain represented and all three biochemical
      activities have scoped support. Exact previously inspected GABA facts are reused
      without transferring unrelated experimental strains or treating medium additions
      as bound cofactors.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, measured biochemical activities, genetic contributions
      and unresolved interpretations are distinguished.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - WikiPathways:WP556
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: All 17 original diagram assertions and two proton glyphs retained;14 molecular
    coefficients and three reaction memberships checked. Chemical flux is selected
    explicitly, without changing the diagram-defined pathway identity.
  evidence_ids:
  - native
  dimensions:
  - name: taxon_condition
    value: S. cerevisiae reference entries; NX1 fruit isolate for Gad1, NRRL Y-12632
      Uga1 and W303-derived Uga2; V5 wine-fermentation genetics are separate conditions.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All 17 original diagram assertions and two proton glyphs retained;14 molecular
      coefficients and three reaction memberships checked. Chemical flux is selected
      explicitly, without changing the diagram-defined pathway identity.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All original GPML relationships remain represented and all three biochemical
      activities have scoped support. Exact previously inspected GABA facts are reused
      without transferring unrelated experimental strains or treating medium additions
      as bound cofactors.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, measured biochemical activities, genetic contributions
      and unresolved interpretations are distinguished.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - WikiPathways:WP556
- assessment_id: causality
  area: evidence
  topic: Catalytic and cofactor support
  outcome: supported
  summary: NX1 Gad1 heterologous extract/purified assays, distinct Uga1/Uga2 preparations
    and V5 gad1/uga2 genetics support scoped pathway activities. Xiong kinetic units
    and yield reports conflict; PLP or pyridoxal medium supplementation is not binding
    evidence.
  evidence_ids:
  - primary
  - identity
  dimensions:
  - name: taxon_condition
    value: S. cerevisiae reference entries; NX1 fruit isolate for Gad1, NRRL Y-12632
      Uga1 and W303-derived Uga2; V5 wine-fermentation genetics are separate conditions.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All 17 original diagram assertions and two proton glyphs retained;14 molecular
      coefficients and three reaction memberships checked. Chemical flux is selected
      explicitly, without changing the diagram-defined pathway identity.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All original GPML relationships remain represented and all three biochemical
      activities have scoped support. Exact previously inspected GABA facts are reused
      without transferring unrelated experimental strains or treating medium additions
      as bound cofactors.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, measured biochemical activities, genetic contributions
      and unresolved interpretations are distinguished.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - WikiPathways:WP556
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All original GPML relationships remain represented and all three biochemical
    activities have scoped support. Exact previously inspected GABA facts are reused
    without transferring unrelated experimental strains or treating medium additions
    as bound cofactors.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: S. cerevisiae reference entries; NX1 fruit isolate for Gad1, NRRL Y-12632
      Uga1 and W303-derived Uga2; V5 wine-fermentation genetics are separate conditions.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All 17 original diagram assertions and two proton glyphs retained;14 molecular
      coefficients and three reaction memberships checked. Chemical flux is selected
      explicitly, without changing the diagram-defined pathway identity.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All original GPML relationships remain represented and all three biochemical
      activities have scoped support. Exact previously inspected GABA facts are reused
      without transferring unrelated experimental strains or treating medium additions
      as bound cofactors.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, measured biochemical activities, genetic contributions
      and unresolved interpretations are distinguished.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - WikiPathways:WP556
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: No reference-strain substitution, obligatory multienzyme assembly, direct
    transfer channel, universal flux fraction or unseen supplement-figure claim. Gad1
    deletion did not eliminate baseline succinate; exogenous GABA conversion was condition-dependent.
  evidence_ids:
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: S. cerevisiae reference entries; NX1 fruit isolate for Gad1, NRRL Y-12632
      Uga1 and W303-derived Uga2; V5 wine-fermentation genetics are separate conditions.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All 17 original diagram assertions and two proton glyphs retained;14 molecular
      coefficients and three reaction memberships checked. Chemical flux is selected
      explicitly, without changing the diagram-defined pathway identity.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All original GPML relationships remain represented and all three biochemical
      activities have scoped support. Exact previously inspected GABA facts are reused
      without transferring unrelated experimental strains or treating medium additions
      as bound cofactors.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, measured biochemical activities, genetic contributions
      and unresolved interpretations are distinguished.
    definition: Scope checked against the exact listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - WikiPathways:WP556
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - WikiPathways:WP556
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Xiong supplementary text was read but its embedded figure pixels were not inspected.
- NX1 complete issuing Gad1 sequence and experiment-specific tag state remain unresolved.
- Xiong kcat/Km printed units and medium/yield descriptions conflict and are not normalized
  into constants.
- V5 fermentative genetics do not imply all succinate is made through the GABA shunt.
- Exact contemporary reference sequences, physiological assemblies and direct channeling
  remain unresolved.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- All five selected microbial records were held unchanged during the required full
  suite. Four authority terms were added from independent ChEBI/Rhea snapshots and
  exact native UniProt queries; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
