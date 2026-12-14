# Scientific self-review of Mycobacterium tuberculosis trehalose biosynthesis

- Review: 20261214T210219Z-mtu-trehalose-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T20:17:17Z
- Finished UTC: 2026-12-14T21:02:19Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 53-edge trehalose graph has corrected protonation, explicit chain shortening and ordered handoffs, but the Mn-cofactor claim remains evidence-limited.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 107d293c779152d0c68c45a911bd7f99ee53f38e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| Reactome:R-MTU-868688 | data/pathways/mycobacterium-trehalose-biosynthesis.yaml | maintained | Mycobacterium tuberculosis trehalose biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | Reactome:R-MTU-868688 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | Reactome:R-MTU-868688 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | Reactome:R-MTU-868688 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | Reactome:R-MTU-868688 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | Reactome:R-MTU-868688 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | Reactome:R-MTU-868688 | ========== 8341 passed, 3 skipped, 22 warnings in 2401.53s (0:40:01) =========== |
| just lint | passed | True | Reactome:R-MTU-868688 | All checks passed. |
| just render-pages | passed | True | Reactome:R-MTU-868688 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | Reactome:R-MTU-868688 | No source mappings changed; all parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch123/kgx | passed | True | Reactome:R-MTU-868688 | All 53 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | Reactome:R-MTU-868688 | No whitespace errors. |

## Scientific And Domain Assessments

### Chemical roles and material dependencies

graph: supported. Targets: Reactome:R-MTU-868688.

Three discrete sugar reactions balance after replacing neutral trehalose phosphate with its dianion. Seventeen material-role coefficients, three complex copy counts and two source-ordered handoffs are explicit. A distinct n-2 glucan node prevents chain-length collapse; polymer classes are not assigned a fixed molecular balance.

### Source identity and experimental scope

identity: supported. Targets: Reactome:R-MTU-868688.

The record now binds the independently retained 2026-10-10 Reactome export rather than the unavailable older export. All nineteen reference bindings are exact. The TreZ product pointer discrepancy is corrected using the source comment and independent TreZ annotation; the original export remains unchanged.

### Source-defined boundary and remaining evidence

completeness: concern. Targets: Reactome:R-MTU-868688.

The two synthesis routes and reversible TreS branch are represented with chemical, chain-length, construct and taxon boundaries. The retained Mn-cofactor annotation is explicitly qualified but still needs stronger experimental resolution before the graph can receive an unqualified bounded pass.

### Native and generated agreement

representation: supported. Targets: Reactome:R-MTU-868688.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### otsb2-manganese-support: Manganese cofactor assignment lacks resolved primary support

major / open / confirmed; issue key: mtu-trehalose-20261213-manganese-support.

UniProt annotates Mn2+ as an OtsB2 cofactor, citing the 2004 and 2005 studies. The inspected 2005 Table III reports Mn and no added cation both at 26% of the Mg activity, which does not isolate manganese-specific stimulation. The 2004 article was available as an abstract only. This is an unresolved support gap, not evidence that manganese cannot function as a cofactor.

## Recommended Actions And Acceptance Checks

### resolve-otsb2-manganese

Inspect the full 2004 OtsB2 cation experiments or another direct metal-defined assay; retain, narrow or remove the Mn-cofactor edge according to the result.

