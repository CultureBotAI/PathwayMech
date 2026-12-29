# Scientific successor review of 2-O-alpha-mannosyl-D-glycerate degradation

- Review: 20261215T030600Z-mannosylglycerate-source-correction
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T03:05:59.257559Z
- Finished UTC: 2026-12-15T03:06:00.213211Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: pass_with_limitations
- Scientific review: true

## Summary

The 76-edge E. coli graph now has inspected support for the three previously unresolved source dependencies. Exact PathBank recovery, replacement PtsI evidence and readable primary text for all ten Sampaio-dependent edges resolve the historical-source finding for the retained claims. The graph preserves indirect MngB evidence and other explicit biochemical uncertainties.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected primary-evidence correction and all predecessor findings.

Selection: One of two source-supported corrections in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 74cdf6f82a2a3434ef6fae492ea4f9c753a7e3e4.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:PWY0-1300 | data/pathways/mannosylglycerate-degradation.yaml | maintained | 2-O-alpha-mannosyl-D-glycerate degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:PWY0-1300 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:PWY0-1300 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/nad-mng2/kgx | passed | True | MetaCyc:PWY0-1300 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:PWY0-1300 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:PWY0-1300 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:PWY0-1300 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:PWY0-1300 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:PWY0-1300 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:PWY0-1300 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:PWY0-1300 | 8344 passed, 3 skipped, 22 warnings in 2288.63s (0:38:08) |
| git diff --check | passed | True | MetaCyc:PWY0-1300 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:PWY0-1300.

The 76-edge E. coli graph now has inspected support for the three previously unresolved source dependencies. Exact PathBank recovery, replacement PtsI evidence and readable primary text for all ten Sampaio-dependent edges resolve the historical-source finding for the retained claims. The graph preserves indirect MngB evidence and other explicit biochemical uncertainties.

### Experimental scope and causal interpretation

evidence: supported. Targets: MetaCyc:PWY0-1300.

The exact PathBank PW002096.owl member for SMP0002108 is recovered and read. The inspected MetaCyc CPLX0-7938 embedded enzyme-reaction assignment and UniProt P08839 ground PtsI without the missing EcoCyc object. Sampaio2004 readable Results, tables and captions support MC4100 MngA uptake/deletion/complementation, separately qualified plasmid and MG-induced membrane phosphorylation, LYJ1/LYJ2 intact-cell surrogate mannosidase comparisons, mngR deletion/complementation and condition-specific MG-induced gene expression. Whole-cell and membrane assays are distinct; the general PTS extract is not purified EI/HPr. No direct MG-P ligand binding, purified MngB turnover of native MG-P, specific product anomer or universal flux claim is inferred. All 17 material roles across four activities retain the inspected equations and explicit HPr state/compartment context; the native two-reaction core and linked entry/energy context remain distinct.

### Explicit predecessor finding reassessment

completeness: supported. Targets: MetaCyc:PWY0-1300.

The exact PathBank source is recovered, PtsI is replaced by independently inspected source-scoped evidence, and every currently retained Sampaio-dependent assertion is traced to readable primary Results, tables or captions. The corrupt Methods span and unavailable figure pixels are excluded from support. Full original PDF recovery would improve reuse but is not required to verify the specific textual assertions now retained. The stable historical-source issue is explicitly resolved with predecessor lineage; remaining biochemical uncertainties are disclosed as limitations rather than recast as unverified positive claims.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:PWY0-1300.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### historical-source-gaps: Recover or replace the unresolved historical evidence bodies

major / resolved / confirmed; issue key: mannosylglycerate-ecoli-20261213-source-recovery.

All three enumerated historical source dependencies are recovered or replaced at the scope of the current claims: exact PathBank:SMP0002108 BioPAX bytes; the PtsI assignment in inspected MetaCyc:CPLX0-7938 plus UniProtKB:P08839; and readable retained publisher-primary Results, tables and captions for all ten PMID:14645248-dependent edges. Unreadable Methods and unavailable figure pixels are not used. The current source-recovery defect is resolved without claiming complete original-PDF recovery or direct experimental proof of the explicitly indirect MngB/ligand mechanisms.

