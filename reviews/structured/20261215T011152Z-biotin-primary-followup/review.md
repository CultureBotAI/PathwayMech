# Scientific successor review of biotin biosynthesis I

- Review: 20261215T011152Z-biotin-primary-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T01:11:45.802689Z
- Finished UTC: 2026-12-15T01:11:52.320725Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 126-edge bacterial biotin graph gains source-grounded conditional ACP reactive-part chemistry and eight balance checks, alongside stronger BioF bypass evidence. The common-carrier assumption is explicit. First-condensation catalyst identity and exact intermediate stereochemistry remain unresolved.

## Scope And Provenance

Complete current microbial record and generated projection; source-specific followup and explicit predecessor finding reassessment.

Selection: One exact record from the thirteen applied primary-evidence followups.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 825efba96231630de7b4173074d13bceb224ada7.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | data/pathways/biotin-biosynthesis-i.yaml | maintained | biotin biosynthesis I |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just sssom-export | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/kgx | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just lint | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just validate-strict | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just validate-history | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just check-pages | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just validate | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | The recorded repository command completed successfully on the applied inputs; scientific support is assessed separately. |
| just test | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | 8344 passed, 3 skipped, 22 warnings in 2449.30s (0:40:49) |
| git diff --check | passed | True | MetaCyc:BIOTIN-BIOSYNTHESIS-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Current microbial pathway and source-scoped causal representation

graph: supported. Targets: MetaCyc:BIOTIN-BIOSYNTHESIS-PWY.

The 126-edge bacterial biotin graph gains source-grounded conditional ACP reactive-part chemistry and eight balance checks, alongside stronger BioF bypass evidence. The common-carrier assumption is explicit. First-condensation catalyst identity and exact intermediate stereochemistry remain unresolved.

### Followup experiments, identity and preparation limits

evidence: supported. Targets: MetaCyc:BIOTIN-BIOSYNTHESIS-PWY.

The candidate adds source-grounded conditional reactive-part formulas and eight balance checks, with explicit common ACP-backbone assumptions. These checks are stronger than the prior unverified-formula state; exact intermediate stereochemistry and identity remain bounded.

### Finding disposition and remaining scientific limits

completeness: concern. Targets: MetaCyc:BIOTIN-BIOSYNTHESIS-PWY.

Continue the first-condensation catalyst finding. Narrow the ACP finding to exact stereochemistry/intermediate identity; remove the obsolete claim that no independently source-grounded conditional reactive-part balance exists. Distinguish the three newly verified shared originals from older pending publication receipts.

### Native and generated agreement

representation: supported. Targets: MetaCyc:BIOTIN-BIOSYNTHESIS-PWY.

Complete final projection reading and all target edge comparisons preserve the current biological assertions and their qualifications.

## Findings

### first-condensation-enzyme: The first ACP condensation lacks a uniquely verified catalyst

major / open / confirmed; issue key: biotin-20261212-first-condensation-enzyme.

MetaCyc:RXN-11474 is represented with source-supported chemistry but no exact E. coli catalyst edge. The inspected sources exclude the older FabH assignment without identifying a unique FabB/F enzyme.

### generic-acp-formulas: Exact ACP intermediate identity remains bounded after conditional balance validation

major / open / confirmed; issue key: biotin-20261212-generic-acp-formulas.

The original source diagrams now ground conditional reactive-part formulas, and all eight native reactions have element/charge checks under an explicit common ACP-backbone assumption. This resolves the prior lack of an independently source-grounded conditional balance. Exact intermediate stereochemistry and whole-carrier identity remain insufficiently resolved; conditional cancellation of a common carrier is not a verified whole-state molecular formula. The existing finding continues with that narrower scope.

## Recommended Actions And Acceptance Checks

### resolve-first-condensation

Inspect enzyme-specific E. coli first-condensation experiments, including any applicable complete reconstitution studies; add an assignment only if the exact substrate and protein identity are established.

- Retain inspected primary Methods, construct and substrate identity.
- Write supported changes through native history and save a successor scientific review.

### ground-acp-formulas

