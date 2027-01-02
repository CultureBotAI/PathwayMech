# Scientific successor review of valine degradation

- Review: 20261220T064742Z-yeast-valine-transport-and-carbon-fate
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-20T06:47:38.145371Z
- Finished UTC: 2026-12-20T06:47:42.800012Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The yeast graph places valine uptake, vacuolar storage and carbon fate alongside the Ehrlich reactions. Five NADH assignments remain unresolved.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d43be58d4df23bb77e2734c4fa28136b65197f7e.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-4105 | data/pathways/valine-degradation.yaml | maintained | valine degradation |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-4105 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-4105 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/kgx | passed | True | gomodel:YeastPathways_PWY3O-4105 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-4105 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-4105 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-4105 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-4105 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-4105 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-4105 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-4105 | 8448 passed, 3 skipped, 22 warnings in 8875.89s (2:27:55) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-4105 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY3O-4105.

The yeast graph places valine uptake, vacuolar storage and carbon fate alongside the Ehrlich reactions. Five NADH assignments remain unresolved.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-4105.

Bap2 contributes to cellular uptake and Avt1 to vacuolar uptake. Separate tagged Avt3 and Avt4 preparations supported net valine release. Purified Adh2 reduced the aldehyde with NADH. Cytosolic Bat2 can supply decarboxylation. Adh6, Adh7 and Gre2 have substrate-specific NADPH evidence. The activity, localization and tracer experiments answer different questions. The model permits movement of valine and its keto acid across the mitochondrial boundary without assigning a gene to either reaction. The Pdc1, Adh1 and Adh6 coefficients count sites in specific structures. The oocyte assay supports testing Yhm2 without establishing native direction.

### Reassessment of previous findings and remaining evidence gaps

completeness: concern. Targets: gomodel:YeastPathways_PWY3O-4105.

Keep the isozyme finding open. Labeled alcohol and changes in total extract activity cannot establish the donor and compartment for individual reductases. Protein identity, metal binding and model compartment assignments supply separate constraints.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-4105.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### isozyme-aldehyde-reduction: Purified Adh2 supports forward aldehyde reduction while five isozyme assignments and native compartmental flux remain unresolved

major / open / confirmed; issue key: valine-20261212-isozyme-aldehyde-reduction.

Purified recombinant Adh2 reduced 2-methylpropanal with NADH. The JDY4 extract panel also supports an Adh2 contribution in that background. It did not assay ADH5 overexpression. The ADH1, ADH3, ADH4 and SFA1 extract comparisons leave background activity unresolved. Five individual forward assignments and the contributions of all six in native compartments remain open.