Disposition: The exact PathBank member was recovered, the missing PtsI source was replaced by inspected native/UniProt evidence, and all ten retained Sampaio-dependent assertions were traced to readable primary Results, tables or captions. The unreadable Methods and unavailable figure pixels are excluded; no remaining positive claim depends on those missing sections.

## Recommended Actions And Acceptance Checks

### resolve-source-gaps

Completed for current claims by exact PathBank recovery, source-scoped PtsI replacement and claim-level primary text reconciliation. Preserve the excluded corrupt Methods and original-PDF/figure access limits. Any future claim about purified native MG-P turnover, product anomer, physiological metal or direct MngR ligand binding requires additional evidence.

- Verify selected original identity, version and source locations rather than assuming equivalent bytes.
- Do not infer physiological flux or direct binding from an isolated enzyme assay or expression response.
- Apply supported corrections through native history, run required gates, read generated projections and save a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/mannosylglycerate-degradation.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record contains 76 edges and 61 references. The complete prior reading plus all source-bound changes and final projection residuals cover the exact current record. |
| primary | research/causal_graphs/2026-12-10/nad-mannosylglycerate-source-followups.json; Record-specific source bindings, source locations, exact before/after hashes and scientific scope; primary reading receipts identified there. | supports | The exact PathBank PW002096.owl member for SMP0002108 is recovered and read. The inspected MetaCyc CPLX0-7938 embedded enzyme-reaction assignment and UniProt P08839 ground PtsI without the missing EcoCyc object. Sampaio2004 readable Results, tables and captions support MC4100 MngA uptake/deletion/complementation, separately qualified plasmid and MG-induced membrane phosphorylation, LYJ1/LYJ2 intact-cell surrogate mannosidase comparisons, mngR deletion/complementation and condition-specific MG-induced gene expression. Whole-cell and membrane assays are distinct; the general PTS extract is not purified EI/HPr. No direct MG-P ligand binding, purified MngB turnover of native MG-P, specific product anomer or universal flux claim is inferred. All 17 material roles across four activities retain the inspected equations and explicit HPr state/compartment context; the native two-reaction core and linked entry/energy context remain distinct. |
| predecessor | reviews/structured/20261214T173208Z-mannosylglycerate-ecoli-causal-graph/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The exact PathBank source is recovered, PtsI is replaced by independently inspected source-scoped evidence, and every currently retained Sampaio-dependent assertion is traced to readable primary Results, tables or captions. The corrupt Methods span and unavailable figure pixels are excluded from support. Full original PDF recovery would improve reuse but is not required to verify the specific textual assertions now retained. The stable historical-source issue is explicitly resolved with predecessor lineage; remaining biochemical uncertainties are disclosed as limitations rather than recast as unverified positive claims. |
| projection | Final generated record page and KGX export for MetaCyc:PWY0-1300; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/nad-mng2/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/nad-mng2/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by reading every final residual and new history. All target KGX edges and contexts match the native record, including coefficients; unrelated records, authorities and mappings remain unchanged. |

## Limits And Additional Notes