Resolve exact ACP intermediate stereochemistry, carrier-state identity and mapping against inspected sources. Retain and recheck the existing conditional balances only when a changed identity or formula warrants it; do not describe their source grounding as absent.

- Exact chemical identity, stereochemistry and carrier-state mapping must be supported.
- Do not invent formulas merely to force balance.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | Exact MetaCyc objects, directed Rhea and pinned ChEBI authority; native-reading-receipt.json; formal-chemistry-check.json; native-fas-chemistry-check.json | supports | Historical observation preserved from predecessor 20261213T094849Z-biotin-bacteria-causal-graph: Fourteen activities retain 73 material roles and 13 ordered chemical connections. All six Rhea activities independently balance. The eight native fatty-acid reactions match all 38 source roles, but seven generic ACP intermediate classes lack an independently verified whole-state formula. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| identity | Complete baseline and private draft with endpoint qualifiers; baseline-record-reading-receipt.json; protein-reading-receipt.json; draft-reading-receipt.json | supports | Historical observation preserved from predecessor 20261213T094849Z-biotin-bacteria-causal-graph: Existing E. coli pathway taxa and 10 reviewed K-12 protein identities are retained. Source organism, genomic donor, recombinant host and actual assay preparation remain distinct; B. cereus BioC does not become an E. coli purified-protein experiment. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| primary | PMID:22965231; PMID:23045647; PMID:29054876; PMID:20961145; PMID:14704425; Source-specific primary reading receipts and selected original/derived evidence files | supports | Historical observation preserved from predecessor 20261213T094849Z-biotin-bacteria-causal-graph: Inspected primary evidence distinguishes BioC homolog assays, inactive BioH structural trapping, direct ACP-dependent BioF catalysis and BioB electron-transfer conditions. Tagged preparations, coupled ordering assays and turnover-dependent cluster occupancy remain qualified. Two of each BioB cluster are represented only for the fully loaded annotated dimer. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| boundaries | Selected source acquisition, original-hash comparison and challenge rejection; historical-source-gaps.json; primary reading receipts; preview-curation.json | supports | Historical observation preserved from predecessor 20261213T094849Z-biotin-bacteria-causal-graph: The first condensation reaction lacks a uniquely established E. coli FabB/F catalyst. The inspected 2024 BioC abstract concerns other bacterial homologs and does not close that gap. Historical primary page claims were narrowed to current inspected scope; originals remain in provenance. Web text lacks original figure/SI inspection and several older studies remain abstracts. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| projection | data/pathways/biotin-biosynthesis-i.yaml; pages/records/MetaCyc_BIOTIN-BIOSYNTHESIS-PWY.html; Complete maintained record and generated components, edge/evidence tables, references and history; all target KGX edges | supports | Historical observation preserved from predecessor 20261213T094849Z-biotin-bacteria-causal-graph: Complete target and generated semantic projection read; all 126 KGX edges compared against maintained endpoints, evidence arrays and construct qualifiers. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| acquisition | CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/biotin-bacteria-sources.json; Claim-specific primary methods/results and exact native source objects; original hashes and library receipts | supports | Historical observation preserved from predecessor 20261213T094849Z-biotin-bacteria-causal-graph: Selected evidence files and truthful provenance are retained. A pending Drive publication is not claimed as shared availability. The current followup assessment below supersedes any changed source availability, counts or mechanistic scope. |
| current-native | data/pathways/biotin-biosynthesis-i.yaml; Complete applied native record, including all participants, reactions, edge evidence, source references and qualifiers. | supports | The current record has 126 edges and 76 references. Exact final inputs were inspected; new claims retain the source and preparation limits documented in the current curation report. |
| current-followup | research/causal_graphs/2026-12-10/final-primary-followups-curation.json; The biotin record, exact source-specific candidate and primary-evidence bindings; corresponding native edge and nested-mechanism evidence locators. | supports | The candidate adds source-grounded conditional reactive-part formulas and eight balance checks, with explicit common ACP-backbone assumptions. These checks are stronger than the prior unverified-formula state; exact intermediate stereochemistry and identity remain bounded. |
| current-projection | Final generated page and KGX export for MetaCyc:BIOTIN-BIOSYNTHESIS-PWY; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/final-output-checks.json | supports | The full candidate projection and all final residual changes and new history were read. Final edge endpoints, predicates, coefficients, references, evidence and qualifiers agree with the native record. |
| predecessor-lineage | reviews/structured/20261213T094849Z-biotin-bacteria-causal-graph/review.yaml; Exact immutable predecessor and its linked finding history. | context_only | Continue the first-condensation catalyst finding. Narrow the ACP finding to exact stereochemistry/intermediate identity; remove the obsolete claim that no independently source-grounded conditional reactive-part balance exists. Distinguish the three newly verified shared originals from older pending publication receipts. |