Disposition: Keep the finding open. The model permits aldehyde entry and alcohol exit for Adh3. It assigns Adh4 to a cytosolic reaction despite the mitochondrial protein annotation. Neither transfer is established in cells. The Yhm2 experiment measured amino acid accumulation in oocytes. The Adh6, Adh7 and Gre2 assays used NADPH. The metal counts cannot identify a substrate or electron donor.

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
| native | data/pathways/valine-degradation.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 233 top-level edges and 102 references. Bap2 contributes to cellular uptake and Avt1 to vacuolar uptake. Separate tagged Avt3 and Avt4 preparations supported net valine release. Purified Adh2 reduced the aldehyde with NADH. Cytosolic Bat2 can supply decarboxylation. Adh6, Adh7 and Gre2 have substrate-specific NADPH evidence. |
| predecessor | reviews/structured/20261219T005553Z-yeast-valine-bat-activity-and-zinc-response/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Keep the isozyme finding open. Labeled alcohol and changes in total extract activity cannot establish the donor and compartment for individual reductases. Protein identity, metal binding and model compartment assignments supply separate constraints. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-4105; .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/final-projection-reading.json and .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. The source mappings are unchanged. The primary and auxiliary source files are distinguished by their checksums. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-evidence-cohort-1220-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | Bap2 contributes to cellular uptake and Avt1 to vacuolar uptake. Separate tagged Avt3 and Avt4 preparations supported net valine release. Purified Adh2 reduced the aldehyde with NADH. Cytosolic Bat2 can supply decarboxylation. Adh6, Adh7 and Gre2 have substrate-specific NADPH evidence. |
| valine-label | PMID:9748245; Dickinson et al. (1998), Table I and wild-type Results on p. 25752, Fig. 1 on p. 25753, V2, K, IBOH and IA. | supports | IWD72 supplied [2-¹³C]valine gave labeled α-ketoisovalerate C2 and isobutanol C1. The weaker isoamyl alcohol C2 resonance belongs to a distinct product. The caption and Results disagree on the carbon source. |
| valine-pdc | PMID:9748245; Table I, p. 25752, Table II, p. 25754, and Fig. 4, p. 25755. Compare carbon sources and both product columns. | supports | Each single disruption strain retained two PDC genes. The pdc triple strain gave 18 µg/mL and 0.3 µg per million cells on ethanol. The pdc1 single strain used glucose, while the pdc5 and pdc6 single strains used ethanol. |
| alcohol-panel | PMID:12499363; Dickinson et al. (2003), Table I, p. 8029, Table IV, p. 8033, and first paragraph on p. 8034. | context_only | The measured product in Table IV is isoamyl alcohol from leucine. Other single amino acid results were grouped in the text. The authors could not recover a haploid defective in all six genes. The table cannot resolve an individual valine reductase or donor. |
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
| bat1-identity | Entrez:856615; S288C Gene-track_geneid, Entrezgene_type, Gene-ref_locus, Gene-ref_locus-tag and Gene-ref_db. Compare the reviewed protein record. | supports | BAT1 at YHR208W is the coding gene linked to SGD S000001251. The reviewed P38891 sequence entry identifies the same gene and protein. The experimental strain backgrounds differ. |
| bat2-identity | Entrez:853613; S288C Gene-track_geneid, Entrezgene_type, Gene-ref_locus, Gene-ref_locus-tag and Gene-ref_db. Compare the reviewed protein record. | supports | BAT2 at YJR148W is the coding gene linked to SGD S000003909. The reviewed P47176 sequence entry identifies the same gene and protein. The experimental strain backgrounds differ. |
| adh1-identity | Entrez:854068; S288C Gene-track_geneid, Entrezgene_type, Gene-ref_locus, Gene-ref_locus-tag and Gene-ref_db. Compare the reviewed protein record. | supports | ADH1 at YOL086C is the coding gene linked to SGD S000005446. The reviewed P00330 sequence entry identifies the same gene and protein. The experimental strain backgrounds differ. |
| adh3-identity | Entrez:855107; S288C Gene-track_geneid, Entrezgene_type, Gene-ref_locus, Gene-ref_locus-tag and Gene-ref_db. Compare the reviewed protein record. | supports | ADH3 at YMR083W is the coding gene linked to SGD S000004688. The reviewed P07246 sequence entry identifies the same gene and protein. The experimental strain backgrounds differ. |
| adh4-identity | Entrez:852636; S288C Gene-track_geneid, Entrezgene_type, Gene-ref_locus, Gene-ref_locus-tag and Gene-ref_db. Compare the reviewed protein record. | supports | ADH4 at YGL256W is the coding gene linked to SGD S000003225. The reviewed P10127 sequence entry identifies the same gene and protein. The experimental strain backgrounds differ. |
| leu3-identity | UniProtKB:P08638; Entry version 198, results[0], organism, genes[0] and uniProtKBCrossReferences at indices 20 and 23. | supports | Leu3 is the S288C protein at YLR451W, GeneID 851172 and SGD S000004443. The reference identity is independent of the constructs used in the laboratory measurements. |
| put3-identity | UniProtKB:P25502; Entry version 194, results[0], organism, genes[0] and uniProtKBCrossReferences at indices 19 and 22. | supports | Put3 is the S288C protein at YKL015W, GeneID 853854 and SGD S000001498. The reference identity is independent of the constructs used in the laboratory measurements. |
| gcn4-identity | UniProtKB:P03069; Entry version 246, results[0], organism, genes[0] and uniProtKBCrossReferences at indices 219 and 222. | supports | Gcn4 is the S288C protein at YEL009C, GeneID 856709 and SGD S000000735. The reference identity is independent of the constructs used in the laboratory measurements. |
| gln3-identity | UniProtKB:P18494; Entry version 200, results[0], organism, genes[0] and uniProtKBCrossReferences at indices 17 and 20. | supports | Gln3 is the S288C protein at YER040W, GeneID 856763 and SGD S000000842. The reference identity is independent of the constructs used in the laboratory measurements. |
| ure2-identity | UniProtKB:P23202; Entry version 221, results[0], organism, genes[0] and uniProtKBCrossReferences at indices 46 and 49. | supports | Ure2 is the S288C protein at YNL229C, GeneID 855492 and SGD S000005173. The reference identity is independent of the constructs used in the laboratory measurements. |
| zap1-identity | UniProtKB:P47043; Entry version 197, results[0], organism, genes[0] and uniProtKBCrossReferences at indices 17 and 20. | supports | Zap1 is the S288C protein at YJL056C, GeneID 853390 and SGD S000003592. The reference identity is independent of the constructs used in the laboratory measurements. |
| pdc1-d28a-sites | DOI:10.2210/pdb2vk1/pdb; 2VK1, _entity_poly, _entity_src_gen, _struct_ref_seq, _atom_site and _struct_conn. | supports | Each D28A Pdc1 chain has a magnesium ion beside thiamine diphosphate. Four further substitutions distinguish the polymer from S288C P06169. |
| pdc1-e477q-sites | DOI:10.2210/pdb2vk8/pdb; 2VK8, _entity_poly, _entity_src_gen, _struct_ref_seq, _atom_site and _struct_conn. | supports | The E477Q model also places magnesium next to thiamine diphosphate in all four chains. Three further differences from P06169 are present. |
| pdc1-preparations | PMID:19246454; Overall Structures, Table 1, variant provenance and coordinate deposit statement. | supports | The two recombinant variants support the cofactor contacts. The authors discuss possible thiazolium ring damage in the E477Q crystal. These structures cannot establish the wild-type response to valine breakdown products. |
| pdc-template | PMID:10651824; pp. 862–863, purification and structure refinement. | supports | For the WS34/70 preparation the authors adjusted a Pdc1 template to the density without the sequence of the source gene. |
| pdc-sample | DOI:10.2210/pdb1qpb/pdb; 1QPB, _entity_src_nat, _struct_ref, _struct_ref_seq_dif and _pdbx_nonpoly_scheme. | supports | The two chains of the brewer’s yeast enzyme are from S. pastorianus. Alignment to P06169 cannot establish the preparation as S288C Pdc1. |
| adh1-zinc-sites | DOI:10.2210/pdb4w6z/pdb; 4W6Z, _entity_src_gen, _struct_ref_seq, _atom_site and _struct_conn, chains A–D. | supports | The YEP13 yeast construct matches residues 2–348 of P00330. Zinc 401 has a trifluoroethanol contact in two chains and a Glu67 contact in the other two. Zinc 402 has four cysteine ligands in each chain. These contacts do not establish aldehyde specificity. |
| adh4-annotation | UniProtKB:P10127; Version 194, comments[3].cofactors[0–1] and note.texts[0]. | supports | Both metal annotations cite the same article. The note limits the iron proposal to a possible alternative under zinc limitation. |
| adh4-metal-comparison | PMID:3282541; Europe PMC MED record, resultList.result[0].abstractText, sentences 1–3 and final sentence. | supports | Zinc activated the purified, overexpressed yeast Adh4 preparation. Ferrous ions did not activate it. The abstract leaves metal occupancy in zinc-limited cells unresolved. |
| adh-zinc-response | PMID:17139254; pp. 5727–5733, Figs. 1–7, strain comparisons and Discussion. | supports | In zinc-limited cells Zap1 supports repression of ADH1 and ADH3 and induction of ADH4. ADH1 promoter changes and the tagged Zap1 chromatin comparison support the ZRR1 mechanism. Disrupting ZAP1 relieved repression of ADH3 RNA while Adh3-HA remained low. The paper proposes iron binding by Adh4 as one possible explanation for induction. |
| bat-growth | PMID:21267457; Tables 2 and 4, CLA1-2 and CLA31–33, glucose and valine as the nitrogen source. See also the RNA and fluorescence methods. | supports | Relative growth on valine was 100, 97, 61 and 0 percent for wild type, bat1, bat2 and the double deletion. Growth phenotypes cannot assign a compartmental flux. |
| bat-fluorescence | DOI:10.1371/journal.pone.0016099; Original PDF of PMID 21267457, pp. 5 and 7, Figs. 2A–D and 3C. | supports | Bat1-yECitrine colocalized with mitochondrial staining. Bat2-yECitrine gave diffuse fluorescence. BAT2 RNA was stronger on valine than with ammonium or glutamine. The label of 5 cannot be read as a fold change over the zero printed under ammonium. |
| bat-gfp | PMID:29850466; Table 1, Fig. 2B and microscopy methods, pp. 295 and 297–299. | supports | Full-length Bat1-yeGFP and Bat2-yeGFP in BY4741 gave mitochondrial and diffuse fluorescence, respectively. The altered targeting sequences were separate controls. |
| bat-lysine | PMID:26659116; Fig. 4A and C, p. 7. Plasmid construction, p. 16. | supports | The plasmid controls support separate BAT1 and BAT2 gene products. Substitutions at Lys219 or Lys202 impaired complementation. Some protein signals differed and the experiment did not measure PLP binding. |
| bat-fractions | PMID:8798704; pp. 24459–24463, Figs. 2–6 and Discussion. | supports | Protease protection, disruption and fractionation support soluble matrix Bat1 and a postmitochondrial Bat2 band. The cleavage position after residue 16 is inferred. The transaminase measurements concerned amino acid synthesis. The authors proposed metabolite exchange without measuring transport. |
| bat-purified | PMID:35699439; Table 2, Val substrate, wild-type rows and footnote. See construct, purification and BCAT methods. | supports | In the catabolic direction the apparent Km for valine was 0.454 mM with truncated Bat1 and 0.511 mM with full-length Bat2. PLP was supplied. The listed reagents and the supplement resolve conflicting statements about the optical signal. |
| bat-readout | DOI:10.1128/aem.00557-22.1; Supplement pp. 9, 12 and 13, Figs. S2, S5 and S6. | supports | The purified ΔN16 Bat1 and full-length Bat2 preparations are distinct from the variants. The GDH loop in Fig. S6 measures glutamate release through NADH formation. Fig. S2 illustrates a human BCAT. |
| bat-transcription | PMID:28912343; Table 1 and Figs. 2, 4–5 and 7–8, RNA, promoter substitutions and tagged regulators. The individual figures are bound in the source register. | supports | On mixed branched-chain amino acids BAT2 RNA fell from 1.0 to 0.15 in gln3Δ, despite a contrary statement in Results. Changing its GATA site lowered the signal to 0.25. Put3 also supported BAT2. Leu3 promoted BAT1, while Gcn4 contributed to BAT2 derepression on glutamine in cells lacking LEU3. Ure2 comparisons depend on strain context. |
| carrier-comparison | PMID:18682385; pp. 28445–28448 and 28452, Figs. 2, 4 and 9. Compare internal substrates with external inhibitors. | supports | The assay found little sulfate uptake with internal ketoisovalerate. The proposed ketoisovalerate exporter is marked as unknown in Fig. 9. |
| tagged-yeast-atlas | PMID:24150937; Sheet1, A, B, F, K, P, U, V and AA. Rows 15, 49, 207, 524, 614, 1041, 3519 and 4526. | supports | Pdc6 scored nuclear in all six columns despite the independent cytoplasmic annotation. Bat1 and Bat2 were below threshold in the control and scored cytosolic in three stresses. These data do not localize catalysis. |
| tag-design | DOI:10.1093/nar/gkt933; Advance access p. 1, description of the yeast GFP library. | supports | The atlas uses C-terminal GFP tags with the proteins expressed from their own promoters. |
| atlas-threshold | DOI:10.1083/jcb.201301120; pp. 847–848, image analysis and autofluorescence. | supports | The study reports manual localization calls, a condition-specific fluorescence threshold and exceptions for localized signals. A call below threshold cannot establish absence from a compartment. |
| keto-acid-assay | PMID:22904058; pp. 7539–7545, Tables 1, 3 and 5, Fig. 4 and the coupled aldehyde assay. | supports | The three PDC extracts were unsaturated with the valine keto acid. The ARO10 extract gave a fitted Km of 12 mM. Tables 1 and 5 identify IMZ030 with PDC1 and IMZ031 with PDC6. The plot caption interchanges the strains. |
| adh-genetics | PMID:12499363; Tables I and IV and p. 8034, discussion of the six-gene comparison. | supports | The table lists isoamyl alcohol from leucine. The growth limitation attributed to ADH2 repression concerns a strain with five other genes disrupted. The ADH2 single deletion is a different comparison. Neither identifies a forward activity of purified Adh2. |
| adh1-direction | PMID:8463307; Expression and Table V, pp. 7793 and 7796, Sc I and variant rows. | supports | The purified yeast Adh1 comparator measured oxidation of the alcohol with NAD⁺. Activity was measurable with isobutanol. The experiment did not measure NADH-dependent isobutyraldehyde reduction. |
| adh6-reduction | PMID:11742541; Larroy et al., pp. 165 and 168, activity methods and Table 2. | supports | With 1 mM 2-methylpropanal and 0.5 mM NADPH, purified Adh6 gave 67% of the cinnamaldehyde rate. The separate oxidation assay used NADP⁺. |
| adh7-reduction | PMID:12423374; Larroy et al., pp. 5739 and 5743–5744, activity methods and Table 2. | supports | With 1 mM 2-methylpropanal and 0.2 mM NADPH, purified Adh7 gave 63% of the cinnamaldehyde rate. The separate oxidation assay used NADP⁺. |
| gre2-substrates | PMID:20237665; Author reprint, pp. 37–38, 41–43 and 45–47, especially Table 4 and its continuation. | supports | In the NADPH screen with recombinant Gre2 the relative activities for 3-methylbutanal and 2-methylpropanal were 174% and 153% against 2,5-hexanedione. This comparison does not resolve the NADH assignments. |
| valine-extracts | DOI:10.1186/1754-6834-5-65; Fig. 6A, p. 7, Table 1, p. 11 and Adh assay, p. 14. | supports | JDY4 lacked ADH1, ADH3 and ADH5. The crude extracts retained other enzymes. The small ADH1-overexpression signal and weaker measurements remain distinct from purified Adh2 activity. |
| adh6-zinc-pair | DOI:10.2210/pdb1piw/pdb; 1PIW, _entity_poly, _entity_src_gen, _atom_site and _struct_conn, chains A and B. | supports | Both yeast Adh6 chains model the same two zinc sites. The NAP coordinate sets have different occupancies, with 0.20 at every modeled atom in H and 0.01 at nine atoms in E. |
| adh6-zinc-single | DOI:10.2210/pdb1ps0/pdb; 1PS0, _struct_ref_seq, _atom_site and _struct_conn, chain A, metalc1–metalc7. | supports | The second deposit from the same study matches all 360 residues of Q04894. It shows the same seven zinc contacts. The NAP in D is modeled at full occupancy. |
| val-model-pdc | BiGG:iMM904; #/reactions/228, #/metabolites/130, #/metabolites/657, #/metabolites/20, #/metabolites/387 / #/reactions/228, #/genes/79, #/genes/84, #/genes/88 | supports | 3MOBDC consumes one cytosolic 3-methyl-2-oxobutanoate and one proton to form one 2-methylpropanal and one CO₂. The zero lower bound excludes reverse flux in the model. The 3MOBDC rule names PDC5, PDC1 and PDC6. It repeats YGR087C in the PDC6 clause. This repetition does not determine subunit stoichiometry. The model rule omits ARO10. |
| val-model-cytosolic-nadh | BiGG:iMM904; #/reactions/93, #/metabolites/20, #/metabolites/609, #/metabolites/657, #/metabolites/847, #/metabolites/860 / #/reactions/93, #/genes/17, #/genes/18, #/genes/8, #/genes/3, #/genes/13 | supports | ALCD23xi uses one cytosolic 2-methylpropanal, NADH and proton to form one isobutanol and NAD⁺. The lower bound is zero. The permitted direction is reduction despite the dehydrogenase name. The cytosolic ALCD23xi gene rule lists ADH4, ADH5, SFA1, ADH1 and ADH2 as alternatives. It places the reaction involving YGL256W (ADH4, S000003225) in cytosol without measuring protein localization. |
| val-model-bat2 | BiGG:iMM904; #/reactions/1474, #/genes/632, #/metabolites/1204, #/metabolites/232, #/metabolites/130, #/metabolites/624 | supports | VALTA assigns reversible cytosolic transamination to YJR148W (BAT2, S000003909). The catabolic direction consumes one L-valine and one 2-oxoglutarate and yields one 3-methyl-2-oxobutanoate and one L-glutamate. |
| val-model-bat1 | BiGG:iMM904; #/reactions/1475, #/genes/634, #/metabolites/1206, #/metabolites/234, #/metabolites/134, #/metabolites/627 | supports | VALTAim assigns mitochondrial transamination to YHR208W (BAT1, S000001251). One valine plus one 2-oxoglutarate yields one keto acid and one glutamate. Unlike the cytosolic reaction, this step has a zero lower bound, permitting only the catabolic direction. |
| val-model-amino-acid | BiGG:iMM904; #/metabolites/1204, #/metabolites/1205, #/metabolites/1206, #/compartments/c, #/compartments/e, #/compartments/m | supports | The val__L entries in cytosol, extracellular space and mitochondria specify L-valine with formula C5H11NO2 and charge zero. Each cross-reference list includes CHEBI:57762. |
| val-model-keto-acid | BiGG:iMM904; #/metabolites/130, #/metabolites/134 | supports | The 3mob entries in cytosol and mitochondria both specify 3-methyl-2-oxobutanoate with formula C5H7O3 and charge −1. Both list CHEBI:11851. The two pools have distinct compartment codes. |
| val-model-aldehyde | BiGG:iMM904; #/metabolites/20, #/metabolites/22, #/metabolites/609, #/metabolites/614 | supports | The two 2mppal entries identify neutral 2-methylpropanal, CHEBI:48943. The two ibutoh entries identify isobutyl alcohol, CHEBI:46645. Each compound has the same formula, charge and InChIKey in cytosol and mitochondria. |
| val-model-matrix-nadh | BiGG:iMM904; #/reactions/94, #/genes/25, #/metabolites/22, #/metabolites/614, #/metabolites/668, #/metabolites/848, #/metabolites/862 | supports | ALCD23xim links YMR083W (ADH3, S000004688) to mitochondrial reduction. One 2-methylpropanal, one NADH and one proton yield one isobutanol and one NAD⁺ in that compartment. |
| val-model-alcohol-transfer | BiGG:iMM904; #/reactions/962, #/metabolites/609, #/metabolites/614 | supports | IBUTOHtm permits bidirectional movement of one isobutanol between cytosol and mitochondria. Its stored orientation points into mitochondria. Movement back to the cytosol requires the reverse direction. The gene rule is empty. |
| val-model-aldehyde-transfer | BiGG:iMM904; #/reactions/37, #/metabolites/20, #/metabolites/22 | supports | 2MPPALtm takes one cytosolic 2-methylpropanal to the mitochondrial pool. The model permits both directions and supplies no gene rule. This equation cannot establish permeability or identify a carrier. |
| val-model-nadph | BiGG:iMM904; #/reactions/95, #/metabolites/20, #/metabolites/609, #/metabolites/657, #/metabolites/871, #/metabolites/883 / #/reactions/95, #/genes/26, #/genes/27 | supports | In ALCD23yi one cytosolic 2-methylpropanal, one NADPH and one proton yield one isobutanol and one NADP⁺. The bounds permit reduction only. The ALCD23yi alternatives are YBR036C (CSG2) and YMR318C (ADH6). The first locus differs from YCR105W (ADH7). The model rule neither demonstrates Csg2 catalysis nor excludes Adh7 or Gre2. |
| val-model-protons | BiGG:iMM904; #/metabolites/657, #/metabolites/660, #/metabolites/668 | supports | h_c, h_e and h_m each specify H at charge +1 and list CHEBI:15378. The compartment codes distinguish cytosol, extracellular space and mitochondria. |
| val-model-uptake | BiGG:iMM904; #/reactions/1482, #/genes/366, #/genes/364, #/genes/28, #/genes/29, #/genes/24 | supports | VALt2r permits both directions. Inward movement brings one external L-valine and one H⁺ to cytosol. The model lists GAP1, AGP1, BAP3, TAT1 and BAP2 as alternatives without allocating uptake among them. |
| val-model-access | BiGG:iMM904; #/reactions/240, #/metabolites/130, #/metabolites/134 / #/reactions/1481, #/metabolites/1204, #/metabolites/1206, #/metabolites/657, #/metabolites/668 | supports | 3MOBtm is labeled mitochondrial diffusion. The stored equation takes one cytosolic 3mob to the mitochondrial pool. Bounds of −999999 and 999999 allow export in reverse. The empty gene rule and equation provide no evidence for a specific transport mechanism. VALt2m permits valine and a proton to move together between cytosol and mitochondria in either direction. This model reaction has no assigned transporter. Its one-to-one coupling is a model assumption. |
| val-direct-recovery | PMID:28115380; Fig. 5C, orange NT boxes and caption. Results, Fates of aliphatic amino acids consumed during the growth phase, paragraphs on valine. | supports | The authors estimate direct incorporation of consumed valine into protein and substantial catabolism. The NT box on the direct protein branch reads 40.0%. The text summarizes direct incorporation as 45%. The precise split remains uncertain. |
| val-diet | PMID:28115380; Materials and Methods, strain and tracers. Figs. 4C and 5A, protein valine. Results on the origin of proteinogenic amino acids. | supports | With ¹³C₅-L-valine among several nitrogen sources, the labeled share of protein valine fell during growth in EC1118. Fig. 5A labels the first and NT bars 24% and 14%. The text gives 23% and 15%. The denominator here is protein valine. |
| val-tracer | PMID:28115380; Fig. 5B, isobutanol bars. Fig. 5C, arrow to isobutanol. Orange NT entries and legend. | supports | At the end of growth (NT), Fig. 5B gives 3% enrichment for isobutanol in the valine tracer experiment. Fig. 5C assigns 15.5% of consumed valine to isobutanol. The first fraction uses all isobutanol as denominator. Neither identifies a reductase or cofactor. |
| val-tracer-branch | PMID:28115380; Fig. 5A–C and legend. Results paragraph on labeled valine, reference to Fig. 5E. | supports | Label from valine also entered protein leucine and isoamyl alcohol. The authors infer a branch from ketoisovalerate to ketoisocaproate. The text points to Fig. 5E for the alcohols, but the diagram and legend assign labeled valine to A–C and labeled leucine to D–F. |
| val-bat-location | PMID:8798704; Figs. 4–5, pp. 24461–24462, MITO and SUP panels. Compare bat1 and bat2 deletion lanes and the Fas1 and Tim44 controls. | supports | Bat1 was detected in the mitochondrial fraction of wild type and the bat2 mutant. A faster cross-reacting band persisted in the postmitochondrial supernatant of the bat1 mutant and disappeared upon BAT2 deletion. The authors report recovery in the high-speed supernatant. |
| val-bat-direction | PMID:8798704; Transaminase results, p. 24462, and Fig. 6, p. 24463, upper row, 2-ketoisovalerate and pyruvate columns. | supports | The coupled assay on mitochondria from galactose-grown yeast tested the opposite direction, formation of valine from 2-ketoisovalerate. The authors report a tenfold reduction for bat1 deletion. Pyruvate served as a comparison. The experiment did not track passage across membranes. |
| val-oac1 | PMID:18682385; Fig. 2A, p. 28447, KIV and NaCl bars, and Results, p. 28448. See Fig. 9, p. 28452. | supports | With KIV inside reconstituted Oac1 liposomes, sulfate uptake was low and comparable to the NaCl control. Fig. 9 marks the proposed KIV exporter with a question mark. |
| val-pdc1-d28a | DOI:10.2210/pdb2vk1/pdb; 2VK1 PDBx/mmCIF, _atom_site model 1. MG 601 in author chains A–D, label_asym_id F, J, N and R. / 2VK1 PDBx/mmCIF, _atom_site model 1. TPP 600 in author chains A–D, label_asym_id E, I, M and Q. | supports | The D28A model contains one MG per Pdc1 chain. Each of the four metal atoms has modeled occupancy 1.00. Each chain has one 26-atom TPP model. All 104 TPP atom records have occupancy 1.00. |
| val-pdc1-e477q | DOI:10.2210/pdb2vk8/pdb; 2VK8 PDBx/mmCIF, _atom_site model 1. MG 1565 in author chains A–D, label_asym_id F, I, L and O. / 2VK8 PDBx/mmCIF, _atom_site model 1. TPP 1564, label_asym_id E, H, K and N. C2 atom IDs 17303, 17336, 17369 and 17402. | supports | The E477Q model contains one MG per Pdc1 chain. Each of the four metal atoms has modeled occupancy 1.00. One 26-atom TPP is modeled per chain. Occupancy of C2 is 0.06, 0.05, 0.03 and 0.09 in chains A–D, respectively. The other TPP atoms have occupancy 1.00. This local difference cannot be read as loss of the entire cofactor. |
| val-adh1-sites | DOI:10.2210/pdb4w6z/pdb; 4W6Z PDBx/mmCIF, _atom_site model 1. ZN 401 and ZN 402 in author chains A–D, label_asym_id E/F, I/J, L/M and P/Q. | supports | There are eight zinc atoms at modeled occupancy 1.00 across four Adh1 chains. The coefficient counts two sites per chain. |
| val-adh6-sites-a | DOI:10.2210/pdb1piw/pdb; 1PIW PDBx/mmCIF, _atom_site model 1. ZN 1501 and ZN 1502 in author chains A and B, label_asym_id C/D and F/G. | supports | The deposited dimer contains four zinc atoms, two per modeled chain with occupancy 1.00. The variable occupancies of the dinucleotide atoms do not apply to zinc. |
| val-adh6-sites-b | DOI:10.2210/pdb1ps0/pdb; 1PS0 PDBx/mmCIF, _atom_site model 1. ZN 1501 and ZN 1502 in author chain A, label_asym_id B and C. | supports | The asymmetric unit contains one modeled Adh6 chain and two zinc atoms. Both zinc atoms have occupancy 1.00. |
| val-adh4-metals | UniProtKB:P10127; #/comments/3/cofactors/0/cofactorCrossReference, #/comments/3/cofactors/0/evidences/0, #/comments/3/note/texts/0 / #/comments/3/cofactors/1/cofactorCrossReference, #/comments/3/cofactors/1/evidences/0, #/comments/3/note/texts/0 | supports | The Zn²⁺ item names CHEBI:29105 and cites the purified Adh4 study, PMID 3282541. The note distinguishes zinc from a possible iron alternative. The Fe²⁺ item points to CHEBI:29033 and cites PMID 3282541 with ECO:0000269. The note proposes iron binding under zinc limitation. The evidence code alone does not establish that binding occurred. |
| val-bap2-gene | Entrez:852360; Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag, Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version. | supports | NCBI Gene assigns BAP2 (YBR068C, SGD S000000272) to S. cerevisiae S288C, taxon 559292. It lists transcript NM_001178416.4 and protein NP_009624.4. Its Swiss-Prot cross-reference is P38084. |
| val-bap2-protein | UniProtKB:P38084; #/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/18, #/uniProtKBCrossReferences/21, #/uniProtKBCrossReferences/3 | supports | The S288C BAP2 entry links YBR068C to GeneID 852360, SGD S000000272 and RefSeq NP_009624.4 on NM_001178416.4. The reviewed protein has 609 residues. |
| val-bap2-membrane | UniProtKB:P38084; #/comments/2/subcellularLocations/0, #/uniProtKBCrossReferences/35 / #/comments/0/texts/0, #/uniProtKBCrossReferences/36, #/uniProtKBCrossReferences/40 | supports | UniProtKB assigns Bap2 to the cell membrane as a multipass protein and cites PMID 14562095. The SGD cross-reference assigns plasma membrane GO:0005886 by direct assay. The function comment names isoleucine, leucine and valine. The amino acid transport activity is broader. The separate plasma membrane import annotation is specific to leucine. |
| val-bap2-atlas | PMID:24150937; Sheet1, row 5144, A, B, F, K, P, U, V and AA. Compare row 1. | supports | For YBR068C (BAP2), the control, Pup2-DAmP and MA3 entries are below threshold. DTT, peroxide and starvation each have a cytosol call for the C-terminal GFP reporter. These calls do not resolve a membrane or identify the active protein pool. |
| val-avt1-gene | Entrez:853457; Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag, Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version. | supports | NCBI Gene assigns AVT1 (YJR001W, SGD S000003761) to S. cerevisiae S288C, taxon 559292. It lists transcript NM_001181658.1 and protein NP_012534.1. Its Swiss-Prot cross-reference is P47082. |
| val-avt1-protein | UniProtKB:P47082; #/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/18, #/uniProtKBCrossReferences/21, #/uniProtKBCrossReferences/4 | supports | The S288C AVT1 entry links YJR001W to GeneID 853457, SGD S000003761 and RefSeq NP_012534.1 on NM_001181658.1. The reviewed protein has 602 residues. |
| val-avt1-membrane | UniProtKB:P47082; #/comments/3/subcellularLocations/0, #/uniProtKBCrossReferences/36, #/uniProtKBCrossReferences/37 / #/comments/0/texts/0, #/comments/1/reaction, #/comments/2/kineticParameters/michaelisConstants/1, #/uniProtKBCrossReferences/40 | supports | The entry assigns multipass Avt1 to the vacuolar membrane and cites PMIDs 11274162 and 25747199. Its location terms include GO:0000329 and GO:0005774. Avt1 is annotated for amino acid import into the vacuole by proton exchange. The isoleucine Km entry gives 0.8 mM and cites PMID 25747199. The RHEA:71135 cross-reference concerns histidine and sodium. It does not specify the isoleucine equation. |
| val-avt1-atlas | PMID:24150937; Sheet1, row 2073, A, B, F, K, P, U, V and AA. Compare row 1. | supports | For YJR001W (AVT1), the control, Pup2-DAmP and MA3 entries are below threshold. DTT, peroxide and starvation each have a cytosol call for the C-terminal GFP reporter. These calls do not resolve a membrane or identify the active protein pool. |
| val-avt3-gene | Entrez:853710; Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag, Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version. | supports | NCBI Gene assigns AVT3 (YKL146W, SGD S000001629) to S. cerevisiae S288C, taxon 559292. It lists transcript NM_001179712.1 and protein NP_012776.1. Its Swiss-Prot cross-reference is P36062. |
| val-avt3-protein | UniProtKB:P36062; #/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/17, #/uniProtKBCrossReferences/20, #/uniProtKBCrossReferences/4 | supports | The S288C AVT3 entry links YKL146W to GeneID 853710, SGD S000001629 and RefSeq NP_012776.1 on NM_001179712.1. The reviewed protein has 692 residues. |
| val-avt3-membrane | UniProtKB:P36062; #/comments/2/subcellularLocations/0, #/uniProtKBCrossReferences/33, #/uniProtKBCrossReferences/34 / #/comments/0/texts/0, #/uniProtKBCrossReferences/36, #/uniProtKBCrossReferences/38 | supports | The reviewed Avt3 entry cites PMID 11274162 for the vacuolar membrane assignment. SGD assigns the fungal vacuole membrane by mutant phenotype. GO:0005774 uses a phylogenetic inference. The Avt3 function comment lists leucine and isoleucine among large neutral amino acids leaving the vacuole. Valine is not listed there. The SGD annotations for isoleucine transport and general vacuolar amino acid release both use mutant phenotypes. |
| val-avt3-atlas | PMID:24150937; Sheet1, row 3002, A, B, F, K, P, U, V and AA. Compare row 1. | supports | For YKL146W (AVT3), the control, Pup2-DAmP and MA3 entries are below threshold. DTT, peroxide and starvation each have a cytosol call for the C-terminal GFP reporter. These calls do not resolve a membrane or identify the active protein pool. |
| val-avt4-gene | Entrez:855622; Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag, Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version. | supports | NCBI Gene assigns AVT4 (YNL101W, SGD S000005045) to S. cerevisiae S288C, taxon 559292. It lists transcript NM_001182939.1 and protein NP_014298.1. Its Swiss-Prot cross-reference is P50944. |
| val-avt4-protein | UniProtKB:P50944; #/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/17, #/uniProtKBCrossReferences/20, #/uniProtKBCrossReferences/4 | supports | The S288C AVT4 entry links YNL101W to GeneID 855622, SGD S000005045 and RefSeq NP_014298.1 on NM_001182939.1. The reviewed protein has 713 residues. |
| val-avt4-membrane | UniProtKB:P50944; #/comments/1/subcellularLocations/0, #/uniProtKBCrossReferences/33, #/uniProtKBCrossReferences/34 / #/comments/0/texts/0, #/uniProtKBCrossReferences/37, #/uniProtKBCrossReferences/39 | supports | The reviewed Avt4 entry cites PMID 11274162 for the vacuolar membrane assignment. SGD assigns the fungal vacuole membrane by mutant phenotype. GO:0005774 uses a phylogenetic inference. The Avt4 function comment lists leucine and isoleucine among large neutral amino acids leaving the vacuole. Valine is not listed there. The SGD annotations for isoleucine transport and general vacuolar amino acid release both use mutant phenotypes. |
| val-avt4-atlas | PMID:24150937; Sheet1, row 2687, A, B, F, K, P, U, V and AA. Compare row 1. | supports | For YNL101W (AVT4), the control, Pup2-DAmP and MA3 entries are below threshold. DTT, peroxide and starvation each have a cytosol call for the C-terminal GFP reporter. These calls do not resolve a membrane or identify the active protein pool. |
| val-avt4-contact | UniProtKB:P50944; #/uniProtKBCrossReferences/35 | supports | SGD also assigns Avt4 to a vacuole–mitochondrion contact site by direct assay. This location supplies no substrate assignment for transport across a mitochondrial membrane. |
| val-atg22-amount | PMID:17021250; Fig. 5A–C, numerical table in B and legend. Strain order SEY6210, ZFY6, ZFY20 and ZFY22. | supports | For wild type, atg22Δ, avt3Δ avt4Δ and the triple mutant, vacuolar valine values were 22.81, 23.74, 22.86 and 23.25 nmol per 10⁸ cells. The authors normalized to the highest arginine value across three experiments. The assay measures a pool size. |
| val-atg22-limit | PMID:17021250; Discussion, paragraph beginning with the biochemical analysis of Atg22. | supports | The authors report that they could not measure amino acid efflux from radiolabeled vacuoles. Their proposed role for Atg22 in leucine release rests on accumulation and phenotypes. The near-constant valine values in Fig. 5B do not establish an Atg22 assignment for valine. |
| val-yhm2-gene | Entrez:855282; Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag, Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version. | supports | NCBI Gene assigns YHM2 (YMR241W, SGD S000004854) to S. cerevisiae S288C, taxon 559292. It lists transcript NM_001182748.1 and protein NP_013968.1. Its Swiss-Prot cross-reference is Q04013. |
| val-yhm2-protein | UniProtKB:Q04013; #/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/17, #/uniProtKBCrossReferences/20, #/uniProtKBCrossReferences/3 | supports | The S288C YHM2 entry links YMR241W to GeneID 855282, SGD S000004854 and RefSeq NP_013968.1 on NM_001182748.1. The reviewed protein has 314 residues. |
| val-yhm2-membrane | UniProtKB:Q04013; #/comments/3/subcellularLocations/0, #/uniProtKBCrossReferences/32, #/uniProtKBCrossReferences/34 / #/comments/0/texts/0, #/uniProtKBCrossReferences/35 | supports | The multipass inner membrane assignment for Yhm2 includes experimental evidence. GO:0005743 is the inner membrane. GO:0005739 identifies the organelle. The reviewed function and the SGD assignment of GO:0180056 identify a citrate and 2-oxoglutarate antiporter. The annotation does not assign branched-chain amino acid transport. |
| val-yhm2-atlas | PMID:24150937; Sheet1, row 424, A, B, F, K, P, U, V and AA. Compare row 1. | supports | The atlas identifies YMR241W as YHM2. All six columns, including control, score Yhm2-GFP in mitochondria. This assay cannot resolve the inner membrane or substrate access. |
| val-yhm2-citrate | PMID:20371607; Results and Fig. 2A, labeled citrate and oxoglutarate uptake into reconstituted proteoliposomes. | supports | Reconstituted Yhm2 supported exchange of citrate and oxoglutarate, with negligible uptake in the absence of internal substrate. The experiment concerns those organic acids. It does not establish a coupling partner for the later amino acid signal. |
| val-atlas-score | DOI:10.1083/jcb.201301120; Image analysis, p. 847, and Detection of autofluorescence, p. 848. | supports | The authors manually classified localization. They used a condition-specific threshold based on the untagged mean plus 2.58 standard deviations and describe exceptions for localized signals other than cytosolic or ambiguous calls. |
| val-permease-equation | BiGG:VALt2r; #/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction / #/bigg_id, #/old_identifiers, #/metabolites | supports | VALt2r balances one extracellular L-valine and one extracellular proton against one of each in the cytosol. Its model list includes iMM904 for S288C. VALt6 is an old identifier of VALt2r. The issued reaction uses extracellular and cytosolic pools. That historical name supplies no evidence for a vacuolar valine reaction. |
| val-bap2-loss | PMID:7495881; Europe PMC MED, #/resultList/result/0/abstractText, opening screen and uptake assay design. / Europe PMC MED, #/resultList/result/0/abstractText, comparison after BAP2 deletion. | supports | The screen used an isoleucine-dependent ilv1 cha1 strain. Subsequent uptake comparisons used a background lacking the general amino acid permease. The authors describe a chromosome II open reading frame of 609 codons. Deleting BAP2 decreased uptake of leucine, isoleucine and valine by 25–50% across the three substrates. The abstract does not separate the three percentages. Uptake of eight other amino acids was unchanged or slightly higher. |
| val-bap2-copy | PMID:7495881; Europe PMC MED, #/resultList/result/0/abstractText, last two sentences on gene dosage and the altered C terminus. | supports | An extra intact copy increased leucine uptake by 50% and increased valine and isoleucine uptake by smaller amounts. The larger response involved replacement of the last 29 codons of the plasmid copy. It is a distinct construct and cannot set the rate for the reference protein. |
| val-bap2-reporter | PMID:8606179; Europe PMC MED, #/resultList/result/0/abstractText, BAP2 reporter and leucine response. | supports | In ammonium medium, 0.2 mM leucine increased the BAP2-lacZ reporter signal about twentyfold. At 10 µM the reported increase was fivefold. The authors saw no induction with proline as nitrogen source. The proposed Gcn4 and Leu3 sites were dispensable for this reporter response. |
| val-bap2-residual | PMID:8606179; Europe PMC MED, #/resultList/result/0/abstractText, last three sentences on uptake and the double mutant. | supports | The increase in branched-chain amino acid uptake after leucine exposure persisted in a strain lacking both GAP1 and BAP2. The paper infers an additional inducible uptake route. This comparison does not specify its protein or resolve rates for individual substrates. |
| val-bap2-competition | PMID:24699373; Europe PMC MED, #/resultList/result/0/abstractText, Bap2 uptake inhibition ranking. | supports | Valine inhibited Bap2-mediated leucine import less strongly than methionine and tyrosine but more strongly than tryptophan. The substrate monitored was leucine. An inhibition ranking cannot establish a valine transport rate. |
| val-transport-go | GO:0005304; #/terms/GO:0005304/fields | supports | The GO definition specifies movement of L-valine across a membrane. This term leaves both the mechanism and the identity of any exchanged solute open. |
| val-carrier-host | NCBITaxon:8355; #/terms/NCBITaxon:8355/fields | supports | Taxon 8355 identifies Xenopus laevis, the African clawed frog. The oocyte host is distinct from the organism that supplies the yeast transporter gene. |
| val-carrier-prep | PMID:41683871; Table 1, Yhm2. Results, uptake of labeled amino acids. Fig. 3 legend. | supports | The yeast Yhm2 construct corresponds to YMR241W. The experiment compared Xenopus laevis oocytes expressing individual carriers with GFP controls. The LC-MS signal from the labeled Pichia extract was normalized to the mean of GFP controls. Each of four replicates used three to six oocytes. |
| val-carrier-result | PMID:41683871; Results on the ¹³C-labeled extract, Fig. 3, Yhm2 boxplots, and Fig. 4B, Yhm2 column. | supports | The authors report a 7.91-fold valine signal with Yhm2. Fig. 3 marks the valine row with two stars. The corresponding Fig. 4B cell appears in the salmon category. Both indicate a difference from the control. The exact significance threshold is uncertain. |
| val-carrier-limit | PMID:41683871; Fig. 3 caption, LC-MS analysis and Discussion of oocyte uptake. | supports | The plotted response measures accumulation in oocytes exposed to a mixture. The caption names both a Welch test and ANOVA. This comparison does not demonstrate transport by isolated protein, identify a counter-substrate or establish the direction in the native yeast organelle. |
| val-aldehyde-transfer | BiGG:2MPPALtm; #/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction | supports | 2MPPALtm has a cytosolic reactant and a mitochondrial product. Each side contains one 2-methylpropanal. The model list includes S. cerevisiae S288C. |
| val-alcohol-transfer | BiGG:IBUTOHtm; #/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction | supports | IBUTOHtm has one cytosolic isobutanol on the left and one mitochondrial molecule on the right. Return to the cytosol uses the reverse direction. |
| val-storage-balance | RHEA:73291; RHEA:73293, substrates 73291_R, products 73291_L. Participant_73291 records, contains1, location and Compound_1223 and Compound_3249. | supports | The reverse orientation moves one L-valine from out to in concurrent with one proton moving from in to out. The RDF maps the two compounds to CHEBI:57762 and CHEBI:15378. This is the formal antiport option. The equation alone gives no yeast specificity. |
| val-release-balance | RHEA:29703; RHEA:29704, substrates 29703_L and products 29703_R. Participant_29703 records, contains1, location and Compound_1223. | supports | The forward orientation transfers one L-valine from in to out. Both sides point to CHEBI:57762. No proton term is specified. This representation omits coupling and cannot rule it out. |
| val-avt1-background | DOI:10.1080/09168451.2014.998621; Table of strains and Fig. 2. Indexed lines 288–299, 352–366 and 535–543. | supports | The uptake comparisons used STY3828 lacking AVT3 and AVT4 and STY4109 additionally lacking AVT1. Both derive from STY3807 in the X2180-1B background. The Fig. 2 caption reports means and SD from three independent experiments. |
| val-avt1-location | DOI:10.1080/09168451.2014.998621; Fig. 1C and localization paragraph, pp. 783–784. Indexed lines 389–394 continued at 328–329. | supports | In cells lacking AVT1, AVT3 and AVT4, a GFP fusion to the amino terminus of Avt1 under the ADH promoter overlapped FM4-64 at the vacuolar membrane. This fusion and the proteins assayed in vesicles are separate comparisons. |
| val-avt1-pools | DOI:10.1080/09168451.2014.998621; Fig. 7A, indexed lines 668–679 and 817–822. | supports | In YPD, the vacuolar amounts of both leucine and valine rose in the avt3Δ avt4Δ double mutant and fell on additional loss of AVT1. The comparison joins the effects of two exporters and does not measure unidirectional rates. |
| val-avt1-dosage | DOI:10.1080/09168451.2014.998621; Fig. 7B, indexed lines 688–697 and 817–822. | supports | In SD plus Cas, additional AVT1 expression increased both vacuolar leucine and valine in wild type and in the avt3Δ avt4Δ background compared with their respective vector controls. |
| val-avt1-import | DOI:10.1080/09168451.2014.998621; Results on uptake and Fig. 2, valine, indexed lines 352–366 and 535–543. | supports | Vacuolar vesicles from the avt3Δ avt4Δ background showed ATP-dependent valine uptake. This activity was lost in the avt1Δ avt3Δ avt4Δ background. This is an uptake measurement, distinct from the competition comparison in Fig. 6. |
| val-avt1-competition | DOI:10.1080/09168451.2014.998621; Fig. 6 and Results on inhibition, indexed lines 601–605, 632–644 and 732–737. | supports | Leucine and valine each moderately inhibited isoleucine uptake. Neither inhibitor was the transported tracer. The inhibition constant reported for histidine cannot be assigned to either branched-chain amino acid. |
| val-avt1-exchange | PMID:25747199; Europe PMC MED, #/resultList/result/0/abstractText, exporter mutant, ATP dependence and acidification. | supports | Adding an AVT1 deletion to an exporter mutant abolished ATP-dependent vesicle uptake of isoleucine and histidine. These two substrates also reduced acidification in an Avt1-dependent comparison. The authors infer proton exchange for vacuolar uptake. |
| val-avt1-gradient | DOI:10.1080/09168451.2014.998621; Fig. 5 and Results on quinacrine, indexed lines 589–599 and 627–631. | supports | Isoleucine relieved ATP-dependent quinacrine quenching more strongly in vesicles with additional Avt1 than in the vector comparison. This supports proton exchange with isoleucine. It supplies no proton count for valine. |
| val-avt34-scope | PMID:11274162; Europe PMC MED, #/resultList/result/0/abstractText, efflux assignments for Avt3, Avt4 and Avt6. | supports | The authors associate Avt3 and Avt4 with release of tyrosine and other large neutral amino acids. The abstract names leucine in the Avt1 uptake list. It assigns aspartate and glutamate efflux to Avt6. |
| val-avt34-background | DOI:10.1080/09168451.2014.910095; Materials and methods, Table 1 and Fig. 2 legend. Indexed lines 74–76, 83, 101–105 and 267. | supports | The double mutant STY3828 lacks AVT3 and AVT4 and derives from X2180-1B via STY3807. The study compared empty vector with separate plasmids expressing N-terminal GFP fusions to Avt3 or Avt4 from the GPD promoter. |
| val-avt34-localization | DOI:10.1080/09168451.2014.910095; Fig. 1A–B and accompanying Results on the vacuolar fraction. Indexed lines 147–151. | supports | The authors localized both GFP fusions to the vacuolar membrane. Each reduced neutral amino acid levels in the double mutant. The paper gives no blot image for the estimates of overproduction relative to the native promoters. |
| val-avt34-release | DOI:10.1080/09168451.2014.910095; Fig. 2, Val, and Results on net efflux. Indexed lines 152–155 and 267. | supports | Retained valine label increased with ATP in preloaded double-mutant vesicles carrying the vector. It fell rapidly with ATP in separate GFP-Avt3 and GFP-Avt4 preparations. The rapid fall was absent without ATP. The three comparisons used circles, triangles and squares, respectively, with means and SD from three experiments. |
| val-avt34-limits | DOI:10.1080/09168451.2014.910095; Figs. 2 and 3, Results on efflux. Indexed lines 152–156 and 267. | supports | The release assay covered alanine, valine and proline. It did not test leucine. The protonophore and V-ATPase inhibitor comparison in Fig. 3 used alanine. The authors propose symport but do not measure a proton ratio for valine. |
| val-vacuole-fraction | PMID:22972345; Table 1 and footnotes, p. 120372-2, BY4741. See text on p. 120372-1. | supports | The vacuolar fraction contained 14.9% of whole-cell valine. The estimated concentrations were 3.59 mM in the vacuole and 3.95 mM in cytosol. The calculation assumes that vacuoles occupy about a quarter of the cell volume. |
| val-vma-pool | PMID:22972345; Table 2, Val row, p. 120372-2. The BY4741 comparison reuses Table 1 data. | supports | Vacuolar valine amounts in wild type and the vma1Δ strain were 13.0 ± 1.2 and 27.7 ± 1.4 nmol per 5 × 10⁸ cells, respectively. These are means and SD of three experiments. Loss of V-ATPase activity changes several pools and cannot identify one transporter. |
| val-vesicles | PMID:22972345; Fig. 1, Val panel, and legend on p. 120372-3. | supports | Preloaded X2180-1B wild-type vacuolar vesicles supplied the valine panel. The authors used the avt1Δ strain STY3827 only for isoleucine. Retained radiolabel was normalized to the starting amount. The three independent experiments report means and SD. |
| val-release | PMID:22972345; Fig. 1, Val panel, 4 min. Open and filled circles and open triangles. | supports | About 45% of preloaded valine label remained with ATP versus roughly 75% without ATP. With ATP and the protonophore CCCP, retention was around 70%. These values are approximate readings from the plot. The authors attribute net release to a gradient-dependent process. |
| val-val-matrix-transfer | BiGG:VALt2m; #/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction | supports | VALt2m places one L-valine and one proton on each side of the mitochondrial boundary. In the forward direction both move into mitochondria. |
| val-keto-transfer | BiGG:3MOBtm; #/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction | supports | 3MOBtm specifies one cytosolic 3-methyl-2-oxobutanoate on the left and one mitochondrial molecule on the right. Export uses the reverse direction. |
| val-pdc1-crystal-source | PMID:19246454; Results, Overall Structures, Table 1, acknowledgments and coordinate deposit statement. | supports | The D28A and E477Q Pdc1 models each have one thiamine diphosphate and one Mg²⁺ per modeled subunit. The authors discuss possible damage to the E477Q thiazolium ring. The crystal models do not measure cofactor occupancy in wild-type cells. |
| val-adh4-metal-assay | PMID:3282541; resultList.result[0].abstractText, first two sentences and final sentence. | supports | The authors purified Adh4 after multicopy ADH4 expression in S. cerevisiae. Zinc activated the enzyme. Ferrous ions did not activate it in that experiment. |
| val-adh4-iron-proposal | PMID:17139254; Discussion, p. 5733, left column, paragraph discussing Adh4 and iron. | supports | The authors distinguish the earlier purified zinc-containing enzyme from a proposed alternative in cells grown with limited zinc. They describe iron binding in the latter condition as one of several explanations for ADH4 induction. |
| val-atlas-construct | DOI:10.1093/nar/gkt933; Advance access p. 1, Introduction, right column, GFP library paragraph. | supports | The atlas used a yeast collection expressing proteins under their natural promoters with GFP at the C terminus. |
| val-model-version | https://bigg.ucsd.edu/api/v2/database_version; BiGG Models version response, bigg_models_version, api_version and last_updated. | supports | The database reports version 1.6.0, API v2, last updated 2019-10-31. The signed metabolite entries in five universal reactions agree with iMM904 for S288C. The individual model bounds determine which directions are available. |
| val-sekito-abstract | PMID:25036121; Europe PMC MED, resultList.result[0].abstractText, final two sentences. | supports | The abstract distinguishes effects on basic amino acid pools from vesicle release of neutral amino acids dependent on Avt3 or Avt4. The substrate list and construct details come from the indexed text of the same study. |
| val-image-2006-5 | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/5d3c/1679675/730b54c90e7c/zmk0120678730005.jpg; Yang et al., PMC1679675, Fig. 5B. Leu, Val and Arg rows across the four strain columns. | supports | The table shows larger vacuolar leucine amounts across the four genotypes, with a much smaller change in valine. Values in the Arg row are identical after normalization. The graph cannot use these amounts as individual efflux rates. |
| val-image-2017-4 | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/efb4/5311416/354d8d683201/zam9991176920004.jpg; Crépin et al., PMC5311416, Fig. 4A and C. Compare Fig. 5 and the growth-stage legend. | supports | The fraction of labeled amino acid in protein depends on both amino acid identity and growth stage. This denominator differs from consumed substrate in the fate diagrams. |
| val-image-2017-5a | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/efb4/5311416/ad4d43604064/zam999117692005a.jpg; Crépin et al., PMC5311416, Fig. 5A–C, orange NT marks and labeled valine diagram. | supports | Valine label appears in protein valine, protein leucine, isobutanol and isoamyl alcohol. Panel B gives 3% for isobutanol enrichment and panel C assigns 15.5% of consumed valine to isobutanol. |
| val-image-2017-5b | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/efb4/5311416/624310ba4676/zam999117692005b.jpg; Crépin et al., PMC5311416, Fig. 5D–F, orange NT marks and leucine diagram. | supports | The labeled leucine experiment occupies the second part of the figure. At the end of growth 19% of protein leucine was labeled. The authors assign 77.3% of consumed leucine to protein and 21.5% to isoamyl alcohol. The labeled fraction of the alcohol is 2%. |
| val-image-2026-3 | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4bcb/12897880/06c44e635384/ijms-27-01450-g003.jpg; PMC12897880, Fig. 3, Yhm2 boxplots and significance marks. | supports | The leucine row has one star and the valine row has two. The caption concerns normalized uptake in oocytes and does not identify exchange substrates or a transport direction in yeast. |
| val-image-2026-4b | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4bcb/12897880/b99107d8ff50/ijms-27-01450-g004b.jpg; PMC12897880, Fig. 4B, Yhm2 column and legend. | supports | The heatmap also marks the two Yhm2 comparisons. The valine cell appears salmon, so the two figures should not be combined into a single precise significance threshold. |
| val-rhea-orientation | https://ftp.expasy.org/databases/rhea/tsv/rhea-directions.tsv; Rhea release 142 directions table, master 73291 right-to-left column and master 29703 left-to-right column. | supports | The table identifies 73293 as the reverse of the displayed antiport equation and 29704 as the forward transfer without explicit coupling. The yeast vesicle data supply the vacuole interpretation. |

