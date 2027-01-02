# Scientific self-review of evidence-limited bacterial class II AIR-to-IMP pathway

- Review: 20261211T231435Z-imp-bacteria-ii-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T22:14:39Z
- Finished UTC: 2026-12-11T23:14:35Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

36 edges preserve balanced source chemistry and a directly supported bacterial PurE entry reaction. Native PWY-6124 is eukaryotic in taxon scope; the downstream Treponema implementation remains unverified and is not counted as a fully supported microbial graph.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base ed50f21627c14c52154f94fa8ee0f3aa479ba498.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-6124 | data/pathways/inosine-5-phosphate-biosynthesis-ii.yaml | maintained | inosine-5'-phosphate biosynthesis II |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY-6124 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-6124 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-6124 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-6124 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY-6124 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY-6124 | ========== 8251 passed, 3 skipped, 12 warnings in 3320.47s (0:55:20) =========== |
| just lint | passed | True | MetaCyc:PWY-6124 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY-6124 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY-6124 | Four original mapping pairs retained with refreshed native locators; one exact PurH mapping added. All unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch50/kgx | passed | True | MetaCyc:PWY-6124 | All 36 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY-6124 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:PWY-6124.

Reviewed TdPurE Q73PV9 is an ATCC 35405 reference, while PDB 3RG8 does not specify donor strain. The deposited canonical 159-residue sequence matches Q73PV9; pET23a and BL21(DE3) are expression context. No other downstream Treponema protein identity is established by the selected evidence.

### Balanced chemistry and material handoffs

graph: supported. Targets: MetaCyc:PWY-6124.

Five directed net equations and 21 material roles independently balance against Rhea 142 and ChEBI 255. Four handoffs and five memberships have exact native-source and Rhea links. Formal reaction chemistry is supported; native PWY-6124 lists eukaryotic taxa, so these links alone do not establish the complete bacterial implementation.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: MetaCyc:PWY-6124.

The complete 2011 indexed primary abstract establishes TdPurE use of AIR and CO2 rather than N5-CAIR. Original 3RG8 mmCIF citation, polymer, host and assembly categories establish an octameric structural preparation. Full kinetic Methods were unavailable, and reference strain annotation is not converted into assay taxonomy. Proposed adaptation to high CO2 is not demonstrated physiological advantage.

### Source and graph coverage

completeness: unknown. Targets: MetaCyc:PWY-6124.

All 31 baseline edges have dispositions; four precedence relations become explicit material handoffs and five memberships yield 36 edges. The directly supported bacterial entry reaction is separated from downstream reaction-class assertions. The graph remains evidence-limited because native pathway taxonomy does not verify downstream Treponema enzymes or an organism-specific complete route.

### Remaining source and physiological limits

evidence: unknown. Targets: MetaCyc:PWY-6124.

Downstream bacterial catalyst identities and pathway implementation require additional inspected evidence. The native pathway source lists eukaryotes. Exact kinetic constructs and full Methods remain unavailable for TdPurE; the deposited octamer cannot substitute for every kinetic preparation. Folate-polyglutamate classes and the Rhea monoglutamate example remain distinct.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-6124.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### bacterial-downstream-evidence-gap: Downstream Treponema implementation is not established by the cited native pathway

major / open / confirmed; issue key: imp-20261211-treponema-downstream-scope.

Downstream bacterial catalyst identities and pathway implementation require additional inspected evidence. The native pathway source lists eukaryotes. Exact kinetic constructs and full Methods remain unavailable for TdPurE; the deposited octamer cannot substitute for every kinetic preparation. Folate-polyglutamate classes and the Rhea monoglutamate example remain distinct. This is an evidence and organism-scope gap, not evidence that the reactions cannot occur in Treponema.

## Recommended Actions And Acceptance Checks

### verify-bacterial-downstream-route

Inspect organism-specific genome/protein and primary biochemical evidence for the four downstream activities, then add verified identities and mechanistic evidence or revise the microbial pathway scope through native curation.

