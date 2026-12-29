# E. coli threonine synthesis: balanced chemistry and preparation-specific catalysis and inhibition

- Review: 20261210T172556Z-threonine-ecoli-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T16:50:34Z
- Finished UTC: 2026-12-10T17:25:56Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The two-step route preserves the original endpoints with nine balanced material coefficients, two pathway memberships and one explicit intermediate handoff. Exact ThrB/ThrC annotations and five qualified primary edges separate native purified enzyme, recombinant wild-type enzyme and crude-extract measurements. Historical sequence and source-access limitations remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base f91b455b4cad8a5678ae2d976016d26700ca7fdb.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:HOMOSER-THRESYN-PWY | data/pathways/l-threonine-biosynthesis.yaml | maintained | L-threonine biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:HOMOSER-THRESYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:HOMOSER-THRESYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:HOMOSER-THRESYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:HOMOSER-THRESYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:HOMOSER-THRESYN-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:HOMOSER-THRESYN-PWY | ========== 8252 passed, 3 skipped, 12 warnings in 2101.88s (0:35:01) =========== |
| just lint | passed | True | MetaCyc:HOMOSER-THRESYN-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:HOMOSER-THRESYN-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:HOMOSER-THRESYN-PWY | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch10/kgx | passed | True | MetaCyc:HOMOSER-THRESYN-PWY | All 23 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:HOMOSER-THRESYN-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:HOMOSER-THRESYN-PWY.

Reference-entry catalytic activities, ThrB cytoplasm and ThrC PLP remain source-scoped annotations. Exact identity of the historical complete enzyme preparations was not independently established.

### Complete material chemistry

graph: supported. Targets: MetaCyc:HOMOSER-THRESYN-PWY.

Both reactions balance, including nine material roles. O-phosphohomoserine provides the material connection without establishing substrate channeling.

### Catalytic and regulatory evidence

evidence: supported. Targets: MetaCyc:HOMOSER-THRESYN-PWY.

Purified native ThrB catalysis and competitive threonine inhibition, recombinant wild-type homoserine substrate inhibition, and crude-extract ThrC catalysis and lysine inhibition of homoserine kinase support the qualified edges. PLP supplied to a crude-extract assay does not establish cofactor occupancy.

### Bidirectional source coverage

completeness: supported. Targets: MetaCyc:HOMOSER-THRESYN-PWY.

Both native pathway reactions, material participants, exact protein mappings and source annotations are accounted for. Source dimer annotations are assessed without asserting invariant cellular occupancy. The side activity toward 4-hydroxythreonine and unsupported atomic regulatory mechanisms are outside the core route.

### Unresolved experimental scope

evidence: unknown. Targets: MetaCyc:HOMOSER-THRESYN-PWY.

The seven-residue Burr N terminus agrees with processed P00547 but the low-yield eighth residue differs. Historical Huo residue numbering is unresolved; wild-type vector/tag is not assigned from mutant methods. Burr Mg spectra do not resolve enzyme versus substrate binding, and the text/caption counterions differ. Original Huo/Chassagnole figure images and Laber/companion full methods remain unavailable.

### Native and generated agreement

