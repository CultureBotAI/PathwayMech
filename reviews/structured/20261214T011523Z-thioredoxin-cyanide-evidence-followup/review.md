# Scientific self-review of withheld disputed cyanide regulation in the thioredoxin pathway

- Review: 20261214T011523Z-thioredoxin-cyanide-evidence-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T00:30:54Z
- Finished UTC: 2026-12-14T01:15:23Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 45-edge graph preserves the two-event thioredoxin redox cycle and 14 checked material roles. The disputed optional cyanide-inhibition edge is withheld while both source annotations remain explicit. Exact protein, mutant, cofactor and compartment scope is preserved; cyanide effect and original assay conditions remain unknown.

## Scope And Provenance

Complete maintained microbial pathway and generated projection, with exact-source reuse and the bounded follow-up changes.

Selection: One exact microbial pathway from the285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base be723828a3713ce92dc732cd31bbccdcb9ef005b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:THIOREDOX-PWY | data/pathways/thioredoxin-pathway.yaml | maintained | thioredoxin pathway |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:THIOREDOX-PWY | Actual check exited0 at 2026-12-14T00:15:06.514198+00:00. Scientific support is assessed separately. |
| just sssom-export | passed | True | MetaCyc:THIOREDOX-PWY | Actual check exited0 at 2026-12-14T00:16:10.414704+00:00. Scientific support is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/followup-bna5-glcb/kgx | passed | True | MetaCyc:THIOREDOX-PWY | Actual check exited0 at 2026-12-14T00:17:07.163188+00:00. Scientific support is assessed separately. |
| just lint | passed | True | MetaCyc:THIOREDOX-PWY | Actual check exited0 at 2026-12-14T00:17:07.604411+00:00. Scientific support is assessed separately. |
| just validate-strict | passed | True | MetaCyc:THIOREDOX-PWY | Actual check exited0 at 2026-12-14T00:18:31.103425+00:00. Scientific support is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:THIOREDOX-PWY | Actual check exited0 at 2026-12-14T00:19:36.791086+00:00. Scientific support is assessed separately. |
| just validate-history | passed | True | MetaCyc:THIOREDOX-PWY | Actual check exited0 at 2026-12-14T00:19:50.672911+00:00. Scientific support is assessed separately. |
| just check-pages | passed | True | MetaCyc:THIOREDOX-PWY | Actual check exited0 at 2026-12-14T00:21:50.530716+00:00. Scientific support is assessed separately. |
| just validate | passed | True | MetaCyc:THIOREDOX-PWY | Actual check exited0 at 2026-12-14T00:28:24.166733+00:00. Scientific support is assessed separately. |
| just test | passed | True | MetaCyc:THIOREDOX-PWY | ========== 8294 passed, 3 skipped, 12 warnings in 2810.00s (0:46:49) =========== |
| git diff --check | passed | True | MetaCyc:THIOREDOX-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental protein scope

identity: supported. Targets: MetaCyc:THIOREDOX-PWY.

Protein identities, redox states, engineered crystal constructs and compartment boundaries retain exact earlier support. No source-entry strain is promoted to an assay-strain claim.

### Preserved formal redox mechanism

graph: supported. Targets: MetaCyc:THIOREDOX-PWY.

The two-event redox cycle and all 14 material directions are unchanged. Removing an optional exogenous regulator does not remove core pathway chemistry or client reduction.

### Disposition of conflicting cyanide annotations

evidence: supported. Targets: MetaCyc:THIOREDOX-PWY.

The graph no longer selects one disputed effect direction from conflicting summaries. Both annotations remain visible in prose and immutable provenance. The correction resolves the unsupported directional assertion without choosing a biological effect.

### Whole retained graph

completeness: supported. Targets: MetaCyc:THIOREDOX-PWY.

The fully read prior record/projection and complete bounded delta cover every current participant and all 45 retained edges. No unreviewed replacement reaction, protein identity or effect is introduced.

### Remaining experiment and generic-client limits

evidence: unknown. Targets: MetaCyc:THIOREDOX-PWY.

Cyanide dose/speciation/preparation and effect, exact M129 assay strain, several historical Methods and individual generic-client identities remain unknown. Retained historical inhibitor rows are source annotations, not newly verified primary experiments.

### Native and generated agreement

representation: supported. Targets: MetaCyc:THIOREDOX-PWY.

