# Scientific successor review of glutaryl-CoA degradation

- Review: 20261215T011152Z-glutaryl-primary-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T01:11:45.802689Z
- Finished UTC: 2026-12-15T01:11:52.320725Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 82-edge graph gains wild-type Geobacter catalytic and cofactor evidence on two existing edges. The separate Desulfococcus physiological acceptor and historical kinetic provenance remain unresolved; mutant behavior is not transferred to either wild-type enzyme.

## Scope And Provenance

Complete current microbial record and generated projection; source-specific followup and explicit predecessor finding reassessment.

Selection: One exact record from the thirteen applied primary-evidence followups.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 825efba96231630de7b4173074d13bceb224ada7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY-5177 | data/pathways/glutaryl-coa-degradation.yaml | maintained | glutaryl-CoA degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:PWY-5177 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just sssom-export | passed | True | MetaCyc:PWY-5177 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/kgx | passed | True | MetaCyc:PWY-5177 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just lint | passed | True | MetaCyc:PWY-5177 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just validate-strict | passed | True | MetaCyc:PWY-5177 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY-5177 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY-5177 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY-5177 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just validate | passed | True | MetaCyc:PWY-5177 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just test | passed | True | MetaCyc:PWY-5177 | 8344 passed, 3 skipped, 22 warnings in 2449.30s (0:40:49) |
| git diff --check | passed | True | MetaCyc:PWY-5177 | No whitespace errors. |

## Scientific And Domain Assessments

### Current microbial pathway and source-scoped causal representation

graph: supported. Targets: MetaCyc:PWY-5177.

The 82-edge graph gains wild-type Geobacter catalytic and cofactor evidence on two existing edges. The separate Desulfococcus physiological acceptor and historical kinetic provenance remain unresolved; mutant behavior is not transferred to either wild-type enzyme.

### Followup experiments, identity and preparation limits

evidence: supported. Targets: MetaCyc:PWY-5177.

Wild-type Geobacter controls in the 2011 original strengthen two existing catalytic/cofactor edges. Mutant nondecarboxylating behavior is not transferred to the wild type or to the separate Desulfococcus enzyme.

### Finding disposition and remaining scientific limits

completeness: concern. Targets: MetaCyc:PWY-5177.

Continue both physiological-acceptor and historical-kinetic-provenance findings. The new study does not resolve the Desulfococcus acceptor, historical units, or preparation identity.

### Native and generated agreement

representation: supported. Targets: MetaCyc:PWY-5177.