- Distinguish exact Treponema strain/protein evidence from generic reaction classes and eukaryotic native source taxonomy.
- Inspect primary methods and source identity for any claimed downstream enzyme or pathway-level evidence.
- Reassess native graph, regenerate projections, pass required checks and save a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:PWY-6124; RHEA:10792; RHEA:22628; RHEA:22629; RHEA:23920; RHEA:23921; RHEA:22192; RHEA:22193; RHEA:18445; RHEA:18447; RHEA:10794; UniProtKB:Q73PV9; PMID:21548610; MetaCyc:IMPCYCLOHYDROLASE-RXN; MetaCyc:AICARTRANSFORM-RXN; MetaCyc:AICARSYN-RXN; MetaCyc:SAICARSYN-RXN; MetaCyc:AIRCARBOXY-RXN; DOI:10.2210/pdb3rg8/pdb; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Five directed net equations and 21 material roles independently balance against Rhea 142 and ChEBI 255. Four handoffs and five memberships have exact native-source and Rhea links. Formal reaction chemistry is supported; native PWY-6124 lists eukaryotic taxa, so these links alone do not establish the complete bacterial implementation. |
| identity | MetaCyc:PWY-6124; RHEA:10792; RHEA:22628; RHEA:22629; RHEA:23920; RHEA:23921; RHEA:22192; RHEA:22193; RHEA:18445; RHEA:18447; RHEA:10794; UniProtKB:Q73PV9; PMID:21548610; MetaCyc:IMPCYCLOHYDROLASE-RXN; MetaCyc:AICARTRANSFORM-RXN; MetaCyc:AICARSYN-RXN; MetaCyc:SAICARSYN-RXN; MetaCyc:AIRCARBOXY-RXN; DOI:10.2210/pdb3rg8/pdb; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Reviewed TdPurE Q73PV9 is an ATCC 35405 reference, while PDB 3RG8 does not specify donor strain. The deposited canonical 159-residue sequence matches Q73PV9; pET23a and BL21(DE3) are expression context. No other downstream Treponema protein identity is established by the selected evidence. |
| primary | MetaCyc:PWY-6124; RHEA:10792; RHEA:22628; RHEA:22629; RHEA:23920; RHEA:23921; RHEA:22192; RHEA:22193; RHEA:18445; RHEA:18447; RHEA:10794; UniProtKB:Q73PV9; PMID:21548610; MetaCyc:IMPCYCLOHYDROLASE-RXN; MetaCyc:AICARTRANSFORM-RXN; MetaCyc:AICARSYN-RXN; MetaCyc:SAICARSYN-RXN; MetaCyc:AIRCARBOXY-RXN; DOI:10.2210/pdb3rg8/pdb; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The complete 2011 indexed primary abstract establishes TdPurE use of AIR and CO2 rather than N5-CAIR. Original 3RG8 mmCIF citation, polymer, host and assembly categories establish an octameric structural preparation. Full kinetic Methods were unavailable, and reference strain annotation is not converted into assay taxonomy. Proposed adaptation to high CO2 is not demonstrated physiological advantage. |
| boundaries | MetaCyc:PWY-6124; RHEA:10792; RHEA:22628; RHEA:22629; RHEA:23920; RHEA:23921; RHEA:22192; RHEA:22193; RHEA:18445; RHEA:18447; RHEA:10794; UniProtKB:Q73PV9; PMID:21548610; MetaCyc:IMPCYCLOHYDROLASE-RXN; MetaCyc:AICARTRANSFORM-RXN; MetaCyc:AICARSYN-RXN; MetaCyc:SAICARSYN-RXN; MetaCyc:AIRCARBOXY-RXN; DOI:10.2210/pdb3rg8/pdb; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Downstream bacterial catalyst identities and pathway implementation require additional inspected evidence. The native pathway source lists eukaryotes. Exact kinetic constructs and full Methods remain unavailable for TdPurE; the deposited octamer cannot substitute for every kinetic preparation. Folate-polyglutamate classes and the Rhea monoglutamate example remain distinct. |
| projection | data/pathways/inosine-5-phosphate-biosynthesis-ii.yaml; pages/records/MetaCyc_PWY-6124.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 36 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/imp-bacteria-ii-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Downstream bacterial catalyst identities and pathway implementation require additional inspected evidence. The native pathway source lists eukaryotes. Exact kinetic constructs and full Methods remain unavailable for TdPurE; the deposited octamer cannot substitute for every kinetic preparation. Folate-polyglutamate classes and the Rhea monoglutamate example remain distinct.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. All 75 baseline edges have explicit dispositions, producing 94 scoped edges. Eleven net equation instances and 48 material roles independently balance; nine handoffs and four conditional assembly coefficients are source-supported. Five E. coli native protein unifications distinguish reference identities from experimental strains and constructs. PurC solution-trimer versus crystal-dimer interpretations remain distinct, as do measured IMP inhibition and proposed ADP feedback. TdPurE entry chemistry is directly supported, while downstream Treponema implementation remains evidence-limited and receives a needs-curation verdict.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T231435Z-imp-bacteria-ii-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of evidence-limited bacterial class II AIR-to-IMP pathway
started_at: '2026-12-11T22:14:39Z'
finished_at: '2026-12-11T23:14:35Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent curated and reassessed this record; no independent
    or human approval is claimed.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: needs_curation
