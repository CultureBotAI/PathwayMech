# Scientific self-review of glutaryl-CoA degradation

- Review: 20261213T111722Z-glutaryl-microbes-causal-graph
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-13T11:17:17Z
- Finished UTC: 2026-12-13T11:17:22Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

82 edges strengthen glutaryl-CoA stoichiometry, exact intermediate handoffs and BamM experimental scope; physiological-acceptor and historical kinetic gaps remain.

## Scope And Provenance

Complete selected microbial pathway and generated projection, with bidirectional source coverage assessment.

Selection: One exact target from the frozen 285-record corpus.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base eda0f7cf6d1fce6761e85ca786f2189b6a46eac6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-5177 | data/pathways/glutaryl-coa-degradation.yaml | maintained | glutaryl-CoA degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just validate-strict | passed | True | MetaCyc:PWY-5177 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-5177 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-5177 | Repository-wide gate exited0; scientific claims assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-5177 | Repository-wide gate exited0; scientific claims assessed separately. |
| just validate | passed | True | MetaCyc:PWY-5177 | Repository-wide gate exited0; scientific claims assessed separately. |
| just test | passed | True | MetaCyc:PWY-5177 | ========== 8291 passed, 3 skipped, 12 warnings in 2782.80s (0:46:22) =========== |
| just lint | passed | True | MetaCyc:PWY-5177 | All checks passed. |
| just render-pages | passed | True | MetaCyc:PWY-5177 | All 285 records rendered; the complete selected component/evidence projection was read. |
| just sssom-export | passed | True | MetaCyc:PWY-5177 | Original target mappings and all other parsed export rows remain unchanged. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch89/kgx | passed | True | MetaCyc:PWY-5177 | All 82 target edges preserve native endpoints, predicates, descriptions, evidence and qualifiers. |
| git diff --check | passed | True | MetaCyc:PWY-5177 | No whitespace errors. |

## Scientific And Domain Assessments

### Pathway, protein and preparation identity

identity: supported. Targets: MetaCyc:PWY-5177.

The original taxonomy SQLite was rehashed and eight exact selected taxon rows retained as an explicitly derived projection. Q39TX0 identifies G. metallireducens Gmet 2075/BamM; unreviewed UniProt annotations provide identity, while primary experiments support catalysis. K172/KT2440 sequence and historical complex-strain discrepancies remain explicit.

### Directed material chemistry

graph: unknown. Targets: MetaCyc:PWY-5177.

All 26 native material coefficients and seven explicit assembly coefficients match complete source XML. Two assemblies retain unspecified coefficients. Four exact shared intermediates connect both independently cited reaction sides. Generic ETF classes prevent a complete independent elemental/charge balance; the composite reaction is not another sequential pathway step.

### Causal predicates and experimental scope

evidence: supported. Targets: MetaCyc:PWY-5177.

The 2009 native/recombinant BamM and nondecarboxylating Desulfococcus enzyme experiments use distinct preparations and ferrocenium assays. The 2014 original Wiley PDF establishes BamM reduction of separately purified tagged BamOP ETF, incomplete FAD occupancy and failed copurification. It does not establish a stable BamMOP complex, channeling or universal cofactor occupancy. The 2018 KT2440 growth study supports an alternative glutarate route without assigning purified GDH kinetics.

### Graph and source coverage

completeness: supported. Targets: MetaCyc:PWY-5177.

All 82 edges retain local endpoints and traceable source evidence. Original graph facts are preserved or explicitly narrowed, and current reference hashes match selected objects. This distinguishes source coverage from direct experimental support.

### Remaining scientific and source limits

evidence: unknown. Targets: MetaCyc:PWY-5177.

The physiological electron acceptor and exact catalyst assignment to the nondecarboxylating first member reaction remain unresolved. C3UVB0 historical25 µM/11 mmol kinetic annotations conflict with the inspected 2009 52 ± 5 µM/11 ± 1 µmol values; only the 2010 supplement was obtained, so its main-paper provenance cannot be repaired by assumption. Generic ETF chemistry and unmeasured sodium coupling remain unexpanded.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-5177.

The selected generated components and graph export preserve the curated biological and experimental scope.

## Findings

