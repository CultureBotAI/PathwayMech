# Scientific self-review of bacterial cobalamin nucleotide-loop causal graph

- Review: 20261210T231242Z-cobalamin-ecoli-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T22:03:38Z
- Finished UTC: 2026-12-10T23:12:42Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Three balanced reactions have 31 evidence-bearing edges, with fourteen material roles, two intermediate handoffs, pathway memberships and five qualified experimental protein-use edges. Native K12 annotations remain distinct from Salmonella terminal-step physiology and engineered or mixed-species preparations.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 358e137ba8d8f1fbbbeb9c2a54de5cb2e3c171fd.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-5509 | data/pathways/adenosylcobalamin-biosynthesis-from-adenosylcobinamide-gdp-i.yaml | maintained | adenosylcobalamin biosynthesis from adenosylcobinamide-GDP I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY-5509 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-5509 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-5509 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-5509 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY-5509 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY-5509 | ========== 8252 passed, 3 skipped, 12 warnings in 4163.06s (1:09:23) =========== |
| just lint | passed | True | MetaCyc:PWY-5509 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY-5509 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY-5509 | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch16/kgx | passed | True | MetaCyc:PWY-5509 | All 31 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY-5509 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:PWY-5509.

K12 reference identities are separated from metE-defective historical indicator strains, BL21-derived membrane EcCobS, MG1655 SIMPLExCobS and affinity-purified engineered system proteins. W3110/W3310 source conflict and complete-sequence uncertainties remain explicit. P52086-linked 6E4B has author/PISA dimer assignment with experimental_support none, not a solution assembly measurement.

### Complete material chemistry

graph: supported. Targets: MetaCyc:PWY-5509.

All three issued reactions retain their exact balanced directed chemistry and fourteen coefficients. CobT assembly assignment, CobS magnesium and CobC activity retain their source evidence tiers. A source-specific CobC cytosol annotation is added without inferring reaction compartmentation.

### Catalytic and regulatory evidence

evidence: supported. Targets: MetaCyc:PWY-5509.

K12 cobS disruption supports salvage contribution. BL21 membrane fractions support coupled synthesis with Salmonella CobU and Vibrio CobC. Engineered CobS deletion/complementation and MG1655 CobT/CobC use support bounded system-level activity. Salmonella experiments support phosphorylated ribazole and terminal phosphate handoff with cyanation and preparation limits retained.

### Bidirectional source coverage

completeness: supported. Targets: MetaCyc:PWY-5509.

Three reactions, fourteen balanced material roles, three pathway memberships, two handoffs, source-qualified assembly and cofactor relations, CobC protein location and five preparation-qualified primary edges are represented. Upstream corrinoid uptake/activation, de novo corrin synthesis, unphosphorylated ribazole, FMN hydrolysis and cobamide remodeling remain outside this route.

### Unresolved experimental scope

evidence: unknown. Targets: MetaCyc:PWY-5509.

