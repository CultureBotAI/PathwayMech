# Yeast carnitine shuttle transport and disputed catalyst evidence

- Review: 20261214T001105Z-carnitine-shuttle-yeast-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-13T23:27:20Z
- Finished UTC: 2026-12-14T00:11:05Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The42-edge graph has20 balanced material roles, four exact protein mappings and a new Crc1 exchange activity. CAT2 isoforms are distinguished, YAT1 localization narrowed and one disputed YAT2 causal connection removed. Intrinsic YAT2 activity and membrane boundaries remain unresolved.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base b3ce91bbda4d82d5b8a337231ca402a3ca8549a4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-4 | data/pathways/carnitine-shuttle.yaml | maintained | carnitine shuttle |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-4 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-4 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-4 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-4 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-4 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-4 | ========== 8291 passed, 3 skipped, 12 warnings in 2488.61s (0:41:28) =========== |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-4 | All checks passed. |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-4 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-4 | Eight existing mapping locators refreshed and one verified protein mapping pair added; all unrelated parsed export rows preserved. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch104/kgx | passed | True | gomodel:YeastPathways_PWY3O-4 | All 42 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-4 | No whitespace errors. |

## Scientific And Domain Assessments

### Balanced native chemistry and conditional pathway connections

graph: supported. Targets: gomodel:YeastPathways_PWY3O-4.

Twenty material roles balance elements and charge. Four exact protein mappings and a separate Crc1 exchange activity are preserved; the broader shuttle topology and missing membrane boundaries are not inferred from balance.

### Distinct experimental constructs and conflicting evidence

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-4.

CAT2 isoforms and the Crc1 transport activity are distinguished. YAT1 localization is narrowed. Positive and negative YAT2 extract assays retain their strain, normalization and detection limits; one disputed YAT2 causal connection is withheld. Intrinsic YAT2 catalysis and two membrane transfers remain unresolved.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-4.

The selected page graph retains declared coefficients. KGX endpoints, predicates, descriptions, evidence, references and qualifiers match the native record; the missing separate coefficient column remains a known technical limitation.

## Findings

### yat2-catalysis: Resolve yat2 catalysis evidence

major / open / confirmed; issue key: carnitine-shuttle-20261212-yat2-catalysis.

The older equal-cell-number extract readout supports the historical assignment, but repeated later single/multicopy and ethanol-grown assays are below detection. Intrinsic purified Yat2 catalysis remains unresolved; its downstream causal connection was removed.

### yat1-topology: Resolve yat1 topology evidence

minor / open / confirmed; issue key: carnitine-shuttle-20261212-yat1-topology.

Current ungraded inner-membrane annotation conflicts with original outer-association evidence. The graph now states only mitochondrial association; exact topology remains unresolved.

### shuttle-membrane-transfer: Resolve shuttle membrane transfer evidence

minor / open / confirmed; issue key: carnitine-shuttle-20261212-shuttle-membrane-transfer.

Crc1 accounts for inner-membrane exchange, but peroxisomal exit and outer-mitochondrial transfer are unidentified. Broad computational ordering is not a direct transport mechanism.

## Recommended Actions And Acceptance Checks

### resolve-yat2-catalysis

Inspect exact primary assays and experimental constructs; refine source-limited assertions while preserving archived originals. Do not infer uncharacterized membrane transfer or native activity from structural models.

- Resolve the exact enzyme/substrate or compartment question with inspected primary evidence.
- Identify donor, expression host, tag, mutation/truncation and assay conditions.
- Separate negative assays, genetic requirement, extract activity, purified turnover and structural models.

### resolve-yat1-topology

Inspect exact primary assays and experimental constructs; refine source-limited assertions while preserving archived originals. Do not infer uncharacterized membrane transfer or native activity from structural models.

- Resolve the exact enzyme/substrate or compartment question with inspected primary evidence.
- Identify donor, expression host, tag, mutation/truncation and assay conditions.
- Separate negative assays, genetic requirement, extract activity, purified turnover and structural models.

