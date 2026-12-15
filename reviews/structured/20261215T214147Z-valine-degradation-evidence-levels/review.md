# Scientific successor review of valine degradation

- Review: 20261215T214147Z-valine-degradation-evidence-levels
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T21:41:42.436852Z
- Finished UTC: 2026-12-15T21:41:47.405889Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The JDY4 overexpression comparison provides crude-extract observations for Adh4, Adh3 and Sfa1 and omitted an ADH5 expression condition. The GO-CAM assignments for those four individual forward reactions remain predictions. Purified wild-type Adh1 oxidized isobutanol with NAD+. The corresponding aldehyde/NADH experiment used an overexpression extract. These results support reversible substrate compatibility while the specific forward activity of isolated Adh1 remains inferred. Purified Adh2 has independent direct forward evidence. The source-specific review also identified 12 cofactor assignments that rely on indirect evidence. The reciprocal-deletion experiment directly compared Pdc5 and Pdc1 thiamine diphosphate responses in yeast extracts; the numerical affinities and subunit occupancy were unreported.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7e93a88214a2a1c81f38f44eff803bf5368e6e35.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-4105 | data/pathways/valine-degradation.yaml | maintained | valine degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-4105 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-4105 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx | passed | True | gomodel:YeastPathways_PWY3O-4105 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-4105 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-4105 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-4105 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-4105 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-4105 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-4105 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-4105 | 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-4105 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY3O-4105.

The JDY4 overexpression comparison provides crude-extract observations for Adh4, Adh3 and Sfa1 and omitted an ADH5 expression condition. The GO-CAM assignments for those four individual forward reactions remain predictions. Purified wild-type Adh1 oxidized isobutanol with NAD+. The corresponding aldehyde/NADH experiment used an overexpression extract. These results support reversible substrate compatibility while the specific forward activity of isolated Adh1 remains inferred. Purified Adh2 has independent direct forward evidence. The source-specific review also identified 12 cofactor assignments that rely on indirect evidence. The reciprocal-deletion experiment directly compared Pdc5 and Pdc1 thiamine diphosphate responses in yeast extracts; the numerical affinities and subunit occupancy were unreported.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-4105.

The graph binds the exact Table 4 substrate, donor and relative activity to Gre2 and the two input edges of the existing broad activity. It distinguishes the branched valine aldehyde from the adjacent leucine-aldehyde comparator. The Adh2 NADH measurements and all five formal NADPH coefficients retain their own sources. The deposited article chapter explicitly records the RSC publication and permission. The authors identify baker’s yeast YOL151W by peptide mass fingerprinting and characterize recombinant GRE2 expressed in E. coli. Table 4 reports NADPH oxidation in a single-concentration substrate comparison. The BY4741 deletion evidence is specific to 2,5-hexanedione. The source-specific review also identified 12 cofactor assignments that rely on indirect evidence. The reciprocal-deletion experiment directly compared Pdc5 and Pdc1 thiamine diphosphate responses in yeast extracts; the numerical affinities and subunit occupancy were unreported.

### Explicit predecessor finding reassessment

completeness: unknown. Targets: gomodel:YeastPathways_PWY3O-4105.

The record page and KGX export identify 17 relationships as predictions, including 12 additional cofactor assignments. Carry forward the thirteen-record valine successor’s open finding. The new Gre2 measurement establishes an alternative NADPH-dependent activity. Its different cofactor and recombinant preparation leave five forward NADH assignments and native compartmental contributions unresolved. The cofactor assignments retain their experimental or similarity-based scope. No finding disposition changed in the cofactor review.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-4105.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### isozyme-aldehyde-reduction: Purified Adh2 supports forward aldehyde reduction while five isozyme assignments and native compartmental flux remain unresolved

major / open / confirmed; issue key: valine-20261212-isozyme-aldehyde-reduction.