The complete generated projection and every target KGX edge preserve the native assertions and their scope, including numeric coefficients where explicitly declared.

## Findings

### cyanide-effect: The disputed cyanide effect is no longer asserted as a graph edge

major / resolved / confirmed; issue key: thioredoxin-20261212-cyanide-effect.

The maintained graph withholds e042 and its sole HCN participant, retains both source annotations and expressly establishes neither inhibition nor activation. The primary 1964 experimental question remains unresolved.

Disposition: The confirmed defect was choosing an effect direction despite a reproducible conflict. Withholding the optional causal assertion corrects that representation while preserving the exact evidence and all core pathway edges. This disposition does not claim recovery of the primary experiment or biological absence; any future effect edge requires its original conditions and support.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:THIOREDOX-PWY; RHEA:20347; PathBank:SMP0002094; eight retained UniProt entries; 119 selected original files and matching library objects; earlier complete source, graph and role-verification receipts. | supports | All 14 material roles and the two-event redox cycle remain unchanged. Rhea reactive cysteine/cystine fragments with NADP(H)/hydron balance at their stated scope; generic client identities do not define an atom-resolved full cycle. |
| prior-primary | PMID:8664260; PMID:9175752; PMID:3294802; PMID:9202470; PMID:9188456; prior selected contextual studies; Exact earlier primary abstracts and declared full-text/figure/supplement readings in the predecessor review; unchanged evidence arrays. | supports | TrxB catalysis/FAD, cAMP-CRP repression, membrane-adjacent TrxA, homologous mycoplasma NADPH activity and cytoplasmic reduction retain their inspected support and limits. Experimental M129 strain is not inferred from a source-entry organism label; contextual proteomics/chaperone/oxidant work is not added as direct cycle causality. |
| structure | RCSB PDB:1F6M; PDB:1CL0; PMID:10595539; Previously compared complete polymer and UniProt sequences and exact structure-reading receipts. | supports | Mature-chain offsets, C135S/C35S trapped mutants, mixed disulfide, nucleotide analog and dithionite-reduced crystal remain distinct. The corrected 1CL0 citation is unchanged. |
| conflict | EcoCyc:REG0-10687; EcoCyc:HCN; BRENDA literature394931; PMID:14245401; Freshly reread original negative-mode Regulation XML and complete retained BRENDA HTML activation row; original hashes in candidate-report/source-reuse receipts. | supports | EcoCyc associates HCN inhibition with TrxB and PMID14245401; BRENDA lists KCN under ActivatingCompound for the same 1964 paper. The primary body remains unavailable. These data establish disagreement between annotations, not equivalence of solution species, concentration, preparation or effect direction. |
| curation | mechanistic_edges[e042]; bna5-glcb-trx-followup-curation.json; Complete candidate delta and both changed rendered lines; all 45 retained KGX edge rows and other nodes equal the baseline; final projection receipt. | supports | The optional e042 inhibition assertion and its sole HCN participant are withheld. The full prior edge remains in the ledger and historical review. All 45 other edges,14 material roles, reaction nodes,117 references and eight mappings retain their previous content; native prose explicitly withholds both activation and inhibition. |
| projection | MetaCyc:THIOREDOX-PWY native YAML and generated page/KGX exports; Final semantic projection and complete KGX comparison, including the corrected explicit coefficient column. | supports | Final endpoints, predicates, coefficients, descriptions, evidence, reference metadata and construct qualifiers equal native values. Unspecified coefficients remain blank; no values are invented. Final residual history/template changes are read before saving this review. |

## Limits And Additional Notes

- Same-agent scientific self-review; no independent or human approval.
- A terminal finding disposition concerns the corrected record assertion, not proof of a previously unavailable biological effect. Remaining experimental questions are stated separately.
- Only the declared source, text, figure and supplement reading scopes are claimed. Exact source-file reuse does not broaden the earlier inspection.
- Original local library objects are hash-verified. Historical publication receipts are retained; pending Drive publication is not reported as successful sharing.
- This assessment covers one maintained record. Other corpus records require their own completed assessment.
- PMID14245401 original Methods and Results remain unavailable. HCN and KCN annotations are not treated as identical assay species or conditions.
- The generic client does not identify every physiological substrate or an atom-balanced full cycle. Exact M129 assay strain and several historical primary methods remain unavailable.
- Other historical inhibitors remain explicitly database annotations with their prior source limits.
- All285 native files and the three changed technical inputs remained unchanged throughout the full test run.
- Earlier complete source/record/projection readings are reused only through exact baseline hashes, with all bounded candidate and final rendered changes read.
- Finding dispositions concern the maintained assertions and do not resolve unavailable primary experiments or imply whole-corpus completion.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T011523Z-thioredoxin-cyanide-evidence-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of withheld disputed cyanide regulation in the thioredoxin
  pathway
