# Scientific successor review of carnitine shuttle

- Review: 20261219T152806Z-yeast-carnitine-uptake-and-ester-exchange
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-19T15:28:00.702592Z
- Finished UTC: 2026-12-19T15:28:06.201766Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The yeast graph separates cellular carnitine uptake from Crc1 exchange and Cat2 chemistry. Hnm1 and Agp2 have distinct uptake evidence. The two deposited Yat2 proteins differ from the reference. Yat2 turnover, Yat1 membrane orientation and the route from peroxisomes to the mitochondrial inner membrane remain open.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 4f0dc317738ca52c354f9aadf5158aabea6547f6.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-4 | data/pathways/carnitine-shuttle.yaml | maintained | carnitine shuttle |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-4 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-4 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-compartment-and-mannose-release-1219/kgx | passed | True | gomodel:YeastPathways_PWY3O-4 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-4 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-4 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-4 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-4 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-4 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-4 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-4 | 8448 passed, 3 skipped, 22 warnings in 11310.00s (3:08:29) |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-4 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY3O-4.

The yeast graph separates cellular carnitine uptake from Crc1 exchange and Cat2 chemistry. Hnm1 and Agp2 have distinct uptake evidence. The two deposited Yat2 proteins differ from the reference. Yat2 turnover, Yat1 membrane orientation and the route from peroxisomes to the mitochondrial inner membrane remain open.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-4.

The original Crc1 figures and tables distinguish self-exchange, counter-exchange and competition. The deposited sequence agrees with both reported peptides. Separate tagged Cat2 comparisons support dual distribution and a reporter-specific proximity effect. The FY23 rescue and the Yat2 variant phenotype support conditional pathway roles. The exchange class, acetyl substrate and tracer identity agree across Rhea, ChEBI and the primary paper. Both Yat2 translations were checked against P40017. The study allele shares three differences from S288C with the P58R variant. The two independent transferase directions follow the selected reaction forms. Contact fractions were recomputed from the original data sheets.

### Reassessment of previous findings and remaining evidence gaps

completeness: concern. Targets: gomodel:YeastPathways_PWY3O-4.

Retain all three findings. The graph marks the proposed Yat1 chemistry and unmeasured handoffs as predictions. The retained Yat2-related equation has no catalyst, assigned activity compartment or outgoing causal connection.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-4.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### yat2-catalysis: Cytosolic Yat2 and its conditional shuttle role are established, while direct catalysis remains unresolved

major / open / confirmed; issue key: carnitine-shuttle-20261212-yat2-catalysis.

The Yat2 proteins in Table S3 differ only at position 58 but both differ from the S288C sequence at three other positions. The single-copy and multicopy comparisons were below detection. The ethanol-grown strain retaining YAT2 alone among the three candidate genes also gave no detectable activity. A separate growth comparison distinguishes the variant from the deletion despite similar total extract activity. The FY23 equal-cell result remains relevant to pathway function. No preparation establishes intrinsic Yat2 turnover.

### yat1-topology: The DL-1 sequence is resolved while Yat1 membrane location and sidedness remain open

minor / open / confirmed; issue key: carnitine-shuttle-20261212-yat1-topology.

The DL1 immunoblot identifies a mitochondrial band absent from the disruption controls. Protease reached externally supplied labeled protein, but intracellular targeting during translation remains possible. The ungraded inner-membrane orientation, the organelle-level fluorescence and the empty experimental subcompartment fields cannot resolve this difference. Leakage also prevents attribution of the intact mitochondrial rate to Yat1 alone.

### shuttle-membrane-transfer: Peroxisomal exit and outer-mitochondrial transfer remain unidentified

minor / open / confirmed; issue key: carnitine-shuttle-20261212-shuttle-membrane-transfer.

The purified carrier exchanged labeled carnitine against the acetyl ester. Its physiological direction and the two links to mitochondrial Cat2 are inferred. The surface uptake experiments, Pex34 tracer distribution and Cat2 positioning comparisons do not trace passage across the peroxisomal or outer mitochondrial membrane. Nor do they identify which protein carries the remaining Agp2-dependent cell uptake.

## Recommended Actions And Acceptance Checks

### resolve-yat2-catalysis

Seek direct product measurements for a sequence-identified Yat2 preparation, with the corresponding detection limit and controls. Distinguish the two study proteins from S288C and separate cellular growth from catalytic turnover.

- Resolve the exact enzyme/substrate or compartment question with inspected primary evidence.
- Identify donor, expression host, tag, mutation/truncation and assay conditions.
- Separate negative assays, genetic requirement, extract activity, purified turnover and structural models.

### resolve-yat1-topology

Seek strain-specific evidence that resolves the membrane and exposed face of endogenous Yat1. Keep the mitochondrial fraction and the separate post-translational binding experiment distinct.

- Resolve the exact enzyme/substrate or compartment question with inspected primary evidence.
- Identify donor, expression host, tag, mutation/truncation and assay conditions.
- Separate negative assays, genetic requirement, extract activity, purified turnover and structural models.

### resolve-shuttle-membrane-transfer

Seek evidence that distinguishes peroxisomal exit from outer mitochondrial passage of acetylcarnitine. Keep the Crc1 counter-exchange, plasma membrane uptake, interorganellar proximity and downstream oxidation measurements separate.

