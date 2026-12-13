# Thioredoxin redox-cycle evidence and unresolved cyanide annotation

- Review: 20261213T202619Z-thioredoxin-ecoli-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-13T19:40:48Z
- Finished UTC: 2026-12-13T20:26:19Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 46-edge graph retains the two-event redox cycle with 14 independently checked material roles. Seven edges gain primary-abstract support, 44 unsupported assay-strain fields are removed, and six regulation-reference titles, a regeneration cross-reference and the 1CL0 citation are corrected. The EcoCyc HCN-inhibition assertion conflicts with BRENDA KCN activation from the same historical paper and remains unresolved.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 6bee2af582cd6802190b2cedf2f973328d2f9063.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:THIOREDOX-PWY | data/pathways/thioredoxin-pathway.yaml | maintained | thioredoxin pathway |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:THIOREDOX-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:THIOREDOX-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:THIOREDOX-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:THIOREDOX-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:THIOREDOX-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:THIOREDOX-PWY | ========== 8291 passed, 3 skipped, 12 warnings in 2313.59s (0:38:33) =========== |
| just lint | passed | True | MetaCyc:THIOREDOX-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:THIOREDOX-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:THIOREDOX-PWY | Original target mappings and all other parsed export rows remain unchanged. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch99/kgx | passed | True | MetaCyc:THIOREDOX-PWY | All 46 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:THIOREDOX-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Formal redox chemistry and evidence placement

graph: supported. Targets: MetaCyc:THIOREDOX-PWY.

The two-event cycle and all material directions are supported at the stated generic scope. Primary support is attached to seven existing edges and no new causal effect is inferred from association.

### Proteins, constructs and localization

identity: supported. Targets: MetaCyc:THIOREDOX-PWY.

Exact sequence checks and qualified primary observations preserve mutant/chemical state and compartment boundaries. Source-entry organism labels are not retained as experimental assay strains.

### Unresolved cyanide effect

evidence: supported. Targets: MetaCyc:THIOREDOX-PWY.

The conflict is reproducible between inspected source originals. Retaining the EcoCyc annotation with an explicit limitation is not a completed determination of cyanide action.

### Native and generated agreement

representation: supported. Targets: MetaCyc:THIOREDOX-PWY.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### cyanide-effect: Cyanide-effect annotations disagree

major / open / confirmed; issue key: thioredoxin-20261212-cyanide-effect.

The inspected EcoCyc HCN inhibition and BRENDA KCN activation annotations both cite PMID14245401. The primary experiment and exact conditions are needed to establish which effect applies. Edge e042 is preserved only as an explicitly limited EcoCyc assertion.

## Recommended Actions And Acceptance Checks

### resolve-cyanide-effect

Recover and inspect the 1964 primary experiment, distinguish cyanide solution species and assay conditions, and correct or remove the asserted effect only as justified by that evidence.

- Inspect original methods and results, not only a database summary.
- Persist supported correction through native history and save a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:THIOREDOX-PWY; RHEA:20347; PathBank:SMP0002094; eight retained UniProt entries; source-reading-progress.json; thioredoxin-role-verification.json; thioredoxin-pathbank-reading-compact.txt | supports | All 14 material roles match the exact native/Rhea direction and coefficients. Rhea reactive cysteine/cystine fragments and NADP(H)/hydron balance in elements and charge; the generic client does not permit a full atom-resolved cycle. Redox-state, protein, cofactor and compartment annotations retain their scope. |
| primary | https://pubmed.ncbi.nlm.nih.gov/8664260/; https://pubmed.ncbi.nlm.nih.gov/9175752/; https://pubmed.ncbi.nlm.nih.gov/3294802/; https://pubmed.ncbi.nlm.nih.gov/9202470/; https://pubmed.ncbi.nlm.nih.gov/9188456/; Exact primary core abstracts; abstract-reading-map.json; source-reading-progress.json | supports | The inspected abstracts support TrxB catalysis/FAD, cAMP-CRP repression, membrane-adjacent TrxA, homologous mycoplasma NADPH activity and cytoplasmic disulfide reduction. Exact M129 strain and generic client identities are not established by these abstracts. |
| context | https://pubmed.ncbi.nlm.nih.gov/12952960/; https://pubmed.ncbi.nlm.nih.gov/31421411/; https://pubmed.ncbi.nlm.nih.gov/38152379/; https://pubmed.ncbi.nlm.nih.gov/39613764/; https://doi.org/10.3390/proteomes14010001; Primary methods and results; source-reading-progress.json; arsR supplement S1 row494/S2 row175/S4 row17; PMID23224554 Figure1C | supports | Selected full primary bodies, zinc-study PDF figures, mutagenesis Figure1C and TrxB supplement rows were inspected. Oxidant, engineered chaperone, proteomics and screening contexts do not add direct redox-cycle causal claims. |
| structure | https://www.rcsb.org/structure/1F6M; https://www.rcsb.org/structure/1CL0; thioredoxin-structure-verification.json; thioredoxin-structure-reading-compact.txt | supports | All three complete polymer sequences were compared against exact UniProt sequences. Mature-chain offsets, C135S/C35S trapped mutants, mixed disulfide, nucleotide analog and dithionite-reduced crystal remain distinct. 1CL0 primary citation is PMID10595539. |
| conflict | EcoCyc:REG0-10687; https://www.brenda-enzymes.org/literature.php?e=1.8.1.9&amp;r=394931; Exact original regulation XML; brenda-conflict-reading.txt; gap-primary-acquisition.json | supports | EcoCyc annotates HCN inhibition; the retained BRENDA literature summary lists KCN activation. Both cite Moore et al.1964, PMID14245401. The original body was not recovered and the summaries do not resolve concentration, solution speciation or preparation. |
| projection | data/pathways/thioredoxin-pathway.yaml; pages/records/MetaCyc_THIOREDOX-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 46 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/thioredoxin-ecoli-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The historical cyanide-effect disagreement remains unresolved and prevents a fully supported graph verdict.
- Generic client identities do not resolve every physiological substrate or a full atom-balanced cycle.
- Exact M129 assay strain and several historical primary methods remain unavailable.
- Only declared text, figure and supplement reading scopes are claimed; full-text metadata is not evidence that every linked supplement was inspected.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Verify 20 formal material roles and preserve all 61 edge triples. Add primary support, remove 50 unsupported assay-strain assignments, correct regulation-reference and reaction metadata, and retain the unresolved cyanide-effect conflict.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T202619Z-thioredoxin-ecoli-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Thioredoxin redox-cycle evidence and unresolved cyanide annotation
started_at: '2026-12-13T19:40:48Z'
finished_at: '2026-12-13T20:26:19Z'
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
summary: The 46-edge graph retains the two-event redox cycle with 14 independently
  checked material roles. Seven edges gain primary-abstract support, 44 unsupported
  assay-strain fields are removed, and six regulation-reference titles, a regeneration
  cross-reference and the 1CL0 citation are corrected. The EcoCyc HCN-inhibition assertion
  conflicts with BRENDA KCN activation from the same historical paper and remains
  unresolved.
