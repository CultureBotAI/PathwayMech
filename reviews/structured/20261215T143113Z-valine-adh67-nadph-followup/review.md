# Scientific successor review of valine degradation

- Review: 20261215T143113Z-valine-adh67-nadph-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T14:30:40.269880Z
- Finished UTC: 2026-12-15T14:31:13.280409Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 138-edge yeast valine graph adds construct-scoped NADPH evidence for Adh6 and Adh7, a balanced formal reaction, and preparation-specific evidence for the NADH substrate pair. The published Adh1 oxidation measurement has a direction-specific annotation. Two additional primary papers identify Adh2 forward activity and compare yeast extracts. Their results still need to be attached to the native NADH edges.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 55efc0b5d23d60b71dfcc3681438f9ff54771012.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-4105 | data/pathways/valine-degradation.yaml | maintained | valine degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-4105 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-4105 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx | passed | True | gomodel:YeastPathways_PWY3O-4105 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-4105 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-4105 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-4105 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-4105 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-4105 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-4105 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-4105 | 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-4105 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY3O-4105.

The 138-edge yeast valine graph adds construct-scoped NADPH evidence for Adh6 and Adh7, a balanced formal reaction, and preparation-specific evidence for the NADH substrate pair. The published Adh1 oxidation measurement has a direction-specific annotation. Two additional primary papers identify Adh2 forward activity and compare yeast extracts. Their results still need to be attached to the native NADH edges.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-4105.

The complete Larroy2002 Adh6 and Adh7 papers, inspected as dissertation reprints including key table pixels, report purified-enzyme NADPH-dependent 2-methylpropanal reduction. Table2 gives67% and63% of cinnamaldehyde activity at0.5mM and0.2mM NADPH respectively, with1mM substrate, pH7 and25C. FY834alpha Adh6 expressed in BJ2168 and S288C Adh7 expressed in BJ5459 remain separate preparations. UniProt establishes the gene-product identities and evidence-graded zinc annotations. These observations support catalytic capability under assay conditions without establishing native valine flux. The 1960 study recorded a decrease in absorbance at 340 nm after addition of 2-methylpropanal to strain 5 extract and separately to commercial crystalline yeast alcohol dehydrogenase. The crystalline assay used 1.37 µmol of aldehyde. Both preparations showed the reaction in the presence of reduced DPN (NADH). GO:0103050 is obsolete and replaced by broad GO:0008106. The candidate adopts the current term with an explicit isobutyraldehyde/NADPH restriction. It does not invent an exact Rhea identity or borrow the NADH64692 equation as NADPH evidence. Exact ChEBI aldehyde, alcohol, NADPH4-, NADP3- and proton states balance with coefficient1 each. The material edges carry the primary assays, generic GO definition and exact chemical-state sources; their coefficient descriptions explicitly identify curator-derived formal balance rather than measured ionic quantities. Wild-type Adh1 oxidized 2-methyl-1-propanol with 1 mM NAD+. The reported V was 0.19 s⁻¹, Km was 25 mM and V/K was 7.6 M⁻¹ s⁻¹. The T48S preparation gave V/K of 40 M⁻¹ s⁻¹. The 2003 paper tabulates a leucine whole-cell deletion experiment. Its text reports qualitatively similar results with other amino-acid nitrogen sources. A later reading of two original studies established isobutyraldehyde-dependent NADH oxidation with purified recombinant yeast Adh2 and, separately, with crude JDY4 extracts. Neither paper measures individual isozyme flux through the native yeast valine pathway.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: gomodel:YeastPathways_PWY3O-4105.

Keep the composite isozyme finding open. Its blanket statement about purified Adh2 is superseded by a measured forward reaction in a specified recombinant preparation. The review identifies the missing native citations and separates the remaining isozyme and physiological questions.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-4105.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### isozyme-aldehyde-reduction: Purified Adh2 supports one forward NADH assignment and the remaining isozyme evidence has distinct scopes

major / open / confirmed; issue key: valine-20261212-isozyme-aldehyde-reduction.

