# E. coli methionine synthesis: component chemistry, overall MetC activity and qualified primary evidence

- Review: 20261210T181044Z-methionine-ecoli-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T17:39:26Z
- Finished UTC: 2026-12-10T18:10:44Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

All seven native component reactions and the balanced aggregate cystathionine-cleavage reaction are represented in 74 edges. Unsupported isolated-step MetC attribution is replaced by overall activity; component membership, balanced roles, material handoffs and source locations are explicit. Qualified MetB, MetC and MetE assays and two inhibitory relations preserve preparations, readouts and historical identity limits.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7ea460ce5c7f5d275b32bf26bc5fd6e2b096f03b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:HOMOSER-METSYN-PWY | data/pathways/l-methionine-biosynthesis-i.yaml | maintained | L-methionine biosynthesis I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:HOMOSER-METSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:HOMOSER-METSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:HOMOSER-METSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:HOMOSER-METSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:HOMOSER-METSYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:HOMOSER-METSYN-PWY | ========== 8252 passed, 3 skipped, 12 warnings in 2330.71s (0:38:50) =========== |
| just lint | passed | True | MetaCyc:HOMOSER-METSYN-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:HOMOSER-METSYN-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:HOMOSER-METSYN-PWY | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch11/kgx | passed | True | MetaCyc:HOMOSER-METSYN-PWY | All 74 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:HOMOSER-METSYN-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:HOMOSER-METSYN-PWY.

Entry taxa do not identify assay strains. MetE V363/L363 differs between historical and current sequences, but Cys645 and its neighborhood agree. Extra extracellular MetE annotation is retained as a nonexclusive location boundary. RidA support remains optional and source-scoped.

### Complete material chemistry

graph: supported. Targets: MetaCyc:HOMOSER-METSYN-PWY.

All eight equations balance. RHEA:43021 + RHEA:40668 + RHEA:40672 sum to RHEA:13966; isolated component membership is distinguished from overall catalysis. A native RXN-15127 wrong RHEA:18614 cross-reference is rejected using its participants and the independently verified RHEA:40672 equation.

### Catalytic and regulatory evidence

evidence: supported. Targets: MetaCyc:HOMOSER-METSYN-PWY.

MetC PLP spectrum and overall homocysteine-release assay, tagged MetB condensation and cysteine substrate inhibition, and MetE forward turnover and GSSG-dependent inactivation support the qualified edges. Coupling enzymes and magnesium assay supplementation are not net participants or inferred physiological cofactors.

### Bidirectional source coverage

completeness: supported. Targets: MetaCyc:HOMOSER-METSYN-PWY.

All seven source component reactions, eight complete balanced equations including the aggregate, 31 material roles, three component-to-aggregate relations, six material handoffs, eight pathway memberships and exact protein mappings are covered. The aggregate is not an extra sequential conversion. Source-scoped cofactor and optional RidA annotations retain their evidence tier; database-only regulation and side reactions are not promoted to new physiological claims.

### Unresolved experimental scope

evidence: unknown. Targets: MetaCyc:HOMOSER-METSYN-PWY.

Plant isolated-step evidence and Salmonella RidA coupling cannot establish E. coli catalysis. Historical hexamer/current tetramer disagreement is unresolved. Full MetA/MetH methods and some historical construct details are unavailable. Cys645 glutathionylation supports condition-specific inactivation; the sole in-vivo oxidation route and atomic occlusion remain unestablished.

### Native and generated agreement

