# N-acetylglucosamine degradation: balanced chemistry and qualified regulation

- Review: 20261210T122028Z-nag-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T11:40:37Z
- Finished UTC: 2026-12-10T12:20:28Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The two-reaction graph has complete balanced material accounting and primary NagA/NagB activity evidence. Anomer differences, alternative metal reconstitutions, native enzyme fractions and altered Ser1-NagB regulatory assays retain their exact scope.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base beb8ed6432ecfbc931b13b23f33b9642799c037d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:GLUAMCAT-PWY | data/pathways/n-acetylglucosamine-degradation-i.yaml | maintained | N-acetylglucosamine degradation I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:GLUAMCAT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:GLUAMCAT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:GLUAMCAT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:GLUAMCAT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:GLUAMCAT-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:GLUAMCAT-PWY | ========== 8252 passed, 3 skipped, 12 warnings in 2644.80s (0:44:04) =========== |
| just lint | passed | True | MetaCyc:GLUAMCAT-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:GLUAMCAT-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:GLUAMCAT-PWY | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch4/kgx | passed | True | MetaCyc:GLUAMCAT-PWY | All 31 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:GLUAMCAT-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Pathway, molecular forms and preparation scope

identity: supported. Targets: MetaCyc:GLUAMCAT-PWY.

The exact two-step source pathway is retained; unmodified reference proteins are not equated to altered, tagged or partially modified assay preparations.

### Balanced chemistry and ordering

graph: supported. Targets: MetaCyc:GLUAMCAT-PWY.

Both normalized equations are complete, with explicit coefficients and membership. Anomer mismatch is visible in the ordering relation.

### Catalysis, regulation and metals

evidence: supported. Targets: MetaCyc:GLUAMCAT-PWY.

Edge-specific primary evidence supports qualified enzyme activity, concentration-specific inhibition and measured stimulation. Alternative metals are not simultaneous requirements; docking is not observed binding.

### Source pathway coverage

graph: supported. Targets: MetaCyc:GLUAMCAT-PWY.

All two defined pathway reactions and their material participants are represented. Missing original1997/2018 figures and unspecified donor/terminal details remain access or construct limitations rather than silently completed evidence.

### Native and generated agreement

representation: supported. Targets: MetaCyc:GLUAMCAT-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| chemistry | MetaCyc:GLUAMCAT-PWY; RHEA:22937; RHEA:12173; Complete MetaCyc22.5 pathway XML and Rhea142 native families, sides, participants and compounds; independent ChEBI255 states | supports | Both reactions balance with eight unit material coefficients. MetaCyc provides ordering and membership. Generic glucosamine-phosphate output versus alpha-specific input supports precedes, not exact-anomer handoff. |
| naga | PMID:17567047; PMID:9143339; PMID:4861885; Hall2007 original author PDF Methods/Results and original Fig1/Table1; Souza1997 primary article text Methods/Results/Fig5 caption only; White1967 all five original page scans including Tables2/4 | supports | Purified recombinant NagA activity and alternative metal reconstitutions are distinct from native K12 701 fractions. Product inhibition depends on concentrations and assay: acetate at15mM was ineffective in1967, while competitive inhibition was reported at66.7-166.7mM in1997. |
| nagb | PMID:29229699; PMID:4861885; Rodionova2018 Resultspp4-7 and Methodspp10-11 via original-PDF web extraction; White1967 original Methods and Table4 | supports | Ser1-NagB lacks native Met1 after SUMO/Ulp1 processing. NanE activation and UMP-PII activation with GlcNAc6P are measured coupled-assay effects; docking and modified-trimer occupancy are not established. Separate native fractionation supports GlcNAc6P activation. |
| identity | UniProtKB:P0AF18; UniProtKB:P0A759; UniProtKB:P0A761; MetaCyc:URIDYLYL-PII; Exact current reviewed entries and native modified-polypeptide XML; relevant sequences, catalytic/regulatory/cofactor annotations and source mapping inspected | supports | K-12 reference annotations, MG1655 source pathway and experimental preparations remain separate. URIDYLYL-PII denotes a modified polypeptide and does not assert a fully modified trimer. |
| projection | data/pathways/n-acetylglucosamine-degradation-i.yaml; pages/records/MetaCyc_GLUAMCAT-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 31 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/nag-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Acetate inhibition is condition-specific:1967 found no effect at 15 mM, while1997 used higher concentrations.
- NagA donor strain and exact recombinant termini/tag status are unspecified in the2007 paper.
- Native1967 fractions are distinguished from the altered Ser1-NagB used in 2018; exact current sequence identities were not established.
- Rodionova2018 and Souza1997 Methods/Results were read from web extraction of original article text; raw PDFs and original plots were unavailable.
- Rhea anomer-normalized chemistry is connected by pathway ordering, not an exact-anomer handoff.
- No docking geometry, physiological metal occupancy, modified-trimer occupancy or absolute regulator requirement is asserted.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- The preceding full run failed two tests: construct-specific display nodes were omitted from a graph-test expectation, and ten source-mapping paths were stale. The expectation was corrected without weakening base-node coverage, SSSOM was regenerated, and all 85 focused tests passed. The complete combined suite recorded here subsequently passed.
- Shared authority inputs changed by exactly three independently verified Rhea additions for batch 4. Existing authority objects and all batch 3 native records remained unchanged; the source context was re-inspected and assessed before this review.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T122028Z-nag-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'N-acetylglucosamine degradation: balanced chemistry and qualified regulation'
started_at: '2026-12-10T11:40:37Z'
finished_at: '2026-12-10T12:20:28Z'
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
summary: The two-reaction graph has complete balanced material accounting and primary
  NagA/NagB activity evidence. Anomer differences, alternative metal reconstitutions,
  native enzyme fractions and altered Ser1-NagB regulatory assays retain their exact
  scope.
