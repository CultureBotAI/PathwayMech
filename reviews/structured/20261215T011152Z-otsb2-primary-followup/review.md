# Scientific successor review of Mycobacterium tuberculosis trehalose biosynthesis

- Review: 20261215T011152Z-otsb2-primary-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T01:11:45.802689Z
- Finished UTC: 2026-12-15T01:11:52.320725Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 53-edge trehalose graph gains primary OtsB2 magnesium evidence with separate wild-type and crystallographic preparations. The inspected manganese control comparison remains non-discriminating, so the positive Mn-cofactor assignment still requires direct support.

## Scope And Provenance

Complete current microbial record and generated projection; source-specific followup and explicit predecessor finding reassessment.

Selection: One exact record from the thirteen applied primary-evidence followups.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 825efba96231630de7b4173074d13bceb224ada7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| Reactome:R-MTU-868688 | data/pathways/mycobacterium-trehalose-biosynthesis.yaml | maintained | Mycobacterium tuberculosis trehalose biosynthesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | Reactome:R-MTU-868688 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just sssom-export | passed | True | Reactome:R-MTU-868688 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/kgx | passed | True | Reactome:R-MTU-868688 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just lint | passed | True | Reactome:R-MTU-868688 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just validate-strict | passed | True | Reactome:R-MTU-868688 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just check-identifiers | passed | True | Reactome:R-MTU-868688 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just validate-history | passed | True | Reactome:R-MTU-868688 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just check-pages | passed | True | Reactome:R-MTU-868688 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just validate | passed | True | Reactome:R-MTU-868688 | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just test | passed | True | Reactome:R-MTU-868688 | 8344 passed, 3 skipped, 22 warnings in 2449.30s (0:40:49) |
| git diff --check | passed | True | Reactome:R-MTU-868688 | No whitespace errors. |

## Scientific And Domain Assessments

### Current microbial pathway and source-scoped causal representation

graph: supported. Targets: Reactome:R-MTU-868688.

The 53-edge trehalose graph gains primary OtsB2 magnesium evidence with separate wild-type and crystallographic preparations. The inspected manganese control comparison remains non-discriminating, so the positive Mn-cofactor assignment still requires direct support.

### Followup experiments, identity and preparation limits

evidence: supported. Targets: Reactome:R-MTU-868688.

The added 2016 original strengthens magnesium-supported OtsB2 catalysis with separate wild-type and crystallographic preparations. It does not demonstrate manganese stimulation or establish the discrepant 2017 construct as the exact H37Rv reference.

### Finding disposition and remaining scientific limits

completeness: concern. Targets: Reactome:R-MTU-868688.

Continue the manganese-support finding unchanged in scope; distinguish residual no-added-metal activity from a manganese-dependent response.

### Native and generated agreement

representation: supported. Targets: Reactome:R-MTU-868688.

Complete final projection reading and all target edge comparisons preserve the current biological assertions and their qualifications.

## Findings

### otsb2-manganese-support: Manganese cofactor assignment lacks resolved primary support

major / open / confirmed; issue key: mtu-trehalose-20261213-manganese-support.

UniProt annotates Mn2+ as an OtsB2 cofactor, citing the 2004 and 2005 studies. The inspected 2005 Table III reports Mn and no added cation both at 26% of the Mg activity, which does not isolate manganese-specific stimulation. The 2004 article was available as an abstract only. This is an unresolved support gap, not evidence that manganese cannot function as a cofactor.

## Recommended Actions And Acceptance Checks

### resolve-otsb2-manganese

Inspect the full 2004 OtsB2 cation experiments or another direct metal-defined assay; retain, narrow or remove the Mn-cofactor edge according to the result.