## Limits And Additional Notes

- The recombinant yeast Adh2 donor strain and complete insert equivalence to S288C were unspecified. The JDY4 assay used a CEN.PK2-1C coding region and reports specific activity per mg total crude-extract protein.
- Neither forward assay directly quantified isobutanol or proton stoichiometry in the kinetic reaction mixtures. Table 3 gives fitted parameters with an unspecified error measure. Brat et al. state at least triplicate enzyme assays. Figure 6 gives no empty-vector baseline or definition of its error bars.
- The five remaining NADH isozyme assignments and native compartmental flux remain open. Historical enzyme preparations have unassigned gene products. Wild-type Adh1 alcohol oxidation and the two separate Adh6/7 NADPH assays have different direction or cofactor constraints.
- The two 2002 studies were read as complete article reprints in the Larroy dissertation. The visual checks covered Tables 2 and 3 of each reprint. The source hashes identify the dissertation PDF.
- FY834alpha Adh6 to S288C Q04894 is a gene-product join. Complete experimental insert/reference sequence equivalence was not independently established for either preparation.
- GO:0008106 is broad. The graph restricts it to the stated substrate/cofactor assay context and does not claim activity on every possible substrate or an issued exact NADPH Rhea equation.
- The Adh7 zinc assignment relies on similarity. The 1PIW and 1PS0 coordinate files directly show two modeled zinc sites per Adh6 chain. These structures do not measure zinc occupancy in the separate 2002 assay preparation.
- The unchanged transaminase, decarboxylase, mitochondrial transport, strain and source-access limits retain the complete predecessor reading scope.
- The recombinant Gre2 screen gives a single relative activity at 15 mM 2-methylpropanal. It reports no aldehyde-specific Km, error estimate, substrate-free blank or direct isobutanol measurement for this row. The yeast DNA donor strain is unspecified in the cloning paragraph.
- The 1998 Results identify glucose for the tracer experiment while the Fig. 1 caption names ethanol. The isotope assignments agree. Table II explicitly lists the carbon source separately for each reported strain.
- The localization studies used endogenous proteins, targeted fusions and a GFP collection under different conditions. A below-threshold control cannot establish redistribution. Tagged Pdc6 scored nuclear in all six atlas columns despite the cytoplasmic annotation.
- The mixed nitrogen experiment cannot identify an individual amino acid as the signal for every regulator. Some promoter effects are indirect. The Lys substitutions and PLP-supplemented activity assays do not determine PLP occupancy.
- The upstream zinc response and the metal assignments do not allocate aldehyde reduction among the enzymes. In the zap1 mutant, recovery of ADH3 RNA during zinc limitation did not restore the Adh3-HA signal to its zinc-replete level.
- The recombinant Pdc1 and Adh1 structures establish modeled contacts. They do not measure wild-type intracellular occupancy, kinetic rates for the pathway intermediates or transport between compartments.
- S288C identifies the reference proteins. The X2180-1B, SEY6210, BY4741, EC1118 and IWD72 comparisons address different preparations and conditions. Bap2 uptake, reporter induction and the early Avt substrate lists were checked at abstract level.
- For Tone et al. and Sekito et al., the indexed publisher text gave methods, results and captions. The publisher PDFs could not be inspected visually. Each record of an abstract and an associated extract represents a single study. The N-terminal transporter fusions and C-terminal atlas reporters have different contexts.
- The Yhm2 screen measures accumulation in oocytes. The comparison with reconstituted citrate exchange leaves amino acid direction, exchange and physiological relevance in yeast unresolved. The iMM904 assignment of YBR036C in the NADPH reaction identifies CSG2. It cannot establish turnover by that protein or substitute for the assays of Adh7 and Gre2.
- Ion counts balance equations or identify modeled sites. The transport experiments did not establish the six added proton roles at the stated ratios. The graph treats each transfer between transport and metabolism as conditional.
- The wild-type valine retention estimates are approximate readings of a published plot. The individual Avt3 and Avt4 comparisons used tagged proteins. The Rhea equations represent the antiport hypothesis for uptake and net valine movement for release. Neither equation establishes a yeast carrier or excludes additional coupling.
- At the end of growth in EC1118, 15.5% uses consumed valine as denominator and 3% uses all isobutanol. Figure 5 and the text differ on protein incorporation. The underlying supplemental tables were unavailable. The heatmap and boxplots in the Yhm2 study do not provide a consistent significance threshold for valine.
- Separate vesicle experiments show net valine release with either GFP-Avt3 or GFP-Avt4. The assays do not determine a proton ratio or identify the mitochondrial symporter. Adh2 has forward evidence. The other five NADH assignments remain open.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T064742Z-yeast-valine-transport-and-carbon-fate
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of valine degradation
started_at: '2026-12-20T06:47:38.145371Z'
finished_at: '2026-12-20T06:47:42.800012Z'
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
summary: The yeast graph places valine uptake, vacuolar storage and carbon fate alongside
  the Ehrlich reactions. Five NADH assignments remain unresolved.
