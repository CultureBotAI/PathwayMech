# Yeast 2-phenylethanol: balanced core reactions and qualified Aro10 evidence

- Review: 20261210T122028Z-phenylethanol-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-10T11:40:37Z
- Finished UTC: 2026-12-10T12:20:28Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Six core reactions now have complete balanced material accounting, verified chemical states, handoffs and membership. Primary Aro10 and D22 product evidence are separated from S288c source assignments; upstream composites remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base beb8ed6432ecfbc931b13b23f33b9642799c037d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| WikiPathways:WP5587 | data/pathways/2-phenylethanol-biosynthesis.yaml | maintained | 2-phenylethanol biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | WikiPathways:WP5587 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | WikiPathways:WP5587 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | WikiPathways:WP5587 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | WikiPathways:WP5587 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | WikiPathways:WP5587 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | WikiPathways:WP5587 | ========== 8252 passed, 3 skipped, 12 warnings in 2644.80s (0:44:04) =========== |
| just lint | passed | True | WikiPathways:WP5587 | All checks passed. |
| just render-pages | passed | True | WikiPathways:WP5587 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | WikiPathways:WP5587 | Regenerated committed mappings; source-element changes were checked against refreshed native source entries. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch3/kgx | passed | True | WikiPathways:WP5587 | All 62 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | WikiPathways:WP5587 | No whitespace errors. |

## Scientific And Domain Assessments

### Source strain and chemical forms

identity: supported. Targets: WikiPathways:WP5587.

S288c source proteins, D22 whole cells and the unspecified Aro10 donor are kept distinct. Three chemical states are normalized from independent authorities.

### Six core equations and local connections

graph: supported. Targets: WikiPathways:WP5587.

All25 material edges are atom/charge balanced and six core reactions have explicit membership. Condensed upstream source interactions are not misrepresented as complete elementary chemistry.

### Purified catalyst versus whole-cell output

evidence: supported. Targets: WikiPathways:WP5587.

Aro10 primary catalysis retains its measured termini and tag. D22 output is separate from gene-expression associations and no universal Aro10 requirement is inferred.

### Remaining composite and exact-ADH2 support

graph: unknown. Targets: WikiPathways:WP5587.

Four upstream composites, glucose phosphorylation accounting and exact-substrate ADH2 evidence remain unresolved; this is not a complete elementary pathway sequence.

### Native and generated agreement

representation: supported. Targets: WikiPathways:WP5587.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | WikiPathways:WP5587; ten reviewed S288c UniProt entries; Complete WP5587_r142132 GPML biological nodes/interactions/groups; original SHA256 6b3564b0720473131a8fcc8e9dee27c697bdfae1b4fa80139b0329735776f608; all relevant UniProt activity/cofactor/SGD annotations inspected | supports | Issued GPML interactions and original assertions are preserved. Four upstream composites and glucose phosphorylation without ATP accounting remain explicit. Generic ADH2 alcohol annotation does not establish measured exact 2-phenylethanol specificity. |
| chemistry | RHEA:25152; RHEA:14185; RHEA:63740; RHEA:14717; RHEA:13897; RHEA:21648; Complete native Rhea142 family/side closure and independent ChEBI255 formulas/charges; six equations and25 unit material coefficients independently balanced | supports | Prephenate, erythrose4-phosphate and DAHP now use compatible ionic states. The six normalized reactions have full material accounting and supported identical-metabolite handoffs. |
| aro10 | PMID:21501384; DOI:10.1111/j.1742-4658.2011.08103.x; Licensed original12-page Wiley PDF; Resultspp1844-1845 and Methods1850-1851; original Fig2/3 and Table1 visually checked; SHA256 b2218c8443aa7db44eca4661531a3aa883a7c1beff95eff56aefb27ad1f44003 | supports | Purified pET17PPDC-His Aro10 catalyzes phenylpyruvate decarboxylation. Retained C-terminal6xHis and measured loss of the first two residues qualify the enzyme. NADH belongs to the assay coupling reaction. |
| organism | PMID:40724265; PMID:12902239; PMC12294199 complete Methods2.1-2.8 and Results3.1-3.5; PMC169140 Methods/Results/Discussion and Tables2-5; no original figure visual inspection | supports | D22 whole-cell HPLC supports product formation, not individual qPCR-based flux claims. The CEN.PK ARO10 experiments show condition-dependent alternate decarboxylation, not universal necessity. |
| projection | data/pathways/2-phenylethanol-biosynthesis.yaml; pages/records/WikiPathways_WP5587.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 62 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/phenylethanol-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Four upstream broken-line conversions remain composite and glucose phosphorylation retains incomplete ATP accounting.
- ADH2 exact phenylacetaldehyde specificity remains diagram-based; the2025 expression data do not establish it independently.
- S288c database proteins are not asserted to be identical to D-22 or the unspecified2011 genomic-DNA donor.
- Alternative decarboxylases documented in Vuralhan2003 mean Aro10 is not asserted universally necessary.
- Rhea normalization is not experimental observation of every ionic species.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- The preceding full run failed two tests: construct-specific display nodes were omitted from a graph-test expectation, and ten source-mapping paths were stale. The expectation was corrected without weakening base-node coverage, SSSOM was regenerated, and all 85 focused tests passed. The complete combined suite recorded here subsequently passed.
- Shared authority inputs changed by exactly three independently verified Rhea additions for batch 4. Existing authority objects and all batch 3 native records remained unchanged; the source context was re-inspected and assessed before this review.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261210T122028Z-phenylethanol-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'Yeast 2-phenylethanol: balanced core reactions and qualified Aro10 evidence'
started_at: '2026-12-10T11:40:37Z'
finished_at: '2026-12-10T12:20:28Z'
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
summary: Six core reactions now have complete balanced material accounting, verified
  chemical states, handoffs and membership. Primary Aro10 and D22 product evidence
  are separated from S288c source assignments; upstream composites remain explicit.