### physiological-acceptor: Nondecarboxylating member reaction lacks exact physiological support

major / open / confirmed; issue key: glutaryl-20261212-physiological-acceptor.

The source first-member equation uses generic ETF classes, while the inspected nondecarboxylating enzyme experiment uses ferrocenium. The separate BamM composite/ETF experiment cannot identify the physiological partner or justify transferring a catalyst assignment to that member.

### kinetic-provenance: Historical kinetic units and preparation identity conflict

major / open / confirmed; issue key: glutaryl-20261212-kinetic-provenance.

C3UVB0 annotations of25 µM and11 mmol/min/mg conflict with the inspected 2009 Km 52 ± 5 µM and Vmax 11 ± 1 µmol/min/mg. The 2010 main paper was not available; its supplement cannot resolve the historical preparation/unit provenance.

## Recommended Actions And Acceptance Checks

### resolve-physiological-acceptor

Inspect direct nondecarboxylating enzyme/physiological-partner experiments and source exact protein identities; add only supported member-specific catalytic and acceptor relations.

- Retain inspected original source, exact preparation and evidence locator.
- Write supported changes through native history and save a successor scientific review.

### resolve-kinetic-provenance

Obtain and inspect the 2010 primary Methods/Results and trace the historical annotation before correcting any kinetic value, unit or preparation assignment.

- Retain inspected original source, exact preparation and evidence locator.
- Write supported changes through native history and save a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Complete native MetaCyc/EcoCyc objects; exact Rhea and pinned ChEBI; native-reading-receipt.json; native-role-check.json; formal-chemistry-check.json | supports | All 26 native material coefficients and seven explicit assembly coefficients match complete source XML. Two assemblies retain unspecified coefficients. Four exact shared intermediates connect both independently cited reaction sides. Generic ETF classes prevent a complete independent elemental/charge balance; the composite reaction is not another sequential pathway step. |
| identity | Exact native participants and source-specific identity records; gene-reading-receipt.json; protein-reading-receipt.json; new-protein-reading-receipt.json; taxonomy-reading-receipt.json | supports | The original taxonomy SQLite was rehashed and eight exact selected taxon rows retained as an explicitly derived projection. Q39TX0 identifies G. metallireducens Gmet 2075/BamM; unreviewed UniProt annotations provide identity, while primary experiments support catalysis. K172/KT2440 sequence and historical complex-strain discrepancies remain explicit. |
| primary | PMID:19395484; PMID:25223645; PMID:29844506; DOI:10.1021/bi100317m.s001; Source-specific primary reading receipts; original and derived evidence files | supports | The 2009 native/recombinant BamM and nondecarboxylating Desulfococcus enzyme experiments use distinct preparations and ferrocenium assays. The 2014 original Wiley PDF establishes BamM reduction of separately purified tagged BamOP ETF, incomplete FAD occupancy and failed copurification. It does not establish a stable BamMOP complex, channeling or universal cofactor occupancy. The 2018 KT2440 growth study supports an alternative glutarate route without assigning purified GDH kinetics. |
| boundaries | Selected primary acquisition, complete-original recovery and reviewed evidence limits; historical-source-gaps.json; preview-curation.json; source-specific reading receipts | supports | The physiological electron acceptor and exact catalyst assignment to the nondecarboxylating first member reaction remain unresolved. C3UVB0 historical25 µM/11 mmol kinetic annotations conflict with the inspected 2009 52 ± 5 µM/11 ± 1 µmol values; only the 2010 supplement was obtained, so its main-paper provenance cannot be repaired by assumption. Generic ETF chemistry and unmeasured sodium coupling remain unexpanded. |
| projection | data/pathways/glutaryl-coa-degradation.yaml; pages/records/MetaCyc_PWY-5177.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Complete target and generated semantic projection read; all 82 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/glutaryl-microbes-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The physiological electron acceptor and exact catalyst assignment to the nondecarboxylating first member reaction remain unresolved. C3UVB0 historical25 µM/11 mmol kinetic annotations conflict with the inspected 2009 52 ± 5 µM/11 ± 1 µmol values; only the 2010 supplement was obtained, so its main-paper provenance cannot be repaired by assumption. Generic ETF chemistry and unmeasured sodium coupling remain unexpanded.
- Agent self-review only; maintained application, required gates and full suite precede final saved review.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. A subsequent description-only correction clarified AtoB and YdiF source-access scope, with fresh generated-projection reading and all required gates passing after the correction. All134 edges retain exact local endpoints. Acetoacetate regulation now targets verified structural genes or enzyme-specific activities, with complete issuing authority originals. Glutaryl-CoA material coefficients, assembly annotations and intermediate handoffs match exact sources; BamM composite evidence is distinct from nondecarboxylating-member support. Source-specific receipts preserve original, derived and partial-primary reading scopes, incomplete cofactor occupancy and unresolved physiological/kinetic claims.
- Explicit reaction-coverage and experimental limitations remain open scientific work; a passing bounded assessment does not establish the corpus goal.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261213T111722Z-glutaryl-microbes-causal-graph
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific self-review of glutaryl-CoA degradation
started_at: '2026-12-13T11:17:17Z'
finished_at: '2026-12-13T11:17:22Z'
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
summary: 82 edges strengthen glutaryl-CoA stoichiometry, exact intermediate handoffs
  and BamM experimental scope; physiological-acceptor and historical kinetic gaps
  remain.