source:
  git_revision: d43be58d4df23bb77e2734c4fa28136b65197f7e
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 383117d93bf94eb5d99515bfd5ab2d6b5bd545243c2522bc32c87d148821b68b
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 3a9d9d2974346429be8d29f00a4943babd033714ef8045e2af7f996dfe43b42f
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: bc1f8e7983457f99581055892e9512f26544fa34786f972207cfde29a4c7d935
    role: context
  - path: data/pathways/valine-degradation.yaml
    sha256: f9d757645244277d346166f6407f0031b06ec0e5b8ed0d6cde1ced9771122c60
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-evidence-cohort-1220-application.json
    sha256: 8dd572bc34606a744d042302d941f459822e375b3062a409fd2669ac90398245
    role: context
  - path: reviews/structured/20261219T005553Z-yeast-valine-bat-activity-and-zinc-response/review.yaml
    sha256: 05ddbc8eec4bc45949da8d8bde06fa9cb43ef52ce1cba5e4707500e3e15cb2f0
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
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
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
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4105
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4105
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4105
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4105
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4105
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4105
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4105
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4105
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4105
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 8875.89s (2:27:55)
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
  accessed_at: '2026-12-20T06:47:42.800012Z'
  support: supports
  snapshot_sha256: f9d757645244277d346166f6407f0031b06ec0e5b8ed0d6cde1ced9771122c60
  summary: The record has 233 top-level edges and 102 references. Bap2 contributes
    to cellular uptake and Avt1 to vacuolar uptake. Separate tagged Avt3 and Avt4
    preparations supported net valine release. Purified Adh2 reduced the aldehyde
    with NADH. Cytosolic Bat2 can supply decarboxylation. Adh6, Adh7 and Gre2 have
    substrate-specific NADPH evidence.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261219T005553Z-yeast-valine-bat-activity-and-zinc-response/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-20T06:47:42.800012Z'
  support: context_only
  snapshot_sha256: 05ddbc8eec4bc45949da8d8bde06fa9cb43ef52ce1cba5e4707500e3e15cb2f0
  summary: Keep the isozyme finding open. Labeled alcohol and changes in total extract
    activity cannot establish the donor and compartment for individual reductases.
    Protein identity, metal binding and model compartment assignments supply separate
    constraints.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-4105
  locator: .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/microbial-evidence-cohort-1220/final-output-checks.json
  accessed_at: '2026-12-20T06:47:42.800012Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. The source mappings are unchanged. The primary and auxiliary source files
    are distinguished by their checksums.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/microbial-evidence-cohort-1220-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings, implementation scope and source-access limits.
  accessed_at: '2026-12-20T06:47:42.800012Z'
  support: supports
  snapshot_sha256: 8dd572bc34606a744d042302d941f459822e375b3062a409fd2669ac90398245
  summary: Bap2 contributes to cellular uptake and Avt1 to vacuolar uptake. Separate
    tagged Avt3 and Avt4 preparations supported net valine release. Purified Adh2
    reduced the aldehyde with NADH. Cytosolic Bat2 can supply decarboxylation. Adh6,
    Adh7 and Gre2 have substrate-specific NADPH evidence.
- evidence_id: valine-label
  kind: primary_source
  reference: PMID:9748245
  locator: Dickinson et al. (1998), Table I and wild-type Results on p. 25752, Fig.
    1 on p. 25753, V2, K, IBOH and IA.
  snapshot_sha256: a4dbd45e922d18310079bc8298f9979fb09306b6d0f323bb20ae60c80a388004
  summary: IWD72 supplied [2-¹³C]valine gave labeled α-ketoisovalerate C2 and isobutanol
    C1. The weaker isoamyl alcohol C2 resonance belongs to a distinct product. The
    caption and Results disagree on the carbon source.
  accessed_at: '2026-12-17T09:33:11.251621Z'
  support: supports
- evidence_id: valine-pdc
  kind: primary_source
  reference: PMID:9748245
  locator: Table I, p. 25752, Table II, p. 25754, and Fig. 4, p. 25755. Compare carbon
    sources and both product columns.
  snapshot_sha256: a4dbd45e922d18310079bc8298f9979fb09306b6d0f323bb20ae60c80a388004
  summary: Each single disruption strain retained two PDC genes. The pdc triple strain
    gave 18 µg/mL and 0.3 µg per million cells on ethanol. The pdc1 single strain
    used glucose, while the pdc5 and pdc6 single strains used ethanol.
  accessed_at: '2026-12-17T09:33:11.251621Z'
  support: supports
- evidence_id: alcohol-panel
  kind: primary_source
  reference: PMID:12499363
  locator: Dickinson et al. (2003), Table I, p. 8029, Table IV, p. 8033, and first
    paragraph on p. 8034.
  snapshot_sha256: b6eec732ccb9d79d674fd56319e2afbee91888ffcd84e9693c422a747f304148
  summary: The measured product in Table IV is isoamyl alcohol from leucine. Other
    single amino acid results were grouped in the text. The authors could not recover
    a haploid defective in all six genes. The table cannot resolve an individual valine
    reductase or donor.
  accessed_at: '2026-12-17T09:33:11.251621Z'
  support: context_only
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
- evidence_id: bat1-identity
  kind: database
  reference: Entrez:856615
  locator: S288C Gene-track_geneid, Entrezgene_type, Gene-ref_locus, Gene-ref_locus-tag
    and Gene-ref_db. Compare the reviewed protein record.
  snapshot_sha256: b75363fb087dc5b28c1090ada0a2449c31d3af42a9abfdd2ae89ab681ffeeb23
  support: supports
  summary: BAT1 at YHR208W is the coding gene linked to SGD S000001251. The reviewed
    P38891 sequence entry identifies the same gene and protein. The experimental strain
    backgrounds differ.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: bat2-identity
  kind: database
  reference: Entrez:853613
  locator: S288C Gene-track_geneid, Entrezgene_type, Gene-ref_locus, Gene-ref_locus-tag
    and Gene-ref_db. Compare the reviewed protein record.
  snapshot_sha256: c8e596d207271195beb0a34c6642a8389bbee0dca2293c0fd84bbfc474b688a0
  support: supports
  summary: BAT2 at YJR148W is the coding gene linked to SGD S000003909. The reviewed
    P47176 sequence entry identifies the same gene and protein. The experimental strain
    backgrounds differ.
  accessed_at: '2026-12-19T00:55:53.546063Z'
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
- evidence_id: leu3-identity
  kind: database
  reference: UniProtKB:P08638
  locator: Entry version 198, results[0], organism, genes[0] and uniProtKBCrossReferences
    at indices 20 and 23.
  snapshot_sha256: 4f0af6a58fa713deb572100097b551ee1c4640885dfc9816b0a01fd23deb280c
  support: supports
  summary: Leu3 is the S288C protein at YLR451W, GeneID 851172 and SGD S000004443.
    The reference identity is independent of the constructs used in the laboratory
    measurements.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: put3-identity
  kind: database
  reference: UniProtKB:P25502
  locator: Entry version 194, results[0], organism, genes[0] and uniProtKBCrossReferences
    at indices 19 and 22.
  snapshot_sha256: a7570522bdc51f1a8e6e5dd997d55c75ba27fe21b8795c7c1f7115f425353fec
  support: supports
  summary: Put3 is the S288C protein at YKL015W, GeneID 853854 and SGD S000001498.
    The reference identity is independent of the constructs used in the laboratory
    measurements.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: gcn4-identity
  kind: database
  reference: UniProtKB:P03069
  locator: Entry version 246, results[0], organism, genes[0] and uniProtKBCrossReferences
    at indices 219 and 222.
  snapshot_sha256: 89bde6dbcd6f7352be47f79d2ff6fa3974ecd9af6474bd784067c44ab6e5baa0
  support: supports
  summary: Gcn4 is the S288C protein at YEL009C, GeneID 856709 and SGD S000000735.
    The reference identity is independent of the constructs used in the laboratory
    measurements.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: gln3-identity
  kind: database
  reference: UniProtKB:P18494
  locator: Entry version 200, results[0], organism, genes[0] and uniProtKBCrossReferences
    at indices 17 and 20.
  snapshot_sha256: bfd5b82234ddef5424983154aa82e37e0bd65628d6c08ef5ae05b7ae1dcdd695
  support: supports
  summary: Gln3 is the S288C protein at YER040W, GeneID 856763 and SGD S000000842.
    The reference identity is independent of the constructs used in the laboratory
    measurements.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: ure2-identity
  kind: database
  reference: UniProtKB:P23202
  locator: Entry version 221, results[0], organism, genes[0] and uniProtKBCrossReferences
    at indices 46 and 49.
  snapshot_sha256: f6f4ac877820819ff77ec4885b3cb59dbcca4fc61125d1ef6469fbd3297734b0
  support: supports
  summary: Ure2 is the S288C protein at YNL229C, GeneID 855492 and SGD S000005173.
    The reference identity is independent of the constructs used in the laboratory
    measurements.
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
    cannot establish the wild-type response to valine breakdown products.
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
- evidence_id: bat-growth
  kind: primary_source
  reference: PMID:21267457
  locator: Tables 2 and 4, CLA1-2 and CLA31–33, glucose and valine as the nitrogen
    source. See also the RNA and fluorescence methods.
  snapshot_sha256: 01104168689f310bc7f6d2e419f9da61a292cd91989f73eff257519670ed38f9
  support: supports
  summary: Relative growth on valine was 100, 97, 61 and 0 percent for wild type,
    bat1, bat2 and the double deletion. Growth phenotypes cannot assign a compartmental
    flux.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: bat-fluorescence
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0016099
  locator: Original PDF of PMID 21267457, pp. 5 and 7, Figs. 2A–D and 3C.
  snapshot_sha256: 10263fbb5c22fb9c2300c969e6f2f70c010a4a00611e4fd7e99eac703460e40f
  support: supports
  summary: Bat1-yECitrine colocalized with mitochondrial staining. Bat2-yECitrine
    gave diffuse fluorescence. BAT2 RNA was stronger on valine than with ammonium
    or glutamine. The label of 5 cannot be read as a fold change over the zero printed
    under ammonium.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: bat-gfp
  kind: primary_source
  reference: PMID:29850466
  locator: Table 1, Fig. 2B and microscopy methods, pp. 295 and 297–299.
  snapshot_sha256: 87d23624f09b6c1f7897185997195ed499e64ebb0f9423146234a048b75955d6
  support: supports
  summary: Full-length Bat1-yeGFP and Bat2-yeGFP in BY4741 gave mitochondrial and
    diffuse fluorescence, respectively. The altered targeting sequences were separate
    controls.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: bat-lysine
  kind: primary_source
  reference: PMID:26659116
  locator: Fig. 4A and C, p. 7. Plasmid construction, p. 16.
  snapshot_sha256: 3957e70e8b53992cf942b3848d076418127fec069cfbf0d346b8250d4863fb04
  support: supports
  summary: The plasmid controls support separate BAT1 and BAT2 gene products. Substitutions
    at Lys219 or Lys202 impaired complementation. Some protein signals differed and
    the experiment did not measure PLP binding.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: bat-fractions
  kind: primary_source
  reference: PMID:8798704
  locator: pp. 24459–24463, Figs. 2–6 and Discussion.
  snapshot_sha256: 3bdae67086d8051688b8b311fafeca796b4e8a6df6c69fe78b236bd49fc47617
  support: supports
  summary: Protease protection, disruption and fractionation support soluble matrix
    Bat1 and a postmitochondrial Bat2 band. The cleavage position after residue 16
    is inferred. The transaminase measurements concerned amino acid synthesis. The
    authors proposed metabolite exchange without measuring transport.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: bat-purified
  kind: primary_source
  reference: PMID:35699439
  locator: Table 2, Val substrate, wild-type rows and footnote. See construct, purification
    and BCAT methods.
  snapshot_sha256: 6dceeda8084a8af854ba294f894bedb578a35ed52702f1c947b4d4f7e51bd042
  support: supports
  summary: In the catabolic direction the apparent Km for valine was 0.454 mM with
    truncated Bat1 and 0.511 mM with full-length Bat2. PLP was supplied. The listed
    reagents and the supplement resolve conflicting statements about the optical signal.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: bat-readout
  kind: primary_source
  reference: DOI:10.1128/aem.00557-22.1
  locator: Supplement pp. 9, 12 and 13, Figs. S2, S5 and S6.
  snapshot_sha256: 10bdc1c00607cff3f765ccf5903df3172dbac97899b2023d5690b88723314ad8
  support: supports
  summary: The purified ΔN16 Bat1 and full-length Bat2 preparations are distinct from
    the variants. The GDH loop in Fig. S6 measures glutamate release through NADH
    formation. Fig. S2 illustrates a human BCAT.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: bat-transcription
  kind: primary_source
  reference: PMID:28912343
  locator: Table 1 and Figs. 2, 4–5 and 7–8, RNA, promoter substitutions and tagged
    regulators. The individual figures are bound in the source register.
  snapshot_sha256: 519a230db4da8226cfab21856509639c7c6fbd9fdde33ea36881493397de985d
  support: supports
  summary: On mixed branched-chain amino acids BAT2 RNA fell from 1.0 to 0.15 in gln3Δ,
    despite a contrary statement in Results. Changing its GATA site lowered the signal
    to 0.25. Put3 also supported BAT2. Leu3 promoted BAT1, while Gcn4 contributed
    to BAT2 derepression on glutamine in cells lacking LEU3. Ure2 comparisons depend
    on strain context.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: carrier-comparison
  kind: primary_source
  reference: PMID:18682385
  locator: pp. 28445–28448 and 28452, Figs. 2, 4 and 9. Compare internal substrates
    with external inhibitors.
  snapshot_sha256: b3d0cb76eb44c28dc38b8dd4234725f556888b29b2a1e09bde2dc6b4688ce515
  support: supports
  summary: The assay found little sulfate uptake with internal ketoisovalerate. The
    proposed ketoisovalerate exporter is marked as unknown in Fig. 9.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: tagged-yeast-atlas
  kind: database
  reference: PMID:24150937
  locator: Sheet1, A, B, F, K, P, U, V and AA. Rows 15, 49, 207, 524, 614, 1041, 3519
    and 4526.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: Pdc6 scored nuclear in all six columns despite the independent cytoplasmic
    annotation. Bat1 and Bat2 were below threshold in the control and scored cytosolic
    in three stresses. These data do not localize catalysis.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: tag-design
  kind: primary_source
  reference: DOI:10.1093/nar/gkt933
  locator: Advance access p. 1, description of the yeast GFP library.
  snapshot_sha256: cd7208baef193038737d86f83a5c589d8fdda3ca52aceeccb7fb0471a4eb86ca
  support: supports
  summary: The atlas uses C-terminal GFP tags with the proteins expressed from their
    own promoters.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: atlas-threshold
  kind: primary_source
  reference: DOI:10.1083/jcb.201301120
  locator: pp. 847–848, image analysis and autofluorescence.
  snapshot_sha256: 8474d94c7a20cbd3a05ebaaa753dd867c61c2d24bf764e9a37e2438155876f3c
  support: supports
  summary: The study reports manual localization calls, a condition-specific fluorescence
    threshold and exceptions for localized signals. A call below threshold cannot
    establish absence from a compartment.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: keto-acid-assay
  kind: primary_source
  reference: PMID:22904058
  locator: pp. 7539–7545, Tables 1, 3 and 5, Fig. 4 and the coupled aldehyde assay.
  snapshot_sha256: 5f7829f14a79f652d43ec10a4fd6ad1f8cf5c5a1367232276bc31c80de8c2247
  support: supports
  summary: The three PDC extracts were unsaturated with the valine keto acid. The
    ARO10 extract gave a fitted Km of 12 mM. Tables 1 and 5 identify IMZ030 with PDC1
    and IMZ031 with PDC6. The plot caption interchanges the strains.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: adh-genetics
  kind: primary_source
  reference: PMID:12499363
  locator: Tables I and IV and p. 8034, discussion of the six-gene comparison.
  snapshot_sha256: b6eec732ccb9d79d674fd56319e2afbee91888ffcd84e9693c422a747f304148
  support: supports
  summary: The table lists isoamyl alcohol from leucine. The growth limitation attributed
    to ADH2 repression concerns a strain with five other genes disrupted. The ADH2
    single deletion is a different comparison. Neither identifies a forward activity
    of purified Adh2.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: adh1-direction
  kind: primary_source
  reference: PMID:8463307
  locator: Expression and Table V, pp. 7793 and 7796, Sc I and variant rows.
  snapshot_sha256: ccd1e391c8accaf925680a14b3d872b3b3487ce0c6e0f1abec66221e19bf27a2
  support: supports
  summary: The purified yeast Adh1 comparator measured oxidation of the alcohol with
    NAD⁺. Activity was measurable with isobutanol. The experiment did not measure
    NADH-dependent isobutyraldehyde reduction.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: adh6-reduction
  kind: primary_source
  reference: PMID:11742541
  locator: Larroy et al., pp. 165 and 168, activity methods and Table 2.
  snapshot_sha256: 4a31cce3a2cf89eaa20666e01b71be7a909479837236b49a1ab0f0f9876a35c2
  support: supports
  summary: With 1 mM 2-methylpropanal and 0.5 mM NADPH, purified Adh6 gave 67% of
    the cinnamaldehyde rate. The separate oxidation assay used NADP⁺.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: adh7-reduction
  kind: primary_source
  reference: PMID:12423374
  locator: Larroy et al., pp. 5739 and 5743–5744, activity methods and Table 2.
  snapshot_sha256: 4a31cce3a2cf89eaa20666e01b71be7a909479837236b49a1ab0f0f9876a35c2
  support: supports
  summary: With 1 mM 2-methylpropanal and 0.2 mM NADPH, purified Adh7 gave 63% of
    the cinnamaldehyde rate. The separate oxidation assay used NADP⁺.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: gre2-substrates
  kind: primary_source
  reference: PMID:20237665
  locator: Author reprint, pp. 37–38, 41–43 and 45–47, especially Table 4 and its
    continuation.
  snapshot_sha256: 17704f00c85185f8aa8048b2cbd997a7179fe17d4a6cccd19e2b595eddc5d07f
  support: supports
  summary: In the NADPH screen with recombinant Gre2 the relative activities for 3-methylbutanal
    and 2-methylpropanal were 174% and 153% against 2,5-hexanedione. This comparison
    does not resolve the NADH assignments.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: valine-extracts
  kind: primary_source
  reference: DOI:10.1186/1754-6834-5-65
  locator: Fig. 6A, p. 7, Table 1, p. 11 and Adh assay, p. 14.
  snapshot_sha256: d08b44c18973c834096b79036a468868a66904f7b0f72b609f9153cb47fffe6c
  support: supports
  summary: JDY4 lacked ADH1, ADH3 and ADH5. The crude extracts retained other enzymes.
    The small ADH1-overexpression signal and weaker measurements remain distinct from
    purified Adh2 activity.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: adh6-zinc-pair
  kind: database
  reference: DOI:10.2210/pdb1piw/pdb
  locator: 1PIW, _entity_poly, _entity_src_gen, _atom_site and _struct_conn, chains
    A and B.
  snapshot_sha256: e621ee4d0a134684355b565702a1d0baa9aae0e1e84fd96986034f5717a6e660
  support: supports
  summary: Both yeast Adh6 chains model the same two zinc sites. The NAP coordinate
    sets have different occupancies, with 0.20 at every modeled atom in H and 0.01
    at nine atoms in E.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: adh6-zinc-single
  kind: database
  reference: DOI:10.2210/pdb1ps0/pdb
  locator: 1PS0, _struct_ref_seq, _atom_site and _struct_conn, chain A, metalc1–metalc7.
  snapshot_sha256: ad3143ba1178a7b2ad2a4f1a02ce40817406925f99caa161cb88260998ebbbd4
  support: supports
  summary: The second deposit from the same study matches all 360 residues of Q04894.
    It shows the same seven zinc contacts. The NAP in D is modeled at full occupancy.
  accessed_at: '2026-12-19T00:55:53.546063Z'
