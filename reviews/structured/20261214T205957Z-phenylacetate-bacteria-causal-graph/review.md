# Scientific self-review of phenylacetate degradation I (aerobic)

- Review: 20261214T205957Z-phenylacetate-bacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T20:17:10Z
- Finished UTC: 2026-12-14T20:59:57Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 88-edge phenylacetate graph now has explicit material coefficients, eight source-ordered handoffs, six-copy PaaZ assembly evidence and a stronger experimental PaaG assignment, with retained mechanistic limits.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 107d293c779152d0c68c45a911bd7f99ee53f38e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY0-321 | data/pathways/phenylacetate-degradation-i-aerobic.yaml | maintained | phenylacetate degradation I (aerobic) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY0-321 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY0-321 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY0-321 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY0-321 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY0-321 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY0-321 | ========== 8341 passed, 3 skipped, 22 warnings in 2401.53s (0:40:01) =========== |
| just lint | passed | True | MetaCyc:PWY0-321 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY0-321 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY0-321 | No source mappings changed; all parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch122/kgx | passed | True | MetaCyc:PWY0-321 | All 88 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY0-321 | No whitespace errors. |

## Scientific And Domain Assessments

### Complete source-scoped chemistry and material dependencies

graph: supported. Targets: MetaCyc:PWY0-321.

Eleven native reactions have 48 exact material-role coefficients and eight source-ordered intermediate handoffs. Lower PaaG catalysis is supported by the 2019 coupled assay; the cis C6 assignment and upper tautomer remain inferred.

### Reference identity and experimental preparation

identity: supported. Targets: MetaCyc:PWY0-321.

All 50 historical source objects were recovered with matching hashes. The new PaaG source is an explicitly labeled third-party accepted-manuscript transcription. PaaZ six-copy membership is tied to the inspected 6JQL author assembly, with construct sequence mapping.

### Source-defined pathway boundary and experimental limits

completeness: supported. Targets: MetaCyc:PWY0-321.

The source-defined aerobic bacterial phenylacetate pathway and 11 nested mechanisms are represented, including regulatory and detoxification branches. Construct-specific complexes, proposed intermediates and coupled assays are not generalized into direct physiological mechanisms.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY0-321.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc, UniProt, Rhea and ChEBI source-scoped identities; private-source-bindings.json; selected-source-files.json; source-reading-progress.json | supports | All 50 historical source objects were recovered with matching hashes. The new PaaG source is an explicitly labeled third-party accepted-manuscript transcription. PaaZ six-copy membership is tied to the inspected 6JQL author assembly, with construct sequence mapping. |
| chemistry | MetaCyc:PWY0-321; native-chemistry-check.json; formal-chemistry-check.json; private-checks.json | supports | Eleven native reactions have 48 exact material-role coefficients and eight source-ordered intermediate handoffs. Lower PaaG catalysis is supported by the 2019 coupled assay; the cis C6 assignment and upper tautomer remain inferred. |
| primary | PMID:20660314,21296885,22398448,21247899,22961985,10629172,16464851,31689071; DOI:10.1038/s41467-019-11931-1 and retained regulatory studies; primary-reading-map.json; source-reading-progress.json; quote-text-check.json; publisher-capture-bindings.json | supports | The pathway combines source-scoped phenylacetate-CoA ligation, ring epoxidation, isomerization, PaaZ ring opening/oxidation and lower beta-oxidation reactions. PaaI/PaaY detoxification and PaaX/SlyA/SrsR regulation retain native strain, tag, assay and indirect-effect limits. PaaABCE stoichiometry remains unresolved; the NAD-positive PaaZ artifact is not adopted. |
| projection | data/pathways/phenylacetate-degradation-i-aerobic.yaml; pages/records/MetaCyc_PWY0-321.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 88 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/phenylacetate-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Source snapshots, annotations, inferred intermediates and direct experimental results are kept distinct.
- CBORG quota failure and configured shared-library retrieval timeouts are recorded in earlier receipts; they do not establish source absence.
- The 2019 PaaG paper is a captured third-party transcription of an accepted manuscript. Original PDF and version of record were not retrieved; numerical kinetic tables are not adopted.
- Cis geometry of the PaaJ C6 product remains inferred; PaaG catalytic assignment is supported by the 2019 coupled experiment.
- PaaZ semialdehyde and PaaG tautomer are proposed intermediates. Tags, homologs and assay hosts remain scoped per mechanism.
- PaaABCE exact subunit stoichiometry is unresolved; the PaaZ six-copy assertion is specific to the inspected assembly.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Make 87 source-supported material coefficients explicit, add eight phenylacetate handoffs, scope six-copy PaaZ assembly and strengthen the PaaG assignment while retaining inferred intermediates; refresh exact source bindings and two UniProt locators.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T205957Z-phenylacetate-bacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of phenylacetate degradation I (aerobic)
started_at: '2026-12-14T20:17:10Z'
finished_at: '2026-12-14T20:59:57Z'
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
summary: The 88-edge phenylacetate graph now has explicit material coefficients, eight
  source-ordered handoffs, six-copy PaaZ assembly evidence and a stronger experimental
  PaaG assignment, with retained mechanistic limits.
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
  - path: data/pathways/phenylacetate-degradation-i-aerobic.yaml
    sha256: 9ab0171d3b48c27f1591bc783c2b7278579682478d0b30e76dd7fb2883d5e6de
    role: target
  - path: research/causal_graphs/2026-12-10/hundred-and-twenty-second-batch-authority-additions.json
    sha256: 1b0a510c914a804bf910a421d61bee3101d953ca768774b8c909543b7f436638
    role: context
  - path: research/causal_graphs/2026-12-10/phenylacetate-bacteria-sources.json
    sha256: 087be6b015409d58ba4277b3f1857ed62a37cda1032d2fe10e15780d9848113e
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 3eef4b6b8ed55f6ed6f021abb4328084d1cc45a408f9d9f9badb2314151668ff
    role: context
