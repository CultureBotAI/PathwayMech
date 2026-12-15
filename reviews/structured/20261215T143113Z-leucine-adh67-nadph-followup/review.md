# Scientific successor review of leucine degradation

- Review: 20261215T143113Z-leucine-adh67-nadph-followup
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T14:30:40.269880Z
- Finished UTC: 2026-12-15T14:31:13.280409Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The 116-edge yeast leucine graph distinguishes a purified-assay-supported NADPH reduction from the six unresolved imported NADH isozyme assignments. Nine new edges add the exact five-term chemistry, two construct-qualified alternative enablers and two evidence-graded zinc annotations. Six existing descriptions now state the limits of whole-cell genetics explicitly. Two existing material edges also gain the strain 5 and crystalline-preparation evidence for NADH oxidation with 3-methylbutanal. The Adh1 assignment now distinguishes the independently measured alcohol-oxidation direction.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 55efc0b5d23d60b71dfcc3681438f9ff54771012.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-4112 | data/pathways/leucine-degradation.yaml | maintained | leucine degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-4112 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-4112 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx | passed | True | gomodel:YeastPathways_PWY3O-4112 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-4112 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-4112 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-4112 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-4112 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-4112 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-4112 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-4112 | 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-4112 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY3O-4112.

The 116-edge yeast leucine graph distinguishes a purified-assay-supported NADPH reduction from the six unresolved imported NADH isozyme assignments. Nine new edges add the exact five-term chemistry, two construct-qualified alternative enablers and two evidence-graded zinc annotations. Six existing descriptions now state the limits of whole-cell genetics explicitly. Two existing material edges also gain the strain 5 and crystalline-preparation evidence for NADH oxidation with 3-methylbutanal. The Adh1 assignment now distinguishes the independently measured alcohol-oxidation direction.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-4112.

The complete Larroy2002 ADH6 and ADH7 articles, inspected as author dissertation reprints with their key table pixels, report 3-methylbutanal reduction with NADPH by separately purified proteins. Adh6 uses FY834alpha YMR318C expressed in BJ2168; Adh7 uses S288C YCR105W expressed in BJ5459. The relative Table2 activities are84% and79% of cinnamaldehyde at0.5mM and0.2mM NADPH, respectively, with25C/pH7 assay conditions. These support catalytic capability in the stated preparations. UniProt supports exact gene-product identity, reaction assignment and explicitly graded zinc annotations. The thesis whole-cell comparison supplies a necessary physiological limit: no detectable volatile difference between WT and adh6-deletion cultures with glucose/leucine under an explicitly nonquantitative GC-MS method. The 1960 study recorded a decrease in absorbance at 340 nm after addition of 3-methylbutanal to strain 5 extract and separately to commercial crystalline yeast alcohol dehydrogenase. The crystalline assay used 1.33 µmol of aldehyde. Both preparations showed the reaction in the presence of reduced DPN (NADH). Pinned GO0052675 identifies the NADPH reductase activity and points to Rhea18525. The selected Rhea18527 reduction consumes 3-methylbutanal, NADPH4- and a proton and yields isoamylol and NADP3-, each at coefficient1. All five exact ChEBI states and elemental/charge balance were independently checked. Formal ionic balance is distinguished from measured proton stoichiometry. The added activity has no inferred cellular location, transport, pair-specific decarboxylase handoff or exclusive physiological role. Wild-type Adh1 had no measurable oxidation of 3-methyl-1-butanol in the tested concentration range up to 100 mM. The W93A variant oxidized this alcohol. The retained leucine deletion series measures isoamyl alcohol at the whole-cell level.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: gomodel:YeastPathways_PWY3O-4112.

Retain the original isozyme-aldehyde-reduction finding and issue key. The 1960 assays verify the measured substrate/cofactor direction in two preparations of unresolved isozyme composition. The 1993 table resolves the wild-type Adh1 result for the reverse direction. Each inherited forward isozyme assignment and its compartmental realization still requires exact biological evidence. The source-defined formal coefficients agree with the current KGX export.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-4112.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### isozyme-aldehyde-reduction: Forward NADH turnover and compartmental flux remain unresolved for the six assigned isozymes

major / open / confirmed; issue key: leucine-20261212-isozyme-aldehyde-reduction.

