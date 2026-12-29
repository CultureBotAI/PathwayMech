# Scientific successor review of L-tyrosine degradation III

- Review: 20261219T005553Z-yeast-tyrosine-cofactor-and-zinc-response
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-19T00:55:49.772744Z
- Finished UTC: 2026-12-19T00:55:53.546063Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Labeled tyrosine reached tyrosol. The original extract and commercial enzyme experiments support aldehyde reduction with NADH. Pdc1 and Adh1 models establish cofactor contacts. Zinc-responsive gene expression leaves individual enzyme contributions unresolved.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 3a744721606d16b79545505906bbc02028cd5c2a.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-4108 | data/pathways/l-tyrosine-degradation-iii.yaml | maintained | L-tyrosine degradation III |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-4108 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-4108 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-and-s16-release-1218/kgx | passed | True | gomodel:YeastPathways_PWY3O-4108 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-4108 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-4108 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-4108 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-4108 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-4108 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-4108 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-4108 | 8448 passed, 3 skipped, 22 warnings in 7441.92s (2:04:01) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-4108 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY3O-4108.

Labeled tyrosine reached tyrosol. The original extract and commercial enzyme experiments support aldehyde reduction with NADH. Pdc1 and Adh1 models establish cofactor contacts. Zinc-responsive gene expression leaves individual enzyme contributions unresolved.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-4108.

The Aro8 and Aro9 evidence distinguishes 2-oxoglutarate from pyruvate. The acid standard remains separate from the pathway aldehyde. Gene-specific identifiers link the expression comparisons to the yeast proteins. The structural analysis distinguishes two recombinant Pdc1 variants from a brewer’s yeast preparation of another species. The Adh1 structure distinguishes two zinc sites and two ligand environments. Zinc activated the purified Adh4 preparation. The iron proposal concerns a different cellular condition and remains a prediction.

### Explicit predecessor finding reassessment

completeness: concern. Targets: gomodel:YeastPathways_PWY3O-4108.

Retain the resolved transaminase finding. Keep both the Pdc and reductase findings open. The new observations address reference identity, expression and metal contacts without demonstrating individual reactions on the aromatic intermediates.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-4108.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### aminotransferase: Verify exact aromatic aminotransferase substrate pairs

major / resolved / confirmed; issue key: tyrosine-20261212-aminotransferase.

Original 1982 and 1998 assays support tyrosine transamination with 2-oxoglutarate by native aminotransferase I and with pyruvate by native aminotransferase II. The molecular assignments come from independent mutant genetics and cloned S. cerevisiae genomic material. The induced fraction failed to use 2-oxoglutarate under the tested conditions. The generic annotation remains attributed. The ARO9 assignment is consistent with the native fraction and the genetic results. The S288C identifiers connect the transcriptional target and protein. The induced fraction used tyrosine and pyruvate. The reporter and rescue experiments with tryptophan address regulation and leave this substrate assignment grounded in the original tyrosine assay.

Disposition: The ARO9 assignment is consistent with the native fraction and the genetic results. The S288C identifiers connect the transcriptional target and protein. The induced fraction used tyrosine and pyruvate. The reporter and rescue experiments with tryptophan address regulation and leave this substrate assignment grounded in the original tyrosine assay.

### pdc-decarboxylase: Individual Pdc substrate assignments remain unresolved for 4-hydroxyphenylpyruvate

major / open / confirmed; issue key: tyrosine-20261212-pdc-decarboxylase.

The strain 5 preparation released carbon dioxide from 4-hydroxyphenylpyruvate. IME677 made tyrosol with ScPDC1, but the separate extract comparison used other substrates. The recombinant Aro10 assay and new whole-cell tracer results cannot isolate direct turnover by Pdc1, Pdc5 or Pdc6. The two Pdc1 variants support cofactor contacts. The brewer’s yeast template comparison and the variant structures do not measure 4-hydroxyphenylpyruvate decarboxylation by any individual S288C isozyme.

### aldehyde-reductase: NADH-linked aldehyde reduction is demonstrated at preparation level and the contributions of the five ADH isozymes remain open

major / open / confirmed; issue key: tyrosine-20261212-aldehyde-reductase.

The strain 5 extract and crystalline yeast preparation support NADH oxidation with the aldehyde. The tracer experiments establish the alcohol endpoint. They cannot partition reduction across five yeast alcohol dehydrogenases, specify mitochondrial access or identify the aldehyde from the acid standard. Changes in ADH expression and metal contacts in the Adh1 model do not establish individual turnover of 4-hydroxyphenylacetaldehyde. The proposed iron binding by Adh4 remains conditional.

## Recommended Actions And Acceptance Checks

### resolve-aminotransferase

Retain the resolved pair-specific Aro8 and Aro9 findings and their strain and acceptor qualifiers.

- Identify primary evidence for each exact enzyme and material pair.
- Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
- Verify direction, cofactor, construct and compartmental scope.

### resolve-pdc-decarboxylase

Identify primary para-hydroxyphenylpyruvate assays with a sequence-identified Pdc1, Pdc5 or Pdc6, and check the reaction products and exact enzyme preparation.

- Identify primary evidence for each exact enzyme and material pair.
- Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
- Verify direction, cofactor, construct and compartmental scope.

### resolve-aldehyde-reductase

Seek individually identified yeast ADH preparations measuring forward 4-hydroxyphenylacetaldehyde reduction, tyrosol output and coenzyme use. Keep any native mitochondrial contribution contingent on substrate access.

