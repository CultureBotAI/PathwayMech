# E. coli tryptophan synthesis: component scope, native assemblies and preparation-specific causal evidence

- Review: 20261210T202033Z-tryptophan-ecoli-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T19:49:06Z
- Finished UTC: 2026-12-10T20:20:33Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Seven reactions are represented in 81 evidence-bearing edges, including the overall tryptophan-synthase reaction and its alpha/beta components. Balanced material roles, source assemblies and compartment assignments are explicit. Primary reconstitution, catalysis, inhibition and cofactor observations distinguish isolated proteins, crude extracts and assembled preparations; TrpC intermediate release retains its in vitro scope.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7a701c50ab2d1bf33cfa2df0126d548292797271.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:TRPSYN-PWY | data/pathways/l-tryptophan-biosynthesis.yaml | maintained | L-tryptophan biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:TRPSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:TRPSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:TRPSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:TRPSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:TRPSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:TRPSYN-PWY | ========== 8252 passed, 3 skipped, 12 warnings in 1868.93s (0:31:08) =========== |
| just lint | passed | True | MetaCyc:TRPSYN-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:TRPSYN-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:TRPSYN-PWY | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch13/kgx | passed | True | MetaCyc:TRPSYN-PWY | All 81 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:TRPSYN-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:TRPSYN-PWY.

Reference annotations distinguish overall-complex participation from individual partial reactions. TrpE magnesium is by similarity. Native assembly copy numbers do not establish the exact historical preparation composition or complete sequence identity. Source regulatory annotation is scoped to the complex, not isolated TrpD binding.

### Complete material chemistry

graph: supported. Targets: MetaCyc:TRPSYN-PWY.

All seven equations balance. RHEA:14082+26435 cancel exactly to 10533 through indole. Exact canonical HTML titles establish the two unnamed heteromer identities and the beta dimer identity; combined-page gene synonyms are not promoted to complex synonyms.

### Catalytic and regulatory evidence

evidence: supported. Targets: MetaCyc:TRPSYN-PWY.

Reconstituted glutamine-dependent anthranilate formation, isolated TrpD transferase, TrpC paired activities and tryptophan-synthase reconstitution support five qualified catalytic edges. Two inhibition observations and PLP dependence preserve preparation context. TrpC kinetic lag and chemical detection support free CdRP under the reported assay conditions.

### Bidirectional source coverage

completeness: supported. Targets: MetaCyc:TRPSYN-PWY.

All six issued pathway reactions plus overall RHEA:10533, 29 material roles, five handoffs, seven memberships, two chemical-component memberships, three complexes, five assembly links and five native cytosol locations are represented. Overall EC 4.2.1.20 and alpha/beta annotations no longer imply each protein catalyzes both isolated steps. Glutamine dependence, source beta dimer capacity and regulatory context remain explicit; no universal intermediate channeling or isolated beta-monomer sufficiency is inferred.

### Unresolved experimental scope

evidence: unknown. Targets: MetaCyc:TRPSYN-PWY.

TrpE inhibition used ammonium; isolated TrpD transferase was not inhibited under the cited conditions. TrpC substrates were unpurified chemical mixtures and in vivo behavior remains unresolved. Crawford 1958 does not establish alpha2beta2 stoichiometry or an atomic channel; full standard assay concentrations refer to earlier work. 1966/1987 titles are not causal evidence.

### Native and generated agreement

