# Scientific self-review of 3-phenylpropanoate and 3-(3-hydroxyphenyl)propanoate degradation

- Review: 20261214T205957Z-phenylpropanoate-bacteria-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T20:17:12Z
- Finished UTC: 2026-12-14T20:59:57Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 79-edge phenylpropanoate graph now has explicit material coefficients, refreshed exact source bindings and corrected UniProt locators; source-specific Hca and Mhp stereochemical and assembly limits are retained.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 107d293c779152d0c68c45a911bd7f99ee53f38e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY0-1277 | data/pathways/phenylpropanoate-and-hydroxyphenylpropanoate-degradation.yaml | maintained | 3-phenylpropanoate and 3-(3-hydroxyphenyl)propanoate degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY0-1277 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY0-1277 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY0-1277 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY0-1277 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY0-1277 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY0-1277 | ========== 8341 passed, 3 skipped, 22 warnings in 2401.53s (0:40:01) =========== |
| just lint | passed | True | MetaCyc:PWY0-1277 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY0-1277 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY0-1277 | No source mappings changed; all parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch122/kgx | passed | True | MetaCyc:PWY0-1277 | All 79 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY0-1277 | No whitespace errors. |

## Scientific And Domain Assessments

### Complete source-scoped chemistry and material dependencies

graph: supported. Targets: MetaCyc:PWY0-1277.

Eight complete Rhea activities have 39 exact material-role coefficients and seven material handoffs. Independent ChEBI formula/charge checks preserve relative versus absolute stereochemistry and reject the conflicting native CPD-157 cross-reference.

### Reference identity and experimental preparation

identity: supported. Targets: MetaCyc:PWY0-1277.

Twenty-four native XML objects were recovered byte-identically; one refreshed complex response and 11 fresh UniProt entries have exact bindings. Four original publication objects were replaced explicitly by inspected publisher-text JSON captures. Two shifted GO pointers now select by identifier.

### Source-defined pathway boundary and experimental limits

completeness: supported. Targets: MetaCyc:PWY0-1277.

The K-12 branched phenylpropionate/hydroxyphenylpropionate route through succinate, pyruvate and acetyl-CoA is represented with strain and source boundaries. Heterologous complementation does not imply native growth in each host; inferred upstream intermediates and assembly constraints remain explicit.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY0-1277.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc, UniProt, Rhea and ChEBI source-scoped identities; private-source-bindings.json; selected-source-files.json; source-reading-progress.json | supports | Twenty-four native XML objects were recovered byte-identically; one refreshed complex response and 11 fresh UniProt entries have exact bindings. Four original publication objects were replaced explicitly by inspected publisher-text JSON captures. Two shifted GO pointers now select by identifier. |
| chemistry | MetaCyc:PWY0-1277; native-chemistry-check.json; formal-chemistry-check.json; private-checks.json | supports | Eight complete Rhea activities have 39 exact material-role coefficients and seven material handoffs. Independent ChEBI formula/charge checks preserve relative versus absolute stereochemistry and reject the conflicting native CPD-157 cross-reference. |
| primary | PMID:9758851,9603882,9098055,6345502,31811039 and selected annotated enzyme studies; primary-reading-map.json; source-reading-progress.json; quote-text-check.json; publisher-capture-bindings.json | supports | Hca whole-cell genetics supports the upstream branch while individual HcaB activity and subunit motifs remain qualified. MhpA W3110 genetics and recombinant enzyme experiments are distinguished; its apparent mass is not an exact assembly count. MhpE partial purification and presumptive 4S specificity remain distinct from older crude-extract stereochemistry; MhpD pentamers remain distinct from low-pH cages. |
| projection | data/pathways/phenylpropanoate-and-hydroxyphenylpropanoate-degradation.yaml; pages/records/MetaCyc_PWY0-1277.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 79 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/phenylpropanoate-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Source snapshots, annotations, inferred intermediates and direct experimental results are kept distinct.
- CBORG quota failure and configured shared-library retrieval timeouts are recorded in earlier receipts; they do not establish source absence.
- Four historical publication objects were replaced by inspected publisher text captured through web.run. Exact JSON artifacts are retained; these are derived renderings, not original PDF/HTML bytes. Original downloads failed, and figure images were not inspected.
- Hca subunit roles and HcaB individual catalysis remain qualified. MhpA apparent 669-kDa mass is not converted into a copy number.
- The 4S aldolase substrate is a curated assignment with a qualified historical stereochemical inference. Low-pH MhpD cages are distinct from the active pentamer.
- Rhea relative-cis intermediate CHEBI:60087 is not equated to the absolute stereoisomer CHEBI:60088. The native CPD-157 ChEBI cross-reference conflict remains explicit.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during verification. Make 87 source-supported material coefficients explicit, add eight phenylacetate handoffs, scope six-copy PaaZ assembly and strengthen the PaaG assignment while retaining inferred intermediates; refresh exact source bindings and two UniProt locators.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T205957Z-phenylpropanoate-bacteria-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of 3-phenylpropanoate and 3-(3-hydroxyphenyl)propanoate
  degradation
