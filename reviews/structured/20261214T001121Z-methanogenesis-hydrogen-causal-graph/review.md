# Hydrogen/CO2 methanogenesis: hydrolysis regulation and Mtr preparation limits

- Review: 20261214T001121Z-methanogenesis-hydrogen-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-13T23:27:31Z
- Finished UTC: 2026-12-14T00:11:21Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 125-edge graph now encodes 30 material and 27 explicit assembly coefficients while leaving 16 unspecified component counts unset. Full primary evidence supports Delta H cyclohydrolase regulation and distinguishes the Marburg Mtr preparation. The Mch direction conflict and Mtr cofactor/strain reconciliation remain open.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base b3ce91bbda4d82d5b8a337231ca402a3ca8549a4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:METHANOGENESIS-PWY | data/pathways/methanogenesis-from-h2-and-co2.yaml | maintained | methanogenesis from H2 and CO2 |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:METHANOGENESIS-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:METHANOGENESIS-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:METHANOGENESIS-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:METHANOGENESIS-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:METHANOGENESIS-PWY | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:METHANOGENESIS-PWY | ========== 8291 passed, 3 skipped, 12 warnings in 2488.61s (0:41:28) =========== |
| just lint | passed | True | MetaCyc:METHANOGENESIS-PWY | All checks passed. |
| just render-pages | passed | True | MetaCyc:METHANOGENESIS-PWY | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:METHANOGENESIS-PWY | Five verified native-to-UniProt protein mapping pairs added; all unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch105/kgx | passed | True | MetaCyc:METHANOGENESIS-PWY | All 125 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:METHANOGENESIS-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Material occurrences and explicit assembly multiplicities

graph: supported. Targets: MetaCyc:METHANOGENESIS-PWY.

Typed coefficients reproduce exact selected source occurrences; unspecified component counts and generic molecular classes are retained without invented stoichiometry or exact identities.

### Preparation-specific evidence and bounded causal interpretation

evidence: supported. Targets: MetaCyc:METHANOGENESIS-PWY.

Mch and Mtr evidence retains strain, preparation and assay direction. The Mch direction conflict and Mtr cofactor/strain reconciliation remain open. An equilibrium interpretation and an unperformed sodium-pumping experiment are not reported as observed mechanisms.

### Native and generated agreement

representation: supported. Targets: MetaCyc:METHANOGENESIS-PWY.

The selected page graph retains declared coefficients. KGX endpoints, predicates, descriptions, evidence, references and qualifiers match the native record; the missing separate coefficient column remains a known technical limitation.

## Findings

### mch-direction: Resolve mch direction

major / open / confirmed; issue key: methanogenesis-from-h2-and-co2-20261212-mch-direction.

The root selects dehydration while the exact native Mch activities declare hydrolysis. The fully inspected 1986 Delta H study measures hydrolysis and calculates enzymatic equilibrium from earlier extent data; it does not supply the missing purified reverse-direction kinetic reconciliation.

### mtr-cofactor-strain: Resolve mtr cofactor strain

major / open / confirmed; issue key: methanogenesis-from-h2-and-co2-20261212-mtr-cofactor-strain.

The native activity lists FeS plus cobamide while complex prose states only cobamide. The 1993 full paper concerns a seven-polypeptide Marburg preparation; the 1995 eight-polypeptide paper is abstract-only. Neither the native Delta H equivalence nor a purified sodium-pump result is established by the 1993 preparation.

## Recommended Actions And Acceptance Checks

### resolve-mch-direction

Inspect primary Mch dehydration experiments and source revision history, including the exact enzyme and conditions. Keep bacterial AM1 activity distinct and update only the supported physiological direction.

- Use inspected primary methods/results with exact organism and construct context.
- Retain contradictory evidence and source history until the conflict is resolved.
- Do not infer full pathway flux, sodium pumping or isolated subunit catalysis from source association alone.

### resolve-mtr-cofactor-strain

Acquire PMID:7737157 and later matched cofactor/transport experiments. Resolve strain, subunit composition and historical nomenclature before reconciling the native cofactor assertions or assigning exact transport stoichiometry.

