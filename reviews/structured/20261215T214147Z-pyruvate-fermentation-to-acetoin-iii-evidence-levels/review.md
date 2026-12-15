# Scientific successor review of pyruvate fermentation to acetoin III

- Review: 20261215T214147Z-pyruvate-fermentation-to-acetoin-iii-evidence-levels
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-15T21:41:42.436852Z
- Finished UTC: 2026-12-15T21:41:47.405889Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The separated brewery enzyme supports acetoin formation with acetaldehyde alone and the isotope experiment traces acetaldehyde carbon with pyruvate present. Neither experiment identified an S288C isozyme. Recombinant Pdc1 turned over the mixed substrates, and individual Pdc1, Pdc5 and Pdc6 preparations decarboxylated pyruvate. The five remaining specific carboligation assignments come from the source models. The source-specific review also identified 3 cofactor assignments that rely on indirect evidence. The reciprocal-deletion experiment directly compared Pdc5 and Pdc1 thiamine diphosphate responses in yeast extracts; the numerical affinities and subunit occupancy were unreported.

## Scope And Provenance

Complete exact maintained microbial record and generated projection; inspected claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 7e93a88214a2a1c81f38f44eff803bf5368e6e35.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-440 | data/pathways/pyruvate-fermentation-to-acetoin-iii.yaml | maintained | pyruvate fermentation to acetoin III |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-440 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-440 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx | passed | True | gomodel:YeastPathways_PWY3O-440 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-440 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-440 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-440 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-440 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-440 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-440 | Completed successfully on the applied inputs; scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-440 | 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-440 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY3O-440.

The separated brewery enzyme supports acetoin formation with acetaldehyde alone and the isotope experiment traces acetaldehyde carbon with pyruvate present. Neither experiment identified an S288C isozyme. Recombinant Pdc1 turned over the mixed substrates, and individual Pdc1, Pdc5 and Pdc6 preparations decarboxylated pyruvate. The five remaining specific carboligation assignments come from the source models. The source-specific review also identified 3 cofactor assignments that rely on indirect evidence. The reciprocal-deletion experiment directly compared Pdc5 and Pdc1 thiamine diphosphate responses in yeast extracts; the numerical affinities and subunit occupancy were unreported.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-440.

The isotope measurement identifies a carbon contribution from added acetaldehyde under the mixed-substrate conditions. The acetaldehyde-only initial-rate measurements independently establish activity of the α4 fraction and of the brewery mixture. The three source-model copies of each reaction retain the correct material roles and coefficients. The NLM-issued abstract and the original printed Methods, Figure 1 caption and Results distinguish the isotope conditions, product measurement and enzyme preparation. Kuo and colleagues documented distinct chromatography and gel patterns in the earlier purification study. Those experiments establish biochemical fractions without assigning them to the yeast reference genes. The source-specific review also identified 3 cofactor assignments that rely on indirect evidence. The reciprocal-deletion experiment directly compared Pdc5 and Pdc1 thiamine diphosphate responses in yeast extracts; the numerical affinities and subunit occupancy were unreported.

### Explicit predecessor finding reassessment

completeness: concern. Targets: gomodel:YeastPathways_PWY3O-440.

The record page and KGX export identify 8 relationships as predictions, including 3 additional cofactor assignments. Retain the open isozyme-carboligation finding. The α4 preparation narrows the experimental attribution within the brewery material, and the mixed-substrate tracer result establishes incorporation of added acetaldehyde carbon. The five S288C-specific assignments still require gene-identified assays. The cofactor assignments retain their experimental or similarity-based scope. No finding disposition changed in the cofactor review.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-440.

The exact target edges, evidence, references, qualifiers and coefficients agree across the native record and checked generated outputs.

## Findings

### isozyme-carboligation: Resolve the five remaining isozyme-specific acetoin side reactions

major / open / confirmed; issue key: acetoin-20261212-isozyme-carboligation.

The separated brewery α4 fraction catalyzed acetaldehyde condensation and incorporated labeled acetaldehyde carbon in the pyruvate-containing assay. The prior commercial preparations and individual recombinant Pdc1 mixed-substrate result retain their respective scopes. The α4 fraction has no verified S288C gene assignment. Direct gene-specific evidence remains outstanding for the five listed combinations.