source:
  git_revision: beb8ed6432ecfbc931b13b23f33b9642799c037d
  state: working_tree
  inputs:
  - path: data/identifier_authorities/ontology.json
    sha256: a727033eb385343e6ae65719ac60e02ac16e79b03674d43f8cfc29cbfb3a9a95
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: b6e88c50294e15419959d3399b682987c20c3e57a6a9f30e6fe43729264614da
    role: context
  - path: data/pathways/2-phenylethanol-biosynthesis.yaml
    sha256: 2be12877c875bb52b9ad51d9496fc904bd28b16b97fb583970e0a4af96888b22
    role: target
  - path: research/causal_graphs/2026-12-10/phenylethanol-sources.json
    sha256: 9ad8db94d370c1d3f16a9b2358e5a9760b8234e9817473fecc8b52a26b3f512e
    role: context
  - path: src/pathwaymech/schema.py
    sha256: 0763413b2174e746c8a06800e20853f79502fc03ed61ace403696fc4f396ea75
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: WikiPathways:WP5587
  path: data/pathways/2-phenylethanol-biosynthesis.yaml
  label: 2-phenylethanol biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/2-phenylethanol-biosynthesis.yaml
    role: maintained scientific pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - WikiPathways:WP5587
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP5587
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP5587
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP5587
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP5587
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - WikiPathways:WP5587
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8252 passed, 3 skipped, 12 warnings in 2644.80s (0:44:04) ===========
  target_ids:
  - WikiPathways:WP5587
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - WikiPathways:WP5587
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - WikiPathways:WP5587
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Regenerated committed mappings; source-element changes were checked against
    refreshed native source entries.
  target_ids:
  - WikiPathways:WP5587
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch3/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch3/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 62 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - WikiPathways:WP5587
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - WikiPathways:WP5587
evidence:
- evidence_id: native
  kind: database
  reference: WikiPathways:WP5587; ten reviewed S288c UniProt entries
  locator: Complete WP5587_r142132 GPML biological nodes/interactions/groups; original
    SHA256 6b3564b0720473131a8fcc8e9dee27c697bdfae1b4fa80139b0329735776f608; all relevant
    UniProt activity/cofactor/SGD annotations inspected
  summary: Issued GPML interactions and original assertions are preserved. Four upstream
    composites and glucose phosphorylation without ATP accounting remain explicit.
    Generic ADH2 alcohol annotation does not establish measured exact 2-phenylethanol
    specificity.
  accessed_at: '2026-12-10T12:20:28Z'
  support: supports