The retained leucine deletion series measures isoamyl alcohol at the whole-cell level. Wild-type Adh1 had no measurable oxidation of 3-methyl-1-butanol in the tested concentration range up to 100 mM. The W93A variant oxidized this alcohol. The separate 1960 3-methylbutanal/NADH preparations have no exact gene-product identity. The Adh6/7 assays used NADPH. These data leave the six individual ADH1–5/SFA1 forward NADH assignments and their in vivo contributions unresolved.

## Recommended Actions And Acceptance Checks

### resolve-aldehyde-reduction

Inspect forward assays with 3-methylbutanal and NADH for each named isozyme. Reconcile the Adh4 substrate exclusions and test the source-specific compartment assignments against direct evidence. Preserve the observed 1993 Adh1 alcohol oxidation and the separate 1960 NADH and 2002 NADPH preparation contexts.

- Distinguish whole-cell genetic support from direct enzyme assays.
- Verify each assigned substrate, cofactor, construct and compartment.
- Do not infer mitochondrial transport from chemical matching.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/leucine-degradation.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 116 top-level edges, 0 detailed contexts, and 29 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261214T001018Z-leucine-degradation-yeast-causal-graph/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Retain the original isozyme-aldehyde-reduction finding and issue key. The 1960 assays verify the measured substrate/cofactor direction in two preparations of unresolved isozyme composition. The 1993 table resolves the wild-type Adh1 result for the reverse direction. Each inherited forward isozyme assignment and its compartmental realization still requires exact biological evidence. The source-defined formal coefficients agree with the current KGX export. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-4112; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The complete Larroy2002 ADH6 and ADH7 articles, inspected as author dissertation reprints with their key table pixels, report 3-methylbutanal reduction with NADPH by separately purified proteins. Adh6 uses FY834alpha YMR318C expressed in BJ2168; Adh7 uses S288C YCR105W expressed in BJ5459. The relative Table2 activities are84% and79% of cinnamaldehyde at0.5mM and0.2mM NADPH, respectively, with25C/pH7 assay conditions. These support catalytic capability in the stated preparations. UniProt supports exact gene-product identity, reaction assignment and explicitly graded zinc annotations. The thesis whole-cell comparison supplies a necessary physiological limit: no detectable volatile difference between WT and adh6-deletion cultures with glucose/leucine under an explicitly nonquantitative GC-MS method. The 1960 study recorded a decrease in absorbance at 340 nm after addition of 3-methylbutanal to strain 5 extract and separately to commercial crystalline yeast alcohol dehydrogenase. The crystalline assay used 1.33 µmol of aldehyde. Both preparations showed the reaction in the presence of reduced DPN (NADH). |
| primary | PMID:11742541; PMID:12423374; hdl:10803/3550; Larroy2006 original institutional PDF: complete article reprints PDF49-58 and75-82; Table2/3 pixels on54,80,81; Methods50-51 and76. | supports | Separate purified Adh6 and Adh7 preparations directly support NADPH-dependent 3-methylbutanal reduction with precise donor/expression-host and cofactor conditions. Physiological assignments remain bounded. |
| physiological-comparison | hdl:10803/3550; Original thesis chapterIV PDF103-110 and117-129; Figure9 PDF121 visually inspected; nonquantitative GC-MS method PDF109 and discussion PDF129. | supports | The WT/adh6-deletion volatile comparison under glucose/leucine growth found no detectable difference. Extract activity and purified catalytic capability are not equated with an essential cellular route. |
| source-definition | GO:0052675; RHEA:18525; RHEA:18527; Pinned GO2026-07-26 exact term/definition/xref; original Rhea142 family18525, side/participant/compound nodes; independently checked ChEBI formulas and charges in chemistry.json. | supports | The five exact material terms balance in the NADPH reduction orientation. Chemical identity and balance remain distinct from enzyme attribution and native physiological flux. |
| protein-authorities | UniProtKB:Q04894; UniProtKB:P25377; Original JSON entry versions196/187; identity, genes, sequence, all comments, GO/SGD cross-references and selected exact citation identities. | supports | Reviewed authority identities connect ADH6/ADH7 to the original papers and exact NADPH activity. Adh6 zinc evidence is experimentally attributed; Adh7 is explicitly similarity-based. |
| nadh-figures | PMID:13856344; Printed pp. 568–569 (strain 5 and supplier), 572 (Figs. 2–3, filled circles) and 575 (discussion). Internet Archive microfilm, volume 74, issue 3, leaves 155–163. | supports | At pH 8.8, 3-methylbutanal addition lowered the NADH absorbance signal in two independently specified yeast preparations. The plots measure NADH oxidation. They do not identify an isozyme or directly quantify alcohol product. |
| adh1-oxidation | PMID:8463307; Archived publisher PDF, pp. 7793, 7795–7796. Table V fixes NAD+ and distinguishes wild type from the variants. Table II lists the aldehydes and identifies the provenance of its wild-type column. | supports | Wild-type Adh1 had no measurable oxidation of 3-methyl-1-butanol in the tested concentration range up to 100 mM. The W93A variant oxidized this alcohol. The aldehyde comparison did not supply a wild-type measurement with the branched aldehyde in this record. |

