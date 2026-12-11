# Scientific self-review of Oxalobacter oxalate catabolism

- Review: 20261211T120339Z-oxalate-oxalobacter-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T11:15:50Z
- Finished UTC: 2026-12-11T12:03:39Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Twenty-one edges preserve the two-enzyme route, establish both exact material handoffs and distinguish source annotations from native and recombinant experiments. Regulatory and cofactor additions remain bounded by the inspected evidence; GO:0033611 does not uniquely identify this route.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 0ee0d412b4b55c0fc59d80da810dff79c1551178.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| GO:0033611 | data/pathways/oxalate-catabolic-process.yaml | maintained | oxalate catabolic process |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | GO:0033611 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | GO:0033611 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | GO:0033611 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | GO:0033611 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | GO:0033611 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | GO:0033611 | ========== 8252 passed, 3 skipped, 12 warnings in 2633.46s (0:43:53) =========== |
| just lint | passed | True | GO:0033611 | All checks passed. |
| just render-pages | passed | True | GO:0033611 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | GO:0033611 | Regenerated mapping export is byte-identical; neither target carries source mappings. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch32/kgx | passed | True | GO:0033611 | All 21 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | GO:0033611 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: GO:0033611.

Reviewed O06644 entry144/sequence3 has428residues; P40149 entry127/sequence1 has568residues, both taxon847. Current protein and QuickGO objects exactly match historical reference hashes. Native and recombinant Frc sources are distinct; historical Oxc product wording and oligomer interpretations remain explicit. Reference annotations do not establish isolated-subunit sufficiency.

### Material chemistry and pathway direction

graph: supported. Targets: GO:0033611.

Rhea16546/19334 retain eight balanced material roles; independent ChEBI formulas and charges verify net oxalate plus proton to formate and carbon dioxide. Formyl-CoA regeneration now explicitly feeds the transferase. Active unrestricted QuickGO0033611 and step1/2 versus2/2 UniProt annotations establish bounded route membership rather than a route-specific GO definition.

### Bounded primary causal evidence

evidence: supported. Targets: GO:0033611.

All eight primary abstracts were inspected. The1990 native and1997 recombinant Frc activity evidence is separately qualified. The2005 Oxc main scientific body, Methods and captions were read as an attributed indexed primary transcription, supporting the bounded additional experimental context. No original PDF or figure pixels were obtained for that paper.

### Bidirectional source coverage

completeness: supported. Targets: GO:0033611.

Whole baseline and complete final draft read. All15baseline facts have explicit dispositions. Eight material roles balance, two exact chemical handoffs include formyl-CoA recycling, and six edges add separated activity/cofactor/regulatory context. Twelve participants and two reactions;24primary quote instances verified. No source mappings present.

### Unresolved primary and preparation scope

evidence: unknown. Targets: GO:0033611.

Most older sources remain abstract-only. Indexed2005 text has imperfect mathematical glyphs and column order; no numerical fit constants, atomic catalytic pathway, physiological metal exclusivity or proven ADP activation site is asserted. Original figures and supplements unavailable. Transport, ATP coupling and Frc side reactions remain outside this two-enzyme graph.

### Native and generated agreement

