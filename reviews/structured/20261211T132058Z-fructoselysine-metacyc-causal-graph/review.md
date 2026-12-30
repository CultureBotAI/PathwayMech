# Scientific self-review of native fructoselysine and psicoselysine degradation

- Review: 20261211T132058Z-fructoselysine-metacyc-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T12:37:34Z
- Finished UTC: 2026-12-11T13:20:58Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Thirty-nine edges preserve the source-defined three-step route with balanced ionic chemistry, separate preparation scope and bounded regulatory context. Original primary and native data support the core; computational localization, assembly inference and unverified supplementary constructs remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 47230fa206965a0ec48751e3ae89703311ba6ba2.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY0-521 | data/pathways/fructoselysine-and-psicoselysine-degradation.yaml | maintained | fructoselysine and psicoselysine degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY0-521 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY0-521 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY0-521 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY0-521 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY0-521 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY0-521 | ========== 8252 passed, 3 skipped, 12 warnings in 2128.53s (0:35:28) =========== |
| just lint | passed | True | MetaCyc:PWY0-521 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY0-521 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY0-521 | Regenerated mapping export is byte-identical; six source-scoped protein mappings preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch34/kgx | passed | True | MetaCyc:PWY0-521 | All 39 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY0-521 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:PWY0-521.

MG1655 native annotations, current K-12 protein references, BL21-derived recombinant proteins and BW25113 reporter/deletion strains have separate scope. FrlC275/276-residue discrepancy and FrlB first/second starts prevent assuming full historical sequence identity. Start-primer translations match current reference N termini.

### Material chemistry and pathway direction

graph: supported. Targets: MetaCyc:PWY0-521.

Native reaction-list, predecessor fields, catalytic backlinks, two assemblies and exact chemical xrefs/InChI were inspected. Eleven material roles balance. RXN0-4841 reverse native layout equals selected Rhea28391. Native RXN0-963 retains beta-glucose6P58247, distinct from broader Rhea28382 product61548.

### Bounded primary causal evidence

evidence: supported. Targets: MetaCyc:PWY0-521.

The2002 complete indexed text and nine captions support kinase C6 phosphorylation, deglycase reversal and coupled-assay inhibition; original pixels unavailable. All five2004 figures and all nine2020 figures were inspected. FrlR DNA binding and reporter repression are direct; CRP attribution and phosphorylated-signal identity are inferential.

### Bidirectional source coverage

completeness: supported. Targets: MetaCyc:PWY0-521.

All35 baseline edges have dispositions.39 final edges include11 balanced material roles, three core memberships, two exact handoffs, native and separately qualified activities, metal/transport/regulatory context, three computational locations and conditional FrlD growth dependence.24 participants, three reactions and three preserved protein mappings.

### Unresolved primary and preparation scope

evidence: unknown. Targets: MetaCyc:PWY0-521.