### resolve-shuttle-membrane-transfer

Inspect exact primary assays and experimental constructs; refine source-limited assertions while preserving archived originals. Do not infer uncharacterized membrane transfer or native activity from structural models.

- Resolve the exact enzyme/substrate or compartment question with inspected primary evidence.
- Identify donor, expression host, tag, mutation/truncation and assay conditions.
- Separate negative assays, genetic requirement, extract activity, purified turnover and structural models.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_PWY3O-4; UniProtKB:P32796; UniProtKB:P80235; UniProtKB:P40017; GO:0005476; UniProtKB:Q12289; RHEA:21136; gomodel-reading-receipt.json; protein-reading-receipt.json; chemistry-reading-receipt.json; exact authority proposals | supports | Whole selected GO-CAM model and native pathway XML, selected current UniProt fields and independently balanced directional Rhea roles inspected. Crc1 source identity and issued GO function independently verified. |
| primary | https://doi.org/10.1016/s0021-9258(18)53928-4; https://doi.org/10.1002/j.1460-2075.1995.tb07353.x; https://doi.org/10.1016/s0021-9258(19)74266-5; https://doi.org/10.1016/s0014-5793(99)01555-0; https://doi.org/10.1002/yea.712; https://doi.org/10.1128/mbio.00520-16; PMID-specific reading receipts; primary-abstract-reading-receipt.json | supports | The 2001 original full text, Table 1 and Figures 3–4 support deletion genetics and unnormalized whole-cell extract assays; the 2016 original XML supports engineered CEN.PK shuttle operation and reports YAT2 activity below detection. CAT2 isoform and Crc1 carrier evidence from other selected studies is explicitly abstract-only. |
| projection | data/pathways/carnitine-shuttle.yaml; pages/records/gomodel_YeastPathways_PWY3O-4.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 42 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/carnitine-shuttle-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Some primary methods remain unavailable; only recorded reading scopes are claimed.
- Exact S288C experimental allele equivalence and membrane topology are not universally established.
- Crc1 transport uses a generic issued GO function specialized to acetylcarnitine; compartment occurrences are distinguished in edge descriptions.
- The current KGX export omits the separate native coefficient field. Native YAML and SVG diagrams retain declared coefficients; numeric source assertions remain in exported evidence. A guarded technical correction is prepared but not applied. Export agreement here covers endpoints, predicates, descriptions, evidence, references and qualifiers, not a numeric coefficient column.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Verify44 material roles and9 protein mappings; add Crc1 exchange and CAT2 isoform scope, narrow YAT1 localization, remove the disputed YAT2 connection and preserve Bna1 protonation and construct limits.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261214T001105Z-carnitine-shuttle-yeast-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Yeast carnitine shuttle transport and disputed catalyst evidence
started_at: '2026-12-13T23:27:20Z'
finished_at: '2026-12-14T00:11:05Z'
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
summary: The42-edge graph has20 balanced material roles, four exact protein mappings
  and a new Crc1 exchange activity. CAT2 isoforms are distinguished, YAT1 localization
  narrowed and one disputed YAT2 causal connection removed. Intrinsic YAT2 activity
  and membrane boundaries remain unresolved.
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
  - path: data/pathways/carnitine-shuttle.yaml
    sha256: 6c19a5419adc94a12bad3a7e48f85bf687d62a9ce1a667bf793dda54333f841f
    role: target
  - path: research/causal_graphs/2026-12-10/carnitine-shuttle-yeast-sources.json
    sha256: f709b6b6ff8e4eb7e0e00639acdd41acef0dc6e25c5d94371e822a16bd438ea5
    role: context
  - path: research/causal_graphs/2026-12-10/hundred-and-fourth-batch-authority-additions.json
    sha256: e074fe89c411189bbcc691f56c64d747714df6f758efbe67070ad44a1d99d5e4
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY3O-4
  path: data/pathways/carnitine-shuttle.yaml
  label: carnitine shuttle
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/carnitine-shuttle.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-4
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8291 passed, 3 skipped, 12 warnings in 2488.61s (0:41:28) ===========
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Eight existing mapping locators refreshed and one verified protein mapping
    pair added; all unrelated parsed export rows preserved.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch104/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch104/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 42 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_PWY3O-4; UniProtKB:P32796; UniProtKB:P80235; UniProtKB:P40017;
    GO:0005476; UniProtKB:Q12289; RHEA:21136
  locator: gomodel-reading-receipt.json; protein-reading-receipt.json; chemistry-reading-receipt.json;
    exact authority proposals
  summary: Whole selected GO-CAM model and native pathway XML, selected current UniProt
    fields and independently balanced directional Rhea roles inspected. Crc1 source
    identity and issued GO function independently verified.
  accessed_at: '2026-12-14T00:11:05Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: https://doi.org/10.1016/s0021-9258(18)53928-4; https://doi.org/10.1002/j.1460-2075.1995.tb07353.x;
    https://doi.org/10.1016/s0021-9258(19)74266-5; https://doi.org/10.1016/s0014-5793(99)01555-0;
    https://doi.org/10.1002/yea.712; https://doi.org/10.1128/mbio.00520-16
  locator: PMID-specific reading receipts; primary-abstract-reading-receipt.json
  summary: The 2001 original full text, Table 1 and Figures 3–4 support deletion genetics
    and unnormalized whole-cell extract assays; the 2016 original XML supports engineered
    CEN.PK shuttle operation and reports YAT2 activity below detection. CAT2 isoform
    and Crc1 carrier evidence from other selected studies is explicitly abstract-only.
  accessed_at: '2026-12-14T00:11:05Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/carnitine-shuttle.yaml; pages/records/gomodel_YeastPathways_PWY3O-4.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T00:11:05Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 42 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/carnitine-shuttle-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-14T00:11:05Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: chemistry
  area: graph
  topic: Balanced native chemistry and conditional pathway connections
  outcome: supported
  summary: Twenty material roles balance elements and charge. Four exact protein mappings
    and a separate Crc1 exchange activity are preserved; the broader shuttle topology
    and missing membrane boundaries are not inferred from balance.
  evidence_ids:
  - native
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- assessment_id: scope
  area: evidence
  topic: Distinct experimental constructs and conflicting evidence
  outcome: supported
  summary: CAT2 isoforms and the Crc1 transport activity are distinguished. YAT1 localization
    is narrowed. Positive and negative YAT2 extract assays retain their strain, normalization
    and detection limits; one disputed YAT2 causal connection is withheld. Intrinsic
    YAT2 catalysis and two membrane transfers remain unresolved.
  evidence_ids:
  - primary
  - native
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected page graph retains declared coefficients. KGX endpoints, predicates,
    descriptions, evidence, references and qualifiers match the native record; the
    missing separate coefficient column remains a known technical limitation.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  evidence_ids:
  - projection