- evidence_id: val-model-pdc
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/228, #/metabolites/130, #/metabolites/657, #/metabolites/20,
    #/metabolites/387 / #/reactions/228, #/genes/79, #/genes/84, #/genes/88'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: 3MOBDC consumes one cytosolic 3-methyl-2-oxobutanoate and one proton to
    form one 2-methylpropanal and one CO₂. The zero lower bound excludes reverse flux
    in the model. The 3MOBDC rule names PDC5, PDC1 and PDC6. It repeats YGR087C in
    the PDC6 clause. This repetition does not determine subunit stoichiometry. The
    model rule omits ARO10.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-model-cytosolic-nadh
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/93, #/metabolites/20, #/metabolites/609, #/metabolites/657,
    #/metabolites/847, #/metabolites/860 / #/reactions/93, #/genes/17, #/genes/18,
    #/genes/8, #/genes/3, #/genes/13'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: ALCD23xi uses one cytosolic 2-methylpropanal, NADH and proton to form one
    isobutanol and NAD⁺. The lower bound is zero. The permitted direction is reduction
    despite the dehydrogenase name. The cytosolic ALCD23xi gene rule lists ADH4, ADH5,
    SFA1, ADH1 and ADH2 as alternatives. It places the reaction involving YGL256W
    (ADH4, S000003225) in cytosol without measuring protein localization.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-model-bat2
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/1474, #/genes/632, #/metabolites/1204, #/metabolites/232,
    #/metabolites/130, #/metabolites/624'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: VALTA assigns reversible cytosolic transamination to YJR148W (BAT2, S000003909).
    The catabolic direction consumes one L-valine and one 2-oxoglutarate and yields
    one 3-methyl-2-oxobutanoate and one L-glutamate.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-model-bat1
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/1475, #/genes/634, #/metabolites/1206, #/metabolites/234,
    #/metabolites/134, #/metabolites/627'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: VALTAim assigns mitochondrial transamination to YHR208W (BAT1, S000001251).
    One valine plus one 2-oxoglutarate yields one keto acid and one glutamate. Unlike
    the cytosolic reaction, this step has a zero lower bound, permitting only the
    catabolic direction.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-model-amino-acid
  kind: database
  reference: BiGG:iMM904
  locator: '#/metabolites/1204, #/metabolites/1205, #/metabolites/1206, #/compartments/c,
    #/compartments/e, #/compartments/m'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: The val__L entries in cytosol, extracellular space and mitochondria specify
    L-valine with formula C5H11NO2 and charge zero. Each cross-reference list includes
    CHEBI:57762.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-model-keto-acid
  kind: database
  reference: BiGG:iMM904
  locator: '#/metabolites/130, #/metabolites/134'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: The 3mob entries in cytosol and mitochondria both specify 3-methyl-2-oxobutanoate
    with formula C5H7O3 and charge −1. Both list CHEBI:11851. The two pools have distinct
    compartment codes.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-model-aldehyde
  kind: database
  reference: BiGG:iMM904
  locator: '#/metabolites/20, #/metabolites/22, #/metabolites/609, #/metabolites/614'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: The two 2mppal entries identify neutral 2-methylpropanal, CHEBI:48943.
    The two ibutoh entries identify isobutyl alcohol, CHEBI:46645. Each compound has
    the same formula, charge and InChIKey in cytosol and mitochondria.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-model-matrix-nadh
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/94, #/genes/25, #/metabolites/22, #/metabolites/614, #/metabolites/668,
    #/metabolites/848, #/metabolites/862'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: ALCD23xim links YMR083W (ADH3, S000004688) to mitochondrial reduction.
    One 2-methylpropanal, one NADH and one proton yield one isobutanol and one NAD⁺
    in that compartment.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-model-alcohol-transfer
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/962, #/metabolites/609, #/metabolites/614'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: IBUTOHtm permits bidirectional movement of one isobutanol between cytosol
    and mitochondria. Its stored orientation points into mitochondria. Movement back
    to the cytosol requires the reverse direction. The gene rule is empty.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-model-aldehyde-transfer
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/37, #/metabolites/20, #/metabolites/22'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: 2MPPALtm takes one cytosolic 2-methylpropanal to the mitochondrial pool.
    The model permits both directions and supplies no gene rule. This equation cannot
    establish permeability or identify a carrier.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-model-nadph
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/95, #/metabolites/20, #/metabolites/609, #/metabolites/657,
    #/metabolites/871, #/metabolites/883 / #/reactions/95, #/genes/26, #/genes/27'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: In ALCD23yi one cytosolic 2-methylpropanal, one NADPH and one proton yield
    one isobutanol and one NADP⁺. The bounds permit reduction only. The ALCD23yi alternatives
    are YBR036C (CSG2) and YMR318C (ADH6). The first locus differs from YCR105W (ADH7).
    The model rule neither demonstrates Csg2 catalysis nor excludes Adh7 or Gre2.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-model-protons
  kind: database
  reference: BiGG:iMM904
  locator: '#/metabolites/657, #/metabolites/660, #/metabolites/668'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: h_c, h_e and h_m each specify H at charge +1 and list CHEBI:15378. The
    compartment codes distinguish cytosol, extracellular space and mitochondria.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-model-uptake
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/1482, #/genes/366, #/genes/364, #/genes/28, #/genes/29, #/genes/24'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: VALt2r permits both directions. Inward movement brings one external L-valine
    and one H⁺ to cytosol. The model lists GAP1, AGP1, BAP3, TAT1 and BAP2 as alternatives
    without allocating uptake among them.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-model-access
  kind: database
  reference: BiGG:iMM904
  locator: '#/reactions/240, #/metabolites/130, #/metabolites/134 / #/reactions/1481,
    #/metabolites/1204, #/metabolites/1206, #/metabolites/657, #/metabolites/668'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  summary: 3MOBtm is labeled mitochondrial diffusion. The stored equation takes one
    cytosolic 3mob to the mitochondrial pool. Bounds of −999999 and 999999 allow export
    in reverse. The empty gene rule and equation provide no evidence for a specific
    transport mechanism. VALt2m permits valine and a proton to move together between
    cytosol and mitochondria in either direction. This model reaction has no assigned
    transporter. Its one-to-one coupling is a model assumption.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-direct-recovery
  kind: primary_source
  reference: PMID:28115380
  locator: Fig. 5C, orange NT boxes and caption. Results, Fates of aliphatic amino
    acids consumed during the growth phase, paragraphs on valine.
  snapshot_sha256: 6ca97592afe8985c618346232b3841b56a2dd8d454936f6c38fc01989671c741
  support: supports
  summary: The authors estimate direct incorporation of consumed valine into protein
    and substantial catabolism. The NT box on the direct protein branch reads 40.0%.
    The text summarizes direct incorporation as 45%. The precise split remains uncertain.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-diet
  kind: primary_source
  reference: PMID:28115380
  locator: Materials and Methods, strain and tracers. Figs. 4C and 5A, protein valine.
    Results on the origin of proteinogenic amino acids.
  snapshot_sha256: 6ca97592afe8985c618346232b3841b56a2dd8d454936f6c38fc01989671c741
  support: supports
  summary: With ¹³C₅-L-valine among several nitrogen sources, the labeled share of
    protein valine fell during growth in EC1118. Fig. 5A labels the first and NT bars
    24% and 14%. The text gives 23% and 15%. The denominator here is protein valine.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-tracer
  kind: primary_source
  reference: PMID:28115380
  locator: Fig. 5B, isobutanol bars. Fig. 5C, arrow to isobutanol. Orange NT entries
    and legend.
  snapshot_sha256: 6ca97592afe8985c618346232b3841b56a2dd8d454936f6c38fc01989671c741
  support: supports
  summary: At the end of growth (NT), Fig. 5B gives 3% enrichment for isobutanol in
    the valine tracer experiment. Fig. 5C assigns 15.5% of consumed valine to isobutanol.
    The first fraction uses all isobutanol as denominator. Neither identifies a reductase
    or cofactor.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-tracer-branch
  kind: primary_source
  reference: PMID:28115380
  locator: Fig. 5A–C and legend. Results paragraph on labeled valine, reference to
    Fig. 5E.
  snapshot_sha256: 6ca97592afe8985c618346232b3841b56a2dd8d454936f6c38fc01989671c741
  support: supports
  summary: Label from valine also entered protein leucine and isoamyl alcohol. The
    authors infer a branch from ketoisovalerate to ketoisocaproate. The text points
    to Fig. 5E for the alcohols, but the diagram and legend assign labeled valine
    to A–C and labeled leucine to D–F.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-bat-location
  kind: primary_source
  reference: PMID:8798704
  locator: Figs. 4–5, pp. 24461–24462, MITO and SUP panels. Compare bat1 and bat2
    deletion lanes and the Fas1 and Tim44 controls.
  snapshot_sha256: 3bdae67086d8051688b8b311fafeca796b4e8a6df6c69fe78b236bd49fc47617
  support: supports
  summary: Bat1 was detected in the mitochondrial fraction of wild type and the bat2
    mutant. A faster cross-reacting band persisted in the postmitochondrial supernatant
    of the bat1 mutant and disappeared upon BAT2 deletion. The authors report recovery
    in the high-speed supernatant.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-bat-direction
  kind: primary_source
  reference: PMID:8798704
  locator: Transaminase results, p. 24462, and Fig. 6, p. 24463, upper row, 2-ketoisovalerate
    and pyruvate columns.
  snapshot_sha256: 3bdae67086d8051688b8b311fafeca796b4e8a6df6c69fe78b236bd49fc47617
  support: supports
  summary: The coupled assay on mitochondria from galactose-grown yeast tested the
    opposite direction, formation of valine from 2-ketoisovalerate. The authors report
    a tenfold reduction for bat1 deletion. Pyruvate served as a comparison. The experiment
    did not track passage across membranes.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-oac1
  kind: primary_source
  reference: PMID:18682385
  locator: Fig. 2A, p. 28447, KIV and NaCl bars, and Results, p. 28448. See Fig. 9,
    p. 28452.
  snapshot_sha256: b3d0cb76eb44c28dc38b8dd4234725f556888b29b2a1e09bde2dc6b4688ce515
  support: supports
  summary: With KIV inside reconstituted Oac1 liposomes, sulfate uptake was low and
    comparable to the NaCl control. Fig. 9 marks the proposed KIV exporter with a
    question mark.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-pdc1-d28a
  kind: primary_source
  reference: DOI:10.2210/pdb2vk1/pdb
  locator: 2VK1 PDBx/mmCIF, _atom_site model 1. MG 601 in author chains A–D, label_asym_id
    F, J, N and R. / 2VK1 PDBx/mmCIF, _atom_site model 1. TPP 600 in author chains
    A–D, label_asym_id E, I, M and Q.
  snapshot_sha256: 04b95bc7c726cf5c075fc34a16e575f9e56770b22fb4d2114f044e8be7dcebe8
  support: supports
  summary: The D28A model contains one MG per Pdc1 chain. Each of the four metal atoms
    has modeled occupancy 1.00. Each chain has one 26-atom TPP model. All 104 TPP
    atom records have occupancy 1.00.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-pdc1-e477q
  kind: primary_source
  reference: DOI:10.2210/pdb2vk8/pdb
  locator: 2VK8 PDBx/mmCIF, _atom_site model 1. MG 1565 in author chains A–D, label_asym_id
    F, I, L and O. / 2VK8 PDBx/mmCIF, _atom_site model 1. TPP 1564, label_asym_id
    E, H, K and N. C2 atom IDs 17303, 17336, 17369 and 17402.
  snapshot_sha256: 36e3dbfc317e405d16e356e29af02011a54a0446b5f8429f313bf1e1b7672e8c
  support: supports
  summary: The E477Q model contains one MG per Pdc1 chain. Each of the four metal
    atoms has modeled occupancy 1.00. One 26-atom TPP is modeled per chain. Occupancy
    of C2 is 0.06, 0.05, 0.03 and 0.09 in chains A–D, respectively. The other TPP
    atoms have occupancy 1.00. This local difference cannot be read as loss of the
    entire cofactor.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-adh1-sites
  kind: primary_source
  reference: DOI:10.2210/pdb4w6z/pdb
  locator: 4W6Z PDBx/mmCIF, _atom_site model 1. ZN 401 and ZN 402 in author chains
    A–D, label_asym_id E/F, I/J, L/M and P/Q.
  snapshot_sha256: 9fc8fa837e5f640361b44e60c155540a5e538f807eb3a966cc243a58b7385fd9
  support: supports
  summary: There are eight zinc atoms at modeled occupancy 1.00 across four Adh1 chains.
    The coefficient counts two sites per chain.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-adh6-sites-a
  kind: primary_source
  reference: DOI:10.2210/pdb1piw/pdb
  locator: 1PIW PDBx/mmCIF, _atom_site model 1. ZN 1501 and ZN 1502 in author chains
    A and B, label_asym_id C/D and F/G.
  snapshot_sha256: e621ee4d0a134684355b565702a1d0baa9aae0e1e84fd96986034f5717a6e660
  support: supports
  summary: The deposited dimer contains four zinc atoms, two per modeled chain with
    occupancy 1.00. The variable occupancies of the dinucleotide atoms do not apply
    to zinc.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-adh6-sites-b
  kind: primary_source
  reference: DOI:10.2210/pdb1ps0/pdb
  locator: 1PS0 PDBx/mmCIF, _atom_site model 1. ZN 1501 and ZN 1502 in author chain
    A, label_asym_id B and C.
  snapshot_sha256: ad3143ba1178a7b2ad2a4f1a02ce40817406925f99caa161cb88260998ebbbd4
  support: supports
  summary: The asymmetric unit contains one modeled Adh6 chain and two zinc atoms.
    Both zinc atoms have occupancy 1.00.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-adh4-metals
  kind: authority
  reference: UniProtKB:P10127
  locator: '#/comments/3/cofactors/0/cofactorCrossReference, #/comments/3/cofactors/0/evidences/0,
    #/comments/3/note/texts/0 / #/comments/3/cofactors/1/cofactorCrossReference, #/comments/3/cofactors/1/evidences/0,
    #/comments/3/note/texts/0'
  snapshot_sha256: e17b4a3281a77859f6716fb9072a8282ceffe3efb7ebbaf208589f1c18573cfd
  support: supports
  summary: The Zn²⁺ item names CHEBI:29105 and cites the purified Adh4 study, PMID
    3282541. The note distinguishes zinc from a possible iron alternative. The Fe²⁺
    item points to CHEBI:29033 and cites PMID 3282541 with ECO:0000269. The note proposes
    iron binding under zinc limitation. The evidence code alone does not establish
    that binding occurred.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-bap2-gene
  kind: authority
  reference: Entrez:852360
  locator: Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag,
    Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version.
  snapshot_sha256: 61e34a814ac89ab241dcf74162fab569e41a98018bd38bf1e55ff35c83f6d6ad
  support: supports
  summary: NCBI Gene assigns BAP2 (YBR068C, SGD S000000272) to S. cerevisiae S288C,
    taxon 559292. It lists transcript NM_001178416.4 and protein NP_009624.4. Its
    Swiss-Prot cross-reference is P38084.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-bap2-protein
  kind: authority
  reference: UniProtKB:P38084
  locator: '#/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/18,
    #/uniProtKBCrossReferences/21, #/uniProtKBCrossReferences/3'
  snapshot_sha256: e328a1bd31ef335fa52c7a5d2d863582521524f2f4b945e3a1bda67db055de06
  support: supports
  summary: The S288C BAP2 entry links YBR068C to GeneID 852360, SGD S000000272 and
    RefSeq NP_009624.4 on NM_001178416.4. The reviewed protein has 609 residues.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-bap2-membrane
  kind: authority
  reference: UniProtKB:P38084
  locator: '#/comments/2/subcellularLocations/0, #/uniProtKBCrossReferences/35 / #/comments/0/texts/0,
    #/uniProtKBCrossReferences/36, #/uniProtKBCrossReferences/40'
  snapshot_sha256: e328a1bd31ef335fa52c7a5d2d863582521524f2f4b945e3a1bda67db055de06
  support: supports
  summary: UniProtKB assigns Bap2 to the cell membrane as a multipass protein and
    cites PMID 14562095. The SGD cross-reference assigns plasma membrane GO:0005886
    by direct assay. The function comment names isoleucine, leucine and valine. The
    amino acid transport activity is broader. The separate plasma membrane import
    annotation is specific to leucine.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-bap2-atlas
  kind: database
  reference: PMID:24150937
  locator: Sheet1, row 5144, A, B, F, K, P, U, V and AA. Compare row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: For YBR068C (BAP2), the control, Pup2-DAmP and MA3 entries are below threshold.
    DTT, peroxide and starvation each have a cytosol call for the C-terminal GFP reporter.
    These calls do not resolve a membrane or identify the active protein pool.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-avt1-gene
  kind: authority
  reference: Entrez:853457
  locator: Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag,
    Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version.
  snapshot_sha256: 7cc14676d0608c67656db59eb46e9cb864a17865bf975691ebf24d1f9903b682
  support: supports
  summary: NCBI Gene assigns AVT1 (YJR001W, SGD S000003761) to S. cerevisiae S288C,
    taxon 559292. It lists transcript NM_001181658.1 and protein NP_012534.1. Its
    Swiss-Prot cross-reference is P47082.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-avt1-protein
  kind: authority
  reference: UniProtKB:P47082
  locator: '#/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/18,
    #/uniProtKBCrossReferences/21, #/uniProtKBCrossReferences/4'
  snapshot_sha256: 0c3506a74a107ac58e26868f9c68b4c7f6914f56c4b893a723cf5f643ca61520
  support: supports
  summary: The S288C AVT1 entry links YJR001W to GeneID 853457, SGD S000003761 and
    RefSeq NP_012534.1 on NM_001181658.1. The reviewed protein has 602 residues.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-avt1-membrane
  kind: authority
  reference: UniProtKB:P47082
  locator: '#/comments/3/subcellularLocations/0, #/uniProtKBCrossReferences/36, #/uniProtKBCrossReferences/37
    / #/comments/0/texts/0, #/comments/1/reaction, #/comments/2/kineticParameters/michaelisConstants/1,
    #/uniProtKBCrossReferences/40'
  snapshot_sha256: 0c3506a74a107ac58e26868f9c68b4c7f6914f56c4b893a723cf5f643ca61520
  support: supports
  summary: The entry assigns multipass Avt1 to the vacuolar membrane and cites PMIDs
    11274162 and 25747199. Its location terms include GO:0000329 and GO:0005774. Avt1
    is annotated for amino acid import into the vacuole by proton exchange. The isoleucine
    Km entry gives 0.8 mM and cites PMID 25747199. The RHEA:71135 cross-reference
    concerns histidine and sodium. It does not specify the isoleucine equation.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-avt1-atlas
  kind: database
  reference: PMID:24150937
  locator: Sheet1, row 2073, A, B, F, K, P, U, V and AA. Compare row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: For YJR001W (AVT1), the control, Pup2-DAmP and MA3 entries are below threshold.
    DTT, peroxide and starvation each have a cytosol call for the C-terminal GFP reporter.
    These calls do not resolve a membrane or identify the active protein pool.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-avt3-gene
  kind: authority
  reference: Entrez:853710
  locator: Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag,
    Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version.
  snapshot_sha256: daa8bb0edbbbcf4a9c459918f5a0329f4734ac843f1f2e9c236cd48e4fca26bd
  support: supports
  summary: NCBI Gene assigns AVT3 (YKL146W, SGD S000001629) to S. cerevisiae S288C,
    taxon 559292. It lists transcript NM_001179712.1 and protein NP_012776.1. Its
    Swiss-Prot cross-reference is P36062.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-avt3-protein
  kind: authority
  reference: UniProtKB:P36062
  locator: '#/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/17,
    #/uniProtKBCrossReferences/20, #/uniProtKBCrossReferences/4'
  snapshot_sha256: aaf1dedbca7ab551561020c678e01eccee8c05a6b15239fdaba36fad362c0632
  support: supports
  summary: The S288C AVT3 entry links YKL146W to GeneID 853710, SGD S000001629 and
    RefSeq NP_012776.1 on NM_001179712.1. The reviewed protein has 692 residues.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-avt3-membrane
  kind: authority
  reference: UniProtKB:P36062
  locator: '#/comments/2/subcellularLocations/0, #/uniProtKBCrossReferences/33, #/uniProtKBCrossReferences/34
    / #/comments/0/texts/0, #/uniProtKBCrossReferences/36, #/uniProtKBCrossReferences/38'
  snapshot_sha256: aaf1dedbca7ab551561020c678e01eccee8c05a6b15239fdaba36fad362c0632
  support: supports
  summary: The reviewed Avt3 entry cites PMID 11274162 for the vacuolar membrane assignment.
    SGD assigns the fungal vacuole membrane by mutant phenotype. GO:0005774 uses a
    phylogenetic inference. The Avt3 function comment lists leucine and isoleucine
    among large neutral amino acids leaving the vacuole. Valine is not listed there.
    The SGD annotations for isoleucine transport and general vacuolar amino acid release
    both use mutant phenotypes.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-avt3-atlas
  kind: database
  reference: PMID:24150937
  locator: Sheet1, row 3002, A, B, F, K, P, U, V and AA. Compare row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: For YKL146W (AVT3), the control, Pup2-DAmP and MA3 entries are below threshold.
    DTT, peroxide and starvation each have a cytosol call for the C-terminal GFP reporter.
    These calls do not resolve a membrane or identify the active protein pool.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-avt4-gene
  kind: authority
  reference: Entrez:855622
  locator: Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag,
    Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version.
  snapshot_sha256: 3b06c85d02693c203831f854e85884298f050dc720f250825994f0d9d73e7de1
  support: supports
  summary: NCBI Gene assigns AVT4 (YNL101W, SGD S000005045) to S. cerevisiae S288C,
    taxon 559292. It lists transcript NM_001182939.1 and protein NP_014298.1. Its
    Swiss-Prot cross-reference is P50944.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-avt4-protein
  kind: authority
  reference: UniProtKB:P50944
  locator: '#/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/17,
    #/uniProtKBCrossReferences/20, #/uniProtKBCrossReferences/4'
  snapshot_sha256: 5a4a5545dce9c0392906a460cb6b0d938940809221e5e75838f65c344f15b22b
  support: supports
  summary: The S288C AVT4 entry links YNL101W to GeneID 855622, SGD S000005045 and
    RefSeq NP_014298.1 on NM_001182939.1. The reviewed protein has 713 residues.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-avt4-membrane
  kind: authority
  reference: UniProtKB:P50944
  locator: '#/comments/1/subcellularLocations/0, #/uniProtKBCrossReferences/33, #/uniProtKBCrossReferences/34
    / #/comments/0/texts/0, #/uniProtKBCrossReferences/37, #/uniProtKBCrossReferences/39'
  snapshot_sha256: 5a4a5545dce9c0392906a460cb6b0d938940809221e5e75838f65c344f15b22b
  support: supports
  summary: The reviewed Avt4 entry cites PMID 11274162 for the vacuolar membrane assignment.
    SGD assigns the fungal vacuole membrane by mutant phenotype. GO:0005774 uses a
    phylogenetic inference. The Avt4 function comment lists leucine and isoleucine
    among large neutral amino acids leaving the vacuole. Valine is not listed there.
    The SGD annotations for isoleucine transport and general vacuolar amino acid release
    both use mutant phenotypes.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-avt4-atlas
  kind: database
  reference: PMID:24150937
  locator: Sheet1, row 2687, A, B, F, K, P, U, V and AA. Compare row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: For YNL101W (AVT4), the control, Pup2-DAmP and MA3 entries are below threshold.
    DTT, peroxide and starvation each have a cytosol call for the C-terminal GFP reporter.
    These calls do not resolve a membrane or identify the active protein pool.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-avt4-contact
  kind: authority
  reference: UniProtKB:P50944
  locator: '#/uniProtKBCrossReferences/35'
  snapshot_sha256: 5a4a5545dce9c0392906a460cb6b0d938940809221e5e75838f65c344f15b22b
  support: supports
  summary: SGD also assigns Avt4 to a vacuole–mitochondrion contact site by direct
    assay. This location supplies no substrate assignment for transport across a mitochondrial
    membrane.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-atg22-amount
  kind: primary_source
  reference: PMID:17021250
  locator: Fig. 5A–C, numerical table in B and legend. Strain order SEY6210, ZFY6,
    ZFY20 and ZFY22.
  snapshot_sha256: a415ad80f78397a5261f39d1426576414c1b53e5eee1feb55e2c8844e3e8f2c6
  support: supports
  summary: For wild type, atg22Δ, avt3Δ avt4Δ and the triple mutant, vacuolar valine
    values were 22.81, 23.74, 22.86 and 23.25 nmol per 10⁸ cells. The authors normalized
    to the highest arginine value across three experiments. The assay measures a pool
    size.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-atg22-limit
  kind: primary_source
  reference: PMID:17021250
  locator: Discussion, paragraph beginning with the biochemical analysis of Atg22.
  snapshot_sha256: a415ad80f78397a5261f39d1426576414c1b53e5eee1feb55e2c8844e3e8f2c6
  support: supports
  summary: The authors report that they could not measure amino acid efflux from radiolabeled
    vacuoles. Their proposed role for Atg22 in leucine release rests on accumulation
    and phenotypes. The near-constant valine values in Fig. 5B do not establish an
    Atg22 assignment for valine.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-yhm2-gene
  kind: authority
  reference: Entrez:855282
  locator: Entrezgene, Gene-track_geneid, Org-ref_db taxon, Gene-ref_locus, Gene-ref_locus-tag,
    Gene-ref_db SGD and Gene-commentary_accession with Gene-commentary_version.
  snapshot_sha256: a1936e868d90c0085bf210dc309e4bf7568262e4c1b319af7fbb23e26adcef44
  support: supports
  summary: NCBI Gene assigns YHM2 (YMR241W, SGD S000004854) to S. cerevisiae S288C,
    taxon 559292. It lists transcript NM_001182748.1 and protein NP_013968.1. Its
    Swiss-Prot cross-reference is Q04013.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-yhm2-protein
  kind: authority
  reference: UniProtKB:Q04013
  locator: '#/genes/0, #/organism/taxonId, #/sequence/length, #/uniProtKBCrossReferences/17,
    #/uniProtKBCrossReferences/20, #/uniProtKBCrossReferences/3'
  snapshot_sha256: c7bebe3c9a5d22be200f1016f6a92475641b2b5724a0040a0b4a7410e436417e
  support: supports
  summary: The S288C YHM2 entry links YMR241W to GeneID 855282, SGD S000004854 and
    RefSeq NP_013968.1 on NM_001182748.1. The reviewed protein has 314 residues.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-yhm2-membrane
  kind: authority
  reference: UniProtKB:Q04013
  locator: '#/comments/3/subcellularLocations/0, #/uniProtKBCrossReferences/32, #/uniProtKBCrossReferences/34
    / #/comments/0/texts/0, #/uniProtKBCrossReferences/35'
  snapshot_sha256: c7bebe3c9a5d22be200f1016f6a92475641b2b5724a0040a0b4a7410e436417e
  support: supports
  summary: The multipass inner membrane assignment for Yhm2 includes experimental
    evidence. GO:0005743 is the inner membrane. GO:0005739 identifies the organelle.
    The reviewed function and the SGD assignment of GO:0180056 identify a citrate
    and 2-oxoglutarate antiporter. The annotation does not assign branched-chain amino
    acid transport.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-yhm2-atlas
  kind: database
  reference: PMID:24150937
  locator: Sheet1, row 424, A, B, F, K, P, U, V and AA. Compare row 1.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: The atlas identifies YMR241W as YHM2. All six columns, including control,
    score Yhm2-GFP in mitochondria. This assay cannot resolve the inner membrane or
    substrate access.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-yhm2-citrate
  kind: primary_source
  reference: PMID:20371607
  locator: Results and Fig. 2A, labeled citrate and oxoglutarate uptake into reconstituted
    proteoliposomes.
  snapshot_sha256: fb7ab614695687f986928510e7ce78c4532022ae30db634bf93669b0b93ca018
  support: supports
  summary: Reconstituted Yhm2 supported exchange of citrate and oxoglutarate, with
    negligible uptake in the absence of internal substrate. The experiment concerns
    those organic acids. It does not establish a coupling partner for the later amino
    acid signal.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-atlas-score
  kind: primary_source
  reference: DOI:10.1083/jcb.201301120
  locator: Image analysis, p. 847, and Detection of autofluorescence, p. 848.
  snapshot_sha256: 8474d94c7a20cbd3a05ebaaa753dd867c61c2d24bf764e9a37e2438155876f3c
  support: supports
  summary: The authors manually classified localization. They used a condition-specific
    threshold based on the untagged mean plus 2.58 standard deviations and describe
    exceptions for localized signals other than cytosolic or ambiguous calls.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-permease-equation
  kind: database
  reference: BiGG:VALt2r
  locator: '#/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction
    / #/bigg_id, #/old_identifiers, #/metabolites'
  snapshot_sha256: 4b96caa68d4d17cd8a2dd0f65a6859db7e9d51e90c5777b2af6e4d2073f7e152
  support: supports
  summary: VALt2r balances one extracellular L-valine and one extracellular proton
    against one of each in the cytosol. Its model list includes iMM904 for S288C.
    VALt6 is an old identifier of VALt2r. The issued reaction uses extracellular and
    cytosolic pools. That historical name supplies no evidence for a vacuolar valine
    reaction.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-bap2-loss
  kind: primary_source
  reference: PMID:7495881
  locator: 'Europe PMC MED, #/resultList/result/0/abstractText, opening screen and
    uptake assay design. / Europe PMC MED, #/resultList/result/0/abstractText, comparison
    after BAP2 deletion.'
  snapshot_sha256: 95f939472f952d35cf90e3ca6fe03035b19711e0d2885f13f11fc8a4f7d2519b
  support: supports
  summary: The screen used an isoleucine-dependent ilv1 cha1 strain. Subsequent uptake
    comparisons used a background lacking the general amino acid permease. The authors
    describe a chromosome II open reading frame of 609 codons. Deleting BAP2 decreased
    uptake of leucine, isoleucine and valine by 25–50% across the three substrates.
    The abstract does not separate the three percentages. Uptake of eight other amino
    acids was unchanged or slightly higher.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-bap2-copy
  kind: primary_source
  reference: PMID:7495881
  locator: 'Europe PMC MED, #/resultList/result/0/abstractText, last two sentences
    on gene dosage and the altered C terminus.'
  snapshot_sha256: 95f939472f952d35cf90e3ca6fe03035b19711e0d2885f13f11fc8a4f7d2519b
  support: supports
  summary: An extra intact copy increased leucine uptake by 50% and increased valine
    and isoleucine uptake by smaller amounts. The larger response involved replacement
    of the last 29 codons of the plasmid copy. It is a distinct construct and cannot
    set the rate for the reference protein.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-bap2-reporter
  kind: primary_source
  reference: PMID:8606179
  locator: 'Europe PMC MED, #/resultList/result/0/abstractText, BAP2 reporter and
    leucine response.'
  snapshot_sha256: f58f21a9d5f41070213f7b4fb1a53a7d93d496b357a0b1de2c99177667f4b4ed
  support: supports
  summary: In ammonium medium, 0.2 mM leucine increased the BAP2-lacZ reporter signal
    about twentyfold. At 10 µM the reported increase was fivefold. The authors saw
    no induction with proline as nitrogen source. The proposed Gcn4 and Leu3 sites
    were dispensable for this reporter response.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-bap2-residual
  kind: primary_source
  reference: PMID:8606179
  locator: 'Europe PMC MED, #/resultList/result/0/abstractText, last three sentences
    on uptake and the double mutant.'
  snapshot_sha256: f58f21a9d5f41070213f7b4fb1a53a7d93d496b357a0b1de2c99177667f4b4ed
  support: supports
  summary: The increase in branched-chain amino acid uptake after leucine exposure
    persisted in a strain lacking both GAP1 and BAP2. The paper infers an additional
    inducible uptake route. This comparison does not specify its protein or resolve
    rates for individual substrates.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-bap2-competition
  kind: primary_source
  reference: PMID:24699373
  locator: 'Europe PMC MED, #/resultList/result/0/abstractText, Bap2 uptake inhibition
    ranking.'
  snapshot_sha256: ed079433d54b2cb57c1ac708669c74157f7689c9d3a2dd2599db370410bada98
  support: supports
  summary: Valine inhibited Bap2-mediated leucine import less strongly than methionine
    and tyrosine but more strongly than tryptophan. The substrate monitored was leucine.
    An inhibition ranking cannot establish a valine transport rate.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-transport-go
  kind: database
  reference: GO:0005304
  locator: '#/terms/GO:0005304/fields'
  snapshot_sha256: e28a8579957a2488c4f404c7eaa78a137ae71154cdf6cfb2221698d50d91ba8c
  support: supports
  summary: The GO definition specifies movement of L-valine across a membrane. This
    term leaves both the mechanism and the identity of any exchanged solute open.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-carrier-host
  kind: database
  reference: NCBITaxon:8355
  locator: '#/terms/NCBITaxon:8355/fields'
  snapshot_sha256: b4982ed6e71f59a0d01854b8cdac86c2e0755a4eed96ffeaf11edac221702f68
  support: supports
  summary: Taxon 8355 identifies Xenopus laevis, the African clawed frog. The oocyte
    host is distinct from the organism that supplies the yeast transporter gene.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-carrier-prep
  kind: primary_source
  reference: PMID:41683871
  locator: Table 1, Yhm2. Results, uptake of labeled amino acids. Fig. 3 legend.
  snapshot_sha256: 788403f75e69ebccb665153e57481211fdf6d676c0e45f208bf5bed11d3e36f5
  support: supports
  summary: The yeast Yhm2 construct corresponds to YMR241W. The experiment compared
    Xenopus laevis oocytes expressing individual carriers with GFP controls. The LC-MS
    signal from the labeled Pichia extract was normalized to the mean of GFP controls.
    Each of four replicates used three to six oocytes.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-carrier-result
  kind: primary_source
  reference: PMID:41683871
  locator: Results on the ¹³C-labeled extract, Fig. 3, Yhm2 boxplots, and Fig. 4B,
    Yhm2 column.
  snapshot_sha256: 788403f75e69ebccb665153e57481211fdf6d676c0e45f208bf5bed11d3e36f5
  support: supports
  summary: The authors report a 7.91-fold valine signal with Yhm2. Fig. 3 marks the
    valine row with two stars. The corresponding Fig. 4B cell appears in the salmon
    category. Both indicate a difference from the control. The exact significance
    threshold is uncertain.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-carrier-limit
  kind: primary_source
  reference: PMID:41683871
  locator: Fig. 3 caption, LC-MS analysis and Discussion of oocyte uptake.
  snapshot_sha256: 788403f75e69ebccb665153e57481211fdf6d676c0e45f208bf5bed11d3e36f5
  support: supports
  summary: The plotted response measures accumulation in oocytes exposed to a mixture.
    The caption names both a Welch test and ANOVA. This comparison does not demonstrate
    transport by isolated protein, identify a counter-substrate or establish the direction
    in the native yeast organelle.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-aldehyde-transfer
  kind: database
  reference: BiGG:2MPPALtm
  locator: '#/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction'
  snapshot_sha256: 463a3dbe2ecfe3062fd1c3224a8757cd8b0747ec30c0cdfdd61288f7efdf0561
  support: supports
  summary: 2MPPALtm has a cytosolic reactant and a mitochondrial product. Each side
    contains one 2-methylpropanal. The model list includes S. cerevisiae S288C.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-alcohol-transfer
  kind: database
  reference: BiGG:IBUTOHtm
  locator: '#/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction'
  snapshot_sha256: 6304c985c55007b59a07cca6a0e18d055d212a1df6895623982fbd6991a46163
  support: supports
  summary: IBUTOHtm has one cytosolic isobutanol on the left and one mitochondrial
    molecule on the right. Return to the cytosol uses the reverse direction.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-storage-balance
  kind: database
  reference: RHEA:73291
  locator: RHEA:73293, substrates 73291_R, products 73291_L. Participant_73291 records,
    contains1, location and Compound_1223 and Compound_3249.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The reverse orientation moves one L-valine from out to in concurrent with
    one proton moving from in to out. The RDF maps the two compounds to CHEBI:57762
    and CHEBI:15378. This is the formal antiport option. The equation alone gives
    no yeast specificity.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-release-balance
  kind: database
  reference: RHEA:29703
  locator: RHEA:29704, substrates 29703_L and products 29703_R. Participant_29703
    records, contains1, location and Compound_1223.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The forward orientation transfers one L-valine from in to out. Both sides
    point to CHEBI:57762. No proton term is specified. This representation omits coupling
    and cannot rule it out.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-avt1-background
  kind: primary_source
  reference: DOI:10.1080/09168451.2014.998621
  locator: Table of strains and Fig. 2. Indexed lines 288–299, 352–366 and 535–543.
  snapshot_sha256: 4e3f6f0e9edb0f9b0e52ab02017535179da39d93f4b86f26a054e506f3e56dec
  support: supports
  summary: The uptake comparisons used STY3828 lacking AVT3 and AVT4 and STY4109 additionally
    lacking AVT1. Both derive from STY3807 in the X2180-1B background. The Fig. 2
    caption reports means and SD from three independent experiments.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-avt1-location
  kind: primary_source
  reference: DOI:10.1080/09168451.2014.998621
  locator: Fig. 1C and localization paragraph, pp. 783–784. Indexed lines 389–394
    continued at 328–329.
  snapshot_sha256: 4e3f6f0e9edb0f9b0e52ab02017535179da39d93f4b86f26a054e506f3e56dec
  support: supports
  summary: In cells lacking AVT1, AVT3 and AVT4, a GFP fusion to the amino terminus
    of Avt1 under the ADH promoter overlapped FM4-64 at the vacuolar membrane. This
    fusion and the proteins assayed in vesicles are separate comparisons.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-avt1-pools
  kind: primary_source
  reference: DOI:10.1080/09168451.2014.998621
  locator: Fig. 7A, indexed lines 668–679 and 817–822.
  snapshot_sha256: 4e3f6f0e9edb0f9b0e52ab02017535179da39d93f4b86f26a054e506f3e56dec
  support: supports
  summary: In YPD, the vacuolar amounts of both leucine and valine rose in the avt3Δ
    avt4Δ double mutant and fell on additional loss of AVT1. The comparison joins
    the effects of two exporters and does not measure unidirectional rates.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-avt1-dosage
  kind: primary_source
  reference: DOI:10.1080/09168451.2014.998621
  locator: Fig. 7B, indexed lines 688–697 and 817–822.
  snapshot_sha256: 4e3f6f0e9edb0f9b0e52ab02017535179da39d93f4b86f26a054e506f3e56dec
  support: supports
  summary: In SD plus Cas, additional AVT1 expression increased both vacuolar leucine
    and valine in wild type and in the avt3Δ avt4Δ background compared with their
    respective vector controls.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-avt1-import
  kind: primary_source
  reference: DOI:10.1080/09168451.2014.998621
  locator: Results on uptake and Fig. 2, valine, indexed lines 352–366 and 535–543.
  snapshot_sha256: 4e3f6f0e9edb0f9b0e52ab02017535179da39d93f4b86f26a054e506f3e56dec
  support: supports
  summary: Vacuolar vesicles from the avt3Δ avt4Δ background showed ATP-dependent
    valine uptake. This activity was lost in the avt1Δ avt3Δ avt4Δ background. This
    is an uptake measurement, distinct from the competition comparison in Fig. 6.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-avt1-competition
  kind: primary_source
  reference: DOI:10.1080/09168451.2014.998621
  locator: Fig. 6 and Results on inhibition, indexed lines 601–605, 632–644 and 732–737.
  snapshot_sha256: 4e3f6f0e9edb0f9b0e52ab02017535179da39d93f4b86f26a054e506f3e56dec
  support: supports
  summary: Leucine and valine each moderately inhibited isoleucine uptake. Neither
    inhibitor was the transported tracer. The inhibition constant reported for histidine
    cannot be assigned to either branched-chain amino acid.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-avt1-exchange
  kind: primary_source
  reference: PMID:25747199
  locator: 'Europe PMC MED, #/resultList/result/0/abstractText, exporter mutant, ATP
    dependence and acidification.'
  snapshot_sha256: 77be480067f112cdfa0fe7952e74743de8f6e4d4a0362ae7cb6412ea77b8e7c7
  support: supports
  summary: Adding an AVT1 deletion to an exporter mutant abolished ATP-dependent vesicle
    uptake of isoleucine and histidine. These two substrates also reduced acidification
    in an Avt1-dependent comparison. The authors infer proton exchange for vacuolar
    uptake.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-avt1-gradient
  kind: primary_source
  reference: DOI:10.1080/09168451.2014.998621
  locator: Fig. 5 and Results on quinacrine, indexed lines 589–599 and 627–631.
  snapshot_sha256: 4e3f6f0e9edb0f9b0e52ab02017535179da39d93f4b86f26a054e506f3e56dec
  support: supports
  summary: Isoleucine relieved ATP-dependent quinacrine quenching more strongly in
    vesicles with additional Avt1 than in the vector comparison. This supports proton
    exchange with isoleucine. It supplies no proton count for valine.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-avt34-scope
  kind: primary_source
  reference: PMID:11274162
  locator: 'Europe PMC MED, #/resultList/result/0/abstractText, efflux assignments
    for Avt3, Avt4 and Avt6.'
  snapshot_sha256: dfdef28b46ae0368d7eec4509018486f849052adbebbb9f984ca5d26a5703d3b
  support: supports
  summary: The authors associate Avt3 and Avt4 with release of tyrosine and other
    large neutral amino acids. The abstract names leucine in the Avt1 uptake list.
    It assigns aspartate and glutamate efflux to Avt6.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-avt34-background
  kind: primary_source
  reference: DOI:10.1080/09168451.2014.910095
  locator: Materials and methods, Table 1 and Fig. 2 legend. Indexed lines 74–76,
    83, 101–105 and 267.
  snapshot_sha256: 04dc138562f1fbc574895bd84c9c6663275e0a1475b30bce1d5cbb3c872dc27e
  support: supports
  summary: The double mutant STY3828 lacks AVT3 and AVT4 and derives from X2180-1B
    via STY3807. The study compared empty vector with separate plasmids expressing
    N-terminal GFP fusions to Avt3 or Avt4 from the GPD promoter.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-avt34-localization
  kind: primary_source
  reference: DOI:10.1080/09168451.2014.910095
  locator: Fig. 1A–B and accompanying Results on the vacuolar fraction. Indexed lines
    147–151.
  snapshot_sha256: 04dc138562f1fbc574895bd84c9c6663275e0a1475b30bce1d5cbb3c872dc27e
  support: supports
  summary: The authors localized both GFP fusions to the vacuolar membrane. Each reduced
    neutral amino acid levels in the double mutant. The paper gives no blot image
    for the estimates of overproduction relative to the native promoters.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-avt34-release
  kind: primary_source
  reference: DOI:10.1080/09168451.2014.910095
  locator: Fig. 2, Val, and Results on net efflux. Indexed lines 152–155 and 267.
  snapshot_sha256: 04dc138562f1fbc574895bd84c9c6663275e0a1475b30bce1d5cbb3c872dc27e
  support: supports
  summary: Retained valine label increased with ATP in preloaded double-mutant vesicles
    carrying the vector. It fell rapidly with ATP in separate GFP-Avt3 and GFP-Avt4
    preparations. The rapid fall was absent without ATP. The three comparisons used
    circles, triangles and squares, respectively, with means and SD from three experiments.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-avt34-limits
  kind: primary_source
  reference: DOI:10.1080/09168451.2014.910095
  locator: Figs. 2 and 3, Results on efflux. Indexed lines 152–156 and 267.
  snapshot_sha256: 04dc138562f1fbc574895bd84c9c6663275e0a1475b30bce1d5cbb3c872dc27e
  support: supports
  summary: The release assay covered alanine, valine and proline. It did not test
    leucine. The protonophore and V-ATPase inhibitor comparison in Fig. 3 used alanine.
    The authors propose symport but do not measure a proton ratio for valine.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-vacuole-fraction
  kind: primary_source
  reference: PMID:22972345
  locator: Table 1 and footnotes, p. 120372-2, BY4741. See text on p. 120372-1.
  snapshot_sha256: 7b47c4bf4fd6ef2a7dc01d1ccb45b10de39fa680096c1f5eee5853e95062dbf7
  support: supports
  summary: The vacuolar fraction contained 14.9% of whole-cell valine. The estimated
    concentrations were 3.59 mM in the vacuole and 3.95 mM in cytosol. The calculation
    assumes that vacuoles occupy about a quarter of the cell volume.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-vma-pool
  kind: primary_source
  reference: PMID:22972345
  locator: Table 2, Val row, p. 120372-2. The BY4741 comparison reuses Table 1 data.
  snapshot_sha256: 7b47c4bf4fd6ef2a7dc01d1ccb45b10de39fa680096c1f5eee5853e95062dbf7
  support: supports
  summary: Vacuolar valine amounts in wild type and the vma1Δ strain were 13.0 ± 1.2
    and 27.7 ± 1.4 nmol per 5 × 10⁸ cells, respectively. These are means and SD of
    three experiments. Loss of V-ATPase activity changes several pools and cannot
    identify one transporter.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-vesicles
  kind: primary_source
  reference: PMID:22972345
  locator: Fig. 1, Val panel, and legend on p. 120372-3.
  snapshot_sha256: 7b47c4bf4fd6ef2a7dc01d1ccb45b10de39fa680096c1f5eee5853e95062dbf7
  support: supports
  summary: Preloaded X2180-1B wild-type vacuolar vesicles supplied the valine panel.
    The authors used the avt1Δ strain STY3827 only for isoleucine. Retained radiolabel
    was normalized to the starting amount. The three independent experiments report
    means and SD.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-release
  kind: primary_source
  reference: PMID:22972345
  locator: Fig. 1, Val panel, 4 min. Open and filled circles and open triangles.
  snapshot_sha256: 7b47c4bf4fd6ef2a7dc01d1ccb45b10de39fa680096c1f5eee5853e95062dbf7
  support: supports
  summary: About 45% of preloaded valine label remained with ATP versus roughly 75%
    without ATP. With ATP and the protonophore CCCP, retention was around 70%. These
    values are approximate readings from the plot. The authors attribute net release
    to a gradient-dependent process.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-val-matrix-transfer
  kind: database
  reference: BiGG:VALt2m
  locator: '#/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction'
  snapshot_sha256: 08ed454892d29ba404a15f96fc282b684853c33e2a71c098a813d5bf483d9299
  support: supports
  summary: VALt2m places one L-valine and one proton on each side of the mitochondrial
    boundary. In the forward direction both move into mitochondria.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-keto-transfer
  kind: database
  reference: BiGG:3MOBtm
  locator: '#/bigg_id, #/metabolites, #/reaction_string, #/models_containing_reaction'
  snapshot_sha256: 67cd2133226241cdba18de89d2280dae885f6ef9f49456697b7dd89425758bc0
  support: supports
  summary: 3MOBtm specifies one cytosolic 3-methyl-2-oxobutanoate on the left and
    one mitochondrial molecule on the right. Export uses the reverse direction.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-pdc1-crystal-source
  kind: primary_source
  reference: PMID:19246454
  locator: Results, Overall Structures, Table 1, acknowledgments and coordinate deposit
    statement.
  snapshot_sha256: 06182d62588fcfae1d3c878b066c8b5772e5758b7152e157834af161e89f1586
  support: supports
  summary: The D28A and E477Q Pdc1 models each have one thiamine diphosphate and one
    Mg²⁺ per modeled subunit. The authors discuss possible damage to the E477Q thiazolium
    ring. The crystal models do not measure cofactor occupancy in wild-type cells.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-adh4-metal-assay
  kind: primary_source
  reference: PMID:3282541
  locator: resultList.result[0].abstractText, first two sentences and final sentence.
  snapshot_sha256: f343184bdada32aef4b019227f62210134871b15694c4c6e10d3b61c093746e2
  support: supports
  summary: The authors purified Adh4 after multicopy ADH4 expression in S. cerevisiae.
    Zinc activated the enzyme. Ferrous ions did not activate it in that experiment.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-adh4-iron-proposal
  kind: primary_source
  reference: PMID:17139254
  locator: Discussion, p. 5733, left column, paragraph discussing Adh4 and iron.
  snapshot_sha256: ae512eab8a40af958b3340f4c53851334dec17f1df263deab6634db08a856355
  support: supports
  summary: The authors distinguish the earlier purified zinc-containing enzyme from
    a proposed alternative in cells grown with limited zinc. They describe iron binding
    in the latter condition as one of several explanations for ADH4 induction.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-atlas-construct
  kind: primary_source
  reference: DOI:10.1093/nar/gkt933
  locator: Advance access p. 1, Introduction, right column, GFP library paragraph.
  snapshot_sha256: cd7208baef193038737d86f83a5c589d8fdda3ca52aceeccb7fb0471a4eb86ca
  support: supports
  summary: The atlas used a yeast collection expressing proteins under their natural
    promoters with GFP at the C terminus.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-model-version
  kind: database
  reference: https://bigg.ucsd.edu/api/v2/database_version
  locator: BiGG Models version response, bigg_models_version, api_version and last_updated.
  snapshot_sha256: 8c4e51728ae57c9727c2a00040f313d5e4a0d85948886cf7970e4ae03f7fff63
  support: supports
  summary: The database reports version 1.6.0, API v2, last updated 2019-10-31. The
    signed metabolite entries in five universal reactions agree with iMM904 for S288C.
    The individual model bounds determine which directions are available.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-sekito-abstract
  kind: primary_source
  reference: PMID:25036121
  locator: Europe PMC MED, resultList.result[0].abstractText, final two sentences.
  snapshot_sha256: 677922da5118459501c1d126cc334376222339fcb08cfe4e67023f943f9c73c6
  support: supports
  summary: The abstract distinguishes effects on basic amino acid pools from vesicle
    release of neutral amino acids dependent on Avt3 or Avt4. The substrate list and
    construct details come from the indexed text of the same study.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-image-2006-5
  kind: database
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/5d3c/1679675/730b54c90e7c/zmk0120678730005.jpg
  locator: Yang et al., PMC1679675, Fig. 5B. Leu, Val and Arg rows across the four
    strain columns.
  snapshot_sha256: 7c5de7cbc5563db577def39813b7741ebca5c79fc67aab27a3a5cafcad121648
  support: supports
  summary: The table shows larger vacuolar leucine amounts across the four genotypes,
    with a much smaller change in valine. Values in the Arg row are identical after
    normalization. The graph cannot use these amounts as individual efflux rates.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-image-2017-4
  kind: database
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/efb4/5311416/354d8d683201/zam9991176920004.jpg
  locator: Crépin et al., PMC5311416, Fig. 4A and C. Compare Fig. 5 and the growth-stage
    legend.
  snapshot_sha256: 4a05eafa05846d8f056d31051b32836a233b6afc5029dab7acb7a17eb3712b2d
  support: supports
  summary: The fraction of labeled amino acid in protein depends on both amino acid
    identity and growth stage. This denominator differs from consumed substrate in
    the fate diagrams.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-image-2017-5a
  kind: database
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/efb4/5311416/ad4d43604064/zam999117692005a.jpg
  locator: Crépin et al., PMC5311416, Fig. 5A–C, orange NT marks and labeled valine
    diagram.
  snapshot_sha256: 812626ddf23c7fae13b48afd4b6516049d96e927bf86be9fdcd096e504f80782
  support: supports
  summary: Valine label appears in protein valine, protein leucine, isobutanol and
    isoamyl alcohol. Panel B gives 3% for isobutanol enrichment and panel C assigns
    15.5% of consumed valine to isobutanol.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-image-2017-5b
  kind: database
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/efb4/5311416/624310ba4676/zam999117692005b.jpg
  locator: Crépin et al., PMC5311416, Fig. 5D–F, orange NT marks and leucine diagram.
  snapshot_sha256: 0fc50893a1bffc89cd48756002e458ab8c5fc37b120620e6b2a7c6cdbc07294c
  support: supports
  summary: The labeled leucine experiment occupies the second part of the figure.
    At the end of growth 19% of protein leucine was labeled. The authors assign 77.3%
    of consumed leucine to protein and 21.5% to isoamyl alcohol. The labeled fraction
    of the alcohol is 2%.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-image-2026-3
  kind: database
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4bcb/12897880/06c44e635384/ijms-27-01450-g003.jpg
  locator: PMC12897880, Fig. 3, Yhm2 boxplots and significance marks.
  snapshot_sha256: 0d5df402da1634be2495fa9f4b9e18c998e7270d6d8d886c216f9730b0d918b3
  support: supports
  summary: The leucine row has one star and the valine row has two. The caption concerns
    normalized uptake in oocytes and does not identify exchange substrates or a transport
    direction in yeast.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-image-2026-4b
  kind: database
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4bcb/12897880/b99107d8ff50/ijms-27-01450-g004b.jpg
  locator: PMC12897880, Fig. 4B, Yhm2 column and legend.
  snapshot_sha256: 86aba56ac623722c08c977f75d87228b1a2e36d71406799e81d0499e21b4451b
  support: supports
  summary: The heatmap also marks the two Yhm2 comparisons. The valine cell appears
    salmon, so the two figures should not be combined into a single precise significance
    threshold.
  accessed_at: '2026-12-20T06:47:42.800012Z'
