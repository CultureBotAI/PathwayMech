# Scientific self-review of Methylphosphonate Degradation I

- Review: 20261214T205735Z-methylphosphonate-bacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T20:17:07Z
- Finished UTC: 2026-12-14T20:57:35Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 40-edge methylphosphonate graph has source-bound GHIL and PhnJ construct qualifications and complete formal chemistry. Eleven unsupported assay-taxon assignments are removed; generic donor classes and metal/assembly limitations remain explicit.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 107d293c779152d0c68c45a911bd7f99ee53f38e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| PathBank:SMP0002077 | data/pathways/methylphosphonate-degradation-i.yaml | maintained | Methylphosphonate Degradation I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | PathBank:SMP0002077 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | PathBank:SMP0002077 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | PathBank:SMP0002077 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | PathBank:SMP0002077 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | PathBank:SMP0002077 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | PathBank:SMP0002077 | ========== 8341 passed, 3 skipped, 22 warnings in 2401.53s (0:40:01) =========== |
| just lint | passed | True | PathBank:SMP0002077 | All checks passed. |
| just render-pages | passed | True | PathBank:SMP0002077 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | PathBank:SMP0002077 | No source mappings changed; all parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch121/kgx | passed | True | PathBank:SMP0002077 | All 40 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | PathBank:SMP0002077 | No whitespace errors. |

## Scientific And Domain Assessments

### Complete source-scoped chemistry and material dependencies

graph: supported. Targets: PathBank:SMP0002077.

Four complete Rhea activities retain methylphosphonate activation, pyrophosphate release, activation-associated PhnJ chemistry and PhnP hydrolysis to ribose1,5-bisphosphate. Three material handoffs connect the route; free phosphate and PRPP are outside its boundary. Exact material roles, elemental balance and charge were independently checked. Generic carrier or hydrogen donor classes do not establish native physiological donor identity.

### Reference identity and assay preparation

identity: supported. Targets: PathBank:SMP0002077.

The exact historical PathBank ZIP and native OWL member were recovered and verified. Source chemical-xref errors are not adopted as exact identifiers. Fresh UniProt entries identify reference proteins; their organism fields are no longer recast as assay-taxon evidence.

### Source-defined pathway boundary and experimental limits

completeness: supported. Targets: PathBank:SMP0002077.

The source-defined four-reaction route is represented without claiming universal K-12 growth, full cellular phosphate assimilation, invariant assembly copy number, active Fe-S replacement by structural Zn or one SAM per physiological substrate turnover.

### Native and generated agreement

representation: supported. Targets: PathBank:SMP0002077.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Exact PathBank OWL, fresh UniProt entries, pinned Rhea142 and independent ChEBI authority; selected-source-files.json; draft-report.json; native-and-protein-reading-receipt.json; draft-identifier-check.json | supports | The exact historical PathBank ZIP and native OWL member were recovered and verified. Source chemical-xref errors are not adopted as exact identifiers. Fresh UniProt entries identify reference proteins; their organism fields are no longer recast as assay-taxon evidence. |
| chemistry | PathBank:SMP0002077; formal-chemistry-proof.json; biology-source-checks.json; chemical-authority.json | supports | Four complete Rhea activities retain methylphosphonate activation, pyrophosphate release, activation-associated PhnJ chemistry and PhnP hydrolysis to ribose1,5-bisphosphate. Three material handoffs connect the route; free phosphate and PRPP are outside its boundary. Exact material roles, elemental balance and charge were independently checked. Generic carrier or hydrogen donor classes do not establish native physiological donor identity. |
| primary | PMID:22089136,26280334,19366688,21341651,15342581,36813778; primary-reading-receipt.json; quote-checks.json; exact bound source artifacts | supports | The original BioC main text and Methods establish GST-cleavage-dependent GHIL activity and anaerobically reconstituted PhnJ with SAM/dithionite and only 1–4 turnovers. GHIJ structural assemblies differ from GHIL reconstitution. PhnP metal preferences and physiological hydrolysis evidence remain abstract-level. |
| projection | data/pathways/methylphosphonate-degradation-i.yaml; pages/records/PathBank_SMP0002077.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 40 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/methylphosphonate-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The GHIL tag-cleaved reconstitution is distinct from larger GHIJ/GHIJKL structural assemblies; no cross-context copy-number transfer is made.
- PhnJ assays required GST cleavage and anaerobic iron-sulfur reconstitution, produced only 1–4 turnovers, and do not establish a fixed SAM-to-substrate turnover ratio.
- Generic donor/acceptor classes and ETF-like carrier classes do not identify a physiological reducing system.
- PhnP metal evidence inspected here is abstract-level; probable Mn-site identities, activity with a surrogate substrate and remote structural Zn are distinguished.
- K-12 reference proteins and the phase-variable phnE background do not establish universal phosphonate-supported growth.
- The 2023 assembly article was inspected at abstract level; unsuccessful direct full-text access and search-result excerpts do not count as original full-body inspection.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Remove 23 inferred assay-taxon fields, add CaiC/GHIL/PhnJ preparation qualifications, bind exact fresh protein and primary evidence, and retain all 72 source-scoped causal edges with independently checked chemical roles.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T205735Z-methylphosphonate-bacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Methylphosphonate Degradation I
started_at: '2026-12-14T20:17:07Z'
finished_at: '2026-12-14T20:57:35Z'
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
summary: The 40-edge methylphosphonate graph has source-bound GHIL and PhnJ construct
  qualifications and complete formal chemistry. Eleven unsupported assay-taxon assignments
  are removed; generic donor classes and metal/assembly limitations remain explicit.