## Limits And Additional Notes

- Agent self-review, not independent or human approval.
- The first condensation reaction lacks a uniquely established E. coli FabB/F catalyst. The inspected 2024 BioC abstract concerns other bacterial homologs and does not close that gap. Historical primary page claims were narrowed to current inspected scope; originals remain in provenance. Web text lacks original figure/SI inspection and several older studies remain abstracts.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- Inherited evidence entries retain their original inspection dates and describe predecessor observations. Current native and followup entries identify the changed representation; historical counts and access statements are not asserted as current facts.
- Continue the first-condensation catalyst finding. Narrow the ACP finding to exact stereochemistry/intermediate identity; remove the obsolete claim that no independently source-grounded conditional reactive-part balance exists. Distinguish the three newly verified shared originals from older pending publication receipts.
- The native correction and fresh full verification precede this assessment. This document does not establish independent approval or completion of the entire corpus.
- Saved review files still require complete reading before checkpoint finalization.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T011152Z-biotin-primary-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of biotin biosynthesis I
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
summary: The 126-edge bacterial biotin graph gains source-grounded conditional ACP
  reactive-part chemistry and eight balance checks, alongside stronger BioF bypass
  evidence. The common-carrier assumption is explicit. First-condensation catalyst
  identity and exact intermediate stereochemistry remain unresolved.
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
  - path: data/pathways/biotin-biosynthesis-i.yaml
    sha256: b9f8ff4062a70dc659b4729bd26628ab3a81ae29270c27dcecd1eb920458931e
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 04a914058eed153260c681f4f131cb9aff7063693d7f36b18a4d088b01659ba9
    role: context
  - path: research/causal_graphs/2026-12-10/biotin-original-reactive-part-balances.json
    sha256: b1c7fafabae4688110317d8e9f7b2516b8356d1f6275504d4e4b9c79abd0c604
    role: context
  - path: research/causal_graphs/2026-12-10/final-primary-followups-curation.json
    sha256: 799cdff39608e9fae06eb062cb3ef6f364d7fac5f8b9e1cba72dacb225c69eeb
    role: context
  - path: reviews/structured/20261213T094849Z-biotin-bacteria-causal-graph/review.yaml
    sha256: fbc236a4192bb310dbc26e7a2ea5d747d4755db6e37ef7f9dfafd46acec210d5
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
- target_id: MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
  path: data/pathways/biotin-biosynthesis-i.yaml
  label: biotin biosynthesis I
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/biotin-biosynthesis-i.yaml
    role: maintained pathway record
scope:
  description: Complete current microbial record and generated projection; source-specific
    followup and explicit predecessor finding reassessment.
  selection: One exact record from the thirteen applied primary-evidence followups.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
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
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/kgx
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: The recorded repository command completed successfully on the applied inputs;
    scientific support is assessed separately.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8344 passed, 3 skipped, 22 warnings in 2449.30s (0:40:49)
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
evidence:
- evidence_id: native
  kind: database
  reference: Exact MetaCyc objects, directed Rhea and pinned ChEBI authority
  locator: native-reading-receipt.json; formal-chemistry-check.json; native-fas-chemistry-check.json
  summary: 'Historical observation preserved from predecessor 20261213T094849Z-biotin-bacteria-causal-graph:
    Fourteen activities retain 73 material roles and 13 ordered chemical connections.
    All six Rhea activities independently balance. The eight native fatty-acid reactions
    match all 38 source roles, but seven generic ACP intermediate classes lack an
    independently verified whole-state formula. The current followup assessment below
    supersedes any changed source availability, counts or mechanistic scope.'
  accessed_at: '2026-12-13T09:48:49Z'
  support: supports