The current Adh2 edge still labels its forward activity unresolved. Atsumi et al. measured NADH oxidation with 2-methylpropanal and purified yeast Adh2. Brat et al. measured the same direction in crude extract from JDY4 expressing CEN.PK2-1C ADH2. Their comparison gives smaller Adh1 and Adh4 signals and little or no signal for Adh3 and Sfa1 under that assay's conditions. ADH5 was absent from the expression panel. The 1993 purified Adh1 measurement runs in the alcohol-oxidation direction. Isozyme-specific forward turnover for the other five proteins and their individual contributions to native valine flux remain incompletely supported.

## Recommended Actions And Acceptance Checks

### resolve-aldehyde-reduction

Attach the Atsumi purified-enzyme result to Adh2 edge-019. Attach the Brat results to the relevant enzyme and substrate/cofactor edges at cell-extract scope. Update the blanket descriptions, identify ADH5 as untested in the comparison and keep the purified Adh1 reverse reaction separate. Seek direct evidence for the remaining five individual forward assignments and for any specific claim of compartmental valine flux.

- Distinguish whole-cell genetic support from direct enzyme assays.
- Verify each assigned substrate, cofactor, construct and compartment.
- Do not infer mitochondrial transport from chemical matching.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/valine-degradation.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 138 top-level edges, 0 detailed contexts, and 32 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261214T001018Z-valine-degradation-yeast-causal-graph/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Keep the composite isozyme finding open. Its blanket statement about purified Adh2 is superseded by a measured forward reaction in a specified recombinant preparation. The review identifies the missing native citations and separates the remaining isozyme and physiological questions. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-4105; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The complete Larroy2002 Adh6 and Adh7 papers, inspected as dissertation reprints including key table pixels, report purified-enzyme NADPH-dependent 2-methylpropanal reduction. Table2 gives67% and63% of cinnamaldehyde activity at0.5mM and0.2mM NADPH respectively, with1mM substrate, pH7 and25C. FY834alpha Adh6 expressed in BJ2168 and S288C Adh7 expressed in BJ5459 remain separate preparations. UniProt establishes the gene-product identities and evidence-graded zinc annotations. These observations support catalytic capability under assay conditions without establishing native valine flux. The 1960 study recorded a decrease in absorbance at 340 nm after addition of 2-methylpropanal to strain 5 extract and separately to commercial crystalline yeast alcohol dehydrogenase. The crystalline assay used 1.37 µmol of aldehyde. Both preparations showed the reaction in the presence of reduced DPN (NADH). |
| primary | PMID:11742541; PMID:12423374; hdl:10803/3550; Larroy2006 original dissertation PDF49-58 and75-82 complete primary-article reprints; Table2 pixels PDF54 and80. Methods PDF50-51 and76. | supports | Separate purified Adh6 and Adh7 preparations show2-methylpropanal NADPH-dependent reduction, with precise donor, expression-host and assay conditions. |
| source-definition | GO:0008106; GO:0103050; CHEBI:48943; CHEBI:46645; CHEBI:57783; CHEBI:58349; CHEBI:15378; Pinned GO2026-07-26 exact current and obsolete term statements; independent exact ChEBI label/formula/charge/definition extraction and formal balance in identity-chemistry.json. | supports | Current broad GO identity is used with explicit substrate scope. Exact ChEBI ionic states balance in the NADPH reduction orientation; this is a curator-derived formal equation, not an exact issued Rhea identity. |
| protein-authorities | UniProtKB:Q04894; UniProtKB:P25377; Original JSON entry196/187; exact identity, genes, sequence, all comments, GO/SGD cross-references and selected primary citations. | supports | The reviewed identities link the original Adh6/7 papers and distinguish experimental Adh6 zinc attribution from Adh7 similarity evidence. |
| nadh-figures | PMID:13856344; Printed pp. 568–569 (strain 5 and supplier), 572 (Figs. 2–3, open triangles) and 575 (discussion). Internet Archive microfilm, volume 74, issue 3, leaves 155–163. | supports | At pH 8.8, 2-methylpropanal addition lowered the NADH absorbance signal in two independently specified yeast preparations. The plots measure NADH oxidation. They do not identify an isozyme or directly quantify alcohol product. |
| adh1-oxidation | PMID:8463307; Archived publisher PDF, pp. 7793, 7795–7796. Table V fixes NAD+ and distinguishes wild type from the variants. Table II lists the aldehydes and identifies the provenance of its wild-type column. | supports | Wild-type Adh1 oxidized 2-methyl-1-propanol with 1 mM NAD+. The reported V was 0.19 s⁻¹, Km was 25 mM and V/K was 7.6 M⁻¹ s⁻¹. The T48S preparation gave V/K of 40 M⁻¹ s⁻¹. The aldehyde comparison did not supply a wild-type measurement with the branched aldehyde in this record. |
| atsumi-adh2-forward | DOI:10.1007/s00253-009-2085-6; Publisher PDF, pp. 652–653, Table 1 and protein purification and activity methods. Page 655, Figure 4 and Table 3, Adh2/NADH rows for isobutyraldehyde and acetaldehyde. | supports | Purified His-tagged S. cerevisiae Adh2 from pTW3 in E. coli exhibited isobutyraldehyde-dependent NADH oxidation at 37 °C and pH 7. Table 3 reports an apparent Km of 385.1 ± 30.7 mM and kcat of 0.9 ± 0.1 s⁻¹. The acetaldehyde comparator gave 0.14 ± 0.02 mM and 6.6 ± 0.5 s⁻¹. The assay followed absorbance at 340 nm. |
| brat-adh-extracts | PMID:22954227; Publisher PDF, pp. 6–7, results and Figure 6A (50 mM isobutyraldehyde) and 6B (10 mM acetaldehyde). Pages 12 and 14 identify the donor and describe cloning and extract assays. | supports | Figure 6 compares crude JDY4 yeast extracts expressing individual CEN.PK2-1C genes. The Adh2 extract gave 22.98 ± 0.215 mU/mg total protein with 50 mM isobutyraldehyde and 0.23 mM NADH. Adh1 and Adh4 extracts gave smaller signals. Adh3, Sfa1 and Adh6 extracts had little or no activity under these conditions. JDY4 lacks chromosomal ADH1, ADH3 and ADH5. ADH5 was outside the expression panel. |