## Limits And Additional Notes

- Agent self-review; no independent or human approval.
- The six existing NADH assignments remain evidence-limited. Their computational and whole-cell source assertions are retained with narrower descriptions.
- Complete 2002 articles were read as reprints within the original institutional dissertation; separate journal PDFs were not acquired. Only the specified table pages were visually inspected.
- FY834alpha Adh6 to S288C Q04894 is a gene-product-level join. The full experimental insert/reference sequence equality was not independently established for either preparation.
- NADPH consumption assays and formal Rhea chemistry do not independently measure each ionic coefficient or establish physiological flux, compartment or exclusivity.
- The original thesis chapterIV observations are distinguished from peer-reviewed article reprints. Its selected sections were read; the whole dissertation was not. The GC-MS method is nonquantitative despite quantification language in the Results.
- Adh7 zinc binding is a similarity annotation. The Adh6 structural citation is inspected through UniProt annotation here, not independently claimed as a fully read structural paper; the2002 assay occupancy is unmeasured.
- The unchanged transaminase/decarboxylase, mitochondrial, strain and source-access limitations retain the immutable predecessor reading scope. No uncharacterized transport or native isozyme dominance is asserted.
- All116 current KGX edges, including their declared coefficients, agree with native content. This addresses the earlier technical export limit without converting source-limited claims into demonstrated physiology.
- The NADH traces identify substrate-dependent cofactor oxidation. The commercial crystalline enzyme was not assigned a gene product in the source. The Adh1 oxidation dataset provides a separate direction and preparation. The application-bound receipts for the Adh6 and Adh7 UniProt records and the Larroy dissertation verify local objects and catalog records and list Drive publication as pending.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T143113Z-leucine-adh67-nadph-followup
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of leucine degradation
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
summary: The 116-edge yeast leucine graph distinguishes a purified-assay-supported
  NADPH reduction from the six unresolved imported NADH isozyme assignments. Nine
  new edges add the exact five-term chemistry, two construct-qualified alternative
  enablers and two evidence-graded zinc annotations. Six existing descriptions now
  state the limits of whole-cell genetics explicitly. Two existing material edges
  also gain the strain 5 and crystalline-preparation evidence for NADH oxidation with
  3-methylbutanal. The Adh1 assignment now distinguishes the independently measured
  alcohol-oxidation direction.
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
  - path: data/pathways/leucine-degradation.yaml
    sha256: 94f091b4802edc131e22059bd29a0337be16c58be247b8d2e9f1b78239b6696b
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: e72f447ca03b947a1f9176a72c3fed1f6e7592ace95007b2a74c115c58d6a6d9
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-consolidated30-followup.json
    sha256: e1aea8e288fa8f0c740aef564725c06560b3eec3a5b4525a28e69ac3a168926e
    role: context
  - path: reviews/structured/20261214T001018Z-leucine-degradation-yeast-causal-graph/review.yaml
    sha256: f0037525626ede91bea79d6a86c80f5559c72540ae42553f9d83bbe3977d4a6f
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
- target_id: gomodel:YeastPathways_PWY3O-4112
  path: data/pathways/leucine-degradation.yaml
  label: leucine degradation
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/leucine-degradation.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-4112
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
  - gomodel:YeastPathways_PWY3O-4112
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-consolidated30/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8405 passed, 3 skipped, 22 warnings in 6463.03s (1:47:43)
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/leucine-degradation.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: supports
  snapshot_sha256: 94f091b4802edc131e22059bd29a0337be16c58be247b8d2e9f1b78239b6696b
  summary: The current native record has 116 top-level edges, 0 detailed contexts,
    and 29 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261214T001018Z-leucine-degradation-yeast-causal-graph/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T14:31:13.280409Z'
  support: context_only
  snapshot_sha256: f0037525626ede91bea79d6a86c80f5559c72540ae42553f9d83bbe3977d4a6f
  summary: Retain the original isozyme-aldehyde-reduction finding and issue key. The
    1960 assays verify the measured substrate/cofactor direction in two preparations
    of unresolved isozyme composition. The 1993 table resolves the wild-type Adh1
    result for the reverse direction. Each inherited forward isozyme assignment and
    its compartmental realization still requires exact biological evidence. The source-defined
    formal coefficients agree with the current KGX export.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-4112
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
  summary: 'The complete Larroy2002 ADH6 and ADH7 articles, inspected as author dissertation
    reprints with their key table pixels, report 3-methylbutanal reduction with NADPH
    by separately purified proteins. Adh6 uses FY834alpha YMR318C expressed in BJ2168;
    Adh7 uses S288C YCR105W expressed in BJ5459. The relative Table2 activities are84%
    and79% of cinnamaldehyde at0.5mM and0.2mM NADPH, respectively, with25C/pH7 assay
    conditions. These support catalytic capability in the stated preparations. UniProt
    supports exact gene-product identity, reaction assignment and explicitly graded
    zinc annotations. The thesis whole-cell comparison supplies a necessary physiological
    limit: no detectable volatile difference between WT and adh6-deletion cultures
    with glucose/leucine under an explicitly nonquantitative GC-MS method. The 1960
    study recorded a decrease in absorbance at 340 nm after addition of 3-methylbutanal
    to strain 5 extract and separately to commercial crystalline yeast alcohol dehydrogenase.
    The crystalline assay used 1.33 µmol of aldehyde. Both preparations showed the
    reaction in the presence of reduced DPN (NADH).'