- evidence_id: identity
  kind: record_content
  reference: Complete baseline and private draft with endpoint qualifiers
  locator: baseline-record-reading-receipt.json; protein-reading-receipt.json; draft-reading-receipt.json
  summary: 'Historical observation preserved from predecessor 20261213T094849Z-biotin-bacteria-causal-graph:
    Existing E. coli pathway taxa and 10 reviewed K-12 protein identities are retained.
    Source organism, genomic donor, recombinant host and actual assay preparation
    remain distinct; B. cereus BioC does not become an E. coli purified-protein experiment.
    The current followup assessment below supersedes any changed source availability,
    counts or mechanistic scope.'
  accessed_at: '2026-12-13T09:48:49Z'
  support: supports
- evidence_id: primary
  kind: primary_source
  reference: PMID:22965231; PMID:23045647; PMID:29054876; PMID:20961145; PMID:14704425
  locator: Source-specific primary reading receipts and selected original/derived
    evidence files
  summary: 'Historical observation preserved from predecessor 20261213T094849Z-biotin-bacteria-causal-graph:
    Inspected primary evidence distinguishes BioC homolog assays, inactive BioH structural
    trapping, direct ACP-dependent BioF catalysis and BioB electron-transfer conditions.
    Tagged preparations, coupled ordering assays and turnover-dependent cluster occupancy
    remain qualified. Two of each BioB cluster are represented only for the fully
    loaded annotated dimer. The current followup assessment below supersedes any changed
    source availability, counts or mechanistic scope.'
  accessed_at: '2026-12-13T09:48:49Z'
  support: supports
- evidence_id: boundaries
  kind: search
  reference: Selected source acquisition, original-hash comparison and challenge rejection
  locator: historical-source-gaps.json; primary reading receipts; preview-curation.json
  summary: 'Historical observation preserved from predecessor 20261213T094849Z-biotin-bacteria-causal-graph:
    The first condensation reaction lacks a uniquely established E. coli FabB/F catalyst.
    The inspected 2024 BioC abstract concerns other bacterial homologs and does not
    close that gap. Historical primary page claims were narrowed to current inspected
    scope; originals remain in provenance. Web text lacks original figure/SI inspection
    and several older studies remain abstracts. The current followup assessment below
    supersedes any changed source availability, counts or mechanistic scope.'
  search_scope: Exact selected pathway claims and named primary leads; local recovery
    included hidden and ignored files. Selected source mismatch does not establish
    global absence.
  accessed_at: '2026-12-13T09:48:49Z'
  support: supports
- evidence_id: projection
  kind: record_content
  reference: data/pathways/biotin-biosynthesis-i.yaml; pages/records/MetaCyc_BIOTIN-BIOSYNTHESIS-PWY.html
  locator: Complete maintained record and generated components, edge/evidence tables,
    references and history; all target KGX edges
  accessed_at: '2026-12-13T09:48:49Z'
  support: supports
  summary: 'Historical observation preserved from predecessor 20261213T094849Z-biotin-bacteria-causal-graph:
    Complete target and generated semantic projection read; all 126 KGX edges compared
    against maintained endpoints, evidence arrays and construct qualifiers. The current
    followup assessment below supersedes any changed source availability, counts or
    mechanistic scope.'
- evidence_id: acquisition
  kind: search
  reference: CBORG Tavily/Valency; web; literature CLI; research/causal_graphs/2026-12-10/biotin-bacteria-sources.json
  locator: Claim-specific primary methods/results and exact native source objects;
    original hashes and library receipts
  accessed_at: '2026-12-13T09:48:49Z'
  support: supports
  summary: 'Historical observation preserved from predecessor 20261213T094849Z-biotin-bacteria-causal-graph:
    Selected evidence files and truthful provenance are retained. A pending Drive
    publication is not claimed as shared availability. The current followup assessment
    below supersedes any changed source availability, counts or mechanistic scope.'
  search_scope: Bounded to this microbial pathway and its exact evidence. Hidden and
    ignored local inputs included when establishing absence; no whole-corpus scientific
    verdict.
