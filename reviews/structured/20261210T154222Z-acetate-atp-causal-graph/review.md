# Thermotoga acetate and ATP formation: complete chemistry and native enzyme evidence

- Review: 20261210T154222Z-acetate-atp-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T15:11:05Z
- Finished UTC: 2026-12-10T15:42:22Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The exact two-reaction source route now has eight balanced material coefficients, an acetyl-phosphate handoff and complete membership. Primary native MSB8 activity and metal assays are separated from reviewed reference-sequence assignments, with internal kinetic discrepancies and conditional assembly estimates retained.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 12993143150019923c77e820eeda9067a12ede32.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY0-1312 | data/pathways/acetate-and-atp-formation-from-acetyl-coa-i.yaml | maintained | acetate and ATP formation from acetyl-CoA I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY0-1312 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY0-1312 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY0-1312 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY0-1312 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY0-1312 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY0-1312 | ========== 8252 passed, 3 skipped, 12 warnings in 2401.68s (0:40:01) =========== |
| just lint | passed | True | MetaCyc:PWY0-1312 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY0-1312 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY0-1312 | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch8/kgx | passed | True | MetaCyc:PWY0-1312 | All 19 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY0-1312 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:PWY0-1312.

Exact source identity is preserved with explicit sequence and preparation limits.

### Complete material chemistry

graph: supported. Targets: MetaCyc:PWY0-1312.

All native material roles and multiplicities are checked; selected orientation and any chemical normalization are explicit.

### Catalytic and cofactor support

evidence: supported. Targets: MetaCyc:PWY0-1312.

Primary experiments support only the qualified activities and conditions; annotations and inferred states retain their evidence tier.

### Bidirectional source coverage

completeness: supported. Targets: MetaCyc:PWY0-1312.

All internal source facts/reactions are accounted for; excluded components and unverified mechanisms are explicitly bounded.

### Unresolved experimental scope

evidence: unknown. Targets: MetaCyc:PWY0-1312.

Remaining exact sequence, assembly, mechanistic and assay-discrepancy limits are retained as open scientific questions.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY0-1312.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:PWY0-1312; PHOSACETYLTRANS-RXN; ACETATEKIN-RXN; RHEA:19522; RHEA:11354; ChEBI255; Complete pathway, reaction, monomer and complex XML; selected complete Rhea142 RDF closure; independent ChEBI255 terms and formula/charge checks. | supports | Two source reactions, eight material roles, exact pathway orientation and acetyl-phosphate handoff checked. GARTRANSFORMYL2-MONOMER is explicitly excluded. Generic other-taxon catalysts are not assigned to the local record. |
| identity | UniProtKB:Q9WYB1; UniProtKB:Q9X0L4; MetaCyc:MONOMER-428; MetaCyc:MONOMER-427; Complete current entries, exact source unification links, catalytic/cofactor/location comments and sequence-conflict features; primary N-terminal peptide comparison. | supports | AK matches only a 12-residue native prefix; PTA differs at position11 (primary Y, reference R). Neither proves full purified-sequence identity. Entry taxonomy is not assay taxonomy. Cytoplasm and reaction-family assignments retain their evidence tier. |
| primary | PMID:10074080; DOI:10.1128/JB.181.6.1861-1867.1999; Original seven-page publisher PDF from secondary mirror; complete main scientific text; original Figures1-4 and Tables1-2 visually read. | supports | Native MSB8 DSM3109 preparations support reversible EC activities and alternative Mg/Mn-supported acetate phosphorylation. ATP production uses a separate 50 C coupled assay. PTA Km and reverse AK Vmax-temperature reporting contain internal discrepancies retained in the record. |
| boundaries | PMID:10074080; 1999 native size-estimation and N-terminal results. | supports | PTA tetramer and AK dimer assignments are conditional size-based inferences, not structural counts. No unseen assay conditions are imported. |
| projection | data/pathways/acetate-and-atp-formation-from-acetyl-coa-i.yaml; pages/records/MetaCyc_PWY0-1312.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 19 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/acetate-atp-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Native full protein sequences are not independently established; PTA position11 conflicts with the current reference.
- The 1999 acetyl-phosphate Km differs between table and body; reverse AK Vmax temperature also differs.
- Metal tests support alternative use in the tested acetate-phosphorylation assay, not simultaneous occupancy or atomic sites.
- Fixed physiological assembly, channeling and whole-cell flux remain unresolved.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- All five selected microbial records were held unchanged during the required full suite. Four authority terms were added from independent ChEBI/Rhea snapshots and exact native UniProt queries; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T154222Z-acetate-atp-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'Thermotoga acetate and ATP formation: complete chemistry and native enzyme
  evidence'
