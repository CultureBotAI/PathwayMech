# Scientific successor review of pyruvate fermentation to acetoin III

- Review: 20261219T005553Z-yeast-pdc-isozyme-expression-and-cofactors
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-19T00:55:49.772744Z
- Finished UTC: 2026-12-19T00:55:53.546063Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Pdc2 supports PDC1 and PDC5 expression. Pdc1 contributes to repression of PDC5 even when decarboxylation is impaired. Two recombinant Pdc1 models support the cofactor assignments. The evidence for five isozyme-specific acetoin reactions remains incomplete.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 3a744721606d16b79545505906bbc02028cd5c2a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-440 | data/pathways/pyruvate-fermentation-to-acetoin-iii.yaml | maintained | pyruvate fermentation to acetoin III |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-440 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-440 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-and-s16-release-1218/kgx | passed | True | gomodel:YeastPathways_PWY3O-440 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-440 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-440 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-440 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-440 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-440 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-440 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-440 | 8448 passed, 3 skipped, 22 warnings in 7441.92s (2:04:01) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-440 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY3O-440.

Pdc2 supports PDC1 and PDC5 expression. Pdc1 contributes to repression of PDC5 even when decarboxylation is impaired. Two recombinant Pdc1 models support the cofactor assignments. The evidence for five isozyme-specific acetoin reactions remains incomplete.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-440.

Three distinct gene nodes connect the S288C proteins to the regulatory comparisons. The allele and deletion experiments separate Pdc1 protein effects from decarboxylation. Purified tagged proteins and untagged single-enzyme extracts support decarboxylation for all three isozymes. The Pdc6 comparisons distinguish catalytic capacity from the activity of the native locus. The transcriptional results distinguish chromatin association, fragment binding and promoter output. The thiamine study distinguishes protein production from total activity. Both cofactor edges separate the recombinant variant models from the brewer’s yeast preparation cited in the reviewed sequence entry.

### Explicit predecessor finding reassessment

completeness: concern. Targets: gomodel:YeastPathways_PWY3O-440.

Keep the carboligation finding open. The reporter, deletion and structural studies do not test forward acetoin formation by a defined isozyme with the specified substrate set.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-440.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### isozyme-carboligation: Resolve the five remaining isozyme-specific acetoin side reactions

major / open / confirmed; issue key: acetoin-20261212-isozyme-carboligation.

The separated brewery α4 fraction catalyzed acetaldehyde condensation and incorporated labeled acetaldehyde carbon in the pyruvate-containing assay. The prior commercial preparations and individual recombinant Pdc1 mixed-substrate result retain their respective scopes. The α4 fraction has no verified S288C gene assignment. Direct gene-specific evidence remains outstanding for the five listed combinations. The new expression, decarboxylation and cofactor evidence does not measure acetoin production for any of those five combinations.

## Recommended Actions And Acceptance Checks

### resolve-carboligation

Seek gene-identified forward assays for the two-acetaldehyde reaction of Pdc1 and the two acetoin-forming reactions for each of Pdc5 and Pdc6. Keep brewery α4 isotope measurements and the confirmed recombinant Pdc1 mixed-substrate result attached to their own preparations.