- Resolve the exact enzyme/substrate or compartment question with inspected primary evidence.
- Identify donor, expression host, tag, mutation/truncation and assay conditions.
- Separate negative assays, genetic requirement, extract activity, purified turnover and structural models.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/carnitine-shuttle.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 62 top-level edges and 43 references. The original Crc1 figures and tables distinguish self-exchange, counter-exchange and competition. The deposited sequence agrees with both reported peptides. Separate tagged Cat2 comparisons support dual distribution and a reporter-specific proximity effect. The FY23 rescue and the Yat2 variant phenotype support conditional pathway roles. |
| predecessor | reviews/structured/20261218T012138Z-yeast-carnitine-tracer-and-rescue/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Retain all three findings. The graph marks the proposed Yat1 chemistry and unmeasured handoffs as predictions. The retained Yat2-related equation has no catalyst, assigned activity compartment or outgoing causal connection. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-4; .temp/causal-graphs-2026-12-10/yeast-compartment-and-mannose-release-1219/final-projection-reading.json and .temp/causal-graphs-2026-12-10/yeast-compartment-and-mannose-release-1219/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. All protein mappings are unchanged. The article and the atlas workbook retain their record-specific checksums. |
| source-bindings | research/causal_graphs/2026-12-10/yeast-compartment-and-mannose-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | The original Crc1 figures and tables distinguish self-exchange, counter-exchange and competition. The deposited sequence agrees with both reported peptides. Separate tagged Cat2 comparisons support dual distribution and a reporter-specific proximity effect. The FY23 rescue and the Yat2 variant phenotype support conditional pathway roles. |
| yat1-deposit | NCBIProtein:CAA52647.1 https://www.ncbi.nlm.nih.gov/protein/CAA52647.1; Protein flat file, source, CDS /coded_by and ORIGIN. | supports | The historical YAT1 CDS from DL-1 encodes the deposited 688-residue CAA52647.1 protein. |
| yat1-primary-cds | ENA:X74553.1 https://www.ebi.ac.uk/ena/browser/view/X74553.1; EMBL FT source and CDS qualifiers, author and journal lines. | supports | The original sequence deposit lists DL-1, the 1993 authors, and the Yat1 translation. Its amino acid sequence matches CAA52647.1. |
| s288c-yat1-comparison | UniProtKB:P80235 https://www.uniprot.org/uniprotkb/P80235; 687-residue sequence, five sequence conflicts referencing CAA52647, and EMBL cross-reference. | supports | Applying the changes at positions 25, 392, 595–596, 653 and 660 to S288C Yat1 reproduces the complete DL-1 translation. |
| fy23-gfp-imaging | PMID:18427809 https://doi.org/10.1007/s00294-008-0191-0; Original article pp. 352–354, fluorescent microscopy and Figure 3. Compare panel labels and caption with Results. | supports | Native-promoter C-terminal GFP fusions in FY23 associate Yat1 with mitochondria and place Yat2 in the cytosol. The Yat1/Cat2 caption letters are reversed relative to the panel labels. Signals and marker permit organelle-level inference. |
| fy23-deletion-rescue | PMID:18427809 https://doi.org/10.1007/s00294-008-0191-0; Complementation Results p. 354, Figures 4 and 5A–C, strain-layout key p. 356. | supports | In each corresponding cit2 double mutant the cognate untagged gene restored growth on carnitine-supplemented nonfermentable medium. Cross-complementation failed. This experiment supports a conditional contribution to pathway function. |
| yat1-submitochondrial-table | PMID:28658629 https://doi.org/10.1016/j.celrep.2017.06.014; Original Table S1, Results - Summary of Study, headings and YAR035W row 224, especially M/T, BE–BJ. | supports | The mitochondrial-proteome flag is present and the reference sequence agrees with P80235. The inner-membrane annotation flag predates the experimental subcompartment assignment columns, which are blank for this protein. |
| yat2-swiegers-original | PMID:11329169 https://doi.org/10.1002/yea.712; Original publisher PDF, pp. 588–593, Materials and methods, Figures 1–3 and Table 3. | supports | The YER024W subclone complements CPAM-6 growth. The FY23-versus-yat2Δ extract difference uses equal harvested cells and an NADH-coupled total activity readout. |
| yat2-same-laboratory-assays | hdl:10019.1/4611 https://hdl.handle.net/10019.1/4611; Stellenbosch original dissertation, Chapter 7, printed p. 137. | supports | Franken describes negative Yat1/Yat2 activity tests using spectrophotometry and ES-MS. The thesis gives a Cat2 fraction of at least 95% and explicitly labels the underlying data unshown. |
| yat2-cenpk-extracts | PMID:27143389 https://doi.org/10.1128/mbio.00520-16; Tables 1 and 4 and Results on Yat2-dependent activity. | supports | Yat2-only ethanol extracts and single-copy/multicopy expression of WT or variant Yat2 are below 0.01 µmol per mg protein per minute. Whole-pathway, wild-type ethanol and CAT2 plasmid controls give positive signals. |
| yat2-construct-supplement | DOI:10.1128/mBio.00520-16 https://doi.org/10.1128/mbio.00520-16; Original Table S3 DOCX, two YAT2 rows, underlined coding regions and full expression cassettes. | supports | Wild-type and variant inserts differ at a single base. ORF C173G yields P58R. Tables 1 and 4 link the constructs to pUDE390/pUDE391 and the respective single-copy strains. |
| yat2-cytosolic-atlas | PMID:24150937 https://doi.org/10.1093/nar/gkt933; Proteome summary, Sheet1, header and YER024W/YAT2 row 1394, columns F/K/P/U/V/AA. | supports | All six localization columns assign the tagged protein to the cytosol, independently corroborating the separate FY23 GFP observation. |
| yat2-library-accession | PMID:15090613 https://pubmed.ncbi.nlm.nih.gov/15090613/; Materials and Methods, the SOI3 complementation screen, ATCC accession 77162. | supports | The same accession is identified as a YPH1 CEN ARS LEU2 genomic library. The catalogue join establishes the source library and leaves the exact historical insert and FY23 endogenous allele unresolved. |
| cat2-ps142-fraction | PMID:8420957; Printed pp. 1826–1827, PSY 142 disruption, Table I, Table II and Figure 5. | supports | Galactose-grown parent and CAT-disrupted PSY 142 gave mitochondrial activity of 550 ± 10 and 3 ± 2, whole homogenate 250 ± 10 and 12 ± 3, and cytosol 30 ± 5 and 30 ± 7 nmol/min/mg. The parental mitochondrial band was absent in the deletion. Parental acetylcarnitine was 43.5 nmol/g wet weight and the disrupted preparation was below detection, printed as 0.0. |
| cat2-oleate-product | PMID:7628448; Printed pp. 3473–3474, Figure 2, Table I; p. 3478, strain and CAT assays. | supports | In oleate-grown BJ1991 roughly 95% of homogenate activity was in the organellar fraction and at least 25% of organellar activity was peroxisomal on average. Wild-type and disrupted lysates measured 300 ± 30 and 18 ± 5 nmol/min/mg. Acetylcarnitine derived from labeled acetyl-CoA was separated on a column and counted. No significant deletion activity was reported in either organelle gradient peak, with data unshown. |
| cat2-carbon-source-start | PMID:7628448; Figures 3, 6 and 7 on pp. 3475–3476, Discussion p. 3477, constructs and primer extension p. 3478. | supports | Native oleate-grown cells had additional transcript starts between the two AUGs. Glycerol-grown cells showed mitochondrial-marker-associated CAT, with a similar acetate result described but unshown. The 66-bp-shorter construct started at the second AUG and gave peroxisomal activity under CTA1. Native peroxisomal N-terminal identity remains inferred. |
| fy23-cat2-background | PMID:15155769; Original JBC PDF pp. 33900–33901, yeast expression system and fluorometric assay, Fig. 3 p. 33903. | context_only | The FY23 cat2 deletion retained YAT1 and YAT2. The authors report no detectable background transferase in their expression system. CoA release was assayed with a no-carnitine blank. Heterologous rat CrAT provided the positive preparation. |
| fy23-cat2-background-controls | hdl:2445/36278; University of Barcelona original results chapter, printed pp. 99–100, sections 3.1–3.2. | context_only | The author identifies the galactose-grown pYES control and separately reports heterologous positive-control activities of 392 nmol/min/mg in mitochondrial-enriched pellet and 250 in supernatant. This is the same laboratory experiment, with no quantitative Yat-specific bound. |
| yat1-isotonic-percent | PMID:8262985; Printed p. 27437 Results following Figure 9 and adjoining Table I, from retained page-indexed original PDF reader text. | context_only | About 20% of the translated label remained mitochondria-associated after two washes in the separate import assay. The reported intact-to-lysed percentages for DL1 parental, multicopy and disruption backgrounds were 12.8%, 11.3% and 8.1%, respectively. Leaked inner activity remained in intact preparations, including the deletion, precluding an estimate of purified Yat1 turnover or native membrane orientation. |
| crc1-yeast-identity | UniProtKB:Q12289; UniProtKB Q12289, entry 182, genes/0 and cross-references 21, 35 and 37. | supports | The S288C CRC1 entry maps YOR100C to SGD S000005626. Both direct-assay GO annotations cite the same van Roermund study. |
| cat2-yeast-identity | UniProtKB:P32796; UniProtKB P32796, entry 205, genes/0 and cross-reference 18. | supports | The S288C entry maps CAT2 to SGD S000004506 and lists CAT and YCAT as synonyms. It does not establish a sequence for the BJ1991 plasmid. |
| crc1-nh-localization | PMID:10545096; Chapter 4 reprint, p. 52, Figure 2A–D, localization Results and p. 58, epitope tags. | supports | The N-terminally NH-tagged product associated with the mitochondrial marker and labeled cristae. The authors report complementation by this tagged construct. |
| cat2-crc1-shuttle-growth | PMID:10545096; Chapter 4 reprint, pp. 51–52, Table I, double-deletion controls and CDAT mutant rows. | supports | CIT2 restored growth on oleate to both double mutants. CAT2 rescued cit2 cat2 and YOR100C rescued cit2 cac. They did not substitute for each other. |
| crc1-oleate-oxidation | PMID:10545096; Chapter 4 reprint, p. 53, Figure 3, Results and legend. | supports | Only the combined loss of CIT2 and YOR100C severely impaired the oleate readout. Either gene restored it. The readout included soluble products and carbon dioxide. |
| crc1-acetylcarnitine-oxidation | PMID:10545096; Chapter 4 reprint, p. 53, Figure 4A and Results. See pp. 57–58 for strain identity and Enzyme assays. | supports | Labeled acetylcarnitine supplied to spheroplasts yielded labeled carbon dioxide. Deleting YOR100C severely reduced the signal with or without CIT2. Complementation restored it. The assay bypassed peroxisomal synthesis. |
| crc1-exchange-tracer | PMID:10622748; Palmieri et al., derived publisher text, pp. 474–475, indexed lines 158, 162, 198 and 206. | supports | External acetylcarnitine stimulated efflux of labeled carnitine. Internal acetylcarnitine supported uptake of external labeled carnitine. The authors proposed the physiological direction from the exchange measurements. |
| carnitine-peroxisome-pools | PMID:41612055; Košir et al. (2026), pp. 3–7, Data analysis, Overview of the metabolomics data, carnitine Results, Figure 2b, d and e and its legend. | context_only | Whole-cell metabolite comparison in acetate-grown yeast. Relative to wild type, pex3 cells had carnitine at 0.69 and acetylcarnitine at 1.13. The latter falls below the stated absolute log2 effect threshold of 0.2. Neither the pool measurements nor the schematic establishes passage across an individual membrane. |
| cat2-alternative-initiation | UniProtKB:P32796; #/comments/4/isoforms/1, #/features/10, #/sequence/value | supports | The peroxisomal isoform P32796-2 lacks residues 1–22. The next methionine is residue 23 of the displayed 670-residue sequence. The annotated event is alternative initiation. |
| yat1-annotation-grade | UniProtKB:P80235; #/comments/3/subcellularLocations/0 | supports | The reviewed comment places peripheral Yat1 at the inner membrane on the intermembrane side. That entry gives no evidence code for this location, topology or orientation. |
| yat2-reference-comparison | UniProtKB:P40017; #/sequence/value / #/comments/1/reaction/evidences/0, #/uniProtKBCrossReferences/32 | supports | Compared residue by residue to the two Table S3 translations, P40017 has G14, C32 and D215 where both study proteins have E14, R32 and G215. P58 agrees with the first translation. The second has R58. This comparison does not assign functional effects to the shared differences. The curated equation carries ECO:0000305 and the GO:0004092 activity assignment carries IMP. Both cite PMID 11329169. These annotations depend on the same genetic and extract study. |
| cat-disruption-ester-pools | PMID:8420957; Kispál et al., p. 1827, Table II and first Results paragraph | supports | In galactose-grown PSY 142, parental and disrupted cells had free carnitine pools of 73.5 and 63.8 nmol/g wet weight. The acid-soluble ester readout changed from 43.5 to below detection. These are cell pools without compartment resolution. |
| cat2-terminal-deletions | PMID:7628448; Elgersma et al., pp. 3474–3476, Table II, Figure 3D and Figure 5 / Elgersma et al., pp. 3474–3475, Table I, ΔN-CAT-ΔC and Figure 3 legend | supports | After removal of both targeting sequences the activity peak still followed the peroxisomal marker. The organellar fraction contained 40–60% of activity in ycat and pas7 ycat, versus 5–15% in pas10 ycat. The PAS10 two-hybrid signal also persisted after AKL removal. The double truncation was expressed from the CTA1 promoter in ycat. It retained 3,350 nmol/min/mg total activity. The panel D peak represents activity of a modified protein rather than the distribution of a wild-type isoform. |
| crc1-original-efflux | PMID:10622748; Palmieri et al., pp. 473–475, section 2.4 and Figure 2, open and filled circles, section 3.2 / Palmieri et al., p. 474, Table 2, 13 mM internal substrates, none and legend / Palmieri et al., p. 474, Figure 3, and p. 475, section 3.3, carnitine exchange | supports | The filled circles show loss of intraliposomal tritiated carnitine after addition of external L-acetylcarnitine. The reported rate was 1,612 counts/min/min with 0.2 mM acetylcarnitine versus 112 with buffer. Slow efflux persisted without external substrate. Uptake of external tritiated carnitine was 8,890 with internal L-carnitine, 6,446 with L-acetylcarnitine, 6,090 with L-propionylcarnitine and 83 without internal substrate, in µmol per 15 min per g protein. The stereoisomer mixtures have separate rows. With 20 mM internal carnitine, the mean apparent Km for external carnitine was 1.9 ± 0.2 mM across ten experiments. Acetylcarnitine and propionylcarnitine competed with carnitine uptake, with Ki values of 1.5 ± 0.2 and 2.0 ± 0.1 mM. These are inhibition constants, not transport Km values for the esters. |
| cat2-reverse-equation | RHEA:21136; Rhea 142 RDF, rh:21138 rh:substrates rh:21136_R and rh:products rh:21136_L. Master rh:21136 rh:directionalReaction rh:21138. | supports | The approved reaction uses master 21136 from side R to side L. Its equation is O-acetyl-(R)-carnitine + CoA =&gt; (R)-carnitine + acetyl-CoA. |
| yat2-study-translations | DOI:10.1128/mBio.00520-16; Table S3, first two data rows, complete inserts and underlined open reading frames | supports | The two 4,247-base inserts differ only at coding base 173. Each underlined coding region translates to 923 residues and a stop. The substitutions relative to S288C are shared except for the proline-to-arginine change at position 58 in the second protein. |
| peroxisome-exit-screen | PMID:10545096; Van Roermund et al., chapter 4 reprint, p. 57, Discussion, paragraph following the CAC name / Van Roermund et al., chapter 4 reprint, pp. 54 and 56, Figure 8A, BJ1991 series / Van Roermund et al., chapter 4 reprint, pp. 54 and 58, Figure 5 and epitope tagging | supports | The screen did not identify a separate acetylcarnitine exporter in the peroxisomal membrane. The authors consider permeability, redundancy and dual targeting. The location of the tagged carrier did not support the dual-targeting explanation. Uptake of L-[1-¹⁴C]carnitine was nearly abolished in agp2 cells and restored by AGP2. The wild type carrying the plasmid also showed increased uptake. The assay measured whole cells. Immunogold labeled the plasma membrane and ER in oleate-induced cells expressing Agp2 with a C-terminal HA tag from a single-copy plasmid. The text also reports vacuolar labeling. The tagged plasmid complemented the growth defect. |
| crc1-inward-exchange | RHEA:49926; Rhea RDF, 49926 substrates 49924_R, products 49924_L. Each side has two contains1 entries with locations for compounds 4231 and 8726. | supports | The class equation exchanges one external O-acyl-(R)-carnitine for one internal (R)-carnitine. It specifies the formal ratio. The acetyl group, organelle and carrier identity require separate evidence. |
| crc1-deposited-translation | NCBIProtein:CAB64359.1; AJ250124.1, RN [2] RX PUBMED, FT source 1..984, FT CDS /gene, /protein_id, /translation and /db_xref | supports | The record links PMID 10622748 to SEY6210 genomic DNA. Its crc1 translation CAB64359.1 matches Q12289 at all 327 positions and contains both reported peptides. This checks the deposited sequence. It does not substitute for sequencing the entire tagged preparation. |
| acetylcarnitine-identity | CHEBI:57589; OLS4 term, #/obo_id, #/label, #/description/0 and #/annotation/generalized_empirical_formula/0 | supports | CHEBI:57589 is the acetyl member of the O-acyl-L-carnitine class and has formula C9H17NO4. This identifies the specific ester represented in the generic exchange reaction. |
| hnm1-transport-phenotype | UniProtKB:P19807; #/uniProtKBCrossReferences/38 | supports | SGD assigns GO:1901235 to Hnm1 from the mutant phenotype in PMID 23755272. The annotation and Figure 3B describe the same evidence. |
| agp2-transport-regulation | UniProtKB:P38090; #/uniProtKBCrossReferences/40 | supports | The SGD mutant-phenotype cross-reference assigns positive regulation of carnitine transport to Agp2 on the basis of PMID 23755272. |
| carnitine-uptake-definition | GO:1901235; #/results/0/definition/text, #/results/0/aspect and #/results/0/children | supports | The molecular function moves (R)-carnitine across a membrane. The antiporter GO:0005476 is a narrower child term. The broad definition specifies neither coupling nor direction. |
| hnm1-agp2-deletion-comparison | PMID:23755272; PMC3670898, Results s3c, text and Figure 3B / PMC3670898, Results s3c, Figure 3A and s3d, Figure 4 | supports | Loss of HNM1 reduced the velocity of carnitine uptake by 40–50% relative to the parent. The authors report complete deficiency in agp2Δ. Hnm1 alone does not account for the Agp2-dependent signal. HNM1 transcript was barely detectable in agp2Δ while ACT1 remained comparable. Multiplex expression analysis also found lower HNM1 expression. This supports an indirect contribution of Agp2 to uptake. |
| agp2-osmotic-context | PMID:12132580; #/resultList/result/0/abstractText, AGP2 and uptake responses to NaCl | supports | The authors report reduced AGP2 expression under osmotic stress and reduced carnitine uptake with NaCl. This cellular response does not identify a coupled ion or an isolated transport protein. |
| uptake-tracer-panel | DOI:10.1371/journal.pone.0065717.g003; Figure 3B, filled circles, inverted triangles and open circles, 0–20 minutes | supports | The parent and hnm1Δ traces separate by the first sampled interval after zero. At 20 minutes the hnm1Δ signal is approximately half the parental signal. The agp2Δ trace stays near baseline throughout. |
| hnm1-reporter-control | PMID:24187140; PMC3861658, Tables 1 and 2, PMY764, HNM1 and HNM1-GFP rows, Results sec16 | supports | The study identifies the C-terminal Hnm1-GFP fusion at the chromosomal locus. The BY4741 strain list includes PMY764. Choline uptake was 10.1 ± 0.2 with untagged Hnm1 and 11.1 ± 0.2 with Hnm1-GFP, in pmol per minute per million cells. |
| cat2-proximity-scoring | PMID:38377076; PMC10906886, Methods, quantification of microscopic data, paragraph on genotype masking | supports | Scoring was blind to genotype. A peroxisome was classified as mitochondria-associated if the two marker signals had no black pixels between them. This criterion measures spatial association. It cannot identify a membrane-binding pair or a transported molecule. |
| cat2-carbon-dependent-abundance | PMID:41686312; PMC12904895, Table 1, YML042W and Results Par34 | supports | The estimates for Cat2 were 37,451 ± 5,498 copies per cell on oleate and 2,574 ± 2,130 on glucose, a reported 14.5-fold ratio. The calculation covers whole cells and cannot assign copies to either form. |
| cat2-proximity-comparison | DOI:10.1371/journal.pbio.3002508; g002.jpg Figure 2C and S1 Data, s027.xlsx, sheets 2C(up) and 2C(down), A2:C31 / S2 Figure, s002.tif, panel C upper left and S1 Raw Images, s028.pdf p. 4, blot 8 / g002.jpg Figure 2G and S1 Data, s027.xlsx, 2G!A2:C46 | supports | With Cat2-RFP-HA versus Cat2-RFP-HA-PTS the mean fractions of mitochondria-associated peroxisomes were 0.618 and 0.807. Mean peroxisome counts per cell were 4.48 and 3.28. Each comparison has three groups of five images. The reported p values are 0.019 and 0.004. Endogenously tagged Cat2-3×Myc-PTS appears in early Por1-rich fractions and later fractions that contain Ant1-YFP. The gradient supports dual distribution. It does not distinguish the inner membrane from the mitochondrial matrix. Control, Cat2-3×Myc-PTS and Pxp2-3×Myc-PTS gave mean fractions of 0.546, 0.589 and 0.629. The Cat2 comparison with control is marked nonsignificant. The p = 0.0069 bracket compares Pxp2 with control. |
| contact-site-scope | GO:0160189; #/results/0/definition/text and #/results/0/aspect | supports | The peroxisomal–mitochondrial contact site is defined at the peroxisomal and outer mitochondrial membranes. The assay uses organelle markers and does not resolve the membrane gap. |
| tether-requirement | GO:0160190; #/results/0/definition/text and #/results/0/aspect | supports | This molecular function requires binding that brings the two membranes together. A change in the fraction of neighboring peroxisomes does not alone establish that function. |
| oleate-fractions | PMID:8405946; #/resultList/result/0/abstractText, carbon-source comparison and fractionation | supports | Activity was tenfold higher on oleic acid than on glucose. Peroxisomal, mitochondrial and cytosolic fractions all had activity on oleic acid. The study does not assign a single gene to the three fractions. |
| mitochondrial-matrix-preparation | PMID:1892891; #/resultList/result/0/abstractText, subcellular distribution | supports | The authors placed about 80% of the measured enzyme in mitochondria and localized mitochondrial activity to the matrix. This supports a matrix pool. It does not establish attachment to the inner membrane or identify a sequence. |
| octanoate-products | PMID:29720625; PMC5932058, Figure 5c–d and Results Par38–39 | supports | With the contact reporter, Pex34 overexpression increased the share of label recovered as CO₂. Loss of CIT2 returned it near baseline. Loss of CAT2 partially reduced the increase. The stacked bars show relative distribution, without an absolute interorganellar transfer rate. |
| acetylcarnitine-pool-scope | PMID:41612055; Košir et al., pp. 3–7, Data analysis, carnitine Results and Figure 2b, d–e | supports | The pex3 to wild-type abundance ratios were 0.69 for carnitine and 1.13 for acetylcarnitine. The latter is below the study’s absolute log₂ effect-size threshold of 0.2. The acetate-grown cell pools do not report membrane transport or a specific reaction rate. |
| crc1-exchange-class | GO:0005476; #/results/0/definition/text and xrefs, RHEA 49924 | supports | GO specifies exchange with an acylcarnitine class between the cytoplasmic and mitochondrial sides. Rhea gives the class stoichiometry. Crc1 experiments identify acetylcarnitine as a substrate. |
| shuttle-directions | https://ftp.expasy.org/databases/rhea/tsv/rhea-directions.tsv; Rhea 142 direction table, masters 21136 and 49924, columns RHEA_ID_LR and RHEA_ID_RL. | supports | Ester formation uses 21137 and the matrix model uses 21138. Inward transport of the acylcarnitine follows 49926. Stoichiometry and direction are formal properties of the selected equations. |
| hnm1-surface-images | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4e3f/3861658/a41a51810189/zbc0021470440002.jpg; PMC3861658 Figure 2B, Hnm1-GFP images over 0–90 minutes. | supports | The surface signal decreases with choline. It is retained in the inhibitor comparison. These images establish plasma membrane localization in a choline experiment. |
| pex34-product-figure | https://pmc-oa-opendata.s3.amazonaws.com/PMC5932058.1/41467_2018_3957_Fig5_HTML.jpg; PMC5932058 Figure 5d, stacked columns for the contact reporter and Pex34 comparisons. | supports | The carbon dioxide share rises from about 27% to 54% with Pex34 overexpression. The cit2 and cat2 comparisons give about 26% and 36%, respectively. These are approximate fractions of recovered products. |
| peroxisome-position-scope | GO:0060151; QuickGO, GO:0060151, #/results/0/definition/text and aspect. | supports | This biological process includes maintaining the position of the organelle. The measured proximity phenotype does not by itself establish direct binding between membranes. |

