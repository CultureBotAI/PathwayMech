# Scientific self-review of Pseudomonas putida U homogentisate catabolism

- Review: 20261212T173902Z-homogentisate-putida-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-12T16:53:35Z
- Finished UTC: 2026-12-12T17:39:02Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

24 evidence-scoped edges retain exact chemical identities and strain-specific experimental support.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 4d1b5fd176e9caf430911057c9e168f8d55416ef.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| GO:1902000 | data/pathways/homogentisate-degradation.yaml | maintained | homogentisate catabolic process |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | GO:1902000 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | GO:1902000 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | GO:1902000 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | GO:1902000 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | GO:1902000 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | GO:1902000 | ========== 8251 passed, 3 skipped, 12 warnings in 2703.04s (0:45:03) =========== |
| just lint | passed | True | GO:1902000 | All checks passed. |
| just render-pages | passed | True | GO:1902000 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | GO:1902000 | One reciprocal Cgl protein mapping added; no baseline mapping objects existed in these records. All unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch78/kgx | passed | True | GO:1902000 | All 24 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | GO:1902000 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: GO:1902000.

The three strain U reference proteins match the deposited AY168855 translations exactly. HmgR from strain U is not substituted for the KT2440 regulator measured in the primary study. HmgA is reviewed; HmgB/C remain unreviewed. The GO pathway boundary and existing local chemical/protein identities are preserved.

### Balanced chemistry and material handoffs

graph: supported. Targets: GO:1902000.

Three Rhea families, eleven complete material roles and two exact shared intermediates establish the chemical boundary. All three reaction equations balance independently by elements and charge. Maleyl/fumaryl stereochemistry follows exact InChI. ChEBI homogentisate structure fields encode 2,5 substitution despite inconsistent definition prose.

### Conditional catalysis, assembly and inhibition

evidence: supported. Targets: GO:1902000.

Strain U disruptions and whole-cluster complementation support pathway function; HmgB/C assignments additionally rely on sequence-based functional interpretation. The graph uses enables without asserting purified-monomer sufficiency. KT2440 HmgA quantitative assays and heterologous HmgR reporter/EMSA experiments are not transferred to the strain U proteins.

### Source and graph coverage

completeness: supported. Targets: GO:1902000.

All 24 baseline edges are retained with explicit ionic coefficients, rechecked source locators and experimental genetic context. Source evidence for inferred iron, calcium/magnesium, hexamer and localization annotations remains qualified. The complete baseline and all draft changes were inspected; no unsupported direct strain U regulatory edge was added.

### Remaining source and physiological limits

evidence: unknown. Targets: GO:1902000.

Original primary PDF bytes and figure pixels were unavailable in this session. Selected original database/sequence objects and bounded publisher/PMC indexed scientific text were inspected. Evidence remains distinguished from physiological occupancy, cellular flux and elementary reaction mechanisms. Strain U HmgB/C purified-enzyme activity and native metal/assembly measurements remain unavailable; these are limits on the claim strength, not asserted direct observations.

### Native and generated agreement