Ni-NTA-purified yeast Adh2 expressed in E. coli reduced isobutyraldehyde with NADH. A separately assayed ADH2-overexpressing yeast crude extract had the largest activity in its six-condition panel. The smaller ADH1 and minor or undetectable ADH3, ADH4 and SFA1 extract signals retain the shared cellular background, and the experiment omitted ADH5 overexpression. The other five imported isozymes lack purified forward measurements with this substrate and cofactor in the inspected sources. The measured Adh1 reverse reaction and the separate Adh6/7/Gre2 NADPH reaction retain their original evidence. Native compartmental flux for all six remains unresolved.

Disposition: The preceding successor grounded Adh2 specifically with forward NADH kinetics. The new Gre2 result uses NADPH and leaves the other five NADH assignments and native compartmental flux unresolved.

## Recommended Actions And Acceptance Checks

### resolve-aldehyde-reduction

Preserve the individually supported Adh2/NADH and Gre2, Adh6 and Adh7/NADPH activities. Seek exact forward isobutyraldehyde/NADH assays for the five remaining isozyme assignments and evidence for native compartmental flux.

- Distinguish whole-cell genetic support from direct enzyme assays.
- Verify each assigned substrate, cofactor, construct and compartment.
- Do not infer mitochondrial transport from chemical matching.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/valine-degradation.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 139 top-level edges, 0 detailed contexts, and 37 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261215T184330Z-valine-adh2-forward-primary-assays/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The record page and KGX export identify 17 relationships as predictions, including 12 additional cofactor assignments. Carry forward the thirteen-record valine successor’s open finding. The new Gre2 measurement establishes an alternative NADPH-dependent activity. Its different cofactor and recombinant preparation leave five forward NADH assignments and native compartmental contributions unresolved. The cofactor assignments retain their experimental or similarity-based scope. No finding disposition changed in the cofactor review. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-4105; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The graph binds the exact Table 4 substrate, donor and relative activity to Gre2 and the two input edges of the existing broad activity. It distinguishes the branched valine aldehyde from the adjacent leucine-aldehyde comparator. The Adh2 NADH measurements and all five formal NADPH coefficients retain their own sources. |
| primary | PMID:11742541; PMID:12423374; hdl:10803/3550; Larroy2006 original dissertation PDF49-58 and75-82 complete primary-article reprints; Table2 pixels PDF54 and80. Methods PDF50-51 and76. | supports | Separate purified Adh6 and Adh7 preparations show2-methylpropanal NADPH-dependent reduction, with precise donor, expression-host and assay conditions. |
| source-definition | GO:0008106; GO:0103050; CHEBI:48943; CHEBI:46645; CHEBI:57783; CHEBI:58349; CHEBI:15378; Original exact GO and ChEBI authority extraction and formal balance in identity-chemistry.json. Its GO and ChEBI fields carry the underlying snapshot digests. | supports | Current broad GO identity is used with explicit substrate scope. Exact ChEBI ionic states balance in the NADPH reduction orientation; this is a curator-derived formal equation, not an exact issued Rhea identity. |
| protein-authorities | UniProtKB:Q04894; UniProtKB:P25377; Exact Adh6 and Adh7 UniProt entries retained beside protein-reading.json. The digest identifies the attributed combined reading. | supports | The reviewed identities link the original Adh6/7 papers and distinguish experimental Adh6 zinc attribution from Adh7 similarity evidence. |
| nadh-figures | PMID:13856344; Printed pp. 568–569 (strain 5 and supplier), 572 (Figs. 2–3, open triangles) and 575 (discussion). Internet Archive microfilm, volume 74, issue 3, leaves 155–163. | supports | At pH 8.8, 2-methylpropanal addition lowered the NADH absorbance signal in two independently specified yeast preparations. The plots measure NADH oxidation. They do not identify an isozyme or directly quantify alcohol product. |
| adh1-oxidation | PMID:8463307; Archived publisher PDF, pp. 7793, 7795–7796. Table V fixes NAD+ and distinguishes wild type from the variants. Table II lists the aldehydes and identifies the provenance of its wild-type column. | supports | Wild-type Adh1 oxidized 2-methyl-1-propanol with 1 mM NAD+. The reported V was 0.19 s⁻¹, Km was 25 mM and V/K was 7.6 M⁻¹ s⁻¹. The T48S preparation gave V/K of 40 M⁻¹ s⁻¹. The aldehyde comparison did not supply a wild-type measurement with the branched aldehyde in this record. |
| adh2-purified | DOI:10.1007/s00253-009-2085-6; Table 1 on p. 652, Methods on p. 653, Fig. 4 and Table 3 on p. 655. | supports | His-tagged yeast Adh2 from pTW3 in E. coli BL21-CodonPlus(DE3)-RIL-X was Ni-NTA purified. For NADH and isobutyraldehyde the fitted Km was 385.1 ± 30.7 mM, kcat 0.9 ± 0.1 s⁻¹ and reported efficiency 2.2 × 10⁻³ mM⁻¹ s⁻¹. Acetaldehyde had a much lower Km in the same preparation. |
| jdy4-extract | DOI:10.1186/1754-6834-5-65; Figure 6A/B and Results, p. 7, Table 1, p. 11, and Methods, pp. 12 and 14. | supports | The ADH2-expressing JDY4 crude extract gave 22.98 ± 0.215 mU/mg total protein at 50 mM isobutyraldehyde with 0.23 mM NADH. The smaller ADH1 bar and little or no activity in the ADH3, ADH4, ADH6 and SFA1 conditions are extract comparisons. The ADH5 deletion host had no ADH5 expression arm. |
| jdy4-supplement | DOI:10.1186/1754-6834-5-65, Additional file 1; Publisher DOCX, first table (Table S1), rows 16–21 counting the header, especially row 17 p426H7-Adh2. | supports | The matching six-plasmid series includes p426H7-Adh2 carrying yeast ADH2. The row 45 name and characteristics disagree for a different vector, which was excluded from the evidence. |
| gre2-reference | UniProtKB:Q12068; Reviewed entry 178, taxon 559292, locus YOL151W, SGD:S000005511 and cross-references. | supports | GRE2 maps to the S288C reference product with 342 amino acids. The source-specific substrate measurements are separate primary evidence. |
| gre2-recombinant-table4 | PMID:20237665; Royal Society of Chemistry article reproduced in the lead author’s Düsseldorf dissertation, chapter 2.1. Printed chapter pp. 33–34 (article identity), 37–38 (YOL151W and recombinant preparation), 41–44 (substrate screen and Table 4/continuation) and 45–47 (strain scope, construct and assay). | supports | Table 4 gives 153% activity for 15 mM 2-methylpropanal with NADPH. Its 100% reference is 50 U/mg with 2,5-hexanedione. The adjacent row reports 174% with 3-methylbutanal. The enzyme activity assay follows A340. Table 4 reports one relative value per substrate. |
| pdc5-thdp-extracts | PMID:2185016; Printed pp. 617–620, Table 1b, Fig. 5 and p. 620 Discussion, “Pyruvate decarboxylase structure”. The discussion reports the ThDP comparison as data not shown. | supports | The authors compared the Pdc1 and Pdc5 activities in reciprocal-deletion yeast extracts and reported no detectable difference in apparent affinity for thiamin diphosphate. They did not give numerical ThDP values or determine bound cofactor stoichiometry. |