No isolated native K12 three-enzyme flux or terminal-step timing is claimed. Mixed-species cyanated products do not identify every native upper ligand. Supplement NMN/substrate/product and CobC[4] labels conflict with exact chemistry; calculated thermodynamics is not a kinetic measurement. Salmonella CobS/CobC association and CobC FMN dephosphorylation are outside the maintained K12 canonical route. Original 1995 PDF bytes and full 2005 topology Methods remain unavailable.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-5509.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:PWY-5509 exact native frames; retained PathBank assertions; Rhea142; ChEBI255; Exact native reaction/fact fields, independent ionic formulas and charge balance. | supports | All three issued reactions retain their exact balanced directed chemistry and fourteen coefficients. CobT assembly assignment, CobS magnesium and CobC activity retain their source evidence tiers. A source-specific CobC cytosol annotation is added without inferring reaction compartmentation. |
| identity | UniProtKB:P36562,P36561,P52086; exact native MetaCyc protein frames; RCSB6E4B assembly/entity records; Exact source identifiers, versions, component coefficients, reciprocal mappings and preparation qualifiers. | supports | K12 reference identities are separated from metE-defective historical indicator strains, BL21-derived membrane EcCobS, MG1655 SIMPLExCobS and affinity-purified engineered system proteins. W3110/W3310 source conflict and complete-sequence uncertainties remain explicit. P52086-linked 6E4B has author/PISA dimer assignment with experimental_support none, not a solution assembly measurement. |
| primary | PMID:7592411; PMID:10518530; PMID:17209023; PMID:31609521; PMID:34031037; PMID:37620358; PMID:35012330; PMID:42120943; DOI:10.1038/s41467-023-40932-4; Claim-specific primary Methods, Results, tables and selected original figure pixels; 1995 publisher-PDF derived text; 2019 original Wiley TDM PDF printed94/98; 2023 supplement Tables1/2 and Figure9. | supports | K12 cobS disruption supports salvage contribution. BL21 membrane fractions support coupled synthesis with Salmonella CobU and Vibrio CobC. Engineered CobS deletion/complementation and MG1655 CobT/CobC use support bounded system-level activity. Salmonella experiments support phosphorylated ribazole and terminal phosphate handoff with cyanation and preparation limits retained. |
| boundaries | PMID:7592411; PMID:10518530; PMID:17209023; PMID:31609521; PMID:34031037; PMID:37620358; PMID:35012330; PMID:42120943; DOI:10.1038/s41467-023-40932-4; original source annotations; Actual constructs, assay conditions, original conflicting statements and evidence-access limits. | supports | No isolated native K12 three-enzyme flux or terminal-step timing is claimed. Mixed-species cyanated products do not identify every native upper ligand. Supplement NMN/substrate/product and CobC[4] labels conflict with exact chemistry; calculated thermodynamics is not a kinetic measurement. Salmonella CobS/CobC association and CobC FMN dephosphorylation are outside the maintained K12 canonical route. Original 1995 PDF bytes and full 2005 topology Methods remain unavailable. |
| projection | data/pathways/adenosylcobalamin-biosynthesis-from-adenosylcobinamide-gdp-i.yaml; pages/records/MetaCyc_PWY-5509.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 31 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/cobalamin-ecoli-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Historical K-12 source has W3110/W3310 and sequence conflicts; no complete sequence equivalence is asserted.
- BL21 membrane assay is mixed-species and coupled; cyanation limits direct upper-ligand identification.
- 2023 system does not establish isolated CobC kinetics or native terminal-step physiology; supplement naming conflicts and thermodynamic values are not silently corrected as experimental measurements.
- 1995 paper is selected derived PDF text, not retained original bytes; 2005 topology paper abstract only.
- 6E4B author/PISA dimer has experimental_support none; 2022 Salmonella association and 2026 FMN hydrolysis do not establish a K-12 canonical complex or reaction.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected microbial records were held unchanged during the required full suite. Four MetaCyc identities, one UniProt identity and two Rhea identities were added from independently inspected native sources and pinned ontology; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T231242Z-cobalamin-ecoli-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of bacterial cobalamin nucleotide-loop causal graph
started_at: '2026-12-10T22:03:38Z'
finished_at: '2026-12-10T23:12:42Z'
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
summary: Three balanced reactions have 31 evidence-bearing edges, with fourteen material
  roles, two intermediate handoffs, pathway memberships and five qualified experimental
  protein-use edges. Native K12 annotations remain distinct from Salmonella terminal-step
  physiology and engineered or mixed-species preparations.