## Limits And Additional Notes

- Agent self-review; no independent or human approval.
- The 30-record native revision still lacks the two direct citations on Adh2 and its material roles. Recombinant Adh2 kinetics and the CEN.PK2-1C/JDY4 extract panel leave wild-type yeast compartmental flux and the other five individual purified-enzyme assignments open.
- The complete2002 articles were inspected as reprints in the original institutional dissertation. Separate journal PDFs were not acquired. Only the specified table pixels were visually inspected.
- FY834alpha Adh6 to S288C Q04894 is a gene-product join. Complete experimental insert/reference sequence equivalence was not independently established for either preparation.
- GO:0008106 is broad. The graph restricts it to the stated substrate/cofactor assay context and does not claim activity on every possible substrate or an issued exact NADPH Rhea equation.
- The primary assay follows NADPH consumption. Formal ionic balance does not directly measure all products or proton coefficients, nor establish cellular location, native flux or exclusivity.
- Adh7 zinc evidence is by similarity. Adh6 structural evidence is inspected through UniProt annotation here, not claimed as an independently read structural paper; occupancy in the2002 preparation is unmeasured.
- The unchanged transaminase, decarboxylase, mitochondrial transport, strain and source-access limits retain the complete predecessor reading scope.
- The 1960 NADH traces use preparations of unresolved isozyme composition. The 1993 Adh1 data measure alcohol oxidation. The newer Adh2 kinetic assay and yeast extract comparison follow NADH oxidation. Direct analytical alcohol-product identification in those assays, exact S288C allele equivalence and native pathway flux remain unverified.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T143113Z-valine-adh67-nadph-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of valine degradation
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
summary: The 138-edge yeast valine graph adds construct-scoped NADPH evidence for
  Adh6 and Adh7, a balanced formal reaction, and preparation-specific evidence for
  the NADH substrate pair. The published Adh1 oxidation measurement has a direction-specific
  annotation. Two additional primary papers identify Adh2 forward activity and compare
  yeast extracts. Their results still need to be attached to the native NADH edges.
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
  - path: data/pathways/valine-degradation.yaml
    sha256: 291a6a4b3291687c59f5b427266cdd67e70f8422e8a6e228f003ebff38991337
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: e72f447ca03b947a1f9176a72c3fed1f6e7592ace95007b2a74c115c58d6a6d9
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json
    sha256: e1aea8e288fa8f0c740aef564725c06560b3eec3a5b4525a28e69ac3a168926e
    role: context
  - path: reviews/structured/20261214T001018Z-valine-degradation-yeast-causal-graph/review.yaml
    sha256: fc9a502411a95a93ecce3217b8f9e576c4f5bb740b69afdb360c3bd2999bd3c9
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
- target_id: gomodel:YeastPathways_PWY3O-4105
  path: data/pathways/valine-degradation.yaml
  label: valine degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/valine-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-4105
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
  - gomodel:YeastPathways_PWY3O-4105
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4105
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4105
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4105
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4105
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4105
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4105
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4105
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4105
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43)
  target_ids:
  - gomodel:YeastPathways_PWY3O-4105
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4105
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/valine-degradation.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: supports
  snapshot_sha256: 291a6a4b3291687c59f5b427266cdd67e70f8422e8a6e228f003ebff38991337
  summary: The current native record has 138 top-level edges, 0 detailed contexts,
    and 32 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261214T001018Z-valine-degradation-yeast-causal-graph/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: context_only
  snapshot_sha256: fc9a502411a95a93ecce3217b8f9e576c4f5bb740b69afdb360c3bd2999bd3c9
  summary: Keep the composite isozyme finding open. Its blanket statement about purified
    Adh2 is superseded by a measured forward reaction in a specified recombinant preparation.
    The review identifies the missing native citations and separates the remaining
    isozyme and physiological questions.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-4105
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
  summary: The complete Larroy2002 Adh6 and Adh7 papers, inspected as dissertation
    reprints including key table pixels, report purified-enzyme NADPH-dependent 2-methylpropanal
    reduction. Table2 gives67% and63% of cinnamaldehyde activity at0.5mM and0.2mM
    NADPH respectively, with1mM substrate, pH7 and25C. FY834alpha Adh6 expressed in
    BJ2168 and S288C Adh7 expressed in BJ5459 remain separate preparations. UniProt
    establishes the gene-product identities and evidence-graded zinc annotations.
    These observations support catalytic capability under assay conditions without
    establishing native valine flux. The 1960 study recorded a decrease in absorbance
    at 340 nm after addition of 2-methylpropanal to strain 5 extract and separately
    to commercial crystalline yeast alcohol dehydrogenase. The crystalline assay used
    1.37 µmol of aldehyde. Both preparations showed the reaction in the presence of
    reduced DPN (NADH).