Complete final projection reading and all target edge comparisons preserve the current biological assertions and their qualifications.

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
| native | Complete native MetaCyc/EcoCyc objects; exact Rhea and pinned ChEBI; native-reading-receipt.json; native-role-check.json; formal-chemistry-check.json | supports | Historical observation preserved from predecessor 20261213T111722Z-glutaryl-microbes-causal-graph: All 26 native material coefficients and seven explicit assembly coefficients match complete source XML. Two assemblies retain unspecified coefficients. Four exact shared intermediates connect both independently cited reaction sides. Generic ETF classes prevent a complete independent elemental/charge balance; the composite reaction is not another sequential pathway step. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| identity | Exact native participants and source-specific identity records; gene-reading-receipt.json; protein-reading-receipt.json; new-protein-reading-receipt.json; taxonomy-reading-receipt.json | supports | Historical observation preserved from predecessor 20261213T111722Z-glutaryl-microbes-causal-graph: The original taxonomy SQLite was rehashed and eight exact selected taxon rows retained as an explicitly derived projection. Q39TX0 identifies G. metallireducens Gmet 2075/BamM; unreviewed UniProt annotations provide identity, while primary experiments support catalysis. K172/KT2440 sequence and historical complex-strain discrepancies remain explicit. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| primary | PMID:19395484; PMID:25223645; PMID:29844506; DOI:10.1021/bi100317m.s001; Source-specific primary reading receipts; original and derived evidence files | supports | Historical observation preserved from predecessor 20261213T111722Z-glutaryl-microbes-causal-graph: The 2009 native/recombinant BamM and nondecarboxylating Desulfococcus enzyme experiments use distinct preparations and ferrocenium assays. The 2014 original Wiley PDF establishes BamM reduction of separately purified tagged BamOP ETF, incomplete FAD occupancy and failed copurification. It does not establish a stable BamMOP complex, channeling or universal cofactor occupancy. The 2018 KT2440 growth study supports an alternative glutarate route without assigning purified GDH kinetics. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| boundaries | Selected primary acquisition, complete-original recovery and reviewed evidence limits; historical-source-gaps.json; preview-curation.json; source-specific reading receipts | supports | Historical observation preserved from predecessor 20261213T111722Z-glutaryl-microbes-causal-graph: The physiological electron acceptor and exact catalyst assignment to the nondecarboxylating first member reaction remain unresolved. C3UVB0 historical25 µM/11 mmol kinetic annotations conflict with the inspected 2009 52 ± 5 µM/11 ± 1 µmol values; only the 2010 supplement was obtained, so its main-paper provenance cannot be repaired by assumption. Generic ETF chemistry and unmeasured sodium coupling remain unexpanded. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| projection | data/pathways/glutaryl-coa-degradation.yaml; pages/records/MetaCyc_PWY-5177.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Historical observation preserved from predecessor 20261213T111722Z-glutaryl-microbes-causal-graph: Complete target and generated semantic projection read; all 82 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/glutaryl-microbes-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Historical observation preserved from predecessor 20261213T111722Z-glutaryl-microbes-causal-graph: Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| current-native | data/pathways/glutaryl-coa-degradation.yaml; Complete applied native record, including all participants, reactions, edge evidence, source references and qualifiers. | supports | The current record has 82 edges and 62 references. Exact final inputs were inspected; new claims retain the source and preparation limits documented in the current curation report. |
| current-followup | research/causal_graphs/2026-12-10/final-primary-followups-curation.json; The glutaryl record, exact source-specific candidate and primary-evidence bindings; corresponding native edge and nested-mechanism evidence locators. | supports | Wild-type Geobacter controls in the 2011 original strengthen two existing catalytic/cofactor edges. Mutant nondecarboxylating behavior is not transferred to the wild type or to the separate Desulfococcus enzyme. |
| current-projection | Final generated page and KGX export for MetaCyc:PWY-5177; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/final-output-checks.json | supports | The full candidate projection and all final residual changes and new history were read. Final edge endpoints, predicates, coefficients, references, evidence and qualifiers agree with the native record. |
| predecessor-lineage | reviews/structured/20261213T111722Z-glutaryl-microbes-causal-graph/review.yaml; Exact immutable predecessor and its linked finding history. | context_only | Continue both physiological-acceptor and historical-kinetic-provenance findings. The new study does not resolve the Desulfococcus acceptor, historical units, or preparation identity. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The physiological electron acceptor and exact catalyst assignment to the nondecarboxylating first member reaction remain unresolved. C3UVB0 historical25 µM/11 mmol kinetic annotations conflict with the inspected 2009 52 ± 5 µM/11 ± 1 µmol values; only the 2010 supplement was obtained, so its main-paper provenance cannot be repaired by assumption. Generic ETF chemistry and unmeasured sodium coupling remain unexpanded.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- Inherited evidence entries retain their original inspection dates and describe predecessor observations. Current native and followup entries identify the changed representation; historical counts and access statements are not asserted as current facts.
- Continue both physiological-acceptor and historical-kinetic-provenance findings. The new study does not resolve the Desulfococcus acceptor, historical units, or preparation identity.
- The native correction and fresh full verification precede this assessment. This document does not establish independent approval or completion of the entire corpus.
- Saved review files still require complete reading before checkpoint finalization.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T011152Z-glutaryl-primary-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of glutaryl-CoA degradation
started_at: '2026-12-15T01:11:45.802689Z'
finished_at: '2026-12-15T01:11:52.320725Z'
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
summary: The 82-edge graph gains wild-type Geobacter catalytic and cofactor evidence
  on two existing edges. The separate Desulfococcus physiological acceptor and historical
  kinetic provenance remain unresolved; mutant behavior is not transferred to either
  wild-type enzyme.