- evidence_id: chemistry
  kind: database
  reference: RHEA:25152; RHEA:14185; RHEA:63740; RHEA:14717; RHEA:13897; RHEA:21648
  locator: Complete native Rhea142 family/side closure and independent ChEBI255 formulas/charges;
    six equations and25 unit material coefficients independently balanced
  summary: Prephenate, erythrose4-phosphate and DAHP now use compatible ionic states.
    The six normalized reactions have full material accounting and supported identical-metabolite
    handoffs.
  accessed_at: '2026-12-10T12:20:28Z'
  support: supports
- evidence_id: aro10
  kind: primary_source
  reference: PMID:21501384; DOI:10.1111/j.1742-4658.2011.08103.x
  locator: Licensed original12-page Wiley PDF; Resultspp1844-1845 and Methods1850-1851;
    original Fig2/3 and Table1 visually checked; SHA256 b2218c8443aa7db44eca4661531a3aa883a7c1beff95eff56aefb27ad1f44003
  summary: Purified pET17PPDC-His Aro10 catalyzes phenylpyruvate decarboxylation.
    Retained C-terminal6xHis and measured loss of the first two residues qualify the
    enzyme. NADH belongs to the assay coupling reaction.
  accessed_at: '2026-12-10T12:20:28Z'
  support: supports
- evidence_id: organism
  kind: primary_source
  reference: PMID:40724265; PMID:12902239
  locator: PMC12294199 complete Methods2.1-2.8 and Results3.1-3.5; PMC169140 Methods/Results/Discussion
    and Tables2-5; no original figure visual inspection
  summary: D22 whole-cell HPLC supports product formation, not individual qPCR-based
    flux claims. The CEN.PK ARO10 experiments show condition-dependent alternate decarboxylation,
    not universal necessity.
  accessed_at: '2026-12-10T12:20:28Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/2-phenylethanol-biosynthesis.yaml; pages/records/WikiPathways_WP5587.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-10T12:20:28Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 62 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/phenylethanol-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-10T12:20:28Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Source strain and chemical forms
  summary: S288c source proteins, D22 whole cells and the unspecified Aro10 donor
    are kept distinct. Three chemical states are normalized from independent authorities.
  evidence_ids:
  - native
  - chemistry
  - organism
  outcome: supported
  target_ids:
  - WikiPathways:WP5587
- assessment_id: material
  area: graph
  topic: Six core equations and local connections
  summary: All25 material edges are atom/charge balanced and six core reactions have
    explicit membership. Condensed upstream source interactions are not misrepresented
    as complete elementary chemistry.
  evidence_ids:
  - chemistry
  - native
  outcome: supported
  target_ids:
  - WikiPathways:WP5587
- assessment_id: causality
  area: evidence
  topic: Purified catalyst versus whole-cell output
  summary: Aro10 primary catalysis retains its measured termini and tag. D22 output
    is separate from gene-expression associations and no universal Aro10 requirement
    is inferred.
  evidence_ids:
  - aro10
  - organism
  outcome: supported
  target_ids:
  - WikiPathways:WP5587
- assessment_id: coverage
  area: graph
  topic: Remaining composite and exact-ADH2 support
  summary: Four upstream composites, glucose phosphorylation accounting and exact-substrate
    ADH2 evidence remain unresolved; this is not a complete elementary pathway sequence.
  evidence_ids:
  - native
  - organism
  outcome: unknown
  target_ids:
  - WikiPathways:WP5587
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - WikiPathways:WP5587
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Four upstream broken-line conversions remain composite and glucose phosphorylation
  retains incomplete ATP accounting.
- ADH2 exact phenylacetaldehyde specificity remains diagram-based; the2025 expression
  data do not establish it independently.
- S288c database proteins are not asserted to be identical to D-22 or the unspecified2011
  genomic-DNA donor.
- Alternative decarboxylases documented in Vuralhan2003 mean Aro10 is not asserted
  universally necessary.
- Rhea normalization is not experimental observation of every ionic species.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- 'The preceding full run failed two tests: construct-specific display nodes were
  omitted from a graph-test expectation, and ten source-mapping paths were stale.
  The expectation was corrected without weakening base-node coverage, SSSOM was regenerated,
  and all 85 focused tests passed. The complete combined suite recorded here subsequently
  passed.'
- Shared authority inputs changed by exactly three independently verified Rhea additions
  for batch 4. Existing authority objects and all batch 3 native records remained
  unchanged; the source context was re-inspected and assessed before this review.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