- Agent self-review; no independent or human approval.
- MngB physiological MG-phosphate hydrolysis remains an indirect genetic/native activity assignment. The intact-cell p-nitrophenyl-mannoside assay does not establish purified native MG-P turnover or its product anomer.
- Phosphatase behavior supports an inferred sugar-phosphate location without exact direct phosphosite determination. General PTS extracts are not purified-component reconstitution.
- MG-P binding to MngR remains proposed; expression responses do not establish direct metabolite binding or pathway flux. Weak versus nonsignificant mannose inhibition remains a source tension.
- Full-length EI and isolated EIC inhibitor kinetics remain preparation-specific; a physiological metal assignment is not inferred from an in-vitro panel.
- The Sampaio source is a retained publisher-reader transformation. Selected intact text was inspected; corrupted Methods, original PDF bytes and figure pixels remain unavailable and excluded.
- MNG PathBank and Sampaio selected-text imports are verified locally with exit2 publication receipts; Drive publication is pending. No native status promotion or whole-corpus completion is claimed.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T030600Z-mannosylglycerate-source-correction
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of 2-O-alpha-mannosyl-D-glycerate degradation
started_at: '2026-12-15T03:05:59.257559Z'
finished_at: '2026-12-15T03:06:00.213211Z'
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
summary: The 76-edge E. coli graph now has inspected support for the three previously
  unresolved source dependencies. Exact PathBank recovery, replacement PtsI evidence
  and readable primary text for all ten Sampaio-dependent edges resolve the historical-source
  finding for the retained claims. The graph preserves indirect MngB evidence and
  other explicit biochemical uncertainties.
source:
  git_revision: 74cdf6f82a2a3434ef6fae492ea4f9c753a7e3e4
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
  - path: data/pathways/mannosylglycerate-degradation.yaml
    sha256: 1f2f1d3de9e13662e01dda986658ad5108ed33ceb38b81e5692bc6bf69647162
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 04a914058eed153260c681f4f131cb9aff7063693d7f36b18a4d088b01659ba9
    role: context
  - path: research/causal_graphs/2026-12-10/nad-mannosylglycerate-source-followups.json
    sha256: fb5488972fda7fbdc91044d32992d4b5f0747bae850426e39c8c18d34df45fbf
    role: context
  - path: reviews/structured/20261214T173208Z-mannosylglycerate-ecoli-causal-graph/review.yaml
    sha256: 588873a383538ce1afec0127355a587c434b946ae7904fb9a320d12b2ba33195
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
- target_id: MetaCyc:PWY0-1300
  path: data/pathways/mannosylglycerate-degradation.yaml
  label: 2-O-alpha-mannosyl-D-glycerate degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mannosylglycerate-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected primary-evidence correction and all predecessor findings.
  selection: One of two source-supported corrections in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:PWY0-1300
checks:
- check_id: gate-1
  name: just render-pages
  command: just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY0-1300
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY0-1300
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/nad-mng2/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/nad-mng2/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY0-1300
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY0-1300
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY0-1300
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY0-1300
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY0-1300
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY0-1300
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:PWY0-1300
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8344 passed, 3 skipped, 22 warnings in 2288.63s (0:38:08)
  target_ids:
  - MetaCyc:PWY0-1300
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:PWY0-1300
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/mannosylglycerate-degradation.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T03:06:00.213211Z'
  support: supports
  snapshot_sha256: 1f2f1d3de9e13662e01dda986658ad5108ed33ceb38b81e5692bc6bf69647162
  summary: The current native record contains 76 edges and 61 references. The complete
    prior reading plus all source-bound changes and final projection residuals cover
    the exact current record.
