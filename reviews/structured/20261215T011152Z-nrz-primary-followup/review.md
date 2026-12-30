# Scientific successor review of nitrate reduction VIII (dissimilatory)

- Review: 20261215T011152Z-nrz-primary-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T01:11:45.802689Z
- Finished UTC: 2026-12-15T01:11:52.320725Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 100-edge E. coli nitrate graph gains preparation-scoped NRZ catalysis and RpoS regulation evidence on six existing assertions. Expression and physiological effects remain distinct from direct regulator binding, and the conflicting whole-complex multiplicities remain unresolved.

## Scope And Provenance

Complete current microbial record and generated projection; source-specific followup and explicit predecessor finding reassessment.

Selection: One exact record from the thirteen applied primary-evidence followups.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 825efba96231630de7b4173074d13bceb224ada7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY0-1352 | data/pathways/nitrate-reduction-viii.yaml | maintained | nitrate reduction VIII (dissimilatory) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:PWY0-1352 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just sssom-export | passed | True | MetaCyc:PWY0-1352 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/kgx | passed | True | MetaCyc:PWY0-1352 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just lint | passed | True | MetaCyc:PWY0-1352 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just validate-strict | passed | True | MetaCyc:PWY0-1352 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY0-1352 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY0-1352 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY0-1352 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just validate | passed | True | MetaCyc:PWY0-1352 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just test | passed | True | MetaCyc:PWY0-1352 | 8344 passed, 3 skipped, 22 warnings in 2449.30s (0:40:49) |
| git diff --check | passed | True | MetaCyc:PWY0-1352 | No whitespace errors. |

## Scientific And Domain Assessments

### Current microbial pathway and source-scoped causal representation

graph: supported. Targets: MetaCyc:PWY0-1352.

The 100-edge E. coli nitrate graph gains preparation-scoped NRZ catalysis and RpoS regulation evidence on six existing assertions. Expression and physiological effects remain distinct from direct regulator binding, and the conflicting whole-complex multiplicities remain unresolved.

### Followup experiments, identity and preparation limits

evidence: supported. Targets: MetaCyc:PWY0-1352.

The inspected 1999 original strengthens six existing NRZ/RpoS context assertions at its measured genetic and physiological scope. Expression response and biochemical activity remain distinct from direct regulator binding or assembly measurement.

### Finding disposition and remaining scientific limits

completeness: concern. Targets: MetaCyc:PWY0-1352.

Continue the NRZ assembly-multiplicity finding. No measured whole-complex ratio follows from the new regulation evidence.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY0-1352.

Complete final projection reading and all target edge comparisons preserve the current biological assertions and their qualifications.

## Findings

### nrz-assembly-conflict: NRZ assembly annotations do not establish one measured component ratio

major / open / confirmed; issue key: nitrate-viii-20261213-nrz-assembly.

The native NRZ complex and its protein annotations give conflicting component multiplicities. Current explicit coefficients formalize one source object, but neither inspected abstracts nor source labels resolve a measured whole-complex ratio. The limitation is retained instead of choosing a physical assembly from molecular-mass estimates.

## Recommended Actions And Acceptance Checks

### resolve-nrz-assembly-conflict

Inspect original NRZ purification/composition evidence and source-version history, distinguish per-subunit cofactors from total complex multiplicities, and retain source-specific counts until a supported assembly interpretation is available.