representation: supported. Targets: MetaCyc:HOMOSER-METSYN-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:HOMOSER-METSYN-PWY and exact native reaction/protein/enzyme-reaction frames; Rhea 142; ChEBI 255; Original native scientific fields, source reaction-list/order, material sides and full selected Rhea family closures; independent ChEBI formulas and charges. | supports | All eight equations balance. RHEA:43021 + RHEA:40668 + RHEA:40672 sum to RHEA:13966; isolated component membership is distinguished from overall catalysis. A native RXN-15127 wrong RHEA:18614 cross-reference is rejected using its participants and the independently verified RHEA:40672 equation. |
| identity | UniProtKB:P07623; P00935; P06721; P25665; P13009; P0AF93; historical MetE M87625.1; Exact native protein links, reviewed catalytic/cofactor comments and evidence codes, three source cellular locations, five mapping locators, and full historical/reference MetE sequence alignment. | supports | Entry taxa do not identify assay strains. MetE V363/L363 differs between historical and current sequences, but Cys645 and its neighborhood agree. Extra extracellular MetE annotation is retained as a nonexclusive location boundary. RidA support remains optional and source-scoped. |
| primary | PMID:8566238; PMID:20014435; PMID:22855027; PMID:15502870; Complete original Laber 1996, Lodha 2010, Jaworski 2012 and Hondorp 2004 papers; original figures, tables, construct and assay methods; all 11 MetE figures and two tables. | supports | MetC PLP spectrum and overall homocysteine-release assay, tagged MetB condensation and cysteine substrate inhibition, and MetE forward turnover and GSSG-dependent inactivation support the qualified edges. Coupling enzymes and magnesium assay supplementation are not net participants or inferred physiological cofactors. |
| boundaries | Exact native source inconsistencies; the four inspected primary papers and historical MetE sequence; Source organism/evidence fields, MetC assembly descriptions, MetH folate class, older purification citations, peptide mapping and wild-type versus mutant assays. | supports | Plant isolated-step evidence and Salmonella RidA coupling cannot establish E. coli catalysis. Historical hexamer/current tetramer disagreement is unresolved. Full MetA/MetH methods and some historical construct details are unavailable. Cys645 glutathionylation supports condition-specific inactivation; the sole in-vivo oxidation route and atomic occlusion remain unestablished. |
| projection | data/pathways/l-methionine-biosynthesis-i.yaml; pages/records/MetaCyc_HOMOSER-METSYN-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 74 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/methionine-ecoli-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Primary complete MetA and MetH forward-turnover methods remain unavailable in the bounded acquisition. Their catalytic assignments remain database-scoped, not claimed as newly inspected primary assays.
- Native background swaps cobalamin-dependent/independent EC labels; exact Rhea and protein identities take precedence.
- RXN-15127 has an erroneous Rhea18614 xref; native participants and verified Rhea40672 support the retained chemistry.
- Plant ENZRXN-19701 does not establish E. coli isolated-component catalysis; Salmonella ENZRXN-22417/CPLX-8807 does not establish obligatory E. coli RidA coupling.
- Historical MetC hexamer versus current tetramer descriptions remain unresolved; neither crystal symmetry nor assay coupling establishes a physiological assembly.
- MetH native folate class is broader than this monoglutamate branch; no exact chemical-class mapping is invented.
- Complete historical assay construct sequences and some referenced purification details remain unresolved. MetE M87625.1 differs from current P25665 at V363/L363; Cys645 maps exactly.
- MetE in-vitro GSSG inhibition is established for the stated preparation; the in-vivo oxidation route and structural consequences are not established by those assays.
- Additional database-only regulation and side reactions are not promoted to new physiological causal claims.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected microbial records were held unchanged during the required full suite. Two MetaCyc identities were added from their independently inspected native frames; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T181044Z-methionine-ecoli-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'E. coli methionine synthesis: component chemistry, overall MetC activity and
  qualified primary evidence'
started_at: '2026-12-10T17:39:26Z'
finished_at: '2026-12-10T18:10:44Z'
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
summary: All seven native component reactions and the balanced aggregate cystathionine-cleavage
  reaction are represented in 74 edges. Unsupported isolated-step MetC attribution
  is replaced by overall activity; component membership, balanced roles, material
  handoffs and source locations are explicit. Qualified MetB, MetC and MetE assays
  and two inhibitory relations preserve preparations, readouts and historical identity
  limits.