## Recommended Actions And Acceptance Checks

### resolve-carboligation

Seek gene-identified forward assays for the two-acetaldehyde reaction of Pdc1 and the two acetoin-forming reactions for each of Pdc5 and Pdc6. Keep brewery α4 isotope measurements and the confirmed recombinant Pdc1 mixed-substrate result attached to their own preparations.

- Separate PDC isozyme decarboxylation from acetoin carboligation evidence.
- Persist justified changes through native history and save a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/pyruvate-fermentation-to-acetoin-iii.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The current native record has 89 top-level edges, 0 detailed contexts, and 20 references. Complete prior reading and all source-bound changes plus final residuals cover the exact current record. |
| predecessor | reviews/structured/20261215T184330Z-acetoin-brewing-yeast-primary-assays/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The record page and KGX export identify 8 relationships as predictions, including 3 additional cofactor assignments. Retain the open isozyme-carboligation finding. The α4 preparation narrows the experimental attribution within the brewery material, and the mixed-substrate tracer result establishes incorporation of added acetaldehyde carbon. The five S288C-specific assignments still require gene-identified assays. The cofactor assignments retain their experimental or similarity-based scope. No finding disposition changed in the cofactor review. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-440; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-projection-reading.json; /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/final-output-checks.json | supports | Complete candidate projection reading and lossless comparison followed by every final residual and new history. Target KGX edges, nested contexts, evidence, qualifiers and coefficients match the native record; unrelated records and mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json; Record-specific candidate, primary/structured-source and local catalog bindings; implementation scope and source-access limits. | supports | The isotope measurement identifies a carbon contribution from added acetaldehyde under the mixed-substrate conditions. The acetaldehyde-only initial-rate measurements independently establish activity of the α4 fraction and of the brewery mixture. The three source-model copies of each reaction retain the correct material roles and coefficients. |
| wt-carboligation | PMID:11412091 https://doi.org/10.1021/bi002856m; Original article pp. 7369–7372 and 7375–7376. Publicly indexed original PDF text read; local artifact is an attributed selection with printed-page and line locators, textual fragments and experimental observations. | supports | The yeast WT reference and E477Q were C-terminal His6 proteins expressed in E. coli BL21 and purified on Talon. A coupled 2,3-butanediol dehydrogenase/NADH assay monitored acetoin. A parallel acetolactate assay additionally used acetolactate decarboxylase. WT formed acetoin with pyruvate and added acetaldehyde. At 100 mM added acetaldehyde the WT acetoin rate increased by about 10%; the authors attribute the product to one pyruvate-derived intermediate and one acetaldehyde. The assay also generates free acetaldehyde from pyruvate. The wild-type preparation is distinct from E477Q, D28A and D28N. |
| wt-gene-lineage | PMID:17182735 https://doi.org/10.1073/pnas.0609973104; Original NIH PMC full article, Materials and Methods, Bacterial Strains and Plasmids, Overexpression and Purification of Proteins, reference 36 and independent Crossref bibliography. | supports | The same laboratory names its His6 enzyme construct pET22b(+)-pdcI and attributes both construction and purification to Liu et al. 2001, DOI 10.1021/bi002855u. The original carboligation study cites that preparation as reference 12. The PNAS paper supplies construct lineage and does not present the acetoin assay. |
| variant-provenance | PMID:19246454 https://doi.org/10.1074/jbc.M806228200; Original NIH PMC full article, Enzyme Purification, data collection, deposited variants and acknowledgments. | context_only | The authors identify the Jordan laboratory as the source of the D28A and E477Q variants and link the structures to deposits 2VK1 and 2VK8. A crystal does not establish turnover of the WT reagent. |
| d28a-coordinates | DOI:10.2210/pdb2vk1/pdb https://doi.org/10.2210/pdb2vk1/pdb; Original wwPDB coordinates, _entity_poly, _struct_ref, _struct_ref_seq and _struct_ref_seq_dif; complete 563-residue comparison. | context_only | The deposited D28A polymer is assigned to P06169 in four chains. Compared with S288C P06169 the polymer has D28A, A206V, V208D, T336A and I538V. The whole sequence supports the isozyme family while retaining strain-level differences. |
| e477q-coordinates | DOI:10.2210/pdb2vk8/pdb https://doi.org/10.2210/pdb2vk8/pdb; Original wwPDB coordinates, _entity_poly, _struct_ref, _struct_ref_seq and _struct_ref_seq_dif; complete 563-residue comparison. | context_only | The deposited E477Q polymer is assigned to P06169 in four chains and contains A206V, V208D, E477Q and I538V relative to S288C P06169. Both deposited variant sequences are substantially closer to P06169 than to P16467/P26263. Neither determines the WT assay vial sequence. |
| pdc1-allelic-fermentation | hdl:11388/250639 https://hdl.handle.net/11388/250639; Original Sassari doctoral thesis, chapter 4, Methods pp. 86–90 and results pp. 105–110, Fig. 11 and Fig. 12 A-C pixels. | context_only | CEN.PK111-61A lacked PDC1, PDC5 and PDC6. Wine K1 or flor 2D alleles were inserted separately at PDC1. The flor allele has a PDC5-derived central region. Gas chromatography measured supernatant acetoin during fermentation on modified synthetic must. The two genotypes showed transient, overlapping acetoin profiles across three independent experiments. Aerobic growth in flor medium produced concentrations below quantification. This whole-cell evidence does not distinguish carboligation routes or exclude acetolactate-derived acetoin. |
| brewing-aldehyde | PMID:6383467 https://doi.org/10.1021/bi00311a002; Original printed pp. 3577–3579, GLC controls, Figs. 3/4, Table I; p. 3581 yeast supplier. Selected attributed reading of the indexed print pages. | supports | An ion-exchange-purified brewer’s yeast PDC preparation produced acetoin with acetaldehyde as the sole carbon substrate. The product appeared in the enzyme-containing assay and was compared to authentic acetoin. A separate series measured acetoin with pyruvate and added acetaldehyde. |
| commercial-chiral | DOI:10.1039/p19930000309 https://doi.org/10.1039/P19930000309; Original p. 309, Table 1, acetaldehyde-only and mixed-substrate rows; Methods and footnotes. Selected attributed reading. | supports | After 21 hours the commercial yeast preparation gave 44 ± 4% R enantiomeric excess from acetaldehyde alone and 46 ± 1% from pyruvate plus acetaldehyde. |
| commercial-thesis | University of Warwick, Stephen Bornemann, deposit 110304. https://wrap.warwick.ac.uk/id/eprint/110304/; Original institutional PDF, printed p. 95 Table 2.9 and p. 139 preparation and analytical methods. | supports | The thesis identifies the as-supplied 12 U/mg commercial enzyme, distinct from the additionally gel-filtered stock. The triplicate measurements directly corroborate the later article’s table. |
| brewery-alpha4-tracer | PMID:8257682; Stivers and Washabaugh, pp. 13473–13475, Figure 1A–C, methods for the carbon tracer; p. 13477, isotope result preceding Table II. | supports | Initial-rate data identify acetoin formation from acetaldehyde by a separated brewery α4 fraction. In the separate experiment with labeled acetaldehyde, unlabeled pyruvate and pyruvamide, HPLC-isolated acetoin contained radioactivity and the competitive isotope discrimination was 1.10 ± 0.02 across four measurements. |
| brewery-fraction-identity | PMID:3512552; Kuo et al., JBC 261, 3316–3319. Table I and Figures 1–3 on p. 3317; Results on p. 3318. | supports | The ion-exchange separation cited by the later authors gave distinct single- and double-band fractions with retained elution and gel patterns after rechromatography. The activity readout here was pyruvate decarboxylation. The study did not assign the underlying S288C gene products. |
| pdc5-thdp-extracts | PMID:2185016; Printed pp. 617–620, Table 1b, Fig. 5 and p. 620 Discussion, “Pyruvate decarboxylase structure”. The discussion reports the ThDP comparison as data not shown. | supports | The authors compared the Pdc1 and Pdc5 activities in reciprocal-deletion yeast extracts and reported no detectable difference in apparent affinity for thiamin diphosphate. They did not give numerical ThDP values or determine bound cofactor stoichiometry. |