- evidence_id: primary
  kind: primary_source
  reference: PMID:11742541; PMID:12423374; hdl:10803/3550
  locator: Larroy2006 original dissertation PDF49-58 and75-82 complete primary-article
    reprints; Table2 pixels PDF54 and80. Methods PDF50-51 and76.
  support: supports
  snapshot_sha256: 4a31cce3a2cf89eaa20666e01b71be7a909479837236b49a1ab0f0f9876a35c2
  summary: Separate purified Adh6 and Adh7 preparations show2-methylpropanal NADPH-dependent
    reduction, with precise donor, expression-host and assay conditions.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: source-definition
  kind: database
  reference: GO:0008106; GO:0103050; CHEBI:48943; CHEBI:46645; CHEBI:57783; CHEBI:58349;
    CHEBI:15378
  locator: Pinned GO2026-07-26 exact current and obsolete term statements; independent
    exact ChEBI label/formula/charge/definition extraction and formal balance in identity-chemistry.json.
  support: supports
  snapshot_sha256: 018a7ef0a5bd1c0767abc3d71b413264a25be7579533daf5349f739cd9a122cd
  summary: Current broad GO identity is used with explicit substrate scope. Exact
    ChEBI ionic states balance in the NADPH reduction orientation; this is a curator-derived
    formal equation, not an exact issued Rhea identity.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: protein-authorities
  kind: database
  reference: UniProtKB:Q04894; UniProtKB:P25377
  locator: Original JSON entry196/187; exact identity, genes, sequence, all comments,
    GO/SGD cross-references and selected primary citations.
  support: supports
  summary: The reviewed identities link the original Adh6/7 papers and distinguish
    experimental Adh6 zinc attribution from Adh7 similarity evidence.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: nadh-figures
  kind: primary_source
  reference: PMID:13856344
  locator: Printed pp. 568–569 (strain 5 and supplier), 572 (Figs. 2–3, open triangles)
    and 575 (discussion). Internet Archive microfilm, volume 74, issue 3, leaves 155–163.
  support: supports
  snapshot_sha256: 6b30151a540c5ef5a677125d45cf7764559bbc3877b2561bff79540df34c77c7
  summary: At pH 8.8, 2-methylpropanal addition lowered the NADH absorbance signal
    in two independently specified yeast preparations. The plots measure NADH oxidation.
    They do not identify an isozyme or directly quantify alcohol product.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: adh1-oxidation
  kind: primary_source
  reference: PMID:8463307
  locator: Archived publisher PDF, pp. 7793, 7795–7796. Table V fixes NAD+ and distinguishes
    wild type from the variants. Table II lists the aldehydes and identifies the provenance
    of its wild-type column.
  support: supports
  snapshot_sha256: ccd1e391c8accaf925680a14b3d872b3b3487ce0c6e0f1abec66221e19bf27a2
  summary: Wild-type Adh1 oxidized 2-methyl-1-propanol with 1 mM NAD+. The reported
    V was 0.19 s⁻¹, Km was 25 mM and V/K was 7.6 M⁻¹ s⁻¹. The T48S preparation gave
    V/K of 40 M⁻¹ s⁻¹. The aldehyde comparison did not supply a wild-type measurement
    with the branched aldehyde in this record.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: atsumi-adh2-forward
  kind: primary_source
  reference: DOI:10.1007/s00253-009-2085-6
  locator: Publisher PDF, pp. 652–653, Table 1 and protein purification and activity
    methods. Page 655, Figure 4 and Table 3, Adh2/NADH rows for isobutyraldehyde and
    acetaldehyde.
  support: supports
  snapshot_sha256: 4ca603187149af027bd034e7a19164a95f7e933c9b965b83c29a1b03347c10e6
  summary: Purified His-tagged S. cerevisiae Adh2 from pTW3 in E. coli exhibited isobutyraldehyde-dependent
    NADH oxidation at 37 °C and pH 7. Table 3 reports an apparent Km of 385.1 ± 30.7
    mM and kcat of 0.9 ± 0.1 s⁻¹. The acetaldehyde comparator gave 0.14 ± 0.02 mM
    and 6.6 ± 0.5 s⁻¹. The assay followed absorbance at 340 nm.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: brat-adh-extracts
  kind: primary_source
  reference: PMID:22954227
  locator: Publisher PDF, pp. 6–7, results and Figure 6A (50 mM isobutyraldehyde)
    and 6B (10 mM acetaldehyde). Pages 12 and 14 identify the donor and describe cloning
    and extract assays.
  support: supports
  snapshot_sha256: d08b44c18973c834096b79036a468868a66904f7b0f72b609f9153cb47fffe6c
  summary: Figure 6 compares crude JDY4 yeast extracts expressing individual CEN.PK2-1C
    genes. The Adh2 extract gave 22.98 ± 0.215 mU/mg total protein with 50 mM isobutyraldehyde
    and 0.23 mM NADH. Adh1 and Adh4 extracts gave smaller signals. Adh3, Sfa1 and
    Adh6 extracts had little or no activity under these conditions. JDY4 lacks chromosomal
    ADH1, ADH3 and ADH5. ADH5 was outside the expression panel.
  accessed_at: '2026-12-15T14:31:13.280409Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The 138-edge yeast valine graph adds construct-scoped NADPH evidence for
    Adh6 and Adh7, a balanced formal reaction, and preparation-specific evidence for
    the NADH substrate pair. The published Adh1 oxidation measurement has a direction-specific
    annotation. Two additional primary papers identify Adh2 forward activity and compare
    yeast extracts. Their results still need to be attached to the native NADH edges.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4105
  evidence_ids:
  - native
  - primary
  - source-definition
  - protein-authorities
  - nadh-figures
  - adh1-oxidation
  - atsumi-adh2-forward
  - brat-adh-extracts
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The complete Larroy2002 Adh6 and Adh7 papers, inspected as dissertation
    reprints including key table pixels, report purified-enzyme NADPH-dependent 2-methylpropanal
    reduction. Table2 gives67% and63% of cinnamaldehyde activity at0.5mM and0.2mM
    NADPH respectively, with1mM substrate, pH7 and25C. FY834alpha Adh6 expressed in
    BJ2168 and S288C Adh7 expressed in BJ5459 remain separate preparations. UniProt
    establishes the gene-product identities and evidence-graded zinc annotations.
    These observations support catalytic capability under assay conditions without
    establishing native valine flux. The 1960 study recorded a decrease in absorbance
    at 340 nm after addition of 2-methylpropanal to strain 5 extract and separately
    to commercial crystalline yeast alcohol dehydrogenase. The crystalline assay used
    1.37 µmol of aldehyde. Both preparations showed the reaction in the presence of
    reduced DPN (NADH). GO:0103050 is obsolete and replaced by broad GO:0008106. The
    candidate adopts the current term with an explicit isobutyraldehyde/NADPH restriction.
    It does not invent an exact Rhea identity or borrow the NADH64692 equation as
    NADPH evidence. Exact ChEBI aldehyde, alcohol, NADPH4-, NADP3- and proton states
    balance with coefficient1 each. The material edges carry the primary assays, generic
    GO definition and exact chemical-state sources; their coefficient descriptions
    explicitly identify curator-derived formal balance rather than measured ionic
    quantities. Wild-type Adh1 oxidized 2-methyl-1-propanol with 1 mM NAD+. The reported
    V was 0.19 s⁻¹, Km was 25 mM and V/K was 7.6 M⁻¹ s⁻¹. The T48S preparation gave
    V/K of 40 M⁻¹ s⁻¹. The 2003 paper tabulates a leucine whole-cell deletion experiment.
    Its text reports qualitatively similar results with other amino-acid nitrogen
    sources. A later reading of two original studies established isobutyraldehyde-dependent
    NADH oxidation with purified recombinant yeast Adh2 and, separately, with crude
    JDY4 extracts. Neither paper measures individual isozyme flux through the native
    yeast valine pathway.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4105
  evidence_ids:
  - native
  - primary
  - source-definition
  - protein-authorities
  - nadh-figures
  - adh1-oxidation
  - atsumi-adh2-forward
  - brat-adh-extracts
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: Keep the composite isozyme finding open. Its blanket statement about purified
    Adh2 is superseded by a measured forward reaction in a specified recombinant preparation.
    The review identifies the missing native citations and separates the remaining
    isozyme and physiological questions.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4105
  evidence_ids:
  - native
  - primary
  - source-definition
  - protein-authorities
  - nadh-figures
  - adh1-oxidation
  - atsumi-adh2-forward
  - brat-adh-extracts
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4105
  evidence_ids:
  - projection