- Distinguish residual activity without added cation from manganese-dependent activity and document assay controls.
- Write any supported edge change through native history, regenerate and validate, then save a successor assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Reactome, UniProt, Rhea and ChEBI selected source objects; private-source-bindings.json; source-reading-progress.json; new-glucan-authority-proof.json | supports | Historical observation preserved from predecessor 20261214T210219Z-mtu-trehalose-causal-graph: The record now binds the independently retained 2026-10-10 Reactome export rather than the unavailable older export. All nineteen reference bindings are exact. The TreZ product pointer discrepancy is corrected using the source comment and independent TreZ annotation; the original export remains unchanged. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| chemistry | Reactome:R-MTU-868688; draft-formal-chemistry-check.json; rhea-selected-scientific-reading.json; private-checks.json | supports | Historical observation preserved from predecessor 20261214T210219Z-mtu-trehalose-causal-graph: Three discrete sugar reactions balance after replacing neutral trehalose phosphate with its dianion. Seventeen material-role coefficients, three complex copy counts and two source-ordered handoffs are explicit. A distinct n-2 glucan node prevents chain-length collapse; polymer classes are not assigned a fixed molecular balance. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| primary | PMID:10658666,12473104,15158675,15703182,23601637; source-reading-progress.json; quote-text-check.json; selected-source-files.json | supports | Historical observation preserved from predecessor 20261214T210219Z-mtu-trehalose-causal-graph: Recombinant OtsA solution size suggests a tetramer; OtsB2 Mg preference is supported by phosphate-release assays. TreS native-substrate NMR, H37Rv overexpression, M. smegmatis genetics and fluorosugar analogs are distinguished. TreY/TreZ isolated-enzyme methods remain unavailable. The inspected OtsB2 cation panel reports equal activity with Mn and without added cation, leaving the positive Mn-cofactor assignment unresolved. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| projection | data/pathways/mycobacterium-trehalose-biosynthesis.yaml; pages/records/Reactome_R-MTU-868688.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Historical observation preserved from predecessor 20261214T210219Z-mtu-trehalose-causal-graph: Complete target and generated semantic projection read; all 53 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/mtu-trehalose-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Historical observation preserved from predecessor 20261214T210219Z-mtu-trehalose-causal-graph: Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| current-native | data/pathways/mycobacterium-trehalose-biosynthesis.yaml; Complete applied native record, including all participants, reactions, edge evidence, source references and qualifiers. | supports | The current record has 53 edges and 20 references. Exact final inputs were inspected; new claims retain the source and preparation limits documented in the current curation report. |
| current-followup | research/causal_graphs/2026-12-10/final-primary-followups-curation.json; The otsb2 record, exact source-specific candidate and primary-evidence bindings; corresponding native edge and nested-mechanism evidence locators. | supports | The added 2016 original strengthens magnesium-supported OtsB2 catalysis with separate wild-type and crystallographic preparations. It does not demonstrate manganese stimulation or establish the discrepant 2017 construct as the exact H37Rv reference. |
| current-projection | Final generated page and KGX export for Reactome:R-MTU-868688; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/final-output-checks.json | supports | The full candidate projection and all final residual changes and new history were read. Final edge endpoints, predicates, coefficients, references, evidence and qualifiers agree with the native record. |
| predecessor-lineage | reviews/structured/20261214T210219Z-mtu-trehalose-causal-graph/review.yaml; Exact immutable predecessor and its linked finding history. | context_only | Continue the manganese-support finding unchanged in scope; distinguish residual no-added-metal activity from a manganese-dependent response. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- Original publications, metadata abstracts, derived web renderings and database annotations are explicitly distinguished.
- CBORG quota exceeded; bounded shared-library retrieval timeouts do not establish remote absence.
- TreY/TreZ isolated H37Rv primary methods remain unavailable; retained catalytic assignments are source-scoped.
- Mn cofactor annotation does not establish Mn-specific stimulation in the inspected 2005 cation panel.
- Polymer chain lengths, protein constructs, orthologs and assay conditions remain distinct.
- TreZ native product pointer conflicts with its reaction description and independent UniProt annotation; corrected trehalose product is explicitly justified.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- Inherited evidence entries retain their original inspection dates and describe predecessor observations. Current native and followup entries identify the changed representation; historical counts and access statements are not asserted as current facts.
- Continue the manganese-support finding unchanged in scope; distinguish residual no-added-metal activity from a manganese-dependent response.
- The native correction and fresh full verification precede this assessment. This document does not establish independent approval or completion of the entire corpus.
- Saved review files still require complete reading before checkpoint finalization.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T011152Z-otsb2-primary-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of Mycobacterium tuberculosis trehalose biosynthesis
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
summary: The 53-edge trehalose graph gains primary OtsB2 magnesium evidence with separate
  wild-type and crystallographic preparations. The inspected manganese control comparison
  remains non-discriminating, so the positive Mn-cofactor assignment still requires
  direct support.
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
  - path: data/pathways/mycobacterium-trehalose-biosynthesis.yaml
    sha256: 6115cf13e2ef1af3882123e2da67ea40bcd8930a451ea7356b5c1ae8979ff9fc
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 04a914058eed153260c681f4f131cb9aff7063693d7f36b18a4d088b01659ba9
    role: context
  - path: research/causal_graphs/2026-12-10/final-primary-followups-curation.json
    sha256: 799cdff39608e9fae06eb062cb3ef6f364d7fac5f8b9e1cba72dacb225c69eeb
    role: context
  - path: reviews/structured/20261214T210219Z-mtu-trehalose-causal-graph/review.yaml
    sha256: e303aab56676d14e1eaeb78d4dc64a65547cfab67dbac6b48ba5641949c1a676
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
- target_id: Reactome:R-MTU-868688
  path: data/pathways/mycobacterium-trehalose-biosynthesis.yaml
  label: Mycobacterium tuberculosis trehalose biosynthesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mycobacterium-trehalose-biosynthesis.yaml
    role: maintained pathway record