## Limits And Additional Notes

- The 2001 original publisher-PDF bytes remained unavailable from the checked direct routes. The source artifact binds a selected and attributed reading of publicly indexed original pages. The independently authenticated PNAS original identifies the construct.
- The crystal sequences contain reported and observed changes relative to the current S288C issuer. Historical WT donor strain, full WT assay sequence, and in-vivo flux remain unmeasured.
- CEN.PK whole-cell fermentation includes metabolic alternatives and does not identify which two carbon donors formed the product. The K1 and flor-recombined 2D alleles retain their experimental scopes.
- The two historical brewer’s yeast preparations do not identify their PDC genes. The measured R enantiomeric excess is preparation-, substrate- and time-specific. Native S288C flux, compartmental activity and single-enantiomer formation remain unresolved.
- The Stivers and Washabaugh PDF could be read as indexed original text. The local artifact contains a curator-authored reading. Its carbon tracer experiment measured radioactivity in pooled HPLC-isolated acetoin with unlabeled pyruvate and the non-substrate effector pyruvamide present. The separate acetaldehyde-only kinetics and the historical molecular-weight fractions do not establish a reference-gene identity.
- The native correction and fresh full verification precede this assessment. No whole-corpus completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261215T214147Z-pyruvate-fermentation-to-acetoin-iii-evidence-levels
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of pyruvate fermentation to acetoin III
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
summary: The separated brewery enzyme supports acetoin formation with acetaldehyde
  alone and the isotope experiment traces acetaldehyde carbon with pyruvate present.
  Neither experiment identified an S288C isozyme. Recombinant Pdc1 turned over the
  mixed substrates, and individual Pdc1, Pdc5 and Pdc6 preparations decarboxylated
  pyruvate. The five remaining specific carboligation assignments come from the source
  models. The source-specific review also identified 3 cofactor assignments that rely
  on indirect evidence. The reciprocal-deletion experiment directly compared Pdc5
  and Pdc1 thiamine diphosphate responses in yeast extracts; the numerical affinities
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
  - path: data/pathways/pyruvate-fermentation-to-acetoin-iii.yaml
    sha256: 6bed3af429349adfa64a8528783fd1db727c6d17090de74fdb9fd6d7b1032349
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-post13-consolidated-followup.json
    sha256: 46237ca722a5717c7d03216557150a5f09deffc9181ddb2ff0e8ad014c138801
    role: context
  - path: reviews/structured/20261215T184330Z-acetoin-brewing-yeast-primary-assays/review.yaml
    sha256: ceb5c825a2229b48a6090dd6e344c1f06450d9295ef0f18b0dcaeab602b408c2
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
- target_id: gomodel:YeastPathways_PWY3O-440
  path: data/pathways/pyruvate-fermentation-to-acetoin-iii.yaml
  label: pyruvate fermentation to acetoin III
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/pyruvate-fermentation-to-acetoin-iii.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection;
    inspected claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-440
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
  - gomodel:YeastPathways_PWY3O-440
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: gate-3
  name: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  command: just kgx-export --output-dir /Users/marcin/agent-work/PathwayMech/cx-20261210-causal/.temp/causal-graphs-2026-12-10/microbial-evidence-post13-consolidated/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs; scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8418 passed, 3 skipped, 22 warnings in 5104.34s (1:25:04)
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/pyruvate-fermentation-to-acetoin-iii.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: supports
  snapshot_sha256: 6bed3af429349adfa64a8528783fd1db727c6d17090de74fdb9fd6d7b1032349
  summary: The current native record has 89 top-level edges, 0 detailed contexts,
    and 20 references. Complete prior reading and all source-bound changes plus final
    residuals cover the exact current record.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T184330Z-acetoin-brewing-yeast-primary-assays/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-15T21:41:47.405889Z'
  support: context_only
  snapshot_sha256: ceb5c825a2229b48a6090dd6e344c1f06450d9295ef0f18b0dcaeab602b408c2
  summary: The record page and KGX export identify 8 relationships as predictions,
    including 3 additional cofactor assignments. Retain the open isozyme-carboligation
    finding. The α4 preparation narrows the experimental attribution within the brewery
    material, and the mixed-substrate tracer result establishes incorporation of added
    acetaldehyde carbon. The five S288C-specific assignments still require gene-identified
    assays. The cofactor assignments retain their experimental or similarity-based
    scope. No finding disposition changed in the cofactor review.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-440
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
  summary: The isotope measurement identifies a carbon contribution from added acetaldehyde
    under the mixed-substrate conditions. The acetaldehyde-only initial-rate measurements
    independently establish activity of the α4 fraction and of the brewery mixture.
    The three source-model copies of each reaction retain the correct material roles
    and coefficients.