FrlC and FrlB assembly counts are native annotations supported by apparent gel-filtration mass, not resolved integer assembly. Cytosol annotations carry EV-COMP-AINF. FrlR/RpoH construct tables S2/S3 are unavailable; FrlR UTRA dimer does not prove native full-length stoichiometry. Glucose dose and reporter timing differ across article sections.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY0-521.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:PWY0-521; three reaction/catalyst frames and nine exact chemical frames; seven current UniProt entries; Rhea28378/28382/28390 families; ChEBI255; PMID:12147680,14641112,32979851; Original MetaCyc22.5 XML; current reviewed UniProt JSON; retained Rhea142 and ChEBI255 replay; complete indexed2002 text/captions; original2004 six-page PDF; original thesis physical85-100 published2020 article, nine figures. | supports | Native reaction-list, predecessor fields, catalytic backlinks, two assemblies and exact chemical xrefs/InChI were inspected. Eleven material roles balance. RXN0-4841 reverse native layout equals selected Rhea28391. Native RXN0-963 retains beta-glucose6P58247, distinct from broader Rhea28382 product61548. |
| identity | MetaCyc:PWY0-521; three reaction/catalyst frames and nine exact chemical frames; seven current UniProt entries; Rhea28378/28382/28390 families; ChEBI255; PMID:12147680,14641112,32979851; Original MetaCyc22.5 XML; current reviewed UniProt JSON; retained Rhea142 and ChEBI255 replay; complete indexed2002 text/captions; original2004 six-page PDF; original thesis physical85-100 published2020 article, nine figures. | supports | MG1655 native annotations, current K-12 protein references, BL21-derived recombinant proteins and BW25113 reporter/deletion strains have separate scope. FrlC275/276-residue discrepancy and FrlB first/second starts prevent assuming full historical sequence identity. Start-primer translations match current reference N termini. |
| primary | MetaCyc:PWY0-521; three reaction/catalyst frames and nine exact chemical frames; seven current UniProt entries; Rhea28378/28382/28390 families; ChEBI255; PMID:12147680,14641112,32979851; Original MetaCyc22.5 XML; current reviewed UniProt JSON; retained Rhea142 and ChEBI255 replay; complete indexed2002 text/captions; original2004 six-page PDF; original thesis physical85-100 published2020 article, nine figures. | supports | The2002 complete indexed text and nine captions support kinase C6 phosphorylation, deglycase reversal and coupled-assay inhibition; original pixels unavailable. All five2004 figures and all nine2020 figures were inspected. FrlR DNA binding and reporter repression are direct; CRP attribution and phosphorylated-signal identity are inferential. |
| boundaries | MetaCyc:PWY0-521; three reaction/catalyst frames and nine exact chemical frames; seven current UniProt entries; Rhea28378/28382/28390 families; ChEBI255; PMID:12147680,14641112,32979851; Original MetaCyc22.5 XML; current reviewed UniProt JSON; retained Rhea142 and ChEBI255 replay; complete indexed2002 text/captions; original2004 six-page PDF; original thesis physical85-100 published2020 article, nine figures. | supports | FrlC and FrlB assembly counts are native annotations supported by apparent gel-filtration mass, not resolved integer assembly. Cytosol annotations carry EV-COMP-AINF. FrlR/RpoH construct tables S2/S3 are unavailable; FrlR UTRA dimer does not prove native full-length stoichiometry. Glucose dose and reporter timing differ across article sections. |
| projection | data/pathways/fructoselysine-and-psicoselysine-degradation.yaml; pages/records/MetaCyc_PWY0-521.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 39 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/fructoselysine-metacyc-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- FrlC and FrlB assembly counts are native annotations supported by apparent gel-filtration mass, not resolved integer assembly. Cytosol annotations carry EV-COMP-AINF. FrlR/RpoH construct tables S2/S3 are unavailable; FrlR UTRA dimer does not prove native full-length stoichiometry. Glucose dose and reporter timing differ across article sections.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Sixty-nine edges include twenty-two balanced material roles across two source-specific three-reaction pathways. One exact Rhea master authority was added; all prior terms and six protein mappings were preserved. Native PathBank corrections, beta-product boundaries, experimental constructs, computational localization and regulatory inference remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T132058Z-fructoselysine-metacyc-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of native fructoselysine and psicoselysine degradation
started_at: '2026-12-11T12:37:34Z'
finished_at: '2026-12-11T13:20:58Z'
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
summary: Thirty-nine edges preserve the source-defined three-step route with balanced
  ionic chemistry, separate preparation scope and bounded regulatory context. Original
  primary and native data support the core; computational localization, assembly inference
  and unverified supplementary constructs remain explicit.