- evidence_id: primary
  kind: primary_source
  reference: PMID:11742541; PMID:12423374; hdl:10803/3550
  locator: 'Larroy2006 original institutional PDF: complete article reprints PDF49-58
    and75-82; Table2/3 pixels on54,80,81; Methods50-51 and76.'
  support: supports
  snapshot_sha256: 4a31cce3a2cf89eaa20666e01b71be7a909479837236b49a1ab0f0f9876a35c2
  summary: Separate purified Adh6 and Adh7 preparations directly support NADPH-dependent
    3-methylbutanal reduction with precise donor/expression-host and cofactor conditions.
    Physiological assignments remain bounded.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: physiological-comparison
  kind: primary_source
  reference: hdl:10803/3550
  locator: Original thesis chapterIV PDF103-110 and117-129; Figure9 PDF121 visually
    inspected; nonquantitative GC-MS method PDF109 and discussion PDF129.
  support: supports
  snapshot_sha256: 4a31cce3a2cf89eaa20666e01b71be7a909479837236b49a1ab0f0f9876a35c2
  summary: The WT/adh6-deletion volatile comparison under glucose/leucine growth found
    no detectable difference. Extract activity and purified catalytic capability are
    not equated with an essential cellular route.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: source-definition
  kind: database
  reference: GO:0052675; RHEA:18525; RHEA:18527
  locator: Pinned GO2026-07-26 exact term/definition/xref; original Rhea142 family18525,
    side/participant/compound nodes; independently checked ChEBI formulas and charges
    in chemistry.json.
  support: supports
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  summary: The five exact material terms balance in the NADPH reduction orientation.
    Chemical identity and balance remain distinct from enzyme attribution and native
    physiological flux.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: protein-authorities
  kind: database
  reference: UniProtKB:Q04894; UniProtKB:P25377
  locator: Original JSON entry versions196/187; identity, genes, sequence, all comments,
    GO/SGD cross-references and selected exact citation identities.
  support: supports
  summary: Reviewed authority identities connect ADH6/ADH7 to the original papers
    and exact NADPH activity. Adh6 zinc evidence is experimentally attributed; Adh7
    is explicitly similarity-based.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: nadh-figures
  kind: primary_source
  reference: PMID:13856344
  locator: Printed pp. 568–569 (strain 5 and supplier), 572 (Figs. 2–3, filled circles)
    and 575 (discussion). Internet Archive microfilm, volume 74, issue 3, leaves 155–163.
  support: supports
  snapshot_sha256: 6b30151a540c5ef5a677125d45cf7764559bbc3877b2561bff79540df34c77c7
  summary: At pH 8.8, 3-methylbutanal addition lowered the NADH absorbance signal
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
  summary: Wild-type Adh1 had no measurable oxidation of 3-methyl-1-butanol in the
    tested concentration range up to 100 mM. The W93A variant oxidized this alcohol.
    The aldehyde comparison did not supply a wild-type measurement with the branched
    aldehyde in this record.
  accessed_at: '2026-12-15T14:31:13.280409Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The 116-edge yeast leucine graph distinguishes a purified-assay-supported
    NADPH reduction from the six unresolved imported NADH isozyme assignments. Nine
    new edges add the exact five-term chemistry, two construct-qualified alternative
    enablers and two evidence-graded zinc annotations. Six existing descriptions now
    state the limits of whole-cell genetics explicitly. Two existing material edges
    also gain the strain 5 and crystalline-preparation evidence for NADH oxidation
    with 3-methylbutanal. The Adh1 assignment now distinguishes the independently
    measured alcohol-oxidation direction.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
  evidence_ids:
  - native
  - primary
  - physiological-comparison
  - source-definition
  - protein-authorities
  - nadh-figures
  - adh1-oxidation
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: 'The complete Larroy2002 ADH6 and ADH7 articles, inspected as author dissertation
    reprints with their key table pixels, report 3-methylbutanal reduction with NADPH
    by separately purified proteins. Adh6 uses FY834alpha YMR318C expressed in BJ2168;
    Adh7 uses S288C YCR105W expressed in BJ5459. The relative Table2 activities are84%
    and79% of cinnamaldehyde at0.5mM and0.2mM NADPH, respectively, with25C/pH7 assay
    conditions. These support catalytic capability in the stated preparations. UniProt
    supports exact gene-product identity, reaction assignment and explicitly graded
    zinc annotations. The thesis whole-cell comparison supplies a necessary physiological
    limit: no detectable volatile difference between WT and adh6-deletion cultures
    with glucose/leucine under an explicitly nonquantitative GC-MS method. The 1960
    study recorded a decrease in absorbance at 340 nm after addition of 3-methylbutanal
    to strain 5 extract and separately to commercial crystalline yeast alcohol dehydrogenase.
    The crystalline assay used 1.33 µmol of aldehyde. Both preparations showed the
    reaction in the presence of reduced DPN (NADH). Pinned GO0052675 identifies the
    NADPH reductase activity and points to Rhea18525. The selected Rhea18527 reduction
    consumes 3-methylbutanal, NADPH4- and a proton and yields isoamylol and NADP3-,
    each at coefficient1. All five exact ChEBI states and elemental/charge balance
    were independently checked. Formal ionic balance is distinguished from measured
    proton stoichiometry. The added activity has no inferred cellular location, transport,
    pair-specific decarboxylase handoff or exclusive physiological role. Wild-type
    Adh1 had no measurable oxidation of 3-methyl-1-butanol in the tested concentration
    range up to 100 mM. The W93A variant oxidized this alcohol. The retained leucine
    deletion series measures isoamyl alcohol at the whole-cell level.'
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
  evidence_ids:
  - native
  - primary
  - physiological-comparison
  - source-definition
  - protein-authorities
  - nadh-figures
  - adh1-oxidation
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: Retain the original isozyme-aldehyde-reduction finding and issue key. The
    1960 assays verify the measured substrate/cofactor direction in two preparations
    of unresolved isozyme composition. The 1993 table resolves the wild-type Adh1
    result for the reverse direction. Each inherited forward isozyme assignment and
    its compartmental realization still requires exact biological evidence. The source-defined
    formal coefficients agree with the current KGX export.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
  evidence_ids:
  - native
  - primary
  - physiological-comparison
  - source-definition
  - protein-authorities
  - nadh-figures
  - adh1-oxidation
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
  evidence_ids:
  - projection
