# Scientific self-review of protocatechuate degradation III (para-cleavage pathway)

- Review: 20261213T054323Z-protocatechuate-para-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-13T04:55:40Z
- Finished UTC: 2026-12-13T05:43:23Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

47 evidence-scoped edges preserve balanced pathway chemistry and distinguish exact source identities, preparations and measured effects from unresolved properties.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 188bc7adb94436ce7ed2e7171fe301f7a90114a8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-6336 | data/pathways/protocatechuate-para-cleavage.yaml | maintained | protocatechuate degradation III (para-cleavage pathway) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY-6336 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-6336 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-6336 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-6336 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY-6336 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY-6336 | ========== 8251 passed, 3 skipped, 12 warnings in 2552.47s (0:42:32) =========== |
| just lint | passed | True | MetaCyc:PWY-6336 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY-6336 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY-6336 | Original target mappings and all other parsed export rows remain unchanged. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch84/kgx | passed | True | MetaCyc:PWY-6336 | All 47 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY-6336 | No whitespace errors. |

## Scientific And Domain Assessments

### Source identity and preparation scope

identity: supported. Targets: MetaCyc:PWY-6336.

The existing pathway participants remain; exact NCBIProtein BAH79098.1 adds JJ-1b PraR. Its258-residue sequence agrees with the submitted praR CDS and C4TP00, but the automated UniProt glycerol-regulator function is not adopted. Historical native PraA assembly is not assumed identical to the recombinant sequence. Five individual crude-extract assignments are enables.

### Directed chemistry and shared-intermediate connections

graph: supported. Targets: MetaCyc:PWY-6336.

Five activities retain 20 explicit material roles and four checked internal shared-intermediate connections. The separate terminal downstream pathway connection remains outside the five-step boundary. All equations balance and preserve the exact native Z-enol intermediate; the initial semialdehyde geometry is a database model, not an experimental assignment.

### Assays, regulation and cofactor scope

evidence: supported. Targets: MetaCyc:PWY-6336.

The complete Kasai2009 scientific main text, displayed tables and all8 main figure images were read. Sequential crude-extract activity supports the five gene-product links. The PraR promoter-only versus praR-plus-promoter reporter supports regulation in DH5alpha; native JJ-1b RT-PCR supplies separate operon context. No direct regulator-DNA or ligand binding is asserted.

### Source and graph coverage

completeness: supported. Targets: MetaCyc:PWY-6336.

All 46 baseline edges remain traceable with original endpoint identity and evidence retained; the draft has 47 edges. One new regulator-to-pathway edge carries exact source identity and reporter conditions. Original mappings, reactions and taxa remain unchanged. Baseline and successor fields, native scientific sources and exact chemical identity mappings were read; absence of a new experimental measurement is not converted into a biological claim.

### Unmeasured properties and unavailable sources

evidence: unknown. Targets: MetaCyc:PWY-6336.

The initial product E/Z geometry was not directly measured, and the native pathway narrative differs from the compound label. Historical native dioxygenase assembly, recombinant sequence and crude extracts remain separate. Reporter regulation is not direct binding. Exact historical bytes remain missing for9 reference entries, and primer supplements remain unavailable; current sources and historical references retain separate provenance.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-6336.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:PWY-6336; directed Rhea family closure; ChEBI selected authority; formal-chemistry-check.json; material-role-direction-replay.json; chemical-identity-check.json; exact source versions and hashes | supports | Five activities retain 20 explicit material roles and four checked internal shared-intermediate connections. The separate terminal downstream pathway connection remains outside the five-step boundary. All equations balance and preserve the exact native Z-enol intermediate; the initial semialdehyde geometry is a database model, not an experimental assignment. |
| identity | MetaCyc native proteins and issuing identities; NCBIProtein:BAH79098.1; AB505864.1; native-scientific-reading-receipt.json; pra-protein-identity-reading.json where applicable; preserved construct qualifiers | supports | The existing pathway participants remain; exact NCBIProtein BAH79098.1 adds JJ-1b PraR. Its258-residue sequence agrees with the submitted praR CDS and C4TP00, but the automated UniProt glycerol-regulator function is not adopted. Historical native PraA assembly is not assumed identical to the recombinant sequence. Five individual crude-extract assignments are enables. |
| primary | PMID:19717587; PMID:8392511; Complete scientific main-text and image receipts; indexed-only source scopes explicitly separate | supports | The complete Kasai2009 scientific main text, displayed tables and all8 main figure images were read. Sequential crude-extract activity supports the five gene-product links. The PraR promoter-only versus praR-plus-promoter reporter supports regulation in DH5alpha; native JJ-1b RT-PCR supplies separate operon context. No direct regulator-DNA or ligand binding is asserted. |
| boundaries | MetaCyc:PWY-6336; historical-source-gaps.json; different-snapshot native-source-index.json; primary reading limitations and explicit record qualifiers | supports | The initial product E/Z geometry was not directly measured, and the native pathway narrative differs from the compound label. Historical native dioxygenase assembly, recombinant sequence and crude extracts remain separate. Reporter regulation is not direct binding. Exact historical bytes remain missing for9 reference entries, and primer supplements remain unavailable; current sources and historical references retain separate provenance. |
| projection | data/pathways/protocatechuate-para-cleavage.yaml; pages/records/MetaCyc_PWY-6336.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 47 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/protocatechuate-para-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The initial product E/Z geometry was not directly measured, and the native pathway narrative differs from the compound label. Historical native dioxygenase assembly, recombinant sequence and crude extracts remain separate. Reporter regulation is not direct binding. Exact historical bytes remain missing for9 reference entries, and primer supplements remain unavailable; current sources and historical references retain separate provenance.
- Agent self-review only; source-defined pathway coverage is not experimental reconstruction or validation of flux in every listed organism.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Their 174 edges include 47 material roles across 13 balanced activities and 11 checked existing material connections. Five primary scientific main texts and all 40 main figure/equation images were inspected. One exact PraR identity supports a reporter-scoped regulatory edge; seven catalytic predicates are narrowed. Historical versus modern reaction identities, transient intermediate geometry, organism scope, preparation details and physiological-metal uncertainty remain distinct.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T054323Z-protocatechuate-para-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of protocatechuate degradation III (para-cleavage pathway)
started_at: '2026-12-13T04:55:40Z'
finished_at: '2026-12-13T05:43:23Z'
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
summary: 47 evidence-scoped edges preserve balanced pathway chemistry and distinguish
  exact source identities, preparations and measured effects from unresolved properties.