source:
  git_revision: 6bee2af582cd6802190b2cedf2f973328d2f9063
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 496a7f9ef88e99a8a5eac8f1604faaae9849b75210e8b45974537d26ff16a694
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: aeb1b1afa69d64ffcbcf10f0ac953d09f1f9501261ccd5ad7cc464d7af5c71a5
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 10ad69a05cb4345e38845aca1f22b771b3eb5405a2df76b3cb55a1acb9269889
    role: context
  - path: data/pathways/thioredoxin-pathway.yaml
    sha256: 3c79c9b678ade6f40a17717fa90e0c97bb4964705197b95a7cfbc382f789f7d9
    role: target
  - path: research/causal_graphs/2026-12-10/ninety-ninth-batch-authority-additions.json
    sha256: 2d34daa3fb868158662d98e3311a14289a0ad53be7762d4f9f3ea4781a9a817d
    role: context
  - path: research/causal_graphs/2026-12-10/thioredoxin-ecoli-sources.json
    sha256: f92bf4c14fbec1db1cc5632bb64d15d9f67595fa4002878012f0147d01d4f8e0
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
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
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:THIOREDOX-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:THIOREDOX-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:THIOREDOX-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:THIOREDOX-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:THIOREDOX-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:THIOREDOX-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8291 passed, 3 skipped, 12 warnings in 2313.59s (0:38:33) ===========
  target_ids:
  - MetaCyc:THIOREDOX-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:THIOREDOX-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:THIOREDOX-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Original target mappings and all other parsed export rows remain unchanged.
  target_ids:
  - MetaCyc:THIOREDOX-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch99/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch99/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 46 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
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
  locator: source-reading-progress.json; thioredoxin-role-verification.json; thioredoxin-pathbank-reading-compact.txt
  summary: All 14 material roles match the exact native/Rhea direction and coefficients.
    Rhea reactive cysteine/cystine fragments and NADP(H)/hydron balance in elements
    and charge; the generic client does not permit a full atom-resolved cycle. Redox-state,
    protein, cofactor and compartment annotations retain their scope.
  accessed_at: '2026-12-13T20:26:19Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/8664260/; https://pubmed.ncbi.nlm.nih.gov/9175752/;
    https://pubmed.ncbi.nlm.nih.gov/3294802/; https://pubmed.ncbi.nlm.nih.gov/9202470/;
    https://pubmed.ncbi.nlm.nih.gov/9188456/
  locator: Exact primary core abstracts; abstract-reading-map.json; source-reading-progress.json
  summary: The inspected abstracts support TrxB catalysis/FAD, cAMP-CRP repression,
    membrane-adjacent TrxA, homologous mycoplasma NADPH activity and cytoplasmic disulfide
    reduction. Exact M129 strain and generic client identities are not established
    by these abstracts.
  accessed_at: '2026-12-13T20:26:19Z'
  support: supports
