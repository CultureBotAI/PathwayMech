# Scientific self-review of Saccharomyces cerevisiae DHAP-dependent phosphatidate synthesis

- Review: 20261212T123615Z-pa-dhap-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T11:47:27Z
- Finished UTC: 2026-12-12T12:36:15Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

37 evidence-scoped edges connect independently balanced phosphatidate activities; ionic chemistry, direct enzyme regulation and experimental preparation limits remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 93b6a65b2a96042e51118d2f07a85f08f7a55823.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-6407 | data/pathways/phosphatidate-biosynthesis-i-the-dihydroxyacetone-pathway.yaml | maintained | phosphatidate biosynthesis I (the dihydroxyacetone pathway) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-6407 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-6407 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-6407 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-6407 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-6407 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-6407 | ========== 8251 passed, 3 skipped, 12 warnings in 2478.45s (0:41:18) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-6407 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-6407 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-6407 | All nine original mapping pairs preserved; all unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch70/kgx | passed | True | gomodel:YeastPathways_PWY3O-6407 | All 37 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-6407 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_PWY3O-6407.

Four original SGD-UniProt pairs retain exact current-entry locators. S288c reference identity is separated from BY4742 acyltransferase overexpression, DBY746/FY1679 Ayr1 deletions, E. coli heterologous expression and partially purified N-terminal GST-Slc1.

### Balanced chemistry and material handoffs

graph: supported. Targets: gomodel:YeastPathways_PWY3O-6407.

Four activities and seventeen material roles balance independently. The incorrect Ayr1 proton product is quarantined and replaced with a supported input; its misleading display equation is corrected without changing native identity. Charged lipid forms and broader acyl-CoA chemistry retain stereochemical and tested-donor limits. Three exact material connections join the alternative entry enzymes to Ayr1 and Slc1.

### Catalysis, localization and preparation-specific regulation

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-6407.

Primary yeast extracts support dual Gpt2/Sct1 activity with distinct substrate preferences. Ayr1 deletion and heterologous expression support NADPH-dependent acyl-DHAP reduction. Partially purified GST-Slc1 supports second acylation and magnesium stimulation, while microsomal Slc1 shows no corresponding stimulation. ER and lipid-particle observations retain fractionation and construct scope.

### Source and graph coverage

completeness: supported. Targets: gomodel:YeastPathways_PWY3O-6407.

All thirty-three baseline edges have explicit dispositions: one proton output is quarantined, one corrected input and three material connections plus one activation edge yield thirty-seven final edges. All twenty-nine native GO-CAM facts are replayed, including four prior cytosolic exclusions. Seven protein-location assertions and one activity-location assertion are distinguished from compartment-specific flux.

### Remaining source and physiological limits

evidence: unknown. Targets: gomodel:YeastPathways_PWY3O-6407.