## Limits And Additional Notes

- The 2008 Fig. 3 caption reverses the Yat1 and Cat2 panel letters. The Results, panel markings, and weak Yat1 signal support organelle association only.
- Both deposited YAT2 coding regions translate to 923 residues. The study wild-type allele differs from S288C, and no sequence comparison here establishes the exact FY23 allele or the historical YPH1 insert.
- The 2001 FY23 figure measures total extract activity. The 2009 same-laboratory report provides neither underlying data, a detection limit nor strain assignments for those assays. The 2016 CEN.PK detection limit applies to its specified extract preparations.
- The 2000 Swiegers thesis addresses the earlier YAT1 screen and supplies no Yat2 turnover result. The LoQAtE row describes tagged-protein localization, and the 2016 supplement’s plate images report growth.
- The full-length and truncated YCAT constructs, carbon-source-dependent transcripts and current P32796 annotation support a downstream start. The protein N terminus of native peroxisomal Cat2 was not directly sequenced in these experiments. Elgersma’s Discussion says residue 24, while current P32796 places its second methionine at 23.
- Kispál’s PSY 142 and Elgersma’s BJ1991 experiments differ in carbon source, preparation and readout. Residual activities do not identify Yat1 or Yat2. The FY23 negative result has no reported numerical detection limit and its two author sources describe the same experiment.
- The 1993 DL1 ratios are explicit in the publication Results represented in the retained source extract. The original table and figure pixels remain unverified.
- The original Palmieri PDF supersedes the earlier indexed text for the new assessment. Two peptides and the deposited SEY6210 sequence support identity. Neither establishes the complete sequence of the tagged preparation, native orientation or a measured exchange ratio.
- The transport experiments distinguish loss of HNM1 from loss of AGP2. The surface Hnm1 reporter responds to choline. Neither the reporter nor transcript abundance establishes the identity of every route for carnitine. Figure 8D and the accompanying text in the 1999 yeast study have inconsistent rate units.
- The Cat2 contact comparison depends on the reporter. The RFP images and the Myc comparison gave different statistical outcomes. The Pex13 comparison uses the treated rows because untreated four-hour labels are inconsistent. Microscopic proximity cannot establish membrane binding or transfer.
- The whole-cell Cat2 abundance estimates cannot be partitioned between organelles. The 2018 stacked bars show product proportions. The older isolation, oleate fractionation and osmotic response reports were available here as abstracts.
- The 2026 study compared whole-cell metabolite pools with three biological replicates. Its reported acetylcarnitine log2 ratio of 0.18 falls below the stated magnitude threshold of 0.2 despite the schematic highlighting it. The comparison provides context only.
- The Yat2 sequence comparison distinguishes three shared substitutions from the P58R difference. The reconstituted Crc1 assay cannot identify every membrane crossing.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T152806Z-yeast-carnitine-uptake-and-ester-exchange
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of carnitine shuttle
started_at: '2026-12-19T15:28:00.702592Z'
finished_at: '2026-12-19T15:28:06.201766Z'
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
summary: The yeast graph separates cellular carnitine uptake from Crc1 exchange and
  Cat2 chemistry. Hnm1 and Agp2 have distinct uptake evidence. The two deposited Yat2
  proteins differ from the reference. Yat2 turnover, Yat1 membrane orientation and
  the route from peroxisomes to the mitochondrial inner membrane remain open.
