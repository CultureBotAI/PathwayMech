# Scientific successor review of 7-cyano-7-deazaguanine biosynthetic process

- Review: 20261214T073829Z-preq0-construct-evidence-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T07:37:53Z
- Finished UTC: 2026-12-14T07:38:29Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

One QueD construct paraphrase becomes an exact short quotation, and one structured Table 1 assertion receives precise PDB-column and modification/ligand-row locators. All 41 triples and 22 material roles are preserved.

## Scope And Provenance

Complete maintained microbial pathway and generated projection, with exact-source reuse and the bounded follow-up changes.

Selection: One exact microbial pathway from the285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 35f365b888f52669e33d1a4a1794b32618102fb7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| GO:0097288 | data/pathways/7-cyano-7-deazaguanine-biosynthesis.yaml | maintained | 7-cyano-7-deazaguanine biosynthetic process |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | GO:0097288 | Actual check exited0 at 2026-12-14T06:39:04.047598+00:00. Scientific support is assessed separately. |
| just sssom-export | passed | True | GO:0097288 | Actual check exited0 at 2026-12-14T06:39:54.722389+00:00. Scientific support is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/followup-chorismate-oxalate-preq0/kgx | passed | True | GO:0097288 | Actual check exited0 at 2026-12-14T06:40:45.282809+00:00. Scientific support is assessed separately. |
| just lint | passed | True | GO:0097288 | Actual check exited0 at 2026-12-14T06:40:45.664094+00:00. Scientific support is assessed separately. |
| just validate-strict | passed | True | GO:0097288 | Actual check exited0 at 2026-12-14T06:41:57.515190+00:00. Scientific support is assessed separately. |
| just check-identifiers | passed | True | GO:0097288 | Actual check exited0 at 2026-12-14T06:42:54.224940+00:00. Scientific support is assessed separately. |
| just validate-history | passed | True | GO:0097288 | Actual check exited0 at 2026-12-14T06:43:09.324581+00:00. Scientific support is assessed separately. |
| just check-pages | passed | True | GO:0097288 | Actual check exited0 at 2026-12-14T06:44:56.234335+00:00. Scientific support is assessed separately. |
| just validate | passed | True | GO:0097288 | Actual check exited0 at 2026-12-14T06:50:50.251864+00:00. Scientific support is assessed separately. |
| just test | passed | True | GO:0097288 | ========== 8294 passed, 3 skipped, 12 warnings in 2792.33s (0:46:32) =========== |
| git diff --check | passed | True | GO:0097288 | No whitespace errors. |

## Scientific And Domain Assessments

### Four-step preQ0 route

graph: supported. Targets: GO:0097288.

Four balanced reactions and three exact handoffs connect GTP to free preQ0 without downstream tRNA or antibiotic branches.

### Organism and assay scope

evidence: supported. Targets: GO:0097288.

Direct E. coli evidence, mixed-species reconstruction, genetics and automatic K-12 inference are explicitly distinguished.

### Assembly and cofactor preparations

identity: supported. Targets: GO:0097288.

QueD crystallographic hexamer evidence does not establish a unique solution state; QueE occupancy and SAM regeneration are scoped to the Bacillus preparations.

### Native and generated agreement

representation: supported. Targets: GO:0097288.

The selected generated components and graph export preserve the curated biological and experimental scope.

### Source representation and unchanged biological scope

evidence: supported. Targets: GO:0097288.

