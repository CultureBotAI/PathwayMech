# Scientific self-review of Saccharomyces cerevisiae phosphatidylserine-dependent phosphatidylethanolamine synthesis

- Review: 20261212T123428Z-pe-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T11:47:23Z
- Finished UTC: 2026-12-12T12:34:28Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

32 evidence-scoped edges connect three independently balanced phospholipid activities; chemical continuity, experimental preparation and physiological limits remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 93b6a65b2a96042e51118d2f07a85f08f7a55823.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY-5669 | data/pathways/phosphatidylethanolamine-biosynthesis-i.yaml | maintained | phosphatidylethanolamine biosynthesis I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY-5669 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY-5669 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY-5669 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY-5669 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY-5669 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY-5669 | ========== 8251 passed, 3 skipped, 12 warnings in 2478.45s (0:41:18) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWY-5669 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWY-5669 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY-5669 | All six original mapping pairs preserved; all unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch69/kgx | passed | True | gomodel:YeastPathways_PWY-5669 | All 32 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY-5669 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: gomodel:YeastPathways_PWY-5669.

Three original SGD-UniProt identities retain exact-entry locators. Native reference proteins are distinguished from historical membrane Cho1, tagged BY4741 Psd1, endogenous tagged SEY6210 Psd2, W303 fluorescent Psd1 and engineered GA74-1A targeting constructs.

### Balanced chemistry and material handoffs

graph: supported. Targets: gomodel:YeastPathways_PWY-5669.

Three activities and thirteen material roles balance independently after explicit PS, CDP-DAG and PE ionic/stereochemical refinement. Two PS material connections feed alternative decarboxylases without asserting channeling or a fully identified transport pathway.

### Catalysis, localization, processing and inhibition

evidence: supported. Targets: gomodel:YeastPathways_PWY-5669.

Selected primary evidence supports Cho1 synthesis and alternative Mn/Mg activation, Psd1 processing-dependent activity, and Psd2 endosomal localization/function. Native and engineered ER targeting are distinct. Positive Psd1 ER imaging and negative glycosylation/fractionation results remain condition-scoped. Published2026 topology/flux experiments indicate unresolved transport machinery.

### Source and graph coverage

completeness: supported. Targets: gomodel:YeastPathways_PWY-5669.

All thirty-four baseline edges have explicit dispositions. Four overreaching or incorrect assertions are quarantined: two Psd2 Golgi edges, exact Psd1 lipid-droplet residence and Psd2 catalytic calcium. Two material connections yield thirty-two final edges. All twenty-two native facts are replayed, including three historical cytosolic exclusions. Individual pyruvoyl annotations retain family-rule/similarity grades.

### Remaining source and physiological limits

evidence: unknown. Targets: gomodel:YeastPathways_PWY-5669.