source:
  git_revision: eda0f7cf6d1fce6761e85ca786f2189b6a46eac6
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 496a7f9ef88e99a8a5eac8f1604faaae9849b75210e8b45974537d26ff16a694
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: aeb1b1afa69d64ffcbcf10f0ac953d09f1f9501261ccd5ad7cc464d7af5c71a5
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 2bc418432f0af6454951ba766f7ec53bc454ca66a9e3177f69a0823f9ddffcec
    role: context
  - path: data/pathways/glutaryl-coa-degradation.yaml
    sha256: e0c7fe774c6cb4192a4d9dfdccbbb7c43c93c53124ada8425b843ea0a3837aec
    role: target
  - path: research/causal_graphs/2026-12-10/eighty-ninth-batch-authority-additions.json
    sha256: 458fe62326a843e2f429098608735aaf7a4117f30f29b94aaa80f01bbe86e81d
    role: context
  - path: research/causal_graphs/2026-12-10/glutaryl-microbes-sources.json
    sha256: ca746e7975360fd82961bcd56d158e102970d139491ac882b482ce4a449f6b73
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 46b16aba7e33cce89083077f64403769e6d2a890d58d269dca3dd79eb4829f9d
    role: context
targets:
- target_id: MetaCyc:PWY-5177
  path: data/pathways/glutaryl-coa-degradation.yaml
  label: glutaryl-CoA degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/glutaryl-coa-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete selected microbial pathway and generated projection, with
    bidirectional source coverage assessment.
  selection: One exact target from the frozen 285-record corpus.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-5177
checks:
- check_id: gate-1
  name: just validate-strict
  command: UV_CACHE_DIR=.temp/uv-cache just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5177
- check_id: gate-2
  name: just check-identifiers
  command: UV_CACHE_DIR=.temp/uv-cache just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5177
- check_id: gate-3
  name: just validate-history
  command: UV_CACHE_DIR=.temp/uv-cache just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5177
- check_id: gate-4
  name: just check-pages
  command: UV_CACHE_DIR=.temp/uv-cache just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5177
- check_id: gate-5
  name: just validate
  command: UV_CACHE_DIR=.temp/uv-cache just validate
  status: passed
  required: true
  exit_code: 0
  summary: Repository-wide gate exited0; scientific claims assessed separately.
  target_ids:
  - MetaCyc:PWY-5177
- check_id: gate-6
  name: just test
  command: UV_CACHE_DIR=.temp/uv-cache just test
  status: passed
  required: true
  exit_code: 0
  summary: ========== 8291 passed, 3 skipped, 12 warnings in 2782.80s (0:46:22) ===========
  target_ids:
  - MetaCyc:PWY-5177
- check_id: gate-7
  name: just lint
  command: UV_CACHE_DIR=.temp/uv-cache just lint
  status: passed
  required: true
  exit_code: 0
  summary: All checks passed.
  target_ids:
  - MetaCyc:PWY-5177