- evidence_id: wt-carboligation
  kind: primary_source
  reference: PMID:11412091 https://doi.org/10.1021/bi002856m
  locator: Original article pp. 7369–7372 and 7375–7376. Publicly indexed original
    PDF text read; local artifact is an attributed selection with printed-page and
    line locators, textual fragments and experimental observations.
  support: supports
  snapshot_sha256: 63f6bb9a1776eb33f944f7d66050c76dbbfa7a2068a249d28755e6014c939f31
  summary: The yeast WT reference and E477Q were C-terminal His6 proteins expressed
    in E. coli BL21 and purified on Talon. A coupled 2,3-butanediol dehydrogenase/NADH
    assay monitored acetoin. A parallel acetolactate assay additionally used acetolactate
    decarboxylase. WT formed acetoin with pyruvate and added acetaldehyde. At 100
    mM added acetaldehyde the WT acetoin rate increased by about 10%; the authors
    attribute the product to one pyruvate-derived intermediate and one acetaldehyde.
    The assay also generates free acetaldehyde from pyruvate. The wild-type preparation
    is distinct from E477Q, D28A and D28N.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: wt-gene-lineage
  kind: primary_source
  reference: PMID:17182735 https://doi.org/10.1073/pnas.0609973104
  locator: Original NIH PMC full article, Materials and Methods, Bacterial Strains
    and Plasmids, Overexpression and Purification of Proteins, reference 36 and independent
    Crossref bibliography.
  support: supports
  snapshot_sha256: 00923d610f76685f29842e20e9cb57ec96295e130ee2d48a56134c791daada85
  summary: The same laboratory names its His6 enzyme construct pET22b(+)-pdcI and
    attributes both construction and purification to Liu et al. 2001, DOI 10.1021/bi002855u.
    The original carboligation study cites that preparation as reference 12. The PNAS
    paper supplies construct lineage and does not present the acetoin assay.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: variant-provenance
  kind: primary_source
  reference: PMID:19246454 https://doi.org/10.1074/jbc.M806228200
  locator: Original NIH PMC full article, Enzyme Purification, data collection, deposited
    variants and acknowledgments.
  support: context_only
  snapshot_sha256: 06182d62588fcfae1d3c878b066c8b5772e5758b7152e157834af161e89f1586
  summary: The authors identify the Jordan laboratory as the source of the D28A and
    E477Q variants and link the structures to deposits 2VK1 and 2VK8. A crystal does
    not establish turnover of the WT reagent.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: d28a-coordinates
  kind: database
  reference: DOI:10.2210/pdb2vk1/pdb https://doi.org/10.2210/pdb2vk1/pdb
  locator: Original wwPDB coordinates, _entity_poly, _struct_ref, _struct_ref_seq
    and _struct_ref_seq_dif; complete 563-residue comparison.
  support: context_only
  snapshot_sha256: 04b95bc7c726cf5c075fc34a16e575f9e56770b22fb4d2114f044e8be7dcebe8
  summary: The deposited D28A polymer is assigned to P06169 in four chains. Compared
    with S288C P06169 the polymer has D28A, A206V, V208D, T336A and I538V. The whole
    sequence supports the isozyme family while retaining strain-level differences.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: e477q-coordinates
  kind: database
  reference: DOI:10.2210/pdb2vk8/pdb https://doi.org/10.2210/pdb2vk8/pdb
  locator: Original wwPDB coordinates, _entity_poly, _struct_ref, _struct_ref_seq
    and _struct_ref_seq_dif; complete 563-residue comparison.
  support: context_only
  snapshot_sha256: 36e3dbfc317e405d16e356e29af02011a54a0446b5f8429f313bf1e1b7672e8c
  summary: The deposited E477Q polymer is assigned to P06169 in four chains and contains
    A206V, V208D, E477Q and I538V relative to S288C P06169. Both deposited variant
    sequences are substantially closer to P06169 than to P16467/P26263. Neither determines
    the WT assay vial sequence.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: pdc1-allelic-fermentation
  kind: primary_source
  reference: hdl:11388/250639 https://hdl.handle.net/11388/250639
  locator: Original Sassari doctoral thesis, chapter 4, Methods pp. 86–90 and results
    pp. 105–110, Fig. 11 and Fig. 12 A-C pixels.
  support: context_only
  snapshot_sha256: e595277c5f39928f0f691b4556a08a47697da00a2b082dd2e62223c38936c4dd
  summary: CEN.PK111-61A lacked PDC1, PDC5 and PDC6. Wine K1 or flor 2D alleles were
    inserted separately at PDC1. The flor allele has a PDC5-derived central region.
    Gas chromatography measured supernatant acetoin during fermentation on modified
    synthetic must. The two genotypes showed transient, overlapping acetoin profiles
    across three independent experiments. Aerobic growth in flor medium produced concentrations
    below quantification. This whole-cell evidence does not distinguish carboligation
    routes or exclude acetolactate-derived acetoin.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: brewing-aldehyde
  kind: primary_source
  reference: PMID:6383467 https://doi.org/10.1021/bi00311a002
  locator: Original printed pp. 3577–3579, GLC controls, Figs. 3/4, Table I; p. 3581
    yeast supplier. Selected attributed reading of the indexed print pages.
  support: supports
  snapshot_sha256: c67254965ee032bedcc3d36b1dee553ce1355136557e3aeea899287c5a66a99e
  summary: An ion-exchange-purified brewer’s yeast PDC preparation produced acetoin
    with acetaldehyde as the sole carbon substrate. The product appeared in the enzyme-containing
    assay and was compared to authentic acetoin. A separate series measured acetoin
    with pyruvate and added acetaldehyde.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: commercial-chiral
  kind: primary_source
  reference: DOI:10.1039/p19930000309 https://doi.org/10.1039/P19930000309
  locator: Original p. 309, Table 1, acetaldehyde-only and mixed-substrate rows; Methods
    and footnotes. Selected attributed reading.
  support: supports
  snapshot_sha256: 4065e5e03b457879a583cf6ce38344552f178d3cd9096f8bcfcd13ad8f841be8
  summary: After 21 hours the commercial yeast preparation gave 44 ± 4% R enantiomeric
    excess from acetaldehyde alone and 46 ± 1% from pyruvate plus acetaldehyde.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: commercial-thesis
  kind: primary_source
  reference: University of Warwick, Stephen Bornemann, deposit 110304. https://wrap.warwick.ac.uk/id/eprint/110304/
  locator: Original institutional PDF, printed p. 95 Table 2.9 and p. 139 preparation
    and analytical methods.
  support: supports
  snapshot_sha256: a11dd662302ea4d5e829b9707883de409306e400107ad98081181f8d28d0b5dd
  summary: The thesis identifies the as-supplied 12 U/mg commercial enzyme, distinct
    from the additionally gel-filtered stock. The triplicate measurements directly
    corroborate the later article’s table.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: brewery-alpha4-tracer
  kind: primary_source
  reference: PMID:8257682
  locator: Stivers and Washabaugh, pp. 13473–13475, Figure 1A–C, methods for the carbon
    tracer; p. 13477, isotope result preceding Table II.
  support: supports
  snapshot_sha256: 93b748a37dff257c3aa4851ac1d9f5cd848aa16de09d7ca1d68b0599244e7dad
  summary: Initial-rate data identify acetoin formation from acetaldehyde by a separated
    brewery α4 fraction. In the separate experiment with labeled acetaldehyde, unlabeled
    pyruvate and pyruvamide, HPLC-isolated acetoin contained radioactivity and the
    competitive isotope discrimination was 1.10 ± 0.02 across four measurements.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: brewery-fraction-identity
  kind: primary_source
  reference: PMID:3512552
  locator: Kuo et al., JBC 261, 3316–3319. Table I and Figures 1–3 on p. 3317; Results
    on p. 3318.
  support: supports
  snapshot_sha256: aa622d698b27d39785977984479107763cb0877dbaf68053f255ba818b66bc5c
  summary: The ion-exchange separation cited by the later authors gave distinct single-
    and double-band fractions with retained elution and gel patterns after rechromatography.
    The activity readout here was pyruvate decarboxylation. The study did not assign
    the underlying S288C gene products.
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
  summary: The separated brewery enzyme supports acetoin formation with acetaldehyde
    alone and the isotope experiment traces acetaldehyde carbon with pyruvate present.
    Neither experiment identified an S288C isozyme. Recombinant Pdc1 turned over the
    mixed substrates, and individual Pdc1, Pdc5 and Pdc6 preparations decarboxylated
    pyruvate. The five remaining specific carboligation assignments come from the
    source models. The source-specific review also identified 3 cofactor assignments
    that rely on indirect evidence. The reciprocal-deletion experiment directly compared
    Pdc5 and Pdc1 thiamine diphosphate responses in yeast extracts; the numerical
    affinities and subunit occupancy were unreported.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
  evidence_ids:
  - native
  - wt-carboligation
  - wt-gene-lineage
  - variant-provenance
  - d28a-coordinates
  - e477q-coordinates
  - pdc1-allelic-fermentation
  - brewing-aldehyde
  - commercial-chiral
  - commercial-thesis
  - brewery-alpha4-tracer
  - brewery-fraction-identity
  - pdc5-thdp-extracts
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The isotope measurement identifies a carbon contribution from added acetaldehyde
    under the mixed-substrate conditions. The acetaldehyde-only initial-rate measurements
    independently establish activity of the α4 fraction and of the brewery mixture.
    The three source-model copies of each reaction retain the correct material roles
    and coefficients. The NLM-issued abstract and the original printed Methods, Figure
    1 caption and Results distinguish the isotope conditions, product measurement
    and enzyme preparation. Kuo and colleagues documented distinct chromatography
    and gel patterns in the earlier purification study. Those experiments establish
    biochemical fractions without assigning them to the yeast reference genes. The
    source-specific review also identified 3 cofactor assignments that rely on indirect
    evidence. The reciprocal-deletion experiment directly compared Pdc5 and Pdc1 thiamine
    diphosphate responses in yeast extracts; the numerical affinities and subunit
    occupancy were unreported.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
  evidence_ids:
  - native
  - wt-carboligation
  - wt-gene-lineage
  - variant-provenance
  - d28a-coordinates
  - e477q-coordinates
  - pdc1-allelic-fermentation
  - brewing-aldehyde
  - commercial-chiral
  - commercial-thesis
  - brewery-alpha4-tracer
  - brewery-fraction-identity
  - pdc5-thdp-extracts
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: The record page and KGX export identify 8 relationships as predictions,
    including 3 additional cofactor assignments. Retain the open isozyme-carboligation
    finding. The α4 preparation narrows the experimental attribution within the brewery
    material, and the mixed-substrate tracer result establishes incorporation of added
    acetaldehyde carbon. The five S288C-specific assignments still require gene-identified
    assays. The cofactor assignments retain their experimental or similarity-based
    scope. No finding disposition changed in the cofactor review.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
  evidence_ids:
  - native
  - wt-carboligation
  - wt-gene-lineage
  - variant-provenance
  - d28a-coordinates
  - e477q-coordinates
  - pdc1-allelic-fermentation
  - brewing-aldehyde
  - commercial-chiral
  - commercial-thesis
  - brewery-alpha4-tracer
  - brewery-fraction-identity
  - pdc5-thdp-extracts
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The exact target edges, evidence, references, qualifiers and coefficients
    agree across the native record and checked generated outputs.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
  evidence_ids:
  - projection