representation: supported. Targets: GO:1902000.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | GO:1902000; PMID:15262943; UniProtKB:Q6EMI9; UniProtKB:Q6EMI7; UniProtKB:Q6EMI8; RHEA:15450; RHEA:14818; RHEA:10245; RHEA:15449; RHEA:14817; RHEA:10244; Exact source hashes and edge-specific locators; original database/API objects, indexed primary text and abstract-only reading scopes are preserved in the source manifest and receipts. | supports | Three Rhea families, eleven complete material roles and two exact shared intermediates establish the chemical boundary. All three reaction equations balance independently by elements and charge. Maleyl/fumaryl stereochemistry follows exact InChI. ChEBI homogentisate structure fields encode 2,5 substitution despite inconsistent definition prose. |
| identity | GO:1902000; PMID:15262943; UniProtKB:Q6EMI9; UniProtKB:Q6EMI7; UniProtKB:Q6EMI8; RHEA:15450; RHEA:14818; RHEA:10245; RHEA:15449; RHEA:14817; RHEA:10244; Exact source hashes and edge-specific locators; original database/API objects, indexed primary text and abstract-only reading scopes are preserved in the source manifest and receipts. | supports | The three strain U reference proteins match the deposited AY168855 translations exactly. HmgR from strain U is not substituted for the KT2440 regulator measured in the primary study. HmgA is reviewed; HmgB/C remain unreviewed. The GO pathway boundary and existing local chemical/protein identities are preserved. |
| primary | GO:1902000; PMID:15262943; UniProtKB:Q6EMI9; UniProtKB:Q6EMI7; UniProtKB:Q6EMI8; RHEA:15450; RHEA:14818; RHEA:10245; RHEA:15449; RHEA:14817; RHEA:10244; Exact source hashes and edge-specific locators; original database/API objects, indexed primary text and abstract-only reading scopes are preserved in the source manifest and receipts. | supports | Strain U disruptions and whole-cluster complementation support pathway function; HmgB/C assignments additionally rely on sequence-based functional interpretation. The graph uses enables without asserting purified-monomer sufficiency. KT2440 HmgA quantitative assays and heterologous HmgR reporter/EMSA experiments are not transferred to the strain U proteins. |
| boundaries | GO:1902000; PMID:15262943; UniProtKB:Q6EMI9; UniProtKB:Q6EMI7; UniProtKB:Q6EMI8; RHEA:15450; RHEA:14818; RHEA:10245; RHEA:15449; RHEA:14817; RHEA:10244; Exact source hashes and edge-specific locators; original database/API objects, indexed primary text and abstract-only reading scopes are preserved in the source manifest and receipts. | supports | Original primary PDF bytes and figure pixels were unavailable in this session. Selected original database/sequence objects and bounded publisher/PMC indexed scientific text were inspected. Evidence remains distinguished from physiological occupancy, cellular flux and elementary reaction mechanisms. Strain U HmgB/C purified-enzyme activity and native metal/assembly measurements remain unavailable; these are limits on the claim strength, not asserted direct observations. |
| projection | data/pathways/homogentisate-degradation.yaml; pages/records/GO_1902000.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 24 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/homogentisate-putida-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Original primary PDF bytes and figure pixels were unavailable in this session. Selected original database/sequence objects and bounded publisher/PMC indexed scientific text were inspected. Evidence remains distinguished from physiological occupancy, cellular flux and elementary reaction mechanisms. Strain U HmgB/C purified-enzyme activity and native metal/assembly measurements remain unavailable; these are limits on the claim strength, not asserted direct observations.
- No complete physiological pathway flux, enzyme channeling, universal native metal occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Their 66 edges contain six independently balanced reactions, 22 material roles and four exact intermediate connections. All 59 baseline edges retain dispositions. Four gene/product edges and three NagR operon-level regulation edges are added, along with one reciprocal Cgl protein mapping. Experimental constructs, inferred assembly/cofactor assignments and source-access limits remain explicit; KT2440 measurements are not transferred to strain U.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261212T173902Z-homogentisate-putida-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Pseudomonas putida U homogentisate catabolism
started_at: '2026-12-12T16:53:35Z'
finished_at: '2026-12-12T17:39:02Z'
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
summary: 24 evidence-scoped edges retain exact chemical identities and strain-specific
  experimental support.