- evidence_id: primary
  kind: record_content
  reference: research/causal_graphs/2026-12-10/nad-mannosylglycerate-source-followups.json
  locator: Record-specific source bindings, source locations, exact before/after hashes
    and scientific scope; primary reading receipts identified there.
  accessed_at: '2026-12-15T03:06:00.213211Z'
  support: supports
  snapshot_sha256: fb5488972fda7fbdc91044d32992d4b5f0747bae850426e39c8c18d34df45fbf
  summary: The exact PathBank PW002096.owl member for SMP0002108 is recovered and
    read. The inspected MetaCyc CPLX0-7938 embedded enzyme-reaction assignment and
    UniProt P08839 ground PtsI without the missing EcoCyc object. Sampaio2004 readable
    Results, tables and captions support MC4100 MngA uptake/deletion/complementation,
    separately qualified plasmid and MG-induced membrane phosphorylation, LYJ1/LYJ2
    intact-cell surrogate mannosidase comparisons, mngR deletion/complementation and
    condition-specific MG-induced gene expression. Whole-cell and membrane assays
    are distinct; the general PTS extract is not purified EI/HPr. No direct MG-P ligand
    binding, purified MngB turnover of native MG-P, specific product anomer or universal
    flux claim is inferred. All 17 material roles across four activities retain the
    inspected equations and explicit HPr state/compartment context; the native two-reaction
    core and linked entry/energy context remain distinct.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261214T173208Z-mannosylglycerate-ecoli-causal-graph/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T03:06:00.213211Z'
  support: context_only
  snapshot_sha256: 588873a383538ce1afec0127355a587c434b946ae7904fb9a320d12b2ba33195
  summary: The exact PathBank source is recovered, PtsI is replaced by independently
    inspected source-scoped evidence, and every currently retained Sampaio-dependent
    assertion is traced to readable primary Results, tables or captions. The corrupt
    Methods span and unavailable figure pixels are excluded from support. Full original
    PDF recovery would improve reuse but is not required to verify the specific textual
    assertions now retained. The stable historical-source issue is explicitly resolved
    with predecessor lineage; remaining biochemical uncertainties are disclosed as
    limitations rather than recast as unverified positive claims.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:PWY0-1300
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/nad-mng2/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/nad-mng2/final-output-checks.json
  accessed_at: '2026-12-15T03:06:00.213211Z'
  support: supports
  summary: Complete candidate projection reading and lossless comparison followed
    by reading every final residual and new history. All target KGX edges and contexts
    match the native record, including coefficients; unrelated records, authorities
    and mappings remain unchanged.
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The 76-edge E. coli graph now has inspected support for the three previously
    unresolved source dependencies. Exact PathBank recovery, replacement PtsI evidence
    and readable primary text for all ten Sampaio-dependent edges resolve the historical-source
    finding for the retained claims. The graph preserves indirect MngB evidence and
    other explicit biochemical uncertainties.
  target_ids:
  - MetaCyc:PWY0-1300
  evidence_ids:
  - native
  - primary
- assessment_id: source-specific-support
  area: evidence
  topic: Experimental scope and causal interpretation
  outcome: supported
  summary: The exact PathBank PW002096.owl member for SMP0002108 is recovered and
    read. The inspected MetaCyc CPLX0-7938 embedded enzyme-reaction assignment and
    UniProt P08839 ground PtsI without the missing EcoCyc object. Sampaio2004 readable
    Results, tables and captions support MC4100 MngA uptake/deletion/complementation,
    separately qualified plasmid and MG-induced membrane phosphorylation, LYJ1/LYJ2
    intact-cell surrogate mannosidase comparisons, mngR deletion/complementation and
    condition-specific MG-induced gene expression. Whole-cell and membrane assays
    are distinct; the general PTS extract is not purified EI/HPr. No direct MG-P ligand
    binding, purified MngB turnover of native MG-P, specific product anomer or universal
    flux claim is inferred. All 17 material roles across four activities retain the
    inspected equations and explicit HPr state/compartment context; the native two-reaction
    core and linked entry/energy context remain distinct.
  target_ids:
  - MetaCyc:PWY0-1300
  evidence_ids:
  - native
  - primary
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: supported
  summary: The exact PathBank source is recovered, PtsI is replaced by independently
    inspected source-scoped evidence, and every currently retained Sampaio-dependent
    assertion is traced to readable primary Results, tables or captions. The corrupt
    Methods span and unavailable figure pixels are excluded from support. Full original
    PDF recovery would improve reuse but is not required to verify the specific textual
    assertions now retained. The stable historical-source issue is explicitly resolved
    with predecessor lineage; remaining biochemical uncertainties are disclosed as
    limitations rather than recast as unverified positive claims.
  target_ids:
  - MetaCyc:PWY0-1300
  evidence_ids:
  - native
  - primary
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - MetaCyc:PWY0-1300
  evidence_ids:
  - projection
