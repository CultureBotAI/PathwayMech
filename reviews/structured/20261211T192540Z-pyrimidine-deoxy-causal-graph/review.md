# Scientific self-review of E. coli pyrimidine deoxyribonucleoside degradation

- Review: 20261211T192540Z-pyrimidine-deoxy-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-11T18:20:24Z
- Finished UTC: 2026-12-11T19:25:40Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

28 evidence-scoped edges preserve every original reaction and add three supported inhibition relations. Exact chemistry, primary assay conditions and source-identity limits are retained.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 69ab312e2c2e3a7540b92a760a5780adc25d6d03.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-7181 | data/pathways/pyrimidine-deoxyribonucleosides-degradation.yaml | maintained | pyrimidine deoxyribonucleosides degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY-7181 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-7181 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-7181 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-7181 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY-7181 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY-7181 | ========== 8251 passed, 3 skipped, 12 warnings in 3557.16s (0:59:17) =========== |
| just lint | passed | True | MetaCyc:PWY-7181 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY-7181 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY-7181 | Every source mapping and SSSOM export byte preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch44/kgx | passed | True | MetaCyc:PWY-7181 | All 28 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY-7181 | No whitespace errors. |

## Scientific And Domain Assessments

### Reference and experimental identity

identity: supported. Targets: MetaCyc:PWY-7181.

Native MG1655 Cdd/DeoA assignments are separate from Y-70-272 partially purified Cdd, KL16-derived dcd/deoA/cdd mutants and abstract-only crystal preparations. The 1992 cdd clone derives from Kohara lambda 365(7F1). Exact donor, expression strain and tag histories remain unresolved where absent from inspected sources.

### Balanced chemistry and exact handoffs

graph: supported. Targets: MetaCyc:PWY-7181.

Three reactions and 13 material roles independently balance against Rhea 142 and ChEBI 255. Cdd-to-DeoA deoxyuridine is the single chemical handoff. Thymidine phosphorolysis is a parallel branch; native ordering is not converted into a false thymidine-to-deoxyuridine causal chain.

### Preparation-specific catalysis, assembly and inhibition

evidence: supported. Targets: MetaCyc:PWY-7181.

The complete 1973 Cdd paper identifies deoxyuridine formation and substrate kinetics in a partial preparation; Table V supports deoxyuridine/thymidine inhibition with an explicit tracer-label conflict, and Table III supports inhibition by 10 mM free zinc. The 1992 abstract directly measures one tightly bound zinc per Cdd subunit. The 1994 scanned article and complete 2007 study support mutant salvage phenotypes, not wild-type flux. Structural abstracts support Cdd and DeoA dimers with analog/crystal context retained.

### Bidirectional source coverage

completeness: supported. Targets: MetaCyc:PWY-7181.

All 25 original edges, participants, reactions and protein mappings are preserved. Three inhibition edges are added. Two unsupported MG1655 assay-taxon annotations are removed. Cdd and DeoA each have native two-copy component assignments. Eight native MetaCyc frames were read. The corrected 1990 article DOI is separated from the indexed PDB DOI; the original metadata is retained.

### Unresolved physiological and source details

evidence: unknown. Targets: MetaCyc:PWY-7181.

The 1973 Table V names cytidine tracer whereas Method 3 names deoxycytidine; no unqualified substrate-specific inhibition constant is inferred. Contradictory prose is not propagated over explicit tables. The 1990/1992/1993 sources are abstract-only and exact constructs remain unresolved. Mutant phenotypes do not establish wild-type flux or universal inhibition.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-7181.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

No findings recorded within this review's declared scope.