source:
  git_revision: 188bc7adb94436ce7ed2e7171fe301f7a90114a8
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 2680908ef1c61dd4b335982065e22cd87ebd5d2c8e7b130691fd294c93a401e4
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: aeb1b1afa69d64ffcbcf10f0ac953d09f1f9501261ccd5ad7cc464d7af5c71a5
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 29961821ea8167402b8272535d33d05c850d42b84d17477074da459a29175532
    role: context
  - path: data/pathways/protocatechuate-para-cleavage.yaml
    sha256: 5c1d78a323aee9c9c1178844287f5c54428409a524da574564bc265fdee520d1
    role: target
  - path: research/causal_graphs/2026-12-10/eighty-fourth-batch-authority-additions.json
    sha256: e98933af14d509eff01daf09e63201f961bf95625b537f031c8d869802fbc9b4
    role: context
  - path: research/causal_graphs/2026-12-10/protocatechuate-para-sources.json
    sha256: ef88e8805eb04cf08874b91c71912eaa19e0644be56b5e96e0fa07b769dda6fb
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY-6336
  path: data/pathways/protocatechuate-para-cleavage.yaml
  label: protocatechuate degradation III (para-cleavage pathway)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/protocatechuate-para-cleavage.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-6336
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6336
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6336
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6336
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6336
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6336
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2552.47s (0:42:32) ===========
  target_ids:
  - MetaCyc:PWY-6336
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY-6336
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY-6336
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Original target mappings and all other parsed export rows remain unchanged.
  target_ids:
  - MetaCyc:PWY-6336
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch84/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch84/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 47 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY-6336
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-6336
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:PWY-6336; directed Rhea family closure; ChEBI selected authority
  locator: formal-chemistry-check.json; material-role-direction-replay.json; chemical-identity-check.json;
    exact source versions and hashes
  summary: Five activities retain 20 explicit material roles and four checked internal
    shared-intermediate connections. The separate terminal downstream pathway connection
    remains outside the five-step boundary. All equations balance and preserve the
    exact native Z-enol intermediate; the initial semialdehyde geometry is a database
    model, not an experimental assignment.
  accessed_at: '2026-12-13T05:43:23Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc native proteins and issuing identities; NCBIProtein:BAH79098.1;
    AB505864.1
  locator: native-scientific-reading-receipt.json; pra-protein-identity-reading.json
    where applicable; preserved construct qualifiers
  summary: The existing pathway participants remain; exact NCBIProtein BAH79098.1
    adds JJ-1b PraR. Its258-residue sequence agrees with the submitted praR CDS and
    C4TP00, but the automated UniProt glycerol-regulator function is not adopted.
    Historical native PraA assembly is not assumed identical to the recombinant sequence.
    Five individual crude-extract assignments are enables.
  accessed_at: '2026-12-13T05:43:23Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:19717587; PMID:8392511
  locator: Complete scientific main-text and image receipts; indexed-only source scopes
    explicitly separate
  summary: The complete Kasai2009 scientific main text, displayed tables and all8
    main figure images were read. Sequential crude-extract activity supports the five
    gene-product links. The PraR promoter-only versus praR-plus-promoter reporter
    supports regulation in DH5alpha; native JJ-1b RT-PCR supplies separate operon
    context. No direct regulator-DNA or ligand binding is asserted.
  accessed_at: '2026-12-13T05:43:23Z'
  support: supports
