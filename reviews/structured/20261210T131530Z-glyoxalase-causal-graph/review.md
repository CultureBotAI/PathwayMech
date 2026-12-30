# E. coli glutathione-dependent methylglyoxal degradation: net chemistry and Dld construct scope

- Review: 20261210T131530Z-glyoxalase-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T12:35:44Z
- Finished UTC: 2026-12-10T13:15:30Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The complete three-reaction source route preserves balanced chemistry and exact enzyme identities. GloA enables a net step containing spontaneous condensation; Dld FAD crystallography and engineered-background flux evidence are explicitly qualified.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 800642040ca8e9de0be44665f4848e6d87fb9ec3.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-5386 | data/pathways/methylglyoxal-degradation-i.yaml | maintained | methylglyoxal degradation I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY-5386 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-5386 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-5386 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-5386 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY-5386 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY-5386 | ========== 8252 passed, 3 skipped, 12 warnings in 2946.55s (0:49:06) =========== |
| just lint | passed | True | MetaCyc:PWY-5386 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY-5386 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY-5386 | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch5/kgx | passed | True | MetaCyc:PWY-5386 | All 26 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY-5386 | No whitespace errors. |

## Scientific And Domain Assessments

### Chemical stereochemistry and protein preparation

identity: supported. Targets: MetaCyc:PWY-5386.

Exact native protein identities and R-lactate chemistry are preserved; the direct FAD structure is limited to K368W, and no source-entry organism is silently treated as every assay strain.

### Three-step material flow

graph: supported. Targets: MetaCyc:PWY-5386.

Complete balanced substrate/product accounting, pathway membership and exact lactoylglutathione/lactate handoffs are retained. GloA net chemistry is not an elementary condensation step.

### Cofactors and conditional pathway function

evidence: supported. Targets: MetaCyc:PWY-5386.

Primary crystallography, abstracts and deletion phenotypes support their bounded claims without universal metal occupancy, proton pumping, GloB exclusivity or unqualified wild-type flux.

### Source-defined complete reaction coverage

graph: supported. Targets: MetaCyc:PWY-5386.

The three source reactions are covered; accessory isoenzymes and alternative detoxification routes are acknowledged without inventing additional chemistry. Historical full-text access remains limited.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-5386.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| chemistry | MetaCyc:PWY-5386; PathBank:SMP0002125; RHEA:19069; RHEA:25245; RHEA:51468; Complete relevant native XML/BioPAX reaction/controller/component projections, five-family Rhea closure and independent ChEBI chemistry | supports | All three reactions and12 unit material coefficients are balanced. R-specific lactate replaces the incorrect native PathBank L-lactate assignment; quinone/quinol classes do not imply UQ6 specificity. GloA enables the composite net reaction; spontaneous adduct formation is not enzyme-catalyzed. |
| structure | PMID:10944213; DOI:10.1073/pnas.97.17.9413; Original six-page author PDF, complete Methods/Results/Discussion and original pp.9414/9416 | supports | K368W/SeMet crystallography resolves bound FAD. Host/vector/tag/final termini were not reported. The membrane-association model and native-location introductory statement are not direct K368W localization or proton-pumping measurements. |
| flux | PMID:37850128; DOI:10.34133/2022/9859643; Original JATS relevant complete Methods2.3/2.4/2.7/2.8, Results3.2, Table1 and original Fig.2 | supports | SIJ488 delta-tpi and delta-pgk delta-eda plus mgsA backgrounds require gloA/dld for growth on20mM glycerol in M9 at37C. Glucose isotope patterns do not distinguish the methylglyoxal branch from EMP. GloB exclusivity and unrestricted wild-type flux are not established. |
| enzymes | PMID:9628737; PMID:10913283; PMID:17196158; PMID:25670698; PMID:3013300; Complete indexed primary abstracts;1986 abstract explicitly truncated at250words; pinned full UniProt entries independently inspected | supports | GloA nickel occupancy differs between solution and structural annotation; GloB zinc and accessory GloC retain source scope. UQ8 reconstitution supports respiratory electron transfer, with Dld step not electrogenic. Historical full Methods unavailable. |
| projection | data/pathways/methylglyoxal-degradation-i.yaml; pages/records/MetaCyc_PWY-5386.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 26 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/ecoli-methylglyoxal-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- GloA/GloB older primary articles and the 1986 respiratory reconstitution remain abstract-only in this acquisition.
- GloC accessory activity is acknowledged; this record retains the source GloB reaction branch.
- The changed GLYOXI-MONOMER XML hash is refreshed after exact identity/xref verification; the previous raw bytes were not recovered, so the reason for the byte change is not inferred.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All four methylglyoxal records were held unchanged during the required full suite. No authority inputs changed in this batch.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T131530Z-glyoxalase-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'E. coli glutathione-dependent methylglyoxal degradation: net chemistry and
  Dld construct scope'