findings:
- finding_id: isozyme-carboligation
  issue_key: acetoin-20261212-isozyme-carboligation
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Resolve the five remaining isozyme-specific acetoin side reactions
  description: The separated brewery α4 fraction catalyzed acetaldehyde condensation
    and incorporated labeled acetaldehyde carbon in the pyruvate-containing assay.
    The prior commercial preparations and individual recombinant Pdc1 mixed-substrate
    result retain their respective scopes. The α4 fraction has no verified S288C gene
    assignment. Direct gene-specific evidence remains outstanding for the five listed
    combinations.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
  field_paths:
  - mechanistic_edges[id=edge-014]
  - mechanistic_edges[id=edge-034]
  - mechanistic_edges[id=edge-045]
  - mechanistic_edges[id=edge-056]
  - mechanistic_edges[id=edge-062]
  - mechanistic_edges[id=edge-069]
  evidence_ids:
  - native
  - brewing-aldehyde
  - commercial-chiral
  - commercial-thesis
  - wt-carboligation
  - wt-gene-lineage
  - predecessor
  - brewery-alpha4-tracer
  - brewery-fraction-identity
  normalization_reason: The product, controls and substrate regimes strengthen the
    chemical assignments. Yeast supplier, purification, apparent subunit mass and
    stereochemical measurements do not identify the S288C gene product.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/pyruvate-fermentation-to-acetoin-iii.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261213T202638Z-pyruvate-acetoin-yeast-causal-graph
    finding_id: isozyme-carboligation
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-acetoin-pdc1-mixed-carboligation
    finding_id: isozyme-carboligation
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-acetoin-brewing-yeast-primary-assays
    finding_id: isozyme-carboligation