source:
  git_revision: 47230fa206965a0ec48751e3ae89703311ba6ba2
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 88036715a12291b357d603b338ff84b71be4aa7a85f20b12116aeb27c605d157
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 851ef0af1be291a882f0ab2a8c1a73975cb0f7b839157edd999e534859666271
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 4d0bd1cd6c31e02d1936472f1f82befcd93d09f8166463b7bda8161dfbf6f150
    role: context
  - path: data/pathways/fructoselysine-and-psicoselysine-degradation.yaml
    sha256: cd7facef197920c30c73d4d3ef6ec52dd24f3c1996f0b4da8603a6b2525b0cc6
    role: target
  - path: research/causal_graphs/2026-12-10/fructoselysine-metacyc-sources.json
    sha256: 8b4f3989e36f540885843a94451c9649837b235664a77dac38a6edf2f1a59da6
    role: context
  - path: research/causal_graphs/2026-12-10/thirty-fourth-batch-authority-additions.json
    sha256: 425ef6efeeec1e04eb4ff474e934b0344ad518ba67e5a7a65f4bc1933b254d41
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY0-521
  path: data/pathways/fructoselysine-and-psicoselysine-degradation.yaml
  label: fructoselysine and psicoselysine degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/fructoselysine-and-psicoselysine-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY0-521
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-521
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-521
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-521
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-521
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-521
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2128.53s (0:35:28) ===========
  target_ids:
  - MetaCyc:PWY0-521
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY0-521
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY0-521
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated mapping export is byte-identical; six source-scoped protein
    mappings preserved.
  target_ids:
  - MetaCyc:PWY0-521
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch34/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch34/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 39 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY0-521
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY0-521
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:PWY0-521; three reaction/catalyst frames and nine exact chemical
    frames; seven current UniProt entries; Rhea28378/28382/28390 families; ChEBI255;
    PMID:12147680,14641112,32979851
  locator: Original MetaCyc22.5 XML; current reviewed UniProt JSON; retained Rhea142
    and ChEBI255 replay; complete indexed2002 text/captions; original2004 six-page
    PDF; original thesis physical85-100 published2020 article, nine figures.
  summary: Native reaction-list, predecessor fields, catalytic backlinks, two assemblies
    and exact chemical xrefs/InChI were inspected. Eleven material roles balance.
    RXN0-4841 reverse native layout equals selected Rhea28391. Native RXN0-963 retains
    beta-glucose6P58247, distinct from broader Rhea28382 product61548.
  accessed_at: '2026-12-11T13:20:58Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc:PWY0-521; three reaction/catalyst frames and nine exact chemical
    frames; seven current UniProt entries; Rhea28378/28382/28390 families; ChEBI255;
    PMID:12147680,14641112,32979851
  locator: Original MetaCyc22.5 XML; current reviewed UniProt JSON; retained Rhea142
    and ChEBI255 replay; complete indexed2002 text/captions; original2004 six-page
    PDF; original thesis physical85-100 published2020 article, nine figures.
  summary: MG1655 native annotations, current K-12 protein references, BL21-derived
    recombinant proteins and BW25113 reporter/deletion strains have separate scope.
    FrlC275/276-residue discrepancy and FrlB first/second starts prevent assuming
    full historical sequence identity. Start-primer translations match current reference
    N termini.
  accessed_at: '2026-12-11T13:20:58Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: MetaCyc:PWY0-521; three reaction/catalyst frames and nine exact chemical
    frames; seven current UniProt entries; Rhea28378/28382/28390 families; ChEBI255;
    PMID:12147680,14641112,32979851
  locator: Original MetaCyc22.5 XML; current reviewed UniProt JSON; retained Rhea142
    and ChEBI255 replay; complete indexed2002 text/captions; original2004 six-page
    PDF; original thesis physical85-100 published2020 article, nine figures.
  summary: The2002 complete indexed text and nine captions support kinase C6 phosphorylation,
    deglycase reversal and coupled-assay inhibition; original pixels unavailable.
    All five2004 figures and all nine2020 figures were inspected. FrlR DNA binding
    and reporter repression are direct; CRP attribution and phosphorylated-signal
    identity are inferential.
  accessed_at: '2026-12-11T13:20:58Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: MetaCyc:PWY0-521; three reaction/catalyst frames and nine exact chemical
    frames; seven current UniProt entries; Rhea28378/28382/28390 families; ChEBI255;
    PMID:12147680,14641112,32979851
  locator: Original MetaCyc22.5 XML; current reviewed UniProt JSON; retained Rhea142
    and ChEBI255 replay; complete indexed2002 text/captions; original2004 six-page
    PDF; original thesis physical85-100 published2020 article, nine figures.
  summary: FrlC and FrlB assembly counts are native annotations supported by apparent
    gel-filtration mass, not resolved integer assembly. Cytosol annotations carry
    EV-COMP-AINF. FrlR/RpoH construct tables S2/S3 are unavailable; FrlR UTRA dimer
    does not prove native full-length stoichiometry. Glucose dose and reporter timing
    differ across article sections.
  accessed_at: '2026-12-11T13:20:58Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/fructoselysine-and-psicoselysine-degradation.yaml; pages/records/MetaCyc_PWY0-521.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T13:20:58Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 39 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/fructoselysine-metacyc-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T13:20:58Z'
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
  summary: MG1655 native annotations, current K-12 protein references, BL21-derived
    recombinant proteins and BW25113 reporter/deletion strains have separate scope.
    FrlC275/276-residue discrepancy and FrlB first/second starts prevent assuming
    full historical sequence identity. Start-primer translations match current reference
    N termini.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:PWY0-521
