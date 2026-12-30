# Scientific successor review of ethanol degradation

- Review: 20261215T011152Z-ald3-primary-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T01:11:45.802689Z
- Finished UTC: 2026-12-15T01:11:52.320725Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 69-edge ethanol graph now uses the exact ALD3 construct quotation and original page locator. The supported ALD3 assay remains distinct from the unresolved ALD2 acetaldehyde assignment.

## Scope And Provenance

Complete current microbial record and generated projection; source-specific followup and explicit predecessor finding reassessment.

Selection: One exact record from the thirteen applied primary-evidence followups.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 825efba96231630de7b4173074d13bceb224ada7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-4300 | data/pathways/ethanol-degradation.yaml | maintained | ethanol degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-4300 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-4300 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/kgx | passed | True | gomodel:YeastPathways_PWY3O-4300 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-4300 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-4300 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-4300 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-4300 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-4300 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-4300 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-4300 | 8344 passed, 3 skipped, 22 warnings in 2449.30s (0:40:49) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-4300 | No whitespace errors. |

## Scientific And Domain Assessments

### Current microbial pathway and source-scoped causal representation

graph: supported. Targets: gomodel:YeastPathways_PWY3O-4300.

The 69-edge ethanol graph now uses the exact ALD3 construct quotation and original page locator. The supported ALD3 assay remains distinct from the unresolved ALD2 acetaldehyde assignment.

### Followup experiments, identity and preparation limits

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-4300.

Exact ALD3 construct quotations and locators now accurately represent the inspected source. They support the ALD3 experiment and do not establish the homologous ALD2 substrate assignment.

### Finding disposition and remaining scientific limits

completeness: concern. Targets: gomodel:YeastPathways_PWY3O-4300.

Continue the ALD2 acetaldehyde-specificity finding. Do not count evidence-format correction as new ALD2 enzymology.

### Native and generated agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-4300.

Complete final projection reading and all target edge comparisons preserve the current biological assertions and their qualifications.

## Findings

### ald2-specificity: Resolve ald2 specificity evidence

major / open / confirmed; issue key: ethanol-degradation-20261212-ald2-specificity.

The imported ALD2 assignment has generic aldehyde-dehydrogenase and family-level deletion support. The inspected purified acetaldehyde assay is ALD3, not ALD2. Individual ALD2 acetaldehyde turnover and its physiological contribution remain unresolved.

## Recommended Actions And Acceptance Checks

### resolve-ald2-specificity

Inspect exact enzyme/substrate/cofactor experiments and construct context; retain source assertions in history and refine unsupported individual assignments without inferring missing transport.

