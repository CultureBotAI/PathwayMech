# Scientific self-review of Saccharomyces cerevisiae glycerol biosynthesis and inhibitory regulation

- Review: 20261212T123242Z-glycerol-synthesis-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T11:47:15Z
- Finished UTC: 2026-12-12T12:32:42Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

46 evidence-scoped edges connect four balanced glycerol activities and two directly tested inhibitory kinase links, with stereochemical and preparation limits explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 93b6a65b2a96042e51118d2f07a85f08f7a55823.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-48 | data/pathways/glycerol-biosynthesis.yaml | maintained | glycerol biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-48 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-48 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-48 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-48 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-48 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-48 | ========== 8251 passed, 3 skipped, 12 warnings in 2478.45s (0:41:18) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-48 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-48 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-48 | All nine original mapping pairs preserved; all unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch68/kgx | passed | True | gomodel:YeastPathways_PWY3O-48 | All 46 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-48 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_PWY3O-48.

Four original SGD-UniProt mapping pairs remain with refreshed locators. Two additional exact reviewed kinase identities denote Ypk1 and Snf1. W303-derived GPD physiological experiments, affinity-purified Gpd/kinase preparations and the Elm1-activated GST-Snf1 kinase domain are distinguished from complete S288c reference proteins.

### Balanced chemistry and material handoffs

graph: supported. Targets: gomodel:YeastPathways_PWY3O-48.

Four activities and eighteen material roles balance independently. The generic native glycerol-phosphate input is explicitly refined to sn-glycerol 3-phosphate using reviewed Gpp substrate annotations and Rhea66372, while the primary DL-substrate abstract does not independently resolve enantiomer kinetics. Four broad precedence edges become exact shared-metabolite connections.

### Catalysis, inhibitory phosphorylation and experimental scope

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-48.

The complete GPD physiological paper supports condition-dependent osmotic and anoxic phenotypes, overlapping complementation and Gpd2 crude-extract DHAP/NADH activity. Complete primary regulatory text supports direct inhibitory Ypk1 phosphorylation of Gpd1 Ser24 and Snf1-domain phosphorylation of Gpd2 Ser72. Phosphomimetics, Ypk2 cellular genetics and Snf1-primed Yck1 are kept distinct from those two direct links.

### Source and graph coverage

completeness: supported. Targets: gomodel:YeastPathways_PWY3O-48.

All forty-four baseline edges have explicit dispositions; two inhibitory kinase edges yield forty-six final edges. All thirty-four native facts are replayed. Independent primary evidence supports the Gpd2 process-membership fact whose native evidence annotation is absent. NADH-linked Gpd2 remains distinct from FAD-linked Gut2; native cytosolic activity facts and protein organelle annotations retain separate scope.

### Remaining source and physiological limits

evidence: unknown. Targets: gomodel:YeastPathways_PWY3O-48.