scientific_review: true
summary: 36 edges preserve balanced source chemistry and a directly supported bacterial
  PurE entry reaction. Native PWY-6124 is eukaryotic in taxon scope; the downstream
  Treponema implementation remains unverified and is not counted as a fully supported
  microbial graph.
source:
  git_revision: ed50f21627c14c52154f94fa8ee0f3aa479ba498
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: e01250707b85f64a015b9c989402b9ecdb55ed455e6bdab12f2d6b6c4e263e20
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: f3b09fb142a33d42638d2a97af510a556e010f62f413058b107936f9cec9bafd
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 6c8314bb5fb9263d71aa712bcbdbf96938ddb853fdba3f90e6407670254158cc
    role: context
  - path: data/pathways/inosine-5-phosphate-biosynthesis-ii.yaml
    sha256: dd5f960a87d174635114a0c5179078f4c9b3009a9d76809b030b65dd5756020b
    role: target
  - path: research/causal_graphs/2026-12-10/fiftieth-batch-authority-additions.json
    sha256: 4092bf9ade81e0baecce3ec111f8f170827c55a4cfa4f39d8ee837f0672d5329
    role: context
  - path: research/causal_graphs/2026-12-10/imp-bacteria-ii-sources.json
    sha256: ee4ddce92b4d69639aab2d04416abbd4016ad775747e6f2ce30da920838048d3
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY-6124
  path: data/pathways/inosine-5-phosphate-biosynthesis-ii.yaml
  label: inosine-5'-phosphate biosynthesis II
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/inosine-5-phosphate-biosynthesis-ii.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-6124
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6124
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6124
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6124
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6124
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-6124
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 3320.47s (0:55:20) ===========
  target_ids:
  - MetaCyc:PWY-6124
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY-6124
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY-6124
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Four original mapping pairs retained with refreshed native locators; one
    exact PurH mapping added. All unrelated parsed export rows preserved.
  target_ids:
  - MetaCyc:PWY-6124
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch50/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch50/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 36 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY-6124
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-6124
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:PWY-6124; RHEA:10792; RHEA:22628; RHEA:22629; RHEA:23920; RHEA:23921;
    RHEA:22192; RHEA:22193; RHEA:18445; RHEA:18447; RHEA:10794; UniProtKB:Q73PV9;
    PMID:21548610; MetaCyc:IMPCYCLOHYDROLASE-RXN; MetaCyc:AICARTRANSFORM-RXN; MetaCyc:AICARSYN-RXN;
    MetaCyc:SAICARSYN-RXN; MetaCyc:AIRCARBOXY-RXN; DOI:10.2210/pdb3rg8/pdb
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Five directed net equations and 21 material roles independently balance
    against Rhea 142 and ChEBI 255. Four handoffs and five memberships have exact
    native-source and Rhea links. Formal reaction chemistry is supported; native PWY-6124
    lists eukaryotic taxa, so these links alone do not establish the complete bacterial
    implementation.
  accessed_at: '2026-12-11T23:14:35Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc:PWY-6124; RHEA:10792; RHEA:22628; RHEA:22629; RHEA:23920; RHEA:23921;
    RHEA:22192; RHEA:22193; RHEA:18445; RHEA:18447; RHEA:10794; UniProtKB:Q73PV9;
    PMID:21548610; MetaCyc:IMPCYCLOHYDROLASE-RXN; MetaCyc:AICARTRANSFORM-RXN; MetaCyc:AICARSYN-RXN;
    MetaCyc:SAICARSYN-RXN; MetaCyc:AIRCARBOXY-RXN; DOI:10.2210/pdb3rg8/pdb
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Reviewed TdPurE Q73PV9 is an ATCC 35405 reference, while PDB 3RG8 does
    not specify donor strain. The deposited canonical 159-residue sequence matches
    Q73PV9; pET23a and BL21(DE3) are expression context. No other downstream Treponema
    protein identity is established by the selected evidence.
  accessed_at: '2026-12-11T23:14:35Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: MetaCyc:PWY-6124; RHEA:10792; RHEA:22628; RHEA:22629; RHEA:23920; RHEA:23921;
    RHEA:22192; RHEA:22193; RHEA:18445; RHEA:18447; RHEA:10794; UniProtKB:Q73PV9;
    PMID:21548610; MetaCyc:IMPCYCLOHYDROLASE-RXN; MetaCyc:AICARTRANSFORM-RXN; MetaCyc:AICARSYN-RXN;
    MetaCyc:SAICARSYN-RXN; MetaCyc:AIRCARBOXY-RXN; DOI:10.2210/pdb3rg8/pdb
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: The complete 2011 indexed primary abstract establishes TdPurE use of AIR
    and CO2 rather than N5-CAIR. Original 3RG8 mmCIF citation, polymer, host and assembly
    categories establish an octameric structural preparation. Full kinetic Methods
    were unavailable, and reference strain annotation is not converted into assay
    taxonomy. Proposed adaptation to high CO2 is not demonstrated physiological advantage.
  accessed_at: '2026-12-11T23:14:35Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: MetaCyc:PWY-6124; RHEA:10792; RHEA:22628; RHEA:22629; RHEA:23920; RHEA:23921;
    RHEA:22192; RHEA:22193; RHEA:18445; RHEA:18447; RHEA:10794; UniProtKB:Q73PV9;
    PMID:21548610; MetaCyc:IMPCYCLOHYDROLASE-RXN; MetaCyc:AICARTRANSFORM-RXN; MetaCyc:AICARSYN-RXN;
    MetaCyc:SAICARSYN-RXN; MetaCyc:AIRCARBOXY-RXN; DOI:10.2210/pdb3rg8/pdb
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Downstream bacterial catalyst identities and pathway implementation require
    additional inspected evidence. The native pathway source lists eukaryotes. Exact
    kinetic constructs and full Methods remain unavailable for TdPurE; the deposited
    octamer cannot substitute for every kinetic preparation. Folate-polyglutamate
    classes and the Rhea monoglutamate example remain distinct.
  accessed_at: '2026-12-11T23:14:35Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/inosine-5-phosphate-biosynthesis-ii.yaml; pages/records/MetaCyc_PWY-6124.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T23:14:35Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 36 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/imp-bacteria-ii-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T23:14:35Z'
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
  summary: Reviewed TdPurE Q73PV9 is an ATCC 35405 reference, while PDB 3RG8 does
    not specify donor strain. The deposited canonical 159-residue sequence matches
    Q73PV9; pET23a and BL21(DE3) are expression context. No other downstream Treponema
    protein identity is established by the selected evidence.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:PWY-6124
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Five directed net equations and 21 material roles independently balance
    against Rhea 142 and ChEBI 255. Four handoffs and five memberships have exact
    native-source and Rhea links. Formal reaction chemistry is supported; native PWY-6124
    lists eukaryotic taxa, so these links alone do not establish the complete bacterial
    implementation.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:PWY-6124
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: The complete 2011 indexed primary abstract establishes TdPurE use of AIR
    and CO2 rather than N5-CAIR. Original 3RG8 mmCIF citation, polymer, host and assembly
    categories establish an octameric structural preparation. Full kinetic Methods
    were unavailable, and reference strain annotation is not converted into assay
    taxonomy. Proposed adaptation to high CO2 is not demonstrated physiological advantage.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:PWY-6124
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: unknown
  summary: All 31 baseline edges have dispositions; four precedence relations become
    explicit material handoffs and five memberships yield 36 edges. The directly supported
    bacterial entry reaction is separated from downstream reaction-class assertions.
    The graph remains evidence-limited because native pathway taxonomy does not verify
    downstream Treponema enzymes or an organism-specific complete route.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Reviewed TdPurE Q73PV9 is an ATCC 35405 reference, while PDB 3RG8 does
      not specify donor strain. The deposited canonical 159-residue sequence matches
      Q73PV9; pET23a and BL21(DE3) are expression context. No other downstream Treponema
      protein identity is established by the selected evidence.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Five directed net equations and 21 material roles independently balance
      against Rhea 142 and ChEBI 255. Four handoffs and five memberships have exact
      native-source and Rhea links. Formal reaction chemistry is supported; native
      PWY-6124 lists eukaryotic taxa, so these links alone do not establish the complete
      bacterial implementation.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 31 baseline edges have dispositions; four precedence relations become
      explicit material handoffs and five memberships yield 36 edges. The directly
      supported bacterial entry reaction is separated from downstream reaction-class
      assertions. The graph remains evidence-limited because native pathway taxonomy
      does not verify downstream Treponema enzymes or an organism-specific complete
      route.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Primary full texts, inspected figures/scans, abstracts, original database
      assertions and inferred annotations retain their distinct scopes.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PWY-6124
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: Downstream bacterial catalyst identities and pathway implementation require
    additional inspected evidence. The native pathway source lists eukaryotes. Exact
    kinetic constructs and full Methods remain unavailable for TdPurE; the deposited
    octamer cannot substitute for every kinetic preparation. Folate-polyglutamate
    classes and the Rhea monoglutamate example remain distinct.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:PWY-6124
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY-6124
  evidence_ids:
  - projection
