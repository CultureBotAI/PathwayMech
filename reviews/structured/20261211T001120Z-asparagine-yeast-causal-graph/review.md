# Scientific self-review of yeast asparagine biosynthesis causal graph

- Review: 20261211T001120Z-asparagine-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T23:31:05Z
- Finished UTC: 2026-12-11T00:11:20Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Four issued activities have 59 evidence-bearing edges with 26 balanced material roles and four exact memberships. Genetic assignment, historical Aat2 catalysis, nitrogen-starvation phenotypes and stationary-phase Asn protein locations retain their distinct experimental scope.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base ce78eb1ddf4f214417ca97756e61d4cbfbc79fe6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_ASPARAGINE-BIOSYNTHESIS-1 | data/pathways/l-asparagine-biosynthesis-i.yaml | maintained | L-asparagine biosynthesis I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_ASPARAGINE-BIOSYNTHESIS-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_ASPARAGINE-BIOSYNTHESIS-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_ASPARAGINE-BIOSYNTHESIS-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_ASPARAGINE-BIOSYNTHESIS-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_ASPARAGINE-BIOSYNTHESIS-1 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_ASPARAGINE-BIOSYNTHESIS-1 | ========== 8252 passed, 3 skipped, 12 warnings in 2329.17s (0:38:49) =========== |
| just lint | passed | True | gomodel:YeastPathways_ASPARAGINE-BIOSYNTHESIS-1 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_ASPARAGINE-BIOSYNTHESIS-1 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_ASPARAGINE-BIOSYNTHESIS-1 | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch17/kgx | passed | True | gomodel:YeastPathways_ASPARAGINE-BIOSYNTHESIS-1 | All 59 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_ASPARAGINE-BIOSYNTHESIS-1 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_ASPARAGINE-BIOSYNTHESIS-1.

Four reviewed S288c reference identities map exactly to native SGD participants. Historical asnA/asnB findings resolve the ASN1/ASN2 gene pair without resolving individual correspondence. Historical Aat2 protein length, processing and gaps are not equated to complete current P23542. Tagged BY4741 proteins and CEN.PK deletions remain distinct from S288c reference annotations.

### Complete material chemistry

graph: supported. Targets: gomodel:YeastPathways_ASPARAGINE-BIOSYNTHESIS-1.

All 42 original facts are accounted for: 41 assertions retained and prior Aat1-reaction cytosol fact14 exclusion preserved. Two equations balance with 26 material roles and four exact pathway memberships. Asparagine synthetase runs forward and aminotransferase in the source reverse direction. Diphosphate(3-) normalization preserves the original diphosphoric-acid assertion. Four native aspartate handoffs do not establish intercompartment transport.

### Catalytic and regulatory evidence

evidence: supported. Targets: gomodel:YeastPathways_ASPARAGINE-BIOSYNTHESIS-1.

Genetic complementation and double disruption support both asparagine synthetase assignments. Purified historical Aat2 activity is separated from condition-specific glucose/oleate localization and abstract-only PLP occupancy. CEN.PK AAT deletions affect labeled aspartate during nitrogen starvation. Seven-day stationary-phase BY4741 GFP-tagged Asn structures support protein location in cytoplasm and nucleus, without assigning filament catalytic activity.

### Bidirectional source coverage

completeness: supported. Targets: gomodel:YeastPathways_ASPARAGINE-BIOSYNTHESIS-1.

All four native activities, 26 material roles, four exact memberships and four native handoffs are checked in both directions. Reviewed cofactor and location annotations are qualified. Nine added primary edges represent two ASN genetic assignments, historical Aat2 catalysis, two AAT nitrogen-starvation phenotypes and four Asn protein locations; none implies unmeasured reaction compartmentation.

### Unresolved experimental scope

evidence: unknown. Targets: gomodel:YeastPathways_ASPARAGINE-BIOSYNTHESIS-1.