Psd1 ER residence remains condition-dependent and disputed. Psd2 calcium is a C2-domain prediction; deleting C2 can retain catalysis, which does not prove calcium never binds. Processing experiments do not directly establish pyruvoyl chemistry. Mixed-acyl substrates, partial Cho1 text, historical abstract-only evidence and uninspected original figure pixels limit precision. No residual PS transporter is identified.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY-5669.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_PWY-5669; UniProtKB:P53037; UniProtKB:P08456; UniProtKB:P39006; CHEBI:45360; RHEA:16913; RHEA:20828; PMID:6088519; PMID:20016005; PMID:22984266; PMID:25829489; PMID:33718843; PMID:34818062; PMID:42320572; PMID:12093819; PMID:7890739; PMID:3005242; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Three activities and thirteen material roles balance independently after explicit PS, CDP-DAG and PE ionic/stereochemical refinement. Two PS material connections feed alternative decarboxylases without asserting channeling or a fully identified transport pathway. |
| identity | gomodel:YeastPathways_PWY-5669; UniProtKB:P53037; UniProtKB:P08456; UniProtKB:P39006; CHEBI:45360; RHEA:16913; RHEA:20828; PMID:6088519; PMID:20016005; PMID:22984266; PMID:25829489; PMID:33718843; PMID:34818062; PMID:42320572; PMID:12093819; PMID:7890739; PMID:3005242; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Three original SGD-UniProt identities retain exact-entry locators. Native reference proteins are distinguished from historical membrane Cho1, tagged BY4741 Psd1, endogenous tagged SEY6210 Psd2, W303 fluorescent Psd1 and engineered GA74-1A targeting constructs. |
| primary | gomodel:YeastPathways_PWY-5669; UniProtKB:P53037; UniProtKB:P08456; UniProtKB:P39006; CHEBI:45360; RHEA:16913; RHEA:20828; PMID:6088519; PMID:20016005; PMID:22984266; PMID:25829489; PMID:33718843; PMID:34818062; PMID:42320572; PMID:12093819; PMID:7890739; PMID:3005242; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Selected primary evidence supports Cho1 synthesis and alternative Mn/Mg activation, Psd1 processing-dependent activity, and Psd2 endosomal localization/function. Native and engineered ER targeting are distinct. Positive Psd1 ER imaging and negative glycosylation/fractionation results remain condition-scoped. Published2026 topology/flux experiments indicate unresolved transport machinery. |
| boundaries | gomodel:YeastPathways_PWY-5669; UniProtKB:P53037; UniProtKB:P08456; UniProtKB:P39006; CHEBI:45360; RHEA:16913; RHEA:20828; PMID:6088519; PMID:20016005; PMID:22984266; PMID:25829489; PMID:33718843; PMID:34818062; PMID:42320572; PMID:12093819; PMID:7890739; PMID:3005242; Exact source hashes and edge-specific locators; complete, selected-image and abstract-only reading scopes are preserved in the source manifest and reading receipts. | supports | Psd1 ER residence remains condition-dependent and disputed. Psd2 calcium is a C2-domain prediction; deleting C2 can retain catalysis, which does not prove calcium never binds. Processing experiments do not directly establish pyruvoyl chemistry. Mixed-acyl substrates, partial Cho1 text, historical abstract-only evidence and uninspected original figure pixels limit precision. No residual PS transporter is identified. |
| projection | data/pathways/phosphatidylethanolamine-biosynthesis-i.yaml; pages/records/gomodel_YeastPathways_PWY-5669.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 32 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/pe-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Psd1 ER residence remains condition-dependent and disputed. Psd2 calcium is a C2-domain prediction; deleting C2 can retain catalysis, which does not prove calcium never binds. Processing experiments do not directly establish pyruvoyl chemistry. Mixed-acyl substrates, partial Cho1 text, historical abstract-only evidence and uninspected original figure pixels limit precision. No residual PS transporter is identified.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Their 64 edges include 28 balanced material roles, four material connections and two inhibitory links. Six activities balance independently; six original mapping identities retain refreshed locators. All 62 baseline edges have explicit dispositions. Four PE assertions are quarantined. Variable-acyl lipid chemistry, exact individual annotation grades, disputed Psd1 ER localization and distinct experimental preparations retain separate scopes.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T123428Z-pe-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Saccharomyces cerevisiae phosphatidylserine-dependent
  phosphatidylethanolamine synthesis
