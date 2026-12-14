# Scientific self-review of Sulfate assimilation

- Review: 20261214T210219Z-mtu-sulfate-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T20:17:15Z
- Finished UTC: 2026-12-14T21:02:19Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 73-edge sulfate module has explicit balanced chemistry and source-scoped transporter, complex and CysQ evidence.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 107d293c779152d0c68c45a911bd7f99ee53f38e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| Reactome:R-MTU-936635 | data/pathways/mycobacterium-sulfate-assimilation.yaml | maintained | Sulfate assimilation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | Reactome:R-MTU-936635 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | Reactome:R-MTU-936635 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | Reactome:R-MTU-936635 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | Reactome:R-MTU-936635 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | Reactome:R-MTU-936635 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | Reactome:R-MTU-936635 | ========== 8341 passed, 3 skipped, 22 warnings in 2401.53s (0:40:01) =========== |
| just lint | passed | True | Reactome:R-MTU-936635 | All checks passed. |
| just render-pages | passed | True | Reactome:R-MTU-936635 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | Reactome:R-MTU-936635 | No source mappings changed; all parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch123/kgx | passed | True | Reactome:R-MTU-936635 | All 73 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | Reactome:R-MTU-936635 | No whitespace errors. |

## Scientific And Domain Assessments

### Chemical roles and material dependencies

graph: supported. Targets: Reactome:R-MTU-936635.

All five discrete reactions balance with 28 explicit material-role coefficients, including the newly restored transporter proton. Ten complex-member copy counts follow exact BioPAX stoichiometry objects; formal ATP normalization is not a measured transport-coupling ratio.

### Source identity and experimental scope

identity: supported. Targets: Reactome:R-MTU-936635.

The exact historical Reactome and CysNC collection bytes were recovered. All nine references bind selected files, with original JATS, metadata abstracts and derived Wiley renderings distinguished. Fresh CysA and CysQ comments do not justify transferring uninspected sequence or localization assertions.

### Source-defined boundary and remaining evidence

completeness: supported. Targets: Reactome:R-MTU-936635.

The source-defined uptake/activation and PAPS-hydrolysis module is represented. It does not cover full sulfur reduction/incorporation. Source model composition and localization are not recast as direct measured physiological mechanisms.

### Native and generated agreement

representation: supported. Targets: Reactome:R-MTU-936635.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Reactome, UniProt, Rhea and ChEBI selected source objects; private-source-bindings.json; source-reading-progress.json; new-glucan-authority-proof.json | supports | The exact historical Reactome and CysNC collection bytes were recovered. All nine references bind selected files, with original JATS, metadata abstracts and derived Wiley renderings distinguished. Fresh CysA and CysQ comments do not justify transferring uninspected sequence or localization assertions. |
| chemistry | Reactome:R-MTU-936635; draft-formal-chemistry-check.json; rhea-selected-scientific-reading.json; private-checks.json | supports | All five discrete reactions balance with 28 explicit material-role coefficients, including the newly restored transporter proton. Ten complex-member copy counts follow exact BioPAX stoichiometry objects; formal ATP normalization is not a measured transport-coupling ratio. |
| primary | PMID:11929522,15184554,15615729,18454554; source-reading-progress.json; quote-text-check.json; selected-source-files.json | supports | BCG Pasteur sulfate-uptake mutants and H37Rv cysA complementation support the uptake branch. Polar effects qualify the subI phenotype. CysQ PAPS hydrolysis is qualitative and data-not-shown; PAP kinetics, metal dependence and heterologous complementation have separate scopes. The CysDNC 1:1 GTP result is supported by the inspected primary abstract, with original methods unavailable. |
| projection | data/pathways/mycobacterium-sulfate-assimilation.yaml; pages/records/Reactome_R-MTU-936635.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 73 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/mtu-sulfate-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Original publications, metadata abstracts, derived web renderings and database annotations are explicitly distinguished.
- CBORG quota exceeded; bounded shared-library retrieval timeouts do not establish remote absence.
- CysQ PAPS activity is qualitative; PAP kinetics and membrane/assembly annotations have distinct evidence scopes.
- SubI binding and transporter copy/coupling counts are source models; BCG uptake genetics are not isolated H37Rv binding assays.
- CysDNC original primary methods remain unavailable; 1:1 GTP coupling is supported by the inspected abstract.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Make 45 material coefficients and 13 complex copy counts explicit; add the sulfate-import proton, normalize trehalose phosphate, separate the shortened glucan and add two pathway handoffs; bind inspected evidence with construct, source and assay limitations.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T210219Z-mtu-sulfate-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of Sulfate assimilation
started_at: '2026-12-14T20:17:15Z'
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
verdict: pass_with_limitations
scientific_review: true
summary: The 73-edge sulfate module has explicit balanced chemistry and source-scoped
  transporter, complex and CysQ evidence.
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
  - path: data/pathways/mycobacterium-sulfate-assimilation.yaml
    sha256: 9de1736627f8a27b75928661f309177e5fa6978e25ba9e238e4a8527c496bc10
    role: target
  - path: research/causal_graphs/2026-12-10/hundred-and-twenty-third-batch-authority-additions.json
    sha256: 552787648d3d828dd1c1884a60c957793208a552c10e20e124f7ab772ca6c95e
    role: context
  - path: research/causal_graphs/2026-12-10/mtu-sulfate-sources.json
    sha256: 651d4306f5d7cba099888de42682c7c5dfa011bd2a4b74b4f579155b979e4078
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 3eef4b6b8ed55f6ed6f021abb4328084d1cc45a408f9d9f9badb2314151668ff
    role: context