- Preserve exact source versions, organism and preparation boundaries; do not replace unavailable originals with older snapshots without documenting changes.
- Save supported record changes through native history, run required gates, inspect generated projections and persist a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc/EcoCyc, UniProt, ChEBI255, GO2026-07-26 and Rhea142 as applicable; draft-identifier-check.json; selected-source-files.json; draft-report.json; denit-coefficient-mapping-proof.json; denit-protein-replay.json; ecoli-evidence-replay.json; ecoli-additional-chemical-proof.json | supports | Historical observation preserved from predecessor 20261214T171951Z-nitrate-dissimilatory-ecoli-causal-graph: All110 reference files are retained and hash-verified.26 material,20 native assembly and17 per-subunit cofactor coefficients are explicit.25 identifier mappings and seven additional chemical identities are verified. Seven quotation occurrences match exact originals, including the later BL21FS construct excerpt. Native component annotations are not promoted to measured assembly stoichiometry. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| chemistry | MetaCyc:PWY0-1352; denit-formal-chemistry-proof.json; denit-older-source-comparison.json; ecoli-chemistry-proof.json | supports | Historical observation preserved from predecessor 20261214T171951Z-nitrate-dissimilatory-ecoli-causal-graph: Four oriented projections of two biological events independently balance by element, charge and polymer repeat count. Menaquinone/menaquinol retain shared generic repeat index n. Formal balance does not determine native pumping stoichiometry or physiological quinone preference. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| primary | PMID:27118783,34026733,31186428,34135385,34308841,35087069; sixteen additional indexed primary abstracts; primary-reading-progress.json; ecoli-indexed-primary-reading-receipt.json; denit-primary-reading-progress.json; denit-additional-reading-receipt.json; denit-structure-sequence-proof.json | supports | Historical observation preserved from predecessor 20261214T171951Z-nitrate-dissimilatory-ecoli-causal-graph: Six scientific main texts and16 indexed abstracts retain distinct scopes. Tagged/reconstituted preparations, quinone analogues, relative coupling, time/growth-phase effects and proposed models remain separate. The historical outward Nar catalytic-orientation proposal is not adopted over later structure. NRZ abstract and native annotation evidence do not resolve conflicting assembly counts. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| projection | data/pathways/nitrate-reduction-viii.yaml; pages/records/MetaCyc_PWY0-1352.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Historical observation preserved from predecessor 20261214T171951Z-nitrate-dissimilatory-ecoli-causal-graph: Complete target and generated semantic projection read; all 100 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/nitrate-dissimilatory-ecoli-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Historical observation preserved from predecessor 20261214T171951Z-nitrate-dissimilatory-ecoli-causal-graph: Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| current-native | data/pathways/nitrate-reduction-viii.yaml; Complete applied native record, including all participants, reactions, edge evidence, source references and qualifiers. | supports | The current record has 100 edges and 110 references. Exact final inputs were inspected; new claims retain the source and preparation limits documented in the current curation report. |
| current-followup | research/causal_graphs/2026-12-10/final-primary-followups-curation.json; The nrz record, exact source-specific candidate and primary-evidence bindings; corresponding native edge and nested-mechanism evidence locators. | supports | The inspected 1999 original strengthens six existing NRZ/RpoS context assertions at its measured genetic and physiological scope. Expression response and biochemical activity remain distinct from direct regulator binding or assembly measurement. |
| current-projection | Final generated page and KGX export for MetaCyc:PWY0-1352; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/final-output-checks.json | supports | The full candidate projection and all final residual changes and new history were read. Final edge endpoints, predicates, coefficients, references, evidence and qualifiers agree with the native record. |
| predecessor-lineage | reviews/structured/20261214T171951Z-nitrate-dissimilatory-ecoli-causal-graph/review.yaml; Exact immutable predecessor and its linked finding history. | context_only | Continue the NRZ assembly-multiplicity finding. No measured whole-complex ratio follows from the new regulation evidence. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Native NRZ assembly annotations disagree; formal component counts are source-scoped and not a settled measured whole-complex stoichiometry.
- Generic menaquinone capability does not establish exclusive or preferred in-vivo flux; condition-specific proton-coupling interpretations remain distinct.
- Full-text and indexed-abstract scopes, construct differences and competing NDH-I mechanistic models remain explicit.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- Inherited evidence entries retain their original inspection dates and describe predecessor observations. Current native and followup entries identify the changed representation; historical counts and access statements are not asserted as current facts.
- Continue the NRZ assembly-multiplicity finding. No measured whole-complex ratio follows from the new regulation evidence.
- The native correction and fresh full verification precede this assessment. This document does not establish independent approval or completion of the entire corpus.
- Saved review files still require complete reading before checkpoint finalization.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T011152Z-nrz-primary-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of nitrate reduction VIII (dissimilatory)
started_at: '2026-12-15T01:11:45.802689Z'
finished_at: '2026-12-15T01:11:52.320725Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent curated and reassessed this record; no independent
    or human approval is claimed.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: needs_curation
scientific_review: true
summary: The 100-edge E. coli nitrate graph gains preparation-scoped NRZ catalysis
  and RpoS regulation evidence on six existing assertions. Expression and physiological
  effects remain distinct from direct regulator binding, and the conflicting whole-complex
  multiplicities remain unresolved.