findings:
- finding_id: yat2-catalysis
  issue_key: carnitine-shuttle-20261212-yat2-catalysis
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Resolve yat2 catalysis evidence
  description: The older equal-cell-number extract readout supports the historical
    assignment, but repeated later single/multicopy and ethanol-grown assays are below
    detection. Intrinsic purified Yat2 catalysis remains unresolved; its downstream
    causal connection was removed.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  field_paths:
  - mechanistic_edges[edge-011]
  evidence_ids:
  - native
  - primary
  normalization_reason: Verified identity and reaction balance do not close the explicitly
    described experimental evidence gap.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/carnitine-shuttle.yaml
    role: maintained pathway record
- finding_id: yat1-topology
  issue_key: carnitine-shuttle-20261212-yat1-topology
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Resolve yat1 topology evidence
  description: Current ungraded inner-membrane annotation conflicts with original
    outer-association evidence. The graph now states only mitochondrial association;
    exact topology remains unresolved.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  field_paths:
  - mechanistic_edges[location-302dac6a15dc]
  evidence_ids:
  - native
  - primary
  normalization_reason: Verified identity and reaction balance do not close the explicitly
    described experimental evidence gap.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/carnitine-shuttle.yaml
    role: maintained pathway record
- finding_id: shuttle-membrane-transfer
  issue_key: carnitine-shuttle-20261212-shuttle-membrane-transfer
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Resolve shuttle membrane transfer evidence
  description: Crc1 accounts for inner-membrane exchange, but peroxisomal exit and
    outer-mitochondrial transfer are unidentified. Broad computational ordering is
    not a direct transport mechanism.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  field_paths:
  - mechanistic_edges[edge-018]
  - mechanistic_edges[edge-029]
  evidence_ids:
  - native
  - primary
  normalization_reason: Verified identity and reaction balance do not close the explicitly
    described experimental evidence gap.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/carnitine-shuttle.yaml
    role: maintained pathway record