started_at: '2026-12-14T00:30:54Z'
finished_at: '2026-12-14T01:15:23Z'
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
summary: The 45-edge graph preserves the two-event thioredoxin redox cycle and 14
  checked material roles. The disputed optional cyanide-inhibition edge is withheld
  while both source annotations remain explicit. Exact protein, mutant, cofactor and
  compartment scope is preserved; cyanide effect and original assay conditions remain
  unknown.
source:
  git_revision: be723828a3713ce92dc732cd31bbccdcb9ef005b
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 1770d8e79533c12a76ec91dde25c39d4c0f99f5026a096e5e0d7d1e4c93504ba
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 0d358ac1e5569ccbcdb8276c1c58f8e1742558aafc8611d83696186c7c20c250
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: c45701a0915b598520699f180426a808e1ae96ba402e5ba09188c72df131e44f
    role: context
  - path: data/pathways/thioredoxin-pathway.yaml
    sha256: c69a1bbd5e13aef64793df30bceeaae428f1c7c648e0e7bab4566a29b629374d
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 04a914058eed153260c681f4f131cb9aff7063693d7f36b18a4d088b01659ba9
    role: context
  - path: research/causal_graphs/2026-12-10/bna5-glcb-trx-followup-curation.json
    sha256: 1d99343588b9c25faabe462cc34258beb2c3f64aef1405441c696acf0a2105b8
    role: context
  - path: research/causal_graphs/2026-12-10/bna5-glcb-trx-followup-serialization.json
    sha256: 61be0f694e86f835834ea2609928b6eeac0696d49f6f993a49789c408194dd6e
    role: context
  - path: research/causal_graphs/2026-12-10/kgx-coefficient-export-check.json
    sha256: 9580f9d24fb8d325ca2a7a0818c1434adb2927c6481a14787f68e45cbab93cd8
    role: context
  - path: research/causal_graphs/2026-12-10/thioredoxin-ecoli-sources.json
    sha256: f92bf4c14fbec1db1cc5632bb64d15d9f67595fa4002878012f0147d01d4f8e0
    role: context
  - path: reviews/structured/20261213T202619Z-thioredoxin-ecoli-causal-graph/review.yaml
    sha256: 693775803ea014e1f07328ff584080d60c8a79ebc393bd9f534e817ad283b0bd
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: 2e45ba21ec5df6232a0675cc4e09e9442fd10abec7185bf55e842a296f2a3a64
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
  - path: tests/test_kgx_export.py
    sha256: 0e6d9623fc85adb6e34aa4160214dd9d09d7b130e00a5878e8dc5aab7a4d719f
    role: context
targets:
- target_id: MetaCyc:THIOREDOX-PWY
  path: data/pathways/thioredoxin-pathway.yaml
  label: thioredoxin pathway
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thioredoxin-pathway.yaml
    role: maintained pathway record
scope:
  description: Complete maintained microbial pathway and generated projection, with
    exact-source reuse and the bounded follow-up changes.
  selection: One exact microbial pathway from the285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:THIOREDOX-PWY
checks:
- check_id: gate-1
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T00:15:06.514198+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:THIOREDOX-PWY
- check_id: gate-2
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T00:16:10.414704+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:THIOREDOX-PWY
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/followup-bna5-glcb/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/followup-bna5-glcb/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T00:17:07.163188+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:THIOREDOX-PWY
- check_id: gate-4
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T00:17:07.604411+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:THIOREDOX-PWY
- check_id: gate-5
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T00:18:31.103425+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:THIOREDOX-PWY
- check_id: gate-6
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T00:19:36.791086+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:THIOREDOX-PWY
- check_id: gate-7
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T00:19:50.672911+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:THIOREDOX-PWY
- check_id: gate-8
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T00:21:50.530716+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:THIOREDOX-PWY
- check_id: gate-9
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T00:28:24.166733+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:THIOREDOX-PWY
- check_id: gate-10
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8294 passed, 3 skipped, 12 warnings in 2810.00s (0:46:49) ===========
  target_ids:
  - MetaCyc:THIOREDOX-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:THIOREDOX-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:THIOREDOX-PWY; RHEA:20347; PathBank:SMP0002094; eight retained
    UniProt entries
  locator: 119 selected original files and matching library objects; earlier complete
    source, graph and role-verification receipts.
  summary: All 14 material roles and the two-event redox cycle remain unchanged. Rhea
    reactive cysteine/cystine fragments with NADP(H)/hydron balance at their stated
    scope; generic client identities do not define an atom-resolved full cycle.
  support: supports
  accessed_at: '2026-12-13T22:20:06Z'