scope:
  description: Complete current microbial record and generated projection; source-specific
    followup and explicit predecessor finding reassessment.
  selection: One exact record from the thirteen applied primary-evidence followups.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - Reactome:R-MTU-868688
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
  - Reactome:R-MTU-868688
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - Reactome:R-MTU-868688
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/kgx
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - Reactome:R-MTU-868688
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - Reactome:R-MTU-868688
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - Reactome:R-MTU-868688
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - Reactome:R-MTU-868688
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - Reactome:R-MTU-868688
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - Reactome:R-MTU-868688
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - Reactome:R-MTU-868688
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8344 passed, 3 skipped, 22 warnings in 2449.30s (0:40:49)
  target_ids:
  - Reactome:R-MTU-868688
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - Reactome:R-MTU-868688
evidence:
- evidence_id: native
  kind: database
  reference: Reactome, UniProt, Rhea and ChEBI selected source objects
  locator: private-source-bindings.json; source-reading-progress.json; new-glucan-authority-proof.json
  summary: 'Historical observation preserved from predecessor 20261214T210219Z-mtu-trehalose-causal-graph:
    The record now binds the independently retained 2026-10-10 Reactome export rather
    than the unavailable older export. All nineteen reference bindings are exact.
    The TreZ product pointer discrepancy is corrected using the source comment and
    independent TreZ annotation; the original export remains unchanged. The current
    followup assessment below supersedes any changed source availability, counts or
    mechanistic scope.'
  accessed_at: '2026-12-14T21:02:19Z'
  support: supports