Residual microsomal PA production could reflect another reductase or bypass and remains molecularly unresolved. Later Ayr1 mitochondrial location is not proof of mitochondrial pathway flux. Partial primary text, historical abstract-only evidence and unavailable original figures limit precision. Slc1 is not the sole PA enzyme; magnesium is conditional activation, not obligatory metal occupancy.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-6407.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_PWY3O-6407; UniProtKB:P32784; UniProtKB:P33333; UniProtKB:P36148; UniProtKB:P40471; RHEA:17657; RHEA:19709; RHEA:33375; PMID:11544256; PMID:17675291; PMID:19525420; PMID:9401016; PMID:17890783; PMID:10617610; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Four activities and seventeen material roles balance independently. The incorrect Ayr1 proton product is quarantined and replaced with a supported input; its misleading display equation is corrected without changing native identity. Charged lipid forms and broader acyl-CoA chemistry retain stereochemical and tested-donor limits. Three exact material connections join the alternative entry enzymes to Ayr1 and Slc1. |
| identity | gomodel:YeastPathways_PWY3O-6407; UniProtKB:P32784; UniProtKB:P33333; UniProtKB:P36148; UniProtKB:P40471; RHEA:17657; RHEA:19709; RHEA:33375; PMID:11544256; PMID:17675291; PMID:19525420; PMID:9401016; PMID:17890783; PMID:10617610; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Four original SGD-UniProt pairs retain exact current-entry locators. S288c reference identity is separated from BY4742 acyltransferase overexpression, DBY746/FY1679 Ayr1 deletions, E. coli heterologous expression and partially purified N-terminal GST-Slc1. |
| primary | gomodel:YeastPathways_PWY3O-6407; UniProtKB:P32784; UniProtKB:P33333; UniProtKB:P36148; UniProtKB:P40471; RHEA:17657; RHEA:19709; RHEA:33375; PMID:11544256; PMID:17675291; PMID:19525420; PMID:9401016; PMID:17890783; PMID:10617610; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Primary yeast extracts support dual Gpt2/Sct1 activity with distinct substrate preferences. Ayr1 deletion and heterologous expression support NADPH-dependent acyl-DHAP reduction. Partially purified GST-Slc1 supports second acylation and magnesium stimulation, while microsomal Slc1 shows no corresponding stimulation. ER and lipid-particle observations retain fractionation and construct scope. |
| boundaries | gomodel:YeastPathways_PWY3O-6407; UniProtKB:P32784; UniProtKB:P33333; UniProtKB:P36148; UniProtKB:P40471; RHEA:17657; RHEA:19709; RHEA:33375; PMID:11544256; PMID:17675291; PMID:19525420; PMID:9401016; PMID:17890783; PMID:10617610; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Residual microsomal PA production could reflect another reductase or bypass and remains molecularly unresolved. Later Ayr1 mitochondrial location is not proof of mitochondrial pathway flux. Partial primary text, historical abstract-only evidence and unavailable original figures limit precision. Slc1 is not the sole PA enzyme; magnesium is conditional activation, not obligatory metal occupancy. |
| projection | data/pathways/phosphatidate-biosynthesis-i-the-dihydroxyacetone-pathway.yaml; pages/records/gomodel_YeastPathways_PWY3O-6407.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 37 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/pa-dhap-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Residual microsomal PA production could reflect another reductase or bypass and remains molecularly unresolved. Later Ayr1 mitochondrial location is not proof of mitochondrial pathway flux. Partial primary text, historical abstract-only evidence and unavailable original figures limit precision. Slc1 is not the sole PA enzyme; magnesium is conditional activation, not obligatory metal occupancy.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Their 89 edges include 39 balanced material roles, nine material connections, two conditional activation links and two direct inhibitory kinase links. Nine activities balance independently; nine original mapping identities retain refreshed locators. All 76 baseline edges have explicit dispositions. One contradictory proton output is quarantined and replaced by a supported input. Variable-acyl lipid chemistry, donor preferences, residual microsomal reduction and distinct experimental preparations retain separate scopes.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T123615Z-pa-dhap-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Saccharomyces cerevisiae DHAP-dependent phosphatidate
  synthesis
started_at: '2026-12-12T11:47:27Z'
finished_at: '2026-12-12T12:36:15Z'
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
summary: 37 evidence-scoped edges connect independently balanced phosphatidate activities;
  ionic chemistry, direct enzyme regulation and experimental preparation limits remain
  explicit.
