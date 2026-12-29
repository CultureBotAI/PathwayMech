# Scientific self-review of lipid-iva-biosynthesis

- Review: 20261213T160604Z-lipid-iva-bacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-13T15:22:00Z
- Finished UTC: 2026-12-13T16:06:04Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Add five source-supported intermediate handoffs and the LpxD-to-LpxB donor branch. Add the missing LpxB UDP-diacyl substrate and UDP product with coefficient 1. Add two assay-scoped excess-metal inhibition edges and clarify LpxC construct/metal and LpxH inferred-metal evidence. Retain all 30 imported GO-CAM assertions and add inspected primary support for the six enabling proteins.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d5ecb3f82c314d8c793345c73c9c64b1bf0c7bcf.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:6882d2b800000609 | data/pathways/lipid-iva-biosynthesis.yaml | maintained | lipid IV(A) biosynthesis pathway |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:6882d2b800000609 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:6882d2b800000609 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:6882d2b800000609 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:6882d2b800000609 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:6882d2b800000609 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:6882d2b800000609 | ========== 8291 passed, 3 skipped, 12 warnings in 2609.56s (0:43:29) =========== |
| just lint | passed | True | gomodel:6882d2b800000609 | All checks passed. |
| just render-pages | passed | True | gomodel:6882d2b800000609 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:6882d2b800000609 | Original target mappings and all other parsed export rows remain unchanged. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch91/kgx | passed | True | gomodel:6882d2b800000609 | All 43 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:6882d2b800000609 | No whitespace errors. |

## Scientific And Domain Assessments

### identity

identity: supported. Targets: gomodel:6882d2b800000609.

Native GO-CAM protein/activity instances remain distinct from source protein classes. Exact BioCyc joins connect only the two reviewed cofactor objects; no class-instance exactMatch is invented. The new UDP identity is independently covered by ChEBI and the existing authority.

### material

graph: supported. Targets: gomodel:6882d2b800000609.

All30 original GO-CAM facts were independently replayed, including local individuals, activity roles, locations and evidence-node provenance. Five matching source intermediates support explicit material-flow inference; the missing LpxB donor input and UDP output plus the LpxD-to-LpxB branch are supported by the primary reaction.

### causality

evidence: supported. Targets: gomodel:6882d2b800000609.

Primary support is attached to all six enzyme roles. LpxD P2A and tag effects, LpxC C63A/TEV-ZZ affinity and pulldown experiments, and wild-type metal-titration assays are distinguished. Excess Zn/Fe inhibition is assay-scoped; the LpxH two-metal note remains inferred.

### coverage

completeness: supported. Targets: gomodel:6882d2b800000609.

All43 current edges have local endpoints and traceable source-specific evidence. Ten new edges add six material handoffs, two LpxB roles and two LpxC inhibition effects. Generic/C14 substrate classes and missing model cosubstrates preclude a whole-model elemental-balance claim.

### limits

evidence: unknown. Targets: gomodel:6882d2b800000609.

The GO-CAM skeleton is not a complete balanced reaction system: generic/C14 class distinctions and absent cosubstrates are explicit. Physical complexes and channeling are not inferred from enables or material flow. The LpxD P2A and LpxC C63A/TEV-ZZ supporting constructs remain distinguished. LpxH two-metal annotation is inferred; primary12000770 indexed abstract does not demonstrate its stoichiometry. Only selected PMC main texts and indexed abstracts inspected; figure pixels and supplements not inspected.

### Native and generated agreement