representation: supported. Targets: GO:0033611.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | GO:0033611; UniProtKB:O06644/P40149; Rhea16545/19333 families; ChEBI255; PMID:2361939,9150242,15213226,16216870,17637344,2708315,3994481,8157618; Current QuickGO/UniProt source objects; exact Rhea/ChEBI replay; primary Europe PMC abstracts; attributed2005 indexed PDF transcription and preserved web extraction responses. | supports | Rhea16546/19334 retain eight balanced material roles; independent ChEBI formulas and charges verify net oxalate plus proton to formate and carbon dioxide. Formyl-CoA regeneration now explicitly feeds the transferase. Active unrestricted QuickGO0033611 and step1/2 versus2/2 UniProt annotations establish bounded route membership rather than a route-specific GO definition. |
| identity | GO:0033611; UniProtKB:O06644/P40149; Rhea16545/19333 families; ChEBI255; PMID:2361939,9150242,15213226,16216870,17637344,2708315,3994481,8157618; Current QuickGO/UniProt source objects; exact Rhea/ChEBI replay; primary Europe PMC abstracts; attributed2005 indexed PDF transcription and preserved web extraction responses. | supports | Reviewed O06644 entry144/sequence3 has428residues; P40149 entry127/sequence1 has568residues, both taxon847. Current protein and QuickGO objects exactly match historical reference hashes. Native and recombinant Frc sources are distinct; historical Oxc product wording and oligomer interpretations remain explicit. Reference annotations do not establish isolated-subunit sufficiency. |
| primary | GO:0033611; UniProtKB:O06644/P40149; Rhea16545/19333 families; ChEBI255; PMID:2361939,9150242,15213226,16216870,17637344,2708315,3994481,8157618; Current QuickGO/UniProt source objects; exact Rhea/ChEBI replay; primary Europe PMC abstracts; attributed2005 indexed PDF transcription and preserved web extraction responses. | supports | All eight primary abstracts were inspected. The1990 native and1997 recombinant Frc activity evidence is separately qualified. The2005 Oxc main scientific body, Methods and captions were read as an attributed indexed primary transcription, supporting the bounded additional experimental context. No original PDF or figure pixels were obtained for that paper. |
| boundaries | GO:0033611; UniProtKB:O06644/P40149; Rhea16545/19333 families; ChEBI255; PMID:2361939,9150242,15213226,16216870,17637344,2708315,3994481,8157618; Current QuickGO/UniProt source objects; exact Rhea/ChEBI replay; primary Europe PMC abstracts; attributed2005 indexed PDF transcription and preserved web extraction responses. | supports | Most older sources remain abstract-only. Indexed2005 text has imperfect mathematical glyphs and column order; no numerical fit constants, atomic catalytic pathway, physiological metal exclusivity or proven ADP activation site is asserted. Original figures and supplements unavailable. Transport, ATP coupling and Frc side reactions remain outside this two-enzyme graph. |
| projection | data/pathways/oxalate-catabolic-process.yaml; pages/records/GO_0033611.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 21 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/oxalate-oxalobacter-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Most older sources remain abstract-only. Indexed2005 text has imperfect mathematical glyphs and column order; no numerical fit constants, atomic catalytic pathway, physiological metal exclusivity or proven ADP activation site is asserted. Original figures and supplements unavailable. Transport, ATP coupling and Frc side reactions remain outside this two-enzyme graph.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Forty-five edges include twenty balanced material roles across five reactions, with explicit polymer n/n+1 states and formyl-CoA recycling. Five exact Rhea master authorities were added while all prior terms and mappings were preserved. Native, recombinant and indexed-text evidence retains experimental and access limitations.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T120339Z-oxalate-oxalobacter-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Oxalobacter oxalate catabolism
started_at: '2026-12-11T11:15:50Z'
finished_at: '2026-12-11T12:03:39Z'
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
summary: Twenty-one edges preserve the two-enzyme route, establish both exact material
  handoffs and distinguish source annotations from native and recombinant experiments.
  Regulatory and cofactor additions remain bounded by the inspected evidence; GO:0033611
  does not uniquely identify this route.
