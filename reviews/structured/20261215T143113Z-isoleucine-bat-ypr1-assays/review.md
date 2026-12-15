# Scientific successor review of Isoleucine degradation

- Review: 20261215T143113Z-isoleucine-bat-ypr1-assays
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T14:30:40.269880Z
- Finished UTC: 2026-12-15T14:31:13.280409Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 70-edge yeast isoleucine graph now distinguishes the NADPH-dependent Ypr1, Adh6 and Adh7 reactions from the source-defined NADH route. Purified recombinant Bat1 and Bat2 both turned over isoleucine in the catabolic direction. Individual NADH isozyme activities and mitochondrial transfer remain open.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 55efc0b5d23d60b71dfcc3681438f9ff54771012.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| WikiPathways:WP178 | data/pathways/isoleucine-degradation.yaml | maintained | Isoleucine degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | WikiPathways:WP178 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | WikiPathways:WP178 | 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43) |
| git diff --check | passed | True | WikiPathways:WP178 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: WikiPathways:WP178.

The 70-edge yeast isoleucine graph now distinguishes the NADPH-dependent Ypr1, Adh6 and Adh7 reactions from the source-defined NADH route. Purified recombinant Bat1 and Bat2 both turned over isoleucine in the catabolic direction. Individual NADH isozyme activities and mitochondrial transfer remain open.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: WikiPathways:WP178.

The purified Ypr1p kinetic experiment and the S150 extract deletion comparison support a contribution to NADPH-dependent aldehyde reduction. The extract retains substantial activity. Adh6 and Adh7 each turned over the same aldehyde with NADPH in separate purified assays. The commercial yeast ADH comparison supports the material roles on the NADH route. Its isozyme identity remains unspecified. Green and colleagues assayed the opposite direction with Adh1 and reported no measurable oxidation of two 2-methylbutanol preparations. The source-specific results are consistent with more than one route. The in vitro data identify the catabolic activity of both isoforms. The remaining localization question concerns passage of the keto acid between mitochondrial Bat1 and downstream cytosolic reactions. GO:0032018 specifies the alcohol oxidation equation. RHEA:84377 gives the reverse reduction direction used by the three independent protein assays. Five coefficient-one roles balance against ChEBI 255. Protein accessions identify S288c reference sequences. The record preserves the actual donor, host and preparation for each experiment.

### Explicit predecessor finding reassessment

completeness: concern. Targets: WikiPathways:WP178.

Narrow both earlier findings. The newly inspected Bat1 and Bat2 assays settle the exact-substrate turnover question. The mitochondrial transfer is still unresolved. The three NADPH enzyme assignments have primary support, while the six inherited NADH assignments require further isozyme-specific evidence.

### Native and generated graph agreement

representation: supported. Targets: WikiPathways:WP178.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### aminotransferase: Mitochondrial transfer from the Bat1 reaction remains unresolved

major / open / confirmed; issue key: isoleucine-degradation-20261212-aminotransferase.

The in vitro data identify the catabolic activity of both isoforms. The remaining localization question concerns passage of the keto acid between mitochondrial Bat1 and downstream cytosolic reactions.

### aldehyde-reductase: Individual NADH-dependent isozyme contributions remain unresolved

major / open / confirmed; issue key: isoleucine-degradation-20261212-aldehyde-reductase.

The NADH-dependent activity in commercial yeast ADH was measured directly, but the preparation has no reported individual isozyme identity. The Ypr1, Adh6 and Adh7 NADPH assays characterize a distinct cofactor-dependent route. Adh3/Adh4 mitochondrial flux remains unresolved.

## Recommended Actions And Acceptance Checks

### resolve-aminotransferase

Retain the two purified-enzyme assignments and their construct-specific experimental details. Seek direct evidence of keto-acid transport if connecting the mitochondrial Bat1 reaction to downstream cytosolic chemistry.

- Find primary evidence for each exact enzyme/material pair.
- Distinguish whole-cell genetics, extract activity and purified assays.
- Verify donor, expression host, tag, reaction direction and compartment scope.

### resolve-aldehyde-reductase

Seek individual enzyme assays with NADH and stereochemically defined 2-methylbutanal, and organism-specific evidence for any claimed mitochondrial flux. Keep measured NADPH activities and the commercial preparation distinguishable.

