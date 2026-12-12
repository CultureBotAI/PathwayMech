# Scientific self-review of Saccharomyces cerevisiae ethanolamine Kennedy pathway

- Review: 20261212T123751Z-pe-kennedy-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T11:47:34Z
- Finished UTC: 2026-12-12T12:37:51Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

32 evidence-scoped edges connect balanced yeast phospholipid activities; experimental identity, conditional localization and source-access limits remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 93b6a65b2a96042e51118d2f07a85f08f7a55823.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-259 | data/pathways/phospholipid-biosynthesis-ii-kennedy-pathway.yaml | maintained | phospholipid biosynthesis II (Kennedy pathway) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-259 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-259 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-259 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-259 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-259 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-259 | ========== 8251 passed, 3 skipped, 12 warnings in 2478.45s (0:41:18) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-259 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-259 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-259 | All eleven original mapping pairs preserved; all unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch71/kgx | passed | True | gomodel:YeastPathways_PWY3O-259 | All 32 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-259 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_PWY3O-259.

Three exact SGD-UniProt pairs identify S288c reference proteins. Eki1 abstract-level yeast and insect-cell evidence, the E. coli GST-Ect1 fusion lacking the first two ECT1 codons, and DBY746-derived cpt1-null membrane Ept1 assays retain separate experimental identities.

### Balanced chemistry and material handoffs

graph: supported. Targets: gomodel:YeastPathways_PWY3O-259.

Three activities and fifteen material roles balance independently. Diphosphate(3-) and stereodefined PE replace broader imported forms. Two verified material connections join phosphorylation, CDP-ethanolamine synthesis and phosphatidyl transfer without implying channeling or obligatory flux.

### Catalysis, conditional regulation and localization

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-259.

Eki1 cloning/deletion evidence supports ethanolamine phosphorylation with Cki1 overlap. Ect1 complementation and purified fusion TLC assays support CDP-ethanolamine formation; the original mutant lesion was not mapped to ECT1. Ept1 membrane/micellar assays support PE synthesis, magnesium dependence, conditional phosphatidylcholine activation and CMP inhibition. The latter effects do not establish in vivo regulatory concentrations or a unique binding site.

### Source and graph coverage

completeness: supported. Targets: gomodel:YeastPathways_PWY3O-259.

All twenty-eight baseline edges have explicit dispositions. Two material connections and two preparation-scoped regulatory links yield thirty-two final edges. All twenty-four native GO-CAM facts are replayed, retaining the earlier cytosolic activity exclusion. Current protein location and cofactor annotations retain individual evidence grades.

### Remaining source and physiological limits

evidence: unknown. Targets: gomodel:YeastPathways_PWY3O-259.