source:
  git_revision: 4f0dc317738ca52c354f9aadf5158aabea6547f6
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 4a19259ddbf7b6203a7ef929c480128a2a71804235276f0a717ed13901fff898
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 8afd70250208320f67a34f4167fff34dc55a963a2701b2beccc71a010822f579
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 53596ea8df02b94573b4acb7bd060a51fc4a0de75139ba1bf3729051fb35ccd9
    role: context
  - path: data/pathways/carnitine-shuttle.yaml
    sha256: 6a2bacf5c045a1547ad2de76eb45825bf273692f78a518b5f9dba64dc7a32655
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/yeast-compartment-and-mannose-application.json
    sha256: 00c0a82b5159b4b6232d44dc025867b1c983d8ad10880c9d37cbfca49b6c00d1
    role: context
  - path: reviews/structured/20261218T012138Z-yeast-carnitine-tracer-and-rescue/review.yaml
    sha256: bb8157cffcb99bc5c2578be53a0381e21e24d96d47b3b22d8aceb5161272286a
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
- target_id: gomodel:YeastPathways_PWY3O-4
  path: data/pathways/carnitine-shuttle.yaml
  label: carnitine shuttle
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/carnitine-shuttle.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-4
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
  - gomodel:YeastPathways_PWY3O-4
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-compartment-and-mannose-release-1219/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-compartment-and-mannose-release-1219/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 11310.00s (3:08:29)
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/carnitine-shuttle.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-19T15:28:06.201766Z'
  support: supports
  snapshot_sha256: 6a2bacf5c045a1547ad2de76eb45825bf273692f78a518b5f9dba64dc7a32655
  summary: The record has 62 top-level edges and 43 references. The original Crc1
    figures and tables distinguish self-exchange, counter-exchange and competition.
    The deposited sequence agrees with both reported peptides. Separate tagged Cat2
    comparisons support dual distribution and a reporter-specific proximity effect.
    The FY23 rescue and the Yat2 variant phenotype support conditional pathway roles.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261218T012138Z-yeast-carnitine-tracer-and-rescue/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-19T15:28:06.201766Z'
  support: context_only
  snapshot_sha256: bb8157cffcb99bc5c2578be53a0381e21e24d96d47b3b22d8aceb5161272286a
  summary: Retain all three findings. The graph marks the proposed Yat1 chemistry
    and unmeasured handoffs as predictions. The retained Yat2-related equation has
    no catalyst, assigned activity compartment or outgoing causal connection.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_PWY3O-4
  locator: .temp/causal-graphs-2026-12-10/yeast-compartment-and-mannose-release-1219/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/yeast-compartment-and-mannose-release-1219/final-output-checks.json
  accessed_at: '2026-12-19T15:28:06.201766Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. All protein mappings are unchanged. The article and the atlas workbook
    retain their record-specific checksums.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/yeast-compartment-and-mannose-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings, implementation scope and source-access limits.
  accessed_at: '2026-12-19T15:28:06.201766Z'
  support: supports
  snapshot_sha256: 00c0a82b5159b4b6232d44dc025867b1c983d8ad10880c9d37cbfca49b6c00d1
  summary: The original Crc1 figures and tables distinguish self-exchange, counter-exchange
    and competition. The deposited sequence agrees with both reported peptides. Separate
    tagged Cat2 comparisons support dual distribution and a reporter-specific proximity
    effect. The FY23 rescue and the Yat2 variant phenotype support conditional pathway
    roles.
- evidence_id: yat1-deposit
  kind: database
  reference: NCBIProtein:CAA52647.1 https://www.ncbi.nlm.nih.gov/protein/CAA52647.1
  locator: Protein flat file, source, CDS /coded_by and ORIGIN.
  snapshot_sha256: 6efc19bec674b35cea2f81a1664345b3db7e10c3dbe10e416ba760120e163046
  support: supports
  summary: The historical YAT1 CDS from DL-1 encodes the deposited 688-residue CAA52647.1
    protein.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yat1-primary-cds
  kind: database
  reference: ENA:X74553.1 https://www.ebi.ac.uk/ena/browser/view/X74553.1
  locator: EMBL FT source and CDS qualifiers, author and journal lines.
  snapshot_sha256: e451d63d2cf403b03d889615053e47263e528523e12eff155e0fcca1615b312b
  support: supports
  summary: The original sequence deposit lists DL-1, the 1993 authors, and the Yat1
    translation. Its amino acid sequence matches CAA52647.1.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: s288c-yat1-comparison
  kind: database
  reference: UniProtKB:P80235 https://www.uniprot.org/uniprotkb/P80235
  locator: 687-residue sequence, five sequence conflicts referencing CAA52647, and
    EMBL cross-reference.
  snapshot_sha256: 924a32a9bcec388131a16aae963be5384d238aef8b8c60f1395706e61903ffc4
  support: supports
  summary: Applying the changes at positions 25, 392, 595–596, 653 and 660 to S288C
    Yat1 reproduces the complete DL-1 translation.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: fy23-gfp-imaging
  kind: primary_source
  reference: PMID:18427809 https://doi.org/10.1007/s00294-008-0191-0
  locator: Original article pp. 352–354, fluorescent microscopy and Figure 3. Compare
    panel labels and caption with Results.
  snapshot_sha256: 0c1f5e71a076eec517cdbaa29793b51c07e8e15c883504c6ca638835095371e9
  support: supports
  summary: Native-promoter C-terminal GFP fusions in FY23 associate Yat1 with mitochondria
    and place Yat2 in the cytosol. The Yat1/Cat2 caption letters are reversed relative
    to the panel labels. Signals and marker permit organelle-level inference.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: fy23-deletion-rescue
  kind: primary_source
  reference: PMID:18427809 https://doi.org/10.1007/s00294-008-0191-0
  locator: Complementation Results p. 354, Figures 4 and 5A–C, strain-layout key p.
    356.
  snapshot_sha256: 0c1f5e71a076eec517cdbaa29793b51c07e8e15c883504c6ca638835095371e9
  support: supports
  summary: In each corresponding cit2 double mutant the cognate untagged gene restored
    growth on carnitine-supplemented nonfermentable medium. Cross-complementation
    failed. This experiment supports a conditional contribution to pathway function.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yat1-submitochondrial-table
  kind: primary_source
  reference: PMID:28658629 https://doi.org/10.1016/j.celrep.2017.06.014
  locator: Original Table S1, Results - Summary of Study, headings and YAR035W row
    224, especially M/T, BE–BJ.
  snapshot_sha256: 6ba5e58d420dccfa4369e75ce1c33796197fb236ac579bf43088004443da64e7
  support: supports
  summary: The mitochondrial-proteome flag is present and the reference sequence agrees
    with P80235. The inner-membrane annotation flag predates the experimental subcompartment
    assignment columns, which are blank for this protein.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yat2-swiegers-original
  kind: primary_source
  reference: PMID:11329169 https://doi.org/10.1002/yea.712
  locator: Original publisher PDF, pp. 588–593, Materials and methods, Figures 1–3
    and Table 3.
  snapshot_sha256: 2344b2792988f580bb14340b7ea48b9c970163f1becd365ac5d48012b4256a14
  support: supports
  summary: The YER024W subclone complements CPAM-6 growth. The FY23-versus-yat2Δ extract
    difference uses equal harvested cells and an NADH-coupled total activity readout.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yat2-same-laboratory-assays
  kind: primary_source
  reference: hdl:10019.1/4611 https://hdl.handle.net/10019.1/4611
  locator: Stellenbosch original dissertation, Chapter 7, printed p. 137.
  snapshot_sha256: f577b401c5f11eaf8a312adf492c8b6bd20c176052d89a2bfcf97342028bdc34
  support: supports
  summary: Franken describes negative Yat1/Yat2 activity tests using spectrophotometry
    and ES-MS. The thesis gives a Cat2 fraction of at least 95% and explicitly labels
    the underlying data unshown.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yat2-cenpk-extracts
  kind: primary_source
  reference: PMID:27143389 https://doi.org/10.1128/mbio.00520-16
  locator: Tables 1 and 4 and Results on Yat2-dependent activity.
  snapshot_sha256: a92c79588c269d7df1b0766ee19c53b2a059ea593e25cfc461ee44b5d7bdb5c9
  support: supports
  summary: Yat2-only ethanol extracts and single-copy/multicopy expression of WT or
    variant Yat2 are below 0.01 µmol per mg protein per minute. Whole-pathway, wild-type
    ethanol and CAT2 plasmid controls give positive signals.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yat2-construct-supplement
  kind: primary_source
  reference: DOI:10.1128/mBio.00520-16 https://doi.org/10.1128/mbio.00520-16
  locator: Original Table S3 DOCX, two YAT2 rows, underlined coding regions and full
    expression cassettes.
  snapshot_sha256: c9e315cdc6dc06017a9bf6d2bf7f7b380a20c453853dd4e08bd9acb3806ae4af
  support: supports
  summary: Wild-type and variant inserts differ at a single base. ORF C173G yields
    P58R. Tables 1 and 4 link the constructs to pUDE390/pUDE391 and the respective
    single-copy strains.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yat2-cytosolic-atlas
  kind: primary_source
  reference: PMID:24150937 https://doi.org/10.1093/nar/gkt933
  locator: Proteome summary, Sheet1, header and YER024W/YAT2 row 1394, columns F/K/P/U/V/AA.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: All six localization columns assign the tagged protein to the cytosol,
    independently corroborating the separate FY23 GFP observation.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yat2-library-accession
  kind: primary_source
  reference: PMID:15090613 https://pubmed.ncbi.nlm.nih.gov/15090613/
  locator: Materials and Methods, the SOI3 complementation screen, ATCC accession
    77162.
  snapshot_sha256: d588ff0d80a8c2a866c300a85842f49ae1fea23e22d1920e5feac8ba75bd622f
  support: supports
  summary: The same accession is identified as a YPH1 CEN ARS LEU2 genomic library.
    The catalogue join establishes the source library and leaves the exact historical
    insert and FY23 endogenous allele unresolved.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: cat2-ps142-fraction
  kind: primary_source
  reference: PMID:8420957
  locator: Printed pp. 1826–1827, PSY 142 disruption, Table I, Table II and Figure
    5.
  support: supports
  snapshot_sha256: 56debb0a3166ceab27e0764cbe945377b5ee2de222ee18e6fd799f22acf235f1
  summary: Galactose-grown parent and CAT-disrupted PSY 142 gave mitochondrial activity
    of 550 ± 10 and 3 ± 2, whole homogenate 250 ± 10 and 12 ± 3, and cytosol 30 ±
    5 and 30 ± 7 nmol/min/mg. The parental mitochondrial band was absent in the deletion.
    Parental acetylcarnitine was 43.5 nmol/g wet weight and the disrupted preparation
    was below detection, printed as 0.0.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: cat2-oleate-product
  kind: primary_source
  reference: PMID:7628448
  locator: Printed pp. 3473–3474, Figure 2, Table I; p. 3478, strain and CAT assays.
  support: supports
  snapshot_sha256: e836da6e3b34f6b031da646831a6dcf8ef68edabdf94045f6eadfb3f0082767b
  summary: In oleate-grown BJ1991 roughly 95% of homogenate activity was in the organellar
    fraction and at least 25% of organellar activity was peroxisomal on average. Wild-type
    and disrupted lysates measured 300 ± 30 and 18 ± 5 nmol/min/mg. Acetylcarnitine
    derived from labeled acetyl-CoA was separated on a column and counted. No significant
    deletion activity was reported in either organelle gradient peak, with data unshown.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: cat2-carbon-source-start
  kind: primary_source
  reference: PMID:7628448
  locator: Figures 3, 6 and 7 on pp. 3475–3476, Discussion p. 3477, constructs and
    primer extension p. 3478.
  support: supports
  snapshot_sha256: e836da6e3b34f6b031da646831a6dcf8ef68edabdf94045f6eadfb3f0082767b
  summary: Native oleate-grown cells had additional transcript starts between the
    two AUGs. Glycerol-grown cells showed mitochondrial-marker-associated CAT, with
    a similar acetate result described but unshown. The 66-bp-shorter construct started
    at the second AUG and gave peroxisomal activity under CTA1. Native peroxisomal
    N-terminal identity remains inferred.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: fy23-cat2-background
  kind: primary_source
  reference: PMID:15155769
  locator: Original JBC PDF pp. 33900–33901, yeast expression system and fluorometric
    assay, Fig. 3 p. 33903.
  support: context_only
  snapshot_sha256: 5ce5f0f3cea2ff2779cb59ad88308e4aabd7f62c8aef0fdd9941be59dc4bf13b
  summary: The FY23 cat2 deletion retained YAT1 and YAT2. The authors report no detectable
    background transferase in their expression system. CoA release was assayed with
    a no-carnitine blank. Heterologous rat CrAT provided the positive preparation.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: fy23-cat2-background-controls
  kind: primary_source
  reference: hdl:2445/36278
  locator: University of Barcelona original results chapter, printed pp. 99–100, sections
    3.1–3.2.
  support: context_only
  snapshot_sha256: 3afe1f18c3eb1453f50319ae77b015d64ad347e16409d1abee324944049ea4a5
  summary: The author identifies the galactose-grown pYES control and separately reports
    heterologous positive-control activities of 392 nmol/min/mg in mitochondrial-enriched
    pellet and 250 in supernatant. This is the same laboratory experiment, with no
    quantitative Yat-specific bound.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: yat1-isotonic-percent
  kind: primary_source
  reference: PMID:8262985
  locator: Printed p. 27437 Results following Figure 9 and adjoining Table I, from
    retained page-indexed original PDF reader text.
  support: context_only
  snapshot_sha256: a2837582fb43997f9296c9e20c289dd77ae26a309011777c19f5cca71e308bca
  summary: About 20% of the translated label remained mitochondria-associated after
    two washes in the separate import assay. The reported intact-to-lysed percentages
    for DL1 parental, multicopy and disruption backgrounds were 12.8%, 11.3% and 8.1%,
    respectively. Leaked inner activity remained in intact preparations, including
    the deletion, precluding an estimate of purified Yat1 turnover or native membrane
    orientation.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: crc1-yeast-identity
  kind: database
  reference: UniProtKB:Q12289
  locator: UniProtKB Q12289, entry 182, genes/0 and cross-references 21, 35 and 37.
  snapshot_sha256: d45624dd4fbcdbc9dde401f3d52d2f082c989ae028a27c5140a8179b166c540f
  support: supports
  summary: The S288C CRC1 entry maps YOR100C to SGD S000005626. Both direct-assay
    GO annotations cite the same van Roermund study.
  accessed_at: '2026-12-18T01:21:38.445706Z'
