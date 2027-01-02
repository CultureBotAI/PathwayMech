# Scientific successor review of chorismate biosynthesis I

- Review: 20261214T073829Z-chorismate-construct-evidence-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T07:37:53Z
- Finished UTC: 2026-12-14T07:38:29Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Two AroC construct-evidence paraphrases become short exact quotations with precise original-page locators. All 68 triples and 28 material coefficients are preserved.

## Scope And Provenance

Complete maintained microbial pathway and generated projection, with exact-source reuse and the bounded follow-up changes.

Selection: One exact microbial pathway from the285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 35f365b888f52669e33d1a4a1794b32618102fb7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:ARO-PWY | data/pathways/chorismate-biosynthesis-i.yaml | maintained | chorismate biosynthesis I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:ARO-PWY | Actual check exited0 at 2026-12-14T06:39:04.047598+00:00. Scientific support is assessed separately. |
| just sssom-export | passed | True | MetaCyc:ARO-PWY | Actual check exited0 at 2026-12-14T06:39:54.722389+00:00. Scientific support is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/followup-chorismate-oxalate-preq0/kgx | passed | True | MetaCyc:ARO-PWY | Actual check exited0 at 2026-12-14T06:40:45.282809+00:00. Scientific support is assessed separately. |
| just lint | passed | True | MetaCyc:ARO-PWY | Actual check exited0 at 2026-12-14T06:40:45.664094+00:00. Scientific support is assessed separately. |
| just validate-strict | passed | True | MetaCyc:ARO-PWY | Actual check exited0 at 2026-12-14T06:41:57.515190+00:00. Scientific support is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:ARO-PWY | Actual check exited0 at 2026-12-14T06:42:54.224940+00:00. Scientific support is assessed separately. |
| just validate-history | passed | True | MetaCyc:ARO-PWY | Actual check exited0 at 2026-12-14T06:43:09.324581+00:00. Scientific support is assessed separately. |
| just check-pages | passed | True | MetaCyc:ARO-PWY | Actual check exited0 at 2026-12-14T06:44:56.234335+00:00. Scientific support is assessed separately. |
| just validate | passed | True | MetaCyc:ARO-PWY | Actual check exited0 at 2026-12-14T06:50:50.251864+00:00. Scientific support is assessed separately. |
| just test | passed | True | MetaCyc:ARO-PWY | ========== 8294 passed, 3 skipped, 12 warnings in 2792.33s (0:46:32) =========== |
| git diff --check | passed | True | MetaCyc:ARO-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Complete directed route and feedback

graph: supported. Targets: MetaCyc:ARO-PWY.

Seven balanced reactions and six intermediate handoffs connect the formal metabolites; two additional feedback edges connect the independently identified aromatic amino acids to AroH/AroG.

### AroC experimental support

evidence: supported. Targets: MetaCyc:ARO-PWY.

Primary reduced-flavin evidence supports the catalyst/cofactor relation without adding NADPH as a net substrate or identifying an unverified physiological reductase.

### Sequence and annotation scope

identity: supported. Targets: MetaCyc:ARO-PWY.

Historical sequence length, initiator processing and experimental strain remain explicit. Database inference and generic EC classes are distinguished from named-protein experiments.

### Native and generated agreement

representation: supported. Targets: MetaCyc:ARO-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

### Source representation and unchanged biological scope

evidence: supported. Targets: MetaCyc:ARO-PWY.