representation: supported. Targets: MetaCyc:HOMOSER-THRESYN-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:HOMOSER-THRESYN-PWY; HOMOSERKIN-RXN; THRESYN-RXN; RHEA:13986; RHEA:10841; ChEBI255; Original pathway, reaction, protein, complex and enzyme-reaction XML; full Rhea142 reaction-family closure; independently verified chemical formulae and charges. | supports | Both reactions balance, including nine material roles. O-phosphohomoserine provides the material connection without establishing substrate channeling. |
| identity | UniProtKB:P00547; UniProtKB:P00934; Complete reviewed JSON comments and references, exact BioCyc cross-references, relevant features and source organism. | supports | Reference-entry catalytic activities, ThrB cytoplasm and ThrC PLP remain source-scoped annotations. Exact identity of the historical complete enzyme preparations was not independently established. |
| primary | PMID:177283; PMID:8973190; PMID:11368768; Burr original eight-page PDF with Figures 1-8 and Tables 1-4; derived indexed Huo and Chassagnole main scientific text, tables and figure captions. | supports | Purified native ThrB catalysis and competitive threonine inhibition, recombinant wild-type homoserine substrate inhibition, and crude-extract ThrC catalysis and lysine inhibition of homoserine kinase support the qualified edges. PLP supplied to a crude-extract assay does not establish cofactor occupancy. |
| boundaries | Burr1976; Huo1996; Chassagnole2001; PMID:7907888; PMID:8660667; Preparation and assay methods, sequence comparison, substrate tables, kinetic interpretations and explicitly unavailable originals. | supports | The seven-residue Burr N terminus agrees with processed P00547 but the low-yield eighth residue differs. Historical Huo residue numbering is unresolved; wild-type vector/tag is not assigned from mutant methods. Burr Mg spectra do not resolve enzyme versus substrate binding, and the text/caption counterions differ. Original Huo/Chassagnole figure images and Laber/companion full methods remain unavailable. |
| projection | data/pathways/l-threonine-biosynthesis.yaml; pages/records/MetaCyc_HOMOSER-THRESYN-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 23 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/threonine-ecoli-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- No channeling or fixed assembly/cofactor occupancy.
- Native and recombinant historical sequences were not fully verified; no residue-number claims.
- Mg-binding interpretation remains unresolved and Figure 8 counterion differs from the Burr text.
- Original Huo/Chassagnole figure images and Laber full methods unavailable; derived text explicitly distinguished.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All three selected microbial records were held unchanged during the required full suite. One PathBank component identity was added from its independently inspected native pathway member; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T172556Z-threonine-ecoli-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'E. coli threonine synthesis: balanced chemistry and preparation-specific catalysis
  and inhibition'
started_at: '2026-12-10T16:50:34Z'
finished_at: '2026-12-10T17:25:56Z'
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
summary: The two-step route preserves the original endpoints with nine balanced material
  coefficients, two pathway memberships and one explicit intermediate handoff. Exact
  ThrB/ThrC annotations and five qualified primary edges separate native purified
  enzyme, recombinant wild-type enzyme and crude-extract measurements. Historical
  sequence and source-access limitations remain explicit.