source:
  git_revision: 7ea460ce5c7f5d275b32bf26bc5fd6e2b096f03b
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 9f83c5b114091ede47136d190133c0cd5f108fdf31f7344a87a01d986271401c
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: d963ee557fa1f612f89e262a30c3565d5e47859b61f825fe9aa232d3409f8ea8
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 69e2b15ae9c85cf09c33d840dd7006de9167e5b4286d0ea1c8781d5a16af2beb
    role: context
  - path: data/pathways/l-methionine-biosynthesis-i.yaml
    sha256: 8cc39c772b0858e0ff17661296337ca3f920abadac1712c37c9c9aba52fe6d30
    role: target
  - path: research/causal_graphs/2026-12-10/eleventh-batch-authority-additions.json
    sha256: 8605f29d9643af6e29e36064343c1334123048f993578872bc1d18e56a2c65ec
    role: context
  - path: research/causal_graphs/2026-12-10/methionine-ecoli-sources.json
    sha256: e6d1245da0e3c536a3abff6fe693732ef3a7d6b1cefde55841d75f1e39732e5e
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:HOMOSER-METSYN-PWY
  path: data/pathways/l-methionine-biosynthesis-i.yaml
  label: L-methionine biosynthesis I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-methionine-biosynthesis-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:HOMOSER-METSYN-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:HOMOSER-METSYN-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:HOMOSER-METSYN-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:HOMOSER-METSYN-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:HOMOSER-METSYN-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:HOMOSER-METSYN-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2330.71s (0:38:50) ===========
  target_ids:
  - MetaCyc:HOMOSER-METSYN-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:HOMOSER-METSYN-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:HOMOSER-METSYN-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - MetaCyc:HOMOSER-METSYN-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch11/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch11/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 74 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:HOMOSER-METSYN-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:HOMOSER-METSYN-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:HOMOSER-METSYN-PWY and exact native reaction/protein/enzyme-reaction
    frames; Rhea 142; ChEBI 255
  locator: Original native scientific fields, source reaction-list/order, material
    sides and full selected Rhea family closures; independent ChEBI formulas and charges.
  summary: All eight equations balance. RHEA:43021 + RHEA:40668 + RHEA:40672 sum to
    RHEA:13966; isolated component membership is distinguished from overall catalysis.
    A native RXN-15127 wrong RHEA:18614 cross-reference is rejected using its participants
    and the independently verified RHEA:40672 equation.
  accessed_at: '2026-12-10T18:10:44Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P07623; P00935; P06721; P25665; P13009; P0AF93; historical
    MetE M87625.1
  locator: Exact native protein links, reviewed catalytic/cofactor comments and evidence
    codes, three source cellular locations, five mapping locators, and full historical/reference
    MetE sequence alignment.
  summary: Entry taxa do not identify assay strains. MetE V363/L363 differs between
    historical and current sequences, but Cys645 and its neighborhood agree. Extra
    extracellular MetE annotation is retained as a nonexclusive location boundary.
    RidA support remains optional and source-scoped.
  accessed_at: '2026-12-10T18:10:44Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:8566238; PMID:20014435; PMID:22855027; PMID:15502870
  locator: Complete original Laber 1996, Lodha 2010, Jaworski 2012 and Hondorp 2004
    papers; original figures, tables, construct and assay methods; all 11 MetE figures
    and two tables.
  summary: MetC PLP spectrum and overall homocysteine-release assay, tagged MetB condensation
    and cysteine substrate inhibition, and MetE forward turnover and GSSG-dependent
    inactivation support the qualified edges. Coupling enzymes and magnesium assay
    supplementation are not net participants or inferred physiological cofactors.
  accessed_at: '2026-12-10T18:10:44Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: Exact native source inconsistencies; the four inspected primary papers
    and historical MetE sequence
  locator: Source organism/evidence fields, MetC assembly descriptions, MetH folate
    class, older purification citations, peptide mapping and wild-type versus mutant
    assays.
  summary: Plant isolated-step evidence and Salmonella RidA coupling cannot establish
    E. coli catalysis. Historical hexamer/current tetramer disagreement is unresolved.
    Full MetA/MetH methods and some historical construct details are unavailable.
    Cys645 glutathionylation supports condition-specific inactivation; the sole in-vivo
    oxidation route and atomic occlusion remain unestablished.
  accessed_at: '2026-12-10T18:10:44Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/l-methionine-biosynthesis-i.yaml; pages/records/MetaCyc_HOMOSER-METSYN-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-10T18:10:44Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 74 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/methionine-ecoli-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-10T18:10:44Z'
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
  summary: Entry taxa do not identify assay strains. MetE V363/L363 differs between
    historical and current sequences, but Cys645 and its neighborhood agree. Extra
    extracellular MetE annotation is retained as a nonexclusive location boundary.
    RidA support remains optional and source-scoped.
  evidence_ids:
  - identity
  - primary
  dimensions:
  - name: taxon_condition
    value: E. coli reference entries remain distinct from pCS1/DH5alpha MetC, the
      incompletely resolved2010 wild-type MetC preparation, tagged MetB in ER1821
      metB::aadA, and MetE in GW2531/pJG816. Plant component assays and Salmonella
      RidA evidence are not assigned to E. coli.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All eight equations balance. RHEA:43021 + RHEA:40668 + RHEA:40672 sum to
      RHEA:13966; isolated component membership is distinguished from overall catalysis.
      A native RXN-15127 wrong RHEA:18614 cross-reference is rejected using its participants
      and the independently verified RHEA:40672 equation.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All seven source component reactions, eight complete balanced equations
      including the aggregate, 31 material roles, three component-to-aggregate relations,
      six material handoffs, eight pathway memberships and exact protein mappings
      are covered. The aggregate is not an extra sequential conversion. Source-scoped
      cofactor and optional RidA annotations retain their evidence tier; database-only
      regulation and side reactions are not promoted to new physiological claims.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Exact native assertions, reference annotations, preparation-specific primary
      measurements and unresolved physiological interpretation remain distinct.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:HOMOSER-METSYN-PWY
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: All eight equations balance. RHEA:43021 + RHEA:40668 + RHEA:40672 sum to
    RHEA:13966; isolated component membership is distinguished from overall catalysis.
    A native RXN-15127 wrong RHEA:18614 cross-reference is rejected using its participants
    and the independently verified RHEA:40672 equation.
  evidence_ids:
  - native
  dimensions:
  - name: taxon_condition
    value: E. coli reference entries remain distinct from pCS1/DH5alpha MetC, the
      incompletely resolved2010 wild-type MetC preparation, tagged MetB in ER1821
      metB::aadA, and MetE in GW2531/pJG816. Plant component assays and Salmonella
      RidA evidence are not assigned to E. coli.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All eight equations balance. RHEA:43021 + RHEA:40668 + RHEA:40672 sum to
      RHEA:13966; isolated component membership is distinguished from overall catalysis.
      A native RXN-15127 wrong RHEA:18614 cross-reference is rejected using its participants
      and the independently verified RHEA:40672 equation.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All seven source component reactions, eight complete balanced equations
      including the aggregate, 31 material roles, three component-to-aggregate relations,
      six material handoffs, eight pathway memberships and exact protein mappings
      are covered. The aggregate is not an extra sequential conversion. Source-scoped
      cofactor and optional RidA annotations retain their evidence tier; database-only
      regulation and side reactions are not promoted to new physiological claims.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Exact native assertions, reference annotations, preparation-specific primary
      measurements and unresolved physiological interpretation remain distinct.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:HOMOSER-METSYN-PWY