targets:
- target_id: Reactome:R-MTU-936635
  path: data/pathways/mycobacterium-sulfate-assimilation.yaml
  label: Sulfate assimilation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mycobacterium-sulfate-assimilation.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - Reactome:R-MTU-936635
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - Reactome:R-MTU-936635
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - Reactome:R-MTU-936635
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - Reactome:R-MTU-936635
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - Reactome:R-MTU-936635
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - Reactome:R-MTU-936635
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8341 passed, 3 skipped, 22 warnings in 2401.53s (0:40:01) ===========
  target_ids:
  - Reactome:R-MTU-936635
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - Reactome:R-MTU-936635
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - Reactome:R-MTU-936635
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: No source mappings changed; all parsed export rows preserved.
  target_ids:
  - Reactome:R-MTU-936635
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch123/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch123/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 73 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - Reactome:R-MTU-936635
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - Reactome:R-MTU-936635
evidence:
- evidence_id: native
  kind: database
  reference: Reactome, UniProt, Rhea and ChEBI selected source objects
  locator: private-source-bindings.json; source-reading-progress.json; new-glucan-authority-proof.json
  summary: The exact historical Reactome and CysNC collection bytes were recovered.
    All nine references bind selected files, with original JATS, metadata abstracts
    and derived Wiley renderings distinguished. Fresh CysA and CysQ comments do not
    justify transferring uninspected sequence or localization assertions.
  accessed_at: '2026-12-14T21:02:19Z'
  support: supports
- evidence_id: chemistry
  kind: record_content
  reference: Reactome:R-MTU-936635
  locator: draft-formal-chemistry-check.json; rhea-selected-scientific-reading.json;
    private-checks.json
  summary: All five discrete reactions balance with 28 explicit material-role coefficients,
    including the newly restored transporter proton. Ten complex-member copy counts
    follow exact BioPAX stoichiometry objects; formal ATP normalization is not a measured
    transport-coupling ratio.
  accessed_at: '2026-12-14T21:02:19Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:11929522,15184554,15615729,18454554
  locator: source-reading-progress.json; quote-text-check.json; selected-source-files.json
  summary: BCG Pasteur sulfate-uptake mutants and H37Rv cysA complementation support
    the uptake branch. Polar effects qualify the subI phenotype. CysQ PAPS hydrolysis
    is qualitative and data-not-shown; PAP kinetics, metal dependence and heterologous
    complementation have separate scopes. The CysDNC 1:1 GTP result is supported by
    the inspected primary abstract, with original methods unavailable.
  accessed_at: '2026-12-14T21:02:19Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/mycobacterium-sulfate-assimilation.yaml; pages/records/Reactome_R-MTU-936635.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T21:02:19Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 73 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/mtu-sulfate-sources.json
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
  summary: All five discrete reactions balance with 28 explicit material-role coefficients,
    including the newly restored transporter proton. Ten complex-member copy counts
    follow exact BioPAX stoichiometry objects; formal ATP normalization is not a measured
    transport-coupling ratio.
  evidence_ids:
  - chemistry
  - native
  target_ids:
  - Reactome:R-MTU-936635
- assessment_id: identity
  area: identity
  topic: Source identity and experimental scope
  outcome: supported
  summary: The exact historical Reactome and CysNC collection bytes were recovered.
    All nine references bind selected files, with original JATS, metadata abstracts
    and derived Wiley renderings distinguished. Fresh CysA and CysQ comments do not
    justify transferring uninspected sequence or localization assertions.
  evidence_ids:
  - native
  - primary
  target_ids:
  - Reactome:R-MTU-936635
- assessment_id: coverage
  area: completeness
  topic: Source-defined boundary and remaining evidence
  outcome: supported
  summary: The source-defined uptake/activation and PAPS-hydrolysis module is represented.
    It does not cover full sulfur reduction/incorporation. Source model composition
    and localization are not recast as direct measured physiological mechanisms.
  evidence_ids:
  - native
  - chemistry
  - primary
  target_ids:
  - Reactome:R-MTU-936635
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - Reactome:R-MTU-936635
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Original publications, metadata abstracts, derived web renderings and database annotations
  are explicitly distinguished.
- CBORG quota exceeded; bounded shared-library retrieval timeouts do not establish
  remote absence.
- CysQ PAPS activity is qualitative; PAP kinetics and membrane/assembly annotations
  have distinct evidence scopes.
- SubI binding and transporter copy/coupling counts are source models; BCG uptake
  genetics are not isolated H37Rv binding assays.
- CysDNC original primary methods remain unavailable; 1:1 GTP coupling is supported
  by the inspected abstract.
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
