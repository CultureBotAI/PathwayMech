# Scientific successor review of mannose degradation

- Review: 20261215T143113Z-mannose-historical-isozyme-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T14:30:40.269880Z
- Finished UTC: 2026-12-15T14:31:13.280409Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 41-edge yeast pathway now grounds both Hxk1 and Hxk2 mannose-phosphorylation branches in a historical strain comparison. Lobo and Maitra report faster mannose phosphorylation in strains bearing P1 than strains bearing P2. Purified Hxk1 mannose kinetics, the method for the 1977 strain rates and the mannose-specific coupling and product verification for the later Hxk2 assay remain open.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 55efc0b5d23d60b71dfcc3681438f9ff54771012.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-1743 | data/pathways/mannose-degradation.yaml | maintained | mannose degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-1743 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-1743 | 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-1743 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY3O-1743.

The 41-edge yeast pathway now grounds both Hxk1 and Hxk2 mannose-phosphorylation branches in a historical strain comparison. Lobo and Maitra report faster mannose phosphorylation in strains bearing P1 than strains bearing P2. Purified Hxk1 mannose kinetics, the method for the 1977 strain rates and the mannose-specific coupling and product verification for the later Hxk2 assay remain open.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-1743.

Starting from a Saccharomyces cerevisiae mutant deficient in glucokinase and both hexokinases, the authors obtained strains carrying single glucose-phosphorylating enzymes. Their abstract reports the P1-versus-P2 ranking for mannose alongside fructose and glucose. Independent structural-gene evidence ties P1 and P2 to HXK1 and HXK2. The 1989 Hxk2 study separately reports mannose kinetics for both full-length protein and its amino-terminal deletion. The retained 1995 source reports condition-specific mRNA levels. The 1977 abstract resolves the substrate and strain-level comparison. Its fructose/glucose ratios describe partially purified P1, P2 and an altered P1 preparation. Mannose-specific purified rates, alleles, assay design and conditions cannot be recovered from those ratios. Hxk2 kinetic values and construct details remain confined to their independent 1989 assay. The Pmi40 and Emi2 results retain their existing contexts.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: gomodel:YeastPathways_PWY3O-1743.

Retain the immediate and older occurrences of hexokinase-mannose-assays. The 1977 report establishes substrate-specific strain evidence for both branches, narrowing the previous Hxk1 evidence gap to purified mannose kinetics, assay details and reference-allele correspondence. The residual Hxk2 coupling and product-verification limits persist.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-1743.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### hexokinase-mannose-assays: Purified Hxk1 mannose kinetics and mannose-specific assay details remain unresolved

major / open / confirmed; issue key: mannose-yeast-20261212-hexokinase-mannose.

The 1977 single-enzyme strain comparison reports faster mannose phosphorylation for P1-bearing strains than for P2-bearing strains. Its deposited abstract gives purified enzyme comparisons for fructose and glucose, and leaves mannose-specific enzymology, genetic backgrounds and rates unresolved. The 1989 study directly measured Hxk2 mannose kinetics. The specific coupling procedure and independent identification of the measured phosphate product remain unclear. Native physiological flux is unresolved.

## Recommended Actions And Acceptance Checks

### inspect-hexokinase-mannose-assays

Recover the original 1977 methods and tables or another primary purified Hxk1 mannose assay. Verify the strain and protein identities, quantitative mannose rates, co-substrates, product checks and normalizations. Inspect evidence for the mannose-specific coupling step in the 1989 Hxk2 experiment.

- Verify exact yeast isozyme, preparation, mannose substrate, product, co-substrate, controls and experimental conditions.
- Update through native curation/history, regenerate projections, pass required checks and save a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/mannose-degradation.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 41 top-level edges, 0 detailed contexts, and 17 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261215T011152Z-mannose-primary-followup/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Retain the immediate and older occurrences of hexokinase-mannose-assays. The 1977 report establishes substrate-specific strain evidence for both branches, narrowing the previous Hxk1 evidence gap to purified mannose kinetics, assay details and reference-allele correspondence. The residual Hxk2 coupling and product-verification limits persist. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-1743; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | Starting from a Saccharomyces cerevisiae mutant deficient in glucokinase and both hexokinases, the authors obtained strains carrying single glucose-phosphorylating enzymes. Their abstract reports the P1-versus-P2 ranking for mannose alongside fructose and glucose. Independent structural-gene evidence ties P1 and P2 to HXK1 and HXK2. The 1989 Hxk2 study separately reports mannose kinetics for both full-length protein and its amino-terminal deletion. The retained 1995 source reports condition-specific mRNA levels. |
| 1977-isozyme-strains | PMID:332086; Indian Academy of Sciences item 31314, archived authors’ abstract, single-enzyme genetic crosses and P1 versus P2 strain result. DOI 10.1016/0003-9861(77)90544-6. | supports | The abstract reports the mannose phosphorylation ranking for strains carrying one hexokinase. The partially purified enzyme ratios concern fructose relative to glucose. Quantitative mannose kinetics and assay conditions are unavailable from the inspected source. |

## Limits And Additional Notes