source:
  git_revision: f91b455b4cad8a5678ae2d976016d26700ca7fdb
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 9f83c5b114091ede47136d190133c0cd5f108fdf31f7344a87a01d986271401c
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: d963ee557fa1f612f89e262a30c3565d5e47859b61f825fe9aa232d3409f8ea8
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: d7aa8a7fab57ab3aafba404070c5b23d99e391ee2e50023876492e8f596025fe
    role: context
  - path: data/pathways/l-threonine-biosynthesis.yaml
    sha256: 91c12a180166ec0494f3662cf878f54f9adb6582c610962d8f60c2ef1bdc4ecb
    role: target
  - path: research/causal_graphs/2026-12-10/tenth-batch-authority-additions.json
    sha256: 50a3f0fe8eba05954f7e92f8da35ab2cba29cd02182bd9895b5b02bb33ef3e73
    role: context
  - path: research/causal_graphs/2026-12-10/threonine-ecoli-sources.json
    sha256: 5f10d64e68cdfc22d7080334919dd2c8ceaed49f5d3dd482f06e7a2436030684
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:HOMOSER-THRESYN-PWY
  path: data/pathways/l-threonine-biosynthesis.yaml
  label: L-threonine biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-threonine-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:HOMOSER-THRESYN-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:HOMOSER-THRESYN-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:HOMOSER-THRESYN-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:HOMOSER-THRESYN-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:HOMOSER-THRESYN-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:HOMOSER-THRESYN-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2101.88s (0:35:01) ===========
  target_ids:
  - MetaCyc:HOMOSER-THRESYN-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:HOMOSER-THRESYN-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:HOMOSER-THRESYN-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - MetaCyc:HOMOSER-THRESYN-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch10/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch10/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 23 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:HOMOSER-THRESYN-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:HOMOSER-THRESYN-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:HOMOSER-THRESYN-PWY; HOMOSERKIN-RXN; THRESYN-RXN; RHEA:13986;
    RHEA:10841; ChEBI255
  locator: Original pathway, reaction, protein, complex and enzyme-reaction XML; full
    Rhea142 reaction-family closure; independently verified chemical formulae and
    charges.
  summary: Both reactions balance, including nine material roles. O-phosphohomoserine
    provides the material connection without establishing substrate channeling.
  accessed_at: '2026-12-10T17:25:56Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P00547; UniProtKB:P00934
  locator: Complete reviewed JSON comments and references, exact BioCyc cross-references,
    relevant features and source organism.
  summary: Reference-entry catalytic activities, ThrB cytoplasm and ThrC PLP remain
    source-scoped annotations. Exact identity of the historical complete enzyme preparations
    was not independently established.
  accessed_at: '2026-12-10T17:25:56Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:177283; PMID:8973190; PMID:11368768
  locator: Burr original eight-page PDF with Figures 1-8 and Tables 1-4; derived indexed
    Huo and Chassagnole main scientific text, tables and figure captions.
  summary: Purified native ThrB catalysis and competitive threonine inhibition, recombinant
    wild-type homoserine substrate inhibition, and crude-extract ThrC catalysis and
    lysine inhibition of homoserine kinase support the qualified edges. PLP supplied
    to a crude-extract assay does not establish cofactor occupancy.
  accessed_at: '2026-12-10T17:25:56Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: Burr1976; Huo1996; Chassagnole2001; PMID:7907888; PMID:8660667
  locator: Preparation and assay methods, sequence comparison, substrate tables, kinetic
    interpretations and explicitly unavailable originals.
  summary: The seven-residue Burr N terminus agrees with processed P00547 but the
    low-yield eighth residue differs. Historical Huo residue numbering is unresolved;
    wild-type vector/tag is not assigned from mutant methods. Burr Mg spectra do not
    resolve enzyme versus substrate binding, and the text/caption counterions differ.
    Original Huo/Chassagnole figure images and Laber/companion full methods remain
    unavailable.
  accessed_at: '2026-12-10T17:25:56Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/l-threonine-biosynthesis.yaml; pages/records/MetaCyc_HOMOSER-THRESYN-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-10T17:25:56Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 23 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/threonine-ecoli-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-10T17:25:56Z'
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
  summary: Reference-entry catalytic activities, ThrB cytoplasm and ThrC PLP remain
    source-scoped annotations. Exact identity of the historical complete enzyme preparations
    was not independently established.
  evidence_ids:
  - identity
  - primary
  dimensions:
  - name: taxon_condition
    value: E. coli reference sequences are distinct from native K12 Tir8 homoserine
      kinase, the Huo recombinant thrB preparation with unavailable companion methods,
      and the Chassagnole K12 Tir8 desalted crude extract.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Both reactions balance, including nine material roles. O-phosphohomoserine
      provides the material connection without establishing substrate channeling.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Both native pathway reactions, material participants, exact protein mappings
      and source annotations are accounted for. Source dimer annotations are assessed
      without asserting invariant cellular occupancy. The side activity toward 4-hydroxythreonine
      and unsupported atomic regulatory mechanisms are outside the core route.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, exact reference annotations, primary preparation-specific
      measurements and unresolved physiological interpretation remain distinct.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:HOMOSER-THRESYN-PWY
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: Both reactions balance, including nine material roles. O-phosphohomoserine
    provides the material connection without establishing substrate channeling.
  evidence_ids:
  - native
  dimensions:
  - name: taxon_condition
    value: E. coli reference sequences are distinct from native K12 Tir8 homoserine
      kinase, the Huo recombinant thrB preparation with unavailable companion methods,
      and the Chassagnole K12 Tir8 desalted crude extract.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Both reactions balance, including nine material roles. O-phosphohomoserine
      provides the material connection without establishing substrate channeling.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Both native pathway reactions, material participants, exact protein mappings
      and source annotations are accounted for. Source dimer annotations are assessed
      without asserting invariant cellular occupancy. The side activity toward 4-hydroxythreonine
      and unsupported atomic regulatory mechanisms are outside the core route.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, exact reference annotations, primary preparation-specific
      measurements and unresolved physiological interpretation remain distinct.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:HOMOSER-THRESYN-PWY