- Identify primary evidence for each exact enzyme and material pair.
- Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
- Verify direction, cofactor, construct and compartmental scope.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/l-tyrosine-degradation-iii.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 139 top-level edges and 47 references. The Aro8 and Aro9 evidence distinguishes 2-oxoglutarate from pyruvate. The acid standard remains separate from the pathway aldehyde. Gene-specific identifiers link the expression comparisons to the yeast proteins. |
| predecessor | reviews/structured/20261218T172636Z-yeast-tyrosol-aro80-regulation/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Retain the resolved transaminase finding. Keep both the Pdc and reductase findings open. The new observations address reference identity, expression and metal contacts without demonstrating individual reactions on the aromatic intermediates. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-4108; .temp/causal-graphs-2026-12-10/yeast-and-s16-release-1218/final-projection-reading.json and .temp/causal-graphs-2026-12-10/yeast-and-s16-release-1218/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. Other records and mappings are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/yeast-and-s16-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | The Aro8 and Aro9 evidence distinguishes 2-oxoglutarate from pyruvate. The acid standard remains separate from the pathway aldehyde. Gene-specific identifiers link the expression comparisons to the yeast proteins. |
| tyrosine-kradolfer | PMID:6763508 https://link.springer.com/content/pdf/10.1007/BF00415010.pdf; Original publisher PDF pp. 242–247, strain and cell-extract preparation, transaminase assays, chromatographic separation, Fig. 3A–D and Table 3 including both acceptor footnotes. Figure 3 and Table 3 pixels read. | supports | Wild-type X2180-series extracts were separated by DEAE chromatography. Constitutive peak I yielded apparent Km values for tryptophan and tyrosine of 6 and 0.3 mM with 0.75 mM 2-oxoglutarate. Induced peak II yielded 0.4 mM for tryptophan with 0.2 mM phenylpyruvate. Fig. 3D shows tyrosine turnover with pyruvate in the second peak after growth on phenylalanine. This peak had no detected 2-oxoglutarate turnover. The enzyme names were biochemical assignments before molecular cloning. |
| tyrosine-urrestarazu | PMID:9491082 https://link.springer.com/content/pdf/10.1007/s004380050643.pdf; Original publisher PDF pp. 231–234, preparation, assay readouts, Tables 1–4, genotype and growth conditions. Tables 2 and 4 pixels read. | supports | Cell-free native extracts were desalted and assayed at 30 °C. Table 2 identifies 3962c-derived aro8 mutants MG3100 and MG3101 separately from isogenic wild-type comparator Σ1278b. Tryptophan/2-oxoglutarate activity was strongly reduced in both mutants, with radioactive indolepyruvate measured. Table 4 associates tyrosine/2-oxoglutarate product formation with ARO8 and induced tryptophan/phenylpyruvate activity with ARO9 in tetrad 30151. |
| tyrosine-iraqui | PMID:9491083 https://link.springer.com/content/pdf/10.1007/s004380050644.pdf; Original publisher PDF pp. 239–243, plasmid construction, cloning/sequence, complementation and Table 2. Table 2 pixels read. | supports | S288C YCp50 genomic-library transformants T451 and T458 complemented 26704c (aro8-2 aro9-1 ura3). After growth on urea plus tryptophan, Trp/phenylpyruvate activity was 158, 1, 11 and 166 nmol/min/mg in Σ1278b, 26704c, T451 and T458, respectively. The genomic-library donor is distinct from the Σ1278b fragments used for the independent sequencing work. There is no tyrosine/pyruvate measurement in the T458 assay. |
| strain5-ketoacid | PMID:13546168; Printed pp. 210 and 215–216, strain, aromatic ketoacid, Figure 5 and caption. | supports | The strain 5 extract released CO₂ on addition of 4-hydroxyphenylpyruvate. This experiment did not identify the PDC isozyme. |
| strain5-aldehyde | PMID:13546168; Printed pp. 214–215, coupled tyrosine balance and isolation of the aromatic aldehyde derivative. | supports | The extract formed glutamate, carbon dioxide and aldehyde from tyrosine with 2-oxoglutarate. A separate isolation produced a crystalline 2,4-dinitrophenylhydrazone of the aromatic aldehyde. |
| strain5-nadh | PMID:13546168; Printed pp. 215–217, aldehyde reduction, Table 6, Figure 6 and caption. | supports | The aldehyde lowered reduced DPN absorbance in extract. Washed cells had residual aldehyde in the ether-extractable phenol measurement. The paper reports a reverse reaction with oxidized DPN in extract. |
| purified-carboxylase | PMID:13856344; Printed p. 571, Table 4, rows 7 and 8, and footnote. | supports | The purified preparation gave zero measured CO₂ in the lower-protein, shorter assay. It yielded 4.8 µmol CO₂ in the higher-protein, longer assay. No aldehyde recovery was reported for these rows. |
| crystalline-adh | PMID:13856344; Printed pp. 568–569, 572 and 575, Figure 3 filled triangles, accompanying text and reverse test. | supports | Commercial crystalline yeast alcohol dehydrogenase showed aldehyde-dependent NADH oxidation. The reverse tyrosol test was negative under the reported conditions. The source did not identify a specific yeast ADH gene. |
| ime677-tyrosol | PMID:34584841; Article XML p0145 and p0210; Table 1, Figure 6A.II and Table 6, pOH2PE yield. | supports | IME677 accumulated 0.15 mM extracellular tyrosol. It expressed ScPDC1 in a CEN.PK-derived strain lacking all four chromosomal decarboxylase genes tested. Neither of the two bacterial replacements yielded detectable tyrosol in the reported bioreactor comparison. |
| ime667-extract | PMID:34584841; Table 1, IME667 and IME677; Methods p0155 and Figure 4. | supports | The distinct extract comparison tested IME667 with pyruvate and phenylpyruvate. Exact 4-hydroxyphenylpyruvate turnover by purified ScPdc1 was outside that assay. |
| pdc5-thdp-extracts | PMID:2185016; Printed pp. 617–620, Table 1b, Fig. 5 and p. 620 Discussion, “Pyruvate decarboxylase structure”. The discussion reports the ThDP comparison as data not shown. | supports | The authors compared the Pdc1 and Pdc5 activities in reciprocal-deletion yeast extracts and reported no detectable difference in apparent affinity for thiamin diphosphate. They did not give numerical ThDP values or determine bound cofactor stoichiometry. |
| aro80-identity | UniProtKB:Q04052; Version 176, results[0], genes, organism, sequence, GeneID and SGD links and comments[0–1]. | supports | Reviewed Q04052 maps to YDR421W in S288C. Its nuclear annotation agrees with microscopy of a separate fusion. |
| aro9-gene | Entrez:856539; Gene-track_geneid and Gene-ref locus, locus tag and SGD database entry. | supports | The transcriptional target ARO9 maps to YHR137W and SGD S000001179. |
| aro10-gene | Entrez:851987; Gene-track_geneid and Gene-ref locus, locus tag and SGD database entry. | supports | The transcriptional target ARO10 maps to YDR380W and SGD S000002788. |
| aro9-reaction | UniProtKB:P38840; Version 182, genes[0], GeneID in cross-reference 16 (zero-based) and comments[1].reaction. | supports | The S288C protein maps to ARO9. Its generic RHEA:17533 assignment does not establish 2-oxoglutarate use in the native inducible fraction. |
| aro10-reaction | UniProtKB:Q06408; Version 195, genes[0], GeneID in cross-reference 15 (zero-based) and comments[6].reaction. | supports | The reference protein maps to ARO10. The RHEA:18697 assignment specifies an aldehyde and carbon dioxide as the products. The recombinant assay provides the substrate test. |
| recombinant-aro10 | PMID:21501384; Purification and activity assay methods and Table 1, 4-hydroxyphenylpyruvate row. | supports | Recombinant ScPPDC-His turned over the aromatic keto acid in the coupled assay. The tagged Aro10 result gives no individual Pdc substrate assignment. The coupling enzyme cannot identify the native reductase. |
| aro80-loss-and-rescue | PMID:10207060; PMC84129, Table 5 and Figs. 5 and 6. Compare 23346c, 30701a, 30312d and the complemented extract. | supports | The ARO9 reporter and both transcript responses depended on ARO80 in the tryptophan comparison. Complementation restored much of the extract activity with tryptophan and phenylpyruvate. Growth on tyrosine as nitrogen source and alcohol formation are separate phenotypes. |
| aro80-tags | PMID:23651256; Lee and Hahn, Figs. 1C–E, 6A–B and 7A–B, Table 1 and methods, pp. 1122, 1128–1129 and 1132. | supports | EGFP–Aro80 remained nuclear. HA chromatin immunoprecipitation covered both promoters. TAP RNA measurements covered both genes, with promoter occupancy tested at ARO9 and a control. Tryptophan induction occurred under different nitrogen conditions. |
| aromatic-regulation | PMID:16618799; PMC1472474, Table 1, Figs. 4A–B and 5C–G, Methods and Results on nitrogen and density. | supports | High ammonium reduced the tyrosol signal. In low ammonium the aro80 mutant retained a weaker signal than wild type. Tryptophol induced both ARO9 and ARO10 in an ARO80-dependent response. The promoter replacement and panel F concern ARO9. |
| carbon-to-alcohol | PMID:16618799; PMC1472474, Figs. 3C and 5A. Strain, thin-layer chromatography and HPLC methods. | supports | The labeled tyrosine experiment identified extracellular tyrosol by comparison with a standard. The double mutant received supplemental tyrosine and phenylalanine. The proline time course used a separate HPLC readout. |
| red-fruit-carbon | PMID:34891088; Gallardo-Fernández et al., sections 2.1–2.5, Tables 1B and 2B, Figs. 1B, 2B and 4B. | supports | The authors reported labeled tyrosol in Red Fruit yeast after adding ring-labeled tyrosine. The printed mass difference is 0.99515. The 4-HPAA standard is the acid, so it cannot establish the aldehyde step. |
| adh1-identity | Entrez:854068; S288C Gene-track_geneid, Entrezgene_type, Gene-ref_locus, Gene-ref_locus-tag and Gene-ref_db. Compare the reviewed protein record. | supports | ADH1 at YOL086C is the coding gene linked to SGD S000005446. The reviewed P00330 sequence entry identifies the same gene and protein. The experimental strain backgrounds differ. |
| adh3-identity | Entrez:855107; S288C Gene-track_geneid, Entrezgene_type, Gene-ref_locus, Gene-ref_locus-tag and Gene-ref_db. Compare the reviewed protein record. | supports | ADH3 at YMR083W is the coding gene linked to SGD S000004688. The reviewed P07246 sequence entry identifies the same gene and protein. The experimental strain backgrounds differ. |
| adh4-identity | Entrez:852636; S288C Gene-track_geneid, Entrezgene_type, Gene-ref_locus, Gene-ref_locus-tag and Gene-ref_db. Compare the reviewed protein record. | supports | ADH4 at YGL256W is the coding gene linked to SGD S000003225. The reviewed P10127 sequence entry identifies the same gene and protein. The experimental strain backgrounds differ. |
| zap1-identity | UniProtKB:P47043; Entry version 197, results[0], organism, genes[0] and uniProtKBCrossReferences at indices 17 and 20. | supports | Zap1 is the S288C protein at YJL056C, GeneID 853390 and SGD S000003592. The reference identity is independent of the constructs used in the laboratory measurements. |
| pdc1-d28a-sites | DOI:10.2210/pdb2vk1/pdb; 2VK1, _entity_poly, _entity_src_gen, _struct_ref_seq, _atom_site and _struct_conn. | supports | Each D28A Pdc1 chain has a magnesium ion beside thiamine diphosphate. Four further substitutions distinguish the polymer from S288C P06169. |
| pdc1-e477q-sites | DOI:10.2210/pdb2vk8/pdb; 2VK8, _entity_poly, _entity_src_gen, _struct_ref_seq, _atom_site and _struct_conn. | supports | The E477Q model also places magnesium next to thiamine diphosphate in all four chains. Three further differences from P06169 are present. |
| pdc1-preparations | PMID:19246454; Overall Structures, Table 1, variant provenance and coordinate deposit statement. | supports | The two recombinant variants support the cofactor contacts. The authors discuss possible thiazolium ring damage in the E477Q crystal. These structures cannot establish the wild-type response to tyrosine breakdown products. |
| pdc-template | PMID:10651824; pp. 862–863, purification and structure refinement. | supports | For the WS34/70 preparation the authors adjusted a Pdc1 template to the density without the sequence of the source gene. |
| pdc-sample | DOI:10.2210/pdb1qpb/pdb; 1QPB, _entity_src_nat, _struct_ref, _struct_ref_seq_dif and _pdbx_nonpoly_scheme. | supports | The two chains of the brewer’s yeast enzyme are from S. pastorianus. Alignment to P06169 cannot establish the preparation as S288C Pdc1. |
| adh1-zinc-sites | DOI:10.2210/pdb4w6z/pdb; 4W6Z, _entity_src_gen, _struct_ref_seq, _atom_site and _struct_conn, chains A–D. | supports | The YEP13 yeast construct matches residues 2–348 of P00330. Zinc 401 has a trifluoroethanol contact in two chains and a Glu67 contact in the other two. Zinc 402 has four cysteine ligands in each chain. These contacts do not establish aldehyde specificity. |
| adh4-annotation | UniProtKB:P10127; Version 194, comments[3].cofactors[0–1] and note.texts[0]. | supports | Both metal annotations cite the same article. The note limits the iron proposal to a possible alternative under zinc limitation. |
| adh4-metal-comparison | PMID:3282541; Europe PMC MED record, resultList.result[0].abstractText, sentences 1–3 and final sentence. | supports | Zinc activated the purified, overexpressed yeast Adh4 preparation. Ferrous ions did not activate it. The abstract leaves metal occupancy in zinc-limited cells unresolved. |
| adh-zinc-response | PMID:17139254; pp. 5727–5733, Figs. 1–7, strain comparisons and Discussion. | supports | In zinc-limited cells Zap1 supports repression of ADH1 and ADH3 and induction of ADH4. ADH1 promoter changes and the tagged Zap1 chromatin comparison support the ZRR1 mechanism. Disrupting ZAP1 relieved repression of ADH3 RNA while Adh3-HA remained low. The paper proposes iron binding by Adh4 as one possible explanation for induction. |

