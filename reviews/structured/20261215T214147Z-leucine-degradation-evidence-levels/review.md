# Scientific successor review of leucine degradation

- Review: 20261215T214147Z-leucine-degradation-evidence-levels
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T21:41:42.436852Z
- Finished UTC: 2026-12-15T21:41:47.405889Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The genetic experiments measure whole-cell production of isoamyl alcohol from leucine in defined deletion backgrounds. They leave the individual forward NADH reaction and each enzyme’s share of flux unresolved. Purified Gre2, Adh6 and Adh7 measurements used NADPH. The Adh1 reverse experiment used NAD+ and the alcohol. The source-specific review also identified 12 cofactor assignments that rely on indirect evidence. The reciprocal-deletion experiment directly compared Pdc5 and Pdc1 thiamine diphosphate responses in yeast extracts; the numerical affinities and subunit occupancy were unreported.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7e93a88214a2a1c81f38f44eff803bf5368e6e35.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-4112 | data/pathways/leucine-degradation.yaml | maintained | leucine degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-4112 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-4112 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx | passed | True | gomodel:YeastPathways_PWY3O-4112 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-4112 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-4112 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-4112 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-4112 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-4112 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-4112 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-4112 | 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-4112 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY3O-4112.

The genetic experiments measure whole-cell production of isoamyl alcohol from leucine in defined deletion backgrounds. They leave the individual forward NADH reaction and each enzyme’s share of flux unresolved. Purified Gre2, Adh6 and Adh7 measurements used NADPH. The Adh1 reverse experiment used NAD+ and the alcohol. The source-specific review also identified 12 cofactor assignments that rely on indirect evidence. The reciprocal-deletion experiment directly compared Pdc5 and Pdc1 thiamine diphosphate responses in yeast extracts; the numerical affinities and subunit occupancy were unreported.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-4112.

A defined WT recombinant Gre2 preparation turned over NADPH upon addition of 3-methylbutanal. Source-specific precursor, donor and readout evidence is attached to the existing balanced reaction. The original yeast strain table and residual activity qualify the independent genetic comparison. The reviewed S288C entry locates GRE2 at YOL151W. Hauser Table 4 and Keeble Figure 6 with supplementary Table S1 use different preparations, normalizations and measures of error. The specific recombinant activity is normalized by moles of protein. The yeast optical rates are normalized by mass of extract protein. The source-specific review also identified 12 cofactor assignments that rely on indirect evidence. The reciprocal-deletion experiment directly compared Pdc5 and Pdc1 thiamine diphosphate responses in yeast extracts; the numerical affinities and subunit occupancy were unreported.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: gomodel:YeastPathways_PWY3O-4112.

The record page and KGX export identify 18 relationships as predictions, including 12 additional cofactor assignments. Keep the existing isozyme-aldehyde-reduction finding open. The new Gre2 experiments use NADPH. The predecessor already distinguished the six NADH-associated enzymes, for which matched forward substrate/cofactor and physiological assignments remain incomplete. The cofactor assignments retain their experimental or similarity-based scope. No finding disposition changed in the cofactor review.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-4112.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### isozyme-aldehyde-reduction: Forward NADH turnover and compartmental flux remain unresolved for the six assigned isozymes

major / open / confirmed; issue key: leucine-20261212-isozyme-aldehyde-reduction.

The existing group of ADH1–5/SFA1 NADH-associated enzymes retains whole-cell, mixed-preparation or reverse-direction support at its stated scope. The new purified Gre2 and yeast GRE2 extract assays used NADPH, as did the earlier Adh6 and Adh7 assays. These studies do not identify the six enzymes’ forward NADH activities or their cellular flux contributions.

Disposition: The biochemical substrate is shared, but the direct Gre2 assay and extract data use a different reducing cofactor. The results leave the predecessor’s question about six distinct NADH-associated isozymes open.

## Recommended Actions And Acceptance Checks

### resolve-aldehyde-reduction

Retain the source-specific Gre2, Adh6 and Adh7 NADPH observations. Continue seeking direct forward 3-methylbutanal/NADH measurements on each unresolved yeast isozyme and independent physiological or compartment-specific flux evidence.