- Separate PDC isozyme decarboxylation from acetoin carboligation evidence.
- Persist justified changes through native history and save a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/pyruvate-fermentation-to-acetoin-iii.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 99 top-level edges and 35 references. Three distinct gene nodes connect the S288C proteins to the regulatory comparisons. The allele and deletion experiments separate Pdc1 protein effects from decarboxylation. Purified tagged proteins and untagged single-enzyme extracts support decarboxylation for all three isozymes. The Pdc6 comparisons distinguish catalytic capacity from the activity of the native locus. |
| predecessor | reviews/structured/20261215T214147Z-pyruvate-fermentation-to-acetoin-iii-evidence-levels/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Keep the carboligation finding open. The reporter, deletion and structural studies do not test forward acetoin formation by a defined isozyme with the specified substrate set. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-440; .temp/causal-graphs-2026-12-10/yeast-and-s16-release-1218/final-projection-reading.json and .temp/causal-graphs-2026-12-10/yeast-and-s16-release-1218/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. Other records and mappings are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/yeast-and-s16-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | Three distinct gene nodes connect the S288C proteins to the regulatory comparisons. The allele and deletion experiments separate Pdc1 protein effects from decarboxylation. Purified tagged proteins and untagged single-enzyme extracts support decarboxylation for all three isozymes. The Pdc6 comparisons distinguish catalytic capacity from the activity of the native locus. |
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
| pdc1-gene | Entrez:850733; S288C Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD and organism fields. | supports | PDC1 at YLR044C maps to SGD S000004034. The reviewed P06169 sequence entry links the same gene and SGD identifiers. These reference links do not identify the source of a brewery fraction. |
| pdc6-gene | Entrez:852978; S288C Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD and organism fields. | supports | PDC6 at YGR087C maps to SGD S000003319. The reviewed P26263 sequence entry links the same gene and SGD identifiers. These reference links do not identify the source of a brewery fraction. |
| pdc5-gene | Entrez:850825; S288C Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD and organism fields. | supports | PDC5 at YLR134W maps to SGD S000004124. The reviewed P16467 sequence entry links the same gene and SGD identifiers. These reference links do not identify the source of a brewery fraction. |
| pdc2-sequence | UniProtKB:P32896; Version 193, results[0], genes[0], organism, sequence and GeneID and SGD links. | supports | Pdc2 is the 925-residue transcriptional regulator at YDR081C, GeneID 851654 and SGD S000002488. The three catalytic isozymes have separate identities. |
| cofactor-source | UniProtKB:P06169; Version 247, comments[10] and [11], cofactor and stoichiometry evidence. | supports | Both Pdc1 cofactor annotations point to the preparation described in PMID:10651824. The strain behind that citation requires separate verification. |
| brewery-template | PMID:10651824; pp. 862–863, preparation, model refinement and structure quality. | supports | The authors lacked the gene sequence of the brewer’s yeast preparation. They fitted a PDC1 template to the density. The two modeled chains have two magnesium ions and two thiamine diphosphates in total. |
| brewery-sample | DOI:10.2210/pdb1qpb/pdb; Revision 1.3, _entity_src_nat, _struct_ref, _struct_ref_seq_dif and _pdbx_nonpoly_scheme. | supports | The sample is S. pastorianus Weihenstephan 34/70. Both chains map to P06169 but differ at positions 206, 208, 336 and 538. The alignment cannot establish an S288C isozyme assignment. |
| cofactor-2vk1 | DOI:10.2210/pdb2vk1/pdb; Revision 2.2, _entity_src_gen, _entity_poly, _struct_ref_seq, _atom_site and _struct_conn for A–D. | supports | D28A also differs from P06169 at A206V, V208D, T336A and I538V. Each chain models residues 2–563 with one Mg²⁺ and one TPP. The distances from Mg²⁺ to O1A and O3B span 2.057–2.240 Å. These are coordinate observations in recombinant variants. |
| cofactor-2vk8 | DOI:10.2210/pdb2vk8/pdb; Revision 1.4, _entity_src_gen, _entity_poly, _struct_ref_seq, _atom_site and _struct_conn for A–D. | supports | E477Q also differs from P06169 at A206V, V208D and I538V. Each chain models residues 2–563 with one Mg²⁺ and one TPP. The distances from Mg²⁺ to O1A and O3B span 2.045–2.111 Å. These are coordinate observations in recombinant variants. |
| pdc-segregants | PMID:2185016; pp. 616–620, Table 1b–d and Figs. 2, 4, 5 and 6. | supports | The full-length PDC RNA signals in reciprocal deletion strains are stronger on glucose. A separate S1 assay identifies PDC5 RNA in the PDC1 deletion. Table 1b prints 0.5 for the double deletion despite the textual non-detection. The pdc2-122 comparison measures total activity. |
| pdc6-deletions | PMID:1744053; pp. 7963–7967, Tables 1–2, Figs. 3–4 and probe discussion. | supports | The YSH strains retaining only PDC6 among the three PDC genes fell below the same activity limits as the triple deletion. Loss of PDC6 alone reduced total activity on ethanol. The authors flag possible RNA cross-hybridization. These results constrain the interpretation of forced expression in IMZ031. |
| pdc1-feedback | PMID:10231381; pp. 192–198, Figs. 1, 2, 4, 6 and 7 and Tables 1–5. | supports | The pdc1-8 and pdc1-14 strains produced protein and retained repression despite low activity. The full deletion in Table 3 differs from the partial deletion in Fig. 2. The wild-type recombinant preparation was assayed for pyruvate decarboxylation using coupled detection. |
| pdc5-thiamine | PMID:10338141; pp. 246–249, Figs. 1–4 and Tables 1 and 2, reporter normalization and mass identification of spot 1. | supports | Removing thiamine increased wild-type PDC5-lacZ from 1 to 34% of the supplemented PDC1-lacZ reference. Wild type without thiamine and the pdc1 deletion under both conditions showed a Pdc5 signal. Total specific activity did not increase with thiamine omission. |
| pdc-rna-array | PMID:16194233; pp. 468–471 and 476–477, Tables 1–2, expression results, strains and medium. | supports | The PDC5 signal saturated, giving a lower bound of 50.7-fold. The PDC6 ratio was 4.88. The text and methods differ on low thiamine. The displayed PDC1 intensities do not reproduce its stated ratio. |
| pdc5-promoter | PMID:22404710; pp. 141–146, Table 1 and Figs. 1–3, position B, full promoter and probe 5-1. | supports | ChIP detected C-terminally V5-tagged Pdc2 at the PDC5 promoter with similar recovery at both thiamine levels. The N-terminally His-tagged 1–581 fragment bound a shorter promoter segment in vitro. The integrated reporters showed thiamine responsiveness. |
| pdc-yfp-assay | PMID:37285346; pp. 3–4 and 6–7, methods, Fig. 2A, results and the S1 Fig legend. | supports | The paired yeast reporters show that Pdc2 supports both PDC1 and PDC5. The PDC5 response to thiamine deprivation persisted after THI2 or THI3 deletion. The PDC2 disruption was supported by ADH1-driven PDC1. |
| pdc-yfp-inventory | DOI:10.1371/journal.pone.0286744.s001; S1 Table, Sheet1 A5:B10, A60:B60 and A65:B66. | supports | DB397 and DB398 are the PDC1 and PDC5 promoter reporters. The inventory distinguishes DC235 and DC311 and identifies the bypass as DB411. It does not specify which strain supplied each bar. |
| pdc-yfp-feedback | DOI:10.1371/journal.pone.0286744.s003; S1 Fig, original EPS, embedded preview of the wild-type and pdc1 deletion groups. | supports | The PDC5 reporter signal increased after loss of PDC1 both with and without added thiamine. This comparison provides a second type of reporter for the feedback response. |
| pdc-tagged-kinetics | PMID:23423327; pp. 9440–9446, donor and expression host, purification, enzyme assays, Figs. 1–4 and Table 2. | supports | Separately purified C-terminally His-tagged Pdc1, Pdc5 and Pdc6 from BY4741 genes expressed in pdc-null yeast gave fitted maximum rates of 35.3, 50.1 and 15.8 µmol per minute per mg. The separate carboligation experiment used benzaldehyde and measured a different product. The printed Hill equation leaves the meaning of the affinity parameter uncertain. |