## Limits And Additional Notes

- The 1958 strain 5 and the 2021 CEN.PK-derived strains have distinct provenance from the S288C reference entries.
- The 1958 phenol assay counts residual aldehyde. The 1960 crystalline preparation has unspecified isozyme composition and its absorbance assay follows NADH. The two reports distinguish reverse activity by preparation.
- The 2021 Pdc1-complemented culture supports whole-cell tyrosol production in an engineered glucose-grown system. Its separate extract assay tested pyruvate and unsubstituted phenylpyruvate.
- The historical carboxylase preparation did not identify a PDC gene or report an aldehyde recovery for its aromatic ketoacid assay. The native contributions of the modeled isozymes and the mitochondrial connections remain unresolved.
- The S288C database entries identify the reference genes and proteins. The transcription, localization and tracer studies used different strains and constructs. The assays reviewed here do not establish direct ligand binding to Aro80.
- Supplemental tyrosine could dilute the double-mutant tracer. The Red Fruit assignments follow the published tables and figures. The tabulated mass shift is inconsistent with a single carbon-13 substitution and the raw spectra were not independently reanalyzed.
- The upstream zinc response and the metal assignments do not allocate aldehyde reduction among the enzymes. In the zap1 mutant, recovery of ADH3 RNA during zinc limitation did not restore the Adh3-HA signal to its zinc-replete level.
- The recombinant Pdc1 and Adh1 structures establish modeled contacts. They do not measure wild-type intracellular occupancy, kinetic rates for the pathway intermediates or transport between compartments.
- This scientific self-review carries no independent or human approval.
- The purified Adh4 preparation responded to zinc. Iron binding during zinc limitation remains a prediction. The changes in expression do not identify the enzyme that reduced the pathway aldehyde.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T005553Z-yeast-tyrosine-cofactor-and-zinc-response
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of L-tyrosine degradation III
started_at: '2026-12-19T00:55:49.772744Z'
finished_at: '2026-12-19T00:55:53.546063Z'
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
summary: Labeled tyrosine reached tyrosol. The original extract and commercial enzyme
  experiments support aldehyde reduction with NADH. Pdc1 and Adh1 models establish
  cofactor contacts. Zinc-responsive gene expression leaves individual enzyme contributions
  unresolved.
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
  - path: data/pathways/l-tyrosine-degradation-iii.yaml
    sha256: 2646c593768121204868f335681c6afb0b6f9d7c40cfb2fd8b40c6290605f6e0
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/yeast-and-s16-application.json
    sha256: c744459cdd41f039d3f8d89d80066e6fda3091cd62f400bf33eae33f1bb0e82a
    role: context
  - path: reviews/structured/20261218T172636Z-yeast-tyrosol-aro80-regulation/review.yaml
    sha256: 7d933fe91945e76b3b131c766d79f30ece36b0368510e851493225391071da66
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
- target_id: gomodel:YeastPathways_PWY3O-4108
  path: data/pathways/l-tyrosine-degradation-iii.yaml
  label: L-tyrosine degradation III
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tyrosine-degradation-iii.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-4108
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
  - gomodel:YeastPathways_PWY3O-4108
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-and-s16-release-1218/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-and-s16-release-1218/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 7441.92s (2:04:01)
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/l-tyrosine-degradation-iii.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-19T00:55:53.546063Z'
  support: supports
  snapshot_sha256: 2646c593768121204868f335681c6afb0b6f9d7c40cfb2fd8b40c6290605f6e0
  summary: The record has 139 top-level edges and 47 references. The Aro8 and Aro9
    evidence distinguishes 2-oxoglutarate from pyruvate. The acid standard remains
    separate from the pathway aldehyde. Gene-specific identifiers link the expression
    comparisons to the yeast proteins.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261218T172636Z-yeast-tyrosol-aro80-regulation/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-19T00:55:53.546063Z'
  support: context_only
  snapshot_sha256: 7d933fe91945e76b3b131c766d79f30ece36b0368510e851493225391071da66
  summary: Retain the resolved transaminase finding. Keep both the Pdc and reductase
    findings open. The new observations address reference identity, expression and
    metal contacts without demonstrating individual reactions on the aromatic intermediates.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-4108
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
  summary: The Aro8 and Aro9 evidence distinguishes 2-oxoglutarate from pyruvate.
    The acid standard remains separate from the pathway aldehyde. Gene-specific identifiers
    link the expression comparisons to the yeast proteins.