source:
  git_revision: 107d293c779152d0c68c45a911bd7f99ee53f38e
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 49621e6342ab2be09c45166e21287ecf8878b9b51d3d7844be96643e47c9fde4
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 6b42b9167bd92cd0a999aa491ae053c571c0a4603902bd643f2339f1d2b4422e
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 7b84a91f7d80e63a3fba2e9de3b7a93c6737e20ad6b10d60fa22851317a0a18d
    role: context
  - path: data/pathways/methylphosphonate-degradation-i.yaml
    sha256: a78ce489c64262772d11c2f8b61f69b9de6d35d0bbfec1a2fbbaefc0354add4b
    role: target
  - path: research/causal_graphs/2026-12-10/hundred-and-twenty-first-batch-authority-additions.json
    sha256: d4bdd2840d1d888a241bdba79316c09ddeddd60493589bca228bcae3c231c933
    role: context
  - path: research/causal_graphs/2026-12-10/methylphosphonate-bacteria-sources.json
    sha256: e77575ee7ea75c5884a1c7a8821a261c881749d302ec6a95282e7486295803a0
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 3eef4b6b8ed55f6ed6f021abb4328084d1cc45a408f9d9f9badb2314151668ff
    role: context
targets:
- target_id: PathBank:SMP0002077
  path: data/pathways/methylphosphonate-degradation-i.yaml
  label: Methylphosphonate Degradation I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methylphosphonate-degradation-i.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - PathBank:SMP0002077
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002077
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002077
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002077
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002077
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - PathBank:SMP0002077
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8341 passed, 3 skipped, 22 warnings in 2401.53s (0:40:01) ===========
  target_ids:
  - PathBank:SMP0002077
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - PathBank:SMP0002077
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - PathBank:SMP0002077
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: No source mappings changed; all parsed export rows preserved.
  target_ids:
  - PathBank:SMP0002077
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch121/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch121/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 40 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - PathBank:SMP0002077
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - PathBank:SMP0002077
evidence:
- evidence_id: native
  kind: database
  reference: Exact PathBank OWL, fresh UniProt entries, pinned Rhea142 and independent
    ChEBI authority
  locator: selected-source-files.json; draft-report.json; native-and-protein-reading-receipt.json;
    draft-identifier-check.json
  summary: The exact historical PathBank ZIP and native OWL member were recovered
    and verified. Source chemical-xref errors are not adopted as exact identifiers.
    Fresh UniProt entries identify reference proteins; their organism fields are no
    longer recast as assay-taxon evidence.
  accessed_at: '2026-12-14T20:57:35Z'
  support: supports