- Find primary evidence for each exact enzyme/material pair.
- Distinguish whole-cell genetics, extract activity and purified assays.
- Verify donor, expression host, tag, reaction direction and compartment scope.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/isoleucine-degradation.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 70 top-level edges, 0 detailed contexts, and 34 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261214T001049Z-isoleucine-degradation-yeast-causal-graph/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Narrow both earlier findings. The newly inspected Bat1 and Bat2 assays settle the exact-substrate turnover question. The mitochondrial transfer is still unresolved. The three NADPH enzyme assignments have primary support, while the six inherited NADH assignments require further isozyme-specific evidence. |
| projection | Final generated record page and KGX export for WikiPathways:WP178; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The purified Ypr1p kinetic experiment and the S150 extract deletion comparison support a contribution to NADPH-dependent aldehyde reduction. The extract retains substantial activity. Adh6 and Adh7 each turned over the same aldehyde with NADPH in separate purified assays. The commercial yeast ADH comparison supports the material roles on the NADH route. Its isozyme identity remains unspecified. Green and colleagues assayed the opposite direction with Adh1 and reported no measurable oxidation of two 2-methylbutanol preparations. The source-specific results are consistent with more than one route. The in vitro data identify the catabolic activity of both isoforms. The remaining localization question concerns passage of the keto acid between mitochondrial Bat1 and downstream cytosolic reactions. |
| primary | PMID:12210903; Wiley ten-page version of record, printed pp. 1088–1093. Recombinant purification, Table 2 kinetics, Table 3 comparison and Table 4 cell extracts. | supports | S150-2B Ypr1p expressed as an N-terminal His-tagged protein in E. coli reduced the aldehyde. Deleting YPR1 reduced extract activity by 48.4% at 1 mM aldehyde and pH 6.6. |
| adh6-adh7 | PMID:11742541, PMID:12423374, hdl:10803/3550; Institutional thesis containing both published articles, PDF pp. 54 and 80, Table 2 of each. Chapter IV pp. 95–96 and Figure 10. | supports | Adh6 and Adh7 had relative NADPH-dependent reduction rates of 92% and 89% with 2-methylbutanal in the two assays. The native adh6 deletion comparison gave similar volatile profiles. |
| bat-kinetics | PMID:35699439; NCBI original JATS, Materials and Methods, recombinant BCAT purification and enzyme assay, Table 2 (Ile rows). | supports | The truncated Bat1 reference construct and full-length Bat2 each showed isoleucine turnover with apparent Km of 0.220 and 0.119 mM, respectively. |
| adh1-oxidation | PMID:8463307; Printed p. 7796, Table V, Sc I row, highest tested concentrations panel and footnote a. | supports | WT Adh1 had no measurable oxidation of (S)- or racemic 2-methyl-1-butanol up to 100 mM. The assay used NAD+. |
| source-definition | GO:0032018, RHEA:84375, RHEA:84377; Rhea release 142 original RDF, reaction direction table, five native chemical components. GO release 2026-07-26 cross-reference and separate ChEBI 255 replay. | supports | The approved family specifies the exact substrates, products and coefficients of the NADPH-dependent activity. The direction reverses the alcohol oxidation equation. |
| ypr1-identity | UniProtKB:Q12458; Reviewed UniProt release entry 186, full JSON, gene and organism, catalytic activity, evidence and phenotype. | supports | S288c YPR1 is linked to the Ford and Ellis activity assay. The physiological direction has separately graded evidence. |

## Limits And Additional Notes