- evidence_id: cat2-yeast-identity
  kind: database
  reference: UniProtKB:P32796
  locator: UniProtKB P32796, entry 205, genes/0 and cross-reference 18.
  snapshot_sha256: 717133392614b96c97f4865e363465aeec8ca1c60da21a65ef63b7222135a7e6
  support: supports
  summary: The S288C entry maps CAT2 to SGD S000004506 and lists CAT and YCAT as synonyms.
    It does not establish a sequence for the BJ1991 plasmid.
  accessed_at: '2026-12-18T01:21:38.445706Z'
- evidence_id: crc1-nh-localization
  kind: primary_source
  reference: PMID:10545096
  locator: Chapter 4 reprint, p. 52, Figure 2A–D, localization Results and p. 58,
    epitope tags.
  snapshot_sha256: 1902dac28d4df95f5ce0e766e4e7ea20b7722bd05be3d1e2a34ec08c1824b2fb
  support: supports
  summary: The N-terminally NH-tagged product associated with the mitochondrial marker
    and labeled cristae. The authors report complementation by this tagged construct.
  accessed_at: '2026-12-18T01:21:38.445706Z'
- evidence_id: cat2-crc1-shuttle-growth
  kind: primary_source
  reference: PMID:10545096
  locator: Chapter 4 reprint, pp. 51–52, Table I, double-deletion controls and CDAT
    mutant rows.
  snapshot_sha256: 1902dac28d4df95f5ce0e766e4e7ea20b7722bd05be3d1e2a34ec08c1824b2fb
  support: supports
  summary: CIT2 restored growth on oleate to both double mutants. CAT2 rescued cit2
    cat2 and YOR100C rescued cit2 cac. They did not substitute for each other.
  accessed_at: '2026-12-18T01:21:38.445706Z'
- evidence_id: crc1-oleate-oxidation
  kind: primary_source
  reference: PMID:10545096
  locator: Chapter 4 reprint, p. 53, Figure 3, Results and legend.
  snapshot_sha256: 1902dac28d4df95f5ce0e766e4e7ea20b7722bd05be3d1e2a34ec08c1824b2fb
  support: supports
  summary: Only the combined loss of CIT2 and YOR100C severely impaired the oleate
    readout. Either gene restored it. The readout included soluble products and carbon
    dioxide.
  accessed_at: '2026-12-18T01:21:38.445706Z'
- evidence_id: crc1-acetylcarnitine-oxidation
  kind: primary_source
  reference: PMID:10545096
  locator: Chapter 4 reprint, p. 53, Figure 4A and Results. See pp. 57–58 for strain
    identity and Enzyme assays.
  snapshot_sha256: 1902dac28d4df95f5ce0e766e4e7ea20b7722bd05be3d1e2a34ec08c1824b2fb
  support: supports
  summary: Labeled acetylcarnitine supplied to spheroplasts yielded labeled carbon
    dioxide. Deleting YOR100C severely reduced the signal with or without CIT2. Complementation
    restored it. The assay bypassed peroxisomal synthesis.
  accessed_at: '2026-12-18T01:21:38.445706Z'
- evidence_id: crc1-exchange-tracer
  kind: primary_source
  reference: PMID:10622748
  locator: Palmieri et al., derived publisher text, pp. 474–475, indexed lines 158,
    162, 198 and 206.
  snapshot_sha256: 8d83d6cacebfc3b07d805bd014674f7435e9b6e5dc4b9e58b436d95db05f1659
  support: supports
  summary: External acetylcarnitine stimulated efflux of labeled carnitine. Internal
    acetylcarnitine supported uptake of external labeled carnitine. The authors proposed
    the physiological direction from the exchange measurements.
  accessed_at: '2026-12-18T01:21:38.445706Z'
- evidence_id: carnitine-peroxisome-pools
  kind: primary_source
  reference: PMID:41612055
  locator: Košir et al. (2026), pp. 3–7, Data analysis, Overview of the metabolomics
    data, carnitine Results, Figure 2b, d and e and its legend.
  snapshot_sha256: c2407e25a3d41a610aab914663833ef903a0201cf757299911f40777a4fd9ee1
  support: context_only
  summary: Whole-cell metabolite comparison in acetate-grown yeast. Relative to wild
    type, pex3 cells had carnitine at 0.69 and acetylcarnitine at 1.13. The latter
    falls below the stated absolute log2 effect threshold of 0.2. Neither the pool
    measurements nor the schematic establishes passage across an individual membrane.
  accessed_at: '2026-12-18T01:21:38.445706Z'