representation: supported. Targets: MetaCyc:TRPSYN-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:TRPSYN-PWY and 23 exact XML frames; three canonical complex HTML pages; Rhea 142; ChEBI 255; Native order/material roles; original complex composition and activity links; seven-family closure; independent ionic formulas and charge. | supports | All seven equations balance. RHEA:14082+26435 cancel exactly to 10533 through indole. Exact canonical HTML titles establish the two unnamed heteromer identities and the beta dimer identity; combined-page gene synonyms are not promoted to complex synonyms. |
| identity | UniProtKB:P00895, P00904, P00909, P0A877, P0A879 and reciprocal native BioCyc frames; Reviewed activity/cofactor evidence codes, native component coefficients, locations and five mapping locators. | supports | Reference annotations distinguish overall-complex participation from individual partial reactions. TrpE magnesium is by similarity. Native assembly copy numbers do not establish the exact historical preparation composition or complete sequence identity. Source regulatory annotation is scoped to the complex, not isolated TrpD binding. |
| primary | PMID:4886289; PMID:4886290; PMID:4924490; PMID:16590328; All 37 original pages, including methods, all figures/tables and exact source-location replay. | supports | Reconstituted glutamine-dependent anthranilate formation, isolated TrpD transferase, TrpC paired activities and tryptophan-synthase reconstitution support five qualified catalytic edges. Two inhibition observations and PLP dependence preserve preparation context. TrpC kinetic lag and chemical detection support free CdRP under the reported assay conditions. |
| boundaries | Four inspected primary papers and native activity scope; unavailable 1966/1987 methods; Nitrogen donor, crude versus purified preparations, chemical substrate mixtures, referenced methods and historical hypotheses. | supports | TrpE inhibition used ammonium; isolated TrpD transferase was not inhibited under the cited conditions. TrpC substrates were unpurified chemical mixtures and in vivo behavior remains unresolved. Crawford 1958 does not establish alpha2beta2 stoichiometry or an atomic channel; full standard assay concentrations refer to earlier work. 1966/1987 titles are not causal evidence. |
| projection | data/pathways/l-tryptophan-biosynthesis.yaml; pages/records/MetaCyc_TRPSYN-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 81 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/tryptophan-ecoli-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Historical preparations lack verified complete sequence correspondence to modern reference accessions; source copy numbers are not inferred from the reconstitution experiments.
- Glutamine-dependent anthranilate synthesis requires complementary components; isolated TrpE inhibition was measured with ammonium. Isolated TrpD transferase was not inhibited in the cited experiment.
- TrpC substrate mixtures were chemically generated and unpurified; complete purification refers to an earlier paper. Free-CdRP inference is restricted to reported in vitro conditions.
- Crawford1958 does not prove isolated beta-monomer sufficiency, modern alpha2beta2 stoichiometry or an atomic substrate channel. Full standard assay concentrations refer to earlier work.
- UniProt TrpE magnesium is by similarity; source annotations and primary cofactor dependence do not establish fixed occupancy or bound ionic form.
- 1966 and1987 primary full methods remain inaccessible in this acquisition; their bibliographic titles are not causal evidence. Later PR-transferase inhibition mechanisms are not generalized from the1969 experiment.
- All selected evidence is retained with truthful provenance; only successful publication receipts establish sharing.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected microbial records were held unchanged during the required full suite. Six MetaCyc complex identities were added from independently inspected native XML names or canonical HTML titles; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T202033Z-tryptophan-ecoli-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'E. coli tryptophan synthesis: component scope, native assemblies and preparation-specific
  causal evidence'
started_at: '2026-12-10T19:49:06Z'
finished_at: '2026-12-10T20:20:33Z'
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
summary: Seven reactions are represented in 81 evidence-bearing edges, including the
  overall tryptophan-synthase reaction and its alpha/beta components. Balanced material
  roles, source assemblies and compartment assignments are explicit. Primary reconstitution,
  catalysis, inhibition and cofactor observations distinguish isolated proteins, crude
  extracts and assembled preparations; TrpC intermediate release retains its in vitro
  scope.
