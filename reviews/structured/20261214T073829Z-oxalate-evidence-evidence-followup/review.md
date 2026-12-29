# Scientific successor review of oxalate catabolic process

- Review: 20261214T073829Z-oxalate-evidence-evidence-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T07:37:53Z
- Finished UTC: 2026-12-14T07:38:29Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Four primary-paper paraphrases become short exact quotations; their interpretations remain in descriptions. All 21 triples, eight material coefficients and both exact chemical handoffs are preserved.

## Scope And Provenance

Complete maintained microbial pathway and generated projection, with exact-source reuse and the bounded follow-up changes.

Selection: One exact microbial pathway from the285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 35f365b888f52669e33d1a4a1794b32618102fb7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| GO:0033611 | data/pathways/oxalate-catabolic-process.yaml | maintained | oxalate catabolic process |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | GO:0033611 | Actual check exited0 at 2026-12-14T06:39:04.047598+00:00. Scientific support is assessed separately. |
| just sssom-export | passed | True | GO:0033611 | Actual check exited0 at 2026-12-14T06:39:54.722389+00:00. Scientific support is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/followup-chorismate-oxalate-preq0/kgx | passed | True | GO:0033611 | Actual check exited0 at 2026-12-14T06:40:45.282809+00:00. Scientific support is assessed separately. |
| just lint | passed | True | GO:0033611 | Actual check exited0 at 2026-12-14T06:40:45.664094+00:00. Scientific support is assessed separately. |
| just validate-strict | passed | True | GO:0033611 | Actual check exited0 at 2026-12-14T06:41:57.515190+00:00. Scientific support is assessed separately. |
| just check-identifiers | passed | True | GO:0033611 | Actual check exited0 at 2026-12-14T06:42:54.224940+00:00. Scientific support is assessed separately. |
| just validate-history | passed | True | GO:0033611 | Actual check exited0 at 2026-12-14T06:43:09.324581+00:00. Scientific support is assessed separately. |
| just check-pages | passed | True | GO:0033611 | Actual check exited0 at 2026-12-14T06:44:56.234335+00:00. Scientific support is assessed separately. |
| just validate | passed | True | GO:0033611 | Actual check exited0 at 2026-12-14T06:50:50.251864+00:00. Scientific support is assessed separately. |
| just test | passed | True | GO:0033611 | ========== 8294 passed, 3 skipped, 12 warnings in 2792.33s (0:46:32) =========== |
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

### Source representation and unchanged biological scope

evidence: supported. Targets: GO:0033611.

Four primary-paper paraphrases become short exact quotations; their interpretations remain in descriptions. All 21 triples, eight material coefficients and both exact chemical handoffs are preserved.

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
| followup | PMID:16216870; PMID:2361939; PMID:3994481; PMID:9150242; Source-specific fields in research/causal_graphs/2026-12-10/chorismate-oxalate-preq0-evidence-followup-curation.json for GO:0033611; exact original/library-object/catalog hashes and candidate reading receipt retained. | supports | Four primary-paper paraphrases become short exact quotations; their interpretations remain in descriptions. All 21 triples, eight material coefficients and both exact chemical handoffs are preserved. Native and recombinant preparations remain distinct. Conflicting dimer/tetramer interpretations, abstract-only older evidence and unavailable 2005 figure pixels are retained; organism-level proton consumption is not a purified two-enzyme observation. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Most older sources remain abstract-only. Indexed2005 text has imperfect mathematical glyphs and column order; no numerical fit constants, atomic catalytic pathway, physiological metal exclusivity or proven ADP activation site is asserted. Original figures and supplements unavailable. Transport, ATP coupling and Frc side reactions remain outside this two-enzyme graph.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- Native and recombinant preparations remain distinct. Conflicting dimer/tetramer interpretations, abstract-only older evidence and unavailable 2005 figure pixels are retained; organism-level proton consumption is not a purified two-enzyme observation.
- Unchanged scientific assessments reuse the exact previously read native/source baseline and immutable prior review. All bounded candidate changes and final rendered differences require explicit reading; no unavailable full Methods or new biological experiment is inferred.
- All285 native files and all frozen technical inputs remained unchanged throughout the full test run.
- Earlier complete source/record/projection readings are reused only through exact baseline hashes, with all bounded candidate and final rendered changes read.
- Finding dispositions concern the maintained assertions and do not resolve unavailable primary experiments or imply whole-corpus completion.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T073829Z-oxalate-evidence-evidence-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of oxalate catabolic process
started_at: '2026-12-14T07:37:53Z'
finished_at: '2026-12-14T07:38:29Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: Same agent curated and reassessed the complete target; no independent
    or human approval.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: pass_with_limitations
scientific_review: true
summary: Four primary-paper paraphrases become short exact quotations; their interpretations
  remain in descriptions. All 21 triples, eight material coefficients and both exact
  chemical handoffs are preserved.