- The IAS item supplies the authors’ abstract. The original 1977 Methods and tables remain unavailable. The strain-level comparison provides a relative ranking with unidentified assay conditions and reference alleles.
- Hxk2 mannose coupling chemistry and independent product verification, endogenous Emi2 mannose flux, native metal occupancy, universal protein assemblies and in vivo branch rates remain unresolved. Hxk2 transcript levels and double-null growth rescue each retain their reported organism and assay scope.
- This is an agent self-review. The selected author abstract is verified in the local literature catalog and Drive publication is pending.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T143113Z-mannose-historical-isozyme-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of mannose degradation
started_at: '2026-12-15T14:30:40.269880Z'
finished_at: '2026-12-15T14:31:13.280409Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent curated and reassessed the pathway; no independent
    or human approval is claimed.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: needs_curation
scientific_review: true
summary: The 41-edge yeast pathway now grounds both Hxk1 and Hxk2 mannose-phosphorylation
  branches in a historical strain comparison. Lobo and Maitra report faster mannose
  phosphorylation in strains bearing P1 than strains bearing P2. Purified Hxk1 mannose
  kinetics, the method for the 1977 strain rates and the mannose-specific coupling
  and product verification for the later Hxk2 assay remain open.
source:
  git_revision: 55efc0b5d23d60b71dfcc3681438f9ff54771012
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 38dc8dd0f81b9809c1825bdf76c95073783616eaaffd4b5466e46342bbf9af97
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: e51da6a8a7b52f3eb58b316a5f4ce1e3582dad89180e97674028061bd132f2c0
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: a22108341dfec5720b243e7ee1b1750bc8ecbda1f953d9929648eb5cffe0b67c
    role: context
  - path: data/pathways/mannose-degradation.yaml
    sha256: 8511b1cf90520a8394b89a4cfc9644ab8f6c14bfd1db5de35d9cdc3072ca3108
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: e72f447ca03b947a1f9176a72c3fed1f6e7592ace95007b2a74c115c58d6a6d9
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json
    sha256: e1aea8e288fa8f0c740aef564725c06560b3eec3a5b4525a28e69ac3a168926e
    role: context
  - path: reviews/structured/20261215T011152Z-mannose-primary-followup/review.yaml
    sha256: fda3cad5b9bd0d07d5c30213048be8a9d5e8377d414cd94343f8b8b565998414
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: 2e45ba21ec5df6232a0675cc4e09e9442fd10abec7185bf55e842a296f2a3a64
    role: context
  - path: src/pathwaymech/reaction_mechanisms.py
    sha256: 6b9efe0e147ba6356fd7a686bbc8f6325902224f15bcf62ee08a974c37a28d07
    role: context
  - path: src/pathwaymech/schema.py
    sha256: 2cccc606f5e21deacf581271dc542b15f9c46200a2ec5da259815d1a925cb3ed
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 6b405883e9f4acc68a659cc2f880510cf522294f664a2fcfe1d513af97851484
    role: context
targets:
- target_id: gomodel:YeastPathways_PWY3O-1743
  path: data/pathways/mannose-degradation.yaml
  label: mannose degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mannose-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-1743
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
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43)
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/mannose-degradation.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: supports
  snapshot_sha256: 8511b1cf90520a8394b89a4cfc9644ab8f6c14bfd1db5de35d9cdc3072ca3108
  summary: The current native record has 41 top-level edges, 0 detailed contexts,
    and 17 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T011152Z-mannose-primary-followup/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: context_only
  snapshot_sha256: fda3cad5b9bd0d07d5c30213048be8a9d5e8377d414cd94343f8b8b565998414
  summary: Retain the immediate and older occurrences of hexokinase-mannose-assays.
    The 1977 report establishes substrate-specific strain evidence for both branches,
    narrowing the previous Hxk1 evidence gap to purified mannose kinetics, assay details
    and reference-allele correspondence. The residual Hxk2 coupling and product-verification
    limits persist.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-1743
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-output-checks.json
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: supports
  summary: Complete candidate projection reading and lossless comparison followed
    by every final residual and new history. Target KGX edges, nested contexts, evidence,
    qualifiers and coefficients match the native record; unrelated records and mappings
    remain unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings; implementation scope and source-access limits.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: supports
  snapshot_sha256: e1aea8e288fa8f0c740aef564725c06560b3eec3a5b4525a28e69ac3a168926e
  summary: Starting from a Saccharomyces cerevisiae mutant deficient in glucokinase
    and both hexokinases, the authors obtained strains carrying single glucose-phosphorylating
    enzymes. Their abstract reports the P1-versus-P2 ranking for mannose alongside
    fructose and glucose. Independent structural-gene evidence ties P1 and P2 to HXK1
    and HXK2. The 1989 Hxk2 study separately reports mannose kinetics for both full-length
    protein and its amino-terminal deletion. The retained 1995 source reports condition-specific
    mRNA levels.