source:
  git_revision: 0ee0d412b4b55c0fc59d80da810dff79c1551178
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 88036715a12291b357d603b338ff84b71be4aa7a85f20b12116aeb27c605d157
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: a48b1ce36419ea8efc813d6ea3f7393bf01da6292f30070e8de0362a1c5bc5d4
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 4d0bd1cd6c31e02d1936472f1f82befcd93d09f8166463b7bda8161dfbf6f150
    role: context
  - path: data/pathways/oxalate-catabolic-process.yaml
    sha256: ce2ae89c9220e82b6efee184ebcc5407df64d97fdbb2b2579c052ecb04708cb2
    role: target
  - path: research/causal_graphs/2026-12-10/cohort-thirty-to-thirty-two-regressions.json
    sha256: 8fcc427638b0cbabb31e4ab398854ab9be07315fd8ec1724a616fbb647ac73d8
    role: context
  - path: research/causal_graphs/2026-12-10/oxalate-oxalobacter-sources.json
    sha256: 49b22b5bb0a654d474bf04ab77348af0de95cc21f1e1871176ba52dbd1ea4aea
    role: context
  - path: research/causal_graphs/2026-12-10/oxalate-source-provenance-repair.json
    sha256: 5a051f9ecced59a9ea40d8530a039e373a52d2b03b286954e3304f75e40dde94
    role: context
  - path: research/causal_graphs/2026-12-10/thirty-second-batch-authority-additions.json
    sha256: 98fc8330b9f1cebd2486a3f0ab5101815fa5905bcdc46e8ac5b40c54cbeddfa1
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: GO:0033611
  path: data/pathways/oxalate-catabolic-process.yaml
  label: oxalate catabolic process
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/oxalate-catabolic-process.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - GO:0033611
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0033611
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0033611
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0033611
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0033611
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - GO:0033611
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2633.46s (0:43:53) ===========
  target_ids:
  - GO:0033611
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - GO:0033611
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - GO:0033611
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated mapping export is byte-identical; neither target carries source
    mappings.
  target_ids:
  - GO:0033611
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch32/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch32/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 21 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - GO:0033611
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - GO:0033611
evidence:
- evidence_id: native
  kind: database
  reference: GO:0033611; UniProtKB:O06644/P40149; Rhea16545/19333 families; ChEBI255;
    PMID:2361939,9150242,15213226,16216870,17637344,2708315,3994481,8157618
  locator: Current QuickGO/UniProt source objects; exact Rhea/ChEBI replay; primary
    Europe PMC abstracts; attributed2005 indexed PDF transcription and preserved web
    extraction responses.
  summary: Rhea16546/19334 retain eight balanced material roles; independent ChEBI
    formulas and charges verify net oxalate plus proton to formate and carbon dioxide.
    Formyl-CoA regeneration now explicitly feeds the transferase. Active unrestricted
    QuickGO0033611 and step1/2 versus2/2 UniProt annotations establish bounded route
    membership rather than a route-specific GO definition.
  accessed_at: '2026-12-11T12:03:39Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: GO:0033611; UniProtKB:O06644/P40149; Rhea16545/19333 families; ChEBI255;
    PMID:2361939,9150242,15213226,16216870,17637344,2708315,3994481,8157618
  locator: Current QuickGO/UniProt source objects; exact Rhea/ChEBI replay; primary
    Europe PMC abstracts; attributed2005 indexed PDF transcription and preserved web
    extraction responses.
  summary: Reviewed O06644 entry144/sequence3 has428residues; P40149 entry127/sequence1
    has568residues, both taxon847. Current protein and QuickGO objects exactly match
    historical reference hashes. Native and recombinant Frc sources are distinct;
    historical Oxc product wording and oligomer interpretations remain explicit. Reference
    annotations do not establish isolated-subunit sufficiency.
  accessed_at: '2026-12-11T12:03:39Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: GO:0033611; UniProtKB:O06644/P40149; Rhea16545/19333 families; ChEBI255;
    PMID:2361939,9150242,15213226,16216870,17637344,2708315,3994481,8157618
  locator: Current QuickGO/UniProt source objects; exact Rhea/ChEBI replay; primary
    Europe PMC abstracts; attributed2005 indexed PDF transcription and preserved web
    extraction responses.
  summary: All eight primary abstracts were inspected. The1990 native and1997 recombinant
    Frc activity evidence is separately qualified. The2005 Oxc main scientific body,
    Methods and captions were read as an attributed indexed primary transcription,
    supporting the bounded additional experimental context. No original PDF or figure
    pixels were obtained for that paper.
  accessed_at: '2026-12-11T12:03:39Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: GO:0033611; UniProtKB:O06644/P40149; Rhea16545/19333 families; ChEBI255;
    PMID:2361939,9150242,15213226,16216870,17637344,2708315,3994481,8157618
  locator: Current QuickGO/UniProt source objects; exact Rhea/ChEBI replay; primary
    Europe PMC abstracts; attributed2005 indexed PDF transcription and preserved web
    extraction responses.
  summary: Most older sources remain abstract-only. Indexed2005 text has imperfect
    mathematical glyphs and column order; no numerical fit constants, atomic catalytic
    pathway, physiological metal exclusivity or proven ADP activation site is asserted.
    Original figures and supplements unavailable. Transport, ATP coupling and Frc
    side reactions remain outside this two-enzyme graph.
  accessed_at: '2026-12-11T12:03:39Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/oxalate-catabolic-process.yaml; pages/records/GO_0033611.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T12:03:39Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 21 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/oxalate-oxalobacter-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T12:03:39Z'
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
  summary: Reviewed O06644 entry144/sequence3 has428residues; P40149 entry127/sequence1
    has568residues, both taxon847. Current protein and QuickGO objects exactly match
    historical reference hashes. Native and recombinant Frc sources are distinct;
    historical Oxc product wording and oligomer interpretations remain explicit. Reference
    annotations do not establish isolated-subunit sufficiency.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - GO:0033611