source:
  git_revision: 4d1b5fd176e9caf430911057c9e168f8d55416ef
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: f5768d7285998a6d3a4c7028cfbbd6f73f30493f9263d43cae41da82b7085eee
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: aeb1b1afa69d64ffcbcf10f0ac953d09f1f9501261ccd5ad7cc464d7af5c71a5
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: bef28fc772b6bd5958722b1db7271d45949957a7e45d1a9667da70480e110ac9
    role: context
  - path: data/pathways/homogentisate-degradation.yaml
    sha256: 5e35c4b8706f3344eac10611e676644fbec1aee41765bca30817204275febbd4
    role: target
  - path: research/causal_graphs/2026-12-10/homogentisate-putida-sources.json
    sha256: 8d2d24739a8784b315b17426562ed6b702b6a8b43daefa7da62069b2d2b98c7e
    role: context
  - path: research/causal_graphs/2026-12-10/seventy-eighth-batch-authority-additions.json
    sha256: a7585f7119cc8a57b7d433cd135ce99d5323c8e4ea351f024a07ed4ce937f429
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: GO:1902000
  path: data/pathways/homogentisate-degradation.yaml
  label: homogentisate catabolic process
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/homogentisate-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - GO:1902000
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:1902000
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:1902000
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:1902000
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:1902000
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:1902000
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 2703.04s (0:45:03) ===========
  target_ids:
  - GO:1902000
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - GO:1902000
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - GO:1902000
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: One reciprocal Cgl protein mapping added; no baseline mapping objects existed
    in these records. All unrelated parsed export rows preserved.
  target_ids:
  - GO:1902000
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch78/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch78/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 24 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - GO:1902000
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - GO:1902000
evidence:
- evidence_id: native
  kind: database
  reference: GO:1902000; PMID:15262943; UniProtKB:Q6EMI9; UniProtKB:Q6EMI7; UniProtKB:Q6EMI8;
    RHEA:15450; RHEA:14818; RHEA:10245; RHEA:15449; RHEA:14817; RHEA:10244
  locator: Exact source hashes and edge-specific locators; original database/API objects,
    indexed primary text and abstract-only reading scopes are preserved in the source
    manifest and receipts.
  summary: Three Rhea families, eleven complete material roles and two exact shared
    intermediates establish the chemical boundary. All three reaction equations balance
    independently by elements and charge. Maleyl/fumaryl stereochemistry follows exact
    InChI. ChEBI homogentisate structure fields encode 2,5 substitution despite inconsistent
    definition prose.
  accessed_at: '2026-12-12T17:39:02Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: GO:1902000; PMID:15262943; UniProtKB:Q6EMI9; UniProtKB:Q6EMI7; UniProtKB:Q6EMI8;
    RHEA:15450; RHEA:14818; RHEA:10245; RHEA:15449; RHEA:14817; RHEA:10244
  locator: Exact source hashes and edge-specific locators; original database/API objects,
    indexed primary text and abstract-only reading scopes are preserved in the source
    manifest and receipts.
  summary: The three strain U reference proteins match the deposited AY168855 translations
    exactly. HmgR from strain U is not substituted for the KT2440 regulator measured
    in the primary study. HmgA is reviewed; HmgB/C remain unreviewed. The GO pathway
    boundary and existing local chemical/protein identities are preserved.
  accessed_at: '2026-12-12T17:39:02Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: GO:1902000; PMID:15262943; UniProtKB:Q6EMI9; UniProtKB:Q6EMI7; UniProtKB:Q6EMI8;
    RHEA:15450; RHEA:14818; RHEA:10245; RHEA:15449; RHEA:14817; RHEA:10244
  locator: Exact source hashes and edge-specific locators; original database/API objects,
    indexed primary text and abstract-only reading scopes are preserved in the source
    manifest and receipts.
  summary: Strain U disruptions and whole-cluster complementation support pathway
    function; HmgB/C assignments additionally rely on sequence-based functional interpretation.
    The graph uses enables without asserting purified-monomer sufficiency. KT2440
    HmgA quantitative assays and heterologous HmgR reporter/EMSA experiments are not
    transferred to the strain U proteins.
  accessed_at: '2026-12-12T17:39:02Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: GO:1902000; PMID:15262943; UniProtKB:Q6EMI9; UniProtKB:Q6EMI7; UniProtKB:Q6EMI8;
    RHEA:15450; RHEA:14818; RHEA:10245; RHEA:15449; RHEA:14817; RHEA:10244
  locator: Exact source hashes and edge-specific locators; original database/API objects,
    indexed primary text and abstract-only reading scopes are preserved in the source
    manifest and receipts.
  summary: Original primary PDF bytes and figure pixels were unavailable in this session.
    Selected original database/sequence objects and bounded publisher/PMC indexed
    scientific text were inspected. Evidence remains distinguished from physiological
    occupancy, cellular flux and elementary reaction mechanisms. Strain U HmgB/C purified-enzyme
    activity and native metal/assembly measurements remain unavailable; these are
    limits on the claim strength, not asserted direct observations.
  accessed_at: '2026-12-12T17:39:02Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/homogentisate-degradation.yaml; pages/records/GO_1902000.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-12T17:39:02Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 24 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/homogentisate-putida-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-12T17:39:02Z'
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
  summary: The three strain U reference proteins match the deposited AY168855 translations
    exactly. HmgR from strain U is not substituted for the KT2440 regulator measured
    in the primary study. HmgA is reviewed; HmgB/C remain unreviewed. The GO pathway
    boundary and existing local chemical/protein identities are preserved.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - GO:1902000