- Use inspected primary methods/results with exact organism and construct context.
- Retain contradictory evidence and source history until the conflict is resolved.
- Do not infer full pathway flux, sodium pumping or isolated subunit catalysis from source association alone.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | MetaCyc:METHANOGENESIS-PWY; exact MetaCyc material/activity/regulation objects and retained issuing protein identities; native-chemistry-reading-receipt.json; edge-native-source-reading-receipt.json; baseline-record-reading-receipt.json; authority-additions.json | supports | The complete hydrogen-route native baseline and generated projection were read. Its selected assertions were replayed within the 338-assertion two-record source audit. This target encodes 30 material and 27 assembly coefficients; 16 unspecified component counts remain unset. |
| primary | https://doi.org/10.1128/jb.168.3.1372-1377.1986; https://doi.org/10.1111/j.1432-1033.1993.tb17792.x; PMID-specific reading receipts and edge locators | supports | Selected Mch and Mtr primary main texts were inspected, together with all six Mch page images and selected Mtr table/discussion page images. The Delta H cyclohydrolase and Marburg methyltransferase preparations remain distinct. |
| projection | data/pathways/methanogenesis-from-h2-and-co2.yaml; pages/records/MetaCyc_METHANOGENESIS-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 125 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/methanogenesis-hydrogen-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Final scientific assessment must be saved only after maintained application, generated projection reading, required gates and full suite.
- Some historical primary methods and exact alleles remain unverified; no universal taxon or full-route flux claim is made.
- Generic carrier classes and occurrence-specific compartments prevent an unsupported universal atom-resolved pathway net.
- Three newly selected full primary sources do not constitute an independent reread of all older primary studies.
- The current KGX export omits the separate native coefficient field. Native YAML and SVG diagrams retain declared coefficients; numeric source assertions remain in exported evidence. A guarded technical correction is prepared but not applied. Export agreement here covers endpoints, predicates, descriptions, evidence, references and qualifiers, not a numeric coefficient column.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Encode59 material coefficients and35 explicit assembly counts; add five verified ACDS protein mappings and one intact-complex carbonyl-supply connection. Strengthen primary construct and regulation evidence while preserving methanogenesis direction, strain and cofactor limits.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T001121Z-methanogenesis-hydrogen-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: 'Hydrogen/CO2 methanogenesis: hydrolysis regulation and Mtr preparation limits'
started_at: '2026-12-13T23:27:31Z'
finished_at: '2026-12-14T00:11:21Z'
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
summary: The 125-edge graph now encodes 30 material and 27 explicit assembly coefficients
  while leaving 16 unspecified component counts unset. Full primary evidence supports
  Delta H cyclohydrolase regulation and distinguishes the Marburg Mtr preparation.
  The Mch direction conflict and Mtr cofactor/strain reconciliation remain open.
source:
  git_revision: b3ce91bbda4d82d5b8a337231ca402a3ca8549a4
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 1770d8e79533c12a76ec91dde25c39d4c0f99f5026a096e5e0d7d1e4c93504ba
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 0d358ac1e5569ccbcdb8276c1c58f8e1742558aafc8611d83696186c7c20c250
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: c45701a0915b598520699f180426a808e1ae96ba402e5ba09188c72df131e44f
    role: context
  - path: data/pathways/methanogenesis-from-h2-and-co2.yaml
    sha256: ca63a9d3c3070a145be4aed935c2dd76ce31f77de3a2bd4fdb1e73e1539172cb
    role: target
  - path: research/causal_graphs/2026-12-10/hundred-and-fifth-batch-authority-additions.json
    sha256: dc2a3abea6aeedacd92320d0da242635715ce5fb773f5f5b23640724a0adf6d2
    role: context
  - path: research/causal_graphs/2026-12-10/methanogenesis-hydrogen-sources.json
    sha256: 2ca919abd705728996dd4b7da0c5a6eb8bf55a6ce53debf409d60d2ac809a1a5
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:METHANOGENESIS-PWY
  path: data/pathways/methanogenesis-from-h2-and-co2.yaml
  label: methanogenesis from H2 and CO2
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methanogenesis-from-h2-and-co2.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:METHANOGENESIS-PWY
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8291 passed, 3 skipped, 12 warnings in 2488.61s (0:41:28) ===========
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Five verified native-to-UniProt protein mapping pairs added; all unrelated
    parsed export rows preserved.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch105/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch105/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 125 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
evidence:
- evidence_id: native
  kind: database
  reference: MetaCyc:METHANOGENESIS-PWY; exact MetaCyc material/activity/regulation
    objects and retained issuing protein identities
  locator: native-chemistry-reading-receipt.json; edge-native-source-reading-receipt.json;
    baseline-record-reading-receipt.json; authority-additions.json
  summary: The complete hydrogen-route native baseline and generated projection were
    read. Its selected assertions were replayed within the 338-assertion two-record
    source audit. This target encodes 30 material and 27 assembly coefficients; 16
    unspecified component counts remain unset.
  accessed_at: '2026-12-14T00:11:21Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: https://doi.org/10.1128/jb.168.3.1372-1377.1986; https://doi.org/10.1111/j.1432-1033.1993.tb17792.x
  locator: PMID-specific reading receipts and edge locators
  summary: Selected Mch and Mtr primary main texts were inspected, together with all
    six Mch page images and selected Mtr table/discussion page images. The Delta H
    cyclohydrolase and Marburg methyltransferase preparations remain distinct.
  accessed_at: '2026-12-14T00:11:21Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/methanogenesis-from-h2-and-co2.yaml; pages/records/MetaCyc_METHANOGENESIS-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T00:11:21Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 125 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/methanogenesis-hydrogen-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-14T00:11:21Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: native-chemistry
  area: graph
  topic: Material occurrences and explicit assembly multiplicities
  outcome: supported
  summary: Typed coefficients reproduce exact selected source occurrences; unspecified
    component counts and generic molecular classes are retained without invented stoichiometry
    or exact identities.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- assessment_id: primary-scope
  area: evidence
  topic: Preparation-specific evidence and bounded causal interpretation
  outcome: supported
  summary: Mch and Mtr evidence retains strain, preparation and assay direction. The
    Mch direction conflict and Mtr cofactor/strain reconciliation remain open. An
    equilibrium interpretation and an unperformed sodium-pumping experiment are not
    reported as observed mechanisms.
  evidence_ids:
  - native
  - primary
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected page graph retains declared coefficients. KGX endpoints, predicates,
    descriptions, evidence, references and qualifiers match the native record; the
    missing separate coefficient column remains a known technical limitation.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
  evidence_ids:
  - projection