- Find primary evidence for each exact enzyme/material pair.
- Distinguish whole-cell genetics, extract activity and purified assays.
- Verify donor, expression host, tag, reaction direction and compartment scope.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | gomodel:YeastPathways_PWY3O-4300; UniProtKB:P52910; UniProtKB:P00331; UniProtKB:P10127; UniProtKB:P47771; UniProtKB:P00330; UniProtKB:P07246; UniProtKB:Q01574; UniProtKB:P38113; UniProtKB:P54114; RHEA:23176; RHEA:25290; RHEA:25294; native-chemistry-reading-receipt.json; protein-reading-receipt.json; gpml-reading-receipt.json; gomodel-reading-receipt.json | supports | Historical observation preserved from predecessor 20261214T001049Z-ethanol-degradation-yeast-causal-graph: The exact archived ethanol model, native chemical/enzymatic assertions and selected UniProt fields were inspected; material balance was independently checked. The added aldehyde-oxidation proton and two corrected diphosphate endpoints are explicit curator corrections. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| primary | https://doi.org/10.1074/jbc.271.46.28953; https://doi.org/10.1002/(SICI)1097-0061(199907)15:10A&lt;829::AID-YEA423&gt;3.0.CO;2-9; https://doi.org/10.1111/j.1567-1364.2011.00760.x; PMID-specific reading receipts and primary-reading-reuse.json; original PDFs/XML and separately identified derived publisher text | supports | Historical observation preserved from predecessor 20261214T001049Z-ethanol-degradation-yeast-causal-graph: ADH deletion physiology, purified ALD3 and isozyme-resolved ACS extracts for ethanol were inspected. Exact assay and reading scopes are retained; individual ALD2 specificity remains unresolved. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| projection | data/pathways/ethanol-degradation.yaml; pages/records/gomodel_YeastPathways_PWY3O-4300.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Historical observation preserved from predecessor 20261214T001049Z-ethanol-degradation-yeast-causal-graph: Complete target and generated semantic projection read; all 69 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/ethanol-degradation-yeast-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Historical observation preserved from predecessor 20261214T001049Z-ethanol-degradation-yeast-causal-graph: Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| current-native | data/pathways/ethanol-degradation.yaml; Complete applied native record, including all participants, reactions, edge evidence, source references and qualifiers. | supports | The current record has 69 edges and 16 references. Exact final inputs were inspected; new claims retain the source and preparation limits documented in the current curation report. |
| current-followup | research/causal_graphs/2026-12-10/final-primary-followups-curation.json; The ald3 record, exact source-specific candidate and primary-evidence bindings; corresponding native edge and nested-mechanism evidence locators. | supports | Exact ALD3 construct quotations and locators now accurately represent the inspected source. They support the ALD3 experiment and do not establish the homologous ALD2 substrate assignment. |
| current-projection | Final generated page and KGX export for gomodel:YeastPathways_PWY3O-4300; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/final-output-checks.json | supports | The full candidate projection and all final residual changes and new history were read. Final edge endpoints, predicates, coefficients, references, evidence and qualifiers agree with the native record. |
| predecessor-lineage | reviews/structured/20261214T001049Z-ethanol-degradation-yeast-causal-graph/review.yaml; Exact immutable predecessor and its linked finding history. | context_only | Continue the ALD2 acetaldehyde-specificity finding. Do not count evidence-format correction as new ALD2 enzymology. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Exact source S288C allele equivalence is not established for every non-S288C assay.
- Mitochondrial transport and native isozyme flux remain unresolved.
- Primary-source reading scopes are explicit; uninspected figures and supplements are not counted.
- ALD4/ALD5/ALD6 routes are not an exhaustive part of this record and require separate curation.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- Inherited evidence entries retain their original inspection dates and describe predecessor observations. Current native and followup entries identify the changed representation; historical counts and access statements are not asserted as current facts.
- Continue the ALD2 acetaldehyde-specificity finding. Do not count evidence-format correction as new ALD2 enzymology.
- The native correction and fresh full verification precede this assessment. This document does not establish independent approval or completion of the entire corpus.
- Saved review files still require complete reading before checkpoint finalization.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T011152Z-ald3-primary-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of ethanol degradation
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
summary: The 69-edge ethanol graph now uses the exact ALD3 construct quotation and
  original page locator. The supported ALD3 assay remains distinct from the unresolved
  ALD2 acetaldehyde assignment.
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
  - path: data/pathways/ethanol-degradation.yaml
    sha256: 915a63f0bd49c22149ce5fd8879d71ce32ce17255ebaf43018e071ea4f197f3d
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 04a914058eed153260c681f4f131cb9aff7063693d7f36b18a4d088b01659ba9
    role: context
  - path: research/causal_graphs/2026-12-10/final-primary-followups-curation.json
    sha256: 799cdff39608e9fae06eb062cb3ef6f364d7fac5f8b9e1cba72dacb225c69eeb
    role: context
  - path: reviews/structured/20261214T001049Z-ethanol-degradation-yeast-causal-graph/review.yaml
    sha256: 54e91b306dae69386c664a729f68ecc30a589da1d3927b18e3f34e1831c08a49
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
- target_id: gomodel:YeastPathways_PWY3O-4300
  path: data/pathways/ethanol-degradation.yaml
  label: ethanol degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ethanol-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete current microbial record and generated projection; source-specific
    followup and explicit predecessor finding reassessment.
  selection: One exact record from the thirteen applied primary-evidence followups.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-4300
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
  - gomodel:YeastPathways_PWY3O-4300
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/kgx
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8344 passed, 3 skipped, 22 warnings in 2449.30s (0:40:49)
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
evidence:
- evidence_id: native
  kind: database
  reference: gomodel:YeastPathways_PWY3O-4300; UniProtKB:P52910; UniProtKB:P00331;
    UniProtKB:P10127; UniProtKB:P47771; UniProtKB:P00330; UniProtKB:P07246; UniProtKB:Q01574;
    UniProtKB:P38113; UniProtKB:P54114; RHEA:23176; RHEA:25290; RHEA:25294
  locator: native-chemistry-reading-receipt.json; protein-reading-receipt.json; gpml-reading-receipt.json;
    gomodel-reading-receipt.json
  summary: 'Historical observation preserved from predecessor 20261214T001049Z-ethanol-degradation-yeast-causal-graph:
    The exact archived ethanol model, native chemical/enzymatic assertions and selected
    UniProt fields were inspected; material balance was independently checked. The
    added aldehyde-oxidation proton and two corrected diphosphate endpoints are explicit
    curator corrections. The current followup assessment below supersedes any changed
    source availability, counts or mechanistic scope.'
  accessed_at: '2026-12-14T00:10:49Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: https://doi.org/10.1074/jbc.271.46.28953; https://doi.org/10.1002/(SICI)1097-0061(199907)15:10A<829::AID-YEA423>3.0.CO;2-9;
    https://doi.org/10.1111/j.1567-1364.2011.00760.x
  locator: PMID-specific reading receipts and primary-reading-reuse.json; original
    PDFs/XML and separately identified derived publisher text
  summary: 'Historical observation preserved from predecessor 20261214T001049Z-ethanol-degradation-yeast-causal-graph:
    ADH deletion physiology, purified ALD3 and isozyme-resolved ACS extracts for ethanol
    were inspected. Exact assay and reading scopes are retained; individual ALD2 specificity
    remains unresolved. The current followup assessment below supersedes any changed
    source availability, counts or mechanistic scope.'
  accessed_at: '2026-12-14T00:10:49Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/ethanol-degradation.yaml; pages/records/gomodel_YeastPathways_PWY3O-4300.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T00:10:49Z'
  support: supports
  summary: 'Historical observation preserved from predecessor 20261214T001049Z-ethanol-degradation-yeast-causal-graph:
    Complete target and generated semantic projection read; all 69 KGX edges compared
    against maintained endpoints, evidence arrays and construct qualifiers. The current
    followup assessment below supersedes any changed source availability, counts or
    mechanistic scope.'
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/ethanol-degradation-yeast-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-14T00:10:49Z'
  support: supports
  summary: 'Historical observation preserved from predecessor 20261214T001049Z-ethanol-degradation-yeast-causal-graph:
    Selected evidence files and truthful provenance are retained. A pending Drive
    publication is not claimed as shared availability. The current followup assessment
    below supersedes any changed source availability, counts or mechanistic scope.'
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
- evidence_id: current-native
  kind: record_content
  reference: data/pathways/ethanol-degradation.yaml
  locator: Complete applied native record, including all participants, reactions,
    edge evidence, source references and qualifiers.
  accessed_at: '2026-12-15T01:11:52.320725Z'
  support: supports
  snapshot_sha256: 915a63f0bd49c22149ce5fd8879d71ce32ce17255ebaf43018e071ea4f197f3d
  summary: The current record has 69 edges and 16 references. Exact final inputs were
    inspected; new claims retain the source and preparation limits documented in the
    current curation report.