source:
  git_revision: 825efba96231630de7b4173074d13bceb224ada7
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: db56ff7ab31244928e68075cc7f43fbff4e1bae2a436459ab84ed878b4e26fac
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 9e62dcdfb3e1d9453bceecf37abbf5e9d9eeaab5582d6b8e05226c0aea42ea7e
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: d17d8449012eff692edff30ac44decb859bca9e4b961d6c96f9fe408e7d5612a
    role: context
  - path: data/pathways/glutaryl-coa-degradation.yaml
    sha256: 787146a2253f12971aa472a6dc3b264dd92a6a9f531df8934c887bec5c9f957d
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 04a914058eed153260c681f4f131cb9aff7063693d7f36b18a4d088b01659ba9
    role: context
  - path: research/causal_graphs/2026-12-10/final-primary-followups-curation.json
    sha256: 799cdff39608e9fae06eb062cb3ef6f364d7fac5f8b9e1cba72dacb225c69eeb
    role: context
  - path: reviews/structured/20261213T111722Z-glutaryl-microbes-causal-graph/review.yaml
    sha256: e8a2a0bf4ddf8fb83e06769391c21e14b767d6e2099637e7e8fd9165b7faafc0
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: 2e45ba21ec5df6232a0675cc4e09e9442fd10abec7185bf55e842a296f2a3a64
    role: context
  - path: src/pathwaymech/reaction_mechanisms.py
    sha256: bb3b43f2ec8d7129f26faae8faeffd2311cda490ad380052c971323de12d26af
    role: context
  - path: src/pathwaymech/schema.py
    sha256: 2cccc606f5e21deacf581271dc542b15f9c46200a2ec5da259815d1a925cb3ed
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 3eef4b6b8ed55f6ed6f021abb4328084d1cc45a408f9d9f9badb2314151668ff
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
  description: Complete current microbial record and generated projection; source-specific
    followup and explicit predecessor finding reassessment.
  selection: One exact record from the thirteen applied primary-evidence followups.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY-5177
checks:
- check_id: gate-1
  name: just render-pages
  command: just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:PWY-5177
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:PWY-5177
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/kgx
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:PWY-5177
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:PWY-5177
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:PWY-5177
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:PWY-5177
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:PWY-5177
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:PWY-5177
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:PWY-5177
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8344 passed, 3 skipped, 22 warnings in 2449.30s (0:40:49)
  target_ids:
  - MetaCyc:PWY-5177
- check_id: diff-check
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
  summary: 'Historical observation preserved from predecessor 20261213T111722Z-glutaryl-microbes-causal-graph:
    All 26 native material coefficients and seven explicit assembly coefficients match
    complete source XML. Two assemblies retain unspecified coefficients. Four exact
    shared intermediates connect both independently cited reaction sides. Generic
    ETF classes prevent a complete independent elemental/charge balance; the composite
    reaction is not another sequential pathway step. The current followup assessment
    below supersedes any changed source availability, counts or mechanistic scope.'
  accessed_at: '2026-12-13T11:17:22Z'
  support: supports