- evidence_id: current-native
  kind: record_content
  reference: data/pathways/biotin-biosynthesis-i.yaml
  locator: Complete applied native record, including all participants, reactions,
    edge evidence, source references and qualifiers.
  accessed_at: '2026-12-15T01:11:52.320725Z'
  support: supports
  snapshot_sha256: b9f8ff4062a70dc659b4729bd26628ab3a81ae29270c27dcecd1eb920458931e
  summary: The current record has 126 edges and 76 references. Exact final inputs
    were inspected; new claims retain the source and preparation limits documented
    in the current curation report.
- evidence_id: current-followup
  kind: record_content
  reference: research/causal_graphs/2026-12-10/final-primary-followups-curation.json
  locator: The biotin record, exact source-specific candidate and primary-evidence
    bindings; corresponding native edge and nested-mechanism evidence locators.
  accessed_at: '2026-12-15T01:11:52.320725Z'
  support: supports
  snapshot_sha256: 799cdff39608e9fae06eb062cb3ef6f364d7fac5f8b9e1cba72dacb225c69eeb
  summary: The candidate adds source-grounded conditional reactive-part formulas and
    eight balance checks, with explicit common ACP-backbone assumptions. These checks
    are stronger than the prior unverified-formula state; exact intermediate stereochemistry
    and identity remain bounded.
- evidence_id: current-projection
  kind: record_content
  reference: Final generated page and KGX export for MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/post131-combined13/final-output-checks.json
  accessed_at: '2026-12-15T01:11:52.320725Z'
  support: supports
  summary: The full candidate projection and all final residual changes and new history
    were read. Final edge endpoints, predicates, coefficients, references, evidence
    and qualifiers agree with the native record.
- evidence_id: predecessor-lineage
  kind: record_content
  reference: reviews/structured/20261213T094849Z-biotin-bacteria-causal-graph/review.yaml
  locator: Exact immutable predecessor and its linked finding history.
  accessed_at: '2026-12-15T01:11:52.320725Z'
  support: context_only
  snapshot_sha256: fbc236a4192bb310dbc26e7a2ea5d747d4755db6e37ef7f9dfafd46acec210d5
  summary: Continue the first-condensation catalyst finding. Narrow the ACP finding
    to exact stereochemistry/intermediate identity; remove the obsolete claim that
    no independently source-grounded conditional reactive-part balance exists. Distinguish
    the three newly verified shared originals from older pending publication receipts.
assessments:
- assessment_id: current-scope
  area: graph
  topic: Current microbial pathway and source-scoped causal representation
  outcome: supported
  summary: The 126-edge bacterial biotin graph gains source-grounded conditional ACP
    reactive-part chemistry and eight balance checks, alongside stronger BioF bypass
    evidence. The common-carrier assumption is explicit. First-condensation catalyst
    identity and exact intermediate stereochemistry remain unresolved.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
  evidence_ids:
  - current-native
  - current-followup
  - predecessor-lineage
- assessment_id: current-evidence
  area: evidence
  topic: Followup experiments, identity and preparation limits
  outcome: supported
  summary: The candidate adds source-grounded conditional reactive-part formulas and
    eight balance checks, with explicit common ACP-backbone assumptions. These checks
    are stronger than the prior unverified-formula state; exact intermediate stereochemistry
    and identity remain bounded.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
  evidence_ids:
  - current-followup
  - current-native
- assessment_id: remaining-scope
  area: completeness
  topic: Finding disposition and remaining scientific limits
  outcome: concern
  summary: Continue the first-condensation catalyst finding. Narrow the ACP finding
    to exact stereochemistry/intermediate identity; remove the obsolete claim that
    no independently source-grounded conditional reactive-part balance exists. Distinguish
    the three newly verified shared originals from older pending publication receipts.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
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
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
  evidence_ids:
  - current-projection