source:
  git_revision: beb8ed6432ecfbc931b13b23f33b9642799c037d
  state: working_tree
  inputs:
  - path: data/identifier_authorities/ontology.json
    sha256: a727033eb385343e6ae65719ac60e02ac16e79b03674d43f8cfc29cbfb3a9a95
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: b6e88c50294e15419959d3399b682987c20c3e57a6a9f30e6fe43729264614da
    role: context
  - path: data/pathways/n-acetylglucosamine-degradation-i.yaml
    sha256: 02b90f15f9fb3d1aeb1d4d4fdc7a97b952f9e6434c2d19c6ad65c54c5540813e
    role: target
  - path: research/causal_graphs/2026-12-10/nag-sources.json
    sha256: 3bdee7f97a51cc13b55c50dd20a49ea2e9edbe1031e305d8cb0001fce9b9e78a
    role: context
  - path: src/pathwaymech/schema.py
    sha256: 0763413b2174e746c8a06800e20853f79502fc03ed61ace403696fc4f396ea75
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:GLUAMCAT-PWY
  path: data/pathways/n-acetylglucosamine-degradation-i.yaml
  label: N-acetylglucosamine degradation I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/n-acetylglucosamine-degradation-i.yaml
    role: maintained scientific pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:GLUAMCAT-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:GLUAMCAT-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:GLUAMCAT-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:GLUAMCAT-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:GLUAMCAT-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:GLUAMCAT-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2644.80s (0:44:04) ===========
  target_ids:
  - MetaCyc:GLUAMCAT-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:GLUAMCAT-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:GLUAMCAT-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - MetaCyc:GLUAMCAT-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch4/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch4/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 31 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:GLUAMCAT-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:GLUAMCAT-PWY
evidence:
- evidence_id: chemistry
  kind: database
  reference: MetaCyc:GLUAMCAT-PWY; RHEA:22937; RHEA:12173
  locator: Complete MetaCyc22.5 pathway XML and Rhea142 native families, sides, participants
    and compounds; independent ChEBI255 states
  summary: Both reactions balance with eight unit material coefficients. MetaCyc provides
    ordering and membership. Generic glucosamine-phosphate output versus alpha-specific
    input supports precedes, not exact-anomer handoff.
  accessed_at: '2026-12-10T12:20:28Z'
  support: supports