source:
  git_revision: 93b6a65b2a96042e51118d2f07a85f08f7a55823
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 56e230fd409330d8013849ebaa2731cd6d2ec20ff21ca1e3d9d0bf7c4bfd11e9
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 4972360c3712ea5948699ac453dbc262c25326aeac24055339901ba76d657bc8
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 2489ce9857956a18599e8b6b2d48c49d58a4991ef574afd77c502bc272d23cbc
    role: context
  - path: data/pathways/phosphatidate-biosynthesis-i-the-dihydroxyacetone-pathway.yaml
    sha256: 35b2662bd1d5d5d15767d8e8f08e2e96d2c1bfdfa45536fb0339a5bdfb37b116
    role: target
  - path: research/causal_graphs/2026-12-10/pa-dhap-yeast-sources.json
    sha256: a0de6660a20478854eea9469c11b1572102ffddbd5d95afc6d6f4b1821a386a5
    role: context
  - path: research/causal_graphs/2026-12-10/seventieth-batch-authority-additions.json
    sha256: f723a58d443bd68a2de48249dd35c0cf46acfd1b322176d7cab0eca99ee6baf0
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY3O-6407
  path: data/pathways/phosphatidate-biosynthesis-i-the-dihydroxyacetone-pathway.yaml
  label: phosphatidate biosynthesis I (the dihydroxyacetone pathway)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/phosphatidate-biosynthesis-i-the-dihydroxyacetone-pathway.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-6407
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-6407
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-6407
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-6407
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-6407
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-6407
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2478.45s (0:41:18) ===========
  target_ids:
  - gomodel:YeastPathways_PWY3O-6407
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY3O-6407
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWY3O-6407
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All nine original mapping pairs preserved; all unrelated parsed export
    rows preserved.
  target_ids:
  - gomodel:YeastPathways_PWY3O-6407
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch70/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch70/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 37 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWY3O-6407
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-6407
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_PWY3O-6407; UniProtKB:P32784; UniProtKB:P33333;
    UniProtKB:P36148; UniProtKB:P40471; RHEA:17657; RHEA:19709; RHEA:33375; PMID:11544256;
    PMID:17675291; PMID:19525420; PMID:9401016; PMID:17890783; PMID:10617610
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Four activities and seventeen material roles balance independently. The
    incorrect Ayr1 proton product is quarantined and replaced with a supported input;
    its misleading display equation is corrected without changing native identity.
    Charged lipid forms and broader acyl-CoA chemistry retain stereochemical and tested-donor
    limits. Three exact material connections join the alternative entry enzymes to
    Ayr1 and Slc1.
  accessed_at: '2026-12-12T12:36:15Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: gomodel:YeastPathways_PWY3O-6407; UniProtKB:P32784; UniProtKB:P33333;
    UniProtKB:P36148; UniProtKB:P40471; RHEA:17657; RHEA:19709; RHEA:33375; PMID:11544256;
    PMID:17675291; PMID:19525420; PMID:9401016; PMID:17890783; PMID:10617610
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Four original SGD-UniProt pairs retain exact current-entry locators. S288c
    reference identity is separated from BY4742 acyltransferase overexpression, DBY746/FY1679
    Ayr1 deletions, E. coli heterologous expression and partially purified N-terminal
    GST-Slc1.
  accessed_at: '2026-12-12T12:36:15Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: gomodel:YeastPathways_PWY3O-6407; UniProtKB:P32784; UniProtKB:P33333;
    UniProtKB:P36148; UniProtKB:P40471; RHEA:17657; RHEA:19709; RHEA:33375; PMID:11544256;
    PMID:17675291; PMID:19525420; PMID:9401016; PMID:17890783; PMID:10617610
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Primary yeast extracts support dual Gpt2/Sct1 activity with distinct substrate
    preferences. Ayr1 deletion and heterologous expression support NADPH-dependent
    acyl-DHAP reduction. Partially purified GST-Slc1 supports second acylation and
    magnesium stimulation, while microsomal Slc1 shows no corresponding stimulation.
    ER and lipid-particle observations retain fractionation and construct scope.
  accessed_at: '2026-12-12T12:36:15Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: gomodel:YeastPathways_PWY3O-6407; UniProtKB:P32784; UniProtKB:P33333;
    UniProtKB:P36148; UniProtKB:P40471; RHEA:17657; RHEA:19709; RHEA:33375; PMID:11544256;
    PMID:17675291; PMID:19525420; PMID:9401016; PMID:17890783; PMID:10617610
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Residual microsomal PA production could reflect another reductase or bypass
    and remains molecularly unresolved. Later Ayr1 mitochondrial location is not proof
    of mitochondrial pathway flux. Partial primary text, historical abstract-only
    evidence and unavailable original figures limit precision. Slc1 is not the sole
    PA enzyme; magnesium is conditional activation, not obligatory metal occupancy.
  accessed_at: '2026-12-12T12:36:15Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/phosphatidate-biosynthesis-i-the-dihydroxyacetone-pathway.yaml;
    pages/records/gomodel_YeastPathways_PWY3O-6407.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T12:36:15Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 37 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/pa-dhap-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T12:36:15Z'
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
  summary: Four original SGD-UniProt pairs retain exact current-entry locators. S288c
    reference identity is separated from BY4742 acyltransferase overexpression, DBY746/FY1679
    Ayr1 deletions, E. coli heterologous expression and partially purified N-terminal
    GST-Slc1.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY3O-6407
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Four activities and seventeen material roles balance independently. The
    incorrect Ayr1 proton product is quarantined and replaced with a supported input;
    its misleading display equation is corrected without changing native identity.
    Charged lipid forms and broader acyl-CoA chemistry retain stereochemical and tested-donor
    limits. Three exact material connections join the alternative entry enzymes to
    Ayr1 and Slc1.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_PWY3O-6407