- assessment_id: causality
  area: evidence
  topic: Catalytic and regulatory evidence
  outcome: supported
  summary: MetC PLP spectrum and overall homocysteine-release assay, tagged MetB condensation
    and cysteine substrate inhibition, and MetE forward turnover and GSSG-dependent
    inactivation support the qualified edges. Coupling enzymes and magnesium assay
    supplementation are not net participants or inferred physiological cofactors.
  evidence_ids:
  - primary
  - identity
  dimensions:
  - name: taxon_condition
    value: E. coli reference entries remain distinct from pCS1/DH5alpha MetC, the
      incompletely resolved2010 wild-type MetC preparation, tagged MetB in ER1821
      metB::aadA, and MetE in GW2531/pJG816. Plant component assays and Salmonella
      RidA evidence are not assigned to E. coli.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All eight equations balance. RHEA:43021 + RHEA:40668 + RHEA:40672 sum to
      RHEA:13966; isolated component membership is distinguished from overall catalysis.
      A native RXN-15127 wrong RHEA:18614 cross-reference is rejected using its participants
      and the independently verified RHEA:40672 equation.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All seven source component reactions, eight complete balanced equations
      including the aggregate, 31 material roles, three component-to-aggregate relations,
      six material handoffs, eight pathway memberships and exact protein mappings
      are covered. The aggregate is not an extra sequential conversion. Source-scoped
      cofactor and optional RidA annotations retain their evidence tier; database-only
      regulation and side reactions are not promoted to new physiological claims.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Exact native assertions, reference annotations, preparation-specific primary
      measurements and unresolved physiological interpretation remain distinct.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:HOMOSER-METSYN-PWY
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All seven source component reactions, eight complete balanced equations
    including the aggregate, 31 material roles, three component-to-aggregate relations,
    six material handoffs, eight pathway memberships and exact protein mappings are
    covered. The aggregate is not an extra sequential conversion. Source-scoped cofactor
    and optional RidA annotations retain their evidence tier; database-only regulation
    and side reactions are not promoted to new physiological claims.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: E. coli reference entries remain distinct from pCS1/DH5alpha MetC, the
      incompletely resolved2010 wild-type MetC preparation, tagged MetB in ER1821
      metB::aadA, and MetE in GW2531/pJG816. Plant component assays and Salmonella
      RidA evidence are not assigned to E. coli.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All eight equations balance. RHEA:43021 + RHEA:40668 + RHEA:40672 sum to
      RHEA:13966; isolated component membership is distinguished from overall catalysis.
      A native RXN-15127 wrong RHEA:18614 cross-reference is rejected using its participants
      and the independently verified RHEA:40672 equation.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All seven source component reactions, eight complete balanced equations
      including the aggregate, 31 material roles, three component-to-aggregate relations,
      six material handoffs, eight pathway memberships and exact protein mappings
      are covered. The aggregate is not an extra sequential conversion. Source-scoped
      cofactor and optional RidA annotations retain their evidence tier; database-only
      regulation and side reactions are not promoted to new physiological claims.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Exact native assertions, reference annotations, preparation-specific primary
      measurements and unresolved physiological interpretation remain distinct.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:HOMOSER-METSYN-PWY
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: Plant isolated-step evidence and Salmonella RidA coupling cannot establish
    E. coli catalysis. Historical hexamer/current tetramer disagreement is unresolved.
    Full MetA/MetH methods and some historical construct details are unavailable.
    Cys645 glutathionylation supports condition-specific inactivation; the sole in-vivo
    oxidation route and atomic occlusion remain unestablished.
  evidence_ids:
  - boundaries
  - primary
  dimensions:
  - name: taxon_condition
    value: E. coli reference entries remain distinct from pCS1/DH5alpha MetC, the
      incompletely resolved2010 wild-type MetC preparation, tagged MetB in ER1821
      metB::aadA, and MetE in GW2531/pJG816. Plant component assays and Salmonella
      RidA evidence are not assigned to E. coli.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All eight equations balance. RHEA:43021 + RHEA:40668 + RHEA:40672 sum to
      RHEA:13966; isolated component membership is distinguished from overall catalysis.
      A native RXN-15127 wrong RHEA:18614 cross-reference is rejected using its participants
      and the independently verified RHEA:40672 equation.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All seven source component reactions, eight complete balanced equations
      including the aggregate, 31 material roles, three component-to-aggregate relations,
      six material handoffs, eight pathway memberships and exact protein mappings
      are covered. The aggregate is not an extra sequential conversion. Source-scoped
      cofactor and optional RidA annotations retain their evidence tier; database-only
      regulation and side reactions are not promoted to new physiological claims.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Exact native assertions, reference annotations, preparation-specific primary
      measurements and unresolved physiological interpretation remain distinct.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:HOMOSER-METSYN-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:HOMOSER-METSYN-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Primary complete MetA and MetH forward-turnover methods remain unavailable in the
  bounded acquisition. Their catalytic assignments remain database-scoped, not claimed
  as newly inspected primary assays.
- Native background swaps cobalamin-dependent/independent EC labels; exact Rhea and
  protein identities take precedence.
- RXN-15127 has an erroneous Rhea18614 xref; native participants and verified Rhea40672
  support the retained chemistry.
- Plant ENZRXN-19701 does not establish E. coli isolated-component catalysis; Salmonella
  ENZRXN-22417/CPLX-8807 does not establish obligatory E. coli RidA coupling.
- Historical MetC hexamer versus current tetramer descriptions remain unresolved;
  neither crystal symmetry nor assay coupling establishes a physiological assembly.
- MetH native folate class is broader than this monoglutamate branch; no exact chemical-class
  mapping is invented.
- Complete historical assay construct sequences and some referenced purification details
  remain unresolved. MetE M87625.1 differs from current P25665 at V363/L363; Cys645
  maps exactly.
- MetE in-vitro GSSG inhibition is established for the stated preparation; the in-vivo
  oxidation route and structural consequences are not established by those assays.
- Additional database-only regulation and side reactions are not promoted to new physiological
  causal claims.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected microbial records were held unchanged during the required full suite.
  Two MetaCyc identities were added from their independently inspected native frames;
  all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