## Limits And Additional Notes

- The 2001 original publisher-PDF bytes remained unavailable from the checked direct routes. The source artifact binds a selected and attributed reading of publicly indexed original pages. The independently authenticated PNAS original identifies the construct.
- The crystal sequences contain reported and observed changes relative to the current S288C issuer. Historical WT donor strain, full WT assay sequence, and in-vivo flux remain unmeasured.
- CEN.PK whole-cell fermentation includes metabolic alternatives and does not identify which two carbon donors formed the product. The K1 and flor-recombined 2D alleles retain their experimental scopes.
- The two historical brewer’s yeast preparations do not identify their PDC genes. The measured R enantiomeric excess is preparation-, substrate- and time-specific. Native S288C flux, compartmental activity and single-enantiomer formation remain unresolved.
- The Stivers and Washabaugh PDF could be read as indexed original text. The local artifact contains a curator-authored reading. Its carbon tracer experiment measured radioactivity in pooled HPLC-isolated acetoin with unlabeled pyruvate and the non-substrate effector pyruvamide present. The separate acetaldehyde-only kinetics and the historical molecular-weight fractions do not establish a reference-gene identity.
- The RNA, promoter, pulse-label and total activity comparisons concern different strains and readouts. The PDC6 probe may cross-hybridize. The two Pdc1 variants show cofactor geometry without establishing native occupancy. The WS34/70 preparation is from another species.
- The Pdc preparations establish pyruvate decarboxylation. The individual unresolved acetoin reactions remain predictions.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T005553Z-yeast-pdc-isozyme-expression-and-cofactors
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of pyruvate fermentation to acetoin III
started_at: '2026-12-19T00:55:49.772744Z'
finished_at: '2026-12-19T00:55:53.546063Z'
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
summary: Pdc2 supports PDC1 and PDC5 expression. Pdc1 contributes to repression of
  PDC5 even when decarboxylation is impaired. Two recombinant Pdc1 models support
  the cofactor assignments. The evidence for five isozyme-specific acetoin reactions
  remains incomplete.