- assessment_id: material
  area: graph
  topic: Material chemistry and pathway direction
  outcome: supported
  summary: Rhea16546/19334 retain eight balanced material roles; independent ChEBI
    formulas and charges verify net oxalate plus proton to formate and carbon dioxide.
    Formyl-CoA regeneration now explicitly feeds the transferase. Active unrestricted
    QuickGO0033611 and step1/2 versus2/2 UniProt annotations establish bounded route
    membership rather than a route-specific GO definition.
  evidence_ids:
  - native
  target_ids:
  - GO:0033611
- assessment_id: causality
  area: evidence
  topic: Bounded primary causal evidence
  outcome: supported
  summary: All eight primary abstracts were inspected. The1990 native and1997 recombinant
    Frc activity evidence is separately qualified. The2005 Oxc main scientific body,
    Methods and captions were read as an attributed indexed primary transcription,
    supporting the bounded additional experimental context. No original PDF or figure
    pixels were obtained for that paper.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - GO:0033611
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: Whole baseline and complete final draft read. All15baseline facts have
    explicit dispositions. Eight material roles balance, two exact chemical handoffs
    include formyl-CoA recycling, and six edges add separated activity/cofactor/regulatory
    context. Twelve participants and two reactions;24primary quote instances verified.
    No source mappings present.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: O. formigenes taxon847 reference proteins; native preparations and recombinant
      E. coli assays are distinguished. Type-strain net metabolism does not substitute
      for purified-enzyme measurements.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Rhea16546/19334 retain eight balanced material roles; independent ChEBI
      formulas and charges verify net oxalate plus proton to formate and carbon dioxide.
      Formyl-CoA regeneration now explicitly feeds the transferase. Active unrestricted
      QuickGO0033611 and step1/2 versus2/2 UniProt annotations establish bounded route
      membership rather than a route-specific GO definition.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Whole baseline and complete final draft read. All15baseline facts have
      explicit dispositions. Eight material roles balance, two exact chemical handoffs
      include formyl-CoA recycling, and six edges add separated activity/cofactor/regulatory
      context. Twelve participants and two reactions;24primary quote instances verified.
      No source mappings present.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Primary experiments, formal chemistry, source-model assertions and reviewed
      annotations retain distinct evidence strength.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - GO:0033611
- assessment_id: limits
  area: evidence
  topic: Unresolved primary and preparation scope
  outcome: unknown
  summary: Most older sources remain abstract-only. Indexed2005 text has imperfect
    mathematical glyphs and column order; no numerical fit constants, atomic catalytic
    pathway, physiological metal exclusivity or proven ADP activation site is asserted.
    Original figures and supplements unavailable. Transport, ATP coupling and Frc
    side reactions remain outside this two-enzyme graph.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - GO:0033611
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - GO:0033611
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Most older sources remain abstract-only. Indexed2005 text has imperfect mathematical
  glyphs and column order; no numerical fit constants, atomic catalytic pathway, physiological
  metal exclusivity or proven ADP activation site is asserted. Original figures and
  supplements unavailable. Transport, ATP coupling and Frc side reactions remain outside
  this two-enzyme graph.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Forty-five edges
  include twenty balanced material roles across five reactions, with explicit polymer
  n/n+1 states and formyl-CoA recycling. Five exact Rhea master authorities were added
  while all prior terms and mappings were preserved. Native, recombinant and indexed-text
  evidence retains experimental and access limitations.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