- evidence_id: cat2-alternative-initiation
  kind: database
  reference: UniProtKB:P32796
  locator: '#/comments/4/isoforms/1, #/features/10, #/sequence/value'
  snapshot_sha256: 717133392614b96c97f4865e363465aeec8ca1c60da21a65ef63b7222135a7e6
  support: supports
  summary: The peroxisomal isoform P32796-2 lacks residues 1–22. The next methionine
    is residue 23 of the displayed 670-residue sequence. The annotated event is alternative
    initiation.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: yat1-annotation-grade
  kind: database
  reference: UniProtKB:P80235
  locator: '#/comments/3/subcellularLocations/0'
  snapshot_sha256: 924a32a9bcec388131a16aae963be5384d238aef8b8c60f1395706e61903ffc4
  support: supports
  summary: The reviewed comment places peripheral Yat1 at the inner membrane on the
    intermembrane side. That entry gives no evidence code for this location, topology
    or orientation.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: yat2-reference-comparison
  kind: database
  reference: UniProtKB:P40017
  locator: '#/sequence/value / #/comments/1/reaction/evidences/0, #/uniProtKBCrossReferences/32'
  snapshot_sha256: c51011f37bd928b4b23025451ba4c5520229e3e5f50aa684825db9eeaa595839
  support: supports
  summary: Compared residue by residue to the two Table S3 translations, P40017 has
    G14, C32 and D215 where both study proteins have E14, R32 and G215. P58 agrees
    with the first translation. The second has R58. This comparison does not assign
    functional effects to the shared differences. The curated equation carries ECO:0000305
    and the GO:0004092 activity assignment carries IMP. Both cite PMID 11329169. These
    annotations depend on the same genetic and extract study.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: cat-disruption-ester-pools
  kind: primary_source
  reference: PMID:8420957
  locator: Kispál et al., p. 1827, Table II and first Results paragraph
  snapshot_sha256: 56debb0a3166ceab27e0764cbe945377b5ee2de222ee18e6fd799f22acf235f1
  support: supports
  summary: In galactose-grown PSY 142, parental and disrupted cells had free carnitine
    pools of 73.5 and 63.8 nmol/g wet weight. The acid-soluble ester readout changed
    from 43.5 to below detection. These are cell pools without compartment resolution.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: cat2-terminal-deletions
  kind: primary_source
  reference: PMID:7628448
  locator: Elgersma et al., pp. 3474–3476, Table II, Figure 3D and Figure 5 / Elgersma
    et al., pp. 3474–3475, Table I, ΔN-CAT-ΔC and Figure 3 legend
  snapshot_sha256: e836da6e3b34f6b031da646831a6dcf8ef68edabdf94045f6eadfb3f0082767b
  support: supports
  summary: After removal of both targeting sequences the activity peak still followed
    the peroxisomal marker. The organellar fraction contained 40–60% of activity in
    ycat and pas7 ycat, versus 5–15% in pas10 ycat. The PAS10 two-hybrid signal also
    persisted after AKL removal. The double truncation was expressed from the CTA1
    promoter in ycat. It retained 3,350 nmol/min/mg total activity. The panel D peak
    represents activity of a modified protein rather than the distribution of a wild-type
    isoform.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: crc1-original-efflux
  kind: primary_source
  reference: PMID:10622748
  locator: Palmieri et al., pp. 473–475, section 2.4 and Figure 2, open and filled
    circles, section 3.2 / Palmieri et al., p. 474, Table 2, 13 mM internal substrates,
    none and legend / Palmieri et al., p. 474, Figure 3, and p. 475, section 3.3,
    carnitine exchange
  snapshot_sha256: 4747ccb7b589729508b201aa76c66b8fc2f616232aaadb4bb8f776a36eae24a1
  support: supports
  summary: The filled circles show loss of intraliposomal tritiated carnitine after
    addition of external L-acetylcarnitine. The reported rate was 1,612 counts/min/min
    with 0.2 mM acetylcarnitine versus 112 with buffer. Slow efflux persisted without
    external substrate. Uptake of external tritiated carnitine was 8,890 with internal
    L-carnitine, 6,446 with L-acetylcarnitine, 6,090 with L-propionylcarnitine and
    83 without internal substrate, in µmol per 15 min per g protein. The stereoisomer
    mixtures have separate rows. With 20 mM internal carnitine, the mean apparent
    Km for external carnitine was 1.9 ± 0.2 mM across ten experiments. Acetylcarnitine
    and propionylcarnitine competed with carnitine uptake, with Ki values of 1.5 ±
    0.2 and 2.0 ± 0.1 mM. These are inhibition constants, not transport Km values
    for the esters.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: cat2-reverse-equation
  kind: database
  reference: RHEA:21136
  locator: Rhea 142 RDF, rh:21138 rh:substrates rh:21136_R and rh:products rh:21136_L.
    Master rh:21136 rh:directionalReaction rh:21138.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved reaction uses master 21136 from side R to side L. Its equation
    is O-acetyl-(R)-carnitine + CoA => (R)-carnitine + acetyl-CoA.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: yat2-study-translations
  kind: primary_source
  reference: DOI:10.1128/mBio.00520-16
  locator: Table S3, first two data rows, complete inserts and underlined open reading
    frames
  snapshot_sha256: c9e315cdc6dc06017a9bf6d2bf7f7b380a20c453853dd4e08bd9acb3806ae4af
  support: supports
  summary: The two 4,247-base inserts differ only at coding base 173. Each underlined
    coding region translates to 923 residues and a stop. The substitutions relative
    to S288C are shared except for the proline-to-arginine change at position 58 in
    the second protein.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: peroxisome-exit-screen
  kind: primary_source
  reference: PMID:10545096
  locator: Van Roermund et al., chapter 4 reprint, p. 57, Discussion, paragraph following
    the CAC name / Van Roermund et al., chapter 4 reprint, pp. 54 and 56, Figure 8A,
    BJ1991 series / Van Roermund et al., chapter 4 reprint, pp. 54 and 58, Figure
    5 and epitope tagging
  snapshot_sha256: 1902dac28d4df95f5ce0e766e4e7ea20b7722bd05be3d1e2a34ec08c1824b2fb
  support: supports
  summary: The screen did not identify a separate acetylcarnitine exporter in the
    peroxisomal membrane. The authors consider permeability, redundancy and dual targeting.
    The location of the tagged carrier did not support the dual-targeting explanation.
    Uptake of L-[1-¹⁴C]carnitine was nearly abolished in agp2 cells and restored by
    AGP2. The wild type carrying the plasmid also showed increased uptake. The assay
    measured whole cells. Immunogold labeled the plasma membrane and ER in oleate-induced
    cells expressing Agp2 with a C-terminal HA tag from a single-copy plasmid. The
    text also reports vacuolar labeling. The tagged plasmid complemented the growth
    defect.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: crc1-inward-exchange
  kind: database
  reference: RHEA:49926
  locator: Rhea RDF, 49926 substrates 49924_R, products 49924_L. Each side has two
    contains1 entries with locations for compounds 4231 and 8726.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The class equation exchanges one external O-acyl-(R)-carnitine for one
    internal (R)-carnitine. It specifies the formal ratio. The acetyl group, organelle
    and carrier identity require separate evidence.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: crc1-deposited-translation
  kind: database
  reference: NCBIProtein:CAB64359.1
  locator: AJ250124.1, RN [2] RX PUBMED, FT source 1..984, FT CDS /gene, /protein_id,
    /translation and /db_xref
  snapshot_sha256: 692bcc7fe5a068386b52bbe1597c450931802a68859e397553f7333ad748c1bb
  support: supports
  summary: The record links PMID 10622748 to SEY6210 genomic DNA. Its crc1 translation
    CAB64359.1 matches Q12289 at all 327 positions and contains both reported peptides.
    This checks the deposited sequence. It does not substitute for sequencing the
    entire tagged preparation.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: acetylcarnitine-identity
  kind: database
  reference: CHEBI:57589
  locator: 'OLS4 term, #/obo_id, #/label, #/description/0 and #/annotation/generalized_empirical_formula/0'
  snapshot_sha256: 60d54d98e98e70f5d345f5aee2a347d7011c32a16e055fe2558961f52b015dc7
  support: supports
  summary: CHEBI:57589 is the acetyl member of the O-acyl-L-carnitine class and has
    formula C9H17NO4. This identifies the specific ester represented in the generic
    exchange reaction.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: hnm1-transport-phenotype
  kind: database
  reference: UniProtKB:P19807
  locator: '#/uniProtKBCrossReferences/38'
  snapshot_sha256: 3afe34c985cc2dace35e690e7d0a9899cdfd076eaebca09c77ca4c6bcface009
  support: supports
  summary: SGD assigns GO:1901235 to Hnm1 from the mutant phenotype in PMID 23755272.
    The annotation and Figure 3B describe the same evidence.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: agp2-transport-regulation
  kind: database
  reference: UniProtKB:P38090
  locator: '#/uniProtKBCrossReferences/40'
  snapshot_sha256: 680240bdd2e8a1e1cf4349104e5242b937e0ecb287b3284383708a2534657f88
  support: supports
  summary: The SGD mutant-phenotype cross-reference assigns positive regulation of
    carnitine transport to Agp2 on the basis of PMID 23755272.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: carnitine-uptake-definition
  kind: database
  reference: GO:1901235
  locator: '#/results/0/definition/text, #/results/0/aspect and #/results/0/children'
  snapshot_sha256: 6ab63bd72adc891fdb866de89cd0d0965e74daab93b7c1130331f6a8fbe2df40
  support: supports
  summary: The molecular function moves (R)-carnitine across a membrane. The antiporter
    GO:0005476 is a narrower child term. The broad definition specifies neither coupling
    nor direction.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: hnm1-agp2-deletion-comparison
  kind: primary_source
  reference: PMID:23755272
  locator: PMC3670898, Results s3c, text and Figure 3B / PMC3670898, Results s3c,
    Figure 3A and s3d, Figure 4
  snapshot_sha256: 565a8f81e346efb8b60545ea63a4b953d422b2cf9f8426555152e950cbc0dacb
  support: supports
  summary: Loss of HNM1 reduced the velocity of carnitine uptake by 40–50% relative
    to the parent. The authors report complete deficiency in agp2Δ. Hnm1 alone does
    not account for the Agp2-dependent signal. HNM1 transcript was barely detectable
    in agp2Δ while ACT1 remained comparable. Multiplex expression analysis also found
    lower HNM1 expression. This supports an indirect contribution of Agp2 to uptake.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: agp2-osmotic-context
  kind: primary_source
  reference: PMID:12132580
  locator: '#/resultList/result/0/abstractText, AGP2 and uptake responses to NaCl'
  snapshot_sha256: 837e541df9b3be59d39b99783f3cd03749839a2091adfb76208c057649eb2a23
  support: supports
  summary: The authors report reduced AGP2 expression under osmotic stress and reduced
    carnitine uptake with NaCl. This cellular response does not identify a coupled
    ion or an isolated transport protein.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: uptake-tracer-panel
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0065717.g003
  locator: Figure 3B, filled circles, inverted triangles and open circles, 0–20 minutes
  snapshot_sha256: b8ed8d9099d69c85dd8c84b2d746f0f4a76694352b915c471f07fbc21c97443f
  support: supports
  summary: The parent and hnm1Δ traces separate by the first sampled interval after
    zero. At 20 minutes the hnm1Δ signal is approximately half the parental signal.
    The agp2Δ trace stays near baseline throughout.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: hnm1-reporter-control
  kind: primary_source
  reference: PMID:24187140
  locator: PMC3861658, Tables 1 and 2, PMY764, HNM1 and HNM1-GFP rows, Results sec16
  snapshot_sha256: 106b376eb710c4050fbc703b5df69660edcd01f1fbb01252517fb1be2178d5ec
  support: supports
  summary: The study identifies the C-terminal Hnm1-GFP fusion at the chromosomal
    locus. The BY4741 strain list includes PMY764. Choline uptake was 10.1 ± 0.2 with
    untagged Hnm1 and 11.1 ± 0.2 with Hnm1-GFP, in pmol per minute per million cells.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: cat2-proximity-scoring
  kind: primary_source
  reference: PMID:38377076
  locator: PMC10906886, Methods, quantification of microscopic data, paragraph on
    genotype masking
  snapshot_sha256: 664c3939108390004216ee4ad741468e4c02b52204b935057acf2a8619260abf
  support: supports
  summary: Scoring was blind to genotype. A peroxisome was classified as mitochondria-associated
    if the two marker signals had no black pixels between them. This criterion measures
    spatial association. It cannot identify a membrane-binding pair or a transported
    molecule.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: cat2-carbon-dependent-abundance
  kind: primary_source
  reference: PMID:41686312
  locator: PMC12904895, Table 1, YML042W and Results Par34
  snapshot_sha256: 34528871c1d47cb9f5e7a96f1a85e86f2739046c3d9a742c739e1c5dc9c804a5
  support: supports
  summary: The estimates for Cat2 were 37,451 ± 5,498 copies per cell on oleate and
    2,574 ± 2,130 on glucose, a reported 14.5-fold ratio. The calculation covers whole
    cells and cannot assign copies to either form.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: cat2-proximity-comparison
  kind: primary_source
  reference: DOI:10.1371/journal.pbio.3002508
  locator: g002.jpg Figure 2C and S1 Data, s027.xlsx, sheets 2C(up) and 2C(down),
    A2:C31 / S2 Figure, s002.tif, panel C upper left and S1 Raw Images, s028.pdf p.
    4, blot 8 / g002.jpg Figure 2G and S1 Data, s027.xlsx, 2G!A2:C46
  snapshot_sha256: a57a5d2c4e305ada94d303584270ddcb992c1ab60135808c387854cedc4dc262
  support: supports
  summary: With Cat2-RFP-HA versus Cat2-RFP-HA-PTS the mean fractions of mitochondria-associated
    peroxisomes were 0.618 and 0.807. Mean peroxisome counts per cell were 4.48 and
    3.28. Each comparison has three groups of five images. The reported p values are
    0.019 and 0.004. Endogenously tagged Cat2-3×Myc-PTS appears in early Por1-rich
    fractions and later fractions that contain Ant1-YFP. The gradient supports dual
    distribution. It does not distinguish the inner membrane from the mitochondrial
    matrix. Control, Cat2-3×Myc-PTS and Pxp2-3×Myc-PTS gave mean fractions of 0.546,
    0.589 and 0.629. The Cat2 comparison with control is marked nonsignificant. The
    p = 0.0069 bracket compares Pxp2 with control.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: contact-site-scope
  kind: database
  reference: GO:0160189
  locator: '#/results/0/definition/text and #/results/0/aspect'
  snapshot_sha256: 93b9bb8ec553f6ecd91cab387f16ce3b593a25f4c264b371b0ad478adcb3f66e
  support: supports
  summary: The peroxisomal–mitochondrial contact site is defined at the peroxisomal
    and outer mitochondrial membranes. The assay uses organelle markers and does not
    resolve the membrane gap.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: tether-requirement
  kind: database
  reference: GO:0160190
  locator: '#/results/0/definition/text and #/results/0/aspect'
  snapshot_sha256: 7382fd57d7e491699ae621567d85d261ee67ffe5f25aad603aa9efe1096cb0b0
  support: supports
  summary: This molecular function requires binding that brings the two membranes
    together. A change in the fraction of neighboring peroxisomes does not alone establish
    that function.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: oleate-fractions
  kind: primary_source
  reference: PMID:8405946
  locator: '#/resultList/result/0/abstractText, carbon-source comparison and fractionation'
  snapshot_sha256: 28026b75f2126e5f784d8356a5b17d2e9a263bbc4d0c102444f06964dc348318
  support: supports
  summary: Activity was tenfold higher on oleic acid than on glucose. Peroxisomal,
    mitochondrial and cytosolic fractions all had activity on oleic acid. The study
    does not assign a single gene to the three fractions.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: mitochondrial-matrix-preparation
  kind: primary_source
  reference: PMID:1892891
  locator: '#/resultList/result/0/abstractText, subcellular distribution'
  snapshot_sha256: 1caafd9bba7106ef5409d23c0bc4e84a37aaee03d6a10764403f7242236c620a
  support: supports
  summary: The authors placed about 80% of the measured enzyme in mitochondria and
    localized mitochondrial activity to the matrix. This supports a matrix pool. It
    does not establish attachment to the inner membrane or identify a sequence.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: octanoate-products
  kind: primary_source
  reference: PMID:29720625
  locator: PMC5932058, Figure 5c–d and Results Par38–39
  snapshot_sha256: 5de89a141d1d73dfff8248cad35d7f77b723b2c6291276b16ef669d987f9dcb1
  support: supports
  summary: With the contact reporter, Pex34 overexpression increased the share of
    label recovered as CO₂. Loss of CIT2 returned it near baseline. Loss of CAT2 partially
    reduced the increase. The stacked bars show relative distribution, without an
    absolute interorganellar transfer rate.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: acetylcarnitine-pool-scope
  kind: primary_source
  reference: PMID:41612055
  locator: Košir et al., pp. 3–7, Data analysis, carnitine Results and Figure 2b,
    d–e
  snapshot_sha256: c2407e25a3d41a610aab914663833ef903a0201cf757299911f40777a4fd9ee1
  support: supports
  summary: The pex3 to wild-type abundance ratios were 0.69 for carnitine and 1.13
    for acetylcarnitine. The latter is below the study’s absolute log₂ effect-size
    threshold of 0.2. The acetate-grown cell pools do not report membrane transport
    or a specific reaction rate.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: crc1-exchange-class
  kind: database
  reference: GO:0005476
  locator: '#/results/0/definition/text and xrefs, RHEA 49924'
  snapshot_sha256: 6036b51e1d0a4c5693a56bd15c62266b59bd6fc943936cb639f699eebd80cef5
  support: supports
  summary: GO specifies exchange with an acylcarnitine class between the cytoplasmic
    and mitochondrial sides. Rhea gives the class stoichiometry. Crc1 experiments
    identify acetylcarnitine as a substrate.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: shuttle-directions
  kind: database
  reference: https://ftp.expasy.org/databases/rhea/tsv/rhea-directions.tsv
  locator: Rhea 142 direction table, masters 21136 and 49924, columns RHEA_ID_LR and
    RHEA_ID_RL.
  snapshot_sha256: deae1911da372c70ee8fc97992809c7923e63b288a8702fc4396edcb2633fb04
  support: supports
  summary: Ester formation uses 21137 and the matrix model uses 21138. Inward transport
    of the acylcarnitine follows 49926. Stoichiometry and direction are formal properties
    of the selected equations.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: hnm1-surface-images
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4e3f/3861658/a41a51810189/zbc0021470440002.jpg
  locator: PMC3861658 Figure 2B, Hnm1-GFP images over 0–90 minutes.
  snapshot_sha256: 7f5edf4f5428e3ce0113e71d3ce80cf7acb3f40b4f1b7b51933b380ec24d7fbb
  support: supports
  summary: The surface signal decreases with choline. It is retained in the inhibitor
    comparison. These images establish plasma membrane localization in a choline experiment.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: pex34-product-figure
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC5932058.1/41467_2018_3957_Fig5_HTML.jpg
  locator: PMC5932058 Figure 5d, stacked columns for the contact reporter and Pex34
    comparisons.
  snapshot_sha256: eee9cf6b489241e0583eefee45c693905838397044664cee00fa3f7bdbbcb3c0
  support: supports
  summary: The carbon dioxide share rises from about 27% to 54% with Pex34 overexpression.
    The cit2 and cat2 comparisons give about 26% and 36%, respectively. These are
    approximate fractions of recovered products.
  accessed_at: '2026-12-19T15:28:06.201766Z'