- evidence_id: naga
  kind: primary_source
  reference: PMID:17567047; PMID:9143339; PMID:4861885
  locator: Hall2007 original author PDF Methods/Results and original Fig1/Table1;
    Souza1997 primary article text Methods/Results/Fig5 caption only; White1967 all
    five original page scans including Tables2/4
  summary: 'Purified recombinant NagA activity and alternative metal reconstitutions
    are distinct from native K12 701 fractions. Product inhibition depends on concentrations
    and assay: acetate at15mM was ineffective in1967, while competitive inhibition
    was reported at66.7-166.7mM in1997.'
  accessed_at: '2026-12-10T12:20:28Z'
  support: supports
- evidence_id: nagb
  kind: primary_source
  reference: PMID:29229699; PMID:4861885
  locator: Rodionova2018 Resultspp4-7 and Methodspp10-11 via original-PDF web extraction;
    White1967 original Methods and Table4
  summary: Ser1-NagB lacks native Met1 after SUMO/Ulp1 processing. NanE activation
    and UMP-PII activation with GlcNAc6P are measured coupled-assay effects; docking
    and modified-trimer occupancy are not established. Separate native fractionation
    supports GlcNAc6P activation.
  accessed_at: '2026-12-10T12:20:28Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P0AF18; UniProtKB:P0A759; UniProtKB:P0A761; MetaCyc:URIDYLYL-PII
  locator: Exact current reviewed entries and native modified-polypeptide XML; relevant
    sequences, catalytic/regulatory/cofactor annotations and source mapping inspected
  summary: K-12 reference annotations, MG1655 source pathway and experimental preparations
    remain separate. URIDYLYL-PII denotes a modified polypeptide and does not assert
    a fully modified trimer.
  accessed_at: '2026-12-10T12:20:28Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/n-acetylglucosamine-degradation-i.yaml; pages/records/MetaCyc_GLUAMCAT-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-10T12:20:28Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 31 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/nag-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-10T12:20:28Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Pathway, molecular forms and preparation scope
  summary: The exact two-step source pathway is retained; unmodified reference proteins
    are not equated to altered, tagged or partially modified assay preparations.
  evidence_ids:
  - identity
  - naga
  - nagb
  outcome: supported
  dimensions:
  - name: taxon_condition
    value: E. coli source pathway and K-12 annotations; native K12 701, recombinant
      IBPC590/BL21(DE3), and altered BW25113 Ser1-NagB assays remain distinct.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - identity
    - naga
    - nagb
  - name: source_object
    value: MetaCyc GLUAMCAT-PWY; Rhea22937/12173; exact reviewed proteins and modified
      PII object.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - identity
    - naga
    - nagb
  - name: component_role
    value: Metabolites and enzymes; alternative metal cofactors; measured regulators;
      ordering across anomer specificity.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - identity
    - naga
    - nagb
  - name: evidence_tier
    value: Exact structured-source assertions remain distinct from inspected primary
      experiments; inferred annotations are not promoted to direct measurements.
    definition: Evidence origin and strength are retained per edge.
    evidence_ids:
    - identity
    - naga
    - nagb
  target_ids:
  - MetaCyc:GLUAMCAT-PWY
- assessment_id: material
  area: graph
  topic: Balanced chemistry and ordering
  summary: Both normalized equations are complete, with explicit coefficients and
    membership. Anomer mismatch is visible in the ordering relation.
  evidence_ids:
  - chemistry
  outcome: supported
  dimensions:
  - name: taxon_condition
    value: E. coli source pathway and K-12 annotations; native K12 701, recombinant
      IBPC590/BL21(DE3), and altered BW25113 Ser1-NagB assays remain distinct.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
  - name: source_object
    value: MetaCyc GLUAMCAT-PWY; Rhea22937/12173; exact reviewed proteins and modified
      PII object.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
  - name: component_role
    value: Metabolites and enzymes; alternative metal cofactors; measured regulators;
      ordering across anomer specificity.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
  - name: evidence_tier
    value: Exact structured-source assertions remain distinct from inspected primary
      experiments; inferred annotations are not promoted to direct measurements.
    definition: Evidence origin and strength are retained per edge.
    evidence_ids:
    - chemistry
  target_ids:
  - MetaCyc:GLUAMCAT-PWY