representation: supported. Targets: gomodel:6882d2b800000609.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Selected exact pathway evidence and retained provenance; gocam-fact-replay.json; formal-chemistry-check.json; native-scientific-reading-receipt.json | supports | All30 original GO-CAM facts were independently replayed, including local individuals, activity roles, locations and evidence-node provenance. Five matching source intermediates support explicit material-flow inference; the missing LpxB donor input and UDP output plus the LpxD-to-LpxB branch are supported by the primary reaction. |
| identity | Selected exact pathway evidence and retained provenance; protein-reading-receipt.json; draft-reading-receipt.json | supports | Native GO-CAM protein/activity instances remain distinct from source protein classes. Exact BioCyc joins connect only the two reviewed cofactor objects; no class-instance exactMatch is invented. The new UDP identity is independently covered by ChEBI and the existing authority. |
| primary | Selected exact pathway evidence and retained provenance; Primary-specific main-text reading receipts; primary-abstract-reading-receipt.json | supports | Primary support is attached to all six enzyme roles. LpxD P2A and tag effects, LpxC C63A/TEV-ZZ affinity and pulldown experiments, and wild-type metal-titration assays are distinguished. Excess Zn/Fe inhibition is assay-scoped; the LpxH two-metal note remains inferred. |
| boundaries | Selected exact pathway evidence and retained provenance; historical-source-gaps.json; source-specific acquisition/rejection receipts | supports | The GO-CAM skeleton is not a complete balanced reaction system: generic/C14 class distinctions and absent cosubstrates are explicit. Physical complexes and channeling are not inferred from enables or material flow. The LpxD P2A and LpxC C63A/TEV-ZZ supporting constructs remain distinguished. LpxH two-metal annotation is inferred; primary12000770 indexed abstract does not demonstrate its stoichiometry. Only selected PMC main texts and indexed abstracts inspected; figure pixels and supplements not inspected. |
| projection | data/pathways/lipid-iva-biosynthesis.yaml; pages/records/gomodel_6882d2b800000609.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 43 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/lipid-iva-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The GO-CAM skeleton is not a complete balanced reaction system: generic/C14 class distinctions and absent cosubstrates are explicit.
- Physical complexes and channeling are not inferred from enables or material flow. The LpxD P2A and LpxC C63A/TEV-ZZ supporting constructs remain distinguished.
- LpxH two-metal annotation is inferred; primary12000770 indexed abstract does not demonstrate its stoichiometry.
- Only selected PMC main texts and indexed abstracts inspected; figure pixels and supplements not inspected.
- Agent self-review only; final maintained gates, full suite and projection reading remain prerequisites.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. All 93 current edges retain local endpoints and traceable evidence. All 30 original GO-CAM assertions were replayed; six material inferences, two LpxB roles and two conditional LpxC inhibition edges were added. The separate aminoarabinose graph retains 26 verified material coefficients, six balanced equations, component count 6 and five handoffs. Exact source and assay boundaries remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T160604Z-lipid-iva-bacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of lipid-iva-biosynthesis
started_at: '2026-12-13T15:22:00Z'
finished_at: '2026-12-13T16:06:04Z'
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
summary: Add five source-supported intermediate handoffs and the LpxD-to-LpxB donor
  branch. Add the missing LpxB UDP-diacyl substrate and UDP product with coefficient
  1. Add two assay-scoped excess-metal inhibition edges and clarify LpxC construct/metal
  and LpxH inferred-metal evidence. Retain all 30 imported GO-CAM assertions and add
  inspected primary support for the six enabling proteins.