## Recommended Actions And Acceptance Checks

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc PWY-7181 and seven associated frames; reviewed P0ABF6/P07650; Rhea 142 and ChEBI 255; PMID4202859,17827303,8157589,8289286,2199449,1567863; exact-title Crossref identity for article DOI10.1016/S0021-9258(18)77450-4; Exact source hashes, complete reading receipts and edge-level locators retained with the selected sources. Full texts, original figure/page pixels, indexed abstracts and reviewed-source annotations retain distinct scopes. | supports | Three reactions and 13 material roles independently balance against Rhea 142 and ChEBI 255. Cdd-to-DeoA deoxyuridine is the single chemical handoff. Thymidine phosphorolysis is a parallel branch; native ordering is not converted into a false thymidine-to-deoxyuridine causal chain. |
| identity | MetaCyc PWY-7181 and seven associated frames; reviewed P0ABF6/P07650; Rhea 142 and ChEBI 255; PMID4202859,17827303,8157589,8289286,2199449,1567863; exact-title Crossref identity for article DOI10.1016/S0021-9258(18)77450-4; Exact source hashes, complete reading receipts and edge-level locators retained with the selected sources. Full texts, original figure/page pixels, indexed abstracts and reviewed-source annotations retain distinct scopes. | supports | Native MG1655 Cdd/DeoA assignments are separate from Y-70-272 partially purified Cdd, KL16-derived dcd/deoA/cdd mutants and abstract-only crystal preparations. The 1992 cdd clone derives from Kohara lambda 365(7F1). Exact donor, expression strain and tag histories remain unresolved where absent from inspected sources. |
| primary | MetaCyc PWY-7181 and seven associated frames; reviewed P0ABF6/P07650; Rhea 142 and ChEBI 255; PMID4202859,17827303,8157589,8289286,2199449,1567863; exact-title Crossref identity for article DOI10.1016/S0021-9258(18)77450-4; Exact source hashes, complete reading receipts and edge-level locators retained with the selected sources. Full texts, original figure/page pixels, indexed abstracts and reviewed-source annotations retain distinct scopes. | supports | The complete 1973 Cdd paper identifies deoxyuridine formation and substrate kinetics in a partial preparation; Table V supports deoxyuridine/thymidine inhibition with an explicit tracer-label conflict, and Table III supports inhibition by 10 mM free zinc. The 1992 abstract directly measures one tightly bound zinc per Cdd subunit. The 1994 scanned article and complete 2007 study support mutant salvage phenotypes, not wild-type flux. Structural abstracts support Cdd and DeoA dimers with analog/crystal context retained. |
| boundaries | MetaCyc PWY-7181 and seven associated frames; reviewed P0ABF6/P07650; Rhea 142 and ChEBI 255; PMID4202859,17827303,8157589,8289286,2199449,1567863; exact-title Crossref identity for article DOI10.1016/S0021-9258(18)77450-4; Exact source hashes, complete reading receipts and edge-level locators retained with the selected sources. Full texts, original figure/page pixels, indexed abstracts and reviewed-source annotations retain distinct scopes. | supports | The 1973 Table V names cytidine tracer whereas Method 3 names deoxycytidine; no unqualified substrate-specific inhibition constant is inferred. Contradictory prose is not propagated over explicit tables. The 1990/1992/1993 sources are abstract-only and exact constructs remain unresolved. Mutant phenotypes do not establish wild-type flux or universal inhibition. |
| projection | data/pathways/pyrimidine-deoxyribonucleosides-degradation.yaml; pages/records/MetaCyc_PWY-7181.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 28 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/pyrimidine-deoxy-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The 1973 Table V names cytidine tracer whereas Method 3 names deoxycytidine; no unqualified substrate-specific inhibition constant is inferred. Contradictory prose is not propagated over explicit tables. The 1990/1992/1993 sources are abstract-only and exact constructs remain unresolved. Mutant phenotypes do not establish wild-type flux or universal inhibition.
- No intracellular channeling, measured solution microspecies, universal microbial regulation or wild-type pathway flux is established.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Eighty edges preserve all seventy-four baseline edges and add six primary-supported inhibition relations. Nine reactions independently balance with thirty-five exact material roles. Historical assay strains, concentration-dependent effects, alternative metal activation, analog-bound assemblies and inferred cofactors retain their distinct evidence scopes. The corrected source pointer for PMID17827303 matches the inspected complete PMC article; the rejected CAPTCHA response is not selected evidence.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261211T192540Z-pyrimidine-deoxy-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of E. coli pyrimidine deoxyribonucleoside degradation
started_at: '2026-12-11T18:20:24Z'
finished_at: '2026-12-11T19:25:40Z'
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
summary: 28 evidence-scoped edges preserve every original reaction and add three supported
  inhibition relations. Exact chemistry, primary assay conditions and source-identity
  limits are retained.