- evidence_id: peroxisome-position-scope
  kind: database
  reference: GO:0060151
  locator: 'QuickGO, GO:0060151, #/results/0/definition/text and aspect.'
  snapshot_sha256: 4dba1ba091df7f6bf1639d46aeee4c055db1f5900d543be63cab14ab1101f540
  support: supports
  summary: This biological process includes maintaining the position of the organelle.
    The measured proximity phenotype does not by itself establish direct binding between
    membranes.
  accessed_at: '2026-12-19T15:28:06.201766Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The yeast graph separates cellular carnitine uptake from Crc1 exchange
    and Cat2 chemistry. Hnm1 and Agp2 have distinct uptake evidence. The two deposited
    Yat2 proteins differ from the reference. Yat2 turnover, Yat1 membrane orientation
    and the route from peroxisomes to the mitochondrial inner membrane remain open.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  evidence_ids:
  - native
  - cat2-alternative-initiation
  - yat1-annotation-grade
  - yat2-reference-comparison
  - cat-disruption-ester-pools
  - cat2-terminal-deletions
  - crc1-original-efflux
  - cat2-reverse-equation
  - yat2-study-translations
  - peroxisome-exit-screen
  - crc1-inward-exchange
  - crc1-deposited-translation
  - acetylcarnitine-identity
  - hnm1-transport-phenotype
  - agp2-transport-regulation
  - carnitine-uptake-definition
  - hnm1-agp2-deletion-comparison
  - agp2-osmotic-context
  - uptake-tracer-panel
  - hnm1-reporter-control
  - cat2-proximity-scoring
  - cat2-carbon-dependent-abundance
  - cat2-proximity-comparison
  - contact-site-scope
  - tether-requirement
  - oleate-fractions
  - mitochondrial-matrix-preparation
  - octanoate-products
  - acetylcarnitine-pool-scope
  - crc1-exchange-class
  - shuttle-directions
  - hnm1-surface-images
  - pex34-product-figure
  - peroxisome-position-scope
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The original Crc1 figures and tables distinguish self-exchange, counter-exchange
    and competition. The deposited sequence agrees with both reported peptides. Separate
    tagged Cat2 comparisons support dual distribution and a reporter-specific proximity
    effect. The FY23 rescue and the Yat2 variant phenotype support conditional pathway
    roles. The exchange class, acetyl substrate and tracer identity agree across Rhea,
    ChEBI and the primary paper. Both Yat2 translations were checked against P40017.
    The study allele shares three differences from S288C with the P58R variant. The
    two independent transferase directions follow the selected reaction forms. Contact
    fractions were recomputed from the original data sheets.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  evidence_ids:
  - native
  - cat2-alternative-initiation
  - yat1-annotation-grade
  - yat2-reference-comparison
  - cat-disruption-ester-pools
  - cat2-terminal-deletions
  - crc1-original-efflux
  - cat2-reverse-equation
  - yat2-study-translations
  - peroxisome-exit-screen
  - crc1-inward-exchange
  - crc1-deposited-translation
  - acetylcarnitine-identity
  - hnm1-transport-phenotype
  - agp2-transport-regulation
  - carnitine-uptake-definition
  - hnm1-agp2-deletion-comparison
  - agp2-osmotic-context
  - uptake-tracer-panel
  - hnm1-reporter-control
  - cat2-proximity-scoring
  - cat2-carbon-dependent-abundance
  - cat2-proximity-comparison
  - contact-site-scope
  - tether-requirement
  - oleate-fractions
  - mitochondrial-matrix-preparation
  - octanoate-products
  - acetylcarnitine-pool-scope
  - crc1-exchange-class
  - shuttle-directions
  - hnm1-surface-images
  - pex34-product-figure
  - peroxisome-position-scope
- assessment_id: remaining-gaps
  area: completeness
  topic: Reassessment of previous findings and remaining evidence gaps
  outcome: concern
  summary: Retain all three findings. The graph marks the proposed Yat1 chemistry
    and unmeasured handoffs as predictions. The retained Yat2-related equation has
    no catalyst, assigned activity compartment or outgoing causal connection.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  evidence_ids:
  - native
  - cat2-alternative-initiation
  - yat1-annotation-grade
  - yat2-reference-comparison
  - cat-disruption-ester-pools
  - cat2-terminal-deletions
  - crc1-original-efflux
  - cat2-reverse-equation
  - yat2-study-translations
  - peroxisome-exit-screen
  - crc1-inward-exchange
  - crc1-deposited-translation
  - acetylcarnitine-identity
  - hnm1-transport-phenotype
  - agp2-transport-regulation
  - carnitine-uptake-definition
  - hnm1-agp2-deletion-comparison
  - agp2-osmotic-context
  - uptake-tracer-panel
  - hnm1-reporter-control
  - cat2-proximity-scoring
  - cat2-carbon-dependent-abundance
  - cat2-proximity-comparison
  - contact-site-scope
  - tether-requirement
  - oleate-fractions
  - mitochondrial-matrix-preparation
  - octanoate-products
  - acetylcarnitine-pool-scope
  - crc1-exchange-class
  - shuttle-directions
  - hnm1-surface-images
  - pex34-product-figure
  - peroxisome-position-scope
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  evidence_ids:
  - projection