One QueD construct paraphrase becomes an exact short quotation, and one structured Table 1 assertion receives precise PDB-column and modification/ligand-row locators. All 41 triples and 22 material roles are preserved.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:PWY-6703 and selected original objects; Rhea142; GO:0097288; native-reading-receipt.json; rhea-replay.json; go-identity-reading-receipt.json; draft-graph-balances.json | supports | Four transformations and22 material roles independently agree with the directed chemistry. QueC uses two ATP-to-AMP activations; the retained native one-ATP/ADP equation is obsolete. SAM is regenerated rather than a net QueE substrate. |
| identity | UniProtKB:P0A6T5, P65870, P64554, P77756; protein-reading-receipt.json; current original JSON comments and FolE zinc-binding features | supports | The proteins retain exact database identities; entry organism was removed from assay-taxon fields. QueE/QueC assignments remain HAMAP-supported and QueD crystal versus solution assemblies remain distinct. |
| primary | PMID:19231875; PMID:19354300; PMID:23194065; PMID:26228534; PMID:16199558; PMID:24990950; primary-reading-progress.json; primary methods/results/captions | supports | E. coli FolE/QueD, B. subtilis QueE/QueC and S. rimosus ToyM are distinguished. HB101 queC complementation supports pathway position, not exact purified-enzyme stoichiometry. SeMet/C27A crystal preparations and QueE cluster occupancy remain preparation-specific. |
| projection | data/pathways/7-cyano-7-deazaguanine-biosynthesis.yaml; pages/records/GO_0097288.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 41 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/preq0-ecoli-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |
| followup | PMID:24990950; Source-specific fields in research/causal_graphs/2026-12-10/chorismate-oxalate-preq0-evidence-followup-curation.json for GO:0097288; exact original/library-object/catalog hashes and candidate reading receipt retained. | supports | One QueD construct paraphrase becomes an exact short quotation, and one structured Table 1 assertion receives precise PDB-column and modification/ligand-row locators. All 41 triples and 22 material roles are preserved. Untagged biochemical QueD is distinct from SeMet and C27A structural preparations. HAMAP inference for K-12 QueE/QueC, homolog experiments and the unidentified physiological electron donor remain explicit. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- K-12 QueE and QueC catalytic/cofactor assignments remain HAMAP inference, not verified direct purified K-12 assays.
- The QueD solution report was inspected only as an abstract; solution assembly remains attributed to UniProt.
- The physiological QueE electron donor remains unidentified.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- Untagged biochemical QueD is distinct from SeMet and C27A structural preparations. HAMAP inference for K-12 QueE/QueC, homolog experiments and the unidentified physiological electron donor remain explicit.
- Unchanged scientific assessments reuse the exact previously read native/source baseline and immutable prior review. All bounded candidate changes and final rendered differences require explicit reading; no unavailable full Methods or new biological experiment is inferred.
- All285 native files and all frozen technical inputs remained unchanged throughout the full test run.
- Earlier complete source/record/projection readings are reused only through exact baseline hashes, with all bounded candidate and final rendered changes read.
- Finding dispositions concern the maintained assertions and do not resolve unavailable primary experiments or imply whole-corpus completion.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T073829Z-preq0-construct-evidence-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of 7-cyano-7-deazaguanine biosynthetic process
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
summary: One QueD construct paraphrase becomes an exact short quotation, and one structured
  Table 1 assertion receives precise PDB-column and modification/ligand-row locators.
  All 41 triples and 22 material roles are preserved.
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
  - path: data/pathways/7-cyano-7-deazaguanine-biosynthesis.yaml
    sha256: 9d3f26e74b234fd65fa2f7e7e6f2ec34a9ceaf8d6c212ef7cebb00579159ce70
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 04a914058eed153260c681f4f131cb9aff7063693d7f36b18a4d088b01659ba9
    role: context
  - path: research/causal_graphs/2026-12-10/chorismate-oxalate-preq0-evidence-followup-curation.json
    sha256: 21256f03e9a71b31483d8062779db6892176fdcce0567428b54350e9c5e088ca
    role: context
  - path: reviews/structured/20261213T202311Z-preq0-ecoli-causal-graph/review.yaml
    sha256: 01ac24f54c796569d5a15fa43a483e999cef5d7a91bf38d56492825c2dd1d91c
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: 2e45ba21ec5df6232a0675cc4e09e9442fd10abec7185bf55e842a296f2a3a64
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: GO:0097288
  path: data/pathways/7-cyano-7-deazaguanine-biosynthesis.yaml
  label: 7-cyano-7-deazaguanine biosynthetic process
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/7-cyano-7-deazaguanine-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete maintained microbial pathway and generated projection, with
    exact-source reuse and the bounded follow-up changes.
  selection: One exact microbial pathway from the285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - GO:0097288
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
  - GO:0097288
- check_id: gate-2
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T06:39:54.722389+00:00. Scientific support
    is assessed separately.
  target_ids:
  - GO:0097288
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/followup-chorismate-oxalate-preq0/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/followup-chorismate-oxalate-preq0/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T06:40:45.282809+00:00. Scientific support
    is assessed separately.
  target_ids:
  - GO:0097288
- check_id: gate-4
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T06:40:45.664094+00:00. Scientific support
    is assessed separately.
  target_ids:
  - GO:0097288
- check_id: gate-5
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T06:41:57.515190+00:00. Scientific support
    is assessed separately.
  target_ids:
  - GO:0097288
- check_id: gate-6
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T06:42:54.224940+00:00. Scientific support
    is assessed separately.
  target_ids:
  - GO:0097288
- check_id: gate-7
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T06:43:09.324581+00:00. Scientific support
    is assessed separately.
  target_ids:
  - GO:0097288
- check_id: gate-8
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T06:44:56.234335+00:00. Scientific support
    is assessed separately.
  target_ids:
  - GO:0097288
- check_id: gate-9
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T06:50:50.251864+00:00. Scientific support
    is assessed separately.
  target_ids:
  - GO:0097288