- Distinguish residual activity without added cation from manganese-dependent activity and document assay controls.
- Write any supported edge change through native history, regenerate and validate, then save a successor assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Reactome, UniProt, Rhea and ChEBI selected source objects; private-source-bindings.json; source-reading-progress.json; new-glucan-authority-proof.json | supports | The record now binds the independently retained 2026-10-10 Reactome export rather than the unavailable older export. All nineteen reference bindings are exact. The TreZ product pointer discrepancy is corrected using the source comment and independent TreZ annotation; the original export remains unchanged. |
| chemistry | Reactome:R-MTU-868688; draft-formal-chemistry-check.json; rhea-selected-scientific-reading.json; private-checks.json | supports | Three discrete sugar reactions balance after replacing neutral trehalose phosphate with its dianion. Seventeen material-role coefficients, three complex copy counts and two source-ordered handoffs are explicit. A distinct n-2 glucan node prevents chain-length collapse; polymer classes are not assigned a fixed molecular balance. |
| primary | PMID:10658666,12473104,15158675,15703182,23601637; source-reading-progress.json; quote-text-check.json; selected-source-files.json | supports | Recombinant OtsA solution size suggests a tetramer; OtsB2 Mg preference is supported by phosphate-release assays. TreS native-substrate NMR, H37Rv overexpression, M. smegmatis genetics and fluorosugar analogs are distinguished. TreY/TreZ isolated-enzyme methods remain unavailable. The inspected OtsB2 cation panel reports equal activity with Mn and without added cation, leaving the positive Mn-cofactor assignment unresolved. |
| projection | data/pathways/mycobacterium-trehalose-biosynthesis.yaml; pages/records/Reactome_R-MTU-868688.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 53 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/mtu-trehalose-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Original publications, metadata abstracts, derived web renderings and database annotations are explicitly distinguished.
- CBORG quota exceeded; bounded shared-library retrieval timeouts do not establish remote absence.
- TreY/TreZ isolated H37Rv primary methods remain unavailable; retained catalytic assignments are source-scoped.
- Mn cofactor annotation does not establish Mn-specific stimulation in the inspected 2005 cation panel.
- Polymer chain lengths, protein constructs, orthologs and assay conditions remain distinct.
- TreZ native product pointer conflicts with its reaction description and independent UniProt annotation; corrected trehalose product is explicitly justified.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Make 45 material coefficients and 13 complex copy counts explicit; add the sulfate-import proton, normalize trehalose phosphate, separate the shortened glucan and add two pathway handoffs; bind inspected evidence with construct, source and assay limitations.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T210219Z-mtu-trehalose-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Mycobacterium tuberculosis trehalose biosynthesis
started_at: '2026-12-14T20:17:17Z'
finished_at: '2026-12-14T21:02:19Z'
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
summary: The 53-edge trehalose graph has corrected protonation, explicit chain shortening
  and ordered handoffs, but the Mn-cofactor claim remains evidence-limited.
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
  - path: data/pathways/mycobacterium-trehalose-biosynthesis.yaml
    sha256: 36b35dd1da5e0e42c93a319c88cce2b8e18c5e6d90306bc286e04479bd3cc3b7
    role: target
  - path: research/causal_graphs/2026-12-10/hundred-and-twenty-third-batch-authority-additions.json
    sha256: 552787648d3d828dd1c1884a60c957793208a552c10e20e124f7ab772ca6c95e
    role: context
  - path: research/causal_graphs/2026-12-10/mtu-trehalose-sources.json
    sha256: 9b2adc04911b5b61d79adb64e8a872ec0b2089306387f531f588fac0a3c64518
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 3eef4b6b8ed55f6ed6f021abb4328084d1cc45a408f9d9f9badb2314151668ff
    role: context
targets:
- target_id: Reactome:R-MTU-868688
  path: data/pathways/mycobacterium-trehalose-biosynthesis.yaml
  label: Mycobacterium tuberculosis trehalose biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mycobacterium-trehalose-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - Reactome:R-MTU-868688
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - Reactome:R-MTU-868688
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - Reactome:R-MTU-868688
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - Reactome:R-MTU-868688
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - Reactome:R-MTU-868688
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - Reactome:R-MTU-868688
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8341 passed, 3 skipped, 22 warnings in 2401.53s (0:40:01) ===========
  target_ids:
  - Reactome:R-MTU-868688
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - Reactome:R-MTU-868688
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - Reactome:R-MTU-868688
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: No source mappings changed; all parsed export rows preserved.
  target_ids:
  - Reactome:R-MTU-868688
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch123/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch123/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 53 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - Reactome:R-MTU-868688
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - Reactome:R-MTU-868688
evidence:
- evidence_id: native
  kind: database
  reference: Reactome, UniProt, Rhea and ChEBI selected source objects
  locator: private-source-bindings.json; source-reading-progress.json; new-glucan-authority-proof.json
  summary: The record now binds the independently retained 2026-10-10 Reactome export
    rather than the unavailable older export. All nineteen reference bindings are
    exact. The TreZ product pointer discrepancy is corrected using the source comment
    and independent TreZ annotation; the original export remains unchanged.
  accessed_at: '2026-12-14T21:02:19Z'
  support: supports