- check_id: gate-8
  name: just render-pages
  command: UV_CACHE_DIR=.temp/uv-cache just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 285 records rendered; the complete selected component/evidence projection
    was read.
  target_ids:
  - MetaCyc:PWY-5177
- check_id: gate-9
  name: just sssom-export
  command: UV_CACHE_DIR=.temp/uv-cache just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Original target mappings and all other parsed export rows remain unchanged.
  target_ids:
  - MetaCyc:PWY-5177
- check_id: gate-10
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch89/kgx
  command: UV_CACHE_DIR=.temp/uv-cache just kgx-export --output-dir .temp/causal-graphs-2026-12-10/batch89/kgx
  status: passed
  required: true
  exit_code: 0
  summary: All 82 target edges preserve native endpoints, predicates, descriptions,
    evidence and qualifiers.
  target_ids:
  - MetaCyc:PWY-5177
- check_id: gate-11
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY-5177
evidence:
- evidence_id: native
  kind: database
  reference: Complete native MetaCyc/EcoCyc objects; exact Rhea and pinned ChEBI
  locator: native-reading-receipt.json; native-role-check.json; formal-chemistry-check.json
  summary: All 26 native material coefficients and seven explicit assembly coefficients
    match complete source XML. Two assemblies retain unspecified coefficients. Four
    exact shared intermediates connect both independently cited reaction sides. Generic
    ETF classes prevent a complete independent elemental/charge balance; the composite
    reaction is not another sequential pathway step.
  accessed_at: '2026-12-13T11:17:22Z'
  support: supports
- evidence_id: identity
  kind: record_content
  reference: Exact native participants and source-specific identity records
  locator: gene-reading-receipt.json; protein-reading-receipt.json; new-protein-reading-receipt.json;
    taxonomy-reading-receipt.json
  summary: The original taxonomy SQLite was rehashed and eight exact selected taxon
    rows retained as an explicitly derived projection. Q39TX0 identifies G. metallireducens
    Gmet 2075/BamM; unreviewed UniProt annotations provide identity, while primary
    experiments support catalysis. K172/KT2440 sequence and historical complex-strain
    discrepancies remain explicit.
  accessed_at: '2026-12-13T11:17:22Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:19395484; PMID:25223645; PMID:29844506; DOI:10.1021/bi100317m.s001
  locator: Source-specific primary reading receipts; original and derived evidence
    files
  summary: The 2009 native/recombinant BamM and nondecarboxylating Desulfococcus enzyme
    experiments use distinct preparations and ferrocenium assays. The 2014 original
    Wiley PDF establishes BamM reduction of separately purified tagged BamOP ETF,
    incomplete FAD occupancy and failed copurification. It does not establish a stable
    BamMOP complex, channeling or universal cofactor occupancy. The 2018 KT2440 growth
    study supports an alternative glutarate route without assigning purified GDH kinetics.
  accessed_at: '2026-12-13T11:17:22Z'
  support: supports
- evidence_id: boundaries
  kind: search
  reference: Selected primary acquisition, complete-original recovery and reviewed
    evidence limits
  locator: historical-source-gaps.json; preview-curation.json; source-specific reading
    receipts
  summary: The physiological electron acceptor and exact catalyst assignment to the
    nondecarboxylating first member reaction remain unresolved. C3UVB0 historical25
    µM/11 mmol kinetic annotations conflict with the inspected 2009 52 ± 5 µM/11 ±
    1 µmol values; only the 2010 supplement was obtained, so its main-paper provenance
    cannot be repaired by assumption. Generic ETF chemistry and unmeasured sodium
    coupling remain unexpanded.
  search_scope: Exact selected pathway claims and named primary leads; local recovery
    included hidden and ignored files. Selected-file mismatch is not global absence.
  accessed_at: '2026-12-13T11:17:22Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/glutaryl-coa-degradation.yaml; pages/records/MetaCyc_PWY-5177.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-13T11:17:22Z'
  support: supports
  summary: Complete target and generated semantic projection read; all 82 KGX edges
    compared against maintained endpoints, evidence arrays and construct qualifiers.
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/glutaryl-microbes-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-13T11:17:22Z'
  support: supports
  summary: Selected evidence files and truthful provenance are retained. A pending
    Drive publication is not claimed as shared availability.
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
assessments:
- assessment_id: identity
  area: identity
  topic: Pathway, protein and preparation identity
  outcome: supported
  summary: The original taxonomy SQLite was rehashed and eight exact selected taxon
    rows retained as an explicitly derived projection. Q39TX0 identifies G. metallireducens
    Gmet 2075/BamM; unreviewed UniProt annotations provide identity, while primary
    experiments support catalysis. K172/KT2440 sequence and historical complex-strain
    discrepancies remain explicit.
  evidence_ids:
  - identity
  - primary
  target_ids:
  - MetaCyc:PWY-5177