findings:
- finding_id: isozyme-aldehyde-reduction
  issue_key: valine-20261212-isozyme-aldehyde-reduction
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Purified Adh2 supports one forward NADH assignment and the remaining isozyme
    evidence has distinct scopes
  description: The current Adh2 edge still labels its forward activity unresolved.
    Atsumi et al. measured NADH oxidation with 2-methylpropanal and purified yeast
    Adh2. Brat et al. measured the same direction in crude extract from JDY4 expressing
    CEN.PK2-1C ADH2. Their comparison gives smaller Adh1 and Adh4 signals and little
    or no signal for Adh3 and Sfa1 under that assay's conditions. ADH5 was absent
    from the expression panel. The 1993 purified Adh1 measurement runs in the alcohol-oxidation
    direction. Isozyme-specific forward turnover for the other five proteins and their
    individual contributions to native valine flux remain incompletely supported.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4105
  field_paths:
  - mechanistic_edges[id=edge-019]
  - mechanistic_edges[id=edge-061]
  - mechanistic_edges[id=edge-067]
  - mechanistic_edges[id=edge-090]
  - mechanistic_edges[id=edge-087]
  - mechanistic_edges[id=edge-042]
  evidence_ids:
  - native
  - atsumi-adh2-forward
  - brat-adh-extracts
  - adh1-oxidation
  - nadh-figures
  - primary
  - predecessor
  normalization_reason: Two original publications permit separate statements about
    purified Adh2 and a comparative cell-extract panel. The current native revision
    still needs both sources attached to its forward enzyme assignment. The composite
    finding remains open.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/valine-degradation.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001018Z-valine-degradation-yeast-causal-graph
    finding_id: isozyme-aldehyde-reduction