source:
  git_revision: 69ab312e2c2e3a7540b92a760a5780adc25d6d03
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 5ed4013830212cfe9516cdd686fed67bfbeeb436f540aac30dfe8979643b40e8
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 41561c392d071fcce6e806366d14e2026bd990f920c35eb17a3aa636ddd1ef37
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: a63e58419486ce657b80345c694cc35c467095d1676ec007162df49323b33529
    role: context
  - path: data/pathways/pyrimidine-deoxyribonucleosides-degradation.yaml
    sha256: 8dc932a2d3a2a53cc07e2453e0c7495f3fc8a66bbee99491556acebb5011d4d8
    role: target
  - path: research/causal_graphs/2026-12-10/forty-fourth-batch-authority-additions.json
    sha256: 6673052722750dd4ee8957811567110aeb73fd225ed1f58dc5e0a46f1ebe09d4
    role: context
  - path: research/causal_graphs/2026-12-10/pyrimidine-deoxy-sources.json
    sha256: 96c997a314b74bc4a89260c59fbd53eb64c02c68e794c3e454a3fc591eae3cdd
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY-7181
  path: data/pathways/pyrimidine-deoxyribonucleosides-degradation.yaml
  label: pyrimidine deoxyribonucleosides degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/pyrimidine-deoxyribonucleosides-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-7181
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-7181
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-7181
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-7181
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-7181
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-7181
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8251 passed, 3 skipped, 12 warnings in 3557.16s (0:59:17) ===========
  target_ids:
  - MetaCyc:PWY-7181
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY-7181
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY-7181
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Every source mapping and SSSOM export byte preserved.
  target_ids:
  - MetaCyc:PWY-7181
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch44/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch44/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 28 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY-7181
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-7181
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc PWY-7181 and seven associated frames; reviewed P0ABF6/P07650;
    Rhea 142 and ChEBI 255; PMID4202859,17827303,8157589,8289286,2199449,1567863;
    exact-title Crossref identity for article DOI10.1016/S0021-9258(18)77450-4
  locator: Exact source hashes, complete reading receipts and edge-level locators
    retained with the selected sources. Full texts, original figure/page pixels, indexed
    abstracts and reviewed-source annotations retain distinct scopes.
  summary: Three reactions and 13 material roles independently balance against Rhea
    142 and ChEBI 255. Cdd-to-DeoA deoxyuridine is the single chemical handoff. Thymidine
    phosphorolysis is a parallel branch; native ordering is not converted into a false
    thymidine-to-deoxyuridine causal chain.
  accessed_at: '2026-12-11T19:25:40Z'
  support: supports
- evidence_id: identity
  kind: database
  reference: MetaCyc PWY-7181 and seven associated frames; reviewed P0ABF6/P07650;
    Rhea 142 and ChEBI 255; PMID4202859,17827303,8157589,8289286,2199449,1567863;
    exact-title Crossref identity for article DOI10.1016/S0021-9258(18)77450-4
  locator: Exact source hashes, complete reading receipts and edge-level locators
    retained with the selected sources. Full texts, original figure/page pixels, indexed
    abstracts and reviewed-source annotations retain distinct scopes.
  summary: Native MG1655 Cdd/DeoA assignments are separate from Y-70-272 partially
    purified Cdd, KL16-derived dcd/deoA/cdd mutants and abstract-only crystal preparations.
    The 1992 cdd clone derives from Kohara lambda 365(7F1). Exact donor, expression
    strain and tag histories remain unresolved where absent from inspected sources.
  accessed_at: '2026-12-11T19:25:40Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: MetaCyc PWY-7181 and seven associated frames; reviewed P0ABF6/P07650;
    Rhea 142 and ChEBI 255; PMID4202859,17827303,8157589,8289286,2199449,1567863;
    exact-title Crossref identity for article DOI10.1016/S0021-9258(18)77450-4
  locator: Exact source hashes, complete reading receipts and edge-level locators
    retained with the selected sources. Full texts, original figure/page pixels, indexed
    abstracts and reviewed-source annotations retain distinct scopes.
  summary: The complete 1973 Cdd paper identifies deoxyuridine formation and substrate
    kinetics in a partial preparation; Table V supports deoxyuridine/thymidine inhibition
    with an explicit tracer-label conflict, and Table III supports inhibition by 10
    mM free zinc. The 1992 abstract directly measures one tightly bound zinc per Cdd
    subunit. The 1994 scanned article and complete 2007 study support mutant salvage
    phenotypes, not wild-type flux. Structural abstracts support Cdd and DeoA dimers
    with analog/crystal context retained.
  accessed_at: '2026-12-11T19:25:40Z'
  support: supports
- evidence_id: boundaries
  kind: primary_source
  reference: MetaCyc PWY-7181 and seven associated frames; reviewed P0ABF6/P07650;
    Rhea 142 and ChEBI 255; PMID4202859,17827303,8157589,8289286,2199449,1567863;
    exact-title Crossref identity for article DOI10.1016/S0021-9258(18)77450-4
  locator: Exact source hashes, complete reading receipts and edge-level locators
    retained with the selected sources. Full texts, original figure/page pixels, indexed
    abstracts and reviewed-source annotations retain distinct scopes.
  summary: The 1973 Table V names cytidine tracer whereas Method 3 names deoxycytidine;
    no unqualified substrate-specific inhibition constant is inferred. Contradictory
    prose is not propagated over explicit tables. The 1990/1992/1993 sources are abstract-only
    and exact constructs remain unresolved. Mutant phenotypes do not establish wild-type
    flux or universal inhibition.
  accessed_at: '2026-12-11T19:25:40Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/pyrimidine-deoxyribonucleosides-degradation.yaml; pages/records/MetaCyc_PWY-7181.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-11T19:25:40Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 28 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/pyrimidine-deoxy-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-11T19:25:40Z'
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
  summary: Native MG1655 Cdd/DeoA assignments are separate from Y-70-272 partially
    purified Cdd, KL16-derived dcd/deoA/cdd mutants and abstract-only crystal preparations.
    The 1992 cdd clone derives from Kohara lambda 365(7F1). Exact donor, expression
    strain and tag histories remain unresolved where absent from inspected sources.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:PWY-7181