Gpp purification and later physiological sources retain abstract-only scope. Complete metal and enantiomer assays were unavailable. Original regulation-figure pixels were not obtained; printed strain/residue-label inconsistencies are excluded from exact claims. Gpd2 initiation-site uncertainty, combined NAD(P)H measurement and unidentified redox sensing remain explicit.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-48.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_PWY3O-48; UniProtKB:Q00055; UniProtKB:P41911; UniProtKB:P41277; UniProtKB:P40106; RHEA:11092; RHEA:66372; PMID:9171333; PMID:22988299; PMID:8662716; PMID:11058591; UniProtKB:P12688; UniProtKB:P06782; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Four activities and eighteen material roles balance independently. The generic native glycerol-phosphate input is explicitly refined to sn-glycerol 3-phosphate using reviewed Gpp substrate annotations and Rhea66372, while the primary DL-substrate abstract does not independently resolve enantiomer kinetics. Four broad precedence edges become exact shared-metabolite connections. |
| identity | gomodel:YeastPathways_PWY3O-48; UniProtKB:Q00055; UniProtKB:P41911; UniProtKB:P41277; UniProtKB:P40106; RHEA:11092; RHEA:66372; PMID:9171333; PMID:22988299; PMID:8662716; PMID:11058591; UniProtKB:P12688; UniProtKB:P06782; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Four original SGD-UniProt mapping pairs remain with refreshed locators. Two additional exact reviewed kinase identities denote Ypk1 and Snf1. W303-derived GPD physiological experiments, affinity-purified Gpd/kinase preparations and the Elm1-activated GST-Snf1 kinase domain are distinguished from complete S288c reference proteins. |
| primary | gomodel:YeastPathways_PWY3O-48; UniProtKB:Q00055; UniProtKB:P41911; UniProtKB:P41277; UniProtKB:P40106; RHEA:11092; RHEA:66372; PMID:9171333; PMID:22988299; PMID:8662716; PMID:11058591; UniProtKB:P12688; UniProtKB:P06782; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | The complete GPD physiological paper supports condition-dependent osmotic and anoxic phenotypes, overlapping complementation and Gpd2 crude-extract DHAP/NADH activity. Complete primary regulatory text supports direct inhibitory Ypk1 phosphorylation of Gpd1 Ser24 and Snf1-domain phosphorylation of Gpd2 Ser72. Phosphomimetics, Ypk2 cellular genetics and Snf1-primed Yck1 are kept distinct from those two direct links. |
| boundaries | gomodel:YeastPathways_PWY3O-48; UniProtKB:Q00055; UniProtKB:P41911; UniProtKB:P41277; UniProtKB:P40106; RHEA:11092; RHEA:66372; PMID:9171333; PMID:22988299; PMID:8662716; PMID:11058591; UniProtKB:P12688; UniProtKB:P06782; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Gpp purification and later physiological sources retain abstract-only scope. Complete metal and enantiomer assays were unavailable. Original regulation-figure pixels were not obtained; printed strain/residue-label inconsistencies are excluded from exact claims. Gpd2 initiation-site uncertainty, combined NAD(P)H measurement and unidentified redox sensing remain explicit. |
| projection | data/pathways/glycerol-biosynthesis.yaml; pages/records/gomodel_YeastPathways_PWY3O-48.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 46 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/glycerol-synthesis-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Gpp purification and later physiological sources retain abstract-only scope. Complete metal and enantiomer assays were unavailable. Original regulation-figure pixels were not obtained; printed strain/residue-label inconsistencies are excluded from exact claims. Gpd2 initiation-site uncertainty, combined NAD(P)H measurement and unidentified redox sensing remain explicit.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Their 94 edges include 35 balanced material roles, ten material connections and two inhibitory kinase links. Ten activities balance independently. Nine original mapping identities remain with refreshed locators. All 86 baseline edges have explicit dispositions. Source-native generic glycerol phosphate, selected sn3P chemistry, Gal10 anomer direction and specific experimental preparations retain separate scopes.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T123242Z-glycerol-synthesis-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Saccharomyces cerevisiae glycerol biosynthesis and
  inhibitory regulation