findings:
- finding_id: yat2-catalysis
  issue_key: carnitine-shuttle-20261212-yat2-catalysis
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Cytosolic Yat2 and its conditional shuttle role are established, while direct
    catalysis remains unresolved
  description: The Yat2 proteins in Table S3 differ only at position 58 but both differ
    from the S288C sequence at three other positions. The single-copy and multicopy
    comparisons were below detection. The ethanol-grown strain retaining YAT2 alone
    among the three candidate genes also gave no detectable activity. A separate growth
    comparison distinguishes the variant from the deletion despite similar total extract
    activity. The FY23 equal-cell result remains relevant to pathway function. No
    preparation establishes intrinsic Yat2 turnover.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  field_paths:
  - reactions[gomodel:YeastPathways_PWY3O-4/6a46ef0600000742]
  - description
  - mechanistic_edges[id=edge-009]
  - mechanistic_edges[id=yat-imaging-yat2]
  - mechanistic_edges[id=yat-shuttle-growth-yat2]
  - mechanistic_edges[id=yat2-variant-shuttle-phenotype]
  evidence_ids:
  - native
  - predecessor
  - source-bindings
  - yat2-swiegers-original
  - yat2-same-laboratory-assays
  - yat2-cenpk-extracts
  - yat2-construct-supplement
  - yat2-cytosolic-atlas
  - yat2-library-accession
  - fy23-deletion-rescue
  - fy23-cat2-background
  - fy23-cat2-background-controls
  - yat2-reference-comparison
  - yat2-study-translations
  - cat-disruption-ester-pools
  normalization_reason: The new growth controls test CAT2 and YOR100C complementation.
    Neither these results nor the acetate-grown metabolite measurements establish
    direct Yat2 catalysis.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/carnitine-shuttle.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001105Z-carnitine-shuttle-yeast-causal-graph
    finding_id: yat2-catalysis
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T021209Z-carnitine-assay-correction
    finding_id: yat2-catalysis
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-yeast-carnitine-shuttle-localization
    finding_id: yat2-catalysis
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-yeast-carnitine-shuttle-native-fractions
    finding_id: yat2-catalysis
  - repository: CultureBotAI/PathwayMech
    review_id: 20261218T012138Z-yeast-carnitine-tracer-and-rescue
    finding_id: yat2-catalysis
- finding_id: yat1-topology
  issue_key: carnitine-shuttle-20261212-yat1-topology
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: The DL-1 sequence is resolved while Yat1 membrane location and sidedness
    remain open
  description: The DL1 immunoblot identifies a mitochondrial band absent from the
    disruption controls. Protease reached externally supplied labeled protein, but
    intracellular targeting during translation remains possible. The ungraded inner-membrane
    orientation, the organelle-level fluorescence and the empty experimental subcompartment
    fields cannot resolve this difference. Leakage also prevents attribution of the
    intact mitochondrial rate to Yat1 alone.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  field_paths:
  - mechanistic_edges[location-302dac6a15dc]
  - mechanistic_edges[id=edge-003]
  - mechanistic_edges[id=edge-016]
  - mechanistic_edges[id=edge-018]
  - mechanistic_edges[id=yat-imaging-yat1]
  - mechanistic_edges[id=yat-shuttle-growth-yat1]
  evidence_ids:
  - native
  - predecessor
  - source-bindings
  - yat1-deposit
  - yat1-primary-cds
  - s288c-yat1-comparison
  - fy23-gfp-imaging
  - fy23-deletion-rescue
  - yat1-submitochondrial-table
  - yat1-isotonic-percent
  - yat1-annotation-grade
  normalization_reason: The new cristae localization concerns NH-tagged Yor100cp.
    The earlier Yat1 imaging and fractionation results establish mitochondrial association
    but leave membrane sidedness unresolved.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/carnitine-shuttle.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001105Z-carnitine-shuttle-yeast-causal-graph
    finding_id: yat1-topology
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T021209Z-carnitine-assay-correction
    finding_id: yat1-topology
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-yeast-carnitine-shuttle-localization
    finding_id: yat1-topology
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-yeast-carnitine-shuttle-native-fractions
    finding_id: yat1-topology
  - repository: CultureBotAI/PathwayMech
    review_id: 20261218T012138Z-yeast-carnitine-tracer-and-rescue
    finding_id: yat1-topology
- finding_id: shuttle-membrane-transfer
  issue_key: carnitine-shuttle-20261212-shuttle-membrane-transfer
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Peroxisomal exit and outer-mitochondrial transfer remain unidentified
  description: The purified carrier exchanged labeled carnitine against the acetyl
    ester. Its physiological direction and the two links to mitochondrial Cat2 are
    inferred. The surface uptake experiments, Pex34 tracer distribution and Cat2 positioning
    comparisons do not trace passage across the peroxisomal or outer mitochondrial
    membrane. Nor do they identify which protein carries the remaining Agp2-dependent
    cell uptake.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  field_paths:
  - mechanistic_edges[edge-018]
  - mechanistic_edges[edge-029]
  - mechanistic_edges[id=crc1-enables]
  - mechanistic_edges[id=crc1-location]
  - mechanistic_edges[id=crc1-activity-location]
  - mechanistic_edges[id=crc1-to-cat2]
  - mechanistic_edges[id=cat2-carnitine-return]
  - mechanistic_edges[id=crc1-shuttle-oxidation]
  - mechanistic_edges[id=cat2-shuttle-growth]
  - mechanistic_edges[id=hnm1-cell-entry]
  - mechanistic_edges[id=agp2-uptake-control]
  - mechanistic_edges[id=cell-entry-to-peroxisomal-cat2]
  - mechanistic_edges[id=cat2-reporter-organelle-position]
  - mechanistic_edges[id=peroxisomal-ester-to-crc1]
  - mechanistic_edges[id=cat2-matrix-activity]
  evidence_ids:
  - native
  - predecessor
  - source-bindings
  - crc1-nh-localization
  - crc1-oleate-oxidation
  - crc1-acetylcarnitine-oxidation
  - cat2-oleate-product
  - cat2-carbon-source-start
  - crc1-original-efflux
  - crc1-deposited-translation
  - crc1-inward-exchange
  - crc1-exchange-class
  - peroxisome-exit-screen
  - hnm1-agp2-deletion-comparison
  - uptake-tracer-panel
  - cat2-proximity-scoring
  - cat2-proximity-comparison
  - contact-site-scope
  - tether-requirement
  - octanoate-products
  - pex34-product-figure
  - acetylcarnitine-pool-scope
  - cat2-reverse-equation
  - shuttle-directions
  normalization_reason: The tracer and complementation results support distinct carrier
    and pathway roles. The two missing membrane passages still require direct evidence.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/carnitine-shuttle.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T001105Z-carnitine-shuttle-yeast-causal-graph
    finding_id: shuttle-membrane-transfer
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T021209Z-carnitine-assay-correction
    finding_id: shuttle-membrane-transfer
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T184330Z-yeast-carnitine-shuttle-localization
    finding_id: shuttle-membrane-transfer
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-yeast-carnitine-shuttle-native-fractions
    finding_id: shuttle-membrane-transfer
  - repository: CultureBotAI/PathwayMech
    review_id: 20261218T012138Z-yeast-carnitine-tracer-and-rescue
    finding_id: shuttle-membrane-transfer
actions:
- action_id: resolve-yat2-catalysis
  description: Seek direct product measurements for a sequence-identified Yat2 preparation,
    with the corresponding detection limit and controls. Distinguish the two study
    proteins from S288C and separate cellular growth from catalytic turnover.
  finding_ids:
  - yat2-catalysis
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/carnitine-shuttle.yaml
    role: maintained pathway record
  acceptance_checks:
  - Resolve the exact enzyme/substrate or compartment question with inspected primary
    evidence.
  - Identify donor, expression host, tag, mutation/truncation and assay conditions.
  - Separate negative assays, genetic requirement, extract activity, purified turnover
    and structural models.
- action_id: resolve-yat1-topology
  description: Seek strain-specific evidence that resolves the membrane and exposed
    face of endogenous Yat1. Keep the mitochondrial fraction and the separate post-translational
    binding experiment distinct.
  finding_ids:
  - yat1-topology
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/carnitine-shuttle.yaml
    role: maintained pathway record
  acceptance_checks:
  - Resolve the exact enzyme/substrate or compartment question with inspected primary
    evidence.
  - Identify donor, expression host, tag, mutation/truncation and assay conditions.
  - Separate negative assays, genetic requirement, extract activity, purified turnover
    and structural models.
- action_id: resolve-shuttle-membrane-transfer
  description: Seek evidence that distinguishes peroxisomal exit from outer mitochondrial
    passage of acetylcarnitine. Keep the Crc1 counter-exchange, plasma membrane uptake,
    interorganellar proximity and downstream oxidation measurements separate.
  finding_ids:
  - shuttle-membrane-transfer
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/carnitine-shuttle.yaml
    role: maintained pathway record
  acceptance_checks:
  - Resolve the exact enzyme/substrate or compartment question with inspected primary
    evidence.
  - Identify donor, expression host, tag, mutation/truncation and assay conditions.
  - Separate negative assays, genetic requirement, extract activity, purified turnover
    and structural models.
limitations:
- The 2008 Fig. 3 caption reverses the Yat1 and Cat2 panel letters. The Results, panel
  markings, and weak Yat1 signal support organelle association only.
- Both deposited YAT2 coding regions translate to 923 residues. The study wild-type
  allele differs from S288C, and no sequence comparison here establishes the exact
  FY23 allele or the historical YPH1 insert.
- The 2001 FY23 figure measures total extract activity. The 2009 same-laboratory report
  provides neither underlying data, a detection limit nor strain assignments for those
  assays. The 2016 CEN.PK detection limit applies to its specified extract preparations.
- The 2000 Swiegers thesis addresses the earlier YAT1 screen and supplies no Yat2
  turnover result. The LoQAtE row describes tagged-protein localization, and the 2016
  supplement’s plate images report growth.
- The full-length and truncated YCAT constructs, carbon-source-dependent transcripts
  and current P32796 annotation support a downstream start. The protein N terminus
  of native peroxisomal Cat2 was not directly sequenced in these experiments. Elgersma’s
  Discussion says residue 24, while current P32796 places its second methionine at
  23.
- Kispál’s PSY 142 and Elgersma’s BJ1991 experiments differ in carbon source, preparation
  and readout. Residual activities do not identify Yat1 or Yat2. The FY23 negative
  result has no reported numerical detection limit and its two author sources describe
  the same experiment.
- The 1993 DL1 ratios are explicit in the publication Results represented in the retained
  source extract. The original table and figure pixels remain unverified.
- The original Palmieri PDF supersedes the earlier indexed text for the new assessment.
  Two peptides and the deposited SEY6210 sequence support identity. Neither establishes
  the complete sequence of the tagged preparation, native orientation or a measured
  exchange ratio.
- The transport experiments distinguish loss of HNM1 from loss of AGP2. The surface
  Hnm1 reporter responds to choline. Neither the reporter nor transcript abundance
  establishes the identity of every route for carnitine. Figure 8D and the accompanying
  text in the 1999 yeast study have inconsistent rate units.
- The Cat2 contact comparison depends on the reporter. The RFP images and the Myc
  comparison gave different statistical outcomes. The Pex13 comparison uses the treated
  rows because untreated four-hour labels are inconsistent. Microscopic proximity
  cannot establish membrane binding or transfer.
- The whole-cell Cat2 abundance estimates cannot be partitioned between organelles.
  The 2018 stacked bars show product proportions. The older isolation, oleate fractionation
  and osmotic response reports were available here as abstracts.
- The 2026 study compared whole-cell metabolite pools with three biological replicates.
  Its reported acetylcarnitine log2 ratio of 0.18 falls below the stated magnitude
  threshold of 0.2 despite the schematic highlighting it. The comparison provides
  context only.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261218T012138Z-yeast-carnitine-tracer-and-rescue
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The Yat2 sequence comparison distinguishes three shared substitutions from the P58R
  difference. The reconstituted Crc1 assay cannot identify every membrane crossing.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