- evidence_id: current-followup
  kind: record_content
  reference: research/causal_graphs/2026-12-10/final-primary-followups-curation.json
  locator: The ald3 record, exact source-specific candidate and primary-evidence bindings;
    corresponding native edge and nested-mechanism evidence locators.
  accessed_at: '2026-12-15T01:11:52.320725Z'
  support: supports
  snapshot_sha256: 799cdff39608e9fae06eb062cb3ef6f364d7fac5f8b9e1cba72dacb225c69eeb
  summary: Exact ALD3 construct quotations and locators now accurately represent the
    inspected source. They support the ALD3 experiment and do not establish the homologous
    ALD2 substrate assignment.
- evidence_id: current-projection
  kind: record_content
  reference: Final generated page and KGX export for gomodel:YeastPathways_PWY3O-4300
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/final-output-checks.json
  accessed_at: '2026-12-15T01:11:52.320725Z'
  support: supports
  summary: The full candidate projection and all final residual changes and new history
    were read. Final edge endpoints, predicates, coefficients, references, evidence
    and qualifiers agree with the native record.
- evidence_id: predecessor-lineage
  kind: record_content
  reference: reviews/structured/20261214T001049Z-ethanol-degradation-yeast-causal-graph/review.yaml
  locator: Exact immutable predecessor and its linked finding history.
  accessed_at: '2026-12-15T01:11:52.320725Z'
  support: context_only
  snapshot_sha256: 54e91b306dae69386c664a729f68ecc30a589da1d3927b18e3f34e1831c08a49
  summary: Continue the ALD2 acetaldehyde-specificity finding. Do not count evidence-format
    correction as new ALD2 enzymology.