findings:
- finding_id: bacterial-downstream-evidence-gap
  issue_key: imp-20261211-treponema-downstream-scope
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Downstream Treponema implementation is not established by the cited native
    pathway
  description: Downstream bacterial catalyst identities and pathway implementation
    require additional inspected evidence. The native pathway source lists eukaryotes.
    Exact kinetic constructs and full Methods remain unavailable for TdPurE; the deposited
    octamer cannot substitute for every kinetic preparation. Folate-polyglutamate
    classes and the Rhea monoglutamate example remain distinct. This is an evidence
    and organism-scope gap, not evidence that the reactions cannot occur in Treponema.
  target_ids:
  - MetaCyc:PWY-6124
  field_paths:
  - taxa
  - mechanistic_edges
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  normalization_reason: A directly verified first enzyme and formally valid pathway
    chemistry do not complete the requested organism-specific causal graph.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/inosine-5-phosphate-biosynthesis-ii.yaml
    role: maintained pathway record
actions:
- action_id: verify-bacterial-downstream-route
  description: Inspect organism-specific genome/protein and primary biochemical evidence
    for the four downstream activities, then add verified identities and mechanistic
    evidence or revise the microbial pathway scope through native curation.
  finding_ids:
  - bacterial-downstream-evidence-gap
  target_ids:
  - MetaCyc:PWY-6124
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/inosine-5-phosphate-biosynthesis-ii.yaml
    role: maintained pathway record
  acceptance_checks:
  - Distinguish exact Treponema strain/protein evidence from generic reaction classes
    and eukaryotic native source taxonomy.
  - Inspect primary methods and source identity for any claimed downstream enzyme
    or pathway-level evidence.
  - Reassess native graph, regenerate projections, pass required checks and save a
    successor scientific review.
limitations:
- Agent self-review, not independent or human approval.
- Downstream bacterial catalyst identities and pathway implementation require additional
  inspected evidence. The native pathway source lists eukaryotes. Exact kinetic constructs
  and full Methods remain unavailable for TdPurE; the deposited octamer cannot substitute
  for every kinetic preparation. Folate-polyglutamate classes and the Rhea monoglutamate
  example remain distinct.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. All 75 baseline
  edges have explicit dispositions, producing 94 scoped edges. Eleven net equation
  instances and 48 material roles independently balance; nine handoffs and four conditional
  assembly coefficients are source-supported. Five E. coli native protein unifications
  distinguish reference identities from experimental strains and constructs. PurC
  solution-trimer versus crystal-dimer interpretations remain distinct, as do measured
  IMP inhibition and proposed ADP feedback. TdPurE entry chemistry is directly supported,
  while downstream Treponema implementation remains evidence-limited and receives
  a needs-curation verdict.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
native_verdict: evidence_limited
```