- evidence_id: boundaries
  kind: database
  reference: MetaCyc:PWY-6336
  locator: historical-source-gaps.json; different-snapshot native-source-index.json;
    primary reading limitations and explicit record qualifiers
  summary: The initial product E/Z geometry was not directly measured, and the native
    pathway narrative differs from the compound label. Historical native dioxygenase
    assembly, recombinant sequence and crude extracts remain separate. Reporter regulation
    is not direct binding. Exact historical bytes remain missing for9 reference entries,
    and primer supplements remain unavailable; current sources and historical references
    retain separate provenance.
  accessed_at: '2026-12-13T05:43:23Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/protocatechuate-para-cleavage.yaml; pages/records/MetaCyc_PWY-6336.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-13T05:43:23Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 47 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/protocatechuate-para-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-13T05:43:23Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Source identity and preparation scope
  outcome: supported
  summary: The existing pathway participants remain; exact NCBIProtein BAH79098.1
    adds JJ-1b PraR. Its258-residue sequence agrees with the submitted praR CDS and
    C4TP00, but the automated UniProt glycerol-regulator function is not adopted.
    Historical native PraA assembly is not assumed identical to the recombinant sequence.
    Five individual crude-extract assignments are enables.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:PWY-6336
- assessment_id: material
  area: graph
  topic: Directed chemistry and shared-intermediate connections
  outcome: supported
  summary: Five activities retain 20 explicit material roles and four checked internal
    shared-intermediate connections. The separate terminal downstream pathway connection
    remains outside the five-step boundary. All equations balance and preserve the
    exact native Z-enol intermediate; the initial semialdehyde geometry is a database
    model, not an experimental assignment.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:PWY-6336
- assessment_id: causality
  area: evidence
  topic: Assays, regulation and cofactor scope
  outcome: supported
  summary: The complete Kasai2009 scientific main text, displayed tables and all8
    main figure images were read. Sequential crude-extract activity supports the five
    gene-product links. The PraR promoter-only versus praR-plus-promoter reporter
    supports regulation in DH5alpha; native JJ-1b RT-PCR supplies separate operon
    context. No direct regulator-DNA or ligand binding is asserted.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:PWY-6336
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All 46 baseline edges remain traceable with original endpoint identity
    and evidence retained; the draft has 47 edges. One new regulator-to-pathway edge
    carries exact source identity and reporter conditions. Original mappings, reactions
    and taxa remain unchanged. Baseline and successor fields, native scientific sources
    and exact chemical identity mappings were read; absence of a new experimental
    measurement is not converted into a biological claim.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: The existing pathway participants remain; exact NCBIProtein BAH79098.1
      adds JJ-1b PraR. Its258-residue sequence agrees with the submitted praR CDS
      and C4TP00, but the automated UniProt glycerol-regulator function is not adopted.
      Historical native PraA assembly is not assumed identical to the recombinant
      sequence. Five individual crude-extract assignments are enables.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Five activities retain 20 explicit material roles and four checked internal
      shared-intermediate connections. The separate terminal downstream pathway connection
      remains outside the five-step boundary. All equations balance and preserve the
      exact native Z-enol intermediate; the initial semialdehyde geometry is a database
      model, not an experimental assignment.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 46 baseline edges remain traceable with original endpoint identity
      and evidence retained; the draft has 47 edges. One new regulator-to-pathway
      edge carries exact source identity and reporter conditions. Original mappings,
      reactions and taxa remain unchanged. Baseline and successor fields, native scientific
      sources and exact chemical identity mappings were read; absence of a new experimental
      measurement is not converted into a biological claim.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Original database assertions, experimental observations, author interpretations
      and abstract-only context retain distinct levels of evidence.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PWY-6336
- assessment_id: limits
  area: evidence
  topic: Unmeasured properties and unavailable sources
  outcome: unknown
  summary: The initial product E/Z geometry was not directly measured, and the native
    pathway narrative differs from the compound label. Historical native dioxygenase
    assembly, recombinant sequence and crude extracts remain separate. Reporter regulation
    is not direct binding. Exact historical bytes remain missing for9 reference entries,
    and primer supplements remain unavailable; current sources and historical references
    retain separate provenance.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:PWY-6336
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY-6336
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The initial product E/Z geometry was not directly measured, and the native pathway
  narrative differs from the compound label. Historical native dioxygenase assembly,
  recombinant sequence and crude extracts remain separate. Reporter regulation is
  not direct binding. Exact historical bytes remain missing for9 reference entries,
  and primer supplements remain unavailable; current sources and historical references
  retain separate provenance.
- Agent self-review only; source-defined pathway coverage is not experimental reconstruction
  or validation of flux in every listed organism.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Their 174 edges include
  47 material roles across 13 balanced activities and 11 checked existing material
  connections. Five primary scientific main texts and all 40 main figure/equation
  images were inspected. One exact PraR identity supports a reporter-scoped regulatory
  edge; seven catalytic predicates are narrowed. Historical versus modern reaction
  identities, transient intermediate geometry, organism scope, preparation details
  and physiological-metal uncertainty remain distinct.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