- Distinguish whole-cell genetic support from direct enzyme assays.
- Verify each assigned substrate, cofactor, construct and compartment.
- Do not infer mitochondrial transport from chemical matching.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/leucine-degradation.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 117 top-level edges, 0 detailed contexts, and 33 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261215T143113Z-leucine-adh67-nadph-followup/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The record page and KGX export identify 18 relationships as predictions, including 12 additional cofactor assignments. Keep the existing isozyme-aldehyde-reduction finding open. The new Gre2 experiments use NADPH. The predecessor already distinguished the six NADH-associated enzymes, for which matched forward substrate/cofactor and physiological assignments remain incomplete. The cofactor assignments retain their experimental or similarity-based scope. No finding disposition changed in the cofactor review. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-4112; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | A defined WT recombinant Gre2 preparation turned over NADPH upon addition of 3-methylbutanal. Source-specific precursor, donor and readout evidence is attached to the existing balanced reaction. The original yeast strain table and residual activity qualify the independent genetic comparison. |
| primary | PMID:11742541; PMID:12423374; hdl:10803/3550; Larroy2006 original institutional PDF: complete article reprints PDF49-58 and75-82; Table2/3 pixels on54,80,81; Methods50-51 and76. | supports | Separate purified Adh6 and Adh7 preparations directly support NADPH-dependent 3-methylbutanal reduction with precise donor/expression-host and cofactor conditions. Physiological assignments remain bounded. |
| physiological-comparison | hdl:10803/3550; Original thesis chapterIV PDF103-110 and117-129; Figure9 PDF121 visually inspected; nonquantitative GC-MS method PDF109 and discussion PDF129. | supports | The WT/adh6-deletion volatile comparison under glucose/leucine growth found no detectable difference. Extract activity and purified catalytic capability are not equated with an essential cellular route. |
| source-definition | GO:0052675; RHEA:18525; RHEA:18527; Pinned GO2026-07-26 exact term/definition/xref; original Rhea142 family18525, side/participant/compound nodes; independently checked ChEBI formulas and charges in chemistry.json. | supports | The five exact material terms balance in the NADPH reduction orientation. Chemical identity and balance remain distinct from enzyme attribution and native physiological flux. |
| protein-authorities | UniProtKB:Q04894; UniProtKB:P25377; Paired original authority JSON objects under /Q04894 and /P25377. Original JSON entry versions196/187; identity, genes, sequence, all comments, GO/SGD cross-references and selected exact citation identities. | supports | Reviewed authority identities connect ADH6/ADH7 to the original papers and exact NADPH activity. Adh6 zinc evidence is experimentally attributed; Adh7 is explicitly similarity-based. |
| nadh-figures | PMID:13856344; Printed pp. 568–569 (strain 5 and supplier), 572 (Figs. 2–3, filled circles) and 575 (discussion). Internet Archive microfilm, volume 74, issue 3, leaves 155–163. | supports | At pH 8.8, 3-methylbutanal addition lowered the NADH absorbance signal in two independently specified yeast preparations. The plots measure NADH oxidation. They do not identify an isozyme or directly quantify alcohol product. |
| adh1-oxidation | PMID:8463307; Archived publisher PDF, pp. 7793, 7795–7796. Table V fixes NAD+ and distinguishes wild type from the variants. Table II lists the aldehydes and identifies the provenance of its wild-type column. | supports | Wild-type Adh1 had no measurable oxidation of 3-methyl-1-butanol in the tested concentration range up to 100 mM. The W93A variant oxidized this alcohol. The aldehyde comparison did not supply a wild-type measurement with the branched aldehyde in this record. |
| gre2-reference-protein | UniProtKB:Q12068; Reviewed entry 178, sequence 1, organism 559292, YOL151W, SGD:S000005511, catalytic and physiological Rhea annotations and evidence links. | supports | The 342-residue S288C gene product is assigned 3-methylbutanal/NADPH reduction in direction RHEA:18527. UniProt cites the original yeast extract paper for this activity. |
| gre2-extract-comparison | PMID:16999827; Original Wiley PDF, Table 1 p. 85, enzyme assays p. 86, Results p. 88 and Table 4 p. 89, rightmost column with footnote. | supports | Induced IWD72 extracts gave 11.79 ± 0.1 and 71.1.2 gre2::KANMX4, leu2Δ0 extracts gave 5.19 ± 0.3 mOD/min/mg with isovaleraldehyde and NADPH. This was the mean ± SE of two cultures with duplicate determinations. Substrate-free buffer was used as the spectrophotometric blank. |
| gre2-purified-wt | PMID:34324879; Original Figure 6B reaction schematic and green WT absorption curves in 6C and 6D. Key resources, plasmid construction, protein purification and Gre2p activity assay in the corresponding published paper. | supports | A synthetic S. cerevisiae Gre2 comparator expressed in E. coli BL21 DE3 RIPL showed an A340 decrease with 1.5 mM isovaleraldehyde and 0.25 mM NADPH. The assigned alcohol was shown in the schematic. No product-specific assay was reported for these traces. |
| gre2-wt-specific-activity | PMID:34324879, original Document S1; Supplement PDF p. 8, Table S1 WT row, specific activity column and caption. The original deposited supplement and the selected page are identified by SHA-256. | supports | The WT comparator gave 1,892 ± 294 µmol NADPH min⁻¹ per µmol protein, mean ± SD of three biological replicates. The table heading transposes the letters of NADPH. The caption and the published assay specify the cofactor identity. |
| pdc5-thdp-extracts | PMID:2185016; Printed pp. 617–620, Table 1b, Fig. 5 and p. 620 Discussion, “Pyruvate decarboxylase structure”. The discussion reports the ThDP comparison as data not shown. | supports | The authors compared the Pdc1 and Pdc5 activities in reciprocal-deletion yeast extracts and reported no detectable difference in apparent affinity for thiamin diphosphate. They did not give numerical ThDP values or determine bound cofactor stoichiometry. |