- assessment_id: causality
  area: evidence
  topic: Catalytic and regulatory evidence
  outcome: supported
  summary: Purified native ThrB catalysis and competitive threonine inhibition, recombinant
    wild-type homoserine substrate inhibition, and crude-extract ThrC catalysis and
    lysine inhibition of homoserine kinase support the qualified edges. PLP supplied
    to a crude-extract assay does not establish cofactor occupancy.
  evidence_ids:
  - primary
  - identity
  dimensions:
  - name: taxon_condition
    value: E. coli reference sequences are distinct from native K12 Tir8 homoserine
      kinase, the Huo recombinant thrB preparation with unavailable companion methods,
      and the Chassagnole K12 Tir8 desalted crude extract.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Both reactions balance, including nine material roles. O-phosphohomoserine
      provides the material connection without establishing substrate channeling.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Both native pathway reactions, material participants, exact protein mappings
      and source annotations are accounted for. Source dimer annotations are assessed
      without asserting invariant cellular occupancy. The side activity toward 4-hydroxythreonine
      and unsupported atomic regulatory mechanisms are outside the core route.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, exact reference annotations, primary preparation-specific
      measurements and unresolved physiological interpretation remain distinct.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:HOMOSER-THRESYN-PWY
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: Both native pathway reactions, material participants, exact protein mappings
    and source annotations are accounted for. Source dimer annotations are assessed
    without asserting invariant cellular occupancy. The side activity toward 4-hydroxythreonine
    and unsupported atomic regulatory mechanisms are outside the core route.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: E. coli reference sequences are distinct from native K12 Tir8 homoserine
      kinase, the Huo recombinant thrB preparation with unavailable companion methods,
      and the Chassagnole K12 Tir8 desalted crude extract.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Both reactions balance, including nine material roles. O-phosphohomoserine
      provides the material connection without establishing substrate channeling.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Both native pathway reactions, material participants, exact protein mappings
      and source annotations are accounted for. Source dimer annotations are assessed
      without asserting invariant cellular occupancy. The side activity toward 4-hydroxythreonine
      and unsupported atomic regulatory mechanisms are outside the core route.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, exact reference annotations, primary preparation-specific
      measurements and unresolved physiological interpretation remain distinct.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:HOMOSER-THRESYN-PWY
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: The seven-residue Burr N terminus agrees with processed P00547 but the
    low-yield eighth residue differs. Historical Huo residue numbering is unresolved;
    wild-type vector/tag is not assigned from mutant methods. Burr Mg spectra do not
    resolve enzyme versus substrate binding, and the text/caption counterions differ.
    Original Huo/Chassagnole figure images and Laber/companion full methods remain
    unavailable.
  evidence_ids:
  - boundaries
  - primary
  dimensions:
  - name: taxon_condition
    value: E. coli reference sequences are distinct from native K12 Tir8 homoserine
      kinase, the Huo recombinant thrB preparation with unavailable companion methods,
      and the Chassagnole K12 Tir8 desalted crude extract.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Both reactions balance, including nine material roles. O-phosphohomoserine
      provides the material connection without establishing substrate channeling.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Both native pathway reactions, material participants, exact protein mappings
      and source annotations are accounted for. Source dimer annotations are assessed
      without asserting invariant cellular occupancy. The side activity toward 4-hydroxythreonine
      and unsupported atomic regulatory mechanisms are outside the core route.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Native database assertions, exact reference annotations, primary preparation-specific
      measurements and unresolved physiological interpretation remain distinct.
    definition: Scope checked against the specified exact sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:HOMOSER-THRESYN-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:HOMOSER-THRESYN-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- No channeling or fixed assembly/cofactor occupancy.
- Native and recombinant historical sequences were not fully verified; no residue-number
  claims.
- Mg-binding interpretation remains unresolved and Figure 8 counterion differs from
  the Burr text.
- Original Huo/Chassagnole figure images and Laber full methods unavailable; derived
  text explicitly distinguished.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- All three selected microbial records were held unchanged during the required full
  suite. One PathBank component identity was added from its independently inspected
  native pathway member; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