started_at: '2026-12-10T12:35:44Z'
finished_at: '2026-12-10T13:15:30Z'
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
summary: The complete three-reaction source route preserves balanced chemistry and
  exact enzyme identities. GloA enables a net step containing spontaneous condensation;
  Dld FAD crystallography and engineered-background flux evidence are explicitly qualified.
source:
  git_revision: 800642040ca8e9de0be44665f4848e6d87fb9ec3
  state: working_tree
  inputs:
  - path: data/pathways/methylglyoxal-degradation-i.yaml
    sha256: 540e21e45bf4d4f058dd432521bf4c433845df3bdb9b2a9809d5086df9357e23
    role: target
targets:
- target_id: MetaCyc:PWY-5386
  path: data/pathways/methylglyoxal-degradation-i.yaml
  kind: maintained
  label: methylglyoxal degradation I
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methylglyoxal-degradation-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-5386
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5386
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5386
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5386
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5386
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5386
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2946.55s (0:49:06) ===========
  target_ids:
  - MetaCyc:PWY-5386
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY-5386
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY-5386
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - MetaCyc:PWY-5386
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch5/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch5/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 26 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY-5386
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-5386
evidence:
- evidence_id: chemistry
  kind: database
  reference: MetaCyc:PWY-5386; PathBank:SMP0002125; RHEA:19069; RHEA:25245; RHEA:51468
  locator: Complete relevant native XML/BioPAX reaction/controller/component projections,
    five-family Rhea closure and independent ChEBI chemistry
  summary: All three reactions and12 unit material coefficients are balanced. R-specific
    lactate replaces the incorrect native PathBank L-lactate assignment; quinone/quinol
    classes do not imply UQ6 specificity. GloA enables the composite net reaction;
    spontaneous adduct formation is not enzyme-catalyzed.
  accessed_at: '2026-12-10T13:15:30Z'
  support: supports
- evidence_id: structure
  kind: primary_source
  reference: PMID:10944213; DOI:10.1073/pnas.97.17.9413
  locator: Original six-page author PDF, complete Methods/Results/Discussion and original
    pp.9414/9416
  summary: K368W/SeMet crystallography resolves bound FAD. Host/vector/tag/final termini
    were not reported. The membrane-association model and native-location introductory
    statement are not direct K368W localization or proton-pumping measurements.
  accessed_at: '2026-12-10T13:15:30Z'
  support: supports
- evidence_id: flux
  kind: primary_source
  reference: PMID:37850128; DOI:10.34133/2022/9859643
  locator: Original JATS relevant complete Methods2.3/2.4/2.7/2.8, Results3.2, Table1
    and original Fig.2
  summary: SIJ488 delta-tpi and delta-pgk delta-eda plus mgsA backgrounds require
    gloA/dld for growth on20mM glycerol in M9 at37C. Glucose isotope patterns do not
    distinguish the methylglyoxal branch from EMP. GloB exclusivity and unrestricted
    wild-type flux are not established.
  accessed_at: '2026-12-10T13:15:30Z'
  support: supports
- evidence_id: enzymes
  kind: primary_source
  reference: PMID:9628737; PMID:10913283; PMID:17196158; PMID:25670698; PMID:3013300
  locator: Complete indexed primary abstracts;1986 abstract explicitly truncated at250words;
    pinned full UniProt entries independently inspected
  summary: GloA nickel occupancy differs between solution and structural annotation;
    GloB zinc and accessory GloC retain source scope. UQ8 reconstitution supports
    respiratory electron transfer, with Dld step not electrogenic. Historical full
    Methods unavailable.
  accessed_at: '2026-12-10T13:15:30Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/methylglyoxal-degradation-i.yaml; pages/records/MetaCyc_PWY-5386.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-10T13:15:30Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 26 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/ecoli-methylglyoxal-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-10T13:15:30Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Chemical stereochemistry and protein preparation
  summary: Exact native protein identities and R-lactate chemistry are preserved;
    the direct FAD structure is limited to K368W, and no source-entry organism is
    silently treated as every assay strain.
  evidence_ids:
  - chemistry
  - structure
  - enzymes
  outcome: supported
  dimensions:
  - name: taxon_condition
    value: E. coli K-12 source core; K368W/SeMet Dld structural preparation and engineered
      SIJ488 glycerol-growth conditions.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
    - structure
    - enzymes
  - name: source_object
    value: MetaCyc PWY5386 and PathBank SMP2125; exact directional Rhea chemistry.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
    - structure
    - enzymes
  - name: component_role
    value: Material metabolites, GloA complex, GloB/Dld enzymes, bound metals/FAD,
      membrane association and chemical handoffs.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
    - structure
    - enzymes
  - name: evidence_tier
    value: Exact database assertions, primary purified-enzyme observations, extract/genetic
      evidence and inference retain their separate scope.
    definition: Evidence origin and strength are retained per edge.
    evidence_ids:
    - chemistry
    - structure
    - enzymes
  target_ids:
  - MetaCyc:PWY-5386