## Limits And Additional Notes

- Hauser compared extracts of prototrophic IWD72 with the cross-derived gre2::KANMX4, leu2Δ0 segregant 71.1.2 after 5.5 h of isoamyl-alcohol exposure. The 44% residual is the measured total extract activity under that condition. Its enzymatic source was not identified.
- The purified WT comparator expresses a synthetic yeast gene in a bacterial host. The paper identifies the yeast species and does not give a particular yeast donor strain. The reviewed S288C accession identifies the reference protein separately.
- The purified assay follows NADPH depletion at 340 nm. Isoamyl alcohol is the product assigned by the reaction schematic and Rhea equation. The reported optical assay did not directly quantify intracellular or released alcohol.
- The older NADH traces have unresolved isozyme composition. The Adh1 oxidation experiment measured the opposite direction. The respective physiological and compartment-specific contributions of the six separate NADH assignments remain unresolved.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214147Z-leucine-degradation-evidence-levels
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of leucine degradation
started_at: '2026-12-15T21:41:42.436852Z'
finished_at: '2026-12-15T21:41:47.405889Z'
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
summary: The genetic experiments measure whole-cell production of isoamyl alcohol
  from leucine in defined deletion backgrounds. They leave the individual forward
  NADH reaction and each enzyme’s share of flux unresolved. Purified Gre2, Adh6 and
  Adh7 measurements used NADPH. The Adh1 reverse experiment used NAD+ and the alcohol.
  The source-specific review also identified 12 cofactor assignments that rely on
  indirect evidence. The reciprocal-deletion experiment directly compared Pdc5 and
  Pdc1 thiamine diphosphate responses in yeast extracts; the numerical affinities
  and subunit occupancy were unreported.