- assessment_id: causality
  area: evidence
  topic: Catalysis, localization and preparation-specific regulation
  outcome: supported
  summary: Primary yeast extracts support dual Gpt2/Sct1 activity with distinct substrate
    preferences. Ayr1 deletion and heterologous expression support NADPH-dependent
    acyl-DHAP reduction. Partially purified GST-Slc1 supports second acylation and
    magnesium stimulation, while microsomal Slc1 shows no corresponding stimulation.
    ER and lipid-particle observations retain fractionation and construct scope.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_PWY3O-6407
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: 'All thirty-three baseline edges have explicit dispositions: one proton
    output is quarantined, one corrected input and three material connections plus
    one activation edge yield thirty-seven final edges. All twenty-nine native GO-CAM
    facts are replayed, including four prior cytosolic exclusions. Seven protein-location
    assertions and one activity-location assertion are distinguished from compartment-specific
    flux.'
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Four original SGD-UniProt pairs retain exact current-entry locators. S288c
      reference identity is separated from BY4742 acyltransferase overexpression,
      DBY746/FY1679 Ayr1 deletions, E. coli heterologous expression and partially
      purified N-terminal GST-Slc1.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Four activities and seventeen material roles balance independently. The
      incorrect Ayr1 proton product is quarantined and replaced with a supported input;
      its misleading display equation is corrected without changing native identity.
      Charged lipid forms and broader acyl-CoA chemistry retain stereochemical and
      tested-donor limits. Three exact material connections join the alternative entry
      enzymes to Ayr1 and Slc1.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: 'All thirty-three baseline edges have explicit dispositions: one proton
      output is quarantined, one corrected input and three material connections plus
      one activation edge yield thirty-seven final edges. All twenty-nine native GO-CAM
      facts are replayed, including four prior cytosolic exclusions. Seven protein-location
      assertions and one activity-location assertion are distinguished from compartment-specific
      flux.'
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
  - gomodel:YeastPathways_PWY3O-6407
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: Residual microsomal PA production could reflect another reductase or bypass
    and remains molecularly unresolved. Later Ayr1 mitochondrial location is not proof
    of mitochondrial pathway flux. Partial primary text, historical abstract-only
    evidence and unavailable original figures limit precision. Slc1 is not the sole
    PA enzyme; magnesium is conditional activation, not obligatory metal occupancy.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY3O-6407
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_PWY3O-6407
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Residual microsomal PA production could reflect another reductase or bypass and
  remains molecularly unresolved. Later Ayr1 mitochondrial location is not proof of
  mitochondrial pathway flux. Partial primary text, historical abstract-only evidence
  and unavailable original figures limit precision. Slc1 is not the sole PA enzyme;
  magnesium is conditional activation, not obligatory metal occupancy.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Their 89 edges include 39
  balanced material roles, nine material connections, two conditional activation links
  and two direct inhibitory kinase links. Nine activities balance independently; nine
  original mapping identities retain refreshed locators. All 76 baseline edges have
  explicit dispositions. One contradictory proton output is quarantined and replaced
  by a supported input. Variable-acyl lipid chemistry, donor preferences, residual
  microsomal reduction and distinct experimental preparations retain separate scopes.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