- The named enantiomer of the 2-methylbutanal tested in the reductase assays was unspecified.
- The S150 extract comparison measured reductase activity. It provides no fractional estimate of the integrated flux in growing cells.
- The FY834α/FY18 volatile comparison used arbitrary units and is specific to its isoleucine culture conditions.
- The six NADH isozyme links remain database-supported. The material reaction was assayed in a commercial preparation.
- The previously documented measurements of decarboxylases and the cytosolic handoffs retain their construct and compartment limits.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T143113Z-isoleucine-bat-ypr1-assays
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of Isoleucine degradation
started_at: '2026-12-15T14:30:40.269880Z'
finished_at: '2026-12-15T14:31:13.280409Z'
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
summary: The 70-edge yeast isoleucine graph now distinguishes the NADPH-dependent
  Ypr1, Adh6 and Adh7 reactions from the source-defined NADH route. Purified recombinant
  Bat1 and Bat2 both turned over isoleucine in the catabolic direction. Individual
  NADH isozyme activities and mitochondrial transfer remain open.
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
  - path: data/pathways/isoleucine-degradation.yaml
    sha256: ddf5fd16b0f0f3fb332e12d52b11cc89834474533ba5ef569d9d9e68a33c7a52
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: e72f447ca03b947a1f9176a72c3fed1f6e7592ace95007b2a74c115c58d6a6d9
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json
    sha256: e1aea8e288fa8f0c740aef564725c06560b3eec3a5b4525a28e69ac3a168926e
    role: context
  - path: reviews/structured/20261214T001049Z-isoleucine-degradation-yeast-causal-graph/review.yaml
    sha256: 3fecf41044d18c894718c5d9bdcd6fb598c5430e2fc7b6e0d78eb53ef0f47af8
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
- target_id: WikiPathways:WP178
  path: data/pathways/isoleucine-degradation.yaml
  label: Isoleucine degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/isoleucine-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - WikiPathways:WP178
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
  - WikiPathways:WP178
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP178
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP178
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43)
  target_ids:
  - WikiPathways:WP178
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - WikiPathways:WP178
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/isoleucine-degradation.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: supports
  snapshot_sha256: ddf5fd16b0f0f3fb332e12d52b11cc89834474533ba5ef569d9d9e68a33c7a52
  summary: The current native record has 70 top-level edges, 0 detailed contexts,
    and 34 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261214T001049Z-isoleucine-degradation-yeast-causal-graph/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: context_only
  snapshot_sha256: 3fecf41044d18c894718c5d9bdcd6fb598c5430e2fc7b6e0d78eb53ef0f47af8
  summary: Narrow both earlier findings. The newly inspected Bat1 and Bat2 assays
    settle the exact-substrate turnover question. The mitochondrial transfer is still
    unresolved. The three NADPH enzyme assignments have primary support, while the
    six inherited NADH assignments require further isozyme-specific evidence.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for WikiPathways:WP178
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
  summary: The purified Ypr1p kinetic experiment and the S150 extract deletion comparison
    support a contribution to NADPH-dependent aldehyde reduction. The extract retains
    substantial activity. Adh6 and Adh7 each turned over the same aldehyde with NADPH
    in separate purified assays. The commercial yeast ADH comparison supports the
    material roles on the NADH route. Its isozyme identity remains unspecified. Green
    and colleagues assayed the opposite direction with Adh1 and reported no measurable
    oxidation of two 2-methylbutanol preparations. The source-specific results are
    consistent with more than one route. The in vitro data identify the catabolic
    activity of both isoforms. The remaining localization question concerns passage
    of the keto acid between mitochondrial Bat1 and downstream cytosolic reactions.