- evidence_id: identity
  kind: record_content
  reference: Exact native participants and source-specific identity records
  locator: gene-reading-receipt.json; protein-reading-receipt.json; new-protein-reading-receipt.json;
    taxonomy-reading-receipt.json
  summary: 'Historical observation preserved from predecessor 20261213T111722Z-glutaryl-microbes-causal-graph:
    The original taxonomy SQLite was rehashed and eight exact selected taxon rows
    retained as an explicitly derived projection. Q39TX0 identifies G. metallireducens
    Gmet 2075/BamM; unreviewed UniProt annotations provide identity, while primary
    experiments support catalysis. K172/KT2440 sequence and historical complex-strain
    discrepancies remain explicit. The current followup assessment below supersedes
    any changed source availability, counts or mechanistic scope.'
  accessed_at: '2026-12-13T11:17:22Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:19395484; PMID:25223645; PMID:29844506; DOI:10.1021/bi100317m.s001
  locator: Source-specific primary reading receipts; original and derived evidence
    files
  summary: 'Historical observation preserved from predecessor 20261213T111722Z-glutaryl-microbes-causal-graph:
    The 2009 native/recombinant BamM and nondecarboxylating Desulfococcus enzyme experiments
    use distinct preparations and ferrocenium assays. The 2014 original Wiley PDF
    establishes BamM reduction of separately purified tagged BamOP ETF, incomplete
    FAD occupancy and failed copurification. It does not establish a stable BamMOP
    complex, channeling or universal cofactor occupancy. The 2018 KT2440 growth study
    supports an alternative glutarate route without assigning purified GDH kinetics.
    The current followup assessment below supersedes any changed source availability,
    counts or mechanistic scope.'
  accessed_at: '2026-12-13T11:17:22Z'
  support: supports
- evidence_id: boundaries
  kind: search
  reference: Selected primary acquisition, complete-original recovery and reviewed
    evidence limits
  locator: historical-source-gaps.json; preview-curation.json; source-specific reading
    receipts
  summary: 'Historical observation preserved from predecessor 20261213T111722Z-glutaryl-microbes-causal-graph:
    The physiological electron acceptor and exact catalyst assignment to the nondecarboxylating
    first member reaction remain unresolved. C3UVB0 historical25 µM/11 mmol kinetic
    annotations conflict with the inspected 2009 52 ± 5 µM/11 ± 1 µmol values; only
    the 2010 supplement was obtained, so its main-paper provenance cannot be repaired
    by assumption. Generic ETF chemistry and unmeasured sodium coupling remain unexpanded.
    The current followup assessment below supersedes any changed source availability,
    counts or mechanistic scope.'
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
  summary: 'Historical observation preserved from predecessor 20261213T111722Z-glutaryl-microbes-causal-graph:
    Complete target and generated semantic projection read; all 82 KGX edges compared
    against maintained endpoints, evidence arrays and construct qualifiers. The current
    followup assessment below supersedes any changed source availability, counts or
    mechanistic scope.'
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/glutaryl-microbes-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-13T11:17:22Z'
  support: supports
  summary: 'Historical observation preserved from predecessor 20261213T111722Z-glutaryl-microbes-causal-graph:
    Selected evidence files and truthful provenance are retained. A pending Drive
    publication is not claimed as shared availability. The current followup assessment
    below supersedes any changed source availability, counts or mechanistic scope.'
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
- evidence_id: current-native
  kind: record_content
  reference: data/pathways/glutaryl-coa-degradation.yaml
  locator: Complete applied native record, including all participants, reactions,
    edge evidence, source references and qualifiers.
  accessed_at: '2026-12-15T01:11:52.320725Z'
  support: supports
  snapshot_sha256: 787146a2253f12971aa472a6dc3b264dd92a6a9f531df8934c887bec5c9f957d
  summary: The current record has 82 edges and 62 references. Exact final inputs were
    inspected; new claims retain the source and preparation limits documented in the
    current curation report.
- evidence_id: current-followup
  kind: record_content
  reference: research/causal_graphs/2026-12-10/final-primary-followups-curation.json
  locator: The glutaryl record, exact source-specific candidate and primary-evidence
    bindings; corresponding native edge and nested-mechanism evidence locators.
  accessed_at: '2026-12-15T01:11:52.320725Z'
  support: supports
  snapshot_sha256: 799cdff39608e9fae06eb062cb3ef6f364d7fac5f8b9e1cba72dacb225c69eeb
  summary: Wild-type Geobacter controls in the 2011 original strengthen two existing
    catalytic/cofactor edges. Mutant nondecarboxylating behavior is not transferred
    to the wild type or to the separate Desulfococcus enzyme.