started_at: '2026-12-10T15:11:05Z'
finished_at: '2026-12-10T15:42:22Z'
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
summary: The exact two-reaction source route now has eight balanced material coefficients,
  an acetyl-phosphate handoff and complete membership. Primary native MSB8 activity
  and metal assays are separated from reviewed reference-sequence assignments, with
  internal kinetic discrepancies and conditional assembly estimates retained.
source:
  git_revision: 12993143150019923c77e820eeda9067a12ede32
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 9f83c5b114091ede47136d190133c0cd5f108fdf31f7344a87a01d986271401c
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 241daa811cb6cffa7bd2e413a980652b1630c7a5b65ed4a1a4459fa953a55c7e
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 406acd8400c8235d12fcf13480fe08b0adf6b11d57c567134f191a5f6cfd39e2
    role: context
  - path: data/pathways/acetate-and-atp-formation-from-acetyl-coa-i.yaml
    sha256: 34801074326dd0af906cbe2f757b5db2d16030dd653efdeb75313eee03a3d892
    role: target
  - path: research/causal_graphs/2026-12-10/acetate-atp-sources.json
    sha256: 91d9e17f319e12e4d5af8f2c5e539e7db51735f635376ac460d9523decf61381
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY0-1312
  path: data/pathways/acetate-and-atp-formation-from-acetyl-coa-i.yaml
  kind: maintained
  label: acetate and ATP formation from acetyl-CoA I
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/acetate-and-atp-formation-from-acetyl-coa-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY0-1312
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1312
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1312
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1312
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1312
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1312
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2401.68s (0:40:01) ===========
  target_ids:
  - MetaCyc:PWY0-1312
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY0-1312
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY0-1312
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - MetaCyc:PWY0-1312
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch8/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch8/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 19 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY0-1312
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY0-1312
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:PWY0-1312; PHOSACETYLTRANS-RXN; ACETATEKIN-RXN; RHEA:19522; RHEA:11354;
    ChEBI255
  locator: Complete pathway, reaction, monomer and complex XML; selected complete
    Rhea142 RDF closure; independent ChEBI255 terms and formula/charge checks.
  summary: Two source reactions, eight material roles, exact pathway orientation and
    acetyl-phosphate handoff checked. GARTRANSFORMYL2-MONOMER is explicitly excluded.
    Generic other-taxon catalysts are not assigned to the local record.
  accessed_at: '2026-12-10T15:42:22Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: UniProtKB:Q9WYB1; UniProtKB:Q9X0L4; MetaCyc:MONOMER-428; MetaCyc:MONOMER-427
  locator: Complete current entries, exact source unification links, catalytic/cofactor/location
    comments and sequence-conflict features; primary N-terminal peptide comparison.
  summary: AK matches only a 12-residue native prefix; PTA differs at position11 (primary
    Y, reference R). Neither proves full purified-sequence identity. Entry taxonomy
    is not assay taxonomy. Cytoplasm and reaction-family assignments retain their
    evidence tier.
  accessed_at: '2026-12-10T15:42:22Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:10074080; DOI:10.1128/JB.181.6.1861-1867.1999
  locator: Original seven-page publisher PDF from secondary mirror; complete main
    scientific text; original Figures1-4 and Tables1-2 visually read.
  summary: Native MSB8 DSM3109 preparations support reversible EC activities and alternative
    Mg/Mn-supported acetate phosphorylation. ATP production uses a separate 50 C coupled
    assay. PTA Km and reverse AK Vmax-temperature reporting contain internal discrepancies
    retained in the record.
  accessed_at: '2026-12-10T15:42:22Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: PMID:10074080
  locator: 1999 native size-estimation and N-terminal results.
  summary: PTA tetramer and AK dimer assignments are conditional size-based inferences,
    not structural counts. No unseen assay conditions are imported.
  accessed_at: '2026-12-10T15:42:22Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/acetate-and-atp-formation-from-acetyl-coa-i.yaml; pages/records/MetaCyc_PWY0-1312.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-10T15:42:22Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 19 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/acetate-atp-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-10T15:42:22Z'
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
  summary: Exact source identity is preserved with explicit sequence and preparation
    limits.
  evidence_ids:
  - identity
  - primary
  dimensions:
  - name: taxon_condition
    value: Native MSB8 enzyme preparations and conditional assays; exact reference
      identity bounded.
    definition: Scope checked against the listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Complete exact microbial pathway, linked native source objects and independently
      inspected chemical authorities.
    definition: Scope checked against the listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Material chemistry, enzyme activities, handoff, location, membership and
      cofactor state distinguished from fixed assembly or atomic mechanism.
    definition: Scope checked against the listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Original database assertions, primary methods/results and abstract-only
      leads remain distinguishable.
    definition: Scope checked against the listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PWY0-1312