- evidence_id: primary
  kind: primary_source
  reference: PMID:12210903
  locator: Wiley ten-page version of record, printed pp. 1088–1093. Recombinant purification,
    Table 2 kinetics, Table 3 comparison and Table 4 cell extracts.
  support: supports
  snapshot_sha256: c12add99baf101b2c8851fbae5dc4e5d6c2e177496608c72f30d8b220ce605e5
  summary: S150-2B Ypr1p expressed as an N-terminal His-tagged protein in E. coli
    reduced the aldehyde. Deleting YPR1 reduced extract activity by 48.4% at 1 mM
    aldehyde and pH 6.6.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: adh6-adh7
  kind: primary_source
  reference: PMID:11742541, PMID:12423374, hdl:10803/3550
  locator: Institutional thesis containing both published articles, PDF pp. 54 and
    80, Table 2 of each. Chapter IV pp. 95–96 and Figure 10.
  support: supports
  snapshot_sha256: 4a31cce3a2cf89eaa20666e01b71be7a909479837236b49a1ab0f0f9876a35c2
  summary: Adh6 and Adh7 had relative NADPH-dependent reduction rates of 92% and 89%
    with 2-methylbutanal in the two assays. The native adh6 deletion comparison gave
    similar volatile profiles.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: bat-kinetics
  kind: primary_source
  reference: PMID:35699439
  locator: NCBI original JATS, Materials and Methods, recombinant BCAT purification
    and enzyme assay, Table 2 (Ile rows).
  support: supports
  snapshot_sha256: 6dceeda8084a8af854ba294f894bedb578a35ed52702f1c947b4d4f7e51bd042
  summary: The truncated Bat1 reference construct and full-length Bat2 each showed
    isoleucine turnover with apparent Km of 0.220 and 0.119 mM, respectively.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: adh1-oxidation
  kind: primary_source
  reference: PMID:8463307
  locator: Printed p. 7796, Table V, Sc I row, highest tested concentrations panel
    and footnote a.
  support: supports
  snapshot_sha256: ccd1e391c8accaf925680a14b3d872b3b3487ce0c6e0f1abec66221e19bf27a2
  summary: WT Adh1 had no measurable oxidation of (S)- or racemic 2-methyl-1-butanol
    up to 100 mM. The assay used NAD+.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: source-definition
  kind: database
  reference: GO:0032018, RHEA:84375, RHEA:84377
  locator: Rhea release 142 original RDF, reaction direction table, five native chemical
    components. GO release 2026-07-26 cross-reference and separate ChEBI 255 replay.
  support: supports
  snapshot_sha256: 7b0718ee37ebb0f4e0d5f36e10cbe02a9b50c69b2774675b34355b0836310d87
  summary: The approved family specifies the exact substrates, products and coefficients
    of the NADPH-dependent activity. The direction reverses the alcohol oxidation
    equation.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: ypr1-identity
  kind: database
  reference: UniProtKB:Q12458
  locator: Reviewed UniProt release entry 186, full JSON, gene and organism, catalytic
    activity, evidence and phenotype.
  support: supports
  snapshot_sha256: 09264ba29cf70f69ef0566f4a7b5fc05a7b5fa3e56f1b57482efc805aae4b20c
  summary: S288c YPR1 is linked to the Ford and Ellis activity assay. The physiological
    direction has separately graded evidence.
  accessed_at: '2026-12-15T14:31:13.280409Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The 70-edge yeast isoleucine graph now distinguishes the NADPH-dependent
    Ypr1, Adh6 and Adh7 reactions from the source-defined NADH route. Purified recombinant
    Bat1 and Bat2 both turned over isoleucine in the catabolic direction. Individual
    NADH isozyme activities and mitochondrial transfer remain open.
  target_ids:
  - WikiPathways:WP178
  evidence_ids:
  - native
  - primary
  - adh6-adh7
  - bat-kinetics
  - adh1-oxidation
  - source-definition
  - ypr1-identity
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The purified Ypr1p kinetic experiment and the S150 extract deletion comparison
    support a contribution to NADPH-dependent aldehyde reduction. The extract retains
    substantial activity. Adh6 and Adh7 each turned over the same aldehyde with NADPH
    in separate purified assays. The commercial yeast ADH comparison supports the
    material roles on the NADH route. Its isozyme identity remains unspecified. Green
    and colleagues assayed the opposite direction with Adh1 and reported no measurable
    oxidation of two 2-methylbutanol preparations. The source-specific results are
    consistent with more than one route. The in vitro data identify the catabolic
    activity of both isoforms. The remaining localization question concerns passage
    of the keto acid between mitochondrial Bat1 and downstream cytosolic reactions.
    GO:0032018 specifies the alcohol oxidation equation. RHEA:84377 gives the reverse
    reduction direction used by the three independent protein assays. Five coefficient-one
    roles balance against ChEBI 255. Protein accessions identify S288c reference sequences.
    The record preserves the actual donor, host and preparation for each experiment.
  target_ids:
  - WikiPathways:WP178
  evidence_ids:
  - native
  - primary
  - adh6-adh7
  - bat-kinetics
  - adh1-oxidation
  - source-definition
  - ypr1-identity
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Narrow both earlier findings. The newly inspected Bat1 and Bat2 assays
    settle the exact-substrate turnover question. The mitochondrial transfer is still
    unresolved. The three NADPH enzyme assignments have primary support, while the
    six inherited NADH assignments require further isozyme-specific evidence.
  target_ids:
  - WikiPathways:WP178
  evidence_ids:
  - native
  - primary
  - adh6-adh7
  - bat-kinetics
  - adh1-oxidation
  - source-definition
  - ypr1-identity
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - WikiPathways:WP178
  evidence_ids:
  - projection