- evidence_id: tyrosine-kradolfer
  kind: primary_source
  reference: PMID:6763508 https://link.springer.com/content/pdf/10.1007/BF00415010.pdf
  locator: Original publisher PDF pp. 242–247, strain and cell-extract preparation,
    transaminase assays, chromatographic separation, Fig. 3A–D and Table 3 including
    both acceptor footnotes. Figure 3 and Table 3 pixels read.
  support: supports
  snapshot_sha256: 6c76e1d662961351d50f9aa9c345e237f83db1575b7995f0c486f8011bc4e374
  summary: Wild-type X2180-series extracts were separated by DEAE chromatography.
    Constitutive peak I yielded apparent Km values for tryptophan and tyrosine of
    6 and 0.3 mM with 0.75 mM 2-oxoglutarate. Induced peak II yielded 0.4 mM for tryptophan
    with 0.2 mM phenylpyruvate. Fig. 3D shows tyrosine turnover with pyruvate in the
    second peak after growth on phenylalanine. This peak had no detected 2-oxoglutarate
    turnover. The enzyme names were biochemical assignments before molecular cloning.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: tyrosine-urrestarazu
  kind: primary_source
  reference: PMID:9491082 https://link.springer.com/content/pdf/10.1007/s004380050643.pdf
  locator: Original publisher PDF pp. 231–234, preparation, assay readouts, Tables
    1–4, genotype and growth conditions. Tables 2 and 4 pixels read.
  support: supports
  snapshot_sha256: 6d45544f16cd9e2317c52944b870fd6e8617bffd0dd255373247b5f438c3976d
  summary: Cell-free native extracts were desalted and assayed at 30 °C. Table 2 identifies
    3962c-derived aro8 mutants MG3100 and MG3101 separately from isogenic wild-type
    comparator Σ1278b. Tryptophan/2-oxoglutarate activity was strongly reduced in
    both mutants, with radioactive indolepyruvate measured. Table 4 associates tyrosine/2-oxoglutarate
    product formation with ARO8 and induced tryptophan/phenylpyruvate activity with
    ARO9 in tetrad 30151.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: tyrosine-iraqui
  kind: primary_source
  reference: PMID:9491083 https://link.springer.com/content/pdf/10.1007/s004380050644.pdf
  locator: Original publisher PDF pp. 239–243, plasmid construction, cloning/sequence,
    complementation and Table 2. Table 2 pixels read.
  support: supports
  snapshot_sha256: a2580461a26c00ea98363eee6be904b47d8d88259618300b52b5529dd5d719e3
  summary: S288C YCp50 genomic-library transformants T451 and T458 complemented 26704c
    (aro8-2 aro9-1 ura3). After growth on urea plus tryptophan, Trp/phenylpyruvate
    activity was 158, 1, 11 and 166 nmol/min/mg in Σ1278b, 26704c, T451 and T458,
    respectively. The genomic-library donor is distinct from the Σ1278b fragments
    used for the independent sequencing work. There is no tyrosine/pyruvate measurement
    in the T458 assay.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: strain5-ketoacid
  kind: primary_source
  reference: PMID:13546168
  locator: Printed pp. 210 and 215–216, strain, aromatic ketoacid, Figure 5 and caption.
  summary: The strain 5 extract released CO₂ on addition of 4-hydroxyphenylpyruvate.
    This experiment did not identify the PDC isozyme.
  support: supports
  snapshot_sha256: 4337192ea814b16a6bd05e841a087c6d087dabd70de5c9b01842445602a49397
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: strain5-aldehyde
  kind: primary_source
  reference: PMID:13546168
  locator: Printed pp. 214–215, coupled tyrosine balance and isolation of the aromatic
    aldehyde derivative.
  summary: The extract formed glutamate, carbon dioxide and aldehyde from tyrosine
    with 2-oxoglutarate. A separate isolation produced a crystalline 2,4-dinitrophenylhydrazone
    of the aromatic aldehyde.
  support: supports
  snapshot_sha256: ee8ed818455beb25d1bc51fb9c50c89ca31271c829db7984e1fc2fcc7ef4217c
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: strain5-nadh
  kind: primary_source
  reference: PMID:13546168
  locator: Printed pp. 215–217, aldehyde reduction, Table 6, Figure 6 and caption.
  summary: The aldehyde lowered reduced DPN absorbance in extract. Washed cells had
    residual aldehyde in the ether-extractable phenol measurement. The paper reports
    a reverse reaction with oxidized DPN in extract.
  support: supports
  snapshot_sha256: 5e921d3c4f1b6065614e82a531793c3334ae989cfba21409820bee3ce0689cd4
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: purified-carboxylase
  kind: primary_source
  reference: PMID:13856344
  locator: Printed p. 571, Table 4, rows 7 and 8, and footnote.
  summary: The purified preparation gave zero measured CO₂ in the lower-protein, shorter
    assay. It yielded 4.8 µmol CO₂ in the higher-protein, longer assay. No aldehyde
    recovery was reported for these rows.
  support: supports
  snapshot_sha256: 21e1f1888818f0ab57cd36a6c7044b784ecc38537aa6566345f4c6d8d920ea86
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: crystalline-adh
  kind: primary_source
  reference: PMID:13856344
  locator: Printed pp. 568–569, 572 and 575, Figure 3 filled triangles, accompanying
    text and reverse test.
  summary: Commercial crystalline yeast alcohol dehydrogenase showed aldehyde-dependent
    NADH oxidation. The reverse tyrosol test was negative under the reported conditions.
    The source did not identify a specific yeast ADH gene.
  support: supports
  snapshot_sha256: 6b30151a540c5ef5a677125d45cf7764559bbc3877b2561bff79540df34c77c7
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: ime677-tyrosol
  kind: primary_source
  reference: PMID:34584841
  locator: Article XML p0145 and p0210; Table 1, Figure 6A.II and Table 6, pOH2PE
    yield.
  summary: IME677 accumulated 0.15 mM extracellular tyrosol. It expressed ScPDC1 in
    a CEN.PK-derived strain lacking all four chromosomal decarboxylase genes tested.
    Neither of the two bacterial replacements yielded detectable tyrosol in the reported
    bioreactor comparison.
  support: supports
  snapshot_sha256: f1223a03bb18667ce08f682a5d7b491e9272222696358310b457275d4aacd1f7
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: ime667-extract
  kind: primary_source
  reference: PMID:34584841
  locator: Table 1, IME667 and IME677; Methods p0155 and Figure 4.
  summary: The distinct extract comparison tested IME667 with pyruvate and phenylpyruvate.
    Exact 4-hydroxyphenylpyruvate turnover by purified ScPdc1 was outside that assay.
  support: supports
  snapshot_sha256: f1223a03bb18667ce08f682a5d7b491e9272222696358310b457275d4aacd1f7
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
- evidence_id: aro80-identity
  kind: database
  reference: UniProtKB:Q04052
  locator: Version 176, results[0], genes, organism, sequence, GeneID and SGD links
    and comments[0–1].
  snapshot_sha256: a951c3dc66bac398bafb47c12ee8096d3231d7629b806276ddab568a63772715
  support: supports
  summary: Reviewed Q04052 maps to YDR421W in S288C. Its nuclear annotation agrees
    with microscopy of a separate fusion.
  accessed_at: '2026-12-18T17:26:36.076464Z'