actions:
- action_id: resolve-carboligation
  description: Seek gene-identified forward assays for the two-acetaldehyde reaction
    of Pdc1 and the two acetoin-forming reactions for each of Pdc5 and Pdc6. Keep
    brewery α4 isotope measurements and the confirmed recombinant Pdc1 mixed-substrate
    result attached to their own preparations.
  finding_ids:
  - isozyme-carboligation
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/pyruvate-fermentation-to-acetoin-iii.yaml
    role: maintained pathway record
  acceptance_checks:
  - Separate PDC isozyme decarboxylation from acetoin carboligation evidence.
  - Persist justified changes through native history and save a successor scientific
    review.
limitations:
- The 2001 original publisher-PDF bytes remained unavailable from the checked direct
  routes. The source artifact binds a selected and attributed reading of publicly
  indexed original pages. The independently authenticated PNAS original identifies
  the construct.
- The crystal sequences contain reported and observed changes relative to the current
  S288C issuer. Historical WT donor strain, full WT assay sequence, and in-vivo flux
  remain unmeasured.
- CEN.PK whole-cell fermentation includes metabolic alternatives and does not identify
  which two carbon donors formed the product. The K1 and flor-recombined 2D alleles
  retain their experimental scopes.
- The two historical brewer’s yeast preparations do not identify their PDC genes.
  The measured R enantiomeric excess is preparation-, substrate- and time-specific.
  Native S288C flux, compartmental activity and single-enantiomer formation remain
  unresolved.
- The Stivers and Washabaugh PDF could be read as indexed original text. The local
  artifact contains a curator-authored reading. Its carbon tracer experiment measured
  radioactivity in pooled HPLC-isolated acetoin with unlabeled pyruvate and the non-substrate
  effector pyruvamide present. The separate acetaldehyde-only kinetics and the historical
  molecular-weight fractions do not establish a reference-gene identity.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T184330Z-acetoin-brewing-yeast-primary-assays
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The native correction and fresh full verification precede this assessment. No whole-corpus
  completion or independent approval is claimed.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