## Limits And Additional Notes

- The recombinant yeast Adh2 donor strain and complete insert equivalence to S288C were unspecified. The JDY4 assay used a CEN.PK2-1C coding region and reports specific activity per mg total crude-extract protein.
- Neither forward assay directly quantified isobutanol or proton stoichiometry in the kinetic reaction mixtures. Table 3 gives fitted parameters with an unspecified error measure. Brat et al. state at least triplicate enzyme assays. Figure 6 gives no empty-vector baseline or definition of its error bars.
- The five remaining NADH isozyme assignments and native compartmental flux remain open. Historical enzyme preparations have unassigned gene products. Wild-type Adh1 alcohol oxidation and the two separate Adh6/7 NADPH assays have different direction or cofactor constraints.
- The complete2002 articles were inspected as reprints in the original institutional dissertation. Separate journal PDFs were not acquired. Only the specified table pixels were visually inspected.
- FY834alpha Adh6 to S288C Q04894 is a gene-product join. Complete experimental insert/reference sequence equivalence was not independently established for either preparation.
- GO:0008106 is broad. The graph restricts it to the stated substrate/cofactor assay context and does not claim activity on every possible substrate or an issued exact NADPH Rhea equation.
- Adh7 zinc evidence is by similarity. Adh6 structural evidence is inspected through UniProt annotation here, not claimed as an independently read structural paper; occupancy in the2002 preparation is unmeasured.
- The unchanged transaminase, decarboxylase, mitochondrial transport, strain and source-access limits retain the complete predecessor reading scope.
- The recombinant Gre2 screen gives a single relative activity at 15 mM 2-methylpropanal. It reports no aldehyde-specific Km, error estimate, substrate-free blank or direct isobutanol measurement for this row. The yeast DNA donor strain is unspecified in the cloning paragraph.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214147Z-valine-degradation-evidence-levels
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of valine degradation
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
summary: The JDY4 overexpression comparison provides crude-extract observations for
  Adh4, Adh3 and Sfa1 and omitted an ADH5 expression condition. The GO-CAM assignments
  for those four individual forward reactions remain predictions. Purified wild-type
  Adh1 oxidized isobutanol with NAD+. The corresponding aldehyde/NADH experiment used
  an overexpression extract. These results support reversible substrate compatibility
  while the specific forward activity of isolated Adh1 remains inferred. Purified
  Adh2 has independent direct forward evidence. The source-specific review also identified
  12 cofactor assignments that rely on indirect evidence. The reciprocal-deletion
  experiment directly compared Pdc5 and Pdc1 thiamine diphosphate responses in yeast
  extracts; the numerical affinities and subunit occupancy were unreported.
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
  - path: data/pathways/valine-degradation.yaml
    sha256: 7ada193795b5b7ed5e7f57876b3543a48c87a8b858bae8ab262baf06f84d63c9
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
    sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
    role: context
  - path: reviews/structured/20261215T184330Z-valine-adh2-forward-primary-assays/review.yaml
    sha256: 3e0e6f96484a74f75fc5c9eefddf23ed0533bae74569ffc28eb0c3547ca5802a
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
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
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
  summary: 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04)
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
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: 7ada193795b5b7ed5e7f57876b3543a48c87a8b858bae8ab262baf06f84d63c9
  summary: The current native record has 139 top-level edges, 0 detailed contexts,
    and 37 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T184330Z-valine-adh2-forward-primary-assays/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: context_only
  snapshot_sha256: 3e0e6f96484a74f75fc5c9eefddf23ed0533bae74569ffc28eb0c3547ca5802a
  summary: The record page and KGX export identify 17 relationships as predictions,
    including 12 additional cofactor assignments. Carry forward the thirteen-record
    valine successor’s open finding. The new Gre2 measurement establishes an alternative
    NADPH-dependent activity. Its different cofactor and recombinant preparation leave
    five forward NADH assignments and native compartmental contributions unresolved.
    The cofactor assignments retain their experimental or similarity-based scope.
    No finding disposition changed in the cofactor review.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-4105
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
  summary: The graph binds the exact Table 4 substrate, donor and relative activity
    to Gre2 and the two input edges of the existing broad activity. It distinguishes
    the branched valine aldehyde from the adjacent leucine-aldehyde comparator. The
    Adh2 NADH measurements and all five formal NADPH coefficients retain their own
    sources.