- assessment_id: material
  area: graph
  topic: Material chemistry and pathway direction
  outcome: supported
  summary: Native reaction-list, predecessor fields, catalytic backlinks, two assemblies
    and exact chemical xrefs/InChI were inspected. Eleven material roles balance.
    RXN0-4841 reverse native layout equals selected Rhea28391. Native RXN0-963 retains
    beta-glucose6P58247, distinct from broader Rhea28382 product61548.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:PWY0-521
- assessment_id: causality
  area: evidence
  topic: Bounded primary causal evidence
  outcome: supported
  summary: The2002 complete indexed text and nine captions support kinase C6 phosphorylation,
    deglycase reversal and coupled-assay inhibition; original pixels unavailable.
    All five2004 figures and all nine2020 figures were inspected. FrlR DNA binding
    and reporter repression are direct; CRP attribution and phosphorylated-signal
    identity are inferential.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:PWY0-521
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All35 baseline edges have dispositions.39 final edges include11 balanced
    material roles, three core memberships, two exact handoffs, native and separately
    qualified activities, metal/transport/regulatory context, three computational
    locations and conditional FrlD growth dependence.24 participants, three reactions
    and three preserved protein mappings.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: MG1655 native annotations; K-12 reference proteins; BL21 biochemical preparations;
      BW25113/JW3337/JW5698/JW3778 reporter and growth backgrounds.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Native reaction-list, predecessor fields, catalytic backlinks, two assemblies
      and exact chemical xrefs/InChI were inspected. Eleven material roles balance.
      RXN0-4841 reverse native layout equals selected Rhea28391. Native RXN0-963 retains
      beta-glucose6P58247, distinct from broader Rhea28382 product61548.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All35 baseline edges have dispositions.39 final edges include11 balanced
      material roles, three core memberships, two exact handoffs, native and separately
      qualified activities, metal/transport/regulatory context, three computational
      locations and conditional FrlD growth dependence.24 participants, three reactions
      and three preserved protein mappings.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Original experiments, indexed primary text, formal chemistry and computational
      native annotations have distinct evidence strength.
    definition: Scope checked against inspected evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PWY0-521
- assessment_id: limits
  area: evidence
  topic: Unresolved primary and preparation scope
  outcome: unknown
  summary: FrlC and FrlB assembly counts are native annotations supported by apparent
    gel-filtration mass, not resolved integer assembly. Cytosol annotations carry
    EV-COMP-AINF. FrlR/RpoH construct tables S2/S3 are unavailable; FrlR UTRA dimer
    does not prove native full-length stoichiometry. Glucose dose and reporter timing
    differ across article sections.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:PWY0-521
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY0-521
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- FrlC and FrlB assembly counts are native annotations supported by apparent gel-filtration
  mass, not resolved integer assembly. Cytosol annotations carry EV-COMP-AINF. FrlR/RpoH
  construct tables S2/S3 are unavailable; FrlR UTRA dimer does not prove native full-length
  stoichiometry. Glucose dose and reporter timing differ across article sections.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Sixty-nine edges
  include twenty-two balanced material roles across two source-specific three-reaction
  pathways. One exact Rhea master authority was added; all prior terms and six protein
  mappings were preserved. Native PathBank corrections, beta-product boundaries, experimental
  constructs, computational localization and regulatory inference remain explicit.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