- evidence_id: aro9-gene
  kind: database
  reference: Entrez:856539
  locator: Gene-track_geneid and Gene-ref locus, locus tag and SGD database entry.
  snapshot_sha256: ace14a4016d5bfaace1b61fc48540211fecb44ab19d3f6afbd40013533a5e18c
  support: supports
  summary: The transcriptional target ARO9 maps to YHR137W and SGD S000001179.
  accessed_at: '2026-12-18T17:26:36.076464Z'
- evidence_id: aro10-gene
  kind: database
  reference: Entrez:851987
  locator: Gene-track_geneid and Gene-ref locus, locus tag and SGD database entry.
  snapshot_sha256: 8b9cf162e6269ab077d9a969639cf2e6eef6509ddb7056f9352287376331ecaa
  support: supports
  summary: The transcriptional target ARO10 maps to YDR380W and SGD S000002788.
  accessed_at: '2026-12-18T17:26:36.076464Z'
- evidence_id: aro9-reaction
  kind: database
  reference: UniProtKB:P38840
  locator: Version 182, genes[0], GeneID in cross-reference 16 (zero-based) and comments[1].reaction.
  snapshot_sha256: db97944e1b16b95368760e5bfbcf21623bac54b211bbaa04b0680cfa14fce498
  support: supports
  summary: The S288C protein maps to ARO9. Its generic RHEA:17533 assignment does
    not establish 2-oxoglutarate use in the native inducible fraction.
  accessed_at: '2026-12-18T17:26:36.076464Z'
- evidence_id: aro10-reaction
  kind: database
  reference: UniProtKB:Q06408
  locator: Version 195, genes[0], GeneID in cross-reference 15 (zero-based) and comments[6].reaction.
  snapshot_sha256: 41a56dcad0fc2bb4d17dfcf27f81f3b99f97de6bf9af99a8d3ca3c924e13fb0e
  support: supports
  summary: The reference protein maps to ARO10. The RHEA:18697 assignment specifies
    an aldehyde and carbon dioxide as the products. The recombinant assay provides
    the substrate test.
  accessed_at: '2026-12-18T17:26:36.076464Z'
- evidence_id: recombinant-aro10
  kind: primary_source
  reference: PMID:21501384
  locator: Purification and activity assay methods and Table 1, 4-hydroxyphenylpyruvate
    row.
  snapshot_sha256: b2218c8443aa7db44eca4661531a3aa883a7c1beff95eff56aefb27ad1f44003
  support: supports
  summary: Recombinant ScPPDC-His turned over the aromatic keto acid in the coupled
    assay. The tagged Aro10 result gives no individual Pdc substrate assignment. The
    coupling enzyme cannot identify the native reductase.
  accessed_at: '2026-12-18T17:26:36.076464Z'
- evidence_id: aro80-loss-and-rescue
  kind: primary_source
  reference: PMID:10207060
  locator: PMC84129, Table 5 and Figs. 5 and 6. Compare 23346c, 30701a, 30312d and
    the complemented extract.
  snapshot_sha256: 910ddc5bf391ac7f44a9062f022d5c48d02ee0300f91516d8bf06c496c337b75
  support: supports
  summary: The ARO9 reporter and both transcript responses depended on ARO80 in the
    tryptophan comparison. Complementation restored much of the extract activity with
    tryptophan and phenylpyruvate. Growth on tyrosine as nitrogen source and alcohol
    formation are separate phenotypes.
  accessed_at: '2026-12-18T17:26:36.076464Z'
- evidence_id: aro80-tags
  kind: primary_source
  reference: PMID:23651256
  locator: Lee and Hahn, Figs. 1C–E, 6A–B and 7A–B, Table 1 and methods, pp. 1122,
    1128–1129 and 1132.
  snapshot_sha256: 45795340dd4d969f2f845a652c7bf85349c70a4e1a191e8adab3c82012ac5751
  support: supports
  summary: EGFP–Aro80 remained nuclear. HA chromatin immunoprecipitation covered both
    promoters. TAP RNA measurements covered both genes, with promoter occupancy tested
    at ARO9 and a control. Tryptophan induction occurred under different nitrogen
    conditions.
  accessed_at: '2026-12-18T17:26:36.076464Z'