- assessment_id: material
  area: graph
  topic: Three-step material flow
  summary: Complete balanced substrate/product accounting, pathway membership and
    exact lactoylglutathione/lactate handoffs are retained. GloA net chemistry is
    not an elementary condensation step.
  evidence_ids:
  - chemistry
  outcome: supported
  dimensions:
  - name: taxon_condition
    value: E. coli K-12 source core; K368W/SeMet Dld structural preparation and engineered
      SIJ488 glycerol-growth conditions.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
  - name: source_object
    value: MetaCyc PWY5386 and PathBank SMP2125; exact directional Rhea chemistry.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
  - name: component_role
    value: Material metabolites, GloA complex, GloB/Dld enzymes, bound metals/FAD,
      membrane association and chemical handoffs.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
  - name: evidence_tier
    value: Exact database assertions, primary purified-enzyme observations, extract/genetic
      evidence and inference retain their separate scope.
    definition: Evidence origin and strength are retained per edge.
    evidence_ids:
    - chemistry
  target_ids:
  - MetaCyc:PWY-5386
- assessment_id: causality
  area: evidence
  topic: Cofactors and conditional pathway function
  summary: Primary crystallography, abstracts and deletion phenotypes support their
    bounded claims without universal metal occupancy, proton pumping, GloB exclusivity
    or unqualified wild-type flux.
  evidence_ids:
  - structure
  - flux
  - enzymes
  outcome: supported
  dimensions:
  - name: taxon_condition
    value: E. coli K-12 source core; K368W/SeMet Dld structural preparation and engineered
      SIJ488 glycerol-growth conditions.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - structure
    - flux
    - enzymes
  - name: source_object
    value: MetaCyc PWY5386 and PathBank SMP2125; exact directional Rhea chemistry.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - structure
    - flux
    - enzymes
  - name: component_role
    value: Material metabolites, GloA complex, GloB/Dld enzymes, bound metals/FAD,
      membrane association and chemical handoffs.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - structure
    - flux
    - enzymes
  - name: evidence_tier
    value: Exact database assertions, primary purified-enzyme observations, extract/genetic
      evidence and inference retain their separate scope.
    definition: Evidence origin and strength are retained per edge.
    evidence_ids:
    - structure
    - flux
    - enzymes
  target_ids:
  - MetaCyc:PWY-5386
- assessment_id: coverage
  area: graph
  topic: Source-defined complete reaction coverage
  summary: The three source reactions are covered; accessory isoenzymes and alternative
    detoxification routes are acknowledged without inventing additional chemistry.
    Historical full-text access remains limited.
  evidence_ids:
  - chemistry
  - enzymes
  - flux
  outcome: supported
  dimensions:
  - name: taxon_condition
    value: E. coli K-12 source core; K368W/SeMet Dld structural preparation and engineered
      SIJ488 glycerol-growth conditions.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
    - enzymes
    - flux
  - name: source_object
    value: MetaCyc PWY5386 and PathBank SMP2125; exact directional Rhea chemistry.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
    - enzymes
    - flux
  - name: component_role
    value: Material metabolites, GloA complex, GloB/Dld enzymes, bound metals/FAD,
      membrane association and chemical handoffs.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
    - enzymes
    - flux
  - name: evidence_tier
    value: Exact database assertions, primary purified-enzyme observations, extract/genetic
      evidence and inference retain their separate scope.
    definition: Evidence origin and strength are retained per edge.
    evidence_ids:
    - chemistry
    - enzymes
    - flux
  target_ids:
  - MetaCyc:PWY-5386
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY-5386
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- GloA/GloB older primary articles and the 1986 respiratory reconstitution remain
  abstract-only in this acquisition.
- GloC accessory activity is acknowledged; this record retains the source GloB reaction
  branch.
- The changed GLYOXI-MONOMER XML hash is refreshed after exact identity/xref verification;
  the previous raw bytes were not recovered, so the reason for the byte change is
  not inferred.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- All four methylglyoxal records were held unchanged during the required full suite.
  No authority inputs changed in this batch.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