started_at: '2026-12-12T11:47:15Z'
finished_at: '2026-12-12T12:32:42Z'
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
summary: 46 evidence-scoped edges connect four balanced glycerol activities and two
  directly tested inhibitory kinase links, with stereochemical and preparation limits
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
  - path: data/pathways/glycerol-biosynthesis.yaml
    sha256: 6f4ea62de5fb4fb9abb383c4d0d4c2404e543a90372a5d62879e443f0a8ca18b
    role: target
  - path: research/causal_graphs/2026-12-10/glycerol-synthesis-yeast-sources.json
    sha256: 5f1bbfc0be07834ce0440013daf88c68ed61a540fcabdd34910d692d04ced523
    role: context
  - path: research/causal_graphs/2026-12-10/sixty-eighth-batch-authority-additions.json
    sha256: f547cfdb2827c4837d1f3af1aa75f8c6ed1122ee2a1866e1f836dc25191c26d9
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY3O-48
  path: data/pathways/glycerol-biosynthesis.yaml
  label: glycerol biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/glycerol-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-48
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-48
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-48
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-48
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-48
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-48
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2478.45s (0:41:18) ===========
  target_ids:
  - gomodel:YeastPathways_PWY3O-48
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY3O-48
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWY3O-48
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All nine original mapping pairs preserved; all unrelated parsed export
    rows preserved.
  target_ids:
  - gomodel:YeastPathways_PWY3O-48
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch68/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch68/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 46 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWY3O-48
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-48
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_PWY3O-48; UniProtKB:Q00055; UniProtKB:P41911; UniProtKB:P41277;
    UniProtKB:P40106; RHEA:11092; RHEA:66372; PMID:9171333; PMID:22988299; PMID:8662716;
    PMID:11058591; UniProtKB:P12688; UniProtKB:P06782
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Four activities and eighteen material roles balance independently. The
    generic native glycerol-phosphate input is explicitly refined to sn-glycerol 3-phosphate
    using reviewed Gpp substrate annotations and Rhea66372, while the primary DL-substrate
    abstract does not independently resolve enantiomer kinetics. Four broad precedence
    edges become exact shared-metabolite connections.
  accessed_at: '2026-12-12T12:32:42Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: gomodel:YeastPathways_PWY3O-48; UniProtKB:Q00055; UniProtKB:P41911; UniProtKB:P41277;
    UniProtKB:P40106; RHEA:11092; RHEA:66372; PMID:9171333; PMID:22988299; PMID:8662716;
    PMID:11058591; UniProtKB:P12688; UniProtKB:P06782
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Four original SGD-UniProt mapping pairs remain with refreshed locators.
    Two additional exact reviewed kinase identities denote Ypk1 and Snf1. W303-derived
    GPD physiological experiments, affinity-purified Gpd/kinase preparations and the
    Elm1-activated GST-Snf1 kinase domain are distinguished from complete S288c reference
    proteins.
  accessed_at: '2026-12-12T12:32:42Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: gomodel:YeastPathways_PWY3O-48; UniProtKB:Q00055; UniProtKB:P41911; UniProtKB:P41277;
    UniProtKB:P40106; RHEA:11092; RHEA:66372; PMID:9171333; PMID:22988299; PMID:8662716;
    PMID:11058591; UniProtKB:P12688; UniProtKB:P06782
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: The complete GPD physiological paper supports condition-dependent osmotic
    and anoxic phenotypes, overlapping complementation and Gpd2 crude-extract DHAP/NADH
    activity. Complete primary regulatory text supports direct inhibitory Ypk1 phosphorylation
    of Gpd1 Ser24 and Snf1-domain phosphorylation of Gpd2 Ser72. Phosphomimetics,
    Ypk2 cellular genetics and Snf1-primed Yck1 are kept distinct from those two direct
    links.
  accessed_at: '2026-12-12T12:32:42Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: gomodel:YeastPathways_PWY3O-48; UniProtKB:Q00055; UniProtKB:P41911; UniProtKB:P41277;
    UniProtKB:P40106; RHEA:11092; RHEA:66372; PMID:9171333; PMID:22988299; PMID:8662716;
    PMID:11058591; UniProtKB:P12688; UniProtKB:P06782
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Gpp purification and later physiological sources retain abstract-only scope.
    Complete metal and enantiomer assays were unavailable. Original regulation-figure
    pixels were not obtained; printed strain/residue-label inconsistencies are excluded
    from exact claims. Gpd2 initiation-site uncertainty, combined NAD(P)H measurement
    and unidentified redox sensing remain explicit.
  accessed_at: '2026-12-12T12:32:42Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/glycerol-biosynthesis.yaml; pages/records/gomodel_YeastPathways_PWY3O-48.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T12:32:42Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 46 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/glycerol-synthesis-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T12:32:42Z'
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
  summary: Four original SGD-UniProt mapping pairs remain with refreshed locators.
    Two additional exact reviewed kinase identities denote Ypk1 and Snf1. W303-derived
    GPD physiological experiments, affinity-purified Gpd/kinase preparations and the
    Elm1-activated GST-Snf1 kinase domain are distinguished from complete S288c reference
    proteins.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY3O-48
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Four activities and eighteen material roles balance independently. The
    generic native glycerol-phosphate input is explicitly refined to sn-glycerol 3-phosphate
    using reviewed Gpp substrate annotations and Rhea66372, while the primary DL-substrate
    abstract does not independently resolve enantiomer kinetics. Four broad precedence
    edges become exact shared-metabolite connections.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_PWY3O-48