source:
  git_revision: 3a744721606d16b79545505906bbc02028cd5c2a
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 037cc8027aab360a457d81f08e9d62d1f87c1d72b3bc7081e4332b640e74377f
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: e30c73a3b7063981134e72a11b67ad852161afb0ab330ccbd9dfedd37416656b
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 44e9dbeb386ac7417e5e1bf998814f7beae8b4a759d1bf0d0e2ba8cd9adf08bd
    role: context
  - path: data/pathways/pyruvate-fermentation-to-acetoin-iii.yaml
    sha256: 899417d25f90416e7cf8683d2be310a07396e0d160bb4d7173f33c135effb23a
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/yeast-and-s16-application.json
    sha256: c744459cdd41f039d3f8d89d80066e6fda3091cd62f400bf33eae33f1bb0e82a
    role: context
  - path: reviews/structured/20261215T214147Z-pyruvate-fermentation-to-acetoin-iii-evidence-levels/review.yaml
    sha256: 6cb7c66c94447dde37be4225429f10bccd56122de9ee48740765908dcbe8e849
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
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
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
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-and-s16-release-1218/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-and-s16-release-1218/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 7441.92s (2:04:01)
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
  accessed_at: '2026-12-19T00:55:53.546063Z'
  support: supports
  snapshot_sha256: 899417d25f90416e7cf8683d2be310a07396e0d160bb4d7173f33c135effb23a
  summary: The record has 99 top-level edges and 35 references. Three distinct gene
    nodes connect the S288C proteins to the regulatory comparisons. The allele and
    deletion experiments separate Pdc1 protein effects from decarboxylation. Purified
    tagged proteins and untagged single-enzyme extracts support decarboxylation for
    all three isozymes. The Pdc6 comparisons distinguish catalytic capacity from the
    activity of the native locus.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T214147Z-pyruvate-fermentation-to-acetoin-iii-evidence-levels/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-19T00:55:53.546063Z'
  support: context_only
  snapshot_sha256: 6cb7c66c94447dde37be4225429f10bccd56122de9ee48740765908dcbe8e849
  summary: Keep the carboligation finding open. The reporter, deletion and structural
    studies do not test forward acetoin formation by a defined isozyme with the specified
    substrate set.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-440
  locator: .temp/causal-graphs-2026-12-10/yeast-and-s16-release-1218/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/yeast-and-s16-release-1218/final-output-checks.json
  accessed_at: '2026-12-19T00:55:53.546063Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. Other records and mappings are unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/yeast-and-s16-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings, implementation scope and source-access limits.
  accessed_at: '2026-12-19T00:55:53.546063Z'
  support: supports
  snapshot_sha256: c744459cdd41f039d3f8d89d80066e6fda3091cd62f400bf33eae33f1bb0e82a
  summary: Three distinct gene nodes connect the S288C proteins to the regulatory
    comparisons. The allele and deletion experiments separate Pdc1 protein effects
    from decarboxylation. Purified tagged proteins and untagged single-enzyme extracts
    support decarboxylation for all three isozymes. The Pdc6 comparisons distinguish
    catalytic capacity from the activity of the native locus.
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
- evidence_id: pdc1-gene
  kind: database
  reference: Entrez:850733
  locator: S288C Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD and organism
    fields.
  snapshot_sha256: 12d42fcc4a9ccad87fd85abe73457704849a8513d58238ec519b1432b26c1416
  support: supports
  summary: PDC1 at YLR044C maps to SGD S000004034. The reviewed P06169 sequence entry
    links the same gene and SGD identifiers. These reference links do not identify
    the source of a brewery fraction.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pdc6-gene
  kind: database
  reference: Entrez:852978
  locator: S288C Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD and organism
    fields.
  snapshot_sha256: 70bab24af1c56007bf699e4cab8beea65e5c913c0dd31d1e4ecafa3cf2fd90c3
  support: supports
  summary: PDC6 at YGR087C maps to SGD S000003319. The reviewed P26263 sequence entry
    links the same gene and SGD identifiers. These reference links do not identify
    the source of a brewery fraction.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pdc5-gene
  kind: database
  reference: Entrez:850825
  locator: S288C Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD and organism
    fields.
  snapshot_sha256: 26ba0e9f04828c4d650df2c399f4ea9d9fc41685b1ff3a1339fb39db6f4cfcfb
  support: supports
  summary: PDC5 at YLR134W maps to SGD S000004124. The reviewed P16467 sequence entry
    links the same gene and SGD identifiers. These reference links do not identify
    the source of a brewery fraction.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pdc2-sequence
  kind: database
  reference: UniProtKB:P32896
  locator: Version 193, results[0], genes[0], organism, sequence and GeneID and SGD
    links.
  snapshot_sha256: 0cd4dcd4a72049fc020f64697999470f53577afa69d7037ea3fed9950f4e866e
  support: supports
  summary: Pdc2 is the 925-residue transcriptional regulator at YDR081C, GeneID 851654
    and SGD S000002488. The three catalytic isozymes have separate identities.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: cofactor-source
  kind: database
  reference: UniProtKB:P06169
  locator: Version 247, comments[10] and [11], cofactor and stoichiometry evidence.
  snapshot_sha256: 6a765792cf66f2a77144dc6b626f1288713e34130b08cc9f37ae44abfe03711e
  support: supports
  summary: Both Pdc1 cofactor annotations point to the preparation described in PMID:10651824.
    The strain behind that citation requires separate verification.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: brewery-template
  kind: primary_source
  reference: PMID:10651824
  locator: pp. 862–863, preparation, model refinement and structure quality.
  snapshot_sha256: 314207e7f508e3a27a00abb5922b9af2489adb786f5063b4cbcc94d0df8bba7f
  support: supports
  summary: The authors lacked the gene sequence of the brewer’s yeast preparation.
    They fitted a PDC1 template to the density. The two modeled chains have two magnesium
    ions and two thiamine diphosphates in total.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: brewery-sample
  kind: database
  reference: DOI:10.2210/pdb1qpb/pdb
  locator: Revision 1.3, _entity_src_nat, _struct_ref, _struct_ref_seq_dif and _pdbx_nonpoly_scheme.
  snapshot_sha256: a6039180bd0a7a3c60ad4b906b59bfa52454d58afc5d818792147368c0d8b101
  support: supports
  summary: The sample is S. pastorianus Weihenstephan 34/70. Both chains map to P06169
    but differ at positions 206, 208, 336 and 538. The alignment cannot establish
    an S288C isozyme assignment.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: cofactor-2vk1
  kind: database
  reference: DOI:10.2210/pdb2vk1/pdb
  locator: Revision 2.2, _entity_src_gen, _entity_poly, _struct_ref_seq, _atom_site
    and _struct_conn for A–D.
  snapshot_sha256: 04b95bc7c726cf5c075fc34a16e575f9e56770b22fb4d2114f044e8be7dcebe8
  support: supports
  summary: D28A also differs from P06169 at A206V, V208D, T336A and I538V. Each chain
    models residues 2–563 with one Mg²⁺ and one TPP. The distances from Mg²⁺ to O1A
    and O3B span 2.057–2.240 Å. These are coordinate observations in recombinant variants.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: cofactor-2vk8
  kind: database
  reference: DOI:10.2210/pdb2vk8/pdb
  locator: Revision 1.4, _entity_src_gen, _entity_poly, _struct_ref_seq, _atom_site
    and _struct_conn for A–D.
  snapshot_sha256: 36e3dbfc317e405d16e356e29af02011a54a0446b5f8429f313bf1e1b7672e8c
  support: supports
  summary: E477Q also differs from P06169 at A206V, V208D and I538V. Each chain models
    residues 2–563 with one Mg²⁺ and one TPP. The distances from Mg²⁺ to O1A and O3B
    span 2.045–2.111 Å. These are coordinate observations in recombinant variants.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pdc-segregants
  kind: primary_source
  reference: PMID:2185016
  locator: pp. 616–620, Table 1b–d and Figs. 2, 4, 5 and 6.
  snapshot_sha256: e437935c3360bcad4aa7dd012d4726fcfce3c61dc43f0c60e17531d966345428
  support: supports
  summary: The full-length PDC RNA signals in reciprocal deletion strains are stronger
    on glucose. A separate S1 assay identifies PDC5 RNA in the PDC1 deletion. Table
    1b prints 0.5 for the double deletion despite the textual non-detection. The pdc2-122
    comparison measures total activity.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pdc6-deletions
  kind: primary_source
  reference: PMID:1744053
  locator: pp. 7963–7967, Tables 1–2, Figs. 3–4 and probe discussion.
  snapshot_sha256: e884034460a73d610e3ba50c6a0d6bf08052bba02da5676d5e4ef1a3f91f3922
  support: supports
  summary: The YSH strains retaining only PDC6 among the three PDC genes fell below
    the same activity limits as the triple deletion. Loss of PDC6 alone reduced total
    activity on ethanol. The authors flag possible RNA cross-hybridization. These
    results constrain the interpretation of forced expression in IMZ031.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pdc1-feedback
  kind: primary_source
  reference: PMID:10231381
  locator: pp. 192–198, Figs. 1, 2, 4, 6 and 7 and Tables 1–5.
  snapshot_sha256: d5e158f18cd70950b365dc4665071ef2ab66b20bad194eb12f100e6add98d785
  support: supports
  summary: The pdc1-8 and pdc1-14 strains produced protein and retained repression
    despite low activity. The full deletion in Table 3 differs from the partial deletion
    in Fig. 2. The wild-type recombinant preparation was assayed for pyruvate decarboxylation
    using coupled detection.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pdc5-thiamine
  kind: primary_source
  reference: PMID:10338141
  locator: pp. 246–249, Figs. 1–4 and Tables 1 and 2, reporter normalization and mass
    identification of spot 1.
  snapshot_sha256: e89677b6b0d3f47d9cfaf9c0d6842bf9525dda653caacda71c1a737dc214f08e
  support: supports
  summary: Removing thiamine increased wild-type PDC5-lacZ from 1 to 34% of the supplemented
    PDC1-lacZ reference. Wild type without thiamine and the pdc1 deletion under both
    conditions showed a Pdc5 signal. Total specific activity did not increase with
    thiamine omission.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pdc-rna-array
  kind: primary_source
  reference: PMID:16194233
  locator: pp. 468–471 and 476–477, Tables 1–2, expression results, strains and medium.
  snapshot_sha256: 8fae51f9f0e970bef9cf72d505bcdcd74f0336848085f1f466aadb4c9eca2035
  support: supports
  summary: The PDC5 signal saturated, giving a lower bound of 50.7-fold. The PDC6
    ratio was 4.88. The text and methods differ on low thiamine. The displayed PDC1
    intensities do not reproduce its stated ratio.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pdc5-promoter
  kind: primary_source
  reference: PMID:22404710
  locator: pp. 141–146, Table 1 and Figs. 1–3, position B, full promoter and probe
    5-1.
  snapshot_sha256: 84c0fe453f4ad0b4033337afbb4f67744fe840c68b982d2856a21f6a67969903
  support: supports
  summary: ChIP detected C-terminally V5-tagged Pdc2 at the PDC5 promoter with similar
    recovery at both thiamine levels. The N-terminally His-tagged 1–581 fragment bound
    a shorter promoter segment in vitro. The integrated reporters showed thiamine
    responsiveness.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pdc-yfp-assay
  kind: primary_source
  reference: PMID:37285346
  locator: pp. 3–4 and 6–7, methods, Fig. 2A, results and the S1 Fig legend.
  snapshot_sha256: ff88e178d1b18fb26ff2db31423e4bcd63d21298967934bae2fe9d8e04aa0a06
  support: supports
  summary: The paired yeast reporters show that Pdc2 supports both PDC1 and PDC5.
    The PDC5 response to thiamine deprivation persisted after THI2 or THI3 deletion.
    The PDC2 disruption was supported by ADH1-driven PDC1.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pdc-yfp-inventory
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0286744.s001
  locator: S1 Table, Sheet1 A5:B10, A60:B60 and A65:B66.
  snapshot_sha256: 1c9ff5b155c1951b0c1dfaf304b68d1d546dff3b8b5d70fe1d06d8bd4e3b9a59
  support: supports
  summary: DB397 and DB398 are the PDC1 and PDC5 promoter reporters. The inventory
    distinguishes DC235 and DC311 and identifies the bypass as DB411. It does not
    specify which strain supplied each bar.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pdc-yfp-feedback
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0286744.s003
  locator: S1 Fig, original EPS, embedded preview of the wild-type and pdc1 deletion
    groups.
  snapshot_sha256: 87bc153a078be415208d5d9c322db82f4f80d31e1c8439173c358b9a528325f2
  support: supports
  summary: The PDC5 reporter signal increased after loss of PDC1 both with and without
    added thiamine. This comparison provides a second type of reporter for the feedback
    response.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pdc-tagged-kinetics
  kind: primary_source
  reference: PMID:23423327
  locator: pp. 9440–9446, donor and expression host, purification, enzyme assays,
    Figs. 1–4 and Table 2.
  snapshot_sha256: 2a92135b12348d6d19d5202bf2275c1e66b7c3e71ab53662fda76f0c053c9b47
  support: supports
  summary: Separately purified C-terminally His-tagged Pdc1, Pdc5 and Pdc6 from BY4741
    genes expressed in pdc-null yeast gave fitted maximum rates of 35.3, 50.1 and
    15.8 µmol per minute per mg. The separate carboligation experiment used benzaldehyde
    and measured a different product. The printed Hill equation leaves the meaning
    of the affinity parameter uncertain.
  accessed_at: '2026-12-19T00:55:53.546063Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Pdc2 supports PDC1 and PDC5 expression. Pdc1 contributes to repression
    of PDC5 even when decarboxylation is impaired. Two recombinant Pdc1 models support
    the cofactor assignments. The evidence for five isozyme-specific acetoin reactions
    remains incomplete.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
  evidence_ids:
  - native
  - pdc1-gene
  - pdc6-gene
  - pdc5-gene
  - pdc2-sequence
  - cofactor-source
  - brewery-template
  - brewery-sample
  - cofactor-2vk1
  - cofactor-2vk8
  - pdc-segregants
  - pdc6-deletions
  - pdc1-feedback
  - pdc5-thiamine
  - pdc-rna-array
  - pdc5-promoter
  - pdc-yfp-assay
  - pdc-yfp-inventory
  - pdc-yfp-feedback
  - pdc-tagged-kinetics
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Three distinct gene nodes connect the S288C proteins to the regulatory
    comparisons. The allele and deletion experiments separate Pdc1 protein effects
    from decarboxylation. Purified tagged proteins and untagged single-enzyme extracts
    support decarboxylation for all three isozymes. The Pdc6 comparisons distinguish
    catalytic capacity from the activity of the native locus. The transcriptional
    results distinguish chromatin association, fragment binding and promoter output.
    The thiamine study distinguishes protein production from total activity. Both
    cofactor edges separate the recombinant variant models from the brewer’s yeast
    preparation cited in the reviewed sequence entry.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
  evidence_ids:
  - native
  - pdc1-gene
  - pdc6-gene
  - pdc5-gene
  - pdc2-sequence
  - cofactor-source
  - brewery-template
  - brewery-sample
  - cofactor-2vk1
  - cofactor-2vk8
  - pdc-segregants
  - pdc6-deletions
  - pdc1-feedback
  - pdc5-thiamine
  - pdc-rna-array
  - pdc5-promoter
  - pdc-yfp-assay
  - pdc-yfp-inventory
  - pdc-yfp-feedback
  - pdc-tagged-kinetics
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Keep the carboligation finding open. The reporter, deletion and structural
    studies do not test forward acetoin formation by a defined isozyme with the specified
    substrate set.
  target_ids:
  - gomodel:YeastPathways_PWY3O-440
  evidence_ids:
  - native
  - pdc1-gene
  - pdc6-gene
  - pdc5-gene
  - pdc2-sequence
  - cofactor-source
  - brewery-template
  - brewery-sample
  - cofactor-2vk1
  - cofactor-2vk8
  - pdc-segregants
  - pdc6-deletions
  - pdc1-feedback
  - pdc5-thiamine
  - pdc-rna-array
  - pdc5-promoter
  - pdc-yfp-assay
  - pdc-yfp-inventory
  - pdc-yfp-feedback
  - pdc-tagged-kinetics
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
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
    combinations. The new expression, decarboxylation and cofactor evidence does not
    measure acetoin production for any of those five combinations.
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
  - source-bindings
  - pdc1-gene
  - pdc5-gene
  - pdc6-gene
  - brewery-template
  - brewery-sample
  - cofactor-2vk1
  - cofactor-2vk8
  - pdc-segregants
  - pdc6-deletions
  - pdc1-feedback
  - pdc5-thiamine
  - pdc-tagged-kinetics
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
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-pyruvate-fermentation-to-acetoin-iii-evidence-levels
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
- The RNA, promoter, pulse-label and total activity comparisons concern different
  strains and readouts. The PDC6 probe may cross-hybridize. The two Pdc1 variants
  show cofactor geometry without establishing native occupancy. The WS34/70 preparation
  is from another species.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T214147Z-pyruvate-fermentation-to-acetoin-iii-evidence-levels
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The Pdc preparations establish pyruvate decarboxylation. The individual unresolved
  acetoin reactions remain predictions.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