Historical asnA/asnB individual equivalence remains unresolved. The 1991 25-page supplement was not recovered; exact current-sequence kinetics and oligomer occupancy are not asserted. Aat1 matrix and PLP roles retain their reviewed annotation evidence limits. No physiological Asn dimer, filament activation/inhibition, direct transcription-factor enzyme regulation, substrate channeling or measured transport is added.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_ASPARAGINE-BIOSYNTHESIS-1.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Original gomodel:YeastPathways_ASPARAGINE-BIOSYNTHESIS-1 member; exact YeastCyc22.5 frames; Rhea142; ChEBI255; Exact native reaction/fact fields, independent ionic formulas and charge balance. | supports | All 42 original facts are accounted for: 41 assertions retained and prior Aat1-reaction cytosol fact14 exclusion preserved. Two equations balance with 26 material roles and four exact pathway memberships. Asparagine synthetase runs forward and aminotransferase in the source reverse direction. Diphosphate(3-) normalization preserves the original diphosphoric-acid assertion. Four native aspartate handoffs do not establish intercompartment transport. |
| identity | UniProtKB:P49089,P49090,Q01802,P23542; exact SGD mappings; original native activity identities; Exact source identifiers, versions, component coefficients, reciprocal mappings and preparation qualifiers. | supports | Four reviewed S288c reference identities map exactly to native SGD participants. Historical asnA/asnB findings resolve the ASN1/ASN2 gene pair without resolving individual correspondence. Historical Aat2 protein length, processing and gaps are not equated to complete current P23542. Tagged BY4741 proteins and CEN.PK deletions remain distinct from S288c reference annotations. |
| primary | PMID:8951815; PMID:1859361; PMID:9288922; PMID:6811576; PMID:33397945; PMID:30365499; Full Dang1996 and Verleur1997 main texts with specified tables/figures; all six Cronin1991 original scans; Shen2018 full main text and selected figure pixels; relevant nitrogen-starvation Results/Methods and Figure6; Yagi1982 abstract only. | supports | Genetic complementation and double disruption support both asparagine synthetase assignments. Purified historical Aat2 activity is separated from condition-specific glucose/oleate localization and abstract-only PLP occupancy. CEN.PK AAT deletions affect labeled aspartate during nitrogen starvation. Seven-day stationary-phase BY4741 GFP-tagged Asn structures support protein location in cytoplasm and nucleus, without assigning filament catalytic activity. |
| boundaries | PMID:8951815; PMID:1859361; PMID:9288922; PMID:6811576; PMID:33397945; PMID:30365499; original source annotations; Actual constructs, assay conditions, original conflicting statements and evidence-access limits. | supports | Historical asnA/asnB individual equivalence remains unresolved. The 1991 25-page supplement was not recovered; exact current-sequence kinetics and oligomer occupancy are not asserted. Aat1 matrix and PLP roles retain their reviewed annotation evidence limits. No physiological Asn dimer, filament activation/inhibition, direct transcription-factor enzyme regulation, substrate channeling or measured transport is added. |
| projection | data/pathways/l-asparagine-biosynthesis-i.yaml; pages/records/gomodel_YeastPathways_ASPARAGINE-BIOSYNTHESIS-1.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 59 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/asparagine-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Historical ASN1/ASN2 versus asnA/asnB individual correspondence unresolved; older high-concentration asparagine inhibition not assigned to either modern gene.
- Native ASN reaction comments have no attached experimental code; genetics supports assignments without claiming isolated kinetics.
- Aat1 primary1992 full text unavailable; matrix location remains a reviewed high-throughput annotation not independently re-reviewed.
- Historical Aat2 sequence lengths/gaps/strains and N-terminal processing differ from current 418-residue reference; no universal modern-reference kinetic or subunit occupancy claim.
- No cytoophidium activation/inhibition, ASN physiological dimer stoichiometry, direct HAP/Gcn4 enzyme regulation, transport or substrate channeling inferred.
- Nitrogen-starvation experiments use CEN.PK; tagged-filament experiments use BY4741; historical enzyme studies do not establish exact S288c sequence identity.
- All41retained native facts carry integrated ECO:0000245/GO_REF:0000123 evidence, not independent primary experimental assays.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All six selected microbial records were held unchanged during the required full suite. Seven Rhea identities were added from independently inspected pinned ontology and matched to the balanced current Rhea source; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T001120Z-asparagine-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of yeast asparagine biosynthesis causal graph
started_at: '2026-12-10T23:31:05Z'
finished_at: '2026-12-11T00:11:20Z'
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
summary: Four issued activities have 59 evidence-bearing edges with 26 balanced material
  roles and four exact memberships. Genetic assignment, historical Aat2 catalysis,
  nitrogen-starvation phenotypes and stationary-phase Asn protein locations retain
  their distinct experimental scope.