- evidence_id: prior-primary
  kind: primary_source
  reference: PMID:8664260; PMID:9175752; PMID:3294802; PMID:9202470; PMID:9188456;
    prior selected contextual studies
  locator: Exact earlier primary abstracts and declared full-text/figure/supplement
    readings in the predecessor review; unchanged evidence arrays.
  summary: TrxB catalysis/FAD, cAMP-CRP repression, membrane-adjacent TrxA, homologous
    mycoplasma NADPH activity and cytoplasmic reduction retain their inspected support
    and limits. Experimental M129 strain is not inferred from a source-entry organism
    label; contextual proteomics/chaperone/oxidant work is not added as direct cycle
    causality.
  support: supports
  accessed_at: '2026-12-13T22:20:06Z'
- evidence_id: structure
  kind: database
  reference: RCSB PDB:1F6M; PDB:1CL0; PMID:10595539
  locator: Previously compared complete polymer and UniProt sequences and exact structure-reading
    receipts.
  summary: Mature-chain offsets, C135S/C35S trapped mutants, mixed disulfide, nucleotide
    analog and dithionite-reduced crystal remain distinct. The corrected 1CL0 citation
    is unchanged.
  support: supports
  accessed_at: '2026-12-13T22:20:06Z'
- evidence_id: conflict
  kind: database
  reference: EcoCyc:REG0-10687; EcoCyc:HCN; BRENDA literature394931; PMID:14245401
  locator: Freshly reread original negative-mode Regulation XML and complete retained
    BRENDA HTML activation row; original hashes in candidate-report/source-reuse receipts.
  summary: EcoCyc associates HCN inhibition with TrxB and PMID14245401; BRENDA lists
    KCN under ActivatingCompound for the same 1964 paper. The primary body remains
    unavailable. These data establish disagreement between annotations, not equivalence
    of solution species, concentration, preparation or effect direction.
  support: supports
  accessed_at: '2026-12-13T22:20:06Z'
- evidence_id: curation
  kind: record_content
  reference: mechanistic_edges[e042]; bna5-glcb-trx-followup-curation.json
  locator: Complete candidate delta and both changed rendered lines; all 45 retained
    KGX edge rows and other nodes equal the baseline; final projection receipt.
  summary: The optional e042 inhibition assertion and its sole HCN participant are
    withheld. The full prior edge remains in the ledger and historical review. All
    45 other edges,14 material roles, reaction nodes,117 references and eight mappings
    retain their previous content; native prose explicitly withholds both activation
    and inhibition.
  support: supports
  accessed_at: '2026-12-13T22:20:06Z'
- evidence_id: projection
  kind: record_content
  reference: MetaCyc:THIOREDOX-PWY native YAML and generated page/KGX exports
  locator: Final semantic projection and complete KGX comparison, including the corrected
    explicit coefficient column.
  summary: Final endpoints, predicates, coefficients, descriptions, evidence, reference
    metadata and construct qualifiers equal native values. Unspecified coefficients
    remain blank; no values are invented. Final residual history/template changes
    are read before saving this review.
  support: supports
  accessed_at: '2026-12-14T00:19:46Z'
assessments:
- assessment_id: identity
  area: identity
  topic: Reference and experimental protein scope
  outcome: supported
  summary: Protein identities, redox states, engineered crystal constructs and compartment
    boundaries retain exact earlier support. No source-entry strain is promoted to
    an assay-strain claim.
  evidence_ids:
  - native
  - prior-primary
  - structure
  target_ids:
  - MetaCyc:THIOREDOX-PWY