started_at: '2026-12-12T11:47:23Z'
finished_at: '2026-12-12T12:34:28Z'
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
summary: 32 evidence-scoped edges connect three independently balanced phospholipid
  activities; chemical continuity, experimental preparation and physiological limits
  remain explicit.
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
  - path: data/pathways/phosphatidylethanolamine-biosynthesis-i.yaml
    sha256: a644582a37b7d09d0a8d9252673f38e455bafb625983c714b9eb0365d17bd712
    role: target
  - path: research/causal_graphs/2026-12-10/pe-yeast-sources.json
    sha256: 7330835bddd278d12e6d7d0ebc2a9db5c5f63fdac0127ae0e243c5e66ec2e94f
    role: context
  - path: research/causal_graphs/2026-12-10/sixty-ninth-batch-authority-additions.json
    sha256: a7940dabd80d4db347dc4230b215545a23dc85218b1b5d793b3ce0aed5f117d7
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY-5669
  path: data/pathways/phosphatidylethanolamine-biosynthesis-i.yaml
  label: phosphatidylethanolamine biosynthesis I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/phosphatidylethanolamine-biosynthesis-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY-5669
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5669
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5669
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5669
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5669
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY-5669
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2478.45s (0:41:18) ===========
  target_ids:
  - gomodel:YeastPathways_PWY-5669
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY-5669
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWY-5669
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All six original mapping pairs preserved; all unrelated parsed export rows
    preserved.
  target_ids:
  - gomodel:YeastPathways_PWY-5669
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch69/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch69/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 32 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWY-5669
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY-5669
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_PWY-5669; UniProtKB:P53037; UniProtKB:P08456; UniProtKB:P39006;
    CHEBI:45360; RHEA:16913; RHEA:20828; PMID:6088519; PMID:20016005; PMID:22984266;
    PMID:25829489; PMID:33718843; PMID:34818062; PMID:42320572; PMID:12093819; PMID:7890739;
    PMID:3005242
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Three activities and thirteen material roles balance independently after
    explicit PS, CDP-DAG and PE ionic/stereochemical refinement. Two PS material connections
    feed alternative decarboxylases without asserting channeling or a fully identified
    transport pathway.
  accessed_at: '2026-12-12T12:34:28Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: gomodel:YeastPathways_PWY-5669; UniProtKB:P53037; UniProtKB:P08456; UniProtKB:P39006;
    CHEBI:45360; RHEA:16913; RHEA:20828; PMID:6088519; PMID:20016005; PMID:22984266;
    PMID:25829489; PMID:33718843; PMID:34818062; PMID:42320572; PMID:12093819; PMID:7890739;
    PMID:3005242
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Three original SGD-UniProt identities retain exact-entry locators. Native
    reference proteins are distinguished from historical membrane Cho1, tagged BY4741
    Psd1, endogenous tagged SEY6210 Psd2, W303 fluorescent Psd1 and engineered GA74-1A
    targeting constructs.
  accessed_at: '2026-12-12T12:34:28Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: gomodel:YeastPathways_PWY-5669; UniProtKB:P53037; UniProtKB:P08456; UniProtKB:P39006;
    CHEBI:45360; RHEA:16913; RHEA:20828; PMID:6088519; PMID:20016005; PMID:22984266;
    PMID:25829489; PMID:33718843; PMID:34818062; PMID:42320572; PMID:12093819; PMID:7890739;
    PMID:3005242
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Selected primary evidence supports Cho1 synthesis and alternative Mn/Mg
    activation, Psd1 processing-dependent activity, and Psd2 endosomal localization/function.
    Native and engineered ER targeting are distinct. Positive Psd1 ER imaging and
    negative glycosylation/fractionation results remain condition-scoped. Published2026
    topology/flux experiments indicate unresolved transport machinery.
  accessed_at: '2026-12-12T12:34:28Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: gomodel:YeastPathways_PWY-5669; UniProtKB:P53037; UniProtKB:P08456; UniProtKB:P39006;
    CHEBI:45360; RHEA:16913; RHEA:20828; PMID:6088519; PMID:20016005; PMID:22984266;
    PMID:25829489; PMID:33718843; PMID:34818062; PMID:42320572; PMID:12093819; PMID:7890739;
    PMID:3005242
  locator: Exact source hashes and edge-specific locators; complete, selected-image
    and abstract-only reading scopes are preserved in the source manifest and reading
    receipts.
  summary: Psd1 ER residence remains condition-dependent and disputed. Psd2 calcium
    is a C2-domain prediction; deleting C2 can retain catalysis, which does not prove
    calcium never binds. Processing experiments do not directly establish pyruvoyl
    chemistry. Mixed-acyl substrates, partial Cho1 text, historical abstract-only
    evidence and uninspected original figure pixels limit precision. No residual PS
    transporter is identified.
  accessed_at: '2026-12-12T12:34:28Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/phosphatidylethanolamine-biosynthesis-i.yaml; pages/records/gomodel_YeastPathways_PWY-5669.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T12:34:28Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 32 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/pe-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T12:34:28Z'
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
  summary: Three original SGD-UniProt identities retain exact-entry locators. Native
    reference proteins are distinguished from historical membrane Cho1, tagged BY4741
    Psd1, endogenous tagged SEY6210 Psd2, W303 fluorescent Psd1 and engineered GA74-1A
    targeting constructs.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY-5669
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Three activities and thirteen material roles balance independently after
    explicit PS, CDP-DAG and PE ionic/stereochemical refinement. Two PS material connections
    feed alternative decarboxylases without asserting channeling or a fully identified
    transport pathway.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_PWY-5669