source:
  git_revision: ce78eb1ddf4f214417ca97756e61d4cbfbc79fe6
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 9f83c5b114091ede47136d190133c0cd5f108fdf31f7344a87a01d986271401c
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 2e0b98802cd9d9fc2f667538bc731e680309194ce64e6a11a2effdb27d1b9f5a
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 265b6880f4bf44d70804f7ce929029b3fe80ad1e6d9d4be38ef58f196ff0af76
    role: context
  - path: data/pathways/l-asparagine-biosynthesis-i.yaml
    sha256: 0908a69095f73a49a9120041f63e67aa6ed0c7da4805b7ad7b6c6ecdf2784b02
    role: target
  - path: research/causal_graphs/2026-12-10/asparagine-yeast-sources.json
    sha256: b76fede24db9cceec939b9341e5652846d2a619a7504bd8f795520959b4d39c3
    role: context
  - path: research/causal_graphs/2026-12-10/seventeenth-batch-authority-additions.json
    sha256: db5542267565740b59665b346be0dbf00c497cded203cd6949f9e7e20ecf7295
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_ASPARAGINE-BIOSYNTHESIS-1
  path: data/pathways/l-asparagine-biosynthesis-i.yaml
  label: L-asparagine biosynthesis I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-asparagine-biosynthesis-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_ASPARAGINE-BIOSYNTHESIS-1
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_ASPARAGINE-BIOSYNTHESIS-1
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_ASPARAGINE-BIOSYNTHESIS-1
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_ASPARAGINE-BIOSYNTHESIS-1
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_ASPARAGINE-BIOSYNTHESIS-1
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_ASPARAGINE-BIOSYNTHESIS-1
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2329.17s (0:38:49) ===========
  target_ids:
  - gomodel:YeastPathways_ASPARAGINE-BIOSYNTHESIS-1
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_ASPARAGINE-BIOSYNTHESIS-1
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_ASPARAGINE-BIOSYNTHESIS-1
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - gomodel:YeastPathways_ASPARAGINE-BIOSYNTHESIS-1
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch17/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch17/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 59 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_ASPARAGINE-BIOSYNTHESIS-1
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_ASPARAGINE-BIOSYNTHESIS-1
evidence:
- evidence_id: native
  kind: database
  reference: Original gomodel:YeastPathways_ASPARAGINE-BIOSYNTHESIS-1 member; exact
    YeastCyc22.5 frames; Rhea142; ChEBI255
  locator: Exact native reaction/fact fields, independent ionic formulas and charge
    balance.
  summary: 'All 42 original facts are accounted for: 41 assertions retained and prior
    Aat1-reaction cytosol fact14 exclusion preserved. Two equations balance with 26
    material roles and four exact pathway memberships. Asparagine synthetase runs
    forward and aminotransferase in the source reverse direction. Diphosphate(3-)
    normalization preserves the original diphosphoric-acid assertion. Four native
    aspartate handoffs do not establish intercompartment transport.'
  accessed_at: '2026-12-11T00:11:20Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P49089,P49090,Q01802,P23542; exact SGD mappings; original native
    activity identities
  locator: Exact source identifiers, versions, component coefficients, reciprocal
    mappings and preparation qualifiers.
  summary: Four reviewed S288c reference identities map exactly to native SGD participants.
    Historical asnA/asnB findings resolve the ASN1/ASN2 gene pair without resolving
    individual correspondence. Historical Aat2 protein length, processing and gaps
    are not equated to complete current P23542. Tagged BY4741 proteins and CEN.PK
    deletions remain distinct from S288c reference annotations.
  accessed_at: '2026-12-11T00:11:20Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:8951815; PMID:1859361; PMID:9288922; PMID:6811576; PMID:33397945;
    PMID:30365499
  locator: Full Dang1996 and Verleur1997 main texts with specified tables/figures;
    all six Cronin1991 original scans; Shen2018 full main text and selected figure
    pixels; relevant nitrogen-starvation Results/Methods and Figure6; Yagi1982 abstract
    only.
  summary: Genetic complementation and double disruption support both asparagine synthetase
    assignments. Purified historical Aat2 activity is separated from condition-specific
    glucose/oleate localization and abstract-only PLP occupancy. CEN.PK AAT deletions
    affect labeled aspartate during nitrogen starvation. Seven-day stationary-phase
    BY4741 GFP-tagged Asn structures support protein location in cytoplasm and nucleus,
    without assigning filament catalytic activity.
  accessed_at: '2026-12-11T00:11:20Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PMID:8951815; PMID:1859361; PMID:9288922; PMID:6811576; PMID:33397945;
    PMID:30365499; original source annotations
  locator: Actual constructs, assay conditions, original conflicting statements and
    evidence-access limits.
  summary: Historical asnA/asnB individual equivalence remains unresolved. The 1991
    25-page supplement was not recovered; exact current-sequence kinetics and oligomer
    occupancy are not asserted. Aat1 matrix and PLP roles retain their reviewed annotation
    evidence limits. No physiological Asn dimer, filament activation/inhibition, direct
    transcription-factor enzyme regulation, substrate channeling or measured transport
    is added.
  accessed_at: '2026-12-11T00:11:20Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/l-asparagine-biosynthesis-i.yaml; pages/records/gomodel_YeastPathways_ASPARAGINE-BIOSYNTHESIS-1.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T00:11:20Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 59 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/asparagine-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T00:11:20Z'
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
  summary: Four reviewed S288c reference identities map exactly to native SGD participants.
    Historical asnA/asnB findings resolve the ASN1/ASN2 gene pair without resolving
    individual correspondence. Historical Aat2 protein length, processing and gaps
    are not equated to complete current P23542. Tagged BY4741 proteins and CEN.PK
    deletions remain distinct from S288c reference annotations.
  evidence_ids:
  - identity
  - primary
  dimensions:
  - name: taxon_condition
    value: S288c reference mapping is distinguished from DNY41 bacterial complementation,
      historical yeast enzyme preparations, BJ1991 glucose/oleate localization, CEN.PK
      nitrogen-starvation deletions and BY4741 stationary-phase GFP fusions.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: 'All 42 original facts are accounted for: 41 assertions retained and prior
      Aat1-reaction cytosol fact14 exclusion preserved. Two equations balance with
      26 material roles and four exact pathway memberships. Asparagine synthetase
      runs forward and aminotransferase in the source reverse direction. Diphosphate(3-)
      normalization preserves the original diphosphoric-acid assertion. Four native
      aspartate handoffs do not establish intercompartment transport.'
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All four native activities, 26 material roles, four exact memberships and
      four native handoffs are checked in both directions. Reviewed cofactor and location
      annotations are qualified. Nine added primary edges represent two ASN genetic
      assignments, historical Aat2 catalysis, two AAT nitrogen-starvation phenotypes
      and four Asn protein locations; none implies unmeasured reaction compartmentation.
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
  - gomodel:YeastPathways_ASPARAGINE-BIOSYNTHESIS-1
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: 'All 42 original facts are accounted for: 41 assertions retained and prior
    Aat1-reaction cytosol fact14 exclusion preserved. Two equations balance with 26
    material roles and four exact pathway memberships. Asparagine synthetase runs
    forward and aminotransferase in the source reverse direction. Diphosphate(3-)
    normalization preserves the original diphosphoric-acid assertion. Four native
    aspartate handoffs do not establish intercompartment transport.'
  evidence_ids:
  - native
  dimensions:
  - name: taxon_condition
    value: S288c reference mapping is distinguished from DNY41 bacterial complementation,
      historical yeast enzyme preparations, BJ1991 glucose/oleate localization, CEN.PK
      nitrogen-starvation deletions and BY4741 stationary-phase GFP fusions.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: 'All 42 original facts are accounted for: 41 assertions retained and prior
      Aat1-reaction cytosol fact14 exclusion preserved. Two equations balance with
      26 material roles and four exact pathway memberships. Asparagine synthetase
      runs forward and aminotransferase in the source reverse direction. Diphosphate(3-)
      normalization preserves the original diphosphoric-acid assertion. Four native
      aspartate handoffs do not establish intercompartment transport.'
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All four native activities, 26 material roles, four exact memberships and
      four native handoffs are checked in both directions. Reviewed cofactor and location
      annotations are qualified. Nine added primary edges represent two ASN genetic
      assignments, historical Aat2 catalysis, two AAT nitrogen-starvation phenotypes
      and four Asn protein locations; none implies unmeasured reaction compartmentation.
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
  - gomodel:YeastPathways_ASPARAGINE-BIOSYNTHESIS-1