- evidence_id: 1977-isozyme-strains
  kind: primary_source
  reference: PMID:332086
  locator: Indian Academy of Sciences item 31314, archived authors’ abstract, single-enzyme
    genetic crosses and P1 versus P2 strain result. DOI 10.1016/0003-9861(77)90544-6.
  support: supports
  snapshot_sha256: a64be2f6587950ed14b97238728159e42bc6bcc783d4dd491551e65ea3a0d6c5
  summary: The abstract reports the mannose phosphorylation ranking for strains carrying
    one hexokinase. The partially purified enzyme ratios concern fructose relative
    to glucose. Quantitative mannose kinetics and assay conditions are unavailable
    from the inspected source.
  accessed_at: '2026-12-15T14:31:13.280409Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The 41-edge yeast pathway now grounds both Hxk1 and Hxk2 mannose-phosphorylation
    branches in a historical strain comparison. Lobo and Maitra report faster mannose
    phosphorylation in strains bearing P1 than strains bearing P2. Purified Hxk1 mannose
    kinetics, the method for the 1977 strain rates and the mannose-specific coupling
    and product verification for the later Hxk2 assay remain open.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  evidence_ids:
  - native
  - 1977-isozyme-strains
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Starting from a Saccharomyces cerevisiae mutant deficient in glucokinase
    and both hexokinases, the authors obtained strains carrying single glucose-phosphorylating
    enzymes. Their abstract reports the P1-versus-P2 ranking for mannose alongside
    fructose and glucose. Independent structural-gene evidence ties P1 and P2 to HXK1
    and HXK2. The 1989 Hxk2 study separately reports mannose kinetics for both full-length
    protein and its amino-terminal deletion. The retained 1995 source reports condition-specific
    mRNA levels. The 1977 abstract resolves the substrate and strain-level comparison.
    Its fructose/glucose ratios describe partially purified P1, P2 and an altered
    P1 preparation. Mannose-specific purified rates, alleles, assay design and conditions
    cannot be recovered from those ratios. Hxk2 kinetic values and construct details
    remain confined to their independent 1989 assay. The Pmi40 and Emi2 results retain
    their existing contexts.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  evidence_ids:
  - native
  - 1977-isozyme-strains
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: Retain the immediate and older occurrences of hexokinase-mannose-assays.
    The 1977 report establishes substrate-specific strain evidence for both branches,
    narrowing the previous Hxk1 evidence gap to purified mannose kinetics, assay details
    and reference-allele correspondence. The residual Hxk2 coupling and product-verification
    limits persist.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  evidence_ids:
  - native
  - 1977-isozyme-strains
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  evidence_ids:
  - projection
findings:
- finding_id: hexokinase-mannose-assays
  issue_key: mannose-yeast-20261212-hexokinase-mannose
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Purified Hxk1 mannose kinetics and mannose-specific assay details remain
    unresolved
  description: The 1977 single-enzyme strain comparison reports faster mannose phosphorylation
    for P1-bearing strains than for P2-bearing strains. Its deposited abstract gives
    purified enzyme comparisons for fructose and glucose, and leaves mannose-specific
    enzymology, genetic backgrounds and rates unresolved. The 1989 study directly
    measured Hxk2 mannose kinetics. The specific coupling procedure and independent
    identification of the measured phosphate product remain unclear. Native physiological
    flux is unresolved.
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  field_paths:
  - mechanistic_edges
  evidence_ids:
  - native
  - 1977-isozyme-strains
  - predecessor
  normalization_reason: The P1-versus-P2 mannose ranking is a strain result. Purified
    substrate-specific kinetics, product identification and physiological flux require
    their own experimental support.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mannose-degradation.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T101442Z-mannose-yeast-causal-graph
    finding_id: hexokinase-mannose-assays
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T120535Z-mannose-evidence-followup
    finding_id: hexokinase-mannose-assays
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T011152Z-mannose-primary-followup
    finding_id: hexokinase-mannose-assays
actions:
- action_id: inspect-hexokinase-mannose-assays
  description: Recover the original 1977 methods and tables or another primary purified
    Hxk1 mannose assay. Verify the strain and protein identities, quantitative mannose
    rates, co-substrates, product checks and normalizations. Inspect evidence for
    the mannose-specific coupling step in the 1989 Hxk2 experiment.
  finding_ids:
  - hexokinase-mannose-assays
  target_ids:
  - gomodel:YeastPathways_PWY3O-1743
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/mannose-degradation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify exact yeast isozyme, preparation, mannose substrate, product, co-substrate,
    controls and experimental conditions.
  - Update through native curation/history, regenerate projections, pass required
    checks and save a successor scientific assessment.
limitations:
- The IAS item supplies the authors’ abstract. The original 1977 Methods and tables
  remain unavailable. The strain-level comparison provides a relative ranking with
  unidentified assay conditions and reference alleles.
- Hxk2 mannose coupling chemistry and independent product verification, endogenous
  Emi2 mannose flux, native metal occupancy, universal protein assemblies and in vivo
  branch rates remain unresolved. Hxk2 transcript levels and double-null growth rescue
  each retain their reported organism and assay scope.
- This is an agent self-review. The selected author abstract is verified in the local
  literature catalog and Drive publication is pending.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T011152Z-mannose-primary-followup
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