- assessment_id: cycle
  area: graph
  topic: Preserved formal redox mechanism
  outcome: supported
  summary: The two-event redox cycle and all 14 material directions are unchanged.
    Removing an optional exogenous regulator does not remove core pathway chemistry
    or client reduction.
  evidence_ids:
  - native
  - curation
  target_ids:
  - MetaCyc:THIOREDOX-PWY
- assessment_id: cyanide-scope
  area: evidence
  topic: Disposition of conflicting cyanide annotations
  outcome: supported
  summary: The graph no longer selects one disputed effect direction from conflicting
    summaries. Both annotations remain visible in prose and immutable provenance.
    The correction resolves the unsupported directional assertion without choosing
    a biological effect.
  evidence_ids:
  - conflict
  - curation
  target_ids:
  - MetaCyc:THIOREDOX-PWY
- assessment_id: coverage
  area: completeness
  topic: Whole retained graph
  outcome: supported
  summary: The fully read prior record/projection and complete bounded delta cover
    every current participant and all 45 retained edges. No unreviewed replacement
    reaction, protein identity or effect is introduced.
  evidence_ids:
  - native
  - prior-primary
  - structure
  - curation
  target_ids:
  - MetaCyc:THIOREDOX-PWY
- assessment_id: boundaries
  area: evidence
  topic: Remaining experiment and generic-client limits
  outcome: unknown
  summary: Cyanide dose/speciation/preparation and effect, exact M129 assay strain,
    several historical Methods and individual generic-client identities remain unknown.
    Retained historical inhibitor rows are source annotations, not newly verified
    primary experiments.
  evidence_ids:
  - conflict
  - prior-primary
  - native
  target_ids:
  - MetaCyc:THIOREDOX-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The complete generated projection and every target KGX edge preserve the
    native assertions and their scope, including numeric coefficients where explicitly
    declared.
  evidence_ids:
  - projection
  target_ids:
  - MetaCyc:THIOREDOX-PWY
findings:
- finding_id: cyanide-effect
  issue_key: thioredoxin-20261212-cyanide-effect
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: The disputed cyanide effect is no longer asserted as a graph edge
  description: The maintained graph withholds e042 and its sole HCN participant, retains
    both source annotations and expressly establishes neither inhibition nor activation.
    The primary 1964 experimental question remains unresolved.
  target_ids:
  - MetaCyc:THIOREDOX-PWY
  field_paths:
  - mechanistic_edges[e042]
  - references
  evidence_ids:
  - conflict
  - curation
  normalization_reason: A verified conflict in the causal-effect direction remains
    unresolved.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thioredoxin-pathway.yaml
    role: maintained pathway record
  disposition_reason: The confirmed defect was choosing an effect direction despite
    a reproducible conflict. Withholding the optional causal assertion corrects that
    representation while preserving the exact evidence and all core pathway edges.
    This disposition does not claim recovery of the primary experiment or biological
    absence; any future effect edge requires its original conditions and support.
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261213T202619Z-thioredoxin-ecoli-causal-graph
    finding_id: cyanide-effect
actions: []
limitations:
- Same-agent scientific self-review; no independent or human approval.
- A terminal finding disposition concerns the corrected record assertion, not proof
  of a previously unavailable biological effect. Remaining experimental questions
  are stated separately.
- Only the declared source, text, figure and supplement reading scopes are claimed.
  Exact source-file reuse does not broaden the earlier inspection.
- Original local library objects are hash-verified. Historical publication receipts
  are retained; pending Drive publication is not reported as successful sharing.
- This assessment covers one maintained record. Other corpus records require their
  own completed assessment.
- PMID14245401 original Methods and Results remain unavailable. HCN and KCN annotations
  are not treated as identical assay species or conditions.
- The generic client does not identify every physiological substrate or an atom-balanced
  full cycle. Exact M129 assay strain and several historical primary methods remain
  unavailable.
- Other historical inhibitors remain explicitly database annotations with their prior
  source limits.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261213T202619Z-thioredoxin-ecoli-causal-graph
  relationship: Successor observation of the updated complete target. Every prior
    finding is explicitly continued or disposed with stable issue key and exact predecessor
    identity; immutable history is preserved.
notes:
- All285 native files and the three changed technical inputs remained unchanged throughout
  the full test run.
- Earlier complete source/record/projection readings are reused only through exact
  baseline hashes, with all bounded candidate and final rendered changes read.
- Finding dispositions concern the maintained assertions and do not resolve unavailable
  primary experiments or imply whole-corpus completion.
```