source:
  git_revision: 7a701c50ab2d1bf33cfa2df0126d548292797271
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 9f83c5b114091ede47136d190133c0cd5f108fdf31f7344a87a01d986271401c
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: d963ee557fa1f612f89e262a30c3565d5e47859b61f825fe9aa232d3409f8ea8
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 201a0e7dc621f874ddd93600a3b0f3a2229ceb0aebfa4b4e77913e5f31d666a1
    role: context
  - path: data/pathways/l-tryptophan-biosynthesis.yaml
    sha256: 1c69de3d4440b0dddf4416f157a19e4fa753bc5ebc5c26d5e75fb3b601973c6d
    role: target
  - path: research/causal_graphs/2026-12-10/thirteenth-batch-authority-additions.json
    sha256: 2de594119bf58f5a43826570d5d67e59eea933c9d56c9404c7c440afec28a94e
    role: context
  - path: research/causal_graphs/2026-12-10/tryptophan-ecoli-sources.json
    sha256: 38c76410472d7b60240b5ae8e2403053e104eb7dcef9a150e7e3fa34b194fc0f
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:TRPSYN-PWY
  path: data/pathways/l-tryptophan-biosynthesis.yaml
  label: L-tryptophan biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tryptophan-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:TRPSYN-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:TRPSYN-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:TRPSYN-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:TRPSYN-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:TRPSYN-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:TRPSYN-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 1868.93s (0:31:08) ===========
  target_ids:
  - MetaCyc:TRPSYN-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:TRPSYN-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:TRPSYN-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - MetaCyc:TRPSYN-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch13/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch13/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 81 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:TRPSYN-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:TRPSYN-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:TRPSYN-PWY and 23 exact XML frames; three canonical complex HTML
    pages; Rhea 142; ChEBI 255
  locator: Native order/material roles; original complex composition and activity
    links; seven-family closure; independent ionic formulas and charge.
  summary: All seven equations balance. RHEA:14082+26435 cancel exactly to 10533 through
    indole. Exact canonical HTML titles establish the two unnamed heteromer identities
    and the beta dimer identity; combined-page gene synonyms are not promoted to complex
    synonyms.
  accessed_at: '2026-12-10T20:20:33Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P00895, P00904, P00909, P0A877, P0A879 and reciprocal native
    BioCyc frames
  locator: Reviewed activity/cofactor evidence codes, native component coefficients,
    locations and five mapping locators.
  summary: Reference annotations distinguish overall-complex participation from individual
    partial reactions. TrpE magnesium is by similarity. Native assembly copy numbers
    do not establish the exact historical preparation composition or complete sequence
    identity. Source regulatory annotation is scoped to the complex, not isolated
    TrpD binding.
  accessed_at: '2026-12-10T20:20:33Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:4886289; PMID:4886290; PMID:4924490; PMID:16590328
  locator: All 37 original pages, including methods, all figures/tables and exact
    source-location replay.
  summary: Reconstituted glutamine-dependent anthranilate formation, isolated TrpD
    transferase, TrpC paired activities and tryptophan-synthase reconstitution support
    five qualified catalytic edges. Two inhibition observations and PLP dependence
    preserve preparation context. TrpC kinetic lag and chemical detection support
    free CdRP under the reported assay conditions.
  accessed_at: '2026-12-10T20:20:33Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: Four inspected primary papers and native activity scope; unavailable
    1966/1987 methods
  locator: Nitrogen donor, crude versus purified preparations, chemical substrate
    mixtures, referenced methods and historical hypotheses.
  summary: TrpE inhibition used ammonium; isolated TrpD transferase was not inhibited
    under the cited conditions. TrpC substrates were unpurified chemical mixtures
    and in vivo behavior remains unresolved. Crawford 1958 does not establish alpha2beta2
    stoichiometry or an atomic channel; full standard assay concentrations refer to
    earlier work. 1966/1987 titles are not causal evidence.
  accessed_at: '2026-12-10T20:20:33Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/l-tryptophan-biosynthesis.yaml; pages/records/MetaCyc_TRPSYN-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-10T20:20:33Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 81 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/tryptophan-ecoli-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-10T20:20:33Z'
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
  summary: Reference annotations distinguish overall-complex participation from individual
    partial reactions. TrpE magnesium is by similarity. Native assembly copy numbers
    do not establish the exact historical preparation composition or complete sequence
    identity. Source regulatory annotation is scoped to the complex, not isolated
    TrpD binding.
  evidence_ids:
  - identity
  - primary
  dimensions:
  - name: taxon_condition
    value: K-12 reference proteins are distinct from trpD9778/trpE5972 component preparations,
      A2/F-prime-A2 TrpC and anthranilate preparations, and T-3/T-8 tryptophan-synthase
      components. Crude Table 1 mixtures are distinct from purified preparations and
      feedback-resistant variants. Salmonella structures and Neurospora controls do
      not establish E. coli reference sequence or atomic mechanism.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All seven equations balance. RHEA:14082+26435 cancel exactly to 10533 through
      indole. Exact canonical HTML titles establish the two unnamed heteromer identities
      and the beta dimer identity; combined-page gene synonyms are not promoted to
      complex synonyms.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All six issued pathway reactions plus overall RHEA:10533, 29 material roles,
      five handoffs, seven memberships, two chemical-component memberships, three
      complexes, five assembly links and five native cytosol locations are represented.
      Overall EC 4.2.1.20 and alpha/beta annotations no longer imply each protein
      catalyzes both isolated steps. Glutamine dependence, source beta dimer capacity
      and regulatory context remain explicit; no universal intermediate channeling
      or isolated beta-monomer sufficiency is inferred.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, reviewed annotations, preparation-specific experiments
      and unresolved interpretations are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:TRPSYN-PWY
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: All seven equations balance. RHEA:14082+26435 cancel exactly to 10533 through
    indole. Exact canonical HTML titles establish the two unnamed heteromer identities
    and the beta dimer identity; combined-page gene synonyms are not promoted to complex
    synonyms.
  evidence_ids:
  - native
  dimensions:
  - name: taxon_condition
    value: K-12 reference proteins are distinct from trpD9778/trpE5972 component preparations,
      A2/F-prime-A2 TrpC and anthranilate preparations, and T-3/T-8 tryptophan-synthase
      components. Crude Table 1 mixtures are distinct from purified preparations and
      feedback-resistant variants. Salmonella structures and Neurospora controls do
      not establish E. coli reference sequence or atomic mechanism.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All seven equations balance. RHEA:14082+26435 cancel exactly to 10533 through
      indole. Exact canonical HTML titles establish the two unnamed heteromer identities
      and the beta dimer identity; combined-page gene synonyms are not promoted to
      complex synonyms.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All six issued pathway reactions plus overall RHEA:10533, 29 material roles,
      five handoffs, seven memberships, two chemical-component memberships, three
      complexes, five assembly links and five native cytosol locations are represented.
      Overall EC 4.2.1.20 and alpha/beta annotations no longer imply each protein
      catalyzes both isolated steps. Glutamine dependence, source beta dimer capacity
      and regulatory context remain explicit; no universal intermediate channeling
      or isolated beta-monomer sufficiency is inferred.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, reviewed annotations, preparation-specific experiments
      and unresolved interpretations are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:TRPSYN-PWY