findings:
- finding_id: first-condensation-enzyme
  issue_key: biotin-20261212-first-condensation-enzyme
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: The first ACP condensation lacks a uniquely verified catalyst
  description: MetaCyc:RXN-11474 is represented with source-supported chemistry but
    no exact E. coli catalyst edge. The inspected sources exclude the older FabH assignment
    without identifying a unique FabB/F enzyme.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
  field_paths:
  - mechanistic_edges
  evidence_ids:
  - native
  - primary
  - boundaries
  - current-native
  - current-followup
  - predecessor-lineage
  normalization_reason: A represented reaction and pathway-level genetic support do
    not establish an exact enzyme assignment.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/biotin-biosynthesis-i.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261213T094849Z-biotin-bacteria-causal-graph
    finding_id: first-condensation-enzyme
- finding_id: generic-acp-formulas
  issue_key: biotin-20261212-generic-acp-formulas
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Exact ACP intermediate identity remains bounded after conditional balance
    validation
  description: The original source diagrams now ground conditional reactive-part formulas,
    and all eight native reactions have element/charge checks under an explicit common
    ACP-backbone assumption. This resolves the prior lack of an independently source-grounded
    conditional balance. Exact intermediate stereochemistry and whole-carrier identity
    remain insufficiently resolved; conditional cancellation of a common carrier is
    not a verified whole-state molecular formula. The existing finding continues with
    that narrower scope.
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
  field_paths:
  - participants
  - mechanistic_edges
  evidence_ids:
  - native
  - boundaries
  - current-native
  - current-followup
  - predecessor-lineage
  normalization_reason: Matching source equations does not independently validate
    generic ACP intermediate formulas.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/biotin-biosynthesis-i.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261213T094849Z-biotin-bacteria-causal-graph
    finding_id: generic-acp-formulas
actions:
- action_id: resolve-first-condensation
  description: Inspect enzyme-specific E. coli first-condensation experiments, including
    any applicable complete reconstitution studies; add an assignment only if the
    exact substrate and protein identity are established.
  finding_ids:
  - first-condensation-enzyme
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/biotin-biosynthesis-i.yaml
    role: maintained pathway record
  acceptance_checks:
  - Retain inspected primary Methods, construct and substrate identity.
  - Write supported changes through native history and save a successor scientific
    review.
- action_id: ground-acp-formulas
  description: Resolve exact ACP intermediate stereochemistry, carrier-state identity
    and mapping against inspected sources. Retain and recheck the existing conditional
    balances only when a changed identity or formula warrants it; do not describe
    their source grounding as absent.
  finding_ids:
  - generic-acp-formulas
  target_ids:
  - MetaCyc:BIOTIN-BIOSYNTHESIS-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/biotin-biosynthesis-i.yaml
    role: maintained pathway record
  acceptance_checks:
  - Exact chemical identity, stereochemistry and carrier-state mapping must be supported.
  - Do not invent formulas merely to force balance.
limitations:
- Agent self-review, not independent or human approval.
- The first condensation reaction lacks a uniquely established E. coli FabB/F catalyst.
  The inspected 2024 BioC abstract concerns other bacterial homologs and does not
  close that gap. Historical primary page claims were narrowed to current inspected
  scope; originals remain in provenance. Web text lacks original figure/SI inspection
  and several older studies remain abstracts.
- Remaining corpus entries require their own scientific review.
- Only explicitly successful library receipts establish shared publication.
- Inherited evidence entries retain their original inspection dates and describe predecessor
  observations. Current native and followup entries identify the changed representation;
  historical counts and access statements are not asserted as current facts.
- Continue the first-condensation catalyst finding. Narrow the ACP finding to exact
  stereochemistry/intermediate identity; remove the obsolete claim that no independently
  source-grounded conditional reactive-part balance exists. Distinguish the three
  newly verified shared originals from older pending publication receipts.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261213T094849Z-biotin-bacteria-causal-graph
  relationship: Scientific successor retaining every prior finding and its exact lineage.
notes:
- The native correction and fresh full verification precede this assessment. This
  document does not establish independent approval or completion of the entire corpus.
- Saved review files still require complete reading before checkpoint finalization.
```