- evidence_id: primary
  kind: primary_source
  reference: PMID:11742541; PMID:12423374; hdl:10803/3550
  locator: Larroy2006 original dissertation PDF49-58 and75-82 complete primary-article
    reprints; Table2 pixels PDF54 and80. Methods PDF50-51 and76.
  support: supports
  snapshot_sha256: 4a31cce3a2cf89eaa20666e01b71be7a909479837236b49a1ab0f0f9876a35c2
  summary: Separate purified Adh6 and Adh7 preparations show2-methylpropanal NADPH-dependent
    reduction, with precise donor, expression-host and assay conditions.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: source-definition
  kind: database
  reference: GO:0008106; GO:0103050; CHEBI:48943; CHEBI:46645; CHEBI:57783; CHEBI:58349;
    CHEBI:15378
  locator: Original exact GO and ChEBI authority extraction and formal balance in
    identity-chemistry.json. Its GO and ChEBI fields carry the underlying snapshot
    digests.
  support: supports
  snapshot_sha256: e647370cd76509999a0e3c7e305553ca45809926b7d708373ced4f12b885f44b
  summary: Current broad GO identity is used with explicit substrate scope. Exact
    ChEBI ionic states balance in the NADPH reduction orientation; this is a curator-derived
    formal equation, not an exact issued Rhea identity.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: protein-authorities
  kind: database
  reference: UniProtKB:Q04894; UniProtKB:P25377
  locator: Exact Adh6 and Adh7 UniProt entries retained beside protein-reading.json.
    The digest identifies the attributed combined reading.
  support: supports
  summary: The reviewed identities link the original Adh6/7 papers and distinguish
    experimental Adh6 zinc attribution from Adh7 similarity evidence.
  snapshot_sha256: 10e4321e979650cba01d2bd260cfce2a3bce8dcd163f4acbaeb4c91ef112ab8f
  accessed_at: '2026-12-15T21:41:47.405889Z'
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
  accessed_at: '2026-12-15T21:41:47.405889Z'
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
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: adh2-purified
  kind: primary_source
  reference: DOI:10.1007/s00253-009-2085-6
  locator: Table 1 on p. 652, Methods on p. 653, Fig. 4 and Table 3 on p. 655.
  support: supports
  snapshot_sha256: 4ca603187149af027bd034e7a19164a95f7e933c9b965b83c29a1b03347c10e6
  summary: His-tagged yeast Adh2 from pTW3 in E. coli BL21-CodonPlus(DE3)-RIL-X was
    Ni-NTA purified. For NADH and isobutyraldehyde the fitted Km was 385.1 ± 30.7
    mM, kcat 0.9 ± 0.1 s⁻¹ and reported efficiency 2.2 × 10⁻³ mM⁻¹ s⁻¹. Acetaldehyde
    had a much lower Km in the same preparation.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: jdy4-extract
  kind: primary_source
  reference: DOI:10.1186/1754-6834-5-65
  locator: Figure 6A/B and Results, p. 7, Table 1, p. 11, and Methods, pp. 12 and
    14.
  support: supports
  snapshot_sha256: d08b44c18973c834096b79036a468868a66904f7b0f72b609f9153cb47fffe6c
  summary: The ADH2-expressing JDY4 crude extract gave 22.98 ± 0.215 mU/mg total protein
    at 50 mM isobutyraldehyde with 0.23 mM NADH. The smaller ADH1 bar and little or
    no activity in the ADH3, ADH4, ADH6 and SFA1 conditions are extract comparisons.
    The ADH5 deletion host had no ADH5 expression arm.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: jdy4-supplement
  kind: primary_source
  reference: DOI:10.1186/1754-6834-5-65, Additional file 1
  locator: Publisher DOCX, first table (Table S1), rows 16–21 counting the header,
    especially row 17 p426H7-Adh2.
  support: supports
  snapshot_sha256: cad84164178dfb12a1c6cf16c7dafef8c2f727ae6f30382080c47dd6eccf844d
  summary: The matching six-plasmid series includes p426H7-Adh2 carrying yeast ADH2.
    The row 45 name and characteristics disagree for a different vector, which was
    excluded from the evidence.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: gre2-reference
  kind: database
  reference: UniProtKB:Q12068
  locator: Reviewed entry 178, taxon 559292, locus YOL151W, SGD:S000005511 and cross-references.
  support: supports
  snapshot_sha256: 6fd4b20e980363ab0645ff8d83a9fa9d5c529312ffc0dd3e666c17c504f57d88
  summary: GRE2 maps to the S288C reference product with 342 amino acids. The source-specific
    substrate measurements are separate primary evidence.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: gre2-recombinant-table4
  kind: primary_source
  reference: PMID:20237665
  locator: Royal Society of Chemistry article reproduced in the lead author’s Düsseldorf
    dissertation, chapter 2.1. Printed chapter pp. 33–34 (article identity), 37–38
    (YOL151W and recombinant preparation), 41–44 (substrate screen and Table 4/continuation)
    and 45–47 (strain scope, construct and assay).
  support: supports
  snapshot_sha256: 17704f00c85185f8aa8048b2cbd997a7179fe17d4a6cccd19e2b595eddc5d07f
  summary: Table 4 gives 153% activity for 15 mM 2-methylpropanal with NADPH. Its
    100% reference is 50 U/mg with 2,5-hexanedione. The adjacent row reports 174%
    with 3-methylbutanal. The enzyme activity assay follows A340. Table 4 reports
    one relative value per substrate.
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
  summary: The JDY4 overexpression comparison provides crude-extract observations
    for Adh4, Adh3 and Sfa1 and omitted an ADH5 expression condition. The GO-CAM assignments
    for those four individual forward reactions remain predictions. Purified wild-type
    Adh1 oxidized isobutanol with NAD+. The corresponding aldehyde/NADH experiment
    used an overexpression extract. These results support reversible substrate compatibility
    while the specific forward activity of isolated Adh1 remains inferred. Purified
    Adh2 has independent direct forward evidence. The source-specific review also
    identified 12 cofactor assignments that rely on indirect evidence. The reciprocal-deletion
    experiment directly compared Pdc5 and Pdc1 thiamine diphosphate responses in yeast
    extracts; the numerical affinities and subunit occupancy were unreported.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4105
  evidence_ids:
  - native
  - primary
  - source-definition
  - protein-authorities
  - nadh-figures
  - adh1-oxidation
  - adh2-purified
  - jdy4-extract
  - jdy4-supplement
  - gre2-reference
  - gre2-recombinant-table4
  - pdc5-thdp-extracts
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The graph binds the exact Table 4 substrate, donor and relative activity
    to Gre2 and the two input edges of the existing broad activity. It distinguishes
    the branched valine aldehyde from the adjacent leucine-aldehyde comparator. The
    Adh2 NADH measurements and all five formal NADPH coefficients retain their own
    sources. The deposited article chapter explicitly records the RSC publication
    and permission. The authors identify baker’s yeast YOL151W by peptide mass fingerprinting
    and characterize recombinant GRE2 expressed in E. coli. Table 4 reports NADPH
    oxidation in a single-concentration substrate comparison. The BY4741 deletion
    evidence is specific to 2,5-hexanedione. The source-specific review also identified
    12 cofactor assignments that rely on indirect evidence. The reciprocal-deletion
    experiment directly compared Pdc5 and Pdc1 thiamine diphosphate responses in yeast
    extracts; the numerical affinities and subunit occupancy were unreported.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4105
  evidence_ids:
  - native
  - primary
  - source-definition
  - protein-authorities
  - nadh-figures
  - adh1-oxidation
  - adh2-purified
  - jdy4-extract
  - jdy4-supplement
  - gre2-reference
  - gre2-recombinant-table4
  - pdc5-thdp-extracts
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: unknown
  summary: The record page and KGX export identify 17 relationships as predictions,
    including 12 additional cofactor assignments. Carry forward the thirteen-record
    valine successor’s open finding. The new Gre2 measurement establishes an alternative
    NADPH-dependent activity. Its different cofactor and recombinant preparation leave
    five forward NADH assignments and native compartmental contributions unresolved.
    The cofactor assignments retain their experimental or similarity-based scope.
    No finding disposition changed in the cofactor review.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4105
  evidence_ids:
  - native
  - primary
  - source-definition
  - protein-authorities
  - nadh-figures
  - adh1-oxidation
  - adh2-purified
  - jdy4-extract
  - jdy4-supplement
  - gre2-reference
  - gre2-recombinant-table4
  - pdc5-thdp-extracts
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
  title: Purified Adh2 supports forward aldehyde reduction while five isozyme assignments
    and native compartmental flux remain unresolved
  description: Ni-NTA-purified yeast Adh2 expressed in E. coli reduced isobutyraldehyde
    with NADH. A separately assayed ADH2-overexpressing yeast crude extract had the
    largest activity in its six-condition panel. The smaller ADH1 and minor or undetectable
    ADH3, ADH4 and SFA1 extract signals retain the shared cellular background, and
    the experiment omitted ADH5 overexpression. The other five imported isozymes lack
    purified forward measurements with this substrate and cofactor in the inspected
    sources. The measured Adh1 reverse reaction and the separate Adh6/7/Gre2 NADPH
    reaction retain their original evidence. Native compartmental flux for all six
    remains unresolved.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4105
  field_paths:
  - mechanistic_edges[id=edge-019]
  - mechanistic_edges[id=edge-042]
  - mechanistic_edges[id=edge-061]
  - mechanistic_edges[id=edge-067]
  - mechanistic_edges[id=edge-087]
  - mechanistic_edges[id=edge-090]
  evidence_ids:
  - native
  - adh2-purified
  - jdy4-extract
  - jdy4-supplement
  - primary
  - source-definition
  - protein-authorities
  - nadh-figures
  - adh1-oxidation
  - predecessor
  - gre2-recombinant-table4
  normalization_reason: The named recombinant enzyme, defined aldehyde and NADH support
    forward biochemical capability for Adh2. Extracts from the common JDY4 host cannot
    independently assign residual activity to each introduced protein. Neither experiment
    measures the contributions of native S288C compartments.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/valine-degradation.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001018Z-valine-degradation-yeast-causal-graph
    finding_id: isozyme-aldehyde-reduction
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-valine-adh67-nadph-followup
    finding_id: isozyme-aldehyde-reduction
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-valine-adh2-forward-primary-assays
    finding_id: isozyme-aldehyde-reduction
  disposition_reason: The preceding successor grounded Adh2 specifically with forward
    NADH kinetics. The new Gre2 result uses NADPH and leaves the other five NADH assignments
    and native compartmental flux unresolved.