- assessment_id: causality
  area: evidence
  topic: Catalysis, regulation and metals
  summary: Edge-specific primary evidence supports qualified enzyme activity, concentration-specific
    inhibition and measured stimulation. Alternative metals are not simultaneous requirements;
    docking is not observed binding.
  evidence_ids:
  - naga
  - nagb
  outcome: supported
  dimensions:
  - name: taxon_condition
    value: E. coli source pathway and K-12 annotations; native K12 701, recombinant
      IBPC590/BL21(DE3), and altered BW25113 Ser1-NagB assays remain distinct.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - naga
    - nagb
  - name: source_object
    value: MetaCyc GLUAMCAT-PWY; Rhea22937/12173; exact reviewed proteins and modified
      PII object.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - naga
    - nagb
  - name: component_role
    value: Metabolites and enzymes; alternative metal cofactors; measured regulators;
      ordering across anomer specificity.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - naga
    - nagb
  - name: evidence_tier
    value: Exact structured-source assertions remain distinct from inspected primary
      experiments; inferred annotations are not promoted to direct measurements.
    definition: Evidence origin and strength are retained per edge.
    evidence_ids:
    - naga
    - nagb
  target_ids:
  - MetaCyc:GLUAMCAT-PWY
- assessment_id: coverage
  area: graph
  topic: Source pathway coverage
  summary: All two defined pathway reactions and their material participants are represented.
    Missing original1997/2018 figures and unspecified donor/terminal details remain
    access or construct limitations rather than silently completed evidence.
  evidence_ids:
  - chemistry
  - naga
  - nagb
  outcome: supported
  dimensions:
  - name: taxon_condition
    value: E. coli source pathway and K-12 annotations; native K12 701, recombinant
      IBPC590/BL21(DE3), and altered BW25113 Ser1-NagB assays remain distinct.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
    - naga
    - nagb
  - name: source_object
    value: MetaCyc GLUAMCAT-PWY; Rhea22937/12173; exact reviewed proteins and modified
      PII object.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
    - naga
    - nagb
  - name: component_role
    value: Metabolites and enzymes; alternative metal cofactors; measured regulators;
      ordering across anomer specificity.
    definition: Claim scope retained in the maintained record and assessed against
      the listed sources.
    evidence_ids:
    - chemistry
    - naga
    - nagb
  - name: evidence_tier
    value: Exact structured-source assertions remain distinct from inspected primary
      experiments; inferred annotations are not promoted to direct measurements.
    definition: Evidence origin and strength are retained per edge.
    evidence_ids:
    - chemistry
    - naga
    - nagb
  target_ids:
  - MetaCyc:GLUAMCAT-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:GLUAMCAT-PWY
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Acetate inhibition is condition-specific:1967 found no effect at 15 mM, while1997
  used higher concentrations.
- NagA donor strain and exact recombinant termini/tag status are unspecified in the2007
  paper.
- Native1967 fractions are distinguished from the altered Ser1-NagB used in 2018;
  exact current sequence identities were not established.
- Rodionova2018 and Souza1997 Methods/Results were read from web extraction of original
  article text; raw PDFs and original plots were unavailable.
- Rhea anomer-normalized chemistry is connected by pathway ordering, not an exact-anomer
  handoff.
- No docking geometry, physiological metal occupancy, modified-trimer occupancy or
  absolute regulator requirement is asserted.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- 'The preceding full run failed two tests: construct-specific display nodes were
  omitted from a graph-test expectation, and ten source-mapping paths were stale.
  The expectation was corrected without weakening base-node coverage, SSSOM was regenerated,
  and all 85 focused tests passed. The complete combined suite recorded here subsequently
  passed.'
- Shared authority inputs changed by exactly three independently verified Rhea additions
  for batch 4. Existing authority objects and all batch 3 native records remained
  unchanged; the source context was re-inspected and assessed before this review.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