- assessment_id: material
  area: graph
  topic: Directed material chemistry
  outcome: unknown
  summary: All 26 native material coefficients and seven explicit assembly coefficients
    match complete source XML. Two assemblies retain unspecified coefficients. Four
    exact shared intermediates connect both independently cited reaction sides. Generic
    ETF classes prevent a complete independent elemental/charge balance; the composite
    reaction is not another sequential pathway step.
  evidence_ids:
  - native
  target_ids:
  - MetaCyc:PWY-5177
- assessment_id: causality
  area: evidence
  topic: Causal predicates and experimental scope
  outcome: supported
  summary: The 2009 native/recombinant BamM and nondecarboxylating Desulfococcus enzyme
    experiments use distinct preparations and ferrocenium assays. The 2014 original
    Wiley PDF establishes BamM reduction of separately purified tagged BamOP ETF,
    incomplete FAD occupancy and failed copurification. It does not establish a stable
    BamMOP complex, channeling or universal cofactor occupancy. The 2018 KT2440 growth
    study supports an alternative glutarate route without assigning purified GDH kinetics.
  evidence_ids:
  - primary
  - identity
  target_ids:
  - MetaCyc:PWY-5177
- assessment_id: coverage
  area: completeness
  topic: Graph and source coverage
  outcome: supported
  summary: All 82 edges retain local endpoints and traceable source evidence. Original
    graph facts are preserved or explicitly narrowed, and current reference hashes
    match selected objects. This distinguishes source coverage from direct experimental
    support.
  evidence_ids:
  - native
  - identity
  - primary
  - boundaries
  dimensions:
  - name: taxon_condition
    value: The original taxonomy SQLite was rehashed and eight exact selected taxon
      rows retained as an explicitly derived projection. Q39TX0 identifies G. metallireducens
      Gmet 2075/BamM; unreviewed UniProt annotations provide identity, while primary
      experiments support catalysis. K172/KT2440 sequence and historical complex-strain
      discrepancies remain explicit.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: source_object
    value: The physiological electron acceptor and exact catalyst assignment to the
      nondecarboxylating first member reaction remain unresolved. C3UVB0 historical25
      µM/11 mmol kinetic annotations conflict with the inspected 2009 52 ± 5 µM/11
      ± 1 µmol values; only the 2010 supplement was obtained, so its main-paper provenance
      cannot be repaired by assumption. Generic ETF chemistry and unmeasured sodium
      coupling remain unexpanded.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: component_role
    value: All 82 edges retain local endpoints and traceable source evidence. Original
      graph facts are preserved or explicitly narrowed, and current reference hashes
      match selected objects. This distinguishes source coverage from direct experimental
      support.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  - name: evidence_tier
    value: Purified native/recombinant proteins, genetics, structural metadata, database
      assertions and abstracts remain distinct.
    definition: Bounded source and claim scope inspected.
    evidence_ids:
    - native
    - identity
    - primary
    - boundaries
  target_ids:
  - MetaCyc:PWY-5177
- assessment_id: limits
  area: evidence
  topic: Remaining scientific and source limits
  outcome: unknown
  summary: The physiological electron acceptor and exact catalyst assignment to the
    nondecarboxylating first member reaction remain unresolved. C3UVB0 historical25
    µM/11 mmol kinetic annotations conflict with the inspected 2009 52 ± 5 µM/11 ±
    1 µmol values; only the 2010 supplement was obtained, so its main-paper provenance
    cannot be repaired by assumption. Generic ETF chemistry and unmeasured sodium
    coupling remain unexpanded.
  evidence_ids:
  - boundaries
  - primary
  target_ids:
  - MetaCyc:PWY-5177