- evidence_id: val-rhea-orientation
  kind: database
  reference: https://ftp.expasy.org/databases/rhea/tsv/rhea-directions.tsv
  locator: Rhea release 142 directions table, master 73291 right-to-left column and
    master 29703 left-to-right column.
  snapshot_sha256: deae1911da372c70ee8fc97992809c7923e63b288a8702fc4396edcb2633fb04
  support: supports
  summary: The table identifies 73293 as the reverse of the displayed antiport equation
    and 29704 as the forward transfer without explicit coupling. The yeast vesicle
    data supply the vacuole interpretation.
  accessed_at: '2026-12-20T06:47:42.800012Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The yeast graph places valine uptake, vacuolar storage and carbon fate
    alongside the Ehrlich reactions. Five NADH assignments remain unresolved.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4105
  evidence_ids:
  - native
  - val-model-pdc
  - val-model-cytosolic-nadh
  - val-model-bat2
  - val-model-bat1
  - val-model-amino-acid
  - val-model-keto-acid
  - val-model-aldehyde
  - val-model-matrix-nadh
  - val-model-alcohol-transfer
  - val-model-aldehyde-transfer
  - val-model-nadph
  - val-model-protons
  - val-model-uptake
  - val-model-access
  - val-direct-recovery
  - val-diet
  - val-tracer
  - val-tracer-branch
  - val-bat-location
  - val-bat-direction
  - val-oac1
  - val-pdc1-d28a
  - val-pdc1-e477q
  - val-adh1-sites
  - val-adh6-sites-a
  - val-adh6-sites-b
  - val-adh4-metals
  - val-bap2-gene
  - val-bap2-protein
  - val-bap2-membrane
  - val-bap2-atlas
  - val-avt1-gene
  - val-avt1-protein
  - val-avt1-membrane
  - val-avt1-atlas
  - val-avt3-gene
  - val-avt3-protein
  - val-avt3-membrane
  - val-avt3-atlas
  - val-avt4-gene
  - val-avt4-protein
  - val-avt4-membrane
  - val-avt4-atlas
  - val-avt4-contact
  - val-atg22-amount
  - val-atg22-limit
  - val-yhm2-gene
  - val-yhm2-protein
  - val-yhm2-membrane
  - val-yhm2-atlas
  - val-yhm2-citrate
  - val-atlas-score
  - val-permease-equation
  - val-bap2-loss
  - val-bap2-copy
  - val-bap2-reporter
  - val-bap2-residual
  - val-bap2-competition
  - val-transport-go
  - val-carrier-host
  - val-carrier-prep
  - val-carrier-result
  - val-carrier-limit
  - val-aldehyde-transfer
  - val-alcohol-transfer
  - val-storage-balance
  - val-release-balance
  - val-avt1-background
  - val-avt1-location
  - val-avt1-pools
  - val-avt1-dosage
  - val-avt1-import
  - val-avt1-competition
  - val-avt1-exchange
  - val-avt1-gradient
  - val-avt34-scope
  - val-avt34-background
  - val-avt34-localization
  - val-avt34-release
  - val-avt34-limits
  - val-vacuole-fraction
  - val-vma-pool
  - val-vesicles
  - val-release
  - val-val-matrix-transfer
  - val-keto-transfer
  - val-pdc1-crystal-source
  - val-adh4-metal-assay
  - val-adh4-iron-proposal
  - val-atlas-construct
  - val-model-version
  - val-sekito-abstract
  - val-image-2006-5
  - val-image-2017-4
  - val-image-2017-5a
  - val-image-2017-5b
  - val-image-2026-3
  - val-image-2026-4b
  - val-rhea-orientation
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Bap2 contributes to cellular uptake and Avt1 to vacuolar uptake. Separate
    tagged Avt3 and Avt4 preparations supported net valine release. Purified Adh2
    reduced the aldehyde with NADH. Cytosolic Bat2 can supply decarboxylation. Adh6,
    Adh7 and Gre2 have substrate-specific NADPH evidence. The activity, localization
    and tracer experiments answer different questions. The model permits movement
    of valine and its keto acid across the mitochondrial boundary without assigning
    a gene to either reaction. The Pdc1, Adh1 and Adh6 coefficients count sites in
    specific structures. The oocyte assay supports testing Yhm2 without establishing
    native direction.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4105
  evidence_ids:
  - native
  - val-model-pdc
  - val-model-cytosolic-nadh
  - val-model-bat2
  - val-model-bat1
  - val-model-amino-acid
  - val-model-keto-acid
  - val-model-aldehyde
  - val-model-matrix-nadh
  - val-model-alcohol-transfer
  - val-model-aldehyde-transfer
  - val-model-nadph
  - val-model-protons
  - val-model-uptake
  - val-model-access
  - val-direct-recovery
  - val-diet
  - val-tracer
  - val-tracer-branch
  - val-bat-location
  - val-bat-direction
  - val-oac1
  - val-pdc1-d28a
  - val-pdc1-e477q
  - val-adh1-sites
  - val-adh6-sites-a
  - val-adh6-sites-b
  - val-adh4-metals
  - val-bap2-gene
  - val-bap2-protein
  - val-bap2-membrane
  - val-bap2-atlas
  - val-avt1-gene
  - val-avt1-protein
  - val-avt1-membrane
  - val-avt1-atlas
  - val-avt3-gene
  - val-avt3-protein
  - val-avt3-membrane
  - val-avt3-atlas
  - val-avt4-gene
  - val-avt4-protein
  - val-avt4-membrane
  - val-avt4-atlas
  - val-avt4-contact
  - val-atg22-amount
  - val-atg22-limit
  - val-yhm2-gene
  - val-yhm2-protein
  - val-yhm2-membrane
  - val-yhm2-atlas
  - val-yhm2-citrate
  - val-atlas-score
  - val-permease-equation
  - val-bap2-loss
  - val-bap2-copy
  - val-bap2-reporter
  - val-bap2-residual
  - val-bap2-competition
  - val-transport-go
  - val-carrier-host
  - val-carrier-prep
  - val-carrier-result
  - val-carrier-limit
  - val-aldehyde-transfer
  - val-alcohol-transfer
  - val-storage-balance
  - val-release-balance
  - val-avt1-background
  - val-avt1-location
  - val-avt1-pools
  - val-avt1-dosage
  - val-avt1-import
  - val-avt1-competition
  - val-avt1-exchange
  - val-avt1-gradient
  - val-avt34-scope
  - val-avt34-background
  - val-avt34-localization
  - val-avt34-release
  - val-avt34-limits
  - val-vacuole-fraction
  - val-vma-pool
  - val-vesicles
  - val-release
  - val-val-matrix-transfer
  - val-keto-transfer
  - val-pdc1-crystal-source
  - val-adh4-metal-assay
  - val-adh4-iron-proposal
  - val-atlas-construct
  - val-model-version
  - val-sekito-abstract
  - val-image-2006-5
  - val-image-2017-4
  - val-image-2017-5a
  - val-image-2017-5b
  - val-image-2026-3
  - val-image-2026-4b
  - val-rhea-orientation