source:
  git_revision: 825efba96231630de7b4173074d13bceb224ada7
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: db56ff7ab31244928e68075cc7f43fbff4e1bae2a436459ab84ed878b4e26fac
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 9e62dcdfb3e1d9453bceecf37abbf5e9d9eeaab5582d6b8e05226c0aea42ea7e
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: d17d8449012eff692edff30ac44decb859bca9e4b961d6c96f9fe408e7d5612a
    role: context
  - path: data/pathways/nitrate-reduction-viii.yaml
    sha256: 58a8f33b913d9fcb78f2b8bdbc8e64b1599a921963c1c17c2eec6e733a729a74
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 04a914058eed153260c681f4f131cb9aff7063693d7f36b18a4d088b01659ba9
    role: context
  - path: research/causal_graphs/2026-12-10/final-primary-followups-curation.json
    sha256: 799cdff39608e9fae06eb062cb3ef6f364d7fac5f8b9e1cba72dacb225c69eeb
    role: context
  - path: reviews/structured/20261214T171951Z-nitrate-dissimilatory-ecoli-causal-graph/review.yaml
    sha256: 3bf6dd1a370f9f27582e5ff0dc784895a78461b082e533073be6aa7c4b56fc66
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: 2e45ba21ec5df6232a0675cc4e09e9442fd10abec7185bf55e842a296f2a3a64
    role: context
  - path: src/pathwaymech/reaction_mechanisms.py
    sha256: bb3b43f2ec8d7129f26faae8faeffd2311cda490ad380052c971323de12d26af
    role: context
  - path: src/pathwaymech/schema.py
    sha256: 2cccc606f5e21deacf581271dc542b15f9c46200a2ec5da259815d1a925cb3ed
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 3eef4b6b8ed55f6ed6f021abb4328084d1cc45a408f9d9f9badb2314151668ff
    role: context
targets:
- target_id: MetaCyc:PWY0-1352
  path: data/pathways/nitrate-reduction-viii.yaml
  label: nitrate reduction VIII (dissimilatory)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nitrate-reduction-viii.yaml
    role: maintained pathway record
scope:
  description: Complete current microbial record and generated projection; source-specific
    followup and explicit predecessor finding reassessment.
  selection: One exact record from the thirteen applied primary-evidence followups.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY0-1352
checks:
- check_id: gate-1
  name: just render-pages
  command: just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:PWY0-1352
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:PWY0-1352
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/kgx
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:PWY0-1352
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:PWY0-1352
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:PWY0-1352
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:PWY0-1352
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:PWY0-1352
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:PWY0-1352
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:PWY0-1352
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8344 passed, 3 skipped, 22 warnings in 2449.30s (0:40:49)
  target_ids:
  - MetaCyc:PWY0-1352
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY0-1352
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc/EcoCyc, UniProt, ChEBI255, GO2026-07-26 and Rhea142 as applicable
  locator: draft-identifier-check.json; selected-source-files.json; draft-report.json;
    denit-coefficient-mapping-proof.json; denit-protein-replay.json; ecoli-evidence-replay.json;
    ecoli-additional-chemical-proof.json
  summary: 'Historical observation preserved from predecessor 20261214T171951Z-nitrate-dissimilatory-ecoli-causal-graph:
    All110 reference files are retained and hash-verified.26 material,20 native assembly
    and17 per-subunit cofactor coefficients are explicit.25 identifier mappings and
    seven additional chemical identities are verified. Seven quotation occurrences
    match exact originals, including the later BL21FS construct excerpt. Native component
    annotations are not promoted to measured assembly stoichiometry. The current followup
    assessment below supersedes any changed source availability, counts or mechanistic
    scope.'
  accessed_at: '2026-12-14T17:19:51Z'
  support: supports
