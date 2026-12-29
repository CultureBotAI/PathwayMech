# Scientific successor review of pyrimidine deoxyribonucleosides degradation

- Review: 20261214T043718Z-pyrimidine-deoxy-abstract-evidence-evidence-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-14T03:46:40Z
- Finished UTC: 2026-12-14T04:37:18Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

Seven abstract evidence items become exact short quotations, with scientific interpretation retained in descriptions. All 28 triples, thirteen material coefficients, two dimer counts, one handoff and two mappings remain.

## Scope And Provenance

Complete maintained microbial pathway and generated projection, with exact-source reuse and the bounded follow-up changes.

Selection: One exact microbial pathway from the285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 5fbc7d2a5d5cd8da11e4b42148b1c54ce7411fd8.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-7181 | data/pathways/pyrimidine-deoxyribonucleosides-degradation.yaml | maintained | pyrimidine deoxyribonucleosides degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:PWY-7181 | Actual check exited0 at 2026-12-14T03:34:38.613892+00:00. Scientific support is assessed separately. |
| just sssom-export | passed | True | MetaCyc:PWY-7181 | Actual check exited0 at 2026-12-14T03:35:21.772709+00:00. Scientific support is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/followup-evidence-six/kgx | passed | True | MetaCyc:PWY-7181 | Actual check exited0 at 2026-12-14T03:36:14.740530+00:00. Scientific support is assessed separately. |
| just lint | passed | True | MetaCyc:PWY-7181 | Actual check exited0 at 2026-12-14T03:36:15.209621+00:00. Scientific support is assessed separately. |
| just validate-strict | passed | True | MetaCyc:PWY-7181 | Actual check exited0 at 2026-12-14T03:37:28.261447+00:00. Scientific support is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-7181 | Actual check exited0 at 2026-12-14T03:38:23.226904+00:00. Scientific support is assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-7181 | Actual check exited0 at 2026-12-14T03:38:37.793925+00:00. Scientific support is assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-7181 | Actual check exited0 at 2026-12-14T03:40:21.505948+00:00. Scientific support is assessed separately. |
| just validate | passed | True | MetaCyc:PWY-7181 | Actual check exited0 at 2026-12-14T03:45:55.336269+00:00. Scientific support is assessed separately. |
| just test | passed | True | MetaCyc:PWY-7181 | ========== 8294 passed, 3 skipped, 12 warnings in 3065.41s (0:51:05) =========== |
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

### Source representation and unchanged biological scope

evidence: supported. Targets: MetaCyc:PWY-7181.

Seven abstract evidence items become exact short quotations, with scientific interpretation retained in descriptions. All 28 triples, thirteen material coefficients, two dimer counts, one handoff and two mappings remain.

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
| followup | PMID:1567863; PMID:2199449; PMID:8289286; Source-specific fields in research/causal_graphs/2026-12-10/evidence-six-followup-curation.json for MetaCyc:PWY-7181; exact original/library-object/catalog hashes and candidate reading receipt retained. | supports | Seven abstract evidence items become exact short quotations, with scientific interpretation retained in descriptions. All 28 triples, thirteen material coefficients, two dimer counts, one handoff and two mappings remain. Exact historical donor strains and complete structural/metal-analysis Methods remain unavailable. Other historical Methods/table/figure evidence retains its prior bounded assessment; no new full-source reading of those items is claimed. Existing substrate-label and physiological limitations remain. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The 1973 Table V names cytidine tracer whereas Method 3 names deoxycytidine; no unqualified substrate-specific inhibition constant is inferred. Contradictory prose is not propagated over explicit tables. The 1990/1992/1993 sources are abstract-only and exact constructs remain unresolved. Mutant phenotypes do not establish wild-type flux or universal inhibition.
- No intracellular channeling, measured solution microspecies, universal microbial regulation or wild-type pathway flux is established.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- Exact historical donor strains and complete structural/metal-analysis Methods remain unavailable. Other historical Methods/table/figure evidence retains its prior bounded assessment; no new full-source reading of those items is claimed. Existing substrate-label and physiological limitations remain.
- Unchanged scientific assessments reuse the exact previously read native/source baseline and immutable prior review. All bounded candidate changes and final rendered differences require explicit reading; no unavailable full Methods or new biological experiment is inferred.
- All285 native files and all frozen technical inputs remained unchanged throughout the full test run.
- Earlier complete source/record/projection readings are reused only through exact baseline hashes, with all bounded candidate and final rendered changes read.
- Finding dispositions concern the maintained assertions and do not resolve unavailable primary experiments or imply whole-corpus completion.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T043718Z-pyrimidine-deoxy-abstract-evidence-evidence-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of pyrimidine deoxyribonucleosides degradation
started_at: '2026-12-14T03:46:40Z'
finished_at: '2026-12-14T04:37:18Z'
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
summary: Seven abstract evidence items become exact short quotations, with scientific
  interpretation retained in descriptions. All 28 triples, thirteen material coefficients,
  two dimer counts, one handoff and two mappings remain.