source:
  git_revision: d5ecb3f82c314d8c793345c73c9c64b1bf0c7bcf
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 496a7f9ef88e99a8a5eac8f1604faaae9849b75210e8b45974537d26ff16a694
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: aeb1b1afa69d64ffcbcf10f0ac953d09f1f9501261ccd5ad7cc464d7af5c71a5
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 2bc418432f0af6454951ba766f7ec53bc454ca66a9e3177f69a0823f9ddffcec
    role: context
  - path: data/pathways/lipid-iva-biosynthesis.yaml
    sha256: 63c46cdb184891571439319c5240a831fea0c57afda4f8f469ac04b58d18af08
    role: target
  - path: research/causal_graphs/2026-12-10/lipid-iva-bacteria-sources.json
    sha256: 7dd2d888dde9d6867fb7c62bee958025b36489c3c4c37bb5111ee85b00f28d7c
    role: context
  - path: research/causal_graphs/2026-12-10/ninety-first-batch-authority-additions.json
    sha256: 1c058504b684e3b0ef5fe004e4f7e82390dc22ed343e64a6d71089287cce5d77
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:6882d2b800000609
  path: data/pathways/lipid-iva-biosynthesis.yaml
  label: lipid IV(A) biosynthesis pathway
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/lipid-iva-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:6882d2b800000609
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:6882d2b800000609
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:6882d2b800000609
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:6882d2b800000609
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:6882d2b800000609
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:6882d2b800000609
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8291 passed, 3 skipped, 12 warnings in 2609.56s (0:43:29) ===========
  target_ids:
  - gomodel:6882d2b800000609
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:6882d2b800000609
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:6882d2b800000609
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Original target mappings and all other parsed export rows remain unchanged.
  target_ids:
  - gomodel:6882d2b800000609
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch91/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch91/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 43 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:6882d2b800000609
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:6882d2b800000609
evidence:
- evidence_id: native
  kind: database
  reference: Selected exact pathway evidence and retained provenance
  locator: gocam-fact-replay.json; formal-chemistry-check.json; native-scientific-reading-receipt.json
  summary: All30 original GO-CAM facts were independently replayed, including local
    individuals, activity roles, locations and evidence-node provenance. Five matching
    source intermediates support explicit material-flow inference; the missing LpxB
    donor input and UDP output plus the LpxD-to-LpxB branch are supported by the primary
    reaction.
  accessed_at: '2026-12-13T16:06:04Z'
  support: supports
- evidence_id: identity
  kind: record_content
  reference: Selected exact pathway evidence and retained provenance
  locator: protein-reading-receipt.json; draft-reading-receipt.json
  summary: Native GO-CAM protein/activity instances remain distinct from source protein
    classes. Exact BioCyc joins connect only the two reviewed cofactor objects; no
    class-instance exactMatch is invented. The new UDP identity is independently covered
    by ChEBI and the existing authority.
  accessed_at: '2026-12-13T16:06:04Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: Selected exact pathway evidence and retained provenance
  locator: Primary-specific main-text reading receipts; primary-abstract-reading-receipt.json
  summary: Primary support is attached to all six enzyme roles. LpxD P2A and tag effects,
    LpxC C63A/TEV-ZZ affinity and pulldown experiments, and wild-type metal-titration
    assays are distinguished. Excess Zn/Fe inhibition is assay-scoped; the LpxH two-metal
    note remains inferred.
  accessed_at: '2026-12-13T16:06:04Z'
  support: supports
- evidence_id: boundaries
  kind: search
  reference: Selected exact pathway evidence and retained provenance
  locator: historical-source-gaps.json; source-specific acquisition/rejection receipts
  summary: 'The GO-CAM skeleton is not a complete balanced reaction system: generic/C14
    class distinctions and absent cosubstrates are explicit. Physical complexes and
    channeling are not inferred from enables or material flow. The LpxD P2A and LpxC
    C63A/TEV-ZZ supporting constructs remain distinguished. LpxH two-metal annotation
    is inferred; primary12000770 indexed abstract does not demonstrate its stoichiometry.
    Only selected PMC main texts and indexed abstracts inspected; figure pixels and
    supplements not inspected.'
  search_scope: Named pathway claims and primary leads; local historical-object recovery
    included hidden and ignored files. Bounded recovery failure is not global absence.
  accessed_at: '2026-12-13T16:06:04Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/lipid-iva-biosynthesis.yaml; pages/records/gomodel_6882d2b800000609.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-13T16:06:04Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 43 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/lipid-iva-bacteria-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-13T16:06:04Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: identity
  outcome: supported
  summary: Native GO-CAM protein/activity instances remain distinct from source protein
    classes. Exact BioCyc joins connect only the two reviewed cofactor objects; no
    class-instance exactMatch is invented. The new UDP identity is independently covered
    by ChEBI and the existing authority.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  target_ids:
  - gomodel:6882d2b800000609
- assessment_id: material
  area: graph
  topic: material
  outcome: supported
  summary: All30 original GO-CAM facts were independently replayed, including local
    individuals, activity roles, locations and evidence-node provenance. Five matching
    source intermediates support explicit material-flow inference; the missing LpxB
    donor input and UDP output plus the LpxD-to-LpxB branch are supported by the primary
    reaction.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  target_ids:
  - gomodel:6882d2b800000609