actions:
- action_id: resolve-aldehyde-reduction
  description: Preserve the individually supported Adh2/NADH and Gre2, Adh6 and Adh7/NADPH
    activities. Seek exact forward isobutyraldehyde/NADH assays for the five remaining
    isozyme assignments and evidence for native compartmental flux.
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
- The recombinant yeast Adh2 donor strain and complete insert equivalence to S288C
  were unspecified. The JDY4 assay used a CEN.PK2-1C coding region and reports specific
  activity per mg total crude-extract protein.
- Neither forward assay directly quantified isobutanol or proton stoichiometry in
  the kinetic reaction mixtures. Table 3 gives fitted parameters with an unspecified
  error measure. Brat et al. state at least triplicate enzyme assays. Figure 6 gives
  no empty-vector baseline or definition of its error bars.
- The five remaining NADH isozyme assignments and native compartmental flux remain
  open. Historical enzyme preparations have unassigned gene products. Wild-type Adh1
  alcohol oxidation and the two separate Adh6/7 NADPH assays have different direction
  or cofactor constraints.
- The complete2002 articles were inspected as reprints in the original institutional
  dissertation. Separate journal PDFs were not acquired. Only the specified table
  pixels were visually inspected.
- FY834alpha Adh6 to S288C Q04894 is a gene-product join. Complete experimental insert/reference
  sequence equivalence was not independently established for either preparation.
- GO:0008106 is broad. The graph restricts it to the stated substrate/cofactor assay
  context and does not claim activity on every possible substrate or an issued exact
  NADPH Rhea equation.
- Adh7 zinc evidence is by similarity. Adh6 structural evidence is inspected through
  UniProt annotation here, not claimed as an independently read structural paper;
  occupancy in the2002 preparation is unmeasured.
- The unchanged transaminase, decarboxylase, mitochondrial transport, strain and source-access
  limits retain the complete predecessor reading scope.
- The recombinant Gre2 screen gives a single relative activity at 15 mM 2-methylpropanal.
  It reports no aldehyde-specific Km, error estimate, substrate-free blank or direct
  isobutanol measurement for this row. The yeast DNA donor strain is unspecified in
  the cloning paragraph.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T184330Z-valine-adh2-forward-primary-assays
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