findings:
- finding_id: historical-source-gaps
  issue_key: mannosylglycerate-ecoli-20261213-source-recovery
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Recover or replace the unresolved historical evidence bodies
  description: 'All three enumerated historical source dependencies are recovered
    or replaced at the scope of the current claims: exact PathBank:SMP0002108 BioPAX
    bytes; the PtsI assignment in inspected MetaCyc:CPLX0-7938 plus UniProtKB:P08839;
    and readable retained publisher-primary Results, tables and captions for all ten
    PMID:14645248-dependent edges. Unreadable Methods and unavailable figure pixels
    are not used. The current source-recovery defect is resolved without claiming
    complete original-PDF recovery or direct experimental proof of the explicitly
    indirect MngB/ligand mechanisms.'
  target_ids:
  - MetaCyc:PWY0-1300
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mannosylglycerate-degradation.yaml
    role: maintained pathway record
  field_paths:
  - references
  - mechanistic_edges
  - description
  evidence_ids:
  - native
  - primary
  - predecessor
  normalization_reason: Every retained assertion affected by the prior finding has
    inspected source support at its stated scope. Missing unclaimed source sections
    and explicitly disclosed biochemical uncertainty do not leave this source-recovery
    defect open.
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T173208Z-mannosylglycerate-ecoli-causal-graph
    finding_id: historical-source-gaps
  disposition_reason: The exact PathBank member was recovered, the missing PtsI source
    was replaced by inspected native/UniProt evidence, and all ten retained Sampaio-dependent
    assertions were traced to readable primary Results, tables or captions. The unreadable
    Methods and unavailable figure pixels are excluded; no remaining positive claim
    depends on those missing sections.
actions:
- action_id: resolve-source-gaps
  description: Completed for current claims by exact PathBank recovery, source-scoped
    PtsI replacement and claim-level primary text reconciliation. Preserve the excluded
    corrupt Methods and original-PDF/figure access limits. Any future claim about
    purified native MG-P turnover, product anomer, physiological metal or direct MngR
    ligand binding requires additional evidence.
  finding_ids:
  - historical-source-gaps
  target_ids:
  - MetaCyc:PWY0-1300
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mannosylglycerate-degradation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify selected original identity, version and source locations rather than assuming
    equivalent bytes.
  - Do not infer physiological flux or direct binding from an isolated enzyme assay
    or expression response.
  - Apply supported corrections through native history, run required gates, read generated
    projections and save a successor scientific assessment.
limitations:
- Agent self-review; no independent or human approval.
- MngB physiological MG-phosphate hydrolysis remains an indirect genetic/native activity
  assignment. The intact-cell p-nitrophenyl-mannoside assay does not establish purified
  native MG-P turnover or its product anomer.
- Phosphatase behavior supports an inferred sugar-phosphate location without exact
  direct phosphosite determination. General PTS extracts are not purified-component
  reconstitution.
- MG-P binding to MngR remains proposed; expression responses do not establish direct
  metabolite binding or pathway flux. Weak versus nonsignificant mannose inhibition
  remains a source tension.
- Full-length EI and isolated EIC inhibitor kinetics remain preparation-specific;
  a physiological metal assignment is not inferred from an in-vitro panel.
- The Sampaio source is a retained publisher-reader transformation. Selected intact
  text was inspected; corrupted Methods, original PDF bytes and figure pixels remain
  unavailable and excluded.
- MNG PathBank and Sampaio selected-text imports are verified locally with exit2 publication
  receipts; Drive publication is pending. No native status promotion or whole-corpus
  completion is claimed.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261214T173208Z-mannosylglycerate-ecoli-causal-graph
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