targets:
- target_id: MetaCyc:PWY0-321
  path: data/pathways/phenylacetate-degradation-i-aerobic.yaml
  label: phenylacetate degradation I (aerobic)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/phenylacetate-degradation-i-aerobic.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY0-321
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-321
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-321
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-321
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-321
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-321
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8341 passed, 3 skipped, 22 warnings in 2401.53s (0:40:01) ===========
  target_ids:
  - MetaCyc:PWY0-321
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY0-321
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY0-321
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: No source mappings changed; all parsed export rows preserved.
  target_ids:
  - MetaCyc:PWY0-321
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch122/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch122/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 88 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY0-321
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY0-321
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc, UniProt, Rhea and ChEBI source-scoped identities
  locator: private-source-bindings.json; selected-source-files.json; source-reading-progress.json
  summary: All 50 historical source objects were recovered with matching hashes. The
    new PaaG source is an explicitly labeled third-party accepted-manuscript transcription.
    PaaZ six-copy membership is tied to the inspected 6JQL author assembly, with construct
    sequence mapping.
  accessed_at: '2026-12-14T20:59:57Z'
  support: supports
- evidence_id: chemistry
  kind: record_content
  reference: MetaCyc:PWY0-321
  locator: native-chemistry-check.json; formal-chemistry-check.json; private-checks.json
  summary: Eleven native reactions have 48 exact material-role coefficients and eight
    source-ordered intermediate handoffs. Lower PaaG catalysis is supported by the
    2019 coupled assay; the cis C6 assignment and upper tautomer remain inferred.
  accessed_at: '2026-12-14T20:59:57Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:20660314,21296885,22398448,21247899,22961985,10629172,16464851,31689071;
    DOI:10.1038/s41467-019-11931-1 and retained regulatory studies
  locator: primary-reading-map.json; source-reading-progress.json; quote-text-check.json;
    publisher-capture-bindings.json
  summary: The pathway combines source-scoped phenylacetate-CoA ligation, ring epoxidation,
    isomerization, PaaZ ring opening/oxidation and lower beta-oxidation reactions.
    PaaI/PaaY detoxification and PaaX/SlyA/SrsR regulation retain native strain, tag,
    assay and indirect-effect limits. PaaABCE stoichiometry remains unresolved; the
    NAD-positive PaaZ artifact is not adopted.
  accessed_at: '2026-12-14T20:59:57Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/phenylacetate-degradation-i-aerobic.yaml; pages/records/MetaCyc_PWY0-321.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T20:59:57Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 88 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/phenylacetate-bacteria-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-14T20:59:57Z'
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
  summary: Eleven native reactions have 48 exact material-role coefficients and eight
    source-ordered intermediate handoffs. Lower PaaG catalysis is supported by the
    2019 coupled assay; the cis C6 assignment and upper tautomer remain inferred.
  evidence_ids:
  - chemistry
  - primary
  target_ids:
  - MetaCyc:PWY0-321
- assessment_id: identity
  area: identity
  topic: Reference identity and experimental preparation
  outcome: supported
  summary: All 50 historical source objects were recovered with matching hashes. The
    new PaaG source is an explicitly labeled third-party accepted-manuscript transcription.
    PaaZ six-copy membership is tied to the inspected 6JQL author assembly, with construct
    sequence mapping.
  evidence_ids:
  - native
  - primary
  target_ids:
  - MetaCyc:PWY0-321
- assessment_id: coverage
  area: completeness
  topic: Source-defined pathway boundary and experimental limits
  outcome: supported
  summary: The source-defined aerobic bacterial phenylacetate pathway and 11 nested
    mechanisms are represented, including regulatory and detoxification branches.
    Construct-specific complexes, proposed intermediates and coupled assays are not
    generalized into direct physiological mechanisms.
  evidence_ids:
  - native
  - chemistry
  - primary
  target_ids:
  - MetaCyc:PWY0-321
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY0-321
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- Source snapshots, annotations, inferred intermediates and direct experimental results
  are kept distinct.
- CBORG quota failure and configured shared-library retrieval timeouts are recorded
  in earlier receipts; they do not establish source absence.
- The 2019 PaaG paper is a captured third-party transcription of an accepted manuscript.
  Original PDF and version of record were not retrieved; numerical kinetic tables
  are not adopted.
- Cis geometry of the PaaJ C6 product remains inferred; PaaG catalytic assignment
  is supported by the 2019 coupled experiment.
- PaaZ semialdehyde and PaaG tautomer are proposed intermediates. Tags, homologs and
  assay hosts remain scoped per mechanism.
- PaaABCE exact subunit stoichiometry is unresolved; the PaaZ six-copy assertion is
  specific to the inspected assembly.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Make 87 source-supported material
  coefficients explicit, add eight phenylacetate handoffs, scope six-copy PaaZ assembly
  and strengthen the PaaG assignment while retaining inferred intermediates; refresh
  exact source bindings and two UniProt locators.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