- assessment_id: material
  area: graph
  topic: Complete material chemistry
  outcome: supported
  summary: All native material roles and multiplicities are checked; selected orientation
    and any chemical normalization are explicit.
  evidence_ids:
  - native
  dimensions:
  - name: taxon_condition
    value: Native MSB8 enzyme preparations and conditional assays; exact reference
      identity bounded.
    definition: Scope checked against the listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Complete exact microbial pathway, linked native source objects and independently
      inspected chemical authorities.
    definition: Scope checked against the listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Material chemistry, enzyme activities, handoff, location, membership and
      cofactor state distinguished from fixed assembly or atomic mechanism.
    definition: Scope checked against the listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Original database assertions, primary methods/results and abstract-only
      leads remain distinguishable.
    definition: Scope checked against the listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PWY0-1312
- assessment_id: causality
  area: evidence
  topic: Catalytic and cofactor support
  outcome: supported
  summary: Primary experiments support only the qualified activities and conditions;
    annotations and inferred states retain their evidence tier.
  evidence_ids:
  - primary
  - identity
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Native MSB8 enzyme preparations and conditional assays; exact reference
      identity bounded.
    definition: Scope checked against the listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Complete exact microbial pathway, linked native source objects and independently
      inspected chemical authorities.
    definition: Scope checked against the listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Material chemistry, enzyme activities, handoff, location, membership and
      cofactor state distinguished from fixed assembly or atomic mechanism.
    definition: Scope checked against the listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Original database assertions, primary methods/results and abstract-only
      leads remain distinguishable.
    definition: Scope checked against the listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PWY0-1312
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All internal source facts/reactions are accounted for; excluded components
    and unverified mechanisms are explicitly bounded.
  evidence_ids:
  - native
  - identity
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Native MSB8 enzyme preparations and conditional assays; exact reference
      identity bounded.
    definition: Scope checked against the listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Complete exact microbial pathway, linked native source objects and independently
      inspected chemical authorities.
    definition: Scope checked against the listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Material chemistry, enzyme activities, handoff, location, membership and
      cofactor state distinguished from fixed assembly or atomic mechanism.
    definition: Scope checked against the listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Original database assertions, primary methods/results and abstract-only
      leads remain distinguishable.
    definition: Scope checked against the listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PWY0-1312
- assessment_id: limits
  area: evidence
  topic: Unresolved experimental scope
  outcome: unknown
  summary: Remaining exact sequence, assembly, mechanistic and assay-discrepancy limits
    are retained as open scientific questions.
  evidence_ids:
  - primary
  - identity
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Native MSB8 enzyme preparations and conditional assays; exact reference
      identity bounded.
    definition: Scope checked against the listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Complete exact microbial pathway, linked native source objects and independently
      inspected chemical authorities.
    definition: Scope checked against the listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: Material chemistry, enzyme activities, handoff, location, membership and
      cofactor state distinguished from fixed assembly or atomic mechanism.
    definition: Scope checked against the listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Original database assertions, primary methods/results and abstract-only
      leads remain distinguishable.
    definition: Scope checked against the listed evidence.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PWY0-1312
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY0-1312
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Native full protein sequences are not independently established; PTA position11
  conflicts with the current reference.
- The 1999 acetyl-phosphate Km differs between table and body; reverse AK Vmax temperature
  also differs.
- Metal tests support alternative use in the tested acetate-phosphorylation assay,
  not simultaneous occupancy or atomic sites.
- Fixed physiological assembly, channeling and whole-cell flux remain unresolved.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- All five selected microbial records were held unchanged during the required full
  suite. Four authority terms were added from independent ChEBI/Rhea snapshots and
  exact native UniProt queries; all previous authority terms and sources were preserved.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