- evidence_id: chemistry
  kind: record_content
  reference: Reactome:R-MTU-868688
  locator: draft-formal-chemistry-check.json; rhea-selected-scientific-reading.json;
    private-checks.json
  summary: Three discrete sugar reactions balance after replacing neutral trehalose
    phosphate with its dianion. Seventeen material-role coefficients, three complex
    copy counts and two source-ordered handoffs are explicit. A distinct n-2 glucan
    node prevents chain-length collapse; polymer classes are not assigned a fixed
    molecular balance.
  accessed_at: '2026-12-14T21:02:19Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:10658666,12473104,15158675,15703182,23601637
  locator: source-reading-progress.json; quote-text-check.json; selected-source-files.json
  summary: Recombinant OtsA solution size suggests a tetramer; OtsB2 Mg preference
    is supported by phosphate-release assays. TreS native-substrate NMR, H37Rv overexpression,
    M. smegmatis genetics and fluorosugar analogs are distinguished. TreY/TreZ isolated-enzyme
    methods remain unavailable. The inspected OtsB2 cation panel reports equal activity
    with Mn and without added cation, leaving the positive Mn-cofactor assignment
    unresolved.
  accessed_at: '2026-12-14T21:02:19Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/mycobacterium-trehalose-biosynthesis.yaml; pages/records/Reactome_R-MTU-868688.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T21:02:19Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 53 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/mtu-trehalose-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-14T21:02:19Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: chemistry
  area: graph
  topic: Chemical roles and material dependencies
  outcome: supported
  summary: Three discrete sugar reactions balance after replacing neutral trehalose
    phosphate with its dianion. Seventeen material-role coefficients, three complex
    copy counts and two source-ordered handoffs are explicit. A distinct n-2 glucan
    node prevents chain-length collapse; polymer classes are not assigned a fixed
    molecular balance.
  evidence_ids:
  - chemistry
  - native
  target_ids:
  - Reactome:R-MTU-868688
- assessment_id: identity
  area: identity
  topic: Source identity and experimental scope
  outcome: supported
  summary: The record now binds the independently retained 2026-10-10 Reactome export
    rather than the unavailable older export. All nineteen reference bindings are
    exact. The TreZ product pointer discrepancy is corrected using the source comment
    and independent TreZ annotation; the original export remains unchanged.
  evidence_ids:
  - native
  - primary
  target_ids:
  - Reactome:R-MTU-868688
- assessment_id: coverage
  area: completeness
  topic: Source-defined boundary and remaining evidence
  outcome: concern
  summary: The two synthesis routes and reversible TreS branch are represented with
    chemical, chain-length, construct and taxon boundaries. The retained Mn-cofactor
    annotation is explicitly qualified but still needs stronger experimental resolution
    before the graph can receive an unqualified bounded pass.
  evidence_ids:
  - native
  - chemistry
  - primary
  target_ids:
  - Reactome:R-MTU-868688
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - Reactome:R-MTU-868688
  evidence_ids:
  - projection
findings:
- finding_id: otsb2-manganese-support
  issue_key: mtu-trehalose-20261213-manganese-support
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Manganese cofactor assignment lacks resolved primary support
  description: UniProt annotates Mn2+ as an OtsB2 cofactor, citing the 2004 and 2005
    studies. The inspected 2005 Table III reports Mn and no added cation both at 26%
    of the Mg activity, which does not isolate manganese-specific stimulation. The
    2004 article was available as an abstract only. This is an unresolved support
    gap, not evidence that manganese cannot function as a cofactor.
  target_ids:
  - Reactome:R-MTU-868688
  field_paths:
  - mechanistic_edges
  evidence_ids:
  - native
  - primary
  normalization_reason: A database evidence code alone does not resolve a positive
    catalytic-cofactor claim when the accessible primary control comparison is non-discriminating.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mycobacterium-trehalose-biosynthesis.yaml
    role: maintained pathway record
actions:
- action_id: resolve-otsb2-manganese
  description: Inspect the full 2004 OtsB2 cation experiments or another direct metal-defined
    assay; retain, narrow or remove the Mn-cofactor edge according to the result.
  finding_ids:
  - otsb2-manganese-support
  target_ids:
  - Reactome:R-MTU-868688
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mycobacterium-trehalose-biosynthesis.yaml
    role: maintained pathway record
  acceptance_checks:
  - Distinguish residual activity without added cation from manganese-dependent activity
    and document assay controls.
  - Write any supported edge change through native history, regenerate and validate,
    then save a successor assessment.
limitations:
- Agent self-review, not independent or human approval.
- Original publications, metadata abstracts, derived web renderings and database annotations
  are explicitly distinguished.
- CBORG quota exceeded; bounded shared-library retrieval timeouts do not establish
  remote absence.
- TreY/TreZ isolated H37Rv primary methods remain unavailable; retained catalytic
  assignments are source-scoped.
- Mn cofactor annotation does not establish Mn-specific stimulation in the inspected
  2005 cation panel.
- Polymer chain lengths, protein constructs, orthologs and assay conditions remain
  distinct.
- TreZ native product pointer conflicts with its reaction description and independent
  UniProt annotation; corrected trehalose product is explicitly justified.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Make 45 material coefficients
  and 13 complex copy counts explicit; add the sulfate-import proton, normalize trehalose
  phosphate, separate the shortened glucan and add two pathway handoffs; bind inspected
  evidence with construct, source and assay limitations.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