findings:
- finding_id: mch-direction
  issue_key: methanogenesis-from-h2-and-co2-20261212-mch-direction
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Resolve mch direction
  description: The root selects dehydration while the exact native Mch activities
    declare hydrolysis. The fully inspected 1986 Delta H study measures hydrolysis
    and calculates enzymatic equilibrium from earlier extent data; it does not supply
    the missing purified reverse-direction kinetic reconciliation.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
  field_paths:
  - mechanistic_edges[native-ne003]
  - mechanistic_edges[native-ne049]
  - mechanistic_edges[native-ne122]
  - mechanistic_edges[native-ne124]
  - mechanistic_edges[native-ne125]
  evidence_ids:
  - native
  - primary
  normalization_reason: The remaining evidence gap is explicit; correct identifiers
    and coefficients do not close experimental direction, construct or cofactor questions.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methanogenesis-from-h2-and-co2.yaml
    role: maintained pathway record
- finding_id: mtr-cofactor-strain
  issue_key: methanogenesis-from-h2-and-co2-20261212-mtr-cofactor-strain
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Resolve mtr cofactor strain
  description: The native activity lists FeS plus cobamide while complex prose states
    only cobamide. The 1993 full paper concerns a seven-polypeptide Marburg preparation;
    the 1995 eight-polypeptide paper is abstract-only. Neither the native Delta H
    equivalence nor a purified sodium-pump result is established by the 1993 preparation.
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
  field_paths:
  - mechanistic_edges[native-ne052]
  - mechanistic_edges[native-ne107]
  - mechanistic_edges[native-ne108]
  - mechanistic_edges[native-ne123]
  evidence_ids:
  - native
  - primary
  normalization_reason: The remaining evidence gap is explicit; correct identifiers
    and coefficients do not close experimental direction, construct or cofactor questions.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methanogenesis-from-h2-and-co2.yaml
    role: maintained pathway record
actions:
- action_id: resolve-mch-direction
  description: Inspect primary Mch dehydration experiments and source revision history,
    including the exact enzyme and conditions. Keep bacterial AM1 activity distinct
    and update only the supported physiological direction.
  finding_ids:
  - mch-direction
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methanogenesis-from-h2-and-co2.yaml
    role: maintained pathway record
  acceptance_checks:
  - Use inspected primary methods/results with exact organism and construct context.
  - Retain contradictory evidence and source history until the conflict is resolved.
  - Do not infer full pathway flux, sodium pumping or isolated subunit catalysis from
    source association alone.
- action_id: resolve-mtr-cofactor-strain
  description: Acquire PMID:7737157 and later matched cofactor/transport experiments.
    Resolve strain, subunit composition and historical nomenclature before reconciling
    the native cofactor assertions or assigning exact transport stoichiometry.
  finding_ids:
  - mtr-cofactor-strain
  target_ids:
  - MetaCyc:METHANOGENESIS-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/methanogenesis-from-h2-and-co2.yaml
    role: maintained pathway record
  acceptance_checks:
  - Use inspected primary methods/results with exact organism and construct context.
  - Retain contradictory evidence and source history until the conflict is resolved.
  - Do not infer full pathway flux, sodium pumping or isolated subunit catalysis from
    source association alone.
limitations:
- Agent self-review, not independent or human approval.
- Final scientific assessment must be saved only after maintained application, generated
  projection reading, required gates and full suite.
- Some historical primary methods and exact alleles remain unverified; no universal
  taxon or full-route flux claim is made.
- Generic carrier classes and occurrence-specific compartments prevent an unsupported
  universal atom-resolved pathway net.
- Three newly selected full primary sources do not constitute an independent reread
  of all older primary studies.
- The current KGX export omits the separate native coefficient field. Native YAML
  and SVG diagrams retain declared coefficients; numeric source assertions remain
  in exported evidence. A guarded technical correction is prepared but not applied.
  Export agreement here covers endpoints, predicates, descriptions, evidence, references
  and qualifiers, not a numeric coefficient column.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Encode59 material coefficients
  and35 explicit assembly counts; add five verified ACDS protein mappings and one
  intact-complex carbonyl-supply connection. Strengthen primary construct and regulation
  evidence while preserving methanogenesis direction, strain and cofactor limits.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
native_verdict: evidence_limited
```