- evidence_id: chemistry
  kind: record_content
  reference: MetaCyc:PWY0-1352
  locator: denit-formal-chemistry-proof.json; denit-older-source-comparison.json;
    ecoli-chemistry-proof.json
  summary: 'Historical observation preserved from predecessor 20261214T171951Z-nitrate-dissimilatory-ecoli-causal-graph:
    Four oriented projections of two biological events independently balance by element,
    charge and polymer repeat count. Menaquinone/menaquinol retain shared generic
    repeat index n. Formal balance does not determine native pumping stoichiometry
    or physiological quinone preference. The current followup assessment below supersedes
    any changed source availability, counts or mechanistic scope.'
  accessed_at: '2026-12-14T17:19:51Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:27118783,34026733,31186428,34135385,34308841,35087069; sixteen additional
    indexed primary abstracts
  locator: primary-reading-progress.json; ecoli-indexed-primary-reading-receipt.json;
    denit-primary-reading-progress.json; denit-additional-reading-receipt.json; denit-structure-sequence-proof.json
  summary: 'Historical observation preserved from predecessor 20261214T171951Z-nitrate-dissimilatory-ecoli-causal-graph:
    Six scientific main texts and16 indexed abstracts retain distinct scopes. Tagged/reconstituted
    preparations, quinone analogues, relative coupling, time/growth-phase effects
    and proposed models remain separate. The historical outward Nar catalytic-orientation
    proposal is not adopted over later structure. NRZ abstract and native annotation
    evidence do not resolve conflicting assembly counts. The current followup assessment
    below supersedes any changed source availability, counts or mechanistic scope.'
  accessed_at: '2026-12-14T17:19:51Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/nitrate-reduction-viii.yaml; pages/records/MetaCyc_PWY0-1352.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T17:19:51Z'
  support: supports
  summary: 'Historical observation preserved from predecessor 20261214T171951Z-nitrate-dissimilatory-ecoli-causal-graph:
    Complete target and generated semantic projection read; all 100 KGX edges compared
    against maintained endpoints, evidence arrays and construct qualifiers. The current
    followup assessment below supersedes any changed source availability, counts or
    mechanistic scope.'
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/nitrate-dissimilatory-ecoli-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-14T17:19:51Z'
  support: supports
  summary: 'Historical observation preserved from predecessor 20261214T171951Z-nitrate-dissimilatory-ecoli-causal-graph:
    Selected evidence files and truthful provenance are retained. A pending Drive
    publication is not claimed as shared availability. The current followup assessment
    below supersedes any changed source availability, counts or mechanistic scope.'
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
- evidence_id: current-native
  kind: record_content
  reference: data/pathways/nitrate-reduction-viii.yaml
  locator: Complete applied native record, including all participants, reactions,
    edge evidence, source references and qualifiers.
  accessed_at: '2026-12-15T01:11:52.320725Z'
  support: supports
  snapshot_sha256: 58a8f33b913d9fcb78f2b8bdbc8e64b1599a921963c1c17c2eec6e733a729a74
  summary: The current record has 100 edges and 110 references. Exact final inputs
    were inspected; new claims retain the source and preparation limits documented
    in the current curation report.
- evidence_id: current-followup
  kind: record_content
  reference: research/causal_graphs/2026-12-10/final-primary-followups-curation.json
  locator: The nrz record, exact source-specific candidate and primary-evidence bindings;
    corresponding native edge and nested-mechanism evidence locators.
  accessed_at: '2026-12-15T01:11:52.320725Z'
  support: supports
  snapshot_sha256: 799cdff39608e9fae06eb062cb3ef6f364d7fac5f8b9e1cba72dacb225c69eeb
  summary: The inspected 1999 original strengthens six existing NRZ/RpoS context assertions
    at its measured genetic and physiological scope. Expression response and biochemical
    activity remain distinct from direct regulator binding or assembly measurement.
- evidence_id: current-projection
  kind: record_content
  reference: Final generated page and KGX export for MetaCyc:PWY0-1352
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/final-output-checks.json
  accessed_at: '2026-12-15T01:11:52.320725Z'
  support: supports
  summary: The full candidate projection and all final residual changes and new history
    were read. Final edge endpoints, predicates, coefficients, references, evidence
    and qualifiers agree with the native record.
- evidence_id: predecessor-lineage
  kind: record_content
  reference: reviews/structured/20261214T171951Z-nitrate-dissimilatory-ecoli-causal-graph/review.yaml
  locator: Exact immutable predecessor and its linked finding history.
  accessed_at: '2026-12-15T01:11:52.320725Z'
  support: context_only
  snapshot_sha256: 3bf6dd1a370f9f27582e5ff0dc784895a78461b082e533073be6aa7c4b56fc66
  summary: Continue the NRZ assembly-multiplicity finding. No measured whole-complex
    ratio follows from the new regulation evidence.