source:
  git_revision: 5fbc7d2a5d5cd8da11e4b42148b1c54ce7411fd8
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 1770d8e79533c12a76ec91dde25c39d4c0f99f5026a096e5e0d7d1e4c93504ba
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 002627dbcd699eb32e8fd4b0ac227f503173d48d824ab880a2353af6d95e6d48
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: c45701a0915b598520699f180426a808e1ae96ba402e5ba09188c72df131e44f
    role: context
  - path: data/pathways/pyrimidine-deoxyribonucleosides-degradation.yaml
    sha256: 40cc6ccc975ba049c4a7844b678c4ed7ea68e21d7b3e209c8fb8c3366ad90182
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 04a914058eed153260c681f4f131cb9aff7063693d7f36b18a4d088b01659ba9
    role: context
  - path: research/causal_graphs/2026-12-10/evidence-six-followup-curation.json
    sha256: dd47a8efe271096a503aa138ae0ccd321e393c24a19c083e74e7637ed8a7e9e6
    role: context
  - path: reviews/structured/20261211T192540Z-pyrimidine-deoxy-causal-graph/review.yaml
    sha256: 03f06ee26c7deb8e9cbf8f766b2bed16c25c1f0f8f2659c820a67ee828accf2c
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: 2e45ba21ec5df6232a0675cc4e09e9442fd10abec7185bf55e842a296f2a3a64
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
  description: Complete maintained microbial pathway and generated projection, with
    exact-source reuse and the bounded follow-up changes.
  selection: One exact microbial pathway from the285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-7181
checks:
- check_id: gate-1
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T03:34:38.613892+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:PWY-7181
- check_id: gate-2
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T03:35:21.772709+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:PWY-7181
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/followup-evidence-six/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/followup-evidence-six/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T03:36:14.740530+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:PWY-7181
- check_id: gate-4
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T03:36:15.209621+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:PWY-7181
- check_id: gate-5
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T03:37:28.261447+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:PWY-7181
- check_id: gate-6
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T03:38:23.226904+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:PWY-7181
- check_id: gate-7
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T03:38:37.793925+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:PWY-7181
- check_id: gate-8
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T03:40:21.505948+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:PWY-7181
- check_id: gate-9
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Actual check exited0 at 2026-12-14T03:45:55.336269+00:00. Scientific support
    is assessed separately.
  target_ids:
  - MetaCyc:PWY-7181
- check_id: gate-10
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8294 passed, 3 skipped, 12 warnings in 3065.41s (0:51:05) ===========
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
  accessed_at: '2026-12-14T03:36:59Z'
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
- evidence_id: followup
  kind: primary_source
  reference: PMID:1567863; PMID:2199449; PMID:8289286
  locator: Source-specific fields in research/causal_graphs/2026-12-10/evidence-six-followup-curation.json
    for MetaCyc:PWY-7181; exact original/library-object/catalog hashes and candidate
    reading receipt retained.
  summary: Seven abstract evidence items become exact short quotations, with scientific
    interpretation retained in descriptions. All 28 triples, thirteen material coefficients,
    two dimer counts, one handoff and two mappings remain. Exact historical donor
    strains and complete structural/metal-analysis Methods remain unavailable. Other
    historical Methods/table/figure evidence retains its prior bounded assessment;
    no new full-source reading of those items is claimed. Existing substrate-label
    and physiological limitations remain.
  support: supports
  accessed_at: '2026-12-14T02:14:05Z'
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
  evidence_ids:
  - projection
  target_ids:
  - MetaCyc:PWY-7181
- assessment_id: evidence-followup
  area: evidence
  topic: Source representation and unchanged biological scope
  outcome: supported
  summary: Seven abstract evidence items become exact short quotations, with scientific
    interpretation retained in descriptions. All 28 triples, thirteen material coefficients,
    two dimer counts, one handoff and two mappings remain.
  evidence_ids:
  - followup
  dimensions:
  - name: evidence_tier
    value: Primary prose is quoted briefly; table, figure and deposited-structure
      observations remain traceable assertions. Interpretation and unresolved limits
      stay in descriptions.
    definition: Source representation checked separately from biological support.
    evidence_ids:
    - followup
  - name: taxon_condition
    value: Exact historical donor strains and complete structural/metal-analysis Methods
      remain unavailable. Other historical Methods/table/figure evidence retains its
      prior bounded assessment; no new full-source reading of those items is claimed.
      Existing substrate-label and physiological limitations remain.
    definition: Exact experimental preparation and unresolved scope retained.
    evidence_ids:
    - followup
  target_ids:
  - MetaCyc:PWY-7181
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
- Exact historical donor strains and complete structural/metal-analysis Methods remain
  unavailable. Other historical Methods/table/figure evidence retains its prior bounded
  assessment; no new full-source reading of those items is claimed. Existing substrate-label
  and physiological limitations remain.
- Unchanged scientific assessments reuse the exact previously read native/source baseline
  and immutable prior review. All bounded candidate changes and final rendered differences
  require explicit reading; no unavailable full Methods or new biological experiment
  is inferred.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261211T192540Z-pyrimidine-deoxy-causal-graph
  relationship: Successor observation of the updated complete target. The prior observation
    had no findings; its limitations are preserved. Immutable history is preserved.
notes:
- All285 native files and all frozen technical inputs remained unchanged throughout
  the full test run.
- Earlier complete source/record/projection readings are reused only through exact
  baseline hashes, with all bounded candidate and final rendered changes read.
- Finding dispositions concern the maintained assertions and do not resolve unavailable
  primary experiments or imply whole-corpus completion.
```