- evidence_id: aromatic-regulation
  kind: primary_source
  reference: PMID:16618799
  locator: PMC1472474, Table 1, Figs. 4A–B and 5C–G, Methods and Results on nitrogen
    and density.
  snapshot_sha256: 1672e6dc0d7f9eb7b1daa1fceba6ce7d3348e98ad37401e400dfd6d6327a1c49
  support: supports
  summary: High ammonium reduced the tyrosol signal. In low ammonium the aro80 mutant
    retained a weaker signal than wild type. Tryptophol induced both ARO9 and ARO10
    in an ARO80-dependent response. The promoter replacement and panel F concern ARO9.
  accessed_at: '2026-12-18T17:26:36.076464Z'
- evidence_id: carbon-to-alcohol
  kind: primary_source
  reference: PMID:16618799
  locator: PMC1472474, Figs. 3C and 5A. Strain, thin-layer chromatography and HPLC
    methods.
  snapshot_sha256: 1672e6dc0d7f9eb7b1daa1fceba6ce7d3348e98ad37401e400dfd6d6327a1c49
  support: supports
  summary: The labeled tyrosine experiment identified extracellular tyrosol by comparison
    with a standard. The double mutant received supplemental tyrosine and phenylalanine.
    The proline time course used a separate HPLC readout.
  accessed_at: '2026-12-18T17:26:36.076464Z'
- evidence_id: red-fruit-carbon
  kind: primary_source
  reference: PMID:34891088
  locator: Gallardo-Fernández et al., sections 2.1–2.5, Tables 1B and 2B, Figs. 1B,
    2B and 4B.
  snapshot_sha256: 83dfd12a301af8628ce069bff969d5db7415ac5f3c58d94df1affc5aba99dfc6
  support: supports
  summary: The authors reported labeled tyrosol in Red Fruit yeast after adding ring-labeled
    tyrosine. The printed mass difference is 0.99515. The 4-HPAA standard is the acid,
    so it cannot establish the aldehyde step.
  accessed_at: '2026-12-18T17:26:36.076464Z'
- evidence_id: adh1-identity
  kind: database
  reference: Entrez:854068
  locator: S288C Gene-track_geneid, Entrezgene_type, Gene-ref_locus, Gene-ref_locus-tag
    and Gene-ref_db. Compare the reviewed protein record.
  snapshot_sha256: 18249641d038adc539d09128963bf2664b16fc14e607edbdb8c374558a161c41
  support: supports
  summary: ADH1 at YOL086C is the coding gene linked to SGD S000005446. The reviewed
    P00330 sequence entry identifies the same gene and protein. The experimental strain
    backgrounds differ.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: adh3-identity
  kind: database
  reference: Entrez:855107
  locator: S288C Gene-track_geneid, Entrezgene_type, Gene-ref_locus, Gene-ref_locus-tag
    and Gene-ref_db. Compare the reviewed protein record.
  snapshot_sha256: 1a9107f8fd3ec593c77dbdb68dc71119795c468f16cc51b373c8467876feff5a
  support: supports
  summary: ADH3 at YMR083W is the coding gene linked to SGD S000004688. The reviewed
    P07246 sequence entry identifies the same gene and protein. The experimental strain
    backgrounds differ.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: adh4-identity
  kind: database
  reference: Entrez:852636
  locator: S288C Gene-track_geneid, Entrezgene_type, Gene-ref_locus, Gene-ref_locus-tag
    and Gene-ref_db. Compare the reviewed protein record.
  snapshot_sha256: 7634b834852e774baadb94cd58c14d45fecf5fe22936eda09e158f1fb2512abf
  support: supports
  summary: ADH4 at YGL256W is the coding gene linked to SGD S000003225. The reviewed
    P10127 sequence entry identifies the same gene and protein. The experimental strain
    backgrounds differ.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: zap1-identity
  kind: database
  reference: UniProtKB:P47043
  locator: Entry version 197, results[0], organism, genes[0] and uniProtKBCrossReferences
    at indices 17 and 20.
  snapshot_sha256: 09be15e84384dbd762e8d2506341cbe066e48fe4620be5b68b95e6961a5d7c18
  support: supports
  summary: Zap1 is the S288C protein at YJL056C, GeneID 853390 and SGD S000003592.
    The reference identity is independent of the constructs used in the laboratory
    measurements.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pdc1-d28a-sites
  kind: database
  reference: DOI:10.2210/pdb2vk1/pdb
  locator: 2VK1, _entity_poly, _entity_src_gen, _struct_ref_seq, _atom_site and _struct_conn.
  snapshot_sha256: 04b95bc7c726cf5c075fc34a16e575f9e56770b22fb4d2114f044e8be7dcebe8
  support: supports
  summary: Each D28A Pdc1 chain has a magnesium ion beside thiamine diphosphate. Four
    further substitutions distinguish the polymer from S288C P06169.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pdc1-e477q-sites
  kind: database
  reference: DOI:10.2210/pdb2vk8/pdb
  locator: 2VK8, _entity_poly, _entity_src_gen, _struct_ref_seq, _atom_site and _struct_conn.
  snapshot_sha256: 36e3dbfc317e405d16e356e29af02011a54a0446b5f8429f313bf1e1b7672e8c
  support: supports
  summary: The E477Q model also places magnesium next to thiamine diphosphate in all
    four chains. Three further differences from P06169 are present.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pdc1-preparations
  kind: primary_source
  reference: PMID:19246454
  locator: Overall Structures, Table 1, variant provenance and coordinate deposit
    statement.
  snapshot_sha256: 06182d62588fcfae1d3c878b066c8b5772e5758b7152e157834af161e89f1586
  support: supports
  summary: The two recombinant variants support the cofactor contacts. The authors
    discuss possible thiazolium ring damage in the E477Q crystal. These structures
    cannot establish the wild-type response to tyrosine breakdown products.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pdc-template
  kind: primary_source
  reference: PMID:10651824
  locator: pp. 862–863, purification and structure refinement.
  snapshot_sha256: 314207e7f508e3a27a00abb5922b9af2489adb786f5063b4cbcc94d0df8bba7f
  support: supports
  summary: For the WS34/70 preparation the authors adjusted a Pdc1 template to the
    density without the sequence of the source gene.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: pdc-sample
  kind: database
  reference: DOI:10.2210/pdb1qpb/pdb
  locator: 1QPB, _entity_src_nat, _struct_ref, _struct_ref_seq_dif and _pdbx_nonpoly_scheme.
  snapshot_sha256: a6039180bd0a7a3c60ad4b906b59bfa52454d58afc5d818792147368c0d8b101
  support: supports
  summary: The two chains of the brewer’s yeast enzyme are from S. pastorianus. Alignment
    to P06169 cannot establish the preparation as S288C Pdc1.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: adh1-zinc-sites
  kind: database
  reference: DOI:10.2210/pdb4w6z/pdb
  locator: 4W6Z, _entity_src_gen, _struct_ref_seq, _atom_site and _struct_conn, chains
    A–D.
  snapshot_sha256: 9fc8fa837e5f640361b44e60c155540a5e538f807eb3a966cc243a58b7385fd9
  support: supports
  summary: The YEP13 yeast construct matches residues 2–348 of P00330. Zinc 401 has
    a trifluoroethanol contact in two chains and a Glu67 contact in the other two.
    Zinc 402 has four cysteine ligands in each chain. These contacts do not establish
    aldehyde specificity.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: adh4-annotation
  kind: database
  reference: UniProtKB:P10127
  locator: Version 194, comments[3].cofactors[0–1] and note.texts[0].
  snapshot_sha256: e17b4a3281a77859f6716fb9072a8282ceffe3efb7ebbaf208589f1c18573cfd
  support: supports
  summary: Both metal annotations cite the same article. The note limits the iron
    proposal to a possible alternative under zinc limitation.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: adh4-metal-comparison
  kind: primary_source
  reference: PMID:3282541
  locator: Europe PMC MED record, resultList.result[0].abstractText, sentences 1–3
    and final sentence.
  snapshot_sha256: f343184bdada32aef4b019227f62210134871b15694c4c6e10d3b61c093746e2
  support: supports
  summary: Zinc activated the purified, overexpressed yeast Adh4 preparation. Ferrous
    ions did not activate it. The abstract leaves metal occupancy in zinc-limited
    cells unresolved.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: adh-zinc-response
  kind: primary_source
  reference: PMID:17139254
  locator: pp. 5727–5733, Figs. 1–7, strain comparisons and Discussion.
  snapshot_sha256: ae512eab8a40af958b3340f4c53851334dec17f1df263deab6634db08a856355
  support: supports
  summary: In zinc-limited cells Zap1 supports repression of ADH1 and ADH3 and induction
    of ADH4. ADH1 promoter changes and the tagged Zap1 chromatin comparison support
    the ZRR1 mechanism. Disrupting ZAP1 relieved repression of ADH3 RNA while Adh3-HA
    remained low. The paper proposes iron binding by Adh4 as one possible explanation
    for induction.
  accessed_at: '2026-12-19T00:55:53.546063Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Labeled tyrosine reached tyrosol. The original extract and commercial enzyme
    experiments support aldehyde reduction with NADH. Pdc1 and Adh1 models establish
    cofactor contacts. Zinc-responsive gene expression leaves individual enzyme contributions
    unresolved.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  evidence_ids:
  - native
  - adh1-identity
  - adh3-identity
  - adh4-identity
  - zap1-identity
  - pdc1-d28a-sites
  - pdc1-e477q-sites
  - pdc1-preparations
  - pdc-template
  - pdc-sample
  - adh1-zinc-sites
  - adh4-annotation
  - adh4-metal-comparison
  - adh-zinc-response
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The Aro8 and Aro9 evidence distinguishes 2-oxoglutarate from pyruvate.
    The acid standard remains separate from the pathway aldehyde. Gene-specific identifiers
    link the expression comparisons to the yeast proteins. The structural analysis
    distinguishes two recombinant Pdc1 variants from a brewer’s yeast preparation
    of another species. The Adh1 structure distinguishes two zinc sites and two ligand
    environments. Zinc activated the purified Adh4 preparation. The iron proposal
    concerns a different cellular condition and remains a prediction.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  evidence_ids:
  - native
  - adh1-identity
  - adh3-identity
  - adh4-identity
  - zap1-identity
  - pdc1-d28a-sites
  - pdc1-e477q-sites
  - pdc1-preparations
  - pdc-template
  - pdc-sample
  - adh1-zinc-sites
  - adh4-annotation
  - adh4-metal-comparison
  - adh-zinc-response
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Retain the resolved transaminase finding. Keep both the Pdc and reductase
    findings open. The new observations address reference identity, expression and
    metal contacts without demonstrating individual reactions on the aromatic intermediates.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  evidence_ids:
  - native
  - adh1-identity
  - adh3-identity
  - adh4-identity
  - zap1-identity
  - pdc1-d28a-sites
  - pdc1-e477q-sites
  - pdc1-preparations
  - pdc-template
  - pdc-sample
  - adh1-zinc-sites
  - adh4-annotation
  - adh4-metal-comparison
  - adh-zinc-response
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  evidence_ids:
  - projection