- assessment_id: remaining-gaps
  area: completeness
  topic: Reassessment of previous findings and remaining evidence gaps
  outcome: concern
  summary: Keep the isozyme finding open. Labeled alcohol and changes in total extract
    activity cannot establish the donor and compartment for individual reductases.
    Protein identity, metal binding and model compartment assignments supply separate
    constraints.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4105
  evidence_ids:
  - native
  - val-model-pdc
  - val-model-cytosolic-nadh
  - val-model-bat2
  - val-model-bat1
  - val-model-amino-acid
  - val-model-keto-acid
  - val-model-aldehyde
  - val-model-matrix-nadh
  - val-model-alcohol-transfer
  - val-model-aldehyde-transfer
  - val-model-nadph
  - val-model-protons
  - val-model-uptake
  - val-model-access
  - val-direct-recovery
  - val-diet
  - val-tracer
  - val-tracer-branch
  - val-bat-location
  - val-bat-direction
  - val-oac1
  - val-pdc1-d28a
  - val-pdc1-e477q
  - val-adh1-sites
  - val-adh6-sites-a
  - val-adh6-sites-b
  - val-adh4-metals
  - val-bap2-gene
  - val-bap2-protein
  - val-bap2-membrane
  - val-bap2-atlas
  - val-avt1-gene
  - val-avt1-protein
  - val-avt1-membrane
  - val-avt1-atlas
  - val-avt3-gene
  - val-avt3-protein
  - val-avt3-membrane
  - val-avt3-atlas
  - val-avt4-gene
  - val-avt4-protein
  - val-avt4-membrane
  - val-avt4-atlas
  - val-avt4-contact
  - val-atg22-amount
  - val-atg22-limit
  - val-yhm2-gene
  - val-yhm2-protein
  - val-yhm2-membrane
  - val-yhm2-atlas
  - val-yhm2-citrate
  - val-atlas-score
  - val-permease-equation
  - val-bap2-loss
  - val-bap2-copy
  - val-bap2-reporter
  - val-bap2-residual
  - val-bap2-competition
  - val-transport-go
  - val-carrier-host
  - val-carrier-prep
  - val-carrier-result
  - val-carrier-limit
  - val-aldehyde-transfer
  - val-alcohol-transfer
  - val-storage-balance
  - val-release-balance
  - val-avt1-background
  - val-avt1-location
  - val-avt1-pools
  - val-avt1-dosage
  - val-avt1-import
  - val-avt1-competition
  - val-avt1-exchange
  - val-avt1-gradient
  - val-avt34-scope
  - val-avt34-background
  - val-avt34-localization
  - val-avt34-release
  - val-avt34-limits
  - val-vacuole-fraction
  - val-vma-pool
  - val-vesicles
  - val-release
  - val-val-matrix-transfer
  - val-keto-transfer
  - val-pdc1-crystal-source
  - val-adh4-metal-assay
  - val-adh4-iron-proposal
  - val-atlas-construct
  - val-model-version
  - val-sekito-abstract
  - val-image-2006-5
  - val-image-2017-4
  - val-image-2017-5a
  - val-image-2017-5b
  - val-image-2026-3
  - val-image-2026-4b
  - val-rhea-orientation
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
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
  description: Purified recombinant Adh2 reduced 2-methylpropanal with NADH. The JDY4
    extract panel also supports an Adh2 contribution in that background. It did not
    assay ADH5 overexpression. The ADH1, ADH3, ADH4 and SFA1 extract comparisons leave
    background activity unresolved. Five individual forward assignments and the contributions
    of all six in native compartments remain open.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4105
  field_paths:
  - mechanistic_edges[id=edge-019]
  - mechanistic_edges[id=edge-042]
  - mechanistic_edges[id=edge-061]
  - mechanistic_edges[id=edge-067]
  - mechanistic_edges[id=edge-087]
  - mechanistic_edges[id=edge-090]
  - mechanistic_edges[id=edge-023]
  - mechanistic_edges[id=edge-035]
  - mechanistic_edges[id=edge-040]
  - mechanistic_edges[id=edge-049]
  - mechanistic_edges[id=edge-088]
  - mechanistic_edges[id=edge-094]
  - mechanistic_edges[id=mitochondrial-aldehyde-input]
  - mechanistic_edges[id=mitochondrial-aldehyde-output]
  - mechanistic_edges[id=mitochondrial-aldehyde-to-adh3]
  - mechanistic_edges[id=mitochondrial-alcohol-input]
  - mechanistic_edges[id=mitochondrial-alcohol-output]
  - mechanistic_edges[id=adh3-to-alcohol-return]
  - mechanistic_edges[id=yhm2-val-candidate]
  - mechanistic_edges[id=val-uptake-to-bat2]
  - mechanistic_edges[id=val-release-to-bat2]
  evidence_ids:
  - native
  - valine-label
  - alcohol-panel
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
  - source-bindings
  - adh-genetics
  - adh1-direction
  - adh6-reduction
  - adh7-reduction
  - adh6-zinc-pair
  - adh6-zinc-single
  - tagged-yeast-atlas
  - adh1-identity
  - adh3-identity
  - adh4-identity
  - zap1-identity
  - adh-zinc-response
  - adh1-zinc-sites
  - adh4-metal-comparison
  - adh4-annotation
  - gre2-substrates
  - valine-extracts
  - val-model-cytosolic-nadh
  - val-model-matrix-nadh
  - val-model-aldehyde-transfer
  - val-model-alcohol-transfer
  - val-model-nadph
  - val-aldehyde-transfer
  - val-alcohol-transfer
  - val-tracer
  - val-tracer-branch
  - val-direct-recovery
  - val-carrier-host
  - val-carrier-result
  - val-carrier-limit
  - val-yhm2-citrate
  - val-adh4-metals
  - val-adh4-metal-assay
  - val-adh4-iron-proposal
  - val-adh1-sites
  normalization_reason: The IWD72 spectrum identifies the shared alcohol product.
    The six-gene panel gives only a collective statement about other amino acids.
    These data leave the earlier enzyme-specific rankings unchanged.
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
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-valine-degradation-evidence-levels
    finding_id: isozyme-aldehyde-reduction
  - repository: CultureBotAI/PathwayMech
    review_id: 20261217T093311Z-valine-yeast-isotope-evidence
    finding_id: isozyme-aldehyde-reduction
  - repository: CultureBotAI/PathwayMech
    review_id: 20261219T005553Z-yeast-valine-bat-activity-and-zinc-response
    finding_id: isozyme-aldehyde-reduction
  disposition_reason: Keep the finding open. The model permits aldehyde entry and
    alcohol exit for Adh3. It assigns Adh4 to a cytosolic reaction despite the mitochondrial
    protein annotation. Neither transfer is established in cells. The Yhm2 experiment
    measured amino acid accumulation in oocytes. The Adh6, Adh7 and Gre2 assays used
    NADPH. The metal counts cannot identify a substrate or electron donor.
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
- The two 2002 studies were read as complete article reprints in the Larroy dissertation.
  The visual checks covered Tables 2 and 3 of each reprint. The source hashes identify
  the dissertation PDF.