findings:
- finding_id: isozyme-aldehyde-reduction
  issue_key: leucine-20261212-isozyme-aldehyde-reduction
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Forward NADH turnover and compartmental flux remain unresolved for the six
    assigned isozymes
  description: The retained leucine deletion series measures isoamyl alcohol at the
    whole-cell level. Wild-type Adh1 had no measurable oxidation of 3-methyl-1-butanol
    in the tested concentration range up to 100 mM. The W93A variant oxidized this
    alcohol. The separate 1960 3-methylbutanal/NADH preparations have no exact gene-product
    identity. The Adh6/7 assays used NADPH. These data leave the six individual ADH1–5/SFA1
    forward NADH assignments and their in vivo contributions unresolved.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
  field_paths:
  - mechanistic_edges[edge-005]
  - mechanistic_edges[edge-036]
  - mechanistic_edges[edge-045]
  - mechanistic_edges[edge-054]
  - mechanistic_edges[edge-056]
  - mechanistic_edges[edge-061]
  evidence_ids:
  - native
  - primary
  - physiological-comparison
  - source-definition
  - protein-authorities
  - nadh-figures
  - adh1-oxidation
  - predecessor
  normalization_reason: The full 1993 paper resolves the reverse-direction measurement.
    Positive forward measurements have unassigned isozyme composition or a different
    reducing cofactor.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/leucine-degradation.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001018Z-leucine-degradation-yeast-causal-graph
    finding_id: isozyme-aldehyde-reduction