- assessment_id: causality
  area: evidence
  topic: Catalysis, inhibitory phosphorylation and experimental scope
  outcome: supported
  summary: The complete GPD physiological paper supports condition-dependent osmotic
    and anoxic phenotypes, overlapping complementation and Gpd2 crude-extract DHAP/NADH
    activity. Complete primary regulatory text supports direct inhibitory Ypk1 phosphorylation
    of Gpd1 Ser24 and Snf1-domain phosphorylation of Gpd2 Ser72. Phosphomimetics,
    Ypk2 cellular genetics and Snf1-primed Yck1 are kept distinct from those two direct
    links.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_PWY3O-48
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All forty-four baseline edges have explicit dispositions; two inhibitory
    kinase edges yield forty-six final edges. All thirty-four native facts are replayed.
    Independent primary evidence supports the Gpd2 process-membership fact whose native
    evidence annotation is absent. NADH-linked Gpd2 remains distinct from FAD-linked
    Gut2; native cytosolic activity facts and protein organelle annotations retain
    separate scope.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Four original SGD-UniProt mapping pairs remain with refreshed locators.
      Two additional exact reviewed kinase identities denote Ypk1 and Snf1. W303-derived
      GPD physiological experiments, affinity-purified Gpd/kinase preparations and
      the Elm1-activated GST-Snf1 kinase domain are distinguished from complete S288c
      reference proteins.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Four activities and eighteen material roles balance independently. The
      generic native glycerol-phosphate input is explicitly refined to sn-glycerol
      3-phosphate using reviewed Gpp substrate annotations and Rhea66372, while the
      primary DL-substrate abstract does not independently resolve enantiomer kinetics.
      Four broad precedence edges become exact shared-metabolite connections.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All forty-four baseline edges have explicit dispositions; two inhibitory
      kinase edges yield forty-six final edges. All thirty-four native facts are replayed.
      Independent primary evidence supports the Gpd2 process-membership fact whose
      native evidence annotation is absent. NADH-linked Gpd2 remains distinct from
      FAD-linked Gut2; native cytosolic activity facts and protein organelle annotations
      retain separate scope.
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
  - gomodel:YeastPathways_PWY3O-48
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: Gpp purification and later physiological sources retain abstract-only scope.
    Complete metal and enantiomer assays were unavailable. Original regulation-figure
    pixels were not obtained; printed strain/residue-label inconsistencies are excluded
    from exact claims. Gpd2 initiation-site uncertainty, combined NAD(P)H measurement
    and unidentified redox sensing remain explicit.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY3O-48
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_PWY3O-48
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Gpp purification and later physiological sources retain abstract-only scope. Complete
  metal and enantiomer assays were unavailable. Original regulation-figure pixels
  were not obtained; printed strain/residue-label inconsistencies are excluded from
  exact claims. Gpd2 initiation-site uncertainty, combined NAD(P)H measurement and
  unidentified redox sensing remain explicit.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Their 94 edges include 35
  balanced material roles, ten material connections and two inhibitory kinase links.
  Ten activities balance independently. Nine original mapping identities remain with
  refreshed locators. All 86 baseline edges have explicit dispositions. Source-native
  generic glycerol phosphate, selected sn3P chemistry, Gal10 anomer direction and
  specific experimental preparations retain separate scopes.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