source:
  git_revision: 358e137ba8d8f1fbbbeb9c2a54de5cb2e3c171fd
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 9f83c5b114091ede47136d190133c0cd5f108fdf31f7344a87a01d986271401c
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 0ba098355a8b1626eac223ee82176f5bade451852be8498dbf498f8107f00205
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 265b6880f4bf44d70804f7ce929029b3fe80ad1e6d9d4be38ef58f196ff0af76
    role: context
  - path: data/pathways/adenosylcobalamin-biosynthesis-from-adenosylcobinamide-gdp-i.yaml
    sha256: 28ccecda82ced558bb2c02913508e89f323313c45bc091f1c021abd2cdd4c62d
    role: target
  - path: research/causal_graphs/2026-12-10/cobalamin-ecoli-sources.json
    sha256: 36821c498c16fea3b8f465b923074afdc5c5411a26bddca902d5008ef7745472
    role: context
  - path: research/causal_graphs/2026-12-10/sixteenth-batch-authority-additions.json
    sha256: 111b5ade2e34223c49c91f1e8af20f4a61458964a4cf484cb9dedf033883e408
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY-5509
  path: data/pathways/adenosylcobalamin-biosynthesis-from-adenosylcobinamide-gdp-i.yaml
  label: adenosylcobalamin biosynthesis from adenosylcobinamide-GDP I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/adenosylcobalamin-biosynthesis-from-adenosylcobinamide-gdp-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-5509
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5509
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5509
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5509
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5509
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5509
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 4163.06s (1:09:23) ===========
  target_ids:
  - MetaCyc:PWY-5509
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY-5509
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY-5509
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - MetaCyc:PWY-5509
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch16/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch16/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 31 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY-5509
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-5509
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:PWY-5509 exact native frames; retained PathBank assertions; Rhea142;
    ChEBI255
  locator: Exact native reaction/fact fields, independent ionic formulas and charge
    balance.
  summary: All three issued reactions retain their exact balanced directed chemistry
    and fourteen coefficients. CobT assembly assignment, CobS magnesium and CobC activity
    retain their source evidence tiers. A source-specific CobC cytosol annotation
    is added without inferring reaction compartmentation.
  accessed_at: '2026-12-10T23:12:42Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P36562,P36561,P52086; exact native MetaCyc protein frames;
    RCSB6E4B assembly/entity records
  locator: Exact source identifiers, versions, component coefficients, reciprocal
    mappings and preparation qualifiers.
  summary: K12 reference identities are separated from metE-defective historical indicator
    strains, BL21-derived membrane EcCobS, MG1655 SIMPLExCobS and affinity-purified
    engineered system proteins. W3110/W3310 source conflict and complete-sequence
    uncertainties remain explicit. P52086-linked 6E4B has author/PISA dimer assignment
    with experimental_support none, not a solution assembly measurement.
  accessed_at: '2026-12-10T23:12:42Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:7592411; PMID:10518530; PMID:17209023; PMID:31609521; PMID:34031037;
    PMID:37620358; PMID:35012330; PMID:42120943; DOI:10.1038/s41467-023-40932-4
  locator: Claim-specific primary Methods, Results, tables and selected original figure
    pixels; 1995 publisher-PDF derived text; 2019 original Wiley TDM PDF printed94/98;
    2023 supplement Tables1/2 and Figure9.
  summary: K12 cobS disruption supports salvage contribution. BL21 membrane fractions
    support coupled synthesis with Salmonella CobU and Vibrio CobC. Engineered CobS
    deletion/complementation and MG1655 CobT/CobC use support bounded system-level
    activity. Salmonella experiments support phosphorylated ribazole and terminal
    phosphate handoff with cyanation and preparation limits retained.
  accessed_at: '2026-12-10T23:12:42Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PMID:7592411; PMID:10518530; PMID:17209023; PMID:31609521; PMID:34031037;
    PMID:37620358; PMID:35012330; PMID:42120943; DOI:10.1038/s41467-023-40932-4; original
    source annotations
  locator: Actual constructs, assay conditions, original conflicting statements and
    evidence-access limits.
  summary: No isolated native K12 three-enzyme flux or terminal-step timing is claimed.
    Mixed-species cyanated products do not identify every native upper ligand. Supplement
    NMN/substrate/product and CobC[4] labels conflict with exact chemistry; calculated
    thermodynamics is not a kinetic measurement. Salmonella CobS/CobC association
    and CobC FMN dephosphorylation are outside the maintained K12 canonical route.
    Original 1995 PDF bytes and full 2005 topology Methods remain unavailable.
  accessed_at: '2026-12-10T23:12:42Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/adenosylcobalamin-biosynthesis-from-adenosylcobinamide-gdp-i.yaml;
    pages/records/MetaCyc_PWY-5509.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-10T23:12:42Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 31 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/cobalamin-ecoli-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-10T23:12:42Z'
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
  summary: K12 reference identities are separated from metE-defective historical indicator
    strains, BL21-derived membrane EcCobS, MG1655 SIMPLExCobS and affinity-purified
    engineered system proteins. W3110/W3310 source conflict and complete-sequence
    uncertainties remain explicit. P52086-linked 6E4B has author/PISA dimer assignment
    with experimental_support none, not a solution assembly measurement.
  evidence_ids:
  - identity
  - primary
  dimensions:
  - name: taxon_condition
    value: E. coli K12 reference annotations are distinguished from BL21, engineered
      MG1655 and Salmonella LT2-derived assays. Exact historical sequence equivalence,
      native quaternary occupancy and assay-host localization are not inferred.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All three issued reactions retain their exact balanced directed chemistry
      and fourteen coefficients. CobT assembly assignment, CobS magnesium and CobC
      activity retain their source evidence tiers. A source-specific CobC cytosol
      annotation is added without inferring reaction compartmentation.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Three reactions, fourteen balanced material roles, three pathway memberships,
      two handoffs, source-qualified assembly and cofactor relations, CobC protein
      location and five preparation-qualified primary edges are represented. Upstream
      corrinoid uptake/activation, de novo corrin synthesis, unphosphorylated ribazole,
      FMN hydrolysis and cobamide remodeling remain outside this route.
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
  - MetaCyc:PWY-5509
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: All three issued reactions retain their exact balanced directed chemistry
    and fourteen coefficients. CobT assembly assignment, CobS magnesium and CobC activity
    retain their source evidence tiers. A source-specific CobC cytosol annotation
    is added without inferring reaction compartmentation.
  evidence_ids:
  - native
  dimensions:
  - name: taxon_condition
    value: E. coli K12 reference annotations are distinguished from BL21, engineered
      MG1655 and Salmonella LT2-derived assays. Exact historical sequence equivalence,
      native quaternary occupancy and assay-host localization are not inferred.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All three issued reactions retain their exact balanced directed chemistry
      and fourteen coefficients. CobT assembly assignment, CobS magnesium and CobC
      activity retain their source evidence tiers. A source-specific CobC cytosol
      annotation is added without inferring reaction compartmentation.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Three reactions, fourteen balanced material roles, three pathway memberships,
      two handoffs, source-qualified assembly and cofactor relations, CobC protein
      location and five preparation-qualified primary edges are represented. Upstream
      corrinoid uptake/activation, de novo corrin synthesis, unphosphorylated ribazole,
      FMN hydrolysis and cobamide remodeling remain outside this route.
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
  - MetaCyc:PWY-5509