assessments:
- assessment_id: current-scope
  area: graph
  topic: Current microbial pathway and source-scoped causal representation
  outcome: supported
  summary: The 100-edge E. coli nitrate graph gains preparation-scoped NRZ catalysis
    and RpoS regulation evidence on six existing assertions. Expression and physiological
    effects remain distinct from direct regulator binding, and the conflicting whole-complex
    multiplicities remain unresolved.
  target_ids:
  - MetaCyc:PWY0-1352
  evidence_ids:
  - current-native
  - current-followup
  - predecessor-lineage
- assessment_id: current-evidence
  area: evidence
  topic: Followup experiments, identity and preparation limits
  outcome: supported
  summary: The inspected 1999 original strengthens six existing NRZ/RpoS context assertions
    at its measured genetic and physiological scope. Expression response and biochemical
    activity remain distinct from direct regulator binding or assembly measurement.
  target_ids:
  - MetaCyc:PWY0-1352
  evidence_ids:
  - current-followup
  - current-native
- assessment_id: remaining-scope
  area: completeness
  topic: Finding disposition and remaining scientific limits
  outcome: concern
  summary: Continue the NRZ assembly-multiplicity finding. No measured whole-complex
    ratio follows from the new regulation evidence.
  target_ids:
  - MetaCyc:PWY0-1352
  evidence_ids:
  - current-followup
  - predecessor-lineage
  - current-native
- assessment_id: current-projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: Complete final projection reading and all target edge comparisons preserve
    the current biological assertions and their qualifications.
  target_ids:
  - MetaCyc:PWY0-1352
  evidence_ids:
  - current-projection
findings:
- finding_id: nrz-assembly-conflict
  issue_key: nitrate-viii-20261213-nrz-assembly
  category: quantity
  severity: major
  status: open
  certainty: confirmed
  title: NRZ assembly annotations do not establish one measured component ratio
  description: The native NRZ complex and its protein annotations give conflicting
    component multiplicities. Current explicit coefficients formalize one source object,
    but neither inspected abstracts nor source labels resolve a measured whole-complex
    ratio. The limitation is retained instead of choosing a physical assembly from
    molecular-mass estimates.
  target_ids:
  - MetaCyc:PWY0-1352
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nitrate-reduction-viii.yaml
    role: maintained pathway record
  field_paths:
  - mechanistic_edges
  - references
  evidence_ids:
  - native
  - chemistry
  - primary
  - current-native
  - current-followup
  - predecessor-lineage
  normalization_reason: Source assertions, formal consistency and physiological observations
    are distinct evidence levels; unresolved provenance or component counts remain
    open curation work.
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T171951Z-nitrate-dissimilatory-ecoli-causal-graph
    finding_id: nrz-assembly-conflict
actions:
- action_id: resolve-nrz-assembly-conflict
  description: Inspect original NRZ purification/composition evidence and source-version
    history, distinguish per-subunit cofactors from total complex multiplicities,
    and retain source-specific counts until a supported assembly interpretation is
    available.
  finding_ids:
  - nrz-assembly-conflict
  target_ids:
  - MetaCyc:PWY0-1352
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/nitrate-reduction-viii.yaml
    role: maintained pathway record
  acceptance_checks:
  - Preserve exact source versions, organism and preparation boundaries; do not replace
    unavailable originals with older snapshots without documenting changes.
  - Save supported record changes through native history, run required gates, inspect
    generated projections and persist a successor scientific assessment.
limitations:
- Agent self-review, not independent or human approval.
- Native NRZ assembly annotations disagree; formal component counts are source-scoped
  and not a settled measured whole-complex stoichiometry.
- Generic menaquinone capability does not establish exclusive or preferred in-vivo
  flux; condition-specific proton-coupling interpretations remain distinct.
- Full-text and indexed-abstract scopes, construct differences and competing NDH-I
  mechanistic models remain explicit.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- Inherited evidence entries retain their original inspection dates and describe predecessor
  observations. Current native and followup entries identify the changed representation;
  historical counts and access statements are not asserted as current facts.
- Continue the NRZ assembly-multiplicity finding. No measured whole-complex ratio
  follows from the new regulation evidence.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261214T171951Z-nitrate-dissimilatory-ecoli-causal-graph
  relationship: Scientific successor retaining every prior finding and its exact lineage.
notes:
- The native correction and fresh full verification precede this assessment. This
  document does not establish independent approval or completion of the entire corpus.
- Saved review files still require complete reading before checkpoint finalization.
```