- evidence_id: current-projection
  kind: record_content
  reference: Final generated page and KGX export for MetaCyc:PWY-5177
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/final-output-checks.json
  accessed_at: '2026-12-15T01:11:52.320725Z'
  support: supports
  summary: The full candidate projection and all final residual changes and new history
    were read. Final edge endpoints, predicates, coefficients, references, evidence
    and qualifiers agree with the native record.
- evidence_id: predecessor-lineage
  kind: record_content
  reference: reviews/structured/20261213T111722Z-glutaryl-microbes-causal-graph/review.yaml
  locator: Exact immutable predecessor and its linked finding history.
  accessed_at: '2026-12-15T01:11:52.320725Z'
  support: context_only
  snapshot_sha256: e8a2a0bf4ddf8fb83e06769391c21e14b767d6e2099637e7e8fd9165b7faafc0
  summary: Continue both physiological-acceptor and historical-kinetic-provenance
    findings. The new study does not resolve the Desulfococcus acceptor, historical
    units, or preparation identity.
assessments:
- assessment_id: current-scope
  area: graph
  topic: Current microbial pathway and source-scoped causal representation
  outcome: supported
  summary: The 82-edge graph gains wild-type Geobacter catalytic and cofactor evidence
    on two existing edges. The separate Desulfococcus physiological acceptor and historical
    kinetic provenance remain unresolved; mutant behavior is not transferred to either
    wild-type enzyme.
  target_ids:
  - MetaCyc:PWY-5177
  evidence_ids:
  - current-native
  - current-followup
  - predecessor-lineage
- assessment_id: current-evidence
  area: evidence
  topic: Followup experiments, identity and preparation limits
  outcome: supported
  summary: Wild-type Geobacter controls in the 2011 original strengthen two existing
    catalytic/cofactor edges. Mutant nondecarboxylating behavior is not transferred
    to the wild type or to the separate Desulfococcus enzyme.
  target_ids:
  - MetaCyc:PWY-5177
  evidence_ids:
  - current-followup
  - current-native
- assessment_id: remaining-scope
  area: completeness
  topic: Finding disposition and remaining scientific limits
  outcome: concern
  summary: Continue both physiological-acceptor and historical-kinetic-provenance
    findings. The new study does not resolve the Desulfococcus acceptor, historical
    units, or preparation identity.
  target_ids:
  - MetaCyc:PWY-5177
  evidence_ids:
  - current-followup
  - predecessor-lineage
  - current-native
- assessment_id: current-projection
  area: representation
  topic: Native and generated agreement
  outcome: supported
  summary: Complete final projection reading and all target edge comparisons preserve
    the current biological assertions and their qualifications.
  target_ids:
  - MetaCyc:PWY-5177
  evidence_ids:
  - current-projection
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
  - current-native
  - current-followup
  - predecessor-lineage
  normalization_reason: Retained source provenance cannot substitute for exact experimental
    support.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/glutaryl-coa-degradation.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261213T111722Z-glutaryl-microbes-causal-graph
    finding_id: physiological-acceptor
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
  - current-native
  - current-followup
  - predecessor-lineage
  normalization_reason: Retained source provenance cannot substitute for exact experimental
    support.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/glutaryl-coa-degradation.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261213T111722Z-glutaryl-microbes-causal-graph
    finding_id: kinetic-provenance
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
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- Inherited evidence entries retain their original inspection dates and describe predecessor
  observations. Current native and followup entries identify the changed representation;
  historical counts and access statements are not asserted as current facts.
- Continue both physiological-acceptor and historical-kinetic-provenance findings.
  The new study does not resolve the Desulfococcus acceptor, historical units, or
  preparation identity.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261213T111722Z-glutaryl-microbes-causal-graph
  relationship: Scientific successor retaining every prior finding and its exact lineage.
notes:
- The native correction and fresh full verification precede this assessment. This
  document does not establish independent approval or completion of the entire corpus.
- Saved review files still require complete reading before checkpoint finalization.
```