- FY834alpha Adh6 to S288C Q04894 is a gene-product join. Complete experimental insert/reference
  sequence equivalence was not independently established for either preparation.
- GO:0008106 is broad. The graph restricts it to the stated substrate/cofactor assay
  context and does not claim activity on every possible substrate or an issued exact
  NADPH Rhea equation.
- The Adh7 zinc assignment relies on similarity. The 1PIW and 1PS0 coordinate files
  directly show two modeled zinc sites per Adh6 chain. These structures do not measure
  zinc occupancy in the separate 2002 assay preparation.
- The unchanged transaminase, decarboxylase, mitochondrial transport, strain and source-access
  limits retain the complete predecessor reading scope.
- The recombinant Gre2 screen gives a single relative activity at 15 mM 2-methylpropanal.
  It reports no aldehyde-specific Km, error estimate, substrate-free blank or direct
  isobutanol measurement for this row. The yeast DNA donor strain is unspecified in
  the cloning paragraph.
- The 1998 Results identify glucose for the tracer experiment while the Fig. 1 caption
  names ethanol. The isotope assignments agree. Table II explicitly lists the carbon
  source separately for each reported strain.
- The localization studies used endogenous proteins, targeted fusions and a GFP collection
  under different conditions. A below-threshold control cannot establish redistribution.
  Tagged Pdc6 scored nuclear in all six atlas columns despite the cytoplasmic annotation.
- The mixed nitrogen experiment cannot identify an individual amino acid as the signal
  for every regulator. Some promoter effects are indirect. The Lys substitutions and
  PLP-supplemented activity assays do not determine PLP occupancy.
- The upstream zinc response and the metal assignments do not allocate aldehyde reduction
  among the enzymes. In the zap1 mutant, recovery of ADH3 RNA during zinc limitation
  did not restore the Adh3-HA signal to its zinc-replete level.
- The recombinant Pdc1 and Adh1 structures establish modeled contacts. They do not
  measure wild-type intracellular occupancy, kinetic rates for the pathway intermediates
  or transport between compartments.
- S288C identifies the reference proteins. The X2180-1B, SEY6210, BY4741, EC1118 and
  IWD72 comparisons address different preparations and conditions. Bap2 uptake, reporter
  induction and the early Avt substrate lists were checked at abstract level.
- For Tone et al. and Sekito et al., the indexed publisher text gave methods, results
  and captions. The publisher PDFs could not be inspected visually. Each record of
  an abstract and an associated extract represents a single study. The N-terminal
  transporter fusions and C-terminal atlas reporters have different contexts.
- The Yhm2 screen measures accumulation in oocytes. The comparison with reconstituted
  citrate exchange leaves amino acid direction, exchange and physiological relevance
  in yeast unresolved. The iMM904 assignment of YBR036C in the NADPH reaction identifies
  CSG2. It cannot establish turnover by that protein or substitute for the assays
  of Adh7 and Gre2.
- Ion counts balance equations or identify modeled sites. The transport experiments
  did not establish the six added proton roles at the stated ratios. The graph treats
  each transfer between transport and metabolism as conditional.
- The wild-type valine retention estimates are approximate readings of a published
  plot. The individual Avt3 and Avt4 comparisons used tagged proteins. The Rhea equations
  represent the antiport hypothesis for uptake and net valine movement for release.
  Neither equation establishes a yeast carrier or excludes additional coupling.
- At the end of growth in EC1118, 15.5% uses consumed valine as denominator and 3%
  uses all isobutanol. Figure 5 and the text differ on protein incorporation. The
  underlying supplemental tables were unavailable. The heatmap and boxplots in the
  Yhm2 study do not provide a consistent significance threshold for valine.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261219T005553Z-yeast-valine-bat-activity-and-zinc-response
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- Separate vesicle experiments show net valine release with either GFP-Avt3 or GFP-Avt4.
  The assays do not determine a proton ratio or identify the mitochondrial symporter.
  Adh2 has forward evidence. The other five NADH assignments remain open.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