findings:
- finding_id: aminotransferase
  issue_key: tyrosine-20261212-aminotransferase
  category: evidence
  severity: major
  status: resolved
  certainty: confirmed
  title: Verify exact aromatic aminotransferase substrate pairs
  description: Original 1982 and 1998 assays support tyrosine transamination with
    2-oxoglutarate by native aminotransferase I and with pyruvate by native aminotransferase
    II. The molecular assignments come from independent mutant genetics and cloned
    S. cerevisiae genomic material. The induced fraction failed to use 2-oxoglutarate
    under the tested conditions. The generic annotation remains attributed. The ARO9
    assignment is consistent with the native fraction and the genetic results. The
    S288C identifiers connect the transcriptional target and protein. The induced
    fraction used tyrosine and pyruvate. The reporter and rescue experiments with
    tryptophan address regulation and leave this substrate assignment grounded in
    the original tyrosine assay.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  field_paths:
  - mechanistic_edges[id=edge-003]
  - mechanistic_edges[id=edge-030]
  evidence_ids:
  - native
  - tyrosine-kradolfer
  - tyrosine-urrestarazu
  - tyrosine-iraqui
  - predecessor
  - source-bindings
  - aro9-gene
  - aro9-reaction
  - aro80-loss-and-rescue
  - aro80-tags
  normalization_reason: The exact pair-specific experiments, native preparations and
    molecular assignment were inspected and the positive edges are bounded to those
    measurements.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tyrosine-degradation-iii.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001035Z-tyrosine-degradation-yeast-causal-graph
    finding_id: aminotransferase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T120535Z-tyrosine-aromatic-aminotransferase-genetics-evidence-followup
    finding_id: aminotransferase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-tyrosine-ehrlich-primary-aminotransferases
    finding_id: aminotransferase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-tyrosol-physiological-and-enzyme-evidence
    finding_id: aminotransferase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-l-tyrosine-degradation-iii-evidence-levels
    finding_id: aminotransferase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261218T172636Z-yeast-tyrosol-aro80-regulation
    finding_id: aminotransferase
  disposition_reason: The ARO9 assignment is consistent with the native fraction and
    the genetic results. The S288C identifiers connect the transcriptional target
    and protein. The induced fraction used tyrosine and pyruvate. The reporter and
    rescue experiments with tryptophan address regulation and leave this substrate
    assignment grounded in the original tyrosine assay.