- check_id: gate-10
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8294 passed, 3 skipped, 12 warnings in 2792.33s (0:46:32) ===========
  target_ids:
  - GO:0097288
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - GO:0097288
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:PWY-6703 and selected original objects; Rhea142; GO:0097288
  locator: native-reading-receipt.json; rhea-replay.json; go-identity-reading-receipt.json;
    draft-graph-balances.json
  summary: Four transformations and22 material roles independently agree with the
    directed chemistry. QueC uses two ATP-to-AMP activations; the retained native
    one-ATP/ADP equation is obsolete. SAM is regenerated rather than a net QueE substrate.
  accessed_at: '2026-12-13T20:23:11Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:P0A6T5, P65870, P64554, P77756
  locator: protein-reading-receipt.json; current original JSON comments and FolE zinc-binding
    features
  summary: The proteins retain exact database identities; entry organism was removed
    from assay-taxon fields. QueE/QueC assignments remain HAMAP-supported and QueD
    crystal versus solution assemblies remain distinct.
  accessed_at: '2026-12-13T20:23:11Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:19231875; PMID:19354300; PMID:23194065; PMID:26228534; PMID:16199558;
    PMID:24990950
  locator: primary-reading-progress.json; primary methods/results/captions
  summary: E. coli FolE/QueD, B. subtilis QueE/QueC and S. rimosus ToyM are distinguished.
    HB101 queC complementation supports pathway position, not exact purified-enzyme
    stoichiometry. SeMet/C27A crystal preparations and QueE cluster occupancy remain
    preparation-specific.
  accessed_at: '2026-12-13T20:23:11Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/7-cyano-7-deazaguanine-biosynthesis.yaml; pages/records/GO_0097288.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T06:42:22Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 41 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/preq0-ecoli-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-13T20:23:11Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
- evidence_id: followup
  kind: primary_source
  reference: PMID:24990950
  locator: Source-specific fields in research/causal_graphs/2026-12-10/chorismate-oxalate-preq0-evidence-followup-curation.json
    for GO:0097288; exact original/library-object/catalog hashes and candidate reading
    receipt retained.
  summary: One QueD construct paraphrase becomes an exact short quotation, and one
    structured Table 1 assertion receives precise PDB-column and modification/ligand-row
    locators. All 41 triples and 22 material roles are preserved. Untagged biochemical
    QueD is distinct from SeMet and C27A structural preparations. HAMAP inference
    for K-12 QueE/QueC, homolog experiments and the unidentified physiological electron
    donor remain explicit.
  support: supports
  accessed_at: '2026-12-13T23:04:58Z'
assessments:
- assessment_id: chemistry
  area: graph
  topic: Four-step preQ0 route
  outcome: supported
  summary: Four balanced reactions and three exact handoffs connect GTP to free preQ0
    without downstream tRNA or antibiotic branches.
  evidence_ids:
  - native
  target_ids:
  - GO:0097288
- assessment_id: evidence
  area: evidence
  topic: Organism and assay scope
  outcome: supported
  summary: Direct E. coli evidence, mixed-species reconstruction, genetics and automatic
    K-12 inference are explicitly distinguished.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - GO:0097288
- assessment_id: assembly
  area: identity
  topic: Assembly and cofactor preparations
  outcome: supported
  summary: QueD crystallographic hexamer evidence does not establish a unique solution
    state; QueE occupancy and SAM regeneration are scoped to the Bacillus preparations.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - GO:0097288
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  evidence_ids:
  - projection
  target_ids:
  - GO:0097288
- assessment_id: evidence-followup
  area: evidence
  topic: Source representation and unchanged biological scope
  outcome: supported
  summary: One QueD construct paraphrase becomes an exact short quotation, and one
    structured Table 1 assertion receives precise PDB-column and modification/ligand-row
    locators. All 41 triples and 22 material roles are preserved.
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
    value: Untagged biochemical QueD is distinct from SeMet and C27A structural preparations.
      HAMAP inference for K-12 QueE/QueC, homolog experiments and the unidentified
      physiological electron donor remain explicit.
    definition: Exact experimental preparation and unresolved scope retained.
    evidence_ids:
    - followup
  target_ids:
  - GO:0097288
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- K-12 QueE and QueC catalytic/cofactor assignments remain HAMAP inference, not verified
  direct purified K-12 assays.
- The QueD solution report was inspected only as an abstract; solution assembly remains
  attributed to UniProt.
- The physiological QueE electron donor remains unidentified.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- Untagged biochemical QueD is distinct from SeMet and C27A structural preparations.
  HAMAP inference for K-12 QueE/QueC, homolog experiments and the unidentified physiological
  electron donor remain explicit.
- Unchanged scientific assessments reuse the exact previously read native/source baseline
  and immutable prior review. All bounded candidate changes and final rendered differences
  require explicit reading; no unavailable full Methods or new biological experiment
  is inferred.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261213T202311Z-preq0-ecoli-causal-graph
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