- evidence_id: chemistry
  kind: record_content
  reference: PathBank:SMP0002077
  locator: formal-chemistry-proof.json; biology-source-checks.json; chemical-authority.json
  summary: Four complete Rhea activities retain methylphosphonate activation, pyrophosphate
    release, activation-associated PhnJ chemistry and PhnP hydrolysis to ribose1,5-bisphosphate.
    Three material handoffs connect the route; free phosphate and PRPP are outside
    its boundary. Exact material roles, elemental balance and charge were independently
    checked. Generic carrier or hydrogen donor classes do not establish native physiological
    donor identity.
  accessed_at: '2026-12-14T20:57:35Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:22089136,26280334,19366688,21341651,15342581,36813778
  locator: primary-reading-receipt.json; quote-checks.json; exact bound source artifacts
  summary: The original BioC main text and Methods establish GST-cleavage-dependent
    GHIL activity and anaerobically reconstituted PhnJ with SAM/dithionite and only
    1–4 turnovers. GHIJ structural assemblies differ from GHIL reconstitution. PhnP
    metal preferences and physiological hydrolysis evidence remain abstract-level.
  accessed_at: '2026-12-14T20:57:35Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/methylphosphonate-degradation-i.yaml; pages/records/PathBank_SMP0002077.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T20:57:35Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 40 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/methylphosphonate-bacteria-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-14T20:57:35Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: chemistry
  area: graph
  topic: Complete source-scoped chemistry and material dependencies
  outcome: supported
  summary: Four complete Rhea activities retain methylphosphonate activation, pyrophosphate
    release, activation-associated PhnJ chemistry and PhnP hydrolysis to ribose1,5-bisphosphate.
    Three material handoffs connect the route; free phosphate and PRPP are outside
    its boundary. Exact material roles, elemental balance and charge were independently
    checked. Generic carrier or hydrogen donor classes do not establish native physiological
    donor identity.
  evidence_ids:
  - chemistry
  target_ids:
  - PathBank:SMP0002077
- assessment_id: identity
  area: identity
  topic: Reference identity and assay preparation
  outcome: supported
  summary: The exact historical PathBank ZIP and native OWL member were recovered
    and verified. Source chemical-xref errors are not adopted as exact identifiers.
    Fresh UniProt entries identify reference proteins; their organism fields are no
    longer recast as assay-taxon evidence.
  evidence_ids:
  - native
  - primary
  target_ids:
  - PathBank:SMP0002077
- assessment_id: coverage
  area: completeness
  topic: Source-defined pathway boundary and experimental limits
  outcome: supported
  summary: The source-defined four-reaction route is represented without claiming
    universal K-12 growth, full cellular phosphate assimilation, invariant assembly
    copy number, active Fe-S replacement by structural Zn or one SAM per physiological
    substrate turnover.
  evidence_ids:
  - native
  - chemistry
  - primary
  target_ids:
  - PathBank:SMP0002077
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - PathBank:SMP0002077
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The GHIL tag-cleaved reconstitution is distinct from larger GHIJ/GHIJKL structural
  assemblies; no cross-context copy-number transfer is made.
- PhnJ assays required GST cleavage and anaerobic iron-sulfur reconstitution, produced
  only 1–4 turnovers, and do not establish a fixed SAM-to-substrate turnover ratio.
- Generic donor/acceptor classes and ETF-like carrier classes do not identify a physiological
  reducing system.
- PhnP metal evidence inspected here is abstract-level; probable Mn-site identities,
  activity with a surrogate substrate and remote structural Zn are distinguished.
- K-12 reference proteins and the phase-variable phnE background do not establish
  universal phosphonate-supported growth.
- The 2023 assembly article was inspected at abstract level; unsuccessful direct full-text
  access and search-result excerpts do not count as original full-body inspection.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Remove 23 inferred assay-taxon
  fields, add CaiC/GHIL/PhnJ preparation qualifications, bind exact fresh protein
  and primary evidence, and retain all 72 source-scoped causal edges with independently
  checked chemical roles.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