- assessment_id: projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: The selected generated components and graph export preserve the curated
    biological and experimental scope.
  target_ids:
  - MetaCyc:PWY-5177
  evidence_ids:
  - projection
findings:
- finding_id: physiological-acceptor
  issue_key: glutaryl-20261212-physiological-acceptor
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Nondecarboxylating member reaction lacks exact physiological support
  description: The source first-member equation uses generic ETF classes, while the
    inspected nondecarboxylating enzyme experiment uses ferrocenium. The separate
    BamM composite/ETF experiment cannot identify the physiological partner or justify
    transferring a catalyst assignment to that member.
  target_ids:
  - MetaCyc:PWY-5177
  field_paths:
  - mechanistic_edges
  - references
  evidence_ids:
  - native
  - primary
  - boundaries
  normalization_reason: Retained source provenance cannot substitute for exact experimental
    support.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/glutaryl-coa-degradation.yaml
    role: maintained pathway record
- finding_id: kinetic-provenance
  issue_key: glutaryl-20261212-kinetic-provenance
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Historical kinetic units and preparation identity conflict
  description: C3UVB0 annotations of25 µM and11 mmol/min/mg conflict with the inspected
    2009 Km 52 ± 5 µM and Vmax 11 ± 1 µmol/min/mg. The 2010 main paper was not available;
    its supplement cannot resolve the historical preparation/unit provenance.
  target_ids:
  - MetaCyc:PWY-5177
  field_paths:
  - mechanistic_edges
  - references
  evidence_ids:
  - native
  - primary
  - boundaries
  normalization_reason: Retained source provenance cannot substitute for exact experimental
    support.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/glutaryl-coa-degradation.yaml
    role: maintained pathway record
actions:
- action_id: resolve-physiological-acceptor
  description: Inspect direct nondecarboxylating enzyme/physiological-partner experiments
    and source exact protein identities; add only supported member-specific catalytic
    and acceptor relations.
  finding_ids:
  - physiological-acceptor
  target_ids:
  - MetaCyc:PWY-5177
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/glutaryl-coa-degradation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Retain inspected original source, exact preparation and evidence locator.
  - Write supported changes through native history and save a successor scientific
    review.
- action_id: resolve-kinetic-provenance
  description: Obtain and inspect the 2010 primary Methods/Results and trace the historical
    annotation before correcting any kinetic value, unit or preparation assignment.
  finding_ids:
  - kinetic-provenance
  target_ids:
  - MetaCyc:PWY-5177
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/glutaryl-coa-degradation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Retain inspected original source, exact preparation and evidence locator.
  - Write supported changes through native history and save a successor scientific
    review.
limitations:
- Agent self-review, not independent or human approval.
- The physiological electron acceptor and exact catalyst assignment to the nondecarboxylating
  first member reaction remain unresolved. C3UVB0 historical25 µM/11 mmol kinetic
  annotations conflict with the inspected 2009 52 ± 5 µM/11 ± 1 µmol values; only
  the 2010 supplement was obtained, so its main-paper provenance cannot be repaired
  by assumption. Generic ETF chemistry and unmeasured sodium coupling remain unexpanded.
- Agent self-review only; maintained application, required gates and full suite precede
  final saved review.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
notes:
- No native status promotion is implied; historical reviews remain immutable.
- Both records were held unchanged during the full suite. A subsequent description-only
  correction clarified AtoB and YdiF source-access scope, with fresh generated-projection
  reading and all required gates passing after the correction. All134 edges retain
  exact local endpoints. Acetoacetate regulation now targets verified structural genes
  or enzyme-specific activities, with complete issuing authority originals. Glutaryl-CoA
  material coefficients, assembly annotations and intermediate handoffs match exact
  sources; BamM composite evidence is distinct from nondecarboxylating-member support.
  Source-specific receipts preserve original, derived and partial-primary reading
  scopes, incomplete cofactor occupancy and unresolved physiological/kinetic claims.
- Explicit reaction-coverage and experimental limitations remain open scientific work;
  a passing bounded assessment does not establish the corpus goal.
```