source:
  git_revision: 35f365b888f52669e33d1a4a1794b32618102fb7
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 1770d8e79533c12a76ec91dde25c39d4c0f99f5026a096e5e0d7d1e4c93504ba
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 002627dbcd699eb32e8fd4b0ac227f503173d48d824ab880a2353af6d95e6d48
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: c45701a0915b598520699f180426a808e1ae96ba402e5ba09188c72df131e44f
    role: context
  - path: data/pathways/oxalate-catabolic-process.yaml
    sha256: bb04fe28f4b2c64ec116b1cf19b28bae31283581c563e93811b6f38c59ba5cd9
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 04a914058eed153260c681f4f131cb9aff7063693d7f36b18a4d088b01659ba9
    role: context
  - path: research/causal_graphs/2026-12-10/chorismate-oxalate-preq0-evidence-followup-curation.json
    sha256: 21256f03e9a71b31483d8062779db6892176fdcce0567428b54350e9c5e088ca
    role: context
  - path: reviews/structured/20261211T120339Z-oxalate-oxalobacter-causal-graph/review.yaml
    sha256: 545316d5a8bae13a430aa354494dd4f95f9e383afb821e3a9980c1de094c7b9d
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: 2e45ba21ec5df6232a0675cc4e09e9442fd10abec7185bf55e842a296f2a3a64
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
  description: Complete maintained microbial pathway and generated projection, with
    exact-source reuse and the bounded follow-up changes.
  selection: One exact microbial pathway from the285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - GO:0033611
checks:
- check_id: gate-1
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T06:39:04.047598+00:00. Scientific support
    is assessed separately.
  target_ids:
  - GO:0033611
- check_id: gate-2
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T06:39:54.722389+00:00. Scientific support
    is assessed separately.
  target_ids:
  - GO:0033611
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/followup-chorismate-oxalate-preq0/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/followup-chorismate-oxalate-preq0/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T06:40:45.282809+00:00. Scientific support
    is assessed separately.
  target_ids:
  - GO:0033611
- check_id: gate-4
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T06:40:45.664094+00:00. Scientific support
    is assessed separately.
  target_ids:
  - GO:0033611
- check_id: gate-5
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T06:41:57.515190+00:00. Scientific support
    is assessed separately.
  target_ids:
  - GO:0033611
- check_id: gate-6
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T06:42:54.224940+00:00. Scientific support
    is assessed separately.
  target_ids:
  - GO:0033611
- check_id: gate-7
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T06:43:09.324581+00:00. Scientific support
    is assessed separately.
  target_ids:
  - GO:0033611
- check_id: gate-8
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T06:44:56.234335+00:00. Scientific support
    is assessed separately.
  target_ids:
  - GO:0033611
- check_id: gate-9
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T06:50:50.251864+00:00. Scientific support
    is assessed separately.
  target_ids:
  - GO:0033611
- check_id: gate-10
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8294 passed, 3 skipped, 12 warnings in 2792.33s (0:46:32) ===========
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
  accessed_at: '2026-12-14T06:42:22Z'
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
- evidence_id: followup
  kind: primary_source
  reference: PMID:16216870; PMID:2361939; PMID:3994481; PMID:9150242
  locator: Source-specific fields in research/causal_graphs/2026-12-10/chorismate-oxalate-preq0-evidence-followup-curation.json
    for GO:0033611; exact original/library-object/catalog hashes and candidate reading
    receipt retained.
  summary: Four primary-paper paraphrases become short exact quotations; their interpretations
    remain in descriptions. All 21 triples, eight material coefficients and both exact
    chemical handoffs are preserved. Native and recombinant preparations remain distinct.
    Conflicting dimer/tetramer interpretations, abstract-only older evidence and unavailable
    2005 figure pixels are retained; organism-level proton consumption is not a purified
    two-enzyme observation.
  support: supports
  accessed_at: '2026-12-13T23:03:00Z'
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
  evidence_ids:
  - projection
  target_ids:
  - GO:0033611
- assessment_id: evidence-followup
  area: evidence
  topic: Source representation and unchanged biological scope
  outcome: supported
  summary: Four primary-paper paraphrases become short exact quotations; their interpretations
    remain in descriptions. All 21 triples, eight material coefficients and both exact
    chemical handoffs are preserved.
  evidence_ids:
  - followup
  dimensions:
  - name: evidence_tier
    value: Primary prose is quoted briefly; table, figure and deposited-structure
      observations remain traceable assertions. Interpretation and unresolved limits
      stay in descriptions.
    definition: Source representation checked separately from biological support.
    evidence_ids:
    - followup
  - name: taxon_condition
    value: Native and recombinant preparations remain distinct. Conflicting dimer/tetramer
      interpretations, abstract-only older evidence and unavailable 2005 figure pixels
      are retained; organism-level proton consumption is not a purified two-enzyme
      observation.
    definition: Exact experimental preparation and unresolved scope retained.
    evidence_ids:
    - followup
  target_ids:
  - GO:0033611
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
- Native and recombinant preparations remain distinct. Conflicting dimer/tetramer
  interpretations, abstract-only older evidence and unavailable 2005 figure pixels
  are retained; organism-level proton consumption is not a purified two-enzyme observation.
- Unchanged scientific assessments reuse the exact previously read native/source baseline
  and immutable prior review. All bounded candidate changes and final rendered differences
  require explicit reading; no unavailable full Methods or new biological experiment
  is inferred.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261211T120339Z-oxalate-oxalobacter-causal-graph
  relationship: Successor observation of the updated complete target. The prior observation
    had no findings; its limitations are preserved. Immutable history is preserved.
notes:
- All285 native files and all frozen technical inputs remained unchanged throughout
  the full test run.
- Earlier complete source/record/projection readings are reused only through exact
  baseline hashes, with all bounded candidate and final rendered changes read.
- Finding dispositions concern the maintained assertions and do not resolve unavailable
  primary experiments or imply whole-corpus completion.
```