started_at: '2026-12-14T20:17:12Z'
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
summary: The 79-edge phenylpropanoate graph now has explicit material coefficients,
  refreshed exact source bindings and corrected UniProt locators; source-specific
  Hca and Mhp stereochemical and assembly limits are retained.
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
  - path: data/pathways/phenylpropanoate-and-hydroxyphenylpropanoate-degradation.yaml
    sha256: d9e3d27baca9898e9b9fe510c695937cc8e35fc31e7ffafdc9647490d4b90466
    role: target
  - path: research/causal_graphs/2026-12-10/hundred-and-twenty-second-batch-authority-additions.json
    sha256: 1b0a510c914a804bf910a421d61bee3101d953ca768774b8c909543b7f436638
    role: context
  - path: research/causal_graphs/2026-12-10/phenylpropanoate-bacteria-sources.json
    sha256: 4b4c836b286cba61a3bc37781e186022b02817b98928dfc3c8b6c43ad9bc87c2
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 3eef4b6b8ed55f6ed6f021abb4328084d1cc45a408f9d9f9badb2314151668ff
    role: context
targets:
- target_id: MetaCyc:PWY0-1277
  path: data/pathways/phenylpropanoate-and-hydroxyphenylpropanoate-degradation.yaml
  label: 3-phenylpropanoate and 3-(3-hydroxyphenyl)propanoate degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/phenylpropanoate-and-hydroxyphenylpropanoate-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY0-1277
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1277
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1277
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1277
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1277
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY0-1277
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8341 passed, 3 skipped, 22 warnings in 2401.53s (0:40:01) ===========
  target_ids:
  - MetaCyc:PWY0-1277
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY0-1277
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY0-1277
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: No source mappings changed; all parsed export rows preserved.
  target_ids:
  - MetaCyc:PWY0-1277
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch122/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch122/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 79 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY0-1277
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY0-1277
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc, UniProt, Rhea and ChEBI source-scoped identities
  locator: private-source-bindings.json; selected-source-files.json; source-reading-progress.json
  summary: Twenty-four native XML objects were recovered byte-identically; one refreshed
    complex response and 11 fresh UniProt entries have exact bindings. Four original
    publication objects were replaced explicitly by inspected publisher-text JSON
    captures. Two shifted GO pointers now select by identifier.
  accessed_at: '2026-12-14T20:59:57Z'
  support: supports
- evidence_id: chemistry
  kind: record_content
  reference: MetaCyc:PWY0-1277
  locator: native-chemistry-check.json; formal-chemistry-check.json; private-checks.json
  summary: Eight complete Rhea activities have 39 exact material-role coefficients
    and seven material handoffs. Independent ChEBI formula/charge checks preserve
    relative versus absolute stereochemistry and reject the conflicting native CPD-157
    cross-reference.
  accessed_at: '2026-12-14T20:59:57Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:9758851,9603882,9098055,6345502,31811039 and selected annotated
    enzyme studies
  locator: primary-reading-map.json; source-reading-progress.json; quote-text-check.json;
    publisher-capture-bindings.json
  summary: Hca whole-cell genetics supports the upstream branch while individual HcaB
    activity and subunit motifs remain qualified. MhpA W3110 genetics and recombinant
    enzyme experiments are distinguished; its apparent mass is not an exact assembly
    count. MhpE partial purification and presumptive 4S specificity remain distinct
    from older crude-extract stereochemistry; MhpD pentamers remain distinct from
    low-pH cages.
  accessed_at: '2026-12-14T20:59:57Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/phenylpropanoate-and-hydroxyphenylpropanoate-degradation.yaml;
    pages/records/MetaCyc_PWY0-1277.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T20:59:57Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 79 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/phenylpropanoate-bacteria-sources.json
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
  summary: Eight complete Rhea activities have 39 exact material-role coefficients
    and seven material handoffs. Independent ChEBI formula/charge checks preserve
    relative versus absolute stereochemistry and reject the conflicting native CPD-157
    cross-reference.
  evidence_ids:
  - chemistry
  - primary
  target_ids:
  - MetaCyc:PWY0-1277
- assessment_id: identity
  area: identity
  topic: Reference identity and experimental preparation
  outcome: supported
  summary: Twenty-four native XML objects were recovered byte-identically; one refreshed
    complex response and 11 fresh UniProt entries have exact bindings. Four original
    publication objects were replaced explicitly by inspected publisher-text JSON
    captures. Two shifted GO pointers now select by identifier.
  evidence_ids:
  - native
  - primary
  target_ids:
  - MetaCyc:PWY0-1277
- assessment_id: coverage
  area: completeness
  topic: Source-defined pathway boundary and experimental limits
  outcome: supported
  summary: The K-12 branched phenylpropionate/hydroxyphenylpropionate route through
    succinate, pyruvate and acetyl-CoA is represented with strain and source boundaries.
    Heterologous complementation does not imply native growth in each host; inferred
    upstream intermediates and assembly constraints remain explicit.
  evidence_ids:
  - native
  - chemistry
  - primary
  target_ids:
  - MetaCyc:PWY0-1277
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY0-1277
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
- Four historical publication objects were replaced by inspected publisher text captured
  through web.run. Exact JSON artifacts are retained; these are derived renderings,
  not original PDF/HTML bytes. Original downloads failed, and figure images were not
  inspected.
- Hca subunit roles and HcaB individual catalysis remain qualified. MhpA apparent
  669-kDa mass is not converted into a copy number.
- The 4S aldolase substrate is a curated assignment with a qualified historical stereochemical
  inference. Low-pH MhpD cages are distinct from the active pentamer.
- Rhea relative-cis intermediate CHEBI:60087 is not equated to the absolute stereoisomer
  CHEBI:60088. The native CPD-157 ChEBI cross-reference conflict remains explicit.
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