actions:
- action_id: resolve-aldehyde-reduction
  description: Attach the Atsumi purified-enzyme result to Adh2 edge-019. Attach the
    Brat results to the relevant enzyme and substrate/cofactor edges at cell-extract
    scope. Update the blanket descriptions, identify ADH5 as untested in the comparison
    and keep the purified Adh1 reverse reaction separate. Seek direct evidence for
    the remaining five individual forward assignments and for any specific claim of
    compartmental valine flux.
  finding_ids:
  - isozyme-aldehyde-reduction
  target_ids:
  - gomodel:YeastPathways_PWY3O-4105
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/valine-degradation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Distinguish whole-cell genetic support from direct enzyme assays.
  - Verify each assigned substrate, cofactor, construct and compartment.
  - Do not infer mitochondrial transport from chemical matching.
limitations:
- Agent self-review; no independent or human approval.
- The 30-record native revision still lacks the two direct citations on Adh2 and its
  material roles. Recombinant Adh2 kinetics and the CEN.PK2-1C/JDY4 extract panel
  leave wild-type yeast compartmental flux and the other five individual purified-enzyme
  assignments open.
- The complete2002 articles were inspected as reprints in the original institutional
  dissertation. Separate journal PDFs were not acquired. Only the specified table
  pixels were visually inspected.
- FY834alpha Adh6 to S288C Q04894 is a gene-product join. Complete experimental insert/reference
  sequence equivalence was not independently established for either preparation.
- GO:0008106 is broad. The graph restricts it to the stated substrate/cofactor assay
  context and does not claim activity on every possible substrate or an issued exact
  NADPH Rhea equation.
- The primary assay follows NADPH consumption. Formal ionic balance does not directly
  measure all products or proton coefficients, nor establish cellular location, native
  flux or exclusivity.
- Adh7 zinc evidence is by similarity. Adh6 structural evidence is inspected through
  UniProt annotation here, not claimed as an independently read structural paper;
  occupancy in the2002 preparation is unmeasured.
- The unchanged transaminase, decarboxylase, mitochondrial transport, strain and source-access
  limits retain the complete predecessor reading scope.
- The 1960 NADH traces use preparations of unresolved isozyme composition. The 1993
  Adh1 data measure alcohol oxidation. The newer Adh2 kinetic assay and yeast extract
  comparison follow NADH oxidation. Direct analytical alcohol-product identification
  in those assays, exact S288C allele equivalence and native pathway flux remain unverified.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261214T001018Z-valine-degradation-yeast-causal-graph
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