- assessment_id: causality
  area: evidence
  topic: Catalytic and regulatory evidence
  outcome: supported
  summary: K12 cobS disruption supports salvage contribution. BL21 membrane fractions
    support coupled synthesis with Salmonella CobU and Vibrio CobC. Engineered CobS
    deletion/complementation and MG1655 CobT/CobC use support bounded system-level
    activity. Salmonella experiments support phosphorylated ribazole and terminal
    phosphate handoff with cyanation and preparation limits retained.
  evidence_ids:
  - primary
  - identity
  dimensions:
  - name: taxon_condition
    value: E. coli K12 reference annotations are distinguished from BL21, engineered
      MG1655 and Salmonella LT2-derived assays. Exact historical sequence equivalence,
      native quaternary occupancy and assay-host localization are not inferred.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All three issued reactions retain their exact balanced directed chemistry
      and fourteen coefficients. CobT assembly assignment, CobS magnesium and CobC
      activity retain their source evidence tiers. A source-specific CobC cytosol
      annotation is added without inferring reaction compartmentation.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Three reactions, fourteen balanced material roles, three pathway memberships,
      two handoffs, source-qualified assembly and cofactor relations, CobC protein
      location and five preparation-qualified primary edges are represented. Upstream
      corrinoid uptake/activation, de novo corrin synthesis, unphosphorylated ribazole,
      FMN hydrolysis and cobamide remodeling remain outside this route.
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
  - MetaCyc:PWY-5509
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: Three reactions, fourteen balanced material roles, three pathway memberships,
    two handoffs, source-qualified assembly and cofactor relations, CobC protein location
    and five preparation-qualified primary edges are represented. Upstream corrinoid
    uptake/activation, de novo corrin synthesis, unphosphorylated ribazole, FMN hydrolysis
    and cobamide remodeling remain outside this route.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: E. coli K12 reference annotations are distinguished from BL21, engineered
      MG1655 and Salmonella LT2-derived assays. Exact historical sequence equivalence,
      native quaternary occupancy and assay-host localization are not inferred.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All three issued reactions retain their exact balanced directed chemistry
      and fourteen coefficients. CobT assembly assignment, CobS magnesium and CobC
      activity retain their source evidence tiers. A source-specific CobC cytosol
      annotation is added without inferring reaction compartmentation.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Three reactions, fourteen balanced material roles, three pathway memberships,
      two handoffs, source-qualified assembly and cofactor relations, CobC protein
      location and five preparation-qualified primary edges are represented. Upstream
      corrinoid uptake/activation, de novo corrin synthesis, unphosphorylated ribazole,
      FMN hydrolysis and cobamide remodeling remain outside this route.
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
  - MetaCyc:PWY-5509
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: No isolated native K12 three-enzyme flux or terminal-step timing is claimed.
    Mixed-species cyanated products do not identify every native upper ligand. Supplement
    NMN/substrate/product and CobC[4] labels conflict with exact chemistry; calculated
    thermodynamics is not a kinetic measurement. Salmonella CobS/CobC association
    and CobC FMN dephosphorylation are outside the maintained K12 canonical route.
    Original 1995 PDF bytes and full 2005 topology Methods remain unavailable.
  evidence_ids:
  - boundaries
  - primary
  dimensions:
  - name: taxon_condition
    value: E. coli K12 reference annotations are distinguished from BL21, engineered
      MG1655 and Salmonella LT2-derived assays. Exact historical sequence equivalence,
      native quaternary occupancy and assay-host localization are not inferred.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: All three issued reactions retain their exact balanced directed chemistry
      and fourteen coefficients. CobT assembly assignment, CobS magnesium and CobC
      activity retain their source evidence tiers. A source-specific CobC cytosol
      annotation is added without inferring reaction compartmentation.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Three reactions, fourteen balanced material roles, three pathway memberships,
      two handoffs, source-qualified assembly and cofactor relations, CobC protein
      location and five preparation-qualified primary edges are represented. Upstream
      corrinoid uptake/activation, de novo corrin synthesis, unphosphorylated ribazole,
      FMN hydrolysis and cobamide remodeling remain outside this route.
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
  - MetaCyc:PWY-5509
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY-5509
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Historical K-12 source has W3110/W3310 and sequence conflicts; no complete sequence
  equivalence is asserted.
- BL21 membrane assay is mixed-species and coupled; cyanation limits direct upper-ligand
  identification.
- 2023 system does not establish isolated CobC kinetics or native terminal-step physiology;
  supplement naming conflicts and thermodynamic values are not silently corrected
  as experimental measurements.
- 1995 paper is selected derived PDF text, not retained original bytes; 2005 topology
  paper abstract only.
- 6E4B author/PISA dimer has experimental_support none; 2022 Salmonella association
  and 2026 FMN hydrolysis do not establish a K-12 canonical complex or reaction.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected microbial records were held unchanged during the required full suite.
  Four MetaCyc identities, one UniProt identity and two Rhea identities were added
  from independently inspected native sources and pinned ontology; all previous authority
  terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