Two AroC construct-evidence paraphrases become short exact quotations with precise original-page locators. All 68 triples and 28 material coefficients are preserved.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:ARO-PWY; seven selected Rhea reaction families; ChEBI 255; native-reading-receipt.json; rhea-replay.json; draft-graph-balances.json | supports | The exact historical pathway original was inspected. All seven draft reactions balance and all 28 material roles match exact directed Rhea chemistry. Nested PWY-6163/PWY-6164 bodies were not recovered; current protein and reaction annotations provide separately scoped support. |
| protein | UniProtKB:P00887, P00888, P05194, P07639, P0A6D3, P0A6D7, P0A6E1, P0AB91, P12008, P15770; protein-reading-receipt.json; selected original UniProt comment and cross-reference locators | supports | Ten exact protein identities and catalytic/cofactor annotations were inspected. Tryptophan–AroH and phenylalanine–AroG feedback are explicitly annotated; AroF tyrosine inhibition remains attributed with its reported conditions. Entry organisms are not assay-strain evidence. |
| primary | https://pmc.ncbi.nlm.nih.gov/articles/PMC1149004/; Original scanned pages 313–321; primary-reading-progress.json; article-2969724-original-scans.tar.gz | supports | AB2849/pGM602 recombinant AroC purification, N-terminal processing and reduced-flavin assays were read. E. coli activity requires supplied reduced flavin and lacks detectable intrinsic diaphorase in the reported preparation; the fungal NADPH activity is distinct. The reported 357-residue sequence is not equated to the current 361-residue entry. |
| projection | data/pathways/chorismate-biosynthesis-i.yaml; pages/records/MetaCyc_ARO-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 68 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/chorismate-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |
| followup | PMID:2969724; Source-specific fields in research/causal_graphs/2026-12-10/chorismate-oxalate-preq0-evidence-followup-curation.json for MetaCyc:ARO-PWY; exact original/library-object/catalog hashes and candidate reading receipt retained. | supports | Two AroC construct-evidence paraphrases become short exact quotations with precise original-page locators. All 68 triples and 28 material coefficients are preserved. The historical 357-residue preparation remains distinct from current 361-residue P12008; neither exact sequence identity nor the physiological reduced-flavin supplier is established. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Two nested historical pathway bodies remain unrecovered in bounded attempts.
- The historical AroC sequence and current UniProt sequence have different reported lengths; a residue-level reconciliation was not performed.
- The physiological reduced-flavin supplier remains unidentified.
- Feedback and several other enzyme properties are database annotations; they are not promoted to newly verified direct assays.
- PMID9761730 was inspected as an abstract only and is not used as full-methods support.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- The historical 357-residue preparation remains distinct from current 361-residue P12008; neither exact sequence identity nor the physiological reduced-flavin supplier is established.
- Unchanged scientific assessments reuse the exact previously read native/source baseline and immutable prior review. All bounded candidate changes and final rendered differences require explicit reading; no unavailable full Methods or new biological experiment is inferred.
- All285 native files and all frozen technical inputs remained unchanged throughout the full test run.
- Earlier complete source/record/projection readings are reused only through exact baseline hashes, with all bounded candidate and final rendered changes read.
- Finding dispositions concern the maintained assertions and do not resolve unavailable primary experiments or imply whole-corpus completion.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T073829Z-chorismate-construct-evidence-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of chorismate biosynthesis I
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
summary: Two AroC construct-evidence paraphrases become short exact quotations with
  precise original-page locators. All 68 triples and 28 material coefficients are
  preserved.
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
  - path: data/pathways/chorismate-biosynthesis-i.yaml
    sha256: 2971aa7cc234aace616a7454cded3ce2208149b697a2cd28839c8e761b677707
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 04a914058eed153260c681f4f131cb9aff7063693d7f36b18a4d088b01659ba9
    role: context
  - path: research/causal_graphs/2026-12-10/chorismate-oxalate-preq0-evidence-followup-curation.json
    sha256: 21256f03e9a71b31483d8062779db6892176fdcce0567428b54350e9c5e088ca
    role: context
  - path: reviews/structured/20261213T202602Z-chorismate-bacteria-causal-graph/review.yaml
    sha256: c759c0f7d6e49c9eab8ab60416969b23871d1f3260ebd16e1f3f516aa79ee3f2
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: 2e45ba21ec5df6232a0675cc4e09e9442fd10abec7185bf55e842a296f2a3a64
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:ARO-PWY
  path: data/pathways/chorismate-biosynthesis-i.yaml
  label: chorismate biosynthesis I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/chorismate-biosynthesis-i.yaml
    role: maintained pathway record
scope:
  description: Complete maintained microbial pathway and generated projection, with
    exact-source reuse and the bounded follow-up changes.
  selection: One exact microbial pathway from the285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:ARO-PWY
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
  - MetaCyc:ARO-PWY
- check_id: gate-2
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T06:39:54.722389+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:ARO-PWY
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/followup-chorismate-oxalate-preq0/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/followup-chorismate-oxalate-preq0/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T06:40:45.282809+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:ARO-PWY
- check_id: gate-4
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T06:40:45.664094+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:ARO-PWY
- check_id: gate-5
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T06:41:57.515190+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:ARO-PWY
- check_id: gate-6
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T06:42:54.224940+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:ARO-PWY
- check_id: gate-7
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T06:43:09.324581+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:ARO-PWY
- check_id: gate-8
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T06:44:56.234335+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:ARO-PWY
- check_id: gate-9
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T06:50:50.251864+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:ARO-PWY
- check_id: gate-10
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8294 passed, 3 skipped, 12 warnings in 2792.33s (0:46:32) ===========
  target_ids:
  - MetaCyc:ARO-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:ARO-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:ARO-PWY; seven selected Rhea reaction families; ChEBI 255
  locator: native-reading-receipt.json; rhea-replay.json; draft-graph-balances.json
  summary: The exact historical pathway original was inspected. All seven draft reactions
    balance and all 28 material roles match exact directed Rhea chemistry. Nested
    PWY-6163/PWY-6164 bodies were not recovered; current protein and reaction annotations
    provide separately scoped support.
  accessed_at: '2026-12-13T20:26:02Z'
  support: supports