findings:
- finding_id: aminotransferase
  issue_key: isoleucine-degradation-20261212-aminotransferase
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Mitochondrial transfer from the Bat1 reaction remains unresolved
  description: The in vitro data identify the catabolic activity of both isoforms.
    The remaining localization question concerns passage of the keto acid between
    mitochondrial Bat1 and downstream cytosolic reactions.
  target_ids:
  - WikiPathways:WP178
  field_paths:
  - mechanistic_edges[causal-review-11]
  - mechanistic_edges[causal-review-12]
  - mechanistic_edges[isoleucine-transamination-handoff]
  evidence_ids:
  - native
  - primary
  - adh6-adh7
  - bat-kinetics
  - adh1-oxidation
  - source-definition
  - ypr1-identity
  - predecessor
  normalization_reason: The exact catalytic reactions were corroborated for defined
    protein preparations. They do not supply an intercompartment transport measurement.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/isoleucine-degradation.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001049Z-isoleucine-degradation-yeast-causal-graph
    finding_id: aminotransferase
- finding_id: aldehyde-reductase
  issue_key: isoleucine-degradation-20261212-aldehyde-reductase
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Individual NADH-dependent isozyme contributions remain unresolved
  description: The NADH-dependent activity in commercial yeast ADH was measured directly,
    but the preparation has no reported individual isozyme identity. The Ypr1, Adh6
    and Adh7 NADPH assays characterize a distinct cofactor-dependent route. Adh3/Adh4
    mitochondrial flux remains unresolved.
  target_ids:
  - WikiPathways:WP178
  field_paths:
  - mechanistic_edges[causal-review-8]
  - mechanistic_edges[causal-review-9]
  - mechanistic_edges[causal-review-10]
  - mechanistic_edges[added-P00330-catalysis]
  - mechanistic_edges[added-P00331-catalysis]
  - mechanistic_edges[added-P07246-catalysis]
  evidence_ids:
  - native
  - primary
  - adh6-adh7
  - bat-kinetics
  - adh1-oxidation
  - source-definition
  - ypr1-identity
  - predecessor
  normalization_reason: The new NADPH results and the direction-specific Adh1 comparison
    narrow the earlier finding. The measured extract activity does not identify each
    NADH isozyme.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/isoleucine-degradation.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001049Z-isoleucine-degradation-yeast-causal-graph
    finding_id: aldehyde-reductase
actions:
- action_id: resolve-aminotransferase
  description: Retain the two purified-enzyme assignments and their construct-specific
    experimental details. Seek direct evidence of keto-acid transport if connecting
    the mitochondrial Bat1 reaction to downstream cytosolic chemistry.
  finding_ids:
  - aminotransferase
  target_ids:
  - WikiPathways:WP178
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/isoleucine-degradation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Find primary evidence for each exact enzyme/material pair.
  - Distinguish whole-cell genetics, extract activity and purified assays.
  - Verify donor, expression host, tag, reaction direction and compartment scope.
- action_id: resolve-aldehyde-reductase
  description: Seek individual enzyme assays with NADH and stereochemically defined
    2-methylbutanal, and organism-specific evidence for any claimed mitochondrial
    flux. Keep measured NADPH activities and the commercial preparation distinguishable.
  finding_ids:
  - aldehyde-reductase
  target_ids:
  - WikiPathways:WP178
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/isoleucine-degradation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Find primary evidence for each exact enzyme/material pair.
  - Distinguish whole-cell genetics, extract activity and purified assays.
  - Verify donor, expression host, tag, reaction direction and compartment scope.
limitations:
- The named enantiomer of the 2-methylbutanal tested in the reductase assays was unspecified.
- The S150 extract comparison measured reductase activity. It provides no fractional
  estimate of the integrated flux in growing cells.
- The FY834α/FY18 volatile comparison used arbitrary units and is specific to its
  isoleucine culture conditions.
- The six NADH isozyme links remain database-supported. The material reaction was
  assayed in a commercial preparation.
- The previously documented measurements of decarboxylases and the cytosolic handoffs
  retain their construct and compartment limits.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261214T001049Z-isoleucine-degradation-yeast-causal-graph
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