- evidence_id: context
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/12952960/; https://pubmed.ncbi.nlm.nih.gov/31421411/;
    https://pubmed.ncbi.nlm.nih.gov/38152379/; https://pubmed.ncbi.nlm.nih.gov/39613764/;
    https://doi.org/10.3390/proteomes14010001
  locator: Primary methods and results; source-reading-progress.json; arsR supplement
    S1 row494/S2 row175/S4 row17; PMID23224554 Figure1C
  summary: Selected full primary bodies, zinc-study PDF figures, mutagenesis Figure1C
    and TrxB supplement rows were inspected. Oxidant, engineered chaperone, proteomics
    and screening contexts do not add direct redox-cycle causal claims.
  accessed_at: '2026-12-13T20:26:19Z'
  support: supports
- evidence_id: structure
  kind: database
  reference: https://www.rcsb.org/structure/1F6M; https://www.rcsb.org/structure/1CL0
  locator: thioredoxin-structure-verification.json; thioredoxin-structure-reading-compact.txt
  summary: All three complete polymer sequences were compared against exact UniProt
    sequences. Mature-chain offsets, C135S/C35S trapped mutants, mixed disulfide,
    nucleotide analog and dithionite-reduced crystal remain distinct. 1CL0 primary
    citation is PMID10595539.
  accessed_at: '2026-12-13T20:26:19Z'
  support: supports
- evidence_id: conflict
  kind: database
  reference: EcoCyc:REG0-10687; https://www.brenda-enzymes.org/literature.php?e=1.8.1.9&r=394931
  locator: Exact original regulation XML; brenda-conflict-reading.txt; gap-primary-acquisition.json
  summary: EcoCyc annotates HCN inhibition; the retained BRENDA literature summary
    lists KCN activation. Both cite Moore et al.1964, PMID14245401. The original body
    was not recovered and the summaries do not resolve concentration, solution speciation
    or preparation.
  accessed_at: '2026-12-13T20:26:19Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/thioredoxin-pathway.yaml; pages/records/MetaCyc_THIOREDOX-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-13T20:26:19Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 46 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/thioredoxin-ecoli-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-13T20:26:19Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: cycle
  area: graph
  topic: Formal redox chemistry and evidence placement
  outcome: supported
  summary: The two-event cycle and all material directions are supported at the stated
    generic scope. Primary support is attached to seven existing edges and no new
    causal effect is inferred from association.
  evidence_ids:
  - native
  - primary
  target_ids:
  - MetaCyc:THIOREDOX-PWY
- assessment_id: scope
  area: identity
  topic: Proteins, constructs and localization
  outcome: supported
  summary: Exact sequence checks and qualified primary observations preserve mutant/chemical
    state and compartment boundaries. Source-entry organism labels are not retained
    as experimental assay strains.
  evidence_ids:
  - structure
  - primary
  - context
  target_ids:
  - MetaCyc:THIOREDOX-PWY
- assessment_id: conflict
  area: evidence
  topic: Unresolved cyanide effect
  outcome: supported
  summary: The conflict is reproducible between inspected source originals. Retaining
    the EcoCyc annotation with an explicit limitation is not a completed determination
    of cyanide action.
  evidence_ids:
  - conflict
  target_ids:
  - MetaCyc:THIOREDOX-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:THIOREDOX-PWY
  evidence_ids:
  - projection
findings:
- finding_id: cyanide-effect
  issue_key: thioredoxin-20261212-cyanide-effect
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Cyanide-effect annotations disagree
  description: The inspected EcoCyc HCN inhibition and BRENDA KCN activation annotations
    both cite PMID14245401. The primary experiment and exact conditions are needed
    to establish which effect applies. Edge e042 is preserved only as an explicitly
    limited EcoCyc assertion.
  target_ids:
  - MetaCyc:THIOREDOX-PWY
  field_paths:
  - mechanistic_edges[e042]
  - references
  evidence_ids:
  - conflict
  normalization_reason: A verified conflict in the causal-effect direction remains
    unresolved.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thioredoxin-pathway.yaml
    role: maintained pathway record
actions:
- action_id: resolve-cyanide-effect
  description: Recover and inspect the 1964 primary experiment, distinguish cyanide
    solution species and assay conditions, and correct or remove the asserted effect
    only as justified by that evidence.
  finding_ids:
  - cyanide-effect
  target_ids:
  - MetaCyc:THIOREDOX-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/thioredoxin-pathway.yaml
    role: maintained pathway record
  acceptance_checks:
  - Inspect original methods and results, not only a database summary.
  - Persist supported correction through native history and save a successor scientific
    review.
limitations:
- Agent self-review, not independent or human approval.
- The historical cyanide-effect disagreement remains unresolved and prevents a fully
  supported graph verdict.
- Generic client identities do not resolve every physiological substrate or a full
  atom-balanced cycle.
- Exact M129 assay strain and several historical primary methods remain unavailable.
- Only declared text, figure and supplement reading scopes are claimed; full-text
  metadata is not evidence that every linked supplement was inspected.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Verify 20 formal material
  roles and preserve all 61 edge triples. Add primary support, remove 50 unsupported
  assay-strain assignments, correct regulation-reference and reaction metadata, and
  retain the unresolved cyanide-effect conflict.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
native_verdict: evidence_limited
```