source:
  git_revision: 7e93a88214a2a1c81f38f44eff803bf5368e6e35
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: c495577457528ccae271d3648fed8d33a6f695d29c10f37876f6f9ab7cb02a39
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 18d280aa3c0d9dc6d5b7c49419e117bc7b524739a0deba7835ab42a7b8ee80c2
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 01dac66c338590c04b9cdb43d6a148ceae7e189c0d6e703bfea5cad34f99b1b9
    role: context
  - path: data/pathways/leucine-degradation.yaml
    sha256: 0c557b518c1d421882ca8be403384178cee4c9b13cab4a7dfb88d555d0c8567b
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
    sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
    role: context
  - path: reviews/structured/20261215T143113Z-leucine-adh67-nadph-followup/review.yaml
    sha256: 6f140c3d9d56adfbd3628d2eb95b7d8fee42cdb04652390546f17296d31da44c
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: d74a41ee95659b8c2beab578e29f63568b8dfe761f050faabde27c1c4a9f9856
    role: context
  - path: src/pathwaymech/reaction_mechanisms.py
    sha256: 6b9efe0e147ba6356fd7a686bbc8f6325902224f15bcf62ee08a974c37a28d07
    role: context
  - path: src/pathwaymech/schema.py
    sha256: 6bb972fb00127699599edb26c21c5b5115dc5bbb8e20597e218c0e34fa5fba17
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: d34c1af555125f17f65b91beb47fd16d3ecf69cbaa7ebda5acbacf0d1d28077b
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
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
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
  summary: 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04)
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
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: 0c557b518c1d421882ca8be403384178cee4c9b13cab4a7dfb88d555d0c8567b
  summary: The current native record has 117 top-level edges, 0 detailed contexts,
    and 33 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T143113Z-leucine-adh67-nadph-followup/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: context_only
  snapshot_sha256: 6f140c3d9d56adfbd3628d2eb95b7d8fee42cdb04652390546f17296d31da44c
  summary: The record page and KGX export identify 18 relationships as predictions,
    including 12 additional cofactor assignments. Keep the existing isozyme-aldehyde-reduction
    finding open. The new Gre2 experiments use NADPH. The predecessor already distinguished
    the six NADH-associated enzymes, for which matched forward substrate/cofactor
    and physiological assignments remain incomplete. The cofactor assignments retain
    their experimental or similarity-based scope. No finding disposition changed in
    the cofactor review.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-4112
  locator: /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json;
    /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  summary: Complete candidate projection reading and lossless comparison followed
    by every final residual and new history. Target KGX edges, nested contexts, evidence,
    qualifiers and coefficients match the native record; unrelated records and mappings
    remain unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings; implementation scope and source-access limits.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
  summary: A defined WT recombinant Gre2 preparation turned over NADPH upon addition
    of 3-methylbutanal. Source-specific precursor, donor and readout evidence is attached
    to the existing balanced reaction. The original yeast strain table and residual
    activity qualify the independent genetic comparison.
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
  accessed_at: '2026-12-15T21:41:47.405889Z'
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
  accessed_at: '2026-12-15T21:41:47.405889Z'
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
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: protein-authorities
  kind: database
  reference: UniProtKB:Q04894; UniProtKB:P25377
  locator: Paired original authority JSON objects under /Q04894 and /P25377. Original
    JSON entry versions196/187; identity, genes, sequence, all comments, GO/SGD cross-references
    and selected exact citation identities.
  support: supports
  summary: Reviewed authority identities connect ADH6/ADH7 to the original papers
    and exact NADPH activity. Adh6 zinc evidence is experimentally attributed; Adh7
    is explicitly similarity-based.
  snapshot_sha256: c71a188db6f33495c8347781aba7fb67b7fbd03ead27efbb5c963d00c585dd96
  accessed_at: '2026-12-15T21:41:47.405889Z'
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
  accessed_at: '2026-12-15T21:41:47.405889Z'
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
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: gre2-reference-protein
  kind: database
  reference: UniProtKB:Q12068
  locator: Reviewed entry 178, sequence 1, organism 559292, YOL151W, SGD:S000005511,
    catalytic and physiological Rhea annotations and evidence links.
  support: supports
  snapshot_sha256: 6fd4b20e980363ab0645ff8d83a9fa9d5c529312ffc0dd3e666c17c504f57d88
  summary: The 342-residue S288C gene product is assigned 3-methylbutanal/NADPH reduction
    in direction RHEA:18527. UniProt cites the original yeast extract paper for this
    activity.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: gre2-extract-comparison
  kind: primary_source
  reference: PMID:16999827
  locator: Original Wiley PDF, Table 1 p. 85, enzyme assays p. 86, Results p. 88 and
    Table 4 p. 89, rightmost column with footnote.
  support: supports
  snapshot_sha256: cfafb4b428110ebd2cd3ff4169c581858a14322f5acd5c906e634a9b81be69d8
  summary: Induced IWD72 extracts gave 11.79 ± 0.1 and 71.1.2 gre2::KANMX4, leu2Δ0
    extracts gave 5.19 ± 0.3 mOD/min/mg with isovaleraldehyde and NADPH. This was
    the mean ± SE of two cultures with duplicate determinations. Substrate-free buffer
    was used as the spectrophotometric blank.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: gre2-purified-wt
  kind: primary_source
  reference: PMID:34324879
  locator: Original Figure 6B reaction schematic and green WT absorption curves in
    6C and 6D. Key resources, plasmid construction, protein purification and Gre2p
    activity assay in the corresponding published paper.
  support: supports
  snapshot_sha256: 092eb01f1b52b5e5cfe348afbf661e2b8bd5789910288cea2afe1a580ef468d7
  summary: A synthetic S. cerevisiae Gre2 comparator expressed in E. coli BL21 DE3
    RIPL showed an A340 decrease with 1.5 mM isovaleraldehyde and 0.25 mM NADPH. The
    assigned alcohol was shown in the schematic. No product-specific assay was reported
    for these traces.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: gre2-wt-specific-activity
  kind: primary_source
  reference: PMID:34324879, original Document S1
  locator: Supplement PDF p. 8, Table S1 WT row, specific activity column and caption.
    The original deposited supplement and the selected page are identified by SHA-256.
  support: supports
  snapshot_sha256: 2f5b1e2c28ebd678453fac59171ec50569da700d11509ae116f114debf83830f
  summary: The WT comparator gave 1,892 ± 294 µmol NADPH min⁻¹ per µmol protein, mean
    ± SD of three biological replicates. The table heading transposes the letters
    of NADPH. The caption and the published assay specify the cofactor identity.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: pdc5-thdp-extracts
  kind: primary_source
  reference: PMID:2185016
  locator: Printed pp. 617–620, Table 1b, Fig. 5 and p. 620 Discussion, “Pyruvate
    decarboxylase structure”. The discussion reports the ThDP comparison as data not
    shown.
  snapshot_sha256: e437935c3360bcad4aa7dd012d4726fcfce3c61dc43f0c60e17531d966345428
  support: supports
  summary: The authors compared the Pdc1 and Pdc5 activities in reciprocal-deletion
    yeast extracts and reported no detectable difference in apparent affinity for
    thiamin diphosphate. They did not give numerical ThDP values or determine bound
    cofactor stoichiometry.
  accessed_at: '2026-12-15T21:41:47.405889Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The genetic experiments measure whole-cell production of isoamyl alcohol
    from leucine in defined deletion backgrounds. They leave the individual forward
    NADH reaction and each enzyme’s share of flux unresolved. Purified Gre2, Adh6
    and Adh7 measurements used NADPH. The Adh1 reverse experiment used NAD+ and the
    alcohol. The source-specific review also identified 12 cofactor assignments that
    rely on indirect evidence. The reciprocal-deletion experiment directly compared
    Pdc5 and Pdc1 thiamine diphosphate responses in yeast extracts; the numerical
    affinities and subunit occupancy were unreported.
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
  - gre2-reference-protein
  - gre2-extract-comparison
  - gre2-purified-wt
  - gre2-wt-specific-activity
  - pdc5-thdp-extracts
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: A defined WT recombinant Gre2 preparation turned over NADPH upon addition
    of 3-methylbutanal. Source-specific precursor, donor and readout evidence is attached
    to the existing balanced reaction. The original yeast strain table and residual
    activity qualify the independent genetic comparison. The reviewed S288C entry
    locates GRE2 at YOL151W. Hauser Table 4 and Keeble Figure 6 with supplementary
    Table S1 use different preparations, normalizations and measures of error. The
    specific recombinant activity is normalized by moles of protein. The yeast optical
    rates are normalized by mass of extract protein. The source-specific review also
    identified 12 cofactor assignments that rely on indirect evidence. The reciprocal-deletion
    experiment directly compared Pdc5 and Pdc1 thiamine diphosphate responses in yeast
    extracts; the numerical affinities and subunit occupancy were unreported.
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
  - gre2-reference-protein
  - gre2-extract-comparison
  - gre2-purified-wt
  - gre2-wt-specific-activity
  - pdc5-thdp-extracts
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: The record page and KGX export identify 18 relationships as predictions,
    including 12 additional cofactor assignments. Keep the existing isozyme-aldehyde-reduction
    finding open. The new Gre2 experiments use NADPH. The predecessor already distinguished
    the six NADH-associated enzymes, for which matched forward substrate/cofactor
    and physiological assignments remain incomplete. The cofactor assignments retain
    their experimental or similarity-based scope. No finding disposition changed in
    the cofactor review.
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
  - gre2-reference-protein
  - gre2-extract-comparison
  - gre2-purified-wt
  - gre2-wt-specific-activity
  - pdc5-thdp-extracts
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
  description: The existing group of ADH1–5/SFA1 NADH-associated enzymes retains whole-cell,
    mixed-preparation or reverse-direction support at its stated scope. The new purified
    Gre2 and yeast GRE2 extract assays used NADPH, as did the earlier Adh6 and Adh7
    assays. These studies do not identify the six enzymes’ forward NADH activities
    or their cellular flux contributions.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4112
  field_paths:
  - mechanistic_edges[id=edge-005]
  - mechanistic_edges[id=edge-036]
  - mechanistic_edges[id=edge-045]
  - mechanistic_edges[id=edge-054]
  - mechanistic_edges[id=edge-056]
  - mechanistic_edges[id=edge-061]
  evidence_ids:
  - native
  - predecessor
  - primary
  - nadh-figures
  - adh1-oxidation
  - gre2-extract-comparison
  - gre2-purified-wt
  - gre2-wt-specific-activity
  normalization_reason: Retain the historical major finding for the six NADH assignments.
    Gre2 supplies an experimentally demonstrated controller of the separate balanced
    NADPH reaction.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/leucine-degradation.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001018Z-leucine-degradation-yeast-causal-graph
    finding_id: isozyme-aldehyde-reduction
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-leucine-adh67-nadph-followup
    finding_id: isozyme-aldehyde-reduction
  disposition_reason: The biochemical substrate is shared, but the direct Gre2 assay
    and extract data use a different reducing cofactor. The results leave the predecessor’s
    question about six distinct NADH-associated isozymes open.
actions:
- action_id: resolve-aldehyde-reduction
  description: Retain the source-specific Gre2, Adh6 and Adh7 NADPH observations.
    Continue seeking direct forward 3-methylbutanal/NADH measurements on each unresolved
    yeast isozyme and independent physiological or compartment-specific flux evidence.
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
- Hauser compared extracts of prototrophic IWD72 with the cross-derived gre2::KANMX4,
  leu2Δ0 segregant 71.1.2 after 5.5 h of isoamyl-alcohol exposure. The 44% residual
  is the measured total extract activity under that condition. Its enzymatic source
  was not identified.
- The purified WT comparator expresses a synthetic yeast gene in a bacterial host.
  The paper identifies the yeast species and does not give a particular yeast donor
  strain. The reviewed S288C accession identifies the reference protein separately.
- The purified assay follows NADPH depletion at 340 nm. Isoamyl alcohol is the product
  assigned by the reaction schematic and Rhea equation. The reported optical assay
  did not directly quantify intracellular or released alcohol.
- The older NADH traces have unresolved isozyme composition. The Adh1 oxidation experiment
  measured the opposite direction. The respective physiological and compartment-specific
  contributions of the six separate NADH assignments remain unresolved.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T143113Z-leucine-adh67-nadph-followup
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