actions:
- action_id: resolve-aldehyde-reduction
  description: Inspect forward assays with 3-methylbutanal and NADH for each named
    isozyme. Reconcile the Adh4 substrate exclusions and test the source-specific
    compartment assignments against direct evidence. Preserve the observed 1993 Adh1
    alcohol oxidation and the separate 1960 NADH and 2002 NADPH preparation contexts.
  finding_ids:
  - isozyme-aldehyde-reduction
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/leucine-degradation.yaml
    role: maintained pathway record
  acceptance_checks:
  - Distinguish whole-cell genetic support from direct enzyme assays.
  - Verify each assigned substrate, cofactor, construct and compartment.
  - Do not infer mitochondrial transport from chemical matching.
limitations:
- Agent self-review; no independent or human approval.
- The six existing NADH assignments remain evidence-limited. Their computational and
  whole-cell source assertions are retained with narrower descriptions.
- Complete 2002 articles were read as reprints within the original institutional dissertation;
  separate journal PDFs were not acquired. Only the specified table pages were visually
  inspected.
- FY834alpha Adh6 to S288C Q04894 is a gene-product-level join. The full experimental
  insert/reference sequence equality was not independently established for either
  preparation.
- NADPH consumption assays and formal Rhea chemistry do not independently measure
  each ionic coefficient or establish physiological flux, compartment or exclusivity.
- The original thesis chapterIV observations are distinguished from peer-reviewed
  article reprints. Its selected sections were read; the whole dissertation was not.
  The GC-MS method is nonquantitative despite quantification language in the Results.
- Adh7 zinc binding is a similarity annotation. The Adh6 structural citation is inspected
  through UniProt annotation here, not independently claimed as a fully read structural
  paper; the2002 assay occupancy is unmeasured.
- The unchanged transaminase/decarboxylase, mitochondrial, strain and source-access
  limitations retain the immutable predecessor reading scope. No uncharacterized transport
  or native isozyme dominance is asserted.
- All116 current KGX edges, including their declared coefficients, agree with native
  content. This addresses the earlier technical export limit without converting source-limited
  claims into demonstrated physiology.
- The NADH traces identify substrate-dependent cofactor oxidation. The commercial
  crystalline enzyme was not assigned a gene product in the source. The Adh1 oxidation
  dataset provides a separate direction and preparation. The application-bound receipts
  for the Adh6 and Adh7 UniProt records and the Larroy dissertation verify local objects
  and catalog records and list Drive publication as pending.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261214T001018Z-leucine-degradation-yeast-causal-graph
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