- evidence_id: chemistry
  kind: record_content
  reference: Reactome:R-MTU-868688
  locator: draft-formal-chemistry-check.json; rhea-selected-scientific-reading.json;
    private-checks.json
  summary: 'Historical observation preserved from predecessor 20261214T210219Z-mtu-trehalose-causal-graph:
    Three discrete sugar reactions balance after replacing neutral trehalose phosphate
    with its dianion. Seventeen material-role coefficients, three complex copy counts
    and two source-ordered handoffs are explicit. A distinct n-2 glucan node prevents
    chain-length collapse; polymer classes are not assigned a fixed molecular balance.
    The current followup assessment below supersedes any changed source availability,
    counts or mechanistic scope.'
  accessed_at: '2026-12-14T21:02:19Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:10658666,12473104,15158675,15703182,23601637
  locator: source-reading-progress.json; quote-text-check.json; selected-source-files.json
  summary: 'Historical observation preserved from predecessor 20261214T210219Z-mtu-trehalose-causal-graph:
    Recombinant OtsA solution size suggests a tetramer; OtsB2 Mg preference is supported
    by phosphate-release assays. TreS native-substrate NMR, H37Rv overexpression,
    M. smegmatis genetics and fluorosugar analogs are distinguished. TreY/TreZ isolated-enzyme
    methods remain unavailable. The inspected OtsB2 cation panel reports equal activity
    with Mn and without added cation, leaving the positive Mn-cofactor assignment
    unresolved. The current followup assessment below supersedes any changed source
    availability, counts or mechanistic scope.'
  accessed_at: '2026-12-14T21:02:19Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/mycobacterium-trehalose-biosynthesis.yaml; pages/records/Reactome_R-MTU-868688.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-14T21:02:19Z'
  support: supports
  summary: 'Historical observation preserved from predecessor 20261214T210219Z-mtu-trehalose-causal-graph:
    Complete target and generated semantic projection read; all 53 KGX edges compared
    against maintained endpoints, evidence arrays and construct qualifiers. The current
    followup assessment below supersedes any changed source availability, counts or
    mechanistic scope.'
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/mtu-trehalose-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-14T21:02:19Z'
  support: supports
  summary: 'Historical observation preserved from predecessor 20261214T210219Z-mtu-trehalose-causal-graph:
    Selected evidence files and truthful provenance are retained. A pending Drive
    publication is not claimed as shared availability. The current followup assessment
    below supersedes any changed source availability, counts or mechanistic scope.'
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
- evidence_id: current-native
  kind: record_content
  reference: data/pathways/mycobacterium-trehalose-biosynthesis.yaml
  locator: Complete applied native record, including all participants, reactions,
    edge evidence, source references and qualifiers.
  accessed_at: '2026-12-15T01:11:52.320725Z'
  support: supports
  snapshot_sha256: 6115cf13e2ef1af3882123e2da67ea40bcd8930a451ea7356b5c1ae8979ff9fc
  summary: The current record has 53 edges and 20 references. Exact final inputs were
    inspected; new claims retain the source and preparation limits documented in the
    current curation report.
- evidence_id: current-followup
  kind: record_content
  reference: research/causal_graphs/2026-12-10/final-primary-followups-curation.json
  locator: The otsb2 record, exact source-specific candidate and primary-evidence
    bindings; corresponding native edge and nested-mechanism evidence locators.
  accessed_at: '2026-12-15T01:11:52.320725Z'
  support: supports
  snapshot_sha256: 799cdff39608e9fae06eb062cb3ef6f364d7fac5f8b9e1cba72dacb225c69eeb
  summary: The added 2016 original strengthens magnesium-supported OtsB2 catalysis
    with separate wild-type and crystallographic preparations. It does not demonstrate
    manganese stimulation or establish the discrepant 2017 construct as the exact
    H37Rv reference.
- evidence_id: current-projection
  kind: record_content
  reference: Final generated page and KGX export for Reactome:R-MTU-868688
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/final-output-checks.json
  accessed_at: '2026-12-15T01:11:52.320725Z'
  support: supports
  summary: The full candidate projection and all final residual changes and new history
    were read. Final edge endpoints, predicates, coefficients, references, evidence
    and qualifiers agree with the native record.
- evidence_id: predecessor-lineage
  kind: record_content
  reference: reviews/structured/20261214T210219Z-mtu-trehalose-causal-graph/review.yaml
  locator: Exact immutable predecessor and its linked finding history.
  accessed_at: '2026-12-15T01:11:52.320725Z'
  support: context_only
  snapshot_sha256: e303aab56676d14e1eaeb78d4dc64a65547cfab67dbac6b48ba5641949c1a676
  summary: Continue the manganese-support finding unchanged in scope; distinguish
    residual no-added-metal activity from a manganese-dependent response.
assessments:
- assessment_id: current-scope
  area: graph
  topic: Current microbial pathway and source-scoped causal representation
  outcome: supported
  summary: The 53-edge trehalose graph gains primary OtsB2 magnesium evidence with
    separate wild-type and crystallographic preparations. The inspected manganese
    control comparison remains non-discriminating, so the positive Mn-cofactor assignment
    still requires direct support.
  target_ids:
  - Reactome:R-MTU-868688
  evidence_ids:
  - current-native
  - current-followup
  - predecessor-lineage