- evidence_id: protein
  kind: database
  reference: UniProtKB:P00887, P00888, P05194, P07639, P0A6D3, P0A6D7, P0A6E1, P0AB91,
    P12008, P15770
  locator: protein-reading-receipt.json; selected original UniProt comment and cross-reference
    locators
  summary: Ten exact protein identities and catalytic/cofactor annotations were inspected.
    Tryptophan–AroH and phenylalanine–AroG feedback are explicitly annotated; AroF
    tyrosine inhibition remains attributed with its reported conditions. Entry organisms
    are not assay-strain evidence.
  accessed_at: '2026-12-13T20:26:02Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC1149004/
  locator: Original scanned pages 313–321; primary-reading-progress.json; article-2969724-original-scans.tar.gz
  summary: AB2849/pGM602 recombinant AroC purification, N-terminal processing and
    reduced-flavin assays were read. E. coli activity requires supplied reduced flavin
    and lacks detectable intrinsic diaphorase in the reported preparation; the fungal
    NADPH activity is distinct. The reported 357-residue sequence is not equated to
    the current 361-residue entry.
  accessed_at: '2026-12-13T20:26:02Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/chorismate-biosynthesis-i.yaml; pages/records/MetaCyc_ARO-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T06:42:22Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 68 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/chorismate-bacteria-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-13T20:26:02Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
- evidence_id: followup
  kind: primary_source
  reference: PMID:2969724
  locator: Source-specific fields in research/causal_graphs/2026-12-10/chorismate-oxalate-preq0-evidence-followup-curation.json
    for MetaCyc:ARO-PWY; exact original/library-object/catalog hashes and candidate
    reading receipt retained.
  summary: Two AroC construct-evidence paraphrases become short exact quotations with
    precise original-page locators. All 68 triples and 28 material coefficients are
    preserved. The historical 357-residue preparation remains distinct from current
    361-residue P12008; neither exact sequence identity nor the physiological reduced-flavin
    supplier is established.
  support: supports
  accessed_at: '2026-12-13T22:58:16Z'
assessments:
- assessment_id: chemistry
  area: graph
  topic: Complete directed route and feedback
  outcome: supported
  summary: Seven balanced reactions and six intermediate handoffs connect the formal
    metabolites; two additional feedback edges connect the independently identified
    aromatic amino acids to AroH/AroG.
  evidence_ids:
  - native
  - protein
  target_ids:
  - MetaCyc:ARO-PWY
- assessment_id: flavin
  area: evidence
  topic: AroC experimental support
  outcome: supported
  summary: Primary reduced-flavin evidence supports the catalyst/cofactor relation
    without adding NADPH as a net substrate or identifying an unverified physiological
    reductase.
  evidence_ids:
  - primary
  target_ids:
  - MetaCyc:ARO-PWY
- assessment_id: scope
  area: identity
  topic: Sequence and annotation scope
  outcome: supported
  summary: Historical sequence length, initiator processing and experimental strain
    remain explicit. Database inference and generic EC classes are distinguished from
    named-protein experiments.
  evidence_ids:
  - protein
  - primary
  target_ids:
  - MetaCyc:ARO-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  evidence_ids:
  - projection
  target_ids:
  - MetaCyc:ARO-PWY
- assessment_id: evidence-followup
  area: evidence
  topic: Source representation and unchanged biological scope
  outcome: supported
  summary: Two AroC construct-evidence paraphrases become short exact quotations with
    precise original-page locators. All 68 triples and 28 material coefficients are
    preserved.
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
    value: The historical 357-residue preparation remains distinct from current 361-residue
      P12008; neither exact sequence identity nor the physiological reduced-flavin
      supplier is established.
    definition: Exact experimental preparation and unresolved scope retained.
    evidence_ids:
    - followup
  target_ids:
  - MetaCyc:ARO-PWY
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Two nested historical pathway bodies remain unrecovered in bounded attempts.
- The historical AroC sequence and current UniProt sequence have different reported
  lengths; a residue-level reconciliation was not performed.
- The physiological reduced-flavin supplier remains unidentified.
- Feedback and several other enzyme properties are database annotations; they are
  not promoted to newly verified direct assays.
- PMID9761730 was inspected as an abstract only and is not used as full-methods support.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- The historical 357-residue preparation remains distinct from current 361-residue
  P12008; neither exact sequence identity nor the physiological reduced-flavin supplier
  is established.
- Unchanged scientific assessments reuse the exact previously read native/source baseline
  and immutable prior review. All bounded candidate changes and final rendered differences
  require explicit reading; no unavailable full Methods or new biological experiment
  is inferred.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261213T202602Z-chorismate-bacteria-causal-graph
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