- assessment_id: material
  area: graph
  topic: Balanced chemistry and material handoffs
  outcome: supported
  summary: Three Rhea families, eleven complete material roles and two exact shared
    intermediates establish the chemical boundary. All three reaction equations balance
    independently by elements and charge. Maleyl/fumaryl stereochemistry follows exact
    InChI. ChEBI homogentisate structure fields encode 2,5 substitution despite inconsistent
    definition prose.
  evidence_ids:
  - native
  target_ids:
  - GO:1902000
- assessment_id: causality
  area: evidence
  topic: Conditional catalysis, assembly and inhibition
  outcome: supported
  summary: Strain U disruptions and whole-cluster complementation support pathway
    function; HmgB/C assignments additionally rely on sequence-based functional interpretation.
    The graph uses enables without asserting purified-monomer sufficiency. KT2440
    HmgA quantitative assays and heterologous HmgR reporter/EMSA experiments are not
    transferred to the strain U proteins.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - GO:1902000
- assessment_id: coverage
  area: completeness
  topic: Source and graph coverage
  outcome: supported
  summary: All 24 baseline edges are retained with explicit ionic coefficients, rechecked
    source locators and experimental genetic context. Source evidence for inferred
    iron, calcium/magnesium, hexamer and localization annotations remains qualified.
    The complete baseline and all draft changes were inspected; no unsupported direct
    strain U regulatory edge was added.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: The three strain U reference proteins match the deposited AY168855 translations
      exactly. HmgR from strain U is not substituted for the KT2440 regulator measured
      in the primary study. HmgA is reviewed; HmgB/C remain unreviewed. The GO pathway
      boundary and existing local chemical/protein identities are preserved.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Three Rhea families, eleven complete material roles and two exact shared
      intermediates establish the chemical boundary. All three reaction equations
      balance independently by elements and charge. Maleyl/fumaryl stereochemistry
      follows exact InChI. ChEBI homogentisate structure fields encode 2,5 substitution
      despite inconsistent definition prose.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 24 baseline edges are retained with explicit ionic coefficients, rechecked
      source locators and experimental genetic context. Source evidence for inferred
      iron, calcium/magnesium, hexamer and localization annotations remains qualified.
      The complete baseline and all draft changes were inspected; no unsupported direct
      strain U regulatory edge was added.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Original database/API objects, indexed primary text, abstracts and inferred
      annotations retain their distinct scopes; original primary figure pixels were
      not available.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - GO:1902000
- assessment_id: limits
  area: evidence
  topic: Remaining source and physiological limits
  outcome: unknown
  summary: Original primary PDF bytes and figure pixels were unavailable in this session.
    Selected original database/sequence objects and bounded publisher/PMC indexed
    scientific text were inspected. Evidence remains distinguished from physiological
    occupancy, cellular flux and elementary reaction mechanisms. Strain U HmgB/C purified-enzyme
    activity and native metal/assembly measurements remain unavailable; these are
    limits on the claim strength, not asserted direct observations.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - GO:1902000
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - GO:1902000
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Original primary PDF bytes and figure pixels were unavailable in this session. Selected
  original database/sequence objects and bounded publisher/PMC indexed scientific
  text were inspected. Evidence remains distinguished from physiological occupancy,
  cellular flux and elementary reaction mechanisms. Strain U HmgB/C purified-enzyme
  activity and native metal/assembly measurements remain unavailable; these are limits
  on the claim strength, not asserted direct observations.
- No complete physiological pathway flux, enzyme channeling, universal native metal
  occupancy or independent/human approval is claimed.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Their 66 edges contain six
  independently balanced reactions, 22 material roles and four exact intermediate
  connections. All 59 baseline edges retain dispositions. Four gene/product edges
  and three NagR operon-level regulation edges are added, along with one reciprocal
  Cgl protein mapping. Experimental constructs, inferred assembly/cofactor assignments
  and source-access limits remain explicit; KT2440 measurements are not transferred
  to strain U.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