- assessment_id: current-evidence
  area: evidence
  topic: Followup experiments, identity and preparation limits
  outcome: supported
  summary: The added 2016 original strengthens magnesium-supported OtsB2 catalysis
    with separate wild-type and crystallographic preparations. It does not demonstrate
    manganese stimulation or establish the discrepant 2017 construct as the exact
    H37Rv reference.
  target_ids:
  - Reactome:R-MTU-868688
  evidence_ids:
  - current-followup
  - current-native
- assessment_id: remaining-scope
  area: completeness
  topic: Finding disposition and remaining scientific limits
  outcome: concern
  summary: Continue the manganese-support finding unchanged in scope; distinguish
    residual no-added-metal activity from a manganese-dependent response.
  target_ids:
  - Reactome:R-MTU-868688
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
  - Reactome:R-MTU-868688
  evidence_ids:
  - current-projection
findings:
- finding_id: otsb2-manganese-support
  issue_key: mtu-trehalose-20261213-manganese-support
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Manganese cofactor assignment lacks resolved primary support
  description: UniProt annotates Mn2+ as an OtsB2 cofactor, citing the 2004 and 2005
    studies. The inspected 2005 Table III reports Mn and no added cation both at 26%
    of the Mg activity, which does not isolate manganese-specific stimulation. The
    2004 article was available as an abstract only. This is an unresolved support
    gap, not evidence that manganese cannot function as a cofactor.
  target_ids:
  - Reactome:R-MTU-868688
  field_paths:
  - mechanistic_edges
  evidence_ids:
  - native
  - primary
  - current-native
  - current-followup
  - predecessor-lineage
  normalization_reason: A database evidence code alone does not resolve a positive
    catalytic-cofactor claim when the accessible primary control comparison is non-discriminating.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mycobacterium-trehalose-biosynthesis.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T210219Z-mtu-trehalose-causal-graph
    finding_id: otsb2-manganese-support
actions:
- action_id: resolve-otsb2-manganese
  description: Inspect the full 2004 OtsB2 cation experiments or another direct metal-defined
    assay; retain, narrow or remove the Mn-cofactor edge according to the result.
  finding_ids:
  - otsb2-manganese-support
  target_ids:
  - Reactome:R-MTU-868688
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mycobacterium-trehalose-biosynthesis.yaml
    role: maintained pathway record
  acceptance_checks:
  - Distinguish residual activity without added cation from manganese-dependent activity
    and document assay controls.
  - Write any supported edge change through native history, regenerate and validate,
    then save a successor assessment.
limitations:
- Agent self-review, not independent or human approval.
- Original publications, metadata abstracts, derived web renderings and database annotations
  are explicitly distinguished.
- CBORG quota exceeded; bounded shared-library retrieval timeouts do not establish
  remote absence.
- TreY/TreZ isolated H37Rv primary methods remain unavailable; retained catalytic
  assignments are source-scoped.
- Mn cofactor annotation does not establish Mn-specific stimulation in the inspected
  2005 cation panel.
- Polymer chain lengths, protein constructs, orthologs and assay conditions remain
  distinct.
- TreZ native product pointer conflicts with its reaction description and independent
  UniProt annotation; corrected trehalose product is explicitly justified.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- Inherited evidence entries retain their original inspection dates and describe predecessor
  observations. Current native and followup entries identify the changed representation;
  historical counts and access statements are not asserted as current facts.
- Continue the manganese-support finding unchanged in scope; distinguish residual
  no-added-metal activity from a manganese-dependent response.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261214T210219Z-mtu-trehalose-causal-graph
  relationship: Scientific successor retaining every prior finding and its exact lineage.
notes:
- The native correction and fresh full verification precede this assessment. This
  document does not establish independent approval or completion of the entire corpus.
- Saved review files still require complete reading before checkpoint finalization.
```