- assessment_id: material
  area: graph
  topic: Balanced chemistry and exact handoffs
  outcome: supported
  summary: Three reactions and 13 material roles independently balance against Rhea
    142 and ChEBI 255. Cdd-to-DeoA deoxyuridine is the single chemical handoff. Thymidine
    phosphorolysis is a parallel branch; native ordering is not converted into a false
    thymidine-to-deoxyuridine causal chain.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:PWY-7181
- assessment_id: causality
  area: evidence
  topic: Preparation-specific catalysis, assembly and inhibition
  outcome: supported
  summary: The complete 1973 Cdd paper identifies deoxyuridine formation and substrate
    kinetics in a partial preparation; Table V supports deoxyuridine/thymidine inhibition
    with an explicit tracer-label conflict, and Table III supports inhibition by 10
    mM free zinc. The 1992 abstract directly measures one tightly bound zinc per Cdd
    subunit. The 1994 scanned article and complete 2007 study support mutant salvage
    phenotypes, not wild-type flux. Structural abstracts support Cdd and DeoA dimers
    with analog/crystal context retained.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:PWY-7181
- assessment_id: coverage
  area: completeness
  topic: Bidirectional source coverage
  outcome: supported
  summary: All 25 original edges, participants, reactions and protein mappings are
    preserved. Three inhibition edges are added. Two unsupported MG1655 assay-taxon
    annotations are removed. Cdd and DeoA each have native two-copy component assignments.
    Eight native MetaCyc frames were read. The corrected 1990 article DOI is separated
    from the indexed PDB DOI; the original metadata is retained.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: Native MG1655 Cdd/DeoA assignments are separate from Y-70-272 partially
      purified Cdd, KL16-derived dcd/deoA/cdd mutants and abstract-only crystal preparations.
      The 1992 cdd clone derives from Kohara lambda 365(7F1). Exact donor, expression
      strain and tag histories remain unresolved where absent from inspected sources.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: Three reactions and 13 material roles independently balance against Rhea
      142 and ChEBI 255. Cdd-to-DeoA deoxyuridine is the single chemical handoff.
      Thymidine phosphorolysis is a parallel branch; native ordering is not converted
      into a false thymidine-to-deoxyuridine causal chain.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 25 original edges, participants, reactions and protein mappings are
      preserved. Three inhibition edges are added. Two unsupported MG1655 assay-taxon
      annotations are removed. Cdd and DeoA each have native two-copy component assignments.
      Eight native MetaCyc frames were read. The corrected 1990 article DOI is separated
      from the indexed PDB DOI; the original metadata is retained.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Original complete papers and figure/page pixels, primary abstracts, database
      assertions and inferred annotations are distinguished; explicit source contradictions
      remain bounded.
    definition: Scope checked against inspected sources.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PWY-7181
- assessment_id: limits
  area: evidence
  topic: Unresolved physiological and source details
  outcome: unknown
  summary: The 1973 Table V names cytidine tracer whereas Method 3 names deoxycytidine;
    no unqualified substrate-specific inhibition constant is inferred. Contradictory
    prose is not propagated over explicit tables. The 1990/1992/1993 sources are abstract-only
    and exact constructs remain unresolved. Mutant phenotypes do not establish wild-type
    flux or universal inhibition.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:PWY-7181
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY-7181
  evidence_ids:
  - projection
findings: []
actions: []
limitations:
- Agent self-review, not independent or human approval.
- The 1973 Table V names cytidine tracer whereas Method 3 names deoxycytidine; no
  unqualified substrate-specific inhibition constant is inferred. Contradictory prose
  is not propagated over explicit tables. The 1990/1992/1993 sources are abstract-only
  and exact constructs remain unresolved. Mutant phenotypes do not establish wild-type
  flux or universal inhibition.
- No intracellular channeling, measured solution microspecies, universal microbial
  regulation or wild-type pathway flux is established.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both selected records were held unchanged during the full suite. Eighty edges preserve
  all seventy-four baseline edges and add six primary-supported inhibition relations.
  Nine reactions independently balance with thirty-five exact material roles. Historical
  assay strains, concentration-dependent effects, alternative metal activation, analog-bound
  assemblies and inferred cofactors retain their distinct evidence scopes. The corrected
  source pointer for PMID17827303 matches the inspected complete PMC article; the
  rejected CAPTCHA response is not selected evidence.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