Eki1 and early Ept1 cloning details remain abstract-only. Ect1 ER association is a proposal, not a demonstrated yeast location. Ept1 Golgi residence lacks an individual evidence code in the reviewed entry. Mixed-micelle effects and tested lipid species do not establish universal native regulation or all-acyl-species equivalence. Original Ept1 figures were unavailable; exact Ect1 original-page reading is recorded.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-259.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_PWY3O-259; UniProtKB:Q03764; UniProtKB:P22140; UniProtKB:P33412; RHEA:13069; RHEA:24592; RHEA:32943; PMID:10329685; PMID:2848840; PMID:8982874; PMID:1847919; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Three activities and fifteen material roles balance independently. Diphosphate(3-) and stereodefined PE replace broader imported forms. Two verified material connections join phosphorylation, CDP-ethanolamine synthesis and phosphatidyl transfer without implying channeling or obligatory flux. |
| identity | gomodel:YeastPathways_PWY3O-259; UniProtKB:Q03764; UniProtKB:P22140; UniProtKB:P33412; RHEA:13069; RHEA:24592; RHEA:32943; PMID:10329685; PMID:2848840; PMID:8982874; PMID:1847919; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Three exact SGD-UniProt pairs identify S288c reference proteins. Eki1 abstract-level yeast and insect-cell evidence, the E. coli GST-Ect1 fusion lacking the first two ECT1 codons, and DBY746-derived cpt1-null membrane Ept1 assays retain separate experimental identities. |
| primary | gomodel:YeastPathways_PWY3O-259; UniProtKB:Q03764; UniProtKB:P22140; UniProtKB:P33412; RHEA:13069; RHEA:24592; RHEA:32943; PMID:10329685; PMID:2848840; PMID:8982874; PMID:1847919; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Eki1 cloning/deletion evidence supports ethanolamine phosphorylation with Cki1 overlap. Ect1 complementation and purified fusion TLC assays support CDP-ethanolamine formation; the original mutant lesion was not mapped to ECT1. Ept1 membrane/micellar assays support PE synthesis, magnesium dependence, conditional phosphatidylcholine activation and CMP inhibition. The latter effects do not establish in vivo regulatory concentrations or a unique binding site. |
| boundaries | gomodel:YeastPathways_PWY3O-259; UniProtKB:Q03764; UniProtKB:P22140; UniProtKB:P33412; RHEA:13069; RHEA:24592; RHEA:32943; PMID:10329685; PMID:2848840; PMID:8982874; PMID:1847919; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Eki1 and early Ept1 cloning details remain abstract-only. Ect1 ER association is a proposal, not a demonstrated yeast location. Ept1 Golgi residence lacks an individual evidence code in the reviewed entry. Mixed-micelle effects and tested lipid species do not establish universal native regulation or all-acyl-species equivalence. Original Ept1 figures were unavailable; exact Ect1 original-page reading is recorded. |
| projection | data/pathways/phospholipid-biosynthesis-ii-kennedy-pathway.yaml; pages/records/gomodel_YeastPathways_PWY3O-259.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 32 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/pe-kennedy-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Eki1 and early Ept1 cloning details remain abstract-only. Ect1 ER association is a proposal, not a demonstrated yeast location. Ept1 Golgi residence lacks an individual evidence code in the reviewed entry. Mixed-micelle effects and tested lipid species do not establish universal native regulation or all-acyl-species equivalence. Original Ept1 figures were unavailable; exact Ect1 original-page reading is recorded.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Their 119 edges include 57 balanced material roles and ten exact material connections. Twelve activities balance independently; eleven original mapping identities retain refreshed locators. All 117 baseline edges have explicit dispositions. Four Psd assertions are quarantined. The final PC methylation proton, weaker Opi3 first-step activity and conditional Ept1 activation/inhibition are supported with distinct chemical and experimental scopes. Shared evidence-list aliases and stale source-hash locators were corrected before application.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T123751Z-pe-kennedy-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Saccharomyces cerevisiae ethanolamine Kennedy pathway
started_at: '2026-12-12T11:47:34Z'
finished_at: '2026-12-12T12:37:51Z'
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
summary: 32 evidence-scoped edges connect balanced yeast phospholipid activities;
  experimental identity, conditional localization and source-access limits remain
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
  - path: data/pathways/phospholipid-biosynthesis-ii-kennedy-pathway.yaml
    sha256: c0412c607f8dbf81303f4bdf73685db0bdca1925be6fa1238aa2e95f0bccb1a7
    role: target
  - path: research/causal_graphs/2026-12-10/pe-kennedy-yeast-sources.json
    sha256: e499eb68c4b2e03897a8e08cd061553a996add69f6720c9cc723d629f1015e20
    role: context
  - path: research/causal_graphs/2026-12-10/seventy-first-batch-authority-additions.json
    sha256: fb345a73037ea53de714cf857127a45ee25556068fa04c2412257b94ac275777
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY3O-259
  path: data/pathways/phospholipid-biosynthesis-ii-kennedy-pathway.yaml
  label: phospholipid biosynthesis II (Kennedy pathway)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/phospholipid-biosynthesis-ii-kennedy-pathway.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-259
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-259
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-259
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-259
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-259
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-259
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2478.45s (0:41:18) ===========
  target_ids:
  - gomodel:YeastPathways_PWY3O-259
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY3O-259
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWY3O-259
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All eleven original mapping pairs preserved; all unrelated parsed export
    rows preserved.
  target_ids:
  - gomodel:YeastPathways_PWY3O-259
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch71/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch71/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 32 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWY3O-259
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-259
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_PWY3O-259; UniProtKB:Q03764; UniProtKB:P22140;
    UniProtKB:P33412; RHEA:13069; RHEA:24592; RHEA:32943; PMID:10329685; PMID:2848840;
    PMID:8982874; PMID:1847919
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Three activities and fifteen material roles balance independently. Diphosphate(3-)
    and stereodefined PE replace broader imported forms. Two verified material connections
    join phosphorylation, CDP-ethanolamine synthesis and phosphatidyl transfer without
    implying channeling or obligatory flux.
  accessed_at: '2026-12-12T12:37:51Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: gomodel:YeastPathways_PWY3O-259; UniProtKB:Q03764; UniProtKB:P22140;
    UniProtKB:P33412; RHEA:13069; RHEA:24592; RHEA:32943; PMID:10329685; PMID:2848840;
    PMID:8982874; PMID:1847919
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Three exact SGD-UniProt pairs identify S288c reference proteins. Eki1 abstract-level
    yeast and insect-cell evidence, the E. coli GST-Ect1 fusion lacking the first
    two ECT1 codons, and DBY746-derived cpt1-null membrane Ept1 assays retain separate
    experimental identities.
  accessed_at: '2026-12-12T12:37:51Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: gomodel:YeastPathways_PWY3O-259; UniProtKB:Q03764; UniProtKB:P22140;
    UniProtKB:P33412; RHEA:13069; RHEA:24592; RHEA:32943; PMID:10329685; PMID:2848840;
    PMID:8982874; PMID:1847919
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Eki1 cloning/deletion evidence supports ethanolamine phosphorylation with
    Cki1 overlap. Ect1 complementation and purified fusion TLC assays support CDP-ethanolamine
    formation; the original mutant lesion was not mapped to ECT1. Ept1 membrane/micellar
    assays support PE synthesis, magnesium dependence, conditional phosphatidylcholine
    activation and CMP inhibition. The latter effects do not establish in vivo regulatory
    concentrations or a unique binding site.
  accessed_at: '2026-12-12T12:37:51Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: gomodel:YeastPathways_PWY3O-259; UniProtKB:Q03764; UniProtKB:P22140;
    UniProtKB:P33412; RHEA:13069; RHEA:24592; RHEA:32943; PMID:10329685; PMID:2848840;
    PMID:8982874; PMID:1847919
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Eki1 and early Ept1 cloning details remain abstract-only. Ect1 ER association
    is a proposal, not a demonstrated yeast location. Ept1 Golgi residence lacks an
    individual evidence code in the reviewed entry. Mixed-micelle effects and tested
    lipid species do not establish universal native regulation or all-acyl-species
    equivalence. Original Ept1 figures were unavailable; exact Ect1 original-page
    reading is recorded.
  accessed_at: '2026-12-12T12:37:51Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/phospholipid-biosynthesis-ii-kennedy-pathway.yaml; pages/records/gomodel_YeastPathways_PWY3O-259.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T12:37:51Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 32 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/pe-kennedy-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T12:37:51Z'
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
  summary: Three exact SGD-UniProt pairs identify S288c reference proteins. Eki1 abstract-level
    yeast and insect-cell evidence, the E. coli GST-Ect1 fusion lacking the first
    two ECT1 codons, and DBY746-derived cpt1-null membrane Ept1 assays retain separate
    experimental identities.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY3O-259
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Three activities and fifteen material roles balance independently. Diphosphate(3-)
    and stereodefined PE replace broader imported forms. Two verified material connections
    join phosphorylation, CDP-ethanolamine synthesis and phosphatidyl transfer without
    implying channeling or obligatory flux.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_PWY3O-259