- assessment_id: causality
  area: evidence
  topic: Catalysis, localization, processing and inhibition
  outcome: supported
  summary: Selected primary evidence supports Cho1 synthesis and alternative Mn/Mg
    activation, Psd1 processing-dependent activity, and Psd2 endosomal localization/function.
    Native and engineered ER targeting are distinct. Positive Psd1 ER imaging and
    negative glycosylation/fractionation results remain condition-scoped. Published2026
    topology/flux experiments indicate unresolved transport machinery.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - gomodel:YeastPathways_PWY-5669
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: 'All thirty-four baseline edges have explicit dispositions. Four overreaching
    or incorrect assertions are quarantined: two Psd2 Golgi edges, exact Psd1 lipid-droplet
    residence and Psd2 catalytic calcium. Two material connections yield thirty-two
    final edges. All twenty-two native facts are replayed, including three historical
    cytosolic exclusions. Individual pyruvoyl annotations retain family-rule/similarity
    grades.'
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Three original SGD-UniProt identities retain exact-entry locators. Native
      reference proteins are distinguished from historical membrane Cho1, tagged BY4741
      Psd1, endogenous tagged SEY6210 Psd2, W303 fluorescent Psd1 and engineered GA74-1A
      targeting constructs.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Three activities and thirteen material roles balance independently after
      explicit PS, CDP-DAG and PE ionic/stereochemical refinement. Two PS material
      connections feed alternative decarboxylases without asserting channeling or
      a fully identified transport pathway.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: 'All thirty-four baseline edges have explicit dispositions. Four overreaching
      or incorrect assertions are quarantined: two Psd2 Golgi edges, exact Psd1 lipid-droplet
      residence and Psd2 catalytic calcium. Two material connections yield thirty-two
      final edges. All twenty-two native facts are replayed, including three historical
      cytosolic exclusions. Individual pyruvoyl annotations retain family-rule/similarity
      grades.'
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
  - gomodel:YeastPathways_PWY-5669
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: Psd1 ER residence remains condition-dependent and disputed. Psd2 calcium
    is a C2-domain prediction; deleting C2 can retain catalysis, which does not prove
    calcium never binds. Processing experiments do not directly establish pyruvoyl
    chemistry. Mixed-acyl substrates, partial Cho1 text, historical abstract-only
    evidence and uninspected original figure pixels limit precision. No residual PS
    transporter is identified.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - gomodel:YeastPathways_PWY-5669
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:YeastPathways_PWY-5669
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Psd1 ER residence remains condition-dependent and disputed. Psd2 calcium is a C2-domain
  prediction; deleting C2 can retain catalysis, which does not prove calcium never
  binds. Processing experiments do not directly establish pyruvoyl chemistry. Mixed-acyl
  substrates, partial Cho1 text, historical abstract-only evidence and uninspected
  original figure pixels limit precision. No residual PS transporter is identified.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Their 64 edges include 28
  balanced material roles, four material connections and two inhibitory links. Six
  activities balance independently; six original mapping identities retain refreshed
  locators. All 62 baseline edges have explicit dispositions. Four PE assertions are
  quarantined. Variable-acyl lipid chemistry, exact individual annotation grades,
  disputed Psd1 ER localization and distinct experimental preparations retain separate
  scopes.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