- assessment_id: causality
  area: evidence
  topic: Catalytic and regulatory evidence
  outcome: supported
  summary: Genetic complementation and double disruption support both asparagine synthetase
    assignments. Purified historical Aat2 activity is separated from condition-specific
    glucose/oleate localization and abstract-only PLP occupancy. CEN.PK AAT deletions
    affect labeled aspartate during nitrogen starvation. Seven-day stationary-phase
    BY4741 GFP-tagged Asn structures support protein location in cytoplasm and nucleus,
    without assigning filament catalytic activity.
  evidence_ids:
  - primary
  - identity
  dimensions:
  - name: taxon_condition
    value: S288c reference mapping is distinguished from DNY41 bacterial complementation,
      historical yeast enzyme preparations, BJ1991 glucose/oleate localization, CEN.PK
      nitrogen-starvation deletions and BY4741 stationary-phase GFP fusions.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: 'All 42 original facts are accounted for: 41 assertions retained and prior
      Aat1-reaction cytosol fact14 exclusion preserved. Two equations balance with
      26 material roles and four exact pathway memberships. Asparagine synthetase
      runs forward and aminotransferase in the source reverse direction. Diphosphate(3-)
      normalization preserves the original diphosphoric-acid assertion. Four native
      aspartate handoffs do not establish intercompartment transport.'
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All four native activities, 26 material roles, four exact memberships and
      four native handoffs are checked in both directions. Reviewed cofactor and location
      annotations are qualified. Nine added primary edges represent two ASN genetic
      assignments, historical Aat2 catalysis, two AAT nitrogen-starvation phenotypes
      and four Asn protein locations; none implies unmeasured reaction compartmentation.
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
  - gomodel:YeastPathways_ASPARAGINE-BIOSYNTHESIS-1
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All four native activities, 26 material roles, four exact memberships and
    four native handoffs are checked in both directions. Reviewed cofactor and location
    annotations are qualified. Nine added primary edges represent two ASN genetic
    assignments, historical Aat2 catalysis, two AAT nitrogen-starvation phenotypes
    and four Asn protein locations; none implies unmeasured reaction compartmentation.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: S288c reference mapping is distinguished from DNY41 bacterial complementation,
      historical yeast enzyme preparations, BJ1991 glucose/oleate localization, CEN.PK
      nitrogen-starvation deletions and BY4741 stationary-phase GFP fusions.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: 'All 42 original facts are accounted for: 41 assertions retained and prior
      Aat1-reaction cytosol fact14 exclusion preserved. Two equations balance with
      26 material roles and four exact pathway memberships. Asparagine synthetase
      runs forward and aminotransferase in the source reverse direction. Diphosphate(3-)
      normalization preserves the original diphosphoric-acid assertion. Four native
      aspartate handoffs do not establish intercompartment transport.'
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All four native activities, 26 material roles, four exact memberships and
      four native handoffs are checked in both directions. Reviewed cofactor and location
      annotations are qualified. Nine added primary edges represent two ASN genetic
      assignments, historical Aat2 catalysis, two AAT nitrogen-starvation phenotypes
      and four Asn protein locations; none implies unmeasured reaction compartmentation.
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
  - gomodel:YeastPathways_ASPARAGINE-BIOSYNTHESIS-1
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: Historical asnA/asnB individual equivalence remains unresolved. The 1991
    25-page supplement was not recovered; exact current-sequence kinetics and oligomer
    occupancy are not asserted. Aat1 matrix and PLP roles retain their reviewed annotation
    evidence limits. No physiological Asn dimer, filament activation/inhibition, direct
    transcription-factor enzyme regulation, substrate channeling or measured transport
    is added.
  evidence_ids:
  - boundaries
  - primary
  dimensions:
  - name: taxon_condition
    value: S288c reference mapping is distinguished from DNY41 bacterial complementation,
      historical yeast enzyme preparations, BJ1991 glucose/oleate localization, CEN.PK
      nitrogen-starvation deletions and BY4741 stationary-phase GFP fusions.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: 'All 42 original facts are accounted for: 41 assertions retained and prior
      Aat1-reaction cytosol fact14 exclusion preserved. Two equations balance with
      26 material roles and four exact pathway memberships. Asparagine synthetase
      runs forward and aminotransferase in the source reverse direction. Diphosphate(3-)
      normalization preserves the original diphosphoric-acid assertion. Four native
      aspartate handoffs do not establish intercompartment transport.'
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All four native activities, 26 material roles, four exact memberships and
      four native handoffs are checked in both directions. Reviewed cofactor and location
      annotations are qualified. Nine added primary edges represent two ASN genetic
      assignments, historical Aat2 catalysis, two AAT nitrogen-starvation phenotypes
      and four Asn protein locations; none implies unmeasured reaction compartmentation.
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
  - gomodel:YeastPathways_ASPARAGINE-BIOSYNTHESIS-1
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_ASPARAGINE-BIOSYNTHESIS-1
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Historical ASN1/ASN2 versus asnA/asnB individual correspondence unresolved; older
  high-concentration asparagine inhibition not assigned to either modern gene.
- Native ASN reaction comments have no attached experimental code; genetics supports
  assignments without claiming isolated kinetics.
- Aat1 primary1992 full text unavailable; matrix location remains a reviewed high-throughput
  annotation not independently re-reviewed.
- Historical Aat2 sequence lengths/gaps/strains and N-terminal processing differ from
  current 418-residue reference; no universal modern-reference kinetic or subunit
  occupancy claim.
- No cytoophidium activation/inhibition, ASN physiological dimer stoichiometry, direct
  HAP/Gcn4 enzyme regulation, transport or substrate channeling inferred.
- Nitrogen-starvation experiments use CEN.PK; tagged-filament experiments use BY4741;
  historical enzyme studies do not establish exact S288c sequence identity.
- All41retained native facts carry integrated ECO:0000245/GO_REF:0000123 evidence,
  not independent primary experimental assays.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- All six selected microbial records were held unchanged during the required full
  suite. Seven Rhea identities were added from independently inspected pinned ontology
  and matched to the balanced current Rhea source; all previous authority terms and
  sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