- assessment_id: causality
  area: evidence
  topic: Catalysis, conditional regulation and localization
  outcome: supported
  summary: Eki1 cloning/deletion evidence supports ethanolamine phosphorylation with
    Cki1 overlap. Ect1 complementation and purified fusion TLC assays support CDP-ethanolamine
    formation; the original mutant lesion was not mapped to ECT1. Ept1 membrane/micellar
    assays support PE synthesis, magnesium dependence, conditional phosphatidylcholine
    activation and CMP inhibition. The latter effects do not establish in vivo regulatory
    concentrations or a unique binding site.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_PWY3O-259
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All twenty-eight baseline edges have explicit dispositions. Two material
    connections and two preparation-scoped regulatory links yield thirty-two final
    edges. All twenty-four native GO-CAM facts are replayed, retaining the earlier
    cytosolic activity exclusion. Current protein location and cofactor annotations
    retain individual evidence grades.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Three exact SGD-UniProt pairs identify S288c reference proteins. Eki1 abstract-level
      yeast and insect-cell evidence, the E. coli GST-Ect1 fusion lacking the first
      two ECT1 codons, and DBY746-derived cpt1-null membrane Ept1 assays retain separate
      experimental identities.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Three activities and fifteen material roles balance independently. Diphosphate(3-)
      and stereodefined PE replace broader imported forms. Two verified material connections
      join phosphorylation, CDP-ethanolamine synthesis and phosphatidyl transfer without
      implying channeling or obligatory flux.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All twenty-eight baseline edges have explicit dispositions. Two material
      connections and two preparation-scoped regulatory links yield thirty-two final
      edges. All twenty-four native GO-CAM facts are replayed, retaining the earlier
      cytosolic activity exclusion. Current protein location and cofactor annotations
      retain individual evidence grades.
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
  - gomodel:YeastPathways_PWY3O-259
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: Eki1 and early Ept1 cloning details remain abstract-only. Ect1 ER association
    is a proposal, not a demonstrated yeast location. Ept1 Golgi residence lacks an
    individual evidence code in the reviewed entry. Mixed-micelle effects and tested
    lipid species do not establish universal native regulation or all-acyl-species
    equivalence. Original Ept1 figures were unavailable; exact Ect1 original-page
    reading is recorded.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY3O-259
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_PWY3O-259
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Eki1 and early Ept1 cloning details remain abstract-only. Ect1 ER association is
  a proposal, not a demonstrated yeast location. Ept1 Golgi residence lacks an individual
  evidence code in the reviewed entry. Mixed-micelle effects and tested lipid species
  do not establish universal native regulation or all-acyl-species equivalence. Original
  Ept1 figures were unavailable; exact Ect1 original-page reading is recorded.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Their 119 edges include
  57 balanced material roles and ten exact material connections. Twelve activities
  balance independently; eleven original mapping identities retain refreshed locators.
  All 117 baseline edges have explicit dispositions. Four Psd assertions are quarantined.
  The final PC methylation proton, weaker Opi3 first-step activity and conditional
  Ept1 activation/inhibition are supported with distinct chemical and experimental
  scopes. Shared evidence-list aliases and stale source-hash locators were corrected
  before application.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