actions:
- action_id: resolve-yat2-catalysis
  description: Inspect exact primary assays and experimental constructs; refine source-limited
    assertions while preserving archived originals. Do not infer uncharacterized membrane
    transfer or native activity from structural models.
  finding_ids:
  - yat2-catalysis
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/carnitine-shuttle.yaml
    role: maintained pathway record
  acceptance_checks:
  - Resolve the exact enzyme/substrate or compartment question with inspected primary
    evidence.
  - Identify donor, expression host, tag, mutation/truncation and assay conditions.
  - Separate negative assays, genetic requirement, extract activity, purified turnover
    and structural models.
- action_id: resolve-yat1-topology
  description: Inspect exact primary assays and experimental constructs; refine source-limited
    assertions while preserving archived originals. Do not infer uncharacterized membrane
    transfer or native activity from structural models.
  finding_ids:
  - yat1-topology
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/carnitine-shuttle.yaml
    role: maintained pathway record
  acceptance_checks:
  - Resolve the exact enzyme/substrate or compartment question with inspected primary
    evidence.
  - Identify donor, expression host, tag, mutation/truncation and assay conditions.
  - Separate negative assays, genetic requirement, extract activity, purified turnover
    and structural models.
- action_id: resolve-shuttle-membrane-transfer
  description: Inspect exact primary assays and experimental constructs; refine source-limited
    assertions while preserving archived originals. Do not infer uncharacterized membrane
    transfer or native activity from structural models.
  finding_ids:
  - shuttle-membrane-transfer
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/carnitine-shuttle.yaml
    role: maintained pathway record
  acceptance_checks:
  - Resolve the exact enzyme/substrate or compartment question with inspected primary
    evidence.
  - Identify donor, expression host, tag, mutation/truncation and assay conditions.
  - Separate negative assays, genetic requirement, extract activity, purified turnover
    and structural models.
limitations:
- Agent self-review, not independent or human approval.
- Some primary methods remain unavailable; only recorded reading scopes are claimed.
- Exact S288C experimental allele equivalence and membrane topology are not universally
  established.
- Crc1 transport uses a generic issued GO function specialized to acetylcarnitine;
  compartment occurrences are distinguished in edge descriptions.
- The current KGX export omits the separate native coefficient field. Native YAML
  and SVG diagrams retain declared coefficients; numeric source assertions remain
  in exported evidence. A guarded technical correction is prepared but not applied.
  Export agreement here covers endpoints, predicates, descriptions, evidence, references
  and qualifiers, not a numeric coefficient column.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. Verify44 material roles
  and9 protein mappings; add Crc1 exchange and CAT2 isoform scope, narrow YAT1 localization,
  remove the disputed YAT2 connection and preserve Bna1 protonation and construct
  limits.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
native_verdict: evidence_limited
```