assessments:
- assessment_id: current-scope
  area: graph
  topic: Current microbial pathway and source-scoped causal representation
  outcome: supported
  summary: The 69-edge ethanol graph now uses the exact ALD3 construct quotation and
    original page locator. The supported ALD3 assay remains distinct from the unresolved
    ALD2 acetaldehyde assignment.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
  evidence_ids:
  - current-native
  - current-followup
  - predecessor-lineage
- assessment_id: current-evidence
  area: evidence
  topic: Followup experiments, identity and preparation limits
  outcome: supported
  summary: Exact ALD3 construct quotations and locators now accurately represent the
    inspected source. They support the ALD3 experiment and do not establish the homologous
    ALD2 substrate assignment.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
  evidence_ids:
  - current-followup
  - current-native
- assessment_id: remaining-scope
  area: completeness
  topic: Finding disposition and remaining scientific limits
  outcome: concern
  summary: Continue the ALD2 acetaldehyde-specificity finding. Do not count evidence-format
    correction as new ALD2 enzymology.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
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
  - gomodel:YeastPathways_PWY3O-4300
  evidence_ids:
  - current-projection
findings:
- finding_id: ald2-specificity
  issue_key: ethanol-degradation-20261212-ald2-specificity
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Resolve ald2 specificity evidence
  description: The imported ALD2 assignment has generic aldehyde-dehydrogenase and
    family-level deletion support. The inspected purified acetaldehyde assay is ALD3,
    not ALD2. Individual ALD2 acetaldehyde turnover and its physiological contribution
    remain unresolved.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
  field_paths:
  - mechanistic_edges[edge-044]
  evidence_ids:
  - native
  - primary
  - current-native
  - current-followup
  - predecessor-lineage
  normalization_reason: Exact chemistry and source identity do not establish every
    assigned direct enzyme mechanism.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ethanol-degradation.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001049Z-ethanol-degradation-yeast-causal-graph
    finding_id: ald2-specificity
actions:
- action_id: resolve-ald2-specificity
  description: Inspect exact enzyme/substrate/cofactor experiments and construct context;
    retain source assertions in history and refine unsupported individual assignments
    without inferring missing transport.
  finding_ids:
  - ald2-specificity
  target_ids:
  - gomodel:YeastPathways_PWY3O-4300
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/ethanol-degradation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Find primary evidence for each exact enzyme/material pair.
  - Distinguish whole-cell genetics, extract activity and purified assays.
  - Verify donor, expression host, tag, reaction direction and compartment scope.
limitations:
- Agent self-review, not independent or human approval.
- Exact source S288C allele equivalence is not established for every non-S288C assay.
- Mitochondrial transport and native isozyme flux remain unresolved.
- Primary-source reading scopes are explicit; uninspected figures and supplements
  are not counted.
- ALD4/ALD5/ALD6 routes are not an exhaustive part of this record and require separate
  curation.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- Inherited evidence entries retain their original inspection dates and describe predecessor
  observations. Current native and followup entries identify the changed representation;
  historical counts and access statements are not asserted as current facts.
- Continue the ALD2 acetaldehyde-specificity finding. Do not count evidence-format
  correction as new ALD2 enzymology.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261214T001049Z-ethanol-degradation-yeast-causal-graph
  relationship: Scientific successor retaining every prior finding and its exact lineage.
notes:
- The native correction and fresh full verification precede this assessment. This
  document does not establish independent approval or completion of the entire corpus.
- Saved review files still require complete reading before checkpoint finalization.
```