- assessment_id: causality
  area: evidence
  topic: causality
  outcome: supported
  summary: Primary support is attached to all six enzyme roles. LpxD P2A and tag effects,
    LpxC C63A/TEV-ZZ affinity and pulldown experiments, and wild-type metal-titration
    assays are distinguished. Excess Zn/Fe inhibition is assay-scoped; the LpxH two-metal
    note remains inferred.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  target_ids:
  - gomodel:6882d2b800000609
- assessment_id: coverage
  area: completeness
  topic: coverage
  outcome: supported
  summary: All43 current edges have local endpoints and traceable source-specific
    evidence. Ten new edges add six material handoffs, two LpxB roles and two LpxC
    inhibition effects. Generic/C14 substrate classes and missing model cosubstrates
    preclude a whole-model elemental-balance claim.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Native GO-CAM protein/activity instances remain distinct from source protein
      classes. Exact BioCyc joins connect only the two reviewed cofactor objects;
      no class-instance exactMatch is invented. The new UDP identity is independently
      covered by ChEBI and the existing authority.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: 'The GO-CAM skeleton is not a complete balanced reaction system: generic/C14
      class distinctions and absent cosubstrates are explicit. Physical complexes
      and channeling are not inferred from enables or material flow. The LpxD P2A
      and LpxC C63A/TEV-ZZ supporting constructs remain distinguished. LpxH two-metal
      annotation is inferred; primary12000770 indexed abstract does not demonstrate
      its stoichiometry. Only selected PMC main texts and indexed abstracts inspected;
      figure pixels and supplements not inspected.'
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All43 current edges have local endpoints and traceable source-specific
      evidence. Ten new edges add six material handoffs, two LpxB roles and two LpxC
      inhibition effects. Generic/C14 substrate classes and missing model cosubstrates
      preclude a whole-model elemental-balance claim.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Primary support is attached to all six enzyme roles. LpxD P2A and tag effects,
      LpxC C63A/TEV-ZZ affinity and pulldown experiments, and wild-type metal-titration
      assays are distinguished. Excess Zn/Fe inhibition is assay-scoped; the LpxH
      two-metal note remains inferred.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - gomodel:6882d2b800000609
- assessment_id: limits
  area: evidence
  topic: limits
  outcome: unknown
  summary: 'The GO-CAM skeleton is not a complete balanced reaction system: generic/C14
    class distinctions and absent cosubstrates are explicit. Physical complexes and
    channeling are not inferred from enables or material flow. The LpxD P2A and LpxC
    C63A/TEV-ZZ supporting constructs remain distinguished. LpxH two-metal annotation
    is inferred; primary12000770 indexed abstract does not demonstrate its stoichiometry.
    Only selected PMC main texts and indexed abstracts inspected; figure pixels and
    supplements not inspected.'
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  target_ids:
  - gomodel:6882d2b800000609
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - gomodel:6882d2b800000609
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- 'The GO-CAM skeleton is not a complete balanced reaction system: generic/C14 class
  distinctions and absent cosubstrates are explicit.'
- Physical complexes and channeling are not inferred from enables or material flow.
  The LpxD P2A and LpxC C63A/TEV-ZZ supporting constructs remain distinguished.
- LpxH two-metal annotation is inferred; primary12000770 indexed abstract does not
  demonstrate its stoichiometry.
- Only selected PMC main texts and indexed abstracts inspected; figure pixels and
  supplements not inspected.
- Agent self-review only; final maintained gates, full suite and projection reading
  remain prerequisites.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. All 93 current edges retain
  local endpoints and traceable evidence. All 30 original GO-CAM assertions were replayed;
  six material inferences, two LpxB roles and two conditional LpxC inhibition edges
  were added. The separate aminoarabinose graph retains 26 verified material coefficients,
  six balanced equations, component count 6 and five handoffs. Exact source and assay
  boundaries remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