- finding_id: pdc-decarboxylase
  issue_key: tyrosine-20261212-pdc-decarboxylase
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Individual Pdc substrate assignments remain unresolved for 4-hydroxyphenylpyruvate
  description: The strain 5 preparation released carbon dioxide from 4-hydroxyphenylpyruvate.
    IME677 made tyrosol with ScPDC1, but the separate extract comparison used other
    substrates. The recombinant Aro10 assay and new whole-cell tracer results cannot
    isolate direct turnover by Pdc1, Pdc5 or Pdc6. The two Pdc1 variants support cofactor
    contacts. The brewer’s yeast template comparison and the variant structures do
    not measure 4-hydroxyphenylpyruvate decarboxylation by any individual S288C isozyme.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  field_paths:
  - mechanistic_edges[edge-060]
  - mechanistic_edges[edge-064]
  - mechanistic_edges[edge-087]
  evidence_ids:
  - native
  - strain5-ketoacid
  - purified-carboxylase
  - ime677-tyrosol
  - ime667-extract
  - predecessor
  - source-bindings
  - aro10-gene
  - aro10-reaction
  - recombinant-aro10
  - aromatic-regulation
  - aro80-identity
  - aro80-tags
  - carbon-to-alcohol
  - pdc1-d28a-sites
  - pdc1-e477q-sites
  - pdc1-preparations
  - pdc-template
  - pdc-sample
  normalization_reason: Reconcile the direct preparation-specific reaction and whole-cell
    output while preserving the computational assignments at their stated scope.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tyrosine-degradation-iii.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001035Z-tyrosine-degradation-yeast-causal-graph
    finding_id: pdc-decarboxylase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T120535Z-tyrosine-aromatic-aminotransferase-genetics-evidence-followup
    finding_id: pdc-decarboxylase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-tyrosine-ehrlich-primary-aminotransferases
    finding_id: pdc-decarboxylase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-tyrosol-physiological-and-enzyme-evidence
    finding_id: pdc-decarboxylase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-l-tyrosine-degradation-iii-evidence-levels
    finding_id: pdc-decarboxylase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261218T172636Z-yeast-tyrosol-aro80-regulation
    finding_id: pdc-decarboxylase
- finding_id: aldehyde-reductase
  issue_key: tyrosine-20261212-aldehyde-reductase
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: NADH-linked aldehyde reduction is demonstrated at preparation level and the
    contributions of the five ADH isozymes remain open
  description: The strain 5 extract and crystalline yeast preparation support NADH
    oxidation with the aldehyde. The tracer experiments establish the alcohol endpoint.
    They cannot partition reduction across five yeast alcohol dehydrogenases, specify
    mitochondrial access or identify the aldehyde from the acid standard. Changes
    in ADH expression and metal contacts in the Adh1 model do not establish individual
    turnover of 4-hydroxyphenylacetaldehyde. The proposed iron binding by Adh4 remains
    conditional.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  field_paths:
  - mechanistic_edges[edge-011]
  - mechanistic_edges[edge-016]
  - mechanistic_edges[edge-025]
  - mechanistic_edges[edge-055]
  - mechanistic_edges[edge-063]
  evidence_ids:
  - native
  - strain5-aldehyde
  - strain5-nadh
  - crystalline-adh
  - ime677-tyrosol
  - predecessor
  - source-bindings
  - carbon-to-alcohol
  - aromatic-regulation
  - red-fruit-carbon
  - adh1-identity
  - adh3-identity
  - adh4-identity
  - zap1-identity
  - adh-zinc-response
  - adh1-zinc-sites
  - adh4-metal-comparison
  - adh4-annotation
  normalization_reason: The 1958 paper is now directly accessible and the two historical
    assays establish the basis for the formal NADH-linked terminal chemistry. Neither
    identifies which individual ADH supplied the measured forward activity.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tyrosine-degradation-iii.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001035Z-tyrosine-degradation-yeast-causal-graph
    finding_id: aldehyde-reductase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T120535Z-tyrosine-aromatic-aminotransferase-genetics-evidence-followup
    finding_id: aldehyde-reductase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-tyrosine-ehrlich-primary-aminotransferases
    finding_id: aldehyde-reductase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-tyrosol-physiological-and-enzyme-evidence
    finding_id: aldehyde-reductase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-l-tyrosine-degradation-iii-evidence-levels
    finding_id: aldehyde-reductase
  - repository: CultureBotAI/PathwayMech
    review_id: 20261218T172636Z-yeast-tyrosol-aro80-regulation
    finding_id: aldehyde-reductase
actions:
- action_id: resolve-aminotransferase
  description: Retain the resolved pair-specific Aro8 and Aro9 findings and their
    strain and acceptor qualifiers.
  finding_ids:
  - aminotransferase
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tyrosine-degradation-iii.yaml
    role: maintained pathway record
  acceptance_checks:
  - Identify primary evidence for each exact enzyme and material pair.
  - Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
  - Verify direction, cofactor, construct and compartmental scope.
- action_id: resolve-pdc-decarboxylase
  description: Identify primary para-hydroxyphenylpyruvate assays with a sequence-identified
    Pdc1, Pdc5 or Pdc6, and check the reaction products and exact enzyme preparation.
  finding_ids:
  - pdc-decarboxylase
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tyrosine-degradation-iii.yaml
    role: maintained pathway record
  acceptance_checks:
  - Identify primary evidence for each exact enzyme and material pair.
  - Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
  - Verify direction, cofactor, construct and compartmental scope.
- action_id: resolve-aldehyde-reductase
  description: Seek individually identified yeast ADH preparations measuring forward
    4-hydroxyphenylacetaldehyde reduction, tyrosol output and coenzyme use. Keep any
    native mitochondrial contribution contingent on substrate access.
  finding_ids:
  - aldehyde-reductase
  target_ids:
  - gomodel:YeastPathways_PWY3O-4108
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/l-tyrosine-degradation-iii.yaml
    role: maintained pathway record
  acceptance_checks:
  - Identify primary evidence for each exact enzyme and material pair.
  - Distinguish computational annotation, whole-cell genetics and direct enzyme assays.
  - Verify direction, cofactor, construct and compartmental scope.
limitations:
- The 1958 strain 5 and the 2021 CEN.PK-derived strains have distinct provenance from
  the S288C reference entries.
- The 1958 phenol assay counts residual aldehyde. The 1960 crystalline preparation
  has unspecified isozyme composition and its absorbance assay follows NADH. The two
  reports distinguish reverse activity by preparation.
- The 2021 Pdc1-complemented culture supports whole-cell tyrosol production in an
  engineered glucose-grown system. Its separate extract assay tested pyruvate and
  unsubstituted phenylpyruvate.
- The historical carboxylase preparation did not identify a PDC gene or report an
  aldehyde recovery for its aromatic ketoacid assay. The native contributions of the
  modeled isozymes and the mitochondrial connections remain unresolved.
- The S288C database entries identify the reference genes and proteins. The transcription,
  localization and tracer studies used different strains and constructs. The assays
  reviewed here do not establish direct ligand binding to Aro80.
- Supplemental tyrosine could dilute the double-mutant tracer. The Red Fruit assignments
  follow the published tables and figures. The tabulated mass shift is inconsistent
  with a single carbon-13 substitution and the raw spectra were not independently
  reanalyzed.
- The upstream zinc response and the metal assignments do not allocate aldehyde reduction
  among the enzymes. In the zap1 mutant, recovery of ADH3 RNA during zinc limitation
  did not restore the Adh3-HA signal to its zinc-replete level.
- The recombinant Pdc1 and Adh1 structures establish modeled contacts. They do not
  measure wild-type intracellular occupancy, kinetic rates for the pathway intermediates
  or transport between compartments.
- This scientific self-review carries no independent or human approval.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261218T172636Z-yeast-tyrosol-aro80-regulation
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The purified Adh4 preparation responded to zinc. Iron binding during zinc limitation
  remains a prediction. The changes in expression do not identify the enzyme that
  reduced the pathway aldehyde.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