- assessment_id: causality
  area: evidence
  topic: Catalytic and regulatory evidence
  outcome: supported
  summary: Reconstituted glutamine-dependent anthranilate formation, isolated TrpD
    transferase, TrpC paired activities and tryptophan-synthase reconstitution support
    five qualified catalytic edges. Two inhibition observations and PLP dependence
    preserve preparation context. TrpC kinetic lag and chemical detection support
    free CdRP under the reported assay conditions.
  evidence_ids:
  - primary
  - identity
  dimensions:
  - name: taxon_condition
    value: K-12 reference proteins are distinct from trpD9778/trpE5972 component preparations,
      A2/F-prime-A2 TrpC and anthranilate preparations, and T-3/T-8 tryptophan-synthase
      components. Crude Table 1 mixtures are distinct from purified preparations and
      feedback-resistant variants. Salmonella structures and Neurospora controls do
      not establish E. coli reference sequence or atomic mechanism.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All seven equations balance. RHEA:14082+26435 cancel exactly to 10533 through
      indole. Exact canonical HTML titles establish the two unnamed heteromer identities
      and the beta dimer identity; combined-page gene synonyms are not promoted to
      complex synonyms.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All six issued pathway reactions plus overall RHEA:10533, 29 material roles,
      five handoffs, seven memberships, two chemical-component memberships, three
      complexes, five assembly links and five native cytosol locations are represented.
      Overall EC 4.2.1.20 and alpha/beta annotations no longer imply each protein
      catalyzes both isolated steps. Glutamine dependence, source beta dimer capacity
      and regulatory context remain explicit; no universal intermediate channeling
      or isolated beta-monomer sufficiency is inferred.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, reviewed annotations, preparation-specific experiments
      and unresolved interpretations are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:TRPSYN-PWY
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All six issued pathway reactions plus overall RHEA:10533, 29 material roles,
    five handoffs, seven memberships, two chemical-component memberships, three complexes,
    five assembly links and five native cytosol locations are represented. Overall
    EC 4.2.1.20 and alpha/beta annotations no longer imply each protein catalyzes
    both isolated steps. Glutamine dependence, source beta dimer capacity and regulatory
    context remain explicit; no universal intermediate channeling or isolated beta-monomer
    sufficiency is inferred.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: K-12 reference proteins are distinct from trpD9778/trpE5972 component preparations,
      A2/F-prime-A2 TrpC and anthranilate preparations, and T-3/T-8 tryptophan-synthase
      components. Crude Table 1 mixtures are distinct from purified preparations and
      feedback-resistant variants. Salmonella structures and Neurospora controls do
      not establish E. coli reference sequence or atomic mechanism.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All seven equations balance. RHEA:14082+26435 cancel exactly to 10533 through
      indole. Exact canonical HTML titles establish the two unnamed heteromer identities
      and the beta dimer identity; combined-page gene synonyms are not promoted to
      complex synonyms.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All six issued pathway reactions plus overall RHEA:10533, 29 material roles,
      five handoffs, seven memberships, two chemical-component memberships, three
      complexes, five assembly links and five native cytosol locations are represented.
      Overall EC 4.2.1.20 and alpha/beta annotations no longer imply each protein
      catalyzes both isolated steps. Glutamine dependence, source beta dimer capacity
      and regulatory context remain explicit; no universal intermediate channeling
      or isolated beta-monomer sufficiency is inferred.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, reviewed annotations, preparation-specific experiments
      and unresolved interpretations are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:TRPSYN-PWY
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: TrpE inhibition used ammonium; isolated TrpD transferase was not inhibited
    under the cited conditions. TrpC substrates were unpurified chemical mixtures
    and in vivo behavior remains unresolved. Crawford 1958 does not establish alpha2beta2
    stoichiometry or an atomic channel; full standard assay concentrations refer to
    earlier work. 1966/1987 titles are not causal evidence.
  evidence_ids:
  - boundaries
  - primary
  dimensions:
  - name: taxon_condition
    value: K-12 reference proteins are distinct from trpD9778/trpE5972 component preparations,
      A2/F-prime-A2 TrpC and anthranilate preparations, and T-3/T-8 tryptophan-synthase
      components. Crude Table 1 mixtures are distinct from purified preparations and
      feedback-resistant variants. Salmonella structures and Neurospora controls do
      not establish E. coli reference sequence or atomic mechanism.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All seven equations balance. RHEA:14082+26435 cancel exactly to 10533 through
      indole. Exact canonical HTML titles establish the two unnamed heteromer identities
      and the beta dimer identity; combined-page gene synonyms are not promoted to
      complex synonyms.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All six issued pathway reactions plus overall RHEA:10533, 29 material roles,
      five handoffs, seven memberships, two chemical-component memberships, three
      complexes, five assembly links and five native cytosol locations are represented.
      Overall EC 4.2.1.20 and alpha/beta annotations no longer imply each protein
      catalyzes both isolated steps. Glutamine dependence, source beta dimer capacity
      and regulatory context remain explicit; no universal intermediate channeling
      or isolated beta-monomer sufficiency is inferred.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native assertions, reviewed annotations, preparation-specific experiments
      and unresolved interpretations are distinguished.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:TRPSYN-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:TRPSYN-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Historical preparations lack verified complete sequence correspondence to modern
  reference accessions; source copy numbers are not inferred from the reconstitution
  experiments.
- Glutamine-dependent anthranilate synthesis requires complementary components; isolated
  TrpE inhibition was measured with ammonium. Isolated TrpD transferase was not inhibited
  in the cited experiment.
- TrpC substrate mixtures were chemically generated and unpurified; complete purification
  refers to an earlier paper. Free-CdRP inference is restricted to reported in vitro
  conditions.
- Crawford1958 does not prove isolated beta-monomer sufficiency, modern alpha2beta2
  stoichiometry or an atomic substrate channel. Full standard assay concentrations
  refer to earlier work.
- UniProt TrpE magnesium is by similarity; source annotations and primary cofactor
  dependence do not establish fixed occupancy or bound ionic form.
- 1966 and1987 primary full methods remain inaccessible in this acquisition; their
  bibliographic titles are not causal evidence. Later PR-transferase inhibition mechanisms
  are not generalized from the1969 experiment.
- All selected evidence is retained with truthful provenance; only successful publication
  receipts establish sharing.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected microbial records were held unchanged during the required full suite.
  Six MetaCyc complex identities were added from independently inspected native XML
  names or canonical HTML titles; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
