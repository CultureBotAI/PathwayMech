# What do the VIN13 Cat2 experiments establish about acetyl transfer in yeast?

- Review: 20270101T222730Z-yeast-cat2-acetyl-transfer-0101
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2027-01-01T22:27:21.176464Z
- Finished UTC: 2027-01-01T22:27:30.269239Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Glucose-grown FY23 cells expressing full-length VIN13 Cat2 gave 62 nmol per minute per mg of extract protein. The construct lacking both targeting signals gave 298. Both measurements support acetyl transfer in extracts. They leave the site of transfer and the turnover per Cat2 molecule open. The mouse acetyl-CoA contacts do not establish direct catalysis by yeast Yat2.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: I reviewed the yeast carnitine shuttle, its four exact protein mappings, the earlier findings, the generated page and the exported graph. I compared the full-length and shortened Cat2 constructs, the substrate panel and the assignment of the mouse acetyl-CoA contacts to yeast proteins.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 48fe356dcfc4f736d7ec51b6d906daf75e53304b.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_PWY3O-4 | data/pathways/carnitine-shuttle.yaml | maintained | carnitine shuttle |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_PWY3O-4 | Rendered all 330 records. |
| just sssom-export | passed | True | gomodel:YeastPathways_PWY3O-4 | All source mappings agree with the earlier export. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/m5-yat2-acetyl-transfer-0101/kgx | passed | True | gomodel:YeastPathways_PWY3O-4 | The independently exported 21,122 edges and 6,877 nodes match the page downloads. |
| just lint | passed | True | gomodel:YeastPathways_PWY3O-4 | Ruff checks passed. |
| just validate-strict | passed | True | gomodel:YeastPathways_PWY3O-4 | The closed schema validated 330 records. |
| just check-identifiers | passed | True | gomodel:YeastPathways_PWY3O-4 | All identifier and label policies passed for 330 records. |
| just validate-history | passed | True | gomodel:YeastPathways_PWY3O-4 | History checks passed for all record events. |
| just check-pages | passed | True | gomodel:YeastPathways_PWY3O-4 | All 330 records agree with the generated pages. |
| just validate | passed | True | gomodel:YeastPathways_PWY3O-4 | Project validation passed for all 330 records. |
| just test | passed | True | gomodel:YeastPathways_PWY3O-4 | 8527 passed, 3 skipped, 22 warnings. |
| git diff --check | passed | True | gomodel:YeastPathways_PWY3O-4 | The curation commit passed whitespace checks. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_PWY3O-4.

The yeast carnitine shuttle contains 71 participants, 16 reactions and 221 edges. The 46 predictions retain their previous status. The lysate reaction has two qualified Cat2 endpoints, four material roles and no assigned compartment.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_PWY3O-4.

The translated VIN13 Cat2 sequence matches all 34 printed peptide lines. It differs from S288C at six positions. Only L308M is shared with the separately tagged Cat2 cassette. Figure 32 compares extracts of glucose-grown FY23 with an empty vector, the full-length VIN13 construct and a construct lacking residues 1–22 and the terminal AKL. The control gave no detectable activity.

The activity ratio of 298 to 62 is about 4.8. That ratio can reflect protein abundance or recovery as well as catalysis. Figure 35 uses a different denominator by setting the acetyl-CoA activity to 100% for each series. Both series favor acetyl-CoA, but they cannot give an absolute activity ratio for Y606G. The text and caption say cyt while the key says mit. I retained the chain preference without assigning this comparison to a targeting form. In mouse enzyme, the catalytic efficiency with acetyl-CoA fell from 4.7 to 0.043 million per molar per second for S554A. The aligned yeast residue depends on the comparison for Yat2.

### Reassessment of previous findings and remaining evidence gaps

completeness: concern. Targets: gomodel:YeastPathways_PWY3O-4.

The activity comparison identifies a contribution from Cat2 in the extracts. It cannot establish the contribution of Yat2 to acetyl transfer, which membrane bears Yat1 or how the ester crosses the peroxisomal and mitochondrial outer membranes.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_PWY3O-4.

All 221 graph links resolve to the expected entries, including separate links for the two forms of Cat2 tested in FY23. The export retains 2,389 direct and 328 endpoint evidence entries. The other 20,901 edges, all 6,876 pre-existing nodes and the protein mappings remain unchanged.

## Findings

### yat2-catalysis: Cytosolic Yat2 and its conditional shuttle role are established, while direct catalysis remains unresolved

major / open / confirmed; issue key: carnitine-shuttle-20261212-yat2-catalysis.

Yat2 with an alpha tag gave a blue colony with the matrix reporter. Other GFP fusions gave a cytosolic signal. Growth and total extract activity do not identify a specific catalyst. Earlier experiments reported activity below detection for two expression constructs and for the strain retaining only YAT2 among the three candidates.

Disposition: Two VIN13 Cat2 constructs gave activity in FY23 extracts. Neither isolates Yat2. The candidate counterpart of mouse Ser554 in Yat2 depends on the alignment, and a consistent assignment of Ser419 opposite His343 does not establish catalytic activity. A direct product measurement from identified Yat2 remains necessary.

### yat1-topology: The DL-1 sequence is resolved while Yat1 membrane location and sidedness remain open

minor / open / confirmed; issue key: carnitine-shuttle-20261212-yat1-topology.

The DL1 fraction and FY23 reporter establish mitochondrial association. The newer outer membrane consensus cites the reporter and agrees with DeepMito. The reviewed entry favors the inner membrane. The high-confidence proteome row carries an annotation flag but no experimental compartment call. Protease accessibility after external delivery does not locate endogenous Yat1 or establish its exposed face.

Disposition: The stable alignment of Yat1 Ser586 to mouse Ser554 concerns a potential donor contact. It gives no information about the native mitochondrial membrane or which side exposes the site.

### shuttle-membrane-transfer: Peroxisomal exit and outer-mitochondrial transfer remain unidentified

minor / open / confirmed; issue key: carnitine-shuttle-20261212-shuttle-membrane-transfer.

The inner membrane carrier and peroxisomal Cat2 activity are supported. Loss of both CRC1 and CIT2 leaves very little oleate oxidation. The pex11Δ cit2Δ bar lies close to pex11Δ, below cit2Δ, although the Results report no further decline relative to cit2Δ. The endpoint combines several routes and can change with peroxisomal redox balance. Residual surface uptake, peroxisomal exit, mitochondrial outer membrane passage and the net direction in cells remain open. In W303-1a, disruption of AGP2 leaves a small cell-associated signal. NaCl reduces cellular uptake, but independent RNA studies show that the sign of the AGP2 expression response cannot be generalized across conditions. Loss of HOG1 attenuates the early AGP2 RNA increase in BY4741. The HNM1 comparisons do not establish a corresponding change. Neither experiment measures membrane transfer. Octanoate oxidation integrates several reactions. The labeled acetylcarnitine assay starts with supplied ester and measures carbon dioxide. The Pex34 and Fzo1 perturbations distinguish organelle positioning from the partition of labeled octanoate products. Neither the images nor the mixing experiment measured ester passage.

Disposition: Cell extracts remove the boundaries at issue. The two targeting designs and the chain-length comparison do not establish how acetylcarnitine exits the peroxisome or passes the outer mitochondrial membrane.

## Recommended Actions And Acceptance Checks

### resolve-yat2-catalysis

Look for direct product measurements from sequence-identified Yat2 with assay limits and controls. Match the tested protein to its strain. Keep whole-cell abundance, growth and total extract activity separate from intrinsic turnover.

- Resolve the exact enzyme/substrate or compartment question with inspected primary evidence.
- Identify donor, expression host, tag, mutation/truncation and assay conditions.
- Separate negative assays, genetic requirement, extract activity, purified turnover and structural models.

### resolve-yat1-topology

Seek localization of endogenous Yat1 with controls that distinguish membrane identity and exposed face in the same yeast preparation. Track the assayed allele and separate post-translational binding from import in cells.

- Resolve the exact enzyme/substrate or compartment question with inspected primary evidence.
- Identify donor, expression host, tag, mutation/truncation and assay conditions.
- Separate negative assays, genetic requirement, extract activity, purified turnover and structural models.

### resolve-shuttle-membrane-transfer

Distinguish residual uptake, peroxisomal exit and mitochondrial outer membrane passage using direct transport evidence. Keep the carbon source, strain, measured product and citrate alternative explicit.

- Resolve the exact enzyme/substrate or compartment question with inspected primary evidence.
- Identify donor, expression host, tag, mutation/truncation and assay conditions.
- Separate negative assays, genetic requirement, extract activity, purified turnover and structural models.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/carnitine-shuttle.yaml; All participants, reactions, edges, endpoint qualifiers, evidence, references and mappings. | supports | The yeast carnitine shuttle contains 71 participants, 16 reactions and 221 edges. The 46 predictions retain their previous status. The lysate reaction has two qualified Cat2 endpoints, four material roles and no assigned compartment. |
| predecessor | reviews/structured/20270101T174636Z-yeast-carnitine-balance/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The previous review compared separate transport steps with exchange. Both could give the same balance. The roles of Yat2, the membrane face accessible to Yat1 and the two membrane transfers remained open. |
| projection | pages/records/gomodel_YeastPathways_PWY3O-4.html; Rendered carnitine shuttle record, history, diagram, graph downloads, browser, map, index and mappings. | supports | All 221 graph links resolve to the expected entries, including separate links for the two forms of Cat2 tested in FY23. The export retains 2,389 direct and 328 endpoint evidence entries. The other 20,901 edges, all 6,876 pre-existing nodes and the protein mappings remain unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/yeast-cat2-acetyl-transfer-0101-application.json; Application report for the carnitine shuttle, Rhea identifier update, changed sections, source checks and history. | supports | The edit adds the forward reaction RHEA:21137 and six edges. It revises evidence for three model edges and expands the description of the thesis material inspected. The authority update adds one approved directional term. |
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
| cat-target-termini | PMID:7628448; Figure 3A–D and legend, p. 3475. Compare the activity measurements in Table I on p. 3474. / Elgersma et al., pp. 3474–3475, Table I, ΔN-CAT-ΔC and Figure 3 legend | supports | Under the same CTA1 promoter, retention of the N terminus gave a mitochondrial activity peak with or without AKL. Removing the N terminus gave a peroxisomal peak with or without AKL. Total activities differed across these four preparations. The double truncation was expressed from the CTA1 promoter in ycat. It retained 3,350 nmol/min/mg total activity. The panel D peak represents activity of a modified protein rather than the distribution of a wild-type isoform. |
| cat-target-sequence | UniProtKB:P32796; #/sequence/value, positions 661–670. Compare the second AUG at residue 23 and the terminal motif at 668–670. / #/comments/4/isoforms/1, #/features/10, #/sequence/value / /genes/0, /organism/taxonId and /uniProtKBCrossReferences/18 / #/features/2, #/sequence/value | supports | The last ten residues of the reference Cat2 are ENENKRKAKL. The peroxisomal isoform annotation removes the N-terminal 22 residues and retains this sequence. The last nine residues match the native portion of both binding probes. The peroxisomal isoform P32796-2 lacks residues 1–22. The next methionine is residue 23 of the displayed 670-residue sequence. The annotated event is alternative initiation. The reviewed S288C CAT2 entry lists CAT and YCAT as synonyms, YML042W as the ordered locus and SGD:S000004506 as the gene identifier. The microbody targeting motif spans residues 668–670. The terminal twelve residues match the Cat2 sequence in S1 Table of PMID 38377076 and end in AKL. |
| cat-target-acetate | PMID:40012703; Figure 2a–d and caption, p. 13, and Methods, pp. 23–26, on yeast cultures and MS analysis. / Figure 2 legend on p. 13 and MS data analysis on p. 26. Compare supplemental Table S1c, row 252. | supports | The authors compared acetate-grown BY4741 cells with and without PEX3. The RNA and protein data come from the same samples, with three biological replicates. The 0.05 threshold in Table S1 is nominal. The reported nonzero Pex3 ratio reflects data processing in the proteomics analysis. It does not supersede the absence of Pex3 in the deletion blot. The measurements cover whole cells. |
| cat-target-group | DOI:10.15698/mic2025.02.842; Table S1a, B3075:E3075 and M3075:V3075, S1b, B4262:I4262, S1c, A3110:N3110 and S1d, row 3109. | supports | The Cat2 protein group contains P32796 and P32796-2. The pex3 to wild-type protein ratio was 1.018 (P = 0.709) and the CAT2 transcript ratio was 0.970 (P = 0.766). The assay combines both forms and does not establish equal abundance in either compartment. |
| cat-target-copies | PMID:41686312; PMC12904895, Methods, Sec3, Sec4 and Sec8, and Results, Par13 / PMC12904895, Table 1, YML042W and Results Par34 / Table 1, YDR244W row for Pex5, oleate and glucose columns for mean and standard deviation. | supports | BY4741 whole-cell lysates from four independent cultures per carbon source were analyzed by LC–MS. The proteomic ruler estimates protein copies per cell. Neither the organelle fraction nor the fraction of active protein was measured. The estimates for Cat2 were 37,451 ± 5,498 copies per cell on oleate and 2,574 ± 2,130 on glucose, a reported 14.5-fold ratio. The calculation covers whole cells and cannot assign copies to either form. The authors estimated 274 ± 54 copies of Pex5 per cell on oleate and 49 ± 18 on glucose. These whole-cell estimates do not resolve the peroxisomal fraction. |
| cat-target-model | gomodel:YeastPathways_PWY3O-4; ./YeastPathways_PWY3O-4.json#/facts/21/annotations and /individuals/27/type. Compare /facts/24 and /facts/10. | supports | The model identifies carnitine as an input at fact 21. The annotations provide a contributor, date and provider but no evidence link. The location in fact 24 and the Yat2 assignment in fact 10 are separate computational claims. |
| cat-target-import | PMID:7628448; Table II, p. 3474, three columns for the two import controls and the doubly truncated enzyme. / Elgersma et al., pp. 3474–3476, Table II, Figure 3D and Figure 5 | supports | In the pas10 ycat strain the organellar fraction contained 5–15% of both the truncated Cat2 activity and the type 1 marker, but 50–70% of thiolase activity. In pas7 ycat the thiolase value was 1–10% while truncated Cat2 retained the 40–60% distribution seen in ycat. After removal of both targeting sequences the activity peak still followed the peroxisomal marker. The organellar fraction contained 40–60% of activity in ycat and pas7 ycat, versus 5–15% in pas10 ycat. The PAS10 two-hybrid signal also persisted after AKL removal. |
| cat-target-library | PMID:36122347; Yeast library preparation and automated fluorescence microscopy, plasmid-borne receptor alleles and N-terminal library. / Figure 4A, category 3, and panel E, GFP-Cat2, Pex3-mCherry and merged columns. | supports | The recipient lacked chromosomal PEX5 but expressed a receptor allele from a plasmid. The Cat2 reporter placed GFP at its N terminus under a common promoter. This design does not reproduce the native transcription starts or test the unmodified mitochondrial targeting sequence. The authors scored Cat2 as peroxisomal with wild-type Pex5 and with Pex5 S507D/S523D. Puncta overlapped the peroxisomal marker in both comparisons and in the double alanine control. These images do not measure an import rate. |
| cat-target-competition | PMID:32817524; Results introducing Figure 4, Figure 4A–B and Methods on genomic GFP-PTS1 fusions. / Figure 2C, discussion of targeting priority on both carbon sources, and Figure 2D–F controls. | supports | GFP with the last ten Cat2 residues retained efficient peroxisomal targeting under strong mCherry-SKL competition in glucose. The analogous Mdh3 fusion lost that advantage. This is a test of sufficiency in a reporter. The authors classify Cat2 as retaining targeting under competition on glucose and oleate. The sedimentation controls in Figure 2 compare four other cargoes. They do not quantify the distribution of Cat2. |
| cat-target-affinity | PMID:32817524; Fluorescence Anisotropy methods, fluorescent Cat2 sequence. Compare the ten-residue description in the Results. / Figure 4C caption and Results on binding to full-length yeast Pex5. | supports | The listed Cat2 probe is FITC-YNENKRKAKL. Its tyrosine is an addition for concentration measurements, leaving nine native residues. The authors describe three independent experiments and a one-site fit. The fitted dissociation constant for the Cat2 peptide was 49.94 ± 4.1 nM. The mCherry-SKL peptide gave 9,844 ± 1,177 nM. These values describe labeled peptides in vitro. |
| cat-target-crc1 | DOI:10.15698/mic2025.02.842; Table S1a, B2870:E2870 and M2870:V2870, S1b, B4732:I4732 and S1c, A2902:N2902. | supports | Crc1 protein and CRC1 RNA ratios in the pex3 comparison were 1.027 (P = 0.647) and 0.982 (P = 0.861). Whole-cell abundance of the carrier provides no estimate of the rate or direction of acetylcarnitine exchange. |
| cat-target-exchange | RHEA:49926; Rhea 142, 49926 substrates 49924_R and products 49924_L. Participant_49924_compound_8726_out, Participant_49924_compound_8726_in and both 4231 participants. | supports | The approved reaction moves CHEBI:75659 inward while CHEBI:16347 moves outward. Each side has one copy of each species. The generic ester has formula C8H14NO4R. With a methyl substituent the neutral formula becomes C9H17NO4, matching the acetyl ester. |
| cat-target-yat1 | DOI:10.15698/mic2025.02.842; Table S1a, B331:E331 and M331:V331, S1b, B972:I972 and S1c, A334:N334. | supports | The YAR035W row gives a Yat1 protein ratio of 0.876 (nominal P = 0.037) and YAT1 RNA ratio of 0.794 (P = 0.136) for pex3 relative to wild type. The protein change was small. The study did not separate the two faces of either mitochondrial membrane. |
| cat-target-yat2 | DOI:10.15698/mic2025.02.842; Table S1a, B1344:E1344 and M1344:V1344, S1b, B1706:I1706 and S1c, A1359:N1359. | supports | P40017 was detected in the acetate comparison. The Yat2 protein ratio was 0.943 (P = 0.220) and YAT2 RNA ratio was 0.881 (P = 0.265) for pex3 relative to wild type. Presence of the protein in cells is distinct from measurable turnover. |
| cat-target-gene | Entrez:852803; Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, Gene-ref_db, Org-ref_db and RefSeq Gene-commentary accessions. | supports | The HNM1 locus of S288C is YGL077C, NCBI Gene 852803 and SGD:S000003045. The record links NM_001180942.1 and NP_011438.1 to this locus. The species and strain assignment uses taxon 559292. |
| cat-target-hnm1 | UniProtKB:P19807; #/genes/0 and #/uniProtKBCrossReferences/5, 20 and 23. Compare NCBI Gene 852803. / #/organism/taxonId, #/genes/0, #/sequence/length, #/uniProtKBCrossReferences/20, #/uniProtKBCrossReferences/23 | supports | The reviewed Hnm1 entry links the protein to the same HNM1 gene, SGD identifier, RefSeq protein and mRNA. The reference sequence identifies the gene product. Transcript measurements and protein activity remain separate observations. HNM1 maps to YGL077C, SGD:S000003045 and GeneID 852803 in the reviewed S288C record. The reference chain has 563 residues. Deletion phenotypes do not verify the full sequence of a different strain or a plasmid product. |
| cat-target-uptake | PMID:23755272; PMC3670898, Results s3c, Figure 3A and s3d, Figure 4 / PMC3670898, Results s3c, text and Figure 3B / PMC3670898, Methods s2a, Table 1, BY4741 parent, agp2Δ and hnm1Δ rows | supports | HNM1 transcript was barely detectable in agp2Δ while ACT1 remained comparable. Multiplex expression analysis also found lower HNM1 expression. This supports an indirect contribution of Agp2 to uptake. Loss of HNM1 reduced the velocity of carnitine uptake by 40–50% relative to the parent. The authors report complete deficiency in agp2Δ. Hnm1 alone does not account for the Agp2-dependent signal. The hnm1Δ strain carries a KANMX replacement in BY4741. The table lists URA3 and KANMX versions of agp2Δ. The uptake figure does not specify which AGP2 replacement it used. |
| cat-target-bands | DOI:10.1371/journal.pone.0065717.g003; Figure 3A, HNM1 and ACT1 lanes. Compare Figure 3B, parental and single-deletion time courses. | supports | The 643 bp HNM1 product was faint in the agp2 lane compared with the parent. Both lanes retained the 375 bp ACT1 product. In the uptake panel the hnm1 strain retained activity above the agp2 trace. |
| cat-target-transcripts | PMID:23755272; PMC3670898, Results s3d, paragraph on multiplex measurements, Figure 4 and Discussion of the proposed model in Figure 7. / Results, first paragraph after Figure 3, three microarray experiments and transporter gene cluster. / PMC3670898, Discussion, proposed model accompanying Figure 7 | supports | The multiplex analysis compared 24 genes. HNM1 was among those with lower expression in agp2 cells. The authors report no such response for ACT1, FES1, AGP1, PDR13 or ZOU1. They leave the upstream ligand unresolved. The AGP2 deletion affected many transcripts including other membrane transporters. The HNM1 response does not imply direct promoter recognition or identify a carnitine-specific signal. The authors propose regulation through HNM1 expression. They leave the activating ligand uncertain. The expression response cannot distinguish all additional routes of Agp2-dependent uptake. |
| cat-target-pas10 | UniProtKB:P35056; #/genes/0/geneName, #/genes/0/synonyms/0 and #/uniProtKBCrossReferences/25 / #/primaryAccession, #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/25 and #/sequence/length / #/comments/0/texts/0 and #/sequence/value | supports | PAS10 is an earlier symbol for PEX5 at YDR244W. The reviewed yeast entry links the gene to SGD:S000002652. The reviewed S288C entry for Pex5 links YDR244W to SGD:S000002652. Its reference protein contains 612 residues. Pex5 is a receptor for proteins with a C-terminal type 1 targeting signal. The S288C sequence has serine at positions 507 and 523. This annotation does not identify which possible cargoes bind directly. |
| cat-target-hybrid | PMID:7628448; Figure 5 and legend, p. 3476, both GAL4 fusions and the two single-insert controls. See also Results on p. 3475. | supports | The PAS10 activation-domain fusion gave a positive reporter with either N-terminally truncated Cat2 bait in PCY2, including the one lacking AKL. The two displayed single-insert controls were negative. The experiment does not locate the additional recognition site. |
| cat-target-loss | PMID:38377076; Results on deletion of PEX5, Figure 3A–D and legend. Compare the Pxp2 comparison in panel C. | supports | Deleting PEX5 lowered the fraction of peroxisomes near mitochondria while increasing the number of peroxisomes per cell. The Pex3-GFP comparison tests general organelle positioning without selectively removing Cat2. |
| cat-target-counts | DOI:10.1371/journal.pbio.3002508; S1 Data, s027.xlsx, sheets 3B and 3D, A2:C16 and A17:C31. Figure 3B and D, three experiment labels. / S4 Table, s026.xlsx, S. cerevisiae rows 68–69, and Figure 3A. | supports | The mean proximity fraction was 0.596 in controls and 0.472 with PEX5 deleted. Mean peroxisome counts rose from 3.48 to 5.69 per cell. Each estimate averages the three experiment means with five values per experiment. The BY4741 derivatives YEB552 and YEB554 carry Pex3-GFP and a red Tim50 marker. YEB554 also has a PEX5 disruption. Pex3 is the reporter in this comparison. |
| cat-target-depletion | PMID:38377076; Figure 3E–G and legend, Results on rapid Pex13 depletion. / PMC10906886, Results, Pex13 depletion, Figures 3F–I and S5 | supports | The tagged Pex13 signal fell after auxin treatment while Por1 remained visible. The red matrix reporter became more diffuse. Matrix targeting was still visible in the tagged strain before depletion. Pex13 depletion reduced the fraction of peroxisomes near mitochondria in the presence and absence of overexpressed Cat2. This effect implicates the import system and does not selectively test binding by Cat2. |
| cat-target-tag | DOI:10.1371/journal.pbio.3002508; S4 Table, s026.xlsx, S. cerevisiae row 38, Plamids row 47, and Figure 3E–I. / S1 Data, s027.xlsx, 3G, A2:D49, four groups of three experiments with four values each. Figure 3G, Ant1-YFP and RFP-PTS. | supports | YEB163 carries the Pex13 degron and HA tag with Ant1-YFP and Tim50-CFP in a BY4741 background. Panel I adds Cat2-RFP-HA-PTS to the comparison shown in H. Mean reporter correlation with the peroxisome marker was 0.326 without auxin and 0.173 with auxin in the Pex13-tagged cells. The control means were 0.560 and 0.575, respectively. The reporter is a general import control. |
| cat-target-proximity | DOI:10.1371/journal.pbio.3002508; S1 Data, s027.xlsx, sheets 3H, 3I and S5C, columns A–E, treated rows 2–16, 32–46 and 62–76. See Figures 3H–I and S5C. / S1 Data, s027.xlsx, sheets 3H, 3I and S5C, columns A–C in rows 27–31, 57–61 and 87–91. | supports | Without the Cat2 reporter, mean proximity fractions at zero, two and four hours of Pex13 depletion were 0.649, 0.438 and 0.467. With the reporter they were 0.810, 0.527 and 0.565. The treated control carrying the reporter without the degron gave 0.796, 0.764 and 0.741. Each value averages three experiment means. For four hours without auxin, five entries carry replicate label 1 and ten carry label 3. None has label 2. These rows were excluded from the recalculated time series. |
| cat-target-background | DOI:10.1371/journal.pbio.3002508; S4 Table, s026.xlsx, S. cerevisiae row 18 and Plamids rows 46–47. Compare Figure 6D and S11A Figure. / S1 Table, s023.xlsx, Tabelle1 row 3, S4 Table, s026.xlsx, S. cerevisiae rows 30–31 and Plamids rows 46–47 | supports | YTS364 has the mdm10 disruption and Ant1-YFP and Tim50-CFP markers in a BY4741 background. The plasmid table distinguishes the TEF1-driven Cat2-RFP-HA-PTS reporter from Cat2-RFP-HA without the terminal signal. The YML042W entry ends in AKL. The BY4741 list distinguishes chromosomal Cat2-3×Myc-PTS in YTS563 from TEF1-driven expression in YTS567. The separate RFP-HA comparison uses pJH12 without exposed PTS and pJH11 with it. |
| cat-target-assembly | UniProtKB:P18409; #/comments/0/texts/0 and #/comments/3 | supports | The reviewed Mdm10 entry describes functions in ERMES and in assembly of the mitochondrial import machinery. An effect of MDM10 loss on Cat2 distribution need not involve a direct interaction with Cat2. |
| cat-target-shift | PMID:38377076; Figure 6D legend and Results on competing targeting signals, comparison with Figures 6E–G. / PMC10906886, Figure 6D and accompanying Results, Cat2 versus Pxp2 localization | supports | The figure identifies Cat2-RFP-HA-PTS as the reporter, shortened to Cat2-RFP-PTS in the text. The other reporters in panel E showed reduced mitochondrial targeting with preserved peroxisomal targeting. The effect on Cat2 therefore does not describe every dual-targeted protein. In mdm10 deletion cells, the authors observed mitochondrial retention of the tagged Cat2 reporter and reduced peroxisomal targeting. Their quantification of Pxp2 foci in Figure 6G concerns a different protein. |
| cat-target-images | DOI:10.1371/journal.pbio.3002508; Figure 6D and S11A Figure, control and mdm10 rows. Compare Figure 6G and the S1 Data sheet names. / g006.jpg Figure 6D and s011.tif S11A, control and Δmdm10 rows | supports | The comparisons show red Cat2 fluorescence relative to Ant1 and Tim50. Sheet 6G reports Pxp2 measurements. The spreadsheet contains no sheet 6D with a quantitative Cat2 comparison. Cat2-RFP-HA-PTS shows less overlap with Ant1-YFP in the deletion images. The mitochondrial pattern remains visible. The images give a qualitative comparison without a counted Cat2 import rate. |
| cat-target-scoring | PMID:38377076; PMC10906886, Methods, quantification of microscopic data, paragraph on genotype masking | supports | Scoring was blind to genotype. A peroxisome was classified as mitochondria-associated if the two marker signals had no black pixels between them. This criterion measures spatial association. It cannot identify a membrane-binding pair or a transported molecule. |
| cat-target-site | GO:0160189; #/results/0/definition/text and #/results/0/aspect | supports | The peroxisomal–mitochondrial contact site is defined at the peroxisomal and outer mitochondrial membranes. The assay uses organelle markers and does not resolve the membrane gap. |
| cat-target-tether | GO:0160190; #/results/0/definition/text and #/results/0/aspect | supports | This molecular function requires binding that brings the two membranes together. A change in the fraction of neighboring peroxisomes does not alone establish that function. |
| cat-target-query | DOI:10.1515/hsz-2022-0168; Table 5, p. 15, SC368 and the SWAT-GFP library. Compare the separate yMS4585 query. | supports | The receptor screen combined the Pex3-mCherry marker with a yeast library bearing N-terminal GFP. The separate GFP-Mdh3 deletion query is not a Cat2 test. |
| cat-target-probe | PMID:36122347; Figure 5A–D legend, Cat2 replicate count, and Methods on fluorescence anisotropy. / Figure 5D, annotations on the blue and red curves. The Results round the wild-type uncertainty to 11.3 nM. | supports | The fluorescent Cat2 probe comprised an added tyrosine followed by NENKRKAKL. The authors used a one-site fit and report three independent experiments for this peptide. The substitutions in the receptor mimic charge and do not measure endogenous phosphorylation. The fitted dissociation constant for the Cat2 probe rose from 115.7 ± 11.25 nM with wild-type Pex5 to 896.5 ± 195.1 nM with S507D/S523D. The decrease in affinity did not correspond to a detectable targeting defect for this reporter. |
| cat-target-docking | UniProtKB:P80667; #/comments/0/texts/0 and #/genes/0 / #/features/4 and #/sequence/length | supports | The reviewed entry identifies Pex13, also called Pas20, as a component of the matrix protein import machinery. Its function comment concerns proteins bound to receptors, including Pex5. It does not assign a role in metabolite exchange. The reference SH3 annotation covers residues 306–372 of 386. The fusion fragment tested for receptor binding includes flanking sequence. |
| cat-target-fusions | PMID:8858167; Fusion constructs on p. 113, Results on p. 116 and Figure 8A and legend on p. 120. / Figure 8C on p. 120, lanes 7–9, and Discussion on p. 119. | supports | The Pex13 fragment spanning residues 286–386 gave a two-hybrid signal with Pex5. The Results and figure legend assign the DNA-binding and activation domains to opposite partners. The signal does not resolve the orientation. GST-Pex5 retained the MBP fusion bearing the Pex13 SH3 region in lane 8. MBP alone and the GST control were negative. The authors leave open whether the contact is the first docking event or a later step. The assay did not test Cat2. |
| cat-target-mdm10 | UniProtKB:P18409; #/primaryAccession, #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/25 and #/sequence/length / #/comments/3/subcellularLocations/0/location and #/uniProtKBCrossReferences/38 / #/uniProtKBCrossReferences/0 and #/sequence/length | supports | The reviewed S288C entry for Mdm10 links YAL010C to SGD:S000000008. Its reference protein contains 493 residues. The S288C entry gives SL-0172 for Mdm10. The SGD assignment to GO:0005741 cites the direct assay in PMID 8089171. The reviewed entry links EMBL X80874 and CAA56842.1 to the 493-residue reference protein. |
| cat-target-morphology | PMID:8089171; Figures 2 and 3 on p. 1365. Compare the deletion control in Figure 6. / Figure 6 on p. 1367, wild type and null, mitochondrial fractions and antibody specificity. | supports | The electron micrographs show enlarged mitochondria in mdm10-1 cells. The paper separately describes a disruption replacing most of the coding region. Mitochondrial morphology can change independently of measurements of cargo distribution. The lower band present in MYY290 disappeared in the null strain MYY503. The upper cross-reacting band remained. Mdm10 was enriched in the mitochondrial fraction. |
| cat-target-outer | PMID:8089171; Figure 7 on p. 1368, separated membrane fractions and protease protection. / Figure 7 on p. 1368, carbonate extraction and detergent partitioning. | supports | Mdm10 followed OM45 in the outer membrane fractions and separated from the inner membrane marker COX IV. It was protease accessible in mitochondria while cytochrome b2 remained protected. Mdm10 remained in the pellet after carbonate extraction and partitioned into detergent. These properties support integration into the membrane. |
| cat-target-markers | PMID:8858167; Figure 4 on p. 117, Pcs60 and Fox3, and Figure 7 on p. 119, Pex11. / Methods on p. 113, Results on epitope tagging and Figure 3A on p. 115. | supports | Both matrix markers became diffuse in cells lacking Pex13 and returned to puncta on complementation. Pex11-positive membranes persisted in the deletion. Matrix marker localization and the presence of membranes are distinct readouts. The N-terminal Myc fusion restored growth on oleate to the pex13 deletion strain derived from UTL-7A. The authors report that the C-terminal HA construct failed this test. That construct is distinct from the later depletion reporter. |
| cat-target-pex13 | UniProtKB:P80667; #/primaryAccession, #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/29 and #/sequence/length / #/comments/3/subcellularLocations/0/location and #/uniProtKBCrossReferences/45 | supports | The reviewed S288C entry for Pex13 links YLR191W to SGD:S000004181. Its reference protein contains 386 residues. The Pex13 entry gives SL-0203 and GO:0005778. The ComplexPortal annotation cites four direct assays including PMID 8858167. This entry and the paper share evidence. |
| cat-target-agp2 | UniProtKB:P38090; #/organism/taxonId, #/genes/0, #/sequence/length, #/uniProtKBCrossReferences/17, #/uniProtKBCrossReferences/20 / #/comments/0/texts/0 / #/uniProtKBCrossReferences/40 | supports | AGP2 maps to YBR132C, SGD:S000000336 and GeneID 852429 in the reviewed S288C record. The reference chain has 596 residues. Deletion phenotypes do not verify the full sequence of a different strain or a plasmid product. The reviewed function comment attributes transport to Agp2 based on PMID 10545096 and PMID 12132580. The separate GO cross-reference cites the later regulatory interpretation. The SGD mutant-phenotype cross-reference assigns positive regulation of carnitine transport to Agp2 on the basis of PMID 23755272. |
| cat-target-pex3 | UniProtKB:P28795; #/primaryAccession, #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/21 and #/sequence/length / #/comments/0/texts/0 and #/comments/3/subcellularLocations/0 / #/comments/3/subcellularLocations/0/location and #/uniProtKBCrossReferences/37 | supports | The reviewed S288C entry for Pex3 links YDR329C to SGD:S000002737. Its reference protein contains 441 residues. The reviewed entry places Pex3 at the peroxisomal membrane and links it to peroxisome formation and membrane protein insertion. Loss of this protein can affect matrix enzymes indirectly. Pex3 has a reviewed membrane location, SL-0203. The SGD GO:0005778 annotation records a direct assay from PMID 1894692. This is distinct from the role of the tagged protein as a marker in the proximity and cargo studies. |
| cat-target-pellet | PMID:8858167; Figure 6B on p. 118, carbonate extraction, pellet and supernatant. / Figure 5A–C on p. 118, gradient markers and immunoblots. / Results on p. 115 and Figure 6A on p. 118, double labeling. | supports | Myc-Pex13 and Pex3 remained in the membrane pellet while Pcs60 and thiolase were released. This separates the membrane proteins from the matrix controls. Myc-Pex13 tracked the peroxisomal thiolase and catalase fractions rather than the mitochondrial fumarase peak. The larger gold particles marking Myc-Pex13 lay near the peroxisome boundary. The smaller thiolase particles labeled the matrix. |
| cat-target-response | DOI:10.15698/mic2025.02.842; Supplemental PDF, Figure S1a–b, p. 2, and Table S3, p. 8. / Table S1c, A8:N8, and Table S1d, row 7. Compare S1a, B7:E7 and M7:V7, with S1b, B217:I217. / Supplementary Figure S2a–b, pp. 3–4, Pex5 and Pyc1, and panel e, PEX5 RNA. | supports | The BY4741 control and pex3 strain both grew on acetate. In the deletion strain the authors found no Pex3 band by immunoblot. Plasmid complementation restored the band and growth on oleate. For YDR244W the pex3 to wild-type Pex5 protein ratio was 2.735 (P = 3.75e-05). The PEX5 RNA ratio was 1.184 (P = 0.0143). All three log₂ values for the protein group P35056 match between the normalized and imputed columns to six decimal places. All three Pex5 immunoblot values are above zero on the relative log scale. The Pex5 band and normalized mass spectrometry signal are stronger in the pex3 comparison. Panel e separately shows PEX5 RNA with and without complementation. |
| cat-target-numbering | PMID:8089171; Figure 4 on p. 1366, legend and rows beginning at residues 301 and 351. | supports | The legend gives X80874. The next printed start after 301 is 351 despite a line of 25 residues. The accession supports the identity without relying on the printed terminal numbering. |
| cat-target-collection | https://rest.uniprot.org/uniprotkb/stream?query=taxonomy_id%3A559292+AND+reviewed%3Atrue&amp;format=json&amp;fields=accession%2Cprotein_name%2Cxref_sgd%2Ccc_cofactor%2Corganism_id%2Ccc_caution; S288C reviewed proteome, UniProtKB 2026_03, #/results/478, 2355, 1143 and 802. Compare the individual entries in 2026_04. | supports | The reviewed collection links Mdm10, Pex13, Pex5 and Pex3 to the same yeast loci and SGD records as the individual entries. It identifies the S288C proteins without assigning their sequences to the experimental strains. |
| cat-target-cat2-image | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/80ea/9929924/795af3625a89/j_hsz-2022-0168_fig_004.jpg; Figure 4A, category 3, and panel E, GFP-Cat2, Pex3-mCherry and merged columns. | supports | The authors scored Cat2 as peroxisomal with wild-type Pex5 and with Pex5 S507D/S523D. Puncta overlapped the peroxisomal marker in both comparisons and in the double alanine control. These images do not measure an import rate. |
| cat-target-cat2-curve | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/80ea/9929924/6519216b01f0/j_hsz-2022-0168_fig_005.jpg; Figure 5D, annotations on the blue and red curves. The Results round the wild-type uncertainty to 11.3 nM. | supports | The fitted dissociation constant for the Cat2 probe rose from 115.7 ± 11.25 nM with wild-type Pex5 to 896.5 ± 195.1 nM with S507D/S523D. The decrease in affinity did not correspond to a detectable targeting defect for this reporter. |
| cat-target-mdm-index | https://europepmc.org/article/MED/8089171; Europe PMC MED 8089171, indexed abstract, mitochondrial morphology and the MDM10 product. | supports | The abstract places the gene product at the outer membrane and describes the large, round mitochondria in mutant cells. The band and fraction assignments come from the full article. |
| cat-target-pex-index | https://europepmc.org/article/MED/8858167; Europe PMC MED 8858167, indexed abstract, binding and the deletion phenotype. | supports | The abstract describes a peroxisomal membrane protein that interacts with the type 1 targeting receptor. The full article distinguishes the two fusion assays and the membrane and matrix markers. |
| shuttle-fractions-cat2-ratios | DOI:10.1038/s41467-017-00359-0; Supplementary Data 5, row 111, A–B, D–E, G–M (headings in row 2) | supports | CAT2 (YML042W) has mean supernatant-to-pellet ratios of 13.59 after sonication and 22.97 after carbonate treatment. The soluble and peripheral scores are 0.9815 and 0.0016, respectively. The integral score is zero. |
| shuttle-fractions-cat2-matrix | DOI:10.1038/s41467-017-00359-0; Supplementary Data 5, row 111, G–J and N–Q (headings in row 2) | supports | The authors classify Cat2 as soluble and place it in the matrix. The row does not resolve an isoform by its amino terminus or measure the direction of acetyl transfer. |
| shuttle-fractions-classes | PMID:28819139; Results, quantitative mapping (Figures 1–2) and Methods, statistical model and prediction | supports | In YPH499-derived yeast, distributions between supernatant and pellet after two treatments informed a statistical classification into soluble, peripheral and integral proteins. The class scores are distinct from organelle sidedness. |
| shuttle-fractions-cat2-annotation | PMID:28658629; Table S1, Results - Summary of Study, row 4825, A–B, F, H, M, Q, T, BE–BJ and row 2 | supports | YML042W matches the Cat2 reference protein P32796. The inner membrane flag is in the GO annotation block. Ratios are reported for group 1029, but BH4825 contains no experimental compartment assignment. |
| shuttle-fractions-yat1-outer | DOI:10.1038/s41467-026-72525-2; Supplementary Data 1, 740 yeast mt proteins, A675–F675 and M675, headings in rows 3 and 5 | supports | YAR035W (Yat1) has an outer membrane consensus (MOM). The literature column cites PMID 18427809. The manual assignment and the DeepMito prediction agree. This is a classification, without a direct membrane-face measurement. |
| shuttle-fractions-selection | PMID:42086547; Results, AP-MS profiling of mitochondrial proteins, Figure 1b and Supplementary Data 1 callout | supports | The authors selected a core of 740 mitochondrial proteins before constructing the interaction network. The compartment labels describe that initial set. |
| shuttle-fractions-yat1-topology-rule | DOI:10.1038/s41467-026-72525-2; Supplementary Data 1, 740 yeast mt proteins, C675, H675–J675, M675, AF675–AJ675 and column headings | supports | The rule cell combines literature and a cysteine flag. The topology block marks CX. The curated outer membrane list and both large-scale survey fields are unfilled for Yat1. The row does not record a beta-barrel call. |
| shuttle-fractions-integration | PMID:28819139; Results, Integrating a map of submitochondrial protein distribution, Figure 4f | supports | The authors incorporated outer membrane and intermembrane space reference sets to assign compartments. A soluble classification alone does not distinguish matrix from intermembrane space. |
| shuttle-fractions-mdm10-identity | UniProtKB:P18409; #/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value, #/uniProtKBCrossReferences/25 | supports | The S288C entry P18409 links MDM10, YAL010C and SGD:S000000008. This identifies the reference gene product without specifying the allele in a separate study. |
| shuttle-fractions-mdm10-outer | DOI:10.1038/s41467-017-00359-0; Supplementary Data 5, row 415, A–B, D–E, I, M and N (headings in row 2) | supports | MDM10 (YAL010C) has mean supernatant-to-pellet ratios of 0.341 and 0.209 after sonication and carbonate treatment, respectively. The integral score is 0.9705. The map places Mdm10 at the outer membrane. |
| shuttle-fractions-separation | PMID:28819139; Results, Deciphering integral inner and outer membrane proteins, Figure 4 and Methods, Identification of integral inner and outer membrane proteins | supports | For integral proteins the study compared outer membrane vesicles with total mitochondrial membranes. The final landscape distinguishes outer and inner membrane assignments. |
| shuttle-fractions-cat2-identity | UniProtKB:P32796; #/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value, #/uniProtKBCrossReferences/18 | supports | The S288C entry P32796 links CAT2, YML042W and SGD:S000004506. This identifies the reference gene product without specifying the allele in a separate study. |
| shuttle-fractions-crc1-identity | UniProtKB:Q12289; #/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value, #/uniProtKBCrossReferences/21 | supports | The S288C entry Q12289 links CRC1, YOR100C and SGD:S000005626. This identifies the reference gene product without specifying the allele in a separate study. |
| shuttle-fractions-crc1-inner | DOI:10.1038/s41467-017-00359-0; Supplementary Data 5, row 185, A–B, D–E, I, M and O (headings in row 2) | supports | CRC1 (YOR100C) has mean supernatant-to-pellet ratios of 0.179 and 0.0732 after sonication and carbonate treatment, respectively. The integral score is 0.9175. The map places Crc1 at the inner membrane. |
| shuttle-fractions-crc1-combined | PMID:28658629; Table S1, Results - Summary of Study, row 6015, A–B, F, H, M, T and BE–BJ | supports | YOR100C matches the reference carrier Q12289. The experimental submitochondrial field for protein group 1269 combines the intermembrane space and inner membrane. Column T is an annotation. |
| shuttle-fractions-yat1-identity | UniProtKB:P80235; #/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value, #/uniProtKBCrossReferences/19 | supports | The S288C entry P80235 links YAT1, YAR035W and SGD:S000000080. This identifies the reference gene product without specifying the allele in a separate study. |
| shuttle-fractions-pex5-identity | UniProtKB:P35056; #/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value, #/uniProtKBCrossReferences/25 | supports | The S288C entry P35056 links PEX5, YDR244W and SGD:S000002652. This identifies the reference gene product without specifying the allele in a separate study. |
| shuttle-fractions-pex5-pellet | PMID:8858166; Figure 7A and Results, p. 105, Pex5p distribution in wild-type cells | supports | In oleate-grown wild-type yeast, most full-length Pex5 signal was in the supernatant, with a smaller signal in the organelle pellet. Thiolase was enriched in the pellet. |
| shuttle-fractions-pex5-release | PMID:8858166; Figure 7C and Results, p. 105, differential release | supports | Pex5 followed cytosolic phosphoglucose isomerase during differential release. Most catalase was retained until later and the integral membrane control Pas21 was largely retained throughout. |
| shuttle-fractions-pex5-estimate | PMID:8858166; Discussion, p. 106, A Role for Pex13p and Pex5p in Peroxisomal Protein Import | supports | The authors estimated that about 85% of Pex5 was cytosolic in the fractionation experiment. They proposed that the receptor delivers cargo to the peroxisomal membrane. |
| shuttle-fractions-pex5-survey | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (B) Cytosolic pool estimates, A1299–G1299 and M1299 | supports | P35056 (PEX5) has a mean cytosolic fraction of 0.4324 with standard deviation 0.2402 across six measurements. The complementary 0.5676 is the combined noncytosolic fraction. |
| shuttle-fractions-pool-method | PMID:41330938; Figure 1a–b, Results on unperturbed maps and Methods, Yeast strains and Cytosolic pool analysis | supports | The study mapped unperturbed W303-derived yeast in three biological replicates with two technical replicates each. Cytosolic recovery used yield-weighted intensities across seven fractions. Leakage and sedimentation of soluble complexes can affect the estimate. |
| shuttle-fractions-pex5-annotation | UniProtKB:P35056; #/comments/3/subcellularLocations/0/location, #/comments/3/subcellularLocations/1/location | supports | The reviewed receptor entry lists both cytosol and peroxisomal matrix. The two fractionation comparisons here support cytosolic and peroxisome-associated pools without distinguishing the matrix from the membrane. |
| shuttle-fractions-pex5-gradient | PMID:8858166; Figure 7B and Results, p. 105, density gradient | supports | The sedimentable fraction of Pex5 followed peroxisomal 3-hydroxyacyl-CoA dehydrogenase. The mitochondrial succinate dehydrogenase peak was separate. This shows association with peroxisomes without resolving a membrane face or matrix entry. |
| shuttle-fractions-pex5-classifier | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (C) SVM predictions, A2193–F2193 | supports | The reference label and the medium-confidence classifier output for P35056 are both peroxisomal. The separate flag marks a cytosolic pool exceeding 30%. The score does not quantify receptor occupancy within peroxisomes. |
| shuttle-fractions-markers | PMID:41330938; Results on steady-state compartment markers, Figure 1 and Supplementary Data 2a–b | supports | The study used annotations and matching classifications to define compartment markers. Predictions for these markers depend on the reference set. The separate pool estimates use the cytosolic fraction as well as the organelle fractions. |
| shuttle-fractions-raw-ratios | https://pmc-oa-opendata.s3.amazonaws.com/PMC5561175.1/41467_2017_359_MOESM4_ESM.xlsx; Supplementary Data 2, rows 70, 321 and 362. D–E compared with S, AF, AS, BF, BS, CF, CS and DF. | supports | Four published ratios per treatment reproduce each average for Cat2, Mdm10 and Crc1. All eight Cat2 ratios favor the supernatant. All eight ratios for each membrane protein favor the pellet. |
| shuttle-fractions-outer-fraction | https://pmc-oa-opendata.s3.amazonaws.com/PMC5561175.1/41467_2017_359_MOESM6_ESM.xlsx; Supplementary Data 4, rows 28 and 143, A–D. Individual datasets MQ, rows 29 and 144. | supports | The average relative outer membrane signal was 76.14 for Mdm10 and 0.276 for Crc1 on the published scale. Neither protein is a tracer of acetylcarnitine. |
| shuttle-fractions-pool-reference | https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM5_ESM.xlsx; Supplementary Data 2, reference rows 644, 1672, 3140, 3196 and 4474. Marker row 1545. | supports | Pex5 is a peroxisome marker. Cat2, Yat2, Yat1 and Crc1 have reference rows, but lack corresponding copy, cytosolic fraction and classifier entries in Supplementary Data 1. Their annotations are not new fraction measurements. |
| shuttle-fractions-bait | https://pmc-oa-opendata.s3.amazonaws.com/PMC13350749.1/41467_2026_72525_MOESM4_ESM.xlsx; Supplementary Data 2, row 232, columns A–C. Compare Supplementary Data 1, BC675–BD675. | supports | One Yat1 bait purification is listed. The successful column has a dash. A purification count alone gives neither a localization nor evidence of a recovered bait complex. |
| shuttle-fractions-network | https://pmc-oa-opendata.s3.amazonaws.com/PMC13350749.1/41467_2026_72525_MOESM5_ESM.xlsx; Supplementary Data 3, 13716 HC PPI, B–F, YAR035W checked in both positions. | supports | There are 91 unique high-confidence pairs involving Yat1. The source labels 90 as co-fractionation and one as affinity purification. The pair with YER024W is absent from this high-confidence table. |
| shuttle-fractions-scores | https://pmc-oa-opendata.s3.amazonaws.com/PMC13350749.1/41467_2026_72525_MOESM6_ESM.xlsx; Supplementary Data 4, 1,648 OMM-non-mt PPIs sheet, row 19, B–O. | supports | The Yat1–Yat2 pair is explicitly below threshold. The AP-MS and CF-MS values are 5.26 and 2.97. The displayed numbers sum to 8.23 while the combined column reads 8.24. The individual values govern the comparison. |
| shuttle-fractions-cutoffs | PMID:42086547; Results, Defining high-quality mtPPIs, Figure 2a. | supports | The AP-MS cutoff was 5.34 and the co-fractionation cutoff was 3.12 in the respiratory comparison. Neither individual score for Yat1 and Yat2 passes its cutoff. |
| shuttle-fractions-subset | https://pmc-oa-opendata.s3.amazonaws.com/PMC13350749.1/41467_2026_72525_MOESM9_ESM.xlsx; Supplementary Data 7, Final from previous sheet, rows 3334 and 4569. Figure 3a sheet, columns B–M. | supports | The final labels are mitochondrial for Yat1 and cytosolic for Yat2. The outer membrane subset contains 81 of the 91 Yat1 pairs, all labeled as co-fractionation. No pair in the subset joins Yat1 and Yat2. |
| shuttle-fractions-prior-rule | https://pmc-oa-opendata.s3.amazonaws.com/PMC13350749.1/41467_2026_72525_MOESM1_ESM.pdf; Supplementary Information, Supplementary Note 1, page 2. | supports | The authors used literature, reference assignments and computational rules for classification. The cysteine screen addresses potential intermembrane space proteins. It does not measure exposure at the outer membrane. |
| shuttle-fractions-subsets | https://pmc-oa-opendata.s3.amazonaws.com/PMC13350749.1/41467_2026_72525_MOESM2_ESM.pdf; Description of Additional Supplementary Information, entries for Data 1–4 and 7. | supports | The authors distinguish the core bait list, counts of purification attempts, final association network and validation subsets. Inclusion in the table of pairs seen by both approaches is a separate criterion from high confidence. |
| shuttle-fractions-network-abstract | https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A42086547+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1; Europe PMC, MED 42086547, #/resultList/result/0/abstractText. | supports | The yeast connectivity study combines two approaches to protein associations. Its general scope does not establish Yat1 topology or a catalytic function for Yat2. |
| shuttle-fractions-pex5-abstract | https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A8858166+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1; Europe PMC, MED 8858166, #/resultList/result/0/abstractText. | supports | The summary distinguishes detection of the largely cytosolic receptor and its smaller peroxisome-associated pool from the proposed delivery model. |
| oleate-genetics | PMID:43182557 https://doi.org/10.1016/j.bbadva.2026.100208; p. 7, Figure 6 and Results on the glyoxylate cycle, comparison of single and double deletions. | supports | The authors report 47% of wild-type oleate oxidation in crc1Δ, 45% in pex11Δ and 15% in pex11Δ crc1Δ. The cit2Δ crc1Δ control retained 4% by their account. |
| oleate-readout | PMID:43182557 https://doi.org/10.1016/j.bbadva.2026.100208; p. 7, Figure 6 and accompanying Results. See p. 10, octanoate and oleate oxidation measurements. | supports | The oleate assay summed labeled carbon dioxide and acid-soluble products from [1-¹⁴C]oleate in whole yeast cells. It did not follow acetylcarnitine across a membrane. |
| oleate-strains | PMID:43182557 https://doi.org/10.1016/j.bbadva.2026.100208; p. 9, Yeast strains, BY4742 deletion list and separate BJ1991 strains. | supports | The authors list crc1Δ, cit2Δ crc1Δ, pex11Δ crc1Δ and pex11Δ cit2Δ in BY4742. They list pex11Δ in both backgrounds and omit the cit2Δ single mutant from the strain list. |
| oleate-plot | PMID:43182557 https://doi.org/10.1016/j.bbadva.2026.100208; p. 7, Figure 6, C18:1 axis and three bars for pex11Δ cit2Δ, pex11Δ and cit2Δ. See the legend and adjoining Results. | supports | The pex11Δ cit2Δ bar is near 22, the pex11Δ bar near 23 and the cit2Δ bar near 39 pmol per hour per million cells. The text reports no further decrease relative to cit2Δ. The legend specifies comparisons with wild type. |
| oleate-redox | PMID:43182557 https://doi.org/10.1016/j.bbadva.2026.100208; p. 2, Figure 1C. See pp. 6–7, Figure 5B–C and the carnitine ester measurements. | supports | The pathway diagram proposes acetylcarnitine export. Figure 5B shows rescue of oleate oxidation by the heterologous NAD carrier. Figure 5C uses targeted human CPT2 to report hydroxy and keto C16 species, distinct from the two-carbon ester. |
| oleate-text | PMC13864015.1; Results, Pex11p also functions in the glyoxylate cycle, closing comparison. Data availability. | context_only | The machine-readable Results also use cit2Δ as the comparator. The authors offer data on request. No mutant-to-mutant significance test can be inferred from the plotted difference. |
| apex-compartments | PMID:40524011 https://doi.org/10.1038/s44318-025-00486-1; Figure 1G–J, Figure EV1 and Results on the distribution of proteins between the two reporter preparations. Data availability, Dataset EV1. | context_only | The intermembrane space reporter recovered outer membrane proteins. Inner membrane proteins had mixed patterns. The authors link Dataset EV1 to PXD057245. An intermembrane space signal alone cannot distinguish the membranes. |
| apex-yat1 | PMID:40524011 https://doi.org/10.1038/s44318-025-00486-1; Dataset EV1, Description and Normalized signal sum, P80235 row 1113, AI, AJ, AS, AU and AV. All eight comparison sheets. | context_only | Five numerical signals occur for Yat1. They are in MR6IMS replicates 3 and 4 and WTIMS replicates 1, 3 and 4. The other 43 entries are NA. None of the comparison tables reports an estimate for this group. |
| apex-yat2 | PMID:40524011 https://doi.org/10.1038/s44318-025-00486-1; Dataset EV1, Normalized signal sum, P40017 row 797, AI, AJ, AS and AV. All eight comparison sheets. | context_only | The four numerical signals for Yat2 fall in MR6IMS replicates 3 and 4 and WTIMS replicates 1 and 4. The eight comparison tables omit this group. Missing values do not establish the absence of the protein. |
| apex-controls | PMID:40524011 https://doi.org/10.1038/s44318-025-00486-1; Dataset EV1, MR6 IMS - MR6 Su9, rows 42 and 428. Description sheet, logFC. | context_only | In the same wild-type contrast, the reported log2 differences for Cat2 and Crc1 are about −5.00 and +2.72. These control rows illustrate the direction of the comparison. They supply no effect size for Yat1 or Yat2. |
| apex-run-key | PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245; txt.zip, txt/summary.txt, Raw file and Experiment fields, S1 and S2 wild-type series. | context_only | S2_WT_2 maps to the MR6_2 run. The S2 and S1 wild-type IMS series map to the M_WT_IMS and W_WT_IMS files, respectively. Each series has four distinct runs. |
| apex-yat1-search | PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245; txt.zip, txt/proteinGroups.txt, line 1650, ID 1648, P80235. Unique peptides, Identification type and LFQ intensity across the 48 experiments. | context_only | The search assigns six unique peptides to Yat1. Both four-run wild-type IMS series and the S2_WT_2 control have MS/MS identifications. Only five IMS runs have nonzero LFQ intensity. Detection counts and quantitative coverage differ. |
| apex-yat2-search | PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245; txt.zip, txt/proteinGroups.txt, line 1170, ID 1168, P40017. Unique peptides, Identification type and LFQ intensity. | context_only | Six unique peptides are assigned across the study. In the wild-type series, Yat2 has MS/MS identifications in two S1 IMS runs and three S2 IMS runs, with only four nonzero LFQ values. Mutant preparations are separate. |
| apex-mock-peptide | PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245; txt.zip, txt/peptides.txt, Protein group IDs 1648 and 1168, six unique rows each. In particular, ID 23332 on line 23334 and the Identification type columns. | context_only | The Yat1 identification in the MR6 control is assigned to a distinct peptide. That peptide has no IMS identification in the table. The six peptide rows for each protein reproduce the reported group-level identification patterns when matching is distinguished from MS/MS. |
| shuttle-salt-locus | Entrez:852429; Gene-track_geneid, Entrezgene_source/BioSource/BioSource_org/Org-ref, Gene-ref_locus, Gene-ref_locus-tag and Gene-ref_db, SGD | supports | NCBI Gene identifies AGP2 as YBR132C in S. cerevisiae S288C, taxon 559292, and links it to SGD S000000336. This is the reference locus for comparisons across yeast strains. |
| shuttle-salt-product | Entrez:852429; Entrezgene_locus, Gene-commentary_products, Agp2p peptide accession and version. See also Other-source, UniProtKB/Swiss-Prot, P38090. | supports | The reference transcript has a peptide product labeled Agp2p with RefSeq accession NP_009690.1. The record includes the reviewed protein accession P38090. |
| shuttle-salt-protein | UniProtKB:P38090; #/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/4, /17 and /20, #/sequence/length | supports | Reviewed P38090 links the 596-residue S288C protein to NP_009690.1, AGP2, YBR132C, GeneID 852429 and SGD S000000336. These cross-references identify the product independently of any transport annotation. |
| shuttle-salt-pbs | UniProtKB:P08018; #/genes/0, #/proteinDescription/recommendedName, #/organism/taxonId, #/uniProtKBCrossReferences/5, /21 and /24 | supports | P08018 identifies S288C MAP kinase kinase Pbs2, locus YJL128C, with RefSeq NP_012407.2, GeneID 853313 and SGD S000003664. The reference entry does not specify the sequence of the assay plasmids. |
| shuttle-salt-activity | GO:1901235; #/results/0/definition/text and #/results/0/aspect | supports | The molecular function covers transfer of (R)-carnitine across a membrane. In the intact-cell assays, inward uptake is inferred from retention of externally supplied tracer. This readout does not resolve individual transporters. |
| shuttle-salt-salt | CHEBI:26710; #/obo_id, #/label, #/synonyms and #/is_obsolete | supports | ChEBI identifies NaCl as sodium chloride. The experiment adds the salt and does not resolve the separate contributions of its ions. |
| shuttle-salt-potassium | CHEBI:32588; #/obo_id, #/label, #/synonyms and #/is_obsolete | supports | The KCl synonym identifies potassium chloride in the second exposure series. |
| shuttle-salt-polyol | CHEBI:30911; #/obo_id, #/label, #/synonyms and #/is_obsolete | supports | ChEBI lists Sorbitol under glucitol. The paper does not specify an enantiomer, so the record uses the stereochemically broader term. |
| shuttle-salt-deletion | DOI:10.1016/s1016-8478(23)15052-7; p. 408, Media, strains, and plasmids, W303-1a and agp2Δ | supports | The authors replaced the AGP2 coding region with URA3 in the W303-1a background and checked the disruption by Southern blotting. The resulting agp2 strain is distinct from the insertion reporter. |
| shuttle-salt-retention | DOI:10.1016/s1016-8478(23)15052-7; p. 408, Carnitine uptake, and p. 410, Figure 3A legend | supports | The assay used 5 µM radiolabeled L-carnitine. The investigators filtered cells, washed them with buffer and counted retained radioactivity by scintillation. Accumulation over time can depend on processes beyond membrane passage. |
| shuttle-salt-time | DOI:10.1016/s1016-8478(23)15052-7; pp. 409–410, Figure 3A, parent and agp2Δ traces and normalization | supports | In W303-1a the parental signal rose to the reference value at 120 minutes. The agp2 deletion remained near one tenth of that value at 120 minutes. This trace retains a small signal, so the assay does not establish zero uptake. |
| shuttle-salt-dosage | DOI:10.1016/s1016-8478(23)15052-7; pp. 409–410, Results spanning the page break immediately before the NaCl uptake comparison | context_only | The authors report higher uptake with multicopy full-length AGP2 in wild-type cells than with vector alone. They do not show the data. This comparison differs from complementation of an agp2 deletion. |
| shuttle-salt-double | DOI:10.1016/s1016-8478(23)15052-7; p. 408, Media, strains, and plasmids, SO622. See p. 410, Figure 4A, NaCl series and EtBr rows. | context_only | SO622 carries both ssk1::HIS3 and ste11::LEU2 in the W303-1a background. The untreated double mutant shows a weaker AGP2 RNA signal than the parent. Figure 4A also includes an ssn6 mutant, which Figure 4B omits. |
| shuttle-salt-joint | DOI:10.1016/s1016-8478(23)15052-7; pp. 410–411, Figure 4A–B and Results preceding the PBS2 comparison | context_only | The authors report reduced uptake in the double mutant alongside lower AGP2 RNA. This paired phenotype does not attribute uptake to either deleted gene alone or establish that the RNA change mediates all of the effect. |
| shuttle-salt-symbols | DOI:10.1016/s1016-8478(23)15052-7; p. 410, Figure 4B, inset and caption, and p. 408, Carnitine uptake | context_only | The inset assigns filled circles to wild type and open circles to the double mutant. The caption reverses them and specifies a carbon-1 tracer where Methods specifies methyl labeling. The Results support only the qualitative comparison used here. |
| shuttle-salt-fusion | DOI:10.1016/s1016-8478(23)15052-7; pp. 408–409, mTn3 library, Figure 2A and 2C, plasmid rescue and Southern analysis | supports | The BWG7a screen yielded an in-frame lacZ insertion at AGP2 codon 290. The probe detected one band in the mutant lane. This reporter tests expression from the disrupted locus. |
| shuttle-salt-reporter | DOI:10.1016/s1016-8478(23)15052-7; p. 409, Figure 2B, minus and plus NaCl, and figure legend | supports | After one hour at 1.0 M NaCl the mean reporter activity was roughly half the untreated value. The error bars give standard deviations across three independent experiments. The readout is β-galactosidase activity. |
| shuttle-salt-blot | DOI:10.1016/s1016-8478(23)15052-7; pp. 408–409, Northern blot analysis, Figure 2D and caption | supports | The authors probed total RNA from exponentially growing W303-1a cells after one hour of treatment. Figure 2D shows AGP2, a control labeled ALD2, and ethidium bromide staining for each series. Methods spells the control ADL2. |
| shuttle-salt-sodium-rna | DOI:10.1016/s1016-8478(23)15052-7; p. 409, Figure 2D, NaCl columns, 0–1.0 M. See also p. 410, Figure 4A, wild type. | supports | AGP2 signal weakens at higher NaCl concentrations relative to the untreated lane. The control transcript strengthens at intermediate salt. The untreated and salt-treated wild-type lanes in Figure 4A show the same direction for AGP2. |
| shuttle-salt-kcl-rna | DOI:10.1016/s1016-8478(23)15052-7; p. 409, Figure 2D, KCl columns, 0–1.0 M | supports | The AGP2 band is much weaker in the 1.0 M KCl lane than in the untreated lane. The control signal increases at intermediate concentrations. These lanes measure steady-state RNA abundance. |
| shuttle-salt-sorb-rna | DOI:10.1016/s1016-8478(23)15052-7; p. 409, Figure 2D, sorbitol columns, 0–1.0 M | supports | The AGP2 signal at the high end of the sorbitol series falls below the untreated signal while the control transcript increases. A nonionic solute thus reproduces the direction seen with the salts. |
| shuttle-salt-nacl-uptake | DOI:10.1016/s1016-8478(23)15052-7; p. 410, Figure 3B, plot key and caption, and Results below the panel | supports | The paper reports that 0.8 M NaCl suppressed W303-1a uptake. The inset labels the lower trace as salt treated. The caption assigns the opposite symbols. The direction follows the Results and inset without using the curves to estimate a fold change. |
| shuttle-salt-construct | DOI:10.1016/s1016-8478(23)15052-7; p. 408, Media, strains, and plasmids, and p. 411, Figure 5 legend | supports | TM260 carries pbs2::LEU2. The investigators compared functional PBS2 on 903CU-PBS2 with constitutively active PBS2DD on pGDG21. Both plasmids carry URA3. The paper does not establish matched kinase abundance. |
| shuttle-salt-induction | DOI:10.1016/s1016-8478(23)15052-7; p. 411, Figure 5 legend and Results, glucose to galactose transfer | supports | For the GAL promoter experiment the cells were shifted to galactose medium at time zero. The figure specifies 5 µM L-[1-¹⁴C]carnitine. The general assay description on p. 408 names a methyl label. The comparison is confined to Figure 5. |
| shuttle-salt-bars | DOI:10.1016/s1016-8478(23)15052-7; p. 411, Figure 5, paired PBS2 and PBS2DD bars at 5, 15, 30, 60 and 120 minutes | supports | The PBS2DD bar is shorter at every sampled time. At 120 minutes its height is about two thirds of the PBS2 control. Both series rise over time. The plot supplies no uncertainty estimates for these differences. |
| shuttle-salt-rna-limit | DOI:10.1016/s1016-8478(23)15052-7; p. 411, Results and proposed model below Figure 5 | context_only | The authors report lower AGP2 mRNA with PBS2DD but show no corresponding RNA panel. They propose a role for Hog1. This comparison does not test direct kinase action on Agp2 or establish which protein carries carnitine. |
| shuttle-rna-background | PMID:35265837; PMC8900196.1, SEC2-1, SEC2-2, SEC2-5 and SEC2-6. | context_only | The authors compared BY4741 with YGM61 (HOG1::KanMX4) after 15 minutes at 0.4 M NaCl. They analyzed a genotype-by-treatment interaction separately from the five-experiment wild-type catalog. |
| shuttle-rna-atlas | https://raw.githubusercontent.com/CellSignaling/OsmoAtlas_StressFeatures_2021/d16baf2d9f4c676e801a2b4fe21cccc11cbad24d/tables/Supplementary_Table_1_OsmoAtlas.tab; Supplementary Table 1, lines 840 and 2619, YBR132C and YGL077C. | context_only | The pooled estimate for AGP2 is +2.513 on the log2 scale with adjusted P about 7.9 × 10⁻²⁹. HNM1 has an estimate of −0.813 and falls in the unresponsive class under the study threshold. The pooled catalog overlaps with the individual experiments. |
| shuttle-rna-coding | https://raw.githubusercontent.com/CellSignaling/OsmoAtlas_StressFeatures_2021/d16baf2d9f4c676e801a2b4fe21cccc11cbad24d/1_yeast_stress_genes_catalog.Rmd; Yeast catalog analysis, lines 175–179, 229–233, 257–261, 284–288, 308–312 and 323–359. | context_only | Wild type and basal medium are the reference levels. The joint model tests an absolute interaction exceeding 0.25 on the log2 scale. The separate within-genotype tests use a threshold of 1. The interaction estimate comes from the joint fit. |
| shuttle-rna-key | https://raw.githubusercontent.com/CellSignaling/OsmoAtlas_StressFeatures_2021/d16baf2d9f4c676e801a2b4fe21cccc11cbad24d/data/original_data/sample_classification_Mariona_mutant.tab; Sample, genotype and condition columns, lines 2–13. Compare experiment 2 of GSE171427. | context_only | Samples 01–06 correspond to wild type and 07–12 to HOG1_KO. In each group basal and salt samples alternate, beginning with basal. The sample order in the normalized output differs from this input order. |
| shuttle-rna-counts | https://raw.githubusercontent.com/CellSignaling/OsmoAtlas_StressFeatures_2021/d16baf2d9f4c676e801a2b4fe21cccc11cbad24d/data/derived_data/counts/S_cerevisiae_Mariona.counts; Mariona count matrix, header and all 7,126 feature rows, in particular line 4177. | context_only | The feature IDs and all twelve raw count columns agree with GEO experiment 2 after replacing library codes with the condition headers. The normalized columns in the interaction file must be read by sample ID. |
| shuttle-rna-first | https://ftp.ncbi.nlm.nih.gov/geo/series/GSE171nnn/GSE171427/suppl/GSE171427_S_cerevisiae_NaCl_experiment1_raw_readcounts.txt.gz; GSE171427, first count matrix, header and line 4177. | context_only | In the separate wild-type triplicates, YBR132C has 236, 243 and 272 reads at baseline and 1986, 1820 and 2488 under salt. A median-of-ratios check across positive rows gives the same upward direction. |
| shuttle-rna-second | https://ftp.ncbi.nlm.nih.gov/geo/series/GSE171nnn/GSE171427/suppl/GSE171427_S_cerevisiae_NaCl_experiment2_HOG1KO_raw_readcounts.txt.gz; GSE171427, experiment 2 matrix, header and line 4177. | context_only | The three basal and salt counts for AGP2 are 169, 183, 283 and 1397, 949, 1080 in wild type. The corresponding sets are 252, 150, 209 and 283, 331, 363 in the deletion. These raw counts check direction and sample identity. The adjusted tests come from the deposited model. |
| shuttle-rna-interaction | https://raw.githubusercontent.com/CellSignaling/OsmoAtlas_StressFeatures_2021/d16baf2d9f4c676e801a2b4fe21cccc11cbad24d/results/S_cerevisiae/hog1_dependency/results_hog1Dependency.tab; Hog1 dependency output, header and line 4177, YBR132C, columns 2–7. | context_only | The estimated log2 salt responses are +2.331 in wild type and +0.404 in the deletion. The interaction is −1.920 with adjusted P = 0.00121. The knockout attenuates early induction. The comparison does not establish direct promoter regulation. |
| shuttle-rna-hnm | https://raw.githubusercontent.com/CellSignaling/OsmoAtlas_StressFeatures_2021/d16baf2d9f4c676e801a2b4fe21cccc11cbad24d/results/S_cerevisiae/hog1_dependency/results_hog1Dependency.tab; Hog1 dependency output, line 1728, YGL077C, columns 2–7. | context_only | For HNM1 the two within-genotype log2 estimates are −0.899 and −0.505. The interaction estimate is +0.401. All three adjusted P values are 1 under the specified thresholds. These results do not establish a matched HNM1 response to AGP2 induction. |
| shuttle-rna-classification | https://raw.githubusercontent.com/CellSignaling/OsmoAtlas_StressFeatures_2021/d16baf2d9f4c676e801a2b4fe21cccc11cbad24d/results/S_cerevisiae/hog1_dependency/hog1Dependency_boxplot_data.tsv; Boxplot data, line 477, row index 4176, YBR132C and AGP2. | context_only | The authors classify AGP2 as upregulated and less upregulated in the mutant. This classification and the interaction coefficients derive from the same experiment. |
| shuttle-rna-diploid | PMID:41509394; PMC12776145.1, preprint, sections S6, S8 and S11. | context_only | The study compared isogenic diploids after 45 minutes at 0.4 M NaCl. The investigators repeated the S288C comparison in triplicate after discovering that the initial deletion strain was haploid. They used an edgeR model with sample type and biological replicate. |
| shuttle-rna-strains | https://pmc-oa-opendata.s3.amazonaws.com/PMC12776145.1/media-1.xlsx; Supplement 1, Table S1, rows 3 and 4, and Table S5, columns A–I. | context_only | JL518 and JL1630 are the S288C control and hog1 deletion. Table S5 uses HOG1 for the mutant and HOG1vsWT for the difference in responses. For both AGP2 and HNM1, subtraction of the wild-type estimate from the mutant estimate reproduces the reported contrast. |
| shuttle-rna-later | https://pmc-oa-opendata.s3.amazonaws.com/PMC12776145.1/media-1.xlsx; Table S5 Diff Gene Expression, S288C, NaCl, YBR132C, rows 56817, 44226 and 55138. | context_only | The log2 AGP2 changes are +1.313 in wild type and +1.436 in the deletion, each with FDR below 0.0001. Their difference is +0.123 with FDR 0.912. This experiment detects induction in both backgrounds and does not establish equivalence. |
| shuttle-rna-later-hnm | https://pmc-oa-opendata.s3.amazonaws.com/PMC12776145.1/media-1.xlsx; Table S5, S288C, NaCl, YGL077C, rows 61590, 49028 and 54158. | context_only | The HNM1 estimates are +0.141 in wild type and −0.157 in the deletion. The difference has FDR 0.808. The data do not establish coordinated expression or measure transport. |
| shuttle-rna-crosscheck | https://ftp.ncbi.nlm.nih.gov/geo/series/GSE312nnn/GSE312455/suppl/GSE312455_HOG1_RSEM_raw_gene_counts.tsv.gz; GSE312455, RSEM gene counts, header and line 398. DBY8268 control and NaCl triplicates only. | context_only | In the DBY8268 wild type the AGP2 counts are 228, 208, 328 before treatment and 557, 627, 819 after salt. The matched deletion groups are 212, 192, 176 and 578, 559, 1291. Within this subset a median-of-ratios check gives increases in both groups, consistent with Table S5. |
| shuttle-rna-macro-methods | https://pmc.ncbi.nlm.nih.gov/articles/PMC2685517/; PMID 19369426, Figure 1 legend and Methods on yeast strains, genomic run-on and mRNA amounts. | context_only | The W303-1A time course used 0.4 M NaCl and ended at 15 minutes. The authors describe normalization of hybridization signals and measurement of polyadenylated RNA per cell. The separate run-on experiment measures transcription rate. |
| shuttle-rna-probe | https://ftp.ncbi.nlm.nih.gov/geo/platforms/GPL4nnn/GPL4565/soft/GPL4565_family.soft.gz; Platform table, header and line 2810, ID, ORF and Gene name. | context_only | The single platform row for YBR132C assigns spot R15 - C3 : 5 to AGP2. Its broad functional annotation does not determine transport specificity. |
| shuttle-rna-early-wt | https://ftp.ncbi.nlm.nih.gov/geo/series/GSE13nnn/GSE13097/matrix/GSE13097_series_matrix.txt.gz; Series matrix, sample titles, processing and platform on lines 30, 49 and 50. Line 2653, R15 - C3 : 5. | context_only | In the three W303-1a series, the 15-minute array values exceed their own baselines (100.151 vs 80.919, 38.355 vs 21.614 and 209.131 vs 70.439). GEO describes background subtraction only. These are raw signal comparisons without the paper’s per-cell normalization. |
| shuttle-rna-early-mutant | https://ftp.ncbi.nlm.nih.gov/geo/series/GSE13nnn/GSE13099/matrix/GSE13099_series_matrix.txt.gz; Series matrix, lines 31, 50, 51 and 2654, same platform spot and sampling times. | context_only | The 15-minute signal in the W303 hog1 mutant is higher than baseline in replicates 1 and 3 and lower in replicate 2. Neither a quantitative genotype effect nor an independent one-hour result follows from these unnormalized comparisons. |
| shuttle-hog1-identity | UniProtKB:P32485; #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/6, /20 and /23, #/sequence/length | supports | S288C HOG1 is YLR113W, with GeneID 850803, SGD S000004103 and RefSeq NP_013214.1. The reviewed reference protein has 435 residues. These identifiers do not specify the sequence of every experimental strain. |
| shuttle-hog1-sites | UniProtKB:P32485; #/comments/10/texts/0, #/features/11 and /12, #/sequence/value | supports | The reviewed entry assigns activating phosphorylation by Pbs2 to Thr174 and Tyr176 in the TGY segment of Hog1. The reference also has lysines at positions 52 and 53. These are reference positions for the controls in Figure 2A. |
| shuttle-hog1-kinase | UniProtKB:P08018; #/comments/0/texts/0, #/genes/0 and #/sequence/value | supports | Reviewed Pbs2 from YJL128C activates Hog1 by phosphorylation. The Pbs2 reference has Lys389, Ser514 and Thr518 at the positions changed in the kinase and activation-site controls. |
| shuttle-hog1-background | PMID:32011004; Table 1, KT209, KT234 and KT235. Figure 2A–C legend. | supports | All three strains lack Ssk2, Ssk22, Sho1, Opy2, Hkr1 and Msb2. KT209 and KT235 carry STE11-Q301P. KT209 lacks chromosomal PBS2 and KT235 lacks HOG1. The authors used single-copy plasmids with the genes under their own promoters. |
| shuttle-hog1-recipient | DOI:10.15252/embj.2019103444; Figure 2A, KT235, lanes 1–9, Hog1-P and total Hog1. | supports | At 1 M NaCl the phospho signal is visible with wild-type Hog1 and with the inactive K52S/K53N control. The T174A/Y176A lanes retain total Hog1 without a comparable phospho band. The assay does not determine occupancy at each site separately. |
| shuttle-hog1-restoration | DOI:10.15252/embj.2019103444; Figure 2B, KT209, lanes 1–8. Compare the paired minus and plus NaCl lanes and the total Hog1 row. | supports | A clear phospho band appears after salt treatment with restored wild-type PBS2 in lane 4. Empty vector, Pbs2 S514A/T518A and Pbs2 K389M lack a comparable band under salt. Total Hog1 is detectable in each pair. |
| shuttle-hog1-time | PMID:32011004; Results accompanying Figure 2A–C and legend, strain and exposure details. | supports | The immunoblots followed ten minutes of NaCl treatment. The authors identify K389M as a catalytic defect in Pbs2 and S514A/T518A as a loss of activating phosphorylation sites. The inactive Hog1 control argues against a requirement for Hog1 autophosphorylation in this assay. |
| shuttle-hog1-variant | PMID:32011004; Table 1, KT234. Figure 2C–E and legend, plasmid and timing. | context_only | KT234 lacks Ste11 as well as Ssk2, Ssk22 and Pbs2. The study identifies a Pbs2 S514D/T518D construct on YCplac22I′. The five-minute Phos-tag series differs from the ten-minute immunoblot. The authors did not measure carnitine uptake in these comparisons. |
| shuttle-hog1-signal | DOI:10.15252/embj.2019103444; Figure 2C, lanes 3, 6 and 9. Figure 2D, 0, 0.4 and 1 M lanes. | context_only | In KT234 at 1 M NaCl, a Hog1 phospho band is visible with Pbs2 S514D/T518D and lacks an equivalent in the vector and wild-type PBS2 lanes. The separate gel in panel D gives 0%, 5.1% and 20.2% for the three selected doses. These are example lane values. |
| shuttle-hog1-boundary | DOI:10.1016/s1016-8478(23)15052-7; Lee et al., p. 408, Media, strains, and plasmids, and p. 411, Figure 5. Compare PMID 32011004, Figure 2D. | context_only | The uptake paper names pGDG21 and TM260. The phosphorylation experiment uses a different plasmid and background. The substitutions specified for the latter construct cannot be assigned to the uptake plasmid from the shared DD designation. |
| shuttle-hog1-gene | Entrez:852429; Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag and Gene-ref_db | supports | AGP2 in the S288C reference corresponds to YBR132C and SGD S000000336. YBR132C is the row key in both RNA analyses. |
| shuttle-hog1-strains | PMID:35265837; PMC8900196.1, Methods SEC2-1 and SEC2-2, strain and stress conditions. | supports | The study compared BY4741 with its HOG1::KanMX4 derivative YGM61 in early log phase, with and without 0.4 M NaCl for 15 minutes. Each condition has three biological replicates. |
| shuttle-hog1-model | PMID:35265837; Methods SEC2-5 and SEC2-6, definitions of responsive genes and Hog1 dependence. | supports | The genotype analysis used a genotype-by-stress interaction with an adjusted significance threshold of 0.05 and an absolute log2 interaction threshold of 0.25. The separate five-experiment catalog combines overlapping samples. |
| shuttle-hog1-induction | DOI:10.1093/nargab/lqac018; results_hog1Dependency.tab, header and line 4177, YBR132C, columns 4–7. | supports | The estimated log2 salt response of AGP2 was +2.331 in wild type and +0.404 in the deletion. The respective adjusted P values were 0.00181 and 1. These estimates are within-genotype responses to salt. |
| shuttle-hog1-interaction | DOI:10.1093/nargab/lqac018; results_hog1Dependency.tab, line 4177, YBR132C, lfc_interaction and padj_interaction. | supports | The joint model gives a log2 interaction of −1.920 with adjusted P = 0.00121. The deletion attenuated the early induction in this background. This is a genetic effect on RNA abundance and does not establish promoter binding. |
| shuttle-hog1-separate | DOI:10.1093/nargab/lqac018; results_hog1Dependency.tab, line 1728, YGL077C, columns 2–7. | context_only | HNM1 has log2 estimates of −0.899 in wild type and −0.505 in the deletion. Its interaction estimate is +0.401 with adjusted P = 1. The early AGP2 response does not by itself establish a change in HNM1 expression or carnitine flux. |
| shuttle-hog1-ploidy | PMID:41509394; PMC12776145.1, Methods S6, S8 and S11, sample collection, sequencing and differential expression. | supports | The preprint reports a 45-minute treatment with 0.4 M NaCl in the DBY8268 background. The investigators repeated the S288C comparison in biological triplicate with verified diploids after identifying a ploidy mismatch in the original deletion strain. |
| shuttle-hog1-pair | DOI:10.64898/2025.12.28.696518; Supplement 1, Table S1, rows 3–4. Compare Table S5, S288C and NaCl, genotype column. | supports | JL518 is the control. JL1630 has both copies of HOG1 disrupted. The table labels the mutant response HOG1 and the difference in responses HOG1vsWT. For AGP2 the difference equals the mutant estimate minus the wild-type estimate. |
| shuttle-hog1-response | DOI:10.64898/2025.12.28.696518; Table S5 Diff Gene Expression, YBR132C, S288C NaCl, rows 56817, 44226 and 55138, logFC and FDR. | supports | The 45-minute log2 estimates are +1.313 for wild type and +1.436 for the deletion, each with FDR below 0.0001. Their contrast is +0.123 with FDR 0.912. Both strains show induction. This comparison does not establish equivalence. |
| shuttle-hog1-control | DOI:10.64898/2025.12.28.696518; Table S5, YGL077C, S288C NaCl, rows 61590, 49028 and 54158. | context_only | The HNM1 log2 estimates are +0.141 for wild type and −0.157 for the deletion. Neither meets the study threshold. The contrast has FDR 0.808. These RNA measurements do not test uptake. |
| shuttle-cit2-cit2 | UniProtKB:P08679; #/organism/taxonId, #/genes/0, #/proteinDescription/recommendedName and #/uniProtKBCrossReferences/28. | supports | The reviewed yeast entry maps CIT2 at YCR005C to SGD S000000598 in S288C (taxon 559292). Its recommended protein name is Citrate synthase, peroxisomal. |
| shuttle-cit2-crd1 | UniProtKB:Q07560; #/organism/taxonId, #/genes/0, #/proteinDescription/recommendedName and #/uniProtKBCrossReferences/19. | supports | The reviewed yeast entry maps CRD1 at YDL142C to SGD S000002301 in S288C (taxon 559292). Its recommended protein name is Cardiolipin synthase (CMP-forming). |
| shuttle-cit2-ycat | UniProtKB:P32796; #/genes/0, geneName, synonyms and orderedLocusNames. | supports | The S288C record identifies CAT and YCAT as synonyms of CAT2 at YML042W. A disruption reported as ycat can affect more than one form of the same gene product. |
| shuttle-cit2-growth | PMID:7628449; Chapter 2, p. 32, Figure 3A and B and legend. | supports | On oleate the cit2 and ycat single mutants retained growth. The double mutant showed little growth compared with either single. The low liquid trace does not establish an absolute zero. |
| shuttle-cit2-background | PMID:7628449; Chapter 2, p. 35, yeast strains and cloning procedures. | context_only | The general strain description names BJ1991. The YCAT disruption paragraph names wild type BJ1991 and a cit2 recipient marked PSY142. The reported comparisons do not justify assuming that all four strains are isogenic. |
| shuttle-cit2-intact | PMID:7628449; Chapter 2, pp. 33–34, Results and Figure 6A, lanes 1–4. | supports | Intact oleate-induced cells retained substantial labeled octanoate oxidation after either single disruption. The signal approached baseline after combined loss of CIT2 and YCAT. The plotted total includes carbon dioxide and water-soluble products. |
| shuttle-cit2-lysed | PMID:7628449; Chapter 2, p. 34, Figure 6A and B, lanes 1, 3 and 4 and the two axis units. | context_only | In lysates the double mutant approached the ycat single mutant. Both bars were below wild type. The intact and lysate panels use different rate units. This comparison cannot quantify passage of any individual metabolite. |
| shuttle-cit2-parallel | PMID:7628449; Chapter 2, p. 34, Figure 7, alternative uses of peroxisomal acetyl-CoA. | context_only | The model places citrate synthase and carnitine acetyltransferase on separate branches that consume peroxisomal acetyl-CoA and release CoA. The octanoate assay does not follow either product across a membrane. |
| shuttle-cit2-pair | PMID:30731133; Results on the glyoxylate cycle and carnitine shuttle, Figure 4C and D. | supports | At 37 °C the authors report loss of growth when crd1 was combined separately with cit2 or crc1. The two growth interactions do not demonstrate direct protein contacts or inhibition of transport by cardiolipin deficiency. |
| shuttle-cit2-marker | PMID:30731133; Table 1, crd1 single and double mutant rows, and Methods on synthetic interactions. | context_only | The authors describe crosses using a URA3-marked crd1 parent. The double mutant rows list KanMX4 at CRD1. Retain the gene combinations reported in Figure 4 without inferring the exact marker arrangement. |
| shuttle-cit2-transcript | PMID:30731133; Table 1, Figure 3 and Results on glyoxylate cycle transcripts. | context_only | The ACT1-normalized CIT2 RNA signal increased in the cardiolipin-deficient strain in the FGY3 series. The BY4741 comparison did not show the same increase. These data measure neither protein abundance nor reaction rate. |
| shuttle-cit2-rescue | PMID:30731133; Figure 6A and Results on growth at elevated temperature. | context_only | Adding carnitine or acetylcarnitine improved growth of crd1 cells at 39 °C. The panel compares wild type and crd1. It does not test whether Crc1 mediates this rescue. |
| shuttle-cit2-assay | PMID:30731133; Methods for carnitine acetyltransferase and Figure 6B. | supports | The assay used homogenates of oleate-grown cells, carnitine and labeled acetyl-CoA. Separation of acetylcarnitine from the donor allowed label in the ester to be measured. The assay does not distinguish organelles. |
| shuttle-cit2-cat | PMID:30731133; Figure 6B, wild type, crd1 and cat2 bars, and Table 1. | supports | The transferase readout was similar in wild type and crd1 and near baseline in the cat2 control. Table 1 does not give a separate genotype for that control. This assay cannot assign the small remaining signal to either Yat protein. |
| shuttle-cit2-oxidation | PMID:30731133; Methods for carnitine acetylcarnitine translocase and Figure 6C. | supports | The authors supplied labeled acetylcarnitine to permeabilized spheroplasts from oleate-grown cells and trapped labeled carbon dioxide. The assay integrates entry and subsequent metabolism. It does not directly measure carrier exchange. |
| shuttle-cit2-crc | PMID:30731133; Figure 6C, wild type, crd1 and crc1 bars. | supports | The crc1 mutant retained only a small fraction of the wild-type oxidation signal from supplied acetylcarnitine. The crd1 signal remained close to wild type despite the growth interaction between the two mutations. |
| shuttle-cit2-supply | PMID:30731133; Figure 6D and Results on cellular carnitine. | context_only | The authors report a small decrease in free carnitine in the crd1 comparison that did not reach significance. The measurement does not separate uptake, intracellular distribution and use. |
| shuttle-cit2-oleate | PMID:30731133; Figure 7A–C and Results on fatty acid oxidation. | supports | The crd1 mutant retained fatty acid oxidation and grew better with added oleate. With oleate at 39 °C the authors report acetyl-CoA at about 74% of wild type. The separate glucose comparison cited here gives about 11% of wild type. |
| shuttle-cit2-glucose | PMID:27941023; Figure 3 and legend and Results on acetyl-CoA at elevated temperatures. | supports | HPLC-MS/MS of whole-cell extracts showed less acetyl-CoA in crd1 cells at elevated temperatures on glucose. At 39 °C the mutant bar is close to one tenth of wild type. The text reports an 80% decrease. The direction is clear despite the numerical difference. |
| shuttle-cit2-acetate | PMID:27941023; Figure 6A and B, acetate at 30 °C. | supports | On acetate, crd1 cells had less acetyl-CoA and lower acetyl-CoA synthetase activity than wild type. The measurements concern separate readouts and do not identify a mitochondrial pool. |
| shuttle-cit2-pdh | PMID:27941023; Figure 7C and D, pyruvate dehydrogenase activity. | context_only | The comparison of mitochondrial pyruvate dehydrogenase activity did not show a corresponding deficit in crd1. Cardiolipin addition in a separate assay does not resolve the source of the acetyl-CoA used in vivo. |
| shuttle-cit2-plate | PMID:22876324; Strain table and Results on CIT2 disruption, Figure 1. | context_only | SCIYC06, a cit2 derivative of CEN.PK113-5D, grew on plates with glycerol, ethanol or acetate without added carnitine. The authors report a small growth reduction. This experiment did not test a YAT deletion. |
| shuttle-cit2-liquid | PMID:22876324; Figure 2A and C and Results on glucose depletion. | context_only | In liquid culture SCIYC06 showed little further biomass increase after glucose depletion despite ethanol consumption and acetate accumulation. The plate and batch observations cannot identify the route used on plates. |
| shuttle-cit2-genetic | PMID:3023912; Abstract, identification of CIT2 and comparison of gene disruptions. | supports | The investigators isolated a second yeast citrate synthase gene. Loss of both CIT1 and CIT2 was required for glutamate dependence and poor growth on rich lactate medium in that study. |
| shuttle-cit2-peak | PMID:2181273; Abstract, wild-type density gradient and CIT1 disruption. | supports | Oleate-grown wild type had a major mitochondrial citrate synthase peak and a smaller peroxisomal peak. The latter was sensitive to alkaline incubation. With CIT1 disrupted the major peak tracked peroxisomes and the activity was alkali sensitive. |
| shuttle-cit2-pleiotropy | PMID:2181273; Abstract, CIT2 disruption in oleate. | context_only | The authors also report impaired lipid mobilization and unstable peroxisomes in their cit2 strain. A defect on oleate need not reflect only the removal of a reaction. |
| shuttle-cit2-locations | UniProtKB:P08679; #/comments/5/subcellularLocations/0 and /1. | supports | The reviewed Cit2 entry lists cytoplasm and peroxisome. The peroxisomal assignment cites the fractionation study. It does not establish an exclusive location. |
| shuttle-cit2-synthase | UniProtKB:P08679; #/comments/1/reaction, name, ecNumber, reactionCrossReferences and evidences. | supports | The reviewed Cit2 entry assigns EC 2.3.3.16 and RHEA:16845 with six ChEBI participants. It cites PMID 3023912 and a sequence rule. The reaction annotation is separate from evidence for a particular cellular route. |
| shuttle-cit2-crdmem | UniProtKB:Q07560; #/comments/0/texts and #/comments/5/subcellularLocations/0. | supports | The reviewed entry assigns cardiolipin synthesis to Crd1 and places it at the mitochondrial inner membrane. The location annotation cites PMID 9442089. Shared location does not demonstrate interaction with Crc1. |
| shuttle-cit2-direction | RHEA:16845; RDF resources 16845 and 16846, equation, substrates, products and isTransport. | supports | The forward reaction 16846 uses oxaloacetate, acetyl-CoA and water to form citrate, CoA and a hydron. Rhea classifies it as balanced and not a transport reaction. |
| shuttle-cit2-chem16452 | RHEA:16845; RDF 16846 substrates, 16845_L contains1, Participant_16845_compound_5219 and Compound_5219. | supports | Rhea places oxaloacetate (CHEBI:16452) with coefficient one on the substrate side of citrate formation. The formal ionization state is part of the balanced equation. |
| shuttle-cit2-chem57288 | RHEA:16845; RDF 16846 substrates, 16845_L contains1, Participant_16845_compound_4271 and Compound_4271. | supports | Rhea places acetyl-CoA (CHEBI:57288) with coefficient one on the substrate side of citrate formation. The formal ionization state is part of the balanced equation. |
| shuttle-cit2-chem15377 | RHEA:16845; RDF 16846 substrates, 16845_L contains1, Participant_16845_compound_1283 and Compound_1283. | supports | Rhea places H2O (CHEBI:15377) with coefficient one on the substrate side of citrate formation. The formal ionization state is part of the balanced equation. |
| shuttle-cit2-chem16947 | RHEA:16845; RDF 16846 products, 16845_R contains1, Participant_16845_compound_5244 and Compound_5244. | supports | Rhea places citrate (CHEBI:16947) with coefficient one on the product side of citrate formation. The formal ionization state is part of the balanced equation. |
| shuttle-cit2-chem57287 | RHEA:16845; RDF 16846 products, 16845_R contains1, Participant_16845_compound_1264 and Compound_1264. | supports | Rhea places CoA (CHEBI:57287) with coefficient one on the product side of citrate formation. The formal ionization state is part of the balanced equation. |
| shuttle-cit2-chem15378 | RHEA:16845; RDF 16846 products, 16845_R contains1, Participant_16845_compound_3249 and Compound_3249. | supports | Rhea places H(+) (CHEBI:15378) with coefficient one on the product side of citrate formation. The formal ionization state is part of the balanced equation. |
| shuttle-contact-pex | UniProtKB:P25584; P25584, genes, SGD cross-reference and sequence | supports | The reviewed S288C entry identifies PEX34 as YCL056C, SGD S000000561. Its 144 residues match the sequence printed in Figure 1E of the localization study. |
| shuttle-contact-fzo | UniProtKB:P38297; P38297, genes, SGD cross-reference and residue 201 | supports | The S288C FZO1 reference maps YBR179C to SGD S000000383 and has serine at position 201. The reference sequence identifies the substitution site without establishing the complete sequence of each tagged protein. |
| shuttle-contact-tag | PMID:21441307; Results, Pex34p localization and Figure 1A–C | supports | The authors identify YCL056C as PEX34. The N-terminal GFP fusion overlapped the Pot1 marker in puncta. In the gradient, GFP-Pex34 tracked Pot1 through both peaks. The strongest Sdh2 signal was in later fractions. |
| shuttle-contact-pellet | PMID:21441307; Figure 1D–E and Results, organelle extraction | supports | After lysis, GFP-Pex34 remained in the membrane fraction while Pot1 entered the supernatant. After carbonate extraction, GFP-Pex34 and Pex3 remained in the pellet and Pex27 was released. The three proposed membrane spans are predictions. |
| shuttle-contact-number | PMID:21441307; Results on peroxisome abundance and Figure 2A–B | context_only | Cells lacking PEX34 had fewer Pot1-GFP puncta per cell than wild type over the oleate time course. The count measures peroxisome abundance and cannot establish the fraction adjacent to mitochondria. |
| shuttle-contact-screen | PMID:29720625; Figure 3a–b and Results, microscopy screen | context_only | The screen used N-terminal mCherry fusions under the TEF2 promoter. Overexpressing either Pex34 or Fzo1 expanded the split reporter signal. The authors found no clear loss of that signal on deletion of PEX34 alone. |
| shuttle-contact-apposition | PMID:29720625; Figure 3c and Results on Pex34 localization | supports | Without the split reporter, the fraction of Pex3-GFP puncta overlapping the mitochondrial marker rose from 46% in control cells to 68% with mCherry-Pex34 overexpression. The authors also observed more peroxisomes. |
| shuttle-contact-speed | PMID:29720625; Figure 3d–e, organelle markers and median speed labels | supports | Peroxisomes clustered near mitochondria with Fzo1 overexpression. The median speeds in µm/s were 0.359 for control, 0.210 for the split reporter, 0.205 for Fzo1 overexpression and 0.256 for Pex34 overexpression. The overexpression comparisons used cells without the split reporter. |
| shuttle-contact-trunc | PMID:29720625; Figure 4a–b, control, full-length and Δ547 comparisons | supports | Full-length mCherry-Fzo1 concentrated in patches on mitochondria. A truncation lacking the N-terminal GTPase region also increased organelle overlap on overexpression. The authors report altered mitochondrial shape with full-length overexpression but no such change for the truncation. |
| shuttle-contact-pool | PMID:29720625; Figure 4c–e and Results, Fzo1 distribution | context_only | The Fzo1-13Myc pellet contained porin. The extra-mitochondrial Fzo1 signal was clearer in cells lacking Mdm30. The investigators could not establish peroxisomal Fzo1 at endogenous levels in this study. |
| shuttle-contact-reporter | PMID:29720625; Figure 5a–b and Results comparing oleate and ethanol | context_only | Oleate-grown cells showed more contact reporter puncta per cell than ethanol-grown cells despite similar peroxisome counts. The authors compared Pex11-mCherry and split reporter puncta across four experiments. |
| shuttle-contact-axis | PMID:29720625; Figure 5c–d, horizontal axes and Methods, β-oxidation assays | supports | The panels plot the distribution of label between carbon dioxide and acid-soluble products after supplying labeled octanoate. Each stacked bar totals 100%. The methods give five experiments for panel c and three for panel d. The plots do not give absolute rates of acetylcarnitine transfer. |
| shuttle-contact-control | PMID:29720625; Figure 5c, control and split reporter with or without Fzo1 overexpression | supports | The carbon dioxide share is close to 27% in all three bars. The reporter and overexpression of Fzo1 increased proximity in imaging assays without increasing this share in the oxidation experiment. |
| shuttle-contact-deletions | PMID:29720625; Figure 5d–e and Results, comparison of the two export routes | supports | With Pex34 overexpression the carbon dioxide share reached about 54%. Loss of CIT2 brought it near the reporter control. Loss of CAT2 reduced it to about 36%. The authors favor a contribution from citrate. The mitochondrial partner of Pex34 remains unspecified in the model. |
| shuttle-contact-wt | DOI:10.1371/journal.pbio.3002602.s007; S1 Table, MCY1675 and MCY1677, Figure 1 | context_only | The W303 derivatives carry FZO1-EGFP, PEX3-mCherry and mitochondrial BFP. MCY1675 is the control. The MCY1677 entry lists a disrupted MDM30 locus and a covering plasmid. The article distinguishes the deletion condition from the control. |
| shuttle-contact-native | PMID:38669296; Results and Figure 1C–D, organelle capture from supernatant | supports | Pex3-6HA and Fzo1-13Myc were detectable in supernatant lacking detectable porin. The authors report a specific Myc signal after Pex3 capture from cells lacking Mdm30. A separate fluorescence experiment tested the wild-type background. Isolation of an organelle does not prove a direct interaction between its proteins. |
| shuttle-contact-fluorescent | PMID:38669296; Figure 1A and E–H and Results on the independent capture assay | supports | Mitochondrial fluorescence overlapped a pool of Fzo1-GFP in cells. Capturing Pex3-mCherry from the supernatant recovered Fzo1-GFP without the mitochondrial BFP signal. Detergent removed the specific GFP signal. The authors detected this peroxisome-associated pool even in the control. |
| shuttle-contact-alleles | DOI:10.1371/journal.pbio.3002602.s007; S1 Table, Figure 2C rows MCY1771, MCY1772 and MCY2112 | context_only | The strains are W303 derivatives lacking chromosomal FZO1. They express plasmid GFP-Fzo1 or GFP-Fzo1 S201N with Pex3-mCherry and mitochondrial BFP. The mgm1 deletion control carries the wild-type fusion. The table and panel indicate GFP-Fzo1 despite reversed tag order in the legend. |
| shuttle-contact-cell | PMID:38669296; Figure 2A–C and Results, GTPase substitution | supports | The S201N preparation gave stronger peroxisome-associated GFP signal but a lower fraction of attached peroxisomes in cells. Removing Mgm1 did not produce a comparable decrease. More peroxisome-associated Fzo1 alone did not predict greater attachment. |
| shuttle-contact-counts | DOI:10.1371/journal.pbio.3002602.s009; S1 Data, sheet 2C, rows 4, 9 and 14, columns B–D, F–H and J–L | supports | Averaging the three attached fractions gives 47.40% for wild type, 35.31% for S201N and 49.49% for the mgm1 deletion control. The S201N comparison is a decrease of 12.09 percentage points. These denominators count peroxisomes scored in whole cells. |
| shuttle-contact-mixgen | DOI:10.1371/journal.pbio.3002602.s007; S1 Table, MCY1842, MCY1847, MCY1843 and MCY1978 | context_only | The capture controls differ in Pex3-mCherry labeling. MCY1843 and its pex34 derivative MCY1978 carry mitochondrial GFP. In the mixing comparison the PEX34 deletion applies to the source of the mitochondrial fraction. |
| shuttle-contact-mix | PMID:38669296; Figure 2D–E and Results, organelle mixing | supports | Peroxisomes from the mdm30 background were captured separately before addition of mitochondrial fractions. With S201N on the mitochondrial side the specific signal fell to background. A residual signal remained with fractions from cells also lacking PEX34. |
| shuttle-contact-denominator | DOI:10.1371/journal.pbio.3002602.s009; S1 Data, sheet 2E, rows 4–5 and 23–24, columns A–M and Q | supports | For wild type the attachment counts sum to 18 of 470 beads with the Pex3 tag and 12 of 451 without it. The corresponding frequencies are 3.83% and 2.66%. Dividing their difference by their sum and multiplying by 100 gives 18.01, the normalized contrast in Q23. |
| shuttle-contact-scores | DOI:10.1371/journal.pbio.3002602.s009; S1 Data, sheet 2E, rows 8–17 and 27–36, especially Q27, Q31 and Q35 | supports | The normalized difference for S201N is −0.58. With the pex34 mitochondrial preparation the values are 42.61 for wild type and 25.76 for S201N. A negative difference reflects the control subtraction. These values cannot be read as percentages of peroxisomes attached in cells. |
| shuttle-contact-dose | DOI:10.1371/journal.pbio.3002602.s009; S1 Data, sheets 3E and 3F, rows 2–7, attached and total columns | supports | In the CYC, native and TEF promoter conditions for OLE1, the mean attached fractions were 39.04%, 48.61% and 58.59% in sheet 3E and 37.94%, 45.51% and 55.62% with PEX34 deleted in sheet 3F. Each mean uses three replicates. |
| shuttle-contact-markers | DOI:10.1371/journal.pbio.3002602.s007; S1 Table, MCY1861, MCY1863, MCY1865 and MCY2101 | context_only | The Figure 3E entries list mitochondrial GFP and Pex3-mCherry. The Figure 3F entry for MCY2101 lists Om45-GFP and RFP-SKL. The Figure 3 legend describes plasmid exchange in MCY2101. The table and the mCherry description for panel E cannot establish an identical peroxisome label across panels. |
| shuttle-contact-series | PMID:38669296; Figure 3D–F and Results on fatty acid desaturation | context_only | The response to changing OLE1 expression persisted without Pex34. The mitochondrial markers differ between panels E and F. Within-series changes support a role for factors besides Pex34, while the small differences between panels cannot isolate a Pex34 effect. |
| shuttle-contact-model | PMID:38669296; Discussion and Figure 8A–B, interpretation of citrate transfer | context_only | The proposed explanation for altered mitochondrial fusion includes changes in citrate transfer and competition from succinate. The authors present this as a model. The attachment measurements do not identify the metabolite crossing either membrane. |
| reporter-alpha | PMID:37296670 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/PMC10252432.1.xml; Results 2.1, first paragraph and Figure 1C–D. | supports | The authors fused the alpha fragment of beta-galactosidase to protein C termini at the native loci. A blue colony on X-gal indicated complementation with the omega fragment targeted to the mitochondrial matrix. |
| reporter-mating | PMID:37296670 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/PMC10252432.1.xml; Methods 4.5, C-SWAT Library. | supports | The donor strain yMS2085 carried the pMS859 alpha cassette. The authors mated the resulting tagged collection with BY4742 carrying the mitochondrial omega plasmid. They scored the colonies after 72 hours. |
| reporter-yat2-blue | DOI:10.3390/cells12111550 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/cells-12-01550-s001.zip; Table S8. S. cerevisiae Data, B3193:G3193. Legend D and key for B, W and LB. | supports | The row for YER024W (YAT2) records B in the mitochondrial omega column of the C-SWAT screen. The key defines B as a blue colony. The dual classification in column E comes from earlier annotations. |
| reporter-yat2-validation | DOI:10.3390/cells12111550 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/cells-12-01550-s001.zip; Table S8, G3193:J3193 and N3193:Q3193. Supplementary PDF, Table S2, pp. 7 and 12, YER024W. | supports | YAT2 appears in Table S2. Its two overexpression validation cells are blank in both tables. The targeting sequence and full-length follow-up columns in Table S8 are also blank. The original screen is the only positive result for this strain in these tables. |
| reporter-validation | PMID:37296670 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/PMC10252432.1.xml; Results 2.1, paragraph starting with the selection of genes for verification, and Figure S1. | context_only | The authors tested a subset of the genomic screen by overexpressing tagged proteins with separate cytosolic and mitochondrial reporters. These tests did not establish the distribution or abundance of endogenous Yat2. |
| reporter-gfp | PMID:41400464 https://pmc-oa-opendata.s3.amazonaws.com/PMC12707816.1/PMC12707816.1.xml; Figure 1 and Results on the haploid and diploid BiG Mito-Split collections. | supports | The nuclear genes carried a C-terminal triple GFP11 tag under the native promoter. Mitochondrial DNA encoded GFP1–10. Fluorescence reports access of the tagged end to the mitochondrial matrix. |
| reporter-diploid | PMID:41400464 https://pmc-oa-opendata.s3.amazonaws.com/PMC12707816.1/PMC12707816.1.xml; Materials and methods, construction of RKY250 and of the diploid BiG Mito-Split library. | supports | The authors mated the mitochondrial DNA-depleted tagged collection with RKY250. The negative controls carried the mitochondrial GFP fragment without the GFP11 tag. |
| reporter-score | PMID:41400464 https://pmc-oa-opendata.s3.amazonaws.com/PMC12707816.1/PMC12707816.1.xml; Materials and methods, secondary screen of 543 selected strains, 123 controls and additional strains. Figure 2, figure supplement 1. | supports | The authors used the red mitochondrial marker to segment the images. They expressed median mitochondrial GFP intensity relative to the control mean and standard deviation. Scores above five standard deviations counted as confident signals. |
| reporter-cat2-split | DOI:10.7554/eLife.98889 https://cdn.elifesciences.org/articles/98889/elife-98889-supp1-v1.xlsx; Data, A282:R282 (YML042W, plate 2, O19). Compare Newly_visualized, row 24 and Legend, rows 9–19. | supports | Cat2 scored 15.35 in glucose log phase, 37.03 in stationary phase, 7.23 under phosphate depletion and 14.72 with DTT. Four conditions exceeded the confidence threshold. The authors classified Cat2 as observed. |
| reporter-oleate | DOI:10.7554/eLife.98889 https://cdn.elifesciences.org/articles/98889/elife-98889-supp1-v1.xlsx; Data, L282:M282. Compare columns C, E and M across rows 2–769, restricting the count to plate 2. | supports | The nitrogen starvation score for Cat2 was 2.64. Its oleate value of about −29.84 has the same underlying value in 99 plate 2 wells, including 17 controls and both wells marked empty. It cannot establish a decrease in import on oleate. |
| reporter-sensitivity | PMID:41400464 https://pmc-oa-opendata.s3.amazonaws.com/PMC12707816.1/PMC12707816.1.xml; Discussion, paragraphs on assay sensitivity and inner membrane proteins. | context_only | Incomplete tagging, tag effects and failure of the fragments to interact can limit detection. The authors also consider transient matrix exposure during import. The assay alone does not establish steady-state membrane attachment. |
| reporter-crc1 | DOI:10.7554/eLife.98889 https://cdn.elifesciences.org/articles/98889/elife-98889-supp1-v1.xlsx; Data, A620:R620 (YOR100C, plate 2, I13), and Legend, rows 4 and 9–19. | supports | Crc1 entered the quantitative panel from the initial visual screen. None of its six scores exceeded three standard deviations. The final classification was not observed. This result leaves the native orientation of Crc1 unresolved. |
| reporter-counts | DOI:10.3390/cells12111550 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/cells-12-01550-s001.zip; Table S8, G5:G5168 and I5:J5168. Compare the supplementary PDF, Tables S1 and S2, pp. 6–15. | context_only | The 386 blue and ten white entries in the mitochondrial screen account for the 396 distinct ORFs listed in Table S2. Inclusion in Table S2 alone does not establish a positive result. The Yat2 assignment uses the explicit score in Table S8. |
| reporter-controls | DOI:10.3390/cells12111550 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/cells-12-01550-s001.zip; Table S8, G98:J98 and the nonblank pairs in I5:J5168. Compare Figure S1 and Results 2.1. | context_only | The workbook has 20 blue pairs, seven blue and white pairs, three white pairs and one white and blue pair. That last row and Figure S1 identify Kgd2. The Results name Kgd1 and describe 20 positives and 11 negatives. The discrepancy does not change the blank Yat2 follow-up cells. |
| reporter-blank | DOI:10.3390/cells12111550 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/cells-12-01550-s001.zip; Table S8, rows 2292, 3193, 4674 and 4706. Columns B–J and legend A–F. | context_only | The mitochondrial C-SWAT cells for CAT2, CRC1 and YAT1 are blank. They differ from a recorded white colony. The GFP intensity in column H comes from another collection. It does not report complementation. |
| reporter-panel | DOI:10.7554/eLife.98889 https://cdn.elifesciences.org/articles/98889/elife-98889-supp1-v1.xlsx; Data, columns A–C and Q–R, rows 2–769. Compare Legend and the Results on strain selection. | context_only | The 768 rows include 543 primary selections, 123 controls, 100 additional strains and two empty wells. Neither YAT1 nor YAT2 has a quantitative row under its gene name or systematic identifier. The two omissions supply no negative test of localization. |
| reporter-calls | DOI:10.7554/eLife.98889 https://cdn.elifesciences.org/articles/98889/elife-98889-supp1-v1.xlsx; Legend, rows 15–19. Data, N2:R769. | context_only | Of 395 observed entries, 15 do not meet both numerical criteria in the displayed scores. Three of these 15 have the additional imaging flag. Cat2 and Crc1 agree with the thresholds and lack this flag. Their results can be interpreted without reconstructing the other calls. |
| reporter-bias | PMID:41400464 https://pmc-oa-opendata.s3.amazonaws.com/PMC12707816.1/PMC12707816.1.xml; Results on the six growth conditions and Discussion of false negatives. | context_only | The authors explain that low signal can limit recovery under individual conditions. They recommend verification of each tagged strain before interpreting a negative result. In particular a weak signal cannot establish that a protein faces the intermembrane space. |
| reporter-preimport | PMID:41400464 https://pmc-oa-opendata.s3.amazonaws.com/PMC12707816.1/PMC12707816.1.xml; Bykov et al., Introduction, final paragraph on the difference between nuclear and mitochondrial expression of the reporters. | context_only | With two nuclear constructs the fragments can meet in the cytosol before import. The BiG Mito-Split design restricts synthesis of GFP1–10 to mitochondria. This distinction limits what the earlier Yat2 complementation signal can establish. |
| mito-profile-summary | PMID:28658629 https://doi.org/10.1016/j.celrep.2017.06.014; Table S1, Results, rows 224, 1918, 4825 and 6015, columns A–B, F, H, M, AT–AX and BE–BJ. | supports | The sequences match Yat1, Yat2, Cat2 and Crc1 in S288C. The high-confidence list includes Yat1, Cat2 and Crc1. Only Crc1 has an experimental compartment call among these rows, shared between the intermembrane space and inner membrane. |
| mito-profile-yat1 | DOI:10.1016/j.celrep.2017.06.014 https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/mmc3.xlsx; Table S2A row 64, B–D, J–U and BF–BQ. S2B row 2450 and S2C row 78, H–K. | supports | Yat1 was quantified in all four crude fractions and none of the four gradient-purified fractions in S2A. In the separate purification comparison the four log₂ ratios ranged from −1.98 to −1.72. The mean was −1.842, placing Yat1 in class 3. |
| mito-profile-yat2 | DOI:10.1016/j.celrep.2017.06.014 https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/mmc3.xlsx; Table S2A row 955, B–D, J–U and BF–BQ. S2B row 2670 and S2C row 955, H–K. | supports | The post-mitochondrial supernatant contained a Yat2 signal in all four replicates. The purified fraction yielded one value in four and no mean. The separate purified to crude comparison put Yat2 in class 3 with mean log₂ ratio −2.034 over four replicates. |
| mito-profile-ycopy | DOI:10.1016/j.celrep.2017.06.014 https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/mmc3.xlsx; Table S2D rows 71 and 1070, K–N and Z–AX, groups 145 and 1151. | supports | Whole-cell estimates for growth on glucose, galactose and glycerol were 1,174, 1,369 and 8,293 copies per cell for Yat1 and 1,402, 1,826 and 7,857 for Yat2. The summaries match geometric means of three estimates per condition. These values do not measure enzyme activity. |
| mito-profile-cat-pure | DOI:10.1016/j.celrep.2017.06.014 https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/mmc3.xlsx; Table S2A row 2569, J–U. S2B row 535, G–Q, and S2C row 2470, H–K. | supports | All four gradient-purified fractions yielded a Cat2 signal. In the separate comparison, 199 unique peptides supported group 2682. Its four log₂ ratios of purified to crude mitochondria ranged from 0.257 to 0.332 with mean 0.291, in class 1. |
| mito-profile-crc-pure | DOI:10.1016/j.celrep.2017.06.014 https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/mmc3.xlsx; Table S2A row 3235, J–U. S2B row 391, G–Q, and S2C row 3106, H–K. | supports | Crc1 was quantified in each of the four purified fractions. The independent purification comparison reported 67 unique peptides for group 3324. The log₂ ratio of purified to crude mitochondria averaged 0.315 across four replicates, in class 1. |
| mito-profile-copy | DOI:10.1016/j.celrep.2017.06.014 https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/mmc3.xlsx; Table S2D rows 2813 and 3546, K–N and Z–AX. See S2E for the three label assignments. | supports | For glucose, galactose and glycerol, the three-replicate geometric means were approximately 2,669, 4,095 and 22,420 copies of Cat2 per cell and 3,203, 2,914 and 9,393 of Crc1. These estimates cover whole cells. The Cat2 estimates combine the organelle pools. |
| mito-profile-access | DOI:10.1016/j.celrep.2017.06.014 https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/mmc3.xlsx; Table S2G, columns N–W and Z–AQ, and S2H, P, D and T series. Compare Figure 5A–C of the article. | supports | The study compared protease treatment of intact mitochondria, mitochondria with the outer membrane opened and lysed mitochondria. S1/M, S2/M and S3/M express recovery relative to untreated mitochondria in that order. The order of isotope labels reverses in replicate 2. |
| mito-profile-cat-access | DOI:10.1016/j.celrep.2017.06.014 https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/mmc3.xlsx; Table S2G row 912, N–W and Z–AQ. S2H row 915, group 1029. | supports | Cat2 gave mean ratios of 0.752, 0.792 and 1.061 in the three protease conditions. Its signal persisted even after lysis and the cluster field is blank. This series cannot establish matrix protection or membrane attachment. |
| mito-profile-crc-access | DOI:10.1016/j.celrep.2017.06.014 https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/mmc3.xlsx; Table S2G row 1147, N–W and Z–AQ. S2H row 1150, group 1269. | supports | The Crc1 protein ratios averaged 0.747, 0.093 and 0.017 across three replicates. The largest decrease followed opening of the outer membrane. The study assigned cluster 2. The protein ratios use selected gel slices and differ from the individual peptide measurements. |
| mito-profile-nterm | DOI:10.1016/j.celrep.2017.06.014 https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/mmc3.xlsx; Table S2I row 3655, A–U, peptide 21629, group 1269. PXD007618, combined/txt/peptides.txt, ID 21629. | supports | For Crc1 residues 2–22 the mean ratios were 0.793, 0.029 and 0.015. The three S2/M ratios calculated from deposited intensities were 0.024, 0.016 and 0.047. All six corresponding treated and control intensities were positive. The pattern supports exposure of this region to the intermembrane space. |
| mito-profile-loop | DOI:10.1016/j.celrep.2017.06.014 https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/mmc3.xlsx; Table S2I rows 4231 and 1325, peptide IDs 24831 and 7962. PXD007618, combined/txt/peptides.txt, corresponding IDs. | supports | Residues 165–174 and 175–182 gave mean S2/M ratios of 0.565 and 0.641. After lysis the corresponding means were 0.030 and 0.025. Both peptides retained more signal than residues 2–22 in each S2 replicate. This contrast does not prove the orientation of the entire loop. |
| mito-profile-cterm | DOI:10.1016/j.celrep.2017.06.014 https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/mmc3.xlsx; Table S2I rows 3407–3409, F–G and P–U. PXD007618 peptide IDs 20272–20274. | supports | The 304–327 peptide has no reported mean ratio. For 304–323, S2/M was about 1.007 with a reported error of 0.462. For 304–324 the table gives the upper plotting value of 1.3. These overlapping peptides do not locate the C terminus. |
| mito-profile-helices | UniProtKB:Q12289 https://rest.uniprot.org/uniprotkb/Q12289.json; #/features, six Transmembrane entries, locations and ECO:0000255. #/sequence/value. | supports | The reference sequence of Crc1 has 327 residues. The first predicted helix starts at 33. The third ends at 162 and the fourth starts at 196. Lys174 and Lys186 both lie in this intervening segment. These boundaries are sequence predictions. |
| mito-profile-study | PMID:32332106 https://pmc-oa-opendata.s3.amazonaws.com/PMC7338081.1/PMC7338081.1.xml; Experimental Procedures, yeast strains and data analysis. Results on carbon sources and Discussion of coverage. | supports | The authors studied isolated mitochondria from YPH499 derivatives. They searched replicate-specific sets of 400 abundant proteins. The 1% false discovery rate applies at spectrum level. More than one spectrum can describe the same residue pair. |
| mito-profile-search | DOI:10.1074/mcp.RA120.002028 https://pmc-oa-opendata.s3.amazonaws.com/PMC7338081.1/159397_1_supp_517733_q93g1m.zip; Table S2, sheets A–D, Entry and Gene names. YML042W rows 143, 169, 380 and 376. YOR100C rows 175 and 319 in A and B. | context_only | Both glycerol search lists contain Cat2 and Crc1. Both glucose lists contain Cat2 and omit Crc1. The qualitative comparison therefore cannot test for loss of the Crc1 cross-link on glucose. |
| mito-profile-limits | DOI:10.1074/mcp.RA120.002028 https://pmc-oa-opendata.s3.amazonaws.com/PMC7338081.1/159397_1_supp_517733_q93g1m.zip; Table S2, sheets A–O, accession, protein name and locus columns. | context_only | The 15 protein lists omit P80235 and P40017 as well as their YAR035W and YER024W loci. This experiment cannot place Yat1 or Yat2 from a failure to report cross-links. |
| mito-profile-crc-pair | DOI:10.1074/mcp.RA120.002028 https://pmc-oa-opendata.s3.amazonaws.com/PMC7338081.1/159397_1_supp_517733_q93g1m.zip; Table S3, glycerol sheet B and pivot B2 row 571. Positions 174 and 186 on Q12289. | supports | The filtered glycerol data assign 16 spectra to a Crc1 Lys174–Lys186 pair. The two peptides span positions 167–182 and 183–195. The workbook classifies the link as internal to Crc1. This measurement alone cannot distinguish the two sides of the inner membrane. |
| mito-profile-cat-pair | DOI:10.1074/mcp.RA120.002028 https://pmc-oa-opendata.s3.amazonaws.com/PMC7338081.1/159397_1_supp_517733_q93g1m.zip; Table S3, sheets B and D, filtered spectra. B2 row 465 and D2 row 272. | supports | Nine glycerol spectra and three glucose spectra support the same Cat2 Lys288–Lys433 pair. The workbook classifies this as an intraprotein link. The counts describe spectra and do not give a ratio of protein concentrations. |
| mito-profile-cat-quant | DOI:10.1074/mcp.RA120.002028 https://pmc-oa-opendata.s3.amazonaws.com/PMC7338081.1/159397_1_supp_517733_q93g1m.zip; Table S1, F_Analysis_quant, rows 345–347, columns A–S. | supports | The four normalized log₂ glucose to glycerol ratios for the Cat2 Lys288–Lys433 pair averaged −2.297. Only this pair among the three Cat2 rows met both thresholds. A two-sided one-sample test gives nominal P = 0.0080. The signal was higher on glycerol. |
| mito-profile-carbon | PMID:32332106 https://pmc-oa-opendata.s3.amazonaws.com/PMC7338081.1/PMC7338081.1.xml; Results, quantitative comparison. Discussion of glucose repression and intraprotein links. | context_only | The study reversed the isotope labels between preparations. A change in the amount of a protein can change recovery of its internal cross-links. This comparison cannot isolate a change in conformation from a change in abundance. |
| mito-profile-sdh-pair | DOI:10.1074/mcp.RA120.002028 https://pmc-oa-opendata.s3.amazonaws.com/PMC7338081.1/159397_1_supp_517733_q93g1m.zip; Table S3, filtered glycerol sheet B rows 14427 and 14451 and B2 row 464. | supports | Two spectra from the same file pair Cat2 Lys70 with Sdh2 position 17. Both use the same peptide pair. The localization labels M and IM are annotations. The two spectra provide no independent replication of stable membrane attachment. |
| mito-profile-sdh-site | UniProtKB:P21801 https://rest.uniprot.org/uniprotkb/P21801.json; #/sequence/value, #/genes/0 and #/features, Transit peptide and Chain. | supports | Residues 17–32 of S288C Sdh2 match the reported partner peptide. Lys17 precedes the tentative start of the mature chain at 21. The entry marks the processing boundary as uncertain. The match does not establish the maturation state of the protein. |
| mito-profile-cat-id | UniProtKB:P32796 https://rest.uniprot.org/uniprotkb/P32796.json; #/sequence/value and #/genes/0, YML042W. | supports | Cat2 residues 61–83 match the peptide assigned to Lys70. The peptides carrying Lys288 and Lys433 also match the 670-residue reference. These shared regions do not distinguish targeting to mitochondria from targeting to peroxisomes. |
| mito-profile-article | PMID:28658629 https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/PMC5494306.1.xml; Results, submitochondrial profiling, Figure 5A–F and Data and Software Availability. | context_only | The authors compared protease recovery for individual peptides to assess membrane topology. Their examples concern other proteins. The text lists PXD006128 for both subcellular and submitochondrial profiles. |
| mito-profile-methods | PMID:28658629 https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/mmc1.pdf; Supplemental Experimental Procedures, PDF pp. 21, 25–26 and 33–36. | context_only | YPH499 Δarg4 supplied the carbon source comparison. Copy numbers use the proteomic ruler. Protein recovery uses selected gel slices. Peptide recovery sums intensities across all slices and requires at least two replicates. The authors describe setting a missing treated signal to a ratio of 0.01 and limiting plotted values to 1.3. |
| mito-profile-high | PMID:28658629 https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/mmc4.xlsx; Table S3, High-confidence mito. proteome, rows 31, 627 and 785. | context_only | The list covers Yat1, Cat2 and Crc1. The text for Yat1 calls it an outer mitochondrial enzyme, but the experimental location column is blank. The Crc1 entry reads IMS/IM. These rows summarize the same study as Tables S1 and S2. |
| mito-profile-project | PRIDE:PXD006128 https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD006128; Project title and sample processing protocol. | context_only | This accession identifies subcellular profiling. The protocol distinguishes lysate, post-mitochondrial supernatant and mitochondrial fractions. |
| mito-profile-submito | PRIDE:PXD007618 https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD007618; Project title, citation and sample processing protocol. | context_only | The project cites PMID 28658629 and describes the three protease conditions. The treated sample carried heavy label in replicates 1 and 3 and light label in replicate 2. |
| mito-profile-runs | PRIDE:PXD007618 https://ftp.pride.ebi.ac.uk/pride/data/archive/2017/12/PXD007618/combined.zip; combined/txt/summary.txt, Raw file and Experiment. | context_only | The 216 raw file names match 24 fractions for each of three treatments and three replicates. They match the public files listed for PXD007618. |
| mito-profile-peptides | PRIDE:PXD007618 https://ftp.pride.ebi.ac.uk/pride/data/archive/2017/12/PXD007618/combined.zip; combined/txt/peptides.txt, YOR100C, protein group 1269. Compare S2I rows 3655, 4231, 1325, 1373 and 3407–3409. | context_only | All 32 peptides match the reference sequence. Of 96 cells, 34 lack a mean, 49 reproduce directly and 12 reproduce at the plotting ceiling. At row 1373 the reported S3/M of 0.01175 matches a zero for the second treated signal. The stated 0.01 substitution yields 0.01508. Neither convention affects residues 2–22, 165–174 or 175–182. |
| mito-profile-other | PMID:32051233 https://pmc-oa-opendata.s3.amazonaws.com/PMC7124466.1/156666_1_supp_459898_q48453.xlsx; Makepeace et al., Supplemental Material 3, Sheet1, all 304 data rows. | context_only | The two protein columns contain 205 distinct accessions. The workbook gives no matching row for the four yeast shuttle proteins. Its scope is narrower than the counts in the article. |
| mito-profile-other-paper | PMID:32051233 https://pmc-oa-opendata.s3.amazonaws.com/PMC7124466.1/PMC7124466.1.xml; Results, analysis of purified yeast mitochondria. | context_only | The authors report 338 distinct interactions involving 264 mitochondrial proteins. A negative search of the 304 workbook pairs cannot exclude additional interactions. |
| crn-transfer-out | BiGG:ACRNtp https://bigg.ucsd.edu/api/v2/universal/reactions/ACRNtp; ACRNtp, bigg_id, reaction_string, metabolites and models_containing_reaction. | supports | BiGG lists iND750 and iMM904 for yeast S288C. The reversible equation reads from acrn_x to acrn_c with unit coefficients. The universal entry leaves the net direction open. |
| crn-transfer-outnd | BiGG:iND750 https://bigg.ucsd.edu/static/models/iND750.json; iND750 JSON, reactions[97] (ACRNtp), metabolites, bounds and gene_reaction_rule, compartments.x and c. | supports | ACRNtp moves acrn_x to acrn_c. The bounds are 0 to 999999. The gene rule is empty. Compartment x denotes peroxisome or glyoxysome and c denotes cytosol. |
| crn-transfer-outmm | BiGG:iMM904 https://bigg.ucsd.edu/static/models/iMM904.json; iMM904 JSON, reactions[101] (ACRNtp), metabolites, bounds and gene_reaction_rule, compartments.x and c. | supports | ACRNtp moves acrn_x to acrn_c. The bounds are 0 to 999999. The gene rule is empty. Compartment x denotes peroxisome or glyoxysome and c denotes cytosol. |
| crn-transfer-outy | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; Yeast 9.0.2, r_1638, species references, flux bounds, notes and BiGG annotation ACRNtp. | supports | The yeast model connects s_1237 in p to s_1235 in c with unit coefficients. Flux bounds are 0 to 1000. The entry has confidence level 0 and no gene association. |
| crn-transfer-in | BiGG:CRNtp https://bigg.ucsd.edu/api/v2/universal/reactions/CRNtp; CRNtp, bigg_id, reaction_string, metabolites and models_containing_reaction. | supports | BiGG lists iND750 and iMM904 for yeast S288C. The reversible equation reads from crn_c to crn_x with unit coefficients. The universal entry leaves the net direction open. |
| crn-transfer-innd | BiGG:iND750 https://bigg.ucsd.edu/static/models/iND750.json; iND750 JSON, reactions[585] (CRNtp), metabolites, bounds and gene_reaction_rule, compartments.x and c. | supports | CRNtp moves crn_c to crn_x. The bounds are 0 to 999999. The gene rule is empty. Compartment x denotes peroxisome or glyoxysome and c denotes cytosol. |
| crn-transfer-inmm | BiGG:iMM904 https://bigg.ucsd.edu/static/models/iMM904.json; iMM904 JSON, reactions[325] (CRNtp), metabolites, bounds and gene_reaction_rule, compartments.x and c. | supports | CRNtp moves crn_c to crn_x. The bounds are 0 to 999999. The gene rule is empty. Compartment x denotes peroxisome or glyoxysome and c denotes cytosol. |
| crn-transfer-iny | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; Yeast 9.0.2, r_1673, species references, flux bounds, notes and BiGG annotation CRNtp. | supports | The yeast model connects s_0021 in c to s_0024 in p with unit coefficients. Flux bounds are 0 to 1000. The entry has confidence level 0 and no gene association. |
| crn-transfer-both | BiGG:CRNCARtp https://bigg.ucsd.edu/api/v2/universal/reactions/CRNCARtp; CRNCARtp, bigg_id, reaction_string, metabolites and models_containing_reaction. | supports | BiGG lists iND750 and iMM904 for yeast S288C. The reversible equation reads from acrn_x and crn_c to acrn_c and crn_x with unit coefficients. The universal entry leaves the net direction open. |
| crn-transfer-bothnd | BiGG:iND750 https://bigg.ucsd.edu/static/models/iND750.json; iND750 JSON, reactions[582] (CRNCARtp), metabolites, bounds and gene_reaction_rule, compartments.x and c. | supports | CRNCARtp moves acrn_x and crn_c to acrn_c and crn_x. The bounds are 0 to 999999. The gene rule is empty. Compartment x denotes peroxisome or glyoxysome and c denotes cytosol. |
| crn-transfer-bothmm | BiGG:iMM904 https://bigg.ucsd.edu/static/models/iMM904.json; iMM904 JSON, reactions[318] (CRNCARtp), metabolites, bounds and gene_reaction_rule, compartments.x and c. | supports | CRNCARtp moves acrn_x and crn_c to acrn_c and crn_x. The bounds are 0 to 999999. The gene rule is empty. Compartment x denotes peroxisome or glyoxysome and c denotes cytosol. |
| crn-transfer-bothy | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; Yeast 9.0.2, r_1674, species references, flux bounds, notes and BiGG annotation CRNCARtp. | supports | The yeast model connects s_1237 in p and s_0021 in c to s_1235 in c and s_0024 in p with unit coefficients. Flux bounds are 0 to 1000. The entry has confidence level 0 and no gene association. |
| crn-transfer-identity | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; Yeast 9.0.2, species s_0021 to s_0024 and s_1235 to s_1237, compartment, chemicalFormula, charge and ChEBI annotation. | supports | The four free carnitine pools map to CHEBI:16347 with formula C7H15NO3. The three acetylcarnitine pools map to CHEBI:57589 with formula C9H17NO4. Each has net charge zero. Suffixes 0024 and 1237 designate the peroxisomal pools. |
| crn-transfer-source | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; Yeast 9.0.2, r_0253 and r_0254, species, compartment and gene associations. | supports | In r_0253, peroxisomal carnitine and acetyl-CoA yield acetylcarnitine and CoA. In r_0254 the mitochondrial ester and CoA yield carnitine and acetyl-CoA. Both reactions list YML042W (CAT2). |
| crn-transfer-equiv | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; Yeast 9.0.2, signed species references of r_1638, r_1673 and r_1674. | supports | One unit each of r_1638 and r_1673 gives exactly the signed species counts of one unit of r_1674. The sum accounts for both solutes without requiring them to cross together. |
| crn-transfer-balance | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; Yeast 9.0.2, sum of r_0253, r_1674, r_1120 and r_0254 at unit coefficients. | supports | All carnitine and acetylcarnitine terms cancel. The net equation consumes peroxisomal acetyl-CoA and mitochondrial CoA and produces peroxisomal CoA and mitochondrial acetyl-CoA. This local sum does not establish cellular flux. |
| crn-transfer-modes | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; Yeast 9.0.2, r_1120, r_1882 and r_1976, notes, geneProductAssociation, reactants and products. | supports | The model links YOR100C to exchange, free carnitine exit and ester entry. All three have confidence level 2. The latter two together equal the exchange. The model uses a single mitochondrial compartment and cannot resolve the outer membrane step. |
| crn-transfer-mitond | BiGG:iND750 https://bigg.ucsd.edu/static/models/iND750.json; iND750 JSON, reactions[96] ACRNtm, [584] CRNtim and [581] CRNCARtm, metabolites, bounds and gene rules. | supports | Only the exchange carries YOR100C. Separate acetylcarnitine entry and carnitine exit have empty gene rules. Together their equations reproduce the exchange between cytosol and mitochondria. |
| crn-transfer-poolsnd | BiGG:iND750 https://bigg.ucsd.edu/static/models/iND750.json; iND750 JSON, reactions[583] CRNt and [589] CSNATp, gene rules, bounds and metabolite signs. | supports | CRNt links YBR132C to reversible transfer of carnitine between medium and cytosol. In the forward direction, CSNATp uses carnitine in x to produce acetylcarnitine in x and lists YML042W. The two carnitine pools are distinct. |
| crn-transfer-mitomm | BiGG:iMM904 https://bigg.ucsd.edu/static/models/iMM904.json; iMM904 JSON, reactions[100] ACRNtm, [323] CRNtim and [317] CRNCARtm, metabolites, bounds and gene rules. | supports | Only the exchange carries YOR100C. Separate acetylcarnitine entry and carnitine exit have empty gene rules. Together their equations reproduce the exchange between cytosol and mitochondria. |
| crn-transfer-poolsmm | BiGG:iMM904 https://bigg.ucsd.edu/static/models/iMM904.json; iMM904 JSON, reactions[321] CRNt and [333] CSNATp, gene rules, bounds and metabolite signs. | supports | CRNt links YBR132C to reversible transfer of carnitine between medium and cytosol. In the forward direction, CSNATp uses carnitine in x to produce acetylcarnitine in x and lists YML042W. The two carnitine pools are distinct. |
| crn-transfer-uptake | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; Yeast 9.0.2, r_1191 and r_1545, species s_0021 and s_0022, bounds and gene associations. | supports | The reversible exchange between medium and cytoplasm lists YBR132C (AGP2). The extracellular boundary reaction allows secretion only with the archived bounds. Net uptake from an external supply requires a change in medium constraints. |
| crn-transfer-yat | BiGG:iMM904 https://bigg.ucsd.edu/static/models/iMM904.json; iMM904 JSON, reactions[334] CSNATr and [327] CSNATm, gene_reaction_rule and metabolites. | context_only | The cytosolic acetyltransferase rule lists YAR035W or YER024W. The mitochondrial reaction instead lists YML042W. A disjunction cannot establish that each gene product catalyzes the reaction. |
| crn-transfer-older | BiGG:iND750 https://bigg.ucsd.edu/static/models/iND750.json; iND750 JSON, reactions[586] CSNATr, [587] CSNATm and [588] CSNATirm. | context_only | The cytosolic reaction lacks a gene rule. The mitochondrial acetyl-CoA forming reaction lists YAR035W and the separate ester forming reaction lists YML042W. These are gene assignments in a reconstruction. |
| crn-transfer-policy | PMID:39134886 https://pmc.ncbi.nlm.nih.gov/articles/PMC11450192/; Zhang et al., Curation of transporter annotations and Discussion, paragraph beginning From a mathematical perspective. | context_only | The authors drew transporter annotations from databases including TCDB, SGD, UniProt and KEGG. They explain that many flux distributions are mathematically possible and some do not reflect physiology. |
| crn-transfer-route | PMID:43182557 https://pubmed.ncbi.nlm.nih.gov/43182557/; Figure 1C and p. 7, opening of the Results subsection on the glyoxylate cycle, before Figure 6. | supports | The authors propose that Cat2 forms acetylcarnitine in peroxisomes. The ester reaches the cytosol before Crc1 mediates mitochondrial uptake. The diagram also shows a competing route through citrate. |
| crn-transfer-pore | PMID:26597702 https://pubmed.ncbi.nlm.nih.gov/26597702/; Europe PMC MED 26597702, resultList.result[0].abstractText, channel properties. | context_only | The study reports 4.1 nS in 1 M KCl, a potassium to chloride permeability ratio of 1.85 and an estimated pore radius of about 0.6 nm for yeast Pex11. These values do not identify a carnitine substrate. |
| crn-transfer-pex11 | UniProtKB:Q12462 https://www.uniprot.org/uniprotkb/Q12462/entry; Reviewed Q12462, genes[0], organism, sequence and uniProtKBCrossReferences[24]. | supports | The 236-residue S288C protein PMP27 is encoded by PEX11 (YOL147C). The entry also lists PMP24 and maps the protein to SGD S000005507. |
| crn-transfer-pex25 | UniProtKB:Q02969 https://www.uniprot.org/uniprotkb/Q02969/entry; Reviewed Q02969, genes[0], organism, sequence and uniProtKBCrossReferences[20]. | supports | The reviewed S288C entry assigns the 394-residue Pex25 protein to YPL112C and SGD S000006033. This distinguishes Pex25 from the related Pex27. |
| crn-transfer-membrane | PMID:14517338 https://pubmed.ncbi.nlm.nih.gov/14517338/; Europe PMC MED 14517338, resultList.result[0].abstractText, opening localization and deletion comparisons. | supports | The authors localized Pex11, Pex25 and Pex27 to the peroxisomal membrane. Loss of any one enlarged peroxisomes. An effect on organelle structure could contribute to a metabolic phenotype. |
| crn-transfer-reporter | PMID:12135984 https://pubmed.ncbi.nlm.nih.gov/12135984/; Smith et al., p. 265, Figure 5B, Pex11-pA and Pex25-pA rows and legend. | supports | In oleate-induced haploid yeast, the punctate patterns of the Pex11 and Pex25 protein A fusions overlapped the peroxisomal marker DsRed-PTS1. The authors detected the protein A tags by immunofluorescence. |
| crn-transfer-carbonate | PMID:12135984 https://pubmed.ncbi.nlm.nih.gov/12135984/; Smith et al., p. 265, Figure 6A, lanes 20kgP, Ti8S, Ti8P, CO₃S and CO₃P. | supports | Both Pex11-pA and Pex25-pA sedimented with membranes after lysis and were released by carbonate. The integral membrane control Pex13-pA remained in the pellet. The extraction supports peripheral association under these conditions. |
| crn-transfer-gradient | PMID:12135984 https://pubmed.ncbi.nlm.nih.gov/12135984/; Smith et al., p. 265, Figure 6B, fractions 1–11, Fox2p and Sdh2 controls. | supports | Pex25-pA peaked in fraction 3 with the peroxisomal marker Fox2p. The mitochondrial marker Sdh2 peaked later in the gradient. Only Pex25 of the two candidate transport proteins was shown in this panel. |
| crn-transfer-mito-ester | BiGG:ACRNtm https://bigg.ucsd.edu/api/v2/universal/reactions/ACRNtm; BiGG universal reaction ACRNtm, reaction_string, metabolites and models_containing_reaction. | context_only | The universal equation pairs acetylcarnitine in c with the same ester in m. No free carnitine occurs in this row. |
| crn-transfer-mito-free | BiGG:CRNtim https://bigg.ucsd.edu/api/v2/universal/reactions/CRNtim; BiGG universal reaction CRNtim, reaction_string, metabolites and models_containing_reaction. | context_only | The universal equation pairs free carnitine in m with the same molecule in c. It does not specify a coupling substrate. |
| crn-transfer-mito-pair | BiGG:CRNCARtm https://bigg.ucsd.edu/api/v2/universal/reactions/CRNCARtm; BiGG universal reaction CRNCARtm, reaction_string, metabolites and models_containing_reaction. | context_only | The universal equation couples acetylcarnitine in c and free carnitine in m to the reverse compartment pair. These two compartments omit the intermembrane space. |
| crn-transfer-release | Yeast-GEM v9.1.2 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.1.2/model/yeast-GEM.xml; SBML R_r_1638, R_r_1673, R_r_1674, R_r_0252 and R_r_1120, R_r_1882, R_r_1976, bounds, notes and gene associations. | context_only | The three peroxisomal transport rows still have confidence zero and no gene. All three mitochondrial rows list YOR100C. The cytoplasmic YAR035W or YER024W reaction has both bounds set to zero, with a note conditioning activity on carnitine in the medium. |
| crn-direction-pda | UniProtKB:P16387 https://rest.uniprot.org/uniprotkb/P16387.json; #/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/23 and #/comments/4 | supports | S288C PDA1 (YER178W, SGD S000000980) encodes the mitochondrial E1 alpha subunit. E1 contains two alpha and two beta subunits within a larger pyruvate dehydrogenase complex. |
| crn-direction-mct | UniProtKB:Q12283 https://rest.uniprot.org/uniprotkb/Q12283.json; #/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/19 and #/sequence/value, residues 98 and 214 | supports | S288C MCT1 (YOR221C, SGD S000005747) encodes the mitochondrial transacylase. Its reference sequence has Gln98 and Leu214. |
| crn-direction-rtg | UniProtKB:P32608 https://rest.uniprot.org/uniprotkb/P32608.json; #/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/22 and #/sequence/value, residue 168 | supports | S288C RTG2 (YGL252C, SGD S000003221) encodes retrograde regulation protein 2. Its reference sequence has Trp168. |
| crn-direction-aerobic | GO:0009060 https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0009060; #/results/0/id and #/results/0/definition/text | supports | Aerobic respiration uses oxygen as the terminal electron acceptor in energy release. |
| crn-direction-population | GO:0008283 https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0008283; #/results/0/id and #/results/0/definition/text | supports | The term denotes an increase in the population through cell multiplication. |
| crn-direction-inward | PMID:26895788 https://pmc.ncbi.nlm.nih.gov/articles/PMC5815053/; FEMS Yeast Research fow017, Figure 1 legend and Results on constitutive shuttle expression | context_only | The authors propose that the shuttle delivers cytosolic acetyl groups to mitochondria when carnitine is available. The model distinguishes this route from pyruvate oxidation and acetate activation in the mitochondrion. |
| crn-direction-respiration | PMID:26895788 https://pmc.ncbi.nlm.nih.gov/articles/PMC5815053/; Table 4, IMK640 with and without L-carnitine, respiratory quotient, oxygen, ethanol and biomass yield rows | supports | In aerobic glucose-limited IMK640 lacking PDA1 and ACH1, carnitine shifted the respiratory quotient from 1.64 to 0.97 and ethanol production from 1.26 to 0.03 mmol per gram per hour. Oxygen uptake persisted. Biomass yield rose from 0.15 to 0.37 g/g versus 0.49 in the reference without carnitine. |
| crn-direction-cassette | PMID:26895788 https://pmc.ncbi.nlm.nih.gov/articles/PMC5815053/; Table 1, IMX710, IMX744 and footnote a, and Results on constitutive shuttle expression | supports | IMX744 derives from the pda1Δ ach1Δ strain IMX710 and carries six constitutive expression cassettes at SGA1 for AGP2, HNM1, YAT2, YAT1, CRC1 and CAT2. Extract transferase activity was 3.56 units per mg in IMX744 and below 0.01 in IMX710. |
| crn-direction-batch | PMID:26895788 https://pmc.ncbi.nlm.nih.gov/articles/PMC5815053/; Table 5, urea and glutamate columns, and Methods on growth measurements | supports | Glucose batch cultures of IMX744 had optical density based growth rates of 0.08 and 0.09 per hour without carnitine and 0.27 and 0.25 with it. IMX710 rose from 0.10 to 0.13 on each nitrogen source. IMX585 remained between 0.34 and 0.37. |
| crn-direction-intact | PMID:26895788 https://pmc.ncbi.nlm.nih.gov/articles/PMC5815053/; Table 1, IMX868, and Results on respirofermentative metabolism with intact PDA1 and ACH1, paragraph accompanying Figure 2 | context_only | The authors report similar biomass and ethanol yields with and without carnitine in glucose batch cultures of IMX868, which carries the six cassettes and retains PDA1 and ACH1. |
| crn-direction-outward | PMID:27143389 https://doi.org/10.1128/mbio.00520-16; mBio e00520-16, Figure 1C legend and Results on mitochondrial PDH | context_only | The proposed route in IMS0482 and IMS0483 takes acetyl groups from mitochondrial pyruvate oxidation through acetylcarnitine to cytosolic CoA. The legend describes a model of acetyl-CoA regeneration in the cytosol. |
| crn-direction-lineage | PMID:27143389 https://doi.org/10.1128/mbio.00520-16; Table 1, IMX745, IMS0482 and IMS0483, and Figure 1B | supports | The two lines descend independently from IMX745, which lacks ACS1 and ACS2 and carries both the constitutive shuttle set and a bacterial cytosolic pyruvate dehydrogenase system that requires lipoate. |
| crn-direction-parent | PMID:27143389 https://doi.org/10.1128/mbio.00520-16; Figure 3, all four rows, and Table 2, IMX745, IMS0482 and IMS0483 and footnotes a–d | supports | Both evolved lines grew on carnitine without lipoate. Table 2 reports rates of 0.14 and 0.10 per hour, respectively. IMX745 grew with lipoate but failed the carnitine comparison. Neither evolved line showed comparable plate growth without either supplement. |
| crn-direction-remove | PMID:27143389 https://doi.org/10.1128/mbio.00520-16; Table 1, IMW074–IMW077, Figure 4 and accompanying Results | supports | Removing the constitutive shuttle cassettes left lipoate-supported growth in IMW074 and IMW076. Removing bacterial pyruvate dehydrogenase instead left carnitine-supported growth in IMW075 and IMW077. The pattern held in both lineages. |
| crn-direction-sources | PMID:27143389 https://doi.org/10.1128/mbio.00520-16; Table 1, IMW078, IMW079, IMW081 and IMW082, Figure 5 and accompanying Results | supports | Disrupting ACH1 retained carnitine-supported growth in IMW078 and IMW081. Removing PDA1 abolished it in IMW079 and IMW082. All four strains grew with lipoate. The authors assign the main acetyl supply in this comparison to mitochondrial pyruvate dehydrogenase. |
| crn-direction-alleles | PMID:27143389 https://doi.org/10.1128/mbio.00520-16; Table 3, IMS0482 and IMS0483, and Table 1, IMX909 and IMX913 | supports | IMS0482 carries Mct1 L214W, Rtg2 W168L and Yat2 P58R. The independent IMS0483 line carries an early MCT1 stop at Gln98 with other changes. The IMX909 and IMX913 reconstructions differ in RTG2. |
| crn-direction-mctpair | PMID:27143389 https://doi.org/10.1128/mbio.00520-16; Table 1 and Figure 6, IMX907, IMX909, IMX911, IMX913 and IMX934 | supports | With Yat2 P58R, IMX909 and IMX913 carrying Mct1 L214W grew on carnitine. IMX907 and IMX911 with native MCT1 and IMX934 with mct1Δ failed that comparison. All five grew with lipoate. |
| crn-direction-rtgpair | PMID:27143389 https://doi.org/10.1128/mbio.00520-16; Figure 6, IMX909, IMX913 and IMX933, Table 2, Figure 7A–B and Methods on growth studies | supports | The RTG2, W168L and deletion backgrounds all supported plate growth with Mct1 L214W and Yat2 P58R. With carnitine the optical density based growth rate of IMX909 fell from 0.10 to 0.06 per hour. IMX913 sustained 0.14 per hour. The curves without carnitine stayed near baseline. |
| crn-direction-yatpair | PMID:27143389 https://doi.org/10.1128/mbio.00520-16; Figure 6 and Table 4, IMX852, IMX913 and IMX932 | supports | With Mct1 L214W and Rtg2 W168L, only the Yat2 P58R comparison grew on carnitine. Total extract transferase activities for the parental Yat2 cassette, the variant and the cassette lacking YAT2 were 2.92, 3.11 and 2.82 micromoles per mg per minute, respectively. |
| crn-direction-figure3 | PMID:27143389 https://pmc-oa-opendata.s3.amazonaws.com/PMC4959659.1/mbo0021627990003.jpg; Figure 3, IMX585, IMX745, IMS0482 and IMS0483, three medium panels | supports | The evolved lines give clear spots with either supplement. The parental IMX745 row gives a series only with lipoate. The reference grows in all three panels. |
| crn-direction-figure4 | PMID:27143389 https://pmc-oa-opendata.s3.amazonaws.com/PMC4959659.1/mbo0021627990004.jpg; Figure 4, IMW074 through IMW077, reciprocal cassette removals | supports | The strong lipoate series alternate with the strong carnitine series across the four rows. A few isolated marks in other positions are insufficient to establish a comparable response. |
| crn-direction-figure5 | PMID:27143389 https://pmc-oa-opendata.s3.amazonaws.com/PMC4959659.1/mbo0021627990005.jpg; Figure 5, IMW078, IMW079, IMW081 and IMW082 | supports | All four lipoate rows show growth. Only the two ACH1 disruption rows show a dilution series on the carnitine side. |
| crn-direction-figure6 | PMID:27143389 https://pmc-oa-opendata.s3.amazonaws.com/PMC4959659.1/mbo0021627990006.jpg; Figure 6, IMX907 through IMX934, allele and deletion comparisons | supports | The carnitine panel distinguishes IMX909 and IMX913 from IMX907, IMX911, IMX932 and IMX934. IMX933 has a weaker signal. The panel alone cannot quantify the Rtg2 effect. |
| crn-direction-figure7 | PMID:27143389 https://pmc-oa-opendata.s3.amazonaws.com/PMC4959659.1/mbo0021627990007.jpg; Figure 7, Panels A and B, growth curves of IMX909 and IMX913 | supports | The red IMX913 curve overtakes the orange IMX909 curve in panel A. Without carnitine both remain close to the baseline in panel B. The plotted ordinate is optical density. |
| crn-direction-identity | PMID:27143389 https://pmc.ncbi.nlm.nih.gov/articles/PMC4959659/; Results heading on the three mutations, accompanying text, Tables 1 and 3, Figures 6 and 7, and strain background in Methods | context_only | A Results heading names RTG1. The allele call, genotype rows, figures and Results text identify RTG2. All strains in this study are in the CEN.PK background. The S288C identifiers provide reference positions. |
| crn-direction-acetate | PMID:25852051 https://pubmed.ncbi.nlm.nih.gov/25852051/; Europe PMC MED abstract, model in yeast lacking pyruvate decarboxylase | context_only | Chen and colleagues proposed transfer through acetate and cytosolic reactivation in a different strain. That abstract does not establish an Ach1 requirement in the evolved strains lacking both acetyl-CoA synthetases. |
| yat-pool-acs | UniProtKB:Q01574 https://rest.uniprot.org/uniprotkb/Q01574.json; Q01574, genes[0], organism, sequence and UniProtKB cross-references 6, 19 and 22, counting from zero. | supports | The reviewed S288C protein has 713 residues. ACS1 at YAL054C maps to SGD S000000050, GeneID 851245 and RefSeq NP_009347.1. |
| yat-pool-ligase | UniProtKB:Q01574 https://rest.uniprot.org/uniprotkb/Q01574.json; Q01574, catalytic activity for EC 6.2.1.1, reaction and physiologicalReactions. | supports | UniProt links Acs1 to RHEA:23176 and the acetyl-CoA forming direction RHEA:23177. The activity cites PMID 8910545. The physiological direction carries an inference code. |
| yat-pool-reaction | RHEA:23177 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea release 142, approved reaction 23177, sides 23176_L and 23176_R, contains1 and compound links. | supports | One acetate, one ATP and one CoA yield one acetyl-CoA, one AMP and one diphosphate. The mapped ChEBI species balance in atoms and charge without a separate proton. |
| yat-pool-extract | PMID:8910545 https://repository.tudelft.nl/file/File_dd981da6-b8e2-49d6-916e-ba32a2e7d19e; Page 28954, Enzyme Assays, and page 28955, Table I, strain and genotype columns. | supports | The authors supplied acetate, ATP and CoA to cell-free extracts. They followed NADH formation with citrate synthase and malate dehydrogenase. GG625 retained ACS1 with ACS2 inactivated. GG621 retained ACS2 with ACS1 inactivated. |
| yat-pool-rates | PMID:8910545 https://repository.tudelft.nl/file/File_dd981da6-b8e2-49d6-916e-ba32a2e7d19e; Table I, GG625 and GG621 rows, acetate and ATP kinetic constants. | supports | For aerobic ethanol-limited cultures, the apparent acetate Km was 0.32 mM in GG625 and 8.8 mM in GG621. The respective ATP values were 1.4 and 1.3 mM. These measurements used extracts of separate strains. |
| yat-pool-c2 | PMID:22876324 https://pmc-oa-opendata.s3.amazonaws.com/PMC3411639.1/PMC3411639.1.xml; PMC3411639.1, Figure 6A and caption, reference strain growing on two-carbon compounds. | supports | The authors propose that Acs1 occupies both cytosolic and peroxisomal pools during growth on two-carbon compounds. The diagram gives a compartment model inferred from physiological experiments. |
| yat-pool-act | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; Yeast-GEM 9.0.2, r_0112, species, compartment c and geneProductAssociation. | supports | The model allows YAL054C or YLR153C to use cytoplasmic acetate, ATP and CoA to form acetyl-CoA, AMP and diphosphate. The alternative gene rule leaves the relative contributions of Acs1 and Acs2 unspecified. |
| yat-pool-site | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; Yeast-GEM 9.0.2, r_0112 and r_0113, products s_0373 and s_0376 and compartment definitions. | context_only | The modeled cytoplasmic reaction produces s_0373. A distinct YAL054C reaction produces s_0376 in compartment m, the mitochondrion. The model does not settle where the protein resides. |
| yat-pool-shuttle | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; Yeast-GEM 9.0.2, r_0252, species s_0021, s_0373, s_0529 and s_1235 and geneProductAssociation. | supports | The model assigns the forward cytoplasmic transfer to YAR035W or YER024W. Carnitine and acetyl-CoA yield O-acetylcarnitine and CoA. The gene rule cannot distinguish the two proposed catalysts. |
| yat-pool-pool | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; Yeast-GEM 9.0.2, listOfReactions, reactant and product references to s_0373 and the s_0529 coefficients in r_0112 and r_0252. | supports | The model uses cytoplasmic acetyl-CoA in 28 reactions. Acetate activation produces one acetyl-CoA and consumes one CoA. Carnitine acetylation consumes one acetyl-CoA and releases one CoA. Many other reactions share this pool. |
| yat-pool-protein | NCBIProtein:AAU09675.1 https://www.ebi.ac.uk/ena/browser/api/embl/AY723758; AY723758.1, DE and CDS 1..2142, protein_id AAU09675.1, translation position 328. | context_only | The YAL054C clone FLH000546.01X encodes a 713-residue protein with glutamate at position 328. Translation of the deposited coding sequence matches AAU09675.1. |
| yat-pool-conflict | UniProtKB:Q01574 https://rest.uniprot.org/uniprotkb/Q01574.json; Q01574, sequence position 328, features[15] and uniProtKBCrossReferences[2]. | context_only | The S288C sequence has lysine at position 328. UniProt records a K to E conflict in AAU09675 and links this protein to AY723758. The two translations agree at the other 712 positions. |
| yat-pool-library | PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/PMC13230783.1.xml; PMC13230783.1, Supplementary Data 15, rows 18, 86 and 4541, FLEXGene and screening columns. Workbook SHA-256 785e05c53b1efb7f8912a103f5d6d58ab759fae8db14e933e2b28784cc0799e0 | context_only | The study lists AY723758 for YAL054C, DQ332122 for YAR035W and DQ332571 for YER024W. All three ORFs were screened as both activation-domain and DNA-binding-domain fusions. The list identifies the collection entries without sequencing every assay construct. |
| yat-pool-acs-pair | DOI:10.1038/s41467-026-70942-x https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/41467_2026_70942_MOESM11_ESM.xlsx; Supplementary Data 10, row 12129, AD and DB identifiers, source and result. | supports | Yat1 as activation-domain fusion 2584 and Acs1 as DNA-binding-domain fusion 2263 gave a positive pairwise two-hybrid result. The source set was YeRI. |
| yat-pool-acs-screen | PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/PMC13230783.1.xml; PMC13230783.1, Supplementary Data 16, row 1108, screen indicators and manual growth score. Workbook SHA-256 46d6c775c3203e5bf74c6f882438c3b976a5a1b5100ba60bcf7d43067a1e609c | supports | The YAR035W activation-domain and YAL054C DNA-binding-domain pair appeared in screen 2 alone. The manual growth score was 3. |
| yat-pool-threshold | PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/PMC13230783.1.xml; PMC13230783.1, Methods, paragraph beginning “In MAPPIT and GPCA assays”. | context_only | Each experiment used its highest scoring random reference pair to set the detection threshold. A score must be compared within its own assay and experiment. |
| yat-pool-other | PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/PMC13230783.1.xml; PMC13230783.1, Supplementary Data 11, rows 3841 and 5504 and numeric scRRS-v2 controls in Sv02 and Sv03. Workbook SHA-256 c844b5d22449f0033a8f0a5897373de6c2e4bb0fb1c3e7125bd6e0e5060cfd57 | supports | For Yat1 with Acs1, GPCA scored 14.708 against a maximum random control of 14.406 in Sv02. MAPPIT scored 2.138 against 3.573 in Sv03. Only GPCA passed. The two assays do not give a uniform result. |
| yat-pool-retest | DOI:10.1038/s41467-026-70942-x https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/41467_2026_70942_MOESM11_ESM.xlsx; Supplementary Data 10, row 10772, AD and DB identifiers, source and result. | supports | The Yat1 activation-domain fusion 2584 and Yat2 DNA-binding-domain fusion 2527 tested positive in the two-hybrid retest of a CCSB-YI1 pair. |
| yat-pool-union | PMID:18719252 https://pmc-oa-opendata.s3.amazonaws.com/PMC2746753.1/PMC2746753.1.xml; PMC2746753.1, Results, Y2H-union composition and Figure 2D. | context_only | The original union combined Uetz-screen, Ito-core and CCSB-YI1. Union membership alone does not identify a particular assay or establish replication. |
| yat-pool-origin | PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/PMC13230783.1.xml; PMC13230783.1, Supplementary Data 17, rows 57 and 108, four screen membership columns. Workbook SHA-256 60d5afd226dad2cc2bba49b9c508f04e7803b915266089a11c9dc8010402e689 | supports | The Yat1 and Yat2 pair appears in CCSB-YI1 alone. The Acs1 and Yat1 pair appears in YeRI alone. The later retest of Yat1 with Yat2 is distinct from recovery in the new systematic screen. |
| yat-pool-affinity | PMID:37968396 https://pmc-oa-opendata.s3.amazonaws.com/PMC10700138.1/PMC10700138.1.xml; PMC10700138.1, Methods, affinity enrichment and interaction scoring, and Supplementary Data 2 link. | supports | Affinity enrichment of GFP-tagged bait proteins and mass spectrometry identified associated proteins. Enrichment and profile correlation contribute to the score. Coisolation can include indirect associations. |
| yat-pool-pull | DOI:10.1038/s41586-023-06739-5 https://pmc-oa-opendata.s3.amazonaws.com/PMC10700138.1/41586_2023_6739_MOESM4_ESM.rar; Interactome_Data/The_Yeast_Interactome_Edges.csv, source YER024W and target YAR035W, forward FDR flags and correlation flags. | supports | Yat2 pulled down Yat1. The edge scored six points from four forward enrichment thresholds and two correlation thresholds. Its literature annotation cites the earlier two-hybrid study, PMID 18719252. |
| yat-pool-bait | DOI:10.1038/s41586-023-06739-5 https://pmc-oa-opendata.s3.amazonaws.com/PMC10700138.1/41586_2023_6739_MOESM4_ESM.rar; Interactome_Data/The_Yeast_Interactome_Nodes.csv, YER024W and YAR035W, inGFPlibrary, bait enrichment and cluster columns. | supports | Yat2 was present and enriched as bait. The GFP bait library lacked Yat1. Both proteins belong to cluster 475. The reverse flags cannot count as a failed reciprocal pull-down. |
| yat-pool-atlas-sd11 | PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/41467_2026_70942_MOESM12_ESM.xlsx; Supplementary Data 11, Sv02 and Sv03, rows 3841 and 5504 and all numeric scRRS-v2 scores. | context_only | I compared the Yat1 and Acs1 scores with 162 numeric random controls in Sv02 and 159 in Sv03. Only the first score exceeded the respective maximum. This sheet contains no Yat1 and Yat2 pair. |
| yat-pool-atlas-sd14 | PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/41467_2026_70942_MOESM15_ESM.xlsx; Supplementary Data 14, row 8757, YAR035W and YER024W. | context_only | The pair occurs in Y2H-union-08. The other two comparison columns are false. This historical overlap adds no new experiment. |
| yat-pool-atlas-sd15 | PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/41467_2026_70942_MOESM16_ESM.xlsx; Supplementary Data 15, rows 18, 86 and 4541. | context_only | The library links the three ORFs to FLEXGene accessions. These are collection records. They do not verify each expressed fusion. |
| yat-pool-atlas-sd16 | PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/41467_2026_70942_MOESM17_ESM.xlsx; Supplementary Data 16, row 1108. | context_only | The three screen indicators for Yat1 with Acs1 are 0, 1 and 0. The pair was recovered in one screen. |
| yat-pool-atlas-sd17 | PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/41467_2026_70942_MOESM18_ESM.xlsx; Supplementary Data 17, rows 57 and 108. | context_only | The Yat1 and Yat2 pair is attributed to CCSB-YI1. Only the Yat1 and Acs1 pair is attributed to YeRI among these two comparisons. |
| yat-pool-yat1-clone | DQ332122.1 https://www.ebi.ac.uk/ena/browser/api/embl/DQ332122; ENA synthetic clone sequence, coding strand through terminal TAG. | context_only | The deposited sequence translates to the 687 residues of P80235. This comparison does not substitute the DL-1 construct for the reference clone. |
| yat-pool-yat2-clone | DQ332571.1 https://www.ebi.ac.uk/ena/browser/api/embl/DQ332571; ENA synthetic clone sequence, coding strand through terminal TAG and codon 58. | context_only | The translation agrees with all 923 residues of P40017. Pro58 is present. The interaction screen cannot establish an effect of the P58R substitution. |
| yat-pool-yat-intact | UniProtKB:P80235 https://www.ebi.ac.uk/intact/ws/interaction/findInteractions/P80235?size=100; IntAct response page 1, EBI-54420403, EBI-2345298 and EBI-70882900. | context_only | The three Yat1 and Yat2 records map to the affinity study, the original two-hybrid study and the later retest. The response contained 20 of 26 records. I used the identifiers to cross-check these three assays only. |
| yat-pool-yat-outer | PMID:16407407 https://pmc.ncbi.nlm.nih.gov/articles/PMC1382330/; PMC1382330, Table 1, all 112 data rows. | context_only | I searched the table for YAT1, YAT2, YAR035W, YER024W, P80235 and P40017. None appeared. The table includes Fzo1 and Mdm10. Omission cannot exclude an outer membrane protein. |
| yat-pool-yat-ims-2 | PMID:22984289 https://pmc-oa-opendata.s3.amazonaws.com/PMC3518125.1/supp_M112.021105_mcp.M112.021105-2.xls; Supplementary workbook 2, REFERENCE sheet, all 32 rows. | context_only | The reference sheet contained none of the two gene names, two locus names or two accessions in the Yat search. This is a bounded screen. |
| yat-pool-yat-ims-3 | PMID:22984289 https://pmc-oa-opendata.s3.amazonaws.com/PMC3518125.1/supp_M112.021105_mcp.M112.021105-3.xls; Supplementary workbook 3, MATRIX sheet, all 62 rows. | context_only | The reference matrix sheet contained none of those six identifiers. Its coverage does not exclude access to the mitochondrial matrix. |
| yat-pool-yat-ims-4 | PMID:22984289 https://pmc-oa-opendata.s3.amazonaws.com/PMC3518125.1/supp_M112.021105_mcp.M112.021105-4.xls; Supplementary workbook 4, all four sheets including all replicates_in detail!, rows 174 and 252. | context_only | The six identifiers were absent. The detailed sheet includes Cat2 and Crc1. A row in the input matrix alone does not identify a released protein or establish orientation. |
| yat-pool-yat-ims-5 | PMID:22984289 https://pmc-oa-opendata.s3.amazonaws.com/PMC3518125.1/supp_M112.021105_mcp.M112.021105-5.xls; Supplementary workbook 5, IMS candidates, IMS reference and matrix, all cells. | context_only | The three sheets contained none of the six identifiers. This search does not distinguish inner from outer mitochondrial membrane attachment. |
| yat-pool-hypotheses | PMID:27143389 https://doi.org/10.1128/mbio.00520-16; PMC4959659, Results section s1.6, alternatives following the Yat2 activity assays. | context_only | The authors consider activity dependent on another transferase, regulation without intrinsic turnover and a loss of detectable activity through instability or assay conditions. Physical association with Yat1 is compatible with more than one of these explanations. |
| yat-surface-pool | PMID:14576278 https://pmc.ncbi.nlm.nih.gov/articles/PMC263752/; PMC263752, Results on Figure 1C and the combined list in Table 1. | context_only | The authors combined several separation methods, including analyses of material released with salt or trypsin. Their list of 750 proteins does not specify the contributing fractions for each identification. |
| yat-surface-sick1 | DOI:10.1073/pnas.2135385100 https://sgd-prod-upload.s3.amazonaws.com:443/S000251698/14576278.zip; Supporting Table 1, row 596 including the header, YAR035w, and the note below the table. | context_only | The survey reports 5.4% sequence coverage for Yat1. The protein description calls it an outer carnitine acetyltransferase. The note attributes protein descriptions to databases. The row has no column for membrane side. |
| yat-surface-reind | PMID:16823961 https://sgd-prod-upload.s3.amazonaws.com:443/S000253824/16823961.zip; Tables 2, 5 and 6, PDF pages 7, 44 and 51, YAR035w. | context_only | Reinders et al. identified YAR035w only in the one-dimensional gel analysis among the methods compared. The two transmembrane domains listed in the table are predictions. The experiment does not identify a membrane face. |
| yat-surface-cat | DOI:10.1073/pnas.2135385100 https://sgd-prod-upload.s3.amazonaws.com:443/S000251698/14576278.zip; Supporting Table 1, rows 69 and 112 including the header, YML042w and YOR100c. | context_only | Cat2 and the carnitine carrier Crc1 had 50.4% and 11.3% sequence coverage in the mitochondrial survey. Coverage does not quantify the proportion of either protein recovered from a compartment. |
| yat-surface-cross | PMID:16407407 https://sgd-prod-upload.s3.amazonaws.com:443/S000253292/16407407.zip; Supplemental Table 3, page 1, YAR035w and YAL010c. Compare the Sickmann and outer membrane columns. | context_only | The Yat1 row marks only the earlier mitochondrial survey. The Mdm10 row marks only the outer membrane survey. A blank cell indicates that the survey did not identify the protein. |
| yat-surface-mdm | PMID:16407407 https://sgd-prod-upload.s3.amazonaws.com:443/S000253292/16407407.zip; Supplemental Table 7, MDLC, page 1, YAL010c. Compare the four peptide sequences to P18409. | context_only | All four Mdm10 peptides match the reference protein at the listed intervals of 11–32, 39–50, 87–101 and 378–391. These matches confirm detection in the outer membrane preparation. |
| yat-surface-nomatch | PMID:16407407 https://sgd-prod-upload.s3.amazonaws.com:443/S000253292/16407407.zip; Supplemental Table 7, pages 1–33. Sequence columns for MDLC, 2D-BAC/SDS-PAGE and the mitochondrial surface fraction. | context_only | The three sections report 978, 550 and 263 peptide entries, respectively. None matches S288C Yat1 (P80235), DL-1 Yat1 (CAA52647.1) or S288C Yat2 (P40017), even treating leucine and isoleucine as equivalent. Coverage limits prevent exclusion from the surface. |
| yat-surface-matrix | PMID:31323700 https://doi.org/10.1111/febs.15007; Figures 2 and 3, pp. 329–331, and Table 2, p. 339, strains RJY5156–RJY5158. | context_only | The matrix experiment compared matrix-targeted APEX2 with a cytosolic reporter and a control without peroxide in semipermeabilized yeast. Heavy to light measures labeling above background. Heavy to medium compares matrix and cytosolic labeling. |
| yat-surface-missed | PMID:31323700 https://doi.org/10.1111/febs.15007; Results for Figure 3D, pp. 330–331. | context_only | The authors retained 78 proteins. Seven known matrix-exposed proteins missed the cutoffs, including Pdb1 and Mas2. Failure to pass does not rule out matrix access. |
| yat-surface-quant | DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip; Table S2, proteinGroups_R16_APEX_mito, columns D, H–J and AC. See rows 74, 76, 79, 85, 86, 88 and 96. | context_only | Of 1,444 protein groups, 813 have all three ratios. Among the 83 positive controls with complete ratios, 76 passed. Aat1, Pdb1, Ort1, Oac1, Mir1, Yhm2 and Mas2 failed. |
| yat-surface-r1 | DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip; Table S2, proteinGroups_R16_APEX_mito, row 210, columns A–F, L–M and AC. | context_only | The Yat1 group lists P80235 twice and has two peptides. Its normalized log₂ ratios were −0.195 for heavy to light and 0.034 for heavy to medium. It failed the matrix cutoff. |
| yat-surface-r2 | DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip; Table S2, proteinGroups_R16_APEX_mito, row 109, columns A–F, L–M and AC. | context_only | The Yat2 group lists P40017 and six peptides. Its normalized log₂ ratios were −0.164 for heavy to light and 0.971 for heavy to medium. It failed the matrix cutoff. |
| yat-surface-cyt | DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip; Table S1, proteins_R11R12R13R14, rows 1239 and 1797, columns A–I and L–O. | context_only | The R12 cytosolic sample yielded seven Yat1 and 16 Yat2 peptides. The R14 cytosolic sample yielded neither. The R13 matrix sample yielded one Yat2 peptide and none for Yat1. These counts cannot establish compartment proportions. |
| yat-surface-htb | PMID:31323700 https://doi.org/10.1111/febs.15007; Figure 4A–D, pp. 331–333. | context_only | The separate chromatin experiment used APEX2 fused to histone Htb1. Its filtered list contains 218 proteins. The experiment measures proximity to this reporter. |
| yat-surface-chr | DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip; Table S2, proteinGroups_R18_APEX_chrom, rows 13 and 107, columns A–D and Z. | context_only | Both Yat1 and Yat2 passed the chromatin filter. The spreadsheet classifies both as Others. Neither proximity measurement tests acetyl transfer or establishes stable association with chromatin. |
| yat-surface-integral | PMID:16689936 https://doi.org/10.1111/j.1742-4658.2006.05171.x; Table 1 and Figure 1C, detergent phase of outer membrane vesicles. | context_only | The authors selected eleven major integral proteins. Neither Yat protein is listed. This targeted comparison does not address all peripheral proteins or establish exclusion. |
| cit2-permeability-identity | CHEBI:18320 https://www.ebi.ac.uk/chebi/CHEBI:18320; ChEBI 255, CHEBI:18320, related synonyms, formula and charge. | supports | ChEBI lists DTT as a synonym of 1,4-dithiothreitol, a neutral compound with formula C4H10O2S2. It is the experimental reagent in the channel assay. |
| cit2-permeability-solute | CHEBI:18320 https://www.ebi.ac.uk/chebi/CHEBI:18320; ChEBI 255, CHEBI:16947, CHEBI:16347 and CHEBI:57589, charges and masses. | supports | The citrate node represents C6H5O7 with charge −3 and mass 189.099 Da. Free carnitine and its acetyl ester have net charge zero and masses of 161.201 and 203.238 Da. Their masses alone cannot establish passage through an anion-selective channel. |
| cit2-permeability-function | GO:0015137 https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0015137; QuickGO, GO:0015137, name, aspect and definition. | supports | This molecular function moves citrate across a membrane. The term specifies neither the direction relative to an organelle nor the transport protein, driving force or counter-substrate. |
| cit2-permeability-origin | PMID:19712748 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A19712748+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1; Abstract, reconstitution method and number of channel activities. | supports | Antonenkov and colleagues reconstituted material from S. cerevisiae peroxisomal preparations in lipid bilayers. They resolved at least two channel activities. The single-channel measurements concern one of them. |
| cit2-permeability-induction | PMID:19712748 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A19712748+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1; Abstract, dithiothreitol response and current increments. | supports | Dithiothreitol strongly induced one channel activity. In a 1 M potassium chloride bath this activity gave large current steps. The abstract does not identify a binding site for the reagent. |
| cit2-permeability-citrate | PMID:19712748 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A19712748+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1; Abstract, single-channel analysis of the inducible activity, permeability ratios. | supports | The authors report a citrate to potassium permeability ratio of 1.6 and a chloride to potassium ratio of 2.6 for the inducible channel. These ratios establish citrate permeation and anion preference in the bilayer assay. They give no net flux in intact cells. |
| cit2-permeability-range | PMID:19712748 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A19712748+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1; Abstract, final sentence on the size range of permeating solutes. | context_only | The authors report passage of solutes up to 400 Da through the inducible channel. The abstract gives no permeability ratio for free carnitine or acetylcarnitine and no measurement of their exchange. |
| cit2-permeability-polarity | PMID:26597702 https://pubmed.ncbi.nlm.nih.gov/26597702/; Abstract, Pex11 conductance and cation selectivity. | context_only | The separate yeast Pex11 study reports conductance of 4.1 nS in 1 M potassium chloride and a potassium to chloride permeability ratio of 1.85. Potassium was preferred to chloride. This result cannot identify the anion-preferring activity in the peroxisomal preparation. |
| cit2-permeability-supply | PMID:2181273 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A2181273+AND+SRC%3AMED&amp;format=json&amp;resultType=core&amp;pageSize=1; Abstract, sedimentation and response to alkaline incubation in wild type and the CIT1 disruption. | supports | In yeast grown on oleate, a citrate synthase activity sensitive to pH 8.1 sedimented with peroxisomes and persisted after disruption of CIT1. The authors assign this activity to Cit2. They did not trace citrate across a membrane in that fractionation experiment. |
| cit2-permeability-model | PMID:43182557 https://pubmed.ncbi.nlm.nih.gov/43182557/; Introduction, paragraph on the two routes of acetyl unit export, and Figure 1B. | context_only | The authors propose that peroxisomal Cit2 forms citrate from acetyl-CoA and oxaloacetate. Their scheme places the next steps in the cytosol after citrate export. The diagram leaves the protein responsible for passage across the peroxisomal membrane unidentified. |
| cit2-permeability-product | RHEA:16845 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 142, master 16845, directional reaction 16846, right side 16845_R and transport flag. | supports | One citrate is formed with CoA and a proton in the forward citrate synthase reaction. The reaction itself does not transfer the citrate across a membrane. |
| translation-fraction | PMID:18523582 https://pmc-oa-opendata.s3.amazonaws.com/PMC2387061.1/PMC2387061.1.xml; Methods, strains, RNA extraction and calculation of mitochondrial localization rates. Table S1 legend. | supports | The authors compared mitochondrial and total RNA in galactose-grown CW252 derivatives. They corrected the microarray ratios for mitochondrial recovery and contamination. Class II denotes transcripts classified as localized independently of Puf3. The assay measures fraction association. |
| translation-arrest | PMID:18523582 https://pmc-oa-opendata.s3.amazonaws.com/PMC2387061.1/PMC2387061.1.xml; Methods, RNA preparation and microarrays. Results on Figure 3. | context_only | Untreated cultures supplied three RNA preparations. Drug treatments supplied two each. Cycloheximide treatment lasted ten minutes. The puromycin condition also included 1 M KCl. These comparisons do not isolate an effect of puromycin alone. |
| translation-probe | PMID:25378625 https://pmc-oa-opendata.s3.amazonaws.com/PMC4263316.1/PMC4263316.1.xml; Figures 1A–D and 2A–B and Results, Om45 proximity profiling. | supports | The Om45 fusion labeled the large ribosomal subunit near mitochondria. The authors compared protected fragments recovered after a two-minute biotin pulse with input. Arrest with cycloheximide gave more time for nascent chains to engage mitochondria. The assay does not identify a mature protein surface. |
| translation-calls | DOI:10.1126/science.1257522 https://ftp.ncbi.nlm.nih.gov/geo/series/GSE61nnn/GSE61011/suppl/GSE61011_TableS1.txt.gz; GSE61011 Table S1, header and lines 30–6721, minus.chx.enriched and plus.chx.enriched versus the corresponding om45 total counts. | context_only | The two enrichment calls use ROC cutoffs. In each series every row with fewer than 100 input reads has an NA call and every other row has a yes or no call. The mito.compartment field comes from reference annotations. It does not report a membrane localization measured by the probe. |
| translation-record | PMID:32907940 https://pmc-oa-opendata.s3.amazonaws.com/PMC7519331.1/PMC7519331.1.xml; Figure 3A–D, mitochondrial recording and comparison with ribosome profiling. Supporting methods, RNA extraction and selection. | supports | In BY4742 derivatives grown in YPAD, the Om45-PUP fusion marked RNA near mitochondria by adding uridines. The comparator was untethered PUP. The authors used a twofold threshold and adjusted P below 0.05. Only 133 of the 598 enriched RNAs overlapped the ribosome profiling set. |
| translation-recordset | DOI:10.1073/pnas.1921408117 https://pmc-oa-opendata.s3.amazonaws.com/PMC7519331.1/pnas.1921408117.sd08.xlsx; pnas.1921408117.sd08.xlsx, Key, Dataset S08 and DeSeq2_Output, rows 1778, 3915, 4617 and 6404. | context_only | The numerator in the key is Mito-PUP. The enriched sheet has 598 entries. Only YER024W among the four shuttle loci appears there. Some tests for CAT2 and CRC1 lack adjusted P values. Omission from this set cannot establish that a message never approaches mitochondria. |
| translation-classification | PMID:36697829 https://pmc-oa-opendata.s3.amazonaws.com/PMC9892010.1/PMC9892010.1.xml; Methods, mitochondrial isolation, complexome profiling and protein annotation. Supplementary Tables 1 and 3. | context_only | The authors identified proteins by mass spectrometry after fractionating isolated mitochondria. The compartment assignments came from SGD Gene Ontology terms. Neither YAT1 nor YAT2 has an entry in the 906 mitochondrial, 49 single-peptide or 985 other protein rows. This does not exclude mitochondrial association. |
| translation-catms | DOI:10.1038/s41586-022-05641-w https://pmc-oa-opendata.s3.amazonaws.com/PMC9892010.1/41586_2022_5641_MOESM4_ESM.xlsx; Supplementary Table 1, MITCOM proteins, row 19, columns A–K. | supports | The CAT2 row pairs S000004506 and P32796 with 218 protein-specific peptides. The IM label is a separate annotation. |
| translation-crcms | DOI:10.1038/s41586-022-05641-w https://pmc-oa-opendata.s3.amazonaws.com/PMC9892010.1/41586_2022_5641_MOESM4_ESM.xlsx; Supplementary Table 1, MITCOM proteins, row 283, columns A–L. | supports | The CRC1 row pairs S000005626 and Q12289 with 31 protein-specific peptides. Neither peptide detection nor the tabulated helix count measures which side faces the matrix. |
| translation-yat2rec | DOI:10.1073/pnas.1921408117 https://pmc-oa-opendata.s3.amazonaws.com/PMC7519331.1/pnas.1921408117.sd08.xlsx; pnas.1921408117.sd08.xlsx, Dataset S08 row 525 and DeSeq2_Output row 4617, YER024W. | supports | YAT2 RNA ranked in tier 5. At minimum tail lengths of one and two uridines the log2 ratios were 1.418 and 1.468 with adjusted P values of 0.0238 and 0.0313. At three uridines the adjusted P was 0.153. These are nested thresholds on the same data. |
| translation-yat1rec | DOI:10.1073/pnas.1921408117 https://pmc-oa-opendata.s3.amazonaws.com/PMC7519331.1/pnas.1921408117.sd08.xlsx; pnas.1921408117.sd08.xlsx, DeSeq2_Output row 3915, YAR035W. | supports | With at least one added uridine, YAT1 RNA gave a log2 ratio of −0.557 and adjusted P of 0.524. This comparison gives no evidence of preferential marking by the mitochondrial probe. |
| translation-YAT1 | Entrez:851285 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=gene&amp;id=851285&amp;rettype=xml; Gene-ref locus, locus-tag and SGD dbtag. Gene-commentary RNA and protein accessions. | supports | The S288C YAT1 locus YAR035W maps to SGD S000000080. The record pairs transcript NM_001178226.1 with product NP_009420.1. |
| translation-YAT1id | UniProtKB:P80235 https://rest.uniprot.org/uniprotkb/P80235.json; genes[0] and uniProtKBCrossReferences[16, 19, 4]. | supports | The reviewed S288C P80235 entry links YAT1 to GeneID 851285, SGD S000000080 and NP_009420.1. The reference protein is 687 residues long. This does not distinguish processed forms. |
| translation-YAT1frac | DOI:10.1371/journal.pone.0002293 https://pmc-oa-opendata.s3.amazonaws.com/PMC2387061.1/pone.0002293.s008.xls; Table S1, Total row 531, YAR035W, columns D–J and N. Class II sheet, same locus. | supports | The authors classified YAT1 RNA as localized in class II. Its corrected mitochondrial localization rate was 11.5% untreated, 2.1% with cycloheximide, 100% with puromycin and salt and 21.26% after PUF3 deletion. These percentages refer to RNA. |
| translation-YAT1rib | DOI:10.1126/science.1257522 https://ftp.ncbi.nlm.nih.gov/geo/series/GSE61nnn/GSE61011/suppl/GSE61011_TableS1.txt.gz; GSE61011 Table S1, line 163, YAR035W, Om45 input counts, log2 enrichment and ROC calls. | supports | For YAT1, the untreated library had 163 input reads and log2 enrichment 0.513 (below cutoff). After cycloheximide the corresponding values were 582 and −0.416 (below cutoff). Ratios use reads normalized by library size and gene length. |
| translation-YAT2 | Entrez:856745 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=gene&amp;id=856745&amp;rettype=xml; Gene-ref locus, locus-tag and SGD dbtag. Gene-commentary RNA and protein accessions. | supports | The S288C YAT2 locus YER024W maps to SGD S000000826. The record pairs transcript NM_001178915.1 with product NP_010941.1. |
| translation-YAT2id | UniProtKB:P40017 https://rest.uniprot.org/uniprotkb/P40017.json; genes[0] and uniProtKBCrossReferences[14, 17, 3]. | supports | The reviewed S288C P40017 entry links YAT2 to GeneID 856745, SGD S000000826 and NP_010941.1. The reference protein is 923 residues long. This does not distinguish processed forms. |
| translation-YAT2frac | DOI:10.1371/journal.pone.0002293 https://pmc-oa-opendata.s3.amazonaws.com/PMC2387061.1/pone.0002293.s008.xls; Table S1, Total row 530, YER024W, columns D–J and N. Class II sheet, same locus. | supports | The authors classified YAT2 RNA as localized in class II. Its corrected mitochondrial localization rate was 26.8% untreated, 0.1% with cycloheximide, 92.7% with puromycin and salt and 16.82% after PUF3 deletion. These percentages refer to RNA. |
| translation-YAT2rib | DOI:10.1126/science.1257522 https://ftp.ncbi.nlm.nih.gov/geo/series/GSE61nnn/GSE61011/suppl/GSE61011_TableS1.txt.gz; GSE61011 Table S1, line 1797, YER024W, Om45 input counts, log2 enrichment and ROC calls. | supports | For YAT2, the untreated library had 287 input reads and log2 enrichment −0.046 (below cutoff). After cycloheximide the corresponding values were 7639 and −1.088 (below cutoff). Ratios use reads normalized by library size and gene length. |
| translation-CAT2 | Entrez:854965 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=gene&amp;id=854965&amp;rettype=xml; Gene-ref locus, locus-tag and SGD dbtag. Gene-commentary RNA and protein accessions. | supports | The S288C CAT2 locus YML042W maps to SGD S000004506. The record pairs transcript NM_001182400.1 with product NP_013670.1. |
| translation-CAT2id | UniProtKB:P32796 https://rest.uniprot.org/uniprotkb/P32796.json; genes[0] and uniProtKBCrossReferences[15, 18, 4]. | supports | The reviewed S288C P32796 entry links CAT2 to GeneID 854965, SGD S000004506 and NP_013670.1. The reference protein is 670 residues long. This does not distinguish processed forms. |
| translation-CAT2frac | DOI:10.1371/journal.pone.0002293 https://pmc-oa-opendata.s3.amazonaws.com/PMC2387061.1/pone.0002293.s008.xls; Table S1, Total row 529, YML042W, columns D–J and N. Class II sheet, same locus. | supports | The authors classified CAT2 RNA as localized in class II. Its corrected mitochondrial localization rate was 52.8% untreated, 20.6% with cycloheximide, 46.2% with puromycin and salt and 74.64% after PUF3 deletion. These percentages refer to RNA. |
| translation-CAT2rib | DOI:10.1126/science.1257522 https://ftp.ncbi.nlm.nih.gov/geo/series/GSE61nnn/GSE61011/suppl/GSE61011_TableS1.txt.gz; GSE61011 Table S1, line 4692, YML042W, Om45 input counts, log2 enrichment and ROC calls. | supports | For CAT2, the untreated library had 38 input reads and log2 enrichment 0.218 (unclassified). After cycloheximide the corresponding values were 504 and 1.817 (enriched). Ratios use reads normalized by library size and gene length. |
| translation-CRC1 | Entrez:854267 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=gene&amp;id=854267&amp;rettype=xml; Gene-ref locus, locus-tag and SGD dbtag. Gene-commentary RNA and protein accessions. | supports | The S288C CRC1 locus YOR100C maps to SGD S000005626. The record pairs transcript NM_001183519.1 with product NP_014743.1. |
| translation-CRC1id | UniProtKB:Q12289 https://rest.uniprot.org/uniprotkb/Q12289.json; genes[0] and uniProtKBCrossReferences[18, 21, 6]. | supports | The reviewed S288C Q12289 entry links CRC1 to GeneID 854267, SGD S000005626 and NP_014743.1. The reference protein is 327 residues long. This does not distinguish processed forms. |
| translation-CRC1frac | DOI:10.1371/journal.pone.0002293 https://pmc-oa-opendata.s3.amazonaws.com/PMC2387061.1/pone.0002293.s008.xls; Table S1, Total row 514, YOR100C, columns D–J and N. Class II sheet, same locus. | supports | The authors classified CRC1 RNA as localized in class II. Its corrected mitochondrial localization rate was 9.8% untreated, 6.2% with cycloheximide, 100% with puromycin and salt and 11.96% after PUF3 deletion. These percentages refer to RNA. |
| translation-CRC1rib | DOI:10.1126/science.1257522 https://ftp.ncbi.nlm.nih.gov/geo/series/GSE61nnn/GSE61011/suppl/GSE61011_TableS1.txt.gz; GSE61011 Table S1, line 5884, YOR100C, Om45 input counts, log2 enrichment and ROC calls. | supports | For CRC1, the untreated library had 28 input reads and log2 enrichment 2.192 (unclassified). After cycloheximide the corresponding values were 783 and 1.795 (enriched). Ratios use reads normalized by library size and gene length. |
| translation-GSM1495501 | https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM1495501&amp;targ=self&amp;view=full&amp;form=text; GEO GSM1495501, sample title, strain, genotype and growth protocol. | context_only | The arrested input came from an S288C strain grown in SD medium with the Om45 fusion and tagged Rpl16 paralogs. The assay measures proximity to the tagged ribosomal subunit. |
| translation-rna-si | https://pmc-oa-opendata.s3.amazonaws.com/PMC7519331.1/pnas.1921408117.sapp.pdf; Medina-Munoz et al. supporting information, yeast strains, growth and legends to Datasets S8–S10. | context_only | The supporting text describes BY4742 derivatives in YPAD and assigns Mito-PUP over untethered PUP to Dataset S9. The deposited workbook with that numerator and 598 entries is sd08. |
| translation-rna-09 | https://pmc-oa-opendata.s3.amazonaws.com/PMC7519331.1/pnas.1921408117.sd09.xlsx; pnas.1921408117.sd09.xlsx, Key row 2 and Dataset S09. | context_only | This workbook lists 465 entries and puts untethered PUP in the numerator. Using the number in the article alone would reverse the comparison. |
| translation-rna-10 | https://pmc-oa-opendata.s3.amazonaws.com/PMC7519331.1/pnas.1921408117.sd10.xlsx; pnas.1921408117.sd10.xlsx, Key and Class II row 54. | context_only | YER024W appears in the class II comparison. This overlap uses an earlier classification and supplies no independent measurement of Yat2 protein. |
| translation-complex-extra | https://pmc-oa-opendata.s3.amazonaws.com/PMC9892010.1/41586_2022_5641_MOESM6_ESM.xlsx; Schulte et al. Supplementary Table 3, nonMito proteins, 985 protein rows. | context_only | The other protein list also lacks matches to the Yat1 and Yat2 names, locus tags and accessions. This search checks the scope of the inventory. It provides no exclusion test for mitochondrial import. |
| crc1-access-oleate | PMID:10545096 https://pure.uva.nl/ws/files/3511747/23919_UBA002000682_09.pdf; Chapter 4 reprint, p. 53, Figure 3 and caption. Approximate bar lengths relative to wild type. | supports | After feeding labeled oleate, the yor100c deletion retained about 84% of the wild-type signal and the cit2 deletion about 77%. The double mutant retained about 5%. This assay summed labeled carbon dioxide and water-soluble oxidation products. |
| crc1-access-ester | PMID:10545096 https://pure.uva.nl/ws/files/3511747/23919_UBA002000682_09.pdf; Chapter 4 reprint, p. 53, Figure 4A and accompanying text. Approximate bar lengths relative to wild type. | supports | With [1-¹⁴C]acetylcarnitine supplied to spheroplasts, the cit2 mutant retained about 88% of the wild-type carbon dioxide signal. The yor100c mutant and the cit2 yor100c double mutant each retained less than 10%. A YOR100C plasmid restored both to above 90%. |
| crc1-access-carbon | PMID:10545096 https://pure.uva.nl/ws/files/3511747/23919_UBA002000682_09.pdf; Chapter 4 reprint, p. 53, Figure 4B and caption. Black bars on the activity scale. | supports | Wild-type cells grown on oleate gave the highest signal from labeled acetylcarnitine. On the scale with the oleate reference set to 100%, the glycerol and glucose bars lie near 12% and 5%. The assay measured downstream oxidation over ten minutes. |
| crc1-access-setup | PMID:10545096 https://pure.uva.nl/ws/files/3511747/23919_UBA002000682_09.pdf; Chapter 4 reprint, p. 58, Enzyme assays, and p. 53, Figure 4A. | supports | The assay used 5 µM [1-¹⁴C]acetylcarnitine and 20 µg/mL digitonin. The authors report complete release of cytosolic phosphoglucose isomerase and intact organelle membranes, citing Verleur et al. (1997). They collected labeled carbon dioxide after a ten-minute reaction at 28 °C. |
| crc1-access-method | PMID:9395310 https://doi.org/10.1111/j.1432-1033.1997.00657.x; Table 1 and Activity measurement of PGI on p. 658, Figure 3B caption on p. 659. | context_only | The BJ1991 series used access to cytosolic phosphoglucose isomerase as a marker. The investigators added fructose 6-phosphate and measured glucose 6-phosphate formed in five minutes. Triton X-100 supplied a control for total activity. This readout measures substrate access without quantifying enzyme protein released. |
| crc1-access-dose | PMID:9395310 https://doi.org/10.1111/j.1432-1033.1997.00657.x; Figure 3B including inset, p. 659, and Discussion on p. 660. Values read approximately from the inset. | context_only | At 20 µg/mL digitonin the plotted phosphoglucose isomerase activities remain below 20% of the respective maxima. At 40 µg/mL they exceed 80%. The authors identify 40 µg/mL as the concentration giving full permeabilization of the plasma membrane in these protoplasts. |
| crc1-access-probes | PMID:9395310 https://doi.org/10.1111/j.1432-1033.1997.00657.x; Figure 3A and B, p. 659, insets and strain key. See the pex6 and faa2 comparisons in Results. | context_only | In pex6 cells the enzymes of fatty acid oxidation were displaced to the cytosol. At 20 µg/mL digitonin the C8:0-CoA oxidation signal in these cells was already near its maximum. The phosphoglucose isomerase signal was still low. The two reporters responded differently to digitonin. |
| crc1-access-damage | PMID:9395310 https://doi.org/10.1111/j.1432-1033.1997.00657.x; Pages 659–660, Figure 3A and Results continuing on p. 660, five experiments. | context_only | At 40 µg/mL digitonin the faa2 mutant oxidized C8:0-CoA at 36 ± 11% of the maximum measured at 300 µg/mL. The authors interpret the residual activity as evidence of some peroxisomal membrane damage. These controls did not measure permeability of the mitochondrial outer membrane to acetylcarnitine. |
| crc1-access-repeat | PMID:30731133 https://pmc-oa-opendata.s3.amazonaws.com/PMC6639082.1/PMC6639082.1.xml; Methods, carnitine acetylcarnitine translocase assay, and reference 33. | supports | Raja et al. also supplied 5 µM [1-¹⁴C]acetylcarnitine to spheroplasts treated with 20 µg/mL digitonin and collected labeled carbon dioxide. Their statement about selective permeabilization cites the same Verleur et al. study as the earlier oxidation assay. |
| crc1-access-bars | PMID:30731133 https://pmc-oa-opendata.s3.amazonaws.com/PMC6639082.1/PMC6639082.1.xml; Figure 6C and caption. Approximate bar heights in the deposited manuscript, relative to wild type. | supports | The crc1 deletion gave about 7% and the crd1 deletion about 95% of the wild-type oxidation signal with supplied acetylcarnitine. The assay followed labeled carbon to carbon dioxide. The bars give no rate for an individual membrane crossing. |
| crc1-access-table | PMID:30731133 https://pmc-oa-opendata.s3.amazonaws.com/PMC6639082.1/PMC6639082.1.xml; Table 1, BY4741, crc1Δ and crc1Δ crd1Δ rows, and Methods on crosses. | context_only | The deposited manuscript lists BY4741 as MATa. Its crc1Δ crd1Δ row lists KanMX4 at both loci. The crossing method describes a crd1Δ parent marked with URA3. The text does not explain the difference in markers. |
| crc1-access-erratum | DOI:10.1016/j.bbalip.2019.04.014 https://doi.org/10.1016/j.bbalip.2019.04.014; Page 1183, correction to Table 1 of DOI 10.1016/j.bbalip.2019.02.001. | context_only | Raja et al. correct the printed mating type of BY4741 from MATα to MATa and affirm the other entries in Table 1. The correction does not change a transport measurement or describe the cross used to construct the double mutant. |
| crc1-access-marker-preparation | PMID:9395310 https://doi.org/10.1111/j.1432-1033.1997.00657.x; Page 658, protoplast preparation and phosphoglucose isomerase activity measurement. | context_only | The authors preincubated protoplasts at an absorbance of 0.75 at 600 nm in 25 mM phosphate at pH 7.0 for five minutes at 30 °C. They then added the substrate and measured product after a further five minutes. |
| crc1-access-ester-preparation | PMID:10545096 https://pure.uva.nl/ws/files/3511747/23919_UBA002000682_09.pdf; Chapter 4 reprint, p. 58, carnitine acetylcarnitine translocase assay. | context_only | The spheroplast assay used 100 µg of protein and 50 mM phosphate at pH 7.5 for ten minutes at 28 °C. A shared digitonin concentration does not make the marker titration a matched control. |
| crc1-access-panels | PMID:30731133 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/de3c/6639082/1eda1a35e146/nihms-1521533-f0006.jpg; Raja et al., Figure 6B and C, deletion controls. See the corresponding Methods for the two substrates. | context_only | Panel B follows ester formation from labeled acetyl-CoA, with low activity in the cat2 mutant. Panel C follows oxidation of supplied ester, with low activity in the crc1 mutant. Each panel has its own control. |
| crc1-access-porin | PMID:9435273 https://pubmed.ncbi.nlm.nih.gov/9435273/; Indexed abstract, comparison before and after outer membrane damage. | context_only | Disrupting the mitochondrial outer membrane doubled oxidation of supplied NADH in por1 and por1 por2 mutants, compared with a 10% increase in the parent. This substrate-specific control gives no evidence that Por1 transports acetylcarnitine. |
| carnitine-competition-dform | CHEBI:11060 https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FCHEBI_11060; OLS4 #/label, #/synonyms, #/description/0 and #/annotation/inchi_key_string/0 | supports | ChEBI lists D-carnitine under (S)-carnitine. Its InChIKey is PHIQHXFUZVPYII-LURJTMIESA-N. This enantiomer differs from the labeled L-carnitine used to measure uptake. |
| carnitine-competition-esterform | CHEBI:73024 https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FCHEBI_73024; OLS4 #/label, #/synonyms, #/annotation/smiles_string/0 and #/annotation/inchi_string/0 | supports | The entry for O-acetylcarnitine includes the synonym acetylcarnitine. Its structure specifies the O-acetyl group and leaves the configuration at carbon 3 open. |
| carnitine-competition-entry | GO:1901235 https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:1901235; #/results/0/id and #/results/0/definition/text | context_only | The transported compound in this activity is (R)-carnitine. The term does not designate a particular carrier or assign substrates that alter uptake. |
| carnitine-competition-dose | PMID:10545096 https://pure.uva.nl/ws/files/3511747/23919_UBA002000682_09.pdf; Chapter 4 reprint, p. 55, substrate specificity paragraph and p. 56, Figure 8C legend. | supports | The authors followed L-[1-¹⁴C]carnitine uptake for ten minutes in oleate-induced wild-type cells. They report inhibition at 10 µM. The legend identifies D-carnitine and gives no stereochemical designation for acetylcarnitine. |
| carnitine-competition-competition | PMID:10545096 https://pure.uva.nl/ws/files/3511747/23919_UBA002000682_09.pdf; Chapter 4 reprint, p. 56, Figure 8C, bar lengths on the rate scale. | supports | Relative to 100% without an addition, uptake was about 25% with D-carnitine and 35% with acetylcarnitine. The amino acid bar was near 95%. The reported comparison includes lysine, serine, leucine and threonine. |
| carnitine-competition-separate | PMID:10545096 https://pure.uva.nl/ws/files/3511747/23919_UBA002000682_09.pdf; Chapter 4 reprint, p. 56, Figure 8A and C, strain and treatment labels. | supports | Panel A compares the parent, the agp2 deletion and strains with an AGP2 plasmid. Panel C tests competitors only in the wild type. It does not show whether either compound suppresses the residual uptake in a deletion strain. |
| carnitine-competition-vesicles | PMID:10622748 https://doi.org/10.1016/s0014-5793(99)01555-0; Page 474, Table 2, empty vesicle substrate pool and 13 mM carnitine rows, and Table 2 footnote. | supports | Vesicles containing recombinant yeast Crc1 received 0.1 mM external tritiated carnitine. Uptake in µmol per 15 min per g protein was 83 with no internal substrate, 3,349 with D-carnitine, 4,791 with DL-carnitine and 8,890 with L-carnitine inside. The label followed the external substrate. |
| carnitine-competition-esters | PMID:10622748 https://doi.org/10.1016/s0014-5793(99)01555-0; Page 474, Table 2, 13 mM acetylcarnitine rows, and Figures 2 and 3, captions and symbols. | supports | In Crc1 vesicles, uptake was 6,446 with L-acetylcarnitine inside and 5,154 with the DL mixture in µmol per 15 min per g protein. The efflux and competition experiments used external L-acetylcarnitine at 0.2 and 2.5 mM respectively. These concentrations apply to separate assays. |
| carnitine-competition-carrier | PMID:10622748 https://doi.org/10.1016/s0014-5793(99)01555-0; Pages 473–474, section 2.4 and Figures 2–3, and p. 475, kinetic constants. | supports | The initial-rate assay stopped at one minute. The authors report competitive inhibition by acetylcarnitine with a mean Ki of 1.5 ± 0.2 mM from four experiments. The whole-cell competition panel in the other study does not measure this constant. |
| carnitine-competition-gene | Entrez:852429 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=gene&amp;id=852429&amp;rettype=xml; Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag and Gene-ref_db, SGD. | context_only | In S288C, AGP2 is YBR132C, GeneID 852429 and SGD S000000336. The deletion study used BJ1991 derivatives. |
| carnitine-competition-strain | PMID:10545096 https://pure.uva.nl/ws/files/3511747/23919_UBA002000682_09.pdf; Chapter 4 reprint, pp. 57–58, Materials and methods, gene replacement and selection. | supports | The authors replaced the AGP2 open reading frame with kanMX4 in BJ1991 and in the cit2 mutant. The growth comparison included both backgrounds with and without AGP2. |
| carnitine-competition-density | PMID:10545096 https://pure.uva.nl/ws/files/3511747/23919_UBA002000682_09.pdf; Chapter 4 reprint, p. 55, Figure 7A–C, OD at 600 nm on minimal oleate medium. | supports | Without added carnitine both cit2 strains stayed below OD 0.3. At 20 µM L-carnitine, cit2 reached about 1.6 by 120 hours while cit2 agp2 stayed below 0.2. Wild type and agp2 grew at both concentrations. |
| carnitine-competition-late | PMID:10545096 https://pure.uva.nl/ws/files/3511747/23919_UBA002000682_09.pdf; Chapter 4 reprint, p. 55, Figure 7C, 72 and 120 hours, diamond and square traces. | supports | At 500 µM L-carnitine, the cit2 agp2 culture reached an optical density of about 1.0 at 72 hours and 1.5 at 120 hours. The wild type was near 1.5 and 1.6 respectively. The late densities obscure the earlier growth difference. |
| carnitine-competition-oxidation | PMID:10545096 https://pure.uva.nl/ws/files/3511747/23919_UBA002000682_09.pdf; Chapter 4 reprint, p. 55, Figure 7D, groups 1, 3 and 4, bar heights and legend. | supports | The cit2 agp2 signal rose from about 15 to 30 to 80 on the plotted scale with 0, 20 and 500 µM L-carnitine. At 500 µM, wild type and cit2 each reached about 120. The assay summed labeled carbon dioxide and water-soluble products from oleate. |
| carnitine-competition-plasmids | PMID:10545096 https://pure.uva.nl/ws/files/3511747/23919_UBA002000682_09.pdf; Chapter 4 reprint, p. 55, Figure 7D, groups 4–6, no supplement and 20 µM L-carnitine. | supports | With no supplement, cit2 agp2 carrying CIT2 gave about 95 on the oxidation scale and the strain carrying AGP2 about 20. At 20 µM carnitine, the AGP2 transformant reached about 100 while the double mutant was near 30. |
| carnitine-competition-growth | GO:0008283 https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0008283; #/results/0/id and #/results/0/definition/text | context_only | The term describes an increase in cell population by multiplication. The growth experiment uses optical density as a proxy for population size. |
| carnitine-competition-expression | PMID:10545096 https://pure.uva.nl/ws/files/3511747/23919_UBA002000682_09.pdf; Chapter 4 reprint, p. 56, Figure 8A, terminal points compared with the Figure 8C treatments. | context_only | Both strains carrying the AGP2 plasmid exceed 200 on the uptake scale at the last time point. Neither appears as a separate series in the competitor panel. The two panels cannot assign inhibition to a purified protein. |
| carnitine-competition-reference | PMID:10545096 https://pure.uva.nl/ws/files/3511747/23919_UBA002000682_09.pdf; Chapter 4 reprint, p. 55, Figure 7D. Compare the white bars in groups 1 and 4 with the black bar in group 1. | context_only | The ratio at 500 µM is approximately 80 divided by 120. The 100 mark corresponds to the unsupplemented wild-type bar. The plot does not support 80% of the wild type at the same dose. |
| carnitine-competition-tracer | PMID:10622748 https://doi.org/10.1016/s0014-5793(99)01555-0; Page 473, section 2.4, and p. 474, Table 2 and Figure 3. | context_only | The investigators subtracted the signal with inhibitors present from the start. The 15-minute comparison varied the contents of the vesicles. The kinetic assay used an external competitor and followed the initial rate. Neither measures cell surface uptake. |
| carnitine-competition-deletions | DOI:10.1371/journal.pone.0065717.g003 https://pmc-oa-opendata.s3.amazonaws.com/PMC3670898.1/pone.0065717.g003.jpg; Figure 3A, HNM1 and ACT1 bands, and 3B, cell-associated label at 20 minutes. | context_only | HNM1 RNA fell in the agp2 deletion while ACT1 remained apparent. The parent and hnm1 deletion reached roughly 96 and 47 pmol per ten million cells, with the agp2 deletion near baseline. The figure does not test the competitors or the cit2 agp2 strain. |
| ach1-acetate-gene | UniProtKB:P32316 https://rest.uniprot.org/uniprotkb/P32316.json; P32316, #/genes/0, #/sequence/length, #/organism/taxonId and #/uniProtKBCrossReferences/23. | supports | The reviewed S288C entry links ACH1 at YBL015W to SGD S000000111 and a 526-residue protein. This identifies the reference protein. The deletion and complementation experiments used several yeast backgrounds. |
| ach1-acetate-locations | UniProtKB:P32316 https://rest.uniprot.org/uniprotkb/P32316.json; P32316, #/comments/3 and #/uniProtKBCrossReferences/36–37. | supports | The location comment lists cytoplasm. The GO links include both cytosol and mitochondrion. Neither annotation specifies the amount in each pool. |
| ach1-acetate-functions | UniProtKB:P32316 https://rest.uniprot.org/uniprotkb/P32316.json; P32316, #/proteinDescription/recommendedName, #/comments/1 and #/uniProtKBCrossReferences/38–39. | supports | The recommended name describes hydrolysis. The catalytic entry links that chemistry to RHEA:20289. GO cross-references include acetate CoA-transferase activity as well as acetyl-CoA hydrolase activity. |
| ach1-acetate-fraction | PMID:12606555 https://pubmed.ncbi.nlm.nih.gov/12606555/; Abstract, subcellular fractionation and immunofluorescence. | supports | Most Ach1 fractionated with yeast mitochondria and a small amount with the cytoplasm. Immunofluorescence placed wild-type Ach1 and binding-site variants in mitochondria. The N-terminal deletion lacked that localization. |
| ach1-acetate-mutants | PMID:12606555 https://pubmed.ncbi.nlm.nih.gov/12606555/; Abstract, mutagenesis and acetate utilization in ach1-1. | supports | Overexpressing Ach1 restored acetate utilization in ach1-1. Variants with mutations in the proposed acetyl-CoA binding sites failed to complement despite mitochondrial staining. The authors also report loss of enzyme activity with binding-site mutations. |
| ach1-acetate-transfer | PMID:19298859 https://pubmed.ncbi.nlm.nih.gov/19298859/; Abstract, comparison of activities of the yeast enzyme. | supports | Yeast Ach1 showed its highest specific activity when succinyl-CoA donated CoA to acetate. The authors also detected much weaker acetyl-CoA hydrolysis. The comparison concerns the yeast enzyme, distinct from the fungal homologs discussed alongside it. |
| ach1-acetate-acetate | PMID:19298859 https://pubmed.ncbi.nlm.nih.gov/19298859/; Abstract, growth on acetate and complementation with coaT. | supports | The growth defect on acetate was most pronounced at acidic pH. Expression of the Aspergillus nidulans transferase gene coaT rescued acetate growth of an ach1 mutant. This tests functional replacement by another protein. |
| ach1-acetate-tracer | PMID:35970997 https://pmc.ncbi.nlm.nih.gov/articles/PMC12054635/; Results on mitochondrial acetyl-CoA and Figure 2d–f, three biological replicates. | supports | With glucose and uniformly ¹³C-labeled ethanol, both wild-type and ach1Δ yeast contained M+2 glutamate. Wild type also contained M+4 N-acetylglutamate, which disappeared in ach1Δ. The authors fitted the mitochondrial acetyl-CoA M+2 fraction from those two metabolites and obtained zero in the deletion strain. |
| ach1-acetate-total | PMID:35970997 https://pmc.ncbi.nlm.nih.gov/articles/PMC12054635/; Extended Data Figure 4a,b,d and caption, equicarbon and equimolar comparisons. | supports | With equal carbon input the deletion again lost M+4 N-acetylglutamate. Whole-cell M+2 acetyl-CoA remained detectable. For each feed ratio the three-strain comparison was nonsignificant. The legend distinguishes FY4, CEN.PK and the S288C-derived deletion strain. |
| ach1-acetate-interpret | PMID:35970997 https://pmc.ncbi.nlm.nih.gov/articles/PMC12054635/; Extended Data Figure 4c and Results on mitochondrial assimilation of ethanol. | context_only | The authors propose that acetate derived from ethanol receives CoA from succinyl-CoA through mitochondrial Ach1. The isotope readout follows carbon from ethanol. It does not identify the CoA donor or resolve a membrane transport step. |
| ach1-acetate-supplement | PMID:25852051 https://backend.orbit.dtu.dk/ws/portalfiles/portal/110963595/Ach1_is_involved_in_shuttling_mitochondrial.pdf; Figure 2 and accompanying Results, IMI076 and CEN.PK113-5D. | context_only | Succinate shortened the lag and increased growth of the pyruvate decarboxylase deficient MTH1-ΔT strain IMI076 on glucose. The reference strain showed little change. A response to added succinate leaves its metabolic fate open. |
| ach1-acetate-loss | PMID:25852051 https://backend.orbit.dtu.dk/ws/portalfiles/portal/110963595/Ach1_is_involved_in_shuttling_mitochondrial.pdf; Table 1, Figure 3A,B and Results on the dependence of IMI076 on Ach1. | supports | YACH01 carries ach1::URA3 in IMI076. The glucose plates show residual growth and ethanol supplementation supports growth. After washing, the mutant failed to grow in defined liquid glucose medium while IMI076 grew. The authors raise possible carryover of two-carbon compounds. |
| ach1-acetate-rescue | PMID:25852051 https://backend.orbit.dtu.dk/ws/portalfiles/portal/110963595/Ach1_is_involved_in_shuttling_mitochondrial.pdf; Methods, Table 1 and Figure 4, full-length and truncated ACH1 in YACH01. | supports | Full-length ACH1 restored growth in defined glucose medium in YACH02. YACH03 expressing the N-terminal truncation failed to recover. The constructs used the TEF1 promoter. The panel and strain table identify YACH02, rendered YACH002 in the rate sentence of the caption. |
| ach1-acetate-model | PMID:25852051 https://backend.orbit.dtu.dk/ws/portalfiles/portal/110963595/Ach1_is_involved_in_shuttling_mitochondrial.pdf; Figure 6 and Discussion, proposed mitochondrial source of cytosolic acetyl units. | context_only | The model transfers CoA from mitochondrial acetyl-CoA to succinate, releasing acetate. The authors propose that acetate reaches the cytosol for activation by Acs1 or Acs2. The growth experiments do not trace this transfer or distinguish the two synthetases. |
| ach1-acetate-double | PMID:26895788 https://pmc.ncbi.nlm.nih.gov/articles/PMC5815053/; Table 2, glucose shake flasks with glutamate as nitrogen source. | supports | Without carnitine, growth rates per hour were 0.37 in CEN.PK113-7D, 0.36 in IMK627 (ach1Δ), 0.34 in CEN.PK541-1A (pda1Δ) and 0.09 in IMK640 (pda1Δ ach1Δ). With 400 mg/L L-carnitine the double mutant reached 0.16 per hour. |
| ach1-acetate-ethanol | PMID:26895788 https://pmc.ncbi.nlm.nih.gov/articles/PMC5815053/; Table 3, replica plating after 12 generations on glucose with glutamate. | supports | Cells unable to grow on ethanol comprised 93.88% of IMK640 (pda1Δ ach1Δ) against 0.12% in the pda1Δ single mutant and 0.16% in the ach1Δ single mutant. The authors used ethanol growth to score respiratory competence. |
| ach1-acetate-rq | PMID:26895788 https://pmc.ncbi.nlm.nih.gov/articles/PMC5815053/; Table 4, aerobic glucose-limited chemostats, dilution rate 0.05 per hour. | supports | In IMK640, 40 mg/L L-carnitine shifted the respiratory quotient from 1.64 to 0.97. Biomass yield rose from 0.15 to 0.37 g per g glucose compared with 0.49 for the reference without added carnitine. |
| ach1-acetate-lineages | PMID:27143389 https://doi.org/10.1128/mbio.00520-16; Table 1 and Figure 5, derivatives of IMS0482 and IMS0483 on glucose. | supports | The evolved strains lack ACS1 and ACS2. Both ach1Δ derivatives (IMW078 and IMW081) grew with carnitine, unlike the pda1Δ derivatives (IMW079 and IMW082). All four grew with lipoate to support the introduced bacterial pyruvate dehydrogenase. |
| ach1-acetate-sc | CHEBI:57292 https://www.ebi.ac.uk/chebi/CHEBI:57292; ChEBI 255, CHEBI:57292, definition, empirical formula and charge. | supports | The succinyl-CoA pentaanion has formula C25H35N7O19P3S and charge −5. It is the thioester partner of succinate in the transfer reaction. |
| ach1-acetate-succ | CHEBI:30031 https://www.ebi.ac.uk/chebi/CHEBI:30031; ChEBI 255, CHEBI:30031, definition, empirical formula and charge. | supports | The succinate dianion has formula C4H4O4 and charge −2. Both carboxyl groups are deprotonated. |
| ach1-acetate-fs | RHEA:35712 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; RHEA:35712, rh:substrates and rh:contains1 links through RHEA:35711 participants to ChEBI. | supports | The directed equation consumes one each of succinyl-CoA(5-) (CHEBI:57292) and acetate (CHEBI:30089). The species and coefficients describe the balanced equation. |
| ach1-acetate-fp | RHEA:35712 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; RHEA:35712, rh:products and rh:contains1 links through RHEA:35711 participants to ChEBI. | supports | The directed equation produces one each of succinate(2-) (CHEBI:30031) and acetyl-CoA(4-) (CHEBI:57288). The species and coefficients describe the balanced equation. |
| ach1-acetate-rs | RHEA:35713 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; RHEA:35713, rh:substrates and rh:contains1 links through RHEA:35711 participants to ChEBI. | supports | The directed equation consumes one each of succinate(2-) (CHEBI:30031) and acetyl-CoA(4-) (CHEBI:57288). The species and coefficients describe the balanced equation. |
| ach1-acetate-rp | RHEA:35713 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; RHEA:35713, rh:products and rh:contains1 links through RHEA:35711 participants to ChEBI. | supports | The directed equation produces one each of succinyl-CoA(5-) (CHEBI:57292) and acetate (CHEBI:30089). The species and coefficients describe the balanced equation. |
| ach1-acetate-hs | RHEA:20290 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; RHEA:20290, rh:substrates and rh:contains1 links through RHEA:20289 participants to ChEBI. | supports | The directed equation consumes one each of acetyl-CoA(4-) (CHEBI:57288) and water (CHEBI:15377). The species and coefficients describe the balanced equation. |
| ach1-acetate-hp | RHEA:20290 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; RHEA:20290, rh:products and rh:contains1 links through RHEA:20289 participants to ChEBI. | supports | The directed equation produces one each of acetate (CHEBI:30089), coenzyme A(4-) (CHEBI:57287) and hydron (CHEBI:15378). The species and coefficients describe the balanced equation. |
| ach1-sorbate | PMID:11746603 https://pubmed.ncbi.nlm.nih.gov/11746603/; Europe PMC MED abstract, indexed record 11746603. | context_only | The abstract reports increased Ach1 abundance during sorbic acid stress. It gives no partition of Ach1 between cytoplasm and mitochondria. |
| ach1-pdh | PMID:11502169 https://pubmed.ncbi.nlm.nih.gov/11502169/; Europe PMC MED abstract, indexed record 11502169. | context_only | The abstract identifies constituents of a mitochondrial dehydrogenase assembly. It does not establish the distribution of Ach1 between compartments. The cytoplasm comment in P32316 cites this paper. |
| hnm-control-locus | Entrez:852803 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=gene&amp;id=852803&amp;rettype=xml; NCBI Gene 852803, Gene-ref_locus, Gene-ref_locus-tag, organism and genomic products, NM_001180942.1 and NP_011438.1. | supports | The S288C locus YGL077C encodes Hnm1. The record links HNM1 to SGD S000003045, protein NP_011438.1 and UniProtKB P19807. |
| hnm-control-protein | UniProtKB:P19807 https://rest.uniprot.org/uniprotkb/P19807.json; P19807, genes[0], organism, sequence, cross-references 5, 20 and 23, and the strain comment for reference 1. | supports | The 563-residue S288C protein links to the same RefSeq transcript and protein, GeneID 852803 and SGD S000003045. The entry lists CTR as a synonym and attributes the 1990 genomic sequence to X2180-1B. The shared name and length do not certify identical strain sequences. |
| hnm-control-disrupt | PMID:2203793 https://pubmed.ncbi.nlm.nih.gov/2203793/; Europe PMC MED abstract, coding sequence, transcript and CTR disruption. Compare UniProtKB P19807 reference 1. | supports | The authors inferred a protein of 563 residues and identified a transcript of about 2 kb. Disrupting CTR abolished choline transport in their assay. The substrate was choline. The result cannot be extended to all carnitine uptake. |
| hnm-control-phase | PMID:2203793 https://pubmed.ncbi.nlm.nih.gov/2203793/; Europe PMC MED abstract, Northern blot analysis with the CTR probe. | supports | CTR transcript abundance fell with the combination of choline and myo-inositol and also declined on entry into stationary phase. This comparison does not isolate an effect of choline alone or measure surface protein abundance. |
| hnm-control-chem | CHEBI:15354 https://www.ebi.ac.uk/chebi/CHEBI:15354; ChEBI 255, CHEBI:15354 and CHEBI:16347, charge, formula and SMILES. | supports | Choline has formula C5H14NO and charge +1. The (R)-carnitine entry has formula C7H15NO3 and net charge zero. Both structures contain a trimethylammonium group. The carboxylate in the second structure offsets its positive charge. |
| hnm-control-trace | PMID:23755272 https://pubmed.ncbi.nlm.nih.gov/23755272/; Methods, polyamine and carnitine uptake. Figure 3B legend, sampling and replicate count. | supports | The authors incubated intact cells with 10 µM labeled L-carnitine. They stopped uptake with cold buffer and washed the cells three times before scintillation counting. The graph summarizes two independent analyses of retained label. |
| hnm-control-amounts | DOI:10.1371/journal.pone.0065717.g003 https://pmc-oa-opendata.s3.amazonaws.com/PMC3670898.1/pone.0065717.g003.jpg; Figure 3B, circles and triangles at 5 and 20 minutes. Read vertically against the 20 pmol divisions. | supports | At 5 minutes the parent and hnm1 deletion retained about 42 and 14 pmol per ten million cells. At 20 minutes they retained about 96 and 47, respectively. The agp2 deletion remained near zero. These visual estimates describe cumulative amounts at the indicated times. |
| hnm-control-intervals | DOI:10.1371/journal.pone.0065717.g003 https://pmc-oa-opendata.s3.amazonaws.com/PMC3670898.1/pone.0065717.g003.jpg; Figure 3B, 10, 15 and 20 minutes. Compare the y-axis quantity with elapsed time. | supports | In the hnm1 deletion, the plotted amounts rose from about 29 at 10 minutes to 45 at 15 and 47 at 20, in pmol per ten million cells. The last two error bars overlap. These points cannot establish a plateau or a fixed share of uptake attributable to Hnm1. |
| hnm-control-paired | PMID:23755272 https://pubmed.ncbi.nlm.nih.gov/23755272/; Results accompanying Figure 3A and B, HNM1 RT-PCR and intact-cell carnitine assay. | supports | Panel A compares HNM1 RNA in the parent and the agp2 deletion. Panel B also includes the hnm1 deletion. The article reports a 40–50% drop in uptake velocity without Hnm1. The authors did not measure surface Hnm1 in these panels. |
| hnm-control-competition | PMID:23755272 https://pubmed.ncbi.nlm.nih.gov/23755272/; Results introducing Figure 3, rationale and citation 33. Compare the abstract of PMID 2203793. | context_only | The authors cite earlier inhibition of choline transport by carnitine as a reason to test Hnm1. Their own Figure 3B compares carnitine uptake across strains. It does not test whether choline inhibits carnitine entry. |
| hnm-control-tag | PMID:24187140 https://pubmed.ncbi.nlm.nih.gov/24187140/; Tables 1 and 2, BY4741 derivatives PMY764 and PMY756. Results on the functional reporter at the HNM1 locus. | supports | The chromosomal Hnm1-GFP reporter and the separate Hnm1-TAP reporter retained choline uptake. The means for untagged, GFP-tagged and TAP-tagged cells were 10.1, 11.1 and 9.5 pmol per minute per million cells. These controls tested choline. |
| hnm-control-turnover | PMID:24187140 https://pubmed.ncbi.nlm.nih.gov/24187140/; Figure 2A, cycloheximide chase and Pgk1 control. Figure 2B, 0–90 minutes. Compare control, choline and inhibitor treatments. | supports | With 200 µM choline, intact Hnm1-GFP declined while free GFP accumulated. The surface signal diminished within 30 minutes and internal fluorescence increased. Adding 5 mM hemicholinium with choline preserved both the fusion protein and surface staining. |
| hnm-control-delivery | PMID:24187140 https://pubmed.ncbi.nlm.nih.gov/24187140/; Figure 2C and D and Results on the concentration dependence of Hnm1 internalization. | supports | After two hours with 200 µM choline, the GFP signal was inside the vacuole marked by FM4-64. A separate 30-minute series with cell wall staining showed redistribution at low micromolar choline. Fluorescence alone cannot distinguish intact Hnm1-GFP from released GFP. |
| hnm-control-rate | PMID:24187140 https://pubmed.ncbi.nlm.nih.gov/24187140/; Methods, choline uptake. Table 3, wild type and cpt1 deletion, choline-free versus 1 mM choline during growth. | supports | After growth with choline, the wild-type choline uptake rate was 0.9 versus 10.5 without supplementation, in pmol per minute per million cells. The corresponding rates in the cpt1 deletion were 0.8 and 10.2. The assay used washed cells and labeled choline. |
| hnm-control-end4 | PMID:24187140 https://pubmed.ncbi.nlm.nih.gov/24187140/; Table 1, RH1597. Figures 5A and 6B and corresponding Results, end4-1 after temperature shift. | supports | In end4-1 cells at the restrictive temperature, choline failed to internalize plasmid-expressed Hnm1-GFP. The choline uptake rate still fell rapidly. The early decrease in transport can occur while the reporter remains at the surface. |
| hnm-control-control | PMID:24187140 https://pubmed.ncbi.nlm.nih.gov/24187140/; Figure 3C, Hnm1-TAP comparison with ethanolamine. Figures 5B–E, Rsp5 and Hnm1-GFP. | supports | Ethanolamine did not trigger loss of Hnm1-TAP. In a separate experiment, cells lacking Rsp5 and sustained by truncated Spt23 showed less Hnm1-GFP redistribution and a smaller increase in ubiquitin signal after choline exposure than controls. |
| hnm-control-kinase | PMID:24187140 https://pubmed.ncbi.nlm.nih.gov/24187140/; Table 1, LRB362. Figures 6A and C and legend, casein kinase 1 mutant. | supports | Reducing Yck1 and Yck2 activity impeded Hnm1-GFP turnover while the rapid decline in choline uptake persisted. Table 1 lists yck2-2ts for LRB362 and the legend says yck2-1ts. The precise allele remains uncertain. |
| hnm-control-blot | PMID:24187140 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4e3f/3861658/a41a51810189/zbc0021470440002.jpg; Figure 2A–D. Compare the chase lanes, Pgk1 control, microscopy time course, vacuolar stain and cell wall counterstain. | supports | With choline the band for the fusion weakens and a band for free GFP increases. At 90 minutes the green signal is largely internal. With added hemicholinium a bright outline persists. The two-hour image places GFP inside the FM4-64 boundary. Proteolysis limits what the late fluorescence says about intact protein. |
| hnm-control-stress | DOI:10.3389/fmicb.2018.01362 https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2018.01362/full; Strains in Table 1, Results before Figure 3, Figure 5 and Discussion. Digest of notes from the publisher text. | context_only | The authors report that deleting AGP2 or the gene printed as HMN1 did not suppress the carnitine stress phenotypes. They do not show those comparisons. Table 1 lists neither transporter deletion. The plotted growth and survival phenotypes cannot identify the uptake route or verify the genotype. |
| cit2-salt-gene | Entrez:850361 https://www.ncbi.nlm.nih.gov/gene/850361; Entrezgene, Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD entry and RefSeq product. | supports | Gene 850361 identifies CIT2 at YCR005C in S288C. The entry links SGD:S000000598 to the citrate synthase locus and lists NP_009931.1 as its protein product. |
| cit2-salt-cit | UniProtKB:P08679 https://rest.uniprot.org/uniprotkb/P08679.json; genes[0] and uniProtKBCrossReferences[7], [25] and [28]. | supports | The reviewed Cit2 entry connects P08679 to CIT2, YCR005C, GeneID 850361, SGD:S000000598 and NP_009931.1. This assignment distinguishes the peroxisomal isozyme from Cit1. |
| cit2-salt-rtg1 | UniProtKB:P32607 https://rest.uniprot.org/uniprotkb/P32607.json; primaryAccession, organism, genes[0], uniProtKBCrossReferences[21] and sequence.value. | supports | The reviewed S288C record maps RTG1 at YOL067C to P32607 and SGD:S000005428. The reference has 177 residues, with threonine at position 60. |
| cit2-salt-rtg3 | UniProtKB:P38165 https://rest.uniprot.org/uniprotkb/P38165.json; primaryAccession, organism, genes[0], uniProtKBCrossReferences[24] and sequence.value. | supports | RTG3 at YBL103C corresponds to P38165 and SGD:S000000199 in S288C. Its 486 residues include Thr197, Ser222, Ser227, Thr249 and Ser376. The sequence identifies candidate sites without establishing their modification. |
| cit2-salt-rtg2 | UniProtKB:P32608 https://rest.uniprot.org/uniprotkb/P32608.json; genes[0], organism and sequence.value at residue 168. | supports | The S288C reference for RTG2 is P32608 at YGL252C. Its reference residue at position 168 is tryptophan. A deletion and a W168L substitution are distinct perturbations. |
| cit2-salt-hog | UniProtKB:P32485 https://rest.uniprot.org/uniprotkb/P32485.json; primaryAccession, organism and genes[0]. | supports | The reviewed S288C protein P32485 maps to HOG1 at YLR113W. This identifier anchors the yeast kinase. The experiments also used tagged and catalytically inactive forms. |
| cit2-salt-salt | CHEBI:26710 https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FCHEBI_26710; obo_id and label. | supports | CHEBI:26710 denotes sodium chloride. The concentrations and duration of exposure differ among experiments. |
| cit2-salt-strain | PMID:22956768 https://pmc.ncbi.nlm.nih.gov/articles/PMC3484105/; Materials and methods, Yeast strains and plasmids and growth conditions. | supports | The authors compared K699 with derivatives lacking RTG1, RTG3, RTG2 or HOG1. The acute RNA test used minimal dextrose medium supplemented with glutamine. The reference protein identifiers do not establish the precise K699 alleles. |
| cit2-salt-northern | PMID:22956768 https://pmc.ncbi.nlm.nih.gov/articles/PMC3484105/; Figure 1B, CIT2 and RDN18 lanes at 0, 5 and 15 minutes. | supports | With 0.4 M NaCl, the wild type showed a strong CIT2 band at 15 minutes. The hog1 deletion had a weaker signal and neither the rtg1 nor the rtg3 deletion gave a comparable band. The blot includes RDN18 as a loading control. |
| cit2-salt-rtg2blot | DOI:10.1091/mbc.E12-04-0289 https://doi.org/10.1091/mbc.E12-04-0289; Figure S2A, CIT2 and RDN18 rows. | supports | At 15 minutes with 0.4 M NaCl, the strain lacking RTG2 showed little CIT2 induction compared with the wild type. This experiment tested loss of the gene. It did not test the W168L allele. |
| cit2-salt-contrast | DOI:10.1091/mbc.E12-04-0289 https://doi.org/10.1091/mbc.E12-04-0289; Figure S2B–C, rapamycin and salt comparisons. | supports | Rapamycin still induced CIT2 in cells lacking HOG1. In cells lacking RTG1, several other stress transcripts rose after salt treatment despite the weak CIT2 signal. The dependencies vary with both the stimulus and the target gene. |
| cit2-salt-reporter | PMID:22956768 https://pmc.ncbi.nlm.nih.gov/articles/PMC3484105/; Materials and methods, plasmids and Figure 4A–B. | supports | Plasmids expressed Rtg1-GFP or Rtg3-GFP under the corresponding promoter. The hog1 deletion strain received wild-type Hog1, the inactive Hog1 KNN variant or empty vector. The localization experiment used a five-minute exposure to 0.4 M NaCl. |
| cit2-salt-nucleus | PMID:22956768 https://pmc.ncbi.nlm.nih.gov/articles/PMC3484105/; Figure 4A–B and Results on nuclear accumulation. | supports | Salt led to nuclear accumulation of both GFP reporters in cells expressing wild-type or catalytically inactive Hog1. The empty-vector control lacked that response. The localization readout alone cannot establish transcriptional activation. |
| cit2-salt-chip | PMID:22956768 https://pmc.ncbi.nlm.nih.gov/articles/PMC3484105/; Figure 3A–B, CIT2 panels and chromatin immunoprecipitation methods. | supports | After salt addition, Rtg1-HA association with the CIT2 promoter increased in wild type at 10 and 15 minutes. Loss of HOG1 impaired this increase. The early Hog1-HA signal at this promoter was smaller without RTG1. Chromatin recovery does not establish direct contact with DNA. |
| cit2-salt-kinase | PMID:22956768 https://pmc.ncbi.nlm.nih.gov/articles/PMC3484105/; Figure 5A–B, CIT2 promoter and RNA, and plasmid descriptions. | supports | In hog1 deletion cells, wild-type Hog1 restored the early rise in Rtg1-HA occupancy and strong CIT2 induction. With inactive Hog1 KNN the occupancy stayed near baseline and the RNA signal was much weaker. Both assays included an empty-vector comparison. |
| cit2-salt-rtg1tag | PMID:22956768 https://pmc.ncbi.nlm.nih.gov/articles/PMC3484105/; Strains and plasmids, YNN21 and YNN23, Figure 3A. | supports | The investigators tagged the C terminus of Rtg1 with six HA epitopes at its genomic locus in the parental and hog1 deletion backgrounds. They assayed promoter association with an anti-HA antibody. |
| cit2-salt-hogtag | PMID:22956768 https://pmc.ncbi.nlm.nih.gov/articles/PMC3484105/; Strains and plasmids, YCR109 and YCR110, Figure 3B. | supports | The comparison of Hog1 occupancy used a genomic six-HA tag on Hog1 with or without RTG1. Recovery at the promoter varied with the time after stress. |
| cit2-salt-gst | PMID:22956768 https://pmc.ncbi.nlm.nih.gov/articles/PMC3484105/; Plasmids and in vitro phosphorylation methods, Figures 6A and S3A. | supports | The kinase assays used GST fusions expressed in E. coli. The authors activated Hog1 with a constitutively active Pbs2 variant. These purified preparations differ from the cellular reporters. |
| cit2-salt-t60 | DOI:10.1091/mbc.E12-04-0289 https://doi.org/10.1091/mbc.E12-04-0289; Figure S3A, radioactive label and protein stain. | supports | In vitro, activated Hog1 labeled GST-Rtg1. Replacing Thr60 with alanine eliminated the prominent labeled band. The protein stain shows both preparations. |
| cit2-salt-t60rna | DOI:10.1091/mbc.E12-04-0289 https://doi.org/10.1091/mbc.E12-04-0289; Figure S3B–C, mobility and RNA comparisons. | supports | Salt caused a phosphatase-sensitive mobility change in Rtg1-HA. In a separate comparison, Rtg1 T60A retained induction of CIT2 in cells lacking endogenous RTG1. The phosphorylation assay alone cannot make Thr60 essential for this response. |
| cit2-salt-five | PMID:22956768 https://pmc.ncbi.nlm.nih.gov/articles/PMC3484105/; Figure 6A, GST-Rtg3 and GST-Rtg3 5M and corresponding Results text. | supports | Activated Hog1 labeled recombinant Rtg3. Joint substitution of Thr197, Ser222, Ser227, Thr249 and Ser376 with alanine abolished detectable labeling. The combined mutant cannot identify the contribution of each residue. |
| cit2-salt-mobility | PMID:22956768 https://pmc.ncbi.nlm.nih.gov/articles/PMC3484105/; Figure 6B, three panels, and yeast strain descriptions. | supports | The mobility change of Rtg3-HA after salt treatment was sensitive to phosphatase. Inhibition of an analog-sensitive Hog1 prevented the shift. The five-substitution Rtg3 variant also lacked the wild-type shift. |
| cit2-salt-fiveRNA | PMID:22956768 https://pmc.ncbi.nlm.nih.gov/articles/PMC3484105/; Figure 6C, CIT2 and RDN18, 0, 15 and 25 minutes. | supports | In cells lacking endogenous RTG3, the five-alanine variant supported less CIT2 induction than wild-type Rtg3. A signal remained at 15 and 25 minutes. The empty-vector lanes showed little signal. |
| cit2-salt-occupancy | DOI:10.1091/mbc.E12-04-0289 https://doi.org/10.1091/mbc.E12-04-0289; Figure S4, CIT2 panel, anti-HA recovery relative to TEL2. | supports | With the five-alanine Rtg3 variant, tagged Rtg1 still showed increased promoter occupancy after 15 minutes in salt. The authors measured association of Rtg1 with chromatin. They did not measure direct binding of each Rtg3 variant to DNA. |
| cit2-salt-joint | DOI:10.1091/mbc.E12-04-0289 https://doi.org/10.1091/mbc.E12-04-0289; Figure S5, left graph and caption. | supports | At 20 minutes in 0.4 M NaCl, the CIT2 bars are about fourfold for both wild-type factors, 3.5-fold with Rtg1 T60A, twofold with Rtg3 5M and 1.6-fold with both variants. Each comparison uses its own untreated baseline. The bars give no absolute transcript counts. |
| cit2-salt-long | PMID:34576788 https://pmc.ncbi.nlm.nih.gov/articles/PMC8466848/; Strains, qPCR methods, section 3.3 and Figure 5. | supports | In W303-1B grown for five hours in rich glucose medium with 0.8 M NaCl, CIT2 RNA relative to ACT1 rose about sevenfold. The rtg2 deletion showed low values with and without salt. The legend reports the statistical comparison for wild type. |
| cit2-salt-late | PMID:41401048 https://pmc.ncbi.nlm.nih.gov/articles/PMC12751075/; Strains, Figure 2, qPCR methods and Results on citrate synthase expression. | supports | In W303-1B after five hours in 0.8 M NaCl, the authors report about fourfold higher CIT2 RNA and about half as much CIT1 RNA. All three citrate synthase transcripts remained low in the rtg2 deletion. The plot uses untreated wild-type CIT1 as calibrator. |
| cit2-salt-activity | PMID:41401048 https://pmc.ncbi.nlm.nih.gov/articles/PMC12751075/; Figure 3 and citrate synthase assay methods. | supports | The researchers measured total citrate synthase activity in cell extracts after eight hours. They followed the DTNB response at 412 nm with oxaloacetate and acetyl-CoA. This assay does not distinguish the peroxisomal enzyme from the mitochondrial isozymes. |
| cit2-salt-bars | PMID:41401048 https://pmc.ncbi.nlm.nih.gov/articles/PMC12751075/; Figure 3, four activity bars relative to untreated wild type. | supports | With salt the wild-type signal reached about six times its untreated value. The rtg2 deletion started well below untreated wild type and reached roughly the untreated wild-type level with salt. The activity response therefore persisted in the deletion. |
| cit2-salt-pool | PMID:41401048 https://pmc.ncbi.nlm.nih.gov/articles/PMC12751075/; Figure 1A–B and Results on intracellular and extracellular metabolites. | supports | After eight hours with salt, the intracellular citrate signal in wild type roughly doubled while citrate in the medium declined. These measurements distinguish cells from medium. They cannot track citrate from peroxisomes or resolve its direction of transport across an organelle membrane. |
| cit2-salt-small | PMID:7727418 https://pubmed.ncbi.nlm.nih.gov/7727418/; Indexed abstract, enzyme activity and acetate rescue. | supports | The authors report lower mitochondrial citrate synthase activity among several changes in rtg1 and rtg2 null mutants. Overexpressing mitochondrial CS1 restored growth on acetate but left the amino acid requirement. These are neither Cit2 assays nor measurements of Rtg2 W168L. |
| cit2-salt-competition | PMID:27143389 https://doi.org/10.1128/mbio.00520-16; Discussion of the three substitutions in IMS0482 and reference 41. | supports | The authors suggest that Rtg2 W168L could affect competition for mitochondrial acetyl-CoA. The cited study concerns mitochondrial citrate synthase. Growth of the reconstructed strains does not measure CIT2 expression, citrate export or acetylcarnitine transfer. |
| por1-por | UniProtKB:P04840 https://rest.uniprot.org/uniprotkb/P04840.json; genes[0], organism, sequence and uniProtKBCrossReferences[25]. | supports | The reviewed S288C entry links Por1 to YNL055C and SGD S000005000. Its sequence has 283 residues. The gene names include VDAC1. |
| por1-pore | UniProtKB:P04840 https://rest.uniprot.org/uniprotkb/P04840.json; comments[0] and comments[3], location SL-0172. | context_only | Por1 is an outer mitochondrial membrane channel for anions and cations. This annotation does not identify acetylcarnitine as a permeant. |
| por1-map | DOI:10.1038/s41467-017-00359-0 https://pmc-oa-opendata.s3.amazonaws.com/PMC5561175.1/41467_2017_359_MOESM7_ESM.xlsx; Supplementary Data 5, row 653, columns A–B, D–E, G–J and N–Q. | supports | The YNL055C row assigns Por1 to the integral class and the outer membrane. The mean supernatant to pellet ratios after sonication and carbonate extraction were 0.274 and 0.074, respectively. |
| por1-strain | PMID:31655859 https://pmc.ncbi.nlm.nih.gov/articles/PMC11104908/; Methods, strains and growth media. | supports | The por1::KanMX4 strain was derived from BY4742. The authors used minimal medium with 2% glucose at 28 °C and added L-carnitine at 10 mg/mL where indicated. |
| por1-array | PMID:31655859 https://pmc.ncbi.nlm.nih.gov/articles/PMC11104908/; Methods, RNA preparation, expression profiling and real-time PCR. | supports | The authors sampled log-phase cells at OD600 0.4 for one-color microarrays. The PCR panel included CIT1. It did not list CIT2, HNM1, CRC1, CAT2, YAT1 or YAT2. |
| por1-contrast | DOI:10.1007/s00018-019-03342-8 https://doi.org/10.1007/s00018-019-03342-8; Dataset 1, Foglio1, B2, B8–M8 and row 920, probe A_06_P5826. | supports | The expression contrast compares the deletion with wild type. The POR1 probe gave a log2 change of −13.84. Column G records the difference between the normalized mutant and wild-type signals in J and K. The signed fold change in F uses a negative reciprocal for decreases. |
| por1-dna | PMID:31655859 https://pmc.ncbi.nlm.nih.gov/articles/PMC11104908/; Results on mitochondrial DNA and Figure 2a–b. | supports | The COX3 DNA signal in the deletion strain was about 0.2% of wild type. Ectopic POR1 restored it to near the wild-type value. The mitochondrial dye signal also fell in the deletion. These changes complicate attribution of the RNA phenotype to a particular transport step. |
| por1-method | PMID:31655859 https://pmc.ncbi.nlm.nih.gov/articles/PMC11104908/; Methods, oxygen consumption measurements. | supports | A Clark electrode measured oxygen consumption in intact cells. The authors normalized by cell concentration and used 10 µM CCCP for uncoupled respiration. |
| por1-basal | PMID:31655859 https://pmc.ncbi.nlm.nih.gov/articles/PMC11104908/; Figure 2e–f, glucose-grown cells at four densities. | supports | The deletion strain consumed less oxygen than wild type under both basal and uncoupled conditions at all four densities. The plots use oxygen consumption per million cells. |
| por1-recovery | PMID:31655859 https://pmc.ncbi.nlm.nih.gov/articles/PMC11104908/; Figure 4c, rightmost bar pairs for basal and uncoupled respiration. | supports | At 20 million cells per mL, the mutant basal rate rose from about 0.6 to 1.4 with L-carnitine. The uncoupled rate rose from about 0.9 to 2.7. Units are pmol oxygen per second per million cells. The bars summarize three independent experiments. |
| por1-low | PMID:31655859 https://pmc.ncbi.nlm.nih.gov/articles/PMC11104908/; Figure 4c, first bar pair in each panel and significance key. | supports | At two million cells per mL, the basal comparison carries a significance mark. The uncoupled comparison at that density has no mark. The other three densities show marks in both panels. |
| por1-model | PMID:31655859 https://pmc.ncbi.nlm.nih.gov/articles/PMC11104908/; Results on cytosolic pyruvate utilization, text accompanying Figures 4c, S6 and S7. | context_only | The authors propose increased supply of cytosolic acetyl groups to mitochondria. The respiration comparison measured oxygen consumption. It did not follow a labeled ester or test whether the effect requires Crc1. |
| por1-control | DOI:10.1007/s00018-019-03342-8 https://doi.org/10.1007/s00018-019-03342-8; Supplementary Figure S7, final pairs in both panels. MOESM3 DOCX SHA-256 8b958daab7643761cc6b7faaab54522201edec71da1348569ae53c5af1382d9f. | supports | In wild type at 20 million cells per mL, the basal rates with and without carnitine were both near 2 pmol oxygen per second per million cells. The uncoupled rates were both near 3.6. The authors report no effect in wild type. |
| por1-schematic | DOI:10.1007/s00018-019-03342-8 https://doi.org/10.1007/s00018-019-03342-8; Supplementary Figure S6A, four expression labels. MOESM3 DOCX SHA-256 8b958daab7643761cc6b7faaab54522201edec71da1348569ae53c5af1382d9f. | context_only | The map shows decreases for YAT2, YAT1, CRC1 and CAT2 of about 5.9, 17, 10 and 2.7 fold. The drawn positions of the transferases illustrate a model. The microarray provides no measurement of membrane topology or catalytic activity. |
| por1-citrate | DOI:10.1007/s00018-019-03342-8 https://doi.org/10.1007/s00018-019-03342-8; Supplementary Figure S5, lower left peroxisomal branch. MOESM3 DOCX SHA-256 8b958daab7643761cc6b7faaab54522201edec71da1348569ae53c5af1382d9f. | supports | The map shows a 3.79-fold decline in CIT2 RNA. Its arrow for citrate movement is schematic. This comparison did not measure export of citrate. |
| por1-crc1 | DOI:10.1007/s00018-019-03342-8 https://doi.org/10.1007/s00018-019-03342-8; Dataset 1, Foglio1, row 880, probe A_06_P6462, columns B–G and J–M. | supports | The CRC1 probe for YOR100C gave a log2 change of -3.336 in the POR1 deletion relative to wild type. The normalized signal was 9.9% of the wild-type value. |
| por1-cit2 | DOI:10.1007/s00018-019-03342-8 https://doi.org/10.1007/s00018-019-03342-8; Dataset 1, Foglio1, row 1147, probe A_06_P1626, columns B–G and J–M. | supports | The CIT2 probe for YCR005C gave a log2 change of -1.923 in the POR1 deletion relative to wild type. The normalized signal was 26.4% of the wild-type value. |
| por1-yat1 | DOI:10.1007/s00018-019-03342-8 https://doi.org/10.1007/s00018-019-03342-8; Dataset 1, Foglio1, row 2719, probe A_06_P1113, columns B–G and J–M. | supports | The YAT1 probe for YAR035W gave a log2 change of -4.109 in the POR1 deletion relative to wild type. The normalized signal was 5.8% of the wild-type value. |
| por1-cat2 | DOI:10.1007/s00018-019-03342-8 https://doi.org/10.1007/s00018-019-03342-8; Dataset 1, Foglio1, row 2858, probe A_06_P5330, columns B–G and J–M. | supports | The CAT2 probe for YML042W gave a log2 change of -1.451 in the POR1 deletion relative to wild type. The normalized signal was 36.6% of the wild-type value. |
| por1-yat2 | DOI:10.1007/s00018-019-03342-8 https://doi.org/10.1007/s00018-019-03342-8; Dataset 1, Foglio1, row 2915, probe A_06_P2648, columns B–G and J–M. | supports | The YAT2 probe for YER024W gave a log2 change of -2.566 in the POR1 deletion relative to wild type. The normalized signal was 16.9% of the wild-type value. |
| por1-hnm1 | DOI:10.1007/s00018-019-03342-8 https://doi.org/10.1007/s00018-019-03342-8; Dataset 1, Foglio1, row 3632, probe A_06_P3032, columns B–G and J–M. | supports | The HNM1 probe for YGL077C gave a log2 change of 1.265 in the POR1 deletion relative to wild type. The normalized signal was 2.40 times the wild-type value. |
| asa-compound | CHEBI:15365 https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FCHEBI_15365; obo_id, label and synonyms. | context_only | ChEBI identifies acetylsalicylic acid as CHEBI:15365 and lists Aspirin and ASA as synonyms. The identifier denotes the compound added to the medium. |
| asa-strain | PMID:30992471 https://pmc.ncbi.nlm.nih.gov/articles/PMC6468118/; Methods, yeast strains and culture conditions. Table 1, footnote. | supports | EG110 derives from wild-type EG103 by replacement of SOD2 with TRP1. The study compared each strain with its own untreated control after 48 hours in ethanol medium. The treated cultures received 15 mM acetylsalicylic acid. |
| asa-pcr | PMID:30992471 https://pmc.ncbi.nlm.nih.gov/articles/PMC6468118/; Figure 4, white and grey bars, legend and Methods on quantitative PCR. | supports | For CAT2, YAT2, CRC1, CIT2 and AGP2, the PCR panel shows lower RNA with aspirin in EG110 (P &lt; 0.001 for each). The EG103 comparisons are nonsignificant. The authors used GLC7 and SMD2 for normalization and three biological replicates. The figure uses a log2 scale. |
| asa-extract | PMID:30992471 https://pmc.ncbi.nlm.nih.gov/articles/PMC6468118/; Methods, enzyme assays. Table 2, carnitine acetyltransferase row and notes b and e. | supports | With aspirin, mean carnitine acetyltransferase activity fell from 0.20 to 0.14 units per mg in EG110 (P &lt; 0.01). The change from 0.29 to 0.28 in EG103 was nonsignificant. The assay measured CoA acetylation in total extracts. It did not separate enzymes or organelles. |
| asa-citrate | PMID:30992471 https://pmc.ncbi.nlm.nih.gov/articles/PMC6468118/; Methods, enzyme assays. Table 2, citrate synthase row and notes b and f. | supports | The authors assayed citrate synthase in a fraction depleted of mitochondria. Activity fell from 0.37 to 0.17 units per mg in EG110 (P &lt; 0.05). The change from 0.38 to 0.30 in EG103 was nonsignificant. This assay followed CoA release. |
| asa-design | DOI:10.1038/s41598-019-39489-4 https://ftp.ncbi.nlm.nih.gov/geo/series/GSE115nnn/GSE115660/matrix/GSE115660_series_matrix.txt.gz; GSE115660, lines 6, 32–33, 41, 53 and 69. | context_only | The matrix links to PMID:30992471. The twelve columns contain triplicates for treated EG110, untreated EG110, treated EG103 and untreated EG103 in that order. Subtracting the mean untreated log2 signal from the treated mean gives the change within each strain. |
| asa-cat2 | PMID:30992471 https://pmc.ncbi.nlm.nih.gov/articles/PMC6468118/; Table 1, CAT2 row, YML042W, probe 1774377_at and table footnote. | supports | The microarray shows a 2.56-fold decrease in CAT2 RNA with aspirin in EG110 (P &lt; 0.001). In EG103 the reported fold change is 1.04 and nonsignificant. The table uses a minus sign for decreases. Its last column compares the untreated strains. |
| asa-cat2-data | DOI:10.1038/s41598-019-39489-4 https://ftp.ncbi.nlm.nih.gov/geo/series/GSE115nnn/GSE115660/matrix/GSE115660_series_matrix.txt.gz; GSE115660, line 5028, 1774377_at, GSM3186804–GSM3186815. | supports | For CAT2, the mean log2 changes with treatment are −1.353 in EG110 and +0.058 in EG103. EG110 retains about 39% of its untreated signal. Comparing untreated cells instead gives a 1.92-fold lower signal in EG110 than in EG103. Table 1 reports a 1.72-fold decrease for that comparison. |
| asa-yat2 | PMID:30992471 https://pmc.ncbi.nlm.nih.gov/articles/PMC6468118/; Table 1, YAT2 row, YER024W, probe 1771757_at and table footnote. | supports | The microarray shows a 2.68-fold decrease in YAT2 RNA with aspirin in EG110 (P &lt; 0.001). In EG103 the reported fold change is 1.05 and nonsignificant. The table uses a minus sign for decreases. Its last column compares the untreated strains. |
| asa-yat2-data | DOI:10.1038/s41598-019-39489-4 https://ftp.ncbi.nlm.nih.gov/geo/series/GSE115nnn/GSE115660/matrix/GSE115660_series_matrix.txt.gz; GSE115660, line 2464, 1771757_at, GSM3186804–GSM3186815. | supports | For YAT2, the mean log2 changes with treatment are −1.424 in EG110 and +0.070 in EG103. EG110 retains about 37% of its untreated signal. Comparing untreated cells instead gives a 3.18-fold lower signal in EG110 than in EG103. Table 1 reports a 2.69-fold decrease for that comparison. |
| asa-crc1 | PMID:30992471 https://pmc.ncbi.nlm.nih.gov/articles/PMC6468118/; Table 1, CRC1 row, YOR100C, probe 1774778_at and table footnote. | supports | The microarray shows a 4.52-fold decrease in CRC1 RNA with aspirin in EG110 (P &lt; 0.001). In EG103 the reported fold change is 1.04 and nonsignificant. The table uses a minus sign for decreases. Its last column compares the untreated strains. |
| asa-crc1-data | DOI:10.1038/s41598-019-39489-4 https://ftp.ncbi.nlm.nih.gov/geo/series/GSE115nnn/GSE115660/matrix/GSE115660_series_matrix.txt.gz; GSE115660, line 5423, 1774778_at, GSM3186804–GSM3186815. | supports | For CRC1, the mean log2 changes with treatment are −2.177 in EG110 and +0.063 in EG103. EG110 retains about 22% of its untreated signal. Comparing untreated cells instead gives a 1.72-fold lower signal in EG110 than in EG103. Table 1 reports a 1.62-fold decrease for that comparison. |
| asa-cit2 | PMID:30992471 https://pmc.ncbi.nlm.nih.gov/articles/PMC6468118/; Table 1, CIT2 row, YCR005C, probe 1773515_at and table footnote. | supports | The microarray shows a 1.72-fold decrease in CIT2 RNA with aspirin in EG110 (P &lt; 0.001). In EG103 the reported fold change is 1.01 and nonsignificant. The table uses a minus sign for decreases. Its last column compares the untreated strains. |
| asa-cit2-data | DOI:10.1038/s41598-019-39489-4 https://ftp.ncbi.nlm.nih.gov/geo/series/GSE115nnn/GSE115660/matrix/GSE115660_series_matrix.txt.gz; GSE115660, line 4188, 1773515_at, GSM3186804–GSM3186815. | supports | For CIT2, the mean log2 changes with treatment are −0.784 in EG110 and +0.018 in EG103. EG110 retains about 58% of its untreated signal. Comparing untreated cells instead gives a 1.09-fold lower signal in EG110 than in EG103. Table 1 reports a 1.23-fold decrease for that comparison. |
| asa-agp2 | PMID:30992471 https://pmc.ncbi.nlm.nih.gov/articles/PMC6468118/; Table 1, AGP2 row, YBR132C, probe 1773859_at and table footnote. | supports | The microarray shows a 1.91-fold decrease in AGP2 RNA with aspirin in EG110 (P &lt; 0.001). In EG103 the reported fold change is −1.01 and nonsignificant. The table uses a minus sign for decreases. Its last column compares the untreated strains. |
| asa-agp2-data | DOI:10.1038/s41598-019-39489-4 https://ftp.ncbi.nlm.nih.gov/geo/series/GSE115nnn/GSE115660/matrix/GSE115660_series_matrix.txt.gz; GSE115660, line 4525, 1773859_at, GSM3186804–GSM3186815. | supports | For AGP2, the mean log2 changes with treatment are −0.934 in EG110 and −0.021 in EG103. EG110 retains about 52% of its untreated signal. Comparing untreated cells instead gives a 1.88-fold lower signal in EG110 than in EG103. Table 1 reports a 1.80-fold decrease for that comparison. |
| shuttle-ims-design | PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/; PMC12317151, Results Par16–Par17, Figures 1B–J and EV1, and Methods Par50. | supports | In isolated yeast mitochondria, the authors compared APEX probes in the matrix and intermembrane space with a control lacking the probe. Split GFP and protease protection checked probe targeting. The authors captured labeled proteins before digestion. Inner membrane proteins can favor either probe. |
| shuttle-ims-stress | PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/; PMC12317151, Results Par19, Figures 2E–F and EV3, and Discussion Par31. | supports | The authors report that some matrix proteins accumulate in the intermembrane space when cells lack Atp6 or the ATP synthase assembly factor Atp23. They examined the import of ribosomal protein Mrp17 in detail. The probe comparisons alone do not demonstrate that carnitine shuttle proteins follow the same route. |
| shuttle-ims-key | DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx; Dataset EV1, Description, rows 3–4, 12–14 and 18–29. See also PMC12317151, Methods Par54. | supports | MR10 lacks ATP6 and is compared with MR6. The atp23 deletion has a separate WT comparison. Su9 marks the matrix probe, IMS the intermembrane space probe. The difference in mean log2 signal is reported in the order given on each sheet. The paper describes adjustment for multiple testing. |
| shuttle-ims-direct | PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/; Data availability, PRIDE PXD057245, txt.zip, txt/summary.txt, Experiment and Raw file, and txt/parameters.txt, Match between runs. | supports | Series S1 compares atp23 with its wild type. S2 compares atp6 with its wild type. Each series has four runs per strain and probe condition. Matching was enabled. Counts of direct peptide identifications below use only the By MS/MS entries. |
| shuttle-ims-capture | PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/; Results Par17, Methods Par50 and Par54, and PRIDE PXD057245, txt/parameters.txt. | supports | The assay recovered proteins on streptavidin beads before digestion. A peptide can identify a captured protein without marking an exposed segment. The processed protein intensities used for comparisons are distinct from counts of runs with tandem spectra. |
| shuttle-ims-yat1 | PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/; PRIDE PXD057245, txt/proteinGroups.txt line 1650, id 1648. In txt/peptides.txt see IDs 6003, 14085, 23332, 25184, 26924 and 27489, Identification type columns. | supports | Six unique peptides identify P80235. Wild-type intermembrane space runs yielded 1, 1, 1 and 2 direct assignments in S1 and 1, 1, 2 and 3 in S2. No wild-type matrix run had a direct assignment. One mock run, S2_WT_2, yielded residues 510–521. None of the 24 mutant runs had a direct Yat1 assignment. |
| shuttle-ims-yat1pep | PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/; PRIDE PXD057245, txt/peptides.txt, group 1648, PEP, Start position, End position and Identification type. See IDs 14085, 23332, 26924 and 27489. | supports | Restricting this comparison to peptides with a reported posterior error probability at most 0.01 retains Yat1 in six of eight wild-type intermembrane space runs and one mock run. The assignment at residues 23–30 in three probe runs has a probability of 0.027392 and falls outside this sensitivity check. |
| shuttle-ims-s288c | UniProtKB:P80235 https://rest.uniprot.org/uniprotkb/P80235.json; #/sequence/value, residues 23–30, 38–54, 357–371, 413–427, 510–521 and 631–637. Compare PRIDE PXD057245, peptide group 1648. | supports | All six assigned sequences match S288C Yat1. The peptide at residues 23–30 contains Pro25. The two intervals with the strongest intermembrane space peptide scores, 38–54 and 357–371, are shared with the DL-1 sequence. |
| shuttle-ims-dl1 | NCBIProtein:CAA52647.1 https://www.ncbi.nlm.nih.gov/protein/CAA52647.1; ORIGIN, residues 23–30 of the 688-residue DL-1 protein. Compare the six P80235 assignments in PXD057245, peptide group 1648. | supports | DL-1 Yat1 has Thr25. Five of the six assigned Yat1 peptides occur in both reference proteins. The assignment spanning residue 25 is insufficient to establish the full sequence of the protein in either experimental background. |
| shuttle-ims-yat1signal | DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx; Dataset EV1, Normalized signal sum row 1113 (P80235, YAR035W), columns A–AZ. Compare the pairwise result sheets and Methods Par54. | supports | Yat1 has numeric signals in three of four WT and two of four MR6 intermembrane space samples. The other conditions lack numeric values for this row. The pairwise sheets give no Yat1 comparison. Missing entries cannot establish a loss of protein in mutants. |
| shuttle-ims-yat2 | PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/; PRIDE PXD057245, txt/proteinGroups.txt line 1170, id 1168. In txt/peptides.txt see IDs 4745, 16228, 19199, 21990, 26663 and 29791, Identification type and PEP. | supports | Six unique peptides identify P40017. Wild-type intermembrane space runs yielded direct assignments in two of four S1 and three of four S2 samples. The same five samples retain evidence at a peptide posterior error probability cutoff of 0.01. Wild-type matrix and mock samples yielded no direct identification. |
| shuttle-ims-yat2mut | PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/; PRIDE PXD057245, txt/peptides.txt, group 1168, IDs 16228, 21990 and 29791. See txt/summary.txt for S1_atp23 and S2_atp6. | supports | A single Yat2 peptide, residues 793–806, accounts for the direct matrix identifications in one atp23 and two atp6 runs. That peptide also occurred in one atp6 intermembrane space run. Two other peptides accounted for two more intermembrane space detections in atp6 samples. |
| shuttle-ims-yat2seq | UniProtKB:P40017 https://rest.uniprot.org/uniprotkb/P40017.json; #/sequence/value, residues 84–91, 110–118, 119–137, 138–147, 782–792 and 793–806. Compare PRIDE PXD057245, group 1168. | supports | All six sequences match S288C Yat2. None occurs in S288C Cat2 or Yat1 even when leucine and isoleucine are treated as equivalent. Recovery of the segment near the C terminus does not establish the orientation of that end. |
| shuttle-ims-yat2signal | DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx; Dataset EV1, Normalized signal sum row 797 (P40017, YER024W), columns A–AZ. Compare the pairwise result sheets and Methods Par54. | supports | Yat2 has numeric signals in two of four wild-type intermembrane space samples in each series and no other samples. There is no Yat2 pairwise estimate. Direct identifications in mutant samples did not yield a quantitative comparison. |
| shuttle-ims-mdm | PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/; PRIDE PXD057245, txt/proteinGroups.txt line 419 (P18409), txt/peptides.txt, unique Mdm10 peptides, Identification type columns. | supports | All eight wild-type intermembrane space runs yielded direct Mdm10 identifications. None of the eight wild-type matrix or eight mock samples did. Thus an established outer membrane protein can give a pattern like that of Yat1. |
| shuttle-ims-por | DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx; Dataset EV1, Normalized signal sum row 72 (P04840), MR6 IMS - MR6 Su9 row 451 and MR6 Matrix - MR6 mock row 409, A–G. | supports | For Por1 the intermembrane space minus matrix log2 difference was 1.51. The matrix minus mock estimate was −0.03. This outer membrane channel favors the intermembrane space probe even though the matrix preparation also contains Por1. |
| shuttle-ims-crc | DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx; Dataset EV1, Normalized signal sum row 1394 (Q12289), MR6 IMS - MR6 Su9 row 428 and MR6 Matrix - MR6 mock row 393, A–G. | supports | Crc1 favored the intermembrane space probe over the matrix probe in MR6 by 2.72 log2 units. Matrix minus mock was −0.40 with an adjusted P value of 0.53. Both inner membrane Crc1 and outer membrane Por1 favor the same probe. |
| shuttle-ims-crcmut | DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx; Dataset EV1, MR10 IMS - MR6 IMS row 128, MR10 mock - MR6 mock row 10, atp23 IMS - WT IMS row 336 and atp23 mock - WT mock row 26. | supports | Without Atp6, Crc1 signals fell by 4.00 log2 units in intermembrane space samples and 4.02 in mock samples. Without Atp23, the decreases were 1.64 and 2.11. The parallel changes in controls preclude a simple interpretation as movement away from the probe. |
| shuttle-ims-cat | DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx; Dataset EV1, Normalized signal sum row 504 (P32796), MR6 IMS - MR6 Su9 row 42 and MR6 Matrix - MR6 mock row 37. Compare Pda1 in rows 270 and 73 of those contrast sheets. | supports | In MR6, Cat2 favored the matrix probe over the intermembrane space probe by 5.00 log2 units and over mock by 5.48. The corresponding Pda1 differences were 4.54 and 6.20. These measurements support proximity to the matrix without distinguishing soluble from membrane-bound Cat2. |
| shuttle-ims-catmut | DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx; Dataset EV1, MR10 IMS - MR6 IMS row 118, MR10 Matrix - MR6 Matrix row 65, atp23 IMS - WT IMS row 95 and atp23 Matrix - WT Matrix row 607. | supports | Cat2 intermembrane space signals rose by 2.43 and 2.44 log2 units without Atp6 and Atp23, respectively. Matrix changes were −1.47 and +0.11. The latter comparison had an adjusted P value of 0.76. Increased intermembrane space recovery need not imply a corresponding loss from the matrix. |
| shuttle-ims-catpep | PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/; PRIDE PXD057245, txt/proteinGroups.txt line 747 (P32796), txt/peptides.txt group 745 and txt/summary.txt. | supports | All 59 unique Cat2 peptides mapped to P32796. Each wild-type matrix run yielded 30–45 direct peptide identifications. The intermembrane space runs yielded 3–19 in wild type, 26–33 without Atp23 and 21–26 without Atp6. Some mock samples also contained Cat2. |
| shuttle-ims-proteinGroups | PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245; txt.zip, txt/proteinGroups.txt lines 154, 396, 419, 747, 1170, 1650 and 2075. See Protein IDs, Unique peptides and Peptide IDs. | supports | The seven groups identify Por1, Pda1, Mdm10, Cat2, Yat2, Yat1 and Crc1. Each group contains one accession. Coverage was 10.8% for Yat1 and 7.7% for Yat2. These percentages describe the combined search. |
| shuttle-ims-peptides | PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245; txt.zip, txt/peptides.txt, groups 152, 394, 417, 745, 1168, 1648 and 2073. See Sequence, Start position, End position, PEP and Identification type. | supports | All 215 assigned peptide intervals matched the corresponding reviewed sequences. I checked which runs had direct spectra and repeated the Yat1 and Yat2 counts after restricting to peptides with posterior error probability at most 0.01. I used the peptide value across runs. It is not an individual spectrum score. |
| shuttle-ims-summary | PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245; txt.zip, txt/summary.txt, lines 2–49, Raw file and Experiment. Wild-type samples occupy lines 14–25 and 38–49. | supports | Each of the two series has its own wild type. Each background has four matrix, four intermembrane space and four no-probe runs. Counts across the two series preserve that distinction. |
| shuttle-ims-parameters | PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245; txt.zip, txt/parameters.txt, Match between runs. | supports | Matching was enabled. A transferred match can produce evidence in another run without a new tandem spectrum. I counted only direct identifications and evaluated quantitative intensity values separately. |
| cat2-termini-identity | UniProtKB:P32796 https://rest.uniprot.org/uniprotkb/P32796.json; genes, SGD cross-reference 18, sequence.value and VSP_018690 | supports | P32796 links YML042W to SGD:S000004506. The 670-residue sequence begins with Met1 and has its next methionine at 23. P32796-2 lacks residues 1–22. The mitochondrial chain start is unspecified. The final six residues are KRKAKL. |
| cat2-termini-trunc | PMID:7628448 https://www.embopress.org/doi/pdf/10.1002/j.1460-2075.1995.tb07353.x; Elgersma et al., p. 3474, Results before Table II discussion. See also p. 3477, Discussion on the second methionine | supports | The 66-base deletion places the second in-frame AUG at the beginning of the coding sequence. The paper calls this methionine residue 24. The deletion removes 22 codons, which places the next residue at position 23 in the current sequence. |
| cat2-termini-design | PMID:7628448 https://www.embopress.org/doi/pdf/10.1002/j.1460-2075.1995.tb07353.x; Results, pp. 3473–3475, Table I and Figures 2 and 3 | supports | In oleate-grown Δycat cells, all four constructs used the CTA1 promoter. The gradient separates the peroxisomal 3-HAD marker from mitochondrial succinate dehydrogenase. The bars report the distribution of transferase activity. The caption gives the fraction of activity recovered with organelles. |
| cat2-termini-intact | PMID:7628448 https://www.embopress.org/doi/pdf/10.1002/j.1460-2075.1995.tb07353.x; Table I, CTA1-CAT-WT. Figure 3B and caption, p. 3475 | supports | With the full coding sequence, total activity was 1,280 nmol/min/mg. The organellar fraction contained 90% of activity. The highest bar is in fraction 15 with the mitochondrial marker. The same coding sequence under a different promoter need not give this distribution. |
| cat2-termini-dc | PMID:7628448 https://www.embopress.org/doi/pdf/10.1002/j.1460-2075.1995.tb07353.x; Table I, CTA1-CAT-ΔC. Figure 3A and caption. Results, p. 3474, column 1 | supports | Deleting the terminal AKL exposed Lys–Arg–Lys. Total activity was 1,150 nmol/min/mg. The organellar fraction contained 90% of activity. The highest bar is in fraction 16, in the mitochondrial peak. |
| cat2-termini-dn | PMID:7628448 https://www.embopress.org/doi/pdf/10.1002/j.1460-2075.1995.tb07353.x; Table I, CTA1-ΔN-CAT. Figure 3C and caption. Results, p. 3474, column 1 | supports | The N-terminal deletion retained AKL. Total activity was 3,910 nmol/min/mg. The organellar fraction contained 70% of activity. The principal peak in fractions 5–6 followed the peroxisomal marker. |
| cat2-termini-both | PMID:7628448 https://www.embopress.org/doi/pdf/10.1002/j.1460-2075.1995.tb07353.x; Table I, CTA1-ΔN-CAT-ΔC. Table II, Δycat. Figure 3D and caption | supports | The double deletion retained 3,350 nmol/min/mg. In Figure 3D the activity peaked near fraction 5, and the organellar fraction contained 60% of total activity. Table II gives a range of 40–60% for the same construct in the deletion background. |
| cat2-termini-mass | PMID:8420957 https://web.archive.org/web/20200324232312id_/https://www.jbc.org/content/268/3/1824.full.pdf; Kispál et al., p. 1828, Discussion comparing the open reading frame and the isolated enzyme | supports | The predicted mass was 77.3 kDa and the isolated protein migrated at about 65 kDa. The authors proposed processing and explicitly cautioned that mobility could not locate the mature N terminus. |
| cat2-termini-ends | DOI:10.1016/j.cell.2009.07.045 https://ars.els-cdn.com/content/image/1-s2.0-S0092867409010320-mmc2.xls; Table S1, YML042W, rows 1136–1139, Start, End, Times identified, Mascot Score, Threshold, Enzyme and Exp. run | supports | In YPH499 mitochondria the Lys13 and Met23 peptides were each identified once. The Lys13 score equaled the listed threshold of 23. The Met23 score was 52 against 26. The V8 peptide spanning Ser31–Glu45 had four identifications in preparation 2 and one in preparation 5. |
| cat2-termini-list | PMID:19837041 https://ars.els-cdn.com/content/image/1-s2.0-S0092867409010320-mmc4.xls; Table S3, row 377, YML042W. Supplemental Experimental Procedures, Data Processing, p. 10 | supports | The master table retains Ser31 for Cat2 and lists positions 17 and 22 as predictions. It assigns Cat2 to the inner membrane but provides no test of attachment. Five identifications fall short of the separate ten-identification reference criterion. |
| cat2-termini-bounds | UniProtKB:P32796 https://rest.uniprot.org/uniprotkb/P32796.json; sequence.value, residues 8–45. Compare Table S1 of Vögtle et al. and PRIDE PXD057245 | supports | Residues 8–20 precede Met23. The peptide spanning 22–34 contains Ala22 and crosses both Met23 and Ser31. It cannot derive from either a chain starting at Met23 or one starting at Ser31. A peptide beginning at Ser31 cannot identify the original translation start. |
| cat2-termini-partner | DOI:10.1016/j.cell.2009.07.045 https://ars.els-cdn.com/content/image/1-s2.0-S0092867409010320-mmc2.xls; Table S1, YLL041C, rows 1024–1033. Compare Table S3, rows 340–345 | supports | The two most frequent Sdh2 N termini were Ala20 and Met19 with 83 and 51 identifications. Both exclude Lys17. A separate peptide covering residues 2–7 occurs three times. It cannot establish which N terminus belonged to the cross-linked molecule. |
| cat2-termini-pair | DOI:10.1074/mcp.RA120.002028 https://pmc-oa-opendata.s3.amazonaws.com/PMC7338081.1/159397_1_supp_517733_q93g1m.zip; Supplemental Table 3, B_Glycerol_qual_filtered, rows 14427 and 14451, scans 3354 and 3465. B2_Pivot_Gly_filtered, row 464 | supports | Both spectra pair Cat2 Lys70 with Lys17 at the beginning of the Sdh2 peptide spanning residues 17–32. This Sdh2 molecule retained a residue missing from chains beginning at Met19 or Ala20. The cross-link alone cannot assign the processing state of Cat2. |
| cat2-termini-count | PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/; PRIDE PXD057245, txt/evidence.txt, Peptide ID, Experiment, MS/MS count and Type. Compare txt/peptides.txt group 745, especially ID 10040 in S2_atp6_IMS_3 | supports | Requiring at least one recorded spectrum per peptide and run removes 18 Cat2 assignments flagged By MS/MS in the peptide summary. In the atp6 intermembrane space runs this gives 23, 21, 25 and 25 distinct sequences. ID 10040 has a match entry with zero spectra in run 3. |
| cat2-termini-normal | PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/; PXD057245, txt/evidence.txt, Cat2 group 745, S1_WT_MATRIX and S2_WT_MATRIX. Compare sequence positions in txt/peptides.txt | supports | With a positive MS/MS count the four wild-type matrix runs yielded 31, 30, 32 and 38 Cat2 sequences in S1 and 40, 40, 45 and 43 in S2. Every sequence begins at residue 35 or later. These runs cannot distinguish retention of the targeting segment. |
| cat2-termini-early | PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/; PXD057245, txt/evidence.txt ID 483400 and txt/peptides.txt ID 26119. S1_atp23_IMS_4, scan 29497 | supports | One spectrum assigned Cat2 residues 8–20 in an atp23 intermembrane space sample. The posterior error probability was 0.0054823. This segment is upstream of the alternative start. Protein capture preceded digestion, so the peptide does not locate the probe label. |
| cat2-termini-span | PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/; PXD057245, txt/evidence.txt ID 26741 and txt/peptides.txt ID 1402. S2_atp6_IMS_2, scan 14486 | supports | One spectrum assigned residues 22–34 to Cat2 in an atp6 intermembrane space sample. Its posterior error probability was 0.044029. Requiring a value at most 0.01 removes this assignment. The result is tentative evidence of retention across both proposed boundaries. |
| cat2-termini-filter | PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/; PRIDE PXD057245, txt/parameters.txt lines 28 and 39. Compare txt/evidence.txt, Type, MS/MS count and PEP with txt/peptides.txt, Identification type and PEP | supports | The search enabled matching between runs and second peptides. For a sensitivity check, I counted a run only when at least one evidence row had a positive MS/MS count and a posterior error probability at most 0.01. I then checked the effect of excluding MULTI-SECPEP rows. These are additional filters. |
| cat2-termini-yat1 | PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/; PXD057245, txt/evidence.txt, Yat1 group 1648, especially IDs 500019–500024 and 431928. Compare txt/peptides.txt ID 26924 | supports | Five of eight wild-type intermembrane space runs and one mock retain Yat1 under the individual evidence filter. The peptide-level filter retains six probe runs. For peptide 26924, the summary probability is below 0.000001, but the only assignment in S1_WT_IMS_2 has probability 0.010016. |
| cat2-termini-allele | PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/; PXD057245, txt/evidence.txt IDs 510260–510263, peptide 27489. S1_WT_IMS_3 and 4 and S2_WT_IMS_2 and 3 | supports | The Yat1 peptide VEPLQDER has three spectrum assignments with probabilities 0.027392, 0.041425 and 0.028923. A fourth entry is a match without a spectrum. None passes the individual 0.01 filter, so this comparison cannot securely distinguish the reference from the alternative DL1 sequence. |
| cat2-termini-yat2 | PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/; PXD057245, txt/evidence.txt, Yat2 group 1168, especially ID 494429 in S2_WT_IMS_1, and IDs 358354–358360 | supports | Five wild-type intermembrane space samples retain Yat2 at the individual 0.01 cutoff. Four remain when second peptide assignments are excluded. The fifth relies on scan 9929 with type MULTI-SECPEP and probability 0.0034751. |
| cat2-termini-mut | PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/; PXD057245, txt/evidence.txt IDs 553709–553713. Compare txt/peptides.txt ID 29791, Yat2 residues 793–806 | supports | The probability of 0.00038641 belongs to an atp6 intermembrane space run. The three mutant matrix spectra for the same peptide are MULTI-SECPEP assignments with probabilities 0.033159, 0.031267 and 0.070252. The additional matrix match has zero spectra. No mutant matrix assignment passes the individual 0.01 cutoff. |
| cat2-termini-mito-methods | PMID:19837041 https://ars.els-cdn.com/content/image/1-s2.0-S0092867409010320-mmc1.pdf; Supplemental Experimental Procedures, mmc1.pdf, mitochondrial preparations and N-terminal peptide selection. | context_only | The study used six YPH499 mitochondrial preparations. The more stringent reference set required at least ten identifications. This distinction matters for the five observations of the Ser31 peptide. |
| cat2-termini-pride-evidence | PRIDE:PXD057245 https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/05/PXD057245/txt.zip; txt.zip, bytes 581131674 through 634561722 inclusive. The snapshot digest covers the compressed txt/evidence.txt member with its local header. The extracted member has SHA-256 384c00e5924a36328cb77ad4dfd2d72be5f579ea1efe6cb75bd067b7fd2ca68f and CRC32 dd9638cf. | context_only | The table has 569,519 evidence rows. I reconciled the evidence identifiers, experiment names and raw files for 71 Cat2, Yat1 and Yat2 peptides. The individual rows distinguish spectra, secondary assignments and matches without a counted spectrum. |
| pex14-cit2-id | UniProtKB:P53112 https://www.uniprot.org/uniprotkb/P53112/entry; #/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/27 and #/sequence. | supports | The reviewed S288C protein at YGL153W links to SGD S000003121. Its 341 residues include serines at positions 266 and 268. |
| pex14-cit2-mem | UniProtKB:P53112 https://www.uniprot.org/uniprotkb/P53112/entry; #/comments/3/subcellularLocations/0 and #/comments/7, caution. | supports | The entry places Pex14 at the peroxisomal membrane and flags the change from a peripheral to an integral membrane interpretation. Both interpretations agree on the membrane. |
| pex14-cit2-early | PMID:9094717 https://pubmed.ncbi.nlm.nih.gov/9094717/; /resultList/result/0/abstractText, membrane localization and import receptors. | supports | The study places yeast Pex14 at the peroxisomal membrane and reports interactions with both import receptors. Its description of outer-face attachment predates the later structural work. |
| pex14-cit2-dock | PMID:33323485 https://pubmed.ncbi.nlm.nih.gov/33323485/; /resultList/result/0/abstractText, membrane association and subunit composition. | supports | The authors describe a yeast receptor docking complex in a lipid bilayer with three copies of Pex14 and one of Pex17. This preparation does not identify a pathway for acetylcarnitine. |
| pex14-cit2-allele | PMID:33042991 https://pmc.ncbi.nlm.nih.gov/articles/PMC7522779/; Materials and Methods, yeast strains and genomic manipulations. Table S1, SC468 and SC502–SC504. | supports | The authors tagged Pex14 at its C terminus with a TEV cleavage site and protein A. Table S1 lists GFP-Cit2 strains carrying the deletion and the tagged wild-type, S266A and S266D alleles, respectively. |
| pex14-cit2-sites | PMID:33042991 https://pmc.ncbi.nlm.nih.gov/articles/PMC7522779/; Table 1, S266. Table S4, Pex14p in vivo Phosphosites, rows 33–49 and 95, columns B–I. | supports | Five trypsin and twelve Asp-N entries assign a single phosphate to Ser266. The modified sequences map to P53112. A separate Asp-N entry assigns phosphate to both Ser266 and Ser268. These entries do not measure the fraction of Pex14 phosphorylated in a cell. |
| pex14-cit2-screen | PMID:33042991 https://pmc.ncbi.nlm.nih.gov/articles/PMC7522779/; Results, Figure 5A–C and accompanying screen of 23 proteins. See Figure S4. | supports | The authors examined N-terminal GFP fusions under the constitutive SpNOP1 promoter in glucose. They compared wild-type Pex14 with S266A and S266D using Pex3 fused to mCherry as a peroxisomal marker. |
| pex14-cit2-cat | PMID:33042991 https://pmc.ncbi.nlm.nih.gov/articles/PMC7522779/; Figure S4, Image_4.pdf, upper left group, Cat2p, Pex3p and Merge columns, all three rows. | supports | GFP-Cat2 puncta overlap the Pex3 marker in each of the wild-type, S266A and S266D panels. The images do not quantify the fraction of Cat2 imported or the distribution of untagged Cat2. |
| pex14-cit2-glucose | PMID:33042991 https://pmc.ncbi.nlm.nih.gov/articles/PMC7522779/; Figure 5C, GFP-Cit2p, Pex3p-mCherry and merged images. Compare Figure 5A and B. | supports | GFP-Cit2 puncta coincide with the red peroxisome marker. More diffuse signal is visible with S266D. In the Aat2 comparison both substitutions increased the diffuse signal. The Mdh3 pattern changed little. |
| pex14-cit2-oleate | PMID:33042991 https://pmc.ncbi.nlm.nih.gov/articles/PMC7522779/; Figure 5D and E, native-promoter GFP-Cit2p, 16 h after transfer to oleic acid. | supports | Puncta persist with S266D alongside a stronger diffuse signal. The deletion control shows diffuse GFP. Cytosolic fluorescence was higher with S266D than with wild type or S266A. The comparison between wild type and S266A gave P = 0.886. |
| pex14-cit2-cells | PMID:33042991 https://pmc.ncbi.nlm.nih.gov/articles/PMC7522779/; Materials and Methods, cytosolic fluorescence quantification. Figure 5E, cell counts and comparisons. | supports | The authors used a low quantile of cellular intensity to estimate cytosolic GFP. They scored 73 wild-type, 69 S266A and 174 S266D cells. The two comparisons with S266D gave P = 1.75 × 10⁻³⁹ and 1.33 × 10⁻¹⁹. Cell counts do not specify independent culture counts. |
| pex14-cit2-pellet | PMID:33042991 https://pmc.ncbi.nlm.nih.gov/articles/PMC7522779/; Figure 5F, GFP-Cit2p row, organellar pellet lanes 3, 6, 9 and 12 and matching postnuclear inputs. | supports | The GFP-Cit2 pellet signals relative to their own postnuclear inputs were 0.46 for wild type, 0.00 for the deletion, 0.44 for S266A and 0.03 for S266D. These are relative band intensities. The measured fractions need not sum to one. |
| pex14-cit2-supernatant | PMID:33042991 https://pmc.ncbi.nlm.nih.gov/articles/PMC7522779/; Figure 5F, GFP-Cit2p row, lanes 1–12. Compare Pgk1p and Por1p. | supports | The cytosolic supernatant retained GFP-Cit2 in all four backgrounds. Relative signals were 0.68 in wild type, 0.61 in the deletion, 0.44 in S266A and 0.62 in S266D. The S266D pellet lost signal without an increase over wild type in the normalized supernatant band. |
| pex14-cit2-control | PMID:33042991 https://pmc.ncbi.nlm.nih.gov/articles/PMC7522779/; Figure 5F, Cta1p row and Figure S5A–C, Image_5.pdf, expression and Mdh3 controls. | supports | Cta1 gave a relative pellet signal of 0.76 with S266D and 0.01 in the deletion. Whole-cell blots detected both tagged proteins in the S266D strain. The Mdh3 reporter showed no significant cytosolic shift between wild type and S266D (P = 0.192). |
| pex14-cit2-growth | PMID:33042991 https://pmc.ncbi.nlm.nih.gov/articles/PMC7522779/; Figure 3B, glucose and oleic acid curves and 96 h bars, three replicates. | supports | With oleate, mean optical density at 96 h was about 4.6 for wild type, 4.2 for S266A and 2.5 for S266D. The deletion stayed near baseline. The glucose curves were similar. Optical density does not measure acetate or ester transport. |
| pex14-cit2-ethanol | PMID:33042991 https://pmc.ncbi.nlm.nih.gov/articles/PMC7522779/; Figure S7, Image_7.pdf, ethanol time course and caption. Compare the Results paragraph before Figure 6. | supports | With ethanol, the wild-type and S266D curves rise together to an optical density near 10. The S266A curve ends near 5. The text cites S6 for ethanol, but the plot and caption are in S7. |
| pex14-cit2-extra | PMID:33042991 https://pmc.ncbi.nlm.nih.gov/articles/PMC7522779/; Figure S6, Image_6.pdf, whole-cell Cit2 iBAQ intensities and caption. Compare Results before Figure 6. | supports | In wild-type yeast on oleate, extra CIT2 raised Cit2 intensity from 5.8 × 10⁵ to 2.7 × 10⁶, about 4.7-fold. Figure S6 measures protein abundance despite the S7 citation in the text. It gives no abundance ratio for S266D. |
| pex14-cit2-rescue | PMID:33042991 https://pmc.ncbi.nlm.nih.gov/articles/PMC7522779/; Results before Figure 6, TEF2 promoter. Figure 6, 96 h time point, paired two-sided test. Compare Figure 3B. | supports | With extra CIT2, the S266D strain reached an optical density near 3.2 on oleate and the wild type reached about 3.8. Their comparison gave P = 0.192 with three replicates. The deletion remained near baseline. This comparison does not establish equal growth or restored import. |
| pex14-cit2-pull | PMID:33042991 https://pmc.ncbi.nlm.nih.gov/articles/PMC7522779/; Figure 4A and B, sample preparation and legend. Compare Table S5, Proteins (all). | supports | The authors isolated tagged Pex14 complexes from solubilized membranes after 16 h in oleic acid medium. Table S5 lists two samples for each tagged allele. The protein list alone does not establish enrichment over the untagged control or direct binding. |
| pex14-cit2-complex | DOI:10.3389/fcell.2020.549451 https://pmc-oa-opendata.s3.amazonaws.com/PMC7522779.1/Table_5.xlsx; Table_5.xlsx, iBAQ values, rows 4, 10 and 13, columns D–F. Compare Figure 4B. | supports | With Pex14 set to 100, Pex13 averaged 10.8, 7.3 and 8.3 in wild type, S266A and S266D. Pex5 averaged 3.2, 3.6 and 2.7. Both proteins remained detectable with S266D. The ratios do not identify the step limiting Cit2 import. |
| pex14-cit2-cat2 | DOI:10.3389/fcell.2020.549451 https://pmc-oa-opendata.s3.amazonaws.com/PMC7522779.1/Table_5.xlsx; Table_5.xlsx, Proteins (all), row 2054, columns C–E, W–AH and AU–AZ. | supports | CAT2 at YML042W matches SGD S000004506. All six samples list MS/MS identification with 28 to 36 unique peptides per sample. These counts refer to the protein group and do not establish a specific interaction with Pex14. |
| pex14-cit2-cit2 | DOI:10.3389/fcell.2020.549451 https://pmc-oa-opendata.s3.amazonaws.com/PMC7522779.1/Table_5.xlsx; Table_5.xlsx, Proteins (all), row 292, columns C–E, W–AH and AU–AZ. | supports | CIT2 at YCR005C matches SGD S000000598. All six samples list MS/MS identification with 12 to 17 unique peptides per sample. These counts refer to the protein group and do not establish a specific interaction with Pex14. |
| pex14-cit2-yat1 | DOI:10.3389/fcell.2020.549451 https://pmc-oa-opendata.s3.amazonaws.com/PMC7522779.1/Table_5.xlsx; Table_5.xlsx, Proteins (all), row 58, columns C–E, W–AH and AU–AZ. | supports | YAT1 at YAR035W matches SGD S000000080. All six samples list MS/MS identification with 11 to 13 unique peptides per sample. These counts refer to the protein group and do not establish a specific interaction with Pex14. |
| pex14-cit2-yat2 | DOI:10.3389/fcell.2020.549451 https://pmc-oa-opendata.s3.amazonaws.com/PMC7522779.1/Table_5.xlsx; Table_5.xlsx, Proteins (all), row 765, columns C–E, W–AH and AU–AZ. | supports | YAT2 at YER024W matches SGD S000000826. All six samples list MS/MS identification with 8 to 14 unique peptides per sample. These counts refer to the protein group and do not establish a specific interaction with Pex14. |
| pex14-cit2-fig3 | PMID:33042991 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f26f/7522779/5f30511a014f/fcell-08-549451-g003.jpg; Figure 3B, glucose and oleate growth curves and endpoints. | context_only | After 96 hours on oleate, S266D reached an optical density near 2.5 and wild type reached about 4.6. Glucose growth was similar across the strains. |
| pex14-cit2-fig4 | PMID:33042991 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f26f/7522779/0470ffbfce78/fcell-08-549451-g004.jpg; Figure 4A and B, tagged complex purification and relative composition. | context_only | Pex13 and Pex5 remained detectable in the S266D preparation. The graph compares recovered protein ratios and leaves the steps in cargo import unresolved. |
| pex14-cit2-fig5 | PMID:33042991 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f26f/7522779/5702c12b8b19/fcell-08-549451-g005.jpg; Figure 5C–F, GFP-Cit2 images, cytosolic intensity and organelle fractionation. | context_only | The S266D cells retained some puncta. GFP-Cit2 recovery in the organelle pellet fell from 0.46 in wild type to 0.03 in S266D. The supernatant band relative to its own input also fell slightly, from 0.68 to 0.62. |
| pex14-cit2-fig6 | PMID:33042991 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f26f/7522779/e08e33040f20/fcell-08-549451-g006.jpg; Figure 6, growth with an additional CIT2 copy. | context_only | With extra CIT2, the S266D strain approached wild-type growth on oleate. The reported test compares the two strains under increased dosage. It does not measure the change on adding CIT2 within S266D. |
| pex14-cit2-tab1 | PMID:33042991 https://pmc-oa-opendata.s3.amazonaws.com/PMC7522779.1/Table_1.pdf; Table_1.pdf, SC468 and SC502–SC504. | context_only | SC468 carries the deletion and GFP-Cit2. SC502, SC503 and SC504 carry GFP-Cit2 with tagged wild-type Pex14, S266A and S266D, respectively. |
| pex14-cit2-tab4 | PMID:33042991 https://pmc-oa-opendata.s3.amazonaws.com/PMC7522779.1/Table_4.xlsx; Table_4.xlsx, Pex14p in vivo Phosphosites, B33–I49 and B95–I95. | context_only | The 17 single-site identifications and one two-site identification each map to a unique segment of P53112. The second site in row 95 is Ser268. |
| pex14-cit2-sup4 | PMID:33042991 https://pmc-oa-opendata.s3.amazonaws.com/PMC7522779.1/Image_4.pdf; Image_4.pdf, Figure S4, Cat2, Pex3 and merged panels. | context_only | The green Cat2 puncta overlap the red peroxisome marker in all three backgrounds in the glucose screen. The panels provide no estimate of transferase activity. |
| pex14-cit2-sup5 | PMID:33042991 https://pmc-oa-opendata.s3.amazonaws.com/PMC7522779.1/Image_5.pdf; Image_5.pdf, Figure S5A–C, expression blots and Mdh3 controls. | context_only | Tagged Pex14 and GFP-Cit2 remain detectable in S266D. The Mdh3 control showed no significant shift between wild type and S266D. |
| pex14-cit2-sup6 | PMID:33042991 https://pmc-oa-opendata.s3.amazonaws.com/PMC7522779.1/Image_6.pdf; Image_6.pdf, Figure S6, Cit2 abundance in wild type. | context_only | The plotted whole-cell intensities give a ratio of approximately 4.7 after increasing CIT2 dosage. The figure does not report the ratio in S266D. |
| pex14-cit2-sup7 | PMID:33042991 https://pmc-oa-opendata.s3.amazonaws.com/PMC7522779.1/Image_7.pdf; Image_7.pdf, Figure S7, growth with ethanol. | context_only | The wild type and S266D reached a similar endpoint. S266A ended at roughly half that optical density. The ethanol growth plot is in S7. |
| yat2-site-cat | UniProtKB:P32796 https://rest.uniprot.org/uniprotkb/P32796.json; P32796 precursor sequence, residues 378–382 and features[3], evidence ECO:0000250. | supports | Cat2 has His378 at the start of HSKMD. The entry assigns proton acceptance by similarity. Mouse His343 aligns with His378. Cat2 activity in a fraction does not identify the residue responsible. |
| yat2-site-tag | DOI:10.1128/mBio.00520-16 https://pmc-oa-opendata.s3.amazonaws.com/PMC4959659.1/mbo002162799st3.docx; Table S3, underlined CAT2 coding region in the third cassette, translated residues 308 and 378–382 and C terminus. | supports | The tagged Cat2 sequence differs from P32796 at residue 308 and has six additional histidines at the end. It retains His378. The comparison concerns the deposited cassette and does not identify the Cat2 form in the fractionation study. |
| yat2-site-yat | UniProtKB:P80235 https://rest.uniprot.org/uniprotkb/P80235.json; P80235 sequence, residues 346–350 and features[1], evidence ECO:0000250. | supports | Yat1 has His346 at the start of HTGVD. The entry assigns proton acceptance by similarity. Alignment places His346 opposite mouse His343. This comparison cannot assign the measured mitochondrial activity to Yat1. |
| yat2-site-dl | NCBIProtein:CAA52647.1 https://www.ncbi.nlm.nih.gov/protein/CAA52647.1; CAA52647.1, DL-1, ORIGIN residues 346–350 compared with P80235. | supports | The 688-residue DL-1 translation retains His346 and the next four residues of the 687-residue S288C Yat1. The sequence differences between these strains leave this site unchanged. |
| yat2-site-site | UniProtKB:P40017 https://rest.uniprot.org/uniprotkb/P40017.json; P40017 sequence, residues 419–423, and features compared with P32796 and P80235. | supports | Yat2 has SFTCD at positions 419–423. Ser419 aligns with Cat2 His378 and Yat1 His346. Their aspartates four residues later also align. Other Yat2 segments beginning with histidine and ending four residues later with aspartate fall outside this alignment site. The entry assigns no active site. |
| yat2-site-cassettes | DOI:10.1128/mBio.00520-16 https://pmc-oa-opendata.s3.amazonaws.com/PMC4959659.1/mbo002162799st3.docx; Table S3, first two underlined coding regions, translated residues 58 and 419–423. | supports | Both 923-residue products have serine at position 419 followed by FTCD. The P58R difference that distinguishes the two cassettes leaves this segment unchanged. The deposited sequences cannot establish the identity of the protein in the earlier FY23 extracts. |
| yat2-site-alignment | DOI:10.2210/pdb2h3p/pdb https://www.rcsb.org/structure/2H3P; 2H3P entity 1 residue 317, atom_site label_seq_id and auth_seq_id. Global alignments to P32796, P80235 and P40017. | supports | Mouse His343 aligns with Cat2 His378, Yat1 His346 and Yat2 Ser419. The positions hold with BLOSUM62 (gap opening and extension penalties 10 and 0.5 or 11 and 1), BLOSUM50 (12 and 1) and BLOSUM80 (10 and 1). This is a sequence comparison. It does not establish the geometry of a yeast active site. |
| yat2-site-binding | DOI:10.2210/pdb2h3p/pdb https://www.rcsb.org/structure/2H3P; 2H3P atom_site, chains A and B, His343 NE2 to carnitine (152) O3, residues 1501 and 1601. | context_only | In mouse carnitine acetyltransferase the modeled histidine nitrogen is 2.73 Å from the carnitine hydroxyl oxygen in chain A and 2.69 Å in chain B. Chain A contains CoA and chain B contains acetyl-CoA. The structure does not show proton transfer. |
| yat2-site-rates | PMID:16870616 https://pubmed.ncbi.nlm.nih.gov/16870616/; Table 2, acetyl-CoA rows and footnotes, and Results on His343. | context_only | The mouse enzyme assay measured free CoA. With acetyl-CoA, catalytic efficiency was 4.7 million per molar per second for wild type and 0.48 million for H343E. H343A gave no detectable activity. The authors did not test serine at this position. The results cannot establish whether Yat2 is active. |
| yat2-site-validation | wwPDB 2H3P https://files.rcsb.org/pub/pdb/validation_reports/h3/2h3p/2h3p_validation.xml.gz; ModelledSubgroup entries for His343, carnitine (152) and CoA or acetyl-CoA in chains A and B. | context_only | Real-space correlation coefficients for His343 are 0.970 in both chains. The coefficients for carnitine are 0.948 in A and 0.969 in B. CoA in A has 0.950 and acetyl-CoA in B has 0.956. The model fits support inspection of the contacts. They cannot demonstrate proton transfer. |
| carnitine-balance-16846 | RHEA:16845 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 142 RDF, master 16845, direction 16846, sides 16845_L and 16845_R. I checked rh:contains1, rh:compound, accessions, formulas and charges. | supports | Citrate synthase uses one oxaloacetate, one acetyl-CoA and one water. It releases one citrate, one CoA and one proton. The source uses the master identifier and the record specifies its forward direction. |
| carnitine-balance-23177 | RHEA:23177 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 142 RDF, master 23176, direction 23177, sides 23176_L and 23176_R. I checked rh:contains1, rh:compound, accessions, formulas and charges. | supports | One acetate, one ATP and one CoA yield one acetyl-CoA, one AMP and one diphosphate. Free CoA can be restored by a reaction that consumes the acetyl-CoA. |
| carnitine-balance-21137 | RHEA:21136 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 142 RDF, master 21136, direction 21137, sides 21136_L and 21136_R. I checked rh:contains1, rh:compound, accessions, formulas and charges. | supports | Transferring one acetyl group from acetyl-CoA to carnitine gives one acetylcarnitine and one CoA. Adding acetate activation removes both CoA forms from the net equation if they are in the same pool. |
| carnitine-balance-ind750 | BiGG:iND750 https://bigg.ucsd.edu/static/models/iND750.json; BiGG iND750 model JSON. See compartments c and x, metabolites acrn_c, acrn_x, crn_c and crn_x, and the metabolite coefficients, bounds and gene rules for ACRNtp, CRNtp and CRNCARtp. | supports | The yeast model allows acetylcarnitine to leave the peroxisome and carnitine to enter it separately or together. One occurrence of each separate reaction gives exactly the four signed coefficients of the exchange. All three gene rules are empty. |
| carnitine-balance-imm904 | BiGG:iMM904 https://bigg.ucsd.edu/static/models/iMM904.json; BiGG iMM904 model JSON. See compartments c and x, metabolites acrn_c, acrn_x, crn_c and crn_x, and the metabolite coefficients, bounds and gene rules for ACRNtp, CRNtp and CRNCARtp. | supports | This model has the same three balances and bounds. It assigns zero charge to the four species. The models agree on the stoichiometry even though iND750 omits the charge field. |
| carnitine-balance-acrntp | BiGG:ACRNtp https://bigg.ucsd.edu/api/v2/universal/reactions/ACRNtp; BiGG universal reaction ACRNtp. I compared reaction_string and the metabolite, compartment and stoichiometry entries with the two yeast model files. | supports | One acetylcarnitine moves between the peroxisome and cytosol. The universal entry is reversible. Both yeast models use the export direction. |
| carnitine-balance-crntp | BiGG:CRNtp https://bigg.ucsd.edu/api/v2/universal/reactions/CRNtp; BiGG universal reaction CRNtp. I compared reaction_string and the metabolite, compartment and stoichiometry entries with the two yeast model files. | supports | One carnitine moves between cytosol and peroxisome. The universal entry is reversible. The yeast models use the import direction. |
| carnitine-balance-crncartp | BiGG:CRNCARtp https://bigg.ucsd.edu/api/v2/universal/reactions/CRNCARtp; BiGG universal reaction CRNCARtp. I compared reaction_string and the metabolite, compartment and stoichiometry entries with the two yeast model files. | supports | The universal reaction pairs one acetylcarnitine moving out of the peroxisome with one carnitine moving into it in the displayed direction. The reverse direction is also shown. |
| cat2-extract-full | hdl:2445/36278 https://diposit.ub.edu/server/api/core/bitstreams/f74fe73e-a7e1-4c78-9749-ce8002c152be/content; Cordente, Results, pp. 147–150, sections 11.1–11.2 and Figure 31, both pages of the sequence. | supports | The full-length CAT2 insert came from the wine yeast VIN13. Its 2,013 nucleotides encode 670 amino acids and a stop. The protein retains 22 residues before the second methionine and the terminal sequence AKL. The author calls the full-length construct CAT2 mit. |
| cat2-extract-short | hdl:2445/36278 https://diposit.ub.edu/server/api/core/bitstreams/f74fe73e-a7e1-4c78-9749-ce8002c152be/content; Results, p. 148, section 11.2, description of pHVX2-CAT2cyt. Compare Figure 31 on pp. 149–150. | supports | The second construct lacks the first 22 residues and the C-terminal targeting tripeptide. The author calls it CAT2 cyt and anticipates distribution between cytosol and peroxisomes. The name alone cannot locate the activity. |
| cat2-extract-vin | UniProtKB:P32796 https://rest.uniprot.org/uniprotkb/P32796.json; P32796, sequence.value, residues 1–670. Compare the translation of Cordente Figure 31, nucleotides 1–2013. | supports | The translated VIN13 sequence differs from S288C Cat2 at D73E, D99G, A129V, L308M, Q395R and K550R. Both contain His378, Ser596 and Tyr606. The printed sequence covers the full-length allele. It does not independently verify every base of the shortened insert. |
| cat2-extract-cassette | DOI:10.1128/mBio.00520-16 https://pmc-oa-opendata.s3.amazonaws.com/PMC4959659.1/mbo002162799st3.docx; Supplementary Table S3, third underlined coding sequence, Cat2 with the C-terminal tag. Compare P32796 and Cordente Figure 31. | supports | The separately deposited Cat2 cassette encodes six terminal histidines. Before the tag it differs from P32796 at L308M. Five other differences in the VIN13 sequence distinguish it from this cassette. |
| cat2-extract-lysate | hdl:2445/36278 https://diposit.ub.edu/server/api/core/bitstreams/f74fe73e-a7e1-4c78-9749-ce8002c152be/content; Results, p. 151, section 11.3, paragraphs 1–2 and Figure 32 with caption. | supports | In glucose-grown FY23, the full-length VIN13 construct gave 62 and the shortened construct 298 nmol per minute per mg protein with acetyl-CoA. Activity was undetectable with empty pHVX2. The bars report the mean and standard deviation of three independent experiments in cell extracts. |
| cat2-extract-ratio | hdl:2445/36278 https://diposit.ub.edu/server/api/core/bitstreams/f74fe73e-a7e1-4c78-9749-ce8002c152be/content; Results, p. 151, Figure 32, vertical axis and the two reported activities in the preceding paragraph. | supports | The shortened construct gave about 4.8 times the activity of the full-length construct per mg of lysate protein. The denominator does not measure the amount of Cat2 in either preparation. This ratio cannot establish the turnover of individual enzyme molecules. |
| cat2-extract-panel | hdl:2445/36278 https://diposit.ub.edu/server/api/core/bitstreams/f74fe73e-a7e1-4c78-9749-ce8002c152be/content; Results, pp. 155–157, section 11.5, Figures 34 and 35 and adjacent text. | supports | The author reports activity with butyryl-CoA at 15% of that with acetyl-CoA for the unmutated comparison and no detectable activity with longer donors in that panel. The Y606G comparison retained a preference for acetyl-CoA. Each series sets its own acetyl-CoA value to 100%. |
| cat2-extract-conflict | hdl:2445/36278 https://diposit.ub.edu/server/api/core/bitstreams/f74fe73e-a7e1-4c78-9749-ce8002c152be/content; Results, pp. 155–157, Y606G template description, and Figure 35, boxed key versus caption. | supports | The text identifies the shortened template and the caption labels the proteins cyt. The plot key labels both mit. This conflict prevents assigning the chain-length comparison to a specific targeting form. The normalized bars cannot compare the two absolute rates. |
| cat2-extract-equation | RHEA:21136 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 142, directionalReaction 21137 of 21136, substrates 21136_L and products 21136_R. Compare 21138. | supports | The forward equation transfers one acetyl group from acetyl-CoA to the alcohol of (R)-carnitine. The opposite direction has accession 21138. These entries describe chemistry without assigning a yeast enzyme or cellular compartment. |
| cat2-extract-donor | RHEA:21136 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 142, 21137, 21136_L contains1 participants linked to Compound_4271 and Compound_4231. | supports | The input side has one acetyl-CoA(4−) and one (R)-carnitine. The exact identifiers are CHEBI:57288 and CHEBI:16347. |
| cat2-extract-products | RHEA:21136 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz; Rhea 142, 21137, 21136_R contains1 participants linked to Compound_3938 and Compound_1264. | supports | The product side has one O-acetyl-L-carnitine and one coenzyme A(4−). The exact identifiers are CHEBI:57589 and CHEBI:57287. The equation balances charge at −4 on each side. |
| cat2-extract-contact | DOI:10.2210/pdb2h3p/pdb https://www.rcsb.org/structure/2H3P; 2H3P, atom_site, author chain B. Measure Ser554 OG to ACO 1602 O and Met564 CE to ACO 1602 CH3. | supports | In the mouse structure the serine hydroxyl oxygen lies 2.92 Å from the acetyl carbonyl oxygen. The terminal carbon of the methionine side chain lies 3.22 Å from the acetyl methyl carbon. These are distances in the bound structure. |
| cat2-extract-rates | PMID:16870616 https://pubmed.ncbi.nlm.nih.gov/16870616/; Hsiao, Jogl and Tong, p. 28482, Table 2, upper panel with acetyl-CoA. Compare the free CoA assay on pp. 28481–28482. | supports | With acetyl-CoA the reported catalytic efficiencies were 4.7 for wild type, 0.043 for S554A and 0.38 for M564G in millions per molar per second. The authors measured CoA release by mouse enzymes. The two substitutions lowered efficiency by different amounts. |
| cat2-extract-catmap | UniProtKB:P32796 https://rest.uniprot.org/uniprotkb/P32796.json; P32796, sequence.value. Align 2H3P entity 1 indices 528 and 538 to Cat2 with global BLOSUM62 (10/0.5 or 11/1), BLOSUM50 (12/1) and BLOSUM80 (10/1) gap penalties. | supports | All four alignments place mouse Ser554 opposite Cat2 Ser596. Three place mouse Met564 opposite Tyr606, as in the published comparison with rat enzyme. The BLOSUM80 alignment places a gap there. The latter position is less certain. |
| cat2-extract-yatmap | UniProtKB:P80235 https://rest.uniprot.org/uniprotkb/P80235.json; P80235, sequence.value. Align to 2H3P entity 1, indices 528 and 538, with the four scoring choices used for Cat2. | supports | All four alignments place mouse Ser554 opposite Yat1 Ser586. Three place Met564 opposite Phe596, while BLOSUM80 selects Ser595. A shared serine alone cannot establish substrate preference or activity. |
| cat2-extract-uncertain | UniProtKB:P40017 https://rest.uniprot.org/uniprotkb/P40017.json; P40017, sequence.value. Compare global alignments from 2H3P entity 1 index 528, Cat2 Ser596 and Yat1 Ser586. Use BLOSUM62 (10/0.5 or 11/1), BLOSUM50 (12/1) and BLOSUM80 (10/1). | supports | The direct mouse comparison places Ser554 opposite Yat2 Thr684 or Ser713. Comparison through Cat2 or Yat1 instead gives Ala676 or Thr684. All twelve comparisons agree on Ser419 opposite the catalytic histidine. They do not identify a unique counterpart to the mouse acetyl-binding serine. |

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
- The Pex13 Results reverse the GAL4 fusion assignments in the Figure 8 legend. The separate pull-down supports binding of a fragment to Pex5. Neither comparison establishes the order of docking events or shows transfer of a metabolite.
- The Cat2 peptide probes have nine native residues and an added tyrosine. The GFP competition reporter carries ten native residues. The independent fitted affinities do not measure binding of intact Cat2.
- The Mdm10 sequence figure skips a row number interval. The accession links the reference protein without resolving alleles in the experimental strains. Figure 6G of the later targeting study quantifies Pxp2, so the Cat2 distribution comparison is qualitative.
- Acetate whole-cell measurements do not separate Cat2 isoforms. The two indexed abstracts identify the same studies as the JCB scans. The figures, supplements and database annotations are not independent replications.
- The matrix assignment integrates solubility and compartment references. Neither the proteomic class score nor matrix activity in an older preparation measures the fraction attached to the inner membrane. The two studies of Pex5 used different recovery methods. Their estimates cannot be pooled.
- The 2026 study used prior compartment information to select and annotate proteins. Its pair lists cannot resolve Yat1 topology. The Yat1–Yat2 row is below both cutoffs. The difference of 0.01 between the displayed sum and the combined score does not change either comparison.
- The Figure 6 activities for pex11Δ cit2Δ, pex11Δ and cit2Δ are estimates from the bar positions. The legend names wild type for statistical comparisons. The Methods list both backgrounds for pex11Δ and give no separate cit2Δ single-mutant entry. No underlying replicate file or direct test between those bars was used.
- The PRIDE comparison uses the submitted MaxQuant tables, without reprocessing raw spectra. MS/MS identification, nonzero LFQ intensity and reporter enrichment are different measurements. An NA entry supplies no quantitative upper bound.
- CBORG tools were unavailable in this session. The primary article, its figure, the retained mitochondrial supplement and the public PRIDE deposit were inspected directly. No external review or author contact occurred.
- In Figures 3B and 4B of Lee et al. the plot keys and captions disagree. The Results and plot keys agree on direction. No numeric effect is assigned from either disputed curve. The methyl and carbon-1 tracer descriptions also differ.
- The TM260 cells carry different PBS2 plasmids. The paper does not show the corresponding RNA blot or matched protein concentrations. Direct inhibition of Agp2 or Hnm1 cannot be inferred.
- The one-hour W303-1a blots, the 15-minute BY4741 RNA experiment and the 45-minute diploid RNA experiment differ in multiple respects. They do not isolate time as the explanation for opposite signs. The diploid data come from a preprint.
- RNA abundance does not measure transport. The raw count checks verify labels and direction. Adjusted statistics come from the authors’ deposited analyses. No new significance tests were performed.
- The kinase study used engineered strains. Its phospho signal does not quantify occupancy at individual sites. The named substitutions in the KT234 Pbs2 construct cannot be transferred to the TM260 plasmid by the shared DD label.
- The genotype-by-salt interaction comes from the authors’ joint model. The early RNA effect does not establish direct promoter binding. Neither HNM1 contrast establishes transport or excludes a smaller response.
- The reprint names BJ1991 generally and PSY142 for the cit2 recipient in the disruption paragraph. The lysate and intact-cell axes have different units. Figure 7 shows the alternative branches. CoA release follows from the balanced reactions and is implicit in the discussion of free CoA on page 33. The double-mutant lysate bar approaches ycat but remains below wild type.
- The published correction indexed under PMID 31060928 specifies MATa for BY4741. It leaves the CRD1 marker discrepancy between the cross and Table 1 unexplained. The named comparisons do not establish which marker the plotted strains carried.
- The glucose acetyl-CoA figure, its Results text and the subsequent paper differ on the magnitude of the reduction. All support a decrease. No matrix-specific concentration follows from these extracts.
- The original abstract reports unstable peroxisomes in a cit2 background. Neither growth of SCIYC06 on plates nor the double-mutant oxidation comparison makes the citrate branch the only alternative in all strains.
- The 2018 oxidation methods refer to activity relative to control. Figure 5c and d display product distributions with each stack totaling 100%. The graph uses approximate shares. Absolute transport rates cannot be reconstructed from these bars.
- The whole-cell comparison in Figure 2C uses plasmid GFP-Fzo1 in W303 derivatives. The panel and S1 Table indicate an N-terminal tag despite the reverse order in the legend. The genomic fusion in Figure 1 is a separate construct.
- For Figure 2E, dividing each attachment frequency by the sum of the tagged and untagged frequencies and taking their difference reproduces the reported values. The wild-type score of 18.01 is derived from frequencies of 3.83% and 2.66%. It cannot describe a fraction of peroxisomes in intact cells.
- The marker combinations differ between the OLE1 promoter series. S1 Table lists RFP-SKL for MCY2101, whereas the Figure 3 legend refers back to the mCherry comparison. The within-series trend persists in both cases. The small offset between series cannot establish an isolated deletion effect.
- A blue colony reports complementation in a particular tagged strain. The mitochondrial omega partner is synthesized outside mitochondria, so complementation before import remains possible. The separate full-length GFP experiments and the alpha screen do not quantify the relative mitochondrial and cytosolic pools of native Yat2. The earlier dual annotation in Table S8 could not be independently verified from the 2014 supplement.
- The study reports 20 positives and 11 negatives in the validation selection. Table S8 lists 21 initial blue and ten initial white entries with paired validation scores. One row corresponds to Kgd2, which Figure S1 also labels. The Results name Kgd1. Yat2 has no score in either validation column.
- The Cat2 GFP11 tag follows the native C terminus and changes the context of the AKL peroxisomal signal. The assay does not identify a translation start site, a fraction of protein at each organelle or a membrane attachment.
- The value near −29.84 in the Cat2 oleate cell is repeated across 99 wells, including both empty wells. The other 45 control wells on plate 2 have a mean near zero and sample standard deviation near one. The origin of the repeated value is uncertain.
- The S-BIAD2409 image file lists match CAT2 to plate 2 well O19 and CRC1 to plate 2 well I13 in all six conditions. I checked the metadata and quantified workbook. I did not remeasure the images or obtain a separate quantitative series for Yat1 or Yat2.
- The article describes 102 added strains. The Data sheet labels 100 as additional strains and two as empty. Fifteen observed calls depart from the numerical rule in the legend. The Cat2 and Crc1 calls agree with the displayed scores.
- The study lists PXD006128 twice. The submitochondrial protocol and 216 run names match PXD007618. I checked the processed peptide data without repeating raw spectrum searches.
- The published ratio for residues 101–124 at row 1373 is consistent with zero for a missing signal. The method states 0.01. Neither convention affects residues 2–22 or 165–182. The peptide ending at residue 327 has no mean ratio.
- Whole-cell estimates combine organelle pools. Recovery in purified fractions cannot distinguish all forms of association. The persistence of Cat2 after lysis limits interpretation of protease protection.
- The two Cat2–Sdh2 spectra use one peptide pair in one file. Sdh2 Lys17 precedes the uncertain mature chain boundary. The data leave protein processing and stable attachment unresolved.
- The search lists omitted Yat1 and Yat2. The second study supplied 304 pairs in its workbook and reported 338 interactions in the article. Neither search can establish absence.
- BiGG displays reversible universal equations. The selected directions follow the yeast model bounds. The spelling peroxsiome in CRNtp and spacing in CRNCARtp reproduce the authority labels.
- BiGG pools have multiple chemical cross-references. Yeast9 maps the carnitine and ester species to individual ChEBI terms. The carnitine balance is a local equation sum. It cannot establish feasibility of a whole-cell flux distribution.
- Related yeast models share curation history. The four files provide no independent experimental replication. Their peroxisomal equations have no assigned proteins.
- Protein A fusions support localization in oleate-induced cells. Pex11 channel properties and the deletion effects on organelle size come from abstracts. Neither demonstrates carnitine transport. The fraction gradient for Pex25 cannot be extended to Pex11.
- Yeast9 v9.0.2 assigns either YAR035W or YER024W to cytoplasmic ester formation. Its bounds permit forward flux. The same reaction is fixed at zero in v9.1.2. The discrepancy concerns model settings and cannot establish enzyme activity.
- Table 4 for IMK640 gives a small nonzero mean for ethanol production with carnitine, with uncertainty overlapping zero. The text describes its absence. Biomass yield remained below the reference.
- The six-gene cassette includes uptake and intracellular shuttle components. The extract value is combined activity. The intact PDA1 ACH1 batch comparison does not support a universal change in fermentation.
- The plate and liquid comparisons use different carnitine concentrations. The kinetics come from optical density in Table 2 and Figure 7. The images show outgrowth and do not measure individual division times or acetyl flux.
- The sequence table and genotypes identify RTG2 despite a heading that names RTG1. The MCT1 requirement is specific to one reconstruction. A second evolved line carries an early stop. The acetate alternative comes from an abstract about a separate pyruvate decarboxylase deficient background.
- The Acs1 assay measured NADH in extracts. Stoichiometry and charge derive from Rhea. Shared pools in Yeast-GEM do not establish equal flux, channeling or physiological direction in all strains.
- The Acs1 deposit encodes Glu328. S288C has Lys328. The sequence comparison does not establish a binding effect or the residue present in every fusion. The Yat2 reference carries Pro58.
- The Yat1 and Yat2 pair is a targeted retest of an older pair. The GFP library did not contain Yat1 as bait. I used the binary correlation thresholds because the exported raw correlation field lacks a clear decimal scale.
- GPCA and MAPPIT disagree for Acs1 with Yat1. I compared each score with random controls from its own experiment. The first IntAct page served only as an index to reports.
- The earlier search covered the main table of PMID 16407407 and nine sheets from PMID 22984289. I also checked all 1,791 entries in the newly available peptide table from PMID 16407407. Missing matches cannot establish exclusion because each separation samples only part of the proteome.
- In the R16 worksheet, 813 of 1,444 rows had three numeric ratios. The seven missed controls include two matrix proteins and five membrane proteins with matrix exposure. The unfiltered cytosolic reference runs differed for both Yat proteins.
- The R18 comparison measures proximity to the histone reporter. Its positive calls do not establish a nuclear reaction, the native proportions of the two proteins or transport of a metabolite.
- The 2009 abstract identifies S. cerevisiae. The exact strain and full experimental methods were unavailable. The species observation cannot establish an S288C-specific result.
- The chloride and citrate permeability ratios concern one inducible channel among at least two activities. The reported unitary currents do not measure net export in an intact peroxisome.
- A separate Pex11 preparation favored potassium over chloride. Opposite selectivity preferences do not rule out changes with assay conditions or identify the inducible protein as Pex11 or Pex25.
- Citrate is represented by its trianion. The abstract does not establish the protonation state in the pore, a particular membrane orientation or transport of carnitine species below the reported size threshold.
- The proposed supply of citrate by Cit2 draws on fractionation, a pathway diagram and separate permeability measurements. None follows newly formed citrate across the peroxisomal membrane in living cells.
- Galactose-grown CW252 derivatives, BY4742 derivatives in rich glucose medium and S288C cells in synthetic medium differ in strain and culture conditions. The three RNA assays cannot be treated as paired observations.
- The fractionation assay measures RNA recovery. The puromycin treatment included salt. The uridine cutoffs in the RNA recording study use nested subsets of the same reads.
- The untreated ribosome libraries have insufficient CAT2 and CRC1 input for classification. Arrest prolongs the opportunity for proximity labeling. These comparisons do not establish a drug requirement for import.
- Ribosome proximity cannot resolve the start site of CAT2 translation or the membrane face occupied by mature Yat1. A lack of enrichment leaves other routes to mitochondria possible.
- MitCOM detected Cat2 and Crc1 peptides in isolated mitochondria. The compartment field uses prior annotations. Missing Yat1 and Yat2 rows cannot exclude a small or transient mitochondrial pool.
- Figure values are approximate readings of bar lengths. Measuring several points along a bar checks the graphical reading. It does not recover replicate observations or uncertainty.
- The oleate experiment combines carbon dioxide and soluble products. The supplied ester experiment counts carbon dioxide alone. Subtracting the percentages would not estimate the share of either route.
- The two spheroplast studies cite the same marker paper. Its probe, strain, temperature and buffer limit transfer of the digitonin titration. The reported assay conditions remain specific to each study.
- The peroxisomal damage control used C8:0-CoA. The separate porin experiment used NADH. Neither determines the permeability of the mitochondrial outer membrane to acetylcarnitine.
- The whole-cell experiment does not specify the configuration of acetylcarnitine. Its identity in the graph leaves that configuration open. This does not imply the use of a racemic mixture.
- Optical density and the oxidation of labeled oleate are different readouts. A similar density after 120 hours does not imply similar growth kinetics or equal oxidation.
- The percentage estimates come from published plots. Comparing supplemented cells requires a wild-type reference at the same dose. The bar heights do not recover replicate variation.
- The deletion and competition series use different strain and substrate combinations. They cannot determine whether Hnm1, Agp2 or another surface protein accounts for the inhibition.
- The Buu and Fleck studies were available here as indexed abstracts. They support the fractionation result, differential complementation and the ranking of transfer and hydrolysis. They provide no quantitative reverse rate. The cytoplasmic annotation does not exclude the predominant mitochondrial fraction.
- The mitochondrial M+2 acetyl-CoA fraction was calculated from glutamate and N-acetylglutamate. Whole-cell acetyl-CoA was measured directly. A nonsignificant difference across strains does not establish equivalent labeling. Neither readout assigns the CoA donor.
- Chen and colleagues report residual growth on solid glucose medium but loss of growth in washed liquid cultures. The full-length strain is YACH02 in Table 1 and Figure 4, with YACH002 in the rate sentence. The localization experiment comes from a different study. Neither comparison directly assays reverse catalysis or transport of acetate.
- Loss of respiratory competence was scored by subsequent growth on ethanol. The respiratory quotient comes from separate chemostats. The double deletion in that study, the pyruvate decarboxylase defect in IMI076 and the two evolved synthetase-deficient lines test different ways of supplying acetyl groups.
- The carnitine amounts are visual estimates from a plot of two independent analyses. The study does not resolve retained free carnitine from labeled products. The plotted differences cannot establish a saturation point.
- The available 1990 abstract supports the CTR sequence length and disruption phenotype. It does not report the carnitine competition attributed to that study in 2013. I could not verify the original competition assay or its conditions.
- The kinase comparison identifies yck2-2ts in Table 1 and yck2-1ts in the Figure 6 legend. The independent end4-1 result supports separation of the early change in choline uptake from internalization without resolving the kinase allele.
- The stress paper spells the transporter gene HMN1 and cites work on HNM1. The relevant genotype and data are unavailable in its strain table and figures. I did not assign the phenotype to a verified HNM1 deletion.
- K699 and W303-1B are distinct from the reference strain. The S288C sequences verify reference residue numbering. The exact experimental alleles may differ elsewhere.
- The tagged reporters and purified fusion proteins answer different questions. The combined Rtg3 mutant cannot establish the contribution of each residue or the order of phosphorylation.
- The two long-term studies use different normalizations. Their bars support the direction of the expression change. I did not pool the fold changes or infer a quantitative effect from near-baseline deletion bars.
- The extract assay reports total activity after eight hours. The RNA assay used a separate five-hour measurement. These comparisons cannot apportion activity among synthases or identify the source of the intracellular citrate.
- The 1995 study was checked at abstract level. It concerns null mutants and mitochondrial CS1 overexpression on acetate. The effect of the W168L variant on CIT2 remains unmeasured in the shuttle experiment.
- The salt studies did not trace peroxisomal citrate or acetylcarnitine through either membrane. Their expression results do not establish that Hog1 controls carnitine transport.
- RNA was measured in growing cultures. The study did not report separate PCR validation for these six target genes. CIT1 in the validation panel is distinct from CIT2.
- The rate estimates are visual readings of figures with different scales. The authors report three independent experiments. Similar wild-type means do not establish equivalence.
- The mitochondrial DNA deficit, altered abundance of mitochondrial components and several concurrent transcriptional changes prevent attribution of the phenotype to the permeability of a single pore.
- The shared catalog lookups for the paper and supplement were incomplete. The LBNL resolver returned a download page. I inspected the article in PMC, the original figure images and the publisher files for Dataset 1 and Figures S5 through S7. CBORG tools were unavailable.
- The deposited matrix reproduces the treatment contrasts. It does not reproduce the magnitudes in the untreated strain column for these five probes. The difference in processing, if any, remains unknown.
- Figure 4 supports the direction and reported significance of the PCR response. I did not estimate exact fold changes from bar heights. Separate tests within strains do not establish an interaction.
- The transferase assay used total extracts. The citrate synthase assay used a different fraction. Neither measures traffic through intact membranes or attributes the treatment effect to a particular enzyme.
- Shared catalog retrieval did not supply the files. The institutional resolver located the open article at Europe PMC. I checked the PMC figure, the processed GEO matrix and the chemical authority. CBORG was unavailable.
- I checked the deposited search results and reference sequences without rescoring spectra. The 0.01 peptide filter is a sensitivity check. The only Yat1 peptide crossing residue 25 fails it. The data do not establish the complete sequence of Yat1 in either wild type.
- The workbook and PRIDE search come from the same experiments. I compared conditions by their sample labels. Two workbook columns had their strongest intensity correlation with the same search run. I did not infer a one-to-one mapping from those correlations.
- The Yat1 and Yat2 signal tables contain missing values. A missing intensity does not establish lack of the protein. Direct peptide counts cannot supply the missing quantitative comparisons.
- Neither a captured Yat protein nor an individual peptide identifies an exposed catalytic region. The probes also recovered proteins from two different mitochondrial membranes. A peripheral association or indirect recovery remains possible.
- The mutant matrix identifications of Yat2 all concern residues 793–806. The observations cannot establish active import, matrix residence or substrate specificity.
- The organelle pellet contains both mitochondria and peroxisomes. Its percentage measures recovery. I used the marker peaks in Figure 3 to interpret the gradients. These constructs do not quantify the native ratio of Cat2 forms.
- The 66-base deletion and current sequence place the second methionine at 23. The paper calls it residue 24. A recovered N terminus alone cannot distinguish alternative initiation from processing or identify the responsible protease.
- The Cat2 and Sdh2 chain ends were measured separately from the cross-links. The Lys17 contact constrains the Sdh2 molecule in that sample. It cannot establish how common that form was or identify the Cat2 N terminus.
- I checked the deposited search output without rescoring raw spectra. The individual 0.01 cutoff and the exclusion of secondary peptide assignments are sensitivity analyses. Eighteen Cat2 peptide and run combinations carried a tandem identification flag without a positive spectrum count.
- A positive spectrum identifies sequence from a protein recovered before digestion. It does not localize the probe label to the peptide. The two early Cat2 assignments come from different mutants, each in one run. Neither establishes the route or rate of transport.
- The substitution alters one residue in tagged Pex14. The phosphopeptides establish site assignments. They give no estimate of occupancy. These assays leave open whether phosphorylation of native Pex14 is sufficient to change Cit2 import.
- The reported band intensities are relative to separate postnuclear inputs. They do not form a mass balance. The organelle pellet includes other compartments. The reported microscopy sample sizes count cells and do not specify independent cultures.
- The GFP-Cat2 panels support qualitative colocalization in glucose. They do not test the oleate condition used for GFP-Cit2 fractionation or quantify native Cat2 import.
- The growth comparison across Figures 3 and 6 is descriptive. The reported P value in Figure 6 tests two strains carrying extra CIT2. It cannot establish equivalence, restoration of import or the route that carries acetyl groups.
- The six protein-group columns cover tagged preparations. Detection alone does not show enrichment over an untagged control, direct binding, catalytic activity or the membrane face that carries the protein.
- The crystallographic distances come from mouse enzyme models. The validation report measures model fit. It does not locate an individual proton or establish the geometry of Yat2.
- The mouse H343E protein retained measurable activity with acetyl-CoA. H343A did not. These results do not test the effect of serine in mouse or yeast.
- The aligned position persisted across four scoring schemes and two yeast comparisons. The alignment cannot rule out a different catalytic arrangement. A short sequence pattern elsewhere in Yat2 would not establish such a site.
- The two published YAT2 coding regions and DQ332571.1 identify specific sequences. They do not identify every historical assay strain or describe the abundance or folding of its protein.
- Equality of the three model balances does not establish a transport rate, the relative use of the routes or the existence of an obligate exchanger.
- Cancellation of CoA intermediates assumes a shared pool. Compartment boundaries may prevent that pairing.
- The two reconstructions share reaction definitions. Their agreement is not independent experimental replication.
- The full-length sequence identifies the VIN13 allele. The shortened construct is described by its design. The chain-length panel gives conflicting targeting labels and normalizes away absolute activity. No localization or absolute mutant rate follows from it.
- The measured distances and kinetic effects belong to mouse enzyme. For Yat2 the direct alignments give Thr684 or Ser713 for the serine contact. Comparison through the yeast paralogs gives Ala676 or Thr684. No unique assignment survives all comparisons.
- RHEA:21137 describes the assayed reaction without a compartment. The earlier peroxisomal activity retains its own supporting evidence. These descriptions represent the same chemical conversion.
- This self-review retains all three findings. The mouse measurements cannot substitute for evidence of product formation by Yat2.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20270101T222730Z-yeast-cat2-acetyl-transfer-0101
kind: record
repository: CultureBotAI/PathwayMech
title: What do the VIN13 Cat2 experiments establish about acetyl transfer in yeast?
started_at: '2027-01-01T22:27:21.176464Z'
finished_at: '2027-01-01T22:27:30.269239Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent curated and assessed the record. This is a self-review.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: needs_curation
scientific_review: true
summary: Glucose-grown FY23 cells expressing full-length VIN13 Cat2 gave 62 nmol per
  minute per mg of extract protein. The construct lacking both targeting signals gave
  298. Both measurements support acetyl transfer in extracts. They leave the site
  of transfer and the turnover per Cat2 molecule open. The mouse acetyl-CoA contacts
  do not establish direct catalysis by yeast Yat2.
source:
  git_revision: 48fe356dcfc4f736d7ec51b6d906daf75e53304b
  state: working_tree
  inputs:
  - path: conf/identifier_policy.yaml
    sha256: f57137cbec6ee2ffb4abc1c2e448dd93766e37edac9b07c43cab24c5809d27f7
    role: context
  - path: conf/identifier_sources.json
    sha256: bb9607c03e4eb42a588a63366545411300e61b5caaad23e07f94569aa4803760
    role: context
  - path: conf/rhea_directions.json
    sha256: 457116b982e566cefdf7f9e57822325c23591bbfabbfa5aac56f5a0503ecf8bb
    role: context
  - path: conf/rhea_identifier_updates.json
    sha256: 30df641c3809abdf242a3346865fba428ee1ba60b62384fa06fb9cf7c21061fa
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 28a3f2320e3521c3ad1d9ececd064705ac9691ec055381f8d3750cc6869e6670
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 621f886b1ec3510b871686d9ec85d98e41c6592f6ce97256b94ee7f4cfe24c7f
    role: context
  - path: data/pathways/carnitine-shuttle.yaml
    sha256: fe2865bf71da3eaf899c56152cfc8ea35edee6bef02de6a36417885e147ad172
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: 19831eb19e9e0c2395ab643bdd43e7e9af2dc151e3fc8c1529b84612b8d73a6b
    role: context
  - path: docs/CURATION.md
    sha256: 2a90c445177b52a179df6b4ee237dbff61e6bcf0e7918a798764dcb0e9292e0b
    role: context
  - path: docs/HARMONIZATION.md
    sha256: 2d2c7d0a069f58fb74a9d44f5ccb8ecb61fee89360f9f0bca20798c801a02d16
    role: context
  - path: history/records/carnitine-shuttle/2027-01-01T220256Z-codex-f5f53e.yaml
    sha256: 81f895713b2a71771f6d54f40bc25dbfac50626661bbcbb91d2179b66c231532
    role: context
  - path: research/causal_graphs/2026-12-10/yeast-cat2-acetyl-transfer-0101-application.json
    sha256: 39802246e041e0f5b6341ad375e386494d24c5e764b178a4dd38d0e96ffe190b
    role: context
  - path: reviews/structured/20270101T174636Z-yeast-carnitine-balance/review.yaml
    sha256: 322ddea1f296c3253d9eb16f6345ed409e82c6ed7ada8e2cb1bf61906ec560ee
    role: context
  - path: src/pathwaymech/kgx.py
    sha256: 33fc7487c9dea35c6a1f21756b62448aee095290249e8184b6263b1e5baaddc2
    role: context
  - path: src/pathwaymech/reaction_mechanisms.py
    sha256: 748979be71255ada5809d3db83a3c19c66e07c016a61436b237833ba71096d62
    role: context
  - path: src/pathwaymech/schema.py
    sha256: 6bb972fb00127699599edb26c21c5b5115dc5bbb8e20597e218c0e34fa5fba17
    role: context
  - path: src/pathwaymech/schema/pathwaymech.yaml
    sha256: 980eddfaa00b3a5a19a7e90ae3e7f35d9e538ff8e5a99fb47787fbe0593035e3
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
  selection: I reviewed the yeast carnitine shuttle, its four exact protein mappings,
    the earlier findings, the generated page and the exported graph. I compared the
    full-length and shortened Cat2 constructs, the substrate panel and the assignment
    of the mouse acetyl-CoA contacts to yeast proteins.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_PWY3O-4
checks:
- check_id: render-pages
  name: just render-pages
  command: just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: Rendered all 330 records.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: sssom-export
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All source mappings agree with the earlier export.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: kgx-export
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/m5-yat2-acetyl-transfer-0101/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/m5-yat2-acetyl-transfer-0101/kgx
  status: passed
  required: true
  exit_code: 0
  summary: The independently exported 21,122 edges and 6,877 nodes match the page
    downloads.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: lint
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Ruff checks passed.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: validate-strict
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: The closed schema validated 330 records.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: check-identifiers
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: All identifier and label policies passed for 330 records.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: validate-history
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: History checks passed for all record events.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: check-pages
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 330 records agree with the generated pages.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: validate
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Project validation passed for all 330 records.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: test
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8527 passed, 3 skipped, 22 warnings.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: The curation commit passed whitespace checks.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/carnitine-shuttle.yaml
  locator: All participants, reactions, edges, endpoint qualifiers, evidence, references
    and mappings.
  accessed_at: '2027-01-01T22:27:29.702941Z'
  support: supports
  snapshot_sha256: fe2865bf71da3eaf899c56152cfc8ea35edee6bef02de6a36417885e147ad172
  summary: The yeast carnitine shuttle contains 71 participants, 16 reactions and
    221 edges. The 46 predictions retain their previous status. The lysate reaction
    has two qualified Cat2 endpoints, four material roles and no assigned compartment.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20270101T174636Z-yeast-carnitine-balance/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2027-01-01T22:27:29.702941Z'
  support: context_only
  snapshot_sha256: 322ddea1f296c3253d9eb16f6345ed409e82c6ed7ada8e2cb1bf61906ec560ee
  summary: The previous review compared separate transport steps with exchange. Both
    could give the same balance. The roles of Yat2, the membrane face accessible to
    Yat1 and the two membrane transfers remained open.
- evidence_id: projection
  kind: record_content
  reference: pages/records/gomodel_YeastPathways_PWY3O-4.html
  locator: Rendered carnitine shuttle record, history, diagram, graph downloads, browser,
    map, index and mappings.
  accessed_at: '2027-01-01T22:27:29.702941Z'
  support: supports
  summary: All 221 graph links resolve to the expected entries, including separate
    links for the two forms of Cat2 tested in FY23. The export retains 2,389 direct
    and 328 endpoint evidence entries. The other 20,901 edges, all 6,876 pre-existing
    nodes and the protein mappings remain unchanged.
  snapshot_sha256: acddbf19494921e989b8e5daf9be3eb12aaacf52922342857ef2a31993e7137c
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/yeast-cat2-acetyl-transfer-0101-application.json
  locator: Application report for the carnitine shuttle, Rhea identifier update, changed
    sections, source checks and history.
  accessed_at: '2027-01-01T22:27:29.702941Z'
  support: supports
  snapshot_sha256: 39802246e041e0f5b6341ad375e386494d24c5e764b178a4dd38d0e96ffe190b
  summary: The edit adds the forward reaction RHEA:21137 and six edges. It revises
    evidence for three model edges and expands the description of the thesis material
    inspected. The authority update adds one approved directional term.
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
- evidence_id: cat-target-termini
  kind: primary_source
  reference: PMID:7628448
  locator: Figure 3A–D and legend, p. 3475. Compare the activity measurements in Table
    I on p. 3474. / Elgersma et al., pp. 3474–3475, Table I, ΔN-CAT-ΔC and Figure
    3 legend
  snapshot_sha256: e836da6e3b34f6b031da646831a6dcf8ef68edabdf94045f6eadfb3f0082767b
  support: supports
  summary: Under the same CTA1 promoter, retention of the N terminus gave a mitochondrial
    activity peak with or without AKL. Removing the N terminus gave a peroxisomal
    peak with or without AKL. Total activities differed across these four preparations.
    The double truncation was expressed from the CTA1 promoter in ycat. It retained
    3,350 nmol/min/mg total activity. The panel D peak represents activity of a modified
    protein rather than the distribution of a wild-type isoform.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-sequence
  kind: database
  reference: UniProtKB:P32796
  locator: '#/sequence/value, positions 661–670. Compare the second AUG at residue
    23 and the terminal motif at 668–670. / #/comments/4/isoforms/1, #/features/10,
    #/sequence/value / /genes/0, /organism/taxonId and /uniProtKBCrossReferences/18
    / #/features/2, #/sequence/value'
  snapshot_sha256: 717133392614b96c97f4865e363465aeec8ca1c60da21a65ef63b7222135a7e6
  support: supports
  summary: The last ten residues of the reference Cat2 are ENENKRKAKL. The peroxisomal
    isoform annotation removes the N-terminal 22 residues and retains this sequence.
    The last nine residues match the native portion of both binding probes. The peroxisomal
    isoform P32796-2 lacks residues 1–22. The next methionine is residue 23 of the
    displayed 670-residue sequence. The annotated event is alternative initiation.
    The reviewed S288C CAT2 entry lists CAT and YCAT as synonyms, YML042W as the ordered
    locus and SGD:S000004506 as the gene identifier. The microbody targeting motif
    spans residues 668–670. The terminal twelve residues match the Cat2 sequence in
    S1 Table of PMID 38377076 and end in AKL.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-acetate
  kind: primary_source
  reference: PMID:40012703
  locator: Figure 2a–d and caption, p. 13, and Methods, pp. 23–26, on yeast cultures
    and MS analysis. / Figure 2 legend on p. 13 and MS data analysis on p. 26. Compare
    supplemental Table S1c, row 252.
  snapshot_sha256: 66713a79a455653711d7725f222224599cd4d359e6aa5f744ce485ed15c17b47
  support: supports
  summary: The authors compared acetate-grown BY4741 cells with and without PEX3.
    The RNA and protein data come from the same samples, with three biological replicates.
    The 0.05 threshold in Table S1 is nominal. The reported nonzero Pex3 ratio reflects
    data processing in the proteomics analysis. It does not supersede the absence
    of Pex3 in the deletion blot. The measurements cover whole cells.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-group
  kind: primary_source
  reference: DOI:10.15698/mic2025.02.842
  locator: Table S1a, B3075:E3075 and M3075:V3075, S1b, B4262:I4262, S1c, A3110:N3110
    and S1d, row 3109.
  snapshot_sha256: c30cde9ad3e2307a0686a3614d26f9ad7d35b8bdfcadcd33d9a93282c5f7908d
  support: supports
  summary: The Cat2 protein group contains P32796 and P32796-2. The pex3 to wild-type
    protein ratio was 1.018 (P = 0.709) and the CAT2 transcript ratio was 0.970 (P
    = 0.766). The assay combines both forms and does not establish equal abundance
    in either compartment.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-copies
  kind: primary_source
  reference: PMID:41686312
  locator: PMC12904895, Methods, Sec3, Sec4 and Sec8, and Results, Par13 / PMC12904895,
    Table 1, YML042W and Results Par34 / Table 1, YDR244W row for Pex5, oleate and
    glucose columns for mean and standard deviation.
  snapshot_sha256: 34528871c1d47cb9f5e7a96f1a85e86f2739046c3d9a742c739e1c5dc9c804a5
  support: supports
  summary: BY4741 whole-cell lysates from four independent cultures per carbon source
    were analyzed by LC–MS. The proteomic ruler estimates protein copies per cell.
    Neither the organelle fraction nor the fraction of active protein was measured.
    The estimates for Cat2 were 37,451 ± 5,498 copies per cell on oleate and 2,574
    ± 2,130 on glucose, a reported 14.5-fold ratio. The calculation covers whole cells
    and cannot assign copies to either form. The authors estimated 274 ± 54 copies
    of Pex5 per cell on oleate and 49 ± 18 on glucose. These whole-cell estimates
    do not resolve the peroxisomal fraction.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-model
  kind: database
  reference: gomodel:YeastPathways_PWY3O-4
  locator: ./YeastPathways_PWY3O-4.json#/facts/21/annotations and /individuals/27/type.
    Compare /facts/24 and /facts/10.
  snapshot_sha256: 7a6999245e9265f2167d6e47c7565adb17433ad26611f1a877dc79564279523b
  support: supports
  summary: The model identifies carnitine as an input at fact 21. The annotations
    provide a contributor, date and provider but no evidence link. The location in
    fact 24 and the Yat2 assignment in fact 10 are separate computational claims.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-import
  kind: primary_source
  reference: PMID:7628448
  locator: Table II, p. 3474, three columns for the two import controls and the doubly
    truncated enzyme. / Elgersma et al., pp. 3474–3476, Table II, Figure 3D and Figure
    5
  snapshot_sha256: e836da6e3b34f6b031da646831a6dcf8ef68edabdf94045f6eadfb3f0082767b
  support: supports
  summary: In the pas10 ycat strain the organellar fraction contained 5–15% of both
    the truncated Cat2 activity and the type 1 marker, but 50–70% of thiolase activity.
    In pas7 ycat the thiolase value was 1–10% while truncated Cat2 retained the 40–60%
    distribution seen in ycat. After removal of both targeting sequences the activity
    peak still followed the peroxisomal marker. The organellar fraction contained
    40–60% of activity in ycat and pas7 ycat, versus 5–15% in pas10 ycat. The PAS10
    two-hybrid signal also persisted after AKL removal.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-library
  kind: primary_source
  reference: PMID:36122347
  locator: Yeast library preparation and automated fluorescence microscopy, plasmid-borne
    receptor alleles and N-terminal library. / Figure 4A, category 3, and panel E,
    GFP-Cat2, Pex3-mCherry and merged columns.
  snapshot_sha256: bd1fa2735e570da2205d22c420199da9eab3f4e6c202ccf54122de229e0a8790
  support: supports
  summary: The recipient lacked chromosomal PEX5 but expressed a receptor allele from
    a plasmid. The Cat2 reporter placed GFP at its N terminus under a common promoter.
    This design does not reproduce the native transcription starts or test the unmodified
    mitochondrial targeting sequence. The authors scored Cat2 as peroxisomal with
    wild-type Pex5 and with Pex5 S507D/S523D. Puncta overlapped the peroxisomal marker
    in both comparisons and in the double alanine control. These images do not measure
    an import rate.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-competition
  kind: primary_source
  reference: PMID:32817524
  locator: Results introducing Figure 4, Figure 4A–B and Methods on genomic GFP-PTS1
    fusions. / Figure 2C, discussion of targeting priority on both carbon sources,
    and Figure 2D–F controls.
  snapshot_sha256: 127d525711e0b010ed8f5616d055789dedfb4d39a183027c8b8aede9d9a63c6d
  support: supports
  summary: GFP with the last ten Cat2 residues retained efficient peroxisomal targeting
    under strong mCherry-SKL competition in glucose. The analogous Mdh3 fusion lost
    that advantage. This is a test of sufficiency in a reporter. The authors classify
    Cat2 as retaining targeting under competition on glucose and oleate. The sedimentation
    controls in Figure 2 compare four other cargoes. They do not quantify the distribution
    of Cat2.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-affinity
  kind: primary_source
  reference: PMID:32817524
  locator: Fluorescence Anisotropy methods, fluorescent Cat2 sequence. Compare the
    ten-residue description in the Results. / Figure 4C caption and Results on binding
    to full-length yeast Pex5.
  snapshot_sha256: 127d525711e0b010ed8f5616d055789dedfb4d39a183027c8b8aede9d9a63c6d
  support: supports
  summary: The listed Cat2 probe is FITC-YNENKRKAKL. Its tyrosine is an addition for
    concentration measurements, leaving nine native residues. The authors describe
    three independent experiments and a one-site fit. The fitted dissociation constant
    for the Cat2 peptide was 49.94 ± 4.1 nM. The mCherry-SKL peptide gave 9,844 ±
    1,177 nM. These values describe labeled peptides in vitro.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-crc1
  kind: primary_source
  reference: DOI:10.15698/mic2025.02.842
  locator: Table S1a, B2870:E2870 and M2870:V2870, S1b, B4732:I4732 and S1c, A2902:N2902.
  snapshot_sha256: c30cde9ad3e2307a0686a3614d26f9ad7d35b8bdfcadcd33d9a93282c5f7908d
  support: supports
  summary: Crc1 protein and CRC1 RNA ratios in the pex3 comparison were 1.027 (P =
    0.647) and 0.982 (P = 0.861). Whole-cell abundance of the carrier provides no
    estimate of the rate or direction of acetylcarnitine exchange.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-exchange
  kind: database
  reference: RHEA:49926
  locator: Rhea 142, 49926 substrates 49924_R and products 49924_L. Participant_49924_compound_8726_out,
    Participant_49924_compound_8726_in and both 4231 participants.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved reaction moves CHEBI:75659 inward while CHEBI:16347 moves
    outward. Each side has one copy of each species. The generic ester has formula
    C8H14NO4R. With a methyl substituent the neutral formula becomes C9H17NO4, matching
    the acetyl ester.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-yat1
  kind: primary_source
  reference: DOI:10.15698/mic2025.02.842
  locator: Table S1a, B331:E331 and M331:V331, S1b, B972:I972 and S1c, A334:N334.
  snapshot_sha256: c30cde9ad3e2307a0686a3614d26f9ad7d35b8bdfcadcd33d9a93282c5f7908d
  support: supports
  summary: The YAR035W row gives a Yat1 protein ratio of 0.876 (nominal P = 0.037)
    and YAT1 RNA ratio of 0.794 (P = 0.136) for pex3 relative to wild type. The protein
    change was small. The study did not separate the two faces of either mitochondrial
    membrane.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-yat2
  kind: primary_source
  reference: DOI:10.15698/mic2025.02.842
  locator: Table S1a, B1344:E1344 and M1344:V1344, S1b, B1706:I1706 and S1c, A1359:N1359.
  snapshot_sha256: c30cde9ad3e2307a0686a3614d26f9ad7d35b8bdfcadcd33d9a93282c5f7908d
  support: supports
  summary: P40017 was detected in the acetate comparison. The Yat2 protein ratio was
    0.943 (P = 0.220) and YAT2 RNA ratio was 0.881 (P = 0.265) for pex3 relative to
    wild type. Presence of the protein in cells is distinct from measurable turnover.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-gene
  kind: database
  reference: Entrez:852803
  locator: Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, Gene-ref_db, Org-ref_db
    and RefSeq Gene-commentary accessions.
  snapshot_sha256: ed1c6134cb4885ac01d4cb56cfed93d97de095867b1e818e23dcd0cbf47a3963
  support: supports
  summary: The HNM1 locus of S288C is YGL077C, NCBI Gene 852803 and SGD:S000003045.
    The record links NM_001180942.1 and NP_011438.1 to this locus. The species and
    strain assignment uses taxon 559292.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-hnm1
  kind: database
  reference: UniProtKB:P19807
  locator: '#/genes/0 and #/uniProtKBCrossReferences/5, 20 and 23. Compare NCBI Gene
    852803. / #/organism/taxonId, #/genes/0, #/sequence/length, #/uniProtKBCrossReferences/20,
    #/uniProtKBCrossReferences/23'
  snapshot_sha256: 3afe34c985cc2dace35e690e7d0a9899cdfd076eaebca09c77ca4c6bcface009
  support: supports
  summary: The reviewed Hnm1 entry links the protein to the same HNM1 gene, SGD identifier,
    RefSeq protein and mRNA. The reference sequence identifies the gene product. Transcript
    measurements and protein activity remain separate observations. HNM1 maps to YGL077C,
    SGD:S000003045 and GeneID 852803 in the reviewed S288C record. The reference chain
    has 563 residues. Deletion phenotypes do not verify the full sequence of a different
    strain or a plasmid product.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-uptake
  kind: primary_source
  reference: PMID:23755272
  locator: PMC3670898, Results s3c, Figure 3A and s3d, Figure 4 / PMC3670898, Results
    s3c, text and Figure 3B / PMC3670898, Methods s2a, Table 1, BY4741 parent, agp2Δ
    and hnm1Δ rows
  snapshot_sha256: 565a8f81e346efb8b60545ea63a4b953d422b2cf9f8426555152e950cbc0dacb
  support: supports
  summary: HNM1 transcript was barely detectable in agp2Δ while ACT1 remained comparable.
    Multiplex expression analysis also found lower HNM1 expression. This supports
    an indirect contribution of Agp2 to uptake. Loss of HNM1 reduced the velocity
    of carnitine uptake by 40–50% relative to the parent. The authors report complete
    deficiency in agp2Δ. Hnm1 alone does not account for the Agp2-dependent signal.
    The hnm1Δ strain carries a KANMX replacement in BY4741. The table lists URA3 and
    KANMX versions of agp2Δ. The uptake figure does not specify which AGP2 replacement
    it used.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-bands
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0065717.g003
  locator: Figure 3A, HNM1 and ACT1 lanes. Compare Figure 3B, parental and single-deletion
    time courses.
  snapshot_sha256: b8ed8d9099d69c85dd8c84b2d746f0f4a76694352b915c471f07fbc21c97443f
  support: supports
  summary: The 643 bp HNM1 product was faint in the agp2 lane compared with the parent.
    Both lanes retained the 375 bp ACT1 product. In the uptake panel the hnm1 strain
    retained activity above the agp2 trace.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-transcripts
  kind: primary_source
  reference: PMID:23755272
  locator: PMC3670898, Results s3d, paragraph on multiplex measurements, Figure 4
    and Discussion of the proposed model in Figure 7. / Results, first paragraph after
    Figure 3, three microarray experiments and transporter gene cluster. / PMC3670898,
    Discussion, proposed model accompanying Figure 7
  snapshot_sha256: 565a8f81e346efb8b60545ea63a4b953d422b2cf9f8426555152e950cbc0dacb
  support: supports
  summary: The multiplex analysis compared 24 genes. HNM1 was among those with lower
    expression in agp2 cells. The authors report no such response for ACT1, FES1,
    AGP1, PDR13 or ZOU1. They leave the upstream ligand unresolved. The AGP2 deletion
    affected many transcripts including other membrane transporters. The HNM1 response
    does not imply direct promoter recognition or identify a carnitine-specific signal.
    The authors propose regulation through HNM1 expression. They leave the activating
    ligand uncertain. The expression response cannot distinguish all additional routes
    of Agp2-dependent uptake.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-pas10
  kind: database
  reference: UniProtKB:P35056
  locator: '#/genes/0/geneName, #/genes/0/synonyms/0 and #/uniProtKBCrossReferences/25
    / #/primaryAccession, #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/25
    and #/sequence/length / #/comments/0/texts/0 and #/sequence/value'
  snapshot_sha256: 7aa6d30f5f32e55b27ed8dd8ecc136e9cc9959386abaf3947ea55b12a839ed70
  support: supports
  summary: PAS10 is an earlier symbol for PEX5 at YDR244W. The reviewed yeast entry
    links the gene to SGD:S000002652. The reviewed S288C entry for Pex5 links YDR244W
    to SGD:S000002652. Its reference protein contains 612 residues. Pex5 is a receptor
    for proteins with a C-terminal type 1 targeting signal. The S288C sequence has
    serine at positions 507 and 523. This annotation does not identify which possible
    cargoes bind directly.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-hybrid
  kind: primary_source
  reference: PMID:7628448
  locator: Figure 5 and legend, p. 3476, both GAL4 fusions and the two single-insert
    controls. See also Results on p. 3475.
  snapshot_sha256: e836da6e3b34f6b031da646831a6dcf8ef68edabdf94045f6eadfb3f0082767b
  support: supports
  summary: The PAS10 activation-domain fusion gave a positive reporter with either
    N-terminally truncated Cat2 bait in PCY2, including the one lacking AKL. The two
    displayed single-insert controls were negative. The experiment does not locate
    the additional recognition site.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-loss
  kind: primary_source
  reference: PMID:38377076
  locator: Results on deletion of PEX5, Figure 3A–D and legend. Compare the Pxp2 comparison
    in panel C.
  snapshot_sha256: 664c3939108390004216ee4ad741468e4c02b52204b935057acf2a8619260abf
  support: supports
  summary: Deleting PEX5 lowered the fraction of peroxisomes near mitochondria while
    increasing the number of peroxisomes per cell. The Pex3-GFP comparison tests general
    organelle positioning without selectively removing Cat2.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-counts
  kind: primary_source
  reference: DOI:10.1371/journal.pbio.3002508
  locator: S1 Data, s027.xlsx, sheets 3B and 3D, A2:C16 and A17:C31. Figure 3B and
    D, three experiment labels. / S4 Table, s026.xlsx, S. cerevisiae rows 68–69, and
    Figure 3A.
  snapshot_sha256: a57a5d2c4e305ada94d303584270ddcb992c1ab60135808c387854cedc4dc262
  support: supports
  summary: The mean proximity fraction was 0.596 in controls and 0.472 with PEX5 deleted.
    Mean peroxisome counts rose from 3.48 to 5.69 per cell. Each estimate averages
    the three experiment means with five values per experiment. The BY4741 derivatives
    YEB552 and YEB554 carry Pex3-GFP and a red Tim50 marker. YEB554 also has a PEX5
    disruption. Pex3 is the reporter in this comparison.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-depletion
  kind: primary_source
  reference: PMID:38377076
  locator: Figure 3E–G and legend, Results on rapid Pex13 depletion. / PMC10906886,
    Results, Pex13 depletion, Figures 3F–I and S5
  snapshot_sha256: 664c3939108390004216ee4ad741468e4c02b52204b935057acf2a8619260abf
  support: supports
  summary: The tagged Pex13 signal fell after auxin treatment while Por1 remained
    visible. The red matrix reporter became more diffuse. Matrix targeting was still
    visible in the tagged strain before depletion. Pex13 depletion reduced the fraction
    of peroxisomes near mitochondria in the presence and absence of overexpressed
    Cat2. This effect implicates the import system and does not selectively test binding
    by Cat2.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-tag
  kind: primary_source
  reference: DOI:10.1371/journal.pbio.3002508
  locator: S4 Table, s026.xlsx, S. cerevisiae row 38, Plamids row 47, and Figure 3E–I.
    / S1 Data, s027.xlsx, 3G, A2:D49, four groups of three experiments with four values
    each. Figure 3G, Ant1-YFP and RFP-PTS.
  snapshot_sha256: a57a5d2c4e305ada94d303584270ddcb992c1ab60135808c387854cedc4dc262
  support: supports
  summary: YEB163 carries the Pex13 degron and HA tag with Ant1-YFP and Tim50-CFP
    in a BY4741 background. Panel I adds Cat2-RFP-HA-PTS to the comparison shown in
    H. Mean reporter correlation with the peroxisome marker was 0.326 without auxin
    and 0.173 with auxin in the Pex13-tagged cells. The control means were 0.560 and
    0.575, respectively. The reporter is a general import control.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-proximity
  kind: primary_source
  reference: DOI:10.1371/journal.pbio.3002508
  locator: S1 Data, s027.xlsx, sheets 3H, 3I and S5C, columns A–E, treated rows 2–16,
    32–46 and 62–76. See Figures 3H–I and S5C. / S1 Data, s027.xlsx, sheets 3H, 3I
    and S5C, columns A–C in rows 27–31, 57–61 and 87–91.
  snapshot_sha256: a57a5d2c4e305ada94d303584270ddcb992c1ab60135808c387854cedc4dc262
  support: supports
  summary: Without the Cat2 reporter, mean proximity fractions at zero, two and four
    hours of Pex13 depletion were 0.649, 0.438 and 0.467. With the reporter they were
    0.810, 0.527 and 0.565. The treated control carrying the reporter without the
    degron gave 0.796, 0.764 and 0.741. Each value averages three experiment means.
    For four hours without auxin, five entries carry replicate label 1 and ten carry
    label 3. None has label 2. These rows were excluded from the recalculated time
    series.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-background
  kind: primary_source
  reference: DOI:10.1371/journal.pbio.3002508
  locator: S4 Table, s026.xlsx, S. cerevisiae row 18 and Plamids rows 46–47. Compare
    Figure 6D and S11A Figure. / S1 Table, s023.xlsx, Tabelle1 row 3, S4 Table, s026.xlsx,
    S. cerevisiae rows 30–31 and Plamids rows 46–47
  snapshot_sha256: a57a5d2c4e305ada94d303584270ddcb992c1ab60135808c387854cedc4dc262
  support: supports
  summary: YTS364 has the mdm10 disruption and Ant1-YFP and Tim50-CFP markers in a
    BY4741 background. The plasmid table distinguishes the TEF1-driven Cat2-RFP-HA-PTS
    reporter from Cat2-RFP-HA without the terminal signal. The YML042W entry ends
    in AKL. The BY4741 list distinguishes chromosomal Cat2-3×Myc-PTS in YTS563 from
    TEF1-driven expression in YTS567. The separate RFP-HA comparison uses pJH12 without
    exposed PTS and pJH11 with it.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-assembly
  kind: database
  reference: UniProtKB:P18409
  locator: '#/comments/0/texts/0 and #/comments/3'
  snapshot_sha256: a9321f47bd4dbd775ce916f4058014f9741d3132388ed58356510911a576bef6
  support: supports
  summary: The reviewed Mdm10 entry describes functions in ERMES and in assembly of
    the mitochondrial import machinery. An effect of MDM10 loss on Cat2 distribution
    need not involve a direct interaction with Cat2.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-shift
  kind: primary_source
  reference: PMID:38377076
  locator: Figure 6D legend and Results on competing targeting signals, comparison
    with Figures 6E–G. / PMC10906886, Figure 6D and accompanying Results, Cat2 versus
    Pxp2 localization
  snapshot_sha256: 664c3939108390004216ee4ad741468e4c02b52204b935057acf2a8619260abf
  support: supports
  summary: The figure identifies Cat2-RFP-HA-PTS as the reporter, shortened to Cat2-RFP-PTS
    in the text. The other reporters in panel E showed reduced mitochondrial targeting
    with preserved peroxisomal targeting. The effect on Cat2 therefore does not describe
    every dual-targeted protein. In mdm10 deletion cells, the authors observed mitochondrial
    retention of the tagged Cat2 reporter and reduced peroxisomal targeting. Their
    quantification of Pxp2 foci in Figure 6G concerns a different protein.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-images
  kind: primary_source
  reference: DOI:10.1371/journal.pbio.3002508
  locator: Figure 6D and S11A Figure, control and mdm10 rows. Compare Figure 6G and
    the S1 Data sheet names. / g006.jpg Figure 6D and s011.tif S11A, control and Δmdm10
    rows
  snapshot_sha256: a57a5d2c4e305ada94d303584270ddcb992c1ab60135808c387854cedc4dc262
  support: supports
  summary: The comparisons show red Cat2 fluorescence relative to Ant1 and Tim50.
    Sheet 6G reports Pxp2 measurements. The spreadsheet contains no sheet 6D with
    a quantitative Cat2 comparison. Cat2-RFP-HA-PTS shows less overlap with Ant1-YFP
    in the deletion images. The mitochondrial pattern remains visible. The images
    give a qualitative comparison without a counted Cat2 import rate.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-scoring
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
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-site
  kind: database
  reference: GO:0160189
  locator: '#/results/0/definition/text and #/results/0/aspect'
  snapshot_sha256: 93b9bb8ec553f6ecd91cab387f16ce3b593a25f4c264b371b0ad478adcb3f66e
  support: supports
  summary: The peroxisomal–mitochondrial contact site is defined at the peroxisomal
    and outer mitochondrial membranes. The assay uses organelle markers and does not
    resolve the membrane gap.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-tether
  kind: database
  reference: GO:0160190
  locator: '#/results/0/definition/text and #/results/0/aspect'
  snapshot_sha256: 7382fd57d7e491699ae621567d85d261ee67ffe5f25aad603aa9efe1096cb0b0
  support: supports
  summary: This molecular function requires binding that brings the two membranes
    together. A change in the fraction of neighboring peroxisomes does not alone establish
    that function.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-query
  kind: primary_source
  reference: DOI:10.1515/hsz-2022-0168
  locator: Table 5, p. 15, SC368 and the SWAT-GFP library. Compare the separate yMS4585
    query.
  snapshot_sha256: fa7978a845a481c8411fcb5be17fe7403583412fb44aec0d3c3b5a0a8885b4f5
  support: supports
  summary: The receptor screen combined the Pex3-mCherry marker with a yeast library
    bearing N-terminal GFP. The separate GFP-Mdh3 deletion query is not a Cat2 test.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-probe
  kind: primary_source
  reference: PMID:36122347
  locator: Figure 5A–D legend, Cat2 replicate count, and Methods on fluorescence anisotropy.
    / Figure 5D, annotations on the blue and red curves. The Results round the wild-type
    uncertainty to 11.3 nM.
  snapshot_sha256: bd1fa2735e570da2205d22c420199da9eab3f4e6c202ccf54122de229e0a8790
  support: supports
  summary: The fluorescent Cat2 probe comprised an added tyrosine followed by NENKRKAKL.
    The authors used a one-site fit and report three independent experiments for this
    peptide. The substitutions in the receptor mimic charge and do not measure endogenous
    phosphorylation. The fitted dissociation constant for the Cat2 probe rose from
    115.7 ± 11.25 nM with wild-type Pex5 to 896.5 ± 195.1 nM with S507D/S523D. The
    decrease in affinity did not correspond to a detectable targeting defect for this
    reporter.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-docking
  kind: database
  reference: UniProtKB:P80667
  locator: '#/comments/0/texts/0 and #/genes/0 / #/features/4 and #/sequence/length'
  snapshot_sha256: a48ff06464c2ad4946bd2806b5b7d781f53a0a26f6e34a26ec8ea4aff2fe226b
  support: supports
  summary: The reviewed entry identifies Pex13, also called Pas20, as a component
    of the matrix protein import machinery. Its function comment concerns proteins
    bound to receptors, including Pex5. It does not assign a role in metabolite exchange.
    The reference SH3 annotation covers residues 306–372 of 386. The fusion fragment
    tested for receptor binding includes flanking sequence.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-fusions
  kind: primary_source
  reference: PMID:8858167
  locator: Fusion constructs on p. 113, Results on p. 116 and Figure 8A and legend
    on p. 120. / Figure 8C on p. 120, lanes 7–9, and Discussion on p. 119.
  snapshot_sha256: 18d621415d0028e494c299811dc3ad31b9bb12f04e3501ba827f143af70c9614
  support: supports
  summary: The Pex13 fragment spanning residues 286–386 gave a two-hybrid signal with
    Pex5. The Results and figure legend assign the DNA-binding and activation domains
    to opposite partners. The signal does not resolve the orientation. GST-Pex5 retained
    the MBP fusion bearing the Pex13 SH3 region in lane 8. MBP alone and the GST control
    were negative. The authors leave open whether the contact is the first docking
    event or a later step. The assay did not test Cat2.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-mdm10
  kind: database
  reference: UniProtKB:P18409
  locator: '#/primaryAccession, #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/25
    and #/sequence/length / #/comments/3/subcellularLocations/0/location and #/uniProtKBCrossReferences/38
    / #/uniProtKBCrossReferences/0 and #/sequence/length'
  snapshot_sha256: a9321f47bd4dbd775ce916f4058014f9741d3132388ed58356510911a576bef6
  support: supports
  summary: The reviewed S288C entry for Mdm10 links YAL010C to SGD:S000000008. Its
    reference protein contains 493 residues. The S288C entry gives SL-0172 for Mdm10.
    The SGD assignment to GO:0005741 cites the direct assay in PMID 8089171. The reviewed
    entry links EMBL X80874 and CAA56842.1 to the 493-residue reference protein.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-morphology
  kind: primary_source
  reference: PMID:8089171
  locator: Figures 2 and 3 on p. 1365. Compare the deletion control in Figure 6. /
    Figure 6 on p. 1367, wild type and null, mitochondrial fractions and antibody
    specificity.
  snapshot_sha256: 1009a94678806d8c75af56873fc704d5fb912066d3ca2abd98f129d3f1b0d367
  support: supports
  summary: The electron micrographs show enlarged mitochondria in mdm10-1 cells. The
    paper separately describes a disruption replacing most of the coding region. Mitochondrial
    morphology can change independently of measurements of cargo distribution. The
    lower band present in MYY290 disappeared in the null strain MYY503. The upper
    cross-reacting band remained. Mdm10 was enriched in the mitochondrial fraction.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-outer
  kind: primary_source
  reference: PMID:8089171
  locator: Figure 7 on p. 1368, separated membrane fractions and protease protection.
    / Figure 7 on p. 1368, carbonate extraction and detergent partitioning.
  snapshot_sha256: 1009a94678806d8c75af56873fc704d5fb912066d3ca2abd98f129d3f1b0d367
  support: supports
  summary: Mdm10 followed OM45 in the outer membrane fractions and separated from
    the inner membrane marker COX IV. It was protease accessible in mitochondria while
    cytochrome b2 remained protected. Mdm10 remained in the pellet after carbonate
    extraction and partitioned into detergent. These properties support integration
    into the membrane.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-markers
  kind: primary_source
  reference: PMID:8858167
  locator: Figure 4 on p. 117, Pcs60 and Fox3, and Figure 7 on p. 119, Pex11. / Methods
    on p. 113, Results on epitope tagging and Figure 3A on p. 115.
  snapshot_sha256: 18d621415d0028e494c299811dc3ad31b9bb12f04e3501ba827f143af70c9614
  support: supports
  summary: Both matrix markers became diffuse in cells lacking Pex13 and returned
    to puncta on complementation. Pex11-positive membranes persisted in the deletion.
    Matrix marker localization and the presence of membranes are distinct readouts.
    The N-terminal Myc fusion restored growth on oleate to the pex13 deletion strain
    derived from UTL-7A. The authors report that the C-terminal HA construct failed
    this test. That construct is distinct from the later depletion reporter.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-pex13
  kind: database
  reference: UniProtKB:P80667
  locator: '#/primaryAccession, #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/29
    and #/sequence/length / #/comments/3/subcellularLocations/0/location and #/uniProtKBCrossReferences/45'
  snapshot_sha256: a48ff06464c2ad4946bd2806b5b7d781f53a0a26f6e34a26ec8ea4aff2fe226b
  support: supports
  summary: The reviewed S288C entry for Pex13 links YLR191W to SGD:S000004181. Its
    reference protein contains 386 residues. The Pex13 entry gives SL-0203 and GO:0005778.
    The ComplexPortal annotation cites four direct assays including PMID 8858167.
    This entry and the paper share evidence.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-agp2
  kind: database
  reference: UniProtKB:P38090
  locator: '#/organism/taxonId, #/genes/0, #/sequence/length, #/uniProtKBCrossReferences/17,
    #/uniProtKBCrossReferences/20 / #/comments/0/texts/0 / #/uniProtKBCrossReferences/40'
  snapshot_sha256: 680240bdd2e8a1e1cf4349104e5242b937e0ecb287b3284383708a2534657f88
  support: supports
  summary: AGP2 maps to YBR132C, SGD:S000000336 and GeneID 852429 in the reviewed
    S288C record. The reference chain has 596 residues. Deletion phenotypes do not
    verify the full sequence of a different strain or a plasmid product. The reviewed
    function comment attributes transport to Agp2 based on PMID 10545096 and PMID
    12132580. The separate GO cross-reference cites the later regulatory interpretation.
    The SGD mutant-phenotype cross-reference assigns positive regulation of carnitine
    transport to Agp2 on the basis of PMID 23755272.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-pex3
  kind: database
  reference: UniProtKB:P28795
  locator: '#/primaryAccession, #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/21
    and #/sequence/length / #/comments/0/texts/0 and #/comments/3/subcellularLocations/0
    / #/comments/3/subcellularLocations/0/location and #/uniProtKBCrossReferences/37'
  snapshot_sha256: f19764d0045debf2608c16020e666d5b15b59855246d369d9f9eeafedb7ff1ae
  support: supports
  summary: The reviewed S288C entry for Pex3 links YDR329C to SGD:S000002737. Its
    reference protein contains 441 residues. The reviewed entry places Pex3 at the
    peroxisomal membrane and links it to peroxisome formation and membrane protein
    insertion. Loss of this protein can affect matrix enzymes indirectly. Pex3 has
    a reviewed membrane location, SL-0203. The SGD GO:0005778 annotation records a
    direct assay from PMID 1894692. This is distinct from the role of the tagged protein
    as a marker in the proximity and cargo studies.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-pellet
  kind: primary_source
  reference: PMID:8858167
  locator: Figure 6B on p. 118, carbonate extraction, pellet and supernatant. / Figure
    5A–C on p. 118, gradient markers and immunoblots. / Results on p. 115 and Figure
    6A on p. 118, double labeling.
  snapshot_sha256: 18d621415d0028e494c299811dc3ad31b9bb12f04e3501ba827f143af70c9614
  support: supports
  summary: Myc-Pex13 and Pex3 remained in the membrane pellet while Pcs60 and thiolase
    were released. This separates the membrane proteins from the matrix controls.
    Myc-Pex13 tracked the peroxisomal thiolase and catalase fractions rather than
    the mitochondrial fumarase peak. The larger gold particles marking Myc-Pex13 lay
    near the peroxisome boundary. The smaller thiolase particles labeled the matrix.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-response
  kind: primary_source
  reference: DOI:10.15698/mic2025.02.842
  locator: Supplemental PDF, Figure S1a–b, p. 2, and Table S3, p. 8. / Table S1c,
    A8:N8, and Table S1d, row 7. Compare S1a, B7:E7 and M7:V7, with S1b, B217:I217.
    / Supplementary Figure S2a–b, pp. 3–4, Pex5 and Pyc1, and panel e, PEX5 RNA.
  snapshot_sha256: c30cde9ad3e2307a0686a3614d26f9ad7d35b8bdfcadcd33d9a93282c5f7908d
  support: supports
  summary: The BY4741 control and pex3 strain both grew on acetate. In the deletion
    strain the authors found no Pex3 band by immunoblot. Plasmid complementation restored
    the band and growth on oleate. For YDR244W the pex3 to wild-type Pex5 protein
    ratio was 2.735 (P = 3.75e-05). The PEX5 RNA ratio was 1.184 (P = 0.0143). All
    three log₂ values for the protein group P35056 match between the normalized and
    imputed columns to six decimal places. All three Pex5 immunoblot values are above
    zero on the relative log scale. The Pex5 band and normalized mass spectrometry
    signal are stronger in the pex3 comparison. Panel e separately shows PEX5 RNA
    with and without complementation.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-numbering
  kind: primary_source
  reference: PMID:8089171
  locator: Figure 4 on p. 1366, legend and rows beginning at residues 301 and 351.
  snapshot_sha256: 1009a94678806d8c75af56873fc704d5fb912066d3ca2abd98f129d3f1b0d367
  support: supports
  summary: The legend gives X80874. The next printed start after 301 is 351 despite
    a line of 25 residues. The accession supports the identity without relying on
    the printed terminal numbering.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-collection
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/stream?query=taxonomy_id%3A559292+AND+reviewed%3Atrue&format=json&fields=accession%2Cprotein_name%2Cxref_sgd%2Ccc_cofactor%2Corganism_id%2Ccc_caution
  locator: 'S288C reviewed proteome, UniProtKB 2026_03, #/results/478, 2355, 1143
    and 802. Compare the individual entries in 2026_04.'
  snapshot_sha256: 1378282d22c5518215707964664b55946f468ba74a227a6ea1bbf27db69ddbc4
  support: supports
  summary: The reviewed collection links Mdm10, Pex13, Pex5 and Pex3 to the same yeast
    loci and SGD records as the individual entries. It identifies the S288C proteins
    without assigning their sequences to the experimental strains.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-cat2-image
  kind: database
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/80ea/9929924/795af3625a89/j_hsz-2022-0168_fig_004.jpg
  locator: Figure 4A, category 3, and panel E, GFP-Cat2, Pex3-mCherry and merged columns.
  snapshot_sha256: 4a8ca71fc00f2c7e60e741826e4b2ccea623d827766e08615b32b4605fd0dc95
  support: supports
  summary: The authors scored Cat2 as peroxisomal with wild-type Pex5 and with Pex5
    S507D/S523D. Puncta overlapped the peroxisomal marker in both comparisons and
    in the double alanine control. These images do not measure an import rate.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-cat2-curve
  kind: database
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/80ea/9929924/6519216b01f0/j_hsz-2022-0168_fig_005.jpg
  locator: Figure 5D, annotations on the blue and red curves. The Results round the
    wild-type uncertainty to 11.3 nM.
  snapshot_sha256: 17a9dff95c62a6f8c1f1d8db7d16bebafdc61ada659b260e40d2c09ad9f10752
  support: supports
  summary: The fitted dissociation constant for the Cat2 probe rose from 115.7 ± 11.25
    nM with wild-type Pex5 to 896.5 ± 195.1 nM with S507D/S523D. The decrease in affinity
    did not correspond to a detectable targeting defect for this reporter.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-mdm-index
  kind: database
  reference: https://europepmc.org/article/MED/8089171
  locator: Europe PMC MED 8089171, indexed abstract, mitochondrial morphology and
    the MDM10 product.
  snapshot_sha256: 8a8dc27a8b9104554cc9ac8233a580fef2e666f1f8a4606025844d010f238df4
  support: supports
  summary: The abstract places the gene product at the outer membrane and describes
    the large, round mitochondria in mutant cells. The band and fraction assignments
    come from the full article.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: cat-target-pex-index
  kind: database
  reference: https://europepmc.org/article/MED/8858167
  locator: Europe PMC MED 8858167, indexed abstract, binding and the deletion phenotype.
  snapshot_sha256: aff1c895f0da34f5290f1474f0accefee4dfabd6f85645544f6f5c2985b6f5d0
  support: supports
  summary: The abstract describes a peroxisomal membrane protein that interacts with
    the type 1 targeting receptor. The full article distinguishes the two fusion assays
    and the membrane and matrix markers.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: shuttle-fractions-cat2-ratios
  kind: primary_source
  reference: DOI:10.1038/s41467-017-00359-0
  locator: Supplementary Data 5, row 111, A–B, D–E, G–M (headings in row 2)
  snapshot_sha256: b31619df13a0b0b321f9f0e38b425e83f87534ad8ca1c7d454a356eb78f1d1f7
  support: supports
  summary: CAT2 (YML042W) has mean supernatant-to-pellet ratios of 13.59 after sonication
    and 22.97 after carbonate treatment. The soluble and peripheral scores are 0.9815
    and 0.0016, respectively. The integral score is zero.
  accessed_at: '2026-12-28T08:23:46.843089Z'
- evidence_id: shuttle-fractions-cat2-matrix
  kind: primary_source
  reference: DOI:10.1038/s41467-017-00359-0
  locator: Supplementary Data 5, row 111, G–J and N–Q (headings in row 2)
  snapshot_sha256: b31619df13a0b0b321f9f0e38b425e83f87534ad8ca1c7d454a356eb78f1d1f7
  support: supports
  summary: The authors classify Cat2 as soluble and place it in the matrix. The row
    does not resolve an isoform by its amino terminus or measure the direction of
    acetyl transfer.
  accessed_at: '2026-12-28T08:23:46.843208Z'
- evidence_id: shuttle-fractions-classes
  kind: primary_source
  reference: PMID:28819139
  locator: Results, quantitative mapping (Figures 1–2) and Methods, statistical model
    and prediction
  snapshot_sha256: 25bbbde34f60fcc7a047ba8fcdd8971f4ea9c76acaf3827007613aad3d21b2df
  support: supports
  summary: In YPH499-derived yeast, distributions between supernatant and pellet after
    two treatments informed a statistical classification into soluble, peripheral
    and integral proteins. The class scores are distinct from organelle sidedness.
  accessed_at: '2026-12-28T08:23:46.843300Z'
- evidence_id: shuttle-fractions-cat2-annotation
  kind: primary_source
  reference: PMID:28658629
  locator: Table S1, Results - Summary of Study, row 4825, A–B, F, H, M, Q, T, BE–BJ
    and row 2
  snapshot_sha256: 6ba5e58d420dccfa4369e75ce1c33796197fb236ac579bf43088004443da64e7
  support: supports
  summary: YML042W matches the Cat2 reference protein P32796. The inner membrane flag
    is in the GO annotation block. Ratios are reported for group 1029, but BH4825
    contains no experimental compartment assignment.
  accessed_at: '2026-12-28T08:23:46.846335Z'
- evidence_id: shuttle-fractions-yat1-outer
  kind: primary_source
  reference: DOI:10.1038/s41467-026-72525-2
  locator: Supplementary Data 1, 740 yeast mt proteins, A675–F675 and M675, headings
    in rows 3 and 5
  snapshot_sha256: db3dc2e60a57b4cd83b49abefb6ab330f518f0cb06950a7d5cdfae2798d4a5a9
  support: supports
  summary: YAR035W (Yat1) has an outer membrane consensus (MOM). The literature column
    cites PMID 18427809. The manual assignment and the DeepMito prediction agree.
    This is a classification, without a direct membrane-face measurement.
  accessed_at: '2026-12-28T08:23:46.846488Z'
- evidence_id: shuttle-fractions-selection
  kind: primary_source
  reference: PMID:42086547
  locator: Results, AP-MS profiling of mitochondrial proteins, Figure 1b and Supplementary
    Data 1 callout
  snapshot_sha256: 0676077f1719a62f1fca70f1b730fe46c652fe9a18c4b1e1c27fb09a98bcf54f
  support: supports
  summary: The authors selected a core of 740 mitochondrial proteins before constructing
    the interaction network. The compartment labels describe that initial set.
  accessed_at: '2026-12-28T08:23:46.846601Z'
- evidence_id: shuttle-fractions-yat1-topology-rule
  kind: primary_source
  reference: DOI:10.1038/s41467-026-72525-2
  locator: Supplementary Data 1, 740 yeast mt proteins, C675, H675–J675, M675, AF675–AJ675
    and column headings
  snapshot_sha256: db3dc2e60a57b4cd83b49abefb6ab330f518f0cb06950a7d5cdfae2798d4a5a9
  support: supports
  summary: The rule cell combines literature and a cysteine flag. The topology block
    marks CX. The curated outer membrane list and both large-scale survey fields are
    unfilled for Yat1. The row does not record a beta-barrel call.
  accessed_at: '2026-12-28T08:23:46.846701Z'
- evidence_id: shuttle-fractions-integration
  kind: primary_source
  reference: PMID:28819139
  locator: Results, Integrating a map of submitochondrial protein distribution, Figure
    4f
  snapshot_sha256: 25bbbde34f60fcc7a047ba8fcdd8971f4ea9c76acaf3827007613aad3d21b2df
  support: supports
  summary: The authors incorporated outer membrane and intermembrane space reference
    sets to assign compartments. A soluble classification alone does not distinguish
    matrix from intermembrane space.
  accessed_at: '2026-12-28T08:23:46.846778Z'
- evidence_id: shuttle-fractions-mdm10-identity
  kind: authority
  reference: UniProtKB:P18409
  locator: '#/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value,
    #/uniProtKBCrossReferences/25'
  snapshot_sha256: a9321f47bd4dbd775ce916f4058014f9741d3132388ed58356510911a576bef6
  support: supports
  summary: The S288C entry P18409 links MDM10, YAL010C and SGD:S000000008. This identifies
    the reference gene product without specifying the allele in a separate study.
  accessed_at: '2026-12-28T08:23:46.847383Z'
- evidence_id: shuttle-fractions-mdm10-outer
  kind: primary_source
  reference: DOI:10.1038/s41467-017-00359-0
  locator: Supplementary Data 5, row 415, A–B, D–E, I, M and N (headings in row 2)
  snapshot_sha256: b31619df13a0b0b321f9f0e38b425e83f87534ad8ca1c7d454a356eb78f1d1f7
  support: supports
  summary: MDM10 (YAL010C) has mean supernatant-to-pellet ratios of 0.341 and 0.209
    after sonication and carbonate treatment, respectively. The integral score is
    0.9705. The map places Mdm10 at the outer membrane.
  accessed_at: '2026-12-28T08:23:46.847591Z'
- evidence_id: shuttle-fractions-separation
  kind: primary_source
  reference: PMID:28819139
  locator: Results, Deciphering integral inner and outer membrane proteins, Figure
    4 and Methods, Identification of integral inner and outer membrane proteins
  snapshot_sha256: 25bbbde34f60fcc7a047ba8fcdd8971f4ea9c76acaf3827007613aad3d21b2df
  support: supports
  summary: For integral proteins the study compared outer membrane vesicles with total
    mitochondrial membranes. The final landscape distinguishes outer and inner membrane
    assignments.
  accessed_at: '2026-12-28T08:23:46.847672Z'
- evidence_id: shuttle-fractions-cat2-identity
  kind: authority
  reference: UniProtKB:P32796
  locator: '#/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value,
    #/uniProtKBCrossReferences/18'
  snapshot_sha256: 717133392614b96c97f4865e363465aeec8ca1c60da21a65ef63b7222135a7e6
  support: supports
  summary: The S288C entry P32796 links CAT2, YML042W and SGD:S000004506. This identifies
    the reference gene product without specifying the allele in a separate study.
  accessed_at: '2026-12-28T08:23:46.848177Z'
- evidence_id: shuttle-fractions-crc1-identity
  kind: authority
  reference: UniProtKB:Q12289
  locator: '#/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value,
    #/uniProtKBCrossReferences/21'
  snapshot_sha256: d45624dd4fbcdbc9dde401f3d52d2f082c989ae028a27c5140a8179b166c540f
  support: supports
  summary: The S288C entry Q12289 links CRC1, YOR100C and SGD:S000005626. This identifies
    the reference gene product without specifying the allele in a separate study.
  accessed_at: '2026-12-28T08:23:46.848486Z'
- evidence_id: shuttle-fractions-crc1-inner
  kind: primary_source
  reference: DOI:10.1038/s41467-017-00359-0
  locator: Supplementary Data 5, row 185, A–B, D–E, I, M and O (headings in row 2)
  snapshot_sha256: b31619df13a0b0b321f9f0e38b425e83f87534ad8ca1c7d454a356eb78f1d1f7
  support: supports
  summary: CRC1 (YOR100C) has mean supernatant-to-pellet ratios of 0.179 and 0.0732
    after sonication and carbonate treatment, respectively. The integral score is
    0.9175. The map places Crc1 at the inner membrane.
  accessed_at: '2026-12-28T08:23:46.848613Z'
- evidence_id: shuttle-fractions-crc1-combined
  kind: primary_source
  reference: PMID:28658629
  locator: Table S1, Results - Summary of Study, row 6015, A–B, F, H, M, T and BE–BJ
  snapshot_sha256: 6ba5e58d420dccfa4369e75ce1c33796197fb236ac579bf43088004443da64e7
  support: supports
  summary: YOR100C matches the reference carrier Q12289. The experimental submitochondrial
    field for protein group 1269 combines the intermembrane space and inner membrane.
    Column T is an annotation.
  accessed_at: '2026-12-28T08:23:46.850870Z'
- evidence_id: shuttle-fractions-yat1-identity
  kind: authority
  reference: UniProtKB:P80235
  locator: '#/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value,
    #/uniProtKBCrossReferences/19'
  snapshot_sha256: 924a32a9bcec388131a16aae963be5384d238aef8b8c60f1395706e61903ffc4
  support: supports
  summary: The S288C entry P80235 links YAT1, YAR035W and SGD:S000000080. This identifies
    the reference gene product without specifying the allele in a separate study.
  accessed_at: '2026-12-28T08:23:46.851083Z'
- evidence_id: shuttle-fractions-pex5-identity
  kind: authority
  reference: UniProtKB:P35056
  locator: '#/organism/taxonId, #/genes/0/geneName/value, #/genes/0/orderedLocusNames/0/value,
    #/uniProtKBCrossReferences/25'
  snapshot_sha256: 7aa6d30f5f32e55b27ed8dd8ecc136e9cc9959386abaf3947ea55b12a839ed70
  support: supports
  summary: The S288C entry P35056 links PEX5, YDR244W and SGD:S000002652. This identifies
    the reference gene product without specifying the allele in a separate study.
  accessed_at: '2026-12-28T08:23:46.851641Z'
- evidence_id: shuttle-fractions-pex5-pellet
  kind: primary_source
  reference: PMID:8858166
  locator: Figure 7A and Results, p. 105, Pex5p distribution in wild-type cells
  snapshot_sha256: 92f33a0a363416e58f9a19cd2214b5fdaa3788ac4ab311e4545ff4230a49c01a
  support: supports
  summary: In oleate-grown wild-type yeast, most full-length Pex5 signal was in the
    supernatant, with a smaller signal in the organelle pellet. Thiolase was enriched
    in the pellet.
  accessed_at: '2026-12-28T08:23:46.853017Z'
- evidence_id: shuttle-fractions-pex5-release
  kind: primary_source
  reference: PMID:8858166
  locator: Figure 7C and Results, p. 105, differential release
  snapshot_sha256: 92f33a0a363416e58f9a19cd2214b5fdaa3788ac4ab311e4545ff4230a49c01a
  support: supports
  summary: Pex5 followed cytosolic phosphoglucose isomerase during differential release.
    Most catalase was retained until later and the integral membrane control Pas21
    was largely retained throughout.
  accessed_at: '2026-12-28T08:23:46.854040Z'
- evidence_id: shuttle-fractions-pex5-estimate
  kind: primary_source
  reference: PMID:8858166
  locator: Discussion, p. 106, A Role for Pex13p and Pex5p in Peroxisomal Protein
    Import
  snapshot_sha256: 92f33a0a363416e58f9a19cd2214b5fdaa3788ac4ab311e4545ff4230a49c01a
  support: supports
  summary: The authors estimated that about 85% of Pex5 was cytosolic in the fractionation
    experiment. They proposed that the receptor delivers cargo to the peroxisomal
    membrane.
  accessed_at: '2026-12-28T08:23:46.855060Z'
- evidence_id: shuttle-fractions-pex5-survey
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (B) Cytosolic pool estimates, A1299–G1299 and M1299
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: P35056 (PEX5) has a mean cytosolic fraction of 0.4324 with standard deviation
    0.2402 across six measurements. The complementary 0.5676 is the combined noncytosolic
    fraction.
  accessed_at: '2026-12-28T08:23:46.855664Z'
- evidence_id: shuttle-fractions-pool-method
  kind: primary_source
  reference: PMID:41330938
  locator: Figure 1a–b, Results on unperturbed maps and Methods, Yeast strains and
    Cytosolic pool analysis
  snapshot_sha256: 40e548d5bca26c46d3fb4facf256c81a840314e065823a2c62e6334fab8c28bd
  support: supports
  summary: The study mapped unperturbed W303-derived yeast in three biological replicates
    with two technical replicates each. Cytosolic recovery used yield-weighted intensities
    across seven fractions. Leakage and sedimentation of soluble complexes can affect
    the estimate.
  accessed_at: '2026-12-28T08:23:46.855824Z'
- evidence_id: shuttle-fractions-pex5-annotation
  kind: authority
  reference: UniProtKB:P35056
  locator: '#/comments/3/subcellularLocations/0/location, #/comments/3/subcellularLocations/1/location'
  snapshot_sha256: 7aa6d30f5f32e55b27ed8dd8ecc136e9cc9959386abaf3947ea55b12a839ed70
  support: supports
  summary: The reviewed receptor entry lists both cytosol and peroxisomal matrix.
    The two fractionation comparisons here support cytosolic and peroxisome-associated
    pools without distinguishing the matrix from the membrane.
  accessed_at: '2026-12-28T08:23:46.855868Z'
- evidence_id: shuttle-fractions-pex5-gradient
  kind: primary_source
  reference: PMID:8858166
  locator: Figure 7B and Results, p. 105, density gradient
  snapshot_sha256: 92f33a0a363416e58f9a19cd2214b5fdaa3788ac4ab311e4545ff4230a49c01a
  support: supports
  summary: The sedimentable fraction of Pex5 followed peroxisomal 3-hydroxyacyl-CoA
    dehydrogenase. The mitochondrial succinate dehydrogenase peak was separate. This
    shows association with peroxisomes without resolving a membrane face or matrix
    entry.
  accessed_at: '2026-12-28T08:23:46.856903Z'
- evidence_id: shuttle-fractions-pex5-classifier
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (C) SVM predictions, A2193–F2193
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: The reference label and the medium-confidence classifier output for P35056
    are both peroxisomal. The separate flag marks a cytosolic pool exceeding 30%.
    The score does not quantify receptor occupancy within peroxisomes.
  accessed_at: '2026-12-28T08:23:46.857470Z'
- evidence_id: shuttle-fractions-markers
  kind: primary_source
  reference: PMID:41330938
  locator: Results on steady-state compartment markers, Figure 1 and Supplementary
    Data 2a–b
  snapshot_sha256: 40e548d5bca26c46d3fb4facf256c81a840314e065823a2c62e6334fab8c28bd
  support: supports
  summary: The study used annotations and matching classifications to define compartment
    markers. Predictions for these markers depend on the reference set. The separate
    pool estimates use the cytosolic fraction as well as the organelle fractions.
  accessed_at: '2026-12-28T08:23:46.857626Z'
- evidence_id: shuttle-fractions-raw-ratios
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC5561175.1/41467_2017_359_MOESM4_ESM.xlsx
  locator: Supplementary Data 2, rows 70, 321 and 362. D–E compared with S, AF, AS,
    BF, BS, CF, CS and DF.
  snapshot_sha256: 92817f80b8f41954a4379cd073a50efe3e829756663eedf792f718545d518a6b
  support: supports
  summary: Four published ratios per treatment reproduce each average for Cat2, Mdm10
    and Crc1. All eight Cat2 ratios favor the supernatant. All eight ratios for each
    membrane protein favor the pellet.
  accessed_at: '2026-12-28T08:23:46.858120Z'
- evidence_id: shuttle-fractions-outer-fraction
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC5561175.1/41467_2017_359_MOESM6_ESM.xlsx
  locator: Supplementary Data 4, rows 28 and 143, A–D. Individual datasets MQ, rows
    29 and 144.
  snapshot_sha256: bd00afb977bd5ce92b9fcc09f8d79fe0b18d7d6735c4343ca54c9131819b3000
  support: supports
  summary: The average relative outer membrane signal was 76.14 for Mdm10 and 0.276
    for Crc1 on the published scale. Neither protein is a tracer of acetylcarnitine.
  accessed_at: '2026-12-28T08:23:46.858193Z'
- evidence_id: shuttle-fractions-pool-reference
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM5_ESM.xlsx
  locator: Supplementary Data 2, reference rows 644, 1672, 3140, 3196 and 4474. Marker
    row 1545.
  snapshot_sha256: d78659c95201f2e44f4ddf2003b78908d410e9c4c19519cedc799fa82c84bead
  support: supports
  summary: Pex5 is a peroxisome marker. Cat2, Yat2, Yat1 and Crc1 have reference rows,
    but lack corresponding copy, cytosolic fraction and classifier entries in Supplementary
    Data 1. Their annotations are not new fraction measurements.
  accessed_at: '2026-12-28T08:23:46.858409Z'
- evidence_id: shuttle-fractions-bait
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC13350749.1/41467_2026_72525_MOESM4_ESM.xlsx
  locator: Supplementary Data 2, row 232, columns A–C. Compare Supplementary Data
    1, BC675–BD675.
  snapshot_sha256: 68201bdcf2f1fac7a6d7e38573c52f4940521bbf8b444003fc80cbda3a05e760
  support: supports
  summary: One Yat1 bait purification is listed. The successful column has a dash.
    A purification count alone gives neither a localization nor evidence of a recovered
    bait complex.
  accessed_at: '2026-12-28T08:23:46.858455Z'
- evidence_id: shuttle-fractions-network
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC13350749.1/41467_2026_72525_MOESM5_ESM.xlsx
  locator: Supplementary Data 3, 13716 HC PPI, B–F, YAR035W checked in both positions.
  snapshot_sha256: 8b3b6bd2d57316de20ff1dd45490955b2e52e165e01b398fc3da066efe890ee0
  support: supports
  summary: There are 91 unique high-confidence pairs involving Yat1. The source labels
    90 as co-fractionation and one as affinity purification. The pair with YER024W
    is absent from this high-confidence table.
  accessed_at: '2026-12-28T08:23:46.859666Z'
- evidence_id: shuttle-fractions-scores
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC13350749.1/41467_2026_72525_MOESM6_ESM.xlsx
  locator: Supplementary Data 4, 1,648 OMM-non-mt PPIs sheet, row 19, B–O.
  snapshot_sha256: bba051c828d349fa1232a7b68b371a469f23b8655cdf96d333365090338cd132
  support: supports
  summary: The Yat1–Yat2 pair is explicitly below threshold. The AP-MS and CF-MS values
    are 5.26 and 2.97. The displayed numbers sum to 8.23 while the combined column
    reads 8.24. The individual values govern the comparison.
  accessed_at: '2026-12-28T08:23:46.860604Z'
- evidence_id: shuttle-fractions-cutoffs
  kind: primary_source
  reference: PMID:42086547
  locator: Results, Defining high-quality mtPPIs, Figure 2a.
  snapshot_sha256: 0676077f1719a62f1fca70f1b730fe46c652fe9a18c4b1e1c27fb09a98bcf54f
  support: supports
  summary: The AP-MS cutoff was 5.34 and the co-fractionation cutoff was 3.12 in the
    respiratory comparison. Neither individual score for Yat1 and Yat2 passes its
    cutoff.
  accessed_at: '2026-12-28T08:23:46.860769Z'
- evidence_id: shuttle-fractions-subset
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC13350749.1/41467_2026_72525_MOESM9_ESM.xlsx
  locator: Supplementary Data 7, Final from previous sheet, rows 3334 and 4569. Figure
    3a sheet, columns B–M.
  snapshot_sha256: 8d3733c5e7eb5c35a0afdf56bd980f93ea41187648adf201bd5f47cdf9429549
  support: supports
  summary: The final labels are mitochondrial for Yat1 and cytosolic for Yat2. The
    outer membrane subset contains 81 of the 91 Yat1 pairs, all labeled as co-fractionation.
    No pair in the subset joins Yat1 and Yat2.
  accessed_at: '2026-12-28T08:23:46.862202Z'
- evidence_id: shuttle-fractions-prior-rule
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC13350749.1/41467_2026_72525_MOESM1_ESM.pdf
  locator: Supplementary Information, Supplementary Note 1, page 2.
  snapshot_sha256: 1154a97d49884e940ba07ec8fb9b184f66a0c5085e660bc61005a02cc6f279f8
  support: supports
  summary: The authors used literature, reference assignments and computational rules
    for classification. The cysteine screen addresses potential intermembrane space
    proteins. It does not measure exposure at the outer membrane.
  accessed_at: '2026-12-28T08:23:46.864667Z'
- evidence_id: shuttle-fractions-subsets
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC13350749.1/41467_2026_72525_MOESM2_ESM.pdf
  locator: Description of Additional Supplementary Information, entries for Data 1–4
    and 7.
  snapshot_sha256: 5ac728884d84c5c41251fceb5d33444112421d37506998a0bb33ddf950c1797a
  support: supports
  summary: The authors distinguish the core bait list, counts of purification attempts,
    final association network and validation subsets. Inclusion in the table of pairs
    seen by both approaches is a separate criterion from high confidence.
  accessed_at: '2026-12-28T08:23:46.865084Z'
- evidence_id: shuttle-fractions-network-abstract
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A42086547+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  locator: 'Europe PMC, MED 42086547, #/resultList/result/0/abstractText.'
  snapshot_sha256: 9ece7c0eb4cd02fa30665df44870c8d310a7a5074bbe8a5b6ec587d6897d5103
  support: supports
  summary: The yeast connectivity study combines two approaches to protein associations.
    Its general scope does not establish Yat1 topology or a catalytic function for
    Yat2.
  accessed_at: '2026-12-28T08:23:46.865246Z'
- evidence_id: shuttle-fractions-pex5-abstract
  kind: primary_source
  reference: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A8858166+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  locator: 'Europe PMC, MED 8858166, #/resultList/result/0/abstractText.'
  snapshot_sha256: 6dc6ba729e248321dafd4662c2c1e04048519e213688b5dab3d41736f72e4ab7
  support: supports
  summary: The summary distinguishes detection of the largely cytosolic receptor and
    its smaller peroxisome-associated pool from the proposed delivery model.
  accessed_at: '2026-12-28T08:23:46.865406Z'
- evidence_id: oleate-genetics
  kind: primary_source
  reference: PMID:43182557 https://doi.org/10.1016/j.bbadva.2026.100208
  locator: p. 7, Figure 6 and Results on the glyoxylate cycle, comparison of single
    and double deletions.
  summary: The authors report 47% of wild-type oleate oxidation in crc1Δ, 45% in pex11Δ
    and 15% in pex11Δ crc1Δ. The cit2Δ crc1Δ control retained 4% by their account.
  snapshot_sha256: 3c5963baefc626870bbd19979948cb45eb43f7488b3f7d80db0b892b2db3e017
  support: supports
  accessed_at: '2026-12-28T09:45:30.730904Z'
- evidence_id: oleate-readout
  kind: primary_source
  reference: PMID:43182557 https://doi.org/10.1016/j.bbadva.2026.100208
  locator: p. 7, Figure 6 and accompanying Results. See p. 10, octanoate and oleate
    oxidation measurements.
  summary: The oleate assay summed labeled carbon dioxide and acid-soluble products
    from [1-¹⁴C]oleate in whole yeast cells. It did not follow acetylcarnitine across
    a membrane.
  snapshot_sha256: 3c5963baefc626870bbd19979948cb45eb43f7488b3f7d80db0b892b2db3e017
  support: supports
  accessed_at: '2026-12-28T09:45:30.730904Z'
- evidence_id: oleate-strains
  kind: primary_source
  reference: PMID:43182557 https://doi.org/10.1016/j.bbadva.2026.100208
  locator: p. 9, Yeast strains, BY4742 deletion list and separate BJ1991 strains.
  summary: The authors list crc1Δ, cit2Δ crc1Δ, pex11Δ crc1Δ and pex11Δ cit2Δ in BY4742.
    They list pex11Δ in both backgrounds and omit the cit2Δ single mutant from the
    strain list.
  snapshot_sha256: 3c5963baefc626870bbd19979948cb45eb43f7488b3f7d80db0b892b2db3e017
  support: supports
  accessed_at: '2026-12-28T09:45:30.730904Z'
- evidence_id: oleate-plot
  kind: primary_source
  reference: PMID:43182557 https://doi.org/10.1016/j.bbadva.2026.100208
  locator: p. 7, Figure 6, C18:1 axis and three bars for pex11Δ cit2Δ, pex11Δ and
    cit2Δ. See the legend and adjoining Results.
  summary: The pex11Δ cit2Δ bar is near 22, the pex11Δ bar near 23 and the cit2Δ bar
    near 39 pmol per hour per million cells. The text reports no further decrease
    relative to cit2Δ. The legend specifies comparisons with wild type.
  snapshot_sha256: 3c5963baefc626870bbd19979948cb45eb43f7488b3f7d80db0b892b2db3e017
  support: supports
  accessed_at: '2026-12-28T09:45:30.730904Z'
- evidence_id: oleate-redox
  kind: primary_source
  reference: PMID:43182557 https://doi.org/10.1016/j.bbadva.2026.100208
  locator: p. 2, Figure 1C. See pp. 6–7, Figure 5B–C and the carnitine ester measurements.
  summary: The pathway diagram proposes acetylcarnitine export. Figure 5B shows rescue
    of oleate oxidation by the heterologous NAD carrier. Figure 5C uses targeted human
    CPT2 to report hydroxy and keto C16 species, distinct from the two-carbon ester.
  snapshot_sha256: 3c5963baefc626870bbd19979948cb45eb43f7488b3f7d80db0b892b2db3e017
  support: supports
  accessed_at: '2026-12-28T09:45:30.730904Z'
- evidence_id: oleate-text
  kind: primary_source
  reference: PMC13864015.1
  locator: Results, Pex11p also functions in the glyoxylate cycle, closing comparison.
    Data availability.
  summary: The machine-readable Results also use cit2Δ as the comparator. The authors
    offer data on request. No mutant-to-mutant significance test can be inferred from
    the plotted difference.
  snapshot_sha256: cdb14fa341d148c397a234c02494bda0a7c724fe77f3e52514d95fcc69b0fb70
  support: context_only
  accessed_at: '2026-12-28T09:45:30.730904Z'
- evidence_id: apex-compartments
  kind: primary_source
  reference: PMID:40524011 https://doi.org/10.1038/s44318-025-00486-1
  locator: Figure 1G–J, Figure EV1 and Results on the distribution of proteins between
    the two reporter preparations. Data availability, Dataset EV1.
  summary: The intermembrane space reporter recovered outer membrane proteins. Inner
    membrane proteins had mixed patterns. The authors link Dataset EV1 to PXD057245.
    An intermembrane space signal alone cannot distinguish the membranes.
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: context_only
  accessed_at: '2026-12-28T09:45:30.730904Z'
- evidence_id: apex-yat1
  kind: primary_source
  reference: PMID:40524011 https://doi.org/10.1038/s44318-025-00486-1
  locator: Dataset EV1, Description and Normalized signal sum, P80235 row 1113, AI,
    AJ, AS, AU and AV. All eight comparison sheets.
  summary: Five numerical signals occur for Yat1. They are in MR6IMS replicates 3
    and 4 and WTIMS replicates 1, 3 and 4. The other 43 entries are NA. None of the
    comparison tables reports an estimate for this group.
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: context_only
  accessed_at: '2026-12-28T09:45:30.730904Z'
- evidence_id: apex-yat2
  kind: primary_source
  reference: PMID:40524011 https://doi.org/10.1038/s44318-025-00486-1
  locator: Dataset EV1, Normalized signal sum, P40017 row 797, AI, AJ, AS and AV.
    All eight comparison sheets.
  summary: The four numerical signals for Yat2 fall in MR6IMS replicates 3 and 4 and
    WTIMS replicates 1 and 4. The eight comparison tables omit this group. Missing
    values do not establish the absence of the protein.
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: context_only
  accessed_at: '2026-12-28T09:45:30.730904Z'
- evidence_id: apex-controls
  kind: primary_source
  reference: PMID:40524011 https://doi.org/10.1038/s44318-025-00486-1
  locator: Dataset EV1, MR6 IMS - MR6 Su9, rows 42 and 428. Description sheet, logFC.
  summary: In the same wild-type contrast, the reported log2 differences for Cat2
    and Crc1 are about −5.00 and +2.72. These control rows illustrate the direction
    of the comparison. They supply no effect size for Yat1 or Yat2.
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: context_only
  accessed_at: '2026-12-28T09:45:30.730904Z'
- evidence_id: apex-run-key
  kind: primary_source
  reference: PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245
  locator: txt.zip, txt/summary.txt, Raw file and Experiment fields, S1 and S2 wild-type
    series.
  summary: S2_WT_2 maps to the MR6_2 run. The S2 and S1 wild-type IMS series map to
    the M_WT_IMS and W_WT_IMS files, respectively. Each series has four distinct runs.
  snapshot_sha256: 2f4eb5f748b158348196b530f6040a9ac4148a45b470cfbb80cef933fbff1563
  support: context_only
  accessed_at: '2026-12-28T09:45:30.730904Z'
- evidence_id: apex-yat1-search
  kind: primary_source
  reference: PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245
  locator: txt.zip, txt/proteinGroups.txt, line 1650, ID 1648, P80235. Unique peptides,
    Identification type and LFQ intensity across the 48 experiments.
  summary: The search assigns six unique peptides to Yat1. Both four-run wild-type
    IMS series and the S2_WT_2 control have MS/MS identifications. Only five IMS runs
    have nonzero LFQ intensity. Detection counts and quantitative coverage differ.
  snapshot_sha256: c7259cf8cba97866fe0c0514c9d0f6a174025360a40b274a73879cf21b015c75
  support: context_only
  accessed_at: '2026-12-28T09:45:30.730904Z'
- evidence_id: apex-yat2-search
  kind: primary_source
  reference: PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245
  locator: txt.zip, txt/proteinGroups.txt, line 1170, ID 1168, P40017. Unique peptides,
    Identification type and LFQ intensity.
  summary: Six unique peptides are assigned across the study. In the wild-type series,
    Yat2 has MS/MS identifications in two S1 IMS runs and three S2 IMS runs, with
    only four nonzero LFQ values. Mutant preparations are separate.
  snapshot_sha256: c7259cf8cba97866fe0c0514c9d0f6a174025360a40b274a73879cf21b015c75
  support: context_only
  accessed_at: '2026-12-28T09:45:30.730904Z'
- evidence_id: apex-mock-peptide
  kind: primary_source
  reference: PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245
  locator: txt.zip, txt/peptides.txt, Protein group IDs 1648 and 1168, six unique
    rows each. In particular, ID 23332 on line 23334 and the Identification type columns.
  summary: The Yat1 identification in the MR6 control is assigned to a distinct peptide.
    That peptide has no IMS identification in the table. The six peptide rows for
    each protein reproduce the reported group-level identification patterns when matching
    is distinguished from MS/MS.
  snapshot_sha256: 1c9a90530e0e5352da4f976f4a7ed9936eb3aa89f25c41e8ec58baa03fbf5d21
  support: context_only
  accessed_at: '2026-12-28T09:45:30.730904Z'
- evidence_id: shuttle-salt-locus
  kind: database
  reference: Entrez:852429
  locator: Gene-track_geneid, Entrezgene_source/BioSource/BioSource_org/Org-ref, Gene-ref_locus,
    Gene-ref_locus-tag and Gene-ref_db, SGD
  summary: NCBI Gene identifies AGP2 as YBR132C in S. cerevisiae S288C, taxon 559292,
    and links it to SGD S000000336. This is the reference locus for comparisons across
    yeast strains.
  snapshot_sha256: 7584e08fb3a30ae89173e2f90fc225afcb7a1bfd0352c448b3fa890732e18e0a
  support: supports
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-salt-product
  kind: database
  reference: Entrez:852429
  locator: Entrezgene_locus, Gene-commentary_products, Agp2p peptide accession and
    version. See also Other-source, UniProtKB/Swiss-Prot, P38090.
  summary: The reference transcript has a peptide product labeled Agp2p with RefSeq
    accession NP_009690.1. The record includes the reviewed protein accession P38090.
  snapshot_sha256: 7584e08fb3a30ae89173e2f90fc225afcb7a1bfd0352c448b3fa890732e18e0a
  support: supports
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-salt-protein
  kind: database
  reference: UniProtKB:P38090
  locator: '#/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/4, /17 and /20,
    #/sequence/length'
  summary: Reviewed P38090 links the 596-residue S288C protein to NP_009690.1, AGP2,
    YBR132C, GeneID 852429 and SGD S000000336. These cross-references identify the
    product independently of any transport annotation.
  snapshot_sha256: 680240bdd2e8a1e1cf4349104e5242b937e0ecb287b3284383708a2534657f88
  support: supports
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-salt-pbs
  kind: database
  reference: UniProtKB:P08018
  locator: '#/genes/0, #/proteinDescription/recommendedName, #/organism/taxonId, #/uniProtKBCrossReferences/5,
    /21 and /24'
  summary: P08018 identifies S288C MAP kinase kinase Pbs2, locus YJL128C, with RefSeq
    NP_012407.2, GeneID 853313 and SGD S000003664. The reference entry does not specify
    the sequence of the assay plasmids.
  snapshot_sha256: 67df2ed301789011aa11dc53bfdc19b3d143efefff5bf5bd6ee819d3e0996a98
  support: supports
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-salt-activity
  kind: database
  reference: GO:1901235
  locator: '#/results/0/definition/text and #/results/0/aspect'
  summary: The molecular function covers transfer of (R)-carnitine across a membrane.
    In the intact-cell assays, inward uptake is inferred from retention of externally
    supplied tracer. This readout does not resolve individual transporters.
  snapshot_sha256: 6ab63bd72adc891fdb866de89cd0d0965e74daab93b7c1130331f6a8fbe2df40
  support: supports
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-salt-salt
  kind: database
  reference: CHEBI:26710
  locator: '#/obo_id, #/label, #/synonyms and #/is_obsolete'
  summary: ChEBI identifies NaCl as sodium chloride. The experiment adds the salt
    and does not resolve the separate contributions of its ions.
  snapshot_sha256: fd859cc614aeccbad70c7a0f9e2dd5a5493c65e70e8760941445a48374cc2d7f
  support: supports
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-salt-potassium
  kind: database
  reference: CHEBI:32588
  locator: '#/obo_id, #/label, #/synonyms and #/is_obsolete'
  summary: The KCl synonym identifies potassium chloride in the second exposure series.
  snapshot_sha256: 64266a38b12eaa2c74e57308e447b30483974b2b8e0a9e5b1fbc429270d6a38b
  support: supports
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-salt-polyol
  kind: database
  reference: CHEBI:30911
  locator: '#/obo_id, #/label, #/synonyms and #/is_obsolete'
  summary: ChEBI lists Sorbitol under glucitol. The paper does not specify an enantiomer,
    so the record uses the stereochemically broader term.
  snapshot_sha256: 58b6cd86c4f99c1a00aa4f4612c52b7787a222d785c59c1aa324e40e504479ed
  support: supports
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-salt-deletion
  kind: primary_source
  reference: DOI:10.1016/s1016-8478(23)15052-7
  locator: p. 408, Media, strains, and plasmids, W303-1a and agp2Δ
  summary: The authors replaced the AGP2 coding region with URA3 in the W303-1a background
    and checked the disruption by Southern blotting. The resulting agp2 strain is
    distinct from the insertion reporter.
  snapshot_sha256: 8054f7b654f9be4a2fcfb6dfc4814618b2d84bbc8cb562fe861a60be4f04f84d
  support: supports
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-salt-retention
  kind: primary_source
  reference: DOI:10.1016/s1016-8478(23)15052-7
  locator: p. 408, Carnitine uptake, and p. 410, Figure 3A legend
  summary: The assay used 5 µM radiolabeled L-carnitine. The investigators filtered
    cells, washed them with buffer and counted retained radioactivity by scintillation.
    Accumulation over time can depend on processes beyond membrane passage.
  snapshot_sha256: 8054f7b654f9be4a2fcfb6dfc4814618b2d84bbc8cb562fe861a60be4f04f84d
  support: supports
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-salt-time
  kind: primary_source
  reference: DOI:10.1016/s1016-8478(23)15052-7
  locator: pp. 409–410, Figure 3A, parent and agp2Δ traces and normalization
  summary: In W303-1a the parental signal rose to the reference value at 120 minutes.
    The agp2 deletion remained near one tenth of that value at 120 minutes. This trace
    retains a small signal, so the assay does not establish zero uptake.
  snapshot_sha256: 8054f7b654f9be4a2fcfb6dfc4814618b2d84bbc8cb562fe861a60be4f04f84d
  support: supports
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-salt-dosage
  kind: primary_source
  reference: DOI:10.1016/s1016-8478(23)15052-7
  locator: pp. 409–410, Results spanning the page break immediately before the NaCl
    uptake comparison
  summary: The authors report higher uptake with multicopy full-length AGP2 in wild-type
    cells than with vector alone. They do not show the data. This comparison differs
    from complementation of an agp2 deletion.
  snapshot_sha256: 8054f7b654f9be4a2fcfb6dfc4814618b2d84bbc8cb562fe861a60be4f04f84d
  support: context_only
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-salt-double
  kind: primary_source
  reference: DOI:10.1016/s1016-8478(23)15052-7
  locator: p. 408, Media, strains, and plasmids, SO622. See p. 410, Figure 4A, NaCl
    series and EtBr rows.
  summary: SO622 carries both ssk1::HIS3 and ste11::LEU2 in the W303-1a background.
    The untreated double mutant shows a weaker AGP2 RNA signal than the parent. Figure
    4A also includes an ssn6 mutant, which Figure 4B omits.
  snapshot_sha256: 8054f7b654f9be4a2fcfb6dfc4814618b2d84bbc8cb562fe861a60be4f04f84d
  support: context_only
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-salt-joint
  kind: primary_source
  reference: DOI:10.1016/s1016-8478(23)15052-7
  locator: pp. 410–411, Figure 4A–B and Results preceding the PBS2 comparison
  summary: The authors report reduced uptake in the double mutant alongside lower
    AGP2 RNA. This paired phenotype does not attribute uptake to either deleted gene
    alone or establish that the RNA change mediates all of the effect.
  snapshot_sha256: 8054f7b654f9be4a2fcfb6dfc4814618b2d84bbc8cb562fe861a60be4f04f84d
  support: context_only
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-salt-symbols
  kind: primary_source
  reference: DOI:10.1016/s1016-8478(23)15052-7
  locator: p. 410, Figure 4B, inset and caption, and p. 408, Carnitine uptake
  summary: The inset assigns filled circles to wild type and open circles to the double
    mutant. The caption reverses them and specifies a carbon-1 tracer where Methods
    specifies methyl labeling. The Results support only the qualitative comparison
    used here.
  snapshot_sha256: 8054f7b654f9be4a2fcfb6dfc4814618b2d84bbc8cb562fe861a60be4f04f84d
  support: context_only
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-salt-fusion
  kind: primary_source
  reference: DOI:10.1016/s1016-8478(23)15052-7
  locator: pp. 408–409, mTn3 library, Figure 2A and 2C, plasmid rescue and Southern
    analysis
  summary: The BWG7a screen yielded an in-frame lacZ insertion at AGP2 codon 290.
    The probe detected one band in the mutant lane. This reporter tests expression
    from the disrupted locus.
  snapshot_sha256: 8054f7b654f9be4a2fcfb6dfc4814618b2d84bbc8cb562fe861a60be4f04f84d
  support: supports
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-salt-reporter
  kind: primary_source
  reference: DOI:10.1016/s1016-8478(23)15052-7
  locator: p. 409, Figure 2B, minus and plus NaCl, and figure legend
  summary: After one hour at 1.0 M NaCl the mean reporter activity was roughly half
    the untreated value. The error bars give standard deviations across three independent
    experiments. The readout is β-galactosidase activity.
  snapshot_sha256: 8054f7b654f9be4a2fcfb6dfc4814618b2d84bbc8cb562fe861a60be4f04f84d
  support: supports
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-salt-blot
  kind: primary_source
  reference: DOI:10.1016/s1016-8478(23)15052-7
  locator: pp. 408–409, Northern blot analysis, Figure 2D and caption
  summary: The authors probed total RNA from exponentially growing W303-1a cells after
    one hour of treatment. Figure 2D shows AGP2, a control labeled ALD2, and ethidium
    bromide staining for each series. Methods spells the control ADL2.
  snapshot_sha256: 8054f7b654f9be4a2fcfb6dfc4814618b2d84bbc8cb562fe861a60be4f04f84d
  support: supports
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-salt-sodium-rna
  kind: primary_source
  reference: DOI:10.1016/s1016-8478(23)15052-7
  locator: p. 409, Figure 2D, NaCl columns, 0–1.0 M. See also p. 410, Figure 4A, wild
    type.
  summary: AGP2 signal weakens at higher NaCl concentrations relative to the untreated
    lane. The control transcript strengthens at intermediate salt. The untreated and
    salt-treated wild-type lanes in Figure 4A show the same direction for AGP2.
  snapshot_sha256: 8054f7b654f9be4a2fcfb6dfc4814618b2d84bbc8cb562fe861a60be4f04f84d
  support: supports
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-salt-kcl-rna
  kind: primary_source
  reference: DOI:10.1016/s1016-8478(23)15052-7
  locator: p. 409, Figure 2D, KCl columns, 0–1.0 M
  summary: The AGP2 band is much weaker in the 1.0 M KCl lane than in the untreated
    lane. The control signal increases at intermediate concentrations. These lanes
    measure steady-state RNA abundance.
  snapshot_sha256: 8054f7b654f9be4a2fcfb6dfc4814618b2d84bbc8cb562fe861a60be4f04f84d
  support: supports
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-salt-sorb-rna
  kind: primary_source
  reference: DOI:10.1016/s1016-8478(23)15052-7
  locator: p. 409, Figure 2D, sorbitol columns, 0–1.0 M
  summary: The AGP2 signal at the high end of the sorbitol series falls below the
    untreated signal while the control transcript increases. A nonionic solute thus
    reproduces the direction seen with the salts.
  snapshot_sha256: 8054f7b654f9be4a2fcfb6dfc4814618b2d84bbc8cb562fe861a60be4f04f84d
  support: supports
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-salt-nacl-uptake
  kind: primary_source
  reference: DOI:10.1016/s1016-8478(23)15052-7
  locator: p. 410, Figure 3B, plot key and caption, and Results below the panel
  summary: The paper reports that 0.8 M NaCl suppressed W303-1a uptake. The inset
    labels the lower trace as salt treated. The caption assigns the opposite symbols.
    The direction follows the Results and inset without using the curves to estimate
    a fold change.
  snapshot_sha256: 8054f7b654f9be4a2fcfb6dfc4814618b2d84bbc8cb562fe861a60be4f04f84d
  support: supports
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-salt-construct
  kind: primary_source
  reference: DOI:10.1016/s1016-8478(23)15052-7
  locator: p. 408, Media, strains, and plasmids, and p. 411, Figure 5 legend
  summary: TM260 carries pbs2::LEU2. The investigators compared functional PBS2 on
    903CU-PBS2 with constitutively active PBS2DD on pGDG21. Both plasmids carry URA3.
    The paper does not establish matched kinase abundance.
  snapshot_sha256: 8054f7b654f9be4a2fcfb6dfc4814618b2d84bbc8cb562fe861a60be4f04f84d
  support: supports
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-salt-induction
  kind: primary_source
  reference: DOI:10.1016/s1016-8478(23)15052-7
  locator: p. 411, Figure 5 legend and Results, glucose to galactose transfer
  summary: For the GAL promoter experiment the cells were shifted to galactose medium
    at time zero. The figure specifies 5 µM L-[1-¹⁴C]carnitine. The general assay
    description on p. 408 names a methyl label. The comparison is confined to Figure
    5.
  snapshot_sha256: 8054f7b654f9be4a2fcfb6dfc4814618b2d84bbc8cb562fe861a60be4f04f84d
  support: supports
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-salt-bars
  kind: primary_source
  reference: DOI:10.1016/s1016-8478(23)15052-7
  locator: p. 411, Figure 5, paired PBS2 and PBS2DD bars at 5, 15, 30, 60 and 120
    minutes
  summary: The PBS2DD bar is shorter at every sampled time. At 120 minutes its height
    is about two thirds of the PBS2 control. Both series rise over time. The plot
    supplies no uncertainty estimates for these differences.
  snapshot_sha256: 8054f7b654f9be4a2fcfb6dfc4814618b2d84bbc8cb562fe861a60be4f04f84d
  support: supports
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-salt-rna-limit
  kind: primary_source
  reference: DOI:10.1016/s1016-8478(23)15052-7
  locator: p. 411, Results and proposed model below Figure 5
  summary: The authors report lower AGP2 mRNA with PBS2DD but show no corresponding
    RNA panel. They propose a role for Hog1. This comparison does not test direct
    kinase action on Agp2 or establish which protein carries carnitine.
  snapshot_sha256: 8054f7b654f9be4a2fcfb6dfc4814618b2d84bbc8cb562fe861a60be4f04f84d
  support: context_only
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-rna-background
  kind: primary_source
  reference: PMID:35265837
  locator: PMC8900196.1, SEC2-1, SEC2-2, SEC2-5 and SEC2-6.
  summary: The authors compared BY4741 with YGM61 (HOG1::KanMX4) after 15 minutes
    at 0.4 M NaCl. They analyzed a genotype-by-treatment interaction separately from
    the five-experiment wild-type catalog.
  snapshot_sha256: 732be2cefc84b59a979775a2f589934888e89a6c9a5dfac5510858f3161316e3
  support: context_only
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-rna-atlas
  kind: primary_source
  reference: https://raw.githubusercontent.com/CellSignaling/OsmoAtlas_StressFeatures_2021/d16baf2d9f4c676e801a2b4fe21cccc11cbad24d/tables/Supplementary_Table_1_OsmoAtlas.tab
  locator: Supplementary Table 1, lines 840 and 2619, YBR132C and YGL077C.
  summary: The pooled estimate for AGP2 is +2.513 on the log2 scale with adjusted
    P about 7.9 × 10⁻²⁹. HNM1 has an estimate of −0.813 and falls in the unresponsive
    class under the study threshold. The pooled catalog overlaps with the individual
    experiments.
  snapshot_sha256: e2a565dea1ad408562b8e766af2f45457c26ddcbca0cf5b89f9d9b83f721a2b4
  support: context_only
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-rna-coding
  kind: primary_source
  reference: https://raw.githubusercontent.com/CellSignaling/OsmoAtlas_StressFeatures_2021/d16baf2d9f4c676e801a2b4fe21cccc11cbad24d/1_yeast_stress_genes_catalog.Rmd
  locator: Yeast catalog analysis, lines 175–179, 229–233, 257–261, 284–288, 308–312
    and 323–359.
  summary: Wild type and basal medium are the reference levels. The joint model tests
    an absolute interaction exceeding 0.25 on the log2 scale. The separate within-genotype
    tests use a threshold of 1. The interaction estimate comes from the joint fit.
  snapshot_sha256: 6a3517c2b0ee68532983047390ac5bb79d19fcfecef2b731a40f6eeec98fcb23
  support: context_only
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-rna-key
  kind: primary_source
  reference: https://raw.githubusercontent.com/CellSignaling/OsmoAtlas_StressFeatures_2021/d16baf2d9f4c676e801a2b4fe21cccc11cbad24d/data/original_data/sample_classification_Mariona_mutant.tab
  locator: Sample, genotype and condition columns, lines 2–13. Compare experiment
    2 of GSE171427.
  summary: Samples 01–06 correspond to wild type and 07–12 to HOG1_KO. In each group
    basal and salt samples alternate, beginning with basal. The sample order in the
    normalized output differs from this input order.
  snapshot_sha256: 8452ac155625ffbd11c4c015488a323f50f0d568e4c1fb994820d4a33b35fa01
  support: context_only
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-rna-counts
  kind: primary_source
  reference: https://raw.githubusercontent.com/CellSignaling/OsmoAtlas_StressFeatures_2021/d16baf2d9f4c676e801a2b4fe21cccc11cbad24d/data/derived_data/counts/S_cerevisiae_Mariona.counts
  locator: Mariona count matrix, header and all 7,126 feature rows, in particular
    line 4177.
  summary: The feature IDs and all twelve raw count columns agree with GEO experiment
    2 after replacing library codes with the condition headers. The normalized columns
    in the interaction file must be read by sample ID.
  snapshot_sha256: 8c9e81732c128dddf6109e33e0067f78685bba7a61edeb8273fc10ca27a48f50
  support: context_only
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-rna-first
  kind: primary_source
  reference: https://ftp.ncbi.nlm.nih.gov/geo/series/GSE171nnn/GSE171427/suppl/GSE171427_S_cerevisiae_NaCl_experiment1_raw_readcounts.txt.gz
  locator: GSE171427, first count matrix, header and line 4177.
  summary: In the separate wild-type triplicates, YBR132C has 236, 243 and 272 reads
    at baseline and 1986, 1820 and 2488 under salt. A median-of-ratios check across
    positive rows gives the same upward direction.
  snapshot_sha256: 844ab5b7fa37c1eae8375af33ec876be988bd77a4f6a69a0107f2b44ff146c80
  support: context_only
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-rna-second
  kind: primary_source
  reference: https://ftp.ncbi.nlm.nih.gov/geo/series/GSE171nnn/GSE171427/suppl/GSE171427_S_cerevisiae_NaCl_experiment2_HOG1KO_raw_readcounts.txt.gz
  locator: GSE171427, experiment 2 matrix, header and line 4177.
  summary: The three basal and salt counts for AGP2 are 169, 183, 283 and 1397, 949,
    1080 in wild type. The corresponding sets are 252, 150, 209 and 283, 331, 363
    in the deletion. These raw counts check direction and sample identity. The adjusted
    tests come from the deposited model.
  snapshot_sha256: bf6db5976a9747ffa74c921c81299adf0b3249ee46508e621bac5accadc1d3df
  support: context_only
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-rna-interaction
  kind: primary_source
  reference: https://raw.githubusercontent.com/CellSignaling/OsmoAtlas_StressFeatures_2021/d16baf2d9f4c676e801a2b4fe21cccc11cbad24d/results/S_cerevisiae/hog1_dependency/results_hog1Dependency.tab
  locator: Hog1 dependency output, header and line 4177, YBR132C, columns 2–7.
  summary: The estimated log2 salt responses are +2.331 in wild type and +0.404 in
    the deletion. The interaction is −1.920 with adjusted P = 0.00121. The knockout
    attenuates early induction. The comparison does not establish direct promoter
    regulation.
  snapshot_sha256: 97b6156e2eb3ac6a7d0841b64342d2a8fe0c291467703c1256e3f358e162ac32
  support: context_only
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-rna-hnm
  kind: primary_source
  reference: https://raw.githubusercontent.com/CellSignaling/OsmoAtlas_StressFeatures_2021/d16baf2d9f4c676e801a2b4fe21cccc11cbad24d/results/S_cerevisiae/hog1_dependency/results_hog1Dependency.tab
  locator: Hog1 dependency output, line 1728, YGL077C, columns 2–7.
  summary: For HNM1 the two within-genotype log2 estimates are −0.899 and −0.505.
    The interaction estimate is +0.401. All three adjusted P values are 1 under the
    specified thresholds. These results do not establish a matched HNM1 response to
    AGP2 induction.
  snapshot_sha256: 97b6156e2eb3ac6a7d0841b64342d2a8fe0c291467703c1256e3f358e162ac32
  support: context_only
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-rna-classification
  kind: primary_source
  reference: https://raw.githubusercontent.com/CellSignaling/OsmoAtlas_StressFeatures_2021/d16baf2d9f4c676e801a2b4fe21cccc11cbad24d/results/S_cerevisiae/hog1_dependency/hog1Dependency_boxplot_data.tsv
  locator: Boxplot data, line 477, row index 4176, YBR132C and AGP2.
  summary: The authors classify AGP2 as upregulated and less upregulated in the mutant.
    This classification and the interaction coefficients derive from the same experiment.
  snapshot_sha256: 025a8cf9b2b0f0bb5648ac40c22aaf4890c000dafdc6867266c9da9deb1d5455
  support: context_only
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-rna-diploid
  kind: primary_source
  reference: PMID:41509394
  locator: PMC12776145.1, preprint, sections S6, S8 and S11.
  summary: The study compared isogenic diploids after 45 minutes at 0.4 M NaCl. The
    investigators repeated the S288C comparison in triplicate after discovering that
    the initial deletion strain was haploid. They used an edgeR model with sample
    type and biological replicate.
  snapshot_sha256: de36be6a53fe3928d6cd973bede0670e2ce9308a6ea96f3bdc5b82c6b5a9d115
  support: context_only
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-rna-strains
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC12776145.1/media-1.xlsx
  locator: Supplement 1, Table S1, rows 3 and 4, and Table S5, columns A–I.
  summary: JL518 and JL1630 are the S288C control and hog1 deletion. Table S5 uses
    HOG1 for the mutant and HOG1vsWT for the difference in responses. For both AGP2
    and HNM1, subtraction of the wild-type estimate from the mutant estimate reproduces
    the reported contrast.
  snapshot_sha256: e7deb565ed6b3beff07e869b78379c33b42756ac4228614146331a16e3f5158e
  support: context_only
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-rna-later
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC12776145.1/media-1.xlsx
  locator: Table S5 Diff Gene Expression, S288C, NaCl, YBR132C, rows 56817, 44226
    and 55138.
  summary: The log2 AGP2 changes are +1.313 in wild type and +1.436 in the deletion,
    each with FDR below 0.0001. Their difference is +0.123 with FDR 0.912. This experiment
    detects induction in both backgrounds and does not establish equivalence.
  snapshot_sha256: e7deb565ed6b3beff07e869b78379c33b42756ac4228614146331a16e3f5158e
  support: context_only
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-rna-later-hnm
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC12776145.1/media-1.xlsx
  locator: Table S5, S288C, NaCl, YGL077C, rows 61590, 49028 and 54158.
  summary: The HNM1 estimates are +0.141 in wild type and −0.157 in the deletion.
    The difference has FDR 0.808. The data do not establish coordinated expression
    or measure transport.
  snapshot_sha256: e7deb565ed6b3beff07e869b78379c33b42756ac4228614146331a16e3f5158e
  support: context_only
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-rna-crosscheck
  kind: primary_source
  reference: https://ftp.ncbi.nlm.nih.gov/geo/series/GSE312nnn/GSE312455/suppl/GSE312455_HOG1_RSEM_raw_gene_counts.tsv.gz
  locator: GSE312455, RSEM gene counts, header and line 398. DBY8268 control and NaCl
    triplicates only.
  summary: In the DBY8268 wild type the AGP2 counts are 228, 208, 328 before treatment
    and 557, 627, 819 after salt. The matched deletion groups are 212, 192, 176 and
    578, 559, 1291. Within this subset a median-of-ratios check gives increases in
    both groups, consistent with Table S5.
  snapshot_sha256: c38fca5c2e0ed2151760eeb6b7ce2fa474370520455ea6540d5e0f2b9683ba04
  support: context_only
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-rna-macro-methods
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC2685517/
  locator: PMID 19369426, Figure 1 legend and Methods on yeast strains, genomic run-on
    and mRNA amounts.
  summary: The W303-1A time course used 0.4 M NaCl and ended at 15 minutes. The authors
    describe normalization of hybridization signals and measurement of polyadenylated
    RNA per cell. The separate run-on experiment measures transcription rate.
  snapshot_sha256: b2785fa91b89bc8e8389d41c17dc3034af51b4fe3a6dd499322520968632482d
  support: context_only
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-rna-probe
  kind: primary_source
  reference: https://ftp.ncbi.nlm.nih.gov/geo/platforms/GPL4nnn/GPL4565/soft/GPL4565_family.soft.gz
  locator: Platform table, header and line 2810, ID, ORF and Gene name.
  summary: 'The single platform row for YBR132C assigns spot R15 - C3 : 5 to AGP2.
    Its broad functional annotation does not determine transport specificity.'
  snapshot_sha256: 406a51011da6af74e5c23f6642a97d5f44580bb7fc71ac93f51b4fa9cbbb769d
  support: context_only
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-rna-early-wt
  kind: primary_source
  reference: https://ftp.ncbi.nlm.nih.gov/geo/series/GSE13nnn/GSE13097/matrix/GSE13097_series_matrix.txt.gz
  locator: 'Series matrix, sample titles, processing and platform on lines 30, 49
    and 50. Line 2653, R15 - C3 : 5.'
  summary: In the three W303-1a series, the 15-minute array values exceed their own
    baselines (100.151 vs 80.919, 38.355 vs 21.614 and 209.131 vs 70.439). GEO describes
    background subtraction only. These are raw signal comparisons without the paper’s
    per-cell normalization.
  snapshot_sha256: 9358685c0e1ed761e2926ee542c2a1bbc17b2ba205f444f56302e89412578ae2
  support: context_only
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-rna-early-mutant
  kind: primary_source
  reference: https://ftp.ncbi.nlm.nih.gov/geo/series/GSE13nnn/GSE13099/matrix/GSE13099_series_matrix.txt.gz
  locator: Series matrix, lines 31, 50, 51 and 2654, same platform spot and sampling
    times.
  summary: The 15-minute signal in the W303 hog1 mutant is higher than baseline in
    replicates 1 and 3 and lower in replicate 2. Neither a quantitative genotype effect
    nor an independent one-hour result follows from these unnormalized comparisons.
  snapshot_sha256: ccaf3e05bf215dd5f541ecf41ca282dc6e34d6bda60f4ce1cc94ed5637a3d0e0
  support: context_only
  accessed_at: '2026-12-28T16:46:25.201889Z'
- evidence_id: shuttle-hog1-identity
  kind: database
  reference: UniProtKB:P32485
  locator: '#/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/6, /20 and /23,
    #/sequence/length'
  summary: S288C HOG1 is YLR113W, with GeneID 850803, SGD S000004103 and RefSeq NP_013214.1.
    The reviewed reference protein has 435 residues. These identifiers do not specify
    the sequence of every experimental strain.
  snapshot_sha256: 7d9f23d99660c16fc818e15512d7de18c3a47283dbf6bc20d4448fb1426c0257
  support: supports
  accessed_at: '2026-12-28T17:08:23.275363Z'
- evidence_id: shuttle-hog1-sites
  kind: database
  reference: UniProtKB:P32485
  locator: '#/comments/10/texts/0, #/features/11 and /12, #/sequence/value'
  summary: The reviewed entry assigns activating phosphorylation by Pbs2 to Thr174
    and Tyr176 in the TGY segment of Hog1. The reference also has lysines at positions
    52 and 53. These are reference positions for the controls in Figure 2A.
  snapshot_sha256: 7d9f23d99660c16fc818e15512d7de18c3a47283dbf6bc20d4448fb1426c0257
  support: supports
  accessed_at: '2026-12-28T17:08:23.275363Z'
- evidence_id: shuttle-hog1-kinase
  kind: database
  reference: UniProtKB:P08018
  locator: '#/comments/0/texts/0, #/genes/0 and #/sequence/value'
  summary: Reviewed Pbs2 from YJL128C activates Hog1 by phosphorylation. The Pbs2
    reference has Lys389, Ser514 and Thr518 at the positions changed in the kinase
    and activation-site controls.
  snapshot_sha256: 67df2ed301789011aa11dc53bfdc19b3d143efefff5bf5bd6ee819d3e0996a98
  support: supports
  accessed_at: '2026-12-28T17:08:23.275363Z'
- evidence_id: shuttle-hog1-background
  kind: primary_source
  reference: PMID:32011004
  locator: Table 1, KT209, KT234 and KT235. Figure 2A–C legend.
  summary: All three strains lack Ssk2, Ssk22, Sho1, Opy2, Hkr1 and Msb2. KT209 and
    KT235 carry STE11-Q301P. KT209 lacks chromosomal PBS2 and KT235 lacks HOG1. The
    authors used single-copy plasmids with the genes under their own promoters.
  snapshot_sha256: da37a04cd103dd39246d2eb1bcc6220a0bc7dc793154d3226afa63d883d757f3
  support: supports
  accessed_at: '2026-12-28T17:08:23.275363Z'
- evidence_id: shuttle-hog1-recipient
  kind: primary_source
  reference: DOI:10.15252/embj.2019103444
  locator: Figure 2A, KT235, lanes 1–9, Hog1-P and total Hog1.
  summary: At 1 M NaCl the phospho signal is visible with wild-type Hog1 and with
    the inactive K52S/K53N control. The T174A/Y176A lanes retain total Hog1 without
    a comparable phospho band. The assay does not determine occupancy at each site
    separately.
  snapshot_sha256: f79c90d1c8e250ddf796d8617424c68d7159e753dc53bae3f80c31125f47ab09
  support: supports
  accessed_at: '2026-12-28T17:08:23.275363Z'
- evidence_id: shuttle-hog1-restoration
  kind: primary_source
  reference: DOI:10.15252/embj.2019103444
  locator: Figure 2B, KT209, lanes 1–8. Compare the paired minus and plus NaCl lanes
    and the total Hog1 row.
  summary: A clear phospho band appears after salt treatment with restored wild-type
    PBS2 in lane 4. Empty vector, Pbs2 S514A/T518A and Pbs2 K389M lack a comparable
    band under salt. Total Hog1 is detectable in each pair.
  snapshot_sha256: f79c90d1c8e250ddf796d8617424c68d7159e753dc53bae3f80c31125f47ab09
  support: supports
  accessed_at: '2026-12-28T17:08:23.275363Z'
- evidence_id: shuttle-hog1-time
  kind: primary_source
  reference: PMID:32011004
  locator: Results accompanying Figure 2A–C and legend, strain and exposure details.
  summary: The immunoblots followed ten minutes of NaCl treatment. The authors identify
    K389M as a catalytic defect in Pbs2 and S514A/T518A as a loss of activating phosphorylation
    sites. The inactive Hog1 control argues against a requirement for Hog1 autophosphorylation
    in this assay.
  snapshot_sha256: da37a04cd103dd39246d2eb1bcc6220a0bc7dc793154d3226afa63d883d757f3
  support: supports
  accessed_at: '2026-12-28T17:08:23.275363Z'
- evidence_id: shuttle-hog1-variant
  kind: primary_source
  reference: PMID:32011004
  locator: Table 1, KT234. Figure 2C–E and legend, plasmid and timing.
  summary: KT234 lacks Ste11 as well as Ssk2, Ssk22 and Pbs2. The study identifies
    a Pbs2 S514D/T518D construct on YCplac22I′. The five-minute Phos-tag series differs
    from the ten-minute immunoblot. The authors did not measure carnitine uptake in
    these comparisons.
  snapshot_sha256: da37a04cd103dd39246d2eb1bcc6220a0bc7dc793154d3226afa63d883d757f3
  support: context_only
  accessed_at: '2026-12-28T17:08:23.275363Z'
- evidence_id: shuttle-hog1-signal
  kind: primary_source
  reference: DOI:10.15252/embj.2019103444
  locator: Figure 2C, lanes 3, 6 and 9. Figure 2D, 0, 0.4 and 1 M lanes.
  summary: In KT234 at 1 M NaCl, a Hog1 phospho band is visible with Pbs2 S514D/T518D
    and lacks an equivalent in the vector and wild-type PBS2 lanes. The separate gel
    in panel D gives 0%, 5.1% and 20.2% for the three selected doses. These are example
    lane values.
  snapshot_sha256: f79c90d1c8e250ddf796d8617424c68d7159e753dc53bae3f80c31125f47ab09
  support: context_only
  accessed_at: '2026-12-28T17:08:23.275363Z'
- evidence_id: shuttle-hog1-boundary
  kind: primary_source
  reference: DOI:10.1016/s1016-8478(23)15052-7
  locator: Lee et al., p. 408, Media, strains, and plasmids, and p. 411, Figure 5.
    Compare PMID 32011004, Figure 2D.
  summary: The uptake paper names pGDG21 and TM260. The phosphorylation experiment
    uses a different plasmid and background. The substitutions specified for the latter
    construct cannot be assigned to the uptake plasmid from the shared DD designation.
  snapshot_sha256: 8054f7b654f9be4a2fcfb6dfc4814618b2d84bbc8cb562fe861a60be4f04f84d
  support: context_only
  accessed_at: '2026-12-28T17:08:23.275363Z'
- evidence_id: shuttle-hog1-gene
  kind: database
  reference: Entrez:852429
  locator: Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag and Gene-ref_db
  summary: AGP2 in the S288C reference corresponds to YBR132C and SGD S000000336.
    YBR132C is the row key in both RNA analyses.
  snapshot_sha256: 7584e08fb3a30ae89173e2f90fc225afcb7a1bfd0352c448b3fa890732e18e0a
  support: supports
  accessed_at: '2026-12-28T17:08:23.275363Z'
- evidence_id: shuttle-hog1-strains
  kind: primary_source
  reference: PMID:35265837
  locator: PMC8900196.1, Methods SEC2-1 and SEC2-2, strain and stress conditions.
  summary: The study compared BY4741 with its HOG1::KanMX4 derivative YGM61 in early
    log phase, with and without 0.4 M NaCl for 15 minutes. Each condition has three
    biological replicates.
  snapshot_sha256: 732be2cefc84b59a979775a2f589934888e89a6c9a5dfac5510858f3161316e3
  support: supports
  accessed_at: '2026-12-28T17:08:23.275363Z'
- evidence_id: shuttle-hog1-model
  kind: primary_source
  reference: PMID:35265837
  locator: Methods SEC2-5 and SEC2-6, definitions of responsive genes and Hog1 dependence.
  summary: The genotype analysis used a genotype-by-stress interaction with an adjusted
    significance threshold of 0.05 and an absolute log2 interaction threshold of 0.25.
    The separate five-experiment catalog combines overlapping samples.
  snapshot_sha256: 732be2cefc84b59a979775a2f589934888e89a6c9a5dfac5510858f3161316e3
  support: supports
  accessed_at: '2026-12-28T17:08:23.275363Z'
- evidence_id: shuttle-hog1-induction
  kind: primary_source
  reference: DOI:10.1093/nargab/lqac018
  locator: results_hog1Dependency.tab, header and line 4177, YBR132C, columns 4–7.
  summary: The estimated log2 salt response of AGP2 was +2.331 in wild type and +0.404
    in the deletion. The respective adjusted P values were 0.00181 and 1. These estimates
    are within-genotype responses to salt.
  snapshot_sha256: 97b6156e2eb3ac6a7d0841b64342d2a8fe0c291467703c1256e3f358e162ac32
  support: supports
  accessed_at: '2026-12-28T17:08:23.275363Z'
- evidence_id: shuttle-hog1-interaction
  kind: primary_source
  reference: DOI:10.1093/nargab/lqac018
  locator: results_hog1Dependency.tab, line 4177, YBR132C, lfc_interaction and padj_interaction.
  summary: The joint model gives a log2 interaction of −1.920 with adjusted P = 0.00121.
    The deletion attenuated the early induction in this background. This is a genetic
    effect on RNA abundance and does not establish promoter binding.
  snapshot_sha256: 97b6156e2eb3ac6a7d0841b64342d2a8fe0c291467703c1256e3f358e162ac32
  support: supports
  accessed_at: '2026-12-28T17:08:23.275363Z'
- evidence_id: shuttle-hog1-separate
  kind: primary_source
  reference: DOI:10.1093/nargab/lqac018
  locator: results_hog1Dependency.tab, line 1728, YGL077C, columns 2–7.
  summary: HNM1 has log2 estimates of −0.899 in wild type and −0.505 in the deletion.
    Its interaction estimate is +0.401 with adjusted P = 1. The early AGP2 response
    does not by itself establish a change in HNM1 expression or carnitine flux.
  snapshot_sha256: 97b6156e2eb3ac6a7d0841b64342d2a8fe0c291467703c1256e3f358e162ac32
  support: context_only
  accessed_at: '2026-12-28T17:08:23.275363Z'
- evidence_id: shuttle-hog1-ploidy
  kind: primary_source
  reference: PMID:41509394
  locator: PMC12776145.1, Methods S6, S8 and S11, sample collection, sequencing and
    differential expression.
  summary: The preprint reports a 45-minute treatment with 0.4 M NaCl in the DBY8268
    background. The investigators repeated the S288C comparison in biological triplicate
    with verified diploids after identifying a ploidy mismatch in the original deletion
    strain.
  snapshot_sha256: de36be6a53fe3928d6cd973bede0670e2ce9308a6ea96f3bdc5b82c6b5a9d115
  support: supports
  accessed_at: '2026-12-28T17:08:23.275363Z'
- evidence_id: shuttle-hog1-pair
  kind: primary_source
  reference: DOI:10.64898/2025.12.28.696518
  locator: Supplement 1, Table S1, rows 3–4. Compare Table S5, S288C and NaCl, genotype
    column.
  summary: JL518 is the control. JL1630 has both copies of HOG1 disrupted. The table
    labels the mutant response HOG1 and the difference in responses HOG1vsWT. For
    AGP2 the difference equals the mutant estimate minus the wild-type estimate.
  snapshot_sha256: e7deb565ed6b3beff07e869b78379c33b42756ac4228614146331a16e3f5158e
  support: supports
  accessed_at: '2026-12-28T17:08:23.275363Z'
- evidence_id: shuttle-hog1-response
  kind: primary_source
  reference: DOI:10.64898/2025.12.28.696518
  locator: Table S5 Diff Gene Expression, YBR132C, S288C NaCl, rows 56817, 44226 and
    55138, logFC and FDR.
  summary: The 45-minute log2 estimates are +1.313 for wild type and +1.436 for the
    deletion, each with FDR below 0.0001. Their contrast is +0.123 with FDR 0.912.
    Both strains show induction. This comparison does not establish equivalence.
  snapshot_sha256: e7deb565ed6b3beff07e869b78379c33b42756ac4228614146331a16e3f5158e
  support: supports
  accessed_at: '2026-12-28T17:08:23.275363Z'
- evidence_id: shuttle-hog1-control
  kind: primary_source
  reference: DOI:10.64898/2025.12.28.696518
  locator: Table S5, YGL077C, S288C NaCl, rows 61590, 49028 and 54158.
  summary: The HNM1 log2 estimates are +0.141 for wild type and −0.157 for the deletion.
    Neither meets the study threshold. The contrast has FDR 0.808. These RNA measurements
    do not test uptake.
  snapshot_sha256: e7deb565ed6b3beff07e869b78379c33b42756ac4228614146331a16e3f5158e
  support: context_only
  accessed_at: '2026-12-28T17:08:23.275363Z'
- evidence_id: shuttle-cit2-cit2
  kind: database
  reference: UniProtKB:P08679
  locator: '#/organism/taxonId, #/genes/0, #/proteinDescription/recommendedName and
    #/uniProtKBCrossReferences/28.'
  summary: The reviewed yeast entry maps CIT2 at YCR005C to SGD S000000598 in S288C
    (taxon 559292). Its recommended protein name is Citrate synthase, peroxisomal.
  snapshot_sha256: e80bf218e9ec0175dc1e7a8d348819144b09c369efe45e0368b4acc673a80cd8
  support: supports
  accessed_at: '2026-12-28T21:30:44.238989Z'
- evidence_id: shuttle-cit2-crd1
  kind: database
  reference: UniProtKB:Q07560
  locator: '#/organism/taxonId, #/genes/0, #/proteinDescription/recommendedName and
    #/uniProtKBCrossReferences/19.'
  summary: The reviewed yeast entry maps CRD1 at YDL142C to SGD S000002301 in S288C
    (taxon 559292). Its recommended protein name is Cardiolipin synthase (CMP-forming).
  snapshot_sha256: 5aad96b41858b90d0ac843362e8163c20967b12530fd09ccb86b04e7d48146dd
  support: supports
  accessed_at: '2026-12-28T21:30:44.238989Z'
- evidence_id: shuttle-cit2-ycat
  kind: database
  reference: UniProtKB:P32796
  locator: '#/genes/0, geneName, synonyms and orderedLocusNames.'
  summary: The S288C record identifies CAT and YCAT as synonyms of CAT2 at YML042W.
    A disruption reported as ycat can affect more than one form of the same gene product.
  snapshot_sha256: 717133392614b96c97f4865e363465aeec8ca1c60da21a65ef63b7222135a7e6
  support: supports
  accessed_at: '2026-12-28T21:30:44.238989Z'
- evidence_id: shuttle-cit2-growth
  kind: primary_source
  reference: PMID:7628449
  locator: Chapter 2, p. 32, Figure 3A and B and legend.
  summary: On oleate the cit2 and ycat single mutants retained growth. The double
    mutant showed little growth compared with either single. The low liquid trace
    does not establish an absolute zero.
  snapshot_sha256: 607a062d48e5eb629123b16476c0aa73acfe7db4671e514b770b98ca285981ae
  support: supports
  accessed_at: '2026-12-28T21:30:44.238989Z'
- evidence_id: shuttle-cit2-background
  kind: primary_source
  reference: PMID:7628449
  locator: Chapter 2, p. 35, yeast strains and cloning procedures.
  summary: The general strain description names BJ1991. The YCAT disruption paragraph
    names wild type BJ1991 and a cit2 recipient marked PSY142. The reported comparisons
    do not justify assuming that all four strains are isogenic.
  snapshot_sha256: 607a062d48e5eb629123b16476c0aa73acfe7db4671e514b770b98ca285981ae
  support: context_only
  accessed_at: '2026-12-28T21:30:44.238989Z'
- evidence_id: shuttle-cit2-intact
  kind: primary_source
  reference: PMID:7628449
  locator: Chapter 2, pp. 33–34, Results and Figure 6A, lanes 1–4.
  summary: Intact oleate-induced cells retained substantial labeled octanoate oxidation
    after either single disruption. The signal approached baseline after combined
    loss of CIT2 and YCAT. The plotted total includes carbon dioxide and water-soluble
    products.
  snapshot_sha256: 607a062d48e5eb629123b16476c0aa73acfe7db4671e514b770b98ca285981ae
  support: supports
  accessed_at: '2026-12-28T21:30:44.238989Z'
- evidence_id: shuttle-cit2-lysed
  kind: primary_source
  reference: PMID:7628449
  locator: Chapter 2, p. 34, Figure 6A and B, lanes 1, 3 and 4 and the two axis units.
  summary: In lysates the double mutant approached the ycat single mutant. Both bars
    were below wild type. The intact and lysate panels use different rate units. This
    comparison cannot quantify passage of any individual metabolite.
  snapshot_sha256: 607a062d48e5eb629123b16476c0aa73acfe7db4671e514b770b98ca285981ae
  support: context_only
  accessed_at: '2026-12-28T21:30:44.238989Z'
- evidence_id: shuttle-cit2-parallel
  kind: primary_source
  reference: PMID:7628449
  locator: Chapter 2, p. 34, Figure 7, alternative uses of peroxisomal acetyl-CoA.
  summary: The model places citrate synthase and carnitine acetyltransferase on separate
    branches that consume peroxisomal acetyl-CoA and release CoA. The octanoate assay
    does not follow either product across a membrane.
  snapshot_sha256: 607a062d48e5eb629123b16476c0aa73acfe7db4671e514b770b98ca285981ae
  support: context_only
  accessed_at: '2026-12-28T21:30:44.238989Z'
- evidence_id: shuttle-cit2-pair
  kind: primary_source
  reference: PMID:30731133
  locator: Results on the glyoxylate cycle and carnitine shuttle, Figure 4C and D.
  summary: At 37 °C the authors report loss of growth when crd1 was combined separately
    with cit2 or crc1. The two growth interactions do not demonstrate direct protein
    contacts or inhibition of transport by cardiolipin deficiency.
  snapshot_sha256: 6d42794ef4ae4e13e58c2a1caaf3497d7e8d1d7c898cefbd6da01571a00ab91d
  support: supports
  accessed_at: '2026-12-28T21:30:44.238989Z'
- evidence_id: shuttle-cit2-marker
  kind: primary_source
  reference: PMID:30731133
  locator: Table 1, crd1 single and double mutant rows, and Methods on synthetic interactions.
  summary: The authors describe crosses using a URA3-marked crd1 parent. The double
    mutant rows list KanMX4 at CRD1. Retain the gene combinations reported in Figure
    4 without inferring the exact marker arrangement.
  snapshot_sha256: 6d42794ef4ae4e13e58c2a1caaf3497d7e8d1d7c898cefbd6da01571a00ab91d
  support: context_only
  accessed_at: '2026-12-28T21:30:44.238989Z'
- evidence_id: shuttle-cit2-transcript
  kind: primary_source
  reference: PMID:30731133
  locator: Table 1, Figure 3 and Results on glyoxylate cycle transcripts.
  summary: The ACT1-normalized CIT2 RNA signal increased in the cardiolipin-deficient
    strain in the FGY3 series. The BY4741 comparison did not show the same increase.
    These data measure neither protein abundance nor reaction rate.
  snapshot_sha256: 6d42794ef4ae4e13e58c2a1caaf3497d7e8d1d7c898cefbd6da01571a00ab91d
  support: context_only
  accessed_at: '2026-12-28T21:30:44.238989Z'
- evidence_id: shuttle-cit2-rescue
  kind: primary_source
  reference: PMID:30731133
  locator: Figure 6A and Results on growth at elevated temperature.
  summary: Adding carnitine or acetylcarnitine improved growth of crd1 cells at 39
    °C. The panel compares wild type and crd1. It does not test whether Crc1 mediates
    this rescue.
  snapshot_sha256: 6d42794ef4ae4e13e58c2a1caaf3497d7e8d1d7c898cefbd6da01571a00ab91d
  support: context_only
  accessed_at: '2026-12-28T21:30:44.238989Z'
- evidence_id: shuttle-cit2-assay
  kind: primary_source
  reference: PMID:30731133
  locator: Methods for carnitine acetyltransferase and Figure 6B.
  summary: The assay used homogenates of oleate-grown cells, carnitine and labeled
    acetyl-CoA. Separation of acetylcarnitine from the donor allowed label in the
    ester to be measured. The assay does not distinguish organelles.
  snapshot_sha256: 6d42794ef4ae4e13e58c2a1caaf3497d7e8d1d7c898cefbd6da01571a00ab91d
  support: supports
  accessed_at: '2026-12-28T21:30:44.238989Z'
- evidence_id: shuttle-cit2-cat
  kind: primary_source
  reference: PMID:30731133
  locator: Figure 6B, wild type, crd1 and cat2 bars, and Table 1.
  summary: The transferase readout was similar in wild type and crd1 and near baseline
    in the cat2 control. Table 1 does not give a separate genotype for that control.
    This assay cannot assign the small remaining signal to either Yat protein.
  snapshot_sha256: 6d42794ef4ae4e13e58c2a1caaf3497d7e8d1d7c898cefbd6da01571a00ab91d
  support: supports
  accessed_at: '2026-12-28T21:30:44.238989Z'
- evidence_id: shuttle-cit2-oxidation
  kind: primary_source
  reference: PMID:30731133
  locator: Methods for carnitine acetylcarnitine translocase and Figure 6C.
  summary: The authors supplied labeled acetylcarnitine to permeabilized spheroplasts
    from oleate-grown cells and trapped labeled carbon dioxide. The assay integrates
    entry and subsequent metabolism. It does not directly measure carrier exchange.
  snapshot_sha256: 6d42794ef4ae4e13e58c2a1caaf3497d7e8d1d7c898cefbd6da01571a00ab91d
  support: supports
  accessed_at: '2026-12-28T21:30:44.238989Z'
- evidence_id: shuttle-cit2-crc
  kind: primary_source
  reference: PMID:30731133
  locator: Figure 6C, wild type, crd1 and crc1 bars.
  summary: The crc1 mutant retained only a small fraction of the wild-type oxidation
    signal from supplied acetylcarnitine. The crd1 signal remained close to wild type
    despite the growth interaction between the two mutations.
  snapshot_sha256: 6d42794ef4ae4e13e58c2a1caaf3497d7e8d1d7c898cefbd6da01571a00ab91d
  support: supports
  accessed_at: '2026-12-28T21:30:44.238989Z'
- evidence_id: shuttle-cit2-supply
  kind: primary_source
  reference: PMID:30731133
  locator: Figure 6D and Results on cellular carnitine.
  summary: The authors report a small decrease in free carnitine in the crd1 comparison
    that did not reach significance. The measurement does not separate uptake, intracellular
    distribution and use.
  snapshot_sha256: 6d42794ef4ae4e13e58c2a1caaf3497d7e8d1d7c898cefbd6da01571a00ab91d
  support: context_only
  accessed_at: '2026-12-28T21:30:44.238989Z'
- evidence_id: shuttle-cit2-oleate
  kind: primary_source
  reference: PMID:30731133
  locator: Figure 7A–C and Results on fatty acid oxidation.
  summary: The crd1 mutant retained fatty acid oxidation and grew better with added
    oleate. With oleate at 39 °C the authors report acetyl-CoA at about 74% of wild
    type. The separate glucose comparison cited here gives about 11% of wild type.
  snapshot_sha256: 6d42794ef4ae4e13e58c2a1caaf3497d7e8d1d7c898cefbd6da01571a00ab91d
  support: supports
  accessed_at: '2026-12-28T21:30:44.238989Z'
- evidence_id: shuttle-cit2-glucose
  kind: primary_source
  reference: PMID:27941023
  locator: Figure 3 and legend and Results on acetyl-CoA at elevated temperatures.
  summary: HPLC-MS/MS of whole-cell extracts showed less acetyl-CoA in crd1 cells
    at elevated temperatures on glucose. At 39 °C the mutant bar is close to one tenth
    of wild type. The text reports an 80% decrease. The direction is clear despite
    the numerical difference.
  snapshot_sha256: b6124a1a69d1e92afe3600887d82bb5eff7e240440c0a439716ed1dc6fe5f7ee
  support: supports
  accessed_at: '2026-12-28T21:30:44.238989Z'
- evidence_id: shuttle-cit2-acetate
  kind: primary_source
  reference: PMID:27941023
  locator: Figure 6A and B, acetate at 30 °C.
  summary: On acetate, crd1 cells had less acetyl-CoA and lower acetyl-CoA synthetase
    activity than wild type. The measurements concern separate readouts and do not
    identify a mitochondrial pool.
  snapshot_sha256: b6124a1a69d1e92afe3600887d82bb5eff7e240440c0a439716ed1dc6fe5f7ee
  support: supports
  accessed_at: '2026-12-28T21:30:44.238989Z'
- evidence_id: shuttle-cit2-pdh
  kind: primary_source
  reference: PMID:27941023
  locator: Figure 7C and D, pyruvate dehydrogenase activity.
  summary: The comparison of mitochondrial pyruvate dehydrogenase activity did not
    show a corresponding deficit in crd1. Cardiolipin addition in a separate assay
    does not resolve the source of the acetyl-CoA used in vivo.
  snapshot_sha256: b6124a1a69d1e92afe3600887d82bb5eff7e240440c0a439716ed1dc6fe5f7ee
  support: context_only
  accessed_at: '2026-12-28T21:30:44.238989Z'
- evidence_id: shuttle-cit2-plate
  kind: primary_source
  reference: PMID:22876324
  locator: Strain table and Results on CIT2 disruption, Figure 1.
  summary: SCIYC06, a cit2 derivative of CEN.PK113-5D, grew on plates with glycerol,
    ethanol or acetate without added carnitine. The authors report a small growth
    reduction. This experiment did not test a YAT deletion.
  snapshot_sha256: 0ab7ad71dc55a2faece7eb37fa5e00c9242981ed0847d489549c4357680df258
  support: context_only
  accessed_at: '2026-12-28T21:30:44.238989Z'
- evidence_id: shuttle-cit2-liquid
  kind: primary_source
  reference: PMID:22876324
  locator: Figure 2A and C and Results on glucose depletion.
  summary: In liquid culture SCIYC06 showed little further biomass increase after
    glucose depletion despite ethanol consumption and acetate accumulation. The plate
    and batch observations cannot identify the route used on plates.
  snapshot_sha256: 0ab7ad71dc55a2faece7eb37fa5e00c9242981ed0847d489549c4357680df258
  support: context_only
  accessed_at: '2026-12-28T21:30:44.238989Z'
- evidence_id: shuttle-cit2-genetic
  kind: primary_source
  reference: PMID:3023912
  locator: Abstract, identification of CIT2 and comparison of gene disruptions.
  summary: The investigators isolated a second yeast citrate synthase gene. Loss of
    both CIT1 and CIT2 was required for glutamate dependence and poor growth on rich
    lactate medium in that study.
  snapshot_sha256: dd60ccdde70454418facf2a8394f4c885a34c2503615a68486c4c45aa4438607
  support: supports
  accessed_at: '2026-12-28T21:30:44.238989Z'
- evidence_id: shuttle-cit2-peak
  kind: primary_source
  reference: PMID:2181273
  locator: Abstract, wild-type density gradient and CIT1 disruption.
  summary: Oleate-grown wild type had a major mitochondrial citrate synthase peak
    and a smaller peroxisomal peak. The latter was sensitive to alkaline incubation.
    With CIT1 disrupted the major peak tracked peroxisomes and the activity was alkali
    sensitive.
  snapshot_sha256: 9765bc2102edab139094b54e05626c20d0a3a68af0196dd4328f471c60028e2b
  support: supports
  accessed_at: '2026-12-28T21:30:44.238989Z'
- evidence_id: shuttle-cit2-pleiotropy
  kind: primary_source
  reference: PMID:2181273
  locator: Abstract, CIT2 disruption in oleate.
  summary: The authors also report impaired lipid mobilization and unstable peroxisomes
    in their cit2 strain. A defect on oleate need not reflect only the removal of
    a reaction.
  snapshot_sha256: 9765bc2102edab139094b54e05626c20d0a3a68af0196dd4328f471c60028e2b
  support: context_only
  accessed_at: '2026-12-28T21:30:44.238989Z'
- evidence_id: shuttle-cit2-locations
  kind: database
  reference: UniProtKB:P08679
  locator: '#/comments/5/subcellularLocations/0 and /1.'
  summary: The reviewed Cit2 entry lists cytoplasm and peroxisome. The peroxisomal
    assignment cites the fractionation study. It does not establish an exclusive location.
  snapshot_sha256: e80bf218e9ec0175dc1e7a8d348819144b09c369efe45e0368b4acc673a80cd8
  support: supports
  accessed_at: '2026-12-28T21:30:44.238989Z'
- evidence_id: shuttle-cit2-synthase
  kind: database
  reference: UniProtKB:P08679
  locator: '#/comments/1/reaction, name, ecNumber, reactionCrossReferences and evidences.'
  summary: The reviewed Cit2 entry assigns EC 2.3.3.16 and RHEA:16845 with six ChEBI
    participants. It cites PMID 3023912 and a sequence rule. The reaction annotation
    is separate from evidence for a particular cellular route.
  snapshot_sha256: e80bf218e9ec0175dc1e7a8d348819144b09c369efe45e0368b4acc673a80cd8
  support: supports
  accessed_at: '2026-12-28T21:30:44.238989Z'
- evidence_id: shuttle-cit2-crdmem
  kind: database
  reference: UniProtKB:Q07560
  locator: '#/comments/0/texts and #/comments/5/subcellularLocations/0.'
  summary: The reviewed entry assigns cardiolipin synthesis to Crd1 and places it
    at the mitochondrial inner membrane. The location annotation cites PMID 9442089.
    Shared location does not demonstrate interaction with Crc1.
  snapshot_sha256: 5aad96b41858b90d0ac843362e8163c20967b12530fd09ccb86b04e7d48146dd
  support: supports
  accessed_at: '2026-12-28T21:30:44.238989Z'
- evidence_id: shuttle-cit2-direction
  kind: database
  reference: RHEA:16845
  locator: RDF resources 16845 and 16846, equation, substrates, products and isTransport.
  summary: The forward reaction 16846 uses oxaloacetate, acetyl-CoA and water to form
    citrate, CoA and a hydron. Rhea classifies it as balanced and not a transport
    reaction.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-28T21:30:44.238989Z'
- evidence_id: shuttle-cit2-chem16452
  kind: database
  reference: RHEA:16845
  locator: RDF 16846 substrates, 16845_L contains1, Participant_16845_compound_5219
    and Compound_5219.
  summary: Rhea places oxaloacetate (CHEBI:16452) with coefficient one on the substrate
    side of citrate formation. The formal ionization state is part of the balanced
    equation.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-28T21:30:44.238989Z'
- evidence_id: shuttle-cit2-chem57288
  kind: database
  reference: RHEA:16845
  locator: RDF 16846 substrates, 16845_L contains1, Participant_16845_compound_4271
    and Compound_4271.
  summary: Rhea places acetyl-CoA (CHEBI:57288) with coefficient one on the substrate
    side of citrate formation. The formal ionization state is part of the balanced
    equation.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-28T21:30:44.238989Z'
- evidence_id: shuttle-cit2-chem15377
  kind: database
  reference: RHEA:16845
  locator: RDF 16846 substrates, 16845_L contains1, Participant_16845_compound_1283
    and Compound_1283.
  summary: Rhea places H2O (CHEBI:15377) with coefficient one on the substrate side
    of citrate formation. The formal ionization state is part of the balanced equation.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-28T21:30:44.238989Z'
- evidence_id: shuttle-cit2-chem16947
  kind: database
  reference: RHEA:16845
  locator: RDF 16846 products, 16845_R contains1, Participant_16845_compound_5244
    and Compound_5244.
  summary: Rhea places citrate (CHEBI:16947) with coefficient one on the product side
    of citrate formation. The formal ionization state is part of the balanced equation.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-28T21:30:44.238989Z'
- evidence_id: shuttle-cit2-chem57287
  kind: database
  reference: RHEA:16845
  locator: RDF 16846 products, 16845_R contains1, Participant_16845_compound_1264
    and Compound_1264.
  summary: Rhea places CoA (CHEBI:57287) with coefficient one on the product side
    of citrate formation. The formal ionization state is part of the balanced equation.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-28T21:30:44.238989Z'
- evidence_id: shuttle-cit2-chem15378
  kind: database
  reference: RHEA:16845
  locator: RDF 16846 products, 16845_R contains1, Participant_16845_compound_3249
    and Compound_3249.
  summary: Rhea places H(+) (CHEBI:15378) with coefficient one on the product side
    of citrate formation. The formal ionization state is part of the balanced equation.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-28T21:30:44.238989Z'
- evidence_id: shuttle-contact-pex
  kind: database
  reference: UniProtKB:P25584
  locator: P25584, genes, SGD cross-reference and sequence
  summary: The reviewed S288C entry identifies PEX34 as YCL056C, SGD S000000561. Its
    144 residues match the sequence printed in Figure 1E of the localization study.
  snapshot_sha256: 4e3038b45a05518fec30e328347f3c9c284b135bdaa1b7a56e8e7963fce779ae
  support: supports
  accessed_at: '2026-12-29T00:21:30.996453Z'
- evidence_id: shuttle-contact-fzo
  kind: database
  reference: UniProtKB:P38297
  locator: P38297, genes, SGD cross-reference and residue 201
  summary: The S288C FZO1 reference maps YBR179C to SGD S000000383 and has serine
    at position 201. The reference sequence identifies the substitution site without
    establishing the complete sequence of each tagged protein.
  snapshot_sha256: c0983973e145e779049877368916996ca7d50bdb3189479e2a63b68e6af6ba37
  support: supports
  accessed_at: '2026-12-29T00:21:30.996453Z'
- evidence_id: shuttle-contact-tag
  kind: primary_source
  reference: PMID:21441307
  locator: Results, Pex34p localization and Figure 1A–C
  summary: The authors identify YCL056C as PEX34. The N-terminal GFP fusion overlapped
    the Pot1 marker in puncta. In the gradient, GFP-Pex34 tracked Pot1 through both
    peaks. The strongest Sdh2 signal was in later fractions.
  snapshot_sha256: 1994d0372167380a0f931fc4967b36518db232546bdafa83a4bea51449820daa
  support: supports
  accessed_at: '2026-12-29T00:21:30.996453Z'
- evidence_id: shuttle-contact-pellet
  kind: primary_source
  reference: PMID:21441307
  locator: Figure 1D–E and Results, organelle extraction
  summary: After lysis, GFP-Pex34 remained in the membrane fraction while Pot1 entered
    the supernatant. After carbonate extraction, GFP-Pex34 and Pex3 remained in the
    pellet and Pex27 was released. The three proposed membrane spans are predictions.
  snapshot_sha256: 1994d0372167380a0f931fc4967b36518db232546bdafa83a4bea51449820daa
  support: supports
  accessed_at: '2026-12-29T00:21:30.996453Z'
- evidence_id: shuttle-contact-number
  kind: primary_source
  reference: PMID:21441307
  locator: Results on peroxisome abundance and Figure 2A–B
  summary: Cells lacking PEX34 had fewer Pot1-GFP puncta per cell than wild type over
    the oleate time course. The count measures peroxisome abundance and cannot establish
    the fraction adjacent to mitochondria.
  snapshot_sha256: 1994d0372167380a0f931fc4967b36518db232546bdafa83a4bea51449820daa
  support: context_only
  accessed_at: '2026-12-29T00:21:30.996453Z'
- evidence_id: shuttle-contact-screen
  kind: primary_source
  reference: PMID:29720625
  locator: Figure 3a–b and Results, microscopy screen
  summary: The screen used N-terminal mCherry fusions under the TEF2 promoter. Overexpressing
    either Pex34 or Fzo1 expanded the split reporter signal. The authors found no
    clear loss of that signal on deletion of PEX34 alone.
  snapshot_sha256: 5de89a141d1d73dfff8248cad35d7f77b723b2c6291276b16ef669d987f9dcb1
  support: context_only
  accessed_at: '2026-12-29T00:21:30.996453Z'
- evidence_id: shuttle-contact-apposition
  kind: primary_source
  reference: PMID:29720625
  locator: Figure 3c and Results on Pex34 localization
  summary: Without the split reporter, the fraction of Pex3-GFP puncta overlapping
    the mitochondrial marker rose from 46% in control cells to 68% with mCherry-Pex34
    overexpression. The authors also observed more peroxisomes.
  snapshot_sha256: 5de89a141d1d73dfff8248cad35d7f77b723b2c6291276b16ef669d987f9dcb1
  support: supports
  accessed_at: '2026-12-29T00:21:30.996453Z'
- evidence_id: shuttle-contact-speed
  kind: primary_source
  reference: PMID:29720625
  locator: Figure 3d–e, organelle markers and median speed labels
  summary: Peroxisomes clustered near mitochondria with Fzo1 overexpression. The median
    speeds in µm/s were 0.359 for control, 0.210 for the split reporter, 0.205 for
    Fzo1 overexpression and 0.256 for Pex34 overexpression. The overexpression comparisons
    used cells without the split reporter.
  snapshot_sha256: 5de89a141d1d73dfff8248cad35d7f77b723b2c6291276b16ef669d987f9dcb1
  support: supports
  accessed_at: '2026-12-29T00:21:30.996453Z'
- evidence_id: shuttle-contact-trunc
  kind: primary_source
  reference: PMID:29720625
  locator: Figure 4a–b, control, full-length and Δ547 comparisons
  summary: Full-length mCherry-Fzo1 concentrated in patches on mitochondria. A truncation
    lacking the N-terminal GTPase region also increased organelle overlap on overexpression.
    The authors report altered mitochondrial shape with full-length overexpression
    but no such change for the truncation.
  snapshot_sha256: 5de89a141d1d73dfff8248cad35d7f77b723b2c6291276b16ef669d987f9dcb1
  support: supports
  accessed_at: '2026-12-29T00:21:30.996453Z'
- evidence_id: shuttle-contact-pool
  kind: primary_source
  reference: PMID:29720625
  locator: Figure 4c–e and Results, Fzo1 distribution
  summary: The Fzo1-13Myc pellet contained porin. The extra-mitochondrial Fzo1 signal
    was clearer in cells lacking Mdm30. The investigators could not establish peroxisomal
    Fzo1 at endogenous levels in this study.
  snapshot_sha256: 5de89a141d1d73dfff8248cad35d7f77b723b2c6291276b16ef669d987f9dcb1
  support: context_only
  accessed_at: '2026-12-29T00:21:30.996453Z'
- evidence_id: shuttle-contact-reporter
  kind: primary_source
  reference: PMID:29720625
  locator: Figure 5a–b and Results comparing oleate and ethanol
  summary: Oleate-grown cells showed more contact reporter puncta per cell than ethanol-grown
    cells despite similar peroxisome counts. The authors compared Pex11-mCherry and
    split reporter puncta across four experiments.
  snapshot_sha256: 5de89a141d1d73dfff8248cad35d7f77b723b2c6291276b16ef669d987f9dcb1
  support: context_only
  accessed_at: '2026-12-29T00:21:30.996453Z'
- evidence_id: shuttle-contact-axis
  kind: primary_source
  reference: PMID:29720625
  locator: Figure 5c–d, horizontal axes and Methods, β-oxidation assays
  summary: The panels plot the distribution of label between carbon dioxide and acid-soluble
    products after supplying labeled octanoate. Each stacked bar totals 100%. The
    methods give five experiments for panel c and three for panel d. The plots do
    not give absolute rates of acetylcarnitine transfer.
  snapshot_sha256: 5de89a141d1d73dfff8248cad35d7f77b723b2c6291276b16ef669d987f9dcb1
  support: supports
  accessed_at: '2026-12-29T00:21:30.996453Z'
- evidence_id: shuttle-contact-control
  kind: primary_source
  reference: PMID:29720625
  locator: Figure 5c, control and split reporter with or without Fzo1 overexpression
  summary: The carbon dioxide share is close to 27% in all three bars. The reporter
    and overexpression of Fzo1 increased proximity in imaging assays without increasing
    this share in the oxidation experiment.
  snapshot_sha256: 5de89a141d1d73dfff8248cad35d7f77b723b2c6291276b16ef669d987f9dcb1
  support: supports
  accessed_at: '2026-12-29T00:21:30.996453Z'
- evidence_id: shuttle-contact-deletions
  kind: primary_source
  reference: PMID:29720625
  locator: Figure 5d–e and Results, comparison of the two export routes
  summary: With Pex34 overexpression the carbon dioxide share reached about 54%. Loss
    of CIT2 brought it near the reporter control. Loss of CAT2 reduced it to about
    36%. The authors favor a contribution from citrate. The mitochondrial partner
    of Pex34 remains unspecified in the model.
  snapshot_sha256: 5de89a141d1d73dfff8248cad35d7f77b723b2c6291276b16ef669d987f9dcb1
  support: supports
  accessed_at: '2026-12-29T00:21:30.996453Z'
- evidence_id: shuttle-contact-wt
  kind: primary_source
  reference: DOI:10.1371/journal.pbio.3002602.s007
  locator: S1 Table, MCY1675 and MCY1677, Figure 1
  summary: The W303 derivatives carry FZO1-EGFP, PEX3-mCherry and mitochondrial BFP.
    MCY1675 is the control. The MCY1677 entry lists a disrupted MDM30 locus and a
    covering plasmid. The article distinguishes the deletion condition from the control.
  snapshot_sha256: b4bdbca2ce23cad750780b7fc865d121778d03099db70d1a2d8d04c8d8ff8393
  support: context_only
  accessed_at: '2026-12-29T00:21:30.996453Z'
- evidence_id: shuttle-contact-native
  kind: primary_source
  reference: PMID:38669296
  locator: Results and Figure 1C–D, organelle capture from supernatant
  summary: Pex3-6HA and Fzo1-13Myc were detectable in supernatant lacking detectable
    porin. The authors report a specific Myc signal after Pex3 capture from cells
    lacking Mdm30. A separate fluorescence experiment tested the wild-type background.
    Isolation of an organelle does not prove a direct interaction between its proteins.
  snapshot_sha256: 8326fa2942f0dd1b277766e5af158fb6c825e6d7a26da220262d3c913eb49152
  support: supports
  accessed_at: '2026-12-29T00:21:30.996453Z'
- evidence_id: shuttle-contact-fluorescent
  kind: primary_source
  reference: PMID:38669296
  locator: Figure 1A and E–H and Results on the independent capture assay
  summary: Mitochondrial fluorescence overlapped a pool of Fzo1-GFP in cells. Capturing
    Pex3-mCherry from the supernatant recovered Fzo1-GFP without the mitochondrial
    BFP signal. Detergent removed the specific GFP signal. The authors detected this
    peroxisome-associated pool even in the control.
  snapshot_sha256: 8326fa2942f0dd1b277766e5af158fb6c825e6d7a26da220262d3c913eb49152
  support: supports
  accessed_at: '2026-12-29T00:21:30.996453Z'
- evidence_id: shuttle-contact-alleles
  kind: primary_source
  reference: DOI:10.1371/journal.pbio.3002602.s007
  locator: S1 Table, Figure 2C rows MCY1771, MCY1772 and MCY2112
  summary: The strains are W303 derivatives lacking chromosomal FZO1. They express
    plasmid GFP-Fzo1 or GFP-Fzo1 S201N with Pex3-mCherry and mitochondrial BFP. The
    mgm1 deletion control carries the wild-type fusion. The table and panel indicate
    GFP-Fzo1 despite reversed tag order in the legend.
  snapshot_sha256: b4bdbca2ce23cad750780b7fc865d121778d03099db70d1a2d8d04c8d8ff8393
  support: context_only
  accessed_at: '2026-12-29T00:21:30.996453Z'
- evidence_id: shuttle-contact-cell
  kind: primary_source
  reference: PMID:38669296
  locator: Figure 2A–C and Results, GTPase substitution
  summary: The S201N preparation gave stronger peroxisome-associated GFP signal but
    a lower fraction of attached peroxisomes in cells. Removing Mgm1 did not produce
    a comparable decrease. More peroxisome-associated Fzo1 alone did not predict greater
    attachment.
  snapshot_sha256: 8326fa2942f0dd1b277766e5af158fb6c825e6d7a26da220262d3c913eb49152
  support: supports
  accessed_at: '2026-12-29T00:21:30.996453Z'
- evidence_id: shuttle-contact-counts
  kind: primary_source
  reference: DOI:10.1371/journal.pbio.3002602.s009
  locator: S1 Data, sheet 2C, rows 4, 9 and 14, columns B–D, F–H and J–L
  summary: Averaging the three attached fractions gives 47.40% for wild type, 35.31%
    for S201N and 49.49% for the mgm1 deletion control. The S201N comparison is a
    decrease of 12.09 percentage points. These denominators count peroxisomes scored
    in whole cells.
  snapshot_sha256: 0c3029323f770ced8a1b0235d2af1c45b3a2200f320577d9bd44e8445aebf17e
  support: supports
  accessed_at: '2026-12-29T00:21:30.996453Z'
- evidence_id: shuttle-contact-mixgen
  kind: primary_source
  reference: DOI:10.1371/journal.pbio.3002602.s007
  locator: S1 Table, MCY1842, MCY1847, MCY1843 and MCY1978
  summary: The capture controls differ in Pex3-mCherry labeling. MCY1843 and its pex34
    derivative MCY1978 carry mitochondrial GFP. In the mixing comparison the PEX34
    deletion applies to the source of the mitochondrial fraction.
  snapshot_sha256: b4bdbca2ce23cad750780b7fc865d121778d03099db70d1a2d8d04c8d8ff8393
  support: context_only
  accessed_at: '2026-12-29T00:21:30.996453Z'
- evidence_id: shuttle-contact-mix
  kind: primary_source
  reference: PMID:38669296
  locator: Figure 2D–E and Results, organelle mixing
  summary: Peroxisomes from the mdm30 background were captured separately before addition
    of mitochondrial fractions. With S201N on the mitochondrial side the specific
    signal fell to background. A residual signal remained with fractions from cells
    also lacking PEX34.
  snapshot_sha256: 8326fa2942f0dd1b277766e5af158fb6c825e6d7a26da220262d3c913eb49152
  support: supports
  accessed_at: '2026-12-29T00:21:30.996453Z'
- evidence_id: shuttle-contact-denominator
  kind: primary_source
  reference: DOI:10.1371/journal.pbio.3002602.s009
  locator: S1 Data, sheet 2E, rows 4–5 and 23–24, columns A–M and Q
  summary: For wild type the attachment counts sum to 18 of 470 beads with the Pex3
    tag and 12 of 451 without it. The corresponding frequencies are 3.83% and 2.66%.
    Dividing their difference by their sum and multiplying by 100 gives 18.01, the
    normalized contrast in Q23.
  snapshot_sha256: 0c3029323f770ced8a1b0235d2af1c45b3a2200f320577d9bd44e8445aebf17e
  support: supports
  accessed_at: '2026-12-29T00:21:30.996453Z'
- evidence_id: shuttle-contact-scores
  kind: primary_source
  reference: DOI:10.1371/journal.pbio.3002602.s009
  locator: S1 Data, sheet 2E, rows 8–17 and 27–36, especially Q27, Q31 and Q35
  summary: The normalized difference for S201N is −0.58. With the pex34 mitochondrial
    preparation the values are 42.61 for wild type and 25.76 for S201N. A negative
    difference reflects the control subtraction. These values cannot be read as percentages
    of peroxisomes attached in cells.
  snapshot_sha256: 0c3029323f770ced8a1b0235d2af1c45b3a2200f320577d9bd44e8445aebf17e
  support: supports
  accessed_at: '2026-12-29T00:21:30.996453Z'
- evidence_id: shuttle-contact-dose
  kind: primary_source
  reference: DOI:10.1371/journal.pbio.3002602.s009
  locator: S1 Data, sheets 3E and 3F, rows 2–7, attached and total columns
  summary: In the CYC, native and TEF promoter conditions for OLE1, the mean attached
    fractions were 39.04%, 48.61% and 58.59% in sheet 3E and 37.94%, 45.51% and 55.62%
    with PEX34 deleted in sheet 3F. Each mean uses three replicates.
  snapshot_sha256: 0c3029323f770ced8a1b0235d2af1c45b3a2200f320577d9bd44e8445aebf17e
  support: supports
  accessed_at: '2026-12-29T00:21:30.996453Z'
- evidence_id: shuttle-contact-markers
  kind: primary_source
  reference: DOI:10.1371/journal.pbio.3002602.s007
  locator: S1 Table, MCY1861, MCY1863, MCY1865 and MCY2101
  summary: The Figure 3E entries list mitochondrial GFP and Pex3-mCherry. The Figure
    3F entry for MCY2101 lists Om45-GFP and RFP-SKL. The Figure 3 legend describes
    plasmid exchange in MCY2101. The table and the mCherry description for panel E
    cannot establish an identical peroxisome label across panels.
  snapshot_sha256: b4bdbca2ce23cad750780b7fc865d121778d03099db70d1a2d8d04c8d8ff8393
  support: context_only
  accessed_at: '2026-12-29T00:21:30.996453Z'
- evidence_id: shuttle-contact-series
  kind: primary_source
  reference: PMID:38669296
  locator: Figure 3D–F and Results on fatty acid desaturation
  summary: The response to changing OLE1 expression persisted without Pex34. The mitochondrial
    markers differ between panels E and F. Within-series changes support a role for
    factors besides Pex34, while the small differences between panels cannot isolate
    a Pex34 effect.
  snapshot_sha256: 8326fa2942f0dd1b277766e5af158fb6c825e6d7a26da220262d3c913eb49152
  support: context_only
  accessed_at: '2026-12-29T00:21:30.996453Z'
- evidence_id: shuttle-contact-model
  kind: primary_source
  reference: PMID:38669296
  locator: Discussion and Figure 8A–B, interpretation of citrate transfer
  summary: The proposed explanation for altered mitochondrial fusion includes changes
    in citrate transfer and competition from succinate. The authors present this as
    a model. The attachment measurements do not identify the metabolite crossing either
    membrane.
  snapshot_sha256: 8326fa2942f0dd1b277766e5af158fb6c825e6d7a26da220262d3c913eb49152
  support: context_only
  accessed_at: '2026-12-29T00:21:30.996453Z'
- evidence_id: reporter-alpha
  kind: primary_source
  reference: PMID:37296670 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/PMC10252432.1.xml
  locator: Results 2.1, first paragraph and Figure 1C–D.
  summary: The authors fused the alpha fragment of beta-galactosidase to protein C
    termini at the native loci. A blue colony on X-gal indicated complementation with
    the omega fragment targeted to the mitochondrial matrix.
  snapshot_sha256: 2dbbadd77aee47e6bad3f445e974578d88b630a95f15ae01d7b77f11e601504e
  support: supports
  accessed_at: '2026-12-29T04:20:39.783564Z'
- evidence_id: reporter-mating
  kind: primary_source
  reference: PMID:37296670 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/PMC10252432.1.xml
  locator: Methods 4.5, C-SWAT Library.
  summary: The donor strain yMS2085 carried the pMS859 alpha cassette. The authors
    mated the resulting tagged collection with BY4742 carrying the mitochondrial omega
    plasmid. They scored the colonies after 72 hours.
  snapshot_sha256: 2dbbadd77aee47e6bad3f445e974578d88b630a95f15ae01d7b77f11e601504e
  support: supports
  accessed_at: '2026-12-29T04:20:39.783564Z'
- evidence_id: reporter-yat2-blue
  kind: primary_source
  reference: DOI:10.3390/cells12111550 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/cells-12-01550-s001.zip
  locator: Table S8. S. cerevisiae Data, B3193:G3193. Legend D and key for B, W and
    LB.
  summary: The row for YER024W (YAT2) records B in the mitochondrial omega column
    of the C-SWAT screen. The key defines B as a blue colony. The dual classification
    in column E comes from earlier annotations.
  snapshot_sha256: 37bd180671ba15e99b08e3855bcdaf74580fcd2e54266a616aff7c1d295063a7
  support: supports
  accessed_at: '2026-12-29T04:20:39.783564Z'
- evidence_id: reporter-yat2-validation
  kind: primary_source
  reference: DOI:10.3390/cells12111550 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/cells-12-01550-s001.zip
  locator: Table S8, G3193:J3193 and N3193:Q3193. Supplementary PDF, Table S2, pp.
    7 and 12, YER024W.
  summary: YAT2 appears in Table S2. Its two overexpression validation cells are blank
    in both tables. The targeting sequence and full-length follow-up columns in Table
    S8 are also blank. The original screen is the only positive result for this strain
    in these tables.
  snapshot_sha256: 37bd180671ba15e99b08e3855bcdaf74580fcd2e54266a616aff7c1d295063a7
  support: supports
  accessed_at: '2026-12-29T04:20:39.783564Z'
- evidence_id: reporter-validation
  kind: primary_source
  reference: PMID:37296670 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/PMC10252432.1.xml
  locator: Results 2.1, paragraph starting with the selection of genes for verification,
    and Figure S1.
  summary: The authors tested a subset of the genomic screen by overexpressing tagged
    proteins with separate cytosolic and mitochondrial reporters. These tests did
    not establish the distribution or abundance of endogenous Yat2.
  snapshot_sha256: 2dbbadd77aee47e6bad3f445e974578d88b630a95f15ae01d7b77f11e601504e
  support: context_only
  accessed_at: '2026-12-29T04:20:39.783564Z'
- evidence_id: reporter-gfp
  kind: primary_source
  reference: PMID:41400464 https://pmc-oa-opendata.s3.amazonaws.com/PMC12707816.1/PMC12707816.1.xml
  locator: Figure 1 and Results on the haploid and diploid BiG Mito-Split collections.
  summary: The nuclear genes carried a C-terminal triple GFP11 tag under the native
    promoter. Mitochondrial DNA encoded GFP1–10. Fluorescence reports access of the
    tagged end to the mitochondrial matrix.
  snapshot_sha256: 05a93a4f1a1e85eafba0153bf2b76d93db18a2650b057bf635dd50a846bd68ca
  support: supports
  accessed_at: '2026-12-29T04:20:39.783564Z'
- evidence_id: reporter-diploid
  kind: primary_source
  reference: PMID:41400464 https://pmc-oa-opendata.s3.amazonaws.com/PMC12707816.1/PMC12707816.1.xml
  locator: Materials and methods, construction of RKY250 and of the diploid BiG Mito-Split
    library.
  summary: The authors mated the mitochondrial DNA-depleted tagged collection with
    RKY250. The negative controls carried the mitochondrial GFP fragment without the
    GFP11 tag.
  snapshot_sha256: 05a93a4f1a1e85eafba0153bf2b76d93db18a2650b057bf635dd50a846bd68ca
  support: supports
  accessed_at: '2026-12-29T04:20:39.783564Z'
- evidence_id: reporter-score
  kind: primary_source
  reference: PMID:41400464 https://pmc-oa-opendata.s3.amazonaws.com/PMC12707816.1/PMC12707816.1.xml
  locator: Materials and methods, secondary screen of 543 selected strains, 123 controls
    and additional strains. Figure 2, figure supplement 1.
  summary: The authors used the red mitochondrial marker to segment the images. They
    expressed median mitochondrial GFP intensity relative to the control mean and
    standard deviation. Scores above five standard deviations counted as confident
    signals.
  snapshot_sha256: 05a93a4f1a1e85eafba0153bf2b76d93db18a2650b057bf635dd50a846bd68ca
  support: supports
  accessed_at: '2026-12-29T04:20:39.783564Z'
- evidence_id: reporter-cat2-split
  kind: primary_source
  reference: DOI:10.7554/eLife.98889 https://cdn.elifesciences.org/articles/98889/elife-98889-supp1-v1.xlsx
  locator: Data, A282:R282 (YML042W, plate 2, O19). Compare Newly_visualized, row
    24 and Legend, rows 9–19.
  summary: Cat2 scored 15.35 in glucose log phase, 37.03 in stationary phase, 7.23
    under phosphate depletion and 14.72 with DTT. Four conditions exceeded the confidence
    threshold. The authors classified Cat2 as observed.
  snapshot_sha256: 79c44e69d3c172ee54ce22648c2d4309633a23c16a6911234c4f14837a4ef6e8
  support: supports
  accessed_at: '2026-12-29T04:20:39.783564Z'
- evidence_id: reporter-oleate
  kind: primary_source
  reference: DOI:10.7554/eLife.98889 https://cdn.elifesciences.org/articles/98889/elife-98889-supp1-v1.xlsx
  locator: Data, L282:M282. Compare columns C, E and M across rows 2–769, restricting
    the count to plate 2.
  summary: The nitrogen starvation score for Cat2 was 2.64. Its oleate value of about
    −29.84 has the same underlying value in 99 plate 2 wells, including 17 controls
    and both wells marked empty. It cannot establish a decrease in import on oleate.
  snapshot_sha256: 79c44e69d3c172ee54ce22648c2d4309633a23c16a6911234c4f14837a4ef6e8
  support: supports
  accessed_at: '2026-12-29T04:20:39.783564Z'
- evidence_id: reporter-sensitivity
  kind: primary_source
  reference: PMID:41400464 https://pmc-oa-opendata.s3.amazonaws.com/PMC12707816.1/PMC12707816.1.xml
  locator: Discussion, paragraphs on assay sensitivity and inner membrane proteins.
  summary: Incomplete tagging, tag effects and failure of the fragments to interact
    can limit detection. The authors also consider transient matrix exposure during
    import. The assay alone does not establish steady-state membrane attachment.
  snapshot_sha256: 05a93a4f1a1e85eafba0153bf2b76d93db18a2650b057bf635dd50a846bd68ca
  support: context_only
  accessed_at: '2026-12-29T04:20:39.783564Z'
- evidence_id: reporter-crc1
  kind: primary_source
  reference: DOI:10.7554/eLife.98889 https://cdn.elifesciences.org/articles/98889/elife-98889-supp1-v1.xlsx
  locator: Data, A620:R620 (YOR100C, plate 2, I13), and Legend, rows 4 and 9–19.
  summary: Crc1 entered the quantitative panel from the initial visual screen. None
    of its six scores exceeded three standard deviations. The final classification
    was not observed. This result leaves the native orientation of Crc1 unresolved.
  snapshot_sha256: 79c44e69d3c172ee54ce22648c2d4309633a23c16a6911234c4f14837a4ef6e8
  support: supports
  accessed_at: '2026-12-29T04:20:39.783564Z'
- evidence_id: reporter-counts
  kind: primary_source
  reference: DOI:10.3390/cells12111550 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/cells-12-01550-s001.zip
  locator: Table S8, G5:G5168 and I5:J5168. Compare the supplementary PDF, Tables
    S1 and S2, pp. 6–15.
  summary: The 386 blue and ten white entries in the mitochondrial screen account
    for the 396 distinct ORFs listed in Table S2. Inclusion in Table S2 alone does
    not establish a positive result. The Yat2 assignment uses the explicit score in
    Table S8.
  snapshot_sha256: 37bd180671ba15e99b08e3855bcdaf74580fcd2e54266a616aff7c1d295063a7
  support: context_only
  accessed_at: '2026-12-29T04:20:39.783564Z'
- evidence_id: reporter-controls
  kind: primary_source
  reference: DOI:10.3390/cells12111550 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/cells-12-01550-s001.zip
  locator: Table S8, G98:J98 and the nonblank pairs in I5:J5168. Compare Figure S1
    and Results 2.1.
  summary: The workbook has 20 blue pairs, seven blue and white pairs, three white
    pairs and one white and blue pair. That last row and Figure S1 identify Kgd2.
    The Results name Kgd1 and describe 20 positives and 11 negatives. The discrepancy
    does not change the blank Yat2 follow-up cells.
  snapshot_sha256: 37bd180671ba15e99b08e3855bcdaf74580fcd2e54266a616aff7c1d295063a7
  support: context_only
  accessed_at: '2026-12-29T04:20:39.783564Z'
- evidence_id: reporter-blank
  kind: primary_source
  reference: DOI:10.3390/cells12111550 https://pmc-oa-opendata.s3.amazonaws.com/PMC10252432.1/cells-12-01550-s001.zip
  locator: Table S8, rows 2292, 3193, 4674 and 4706. Columns B–J and legend A–F.
  summary: The mitochondrial C-SWAT cells for CAT2, CRC1 and YAT1 are blank. They
    differ from a recorded white colony. The GFP intensity in column H comes from
    another collection. It does not report complementation.
  snapshot_sha256: 37bd180671ba15e99b08e3855bcdaf74580fcd2e54266a616aff7c1d295063a7
  support: context_only
  accessed_at: '2026-12-29T04:20:39.783564Z'
- evidence_id: reporter-panel
  kind: primary_source
  reference: DOI:10.7554/eLife.98889 https://cdn.elifesciences.org/articles/98889/elife-98889-supp1-v1.xlsx
  locator: Data, columns A–C and Q–R, rows 2–769. Compare Legend and the Results on
    strain selection.
  summary: The 768 rows include 543 primary selections, 123 controls, 100 additional
    strains and two empty wells. Neither YAT1 nor YAT2 has a quantitative row under
    its gene name or systematic identifier. The two omissions supply no negative test
    of localization.
  snapshot_sha256: 79c44e69d3c172ee54ce22648c2d4309633a23c16a6911234c4f14837a4ef6e8
  support: context_only
  accessed_at: '2026-12-29T04:20:39.783564Z'
- evidence_id: reporter-calls
  kind: primary_source
  reference: DOI:10.7554/eLife.98889 https://cdn.elifesciences.org/articles/98889/elife-98889-supp1-v1.xlsx
  locator: Legend, rows 15–19. Data, N2:R769.
  summary: Of 395 observed entries, 15 do not meet both numerical criteria in the
    displayed scores. Three of these 15 have the additional imaging flag. Cat2 and
    Crc1 agree with the thresholds and lack this flag. Their results can be interpreted
    without reconstructing the other calls.
  snapshot_sha256: 79c44e69d3c172ee54ce22648c2d4309633a23c16a6911234c4f14837a4ef6e8
  support: context_only
  accessed_at: '2026-12-29T04:20:39.783564Z'
- evidence_id: reporter-bias
  kind: primary_source
  reference: PMID:41400464 https://pmc-oa-opendata.s3.amazonaws.com/PMC12707816.1/PMC12707816.1.xml
  locator: Results on the six growth conditions and Discussion of false negatives.
  summary: The authors explain that low signal can limit recovery under individual
    conditions. They recommend verification of each tagged strain before interpreting
    a negative result. In particular a weak signal cannot establish that a protein
    faces the intermembrane space.
  snapshot_sha256: 05a93a4f1a1e85eafba0153bf2b76d93db18a2650b057bf635dd50a846bd68ca
  support: context_only
  accessed_at: '2026-12-29T04:20:39.783564Z'
- evidence_id: reporter-preimport
  kind: primary_source
  reference: PMID:41400464 https://pmc-oa-opendata.s3.amazonaws.com/PMC12707816.1/PMC12707816.1.xml
  locator: Bykov et al., Introduction, final paragraph on the difference between nuclear
    and mitochondrial expression of the reporters.
  summary: With two nuclear constructs the fragments can meet in the cytosol before
    import. The BiG Mito-Split design restricts synthesis of GFP1–10 to mitochondria.
    This distinction limits what the earlier Yat2 complementation signal can establish.
  snapshot_sha256: 05a93a4f1a1e85eafba0153bf2b76d93db18a2650b057bf635dd50a846bd68ca
  support: context_only
  accessed_at: '2026-12-29T04:20:39.783564Z'
- evidence_id: mito-profile-summary
  kind: primary_source
  reference: PMID:28658629 https://doi.org/10.1016/j.celrep.2017.06.014
  locator: Table S1, Results, rows 224, 1918, 4825 and 6015, columns A–B, F, H, M,
    AT–AX and BE–BJ.
  summary: The sequences match Yat1, Yat2, Cat2 and Crc1 in S288C. The high-confidence
    list includes Yat1, Cat2 and Crc1. Only Crc1 has an experimental compartment call
    among these rows, shared between the intermembrane space and inner membrane.
  snapshot_sha256: 6ba5e58d420dccfa4369e75ce1c33796197fb236ac579bf43088004443da64e7
  support: supports
  accessed_at: '2026-12-29T06:25:27.894405Z'
- evidence_id: mito-profile-yat1
  kind: primary_source
  reference: DOI:10.1016/j.celrep.2017.06.014 https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/mmc3.xlsx
  locator: Table S2A row 64, B–D, J–U and BF–BQ. S2B row 2450 and S2C row 78, H–K.
  summary: Yat1 was quantified in all four crude fractions and none of the four gradient-purified
    fractions in S2A. In the separate purification comparison the four log₂ ratios
    ranged from −1.98 to −1.72. The mean was −1.842, placing Yat1 in class 3.
  snapshot_sha256: 1792892f06a12d4e1c80644720d8f6fd9ec0c87be044224a914186946cdc60b5
  support: supports
  accessed_at: '2026-12-29T06:25:27.894405Z'
- evidence_id: mito-profile-yat2
  kind: primary_source
  reference: DOI:10.1016/j.celrep.2017.06.014 https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/mmc3.xlsx
  locator: Table S2A row 955, B–D, J–U and BF–BQ. S2B row 2670 and S2C row 955, H–K.
  summary: The post-mitochondrial supernatant contained a Yat2 signal in all four
    replicates. The purified fraction yielded one value in four and no mean. The separate
    purified to crude comparison put Yat2 in class 3 with mean log₂ ratio −2.034 over
    four replicates.
  snapshot_sha256: 1792892f06a12d4e1c80644720d8f6fd9ec0c87be044224a914186946cdc60b5
  support: supports
  accessed_at: '2026-12-29T06:25:27.894405Z'
- evidence_id: mito-profile-ycopy
  kind: primary_source
  reference: DOI:10.1016/j.celrep.2017.06.014 https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/mmc3.xlsx
  locator: Table S2D rows 71 and 1070, K–N and Z–AX, groups 145 and 1151.
  summary: Whole-cell estimates for growth on glucose, galactose and glycerol were
    1,174, 1,369 and 8,293 copies per cell for Yat1 and 1,402, 1,826 and 7,857 for
    Yat2. The summaries match geometric means of three estimates per condition. These
    values do not measure enzyme activity.
  snapshot_sha256: 1792892f06a12d4e1c80644720d8f6fd9ec0c87be044224a914186946cdc60b5
  support: supports
  accessed_at: '2026-12-29T06:25:27.894405Z'
- evidence_id: mito-profile-cat-pure
  kind: primary_source
  reference: DOI:10.1016/j.celrep.2017.06.014 https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/mmc3.xlsx
  locator: Table S2A row 2569, J–U. S2B row 535, G–Q, and S2C row 2470, H–K.
  summary: All four gradient-purified fractions yielded a Cat2 signal. In the separate
    comparison, 199 unique peptides supported group 2682. Its four log₂ ratios of
    purified to crude mitochondria ranged from 0.257 to 0.332 with mean 0.291, in
    class 1.
  snapshot_sha256: 1792892f06a12d4e1c80644720d8f6fd9ec0c87be044224a914186946cdc60b5
  support: supports
  accessed_at: '2026-12-29T06:25:27.894405Z'
- evidence_id: mito-profile-crc-pure
  kind: primary_source
  reference: DOI:10.1016/j.celrep.2017.06.014 https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/mmc3.xlsx
  locator: Table S2A row 3235, J–U. S2B row 391, G–Q, and S2C row 3106, H–K.
  summary: Crc1 was quantified in each of the four purified fractions. The independent
    purification comparison reported 67 unique peptides for group 3324. The log₂ ratio
    of purified to crude mitochondria averaged 0.315 across four replicates, in class
    1.
  snapshot_sha256: 1792892f06a12d4e1c80644720d8f6fd9ec0c87be044224a914186946cdc60b5
  support: supports
  accessed_at: '2026-12-29T06:25:27.894405Z'
- evidence_id: mito-profile-copy
  kind: primary_source
  reference: DOI:10.1016/j.celrep.2017.06.014 https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/mmc3.xlsx
  locator: Table S2D rows 2813 and 3546, K–N and Z–AX. See S2E for the three label
    assignments.
  summary: For glucose, galactose and glycerol, the three-replicate geometric means
    were approximately 2,669, 4,095 and 22,420 copies of Cat2 per cell and 3,203,
    2,914 and 9,393 of Crc1. These estimates cover whole cells. The Cat2 estimates
    combine the organelle pools.
  snapshot_sha256: 1792892f06a12d4e1c80644720d8f6fd9ec0c87be044224a914186946cdc60b5
  support: supports
  accessed_at: '2026-12-29T06:25:27.894405Z'
- evidence_id: mito-profile-access
  kind: primary_source
  reference: DOI:10.1016/j.celrep.2017.06.014 https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/mmc3.xlsx
  locator: Table S2G, columns N–W and Z–AQ, and S2H, P, D and T series. Compare Figure
    5A–C of the article.
  summary: The study compared protease treatment of intact mitochondria, mitochondria
    with the outer membrane opened and lysed mitochondria. S1/M, S2/M and S3/M express
    recovery relative to untreated mitochondria in that order. The order of isotope
    labels reverses in replicate 2.
  snapshot_sha256: 1792892f06a12d4e1c80644720d8f6fd9ec0c87be044224a914186946cdc60b5
  support: supports
  accessed_at: '2026-12-29T06:25:27.894405Z'
- evidence_id: mito-profile-cat-access
  kind: primary_source
  reference: DOI:10.1016/j.celrep.2017.06.014 https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/mmc3.xlsx
  locator: Table S2G row 912, N–W and Z–AQ. S2H row 915, group 1029.
  summary: Cat2 gave mean ratios of 0.752, 0.792 and 1.061 in the three protease conditions.
    Its signal persisted even after lysis and the cluster field is blank. This series
    cannot establish matrix protection or membrane attachment.
  snapshot_sha256: 1792892f06a12d4e1c80644720d8f6fd9ec0c87be044224a914186946cdc60b5
  support: supports
  accessed_at: '2026-12-29T06:25:27.894405Z'
- evidence_id: mito-profile-crc-access
  kind: primary_source
  reference: DOI:10.1016/j.celrep.2017.06.014 https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/mmc3.xlsx
  locator: Table S2G row 1147, N–W and Z–AQ. S2H row 1150, group 1269.
  summary: The Crc1 protein ratios averaged 0.747, 0.093 and 0.017 across three replicates.
    The largest decrease followed opening of the outer membrane. The study assigned
    cluster 2. The protein ratios use selected gel slices and differ from the individual
    peptide measurements.
  snapshot_sha256: 1792892f06a12d4e1c80644720d8f6fd9ec0c87be044224a914186946cdc60b5
  support: supports
  accessed_at: '2026-12-29T06:25:27.894405Z'
- evidence_id: mito-profile-nterm
  kind: primary_source
  reference: DOI:10.1016/j.celrep.2017.06.014 https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/mmc3.xlsx
  locator: Table S2I row 3655, A–U, peptide 21629, group 1269. PXD007618, combined/txt/peptides.txt,
    ID 21629.
  summary: For Crc1 residues 2–22 the mean ratios were 0.793, 0.029 and 0.015. The
    three S2/M ratios calculated from deposited intensities were 0.024, 0.016 and
    0.047. All six corresponding treated and control intensities were positive. The
    pattern supports exposure of this region to the intermembrane space.
  snapshot_sha256: 1792892f06a12d4e1c80644720d8f6fd9ec0c87be044224a914186946cdc60b5
  support: supports
  accessed_at: '2026-12-29T06:25:27.894405Z'
- evidence_id: mito-profile-loop
  kind: primary_source
  reference: DOI:10.1016/j.celrep.2017.06.014 https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/mmc3.xlsx
  locator: Table S2I rows 4231 and 1325, peptide IDs 24831 and 7962. PXD007618, combined/txt/peptides.txt,
    corresponding IDs.
  summary: Residues 165–174 and 175–182 gave mean S2/M ratios of 0.565 and 0.641.
    After lysis the corresponding means were 0.030 and 0.025. Both peptides retained
    more signal than residues 2–22 in each S2 replicate. This contrast does not prove
    the orientation of the entire loop.
  snapshot_sha256: 1792892f06a12d4e1c80644720d8f6fd9ec0c87be044224a914186946cdc60b5
  support: supports
  accessed_at: '2026-12-29T06:25:27.894405Z'
- evidence_id: mito-profile-cterm
  kind: primary_source
  reference: DOI:10.1016/j.celrep.2017.06.014 https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/mmc3.xlsx
  locator: Table S2I rows 3407–3409, F–G and P–U. PXD007618 peptide IDs 20272–20274.
  summary: The 304–327 peptide has no reported mean ratio. For 304–323, S2/M was about
    1.007 with a reported error of 0.462. For 304–324 the table gives the upper plotting
    value of 1.3. These overlapping peptides do not locate the C terminus.
  snapshot_sha256: 1792892f06a12d4e1c80644720d8f6fd9ec0c87be044224a914186946cdc60b5
  support: supports
  accessed_at: '2026-12-29T06:25:27.894405Z'
- evidence_id: mito-profile-helices
  kind: database
  reference: UniProtKB:Q12289 https://rest.uniprot.org/uniprotkb/Q12289.json
  locator: '#/features, six Transmembrane entries, locations and ECO:0000255. #/sequence/value.'
  summary: The reference sequence of Crc1 has 327 residues. The first predicted helix
    starts at 33. The third ends at 162 and the fourth starts at 196. Lys174 and Lys186
    both lie in this intervening segment. These boundaries are sequence predictions.
  snapshot_sha256: d45624dd4fbcdbc9dde401f3d52d2f082c989ae028a27c5140a8179b166c540f
  support: supports
  accessed_at: '2026-12-29T06:25:27.894405Z'
- evidence_id: mito-profile-study
  kind: primary_source
  reference: PMID:32332106 https://pmc-oa-opendata.s3.amazonaws.com/PMC7338081.1/PMC7338081.1.xml
  locator: Experimental Procedures, yeast strains and data analysis. Results on carbon
    sources and Discussion of coverage.
  summary: The authors studied isolated mitochondria from YPH499 derivatives. They
    searched replicate-specific sets of 400 abundant proteins. The 1% false discovery
    rate applies at spectrum level. More than one spectrum can describe the same residue
    pair.
  snapshot_sha256: 3c9c0e067ca54e151648d69d2804883cf0dacf0d983a67b3ed45558afb46a84d
  support: supports
  accessed_at: '2026-12-29T06:25:27.894405Z'
- evidence_id: mito-profile-search
  kind: primary_source
  reference: DOI:10.1074/mcp.RA120.002028 https://pmc-oa-opendata.s3.amazonaws.com/PMC7338081.1/159397_1_supp_517733_q93g1m.zip
  locator: Table S2, sheets A–D, Entry and Gene names. YML042W rows 143, 169, 380
    and 376. YOR100C rows 175 and 319 in A and B.
  summary: Both glycerol search lists contain Cat2 and Crc1. Both glucose lists contain
    Cat2 and omit Crc1. The qualitative comparison therefore cannot test for loss
    of the Crc1 cross-link on glucose.
  snapshot_sha256: c908dcdd5d57a775cc8e3818f74f15e7aef32eb3f8f3f7ccc7355dcbaf641ada
  support: context_only
  accessed_at: '2026-12-29T06:25:27.894405Z'
- evidence_id: mito-profile-limits
  kind: primary_source
  reference: DOI:10.1074/mcp.RA120.002028 https://pmc-oa-opendata.s3.amazonaws.com/PMC7338081.1/159397_1_supp_517733_q93g1m.zip
  locator: Table S2, sheets A–O, accession, protein name and locus columns.
  summary: The 15 protein lists omit P80235 and P40017 as well as their YAR035W and
    YER024W loci. This experiment cannot place Yat1 or Yat2 from a failure to report
    cross-links.
  snapshot_sha256: c908dcdd5d57a775cc8e3818f74f15e7aef32eb3f8f3f7ccc7355dcbaf641ada
  support: context_only
  accessed_at: '2026-12-29T06:25:27.894405Z'
- evidence_id: mito-profile-crc-pair
  kind: primary_source
  reference: DOI:10.1074/mcp.RA120.002028 https://pmc-oa-opendata.s3.amazonaws.com/PMC7338081.1/159397_1_supp_517733_q93g1m.zip
  locator: Table S3, glycerol sheet B and pivot B2 row 571. Positions 174 and 186
    on Q12289.
  summary: The filtered glycerol data assign 16 spectra to a Crc1 Lys174–Lys186 pair.
    The two peptides span positions 167–182 and 183–195. The workbook classifies the
    link as internal to Crc1. This measurement alone cannot distinguish the two sides
    of the inner membrane.
  snapshot_sha256: c908dcdd5d57a775cc8e3818f74f15e7aef32eb3f8f3f7ccc7355dcbaf641ada
  support: supports
  accessed_at: '2026-12-29T06:25:27.894405Z'
- evidence_id: mito-profile-cat-pair
  kind: primary_source
  reference: DOI:10.1074/mcp.RA120.002028 https://pmc-oa-opendata.s3.amazonaws.com/PMC7338081.1/159397_1_supp_517733_q93g1m.zip
  locator: Table S3, sheets B and D, filtered spectra. B2 row 465 and D2 row 272.
  summary: Nine glycerol spectra and three glucose spectra support the same Cat2 Lys288–Lys433
    pair. The workbook classifies this as an intraprotein link. The counts describe
    spectra and do not give a ratio of protein concentrations.
  snapshot_sha256: c908dcdd5d57a775cc8e3818f74f15e7aef32eb3f8f3f7ccc7355dcbaf641ada
  support: supports
  accessed_at: '2026-12-29T06:25:27.894405Z'
- evidence_id: mito-profile-cat-quant
  kind: primary_source
  reference: DOI:10.1074/mcp.RA120.002028 https://pmc-oa-opendata.s3.amazonaws.com/PMC7338081.1/159397_1_supp_517733_q93g1m.zip
  locator: Table S1, F_Analysis_quant, rows 345–347, columns A–S.
  summary: The four normalized log₂ glucose to glycerol ratios for the Cat2 Lys288–Lys433
    pair averaged −2.297. Only this pair among the three Cat2 rows met both thresholds.
    A two-sided one-sample test gives nominal P = 0.0080. The signal was higher on
    glycerol.
  snapshot_sha256: c908dcdd5d57a775cc8e3818f74f15e7aef32eb3f8f3f7ccc7355dcbaf641ada
  support: supports
  accessed_at: '2026-12-29T06:25:27.894405Z'
- evidence_id: mito-profile-carbon
  kind: primary_source
  reference: PMID:32332106 https://pmc-oa-opendata.s3.amazonaws.com/PMC7338081.1/PMC7338081.1.xml
  locator: Results, quantitative comparison. Discussion of glucose repression and
    intraprotein links.
  summary: The study reversed the isotope labels between preparations. A change in
    the amount of a protein can change recovery of its internal cross-links. This
    comparison cannot isolate a change in conformation from a change in abundance.
  snapshot_sha256: 3c9c0e067ca54e151648d69d2804883cf0dacf0d983a67b3ed45558afb46a84d
  support: context_only
  accessed_at: '2026-12-29T06:25:27.894405Z'
- evidence_id: mito-profile-sdh-pair
  kind: primary_source
  reference: DOI:10.1074/mcp.RA120.002028 https://pmc-oa-opendata.s3.amazonaws.com/PMC7338081.1/159397_1_supp_517733_q93g1m.zip
  locator: Table S3, filtered glycerol sheet B rows 14427 and 14451 and B2 row 464.
  summary: Two spectra from the same file pair Cat2 Lys70 with Sdh2 position 17. Both
    use the same peptide pair. The localization labels M and IM are annotations. The
    two spectra provide no independent replication of stable membrane attachment.
  snapshot_sha256: c908dcdd5d57a775cc8e3818f74f15e7aef32eb3f8f3f7ccc7355dcbaf641ada
  support: supports
  accessed_at: '2026-12-29T06:25:27.894405Z'
- evidence_id: mito-profile-sdh-site
  kind: database
  reference: UniProtKB:P21801 https://rest.uniprot.org/uniprotkb/P21801.json
  locator: '#/sequence/value, #/genes/0 and #/features, Transit peptide and Chain.'
  summary: Residues 17–32 of S288C Sdh2 match the reported partner peptide. Lys17
    precedes the tentative start of the mature chain at 21. The entry marks the processing
    boundary as uncertain. The match does not establish the maturation state of the
    protein.
  snapshot_sha256: e94d7018bb127fdb6b3ab70b1ed7f39c5a0551bbbc18ec41b668037d18bc419d
  support: supports
  accessed_at: '2026-12-29T06:25:27.894405Z'
- evidence_id: mito-profile-cat-id
  kind: database
  reference: UniProtKB:P32796 https://rest.uniprot.org/uniprotkb/P32796.json
  locator: '#/sequence/value and #/genes/0, YML042W.'
  summary: Cat2 residues 61–83 match the peptide assigned to Lys70. The peptides carrying
    Lys288 and Lys433 also match the 670-residue reference. These shared regions do
    not distinguish targeting to mitochondria from targeting to peroxisomes.
  snapshot_sha256: 717133392614b96c97f4865e363465aeec8ca1c60da21a65ef63b7222135a7e6
  support: supports
  accessed_at: '2026-12-29T06:25:27.894405Z'
- evidence_id: mito-profile-article
  kind: primary_source
  reference: PMID:28658629 https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/PMC5494306.1.xml
  locator: Results, submitochondrial profiling, Figure 5A–F and Data and Software
    Availability.
  summary: The authors compared protease recovery for individual peptides to assess
    membrane topology. Their examples concern other proteins. The text lists PXD006128
    for both subcellular and submitochondrial profiles.
  snapshot_sha256: ab2f9743a73c577a37e97da77ae21c372cd5b53414c489ea59706cc807c493f2
  support: context_only
  accessed_at: '2026-12-29T06:25:27.894405Z'
- evidence_id: mito-profile-methods
  kind: primary_source
  reference: PMID:28658629 https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/mmc1.pdf
  locator: Supplemental Experimental Procedures, PDF pp. 21, 25–26 and 33–36.
  summary: YPH499 Δarg4 supplied the carbon source comparison. Copy numbers use the
    proteomic ruler. Protein recovery uses selected gel slices. Peptide recovery sums
    intensities across all slices and requires at least two replicates. The authors
    describe setting a missing treated signal to a ratio of 0.01 and limiting plotted
    values to 1.3.
  snapshot_sha256: df6965a750e713388342d3af9b948647ad22b6f56b9e39c4fd3b8746dd1ad7e3
  support: context_only
  accessed_at: '2026-12-29T06:25:27.894405Z'
- evidence_id: mito-profile-high
  kind: primary_source
  reference: PMID:28658629 https://pmc-oa-opendata.s3.amazonaws.com/PMC5494306.1/mmc4.xlsx
  locator: Table S3, High-confidence mito. proteome, rows 31, 627 and 785.
  summary: The list covers Yat1, Cat2 and Crc1. The text for Yat1 calls it an outer
    mitochondrial enzyme, but the experimental location column is blank. The Crc1
    entry reads IMS/IM. These rows summarize the same study as Tables S1 and S2.
  snapshot_sha256: c2dc382128a4338e01153f530b0544b9d0e0e16b20bc02039f114a97a44e6f1a
  support: context_only
  accessed_at: '2026-12-29T06:25:27.894405Z'
- evidence_id: mito-profile-project
  kind: database
  reference: PRIDE:PXD006128 https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD006128
  locator: Project title and sample processing protocol.
  summary: This accession identifies subcellular profiling. The protocol distinguishes
    lysate, post-mitochondrial supernatant and mitochondrial fractions.
  snapshot_sha256: 4d8cc06318581a677cfcb681844444ff7a8614ec7d4d7eecbe22738e1210ecf7
  support: context_only
  accessed_at: '2026-12-29T06:25:27.894405Z'
- evidence_id: mito-profile-submito
  kind: database
  reference: PRIDE:PXD007618 https://www.ebi.ac.uk/pride/ws/archive/v2/projects/PXD007618
  locator: Project title, citation and sample processing protocol.
  summary: The project cites PMID 28658629 and describes the three protease conditions.
    The treated sample carried heavy label in replicates 1 and 3 and light label in
    replicate 2.
  snapshot_sha256: 51abb174235afa3aa920e931bb770fc13135847493a6f66fbbdb21e27f9c38a7
  support: context_only
  accessed_at: '2026-12-29T06:25:27.894405Z'
- evidence_id: mito-profile-runs
  kind: database
  reference: PRIDE:PXD007618 https://ftp.pride.ebi.ac.uk/pride/data/archive/2017/12/PXD007618/combined.zip
  locator: combined/txt/summary.txt, Raw file and Experiment.
  summary: The 216 raw file names match 24 fractions for each of three treatments
    and three replicates. They match the public files listed for PXD007618.
  snapshot_sha256: 06c855df4a8d8ac0514db5f8f167218a561b51367f6ad993edf5e2025f2ca8e4
  support: context_only
  accessed_at: '2026-12-29T06:25:27.894405Z'
- evidence_id: mito-profile-peptides
  kind: database
  reference: PRIDE:PXD007618 https://ftp.pride.ebi.ac.uk/pride/data/archive/2017/12/PXD007618/combined.zip
  locator: combined/txt/peptides.txt, YOR100C, protein group 1269. Compare S2I rows
    3655, 4231, 1325, 1373 and 3407–3409.
  summary: All 32 peptides match the reference sequence. Of 96 cells, 34 lack a mean,
    49 reproduce directly and 12 reproduce at the plotting ceiling. At row 1373 the
    reported S3/M of 0.01175 matches a zero for the second treated signal. The stated
    0.01 substitution yields 0.01508. Neither convention affects residues 2–22, 165–174
    or 175–182.
  snapshot_sha256: d8a49068b1b43d9e9062515189d66b93b7432e952fd2a85512d0f79fba1dfe13
  support: context_only
  accessed_at: '2026-12-29T06:25:27.894405Z'
- evidence_id: mito-profile-other
  kind: primary_source
  reference: PMID:32051233 https://pmc-oa-opendata.s3.amazonaws.com/PMC7124466.1/156666_1_supp_459898_q48453.xlsx
  locator: Makepeace et al., Supplemental Material 3, Sheet1, all 304 data rows.
  summary: The two protein columns contain 205 distinct accessions. The workbook gives
    no matching row for the four yeast shuttle proteins. Its scope is narrower than
    the counts in the article.
  snapshot_sha256: bc5dfff4a8e46999bb838095ba90072523a0d963f5fc4c2b237d8caf1a7b6ea6
  support: context_only
  accessed_at: '2026-12-29T06:25:27.894405Z'
- evidence_id: mito-profile-other-paper
  kind: primary_source
  reference: PMID:32051233 https://pmc-oa-opendata.s3.amazonaws.com/PMC7124466.1/PMC7124466.1.xml
  locator: Results, analysis of purified yeast mitochondria.
  summary: The authors report 338 distinct interactions involving 264 mitochondrial
    proteins. A negative search of the 304 workbook pairs cannot exclude additional
    interactions.
  snapshot_sha256: 90bf8cda6b4eb7bac10cb3261bb3cbf818f2829a7f8d3b5dd348f608dd57aebd
  support: context_only
  accessed_at: '2026-12-29T06:25:27.894405Z'
- evidence_id: crn-transfer-out
  kind: database
  reference: BiGG:ACRNtp https://bigg.ucsd.edu/api/v2/universal/reactions/ACRNtp
  locator: ACRNtp, bigg_id, reaction_string, metabolites and models_containing_reaction.
  summary: BiGG lists iND750 and iMM904 for yeast S288C. The reversible equation reads
    from acrn_x to acrn_c with unit coefficients. The universal entry leaves the net
    direction open.
  snapshot_sha256: 37139582d02f31bbd163f8a9f253dfa3a6f1d86b56cf860c9b0f0181c53ede22
  support: supports
  accessed_at: '2026-12-29T11:30:19.033217Z'
- evidence_id: crn-transfer-outnd
  kind: database
  reference: BiGG:iND750 https://bigg.ucsd.edu/static/models/iND750.json
  locator: iND750 JSON, reactions[97] (ACRNtp), metabolites, bounds and gene_reaction_rule,
    compartments.x and c.
  summary: ACRNtp moves acrn_x to acrn_c. The bounds are 0 to 999999. The gene rule
    is empty. Compartment x denotes peroxisome or glyoxysome and c denotes cytosol.
  snapshot_sha256: 878997a0a205e9a559642142c5085dcbd1d1e05b116c60032783e539b6ea39dd
  support: supports
  accessed_at: '2026-12-29T11:30:19.033217Z'
- evidence_id: crn-transfer-outmm
  kind: database
  reference: BiGG:iMM904 https://bigg.ucsd.edu/static/models/iMM904.json
  locator: iMM904 JSON, reactions[101] (ACRNtp), metabolites, bounds and gene_reaction_rule,
    compartments.x and c.
  summary: ACRNtp moves acrn_x to acrn_c. The bounds are 0 to 999999. The gene rule
    is empty. Compartment x denotes peroxisome or glyoxysome and c denotes cytosol.
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  accessed_at: '2026-12-29T11:30:19.033217Z'
- evidence_id: crn-transfer-outy
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: Yeast 9.0.2, r_1638, species references, flux bounds, notes and BiGG annotation
    ACRNtp.
  summary: The yeast model connects s_1237 in p to s_1235 in c with unit coefficients.
    Flux bounds are 0 to 1000. The entry has confidence level 0 and no gene association.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: supports
  accessed_at: '2026-12-29T11:30:19.033217Z'
- evidence_id: crn-transfer-in
  kind: database
  reference: BiGG:CRNtp https://bigg.ucsd.edu/api/v2/universal/reactions/CRNtp
  locator: CRNtp, bigg_id, reaction_string, metabolites and models_containing_reaction.
  summary: BiGG lists iND750 and iMM904 for yeast S288C. The reversible equation reads
    from crn_c to crn_x with unit coefficients. The universal entry leaves the net
    direction open.
  snapshot_sha256: b713ae2e405b2465b66e59938d06abb25d91d8c8790df6f02c054c035d94b023
  support: supports
  accessed_at: '2026-12-29T11:30:19.033217Z'
- evidence_id: crn-transfer-innd
  kind: database
  reference: BiGG:iND750 https://bigg.ucsd.edu/static/models/iND750.json
  locator: iND750 JSON, reactions[585] (CRNtp), metabolites, bounds and gene_reaction_rule,
    compartments.x and c.
  summary: CRNtp moves crn_c to crn_x. The bounds are 0 to 999999. The gene rule is
    empty. Compartment x denotes peroxisome or glyoxysome and c denotes cytosol.
  snapshot_sha256: 878997a0a205e9a559642142c5085dcbd1d1e05b116c60032783e539b6ea39dd
  support: supports
  accessed_at: '2026-12-29T11:30:19.033217Z'
- evidence_id: crn-transfer-inmm
  kind: database
  reference: BiGG:iMM904 https://bigg.ucsd.edu/static/models/iMM904.json
  locator: iMM904 JSON, reactions[325] (CRNtp), metabolites, bounds and gene_reaction_rule,
    compartments.x and c.
  summary: CRNtp moves crn_c to crn_x. The bounds are 0 to 999999. The gene rule is
    empty. Compartment x denotes peroxisome or glyoxysome and c denotes cytosol.
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  accessed_at: '2026-12-29T11:30:19.033217Z'
- evidence_id: crn-transfer-iny
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: Yeast 9.0.2, r_1673, species references, flux bounds, notes and BiGG annotation
    CRNtp.
  summary: The yeast model connects s_0021 in c to s_0024 in p with unit coefficients.
    Flux bounds are 0 to 1000. The entry has confidence level 0 and no gene association.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: supports
  accessed_at: '2026-12-29T11:30:19.033217Z'
- evidence_id: crn-transfer-both
  kind: database
  reference: BiGG:CRNCARtp https://bigg.ucsd.edu/api/v2/universal/reactions/CRNCARtp
  locator: CRNCARtp, bigg_id, reaction_string, metabolites and models_containing_reaction.
  summary: BiGG lists iND750 and iMM904 for yeast S288C. The reversible equation reads
    from acrn_x and crn_c to acrn_c and crn_x with unit coefficients. The universal
    entry leaves the net direction open.
  snapshot_sha256: 09217a2e035eb1556ad25ade49ee8bce6395bd245f5557e95d629be306a6e56f
  support: supports
  accessed_at: '2026-12-29T11:30:19.033217Z'
- evidence_id: crn-transfer-bothnd
  kind: database
  reference: BiGG:iND750 https://bigg.ucsd.edu/static/models/iND750.json
  locator: iND750 JSON, reactions[582] (CRNCARtp), metabolites, bounds and gene_reaction_rule,
    compartments.x and c.
  summary: CRNCARtp moves acrn_x and crn_c to acrn_c and crn_x. The bounds are 0 to
    999999. The gene rule is empty. Compartment x denotes peroxisome or glyoxysome
    and c denotes cytosol.
  snapshot_sha256: 878997a0a205e9a559642142c5085dcbd1d1e05b116c60032783e539b6ea39dd
  support: supports
  accessed_at: '2026-12-29T11:30:19.033217Z'
- evidence_id: crn-transfer-bothmm
  kind: database
  reference: BiGG:iMM904 https://bigg.ucsd.edu/static/models/iMM904.json
  locator: iMM904 JSON, reactions[318] (CRNCARtp), metabolites, bounds and gene_reaction_rule,
    compartments.x and c.
  summary: CRNCARtp moves acrn_x and crn_c to acrn_c and crn_x. The bounds are 0 to
    999999. The gene rule is empty. Compartment x denotes peroxisome or glyoxysome
    and c denotes cytosol.
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  accessed_at: '2026-12-29T11:30:19.033217Z'
- evidence_id: crn-transfer-bothy
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: Yeast 9.0.2, r_1674, species references, flux bounds, notes and BiGG annotation
    CRNCARtp.
  summary: The yeast model connects s_1237 in p and s_0021 in c to s_1235 in c and
    s_0024 in p with unit coefficients. Flux bounds are 0 to 1000. The entry has confidence
    level 0 and no gene association.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: supports
  accessed_at: '2026-12-29T11:30:19.033217Z'
- evidence_id: crn-transfer-identity
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: Yeast 9.0.2, species s_0021 to s_0024 and s_1235 to s_1237, compartment,
    chemicalFormula, charge and ChEBI annotation.
  summary: The four free carnitine pools map to CHEBI:16347 with formula C7H15NO3.
    The three acetylcarnitine pools map to CHEBI:57589 with formula C9H17NO4. Each
    has net charge zero. Suffixes 0024 and 1237 designate the peroxisomal pools.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: supports
  accessed_at: '2026-12-29T11:30:19.033217Z'
- evidence_id: crn-transfer-source
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: Yeast 9.0.2, r_0253 and r_0254, species, compartment and gene associations.
  summary: In r_0253, peroxisomal carnitine and acetyl-CoA yield acetylcarnitine and
    CoA. In r_0254 the mitochondrial ester and CoA yield carnitine and acetyl-CoA.
    Both reactions list YML042W (CAT2).
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: supports
  accessed_at: '2026-12-29T11:30:19.033217Z'
- evidence_id: crn-transfer-equiv
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: Yeast 9.0.2, signed species references of r_1638, r_1673 and r_1674.
  summary: One unit each of r_1638 and r_1673 gives exactly the signed species counts
    of one unit of r_1674. The sum accounts for both solutes without requiring them
    to cross together.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: supports
  accessed_at: '2026-12-29T11:30:19.033217Z'
- evidence_id: crn-transfer-balance
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: Yeast 9.0.2, sum of r_0253, r_1674, r_1120 and r_0254 at unit coefficients.
  summary: All carnitine and acetylcarnitine terms cancel. The net equation consumes
    peroxisomal acetyl-CoA and mitochondrial CoA and produces peroxisomal CoA and
    mitochondrial acetyl-CoA. This local sum does not establish cellular flux.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: supports
  accessed_at: '2026-12-29T11:30:19.033217Z'
- evidence_id: crn-transfer-modes
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: Yeast 9.0.2, r_1120, r_1882 and r_1976, notes, geneProductAssociation,
    reactants and products.
  summary: The model links YOR100C to exchange, free carnitine exit and ester entry.
    All three have confidence level 2. The latter two together equal the exchange.
    The model uses a single mitochondrial compartment and cannot resolve the outer
    membrane step.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: supports
  accessed_at: '2026-12-29T11:30:19.033217Z'
- evidence_id: crn-transfer-mitond
  kind: database
  reference: BiGG:iND750 https://bigg.ucsd.edu/static/models/iND750.json
  locator: iND750 JSON, reactions[96] ACRNtm, [584] CRNtim and [581] CRNCARtm, metabolites,
    bounds and gene rules.
  summary: Only the exchange carries YOR100C. Separate acetylcarnitine entry and carnitine
    exit have empty gene rules. Together their equations reproduce the exchange between
    cytosol and mitochondria.
  snapshot_sha256: 878997a0a205e9a559642142c5085dcbd1d1e05b116c60032783e539b6ea39dd
  support: supports
  accessed_at: '2026-12-29T11:30:19.033217Z'
- evidence_id: crn-transfer-poolsnd
  kind: database
  reference: BiGG:iND750 https://bigg.ucsd.edu/static/models/iND750.json
  locator: iND750 JSON, reactions[583] CRNt and [589] CSNATp, gene rules, bounds and
    metabolite signs.
  summary: CRNt links YBR132C to reversible transfer of carnitine between medium and
    cytosol. In the forward direction, CSNATp uses carnitine in x to produce acetylcarnitine
    in x and lists YML042W. The two carnitine pools are distinct.
  snapshot_sha256: 878997a0a205e9a559642142c5085dcbd1d1e05b116c60032783e539b6ea39dd
  support: supports
  accessed_at: '2026-12-29T11:30:19.033217Z'
- evidence_id: crn-transfer-mitomm
  kind: database
  reference: BiGG:iMM904 https://bigg.ucsd.edu/static/models/iMM904.json
  locator: iMM904 JSON, reactions[100] ACRNtm, [323] CRNtim and [317] CRNCARtm, metabolites,
    bounds and gene rules.
  summary: Only the exchange carries YOR100C. Separate acetylcarnitine entry and carnitine
    exit have empty gene rules. Together their equations reproduce the exchange between
    cytosol and mitochondria.
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  accessed_at: '2026-12-29T11:30:19.033217Z'
- evidence_id: crn-transfer-poolsmm
  kind: database
  reference: BiGG:iMM904 https://bigg.ucsd.edu/static/models/iMM904.json
  locator: iMM904 JSON, reactions[321] CRNt and [333] CSNATp, gene rules, bounds and
    metabolite signs.
  summary: CRNt links YBR132C to reversible transfer of carnitine between medium and
    cytosol. In the forward direction, CSNATp uses carnitine in x to produce acetylcarnitine
    in x and lists YML042W. The two carnitine pools are distinct.
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
  accessed_at: '2026-12-29T11:30:19.033217Z'
- evidence_id: crn-transfer-uptake
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: Yeast 9.0.2, r_1191 and r_1545, species s_0021 and s_0022, bounds and gene
    associations.
  summary: The reversible exchange between medium and cytoplasm lists YBR132C (AGP2).
    The extracellular boundary reaction allows secretion only with the archived bounds.
    Net uptake from an external supply requires a change in medium constraints.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: supports
  accessed_at: '2026-12-29T11:30:19.033217Z'
- evidence_id: crn-transfer-yat
  kind: database
  reference: BiGG:iMM904 https://bigg.ucsd.edu/static/models/iMM904.json
  locator: iMM904 JSON, reactions[334] CSNATr and [327] CSNATm, gene_reaction_rule
    and metabolites.
  summary: The cytosolic acetyltransferase rule lists YAR035W or YER024W. The mitochondrial
    reaction instead lists YML042W. A disjunction cannot establish that each gene
    product catalyzes the reaction.
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: context_only
  accessed_at: '2026-12-29T11:30:19.033217Z'
- evidence_id: crn-transfer-older
  kind: database
  reference: BiGG:iND750 https://bigg.ucsd.edu/static/models/iND750.json
  locator: iND750 JSON, reactions[586] CSNATr, [587] CSNATm and [588] CSNATirm.
  summary: The cytosolic reaction lacks a gene rule. The mitochondrial acetyl-CoA
    forming reaction lists YAR035W and the separate ester forming reaction lists YML042W.
    These are gene assignments in a reconstruction.
  snapshot_sha256: 878997a0a205e9a559642142c5085dcbd1d1e05b116c60032783e539b6ea39dd
  support: context_only
  accessed_at: '2026-12-29T11:30:19.033217Z'
- evidence_id: crn-transfer-policy
  kind: primary_source
  reference: PMID:39134886 https://pmc.ncbi.nlm.nih.gov/articles/PMC11450192/
  locator: Zhang et al., Curation of transporter annotations and Discussion, paragraph
    beginning From a mathematical perspective.
  summary: The authors drew transporter annotations from databases including TCDB,
    SGD, UniProt and KEGG. They explain that many flux distributions are mathematically
    possible and some do not reflect physiology.
  snapshot_sha256: 2569d7fecc88d906692b175ec754899a25b643667c02efd9350f73cba4b72369
  support: context_only
  accessed_at: '2026-12-29T11:30:19.033217Z'
- evidence_id: crn-transfer-route
  kind: primary_source
  reference: PMID:43182557 https://pubmed.ncbi.nlm.nih.gov/43182557/
  locator: Figure 1C and p. 7, opening of the Results subsection on the glyoxylate
    cycle, before Figure 6.
  summary: The authors propose that Cat2 forms acetylcarnitine in peroxisomes. The
    ester reaches the cytosol before Crc1 mediates mitochondrial uptake. The diagram
    also shows a competing route through citrate.
  snapshot_sha256: 3c5963baefc626870bbd19979948cb45eb43f7488b3f7d80db0b892b2db3e017
  support: supports
  accessed_at: '2026-12-29T11:30:19.033217Z'
- evidence_id: crn-transfer-pore
  kind: primary_source
  reference: PMID:26597702 https://pubmed.ncbi.nlm.nih.gov/26597702/
  locator: Europe PMC MED 26597702, resultList.result[0].abstractText, channel properties.
  summary: The study reports 4.1 nS in 1 M KCl, a potassium to chloride permeability
    ratio of 1.85 and an estimated pore radius of about 0.6 nm for yeast Pex11. These
    values do not identify a carnitine substrate.
  snapshot_sha256: 204eedaf38361fd3a8f55b59d58164324c46f9c1206ca08f22c1f6fa8e281073
  support: context_only
  accessed_at: '2026-12-29T11:30:19.033217Z'
- evidence_id: crn-transfer-pex11
  kind: database
  reference: UniProtKB:Q12462 https://www.uniprot.org/uniprotkb/Q12462/entry
  locator: Reviewed Q12462, genes[0], organism, sequence and uniProtKBCrossReferences[24].
  summary: The 236-residue S288C protein PMP27 is encoded by PEX11 (YOL147C). The
    entry also lists PMP24 and maps the protein to SGD S000005507.
  snapshot_sha256: 54b87d9c2719a72698163ce15fb1ccaa4c6d816b857d052f91227709ed78a0ac
  support: supports
  accessed_at: '2026-12-29T11:30:19.033217Z'
- evidence_id: crn-transfer-pex25
  kind: database
  reference: UniProtKB:Q02969 https://www.uniprot.org/uniprotkb/Q02969/entry
  locator: Reviewed Q02969, genes[0], organism, sequence and uniProtKBCrossReferences[20].
  summary: The reviewed S288C entry assigns the 394-residue Pex25 protein to YPL112C
    and SGD S000006033. This distinguishes Pex25 from the related Pex27.
  snapshot_sha256: 958eb31e1b4d106557b0825ba976ea2410bfcd856fbe449b330f536198d17d0d
  support: supports
  accessed_at: '2026-12-29T11:30:19.033217Z'
- evidence_id: crn-transfer-membrane
  kind: primary_source
  reference: PMID:14517338 https://pubmed.ncbi.nlm.nih.gov/14517338/
  locator: Europe PMC MED 14517338, resultList.result[0].abstractText, opening localization
    and deletion comparisons.
  summary: The authors localized Pex11, Pex25 and Pex27 to the peroxisomal membrane.
    Loss of any one enlarged peroxisomes. An effect on organelle structure could contribute
    to a metabolic phenotype.
  snapshot_sha256: e467b62d644ee983d2c23cf3cc86129ce3247e41c7e8b44a8dd107704f78d705
  support: supports
  accessed_at: '2026-12-29T11:30:19.033217Z'
- evidence_id: crn-transfer-reporter
  kind: primary_source
  reference: PMID:12135984 https://pubmed.ncbi.nlm.nih.gov/12135984/
  locator: Smith et al., p. 265, Figure 5B, Pex11-pA and Pex25-pA rows and legend.
  summary: In oleate-induced haploid yeast, the punctate patterns of the Pex11 and
    Pex25 protein A fusions overlapped the peroxisomal marker DsRed-PTS1. The authors
    detected the protein A tags by immunofluorescence.
  snapshot_sha256: 1675a5e187bd855cd4f7b40f07f66ff4c94f2925406a0159b020272905800c33
  support: supports
  accessed_at: '2026-12-29T11:30:19.033217Z'
- evidence_id: crn-transfer-carbonate
  kind: primary_source
  reference: PMID:12135984 https://pubmed.ncbi.nlm.nih.gov/12135984/
  locator: Smith et al., p. 265, Figure 6A, lanes 20kgP, Ti8S, Ti8P, CO₃S and CO₃P.
  summary: Both Pex11-pA and Pex25-pA sedimented with membranes after lysis and were
    released by carbonate. The integral membrane control Pex13-pA remained in the
    pellet. The extraction supports peripheral association under these conditions.
  snapshot_sha256: 1675a5e187bd855cd4f7b40f07f66ff4c94f2925406a0159b020272905800c33
  support: supports
  accessed_at: '2026-12-29T11:30:19.033217Z'
- evidence_id: crn-transfer-gradient
  kind: primary_source
  reference: PMID:12135984 https://pubmed.ncbi.nlm.nih.gov/12135984/
  locator: Smith et al., p. 265, Figure 6B, fractions 1–11, Fox2p and Sdh2 controls.
  summary: Pex25-pA peaked in fraction 3 with the peroxisomal marker Fox2p. The mitochondrial
    marker Sdh2 peaked later in the gradient. Only Pex25 of the two candidate transport
    proteins was shown in this panel.
  snapshot_sha256: 1675a5e187bd855cd4f7b40f07f66ff4c94f2925406a0159b020272905800c33
  support: supports
  accessed_at: '2026-12-29T11:30:19.033217Z'
- evidence_id: crn-transfer-mito-ester
  kind: database
  reference: BiGG:ACRNtm https://bigg.ucsd.edu/api/v2/universal/reactions/ACRNtm
  locator: BiGG universal reaction ACRNtm, reaction_string, metabolites and models_containing_reaction.
  summary: The universal equation pairs acetylcarnitine in c with the same ester in
    m. No free carnitine occurs in this row.
  snapshot_sha256: a1bb889313ba86b9e5702ccda4819f10ff32b3b187620e96227f45575d6bd508
  support: context_only
  accessed_at: '2026-12-29T11:30:19.033217Z'
- evidence_id: crn-transfer-mito-free
  kind: database
  reference: BiGG:CRNtim https://bigg.ucsd.edu/api/v2/universal/reactions/CRNtim
  locator: BiGG universal reaction CRNtim, reaction_string, metabolites and models_containing_reaction.
  summary: The universal equation pairs free carnitine in m with the same molecule
    in c. It does not specify a coupling substrate.
  snapshot_sha256: 865de940d6cd1ea84e3f19db6f7ce1e8fbd496d4a6d9141dea040ac02fad9d8f
  support: context_only
  accessed_at: '2026-12-29T11:30:19.033217Z'
- evidence_id: crn-transfer-mito-pair
  kind: database
  reference: BiGG:CRNCARtm https://bigg.ucsd.edu/api/v2/universal/reactions/CRNCARtm
  locator: BiGG universal reaction CRNCARtm, reaction_string, metabolites and models_containing_reaction.
  summary: The universal equation couples acetylcarnitine in c and free carnitine
    in m to the reverse compartment pair. These two compartments omit the intermembrane
    space.
  snapshot_sha256: 30e1ecf0d76d31d74a84747cac81e9e2b483a59a7fe7d2a53d7e48d132b4d058
  support: context_only
  accessed_at: '2026-12-29T11:30:19.033217Z'
- evidence_id: crn-transfer-release
  kind: database
  reference: Yeast-GEM v9.1.2 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.1.2/model/yeast-GEM.xml
  locator: SBML R_r_1638, R_r_1673, R_r_1674, R_r_0252 and R_r_1120, R_r_1882, R_r_1976,
    bounds, notes and gene associations.
  summary: The three peroxisomal transport rows still have confidence zero and no
    gene. All three mitochondrial rows list YOR100C. The cytoplasmic YAR035W or YER024W
    reaction has both bounds set to zero, with a note conditioning activity on carnitine
    in the medium.
  snapshot_sha256: 1d107f1d5508324ff82b05bb4c974b41711cdf1599733aabe92ace150ea4808f
  support: context_only
  accessed_at: '2026-12-29T11:30:19.033217Z'
- evidence_id: crn-direction-pda
  kind: database
  reference: UniProtKB:P16387 https://rest.uniprot.org/uniprotkb/P16387.json
  locator: '#/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/23 and #/comments/4'
  summary: S288C PDA1 (YER178W, SGD S000000980) encodes the mitochondrial E1 alpha
    subunit. E1 contains two alpha and two beta subunits within a larger pyruvate
    dehydrogenase complex.
  snapshot_sha256: ea52df9d302b1e51404957e923a88acad73d0c60b4937464a7115e29661f100c
  support: supports
  accessed_at: '2026-12-29T13:28:28.182863Z'
- evidence_id: crn-direction-mct
  kind: database
  reference: UniProtKB:Q12283 https://rest.uniprot.org/uniprotkb/Q12283.json
  locator: '#/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/19 and #/sequence/value,
    residues 98 and 214'
  summary: S288C MCT1 (YOR221C, SGD S000005747) encodes the mitochondrial transacylase.
    Its reference sequence has Gln98 and Leu214.
  snapshot_sha256: 21a91a981ada7cd67c78e50f2888d81762d7bd91cb08b9fab07683f3dee36913
  support: supports
  accessed_at: '2026-12-29T13:28:28.182863Z'
- evidence_id: crn-direction-rtg
  kind: database
  reference: UniProtKB:P32608 https://rest.uniprot.org/uniprotkb/P32608.json
  locator: '#/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/22 and #/sequence/value,
    residue 168'
  summary: S288C RTG2 (YGL252C, SGD S000003221) encodes retrograde regulation protein
    2. Its reference sequence has Trp168.
  snapshot_sha256: 31224363be211603441dc7dd1d2199ec6ad97cd8bf197b8e9e674af4ed4ee10a
  support: supports
  accessed_at: '2026-12-29T13:28:28.182863Z'
- evidence_id: crn-direction-aerobic
  kind: database
  reference: GO:0009060 https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0009060
  locator: '#/results/0/id and #/results/0/definition/text'
  summary: Aerobic respiration uses oxygen as the terminal electron acceptor in energy
    release.
  snapshot_sha256: 67f350018bb0ce1d0fe6a0d951900dd8baa9c8221b915c858322a32fb4a09a28
  support: supports
  accessed_at: '2026-12-29T13:28:28.182863Z'
- evidence_id: crn-direction-population
  kind: database
  reference: GO:0008283 https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0008283
  locator: '#/results/0/id and #/results/0/definition/text'
  summary: The term denotes an increase in the population through cell multiplication.
  snapshot_sha256: 8431a2d6bf2b684a3f17a135c13b9fd4aed51b6dfa1c9937be7fa80c20778f76
  support: supports
  accessed_at: '2026-12-29T13:28:28.182863Z'
- evidence_id: crn-direction-inward
  kind: primary_source
  reference: PMID:26895788 https://pmc.ncbi.nlm.nih.gov/articles/PMC5815053/
  locator: FEMS Yeast Research fow017, Figure 1 legend and Results on constitutive
    shuttle expression
  summary: The authors propose that the shuttle delivers cytosolic acetyl groups to
    mitochondria when carnitine is available. The model distinguishes this route from
    pyruvate oxidation and acetate activation in the mitochondrion.
  snapshot_sha256: ec225dd4e6574042b55865ca8138b5c9085482538edfd72fa403bf09748d1f58
  support: context_only
  accessed_at: '2026-12-29T13:28:28.182863Z'
- evidence_id: crn-direction-respiration
  kind: primary_source
  reference: PMID:26895788 https://pmc.ncbi.nlm.nih.gov/articles/PMC5815053/
  locator: Table 4, IMK640 with and without L-carnitine, respiratory quotient, oxygen,
    ethanol and biomass yield rows
  summary: In aerobic glucose-limited IMK640 lacking PDA1 and ACH1, carnitine shifted
    the respiratory quotient from 1.64 to 0.97 and ethanol production from 1.26 to
    0.03 mmol per gram per hour. Oxygen uptake persisted. Biomass yield rose from
    0.15 to 0.37 g/g versus 0.49 in the reference without carnitine.
  snapshot_sha256: ec225dd4e6574042b55865ca8138b5c9085482538edfd72fa403bf09748d1f58
  support: supports
  accessed_at: '2026-12-29T13:28:28.182863Z'
- evidence_id: crn-direction-cassette
  kind: primary_source
  reference: PMID:26895788 https://pmc.ncbi.nlm.nih.gov/articles/PMC5815053/
  locator: Table 1, IMX710, IMX744 and footnote a, and Results on constitutive shuttle
    expression
  summary: IMX744 derives from the pda1Δ ach1Δ strain IMX710 and carries six constitutive
    expression cassettes at SGA1 for AGP2, HNM1, YAT2, YAT1, CRC1 and CAT2. Extract
    transferase activity was 3.56 units per mg in IMX744 and below 0.01 in IMX710.
  snapshot_sha256: ec225dd4e6574042b55865ca8138b5c9085482538edfd72fa403bf09748d1f58
  support: supports
  accessed_at: '2026-12-29T13:28:28.182863Z'
- evidence_id: crn-direction-batch
  kind: primary_source
  reference: PMID:26895788 https://pmc.ncbi.nlm.nih.gov/articles/PMC5815053/
  locator: Table 5, urea and glutamate columns, and Methods on growth measurements
  summary: Glucose batch cultures of IMX744 had optical density based growth rates
    of 0.08 and 0.09 per hour without carnitine and 0.27 and 0.25 with it. IMX710
    rose from 0.10 to 0.13 on each nitrogen source. IMX585 remained between 0.34 and
    0.37.
  snapshot_sha256: ec225dd4e6574042b55865ca8138b5c9085482538edfd72fa403bf09748d1f58
  support: supports
  accessed_at: '2026-12-29T13:28:28.182863Z'
- evidence_id: crn-direction-intact
  kind: primary_source
  reference: PMID:26895788 https://pmc.ncbi.nlm.nih.gov/articles/PMC5815053/
  locator: Table 1, IMX868, and Results on respirofermentative metabolism with intact
    PDA1 and ACH1, paragraph accompanying Figure 2
  summary: The authors report similar biomass and ethanol yields with and without
    carnitine in glucose batch cultures of IMX868, which carries the six cassettes
    and retains PDA1 and ACH1.
  snapshot_sha256: ec225dd4e6574042b55865ca8138b5c9085482538edfd72fa403bf09748d1f58
  support: context_only
  accessed_at: '2026-12-29T13:28:28.182863Z'
- evidence_id: crn-direction-outward
  kind: primary_source
  reference: PMID:27143389 https://doi.org/10.1128/mbio.00520-16
  locator: mBio e00520-16, Figure 1C legend and Results on mitochondrial PDH
  summary: The proposed route in IMS0482 and IMS0483 takes acetyl groups from mitochondrial
    pyruvate oxidation through acetylcarnitine to cytosolic CoA. The legend describes
    a model of acetyl-CoA regeneration in the cytosol.
  snapshot_sha256: a92c79588c269d7df1b0766ee19c53b2a059ea593e25cfc461ee44b5d7bdb5c9
  support: context_only
  accessed_at: '2026-12-29T13:28:28.182863Z'
- evidence_id: crn-direction-lineage
  kind: primary_source
  reference: PMID:27143389 https://doi.org/10.1128/mbio.00520-16
  locator: Table 1, IMX745, IMS0482 and IMS0483, and Figure 1B
  summary: The two lines descend independently from IMX745, which lacks ACS1 and ACS2
    and carries both the constitutive shuttle set and a bacterial cytosolic pyruvate
    dehydrogenase system that requires lipoate.
  snapshot_sha256: a92c79588c269d7df1b0766ee19c53b2a059ea593e25cfc461ee44b5d7bdb5c9
  support: supports
  accessed_at: '2026-12-29T13:28:28.182863Z'
- evidence_id: crn-direction-parent
  kind: primary_source
  reference: PMID:27143389 https://doi.org/10.1128/mbio.00520-16
  locator: Figure 3, all four rows, and Table 2, IMX745, IMS0482 and IMS0483 and footnotes
    a–d
  summary: Both evolved lines grew on carnitine without lipoate. Table 2 reports rates
    of 0.14 and 0.10 per hour, respectively. IMX745 grew with lipoate but failed the
    carnitine comparison. Neither evolved line showed comparable plate growth without
    either supplement.
  snapshot_sha256: a92c79588c269d7df1b0766ee19c53b2a059ea593e25cfc461ee44b5d7bdb5c9
  support: supports
  accessed_at: '2026-12-29T13:28:28.182863Z'
- evidence_id: crn-direction-remove
  kind: primary_source
  reference: PMID:27143389 https://doi.org/10.1128/mbio.00520-16
  locator: Table 1, IMW074–IMW077, Figure 4 and accompanying Results
  summary: Removing the constitutive shuttle cassettes left lipoate-supported growth
    in IMW074 and IMW076. Removing bacterial pyruvate dehydrogenase instead left carnitine-supported
    growth in IMW075 and IMW077. The pattern held in both lineages.
  snapshot_sha256: a92c79588c269d7df1b0766ee19c53b2a059ea593e25cfc461ee44b5d7bdb5c9
  support: supports
  accessed_at: '2026-12-29T13:28:28.182863Z'
- evidence_id: crn-direction-sources
  kind: primary_source
  reference: PMID:27143389 https://doi.org/10.1128/mbio.00520-16
  locator: Table 1, IMW078, IMW079, IMW081 and IMW082, Figure 5 and accompanying Results
  summary: Disrupting ACH1 retained carnitine-supported growth in IMW078 and IMW081.
    Removing PDA1 abolished it in IMW079 and IMW082. All four strains grew with lipoate.
    The authors assign the main acetyl supply in this comparison to mitochondrial
    pyruvate dehydrogenase.
  snapshot_sha256: a92c79588c269d7df1b0766ee19c53b2a059ea593e25cfc461ee44b5d7bdb5c9
  support: supports
  accessed_at: '2026-12-29T13:28:28.182863Z'
- evidence_id: crn-direction-alleles
  kind: primary_source
  reference: PMID:27143389 https://doi.org/10.1128/mbio.00520-16
  locator: Table 3, IMS0482 and IMS0483, and Table 1, IMX909 and IMX913
  summary: IMS0482 carries Mct1 L214W, Rtg2 W168L and Yat2 P58R. The independent IMS0483
    line carries an early MCT1 stop at Gln98 with other changes. The IMX909 and IMX913
    reconstructions differ in RTG2.
  snapshot_sha256: a92c79588c269d7df1b0766ee19c53b2a059ea593e25cfc461ee44b5d7bdb5c9
  support: supports
  accessed_at: '2026-12-29T13:28:28.182863Z'
- evidence_id: crn-direction-mctpair
  kind: primary_source
  reference: PMID:27143389 https://doi.org/10.1128/mbio.00520-16
  locator: Table 1 and Figure 6, IMX907, IMX909, IMX911, IMX913 and IMX934
  summary: With Yat2 P58R, IMX909 and IMX913 carrying Mct1 L214W grew on carnitine.
    IMX907 and IMX911 with native MCT1 and IMX934 with mct1Δ failed that comparison.
    All five grew with lipoate.
  snapshot_sha256: a92c79588c269d7df1b0766ee19c53b2a059ea593e25cfc461ee44b5d7bdb5c9
  support: supports
  accessed_at: '2026-12-29T13:28:28.182863Z'
- evidence_id: crn-direction-rtgpair
  kind: primary_source
  reference: PMID:27143389 https://doi.org/10.1128/mbio.00520-16
  locator: Figure 6, IMX909, IMX913 and IMX933, Table 2, Figure 7A–B and Methods on
    growth studies
  summary: The RTG2, W168L and deletion backgrounds all supported plate growth with
    Mct1 L214W and Yat2 P58R. With carnitine the optical density based growth rate
    of IMX909 fell from 0.10 to 0.06 per hour. IMX913 sustained 0.14 per hour. The
    curves without carnitine stayed near baseline.
  snapshot_sha256: a92c79588c269d7df1b0766ee19c53b2a059ea593e25cfc461ee44b5d7bdb5c9
  support: supports
  accessed_at: '2026-12-29T13:28:28.182863Z'
- evidence_id: crn-direction-yatpair
  kind: primary_source
  reference: PMID:27143389 https://doi.org/10.1128/mbio.00520-16
  locator: Figure 6 and Table 4, IMX852, IMX913 and IMX932
  summary: With Mct1 L214W and Rtg2 W168L, only the Yat2 P58R comparison grew on carnitine.
    Total extract transferase activities for the parental Yat2 cassette, the variant
    and the cassette lacking YAT2 were 2.92, 3.11 and 2.82 micromoles per mg per minute,
    respectively.
  snapshot_sha256: a92c79588c269d7df1b0766ee19c53b2a059ea593e25cfc461ee44b5d7bdb5c9
  support: supports
  accessed_at: '2026-12-29T13:28:28.182863Z'
- evidence_id: crn-direction-figure3
  kind: primary_source
  reference: PMID:27143389 https://pmc-oa-opendata.s3.amazonaws.com/PMC4959659.1/mbo0021627990003.jpg
  locator: Figure 3, IMX585, IMX745, IMS0482 and IMS0483, three medium panels
  summary: The evolved lines give clear spots with either supplement. The parental
    IMX745 row gives a series only with lipoate. The reference grows in all three
    panels.
  snapshot_sha256: 8427e09fd37730191bc2a9983087fe887070ba97fe1415823ab8fd680beb93df
  support: supports
  accessed_at: '2026-12-29T13:28:28.182863Z'
- evidence_id: crn-direction-figure4
  kind: primary_source
  reference: PMID:27143389 https://pmc-oa-opendata.s3.amazonaws.com/PMC4959659.1/mbo0021627990004.jpg
  locator: Figure 4, IMW074 through IMW077, reciprocal cassette removals
  summary: The strong lipoate series alternate with the strong carnitine series across
    the four rows. A few isolated marks in other positions are insufficient to establish
    a comparable response.
  snapshot_sha256: 75c875c4946310c88949b2241e4a26a76f2697301ff5fde4e0183bfd66a90c38
  support: supports
  accessed_at: '2026-12-29T13:28:28.182863Z'
- evidence_id: crn-direction-figure5
  kind: primary_source
  reference: PMID:27143389 https://pmc-oa-opendata.s3.amazonaws.com/PMC4959659.1/mbo0021627990005.jpg
  locator: Figure 5, IMW078, IMW079, IMW081 and IMW082
  summary: All four lipoate rows show growth. Only the two ACH1 disruption rows show
    a dilution series on the carnitine side.
  snapshot_sha256: cbeb00e651d172253bef9ce6ae6d1775fdd1c0986688b75d5930a97e2a9f0191
  support: supports
  accessed_at: '2026-12-29T13:28:28.182863Z'
- evidence_id: crn-direction-figure6
  kind: primary_source
  reference: PMID:27143389 https://pmc-oa-opendata.s3.amazonaws.com/PMC4959659.1/mbo0021627990006.jpg
  locator: Figure 6, IMX907 through IMX934, allele and deletion comparisons
  summary: The carnitine panel distinguishes IMX909 and IMX913 from IMX907, IMX911,
    IMX932 and IMX934. IMX933 has a weaker signal. The panel alone cannot quantify
    the Rtg2 effect.
  snapshot_sha256: 5f1a80ff6b69b7cdacaab8d45f55ea25ca0c27ef21a6444b2599562af961feb0
  support: supports
  accessed_at: '2026-12-29T13:28:28.182863Z'
- evidence_id: crn-direction-figure7
  kind: primary_source
  reference: PMID:27143389 https://pmc-oa-opendata.s3.amazonaws.com/PMC4959659.1/mbo0021627990007.jpg
  locator: Figure 7, Panels A and B, growth curves of IMX909 and IMX913
  summary: The red IMX913 curve overtakes the orange IMX909 curve in panel A. Without
    carnitine both remain close to the baseline in panel B. The plotted ordinate is
    optical density.
  snapshot_sha256: f3cfcbfbce9aae2ef646e34d2f7966d7a2a74ce3dca0945a669a079feed4ac44
  support: supports
  accessed_at: '2026-12-29T13:28:28.182863Z'
- evidence_id: crn-direction-identity
  kind: primary_source
  reference: PMID:27143389 https://pmc.ncbi.nlm.nih.gov/articles/PMC4959659/
  locator: Results heading on the three mutations, accompanying text, Tables 1 and
    3, Figures 6 and 7, and strain background in Methods
  summary: A Results heading names RTG1. The allele call, genotype rows, figures and
    Results text identify RTG2. All strains in this study are in the CEN.PK background.
    The S288C identifiers provide reference positions.
  snapshot_sha256: a92c79588c269d7df1b0766ee19c53b2a059ea593e25cfc461ee44b5d7bdb5c9
  support: context_only
  accessed_at: '2026-12-29T13:28:28.182863Z'
- evidence_id: crn-direction-acetate
  kind: primary_source
  reference: PMID:25852051 https://pubmed.ncbi.nlm.nih.gov/25852051/
  locator: Europe PMC MED abstract, model in yeast lacking pyruvate decarboxylase
  summary: Chen and colleagues proposed transfer through acetate and cytosolic reactivation
    in a different strain. That abstract does not establish an Ach1 requirement in
    the evolved strains lacking both acetyl-CoA synthetases.
  snapshot_sha256: bfd10b410461b974e2192c19daf3d6c2b424377389dad082ef5a5df98f3b30e2
  support: context_only
  accessed_at: '2026-12-29T13:28:28.182863Z'
- evidence_id: yat-pool-acs
  kind: database
  reference: UniProtKB:Q01574 https://rest.uniprot.org/uniprotkb/Q01574.json
  locator: Q01574, genes[0], organism, sequence and UniProtKB cross-references 6,
    19 and 22, counting from zero.
  summary: The reviewed S288C protein has 713 residues. ACS1 at YAL054C maps to SGD
    S000000050, GeneID 851245 and RefSeq NP_009347.1.
  snapshot_sha256: c5ff07a5a2d28c2b47677d855d36296a4280985902c1e59c7231eff962912f82
  support: supports
  accessed_at: '2026-12-29T21:19:52.967741Z'
- evidence_id: yat-pool-ligase
  kind: database
  reference: UniProtKB:Q01574 https://rest.uniprot.org/uniprotkb/Q01574.json
  locator: Q01574, catalytic activity for EC 6.2.1.1, reaction and physiologicalReactions.
  summary: UniProt links Acs1 to RHEA:23176 and the acetyl-CoA forming direction RHEA:23177.
    The activity cites PMID 8910545. The physiological direction carries an inference
    code.
  snapshot_sha256: c5ff07a5a2d28c2b47677d855d36296a4280985902c1e59c7231eff962912f82
  support: supports
  accessed_at: '2026-12-29T21:19:52.967741Z'
- evidence_id: yat-pool-reaction
  kind: database
  reference: RHEA:23177 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea release 142, approved reaction 23177, sides 23176_L and 23176_R, contains1
    and compound links.
  summary: One acetate, one ATP and one CoA yield one acetyl-CoA, one AMP and one
    diphosphate. The mapped ChEBI species balance in atoms and charge without a separate
    proton.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-29T21:19:52.967741Z'
- evidence_id: yat-pool-extract
  kind: primary_source
  reference: PMID:8910545 https://repository.tudelft.nl/file/File_dd981da6-b8e2-49d6-916e-ba32a2e7d19e
  locator: Page 28954, Enzyme Assays, and page 28955, Table I, strain and genotype
    columns.
  summary: The authors supplied acetate, ATP and CoA to cell-free extracts. They followed
    NADH formation with citrate synthase and malate dehydrogenase. GG625 retained
    ACS1 with ACS2 inactivated. GG621 retained ACS2 with ACS1 inactivated.
  snapshot_sha256: b222f72f51a2ee1817c6335f8671224ec68a929208c43f9472c423af826e77dd
  support: supports
  accessed_at: '2026-12-29T21:19:52.967741Z'
- evidence_id: yat-pool-rates
  kind: primary_source
  reference: PMID:8910545 https://repository.tudelft.nl/file/File_dd981da6-b8e2-49d6-916e-ba32a2e7d19e
  locator: Table I, GG625 and GG621 rows, acetate and ATP kinetic constants.
  summary: For aerobic ethanol-limited cultures, the apparent acetate Km was 0.32
    mM in GG625 and 8.8 mM in GG621. The respective ATP values were 1.4 and 1.3 mM.
    These measurements used extracts of separate strains.
  snapshot_sha256: b222f72f51a2ee1817c6335f8671224ec68a929208c43f9472c423af826e77dd
  support: supports
  accessed_at: '2026-12-29T21:19:52.967741Z'
- evidence_id: yat-pool-c2
  kind: primary_source
  reference: PMID:22876324 https://pmc-oa-opendata.s3.amazonaws.com/PMC3411639.1/PMC3411639.1.xml
  locator: PMC3411639.1, Figure 6A and caption, reference strain growing on two-carbon
    compounds.
  summary: The authors propose that Acs1 occupies both cytosolic and peroxisomal pools
    during growth on two-carbon compounds. The diagram gives a compartment model inferred
    from physiological experiments.
  snapshot_sha256: 0ab7ad71dc55a2faece7eb37fa5e00c9242981ed0847d489549c4357680df258
  support: supports
  accessed_at: '2026-12-29T21:19:52.967741Z'
- evidence_id: yat-pool-act
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: Yeast-GEM 9.0.2, r_0112, species, compartment c and geneProductAssociation.
  summary: The model allows YAL054C or YLR153C to use cytoplasmic acetate, ATP and
    CoA to form acetyl-CoA, AMP and diphosphate. The alternative gene rule leaves
    the relative contributions of Acs1 and Acs2 unspecified.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: supports
  accessed_at: '2026-12-29T21:19:52.967741Z'
- evidence_id: yat-pool-site
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: Yeast-GEM 9.0.2, r_0112 and r_0113, products s_0373 and s_0376 and compartment
    definitions.
  summary: The modeled cytoplasmic reaction produces s_0373. A distinct YAL054C reaction
    produces s_0376 in compartment m, the mitochondrion. The model does not settle
    where the protein resides.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: context_only
  accessed_at: '2026-12-29T21:19:52.967741Z'
- evidence_id: yat-pool-shuttle
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: Yeast-GEM 9.0.2, r_0252, species s_0021, s_0373, s_0529 and s_1235 and
    geneProductAssociation.
  summary: The model assigns the forward cytoplasmic transfer to YAR035W or YER024W.
    Carnitine and acetyl-CoA yield O-acetylcarnitine and CoA. The gene rule cannot
    distinguish the two proposed catalysts.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: supports
  accessed_at: '2026-12-29T21:19:52.967741Z'
- evidence_id: yat-pool-pool
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: Yeast-GEM 9.0.2, listOfReactions, reactant and product references to s_0373
    and the s_0529 coefficients in r_0112 and r_0252.
  summary: The model uses cytoplasmic acetyl-CoA in 28 reactions. Acetate activation
    produces one acetyl-CoA and consumes one CoA. Carnitine acetylation consumes one
    acetyl-CoA and releases one CoA. Many other reactions share this pool.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: supports
  accessed_at: '2026-12-29T21:19:52.967741Z'
- evidence_id: yat-pool-protein
  kind: database
  reference: NCBIProtein:AAU09675.1 https://www.ebi.ac.uk/ena/browser/api/embl/AY723758
  locator: AY723758.1, DE and CDS 1..2142, protein_id AAU09675.1, translation position
    328.
  summary: The YAL054C clone FLH000546.01X encodes a 713-residue protein with glutamate
    at position 328. Translation of the deposited coding sequence matches AAU09675.1.
  snapshot_sha256: 057d3f2f1573a4dbc01ceaddcd53b93cee37fc58b229206f8a92449ac7ca95c9
  support: context_only
  accessed_at: '2026-12-29T21:19:52.967741Z'
- evidence_id: yat-pool-conflict
  kind: database
  reference: UniProtKB:Q01574 https://rest.uniprot.org/uniprotkb/Q01574.json
  locator: Q01574, sequence position 328, features[15] and uniProtKBCrossReferences[2].
  summary: The S288C sequence has lysine at position 328. UniProt records a K to E
    conflict in AAU09675 and links this protein to AY723758. The two translations
    agree at the other 712 positions.
  snapshot_sha256: c5ff07a5a2d28c2b47677d855d36296a4280985902c1e59c7231eff962912f82
  support: context_only
  accessed_at: '2026-12-29T21:19:52.967741Z'
- evidence_id: yat-pool-library
  kind: primary_source
  reference: PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/PMC13230783.1.xml
  locator: PMC13230783.1, Supplementary Data 15, rows 18, 86 and 4541, FLEXGene and
    screening columns. Workbook SHA-256 785e05c53b1efb7f8912a103f5d6d58ab759fae8db14e933e2b28784cc0799e0
  summary: The study lists AY723758 for YAL054C, DQ332122 for YAR035W and DQ332571
    for YER024W. All three ORFs were screened as both activation-domain and DNA-binding-domain
    fusions. The list identifies the collection entries without sequencing every assay
    construct.
  snapshot_sha256: 4a70b54d208ad1c9d290b86f160f0bdec8fd361af6231e2e5588363d30295a7d
  support: context_only
  accessed_at: '2026-12-29T21:19:52.967741Z'
- evidence_id: yat-pool-acs-pair
  kind: primary_source
  reference: DOI:10.1038/s41467-026-70942-x https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/41467_2026_70942_MOESM11_ESM.xlsx
  locator: Supplementary Data 10, row 12129, AD and DB identifiers, source and result.
  summary: Yat1 as activation-domain fusion 2584 and Acs1 as DNA-binding-domain fusion
    2263 gave a positive pairwise two-hybrid result. The source set was YeRI.
  snapshot_sha256: 252f4349d479ad3674a7266e9ec6c37f772f539f55f0ef4885f94e6f5d7d975c
  support: supports
  accessed_at: '2026-12-29T21:19:52.967741Z'
- evidence_id: yat-pool-acs-screen
  kind: primary_source
  reference: PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/PMC13230783.1.xml
  locator: PMC13230783.1, Supplementary Data 16, row 1108, screen indicators and manual
    growth score. Workbook SHA-256 46d6c775c3203e5bf74c6f882438c3b976a5a1b5100ba60bcf7d43067a1e609c
  summary: The YAR035W activation-domain and YAL054C DNA-binding-domain pair appeared
    in screen 2 alone. The manual growth score was 3.
  snapshot_sha256: 4a70b54d208ad1c9d290b86f160f0bdec8fd361af6231e2e5588363d30295a7d
  support: supports
  accessed_at: '2026-12-29T21:19:52.967741Z'
- evidence_id: yat-pool-threshold
  kind: primary_source
  reference: PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/PMC13230783.1.xml
  locator: PMC13230783.1, Methods, paragraph beginning “In MAPPIT and GPCA assays”.
  summary: Each experiment used its highest scoring random reference pair to set the
    detection threshold. A score must be compared within its own assay and experiment.
  snapshot_sha256: 4a70b54d208ad1c9d290b86f160f0bdec8fd361af6231e2e5588363d30295a7d
  support: context_only
  accessed_at: '2026-12-29T21:19:52.967741Z'
- evidence_id: yat-pool-other
  kind: primary_source
  reference: PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/PMC13230783.1.xml
  locator: PMC13230783.1, Supplementary Data 11, rows 3841 and 5504 and numeric scRRS-v2
    controls in Sv02 and Sv03. Workbook SHA-256 c844b5d22449f0033a8f0a5897373de6c2e4bb0fb1c3e7125bd6e0e5060cfd57
  summary: For Yat1 with Acs1, GPCA scored 14.708 against a maximum random control
    of 14.406 in Sv02. MAPPIT scored 2.138 against 3.573 in Sv03. Only GPCA passed.
    The two assays do not give a uniform result.
  snapshot_sha256: 4a70b54d208ad1c9d290b86f160f0bdec8fd361af6231e2e5588363d30295a7d
  support: supports
  accessed_at: '2026-12-29T21:19:52.967741Z'
- evidence_id: yat-pool-retest
  kind: primary_source
  reference: DOI:10.1038/s41467-026-70942-x https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/41467_2026_70942_MOESM11_ESM.xlsx
  locator: Supplementary Data 10, row 10772, AD and DB identifiers, source and result.
  summary: The Yat1 activation-domain fusion 2584 and Yat2 DNA-binding-domain fusion
    2527 tested positive in the two-hybrid retest of a CCSB-YI1 pair.
  snapshot_sha256: 252f4349d479ad3674a7266e9ec6c37f772f539f55f0ef4885f94e6f5d7d975c
  support: supports
  accessed_at: '2026-12-29T21:19:52.967741Z'
- evidence_id: yat-pool-union
  kind: primary_source
  reference: PMID:18719252 https://pmc-oa-opendata.s3.amazonaws.com/PMC2746753.1/PMC2746753.1.xml
  locator: PMC2746753.1, Results, Y2H-union composition and Figure 2D.
  summary: The original union combined Uetz-screen, Ito-core and CCSB-YI1. Union membership
    alone does not identify a particular assay or establish replication.
  snapshot_sha256: 88417b2fc945290445be383979cb24ab32f9e143d67c156200d2f33855e998e5
  support: context_only
  accessed_at: '2026-12-29T21:19:52.967741Z'
- evidence_id: yat-pool-origin
  kind: primary_source
  reference: PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/PMC13230783.1.xml
  locator: PMC13230783.1, Supplementary Data 17, rows 57 and 108, four screen membership
    columns. Workbook SHA-256 60d5afd226dad2cc2bba49b9c508f04e7803b915266089a11c9dc8010402e689
  summary: The Yat1 and Yat2 pair appears in CCSB-YI1 alone. The Acs1 and Yat1 pair
    appears in YeRI alone. The later retest of Yat1 with Yat2 is distinct from recovery
    in the new systematic screen.
  snapshot_sha256: 4a70b54d208ad1c9d290b86f160f0bdec8fd361af6231e2e5588363d30295a7d
  support: supports
  accessed_at: '2026-12-29T21:19:52.967741Z'
- evidence_id: yat-pool-affinity
  kind: primary_source
  reference: PMID:37968396 https://pmc-oa-opendata.s3.amazonaws.com/PMC10700138.1/PMC10700138.1.xml
  locator: PMC10700138.1, Methods, affinity enrichment and interaction scoring, and
    Supplementary Data 2 link.
  summary: Affinity enrichment of GFP-tagged bait proteins and mass spectrometry identified
    associated proteins. Enrichment and profile correlation contribute to the score.
    Coisolation can include indirect associations.
  snapshot_sha256: 2415a6d3397360e3018ac616a72f7b9487ba7e919e0c27f7874b1f093f68c3d1
  support: supports
  accessed_at: '2026-12-29T21:19:52.967741Z'
- evidence_id: yat-pool-pull
  kind: primary_source
  reference: DOI:10.1038/s41586-023-06739-5 https://pmc-oa-opendata.s3.amazonaws.com/PMC10700138.1/41586_2023_6739_MOESM4_ESM.rar
  locator: Interactome_Data/The_Yeast_Interactome_Edges.csv, source YER024W and target
    YAR035W, forward FDR flags and correlation flags.
  summary: Yat2 pulled down Yat1. The edge scored six points from four forward enrichment
    thresholds and two correlation thresholds. Its literature annotation cites the
    earlier two-hybrid study, PMID 18719252.
  snapshot_sha256: 49b0c66fb09bf041615c9d3de5b8645474fb59dc99781f0f4f804e987b369345
  support: supports
  accessed_at: '2026-12-29T21:19:52.967741Z'
- evidence_id: yat-pool-bait
  kind: primary_source
  reference: DOI:10.1038/s41586-023-06739-5 https://pmc-oa-opendata.s3.amazonaws.com/PMC10700138.1/41586_2023_6739_MOESM4_ESM.rar
  locator: Interactome_Data/The_Yeast_Interactome_Nodes.csv, YER024W and YAR035W,
    inGFPlibrary, bait enrichment and cluster columns.
  summary: Yat2 was present and enriched as bait. The GFP bait library lacked Yat1.
    Both proteins belong to cluster 475. The reverse flags cannot count as a failed
    reciprocal pull-down.
  snapshot_sha256: 49b0c66fb09bf041615c9d3de5b8645474fb59dc99781f0f4f804e987b369345
  support: supports
  accessed_at: '2026-12-29T21:19:52.967741Z'
- evidence_id: yat-pool-atlas-sd11
  kind: primary_source
  reference: PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/41467_2026_70942_MOESM12_ESM.xlsx
  locator: Supplementary Data 11, Sv02 and Sv03, rows 3841 and 5504 and all numeric
    scRRS-v2 scores.
  summary: I compared the Yat1 and Acs1 scores with 162 numeric random controls in
    Sv02 and 159 in Sv03. Only the first score exceeded the respective maximum. This
    sheet contains no Yat1 and Yat2 pair.
  snapshot_sha256: c844b5d22449f0033a8f0a5897373de6c2e4bb0fb1c3e7125bd6e0e5060cfd57
  support: context_only
  accessed_at: '2026-12-29T21:19:52.967741Z'
- evidence_id: yat-pool-atlas-sd14
  kind: primary_source
  reference: PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/41467_2026_70942_MOESM15_ESM.xlsx
  locator: Supplementary Data 14, row 8757, YAR035W and YER024W.
  summary: The pair occurs in Y2H-union-08. The other two comparison columns are false.
    This historical overlap adds no new experiment.
  snapshot_sha256: cc6fdb559a0b79d4f99b3ce92da163d9cd2cd7b302687328303fe084960433a2
  support: context_only
  accessed_at: '2026-12-29T21:19:52.967741Z'
- evidence_id: yat-pool-atlas-sd15
  kind: primary_source
  reference: PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/41467_2026_70942_MOESM16_ESM.xlsx
  locator: Supplementary Data 15, rows 18, 86 and 4541.
  summary: The library links the three ORFs to FLEXGene accessions. These are collection
    records. They do not verify each expressed fusion.
  snapshot_sha256: 785e05c53b1efb7f8912a103f5d6d58ab759fae8db14e933e2b28784cc0799e0
  support: context_only
  accessed_at: '2026-12-29T21:19:52.967741Z'
- evidence_id: yat-pool-atlas-sd16
  kind: primary_source
  reference: PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/41467_2026_70942_MOESM17_ESM.xlsx
  locator: Supplementary Data 16, row 1108.
  summary: The three screen indicators for Yat1 with Acs1 are 0, 1 and 0. The pair
    was recovered in one screen.
  snapshot_sha256: 46d6c775c3203e5bf74c6f882438c3b976a5a1b5100ba60bcf7d43067a1e609c
  support: context_only
  accessed_at: '2026-12-29T21:19:52.967741Z'
- evidence_id: yat-pool-atlas-sd17
  kind: primary_source
  reference: PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/41467_2026_70942_MOESM18_ESM.xlsx
  locator: Supplementary Data 17, rows 57 and 108.
  summary: The Yat1 and Yat2 pair is attributed to CCSB-YI1. Only the Yat1 and Acs1
    pair is attributed to YeRI among these two comparisons.
  snapshot_sha256: 60d5afd226dad2cc2bba49b9c508f04e7803b915266089a11c9dc8010402e689
  support: context_only
  accessed_at: '2026-12-29T21:19:52.967741Z'
- evidence_id: yat-pool-yat1-clone
  kind: database
  reference: DQ332122.1 https://www.ebi.ac.uk/ena/browser/api/embl/DQ332122
  locator: ENA synthetic clone sequence, coding strand through terminal TAG.
  summary: The deposited sequence translates to the 687 residues of P80235. This comparison
    does not substitute the DL-1 construct for the reference clone.
  snapshot_sha256: 3f3453e4762b1f2bb0c78b4e11f15265c35bd3866f5a52997362c32fe0374766
  support: context_only
  accessed_at: '2026-12-29T21:19:52.967741Z'
- evidence_id: yat-pool-yat2-clone
  kind: database
  reference: DQ332571.1 https://www.ebi.ac.uk/ena/browser/api/embl/DQ332571
  locator: ENA synthetic clone sequence, coding strand through terminal TAG and codon
    58.
  summary: The translation agrees with all 923 residues of P40017. Pro58 is present.
    The interaction screen cannot establish an effect of the P58R substitution.
  snapshot_sha256: 27272baa241b1858d0336e1aba02650b130a5cec0f37e3d28ce621e18bea6d88
  support: context_only
  accessed_at: '2026-12-29T21:19:52.967741Z'
- evidence_id: yat-pool-yat-intact
  kind: database
  reference: UniProtKB:P80235 https://www.ebi.ac.uk/intact/ws/interaction/findInteractions/P80235?size=100
  locator: IntAct response page 1, EBI-54420403, EBI-2345298 and EBI-70882900.
  summary: The three Yat1 and Yat2 records map to the affinity study, the original
    two-hybrid study and the later retest. The response contained 20 of 26 records.
    I used the identifiers to cross-check these three assays only.
  snapshot_sha256: a62df5b8824f0a63e33aafe4a216519233d20f23b2b1cdecd676af614488e06b
  support: context_only
  accessed_at: '2026-12-29T21:19:52.967741Z'
- evidence_id: yat-pool-yat-outer
  kind: primary_source
  reference: PMID:16407407 https://pmc.ncbi.nlm.nih.gov/articles/PMC1382330/
  locator: PMC1382330, Table 1, all 112 data rows.
  summary: I searched the table for YAT1, YAT2, YAR035W, YER024W, P80235 and P40017.
    None appeared. The table includes Fzo1 and Mdm10. Omission cannot exclude an outer
    membrane protein.
  snapshot_sha256: 9f95c92d20a6e1c4558082c208b8a18e6a3e7358527407fdf8cc09414d56f961
  support: context_only
  accessed_at: '2026-12-29T21:19:52.967741Z'
- evidence_id: yat-pool-yat-ims-2
  kind: primary_source
  reference: PMID:22984289 https://pmc-oa-opendata.s3.amazonaws.com/PMC3518125.1/supp_M112.021105_mcp.M112.021105-2.xls
  locator: Supplementary workbook 2, REFERENCE sheet, all 32 rows.
  summary: The reference sheet contained none of the two gene names, two locus names
    or two accessions in the Yat search. This is a bounded screen.
  snapshot_sha256: 1e43ba839933efb04a86e7057e7ec17eecbdf5f57729c3357297c1dcdfd145c3
  support: context_only
  accessed_at: '2026-12-29T21:19:52.967741Z'
- evidence_id: yat-pool-yat-ims-3
  kind: primary_source
  reference: PMID:22984289 https://pmc-oa-opendata.s3.amazonaws.com/PMC3518125.1/supp_M112.021105_mcp.M112.021105-3.xls
  locator: Supplementary workbook 3, MATRIX sheet, all 62 rows.
  summary: The reference matrix sheet contained none of those six identifiers. Its
    coverage does not exclude access to the mitochondrial matrix.
  snapshot_sha256: 6000dafa7783dc4f93e38107ff695e03ef95ee3e54de084c395310fda9868fb2
  support: context_only
  accessed_at: '2026-12-29T21:19:52.967741Z'
- evidence_id: yat-pool-yat-ims-4
  kind: primary_source
  reference: PMID:22984289 https://pmc-oa-opendata.s3.amazonaws.com/PMC3518125.1/supp_M112.021105_mcp.M112.021105-4.xls
  locator: Supplementary workbook 4, all four sheets including all replicates_in detail!,
    rows 174 and 252.
  summary: The six identifiers were absent. The detailed sheet includes Cat2 and Crc1.
    A row in the input matrix alone does not identify a released protein or establish
    orientation.
  snapshot_sha256: ed540fa390f84b88ae978daf7c77b0a03e2d2c7a921850ca4e99bf62379ec839
  support: context_only
  accessed_at: '2026-12-29T21:19:52.967741Z'
- evidence_id: yat-pool-yat-ims-5
  kind: primary_source
  reference: PMID:22984289 https://pmc-oa-opendata.s3.amazonaws.com/PMC3518125.1/supp_M112.021105_mcp.M112.021105-5.xls
  locator: Supplementary workbook 5, IMS candidates, IMS reference and matrix, all
    cells.
  summary: The three sheets contained none of the six identifiers. This search does
    not distinguish inner from outer mitochondrial membrane attachment.
  snapshot_sha256: a5b6033fa14ddd7f63407d27965d8d1e1aef16f3604c62ce4e3936318ac29374
  support: context_only
  accessed_at: '2026-12-29T21:19:52.967741Z'
- evidence_id: yat-pool-hypotheses
  kind: primary_source
  reference: PMID:27143389 https://doi.org/10.1128/mbio.00520-16
  locator: PMC4959659, Results section s1.6, alternatives following the Yat2 activity
    assays.
  summary: The authors consider activity dependent on another transferase, regulation
    without intrinsic turnover and a loss of detectable activity through instability
    or assay conditions. Physical association with Yat1 is compatible with more than
    one of these explanations.
  snapshot_sha256: a92c79588c269d7df1b0766ee19c53b2a059ea593e25cfc461ee44b5d7bdb5c9
  support: context_only
  accessed_at: '2026-12-29T21:19:52.967741Z'
- evidence_id: yat-surface-pool
  kind: primary_source
  reference: PMID:14576278 https://pmc.ncbi.nlm.nih.gov/articles/PMC263752/
  locator: PMC263752, Results on Figure 1C and the combined list in Table 1.
  summary: The authors combined several separation methods, including analyses of
    material released with salt or trypsin. Their list of 750 proteins does not specify
    the contributing fractions for each identification.
  snapshot_sha256: 24adfb6301d721444abda53dc601d23d0edec13dd7300d7fb54524f7885ad127
  support: context_only
  accessed_at: '2026-12-30T00:19:20.536042Z'
- evidence_id: yat-surface-sick1
  kind: primary_source
  reference: DOI:10.1073/pnas.2135385100 https://sgd-prod-upload.s3.amazonaws.com:443/S000251698/14576278.zip
  locator: Supporting Table 1, row 596 including the header, YAR035w, and the note
    below the table.
  summary: The survey reports 5.4% sequence coverage for Yat1. The protein description
    calls it an outer carnitine acetyltransferase. The note attributes protein descriptions
    to databases. The row has no column for membrane side.
  snapshot_sha256: d1339dd1935e2e21f54ee46c8d5871b04440b0002e4c67680259311b35423f6b
  support: context_only
  accessed_at: '2026-12-30T00:19:20.536042Z'
- evidence_id: yat-surface-reind
  kind: primary_source
  reference: PMID:16823961 https://sgd-prod-upload.s3.amazonaws.com:443/S000253824/16823961.zip
  locator: Tables 2, 5 and 6, PDF pages 7, 44 and 51, YAR035w.
  summary: Reinders et al. identified YAR035w only in the one-dimensional gel analysis
    among the methods compared. The two transmembrane domains listed in the table
    are predictions. The experiment does not identify a membrane face.
  snapshot_sha256: fdcfea79f2a6343a14e5c021810cf182bbc5c857470eb446f2e243cfa01e01f3
  support: context_only
  accessed_at: '2026-12-30T00:19:20.536042Z'
- evidence_id: yat-surface-cat
  kind: primary_source
  reference: DOI:10.1073/pnas.2135385100 https://sgd-prod-upload.s3.amazonaws.com:443/S000251698/14576278.zip
  locator: Supporting Table 1, rows 69 and 112 including the header, YML042w and YOR100c.
  summary: Cat2 and the carnitine carrier Crc1 had 50.4% and 11.3% sequence coverage
    in the mitochondrial survey. Coverage does not quantify the proportion of either
    protein recovered from a compartment.
  snapshot_sha256: d1339dd1935e2e21f54ee46c8d5871b04440b0002e4c67680259311b35423f6b
  support: context_only
  accessed_at: '2026-12-30T00:19:20.536042Z'
- evidence_id: yat-surface-cross
  kind: primary_source
  reference: PMID:16407407 https://sgd-prod-upload.s3.amazonaws.com:443/S000253292/16407407.zip
  locator: Supplemental Table 3, page 1, YAR035w and YAL010c. Compare the Sickmann
    and outer membrane columns.
  summary: The Yat1 row marks only the earlier mitochondrial survey. The Mdm10 row
    marks only the outer membrane survey. A blank cell indicates that the survey did
    not identify the protein.
  snapshot_sha256: ee17d1ed525d821f31089b88b6ad6329cf5f0ec8c2b4cb7fe4bbcc70a25853f1
  support: context_only
  accessed_at: '2026-12-30T00:19:20.536042Z'
- evidence_id: yat-surface-mdm
  kind: primary_source
  reference: PMID:16407407 https://sgd-prod-upload.s3.amazonaws.com:443/S000253292/16407407.zip
  locator: Supplemental Table 7, MDLC, page 1, YAL010c. Compare the four peptide sequences
    to P18409.
  summary: All four Mdm10 peptides match the reference protein at the listed intervals
    of 11–32, 39–50, 87–101 and 378–391. These matches confirm detection in the outer
    membrane preparation.
  snapshot_sha256: ee17d1ed525d821f31089b88b6ad6329cf5f0ec8c2b4cb7fe4bbcc70a25853f1
  support: context_only
  accessed_at: '2026-12-30T00:19:20.536042Z'
- evidence_id: yat-surface-nomatch
  kind: primary_source
  reference: PMID:16407407 https://sgd-prod-upload.s3.amazonaws.com:443/S000253292/16407407.zip
  locator: Supplemental Table 7, pages 1–33. Sequence columns for MDLC, 2D-BAC/SDS-PAGE
    and the mitochondrial surface fraction.
  summary: The three sections report 978, 550 and 263 peptide entries, respectively.
    None matches S288C Yat1 (P80235), DL-1 Yat1 (CAA52647.1) or S288C Yat2 (P40017),
    even treating leucine and isoleucine as equivalent. Coverage limits prevent exclusion
    from the surface.
  snapshot_sha256: ee17d1ed525d821f31089b88b6ad6329cf5f0ec8c2b4cb7fe4bbcc70a25853f1
  support: context_only
  accessed_at: '2026-12-30T00:19:20.536042Z'
- evidence_id: yat-surface-matrix
  kind: primary_source
  reference: PMID:31323700 https://doi.org/10.1111/febs.15007
  locator: Figures 2 and 3, pp. 329–331, and Table 2, p. 339, strains RJY5156–RJY5158.
  summary: The matrix experiment compared matrix-targeted APEX2 with a cytosolic reporter
    and a control without peroxide in semipermeabilized yeast. Heavy to light measures
    labeling above background. Heavy to medium compares matrix and cytosolic labeling.
  snapshot_sha256: df859b4f6405ebcfe6a2a72472129cd116f7ef4d44f334465e201f78bd0187a6
  support: context_only
  accessed_at: '2026-12-30T00:19:20.536042Z'
- evidence_id: yat-surface-missed
  kind: primary_source
  reference: PMID:31323700 https://doi.org/10.1111/febs.15007
  locator: Results for Figure 3D, pp. 330–331.
  summary: The authors retained 78 proteins. Seven known matrix-exposed proteins missed
    the cutoffs, including Pdb1 and Mas2. Failure to pass does not rule out matrix
    access.
  snapshot_sha256: df859b4f6405ebcfe6a2a72472129cd116f7ef4d44f334465e201f78bd0187a6
  support: context_only
  accessed_at: '2026-12-30T00:19:20.536042Z'
- evidence_id: yat-surface-quant
  kind: primary_source
  reference: DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip
  locator: Table S2, proteinGroups_R16_APEX_mito, columns D, H–J and AC. See rows
    74, 76, 79, 85, 86, 88 and 96.
  summary: Of 1,444 protein groups, 813 have all three ratios. Among the 83 positive
    controls with complete ratios, 76 passed. Aat1, Pdb1, Ort1, Oac1, Mir1, Yhm2 and
    Mas2 failed.
  snapshot_sha256: 4bd7bbfdc2826c0e0fae3c34f54afce420ae6516a8e59792e1668de14baae132
  support: context_only
  accessed_at: '2026-12-30T00:19:20.536042Z'
- evidence_id: yat-surface-r1
  kind: primary_source
  reference: DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip
  locator: Table S2, proteinGroups_R16_APEX_mito, row 210, columns A–F, L–M and AC.
  summary: The Yat1 group lists P80235 twice and has two peptides. Its normalized
    log₂ ratios were −0.195 for heavy to light and 0.034 for heavy to medium. It failed
    the matrix cutoff.
  snapshot_sha256: 4bd7bbfdc2826c0e0fae3c34f54afce420ae6516a8e59792e1668de14baae132
  support: context_only
  accessed_at: '2026-12-30T00:19:20.536042Z'
- evidence_id: yat-surface-r2
  kind: primary_source
  reference: DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip
  locator: Table S2, proteinGroups_R16_APEX_mito, row 109, columns A–F, L–M and AC.
  summary: The Yat2 group lists P40017 and six peptides. Its normalized log₂ ratios
    were −0.164 for heavy to light and 0.971 for heavy to medium. It failed the matrix
    cutoff.
  snapshot_sha256: 4bd7bbfdc2826c0e0fae3c34f54afce420ae6516a8e59792e1668de14baae132
  support: context_only
  accessed_at: '2026-12-30T00:19:20.536042Z'
- evidence_id: yat-surface-cyt
  kind: primary_source
  reference: DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip
  locator: Table S1, proteins_R11R12R13R14, rows 1239 and 1797, columns A–I and L–O.
  summary: The R12 cytosolic sample yielded seven Yat1 and 16 Yat2 peptides. The R14
    cytosolic sample yielded neither. The R13 matrix sample yielded one Yat2 peptide
    and none for Yat1. These counts cannot establish compartment proportions.
  snapshot_sha256: 4bd7bbfdc2826c0e0fae3c34f54afce420ae6516a8e59792e1668de14baae132
  support: context_only
  accessed_at: '2026-12-30T00:19:20.536042Z'
- evidence_id: yat-surface-htb
  kind: primary_source
  reference: PMID:31323700 https://doi.org/10.1111/febs.15007
  locator: Figure 4A–D, pp. 331–333.
  summary: The separate chromatin experiment used APEX2 fused to histone Htb1. Its
    filtered list contains 218 proteins. The experiment measures proximity to this
    reporter.
  snapshot_sha256: df859b4f6405ebcfe6a2a72472129cd116f7ef4d44f334465e201f78bd0187a6
  support: context_only
  accessed_at: '2026-12-30T00:19:20.536042Z'
- evidence_id: yat-surface-chr
  kind: primary_source
  reference: DOI:10.1111/febs.15007 https://sgd-prod-upload.s3.amazonaws.com:443/S000276061/31323700.zip
  locator: Table S2, proteinGroups_R18_APEX_chrom, rows 13 and 107, columns A–D and
    Z.
  summary: Both Yat1 and Yat2 passed the chromatin filter. The spreadsheet classifies
    both as Others. Neither proximity measurement tests acetyl transfer or establishes
    stable association with chromatin.
  snapshot_sha256: 4bd7bbfdc2826c0e0fae3c34f54afce420ae6516a8e59792e1668de14baae132
  support: context_only
  accessed_at: '2026-12-30T00:19:20.536042Z'
- evidence_id: yat-surface-integral
  kind: primary_source
  reference: PMID:16689936 https://doi.org/10.1111/j.1742-4658.2006.05171.x
  locator: Table 1 and Figure 1C, detergent phase of outer membrane vesicles.
  summary: The authors selected eleven major integral proteins. Neither Yat protein
    is listed. This targeted comparison does not address all peripheral proteins or
    establish exclusion.
  snapshot_sha256: ae0f0244e8cafcea8ae170a366ea8ade28d6b53b404c296d3d74809f663765d0
  support: context_only
  accessed_at: '2026-12-30T00:19:20.536042Z'
- evidence_id: cit2-permeability-identity
  kind: database
  reference: CHEBI:18320 https://www.ebi.ac.uk/chebi/CHEBI:18320
  locator: ChEBI 255, CHEBI:18320, related synonyms, formula and charge.
  summary: ChEBI lists DTT as a synonym of 1,4-dithiothreitol, a neutral compound
    with formula C4H10O2S2. It is the experimental reagent in the channel assay.
  snapshot_sha256: f61b0c17a0e0b25183e2a368c4c6014a8f146d57d8e61fb2f4d3db2a5b58e90a
  support: supports
  accessed_at: '2026-12-30T10:30:48.239460Z'
- evidence_id: cit2-permeability-solute
  kind: database
  reference: CHEBI:18320 https://www.ebi.ac.uk/chebi/CHEBI:18320
  locator: ChEBI 255, CHEBI:16947, CHEBI:16347 and CHEBI:57589, charges and masses.
  summary: The citrate node represents C6H5O7 with charge −3 and mass 189.099 Da.
    Free carnitine and its acetyl ester have net charge zero and masses of 161.201
    and 203.238 Da. Their masses alone cannot establish passage through an anion-selective
    channel.
  snapshot_sha256: f61b0c17a0e0b25183e2a368c4c6014a8f146d57d8e61fb2f4d3db2a5b58e90a
  support: supports
  accessed_at: '2026-12-30T10:30:48.239460Z'
- evidence_id: cit2-permeability-function
  kind: database
  reference: GO:0015137 https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0015137
  locator: QuickGO, GO:0015137, name, aspect and definition.
  summary: This molecular function moves citrate across a membrane. The term specifies
    neither the direction relative to an organelle nor the transport protein, driving
    force or counter-substrate.
  snapshot_sha256: 497e55053804ac008fc91b0f73cab00f6c5c83b9b6f3e034f67c5e99f475ce7a
  support: supports
  accessed_at: '2026-12-30T10:30:48.239460Z'
- evidence_id: cit2-permeability-origin
  kind: primary_source
  reference: PMID:19712748 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A19712748+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  locator: Abstract, reconstitution method and number of channel activities.
  summary: Antonenkov and colleagues reconstituted material from S. cerevisiae peroxisomal
    preparations in lipid bilayers. They resolved at least two channel activities.
    The single-channel measurements concern one of them.
  snapshot_sha256: 518e87aa60ddc6e6cc25f4d2d176da4f458741f6cf3e0a6d73df28e06f17ce2c
  support: supports
  accessed_at: '2026-12-30T10:30:48.239460Z'
- evidence_id: cit2-permeability-induction
  kind: primary_source
  reference: PMID:19712748 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A19712748+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  locator: Abstract, dithiothreitol response and current increments.
  summary: Dithiothreitol strongly induced one channel activity. In a 1 M potassium
    chloride bath this activity gave large current steps. The abstract does not identify
    a binding site for the reagent.
  snapshot_sha256: 518e87aa60ddc6e6cc25f4d2d176da4f458741f6cf3e0a6d73df28e06f17ce2c
  support: supports
  accessed_at: '2026-12-30T10:30:48.239460Z'
- evidence_id: cit2-permeability-citrate
  kind: primary_source
  reference: PMID:19712748 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A19712748+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  locator: Abstract, single-channel analysis of the inducible activity, permeability
    ratios.
  summary: The authors report a citrate to potassium permeability ratio of 1.6 and
    a chloride to potassium ratio of 2.6 for the inducible channel. These ratios establish
    citrate permeation and anion preference in the bilayer assay. They give no net
    flux in intact cells.
  snapshot_sha256: 518e87aa60ddc6e6cc25f4d2d176da4f458741f6cf3e0a6d73df28e06f17ce2c
  support: supports
  accessed_at: '2026-12-30T10:30:48.239460Z'
- evidence_id: cit2-permeability-range
  kind: primary_source
  reference: PMID:19712748 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A19712748+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  locator: Abstract, final sentence on the size range of permeating solutes.
  summary: The authors report passage of solutes up to 400 Da through the inducible
    channel. The abstract gives no permeability ratio for free carnitine or acetylcarnitine
    and no measurement of their exchange.
  snapshot_sha256: 518e87aa60ddc6e6cc25f4d2d176da4f458741f6cf3e0a6d73df28e06f17ce2c
  support: context_only
  accessed_at: '2026-12-30T10:30:48.239460Z'
- evidence_id: cit2-permeability-polarity
  kind: primary_source
  reference: PMID:26597702 https://pubmed.ncbi.nlm.nih.gov/26597702/
  locator: Abstract, Pex11 conductance and cation selectivity.
  summary: The separate yeast Pex11 study reports conductance of 4.1 nS in 1 M potassium
    chloride and a potassium to chloride permeability ratio of 1.85. Potassium was
    preferred to chloride. This result cannot identify the anion-preferring activity
    in the peroxisomal preparation.
  snapshot_sha256: 204eedaf38361fd3a8f55b59d58164324c46f9c1206ca08f22c1f6fa8e281073
  support: context_only
  accessed_at: '2026-12-30T10:30:48.239460Z'
- evidence_id: cit2-permeability-supply
  kind: primary_source
  reference: PMID:2181273 https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID%3A2181273+AND+SRC%3AMED&format=json&resultType=core&pageSize=1
  locator: Abstract, sedimentation and response to alkaline incubation in wild type
    and the CIT1 disruption.
  summary: In yeast grown on oleate, a citrate synthase activity sensitive to pH 8.1
    sedimented with peroxisomes and persisted after disruption of CIT1. The authors
    assign this activity to Cit2. They did not trace citrate across a membrane in
    that fractionation experiment.
  snapshot_sha256: 9765bc2102edab139094b54e05626c20d0a3a68af0196dd4328f471c60028e2b
  support: supports
  accessed_at: '2026-12-30T10:30:48.239460Z'
- evidence_id: cit2-permeability-model
  kind: primary_source
  reference: PMID:43182557 https://pubmed.ncbi.nlm.nih.gov/43182557/
  locator: Introduction, paragraph on the two routes of acetyl unit export, and Figure
    1B.
  summary: The authors propose that peroxisomal Cit2 forms citrate from acetyl-CoA
    and oxaloacetate. Their scheme places the next steps in the cytosol after citrate
    export. The diagram leaves the protein responsible for passage across the peroxisomal
    membrane unidentified.
  snapshot_sha256: 3c5963baefc626870bbd19979948cb45eb43f7488b3f7d80db0b892b2db3e017
  support: context_only
  accessed_at: '2026-12-30T10:30:48.239460Z'
- evidence_id: cit2-permeability-product
  kind: database
  reference: RHEA:16845 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 142, master 16845, directional reaction 16846, right side 16845_R
    and transport flag.
  summary: One citrate is formed with CoA and a proton in the forward citrate synthase
    reaction. The reaction itself does not transfer the citrate across a membrane.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-30T10:30:48.239460Z'
- evidence_id: translation-fraction
  kind: primary_source
  reference: PMID:18523582 https://pmc-oa-opendata.s3.amazonaws.com/PMC2387061.1/PMC2387061.1.xml
  locator: Methods, strains, RNA extraction and calculation of mitochondrial localization
    rates. Table S1 legend.
  summary: The authors compared mitochondrial and total RNA in galactose-grown CW252
    derivatives. They corrected the microarray ratios for mitochondrial recovery and
    contamination. Class II denotes transcripts classified as localized independently
    of Puf3. The assay measures fraction association.
  snapshot_sha256: 790f85be8681c71a15c02fbc71d8c214d002a323eea71374ca2e222332ee441e
  support: supports
  accessed_at: '2026-12-30T14:01:57.274493Z'
- evidence_id: translation-arrest
  kind: primary_source
  reference: PMID:18523582 https://pmc-oa-opendata.s3.amazonaws.com/PMC2387061.1/PMC2387061.1.xml
  locator: Methods, RNA preparation and microarrays. Results on Figure 3.
  summary: Untreated cultures supplied three RNA preparations. Drug treatments supplied
    two each. Cycloheximide treatment lasted ten minutes. The puromycin condition
    also included 1 M KCl. These comparisons do not isolate an effect of puromycin
    alone.
  snapshot_sha256: 790f85be8681c71a15c02fbc71d8c214d002a323eea71374ca2e222332ee441e
  support: context_only
  accessed_at: '2026-12-30T14:01:57.274493Z'
- evidence_id: translation-probe
  kind: primary_source
  reference: PMID:25378625 https://pmc-oa-opendata.s3.amazonaws.com/PMC4263316.1/PMC4263316.1.xml
  locator: Figures 1A–D and 2A–B and Results, Om45 proximity profiling.
  summary: The Om45 fusion labeled the large ribosomal subunit near mitochondria.
    The authors compared protected fragments recovered after a two-minute biotin pulse
    with input. Arrest with cycloheximide gave more time for nascent chains to engage
    mitochondria. The assay does not identify a mature protein surface.
  snapshot_sha256: 2543218e85e256ccc9de958b44e481b43871e497eae2c15604305d3c8397dcdc
  support: supports
  accessed_at: '2026-12-30T14:01:57.274493Z'
- evidence_id: translation-calls
  kind: primary_source
  reference: DOI:10.1126/science.1257522 https://ftp.ncbi.nlm.nih.gov/geo/series/GSE61nnn/GSE61011/suppl/GSE61011_TableS1.txt.gz
  locator: GSE61011 Table S1, header and lines 30–6721, minus.chx.enriched and plus.chx.enriched
    versus the corresponding om45 total counts.
  summary: The two enrichment calls use ROC cutoffs. In each series every row with
    fewer than 100 input reads has an NA call and every other row has a yes or no
    call. The mito.compartment field comes from reference annotations. It does not
    report a membrane localization measured by the probe.
  snapshot_sha256: b30db8e005cc971f0df3b692ac78776635cce0df5f033ae9d17b47902410f7d4
  support: context_only
  accessed_at: '2026-12-30T14:01:57.274493Z'
- evidence_id: translation-record
  kind: primary_source
  reference: PMID:32907940 https://pmc-oa-opendata.s3.amazonaws.com/PMC7519331.1/PMC7519331.1.xml
  locator: Figure 3A–D, mitochondrial recording and comparison with ribosome profiling.
    Supporting methods, RNA extraction and selection.
  summary: In BY4742 derivatives grown in YPAD, the Om45-PUP fusion marked RNA near
    mitochondria by adding uridines. The comparator was untethered PUP. The authors
    used a twofold threshold and adjusted P below 0.05. Only 133 of the 598 enriched
    RNAs overlapped the ribosome profiling set.
  snapshot_sha256: 6db976ad43ccc0c740ff20e113431d843e37ec05ce1b25a2ed49088fdcfec521
  support: supports
  accessed_at: '2026-12-30T14:01:57.274493Z'
- evidence_id: translation-recordset
  kind: primary_source
  reference: DOI:10.1073/pnas.1921408117 https://pmc-oa-opendata.s3.amazonaws.com/PMC7519331.1/pnas.1921408117.sd08.xlsx
  locator: pnas.1921408117.sd08.xlsx, Key, Dataset S08 and DeSeq2_Output, rows 1778,
    3915, 4617 and 6404.
  summary: The numerator in the key is Mito-PUP. The enriched sheet has 598 entries.
    Only YER024W among the four shuttle loci appears there. Some tests for CAT2 and
    CRC1 lack adjusted P values. Omission from this set cannot establish that a message
    never approaches mitochondria.
  snapshot_sha256: 3f2a4e9bb035889365865bff2716520142cae4a5f00c68b1ccf7ed7a15c7b84c
  support: context_only
  accessed_at: '2026-12-30T14:01:57.274493Z'
- evidence_id: translation-classification
  kind: primary_source
  reference: PMID:36697829 https://pmc-oa-opendata.s3.amazonaws.com/PMC9892010.1/PMC9892010.1.xml
  locator: Methods, mitochondrial isolation, complexome profiling and protein annotation.
    Supplementary Tables 1 and 3.
  summary: The authors identified proteins by mass spectrometry after fractionating
    isolated mitochondria. The compartment assignments came from SGD Gene Ontology
    terms. Neither YAT1 nor YAT2 has an entry in the 906 mitochondrial, 49 single-peptide
    or 985 other protein rows. This does not exclude mitochondrial association.
  snapshot_sha256: d5d5107c77d1a6d95b40de057fe34ca9127fcbe75a26c668867a75c7ed7e0805
  support: context_only
  accessed_at: '2026-12-30T14:01:57.274493Z'
- evidence_id: translation-catms
  kind: primary_source
  reference: DOI:10.1038/s41586-022-05641-w https://pmc-oa-opendata.s3.amazonaws.com/PMC9892010.1/41586_2022_5641_MOESM4_ESM.xlsx
  locator: Supplementary Table 1, MITCOM proteins, row 19, columns A–K.
  summary: The CAT2 row pairs S000004506 and P32796 with 218 protein-specific peptides.
    The IM label is a separate annotation.
  snapshot_sha256: fc3ce1c5036fee8fad8ca759ebf182fbc86ae3eef4d2e95e386cdb92e2cff101
  support: supports
  accessed_at: '2026-12-30T14:01:57.274493Z'
- evidence_id: translation-crcms
  kind: primary_source
  reference: DOI:10.1038/s41586-022-05641-w https://pmc-oa-opendata.s3.amazonaws.com/PMC9892010.1/41586_2022_5641_MOESM4_ESM.xlsx
  locator: Supplementary Table 1, MITCOM proteins, row 283, columns A–L.
  summary: The CRC1 row pairs S000005626 and Q12289 with 31 protein-specific peptides.
    Neither peptide detection nor the tabulated helix count measures which side faces
    the matrix.
  snapshot_sha256: fc3ce1c5036fee8fad8ca759ebf182fbc86ae3eef4d2e95e386cdb92e2cff101
  support: supports
  accessed_at: '2026-12-30T14:01:57.274493Z'
- evidence_id: translation-yat2rec
  kind: primary_source
  reference: DOI:10.1073/pnas.1921408117 https://pmc-oa-opendata.s3.amazonaws.com/PMC7519331.1/pnas.1921408117.sd08.xlsx
  locator: pnas.1921408117.sd08.xlsx, Dataset S08 row 525 and DeSeq2_Output row 4617,
    YER024W.
  summary: YAT2 RNA ranked in tier 5. At minimum tail lengths of one and two uridines
    the log2 ratios were 1.418 and 1.468 with adjusted P values of 0.0238 and 0.0313.
    At three uridines the adjusted P was 0.153. These are nested thresholds on the
    same data.
  snapshot_sha256: 3f2a4e9bb035889365865bff2716520142cae4a5f00c68b1ccf7ed7a15c7b84c
  support: supports
  accessed_at: '2026-12-30T14:01:57.274493Z'
- evidence_id: translation-yat1rec
  kind: primary_source
  reference: DOI:10.1073/pnas.1921408117 https://pmc-oa-opendata.s3.amazonaws.com/PMC7519331.1/pnas.1921408117.sd08.xlsx
  locator: pnas.1921408117.sd08.xlsx, DeSeq2_Output row 3915, YAR035W.
  summary: With at least one added uridine, YAT1 RNA gave a log2 ratio of −0.557 and
    adjusted P of 0.524. This comparison gives no evidence of preferential marking
    by the mitochondrial probe.
  snapshot_sha256: 3f2a4e9bb035889365865bff2716520142cae4a5f00c68b1ccf7ed7a15c7b84c
  support: supports
  accessed_at: '2026-12-30T14:01:57.274493Z'
- evidence_id: translation-YAT1
  kind: database
  reference: Entrez:851285 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=gene&id=851285&rettype=xml
  locator: Gene-ref locus, locus-tag and SGD dbtag. Gene-commentary RNA and protein
    accessions.
  summary: The S288C YAT1 locus YAR035W maps to SGD S000000080. The record pairs transcript
    NM_001178226.1 with product NP_009420.1.
  snapshot_sha256: 0213514bfff048e82416058b0e6e1cbbcf8b67f15ea2f36c9f50a0dc50265a1c
  support: supports
  accessed_at: '2026-12-30T14:01:57.274493Z'
- evidence_id: translation-YAT1id
  kind: database
  reference: UniProtKB:P80235 https://rest.uniprot.org/uniprotkb/P80235.json
  locator: genes[0] and uniProtKBCrossReferences[16, 19, 4].
  summary: The reviewed S288C P80235 entry links YAT1 to GeneID 851285, SGD S000000080
    and NP_009420.1. The reference protein is 687 residues long. This does not distinguish
    processed forms.
  snapshot_sha256: 924a32a9bcec388131a16aae963be5384d238aef8b8c60f1395706e61903ffc4
  support: supports
  accessed_at: '2026-12-30T14:01:57.274493Z'
- evidence_id: translation-YAT1frac
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0002293 https://pmc-oa-opendata.s3.amazonaws.com/PMC2387061.1/pone.0002293.s008.xls
  locator: Table S1, Total row 531, YAR035W, columns D–J and N. Class II sheet, same
    locus.
  summary: The authors classified YAT1 RNA as localized in class II. Its corrected
    mitochondrial localization rate was 11.5% untreated, 2.1% with cycloheximide,
    100% with puromycin and salt and 21.26% after PUF3 deletion. These percentages
    refer to RNA.
  snapshot_sha256: 84d65eac55121c276ded62d57abeaff171e495647775befe1f465c8536d07987
  support: supports
  accessed_at: '2026-12-30T14:01:57.274493Z'
- evidence_id: translation-YAT1rib
  kind: primary_source
  reference: DOI:10.1126/science.1257522 https://ftp.ncbi.nlm.nih.gov/geo/series/GSE61nnn/GSE61011/suppl/GSE61011_TableS1.txt.gz
  locator: GSE61011 Table S1, line 163, YAR035W, Om45 input counts, log2 enrichment
    and ROC calls.
  summary: For YAT1, the untreated library had 163 input reads and log2 enrichment
    0.513 (below cutoff). After cycloheximide the corresponding values were 582 and
    −0.416 (below cutoff). Ratios use reads normalized by library size and gene length.
  snapshot_sha256: b30db8e005cc971f0df3b692ac78776635cce0df5f033ae9d17b47902410f7d4
  support: supports
  accessed_at: '2026-12-30T14:01:57.274493Z'
- evidence_id: translation-YAT2
  kind: database
  reference: Entrez:856745 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=gene&id=856745&rettype=xml
  locator: Gene-ref locus, locus-tag and SGD dbtag. Gene-commentary RNA and protein
    accessions.
  summary: The S288C YAT2 locus YER024W maps to SGD S000000826. The record pairs transcript
    NM_001178915.1 with product NP_010941.1.
  snapshot_sha256: ab93a5b513d012fcb1d9c42c04edceb68dab9a56bc0ae21bdeefb3789a35c2fa
  support: supports
  accessed_at: '2026-12-30T14:01:57.274493Z'
- evidence_id: translation-YAT2id
  kind: database
  reference: UniProtKB:P40017 https://rest.uniprot.org/uniprotkb/P40017.json
  locator: genes[0] and uniProtKBCrossReferences[14, 17, 3].
  summary: The reviewed S288C P40017 entry links YAT2 to GeneID 856745, SGD S000000826
    and NP_010941.1. The reference protein is 923 residues long. This does not distinguish
    processed forms.
  snapshot_sha256: c51011f37bd928b4b23025451ba4c5520229e3e5f50aa684825db9eeaa595839
  support: supports
  accessed_at: '2026-12-30T14:01:57.274493Z'
- evidence_id: translation-YAT2frac
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0002293 https://pmc-oa-opendata.s3.amazonaws.com/PMC2387061.1/pone.0002293.s008.xls
  locator: Table S1, Total row 530, YER024W, columns D–J and N. Class II sheet, same
    locus.
  summary: The authors classified YAT2 RNA as localized in class II. Its corrected
    mitochondrial localization rate was 26.8% untreated, 0.1% with cycloheximide,
    92.7% with puromycin and salt and 16.82% after PUF3 deletion. These percentages
    refer to RNA.
  snapshot_sha256: 84d65eac55121c276ded62d57abeaff171e495647775befe1f465c8536d07987
  support: supports
  accessed_at: '2026-12-30T14:01:57.274493Z'
- evidence_id: translation-YAT2rib
  kind: primary_source
  reference: DOI:10.1126/science.1257522 https://ftp.ncbi.nlm.nih.gov/geo/series/GSE61nnn/GSE61011/suppl/GSE61011_TableS1.txt.gz
  locator: GSE61011 Table S1, line 1797, YER024W, Om45 input counts, log2 enrichment
    and ROC calls.
  summary: For YAT2, the untreated library had 287 input reads and log2 enrichment
    −0.046 (below cutoff). After cycloheximide the corresponding values were 7639
    and −1.088 (below cutoff). Ratios use reads normalized by library size and gene
    length.
  snapshot_sha256: b30db8e005cc971f0df3b692ac78776635cce0df5f033ae9d17b47902410f7d4
  support: supports
  accessed_at: '2026-12-30T14:01:57.274493Z'
- evidence_id: translation-CAT2
  kind: database
  reference: Entrez:854965 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=gene&id=854965&rettype=xml
  locator: Gene-ref locus, locus-tag and SGD dbtag. Gene-commentary RNA and protein
    accessions.
  summary: The S288C CAT2 locus YML042W maps to SGD S000004506. The record pairs transcript
    NM_001182400.1 with product NP_013670.1.
  snapshot_sha256: c601dd061f3328f8a496c0e49d54c4bfef9aa58dcfb014a5583b7f597554f36c
  support: supports
  accessed_at: '2026-12-30T14:01:57.274493Z'
- evidence_id: translation-CAT2id
  kind: database
  reference: UniProtKB:P32796 https://rest.uniprot.org/uniprotkb/P32796.json
  locator: genes[0] and uniProtKBCrossReferences[15, 18, 4].
  summary: The reviewed S288C P32796 entry links CAT2 to GeneID 854965, SGD S000004506
    and NP_013670.1. The reference protein is 670 residues long. This does not distinguish
    processed forms.
  snapshot_sha256: 717133392614b96c97f4865e363465aeec8ca1c60da21a65ef63b7222135a7e6
  support: supports
  accessed_at: '2026-12-30T14:01:57.274493Z'
- evidence_id: translation-CAT2frac
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0002293 https://pmc-oa-opendata.s3.amazonaws.com/PMC2387061.1/pone.0002293.s008.xls
  locator: Table S1, Total row 529, YML042W, columns D–J and N. Class II sheet, same
    locus.
  summary: The authors classified CAT2 RNA as localized in class II. Its corrected
    mitochondrial localization rate was 52.8% untreated, 20.6% with cycloheximide,
    46.2% with puromycin and salt and 74.64% after PUF3 deletion. These percentages
    refer to RNA.
  snapshot_sha256: 84d65eac55121c276ded62d57abeaff171e495647775befe1f465c8536d07987
  support: supports
  accessed_at: '2026-12-30T14:01:57.274493Z'
- evidence_id: translation-CAT2rib
  kind: primary_source
  reference: DOI:10.1126/science.1257522 https://ftp.ncbi.nlm.nih.gov/geo/series/GSE61nnn/GSE61011/suppl/GSE61011_TableS1.txt.gz
  locator: GSE61011 Table S1, line 4692, YML042W, Om45 input counts, log2 enrichment
    and ROC calls.
  summary: For CAT2, the untreated library had 38 input reads and log2 enrichment
    0.218 (unclassified). After cycloheximide the corresponding values were 504 and
    1.817 (enriched). Ratios use reads normalized by library size and gene length.
  snapshot_sha256: b30db8e005cc971f0df3b692ac78776635cce0df5f033ae9d17b47902410f7d4
  support: supports
  accessed_at: '2026-12-30T14:01:57.274493Z'
- evidence_id: translation-CRC1
  kind: database
  reference: Entrez:854267 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=gene&id=854267&rettype=xml
  locator: Gene-ref locus, locus-tag and SGD dbtag. Gene-commentary RNA and protein
    accessions.
  summary: The S288C CRC1 locus YOR100C maps to SGD S000005626. The record pairs transcript
    NM_001183519.1 with product NP_014743.1.
  snapshot_sha256: 0c4824a7f44d733b3a12a9bea127fe061e3d1e4caeee33a19fbea32b1a0e411f
  support: supports
  accessed_at: '2026-12-30T14:01:57.274493Z'
- evidence_id: translation-CRC1id
  kind: database
  reference: UniProtKB:Q12289 https://rest.uniprot.org/uniprotkb/Q12289.json
  locator: genes[0] and uniProtKBCrossReferences[18, 21, 6].
  summary: The reviewed S288C Q12289 entry links CRC1 to GeneID 854267, SGD S000005626
    and NP_014743.1. The reference protein is 327 residues long. This does not distinguish
    processed forms.
  snapshot_sha256: d45624dd4fbcdbc9dde401f3d52d2f082c989ae028a27c5140a8179b166c540f
  support: supports
  accessed_at: '2026-12-30T14:01:57.274493Z'
- evidence_id: translation-CRC1frac
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0002293 https://pmc-oa-opendata.s3.amazonaws.com/PMC2387061.1/pone.0002293.s008.xls
  locator: Table S1, Total row 514, YOR100C, columns D–J and N. Class II sheet, same
    locus.
  summary: The authors classified CRC1 RNA as localized in class II. Its corrected
    mitochondrial localization rate was 9.8% untreated, 6.2% with cycloheximide, 100%
    with puromycin and salt and 11.96% after PUF3 deletion. These percentages refer
    to RNA.
  snapshot_sha256: 84d65eac55121c276ded62d57abeaff171e495647775befe1f465c8536d07987
  support: supports
  accessed_at: '2026-12-30T14:01:57.274493Z'
- evidence_id: translation-CRC1rib
  kind: primary_source
  reference: DOI:10.1126/science.1257522 https://ftp.ncbi.nlm.nih.gov/geo/series/GSE61nnn/GSE61011/suppl/GSE61011_TableS1.txt.gz
  locator: GSE61011 Table S1, line 5884, YOR100C, Om45 input counts, log2 enrichment
    and ROC calls.
  summary: For CRC1, the untreated library had 28 input reads and log2 enrichment
    2.192 (unclassified). After cycloheximide the corresponding values were 783 and
    1.795 (enriched). Ratios use reads normalized by library size and gene length.
  snapshot_sha256: b30db8e005cc971f0df3b692ac78776635cce0df5f033ae9d17b47902410f7d4
  support: supports
  accessed_at: '2026-12-30T14:01:57.274493Z'
- evidence_id: translation-GSM1495501
  kind: database
  reference: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM1495501&targ=self&view=full&form=text
  locator: GEO GSM1495501, sample title, strain, genotype and growth protocol.
  summary: The arrested input came from an S288C strain grown in SD medium with the
    Om45 fusion and tagged Rpl16 paralogs. The assay measures proximity to the tagged
    ribosomal subunit.
  snapshot_sha256: 5177d5f4b7ee78e4d5f6c4713c03b38c009ffbd9044b092abff0055769f28b92
  support: context_only
  accessed_at: '2026-12-30T14:01:57.274493Z'
- evidence_id: translation-rna-si
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC7519331.1/pnas.1921408117.sapp.pdf
  locator: Medina-Munoz et al. supporting information, yeast strains, growth and legends
    to Datasets S8–S10.
  summary: The supporting text describes BY4742 derivatives in YPAD and assigns Mito-PUP
    over untethered PUP to Dataset S9. The deposited workbook with that numerator
    and 598 entries is sd08.
  snapshot_sha256: d01ef7948309fd5d1472464414129cba14c945bd64f7eb56e63e154e72e386e4
  support: context_only
  accessed_at: '2026-12-30T14:01:57.274493Z'
- evidence_id: translation-rna-09
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC7519331.1/pnas.1921408117.sd09.xlsx
  locator: pnas.1921408117.sd09.xlsx, Key row 2 and Dataset S09.
  summary: This workbook lists 465 entries and puts untethered PUP in the numerator.
    Using the number in the article alone would reverse the comparison.
  snapshot_sha256: 0e98011fc5f7de0e937b8067b79db9c7bc5d7f1ae1f0c7b5f77f4d1f99d92dc4
  support: context_only
  accessed_at: '2026-12-30T14:01:57.274493Z'
- evidence_id: translation-rna-10
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC7519331.1/pnas.1921408117.sd10.xlsx
  locator: pnas.1921408117.sd10.xlsx, Key and Class II row 54.
  summary: YER024W appears in the class II comparison. This overlap uses an earlier
    classification and supplies no independent measurement of Yat2 protein.
  snapshot_sha256: 034b83d1603c613654281a8009d33ca2f6bef31205eb92856437f2b15c052fd6
  support: context_only
  accessed_at: '2026-12-30T14:01:57.274493Z'
- evidence_id: translation-complex-extra
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC9892010.1/41586_2022_5641_MOESM6_ESM.xlsx
  locator: Schulte et al. Supplementary Table 3, nonMito proteins, 985 protein rows.
  summary: The other protein list also lacks matches to the Yat1 and Yat2 names, locus
    tags and accessions. This search checks the scope of the inventory. It provides
    no exclusion test for mitochondrial import.
  snapshot_sha256: 030f0c19874c2c0990929c8fda2cab35f6a9f0a278172ede72c232b39b6c668b
  support: context_only
  accessed_at: '2026-12-30T14:01:57.274493Z'
- evidence_id: crc1-access-oleate
  kind: primary_source
  reference: PMID:10545096 https://pure.uva.nl/ws/files/3511747/23919_UBA002000682_09.pdf
  locator: Chapter 4 reprint, p. 53, Figure 3 and caption. Approximate bar lengths
    relative to wild type.
  summary: After feeding labeled oleate, the yor100c deletion retained about 84% of
    the wild-type signal and the cit2 deletion about 77%. The double mutant retained
    about 5%. This assay summed labeled carbon dioxide and water-soluble oxidation
    products.
  snapshot_sha256: 1902dac28d4df95f5ce0e766e4e7ea20b7722bd05be3d1e2a34ec08c1824b2fb
  support: supports
  accessed_at: '2026-12-30T17:47:40.510382Z'
- evidence_id: crc1-access-ester
  kind: primary_source
  reference: PMID:10545096 https://pure.uva.nl/ws/files/3511747/23919_UBA002000682_09.pdf
  locator: Chapter 4 reprint, p. 53, Figure 4A and accompanying text. Approximate
    bar lengths relative to wild type.
  summary: With [1-¹⁴C]acetylcarnitine supplied to spheroplasts, the cit2 mutant retained
    about 88% of the wild-type carbon dioxide signal. The yor100c mutant and the cit2
    yor100c double mutant each retained less than 10%. A YOR100C plasmid restored
    both to above 90%.
  snapshot_sha256: 1902dac28d4df95f5ce0e766e4e7ea20b7722bd05be3d1e2a34ec08c1824b2fb
  support: supports
  accessed_at: '2026-12-30T17:47:40.510382Z'
- evidence_id: crc1-access-carbon
  kind: primary_source
  reference: PMID:10545096 https://pure.uva.nl/ws/files/3511747/23919_UBA002000682_09.pdf
  locator: Chapter 4 reprint, p. 53, Figure 4B and caption. Black bars on the activity
    scale.
  summary: Wild-type cells grown on oleate gave the highest signal from labeled acetylcarnitine.
    On the scale with the oleate reference set to 100%, the glycerol and glucose bars
    lie near 12% and 5%. The assay measured downstream oxidation over ten minutes.
  snapshot_sha256: 1902dac28d4df95f5ce0e766e4e7ea20b7722bd05be3d1e2a34ec08c1824b2fb
  support: supports
  accessed_at: '2026-12-30T17:47:40.510382Z'
- evidence_id: crc1-access-setup
  kind: primary_source
  reference: PMID:10545096 https://pure.uva.nl/ws/files/3511747/23919_UBA002000682_09.pdf
  locator: Chapter 4 reprint, p. 58, Enzyme assays, and p. 53, Figure 4A.
  summary: The assay used 5 µM [1-¹⁴C]acetylcarnitine and 20 µg/mL digitonin. The
    authors report complete release of cytosolic phosphoglucose isomerase and intact
    organelle membranes, citing Verleur et al. (1997). They collected labeled carbon
    dioxide after a ten-minute reaction at 28 °C.
  snapshot_sha256: 1902dac28d4df95f5ce0e766e4e7ea20b7722bd05be3d1e2a34ec08c1824b2fb
  support: supports
  accessed_at: '2026-12-30T17:47:40.510382Z'
- evidence_id: crc1-access-method
  kind: primary_source
  reference: PMID:9395310 https://doi.org/10.1111/j.1432-1033.1997.00657.x
  locator: Table 1 and Activity measurement of PGI on p. 658, Figure 3B caption on
    p. 659.
  summary: The BJ1991 series used access to cytosolic phosphoglucose isomerase as
    a marker. The investigators added fructose 6-phosphate and measured glucose 6-phosphate
    formed in five minutes. Triton X-100 supplied a control for total activity. This
    readout measures substrate access without quantifying enzyme protein released.
  snapshot_sha256: baf161b140c2a9ed8916350f396b216951bb5dd0c2b4e2eda6d788a5a746a010
  support: context_only
  accessed_at: '2026-12-30T17:47:40.510382Z'
- evidence_id: crc1-access-dose
  kind: primary_source
  reference: PMID:9395310 https://doi.org/10.1111/j.1432-1033.1997.00657.x
  locator: Figure 3B including inset, p. 659, and Discussion on p. 660. Values read
    approximately from the inset.
  summary: At 20 µg/mL digitonin the plotted phosphoglucose isomerase activities remain
    below 20% of the respective maxima. At 40 µg/mL they exceed 80%. The authors identify
    40 µg/mL as the concentration giving full permeabilization of the plasma membrane
    in these protoplasts.
  snapshot_sha256: baf161b140c2a9ed8916350f396b216951bb5dd0c2b4e2eda6d788a5a746a010
  support: context_only
  accessed_at: '2026-12-30T17:47:40.510382Z'
- evidence_id: crc1-access-probes
  kind: primary_source
  reference: PMID:9395310 https://doi.org/10.1111/j.1432-1033.1997.00657.x
  locator: Figure 3A and B, p. 659, insets and strain key. See the pex6 and faa2 comparisons
    in Results.
  summary: In pex6 cells the enzymes of fatty acid oxidation were displaced to the
    cytosol. At 20 µg/mL digitonin the C8:0-CoA oxidation signal in these cells was
    already near its maximum. The phosphoglucose isomerase signal was still low. The
    two reporters responded differently to digitonin.
  snapshot_sha256: baf161b140c2a9ed8916350f396b216951bb5dd0c2b4e2eda6d788a5a746a010
  support: context_only
  accessed_at: '2026-12-30T17:47:40.510382Z'
- evidence_id: crc1-access-damage
  kind: primary_source
  reference: PMID:9395310 https://doi.org/10.1111/j.1432-1033.1997.00657.x
  locator: Pages 659–660, Figure 3A and Results continuing on p. 660, five experiments.
  summary: At 40 µg/mL digitonin the faa2 mutant oxidized C8:0-CoA at 36 ± 11% of
    the maximum measured at 300 µg/mL. The authors interpret the residual activity
    as evidence of some peroxisomal membrane damage. These controls did not measure
    permeability of the mitochondrial outer membrane to acetylcarnitine.
  snapshot_sha256: baf161b140c2a9ed8916350f396b216951bb5dd0c2b4e2eda6d788a5a746a010
  support: context_only
  accessed_at: '2026-12-30T17:47:40.510382Z'
- evidence_id: crc1-access-repeat
  kind: primary_source
  reference: PMID:30731133 https://pmc-oa-opendata.s3.amazonaws.com/PMC6639082.1/PMC6639082.1.xml
  locator: Methods, carnitine acetylcarnitine translocase assay, and reference 33.
  summary: Raja et al. also supplied 5 µM [1-¹⁴C]acetylcarnitine to spheroplasts treated
    with 20 µg/mL digitonin and collected labeled carbon dioxide. Their statement
    about selective permeabilization cites the same Verleur et al. study as the earlier
    oxidation assay.
  snapshot_sha256: 6d42794ef4ae4e13e58c2a1caaf3497d7e8d1d7c898cefbd6da01571a00ab91d
  support: supports
  accessed_at: '2026-12-30T17:47:40.510382Z'
- evidence_id: crc1-access-bars
  kind: primary_source
  reference: PMID:30731133 https://pmc-oa-opendata.s3.amazonaws.com/PMC6639082.1/PMC6639082.1.xml
  locator: Figure 6C and caption. Approximate bar heights in the deposited manuscript,
    relative to wild type.
  summary: The crc1 deletion gave about 7% and the crd1 deletion about 95% of the
    wild-type oxidation signal with supplied acetylcarnitine. The assay followed labeled
    carbon to carbon dioxide. The bars give no rate for an individual membrane crossing.
  snapshot_sha256: 6d42794ef4ae4e13e58c2a1caaf3497d7e8d1d7c898cefbd6da01571a00ab91d
  support: supports
  accessed_at: '2026-12-30T17:47:40.510382Z'
- evidence_id: crc1-access-table
  kind: primary_source
  reference: PMID:30731133 https://pmc-oa-opendata.s3.amazonaws.com/PMC6639082.1/PMC6639082.1.xml
  locator: Table 1, BY4741, crc1Δ and crc1Δ crd1Δ rows, and Methods on crosses.
  summary: The deposited manuscript lists BY4741 as MATa. Its crc1Δ crd1Δ row lists
    KanMX4 at both loci. The crossing method describes a crd1Δ parent marked with
    URA3. The text does not explain the difference in markers.
  snapshot_sha256: 6d42794ef4ae4e13e58c2a1caaf3497d7e8d1d7c898cefbd6da01571a00ab91d
  support: context_only
  accessed_at: '2026-12-30T17:47:40.510382Z'
- evidence_id: crc1-access-erratum
  kind: primary_source
  reference: DOI:10.1016/j.bbalip.2019.04.014 https://doi.org/10.1016/j.bbalip.2019.04.014
  locator: Page 1183, correction to Table 1 of DOI 10.1016/j.bbalip.2019.02.001.
  summary: Raja et al. correct the printed mating type of BY4741 from MATα to MATa
    and affirm the other entries in Table 1. The correction does not change a transport
    measurement or describe the cross used to construct the double mutant.
  snapshot_sha256: 919c3ac5e90fa4d7a23f39ccdb4c01eec02e9d2e41fffc43a4aca6fd2f8aab55
  support: context_only
  accessed_at: '2026-12-30T17:47:40.510382Z'
- evidence_id: crc1-access-marker-preparation
  kind: primary_source
  reference: PMID:9395310 https://doi.org/10.1111/j.1432-1033.1997.00657.x
  locator: Page 658, protoplast preparation and phosphoglucose isomerase activity
    measurement.
  summary: The authors preincubated protoplasts at an absorbance of 0.75 at 600 nm
    in 25 mM phosphate at pH 7.0 for five minutes at 30 °C. They then added the substrate
    and measured product after a further five minutes.
  snapshot_sha256: baf161b140c2a9ed8916350f396b216951bb5dd0c2b4e2eda6d788a5a746a010
  support: context_only
  accessed_at: '2026-12-30T17:47:40.510382Z'
- evidence_id: crc1-access-ester-preparation
  kind: primary_source
  reference: PMID:10545096 https://pure.uva.nl/ws/files/3511747/23919_UBA002000682_09.pdf
  locator: Chapter 4 reprint, p. 58, carnitine acetylcarnitine translocase assay.
  summary: The spheroplast assay used 100 µg of protein and 50 mM phosphate at pH
    7.5 for ten minutes at 28 °C. A shared digitonin concentration does not make the
    marker titration a matched control.
  snapshot_sha256: 1902dac28d4df95f5ce0e766e4e7ea20b7722bd05be3d1e2a34ec08c1824b2fb
  support: context_only
  accessed_at: '2026-12-30T17:47:40.510382Z'
- evidence_id: crc1-access-panels
  kind: primary_source
  reference: PMID:30731133 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/de3c/6639082/1eda1a35e146/nihms-1521533-f0006.jpg
  locator: Raja et al., Figure 6B and C, deletion controls. See the corresponding
    Methods for the two substrates.
  summary: Panel B follows ester formation from labeled acetyl-CoA, with low activity
    in the cat2 mutant. Panel C follows oxidation of supplied ester, with low activity
    in the crc1 mutant. Each panel has its own control.
  snapshot_sha256: 6f805425ef4f1f38cef45d33f31833230e4935d2a44e5dface9b6358068fda41
  support: context_only
  accessed_at: '2026-12-30T17:47:40.510382Z'
- evidence_id: crc1-access-porin
  kind: primary_source
  reference: PMID:9435273 https://pubmed.ncbi.nlm.nih.gov/9435273/
  locator: Indexed abstract, comparison before and after outer membrane damage.
  summary: Disrupting the mitochondrial outer membrane doubled oxidation of supplied
    NADH in por1 and por1 por2 mutants, compared with a 10% increase in the parent.
    This substrate-specific control gives no evidence that Por1 transports acetylcarnitine.
  snapshot_sha256: 62c3db8614bea324565ea6a58cac1f602ff8ff6469e1f1c4e8134ae31f416bc6
  support: context_only
  accessed_at: '2026-12-30T17:47:40.510382Z'
- evidence_id: carnitine-competition-dform
  kind: database
  reference: CHEBI:11060 https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FCHEBI_11060
  locator: 'OLS4 #/label, #/synonyms, #/description/0 and #/annotation/inchi_key_string/0'
  summary: ChEBI lists D-carnitine under (S)-carnitine. Its InChIKey is PHIQHXFUZVPYII-LURJTMIESA-N.
    This enantiomer differs from the labeled L-carnitine used to measure uptake.
  snapshot_sha256: 989568502a788dc27a85b7044c30d8cce4b95d09642feecb17284eddb28038fa
  support: supports
  accessed_at: '2026-12-30T20:57:00.570264Z'
- evidence_id: carnitine-competition-esterform
  kind: database
  reference: CHEBI:73024 https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FCHEBI_73024
  locator: 'OLS4 #/label, #/synonyms, #/annotation/smiles_string/0 and #/annotation/inchi_string/0'
  summary: The entry for O-acetylcarnitine includes the synonym acetylcarnitine. Its
    structure specifies the O-acetyl group and leaves the configuration at carbon
    3 open.
  snapshot_sha256: 5f71e9a5b1afe67b4fe34f04873c6b08701491391e34ac476941826d2efb8ed6
  support: supports
  accessed_at: '2026-12-30T20:57:00.570264Z'
- evidence_id: carnitine-competition-entry
  kind: database
  reference: GO:1901235 https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:1901235
  locator: '#/results/0/id and #/results/0/definition/text'
  summary: The transported compound in this activity is (R)-carnitine. The term does
    not designate a particular carrier or assign substrates that alter uptake.
  snapshot_sha256: 6ab63bd72adc891fdb866de89cd0d0965e74daab93b7c1130331f6a8fbe2df40
  support: context_only
  accessed_at: '2026-12-30T20:57:00.570264Z'
- evidence_id: carnitine-competition-dose
  kind: primary_source
  reference: PMID:10545096 https://pure.uva.nl/ws/files/3511747/23919_UBA002000682_09.pdf
  locator: Chapter 4 reprint, p. 55, substrate specificity paragraph and p. 56, Figure
    8C legend.
  summary: The authors followed L-[1-¹⁴C]carnitine uptake for ten minutes in oleate-induced
    wild-type cells. They report inhibition at 10 µM. The legend identifies D-carnitine
    and gives no stereochemical designation for acetylcarnitine.
  snapshot_sha256: 1902dac28d4df95f5ce0e766e4e7ea20b7722bd05be3d1e2a34ec08c1824b2fb
  support: supports
  accessed_at: '2026-12-30T20:57:00.570264Z'
- evidence_id: carnitine-competition-competition
  kind: primary_source
  reference: PMID:10545096 https://pure.uva.nl/ws/files/3511747/23919_UBA002000682_09.pdf
  locator: Chapter 4 reprint, p. 56, Figure 8C, bar lengths on the rate scale.
  summary: Relative to 100% without an addition, uptake was about 25% with D-carnitine
    and 35% with acetylcarnitine. The amino acid bar was near 95%. The reported comparison
    includes lysine, serine, leucine and threonine.
  snapshot_sha256: 1902dac28d4df95f5ce0e766e4e7ea20b7722bd05be3d1e2a34ec08c1824b2fb
  support: supports
  accessed_at: '2026-12-30T20:57:00.570264Z'
- evidence_id: carnitine-competition-separate
  kind: primary_source
  reference: PMID:10545096 https://pure.uva.nl/ws/files/3511747/23919_UBA002000682_09.pdf
  locator: Chapter 4 reprint, p. 56, Figure 8A and C, strain and treatment labels.
  summary: Panel A compares the parent, the agp2 deletion and strains with an AGP2
    plasmid. Panel C tests competitors only in the wild type. It does not show whether
    either compound suppresses the residual uptake in a deletion strain.
  snapshot_sha256: 1902dac28d4df95f5ce0e766e4e7ea20b7722bd05be3d1e2a34ec08c1824b2fb
  support: supports
  accessed_at: '2026-12-30T20:57:00.570264Z'
- evidence_id: carnitine-competition-vesicles
  kind: primary_source
  reference: PMID:10622748 https://doi.org/10.1016/s0014-5793(99)01555-0
  locator: Page 474, Table 2, empty vesicle substrate pool and 13 mM carnitine rows,
    and Table 2 footnote.
  summary: Vesicles containing recombinant yeast Crc1 received 0.1 mM external tritiated
    carnitine. Uptake in µmol per 15 min per g protein was 83 with no internal substrate,
    3,349 with D-carnitine, 4,791 with DL-carnitine and 8,890 with L-carnitine inside.
    The label followed the external substrate.
  snapshot_sha256: 4747ccb7b589729508b201aa76c66b8fc2f616232aaadb4bb8f776a36eae24a1
  support: supports
  accessed_at: '2026-12-30T20:57:00.570264Z'
- evidence_id: carnitine-competition-esters
  kind: primary_source
  reference: PMID:10622748 https://doi.org/10.1016/s0014-5793(99)01555-0
  locator: Page 474, Table 2, 13 mM acetylcarnitine rows, and Figures 2 and 3, captions
    and symbols.
  summary: In Crc1 vesicles, uptake was 6,446 with L-acetylcarnitine inside and 5,154
    with the DL mixture in µmol per 15 min per g protein. The efflux and competition
    experiments used external L-acetylcarnitine at 0.2 and 2.5 mM respectively. These
    concentrations apply to separate assays.
  snapshot_sha256: 4747ccb7b589729508b201aa76c66b8fc2f616232aaadb4bb8f776a36eae24a1
  support: supports
  accessed_at: '2026-12-30T20:57:00.570264Z'
- evidence_id: carnitine-competition-carrier
  kind: primary_source
  reference: PMID:10622748 https://doi.org/10.1016/s0014-5793(99)01555-0
  locator: Pages 473–474, section 2.4 and Figures 2–3, and p. 475, kinetic constants.
  summary: The initial-rate assay stopped at one minute. The authors report competitive
    inhibition by acetylcarnitine with a mean Ki of 1.5 ± 0.2 mM from four experiments.
    The whole-cell competition panel in the other study does not measure this constant.
  snapshot_sha256: 4747ccb7b589729508b201aa76c66b8fc2f616232aaadb4bb8f776a36eae24a1
  support: supports
  accessed_at: '2026-12-30T20:57:00.570264Z'
- evidence_id: carnitine-competition-gene
  kind: database
  reference: Entrez:852429 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=gene&id=852429&rettype=xml
  locator: Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag and Gene-ref_db,
    SGD.
  summary: In S288C, AGP2 is YBR132C, GeneID 852429 and SGD S000000336. The deletion
    study used BJ1991 derivatives.
  snapshot_sha256: 7584e08fb3a30ae89173e2f90fc225afcb7a1bfd0352c448b3fa890732e18e0a
  support: context_only
  accessed_at: '2026-12-30T20:57:00.570264Z'
- evidence_id: carnitine-competition-strain
  kind: primary_source
  reference: PMID:10545096 https://pure.uva.nl/ws/files/3511747/23919_UBA002000682_09.pdf
  locator: Chapter 4 reprint, pp. 57–58, Materials and methods, gene replacement and
    selection.
  summary: The authors replaced the AGP2 open reading frame with kanMX4 in BJ1991
    and in the cit2 mutant. The growth comparison included both backgrounds with and
    without AGP2.
  snapshot_sha256: 1902dac28d4df95f5ce0e766e4e7ea20b7722bd05be3d1e2a34ec08c1824b2fb
  support: supports
  accessed_at: '2026-12-30T20:57:00.570264Z'
- evidence_id: carnitine-competition-density
  kind: primary_source
  reference: PMID:10545096 https://pure.uva.nl/ws/files/3511747/23919_UBA002000682_09.pdf
  locator: Chapter 4 reprint, p. 55, Figure 7A–C, OD at 600 nm on minimal oleate medium.
  summary: Without added carnitine both cit2 strains stayed below OD 0.3. At 20 µM
    L-carnitine, cit2 reached about 1.6 by 120 hours while cit2 agp2 stayed below
    0.2. Wild type and agp2 grew at both concentrations.
  snapshot_sha256: 1902dac28d4df95f5ce0e766e4e7ea20b7722bd05be3d1e2a34ec08c1824b2fb
  support: supports
  accessed_at: '2026-12-30T20:57:00.570264Z'
- evidence_id: carnitine-competition-late
  kind: primary_source
  reference: PMID:10545096 https://pure.uva.nl/ws/files/3511747/23919_UBA002000682_09.pdf
  locator: Chapter 4 reprint, p. 55, Figure 7C, 72 and 120 hours, diamond and square
    traces.
  summary: At 500 µM L-carnitine, the cit2 agp2 culture reached an optical density
    of about 1.0 at 72 hours and 1.5 at 120 hours. The wild type was near 1.5 and
    1.6 respectively. The late densities obscure the earlier growth difference.
  snapshot_sha256: 1902dac28d4df95f5ce0e766e4e7ea20b7722bd05be3d1e2a34ec08c1824b2fb
  support: supports
  accessed_at: '2026-12-30T20:57:00.570264Z'
- evidence_id: carnitine-competition-oxidation
  kind: primary_source
  reference: PMID:10545096 https://pure.uva.nl/ws/files/3511747/23919_UBA002000682_09.pdf
  locator: Chapter 4 reprint, p. 55, Figure 7D, groups 1, 3 and 4, bar heights and
    legend.
  summary: The cit2 agp2 signal rose from about 15 to 30 to 80 on the plotted scale
    with 0, 20 and 500 µM L-carnitine. At 500 µM, wild type and cit2 each reached
    about 120. The assay summed labeled carbon dioxide and water-soluble products
    from oleate.
  snapshot_sha256: 1902dac28d4df95f5ce0e766e4e7ea20b7722bd05be3d1e2a34ec08c1824b2fb
  support: supports
  accessed_at: '2026-12-30T20:57:00.570264Z'
- evidence_id: carnitine-competition-plasmids
  kind: primary_source
  reference: PMID:10545096 https://pure.uva.nl/ws/files/3511747/23919_UBA002000682_09.pdf
  locator: Chapter 4 reprint, p. 55, Figure 7D, groups 4–6, no supplement and 20 µM
    L-carnitine.
  summary: With no supplement, cit2 agp2 carrying CIT2 gave about 95 on the oxidation
    scale and the strain carrying AGP2 about 20. At 20 µM carnitine, the AGP2 transformant
    reached about 100 while the double mutant was near 30.
  snapshot_sha256: 1902dac28d4df95f5ce0e766e4e7ea20b7722bd05be3d1e2a34ec08c1824b2fb
  support: supports
  accessed_at: '2026-12-30T20:57:00.570264Z'
- evidence_id: carnitine-competition-growth
  kind: database
  reference: GO:0008283 https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0008283
  locator: '#/results/0/id and #/results/0/definition/text'
  summary: The term describes an increase in cell population by multiplication. The
    growth experiment uses optical density as a proxy for population size.
  snapshot_sha256: 8431a2d6bf2b684a3f17a135c13b9fd4aed51b6dfa1c9937be7fa80c20778f76
  support: context_only
  accessed_at: '2026-12-30T20:57:00.570264Z'
- evidence_id: carnitine-competition-expression
  kind: primary_source
  reference: PMID:10545096 https://pure.uva.nl/ws/files/3511747/23919_UBA002000682_09.pdf
  locator: Chapter 4 reprint, p. 56, Figure 8A, terminal points compared with the
    Figure 8C treatments.
  summary: Both strains carrying the AGP2 plasmid exceed 200 on the uptake scale at
    the last time point. Neither appears as a separate series in the competitor panel.
    The two panels cannot assign inhibition to a purified protein.
  snapshot_sha256: 1902dac28d4df95f5ce0e766e4e7ea20b7722bd05be3d1e2a34ec08c1824b2fb
  support: context_only
  accessed_at: '2026-12-30T20:57:00.570264Z'
- evidence_id: carnitine-competition-reference
  kind: primary_source
  reference: PMID:10545096 https://pure.uva.nl/ws/files/3511747/23919_UBA002000682_09.pdf
  locator: Chapter 4 reprint, p. 55, Figure 7D. Compare the white bars in groups 1
    and 4 with the black bar in group 1.
  summary: The ratio at 500 µM is approximately 80 divided by 120. The 100 mark corresponds
    to the unsupplemented wild-type bar. The plot does not support 80% of the wild
    type at the same dose.
  snapshot_sha256: 1902dac28d4df95f5ce0e766e4e7ea20b7722bd05be3d1e2a34ec08c1824b2fb
  support: context_only
  accessed_at: '2026-12-30T20:57:00.570264Z'
- evidence_id: carnitine-competition-tracer
  kind: primary_source
  reference: PMID:10622748 https://doi.org/10.1016/s0014-5793(99)01555-0
  locator: Page 473, section 2.4, and p. 474, Table 2 and Figure 3.
  summary: The investigators subtracted the signal with inhibitors present from the
    start. The 15-minute comparison varied the contents of the vesicles. The kinetic
    assay used an external competitor and followed the initial rate. Neither measures
    cell surface uptake.
  snapshot_sha256: 4747ccb7b589729508b201aa76c66b8fc2f616232aaadb4bb8f776a36eae24a1
  support: context_only
  accessed_at: '2026-12-30T20:57:00.570264Z'
- evidence_id: carnitine-competition-deletions
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0065717.g003 https://pmc-oa-opendata.s3.amazonaws.com/PMC3670898.1/pone.0065717.g003.jpg
  locator: Figure 3A, HNM1 and ACT1 bands, and 3B, cell-associated label at 20 minutes.
  summary: HNM1 RNA fell in the agp2 deletion while ACT1 remained apparent. The parent
    and hnm1 deletion reached roughly 96 and 47 pmol per ten million cells, with the
    agp2 deletion near baseline. The figure does not test the competitors or the cit2
    agp2 strain.
  snapshot_sha256: b8ed8d9099d69c85dd8c84b2d746f0f4a76694352b915c471f07fbc21c97443f
  support: context_only
  accessed_at: '2026-12-30T20:57:00.570264Z'
- evidence_id: ach1-acetate-gene
  kind: authority
  reference: UniProtKB:P32316 https://rest.uniprot.org/uniprotkb/P32316.json
  locator: 'P32316, #/genes/0, #/sequence/length, #/organism/taxonId and #/uniProtKBCrossReferences/23.'
  summary: The reviewed S288C entry links ACH1 at YBL015W to SGD S000000111 and a
    526-residue protein. This identifies the reference protein. The deletion and complementation
    experiments used several yeast backgrounds.
  accessed_at: '2026-12-31T03:50:10.573083Z'
  snapshot_sha256: 196e06c4bbe4e751a040eb1dd24a1d1e384046de5b2c8a0e1631b22fea871f43
  support: supports
- evidence_id: ach1-acetate-locations
  kind: authority
  reference: UniProtKB:P32316 https://rest.uniprot.org/uniprotkb/P32316.json
  locator: 'P32316, #/comments/3 and #/uniProtKBCrossReferences/36–37.'
  summary: The location comment lists cytoplasm. The GO links include both cytosol
    and mitochondrion. Neither annotation specifies the amount in each pool.
  accessed_at: '2026-12-31T03:50:10.573083Z'
  snapshot_sha256: 196e06c4bbe4e751a040eb1dd24a1d1e384046de5b2c8a0e1631b22fea871f43
  support: supports
- evidence_id: ach1-acetate-functions
  kind: authority
  reference: UniProtKB:P32316 https://rest.uniprot.org/uniprotkb/P32316.json
  locator: 'P32316, #/proteinDescription/recommendedName, #/comments/1 and #/uniProtKBCrossReferences/38–39.'
  summary: The recommended name describes hydrolysis. The catalytic entry links that
    chemistry to RHEA:20289. GO cross-references include acetate CoA-transferase activity
    as well as acetyl-CoA hydrolase activity.
  accessed_at: '2026-12-31T03:50:10.573083Z'
  snapshot_sha256: 196e06c4bbe4e751a040eb1dd24a1d1e384046de5b2c8a0e1631b22fea871f43
  support: supports
- evidence_id: ach1-acetate-fraction
  kind: primary_source
  reference: PMID:12606555 https://pubmed.ncbi.nlm.nih.gov/12606555/
  locator: Abstract, subcellular fractionation and immunofluorescence.
  summary: Most Ach1 fractionated with yeast mitochondria and a small amount with
    the cytoplasm. Immunofluorescence placed wild-type Ach1 and binding-site variants
    in mitochondria. The N-terminal deletion lacked that localization.
  accessed_at: '2026-12-31T03:50:10.573083Z'
  snapshot_sha256: 80d259f180af257971b942535001edf7c7750f13872587abd5b52148eec57270
  support: supports
- evidence_id: ach1-acetate-mutants
  kind: primary_source
  reference: PMID:12606555 https://pubmed.ncbi.nlm.nih.gov/12606555/
  locator: Abstract, mutagenesis and acetate utilization in ach1-1.
  summary: Overexpressing Ach1 restored acetate utilization in ach1-1. Variants with
    mutations in the proposed acetyl-CoA binding sites failed to complement despite
    mitochondrial staining. The authors also report loss of enzyme activity with binding-site
    mutations.
  accessed_at: '2026-12-31T03:50:10.573083Z'
  snapshot_sha256: 80d259f180af257971b942535001edf7c7750f13872587abd5b52148eec57270
  support: supports
- evidence_id: ach1-acetate-transfer
  kind: primary_source
  reference: PMID:19298859 https://pubmed.ncbi.nlm.nih.gov/19298859/
  locator: Abstract, comparison of activities of the yeast enzyme.
  summary: Yeast Ach1 showed its highest specific activity when succinyl-CoA donated
    CoA to acetate. The authors also detected much weaker acetyl-CoA hydrolysis. The
    comparison concerns the yeast enzyme, distinct from the fungal homologs discussed
    alongside it.
  accessed_at: '2026-12-31T03:50:10.573083Z'
  snapshot_sha256: 78567d69379f78de82dbdf6029fa16a51cec304465edaf0e5848b20628536c30
  support: supports
- evidence_id: ach1-acetate-acetate
  kind: primary_source
  reference: PMID:19298859 https://pubmed.ncbi.nlm.nih.gov/19298859/
  locator: Abstract, growth on acetate and complementation with coaT.
  summary: The growth defect on acetate was most pronounced at acidic pH. Expression
    of the Aspergillus nidulans transferase gene coaT rescued acetate growth of an
    ach1 mutant. This tests functional replacement by another protein.
  accessed_at: '2026-12-31T03:50:10.573083Z'
  snapshot_sha256: 78567d69379f78de82dbdf6029fa16a51cec304465edaf0e5848b20628536c30
  support: supports
- evidence_id: ach1-acetate-tracer
  kind: primary_source
  reference: PMID:35970997 https://pmc.ncbi.nlm.nih.gov/articles/PMC12054635/
  locator: Results on mitochondrial acetyl-CoA and Figure 2d–f, three biological replicates.
  summary: With glucose and uniformly ¹³C-labeled ethanol, both wild-type and ach1Δ
    yeast contained M+2 glutamate. Wild type also contained M+4 N-acetylglutamate,
    which disappeared in ach1Δ. The authors fitted the mitochondrial acetyl-CoA M+2
    fraction from those two metabolites and obtained zero in the deletion strain.
  accessed_at: '2026-12-31T03:50:10.573083Z'
  snapshot_sha256: 535c4f7c48fc3e046ffee6317dbd11a923247e4a829378d9032f0791d53fa0e3
  support: supports
- evidence_id: ach1-acetate-total
  kind: primary_source
  reference: PMID:35970997 https://pmc.ncbi.nlm.nih.gov/articles/PMC12054635/
  locator: Extended Data Figure 4a,b,d and caption, equicarbon and equimolar comparisons.
  summary: With equal carbon input the deletion again lost M+4 N-acetylglutamate.
    Whole-cell M+2 acetyl-CoA remained detectable. For each feed ratio the three-strain
    comparison was nonsignificant. The legend distinguishes FY4, CEN.PK and the S288C-derived
    deletion strain.
  accessed_at: '2026-12-31T03:50:10.573083Z'
  snapshot_sha256: 535c4f7c48fc3e046ffee6317dbd11a923247e4a829378d9032f0791d53fa0e3
  support: supports
- evidence_id: ach1-acetate-interpret
  kind: primary_source
  reference: PMID:35970997 https://pmc.ncbi.nlm.nih.gov/articles/PMC12054635/
  locator: Extended Data Figure 4c and Results on mitochondrial assimilation of ethanol.
  summary: The authors propose that acetate derived from ethanol receives CoA from
    succinyl-CoA through mitochondrial Ach1. The isotope readout follows carbon from
    ethanol. It does not identify the CoA donor or resolve a membrane transport step.
  accessed_at: '2026-12-31T03:50:10.573083Z'
  snapshot_sha256: 535c4f7c48fc3e046ffee6317dbd11a923247e4a829378d9032f0791d53fa0e3
  support: context_only
- evidence_id: ach1-acetate-supplement
  kind: primary_source
  reference: PMID:25852051 https://backend.orbit.dtu.dk/ws/portalfiles/portal/110963595/Ach1_is_involved_in_shuttling_mitochondrial.pdf
  locator: Figure 2 and accompanying Results, IMI076 and CEN.PK113-5D.
  summary: Succinate shortened the lag and increased growth of the pyruvate decarboxylase
    deficient MTH1-ΔT strain IMI076 on glucose. The reference strain showed little
    change. A response to added succinate leaves its metabolic fate open.
  accessed_at: '2026-12-31T03:50:10.573083Z'
  snapshot_sha256: ef46c991bb22fde84f24ea4fb874535e679791568f77aa34cf2cc3706e377b4e
  support: context_only
- evidence_id: ach1-acetate-loss
  kind: primary_source
  reference: PMID:25852051 https://backend.orbit.dtu.dk/ws/portalfiles/portal/110963595/Ach1_is_involved_in_shuttling_mitochondrial.pdf
  locator: Table 1, Figure 3A,B and Results on the dependence of IMI076 on Ach1.
  summary: YACH01 carries ach1::URA3 in IMI076. The glucose plates show residual growth
    and ethanol supplementation supports growth. After washing, the mutant failed
    to grow in defined liquid glucose medium while IMI076 grew. The authors raise
    possible carryover of two-carbon compounds.
  accessed_at: '2026-12-31T03:50:10.573083Z'
  snapshot_sha256: ef46c991bb22fde84f24ea4fb874535e679791568f77aa34cf2cc3706e377b4e
  support: supports
- evidence_id: ach1-acetate-rescue
  kind: primary_source
  reference: PMID:25852051 https://backend.orbit.dtu.dk/ws/portalfiles/portal/110963595/Ach1_is_involved_in_shuttling_mitochondrial.pdf
  locator: Methods, Table 1 and Figure 4, full-length and truncated ACH1 in YACH01.
  summary: Full-length ACH1 restored growth in defined glucose medium in YACH02. YACH03
    expressing the N-terminal truncation failed to recover. The constructs used the
    TEF1 promoter. The panel and strain table identify YACH02, rendered YACH002 in
    the rate sentence of the caption.
  accessed_at: '2026-12-31T03:50:10.573083Z'
  snapshot_sha256: ef46c991bb22fde84f24ea4fb874535e679791568f77aa34cf2cc3706e377b4e
  support: supports
- evidence_id: ach1-acetate-model
  kind: primary_source
  reference: PMID:25852051 https://backend.orbit.dtu.dk/ws/portalfiles/portal/110963595/Ach1_is_involved_in_shuttling_mitochondrial.pdf
  locator: Figure 6 and Discussion, proposed mitochondrial source of cytosolic acetyl
    units.
  summary: The model transfers CoA from mitochondrial acetyl-CoA to succinate, releasing
    acetate. The authors propose that acetate reaches the cytosol for activation by
    Acs1 or Acs2. The growth experiments do not trace this transfer or distinguish
    the two synthetases.
  accessed_at: '2026-12-31T03:50:10.573083Z'
  snapshot_sha256: ef46c991bb22fde84f24ea4fb874535e679791568f77aa34cf2cc3706e377b4e
  support: context_only
- evidence_id: ach1-acetate-double
  kind: primary_source
  reference: PMID:26895788 https://pmc.ncbi.nlm.nih.gov/articles/PMC5815053/
  locator: Table 2, glucose shake flasks with glutamate as nitrogen source.
  summary: Without carnitine, growth rates per hour were 0.37 in CEN.PK113-7D, 0.36
    in IMK627 (ach1Δ), 0.34 in CEN.PK541-1A (pda1Δ) and 0.09 in IMK640 (pda1Δ ach1Δ).
    With 400 mg/L L-carnitine the double mutant reached 0.16 per hour.
  accessed_at: '2026-12-31T03:50:10.573083Z'
  snapshot_sha256: ec225dd4e6574042b55865ca8138b5c9085482538edfd72fa403bf09748d1f58
  support: supports
- evidence_id: ach1-acetate-ethanol
  kind: primary_source
  reference: PMID:26895788 https://pmc.ncbi.nlm.nih.gov/articles/PMC5815053/
  locator: Table 3, replica plating after 12 generations on glucose with glutamate.
  summary: Cells unable to grow on ethanol comprised 93.88% of IMK640 (pda1Δ ach1Δ)
    against 0.12% in the pda1Δ single mutant and 0.16% in the ach1Δ single mutant.
    The authors used ethanol growth to score respiratory competence.
  accessed_at: '2026-12-31T03:50:10.573083Z'
  snapshot_sha256: ec225dd4e6574042b55865ca8138b5c9085482538edfd72fa403bf09748d1f58
  support: supports
- evidence_id: ach1-acetate-rq
  kind: primary_source
  reference: PMID:26895788 https://pmc.ncbi.nlm.nih.gov/articles/PMC5815053/
  locator: Table 4, aerobic glucose-limited chemostats, dilution rate 0.05 per hour.
  summary: In IMK640, 40 mg/L L-carnitine shifted the respiratory quotient from 1.64
    to 0.97. Biomass yield rose from 0.15 to 0.37 g per g glucose compared with 0.49
    for the reference without added carnitine.
  accessed_at: '2026-12-31T03:50:10.573083Z'
  snapshot_sha256: ec225dd4e6574042b55865ca8138b5c9085482538edfd72fa403bf09748d1f58
  support: supports
- evidence_id: ach1-acetate-lineages
  kind: primary_source
  reference: PMID:27143389 https://doi.org/10.1128/mbio.00520-16
  locator: Table 1 and Figure 5, derivatives of IMS0482 and IMS0483 on glucose.
  summary: The evolved strains lack ACS1 and ACS2. Both ach1Δ derivatives (IMW078
    and IMW081) grew with carnitine, unlike the pda1Δ derivatives (IMW079 and IMW082).
    All four grew with lipoate to support the introduced bacterial pyruvate dehydrogenase.
  accessed_at: '2026-12-31T03:50:10.573083Z'
  snapshot_sha256: a92c79588c269d7df1b0766ee19c53b2a059ea593e25cfc461ee44b5d7bdb5c9
  support: supports
- evidence_id: ach1-acetate-sc
  kind: authority
  reference: CHEBI:57292 https://www.ebi.ac.uk/chebi/CHEBI:57292
  locator: ChEBI 255, CHEBI:57292, definition, empirical formula and charge.
  summary: The succinyl-CoA pentaanion has formula C25H35N7O19P3S and charge −5. It
    is the thioester partner of succinate in the transfer reaction.
  accessed_at: '2026-12-31T03:50:10.573083Z'
  snapshot_sha256: 0fcd1214ac060f9544634f1abe8f2c3c4d07e310fd6a2b9a00851cd0a3d87f76
  support: supports
- evidence_id: ach1-acetate-succ
  kind: authority
  reference: CHEBI:30031 https://www.ebi.ac.uk/chebi/CHEBI:30031
  locator: ChEBI 255, CHEBI:30031, definition, empirical formula and charge.
  summary: The succinate dianion has formula C4H4O4 and charge −2. Both carboxyl groups
    are deprotonated.
  accessed_at: '2026-12-31T03:50:10.573083Z'
  snapshot_sha256: 0fcd1214ac060f9544634f1abe8f2c3c4d07e310fd6a2b9a00851cd0a3d87f76
  support: supports
- evidence_id: ach1-acetate-fs
  kind: authority
  reference: RHEA:35712 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: RHEA:35712, rh:substrates and rh:contains1 links through RHEA:35711 participants
    to ChEBI.
  summary: The directed equation consumes one each of succinyl-CoA(5-) (CHEBI:57292)
    and acetate (CHEBI:30089). The species and coefficients describe the balanced
    equation.
  accessed_at: '2026-12-31T03:50:10.573083Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: ach1-acetate-fp
  kind: authority
  reference: RHEA:35712 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: RHEA:35712, rh:products and rh:contains1 links through RHEA:35711 participants
    to ChEBI.
  summary: The directed equation produces one each of succinate(2-) (CHEBI:30031)
    and acetyl-CoA(4-) (CHEBI:57288). The species and coefficients describe the balanced
    equation.
  accessed_at: '2026-12-31T03:50:10.573083Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: ach1-acetate-rs
  kind: authority
  reference: RHEA:35713 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: RHEA:35713, rh:substrates and rh:contains1 links through RHEA:35711 participants
    to ChEBI.
  summary: The directed equation consumes one each of succinate(2-) (CHEBI:30031)
    and acetyl-CoA(4-) (CHEBI:57288). The species and coefficients describe the balanced
    equation.
  accessed_at: '2026-12-31T03:50:10.573083Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: ach1-acetate-rp
  kind: authority
  reference: RHEA:35713 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: RHEA:35713, rh:products and rh:contains1 links through RHEA:35711 participants
    to ChEBI.
  summary: The directed equation produces one each of succinyl-CoA(5-) (CHEBI:57292)
    and acetate (CHEBI:30089). The species and coefficients describe the balanced
    equation.
  accessed_at: '2026-12-31T03:50:10.573083Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: ach1-acetate-hs
  kind: authority
  reference: RHEA:20290 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: RHEA:20290, rh:substrates and rh:contains1 links through RHEA:20289 participants
    to ChEBI.
  summary: The directed equation consumes one each of acetyl-CoA(4-) (CHEBI:57288)
    and water (CHEBI:15377). The species and coefficients describe the balanced equation.
  accessed_at: '2026-12-31T03:50:10.573083Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: ach1-acetate-hp
  kind: authority
  reference: RHEA:20290 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: RHEA:20290, rh:products and rh:contains1 links through RHEA:20289 participants
    to ChEBI.
  summary: The directed equation produces one each of acetate (CHEBI:30089), coenzyme
    A(4-) (CHEBI:57287) and hydron (CHEBI:15378). The species and coefficients describe
    the balanced equation.
  accessed_at: '2026-12-31T03:50:10.573083Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: ach1-sorbate
  kind: primary_source
  reference: PMID:11746603 https://pubmed.ncbi.nlm.nih.gov/11746603/
  locator: Europe PMC MED abstract, indexed record 11746603.
  summary: The abstract reports increased Ach1 abundance during sorbic acid stress.
    It gives no partition of Ach1 between cytoplasm and mitochondria.
  accessed_at: '2026-12-31T03:50:10.573083Z'
  snapshot_sha256: 90ced19fbe5c7094f9223c7b649558516c3174e5749547cde38aa1436b4b8372
  support: context_only
- evidence_id: ach1-pdh
  kind: primary_source
  reference: PMID:11502169 https://pubmed.ncbi.nlm.nih.gov/11502169/
  locator: Europe PMC MED abstract, indexed record 11502169.
  summary: The abstract identifies constituents of a mitochondrial dehydrogenase assembly.
    It does not establish the distribution of Ach1 between compartments. The cytoplasm
    comment in P32316 cites this paper.
  accessed_at: '2026-12-31T03:50:10.573083Z'
  snapshot_sha256: 2afeab5a9577f9e7ca2f8be2f7862975eca74981bd0b3fa91f7c845f0bc1097a
  support: context_only
- evidence_id: hnm-control-locus
  kind: authority
  reference: Entrez:852803 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=gene&id=852803&rettype=xml
  locator: NCBI Gene 852803, Gene-ref_locus, Gene-ref_locus-tag, organism and genomic
    products, NM_001180942.1 and NP_011438.1.
  summary: The S288C locus YGL077C encodes Hnm1. The record links HNM1 to SGD S000003045,
    protein NP_011438.1 and UniProtKB P19807.
  accessed_at: '2026-12-31T08:30:01.872548Z'
  snapshot_sha256: ed1c6134cb4885ac01d4cb56cfed93d97de095867b1e818e23dcd0cbf47a3963
  support: supports
- evidence_id: hnm-control-protein
  kind: authority
  reference: UniProtKB:P19807 https://rest.uniprot.org/uniprotkb/P19807.json
  locator: P19807, genes[0], organism, sequence, cross-references 5, 20 and 23, and
    the strain comment for reference 1.
  summary: The 563-residue S288C protein links to the same RefSeq transcript and protein,
    GeneID 852803 and SGD S000003045. The entry lists CTR as a synonym and attributes
    the 1990 genomic sequence to X2180-1B. The shared name and length do not certify
    identical strain sequences.
  accessed_at: '2026-12-31T08:30:01.872548Z'
  snapshot_sha256: 3afe34c985cc2dace35e690e7d0a9899cdfd076eaebca09c77ca4c6bcface009
  support: supports
- evidence_id: hnm-control-disrupt
  kind: primary_source
  reference: PMID:2203793 https://pubmed.ncbi.nlm.nih.gov/2203793/
  locator: Europe PMC MED abstract, coding sequence, transcript and CTR disruption.
    Compare UniProtKB P19807 reference 1.
  summary: The authors inferred a protein of 563 residues and identified a transcript
    of about 2 kb. Disrupting CTR abolished choline transport in their assay. The
    substrate was choline. The result cannot be extended to all carnitine uptake.
  accessed_at: '2026-12-31T08:30:01.872548Z'
  snapshot_sha256: 851e212f984722a7f3c1c154bf021cba07df00937eba71541fbbfa574356d6bc
  support: supports
- evidence_id: hnm-control-phase
  kind: primary_source
  reference: PMID:2203793 https://pubmed.ncbi.nlm.nih.gov/2203793/
  locator: Europe PMC MED abstract, Northern blot analysis with the CTR probe.
  summary: CTR transcript abundance fell with the combination of choline and myo-inositol
    and also declined on entry into stationary phase. This comparison does not isolate
    an effect of choline alone or measure surface protein abundance.
  accessed_at: '2026-12-31T08:30:01.872548Z'
  snapshot_sha256: 851e212f984722a7f3c1c154bf021cba07df00937eba71541fbbfa574356d6bc
  support: supports
- evidence_id: hnm-control-chem
  kind: authority
  reference: CHEBI:15354 https://www.ebi.ac.uk/chebi/CHEBI:15354
  locator: ChEBI 255, CHEBI:15354 and CHEBI:16347, charge, formula and SMILES.
  summary: Choline has formula C5H14NO and charge +1. The (R)-carnitine entry has
    formula C7H15NO3 and net charge zero. Both structures contain a trimethylammonium
    group. The carboxylate in the second structure offsets its positive charge.
  accessed_at: '2026-12-31T08:30:01.872548Z'
  snapshot_sha256: c30de282e090871bfb82556306dd4f3c4890baacfdbb84d95ee68a6e46ddea15
  support: supports
- evidence_id: hnm-control-trace
  kind: primary_source
  reference: PMID:23755272 https://pubmed.ncbi.nlm.nih.gov/23755272/
  locator: Methods, polyamine and carnitine uptake. Figure 3B legend, sampling and
    replicate count.
  summary: The authors incubated intact cells with 10 µM labeled L-carnitine. They
    stopped uptake with cold buffer and washed the cells three times before scintillation
    counting. The graph summarizes two independent analyses of retained label.
  accessed_at: '2026-12-31T08:30:01.872548Z'
  snapshot_sha256: 565a8f81e346efb8b60545ea63a4b953d422b2cf9f8426555152e950cbc0dacb
  support: supports
- evidence_id: hnm-control-amounts
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0065717.g003 https://pmc-oa-opendata.s3.amazonaws.com/PMC3670898.1/pone.0065717.g003.jpg
  locator: Figure 3B, circles and triangles at 5 and 20 minutes. Read vertically against
    the 20 pmol divisions.
  summary: At 5 minutes the parent and hnm1 deletion retained about 42 and 14 pmol
    per ten million cells. At 20 minutes they retained about 96 and 47, respectively.
    The agp2 deletion remained near zero. These visual estimates describe cumulative
    amounts at the indicated times.
  accessed_at: '2026-12-31T08:30:01.872548Z'
  snapshot_sha256: b8ed8d9099d69c85dd8c84b2d746f0f4a76694352b915c471f07fbc21c97443f
  support: supports
- evidence_id: hnm-control-intervals
  kind: primary_source
  reference: DOI:10.1371/journal.pone.0065717.g003 https://pmc-oa-opendata.s3.amazonaws.com/PMC3670898.1/pone.0065717.g003.jpg
  locator: Figure 3B, 10, 15 and 20 minutes. Compare the y-axis quantity with elapsed
    time.
  summary: In the hnm1 deletion, the plotted amounts rose from about 29 at 10 minutes
    to 45 at 15 and 47 at 20, in pmol per ten million cells. The last two error bars
    overlap. These points cannot establish a plateau or a fixed share of uptake attributable
    to Hnm1.
  accessed_at: '2026-12-31T08:30:01.872548Z'
  snapshot_sha256: b8ed8d9099d69c85dd8c84b2d746f0f4a76694352b915c471f07fbc21c97443f
  support: supports
- evidence_id: hnm-control-paired
  kind: primary_source
  reference: PMID:23755272 https://pubmed.ncbi.nlm.nih.gov/23755272/
  locator: Results accompanying Figure 3A and B, HNM1 RT-PCR and intact-cell carnitine
    assay.
  summary: Panel A compares HNM1 RNA in the parent and the agp2 deletion. Panel B
    also includes the hnm1 deletion. The article reports a 40–50% drop in uptake velocity
    without Hnm1. The authors did not measure surface Hnm1 in these panels.
  accessed_at: '2026-12-31T08:30:01.872548Z'
  snapshot_sha256: 565a8f81e346efb8b60545ea63a4b953d422b2cf9f8426555152e950cbc0dacb
  support: supports
- evidence_id: hnm-control-competition
  kind: primary_source
  reference: PMID:23755272 https://pubmed.ncbi.nlm.nih.gov/23755272/
  locator: Results introducing Figure 3, rationale and citation 33. Compare the abstract
    of PMID 2203793.
  summary: The authors cite earlier inhibition of choline transport by carnitine as
    a reason to test Hnm1. Their own Figure 3B compares carnitine uptake across strains.
    It does not test whether choline inhibits carnitine entry.
  accessed_at: '2026-12-31T08:30:01.872548Z'
  snapshot_sha256: 565a8f81e346efb8b60545ea63a4b953d422b2cf9f8426555152e950cbc0dacb
  support: context_only
- evidence_id: hnm-control-tag
  kind: primary_source
  reference: PMID:24187140 https://pubmed.ncbi.nlm.nih.gov/24187140/
  locator: Tables 1 and 2, BY4741 derivatives PMY764 and PMY756. Results on the functional
    reporter at the HNM1 locus.
  summary: The chromosomal Hnm1-GFP reporter and the separate Hnm1-TAP reporter retained
    choline uptake. The means for untagged, GFP-tagged and TAP-tagged cells were 10.1,
    11.1 and 9.5 pmol per minute per million cells. These controls tested choline.
  accessed_at: '2026-12-31T08:30:01.872548Z'
  snapshot_sha256: 106b376eb710c4050fbc703b5df69660edcd01f1fbb01252517fb1be2178d5ec
  support: supports
- evidence_id: hnm-control-turnover
  kind: primary_source
  reference: PMID:24187140 https://pubmed.ncbi.nlm.nih.gov/24187140/
  locator: Figure 2A, cycloheximide chase and Pgk1 control. Figure 2B, 0–90 minutes.
    Compare control, choline and inhibitor treatments.
  summary: With 200 µM choline, intact Hnm1-GFP declined while free GFP accumulated.
    The surface signal diminished within 30 minutes and internal fluorescence increased.
    Adding 5 mM hemicholinium with choline preserved both the fusion protein and surface
    staining.
  accessed_at: '2026-12-31T08:30:01.872548Z'
  snapshot_sha256: 106b376eb710c4050fbc703b5df69660edcd01f1fbb01252517fb1be2178d5ec
  support: supports
- evidence_id: hnm-control-delivery
  kind: primary_source
  reference: PMID:24187140 https://pubmed.ncbi.nlm.nih.gov/24187140/
  locator: Figure 2C and D and Results on the concentration dependence of Hnm1 internalization.
  summary: After two hours with 200 µM choline, the GFP signal was inside the vacuole
    marked by FM4-64. A separate 30-minute series with cell wall staining showed redistribution
    at low micromolar choline. Fluorescence alone cannot distinguish intact Hnm1-GFP
    from released GFP.
  accessed_at: '2026-12-31T08:30:01.872548Z'
  snapshot_sha256: 106b376eb710c4050fbc703b5df69660edcd01f1fbb01252517fb1be2178d5ec
  support: supports
- evidence_id: hnm-control-rate
  kind: primary_source
  reference: PMID:24187140 https://pubmed.ncbi.nlm.nih.gov/24187140/
  locator: Methods, choline uptake. Table 3, wild type and cpt1 deletion, choline-free
    versus 1 mM choline during growth.
  summary: After growth with choline, the wild-type choline uptake rate was 0.9 versus
    10.5 without supplementation, in pmol per minute per million cells. The corresponding
    rates in the cpt1 deletion were 0.8 and 10.2. The assay used washed cells and
    labeled choline.
  accessed_at: '2026-12-31T08:30:01.872548Z'
  snapshot_sha256: 106b376eb710c4050fbc703b5df69660edcd01f1fbb01252517fb1be2178d5ec
  support: supports
- evidence_id: hnm-control-end4
  kind: primary_source
  reference: PMID:24187140 https://pubmed.ncbi.nlm.nih.gov/24187140/
  locator: Table 1, RH1597. Figures 5A and 6B and corresponding Results, end4-1 after
    temperature shift.
  summary: In end4-1 cells at the restrictive temperature, choline failed to internalize
    plasmid-expressed Hnm1-GFP. The choline uptake rate still fell rapidly. The early
    decrease in transport can occur while the reporter remains at the surface.
  accessed_at: '2026-12-31T08:30:01.872548Z'
  snapshot_sha256: 106b376eb710c4050fbc703b5df69660edcd01f1fbb01252517fb1be2178d5ec
  support: supports
- evidence_id: hnm-control-control
  kind: primary_source
  reference: PMID:24187140 https://pubmed.ncbi.nlm.nih.gov/24187140/
  locator: Figure 3C, Hnm1-TAP comparison with ethanolamine. Figures 5B–E, Rsp5 and
    Hnm1-GFP.
  summary: Ethanolamine did not trigger loss of Hnm1-TAP. In a separate experiment,
    cells lacking Rsp5 and sustained by truncated Spt23 showed less Hnm1-GFP redistribution
    and a smaller increase in ubiquitin signal after choline exposure than controls.
  accessed_at: '2026-12-31T08:30:01.872548Z'
  snapshot_sha256: 106b376eb710c4050fbc703b5df69660edcd01f1fbb01252517fb1be2178d5ec
  support: supports
- evidence_id: hnm-control-kinase
  kind: primary_source
  reference: PMID:24187140 https://pubmed.ncbi.nlm.nih.gov/24187140/
  locator: Table 1, LRB362. Figures 6A and C and legend, casein kinase 1 mutant.
  summary: Reducing Yck1 and Yck2 activity impeded Hnm1-GFP turnover while the rapid
    decline in choline uptake persisted. Table 1 lists yck2-2ts for LRB362 and the
    legend says yck2-1ts. The precise allele remains uncertain.
  accessed_at: '2026-12-31T08:30:01.872548Z'
  snapshot_sha256: 106b376eb710c4050fbc703b5df69660edcd01f1fbb01252517fb1be2178d5ec
  support: supports
- evidence_id: hnm-control-blot
  kind: primary_source
  reference: PMID:24187140 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/4e3f/3861658/a41a51810189/zbc0021470440002.jpg
  locator: Figure 2A–D. Compare the chase lanes, Pgk1 control, microscopy time course,
    vacuolar stain and cell wall counterstain.
  summary: With choline the band for the fusion weakens and a band for free GFP increases.
    At 90 minutes the green signal is largely internal. With added hemicholinium a
    bright outline persists. The two-hour image places GFP inside the FM4-64 boundary.
    Proteolysis limits what the late fluorescence says about intact protein.
  accessed_at: '2026-12-31T08:30:01.872548Z'
  snapshot_sha256: 7f5edf4f5428e3ce0113e71d3ce80cf7acb3f40b4f1b7b51933b380ec24d7fbb
  support: supports
- evidence_id: hnm-control-stress
  kind: primary_source
  reference: DOI:10.3389/fmicb.2018.01362 https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2018.01362/full
  locator: Strains in Table 1, Results before Figure 3, Figure 5 and Discussion. Digest
    of notes from the publisher text.
  summary: The authors report that deleting AGP2 or the gene printed as HMN1 did not
    suppress the carnitine stress phenotypes. They do not show those comparisons.
    Table 1 lists neither transporter deletion. The plotted growth and survival phenotypes
    cannot identify the uptake route or verify the genotype.
  accessed_at: '2026-12-31T08:30:01.872548Z'
  snapshot_sha256: c46fb7cd8dcd8c02435339f8487e2b1052fe52a2a2a2904209f22d1e883da987
  support: context_only
- evidence_id: cit2-salt-gene
  kind: authority
  reference: Entrez:850361 https://www.ncbi.nlm.nih.gov/gene/850361
  locator: Entrezgene, Gene-track_geneid, Gene-ref_locus, Gene-ref_locus-tag, SGD
    entry and RefSeq product.
  summary: Gene 850361 identifies CIT2 at YCR005C in S288C. The entry links SGD:S000000598
    to the citrate synthase locus and lists NP_009931.1 as its protein product.
  accessed_at: '2026-12-31T15:26:22.375723Z'
  snapshot_sha256: 45e5acdd90dd16b654f5cc0d6e39e97f3cabe591071e3f2b16c9de11c2749c90
  support: supports
- evidence_id: cit2-salt-cit
  kind: authority
  reference: UniProtKB:P08679 https://rest.uniprot.org/uniprotkb/P08679.json
  locator: genes[0] and uniProtKBCrossReferences[7], [25] and [28].
  summary: The reviewed Cit2 entry connects P08679 to CIT2, YCR005C, GeneID 850361,
    SGD:S000000598 and NP_009931.1. This assignment distinguishes the peroxisomal
    isozyme from Cit1.
  accessed_at: '2026-12-31T15:26:22.375723Z'
  snapshot_sha256: e80bf218e9ec0175dc1e7a8d348819144b09c369efe45e0368b4acc673a80cd8
  support: supports
- evidence_id: cit2-salt-rtg1
  kind: authority
  reference: UniProtKB:P32607 https://rest.uniprot.org/uniprotkb/P32607.json
  locator: primaryAccession, organism, genes[0], uniProtKBCrossReferences[21] and
    sequence.value.
  summary: The reviewed S288C record maps RTG1 at YOL067C to P32607 and SGD:S000005428.
    The reference has 177 residues, with threonine at position 60.
  accessed_at: '2026-12-31T15:26:22.375723Z'
  snapshot_sha256: 85490314ce88c146d3c5191e25939148c54b31d58a91e8b79441d4b14f691330
  support: supports
- evidence_id: cit2-salt-rtg3
  kind: authority
  reference: UniProtKB:P38165 https://rest.uniprot.org/uniprotkb/P38165.json
  locator: primaryAccession, organism, genes[0], uniProtKBCrossReferences[24] and
    sequence.value.
  summary: RTG3 at YBL103C corresponds to P38165 and SGD:S000000199 in S288C. Its
    486 residues include Thr197, Ser222, Ser227, Thr249 and Ser376. The sequence identifies
    candidate sites without establishing their modification.
  accessed_at: '2026-12-31T15:26:22.375723Z'
  snapshot_sha256: 444a537f8e34fa6c15f740ea7dd35450d7d61fe799e15c9de02fb28a5bdfc12f
  support: supports
- evidence_id: cit2-salt-rtg2
  kind: authority
  reference: UniProtKB:P32608 https://rest.uniprot.org/uniprotkb/P32608.json
  locator: genes[0], organism and sequence.value at residue 168.
  summary: The S288C reference for RTG2 is P32608 at YGL252C. Its reference residue
    at position 168 is tryptophan. A deletion and a W168L substitution are distinct
    perturbations.
  accessed_at: '2026-12-31T15:26:22.375723Z'
  snapshot_sha256: 31224363be211603441dc7dd1d2199ec6ad97cd8bf197b8e9e674af4ed4ee10a
  support: supports
- evidence_id: cit2-salt-hog
  kind: authority
  reference: UniProtKB:P32485 https://rest.uniprot.org/uniprotkb/P32485.json
  locator: primaryAccession, organism and genes[0].
  summary: The reviewed S288C protein P32485 maps to HOG1 at YLR113W. This identifier
    anchors the yeast kinase. The experiments also used tagged and catalytically inactive
    forms.
  accessed_at: '2026-12-31T15:26:22.375723Z'
  snapshot_sha256: 7d9f23d99660c16fc818e15512d7de18c3a47283dbf6bc20d4448fb1426c0257
  support: supports
- evidence_id: cit2-salt-salt
  kind: authority
  reference: CHEBI:26710 https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FCHEBI_26710
  locator: obo_id and label.
  summary: CHEBI:26710 denotes sodium chloride. The concentrations and duration of
    exposure differ among experiments.
  accessed_at: '2026-12-31T15:26:22.375723Z'
  snapshot_sha256: fd859cc614aeccbad70c7a0f9e2dd5a5493c65e70e8760941445a48374cc2d7f
  support: supports
- evidence_id: cit2-salt-strain
  kind: primary_source
  reference: PMID:22956768 https://pmc.ncbi.nlm.nih.gov/articles/PMC3484105/
  locator: Materials and methods, Yeast strains and plasmids and growth conditions.
  summary: The authors compared K699 with derivatives lacking RTG1, RTG3, RTG2 or
    HOG1. The acute RNA test used minimal dextrose medium supplemented with glutamine.
    The reference protein identifiers do not establish the precise K699 alleles.
  accessed_at: '2026-12-31T15:26:22.375723Z'
  snapshot_sha256: 711a3c1bee082edcbc353a5597bfb93032046af4fe9daa0f1a87385839f1ae48
  support: supports
- evidence_id: cit2-salt-northern
  kind: primary_source
  reference: PMID:22956768 https://pmc.ncbi.nlm.nih.gov/articles/PMC3484105/
  locator: Figure 1B, CIT2 and RDN18 lanes at 0, 5 and 15 minutes.
  summary: With 0.4 M NaCl, the wild type showed a strong CIT2 band at 15 minutes.
    The hog1 deletion had a weaker signal and neither the rtg1 nor the rtg3 deletion
    gave a comparable band. The blot includes RDN18 as a loading control.
  accessed_at: '2026-12-31T15:26:22.375723Z'
  snapshot_sha256: 711a3c1bee082edcbc353a5597bfb93032046af4fe9daa0f1a87385839f1ae48
  support: supports
- evidence_id: cit2-salt-rtg2blot
  kind: primary_source
  reference: DOI:10.1091/mbc.E12-04-0289 https://doi.org/10.1091/mbc.E12-04-0289
  locator: Figure S2A, CIT2 and RDN18 rows.
  summary: At 15 minutes with 0.4 M NaCl, the strain lacking RTG2 showed little CIT2
    induction compared with the wild type. This experiment tested loss of the gene.
    It did not test the W168L allele.
  accessed_at: '2026-12-31T15:26:22.375723Z'
  snapshot_sha256: ce30b8509c7a9ecc3def24daa8859bd78fc0fe13c655689a8f705fe89a2eb43c
  support: supports
- evidence_id: cit2-salt-contrast
  kind: primary_source
  reference: DOI:10.1091/mbc.E12-04-0289 https://doi.org/10.1091/mbc.E12-04-0289
  locator: Figure S2B–C, rapamycin and salt comparisons.
  summary: Rapamycin still induced CIT2 in cells lacking HOG1. In cells lacking RTG1,
    several other stress transcripts rose after salt treatment despite the weak CIT2
    signal. The dependencies vary with both the stimulus and the target gene.
  accessed_at: '2026-12-31T15:26:22.375723Z'
  snapshot_sha256: ce30b8509c7a9ecc3def24daa8859bd78fc0fe13c655689a8f705fe89a2eb43c
  support: supports
- evidence_id: cit2-salt-reporter
  kind: primary_source
  reference: PMID:22956768 https://pmc.ncbi.nlm.nih.gov/articles/PMC3484105/
  locator: Materials and methods, plasmids and Figure 4A–B.
  summary: Plasmids expressed Rtg1-GFP or Rtg3-GFP under the corresponding promoter.
    The hog1 deletion strain received wild-type Hog1, the inactive Hog1 KNN variant
    or empty vector. The localization experiment used a five-minute exposure to 0.4
    M NaCl.
  accessed_at: '2026-12-31T15:26:22.375723Z'
  snapshot_sha256: 711a3c1bee082edcbc353a5597bfb93032046af4fe9daa0f1a87385839f1ae48
  support: supports
- evidence_id: cit2-salt-nucleus
  kind: primary_source
  reference: PMID:22956768 https://pmc.ncbi.nlm.nih.gov/articles/PMC3484105/
  locator: Figure 4A–B and Results on nuclear accumulation.
  summary: Salt led to nuclear accumulation of both GFP reporters in cells expressing
    wild-type or catalytically inactive Hog1. The empty-vector control lacked that
    response. The localization readout alone cannot establish transcriptional activation.
  accessed_at: '2026-12-31T15:26:22.375723Z'
  snapshot_sha256: 711a3c1bee082edcbc353a5597bfb93032046af4fe9daa0f1a87385839f1ae48
  support: supports
- evidence_id: cit2-salt-chip
  kind: primary_source
  reference: PMID:22956768 https://pmc.ncbi.nlm.nih.gov/articles/PMC3484105/
  locator: Figure 3A–B, CIT2 panels and chromatin immunoprecipitation methods.
  summary: After salt addition, Rtg1-HA association with the CIT2 promoter increased
    in wild type at 10 and 15 minutes. Loss of HOG1 impaired this increase. The early
    Hog1-HA signal at this promoter was smaller without RTG1. Chromatin recovery does
    not establish direct contact with DNA.
  accessed_at: '2026-12-31T15:26:22.375723Z'
  snapshot_sha256: 711a3c1bee082edcbc353a5597bfb93032046af4fe9daa0f1a87385839f1ae48
  support: supports
- evidence_id: cit2-salt-kinase
  kind: primary_source
  reference: PMID:22956768 https://pmc.ncbi.nlm.nih.gov/articles/PMC3484105/
  locator: Figure 5A–B, CIT2 promoter and RNA, and plasmid descriptions.
  summary: In hog1 deletion cells, wild-type Hog1 restored the early rise in Rtg1-HA
    occupancy and strong CIT2 induction. With inactive Hog1 KNN the occupancy stayed
    near baseline and the RNA signal was much weaker. Both assays included an empty-vector
    comparison.
  accessed_at: '2026-12-31T15:26:22.375723Z'
  snapshot_sha256: 711a3c1bee082edcbc353a5597bfb93032046af4fe9daa0f1a87385839f1ae48
  support: supports
- evidence_id: cit2-salt-rtg1tag
  kind: primary_source
  reference: PMID:22956768 https://pmc.ncbi.nlm.nih.gov/articles/PMC3484105/
  locator: Strains and plasmids, YNN21 and YNN23, Figure 3A.
  summary: The investigators tagged the C terminus of Rtg1 with six HA epitopes at
    its genomic locus in the parental and hog1 deletion backgrounds. They assayed
    promoter association with an anti-HA antibody.
  accessed_at: '2026-12-31T15:26:22.375723Z'
  snapshot_sha256: 711a3c1bee082edcbc353a5597bfb93032046af4fe9daa0f1a87385839f1ae48
  support: supports
- evidence_id: cit2-salt-hogtag
  kind: primary_source
  reference: PMID:22956768 https://pmc.ncbi.nlm.nih.gov/articles/PMC3484105/
  locator: Strains and plasmids, YCR109 and YCR110, Figure 3B.
  summary: The comparison of Hog1 occupancy used a genomic six-HA tag on Hog1 with
    or without RTG1. Recovery at the promoter varied with the time after stress.
  accessed_at: '2026-12-31T15:26:22.375723Z'
  snapshot_sha256: 711a3c1bee082edcbc353a5597bfb93032046af4fe9daa0f1a87385839f1ae48
  support: supports
- evidence_id: cit2-salt-gst
  kind: primary_source
  reference: PMID:22956768 https://pmc.ncbi.nlm.nih.gov/articles/PMC3484105/
  locator: Plasmids and in vitro phosphorylation methods, Figures 6A and S3A.
  summary: The kinase assays used GST fusions expressed in E. coli. The authors activated
    Hog1 with a constitutively active Pbs2 variant. These purified preparations differ
    from the cellular reporters.
  accessed_at: '2026-12-31T15:26:22.375723Z'
  snapshot_sha256: 711a3c1bee082edcbc353a5597bfb93032046af4fe9daa0f1a87385839f1ae48
  support: supports
- evidence_id: cit2-salt-t60
  kind: primary_source
  reference: DOI:10.1091/mbc.E12-04-0289 https://doi.org/10.1091/mbc.E12-04-0289
  locator: Figure S3A, radioactive label and protein stain.
  summary: In vitro, activated Hog1 labeled GST-Rtg1. Replacing Thr60 with alanine
    eliminated the prominent labeled band. The protein stain shows both preparations.
  accessed_at: '2026-12-31T15:26:22.375723Z'
  snapshot_sha256: ce30b8509c7a9ecc3def24daa8859bd78fc0fe13c655689a8f705fe89a2eb43c
  support: supports
- evidence_id: cit2-salt-t60rna
  kind: primary_source
  reference: DOI:10.1091/mbc.E12-04-0289 https://doi.org/10.1091/mbc.E12-04-0289
  locator: Figure S3B–C, mobility and RNA comparisons.
  summary: Salt caused a phosphatase-sensitive mobility change in Rtg1-HA. In a separate
    comparison, Rtg1 T60A retained induction of CIT2 in cells lacking endogenous RTG1.
    The phosphorylation assay alone cannot make Thr60 essential for this response.
  accessed_at: '2026-12-31T15:26:22.375723Z'
  snapshot_sha256: ce30b8509c7a9ecc3def24daa8859bd78fc0fe13c655689a8f705fe89a2eb43c
  support: supports
- evidence_id: cit2-salt-five
  kind: primary_source
  reference: PMID:22956768 https://pmc.ncbi.nlm.nih.gov/articles/PMC3484105/
  locator: Figure 6A, GST-Rtg3 and GST-Rtg3 5M and corresponding Results text.
  summary: Activated Hog1 labeled recombinant Rtg3. Joint substitution of Thr197,
    Ser222, Ser227, Thr249 and Ser376 with alanine abolished detectable labeling.
    The combined mutant cannot identify the contribution of each residue.
  accessed_at: '2026-12-31T15:26:22.375723Z'
  snapshot_sha256: 711a3c1bee082edcbc353a5597bfb93032046af4fe9daa0f1a87385839f1ae48
  support: supports
- evidence_id: cit2-salt-mobility
  kind: primary_source
  reference: PMID:22956768 https://pmc.ncbi.nlm.nih.gov/articles/PMC3484105/
  locator: Figure 6B, three panels, and yeast strain descriptions.
  summary: The mobility change of Rtg3-HA after salt treatment was sensitive to phosphatase.
    Inhibition of an analog-sensitive Hog1 prevented the shift. The five-substitution
    Rtg3 variant also lacked the wild-type shift.
  accessed_at: '2026-12-31T15:26:22.375723Z'
  snapshot_sha256: 711a3c1bee082edcbc353a5597bfb93032046af4fe9daa0f1a87385839f1ae48
  support: supports
- evidence_id: cit2-salt-fiveRNA
  kind: primary_source
  reference: PMID:22956768 https://pmc.ncbi.nlm.nih.gov/articles/PMC3484105/
  locator: Figure 6C, CIT2 and RDN18, 0, 15 and 25 minutes.
  summary: In cells lacking endogenous RTG3, the five-alanine variant supported less
    CIT2 induction than wild-type Rtg3. A signal remained at 15 and 25 minutes. The
    empty-vector lanes showed little signal.
  accessed_at: '2026-12-31T15:26:22.375723Z'
  snapshot_sha256: 711a3c1bee082edcbc353a5597bfb93032046af4fe9daa0f1a87385839f1ae48
  support: supports
- evidence_id: cit2-salt-occupancy
  kind: primary_source
  reference: DOI:10.1091/mbc.E12-04-0289 https://doi.org/10.1091/mbc.E12-04-0289
  locator: Figure S4, CIT2 panel, anti-HA recovery relative to TEL2.
  summary: With the five-alanine Rtg3 variant, tagged Rtg1 still showed increased
    promoter occupancy after 15 minutes in salt. The authors measured association
    of Rtg1 with chromatin. They did not measure direct binding of each Rtg3 variant
    to DNA.
  accessed_at: '2026-12-31T15:26:22.375723Z'
  snapshot_sha256: ce30b8509c7a9ecc3def24daa8859bd78fc0fe13c655689a8f705fe89a2eb43c
  support: supports
- evidence_id: cit2-salt-joint
  kind: primary_source
  reference: DOI:10.1091/mbc.E12-04-0289 https://doi.org/10.1091/mbc.E12-04-0289
  locator: Figure S5, left graph and caption.
  summary: At 20 minutes in 0.4 M NaCl, the CIT2 bars are about fourfold for both
    wild-type factors, 3.5-fold with Rtg1 T60A, twofold with Rtg3 5M and 1.6-fold
    with both variants. Each comparison uses its own untreated baseline. The bars
    give no absolute transcript counts.
  accessed_at: '2026-12-31T15:26:22.375723Z'
  snapshot_sha256: ce30b8509c7a9ecc3def24daa8859bd78fc0fe13c655689a8f705fe89a2eb43c
  support: supports
- evidence_id: cit2-salt-long
  kind: primary_source
  reference: PMID:34576788 https://pmc.ncbi.nlm.nih.gov/articles/PMC8466848/
  locator: Strains, qPCR methods, section 3.3 and Figure 5.
  summary: In W303-1B grown for five hours in rich glucose medium with 0.8 M NaCl,
    CIT2 RNA relative to ACT1 rose about sevenfold. The rtg2 deletion showed low values
    with and without salt. The legend reports the statistical comparison for wild
    type.
  accessed_at: '2026-12-31T15:26:22.375723Z'
  snapshot_sha256: 79b26049a1c2c1989c3cd3bf60a110749752cd5f8834914719912074c76cb984
  support: supports
- evidence_id: cit2-salt-late
  kind: primary_source
  reference: PMID:41401048 https://pmc.ncbi.nlm.nih.gov/articles/PMC12751075/
  locator: Strains, Figure 2, qPCR methods and Results on citrate synthase expression.
  summary: In W303-1B after five hours in 0.8 M NaCl, the authors report about fourfold
    higher CIT2 RNA and about half as much CIT1 RNA. All three citrate synthase transcripts
    remained low in the rtg2 deletion. The plot uses untreated wild-type CIT1 as calibrator.
  accessed_at: '2026-12-31T15:26:22.375723Z'
  snapshot_sha256: 127edb8edf5458a47238a0ace53f31585de33df983f11ad4154ed2dedd303878
  support: supports
- evidence_id: cit2-salt-activity
  kind: primary_source
  reference: PMID:41401048 https://pmc.ncbi.nlm.nih.gov/articles/PMC12751075/
  locator: Figure 3 and citrate synthase assay methods.
  summary: The researchers measured total citrate synthase activity in cell extracts
    after eight hours. They followed the DTNB response at 412 nm with oxaloacetate
    and acetyl-CoA. This assay does not distinguish the peroxisomal enzyme from the
    mitochondrial isozymes.
  accessed_at: '2026-12-31T15:26:22.375723Z'
  snapshot_sha256: 127edb8edf5458a47238a0ace53f31585de33df983f11ad4154ed2dedd303878
  support: supports
- evidence_id: cit2-salt-bars
  kind: primary_source
  reference: PMID:41401048 https://pmc.ncbi.nlm.nih.gov/articles/PMC12751075/
  locator: Figure 3, four activity bars relative to untreated wild type.
  summary: With salt the wild-type signal reached about six times its untreated value.
    The rtg2 deletion started well below untreated wild type and reached roughly the
    untreated wild-type level with salt. The activity response therefore persisted
    in the deletion.
  accessed_at: '2026-12-31T15:26:22.375723Z'
  snapshot_sha256: 127edb8edf5458a47238a0ace53f31585de33df983f11ad4154ed2dedd303878
  support: supports
- evidence_id: cit2-salt-pool
  kind: primary_source
  reference: PMID:41401048 https://pmc.ncbi.nlm.nih.gov/articles/PMC12751075/
  locator: Figure 1A–B and Results on intracellular and extracellular metabolites.
  summary: After eight hours with salt, the intracellular citrate signal in wild type
    roughly doubled while citrate in the medium declined. These measurements distinguish
    cells from medium. They cannot track citrate from peroxisomes or resolve its direction
    of transport across an organelle membrane.
  accessed_at: '2026-12-31T15:26:22.375723Z'
  snapshot_sha256: 127edb8edf5458a47238a0ace53f31585de33df983f11ad4154ed2dedd303878
  support: supports
- evidence_id: cit2-salt-small
  kind: primary_source
  reference: PMID:7727418 https://pubmed.ncbi.nlm.nih.gov/7727418/
  locator: Indexed abstract, enzyme activity and acetate rescue.
  summary: The authors report lower mitochondrial citrate synthase activity among
    several changes in rtg1 and rtg2 null mutants. Overexpressing mitochondrial CS1
    restored growth on acetate but left the amino acid requirement. These are neither
    Cit2 assays nor measurements of Rtg2 W168L.
  accessed_at: '2026-12-31T15:26:22.375723Z'
  snapshot_sha256: 3bd4b716079bfa126511d8f213526c9b16792c6260740b758843d048750eeb4b
  support: supports
- evidence_id: cit2-salt-competition
  kind: primary_source
  reference: PMID:27143389 https://doi.org/10.1128/mbio.00520-16
  locator: Discussion of the three substitutions in IMS0482 and reference 41.
  summary: The authors suggest that Rtg2 W168L could affect competition for mitochondrial
    acetyl-CoA. The cited study concerns mitochondrial citrate synthase. Growth of
    the reconstructed strains does not measure CIT2 expression, citrate export or
    acetylcarnitine transfer.
  accessed_at: '2026-12-31T15:26:22.375723Z'
  snapshot_sha256: a92c79588c269d7df1b0766ee19c53b2a059ea593e25cfc461ee44b5d7bdb5c9
  support: supports
- evidence_id: por1-por
  kind: authority
  reference: UniProtKB:P04840 https://rest.uniprot.org/uniprotkb/P04840.json
  locator: genes[0], organism, sequence and uniProtKBCrossReferences[25].
  summary: The reviewed S288C entry links Por1 to YNL055C and SGD S000005000. Its
    sequence has 283 residues. The gene names include VDAC1.
  accessed_at: '2026-12-31T17:34:51.873227Z'
  snapshot_sha256: 0a26637d3e2a938baa55cc3f2b648dad070f8d16e2045edcfbce54a5dfe2dfc5
  support: supports
- evidence_id: por1-pore
  kind: authority
  reference: UniProtKB:P04840 https://rest.uniprot.org/uniprotkb/P04840.json
  locator: comments[0] and comments[3], location SL-0172.
  summary: Por1 is an outer mitochondrial membrane channel for anions and cations.
    This annotation does not identify acetylcarnitine as a permeant.
  accessed_at: '2026-12-31T17:34:51.873227Z'
  snapshot_sha256: 0a26637d3e2a938baa55cc3f2b648dad070f8d16e2045edcfbce54a5dfe2dfc5
  support: context_only
- evidence_id: por1-map
  kind: primary_source
  reference: DOI:10.1038/s41467-017-00359-0 https://pmc-oa-opendata.s3.amazonaws.com/PMC5561175.1/41467_2017_359_MOESM7_ESM.xlsx
  locator: Supplementary Data 5, row 653, columns A–B, D–E, G–J and N–Q.
  summary: The YNL055C row assigns Por1 to the integral class and the outer membrane.
    The mean supernatant to pellet ratios after sonication and carbonate extraction
    were 0.274 and 0.074, respectively.
  accessed_at: '2026-12-31T17:34:51.873227Z'
  snapshot_sha256: b31619df13a0b0b321f9f0e38b425e83f87534ad8ca1c7d454a356eb78f1d1f7
  support: supports
- evidence_id: por1-strain
  kind: primary_source
  reference: PMID:31655859 https://pmc.ncbi.nlm.nih.gov/articles/PMC11104908/
  locator: Methods, strains and growth media.
  summary: The por1::KanMX4 strain was derived from BY4742. The authors used minimal
    medium with 2% glucose at 28 °C and added L-carnitine at 10 mg/mL where indicated.
  accessed_at: '2026-12-31T17:34:51.873227Z'
  snapshot_sha256: ad9ae54063eade0ae56c73b65446e22ac2a3e7a3d2ccefa71fea1938feb62d23
  support: supports
- evidence_id: por1-array
  kind: primary_source
  reference: PMID:31655859 https://pmc.ncbi.nlm.nih.gov/articles/PMC11104908/
  locator: Methods, RNA preparation, expression profiling and real-time PCR.
  summary: The authors sampled log-phase cells at OD600 0.4 for one-color microarrays.
    The PCR panel included CIT1. It did not list CIT2, HNM1, CRC1, CAT2, YAT1 or YAT2.
  accessed_at: '2026-12-31T17:34:51.873227Z'
  snapshot_sha256: ad9ae54063eade0ae56c73b65446e22ac2a3e7a3d2ccefa71fea1938feb62d23
  support: supports
- evidence_id: por1-contrast
  kind: primary_source
  reference: DOI:10.1007/s00018-019-03342-8 https://doi.org/10.1007/s00018-019-03342-8
  locator: Dataset 1, Foglio1, B2, B8–M8 and row 920, probe A_06_P5826.
  summary: The expression contrast compares the deletion with wild type. The POR1
    probe gave a log2 change of −13.84. Column G records the difference between the
    normalized mutant and wild-type signals in J and K. The signed fold change in
    F uses a negative reciprocal for decreases.
  accessed_at: '2026-12-31T17:34:51.873227Z'
  snapshot_sha256: 912d59168c6eaaddaf75403661a98d9fed71a844dbd7f7644fdb2e465e06e8b9
  support: supports
- evidence_id: por1-dna
  kind: primary_source
  reference: PMID:31655859 https://pmc.ncbi.nlm.nih.gov/articles/PMC11104908/
  locator: Results on mitochondrial DNA and Figure 2a–b.
  summary: The COX3 DNA signal in the deletion strain was about 0.2% of wild type.
    Ectopic POR1 restored it to near the wild-type value. The mitochondrial dye signal
    also fell in the deletion. These changes complicate attribution of the RNA phenotype
    to a particular transport step.
  accessed_at: '2026-12-31T17:34:51.873227Z'
  snapshot_sha256: ad9ae54063eade0ae56c73b65446e22ac2a3e7a3d2ccefa71fea1938feb62d23
  support: supports
- evidence_id: por1-method
  kind: primary_source
  reference: PMID:31655859 https://pmc.ncbi.nlm.nih.gov/articles/PMC11104908/
  locator: Methods, oxygen consumption measurements.
  summary: A Clark electrode measured oxygen consumption in intact cells. The authors
    normalized by cell concentration and used 10 µM CCCP for uncoupled respiration.
  accessed_at: '2026-12-31T17:34:51.873227Z'
  snapshot_sha256: ad9ae54063eade0ae56c73b65446e22ac2a3e7a3d2ccefa71fea1938feb62d23
  support: supports
- evidence_id: por1-basal
  kind: primary_source
  reference: PMID:31655859 https://pmc.ncbi.nlm.nih.gov/articles/PMC11104908/
  locator: Figure 2e–f, glucose-grown cells at four densities.
  summary: The deletion strain consumed less oxygen than wild type under both basal
    and uncoupled conditions at all four densities. The plots use oxygen consumption
    per million cells.
  accessed_at: '2026-12-31T17:34:51.873227Z'
  snapshot_sha256: ad9ae54063eade0ae56c73b65446e22ac2a3e7a3d2ccefa71fea1938feb62d23
  support: supports
- evidence_id: por1-recovery
  kind: primary_source
  reference: PMID:31655859 https://pmc.ncbi.nlm.nih.gov/articles/PMC11104908/
  locator: Figure 4c, rightmost bar pairs for basal and uncoupled respiration.
  summary: At 20 million cells per mL, the mutant basal rate rose from about 0.6 to
    1.4 with L-carnitine. The uncoupled rate rose from about 0.9 to 2.7. Units are
    pmol oxygen per second per million cells. The bars summarize three independent
    experiments.
  accessed_at: '2026-12-31T17:34:51.873227Z'
  snapshot_sha256: ad9ae54063eade0ae56c73b65446e22ac2a3e7a3d2ccefa71fea1938feb62d23
  support: supports
- evidence_id: por1-low
  kind: primary_source
  reference: PMID:31655859 https://pmc.ncbi.nlm.nih.gov/articles/PMC11104908/
  locator: Figure 4c, first bar pair in each panel and significance key.
  summary: At two million cells per mL, the basal comparison carries a significance
    mark. The uncoupled comparison at that density has no mark. The other three densities
    show marks in both panels.
  accessed_at: '2026-12-31T17:34:51.873227Z'
  snapshot_sha256: ad9ae54063eade0ae56c73b65446e22ac2a3e7a3d2ccefa71fea1938feb62d23
  support: supports
- evidence_id: por1-model
  kind: primary_source
  reference: PMID:31655859 https://pmc.ncbi.nlm.nih.gov/articles/PMC11104908/
  locator: Results on cytosolic pyruvate utilization, text accompanying Figures 4c,
    S6 and S7.
  summary: The authors propose increased supply of cytosolic acetyl groups to mitochondria.
    The respiration comparison measured oxygen consumption. It did not follow a labeled
    ester or test whether the effect requires Crc1.
  accessed_at: '2026-12-31T17:34:51.873227Z'
  snapshot_sha256: ad9ae54063eade0ae56c73b65446e22ac2a3e7a3d2ccefa71fea1938feb62d23
  support: context_only
- evidence_id: por1-control
  kind: primary_source
  reference: DOI:10.1007/s00018-019-03342-8 https://doi.org/10.1007/s00018-019-03342-8
  locator: Supplementary Figure S7, final pairs in both panels. MOESM3 DOCX SHA-256
    8b958daab7643761cc6b7faaab54522201edec71da1348569ae53c5af1382d9f.
  summary: In wild type at 20 million cells per mL, the basal rates with and without
    carnitine were both near 2 pmol oxygen per second per million cells. The uncoupled
    rates were both near 3.6. The authors report no effect in wild type.
  accessed_at: '2026-12-31T17:34:51.873227Z'
  snapshot_sha256: 912d59168c6eaaddaf75403661a98d9fed71a844dbd7f7644fdb2e465e06e8b9
  support: supports
- evidence_id: por1-schematic
  kind: primary_source
  reference: DOI:10.1007/s00018-019-03342-8 https://doi.org/10.1007/s00018-019-03342-8
  locator: Supplementary Figure S6A, four expression labels. MOESM3 DOCX SHA-256 8b958daab7643761cc6b7faaab54522201edec71da1348569ae53c5af1382d9f.
  summary: The map shows decreases for YAT2, YAT1, CRC1 and CAT2 of about 5.9, 17,
    10 and 2.7 fold. The drawn positions of the transferases illustrate a model. The
    microarray provides no measurement of membrane topology or catalytic activity.
  accessed_at: '2026-12-31T17:34:51.873227Z'
  snapshot_sha256: 912d59168c6eaaddaf75403661a98d9fed71a844dbd7f7644fdb2e465e06e8b9
  support: context_only
- evidence_id: por1-citrate
  kind: primary_source
  reference: DOI:10.1007/s00018-019-03342-8 https://doi.org/10.1007/s00018-019-03342-8
  locator: Supplementary Figure S5, lower left peroxisomal branch. MOESM3 DOCX SHA-256
    8b958daab7643761cc6b7faaab54522201edec71da1348569ae53c5af1382d9f.
  summary: The map shows a 3.79-fold decline in CIT2 RNA. Its arrow for citrate movement
    is schematic. This comparison did not measure export of citrate.
  accessed_at: '2026-12-31T17:34:51.873227Z'
  snapshot_sha256: 912d59168c6eaaddaf75403661a98d9fed71a844dbd7f7644fdb2e465e06e8b9
  support: supports
- evidence_id: por1-crc1
  kind: primary_source
  reference: DOI:10.1007/s00018-019-03342-8 https://doi.org/10.1007/s00018-019-03342-8
  locator: Dataset 1, Foglio1, row 880, probe A_06_P6462, columns B–G and J–M.
  summary: The CRC1 probe for YOR100C gave a log2 change of -3.336 in the POR1 deletion
    relative to wild type. The normalized signal was 9.9% of the wild-type value.
  accessed_at: '2026-12-31T17:34:51.873227Z'
  snapshot_sha256: 912d59168c6eaaddaf75403661a98d9fed71a844dbd7f7644fdb2e465e06e8b9
  support: supports
- evidence_id: por1-cit2
  kind: primary_source
  reference: DOI:10.1007/s00018-019-03342-8 https://doi.org/10.1007/s00018-019-03342-8
  locator: Dataset 1, Foglio1, row 1147, probe A_06_P1626, columns B–G and J–M.
  summary: The CIT2 probe for YCR005C gave a log2 change of -1.923 in the POR1 deletion
    relative to wild type. The normalized signal was 26.4% of the wild-type value.
  accessed_at: '2026-12-31T17:34:51.873227Z'
  snapshot_sha256: 912d59168c6eaaddaf75403661a98d9fed71a844dbd7f7644fdb2e465e06e8b9
  support: supports
- evidence_id: por1-yat1
  kind: primary_source
  reference: DOI:10.1007/s00018-019-03342-8 https://doi.org/10.1007/s00018-019-03342-8
  locator: Dataset 1, Foglio1, row 2719, probe A_06_P1113, columns B–G and J–M.
  summary: The YAT1 probe for YAR035W gave a log2 change of -4.109 in the POR1 deletion
    relative to wild type. The normalized signal was 5.8% of the wild-type value.
  accessed_at: '2026-12-31T17:34:51.873227Z'
  snapshot_sha256: 912d59168c6eaaddaf75403661a98d9fed71a844dbd7f7644fdb2e465e06e8b9
  support: supports
- evidence_id: por1-cat2
  kind: primary_source
  reference: DOI:10.1007/s00018-019-03342-8 https://doi.org/10.1007/s00018-019-03342-8
  locator: Dataset 1, Foglio1, row 2858, probe A_06_P5330, columns B–G and J–M.
  summary: The CAT2 probe for YML042W gave a log2 change of -1.451 in the POR1 deletion
    relative to wild type. The normalized signal was 36.6% of the wild-type value.
  accessed_at: '2026-12-31T17:34:51.873227Z'
  snapshot_sha256: 912d59168c6eaaddaf75403661a98d9fed71a844dbd7f7644fdb2e465e06e8b9
  support: supports
- evidence_id: por1-yat2
  kind: primary_source
  reference: DOI:10.1007/s00018-019-03342-8 https://doi.org/10.1007/s00018-019-03342-8
  locator: Dataset 1, Foglio1, row 2915, probe A_06_P2648, columns B–G and J–M.
  summary: The YAT2 probe for YER024W gave a log2 change of -2.566 in the POR1 deletion
    relative to wild type. The normalized signal was 16.9% of the wild-type value.
  accessed_at: '2026-12-31T17:34:51.873227Z'
  snapshot_sha256: 912d59168c6eaaddaf75403661a98d9fed71a844dbd7f7644fdb2e465e06e8b9
  support: supports
- evidence_id: por1-hnm1
  kind: primary_source
  reference: DOI:10.1007/s00018-019-03342-8 https://doi.org/10.1007/s00018-019-03342-8
  locator: Dataset 1, Foglio1, row 3632, probe A_06_P3032, columns B–G and J–M.
  summary: The HNM1 probe for YGL077C gave a log2 change of 1.265 in the POR1 deletion
    relative to wild type. The normalized signal was 2.40 times the wild-type value.
  accessed_at: '2026-12-31T17:34:51.873227Z'
  snapshot_sha256: 912d59168c6eaaddaf75403661a98d9fed71a844dbd7f7644fdb2e465e06e8b9
  support: supports
- evidence_id: asa-compound
  kind: authority
  reference: CHEBI:15365 https://www.ebi.ac.uk/ols4/api/ontologies/chebi/terms/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FCHEBI_15365
  locator: obo_id, label and synonyms.
  summary: ChEBI identifies acetylsalicylic acid as CHEBI:15365 and lists Aspirin
    and ASA as synonyms. The identifier denotes the compound added to the medium.
  accessed_at: '2026-12-31T21:59:23.101708Z'
  snapshot_sha256: c76fa19d2cc918ebca008798bc70cbe85974d6bee1ef0f8dcede8c59b4de0ecc
  support: context_only
- evidence_id: asa-strain
  kind: primary_source
  reference: PMID:30992471 https://pmc.ncbi.nlm.nih.gov/articles/PMC6468118/
  locator: Methods, yeast strains and culture conditions. Table 1, footnote.
  summary: EG110 derives from wild-type EG103 by replacement of SOD2 with TRP1. The
    study compared each strain with its own untreated control after 48 hours in ethanol
    medium. The treated cultures received 15 mM acetylsalicylic acid.
  accessed_at: '2026-12-31T21:59:23.101708Z'
  snapshot_sha256: b7f3814465d47abe705940ee75a3c76db1e4cd32e8e0c571ec32a3944f57b1fa
  support: supports
- evidence_id: asa-pcr
  kind: primary_source
  reference: PMID:30992471 https://pmc.ncbi.nlm.nih.gov/articles/PMC6468118/
  locator: Figure 4, white and grey bars, legend and Methods on quantitative PCR.
  summary: For CAT2, YAT2, CRC1, CIT2 and AGP2, the PCR panel shows lower RNA with
    aspirin in EG110 (P < 0.001 for each). The EG103 comparisons are nonsignificant.
    The authors used GLC7 and SMD2 for normalization and three biological replicates.
    The figure uses a log2 scale.
  accessed_at: '2026-12-31T21:59:23.101708Z'
  snapshot_sha256: b7f3814465d47abe705940ee75a3c76db1e4cd32e8e0c571ec32a3944f57b1fa
  support: supports
- evidence_id: asa-extract
  kind: primary_source
  reference: PMID:30992471 https://pmc.ncbi.nlm.nih.gov/articles/PMC6468118/
  locator: Methods, enzyme assays. Table 2, carnitine acetyltransferase row and notes
    b and e.
  summary: With aspirin, mean carnitine acetyltransferase activity fell from 0.20
    to 0.14 units per mg in EG110 (P < 0.01). The change from 0.29 to 0.28 in EG103
    was nonsignificant. The assay measured CoA acetylation in total extracts. It did
    not separate enzymes or organelles.
  accessed_at: '2026-12-31T21:59:23.101708Z'
  snapshot_sha256: b7f3814465d47abe705940ee75a3c76db1e4cd32e8e0c571ec32a3944f57b1fa
  support: supports
- evidence_id: asa-citrate
  kind: primary_source
  reference: PMID:30992471 https://pmc.ncbi.nlm.nih.gov/articles/PMC6468118/
  locator: Methods, enzyme assays. Table 2, citrate synthase row and notes b and f.
  summary: The authors assayed citrate synthase in a fraction depleted of mitochondria.
    Activity fell from 0.37 to 0.17 units per mg in EG110 (P < 0.05). The change from
    0.38 to 0.30 in EG103 was nonsignificant. This assay followed CoA release.
  accessed_at: '2026-12-31T21:59:23.101708Z'
  snapshot_sha256: b7f3814465d47abe705940ee75a3c76db1e4cd32e8e0c571ec32a3944f57b1fa
  support: supports
- evidence_id: asa-design
  kind: primary_source
  reference: DOI:10.1038/s41598-019-39489-4 https://ftp.ncbi.nlm.nih.gov/geo/series/GSE115nnn/GSE115660/matrix/GSE115660_series_matrix.txt.gz
  locator: GSE115660, lines 6, 32–33, 41, 53 and 69.
  summary: The matrix links to PMID:30992471. The twelve columns contain triplicates
    for treated EG110, untreated EG110, treated EG103 and untreated EG103 in that
    order. Subtracting the mean untreated log2 signal from the treated mean gives
    the change within each strain.
  accessed_at: '2026-12-31T21:59:23.101708Z'
  snapshot_sha256: 1dbe0b0c8f021315b5ce59f54efe250a068b6fcc8f7e949cfc6527e52cc12925
  support: context_only
- evidence_id: asa-cat2
  kind: primary_source
  reference: PMID:30992471 https://pmc.ncbi.nlm.nih.gov/articles/PMC6468118/
  locator: Table 1, CAT2 row, YML042W, probe 1774377_at and table footnote.
  summary: The microarray shows a 2.56-fold decrease in CAT2 RNA with aspirin in EG110
    (P < 0.001). In EG103 the reported fold change is 1.04 and nonsignificant. The
    table uses a minus sign for decreases. Its last column compares the untreated
    strains.
  accessed_at: '2026-12-31T21:59:23.101708Z'
  snapshot_sha256: b7f3814465d47abe705940ee75a3c76db1e4cd32e8e0c571ec32a3944f57b1fa
  support: supports
- evidence_id: asa-cat2-data
  kind: primary_source
  reference: DOI:10.1038/s41598-019-39489-4 https://ftp.ncbi.nlm.nih.gov/geo/series/GSE115nnn/GSE115660/matrix/GSE115660_series_matrix.txt.gz
  locator: GSE115660, line 5028, 1774377_at, GSM3186804–GSM3186815.
  summary: For CAT2, the mean log2 changes with treatment are −1.353 in EG110 and
    +0.058 in EG103. EG110 retains about 39% of its untreated signal. Comparing untreated
    cells instead gives a 1.92-fold lower signal in EG110 than in EG103. Table 1 reports
    a 1.72-fold decrease for that comparison.
  accessed_at: '2026-12-31T21:59:23.101708Z'
  snapshot_sha256: 1dbe0b0c8f021315b5ce59f54efe250a068b6fcc8f7e949cfc6527e52cc12925
  support: supports
- evidence_id: asa-yat2
  kind: primary_source
  reference: PMID:30992471 https://pmc.ncbi.nlm.nih.gov/articles/PMC6468118/
  locator: Table 1, YAT2 row, YER024W, probe 1771757_at and table footnote.
  summary: The microarray shows a 2.68-fold decrease in YAT2 RNA with aspirin in EG110
    (P < 0.001). In EG103 the reported fold change is 1.05 and nonsignificant. The
    table uses a minus sign for decreases. Its last column compares the untreated
    strains.
  accessed_at: '2026-12-31T21:59:23.101708Z'
  snapshot_sha256: b7f3814465d47abe705940ee75a3c76db1e4cd32e8e0c571ec32a3944f57b1fa
  support: supports
- evidence_id: asa-yat2-data
  kind: primary_source
  reference: DOI:10.1038/s41598-019-39489-4 https://ftp.ncbi.nlm.nih.gov/geo/series/GSE115nnn/GSE115660/matrix/GSE115660_series_matrix.txt.gz
  locator: GSE115660, line 2464, 1771757_at, GSM3186804–GSM3186815.
  summary: For YAT2, the mean log2 changes with treatment are −1.424 in EG110 and
    +0.070 in EG103. EG110 retains about 37% of its untreated signal. Comparing untreated
    cells instead gives a 3.18-fold lower signal in EG110 than in EG103. Table 1 reports
    a 2.69-fold decrease for that comparison.
  accessed_at: '2026-12-31T21:59:23.101708Z'
  snapshot_sha256: 1dbe0b0c8f021315b5ce59f54efe250a068b6fcc8f7e949cfc6527e52cc12925
  support: supports
- evidence_id: asa-crc1
  kind: primary_source
  reference: PMID:30992471 https://pmc.ncbi.nlm.nih.gov/articles/PMC6468118/
  locator: Table 1, CRC1 row, YOR100C, probe 1774778_at and table footnote.
  summary: The microarray shows a 4.52-fold decrease in CRC1 RNA with aspirin in EG110
    (P < 0.001). In EG103 the reported fold change is 1.04 and nonsignificant. The
    table uses a minus sign for decreases. Its last column compares the untreated
    strains.
  accessed_at: '2026-12-31T21:59:23.101708Z'
  snapshot_sha256: b7f3814465d47abe705940ee75a3c76db1e4cd32e8e0c571ec32a3944f57b1fa
  support: supports
- evidence_id: asa-crc1-data
  kind: primary_source
  reference: DOI:10.1038/s41598-019-39489-4 https://ftp.ncbi.nlm.nih.gov/geo/series/GSE115nnn/GSE115660/matrix/GSE115660_series_matrix.txt.gz
  locator: GSE115660, line 5423, 1774778_at, GSM3186804–GSM3186815.
  summary: For CRC1, the mean log2 changes with treatment are −2.177 in EG110 and
    +0.063 in EG103. EG110 retains about 22% of its untreated signal. Comparing untreated
    cells instead gives a 1.72-fold lower signal in EG110 than in EG103. Table 1 reports
    a 1.62-fold decrease for that comparison.
  accessed_at: '2026-12-31T21:59:23.101708Z'
  snapshot_sha256: 1dbe0b0c8f021315b5ce59f54efe250a068b6fcc8f7e949cfc6527e52cc12925
  support: supports
- evidence_id: asa-cit2
  kind: primary_source
  reference: PMID:30992471 https://pmc.ncbi.nlm.nih.gov/articles/PMC6468118/
  locator: Table 1, CIT2 row, YCR005C, probe 1773515_at and table footnote.
  summary: The microarray shows a 1.72-fold decrease in CIT2 RNA with aspirin in EG110
    (P < 0.001). In EG103 the reported fold change is 1.01 and nonsignificant. The
    table uses a minus sign for decreases. Its last column compares the untreated
    strains.
  accessed_at: '2026-12-31T21:59:23.101708Z'
  snapshot_sha256: b7f3814465d47abe705940ee75a3c76db1e4cd32e8e0c571ec32a3944f57b1fa
  support: supports
- evidence_id: asa-cit2-data
  kind: primary_source
  reference: DOI:10.1038/s41598-019-39489-4 https://ftp.ncbi.nlm.nih.gov/geo/series/GSE115nnn/GSE115660/matrix/GSE115660_series_matrix.txt.gz
  locator: GSE115660, line 4188, 1773515_at, GSM3186804–GSM3186815.
  summary: For CIT2, the mean log2 changes with treatment are −0.784 in EG110 and
    +0.018 in EG103. EG110 retains about 58% of its untreated signal. Comparing untreated
    cells instead gives a 1.09-fold lower signal in EG110 than in EG103. Table 1 reports
    a 1.23-fold decrease for that comparison.
  accessed_at: '2026-12-31T21:59:23.101708Z'
  snapshot_sha256: 1dbe0b0c8f021315b5ce59f54efe250a068b6fcc8f7e949cfc6527e52cc12925
  support: supports
- evidence_id: asa-agp2
  kind: primary_source
  reference: PMID:30992471 https://pmc.ncbi.nlm.nih.gov/articles/PMC6468118/
  locator: Table 1, AGP2 row, YBR132C, probe 1773859_at and table footnote.
  summary: The microarray shows a 1.91-fold decrease in AGP2 RNA with aspirin in EG110
    (P < 0.001). In EG103 the reported fold change is −1.01 and nonsignificant. The
    table uses a minus sign for decreases. Its last column compares the untreated
    strains.
  accessed_at: '2026-12-31T21:59:23.101708Z'
  snapshot_sha256: b7f3814465d47abe705940ee75a3c76db1e4cd32e8e0c571ec32a3944f57b1fa
  support: supports
- evidence_id: asa-agp2-data
  kind: primary_source
  reference: DOI:10.1038/s41598-019-39489-4 https://ftp.ncbi.nlm.nih.gov/geo/series/GSE115nnn/GSE115660/matrix/GSE115660_series_matrix.txt.gz
  locator: GSE115660, line 4525, 1773859_at, GSM3186804–GSM3186815.
  summary: For AGP2, the mean log2 changes with treatment are −0.934 in EG110 and
    −0.021 in EG103. EG110 retains about 52% of its untreated signal. Comparing untreated
    cells instead gives a 1.88-fold lower signal in EG110 than in EG103. Table 1 reports
    a 1.80-fold decrease for that comparison.
  accessed_at: '2026-12-31T21:59:23.101708Z'
  snapshot_sha256: 1dbe0b0c8f021315b5ce59f54efe250a068b6fcc8f7e949cfc6527e52cc12925
  support: supports
- evidence_id: shuttle-ims-design
  kind: primary_source
  reference: PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/
  locator: PMC12317151, Results Par16–Par17, Figures 1B–J and EV1, and Methods Par50.
  summary: In isolated yeast mitochondria, the authors compared APEX probes in the
    matrix and intermembrane space with a control lacking the probe. Split GFP and
    protease protection checked probe targeting. The authors captured labeled proteins
    before digestion. Inner membrane proteins can favor either probe.
  accessed_at: '2027-01-01T03:07:30.592738Z'
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
- evidence_id: shuttle-ims-stress
  kind: primary_source
  reference: PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/
  locator: PMC12317151, Results Par19, Figures 2E–F and EV3, and Discussion Par31.
  summary: The authors report that some matrix proteins accumulate in the intermembrane
    space when cells lack Atp6 or the ATP synthase assembly factor Atp23. They examined
    the import of ribosomal protein Mrp17 in detail. The probe comparisons alone do
    not demonstrate that carnitine shuttle proteins follow the same route.
  accessed_at: '2027-01-01T03:07:30.592738Z'
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
- evidence_id: shuttle-ims-key
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx
  locator: Dataset EV1, Description, rows 3–4, 12–14 and 18–29. See also PMC12317151,
    Methods Par54.
  summary: MR10 lacks ATP6 and is compared with MR6. The atp23 deletion has a separate
    WT comparison. Su9 marks the matrix probe, IMS the intermembrane space probe.
    The difference in mean log2 signal is reported in the order given on each sheet.
    The paper describes adjustment for multiple testing.
  accessed_at: '2027-01-01T03:07:30.592738Z'
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: supports
- evidence_id: shuttle-ims-direct
  kind: primary_source
  reference: PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/
  locator: Data availability, PRIDE PXD057245, txt.zip, txt/summary.txt, Experiment
    and Raw file, and txt/parameters.txt, Match between runs.
  summary: Series S1 compares atp23 with its wild type. S2 compares atp6 with its
    wild type. Each series has four runs per strain and probe condition. Matching
    was enabled. Counts of direct peptide identifications below use only the By MS/MS
    entries.
  accessed_at: '2027-01-01T03:07:30.592738Z'
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
- evidence_id: shuttle-ims-capture
  kind: primary_source
  reference: PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/
  locator: Results Par17, Methods Par50 and Par54, and PRIDE PXD057245, txt/parameters.txt.
  summary: The assay recovered proteins on streptavidin beads before digestion. A
    peptide can identify a captured protein without marking an exposed segment. The
    processed protein intensities used for comparisons are distinct from counts of
    runs with tandem spectra.
  accessed_at: '2027-01-01T03:07:30.592738Z'
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
- evidence_id: shuttle-ims-yat1
  kind: primary_source
  reference: PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/
  locator: PRIDE PXD057245, txt/proteinGroups.txt line 1650, id 1648. In txt/peptides.txt
    see IDs 6003, 14085, 23332, 25184, 26924 and 27489, Identification type columns.
  summary: Six unique peptides identify P80235. Wild-type intermembrane space runs
    yielded 1, 1, 1 and 2 direct assignments in S1 and 1, 1, 2 and 3 in S2. No wild-type
    matrix run had a direct assignment. One mock run, S2_WT_2, yielded residues 510–521.
    None of the 24 mutant runs had a direct Yat1 assignment.
  accessed_at: '2027-01-01T03:07:30.592738Z'
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
- evidence_id: shuttle-ims-yat1pep
  kind: primary_source
  reference: PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/
  locator: PRIDE PXD057245, txt/peptides.txt, group 1648, PEP, Start position, End
    position and Identification type. See IDs 14085, 23332, 26924 and 27489.
  summary: Restricting this comparison to peptides with a reported posterior error
    probability at most 0.01 retains Yat1 in six of eight wild-type intermembrane
    space runs and one mock run. The assignment at residues 23–30 in three probe runs
    has a probability of 0.027392 and falls outside this sensitivity check.
  accessed_at: '2027-01-01T03:07:30.592738Z'
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
- evidence_id: shuttle-ims-s288c
  kind: database
  reference: UniProtKB:P80235 https://rest.uniprot.org/uniprotkb/P80235.json
  locator: '#/sequence/value, residues 23–30, 38–54, 357–371, 413–427, 510–521 and
    631–637. Compare PRIDE PXD057245, peptide group 1648.'
  summary: All six assigned sequences match S288C Yat1. The peptide at residues 23–30
    contains Pro25. The two intervals with the strongest intermembrane space peptide
    scores, 38–54 and 357–371, are shared with the DL-1 sequence.
  accessed_at: '2027-01-01T03:07:30.592738Z'
  snapshot_sha256: 924a32a9bcec388131a16aae963be5384d238aef8b8c60f1395706e61903ffc4
  support: supports
- evidence_id: shuttle-ims-dl1
  kind: database
  reference: NCBIProtein:CAA52647.1 https://www.ncbi.nlm.nih.gov/protein/CAA52647.1
  locator: ORIGIN, residues 23–30 of the 688-residue DL-1 protein. Compare the six
    P80235 assignments in PXD057245, peptide group 1648.
  summary: DL-1 Yat1 has Thr25. Five of the six assigned Yat1 peptides occur in both
    reference proteins. The assignment spanning residue 25 is insufficient to establish
    the full sequence of the protein in either experimental background.
  accessed_at: '2027-01-01T03:07:30.592738Z'
  snapshot_sha256: 6efc19bec674b35cea2f81a1664345b3db7e10c3dbe10e416ba760120e163046
  support: supports
- evidence_id: shuttle-ims-yat1signal
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx
  locator: Dataset EV1, Normalized signal sum row 1113 (P80235, YAR035W), columns
    A–AZ. Compare the pairwise result sheets and Methods Par54.
  summary: Yat1 has numeric signals in three of four WT and two of four MR6 intermembrane
    space samples. The other conditions lack numeric values for this row. The pairwise
    sheets give no Yat1 comparison. Missing entries cannot establish a loss of protein
    in mutants.
  accessed_at: '2027-01-01T03:07:30.592738Z'
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: supports
- evidence_id: shuttle-ims-yat2
  kind: primary_source
  reference: PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/
  locator: PRIDE PXD057245, txt/proteinGroups.txt line 1170, id 1168. In txt/peptides.txt
    see IDs 4745, 16228, 19199, 21990, 26663 and 29791, Identification type and PEP.
  summary: Six unique peptides identify P40017. Wild-type intermembrane space runs
    yielded direct assignments in two of four S1 and three of four S2 samples. The
    same five samples retain evidence at a peptide posterior error probability cutoff
    of 0.01. Wild-type matrix and mock samples yielded no direct identification.
  accessed_at: '2027-01-01T03:07:30.592738Z'
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
- evidence_id: shuttle-ims-yat2mut
  kind: primary_source
  reference: PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/
  locator: PRIDE PXD057245, txt/peptides.txt, group 1168, IDs 16228, 21990 and 29791.
    See txt/summary.txt for S1_atp23 and S2_atp6.
  summary: A single Yat2 peptide, residues 793–806, accounts for the direct matrix
    identifications in one atp23 and two atp6 runs. That peptide also occurred in
    one atp6 intermembrane space run. Two other peptides accounted for two more intermembrane
    space detections in atp6 samples.
  accessed_at: '2027-01-01T03:07:30.592738Z'
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
- evidence_id: shuttle-ims-yat2seq
  kind: database
  reference: UniProtKB:P40017 https://rest.uniprot.org/uniprotkb/P40017.json
  locator: '#/sequence/value, residues 84–91, 110–118, 119–137, 138–147, 782–792 and
    793–806. Compare PRIDE PXD057245, group 1168.'
  summary: All six sequences match S288C Yat2. None occurs in S288C Cat2 or Yat1 even
    when leucine and isoleucine are treated as equivalent. Recovery of the segment
    near the C terminus does not establish the orientation of that end.
  accessed_at: '2027-01-01T03:07:30.592738Z'
  snapshot_sha256: c51011f37bd928b4b23025451ba4c5520229e3e5f50aa684825db9eeaa595839
  support: supports
- evidence_id: shuttle-ims-yat2signal
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx
  locator: Dataset EV1, Normalized signal sum row 797 (P40017, YER024W), columns A–AZ.
    Compare the pairwise result sheets and Methods Par54.
  summary: Yat2 has numeric signals in two of four wild-type intermembrane space samples
    in each series and no other samples. There is no Yat2 pairwise estimate. Direct
    identifications in mutant samples did not yield a quantitative comparison.
  accessed_at: '2027-01-01T03:07:30.592738Z'
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: supports
- evidence_id: shuttle-ims-mdm
  kind: primary_source
  reference: PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/
  locator: PRIDE PXD057245, txt/proteinGroups.txt line 419 (P18409), txt/peptides.txt,
    unique Mdm10 peptides, Identification type columns.
  summary: All eight wild-type intermembrane space runs yielded direct Mdm10 identifications.
    None of the eight wild-type matrix or eight mock samples did. Thus an established
    outer membrane protein can give a pattern like that of Yat1.
  accessed_at: '2027-01-01T03:07:30.592738Z'
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
- evidence_id: shuttle-ims-por
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx
  locator: Dataset EV1, Normalized signal sum row 72 (P04840), MR6 IMS - MR6 Su9 row
    451 and MR6 Matrix - MR6 mock row 409, A–G.
  summary: For Por1 the intermembrane space minus matrix log2 difference was 1.51.
    The matrix minus mock estimate was −0.03. This outer membrane channel favors the
    intermembrane space probe even though the matrix preparation also contains Por1.
  accessed_at: '2027-01-01T03:07:30.592738Z'
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: supports
- evidence_id: shuttle-ims-crc
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx
  locator: Dataset EV1, Normalized signal sum row 1394 (Q12289), MR6 IMS - MR6 Su9
    row 428 and MR6 Matrix - MR6 mock row 393, A–G.
  summary: Crc1 favored the intermembrane space probe over the matrix probe in MR6
    by 2.72 log2 units. Matrix minus mock was −0.40 with an adjusted P value of 0.53.
    Both inner membrane Crc1 and outer membrane Por1 favor the same probe.
  accessed_at: '2027-01-01T03:07:30.592738Z'
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: supports
- evidence_id: shuttle-ims-crcmut
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx
  locator: Dataset EV1, MR10 IMS - MR6 IMS row 128, MR10 mock - MR6 mock row 10, atp23
    IMS - WT IMS row 336 and atp23 mock - WT mock row 26.
  summary: Without Atp6, Crc1 signals fell by 4.00 log2 units in intermembrane space
    samples and 4.02 in mock samples. Without Atp23, the decreases were 1.64 and 2.11.
    The parallel changes in controls preclude a simple interpretation as movement
    away from the probe.
  accessed_at: '2027-01-01T03:07:30.592738Z'
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: supports
- evidence_id: shuttle-ims-cat
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx
  locator: Dataset EV1, Normalized signal sum row 504 (P32796), MR6 IMS - MR6 Su9
    row 42 and MR6 Matrix - MR6 mock row 37. Compare Pda1 in rows 270 and 73 of those
    contrast sheets.
  summary: In MR6, Cat2 favored the matrix probe over the intermembrane space probe
    by 5.00 log2 units and over mock by 5.48. The corresponding Pda1 differences were
    4.54 and 6.20. These measurements support proximity to the matrix without distinguishing
    soluble from membrane-bound Cat2.
  accessed_at: '2027-01-01T03:07:30.592738Z'
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: supports
- evidence_id: shuttle-ims-catmut
  kind: primary_source
  reference: DOI:10.1038/s44318-025-00486-1 https://pmc-oa-opendata.s3.amazonaws.com/PMC12317151.1/44318_2025_486_MOESM3_ESM.xlsx
  locator: Dataset EV1, MR10 IMS - MR6 IMS row 118, MR10 Matrix - MR6 Matrix row 65,
    atp23 IMS - WT IMS row 95 and atp23 Matrix - WT Matrix row 607.
  summary: Cat2 intermembrane space signals rose by 2.43 and 2.44 log2 units without
    Atp6 and Atp23, respectively. Matrix changes were −1.47 and +0.11. The latter
    comparison had an adjusted P value of 0.76. Increased intermembrane space recovery
    need not imply a corresponding loss from the matrix.
  accessed_at: '2027-01-01T03:07:30.592738Z'
  snapshot_sha256: 25a5c005af2de355fe4fc23d41cac92dae9e2acbc5542e8325e55417f62db8d8
  support: supports
- evidence_id: shuttle-ims-catpep
  kind: primary_source
  reference: PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/
  locator: PRIDE PXD057245, txt/proteinGroups.txt line 747 (P32796), txt/peptides.txt
    group 745 and txt/summary.txt.
  summary: All 59 unique Cat2 peptides mapped to P32796. Each wild-type matrix run
    yielded 30–45 direct peptide identifications. The intermembrane space runs yielded
    3–19 in wild type, 26–33 without Atp23 and 21–26 without Atp6. Some mock samples
    also contained Cat2.
  accessed_at: '2027-01-01T03:07:30.592738Z'
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
- evidence_id: shuttle-ims-proteinGroups
  kind: primary_source
  reference: PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245
  locator: txt.zip, txt/proteinGroups.txt lines 154, 396, 419, 747, 1170, 1650 and
    2075. See Protein IDs, Unique peptides and Peptide IDs.
  summary: The seven groups identify Por1, Pda1, Mdm10, Cat2, Yat2, Yat1 and Crc1.
    Each group contains one accession. Coverage was 10.8% for Yat1 and 7.7% for Yat2.
    These percentages describe the combined search.
  accessed_at: '2027-01-01T03:07:30.592738Z'
  snapshot_sha256: c7259cf8cba97866fe0c0514c9d0f6a174025360a40b274a73879cf21b015c75
  support: supports
- evidence_id: shuttle-ims-peptides
  kind: primary_source
  reference: PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245
  locator: txt.zip, txt/peptides.txt, groups 152, 394, 417, 745, 1168, 1648 and 2073.
    See Sequence, Start position, End position, PEP and Identification type.
  summary: All 215 assigned peptide intervals matched the corresponding reviewed sequences.
    I checked which runs had direct spectra and repeated the Yat1 and Yat2 counts
    after restricting to peptides with posterior error probability at most 0.01. I
    used the peptide value across runs. It is not an individual spectrum score.
  accessed_at: '2027-01-01T03:07:30.592738Z'
  snapshot_sha256: 1c9a90530e0e5352da4f976f4a7ed9936eb3aa89f25c41e8ec58baa03fbf5d21
  support: supports
- evidence_id: shuttle-ims-summary
  kind: primary_source
  reference: PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245
  locator: txt.zip, txt/summary.txt, lines 2–49, Raw file and Experiment. Wild-type
    samples occupy lines 14–25 and 38–49.
  summary: Each of the two series has its own wild type. Each background has four
    matrix, four intermembrane space and four no-probe runs. Counts across the two
    series preserve that distinction.
  accessed_at: '2027-01-01T03:07:30.592738Z'
  snapshot_sha256: 2f4eb5f748b158348196b530f6040a9ac4148a45b470cfbb80cef933fbff1563
  support: supports
- evidence_id: shuttle-ims-parameters
  kind: primary_source
  reference: PRIDE:PXD057245 https://www.ebi.ac.uk/pride/archive/projects/PXD057245
  locator: txt.zip, txt/parameters.txt, Match between runs.
  summary: Matching was enabled. A transferred match can produce evidence in another
    run without a new tandem spectrum. I counted only direct identifications and evaluated
    quantitative intensity values separately.
  accessed_at: '2027-01-01T03:07:30.592738Z'
  snapshot_sha256: 2af280327bf287109488cd2ea531b62e0e13d55b996175c0cc92bf71a6143b0f
  support: supports
- evidence_id: cat2-termini-identity
  kind: database
  reference: UniProtKB:P32796 https://rest.uniprot.org/uniprotkb/P32796.json
  locator: genes, SGD cross-reference 18, sequence.value and VSP_018690
  summary: P32796 links YML042W to SGD:S000004506. The 670-residue sequence begins
    with Met1 and has its next methionine at 23. P32796-2 lacks residues 1–22. The
    mitochondrial chain start is unspecified. The final six residues are KRKAKL.
  accessed_at: '2027-01-01T05:54:54.906783Z'
  snapshot_sha256: 717133392614b96c97f4865e363465aeec8ca1c60da21a65ef63b7222135a7e6
  support: supports
- evidence_id: cat2-termini-trunc
  kind: primary_source
  reference: PMID:7628448 https://www.embopress.org/doi/pdf/10.1002/j.1460-2075.1995.tb07353.x
  locator: Elgersma et al., p. 3474, Results before Table II discussion. See also
    p. 3477, Discussion on the second methionine
  summary: The 66-base deletion places the second in-frame AUG at the beginning of
    the coding sequence. The paper calls this methionine residue 24. The deletion
    removes 22 codons, which places the next residue at position 23 in the current
    sequence.
  accessed_at: '2027-01-01T05:54:54.906783Z'
  snapshot_sha256: e836da6e3b34f6b031da646831a6dcf8ef68edabdf94045f6eadfb3f0082767b
  support: supports
- evidence_id: cat2-termini-design
  kind: primary_source
  reference: PMID:7628448 https://www.embopress.org/doi/pdf/10.1002/j.1460-2075.1995.tb07353.x
  locator: Results, pp. 3473–3475, Table I and Figures 2 and 3
  summary: In oleate-grown Δycat cells, all four constructs used the CTA1 promoter.
    The gradient separates the peroxisomal 3-HAD marker from mitochondrial succinate
    dehydrogenase. The bars report the distribution of transferase activity. The caption
    gives the fraction of activity recovered with organelles.
  accessed_at: '2027-01-01T05:54:54.906783Z'
  snapshot_sha256: e836da6e3b34f6b031da646831a6dcf8ef68edabdf94045f6eadfb3f0082767b
  support: supports
- evidence_id: cat2-termini-intact
  kind: primary_source
  reference: PMID:7628448 https://www.embopress.org/doi/pdf/10.1002/j.1460-2075.1995.tb07353.x
  locator: Table I, CTA1-CAT-WT. Figure 3B and caption, p. 3475
  summary: With the full coding sequence, total activity was 1,280 nmol/min/mg. The
    organellar fraction contained 90% of activity. The highest bar is in fraction
    15 with the mitochondrial marker. The same coding sequence under a different promoter
    need not give this distribution.
  accessed_at: '2027-01-01T05:54:54.906783Z'
  snapshot_sha256: e836da6e3b34f6b031da646831a6dcf8ef68edabdf94045f6eadfb3f0082767b
  support: supports
- evidence_id: cat2-termini-dc
  kind: primary_source
  reference: PMID:7628448 https://www.embopress.org/doi/pdf/10.1002/j.1460-2075.1995.tb07353.x
  locator: Table I, CTA1-CAT-ΔC. Figure 3A and caption. Results, p. 3474, column 1
  summary: Deleting the terminal AKL exposed Lys–Arg–Lys. Total activity was 1,150
    nmol/min/mg. The organellar fraction contained 90% of activity. The highest bar
    is in fraction 16, in the mitochondrial peak.
  accessed_at: '2027-01-01T05:54:54.906783Z'
  snapshot_sha256: e836da6e3b34f6b031da646831a6dcf8ef68edabdf94045f6eadfb3f0082767b
  support: supports
- evidence_id: cat2-termini-dn
  kind: primary_source
  reference: PMID:7628448 https://www.embopress.org/doi/pdf/10.1002/j.1460-2075.1995.tb07353.x
  locator: Table I, CTA1-ΔN-CAT. Figure 3C and caption. Results, p. 3474, column 1
  summary: The N-terminal deletion retained AKL. Total activity was 3,910 nmol/min/mg.
    The organellar fraction contained 70% of activity. The principal peak in fractions
    5–6 followed the peroxisomal marker.
  accessed_at: '2027-01-01T05:54:54.906783Z'
  snapshot_sha256: e836da6e3b34f6b031da646831a6dcf8ef68edabdf94045f6eadfb3f0082767b
  support: supports
- evidence_id: cat2-termini-both
  kind: primary_source
  reference: PMID:7628448 https://www.embopress.org/doi/pdf/10.1002/j.1460-2075.1995.tb07353.x
  locator: Table I, CTA1-ΔN-CAT-ΔC. Table II, Δycat. Figure 3D and caption
  summary: The double deletion retained 3,350 nmol/min/mg. In Figure 3D the activity
    peaked near fraction 5, and the organellar fraction contained 60% of total activity.
    Table II gives a range of 40–60% for the same construct in the deletion background.
  accessed_at: '2027-01-01T05:54:54.906783Z'
  snapshot_sha256: e836da6e3b34f6b031da646831a6dcf8ef68edabdf94045f6eadfb3f0082767b
  support: supports
- evidence_id: cat2-termini-mass
  kind: primary_source
  reference: PMID:8420957 https://web.archive.org/web/20200324232312id_/https://www.jbc.org/content/268/3/1824.full.pdf
  locator: Kispál et al., p. 1828, Discussion comparing the open reading frame and
    the isolated enzyme
  summary: The predicted mass was 77.3 kDa and the isolated protein migrated at about
    65 kDa. The authors proposed processing and explicitly cautioned that mobility
    could not locate the mature N terminus.
  accessed_at: '2027-01-01T05:54:54.906783Z'
  snapshot_sha256: 56debb0a3166ceab27e0764cbe945377b5ee2de222ee18e6fd799f22acf235f1
  support: supports
- evidence_id: cat2-termini-ends
  kind: primary_source
  reference: DOI:10.1016/j.cell.2009.07.045 https://ars.els-cdn.com/content/image/1-s2.0-S0092867409010320-mmc2.xls
  locator: Table S1, YML042W, rows 1136–1139, Start, End, Times identified, Mascot
    Score, Threshold, Enzyme and Exp. run
  summary: In YPH499 mitochondria the Lys13 and Met23 peptides were each identified
    once. The Lys13 score equaled the listed threshold of 23. The Met23 score was
    52 against 26. The V8 peptide spanning Ser31–Glu45 had four identifications in
    preparation 2 and one in preparation 5.
  accessed_at: '2027-01-01T05:54:54.906783Z'
  snapshot_sha256: c9c13538c0e3ca2d26ad1fe10d33019113abc0ab2989add920eb3aee60d61386
  support: supports
- evidence_id: cat2-termini-list
  kind: primary_source
  reference: PMID:19837041 https://ars.els-cdn.com/content/image/1-s2.0-S0092867409010320-mmc4.xls
  locator: Table S3, row 377, YML042W. Supplemental Experimental Procedures, Data
    Processing, p. 10
  summary: The master table retains Ser31 for Cat2 and lists positions 17 and 22 as
    predictions. It assigns Cat2 to the inner membrane but provides no test of attachment.
    Five identifications fall short of the separate ten-identification reference criterion.
  accessed_at: '2027-01-01T05:54:54.906783Z'
  snapshot_sha256: 468b4baefba508e15aea4a772e23f8848c033a8d47ea52446bdf5c3d1695c0f9
  support: supports
- evidence_id: cat2-termini-bounds
  kind: database
  reference: UniProtKB:P32796 https://rest.uniprot.org/uniprotkb/P32796.json
  locator: sequence.value, residues 8–45. Compare Table S1 of Vögtle et al. and PRIDE
    PXD057245
  summary: Residues 8–20 precede Met23. The peptide spanning 22–34 contains Ala22
    and crosses both Met23 and Ser31. It cannot derive from either a chain starting
    at Met23 or one starting at Ser31. A peptide beginning at Ser31 cannot identify
    the original translation start.
  accessed_at: '2027-01-01T05:54:54.906783Z'
  snapshot_sha256: 717133392614b96c97f4865e363465aeec8ca1c60da21a65ef63b7222135a7e6
  support: supports
- evidence_id: cat2-termini-partner
  kind: primary_source
  reference: DOI:10.1016/j.cell.2009.07.045 https://ars.els-cdn.com/content/image/1-s2.0-S0092867409010320-mmc2.xls
  locator: Table S1, YLL041C, rows 1024–1033. Compare Table S3, rows 340–345
  summary: The two most frequent Sdh2 N termini were Ala20 and Met19 with 83 and 51
    identifications. Both exclude Lys17. A separate peptide covering residues 2–7
    occurs three times. It cannot establish which N terminus belonged to the cross-linked
    molecule.
  accessed_at: '2027-01-01T05:54:54.906783Z'
  snapshot_sha256: c9c13538c0e3ca2d26ad1fe10d33019113abc0ab2989add920eb3aee60d61386
  support: supports
- evidence_id: cat2-termini-pair
  kind: primary_source
  reference: DOI:10.1074/mcp.RA120.002028 https://pmc-oa-opendata.s3.amazonaws.com/PMC7338081.1/159397_1_supp_517733_q93g1m.zip
  locator: Supplemental Table 3, B_Glycerol_qual_filtered, rows 14427 and 14451, scans
    3354 and 3465. B2_Pivot_Gly_filtered, row 464
  summary: Both spectra pair Cat2 Lys70 with Lys17 at the beginning of the Sdh2 peptide
    spanning residues 17–32. This Sdh2 molecule retained a residue missing from chains
    beginning at Met19 or Ala20. The cross-link alone cannot assign the processing
    state of Cat2.
  accessed_at: '2027-01-01T05:54:54.906783Z'
  snapshot_sha256: c908dcdd5d57a775cc8e3818f74f15e7aef32eb3f8f3f7ccc7355dcbaf641ada
  support: supports
- evidence_id: cat2-termini-count
  kind: primary_source
  reference: PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/
  locator: PRIDE PXD057245, txt/evidence.txt, Peptide ID, Experiment, MS/MS count
    and Type. Compare txt/peptides.txt group 745, especially ID 10040 in S2_atp6_IMS_3
  summary: Requiring at least one recorded spectrum per peptide and run removes 18
    Cat2 assignments flagged By MS/MS in the peptide summary. In the atp6 intermembrane
    space runs this gives 23, 21, 25 and 25 distinct sequences. ID 10040 has a match
    entry with zero spectra in run 3.
  accessed_at: '2027-01-01T05:54:54.906783Z'
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
- evidence_id: cat2-termini-normal
  kind: primary_source
  reference: PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/
  locator: PXD057245, txt/evidence.txt, Cat2 group 745, S1_WT_MATRIX and S2_WT_MATRIX.
    Compare sequence positions in txt/peptides.txt
  summary: With a positive MS/MS count the four wild-type matrix runs yielded 31,
    30, 32 and 38 Cat2 sequences in S1 and 40, 40, 45 and 43 in S2. Every sequence
    begins at residue 35 or later. These runs cannot distinguish retention of the
    targeting segment.
  accessed_at: '2027-01-01T05:54:54.906783Z'
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
- evidence_id: cat2-termini-early
  kind: primary_source
  reference: PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/
  locator: PXD057245, txt/evidence.txt ID 483400 and txt/peptides.txt ID 26119. S1_atp23_IMS_4,
    scan 29497
  summary: One spectrum assigned Cat2 residues 8–20 in an atp23 intermembrane space
    sample. The posterior error probability was 0.0054823. This segment is upstream
    of the alternative start. Protein capture preceded digestion, so the peptide does
    not locate the probe label.
  accessed_at: '2027-01-01T05:54:54.906783Z'
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
- evidence_id: cat2-termini-span
  kind: primary_source
  reference: PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/
  locator: PXD057245, txt/evidence.txt ID 26741 and txt/peptides.txt ID 1402. S2_atp6_IMS_2,
    scan 14486
  summary: One spectrum assigned residues 22–34 to Cat2 in an atp6 intermembrane space
    sample. Its posterior error probability was 0.044029. Requiring a value at most
    0.01 removes this assignment. The result is tentative evidence of retention across
    both proposed boundaries.
  accessed_at: '2027-01-01T05:54:54.906783Z'
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
- evidence_id: cat2-termini-filter
  kind: primary_source
  reference: PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/
  locator: PRIDE PXD057245, txt/parameters.txt lines 28 and 39. Compare txt/evidence.txt,
    Type, MS/MS count and PEP with txt/peptides.txt, Identification type and PEP
  summary: The search enabled matching between runs and second peptides. For a sensitivity
    check, I counted a run only when at least one evidence row had a positive MS/MS
    count and a posterior error probability at most 0.01. I then checked the effect
    of excluding MULTI-SECPEP rows. These are additional filters.
  accessed_at: '2027-01-01T05:54:54.906783Z'
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
- evidence_id: cat2-termini-yat1
  kind: primary_source
  reference: PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/
  locator: PXD057245, txt/evidence.txt, Yat1 group 1648, especially IDs 500019–500024
    and 431928. Compare txt/peptides.txt ID 26924
  summary: Five of eight wild-type intermembrane space runs and one mock retain Yat1
    under the individual evidence filter. The peptide-level filter retains six probe
    runs. For peptide 26924, the summary probability is below 0.000001, but the only
    assignment in S1_WT_IMS_2 has probability 0.010016.
  accessed_at: '2027-01-01T05:54:54.906783Z'
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
- evidence_id: cat2-termini-allele
  kind: primary_source
  reference: PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/
  locator: PXD057245, txt/evidence.txt IDs 510260–510263, peptide 27489. S1_WT_IMS_3
    and 4 and S2_WT_IMS_2 and 3
  summary: The Yat1 peptide VEPLQDER has three spectrum assignments with probabilities
    0.027392, 0.041425 and 0.028923. A fourth entry is a match without a spectrum.
    None passes the individual 0.01 filter, so this comparison cannot securely distinguish
    the reference from the alternative DL1 sequence.
  accessed_at: '2027-01-01T05:54:54.906783Z'
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
- evidence_id: cat2-termini-yat2
  kind: primary_source
  reference: PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/
  locator: PXD057245, txt/evidence.txt, Yat2 group 1168, especially ID 494429 in S2_WT_IMS_1,
    and IDs 358354–358360
  summary: Five wild-type intermembrane space samples retain Yat2 at the individual
    0.01 cutoff. Four remain when second peptide assignments are excluded. The fifth
    relies on scan 9929 with type MULTI-SECPEP and probability 0.0034751.
  accessed_at: '2027-01-01T05:54:54.906783Z'
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
- evidence_id: cat2-termini-mut
  kind: primary_source
  reference: PMID:40524011 https://pubmed.ncbi.nlm.nih.gov/40524011/
  locator: PXD057245, txt/evidence.txt IDs 553709–553713. Compare txt/peptides.txt
    ID 29791, Yat2 residues 793–806
  summary: The probability of 0.00038641 belongs to an atp6 intermembrane space run.
    The three mutant matrix spectra for the same peptide are MULTI-SECPEP assignments
    with probabilities 0.033159, 0.031267 and 0.070252. The additional matrix match
    has zero spectra. No mutant matrix assignment passes the individual 0.01 cutoff.
  accessed_at: '2027-01-01T05:54:54.906783Z'
  snapshot_sha256: 7ad3e924ff20dadef9f66abc3e599451733dc7fafb62045472dbf6468fdf7a62
  support: supports
- evidence_id: cat2-termini-mito-methods
  kind: primary_source
  reference: PMID:19837041 https://ars.els-cdn.com/content/image/1-s2.0-S0092867409010320-mmc1.pdf
  locator: Supplemental Experimental Procedures, mmc1.pdf, mitochondrial preparations
    and N-terminal peptide selection.
  summary: The study used six YPH499 mitochondrial preparations. The more stringent
    reference set required at least ten identifications. This distinction matters
    for the five observations of the Ser31 peptide.
  accessed_at: '2027-01-01T05:54:54.906783Z'
  snapshot_sha256: dff9212d3bce3ee1bd65a36f44c0909601d573c53d78774e9318974dfc05a851
  support: context_only
- evidence_id: cat2-termini-pride-evidence
  kind: primary_source
  reference: PRIDE:PXD057245 https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/05/PXD057245/txt.zip
  locator: txt.zip, bytes 581131674 through 634561722 inclusive. The snapshot digest
    covers the compressed txt/evidence.txt member with its local header. The extracted
    member has SHA-256 384c00e5924a36328cb77ad4dfd2d72be5f579ea1efe6cb75bd067b7fd2ca68f
    and CRC32 dd9638cf.
  summary: The table has 569,519 evidence rows. I reconciled the evidence identifiers,
    experiment names and raw files for 71 Cat2, Yat1 and Yat2 peptides. The individual
    rows distinguish spectra, secondary assignments and matches without a counted
    spectrum.
  accessed_at: '2027-01-01T05:54:54.906783Z'
  snapshot_sha256: 128af2af91346a64aacc1b8d97f94a4f859069fdfed8cb68440a2dda2a009113
  support: context_only
- evidence_id: pex14-cit2-id
  kind: database
  reference: UniProtKB:P53112 https://www.uniprot.org/uniprotkb/P53112/entry
  locator: '#/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/27 and #/sequence.'
  summary: The reviewed S288C protein at YGL153W links to SGD S000003121. Its 341
    residues include serines at positions 266 and 268.
  accessed_at: '2027-01-01T07:41:12.396672Z'
  snapshot_sha256: a05bf960ad8fbe19ca2119cdc3bbeb534358a8c44214cb70abed766e805aa4ce
  support: supports
- evidence_id: pex14-cit2-mem
  kind: database
  reference: UniProtKB:P53112 https://www.uniprot.org/uniprotkb/P53112/entry
  locator: '#/comments/3/subcellularLocations/0 and #/comments/7, caution.'
  summary: The entry places Pex14 at the peroxisomal membrane and flags the change
    from a peripheral to an integral membrane interpretation. Both interpretations
    agree on the membrane.
  accessed_at: '2027-01-01T07:41:12.396672Z'
  snapshot_sha256: a05bf960ad8fbe19ca2119cdc3bbeb534358a8c44214cb70abed766e805aa4ce
  support: supports
- evidence_id: pex14-cit2-early
  kind: primary_source
  reference: PMID:9094717 https://pubmed.ncbi.nlm.nih.gov/9094717/
  locator: /resultList/result/0/abstractText, membrane localization and import receptors.
  summary: The study places yeast Pex14 at the peroxisomal membrane and reports interactions
    with both import receptors. Its description of outer-face attachment predates
    the later structural work.
  accessed_at: '2027-01-01T07:41:12.396672Z'
  snapshot_sha256: d2c29f613b02740e7895ecaf144769f32e050203bd923837c0d9df2f11152fef
  support: supports
- evidence_id: pex14-cit2-dock
  kind: primary_source
  reference: PMID:33323485 https://pubmed.ncbi.nlm.nih.gov/33323485/
  locator: /resultList/result/0/abstractText, membrane association and subunit composition.
  summary: The authors describe a yeast receptor docking complex in a lipid bilayer
    with three copies of Pex14 and one of Pex17. This preparation does not identify
    a pathway for acetylcarnitine.
  accessed_at: '2027-01-01T07:41:12.396672Z'
  snapshot_sha256: f898fc2d88c56d4895282fa0da16dc0b0a21604e351def2c7de1fb8cd95760ba
  support: supports
- evidence_id: pex14-cit2-allele
  kind: primary_source
  reference: PMID:33042991 https://pmc.ncbi.nlm.nih.gov/articles/PMC7522779/
  locator: Materials and Methods, yeast strains and genomic manipulations. Table S1,
    SC468 and SC502–SC504.
  summary: The authors tagged Pex14 at its C terminus with a TEV cleavage site and
    protein A. Table S1 lists GFP-Cit2 strains carrying the deletion and the tagged
    wild-type, S266A and S266D alleles, respectively.
  accessed_at: '2027-01-01T07:41:12.396672Z'
  snapshot_sha256: 78c7be8a162d5a6467b3e420f11620422de8c368e3c37f5ac21d01bc0b8bba8c
  support: supports
- evidence_id: pex14-cit2-sites
  kind: primary_source
  reference: PMID:33042991 https://pmc.ncbi.nlm.nih.gov/articles/PMC7522779/
  locator: Table 1, S266. Table S4, Pex14p in vivo Phosphosites, rows 33–49 and 95,
    columns B–I.
  summary: Five trypsin and twelve Asp-N entries assign a single phosphate to Ser266.
    The modified sequences map to P53112. A separate Asp-N entry assigns phosphate
    to both Ser266 and Ser268. These entries do not measure the fraction of Pex14
    phosphorylated in a cell.
  accessed_at: '2027-01-01T07:41:12.396672Z'
  snapshot_sha256: 78c7be8a162d5a6467b3e420f11620422de8c368e3c37f5ac21d01bc0b8bba8c
  support: supports
- evidence_id: pex14-cit2-screen
  kind: primary_source
  reference: PMID:33042991 https://pmc.ncbi.nlm.nih.gov/articles/PMC7522779/
  locator: Results, Figure 5A–C and accompanying screen of 23 proteins. See Figure
    S4.
  summary: The authors examined N-terminal GFP fusions under the constitutive SpNOP1
    promoter in glucose. They compared wild-type Pex14 with S266A and S266D using
    Pex3 fused to mCherry as a peroxisomal marker.
  accessed_at: '2027-01-01T07:41:12.396672Z'
  snapshot_sha256: 78c7be8a162d5a6467b3e420f11620422de8c368e3c37f5ac21d01bc0b8bba8c
  support: supports
- evidence_id: pex14-cit2-cat
  kind: primary_source
  reference: PMID:33042991 https://pmc.ncbi.nlm.nih.gov/articles/PMC7522779/
  locator: Figure S4, Image_4.pdf, upper left group, Cat2p, Pex3p and Merge columns,
    all three rows.
  summary: GFP-Cat2 puncta overlap the Pex3 marker in each of the wild-type, S266A
    and S266D panels. The images do not quantify the fraction of Cat2 imported or
    the distribution of untagged Cat2.
  accessed_at: '2027-01-01T07:41:12.396672Z'
  snapshot_sha256: 78c7be8a162d5a6467b3e420f11620422de8c368e3c37f5ac21d01bc0b8bba8c
  support: supports
- evidence_id: pex14-cit2-glucose
  kind: primary_source
  reference: PMID:33042991 https://pmc.ncbi.nlm.nih.gov/articles/PMC7522779/
  locator: Figure 5C, GFP-Cit2p, Pex3p-mCherry and merged images. Compare Figure 5A
    and B.
  summary: GFP-Cit2 puncta coincide with the red peroxisome marker. More diffuse signal
    is visible with S266D. In the Aat2 comparison both substitutions increased the
    diffuse signal. The Mdh3 pattern changed little.
  accessed_at: '2027-01-01T07:41:12.396672Z'
  snapshot_sha256: 78c7be8a162d5a6467b3e420f11620422de8c368e3c37f5ac21d01bc0b8bba8c
  support: supports
- evidence_id: pex14-cit2-oleate
  kind: primary_source
  reference: PMID:33042991 https://pmc.ncbi.nlm.nih.gov/articles/PMC7522779/
  locator: Figure 5D and E, native-promoter GFP-Cit2p, 16 h after transfer to oleic
    acid.
  summary: Puncta persist with S266D alongside a stronger diffuse signal. The deletion
    control shows diffuse GFP. Cytosolic fluorescence was higher with S266D than with
    wild type or S266A. The comparison between wild type and S266A gave P = 0.886.
  accessed_at: '2027-01-01T07:41:12.396672Z'
  snapshot_sha256: 78c7be8a162d5a6467b3e420f11620422de8c368e3c37f5ac21d01bc0b8bba8c
  support: supports
- evidence_id: pex14-cit2-cells
  kind: primary_source
  reference: PMID:33042991 https://pmc.ncbi.nlm.nih.gov/articles/PMC7522779/
  locator: Materials and Methods, cytosolic fluorescence quantification. Figure 5E,
    cell counts and comparisons.
  summary: The authors used a low quantile of cellular intensity to estimate cytosolic
    GFP. They scored 73 wild-type, 69 S266A and 174 S266D cells. The two comparisons
    with S266D gave P = 1.75 × 10⁻³⁹ and 1.33 × 10⁻¹⁹. Cell counts do not specify
    independent culture counts.
  accessed_at: '2027-01-01T07:41:12.396672Z'
  snapshot_sha256: 78c7be8a162d5a6467b3e420f11620422de8c368e3c37f5ac21d01bc0b8bba8c
  support: supports
- evidence_id: pex14-cit2-pellet
  kind: primary_source
  reference: PMID:33042991 https://pmc.ncbi.nlm.nih.gov/articles/PMC7522779/
  locator: Figure 5F, GFP-Cit2p row, organellar pellet lanes 3, 6, 9 and 12 and matching
    postnuclear inputs.
  summary: The GFP-Cit2 pellet signals relative to their own postnuclear inputs were
    0.46 for wild type, 0.00 for the deletion, 0.44 for S266A and 0.03 for S266D.
    These are relative band intensities. The measured fractions need not sum to one.
  accessed_at: '2027-01-01T07:41:12.396672Z'
  snapshot_sha256: 78c7be8a162d5a6467b3e420f11620422de8c368e3c37f5ac21d01bc0b8bba8c
  support: supports
- evidence_id: pex14-cit2-supernatant
  kind: primary_source
  reference: PMID:33042991 https://pmc.ncbi.nlm.nih.gov/articles/PMC7522779/
  locator: Figure 5F, GFP-Cit2p row, lanes 1–12. Compare Pgk1p and Por1p.
  summary: The cytosolic supernatant retained GFP-Cit2 in all four backgrounds. Relative
    signals were 0.68 in wild type, 0.61 in the deletion, 0.44 in S266A and 0.62 in
    S266D. The S266D pellet lost signal without an increase over wild type in the
    normalized supernatant band.
  accessed_at: '2027-01-01T07:41:12.396672Z'
  snapshot_sha256: 78c7be8a162d5a6467b3e420f11620422de8c368e3c37f5ac21d01bc0b8bba8c
  support: supports
- evidence_id: pex14-cit2-control
  kind: primary_source
  reference: PMID:33042991 https://pmc.ncbi.nlm.nih.gov/articles/PMC7522779/
  locator: Figure 5F, Cta1p row and Figure S5A–C, Image_5.pdf, expression and Mdh3
    controls.
  summary: Cta1 gave a relative pellet signal of 0.76 with S266D and 0.01 in the deletion.
    Whole-cell blots detected both tagged proteins in the S266D strain. The Mdh3 reporter
    showed no significant cytosolic shift between wild type and S266D (P = 0.192).
  accessed_at: '2027-01-01T07:41:12.396672Z'
  snapshot_sha256: 78c7be8a162d5a6467b3e420f11620422de8c368e3c37f5ac21d01bc0b8bba8c
  support: supports
- evidence_id: pex14-cit2-growth
  kind: primary_source
  reference: PMID:33042991 https://pmc.ncbi.nlm.nih.gov/articles/PMC7522779/
  locator: Figure 3B, glucose and oleic acid curves and 96 h bars, three replicates.
  summary: With oleate, mean optical density at 96 h was about 4.6 for wild type,
    4.2 for S266A and 2.5 for S266D. The deletion stayed near baseline. The glucose
    curves were similar. Optical density does not measure acetate or ester transport.
  accessed_at: '2027-01-01T07:41:12.396672Z'
  snapshot_sha256: 78c7be8a162d5a6467b3e420f11620422de8c368e3c37f5ac21d01bc0b8bba8c
  support: supports
- evidence_id: pex14-cit2-ethanol
  kind: primary_source
  reference: PMID:33042991 https://pmc.ncbi.nlm.nih.gov/articles/PMC7522779/
  locator: Figure S7, Image_7.pdf, ethanol time course and caption. Compare the Results
    paragraph before Figure 6.
  summary: With ethanol, the wild-type and S266D curves rise together to an optical
    density near 10. The S266A curve ends near 5. The text cites S6 for ethanol, but
    the plot and caption are in S7.
  accessed_at: '2027-01-01T07:41:12.396672Z'
  snapshot_sha256: 78c7be8a162d5a6467b3e420f11620422de8c368e3c37f5ac21d01bc0b8bba8c
  support: supports
- evidence_id: pex14-cit2-extra
  kind: primary_source
  reference: PMID:33042991 https://pmc.ncbi.nlm.nih.gov/articles/PMC7522779/
  locator: Figure S6, Image_6.pdf, whole-cell Cit2 iBAQ intensities and caption. Compare
    Results before Figure 6.
  summary: In wild-type yeast on oleate, extra CIT2 raised Cit2 intensity from 5.8
    × 10⁵ to 2.7 × 10⁶, about 4.7-fold. Figure S6 measures protein abundance despite
    the S7 citation in the text. It gives no abundance ratio for S266D.
  accessed_at: '2027-01-01T07:41:12.396672Z'
  snapshot_sha256: 78c7be8a162d5a6467b3e420f11620422de8c368e3c37f5ac21d01bc0b8bba8c
  support: supports
- evidence_id: pex14-cit2-rescue
  kind: primary_source
  reference: PMID:33042991 https://pmc.ncbi.nlm.nih.gov/articles/PMC7522779/
  locator: Results before Figure 6, TEF2 promoter. Figure 6, 96 h time point, paired
    two-sided test. Compare Figure 3B.
  summary: With extra CIT2, the S266D strain reached an optical density near 3.2 on
    oleate and the wild type reached about 3.8. Their comparison gave P = 0.192 with
    three replicates. The deletion remained near baseline. This comparison does not
    establish equal growth or restored import.
  accessed_at: '2027-01-01T07:41:12.396672Z'
  snapshot_sha256: 78c7be8a162d5a6467b3e420f11620422de8c368e3c37f5ac21d01bc0b8bba8c
  support: supports
- evidence_id: pex14-cit2-pull
  kind: primary_source
  reference: PMID:33042991 https://pmc.ncbi.nlm.nih.gov/articles/PMC7522779/
  locator: Figure 4A and B, sample preparation and legend. Compare Table S5, Proteins
    (all).
  summary: The authors isolated tagged Pex14 complexes from solubilized membranes
    after 16 h in oleic acid medium. Table S5 lists two samples for each tagged allele.
    The protein list alone does not establish enrichment over the untagged control
    or direct binding.
  accessed_at: '2027-01-01T07:41:12.396672Z'
  snapshot_sha256: 78c7be8a162d5a6467b3e420f11620422de8c368e3c37f5ac21d01bc0b8bba8c
  support: supports
- evidence_id: pex14-cit2-complex
  kind: primary_source
  reference: DOI:10.3389/fcell.2020.549451 https://pmc-oa-opendata.s3.amazonaws.com/PMC7522779.1/Table_5.xlsx
  locator: Table_5.xlsx, iBAQ values, rows 4, 10 and 13, columns D–F. Compare Figure
    4B.
  summary: With Pex14 set to 100, Pex13 averaged 10.8, 7.3 and 8.3 in wild type, S266A
    and S266D. Pex5 averaged 3.2, 3.6 and 2.7. Both proteins remained detectable with
    S266D. The ratios do not identify the step limiting Cit2 import.
  accessed_at: '2027-01-01T07:41:12.396672Z'
  snapshot_sha256: 82054965471632242e75857387a6d9f796f1fc110637fac73bdb43e8555a06c1
  support: supports
- evidence_id: pex14-cit2-cat2
  kind: primary_source
  reference: DOI:10.3389/fcell.2020.549451 https://pmc-oa-opendata.s3.amazonaws.com/PMC7522779.1/Table_5.xlsx
  locator: Table_5.xlsx, Proteins (all), row 2054, columns C–E, W–AH and AU–AZ.
  summary: CAT2 at YML042W matches SGD S000004506. All six samples list MS/MS identification
    with 28 to 36 unique peptides per sample. These counts refer to the protein group
    and do not establish a specific interaction with Pex14.
  accessed_at: '2027-01-01T07:41:12.396672Z'
  snapshot_sha256: 82054965471632242e75857387a6d9f796f1fc110637fac73bdb43e8555a06c1
  support: supports
- evidence_id: pex14-cit2-cit2
  kind: primary_source
  reference: DOI:10.3389/fcell.2020.549451 https://pmc-oa-opendata.s3.amazonaws.com/PMC7522779.1/Table_5.xlsx
  locator: Table_5.xlsx, Proteins (all), row 292, columns C–E, W–AH and AU–AZ.
  summary: CIT2 at YCR005C matches SGD S000000598. All six samples list MS/MS identification
    with 12 to 17 unique peptides per sample. These counts refer to the protein group
    and do not establish a specific interaction with Pex14.
  accessed_at: '2027-01-01T07:41:12.396672Z'
  snapshot_sha256: 82054965471632242e75857387a6d9f796f1fc110637fac73bdb43e8555a06c1
  support: supports
- evidence_id: pex14-cit2-yat1
  kind: primary_source
  reference: DOI:10.3389/fcell.2020.549451 https://pmc-oa-opendata.s3.amazonaws.com/PMC7522779.1/Table_5.xlsx
  locator: Table_5.xlsx, Proteins (all), row 58, columns C–E, W–AH and AU–AZ.
  summary: YAT1 at YAR035W matches SGD S000000080. All six samples list MS/MS identification
    with 11 to 13 unique peptides per sample. These counts refer to the protein group
    and do not establish a specific interaction with Pex14.
  accessed_at: '2027-01-01T07:41:12.396672Z'
  snapshot_sha256: 82054965471632242e75857387a6d9f796f1fc110637fac73bdb43e8555a06c1
  support: supports
- evidence_id: pex14-cit2-yat2
  kind: primary_source
  reference: DOI:10.3389/fcell.2020.549451 https://pmc-oa-opendata.s3.amazonaws.com/PMC7522779.1/Table_5.xlsx
  locator: Table_5.xlsx, Proteins (all), row 765, columns C–E, W–AH and AU–AZ.
  summary: YAT2 at YER024W matches SGD S000000826. All six samples list MS/MS identification
    with 8 to 14 unique peptides per sample. These counts refer to the protein group
    and do not establish a specific interaction with Pex14.
  accessed_at: '2027-01-01T07:41:12.396672Z'
  snapshot_sha256: 82054965471632242e75857387a6d9f796f1fc110637fac73bdb43e8555a06c1
  support: supports
- evidence_id: pex14-cit2-fig3
  kind: primary_source
  reference: PMID:33042991 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f26f/7522779/5f30511a014f/fcell-08-549451-g003.jpg
  locator: Figure 3B, glucose and oleate growth curves and endpoints.
  summary: After 96 hours on oleate, S266D reached an optical density near 2.5 and
    wild type reached about 4.6. Glucose growth was similar across the strains.
  accessed_at: '2027-01-01T07:41:12.396672Z'
  snapshot_sha256: 88309b41c5d81ddee31a798a31cfd1b6ad7bf27c8477939a2adf6c89c7d715bd
  support: context_only
- evidence_id: pex14-cit2-fig4
  kind: primary_source
  reference: PMID:33042991 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f26f/7522779/0470ffbfce78/fcell-08-549451-g004.jpg
  locator: Figure 4A and B, tagged complex purification and relative composition.
  summary: Pex13 and Pex5 remained detectable in the S266D preparation. The graph
    compares recovered protein ratios and leaves the steps in cargo import unresolved.
  accessed_at: '2027-01-01T07:41:12.396672Z'
  snapshot_sha256: 4e3c59f8e7205a55ccd2c9793ff3ea6f18ce7a82e0a0ad11923888ce9b9d2be6
  support: context_only
- evidence_id: pex14-cit2-fig5
  kind: primary_source
  reference: PMID:33042991 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f26f/7522779/5702c12b8b19/fcell-08-549451-g005.jpg
  locator: Figure 5C–F, GFP-Cit2 images, cytosolic intensity and organelle fractionation.
  summary: The S266D cells retained some puncta. GFP-Cit2 recovery in the organelle
    pellet fell from 0.46 in wild type to 0.03 in S266D. The supernatant band relative
    to its own input also fell slightly, from 0.68 to 0.62.
  accessed_at: '2027-01-01T07:41:12.396672Z'
  snapshot_sha256: b68c2b7a81dec0b43a674333c4462c59344ff54a3ec994cbffac2c94fcc4ece8
  support: context_only
- evidence_id: pex14-cit2-fig6
  kind: primary_source
  reference: PMID:33042991 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/f26f/7522779/e08e33040f20/fcell-08-549451-g006.jpg
  locator: Figure 6, growth with an additional CIT2 copy.
  summary: With extra CIT2, the S266D strain approached wild-type growth on oleate.
    The reported test compares the two strains under increased dosage. It does not
    measure the change on adding CIT2 within S266D.
  accessed_at: '2027-01-01T07:41:12.396672Z'
  snapshot_sha256: 0f2bddcf8aadea560f82c643469bd84177ed7488dba3d5fc0e5344b1924001a1
  support: context_only
- evidence_id: pex14-cit2-tab1
  kind: primary_source
  reference: PMID:33042991 https://pmc-oa-opendata.s3.amazonaws.com/PMC7522779.1/Table_1.pdf
  locator: Table_1.pdf, SC468 and SC502–SC504.
  summary: SC468 carries the deletion and GFP-Cit2. SC502, SC503 and SC504 carry GFP-Cit2
    with tagged wild-type Pex14, S266A and S266D, respectively.
  accessed_at: '2027-01-01T07:41:12.396672Z'
  snapshot_sha256: da24bab8afbda4e9dcaabdea1831e224a86885fc4b13ba9c74048c6ac069f56b
  support: context_only
- evidence_id: pex14-cit2-tab4
  kind: primary_source
  reference: PMID:33042991 https://pmc-oa-opendata.s3.amazonaws.com/PMC7522779.1/Table_4.xlsx
  locator: Table_4.xlsx, Pex14p in vivo Phosphosites, B33–I49 and B95–I95.
  summary: The 17 single-site identifications and one two-site identification each
    map to a unique segment of P53112. The second site in row 95 is Ser268.
  accessed_at: '2027-01-01T07:41:12.396672Z'
  snapshot_sha256: d774ddc179b648a10fa737f194549aaeba06feae10ac5f057909afbcc971891f
  support: context_only
- evidence_id: pex14-cit2-sup4
  kind: primary_source
  reference: PMID:33042991 https://pmc-oa-opendata.s3.amazonaws.com/PMC7522779.1/Image_4.pdf
  locator: Image_4.pdf, Figure S4, Cat2, Pex3 and merged panels.
  summary: The green Cat2 puncta overlap the red peroxisome marker in all three backgrounds
    in the glucose screen. The panels provide no estimate of transferase activity.
  accessed_at: '2027-01-01T07:41:12.396672Z'
  snapshot_sha256: f95d204b29948cfc8df0dbb3518d743cd92ac35a81f971d9eb1158a190e3e1b3
  support: context_only
- evidence_id: pex14-cit2-sup5
  kind: primary_source
  reference: PMID:33042991 https://pmc-oa-opendata.s3.amazonaws.com/PMC7522779.1/Image_5.pdf
  locator: Image_5.pdf, Figure S5A–C, expression blots and Mdh3 controls.
  summary: Tagged Pex14 and GFP-Cit2 remain detectable in S266D. The Mdh3 control
    showed no significant shift between wild type and S266D.
  accessed_at: '2027-01-01T07:41:12.396672Z'
  snapshot_sha256: ebf8afe1fbcff9872a8476e17c045c5618f6713004e38e2f0b6708039a9966b5
  support: context_only
- evidence_id: pex14-cit2-sup6
  kind: primary_source
  reference: PMID:33042991 https://pmc-oa-opendata.s3.amazonaws.com/PMC7522779.1/Image_6.pdf
  locator: Image_6.pdf, Figure S6, Cit2 abundance in wild type.
  summary: The plotted whole-cell intensities give a ratio of approximately 4.7 after
    increasing CIT2 dosage. The figure does not report the ratio in S266D.
  accessed_at: '2027-01-01T07:41:12.396672Z'
  snapshot_sha256: bc93f822d843b766cb0bbf7863793a610c59992a2ee00a7ce2b1270df184bdb9
  support: context_only
- evidence_id: pex14-cit2-sup7
  kind: primary_source
  reference: PMID:33042991 https://pmc-oa-opendata.s3.amazonaws.com/PMC7522779.1/Image_7.pdf
  locator: Image_7.pdf, Figure S7, growth with ethanol.
  summary: The wild type and S266D reached a similar endpoint. S266A ended at roughly
    half that optical density. The ethanol growth plot is in S7.
  accessed_at: '2027-01-01T07:41:12.396672Z'
  snapshot_sha256: 5c08d6782a4355d0d385141a762da78c81a0e25a4a9ec1616e411141587324a5
  support: context_only
- evidence_id: yat2-site-cat
  kind: database
  reference: UniProtKB:P32796 https://rest.uniprot.org/uniprotkb/P32796.json
  locator: P32796 precursor sequence, residues 378–382 and features[3], evidence ECO:0000250.
  summary: Cat2 has His378 at the start of HSKMD. The entry assigns proton acceptance
    by similarity. Mouse His343 aligns with His378. Cat2 activity in a fraction does
    not identify the residue responsible.
  accessed_at: '2027-01-01T11:21:09.867338Z'
  snapshot_sha256: 717133392614b96c97f4865e363465aeec8ca1c60da21a65ef63b7222135a7e6
  support: supports
- evidence_id: yat2-site-tag
  kind: primary_source
  reference: DOI:10.1128/mBio.00520-16 https://pmc-oa-opendata.s3.amazonaws.com/PMC4959659.1/mbo002162799st3.docx
  locator: Table S3, underlined CAT2 coding region in the third cassette, translated
    residues 308 and 378–382 and C terminus.
  summary: The tagged Cat2 sequence differs from P32796 at residue 308 and has six
    additional histidines at the end. It retains His378. The comparison concerns the
    deposited cassette and does not identify the Cat2 form in the fractionation study.
  accessed_at: '2027-01-01T11:21:09.867338Z'
  snapshot_sha256: c9e315cdc6dc06017a9bf6d2bf7f7b380a20c453853dd4e08bd9acb3806ae4af
  support: supports
- evidence_id: yat2-site-yat
  kind: database
  reference: UniProtKB:P80235 https://rest.uniprot.org/uniprotkb/P80235.json
  locator: P80235 sequence, residues 346–350 and features[1], evidence ECO:0000250.
  summary: Yat1 has His346 at the start of HTGVD. The entry assigns proton acceptance
    by similarity. Alignment places His346 opposite mouse His343. This comparison
    cannot assign the measured mitochondrial activity to Yat1.
  accessed_at: '2027-01-01T11:21:09.867338Z'
  snapshot_sha256: 924a32a9bcec388131a16aae963be5384d238aef8b8c60f1395706e61903ffc4
  support: supports
- evidence_id: yat2-site-dl
  kind: database
  reference: NCBIProtein:CAA52647.1 https://www.ncbi.nlm.nih.gov/protein/CAA52647.1
  locator: CAA52647.1, DL-1, ORIGIN residues 346–350 compared with P80235.
  summary: The 688-residue DL-1 translation retains His346 and the next four residues
    of the 687-residue S288C Yat1. The sequence differences between these strains
    leave this site unchanged.
  accessed_at: '2027-01-01T11:21:09.867338Z'
  snapshot_sha256: 6efc19bec674b35cea2f81a1664345b3db7e10c3dbe10e416ba760120e163046
  support: supports
- evidence_id: yat2-site-site
  kind: database
  reference: UniProtKB:P40017 https://rest.uniprot.org/uniprotkb/P40017.json
  locator: P40017 sequence, residues 419–423, and features compared with P32796 and
    P80235.
  summary: Yat2 has SFTCD at positions 419–423. Ser419 aligns with Cat2 His378 and
    Yat1 His346. Their aspartates four residues later also align. Other Yat2 segments
    beginning with histidine and ending four residues later with aspartate fall outside
    this alignment site. The entry assigns no active site.
  accessed_at: '2027-01-01T11:21:09.867338Z'
  snapshot_sha256: c51011f37bd928b4b23025451ba4c5520229e3e5f50aa684825db9eeaa595839
  support: supports
- evidence_id: yat2-site-cassettes
  kind: primary_source
  reference: DOI:10.1128/mBio.00520-16 https://pmc-oa-opendata.s3.amazonaws.com/PMC4959659.1/mbo002162799st3.docx
  locator: Table S3, first two underlined coding regions, translated residues 58 and
    419–423.
  summary: Both 923-residue products have serine at position 419 followed by FTCD.
    The P58R difference that distinguishes the two cassettes leaves this segment unchanged.
    The deposited sequences cannot establish the identity of the protein in the earlier
    FY23 extracts.
  accessed_at: '2027-01-01T11:21:09.867338Z'
  snapshot_sha256: c9e315cdc6dc06017a9bf6d2bf7f7b380a20c453853dd4e08bd9acb3806ae4af
  support: supports
- evidence_id: yat2-site-alignment
  kind: database
  reference: DOI:10.2210/pdb2h3p/pdb https://www.rcsb.org/structure/2H3P
  locator: 2H3P entity 1 residue 317, atom_site label_seq_id and auth_seq_id. Global
    alignments to P32796, P80235 and P40017.
  summary: Mouse His343 aligns with Cat2 His378, Yat1 His346 and Yat2 Ser419. The
    positions hold with BLOSUM62 (gap opening and extension penalties 10 and 0.5 or
    11 and 1), BLOSUM50 (12 and 1) and BLOSUM80 (10 and 1). This is a sequence comparison.
    It does not establish the geometry of a yeast active site.
  accessed_at: '2027-01-01T11:21:09.867338Z'
  snapshot_sha256: aafd4db4a5ec6f4d6d329590bed05de2015f4176cb18aecb35341f58c3d249ee
  support: supports
- evidence_id: yat2-site-binding
  kind: database
  reference: DOI:10.2210/pdb2h3p/pdb https://www.rcsb.org/structure/2H3P
  locator: 2H3P atom_site, chains A and B, His343 NE2 to carnitine (152) O3, residues
    1501 and 1601.
  summary: In mouse carnitine acetyltransferase the modeled histidine nitrogen is
    2.73 Å from the carnitine hydroxyl oxygen in chain A and 2.69 Å in chain B. Chain
    A contains CoA and chain B contains acetyl-CoA. The structure does not show proton
    transfer.
  accessed_at: '2027-01-01T11:21:09.867338Z'
  snapshot_sha256: aafd4db4a5ec6f4d6d329590bed05de2015f4176cb18aecb35341f58c3d249ee
  support: context_only
- evidence_id: yat2-site-rates
  kind: primary_source
  reference: PMID:16870616 https://pubmed.ncbi.nlm.nih.gov/16870616/
  locator: Table 2, acetyl-CoA rows and footnotes, and Results on His343.
  summary: The mouse enzyme assay measured free CoA. With acetyl-CoA, catalytic efficiency
    was 4.7 million per molar per second for wild type and 0.48 million for H343E.
    H343A gave no detectable activity. The authors did not test serine at this position.
    The results cannot establish whether Yat2 is active.
  accessed_at: '2027-01-01T11:21:09.867338Z'
  snapshot_sha256: 5172172e1ec97bcbb12c4d11ffd8deb2575dd494ba41447acfe95de7e3d04578
  support: context_only
- evidence_id: yat2-site-validation
  kind: database
  reference: wwPDB 2H3P https://files.rcsb.org/pub/pdb/validation_reports/h3/2h3p/2h3p_validation.xml.gz
  locator: ModelledSubgroup entries for His343, carnitine (152) and CoA or acetyl-CoA
    in chains A and B.
  summary: Real-space correlation coefficients for His343 are 0.970 in both chains.
    The coefficients for carnitine are 0.948 in A and 0.969 in B. CoA in A has 0.950
    and acetyl-CoA in B has 0.956. The model fits support inspection of the contacts.
    They cannot demonstrate proton transfer.
  accessed_at: '2027-01-01T11:21:09.867338Z'
  snapshot_sha256: 857e9e6f556dc116f40286a4785957a5ffcd87fb7ccfe61fe4077a3752e9aa3f
  support: context_only
- evidence_id: carnitine-balance-16846
  kind: database
  reference: RHEA:16845 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 142 RDF, master 16845, direction 16846, sides 16845_L and 16845_R.
    I checked rh:contains1, rh:compound, accessions, formulas and charges.
  summary: Citrate synthase uses one oxaloacetate, one acetyl-CoA and one water. It
    releases one citrate, one CoA and one proton. The source uses the master identifier
    and the record specifies its forward direction.
  accessed_at: '2027-01-01T17:46:35.380695Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: carnitine-balance-23177
  kind: database
  reference: RHEA:23177 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 142 RDF, master 23176, direction 23177, sides 23176_L and 23176_R.
    I checked rh:contains1, rh:compound, accessions, formulas and charges.
  summary: One acetate, one ATP and one CoA yield one acetyl-CoA, one AMP and one
    diphosphate. Free CoA can be restored by a reaction that consumes the acetyl-CoA.
  accessed_at: '2027-01-01T17:46:35.380695Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: carnitine-balance-21137
  kind: database
  reference: RHEA:21136 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 142 RDF, master 21136, direction 21137, sides 21136_L and 21136_R.
    I checked rh:contains1, rh:compound, accessions, formulas and charges.
  summary: Transferring one acetyl group from acetyl-CoA to carnitine gives one acetylcarnitine
    and one CoA. Adding acetate activation removes both CoA forms from the net equation
    if they are in the same pool.
  accessed_at: '2027-01-01T17:46:35.380695Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: carnitine-balance-ind750
  kind: database
  reference: BiGG:iND750 https://bigg.ucsd.edu/static/models/iND750.json
  locator: BiGG iND750 model JSON. See compartments c and x, metabolites acrn_c, acrn_x,
    crn_c and crn_x, and the metabolite coefficients, bounds and gene rules for ACRNtp,
    CRNtp and CRNCARtp.
  summary: The yeast model allows acetylcarnitine to leave the peroxisome and carnitine
    to enter it separately or together. One occurrence of each separate reaction gives
    exactly the four signed coefficients of the exchange. All three gene rules are
    empty.
  accessed_at: '2027-01-01T17:46:35.380695Z'
  snapshot_sha256: 878997a0a205e9a559642142c5085dcbd1d1e05b116c60032783e539b6ea39dd
  support: supports
- evidence_id: carnitine-balance-imm904
  kind: database
  reference: BiGG:iMM904 https://bigg.ucsd.edu/static/models/iMM904.json
  locator: BiGG iMM904 model JSON. See compartments c and x, metabolites acrn_c, acrn_x,
    crn_c and crn_x, and the metabolite coefficients, bounds and gene rules for ACRNtp,
    CRNtp and CRNCARtp.
  summary: This model has the same three balances and bounds. It assigns zero charge
    to the four species. The models agree on the stoichiometry even though iND750
    omits the charge field.
  accessed_at: '2027-01-01T17:46:35.380695Z'
  snapshot_sha256: 1f7c573c2cf3da104fe48c49d6ae8e5a4a3472e7dc03c173c660e8bd9bb2557f
  support: supports
- evidence_id: carnitine-balance-acrntp
  kind: database
  reference: BiGG:ACRNtp https://bigg.ucsd.edu/api/v2/universal/reactions/ACRNtp
  locator: BiGG universal reaction ACRNtp. I compared reaction_string and the metabolite,
    compartment and stoichiometry entries with the two yeast model files.
  summary: One acetylcarnitine moves between the peroxisome and cytosol. The universal
    entry is reversible. Both yeast models use the export direction.
  accessed_at: '2027-01-01T17:46:35.380695Z'
  snapshot_sha256: 37139582d02f31bbd163f8a9f253dfa3a6f1d86b56cf860c9b0f0181c53ede22
  support: supports
- evidence_id: carnitine-balance-crntp
  kind: database
  reference: BiGG:CRNtp https://bigg.ucsd.edu/api/v2/universal/reactions/CRNtp
  locator: BiGG universal reaction CRNtp. I compared reaction_string and the metabolite,
    compartment and stoichiometry entries with the two yeast model files.
  summary: One carnitine moves between cytosol and peroxisome. The universal entry
    is reversible. The yeast models use the import direction.
  accessed_at: '2027-01-01T17:46:35.380695Z'
  snapshot_sha256: b713ae2e405b2465b66e59938d06abb25d91d8c8790df6f02c054c035d94b023
  support: supports
- evidence_id: carnitine-balance-crncartp
  kind: database
  reference: BiGG:CRNCARtp https://bigg.ucsd.edu/api/v2/universal/reactions/CRNCARtp
  locator: BiGG universal reaction CRNCARtp. I compared reaction_string and the metabolite,
    compartment and stoichiometry entries with the two yeast model files.
  summary: The universal reaction pairs one acetylcarnitine moving out of the peroxisome
    with one carnitine moving into it in the displayed direction. The reverse direction
    is also shown.
  accessed_at: '2027-01-01T17:46:35.380695Z'
  snapshot_sha256: 09217a2e035eb1556ad25ade49ee8bce6395bd245f5557e95d629be306a6e56f
  support: supports
- evidence_id: cat2-extract-full
  kind: primary_source
  reference: hdl:2445/36278 https://diposit.ub.edu/server/api/core/bitstreams/f74fe73e-a7e1-4c78-9749-ce8002c152be/content
  locator: Cordente, Results, pp. 147–150, sections 11.1–11.2 and Figure 31, both
    pages of the sequence.
  summary: The full-length CAT2 insert came from the wine yeast VIN13. Its 2,013 nucleotides
    encode 670 amino acids and a stop. The protein retains 22 residues before the
    second methionine and the terminal sequence AKL. The author calls the full-length
    construct CAT2 mit.
  accessed_at: '2027-01-01T22:27:29.702941Z'
  snapshot_sha256: 3afe1f18c3eb1453f50319ae77b015d64ad347e16409d1abee324944049ea4a5
  support: supports
- evidence_id: cat2-extract-short
  kind: primary_source
  reference: hdl:2445/36278 https://diposit.ub.edu/server/api/core/bitstreams/f74fe73e-a7e1-4c78-9749-ce8002c152be/content
  locator: Results, p. 148, section 11.2, description of pHVX2-CAT2cyt. Compare Figure
    31 on pp. 149–150.
  summary: The second construct lacks the first 22 residues and the C-terminal targeting
    tripeptide. The author calls it CAT2 cyt and anticipates distribution between
    cytosol and peroxisomes. The name alone cannot locate the activity.
  accessed_at: '2027-01-01T22:27:29.702941Z'
  snapshot_sha256: 3afe1f18c3eb1453f50319ae77b015d64ad347e16409d1abee324944049ea4a5
  support: supports
- evidence_id: cat2-extract-vin
  kind: database
  reference: UniProtKB:P32796 https://rest.uniprot.org/uniprotkb/P32796.json
  locator: P32796, sequence.value, residues 1–670. Compare the translation of Cordente
    Figure 31, nucleotides 1–2013.
  summary: The translated VIN13 sequence differs from S288C Cat2 at D73E, D99G, A129V,
    L308M, Q395R and K550R. Both contain His378, Ser596 and Tyr606. The printed sequence
    covers the full-length allele. It does not independently verify every base of
    the shortened insert.
  accessed_at: '2027-01-01T22:27:29.702941Z'
  snapshot_sha256: 717133392614b96c97f4865e363465aeec8ca1c60da21a65ef63b7222135a7e6
  support: supports
- evidence_id: cat2-extract-cassette
  kind: primary_source
  reference: DOI:10.1128/mBio.00520-16 https://pmc-oa-opendata.s3.amazonaws.com/PMC4959659.1/mbo002162799st3.docx
  locator: Supplementary Table S3, third underlined coding sequence, Cat2 with the
    C-terminal tag. Compare P32796 and Cordente Figure 31.
  summary: The separately deposited Cat2 cassette encodes six terminal histidines.
    Before the tag it differs from P32796 at L308M. Five other differences in the
    VIN13 sequence distinguish it from this cassette.
  accessed_at: '2027-01-01T22:27:29.702941Z'
  snapshot_sha256: c9e315cdc6dc06017a9bf6d2bf7f7b380a20c453853dd4e08bd9acb3806ae4af
  support: supports
- evidence_id: cat2-extract-lysate
  kind: primary_source
  reference: hdl:2445/36278 https://diposit.ub.edu/server/api/core/bitstreams/f74fe73e-a7e1-4c78-9749-ce8002c152be/content
  locator: Results, p. 151, section 11.3, paragraphs 1–2 and Figure 32 with caption.
  summary: In glucose-grown FY23, the full-length VIN13 construct gave 62 and the
    shortened construct 298 nmol per minute per mg protein with acetyl-CoA. Activity
    was undetectable with empty pHVX2. The bars report the mean and standard deviation
    of three independent experiments in cell extracts.
  accessed_at: '2027-01-01T22:27:29.702941Z'
  snapshot_sha256: 3afe1f18c3eb1453f50319ae77b015d64ad347e16409d1abee324944049ea4a5
  support: supports
- evidence_id: cat2-extract-ratio
  kind: primary_source
  reference: hdl:2445/36278 https://diposit.ub.edu/server/api/core/bitstreams/f74fe73e-a7e1-4c78-9749-ce8002c152be/content
  locator: Results, p. 151, Figure 32, vertical axis and the two reported activities
    in the preceding paragraph.
  summary: The shortened construct gave about 4.8 times the activity of the full-length
    construct per mg of lysate protein. The denominator does not measure the amount
    of Cat2 in either preparation. This ratio cannot establish the turnover of individual
    enzyme molecules.
  accessed_at: '2027-01-01T22:27:29.702941Z'
  snapshot_sha256: 3afe1f18c3eb1453f50319ae77b015d64ad347e16409d1abee324944049ea4a5
  support: supports
- evidence_id: cat2-extract-panel
  kind: primary_source
  reference: hdl:2445/36278 https://diposit.ub.edu/server/api/core/bitstreams/f74fe73e-a7e1-4c78-9749-ce8002c152be/content
  locator: Results, pp. 155–157, section 11.5, Figures 34 and 35 and adjacent text.
  summary: The author reports activity with butyryl-CoA at 15% of that with acetyl-CoA
    for the unmutated comparison and no detectable activity with longer donors in
    that panel. The Y606G comparison retained a preference for acetyl-CoA. Each series
    sets its own acetyl-CoA value to 100%.
  accessed_at: '2027-01-01T22:27:29.702941Z'
  snapshot_sha256: 3afe1f18c3eb1453f50319ae77b015d64ad347e16409d1abee324944049ea4a5
  support: supports
- evidence_id: cat2-extract-conflict
  kind: primary_source
  reference: hdl:2445/36278 https://diposit.ub.edu/server/api/core/bitstreams/f74fe73e-a7e1-4c78-9749-ce8002c152be/content
  locator: Results, pp. 155–157, Y606G template description, and Figure 35, boxed
    key versus caption.
  summary: The text identifies the shortened template and the caption labels the proteins
    cyt. The plot key labels both mit. This conflict prevents assigning the chain-length
    comparison to a specific targeting form. The normalized bars cannot compare the
    two absolute rates.
  accessed_at: '2027-01-01T22:27:29.702941Z'
  snapshot_sha256: 3afe1f18c3eb1453f50319ae77b015d64ad347e16409d1abee324944049ea4a5
  support: supports
- evidence_id: cat2-extract-equation
  kind: database
  reference: RHEA:21136 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 142, directionalReaction 21137 of 21136, substrates 21136_L and products
    21136_R. Compare 21138.
  summary: The forward equation transfers one acetyl group from acetyl-CoA to the
    alcohol of (R)-carnitine. The opposite direction has accession 21138. These entries
    describe chemistry without assigning a yeast enzyme or cellular compartment.
  accessed_at: '2027-01-01T22:27:29.702941Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: cat2-extract-donor
  kind: database
  reference: RHEA:21136 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 142, 21137, 21136_L contains1 participants linked to Compound_4271
    and Compound_4231.
  summary: The input side has one acetyl-CoA(4−) and one (R)-carnitine. The exact
    identifiers are CHEBI:57288 and CHEBI:16347.
  accessed_at: '2027-01-01T22:27:29.702941Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: cat2-extract-products
  kind: database
  reference: RHEA:21136 https://ftp.expasy.org/databases/rhea/rdf/rhea.rdf.gz
  locator: Rhea 142, 21137, 21136_R contains1 participants linked to Compound_3938
    and Compound_1264.
  summary: The product side has one O-acetyl-L-carnitine and one coenzyme A(4−). The
    exact identifiers are CHEBI:57589 and CHEBI:57287. The equation balances charge
    at −4 on each side.
  accessed_at: '2027-01-01T22:27:29.702941Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: cat2-extract-contact
  kind: database
  reference: DOI:10.2210/pdb2h3p/pdb https://www.rcsb.org/structure/2H3P
  locator: 2H3P, atom_site, author chain B. Measure Ser554 OG to ACO 1602 O and Met564
    CE to ACO 1602 CH3.
  summary: In the mouse structure the serine hydroxyl oxygen lies 2.92 Å from the
    acetyl carbonyl oxygen. The terminal carbon of the methionine side chain lies
    3.22 Å from the acetyl methyl carbon. These are distances in the bound structure.
  accessed_at: '2027-01-01T22:27:29.702941Z'
  snapshot_sha256: aafd4db4a5ec6f4d6d329590bed05de2015f4176cb18aecb35341f58c3d249ee
  support: supports
- evidence_id: cat2-extract-rates
  kind: primary_source
  reference: PMID:16870616 https://pubmed.ncbi.nlm.nih.gov/16870616/
  locator: Hsiao, Jogl and Tong, p. 28482, Table 2, upper panel with acetyl-CoA. Compare
    the free CoA assay on pp. 28481–28482.
  summary: With acetyl-CoA the reported catalytic efficiencies were 4.7 for wild type,
    0.043 for S554A and 0.38 for M564G in millions per molar per second. The authors
    measured CoA release by mouse enzymes. The two substitutions lowered efficiency
    by different amounts.
  accessed_at: '2027-01-01T22:27:29.702941Z'
  snapshot_sha256: 5172172e1ec97bcbb12c4d11ffd8deb2575dd494ba41447acfe95de7e3d04578
  support: supports
- evidence_id: cat2-extract-catmap
  kind: database
  reference: UniProtKB:P32796 https://rest.uniprot.org/uniprotkb/P32796.json
  locator: P32796, sequence.value. Align 2H3P entity 1 indices 528 and 538 to Cat2
    with global BLOSUM62 (10/0.5 or 11/1), BLOSUM50 (12/1) and BLOSUM80 (10/1) gap
    penalties.
  summary: All four alignments place mouse Ser554 opposite Cat2 Ser596. Three place
    mouse Met564 opposite Tyr606, as in the published comparison with rat enzyme.
    The BLOSUM80 alignment places a gap there. The latter position is less certain.
  accessed_at: '2027-01-01T22:27:29.702941Z'
  snapshot_sha256: 717133392614b96c97f4865e363465aeec8ca1c60da21a65ef63b7222135a7e6
  support: supports
- evidence_id: cat2-extract-yatmap
  kind: database
  reference: UniProtKB:P80235 https://rest.uniprot.org/uniprotkb/P80235.json
  locator: P80235, sequence.value. Align to 2H3P entity 1, indices 528 and 538, with
    the four scoring choices used for Cat2.
  summary: All four alignments place mouse Ser554 opposite Yat1 Ser586. Three place
    Met564 opposite Phe596, while BLOSUM80 selects Ser595. A shared serine alone cannot
    establish substrate preference or activity.
  accessed_at: '2027-01-01T22:27:29.702941Z'
  snapshot_sha256: 924a32a9bcec388131a16aae963be5384d238aef8b8c60f1395706e61903ffc4
  support: supports
- evidence_id: cat2-extract-uncertain
  kind: database
  reference: UniProtKB:P40017 https://rest.uniprot.org/uniprotkb/P40017.json
  locator: P40017, sequence.value. Compare global alignments from 2H3P entity 1 index
    528, Cat2 Ser596 and Yat1 Ser586. Use BLOSUM62 (10/0.5 or 11/1), BLOSUM50 (12/1)
    and BLOSUM80 (10/1).
  summary: The direct mouse comparison places Ser554 opposite Yat2 Thr684 or Ser713.
    Comparison through Cat2 or Yat1 instead gives Ala676 or Thr684. All twelve comparisons
    agree on Ser419 opposite the catalytic histidine. They do not identify a unique
    counterpart to the mouse acetyl-binding serine.
  accessed_at: '2027-01-01T22:27:29.702941Z'
  snapshot_sha256: c51011f37bd928b4b23025451ba4c5520229e3e5f50aa684825db9eeaa595839
  support: supports
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The yeast carnitine shuttle contains 71 participants, 16 reactions and
    221 edges. The 46 predictions retain their previous status. The lysate reaction
    has two qualified Cat2 endpoints, four material roles and no assigned compartment.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  evidence_ids:
  - native
  - shuttle-fractions-cat2-ratios
  - shuttle-fractions-cat2-matrix
  - shuttle-fractions-classes
  - shuttle-fractions-cat2-annotation
  - shuttle-fractions-yat1-outer
  - shuttle-fractions-selection
  - shuttle-fractions-yat1-topology-rule
  - shuttle-fractions-integration
  - shuttle-fractions-mdm10-identity
  - shuttle-fractions-mdm10-outer
  - shuttle-fractions-separation
  - shuttle-fractions-cat2-identity
  - shuttle-fractions-crc1-identity
  - shuttle-fractions-crc1-inner
  - shuttle-fractions-crc1-combined
  - shuttle-fractions-yat1-identity
  - shuttle-fractions-pex5-identity
  - shuttle-fractions-pex5-pellet
  - shuttle-fractions-pex5-release
  - shuttle-fractions-pex5-estimate
  - shuttle-fractions-pex5-survey
  - shuttle-fractions-pool-method
  - shuttle-fractions-pex5-annotation
  - shuttle-fractions-pex5-gradient
  - shuttle-fractions-pex5-classifier
  - shuttle-fractions-markers
  - shuttle-fractions-raw-ratios
  - shuttle-fractions-outer-fraction
  - shuttle-fractions-pool-reference
  - shuttle-fractions-bait
  - shuttle-fractions-network
  - shuttle-fractions-scores
  - shuttle-fractions-cutoffs
  - shuttle-fractions-subset
  - shuttle-fractions-prior-rule
  - shuttle-fractions-subsets
  - shuttle-fractions-network-abstract
  - shuttle-fractions-pex5-abstract
  - oleate-genetics
  - oleate-readout
  - oleate-strains
  - oleate-plot
  - oleate-redox
  - oleate-text
  - apex-compartments
  - apex-yat1
  - apex-yat2
  - apex-controls
  - apex-run-key
  - apex-yat1-search
  - apex-yat2-search
  - apex-mock-peptide
  - shuttle-salt-locus
  - shuttle-salt-product
  - shuttle-salt-protein
  - shuttle-salt-pbs
  - shuttle-salt-activity
  - shuttle-salt-salt
  - shuttle-salt-potassium
  - shuttle-salt-polyol
  - shuttle-salt-deletion
  - shuttle-salt-retention
  - shuttle-salt-time
  - shuttle-salt-dosage
  - shuttle-salt-double
  - shuttle-salt-joint
  - shuttle-salt-symbols
  - shuttle-salt-fusion
  - shuttle-salt-reporter
  - shuttle-salt-blot
  - shuttle-salt-sodium-rna
  - shuttle-salt-kcl-rna
  - shuttle-salt-sorb-rna
  - shuttle-salt-nacl-uptake
  - shuttle-salt-construct
  - shuttle-salt-induction
  - shuttle-salt-bars
  - shuttle-salt-rna-limit
  - shuttle-rna-background
  - shuttle-rna-atlas
  - shuttle-rna-coding
  - shuttle-rna-key
  - shuttle-rna-counts
  - shuttle-rna-first
  - shuttle-rna-second
  - shuttle-rna-interaction
  - shuttle-rna-hnm
  - shuttle-rna-classification
  - shuttle-rna-diploid
  - shuttle-rna-strains
  - shuttle-rna-later
  - shuttle-rna-later-hnm
  - shuttle-rna-crosscheck
  - shuttle-rna-macro-methods
  - shuttle-rna-probe
  - shuttle-rna-early-wt
  - shuttle-rna-early-mutant
  - shuttle-hog1-identity
  - shuttle-hog1-sites
  - shuttle-hog1-kinase
  - shuttle-hog1-background
  - shuttle-hog1-recipient
  - shuttle-hog1-restoration
  - shuttle-hog1-time
  - shuttle-hog1-variant
  - shuttle-hog1-signal
  - shuttle-hog1-boundary
  - shuttle-hog1-gene
  - shuttle-hog1-strains
  - shuttle-hog1-model
  - shuttle-hog1-induction
  - shuttle-hog1-interaction
  - shuttle-hog1-separate
  - shuttle-hog1-ploidy
  - shuttle-hog1-pair
  - shuttle-hog1-response
  - shuttle-hog1-control
  - shuttle-cit2-cit2
  - shuttle-cit2-crd1
  - shuttle-cit2-ycat
  - shuttle-cit2-growth
  - shuttle-cit2-background
  - shuttle-cit2-intact
  - shuttle-cit2-lysed
  - shuttle-cit2-parallel
  - shuttle-cit2-pair
  - shuttle-cit2-marker
  - shuttle-cit2-transcript
  - shuttle-cit2-rescue
  - shuttle-cit2-assay
  - shuttle-cit2-cat
  - shuttle-cit2-oxidation
  - shuttle-cit2-crc
  - shuttle-cit2-supply
  - shuttle-cit2-oleate
  - shuttle-cit2-glucose
  - shuttle-cit2-acetate
  - shuttle-cit2-pdh
  - shuttle-cit2-plate
  - shuttle-cit2-liquid
  - shuttle-cit2-genetic
  - shuttle-cit2-peak
  - shuttle-cit2-pleiotropy
  - shuttle-cit2-locations
  - shuttle-cit2-synthase
  - shuttle-cit2-crdmem
  - shuttle-cit2-direction
  - shuttle-cit2-chem16452
  - shuttle-cit2-chem57288
  - shuttle-cit2-chem15377
  - shuttle-cit2-chem16947
  - shuttle-cit2-chem57287
  - shuttle-cit2-chem15378
  - shuttle-contact-pex
  - shuttle-contact-fzo
  - shuttle-contact-tag
  - shuttle-contact-pellet
  - shuttle-contact-number
  - shuttle-contact-screen
  - shuttle-contact-apposition
  - shuttle-contact-speed
  - shuttle-contact-trunc
  - shuttle-contact-pool
  - shuttle-contact-reporter
  - shuttle-contact-axis
  - shuttle-contact-control
  - shuttle-contact-deletions
  - shuttle-contact-wt
  - shuttle-contact-native
  - shuttle-contact-fluorescent
  - shuttle-contact-alleles
  - shuttle-contact-cell
  - shuttle-contact-counts
  - shuttle-contact-mixgen
  - shuttle-contact-mix
  - shuttle-contact-denominator
  - shuttle-contact-scores
  - shuttle-contact-dose
  - shuttle-contact-markers
  - shuttle-contact-series
  - shuttle-contact-model
  - reporter-alpha
  - reporter-mating
  - reporter-yat2-blue
  - reporter-yat2-validation
  - reporter-validation
  - reporter-gfp
  - reporter-diploid
  - reporter-score
  - reporter-cat2-split
  - reporter-oleate
  - reporter-sensitivity
  - reporter-crc1
  - reporter-counts
  - reporter-controls
  - reporter-blank
  - reporter-panel
  - reporter-calls
  - reporter-bias
  - reporter-preimport
  - mito-profile-summary
  - mito-profile-yat1
  - mito-profile-yat2
  - mito-profile-ycopy
  - mito-profile-cat-pure
  - mito-profile-crc-pure
  - mito-profile-copy
  - mito-profile-access
  - mito-profile-cat-access
  - mito-profile-crc-access
  - mito-profile-nterm
  - mito-profile-loop
  - mito-profile-cterm
  - mito-profile-helices
  - mito-profile-study
  - mito-profile-search
  - mito-profile-limits
  - mito-profile-crc-pair
  - mito-profile-cat-pair
  - mito-profile-cat-quant
  - mito-profile-carbon
  - mito-profile-sdh-pair
  - mito-profile-sdh-site
  - mito-profile-cat-id
  - mito-profile-article
  - mito-profile-methods
  - mito-profile-high
  - mito-profile-project
  - mito-profile-submito
  - mito-profile-runs
  - mito-profile-peptides
  - mito-profile-other
  - mito-profile-other-paper
  - crn-transfer-out
  - crn-transfer-outnd
  - crn-transfer-outmm
  - crn-transfer-outy
  - crn-transfer-in
  - crn-transfer-innd
  - crn-transfer-inmm
  - crn-transfer-iny
  - crn-transfer-both
  - crn-transfer-bothnd
  - crn-transfer-bothmm
  - crn-transfer-bothy
  - crn-transfer-identity
  - crn-transfer-source
  - crn-transfer-equiv
  - crn-transfer-balance
  - crn-transfer-modes
  - crn-transfer-mitond
  - crn-transfer-poolsnd
  - crn-transfer-mitomm
  - crn-transfer-poolsmm
  - crn-transfer-uptake
  - crn-transfer-yat
  - crn-transfer-older
  - crn-transfer-policy
  - crn-transfer-route
  - crn-transfer-pore
  - crn-transfer-pex11
  - crn-transfer-pex25
  - crn-transfer-membrane
  - crn-transfer-reporter
  - crn-transfer-carbonate
  - crn-transfer-gradient
  - crn-transfer-mito-ester
  - crn-transfer-mito-free
  - crn-transfer-mito-pair
  - crn-transfer-release
  - crn-direction-pda
  - crn-direction-mct
  - crn-direction-rtg
  - crn-direction-aerobic
  - crn-direction-population
  - crn-direction-inward
  - crn-direction-respiration
  - crn-direction-cassette
  - crn-direction-batch
  - crn-direction-intact
  - crn-direction-outward
  - crn-direction-lineage
  - crn-direction-parent
  - crn-direction-remove
  - crn-direction-sources
  - crn-direction-alleles
  - crn-direction-mctpair
  - crn-direction-rtgpair
  - crn-direction-yatpair
  - crn-direction-figure3
  - crn-direction-figure4
  - crn-direction-figure5
  - crn-direction-figure6
  - crn-direction-figure7
  - crn-direction-identity
  - crn-direction-acetate
  - yat-pool-acs
  - yat-pool-ligase
  - yat-pool-reaction
  - yat-pool-extract
  - yat-pool-rates
  - yat-pool-c2
  - yat-pool-act
  - yat-pool-site
  - yat-pool-shuttle
  - yat-pool-pool
  - yat-pool-protein
  - yat-pool-conflict
  - yat-pool-library
  - yat-pool-acs-pair
  - yat-pool-acs-screen
  - yat-pool-threshold
  - yat-pool-other
  - yat-pool-retest
  - yat-pool-union
  - yat-pool-origin
  - yat-pool-affinity
  - yat-pool-pull
  - yat-pool-bait
  - yat-pool-atlas-sd11
  - yat-pool-atlas-sd14
  - yat-pool-atlas-sd15
  - yat-pool-atlas-sd16
  - yat-pool-atlas-sd17
  - yat-pool-yat1-clone
  - yat-pool-yat2-clone
  - yat-pool-yat-intact
  - yat-pool-yat-outer
  - yat-pool-yat-ims-2
  - yat-pool-yat-ims-3
  - yat-pool-yat-ims-4
  - yat-pool-yat-ims-5
  - yat-pool-hypotheses
  - yat-surface-pool
  - yat-surface-sick1
  - yat-surface-reind
  - yat-surface-cat
  - yat-surface-cross
  - yat-surface-mdm
  - yat-surface-nomatch
  - yat-surface-matrix
  - yat-surface-missed
  - yat-surface-quant
  - yat-surface-r1
  - yat-surface-r2
  - yat-surface-cyt
  - yat-surface-htb
  - yat-surface-chr
  - yat-surface-integral
  - cit2-permeability-identity
  - cit2-permeability-solute
  - cit2-permeability-function
  - cit2-permeability-origin
  - cit2-permeability-induction
  - cit2-permeability-citrate
  - cit2-permeability-range
  - cit2-permeability-polarity
  - cit2-permeability-supply
  - cit2-permeability-model
  - cit2-permeability-product
  - translation-fraction
  - translation-arrest
  - translation-probe
  - translation-calls
  - translation-record
  - translation-recordset
  - translation-classification
  - translation-catms
  - translation-crcms
  - translation-yat2rec
  - translation-yat1rec
  - translation-YAT1
  - translation-YAT1id
  - translation-YAT1frac
  - translation-YAT1rib
  - translation-YAT2
  - translation-YAT2id
  - translation-YAT2frac
  - translation-YAT2rib
  - translation-CAT2
  - translation-CAT2id
  - translation-CAT2frac
  - translation-CAT2rib
  - translation-CRC1
  - translation-CRC1id
  - translation-CRC1frac
  - translation-CRC1rib
  - translation-GSM1495501
  - translation-rna-si
  - translation-rna-09
  - translation-rna-10
  - translation-complex-extra
  - crc1-access-oleate
  - crc1-access-ester
  - crc1-access-carbon
  - crc1-access-setup
  - crc1-access-method
  - crc1-access-dose
  - crc1-access-probes
  - crc1-access-damage
  - crc1-access-repeat
  - crc1-access-bars
  - crc1-access-table
  - crc1-access-erratum
  - crc1-access-marker-preparation
  - crc1-access-ester-preparation
  - crc1-access-panels
  - crc1-access-porin
  - carnitine-competition-dform
  - carnitine-competition-esterform
  - carnitine-competition-entry
  - carnitine-competition-dose
  - carnitine-competition-competition
  - carnitine-competition-separate
  - carnitine-competition-vesicles
  - carnitine-competition-esters
  - carnitine-competition-carrier
  - carnitine-competition-gene
  - carnitine-competition-strain
  - carnitine-competition-density
  - carnitine-competition-late
  - carnitine-competition-oxidation
  - carnitine-competition-plasmids
  - carnitine-competition-growth
  - carnitine-competition-expression
  - carnitine-competition-reference
  - carnitine-competition-tracer
  - carnitine-competition-deletions
  - ach1-acetate-gene
  - ach1-acetate-locations
  - ach1-acetate-functions
  - ach1-acetate-fraction
  - ach1-acetate-mutants
  - ach1-acetate-transfer
  - ach1-acetate-acetate
  - ach1-acetate-tracer
  - ach1-acetate-total
  - ach1-acetate-interpret
  - ach1-acetate-supplement
  - ach1-acetate-loss
  - ach1-acetate-rescue
  - ach1-acetate-model
  - ach1-acetate-double
  - ach1-acetate-ethanol
  - ach1-acetate-rq
  - ach1-acetate-lineages
  - ach1-acetate-sc
  - ach1-acetate-succ
  - ach1-acetate-fs
  - ach1-acetate-fp
  - ach1-acetate-rs
  - ach1-acetate-rp
  - ach1-acetate-hs
  - ach1-acetate-hp
  - ach1-sorbate
  - ach1-pdh
  - hnm-control-protein
  - hnm-control-locus
  - hnm-control-disrupt
  - hnm-control-phase
  - cat-target-gene
  - cat-target-hnm1
  - cit2-salt-gene
  - cit2-salt-cit
  - cit2-salt-rtg1
  - cit2-salt-rtg2
  - cit2-salt-rtg3
  - cit2-salt-hog
  - por1-por
  - por1-map
  - por1-strain
  - por1-array
  - asa-compound
  - asa-strain
  - asa-design
  - shuttle-ims-design
  - shuttle-ims-stress
  - shuttle-ims-key
  - shuttle-ims-direct
  - shuttle-ims-capture
  - shuttle-ims-proteinGroups
  - shuttle-ims-peptides
  - shuttle-ims-summary
  - shuttle-ims-parameters
  - shuttle-ims-yat1
  - shuttle-ims-yat1pep
  - shuttle-ims-s288c
  - shuttle-ims-dl1
  - shuttle-ims-yat1signal
  - shuttle-ims-yat2
  - shuttle-ims-yat2mut
  - shuttle-ims-yat2seq
  - shuttle-ims-yat2signal
  - shuttle-ims-mdm
  - shuttle-ims-por
  - shuttle-ims-crc
  - shuttle-ims-crcmut
  - shuttle-ims-cat
  - shuttle-ims-catmut
  - shuttle-ims-catpep
  - cat2-termini-identity
  - cat2-termini-trunc
  - cat2-termini-design
  - cat2-termini-intact
  - cat2-termini-dc
  - cat2-termini-dn
  - cat2-termini-both
  - cat2-termini-mass
  - cat2-termini-ends
  - cat2-termini-list
  - cat2-termini-bounds
  - cat2-termini-partner
  - cat2-termini-pair
  - cat2-termini-mito-methods
  - pex14-cit2-id
  - pex14-cit2-mem
  - pex14-cit2-early
  - pex14-cit2-dock
  - pex14-cit2-allele
  - pex14-cit2-sites
  - pex14-cit2-tab1
  - pex14-cit2-tab4
  - yat2-site-cat
  - yat2-site-tag
  - yat2-site-yat
  - yat2-site-dl
  - yat2-site-site
  - yat2-site-cassettes
  - carnitine-balance-16846
  - carnitine-balance-23177
  - carnitine-balance-21137
  - carnitine-balance-ind750
  - carnitine-balance-imm904
  - carnitine-balance-acrntp
  - carnitine-balance-crntp
  - carnitine-balance-crncartp
  - source-bindings
  - cat2-extract-full
  - cat2-extract-short
  - cat2-extract-vin
  - cat2-extract-cassette
  - yat2-study-translations
  - cat2-extract-equation
  - cat2-extract-donor
  - cat2-extract-products
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The translated VIN13 Cat2 sequence matches all 34 printed peptide lines.
    It differs from S288C at six positions. Only L308M is shared with the separately
    tagged Cat2 cassette. Figure 32 compares extracts of glucose-grown FY23 with an
    empty vector, the full-length VIN13 construct and a construct lacking residues
    1–22 and the terminal AKL. The control gave no detectable activity.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  evidence_ids:
  - native
  - shuttle-fractions-cat2-ratios
  - shuttle-fractions-cat2-matrix
  - shuttle-fractions-classes
  - shuttle-fractions-cat2-annotation
  - shuttle-fractions-yat1-outer
  - shuttle-fractions-selection
  - shuttle-fractions-yat1-topology-rule
  - shuttle-fractions-integration
  - shuttle-fractions-mdm10-identity
  - shuttle-fractions-mdm10-outer
  - shuttle-fractions-separation
  - shuttle-fractions-cat2-identity
  - shuttle-fractions-crc1-identity
  - shuttle-fractions-crc1-inner
  - shuttle-fractions-crc1-combined
  - shuttle-fractions-yat1-identity
  - shuttle-fractions-pex5-identity
  - shuttle-fractions-pex5-pellet
  - shuttle-fractions-pex5-release
  - shuttle-fractions-pex5-estimate
  - shuttle-fractions-pex5-survey
  - shuttle-fractions-pool-method
  - shuttle-fractions-pex5-annotation
  - shuttle-fractions-pex5-gradient
  - shuttle-fractions-pex5-classifier
  - shuttle-fractions-markers
  - shuttle-fractions-raw-ratios
  - shuttle-fractions-outer-fraction
  - shuttle-fractions-pool-reference
  - shuttle-fractions-bait
  - shuttle-fractions-network
  - shuttle-fractions-scores
  - shuttle-fractions-cutoffs
  - shuttle-fractions-subset
  - shuttle-fractions-prior-rule
  - shuttle-fractions-subsets
  - shuttle-fractions-network-abstract
  - shuttle-fractions-pex5-abstract
  - oleate-genetics
  - oleate-readout
  - oleate-strains
  - oleate-plot
  - oleate-redox
  - oleate-text
  - apex-compartments
  - apex-yat1
  - apex-yat2
  - apex-controls
  - apex-run-key
  - apex-yat1-search
  - apex-yat2-search
  - apex-mock-peptide
  - shuttle-salt-locus
  - shuttle-salt-product
  - shuttle-salt-protein
  - shuttle-salt-pbs
  - shuttle-salt-activity
  - shuttle-salt-salt
  - shuttle-salt-potassium
  - shuttle-salt-polyol
  - shuttle-salt-deletion
  - shuttle-salt-retention
  - shuttle-salt-time
  - shuttle-salt-dosage
  - shuttle-salt-double
  - shuttle-salt-joint
  - shuttle-salt-symbols
  - shuttle-salt-fusion
  - shuttle-salt-reporter
  - shuttle-salt-blot
  - shuttle-salt-sodium-rna
  - shuttle-salt-kcl-rna
  - shuttle-salt-sorb-rna
  - shuttle-salt-nacl-uptake
  - shuttle-salt-construct
  - shuttle-salt-induction
  - shuttle-salt-bars
  - shuttle-salt-rna-limit
  - shuttle-rna-background
  - shuttle-rna-atlas
  - shuttle-rna-coding
  - shuttle-rna-key
  - shuttle-rna-counts
  - shuttle-rna-first
  - shuttle-rna-second
  - shuttle-rna-interaction
  - shuttle-rna-hnm
  - shuttle-rna-classification
  - shuttle-rna-diploid
  - shuttle-rna-strains
  - shuttle-rna-later
  - shuttle-rna-later-hnm
  - shuttle-rna-crosscheck
  - shuttle-rna-macro-methods
  - shuttle-rna-probe
  - shuttle-rna-early-wt
  - shuttle-rna-early-mutant
  - shuttle-hog1-identity
  - shuttle-hog1-sites
  - shuttle-hog1-kinase
  - shuttle-hog1-background
  - shuttle-hog1-recipient
  - shuttle-hog1-restoration
  - shuttle-hog1-time
  - shuttle-hog1-variant
  - shuttle-hog1-signal
  - shuttle-hog1-boundary
  - shuttle-hog1-gene
  - shuttle-hog1-strains
  - shuttle-hog1-model
  - shuttle-hog1-induction
  - shuttle-hog1-interaction
  - shuttle-hog1-separate
  - shuttle-hog1-ploidy
  - shuttle-hog1-pair
  - shuttle-hog1-response
  - shuttle-hog1-control
  - shuttle-cit2-cit2
  - shuttle-cit2-crd1
  - shuttle-cit2-ycat
  - shuttle-cit2-growth
  - shuttle-cit2-background
  - shuttle-cit2-intact
  - shuttle-cit2-lysed
  - shuttle-cit2-parallel
  - shuttle-cit2-pair
  - shuttle-cit2-marker
  - shuttle-cit2-transcript
  - shuttle-cit2-rescue
  - shuttle-cit2-assay
  - shuttle-cit2-cat
  - shuttle-cit2-oxidation
  - shuttle-cit2-crc
  - shuttle-cit2-supply
  - shuttle-cit2-oleate
  - shuttle-cit2-glucose
  - shuttle-cit2-acetate
  - shuttle-cit2-pdh
  - shuttle-cit2-plate
  - shuttle-cit2-liquid
  - shuttle-cit2-genetic
  - shuttle-cit2-peak
  - shuttle-cit2-pleiotropy
  - shuttle-cit2-locations
  - shuttle-cit2-synthase
  - shuttle-cit2-crdmem
  - shuttle-cit2-direction
  - shuttle-cit2-chem16452
  - shuttle-cit2-chem57288
  - shuttle-cit2-chem15377
  - shuttle-cit2-chem16947
  - shuttle-cit2-chem57287
  - shuttle-cit2-chem15378
  - shuttle-contact-pex
  - shuttle-contact-fzo
  - shuttle-contact-tag
  - shuttle-contact-pellet
  - shuttle-contact-number
  - shuttle-contact-screen
  - shuttle-contact-apposition
  - shuttle-contact-speed
  - shuttle-contact-trunc
  - shuttle-contact-pool
  - shuttle-contact-reporter
  - shuttle-contact-axis
  - shuttle-contact-control
  - shuttle-contact-deletions
  - shuttle-contact-wt
  - shuttle-contact-native
  - shuttle-contact-fluorescent
  - shuttle-contact-alleles
  - shuttle-contact-cell
  - shuttle-contact-counts
  - shuttle-contact-mixgen
  - shuttle-contact-mix
  - shuttle-contact-denominator
  - shuttle-contact-scores
  - shuttle-contact-dose
  - shuttle-contact-markers
  - shuttle-contact-series
  - shuttle-contact-model
  - reporter-alpha
  - reporter-mating
  - reporter-yat2-blue
  - reporter-yat2-validation
  - reporter-validation
  - reporter-gfp
  - reporter-diploid
  - reporter-score
  - reporter-cat2-split
  - reporter-oleate
  - reporter-sensitivity
  - reporter-crc1
  - reporter-counts
  - reporter-controls
  - reporter-blank
  - reporter-panel
  - reporter-calls
  - reporter-bias
  - reporter-preimport
  - mito-profile-summary
  - mito-profile-yat1
  - mito-profile-yat2
  - mito-profile-ycopy
  - mito-profile-cat-pure
  - mito-profile-crc-pure
  - mito-profile-copy
  - mito-profile-access
  - mito-profile-cat-access
  - mito-profile-crc-access
  - mito-profile-nterm
  - mito-profile-loop
  - mito-profile-cterm
  - mito-profile-helices
  - mito-profile-study
  - mito-profile-search
  - mito-profile-limits
  - mito-profile-crc-pair
  - mito-profile-cat-pair
  - mito-profile-cat-quant
  - mito-profile-carbon
  - mito-profile-sdh-pair
  - mito-profile-sdh-site
  - mito-profile-cat-id
  - mito-profile-article
  - mito-profile-methods
  - mito-profile-high
  - mito-profile-project
  - mito-profile-submito
  - mito-profile-runs
  - mito-profile-peptides
  - mito-profile-other
  - mito-profile-other-paper
  - crn-transfer-out
  - crn-transfer-outnd
  - crn-transfer-outmm
  - crn-transfer-outy
  - crn-transfer-in
  - crn-transfer-innd
  - crn-transfer-inmm
  - crn-transfer-iny
  - crn-transfer-both
  - crn-transfer-bothnd
  - crn-transfer-bothmm
  - crn-transfer-bothy
  - crn-transfer-identity
  - crn-transfer-source
  - crn-transfer-equiv
  - crn-transfer-balance
  - crn-transfer-modes
  - crn-transfer-mitond
  - crn-transfer-poolsnd
  - crn-transfer-mitomm
  - crn-transfer-poolsmm
  - crn-transfer-uptake
  - crn-transfer-yat
  - crn-transfer-older
  - crn-transfer-policy
  - crn-transfer-route
  - crn-transfer-pore
  - crn-transfer-pex11
  - crn-transfer-pex25
  - crn-transfer-membrane
  - crn-transfer-reporter
  - crn-transfer-carbonate
  - crn-transfer-gradient
  - crn-transfer-mito-ester
  - crn-transfer-mito-free
  - crn-transfer-mito-pair
  - crn-transfer-release
  - crn-direction-pda
  - crn-direction-mct
  - crn-direction-rtg
  - crn-direction-aerobic
  - crn-direction-population
  - crn-direction-inward
  - crn-direction-respiration
  - crn-direction-cassette
  - crn-direction-batch
  - crn-direction-intact
  - crn-direction-outward
  - crn-direction-lineage
  - crn-direction-parent
  - crn-direction-remove
  - crn-direction-sources
  - crn-direction-alleles
  - crn-direction-mctpair
  - crn-direction-rtgpair
  - crn-direction-yatpair
  - crn-direction-figure3
  - crn-direction-figure4
  - crn-direction-figure5
  - crn-direction-figure6
  - crn-direction-figure7
  - crn-direction-identity
  - crn-direction-acetate
  - yat-pool-acs
  - yat-pool-ligase
  - yat-pool-reaction
  - yat-pool-extract
  - yat-pool-rates
  - yat-pool-c2
  - yat-pool-act
  - yat-pool-site
  - yat-pool-shuttle
  - yat-pool-pool
  - yat-pool-protein
  - yat-pool-conflict
  - yat-pool-library
  - yat-pool-acs-pair
  - yat-pool-acs-screen
  - yat-pool-threshold
  - yat-pool-other
  - yat-pool-retest
  - yat-pool-union
  - yat-pool-origin
  - yat-pool-affinity
  - yat-pool-pull
  - yat-pool-bait
  - yat-pool-atlas-sd11
  - yat-pool-atlas-sd14
  - yat-pool-atlas-sd15
  - yat-pool-atlas-sd16
  - yat-pool-atlas-sd17
  - yat-pool-yat1-clone
  - yat-pool-yat2-clone
  - yat-pool-yat-intact
  - yat-pool-yat-outer
  - yat-pool-yat-ims-2
  - yat-pool-yat-ims-3
  - yat-pool-yat-ims-4
  - yat-pool-yat-ims-5
  - yat-pool-hypotheses
  - yat-surface-pool
  - yat-surface-sick1
  - yat-surface-reind
  - yat-surface-cat
  - yat-surface-cross
  - yat-surface-mdm
  - yat-surface-nomatch
  - yat-surface-matrix
  - yat-surface-missed
  - yat-surface-quant
  - yat-surface-r1
  - yat-surface-r2
  - yat-surface-cyt
  - yat-surface-htb
  - yat-surface-chr
  - yat-surface-integral
  - cit2-permeability-identity
  - cit2-permeability-solute
  - cit2-permeability-function
  - cit2-permeability-origin
  - cit2-permeability-induction
  - cit2-permeability-citrate
  - cit2-permeability-range
  - cit2-permeability-polarity
  - cit2-permeability-supply
  - cit2-permeability-model
  - cit2-permeability-product
  - translation-fraction
  - translation-arrest
  - translation-probe
  - translation-calls
  - translation-record
  - translation-recordset
  - translation-classification
  - translation-catms
  - translation-crcms
  - translation-yat2rec
  - translation-yat1rec
  - translation-YAT1
  - translation-YAT1id
  - translation-YAT1frac
  - translation-YAT1rib
  - translation-YAT2
  - translation-YAT2id
  - translation-YAT2frac
  - translation-YAT2rib
  - translation-CAT2
  - translation-CAT2id
  - translation-CAT2frac
  - translation-CAT2rib
  - translation-CRC1
  - translation-CRC1id
  - translation-CRC1frac
  - translation-CRC1rib
  - translation-GSM1495501
  - translation-rna-si
  - translation-rna-09
  - translation-rna-10
  - translation-complex-extra
  - crc1-access-oleate
  - crc1-access-ester
  - crc1-access-carbon
  - crc1-access-setup
  - crc1-access-method
  - crc1-access-dose
  - crc1-access-probes
  - crc1-access-damage
  - crc1-access-repeat
  - crc1-access-bars
  - crc1-access-table
  - crc1-access-erratum
  - crc1-access-marker-preparation
  - crc1-access-ester-preparation
  - crc1-access-panels
  - crc1-access-porin
  - carnitine-competition-dform
  - carnitine-competition-esterform
  - carnitine-competition-entry
  - carnitine-competition-dose
  - carnitine-competition-competition
  - carnitine-competition-separate
  - carnitine-competition-vesicles
  - carnitine-competition-esters
  - carnitine-competition-carrier
  - carnitine-competition-gene
  - carnitine-competition-strain
  - carnitine-competition-density
  - carnitine-competition-late
  - carnitine-competition-oxidation
  - carnitine-competition-plasmids
  - carnitine-competition-growth
  - carnitine-competition-expression
  - carnitine-competition-reference
  - carnitine-competition-tracer
  - carnitine-competition-deletions
  - ach1-acetate-gene
  - ach1-acetate-locations
  - ach1-acetate-functions
  - ach1-acetate-fraction
  - ach1-acetate-mutants
  - ach1-acetate-transfer
  - ach1-acetate-acetate
  - ach1-acetate-tracer
  - ach1-acetate-total
  - ach1-acetate-interpret
  - ach1-acetate-supplement
  - ach1-acetate-loss
  - ach1-acetate-rescue
  - ach1-acetate-model
  - ach1-acetate-double
  - ach1-acetate-ethanol
  - ach1-acetate-rq
  - ach1-acetate-lineages
  - ach1-acetate-sc
  - ach1-acetate-succ
  - ach1-acetate-fs
  - ach1-acetate-fp
  - ach1-acetate-rs
  - ach1-acetate-rp
  - ach1-acetate-hs
  - ach1-acetate-hp
  - ach1-sorbate
  - ach1-pdh
  - hnm-control-locus
  - hnm-control-protein
  - hnm-control-disrupt
  - hnm-control-phase
  - hnm-control-chem
  - hnm-control-trace
  - hnm-control-amounts
  - hnm-control-intervals
  - hnm-control-paired
  - hnm-control-competition
  - hnm-control-tag
  - hnm-control-turnover
  - hnm-control-delivery
  - hnm-control-rate
  - hnm-control-end4
  - hnm-control-control
  - hnm-control-kinase
  - hnm-control-blot
  - hnm-control-stress
  - uptake-tracer-panel
  - hnm1-agp2-deletion-comparison
  - cat-target-uptake
  - cat-target-bands
  - cat-target-gene
  - cat-target-hnm1
  - hnm1-surface-images
  - cit2-salt-gene
  - cit2-salt-cit
  - cit2-salt-rtg1
  - cit2-salt-rtg3
  - cit2-salt-rtg2
  - cit2-salt-hog
  - cit2-salt-salt
  - cit2-salt-strain
  - cit2-salt-northern
  - cit2-salt-rtg2blot
  - cit2-salt-contrast
  - cit2-salt-reporter
  - cit2-salt-nucleus
  - cit2-salt-chip
  - cit2-salt-kinase
  - cit2-salt-rtg1tag
  - cit2-salt-hogtag
  - cit2-salt-gst
  - cit2-salt-t60
  - cit2-salt-t60rna
  - cit2-salt-five
  - cit2-salt-mobility
  - cit2-salt-fiveRNA
  - cit2-salt-occupancy
  - cit2-salt-joint
  - cit2-salt-long
  - cit2-salt-late
  - cit2-salt-activity
  - cit2-salt-bars
  - cit2-salt-pool
  - cit2-salt-small
  - cit2-salt-competition
  - por1-por
  - por1-pore
  - por1-map
  - por1-strain
  - por1-array
  - por1-contrast
  - por1-dna
  - por1-method
  - por1-basal
  - por1-recovery
  - por1-low
  - por1-model
  - por1-control
  - por1-schematic
  - por1-citrate
  - por1-crc1
  - por1-cit2
  - por1-yat1
  - por1-cat2
  - por1-yat2
  - por1-hnm1
  - yat2-swiegers-original
  - yat2-same-laboratory-assays
  - asa-compound
  - asa-strain
  - asa-pcr
  - asa-extract
  - asa-citrate
  - asa-design
  - asa-cat2
  - asa-cat2-data
  - asa-yat2
  - asa-yat2-data
  - asa-crc1
  - asa-crc1-data
  - asa-cit2
  - asa-cit2-data
  - asa-agp2
  - asa-agp2-data
  - yat2-cenpk-extracts
  - shuttle-ims-design
  - shuttle-ims-stress
  - shuttle-ims-key
  - shuttle-ims-direct
  - shuttle-ims-capture
  - shuttle-ims-proteinGroups
  - shuttle-ims-peptides
  - shuttle-ims-summary
  - shuttle-ims-parameters
  - shuttle-ims-yat1
  - shuttle-ims-yat1pep
  - shuttle-ims-s288c
  - shuttle-ims-dl1
  - shuttle-ims-yat1signal
  - shuttle-ims-yat2
  - shuttle-ims-yat2mut
  - shuttle-ims-yat2seq
  - shuttle-ims-yat2signal
  - shuttle-ims-mdm
  - shuttle-ims-por
  - shuttle-ims-crc
  - shuttle-ims-crcmut
  - shuttle-ims-cat
  - shuttle-ims-catmut
  - shuttle-ims-catpep
  - fy23-gfp-imaging
  - crc1-exchange-class
  - cat-target-crc1
  - cat2-proximity-comparison
  - cat2-termini-identity
  - cat2-termini-trunc
  - cat2-termini-design
  - cat2-termini-intact
  - cat2-termini-dc
  - cat2-termini-dn
  - cat2-termini-both
  - cat2-termini-mass
  - cat2-termini-ends
  - cat2-termini-list
  - cat2-termini-bounds
  - cat2-termini-partner
  - cat2-termini-pair
  - cat2-termini-mito-methods
  - cat2-termini-count
  - cat2-termini-normal
  - cat2-termini-early
  - cat2-termini-span
  - cat2-termini-filter
  - cat2-termini-pride-evidence
  - cat2-termini-yat1
  - cat2-termini-allele
  - cat2-termini-yat2
  - cat2-termini-mut
  - pex14-cit2-id
  - pex14-cit2-mem
  - pex14-cit2-early
  - pex14-cit2-dock
  - pex14-cit2-allele
  - pex14-cit2-sites
  - pex14-cit2-tab1
  - pex14-cit2-tab4
  - pex14-cit2-screen
  - pex14-cit2-cat
  - pex14-cit2-glucose
  - pex14-cit2-oleate
  - pex14-cit2-cells
  - pex14-cit2-pellet
  - pex14-cit2-supernatant
  - pex14-cit2-control
  - pex14-cit2-fig5
  - pex14-cit2-sup4
  - pex14-cit2-sup5
  - pex14-cit2-growth
  - pex14-cit2-ethanol
  - pex14-cit2-extra
  - pex14-cit2-rescue
  - pex14-cit2-fig3
  - pex14-cit2-fig6
  - pex14-cit2-sup6
  - pex14-cit2-sup7
  - pex14-cit2-pull
  - pex14-cit2-complex
  - pex14-cit2-fig4
  - pex14-cit2-yat1
  - pex14-cit2-yat2
  - pex14-cit2-cit2
  - pex14-cit2-cat2
  - yat2-site-rates
  - yat2-site-alignment
  - yat2-site-binding
  - yat2-site-validation
  - yat2-site-cat
  - yat2-site-tag
  - yat2-site-yat
  - yat2-site-dl
  - yat2-site-site
  - yat2-site-cassettes
  - carnitine-balance-16846
  - carnitine-balance-23177
  - carnitine-balance-21137
  - carnitine-balance-ind750
  - carnitine-balance-imm904
  - carnitine-balance-acrntp
  - carnitine-balance-crntp
  - carnitine-balance-crncartp
  - cat2-extract-full
  - cat2-extract-short
  - cat2-extract-vin
  - cat2-extract-cassette
  - yat2-study-translations
  - cat2-extract-lysate
  - cat2-extract-ratio
  - cat2-extract-panel
  - cat2-extract-conflict
  - fy23-cat2-background
  - fy23-cat2-background-controls
  - cat2-extract-equation
  - cat2-extract-donor
  - cat2-extract-products
  - cat2-extract-contact
  - cat2-extract-rates
  - cat2-extract-catmap
  - cat2-extract-yatmap
  - cat2-extract-uncertain
  dimensions:
  - name: evidence_tier
    value: Extract activities and relative donor preferences
    definition: Figure 32 reports rates per mg of protein in extracts. Figure 35 reports
      fractions of the activity with acetyl-CoA. The earlier negative control used
      a cat2 deletion and galactose induction.
    evidence_ids:
    - cat2-extract-lysate
    - cat2-extract-ratio
    - cat2-extract-panel
    - cat2-extract-conflict
    - fy23-cat2-background
    - fy23-cat2-background-controls
  - name: taxon_condition
    value: VIN13, FY23 and S288C
    definition: VIN13 supplied the allele and FY23 was the host. Sequence comparison
      with S288C distinguishes the allele from the reference and from the separate
      tagged cassette. The construct names do not identify the compartment of the
      measured reaction.
    evidence_ids:
    - cat2-extract-full
    - cat2-extract-short
    - cat2-extract-vin
    - cat2-extract-cassette
    - yat2-site-tag
    - yat2-study-translations
    - cat2-extract-lysate
  - name: source_object
    value: Forward acetyl transfer in an extract
    definition: Rhea 21137 supplies one each of acetyl-CoA and carnitine as inputs
      and one each of the ester and CoA as products. This is the same conversion as
      the peroxisomal model. The two descriptions must not be added together when
      calculating shuttle flux.
    evidence_ids:
    - cat2-extract-equation
    - cat2-extract-donor
    - cat2-extract-products
    - carnitine-balance-21137
    - cat2-extract-lysate
    - cat2-extract-ratio
  - name: component_role
    value: Mouse contacts and yeast function
    definition: Mouse Ser554 contacts the acetyl carbonyl oxygen and Met564 lies near
      the methyl group. Across four scoring choices, Ser554 aligns consistently to
      Cat2 Ser596 and Yat1 Ser586. Direct and indirect alignments give three possible
      positions for Yat2. Only the histidine comparison consistently gives Yat2 Ser419.
    evidence_ids:
    - cat2-extract-contact
    - cat2-extract-rates
    - cat2-extract-catmap
    - cat2-extract-yatmap
    - cat2-extract-uncertain
    - yat2-site-site
    - yat2-site-validation
    - yat2-site-binding
    - yat2-site-alignment
    - yat2-site-rates
  details: The activity ratio of 298 to 62 is about 4.8. That ratio can reflect protein
    abundance or recovery as well as catalysis. Figure 35 uses a different denominator
    by setting the acetyl-CoA activity to 100% for each series. Both series favor
    acetyl-CoA, but they cannot give an absolute activity ratio for Y606G. The text
    and caption say cyt while the key says mit. I retained the chain preference without
    assigning this comparison to a targeting form. In mouse enzyme, the catalytic
    efficiency with acetyl-CoA fell from 4.7 to 0.043 million per molar per second
    for S554A. The aligned yeast residue depends on the comparison for Yat2.
- assessment_id: remaining-gaps
  area: completeness
  topic: Reassessment of previous findings and remaining evidence gaps
  outcome: concern
  summary: The activity comparison identifies a contribution from Cat2 in the extracts.
    It cannot establish the contribution of Yat2 to acetyl transfer, which membrane
    bears Yat1 or how the ester crosses the peroxisomal and mitochondrial outer membranes.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  evidence_ids:
  - native
  - shuttle-fractions-cat2-ratios
  - shuttle-fractions-cat2-matrix
  - shuttle-fractions-classes
  - shuttle-fractions-cat2-annotation
  - shuttle-fractions-yat1-outer
  - shuttle-fractions-selection
  - shuttle-fractions-yat1-topology-rule
  - shuttle-fractions-integration
  - shuttle-fractions-mdm10-identity
  - shuttle-fractions-mdm10-outer
  - shuttle-fractions-separation
  - shuttle-fractions-cat2-identity
  - shuttle-fractions-crc1-identity
  - shuttle-fractions-crc1-inner
  - shuttle-fractions-crc1-combined
  - shuttle-fractions-yat1-identity
  - shuttle-fractions-pex5-identity
  - shuttle-fractions-pex5-pellet
  - shuttle-fractions-pex5-release
  - shuttle-fractions-pex5-estimate
  - shuttle-fractions-pex5-survey
  - shuttle-fractions-pool-method
  - shuttle-fractions-pex5-annotation
  - shuttle-fractions-pex5-gradient
  - shuttle-fractions-pex5-classifier
  - shuttle-fractions-markers
  - shuttle-fractions-raw-ratios
  - shuttle-fractions-outer-fraction
  - shuttle-fractions-pool-reference
  - shuttle-fractions-bait
  - shuttle-fractions-network
  - shuttle-fractions-scores
  - shuttle-fractions-cutoffs
  - shuttle-fractions-subset
  - shuttle-fractions-prior-rule
  - shuttle-fractions-subsets
  - shuttle-fractions-network-abstract
  - shuttle-fractions-pex5-abstract
  - predecessor
  - oleate-genetics
  - oleate-readout
  - oleate-strains
  - oleate-plot
  - oleate-redox
  - oleate-text
  - apex-compartments
  - apex-yat1
  - apex-yat2
  - apex-controls
  - apex-run-key
  - apex-yat1-search
  - apex-yat2-search
  - apex-mock-peptide
  - shuttle-salt-locus
  - shuttle-salt-product
  - shuttle-salt-protein
  - shuttle-salt-pbs
  - shuttle-salt-activity
  - shuttle-salt-salt
  - shuttle-salt-potassium
  - shuttle-salt-polyol
  - shuttle-salt-deletion
  - shuttle-salt-retention
  - shuttle-salt-time
  - shuttle-salt-dosage
  - shuttle-salt-double
  - shuttle-salt-joint
  - shuttle-salt-symbols
  - shuttle-salt-fusion
  - shuttle-salt-reporter
  - shuttle-salt-blot
  - shuttle-salt-sodium-rna
  - shuttle-salt-kcl-rna
  - shuttle-salt-sorb-rna
  - shuttle-salt-nacl-uptake
  - shuttle-salt-construct
  - shuttle-salt-induction
  - shuttle-salt-bars
  - shuttle-salt-rna-limit
  - shuttle-rna-background
  - shuttle-rna-atlas
  - shuttle-rna-coding
  - shuttle-rna-key
  - shuttle-rna-counts
  - shuttle-rna-first
  - shuttle-rna-second
  - shuttle-rna-interaction
  - shuttle-rna-hnm
  - shuttle-rna-classification
  - shuttle-rna-diploid
  - shuttle-rna-strains
  - shuttle-rna-later
  - shuttle-rna-later-hnm
  - shuttle-rna-crosscheck
  - shuttle-rna-macro-methods
  - shuttle-rna-probe
  - shuttle-rna-early-wt
  - shuttle-rna-early-mutant
  - shuttle-hog1-identity
  - shuttle-hog1-sites
  - shuttle-hog1-kinase
  - shuttle-hog1-background
  - shuttle-hog1-recipient
  - shuttle-hog1-restoration
  - shuttle-hog1-time
  - shuttle-hog1-variant
  - shuttle-hog1-signal
  - shuttle-hog1-boundary
  - shuttle-hog1-gene
  - shuttle-hog1-strains
  - shuttle-hog1-model
  - shuttle-hog1-induction
  - shuttle-hog1-interaction
  - shuttle-hog1-separate
  - shuttle-hog1-ploidy
  - shuttle-hog1-pair
  - shuttle-hog1-response
  - shuttle-hog1-control
  - shuttle-cit2-cit2
  - shuttle-cit2-crd1
  - shuttle-cit2-ycat
  - shuttle-cit2-growth
  - shuttle-cit2-background
  - shuttle-cit2-intact
  - shuttle-cit2-lysed
  - shuttle-cit2-parallel
  - shuttle-cit2-pair
  - shuttle-cit2-marker
  - shuttle-cit2-transcript
  - shuttle-cit2-rescue
  - shuttle-cit2-assay
  - shuttle-cit2-cat
  - shuttle-cit2-oxidation
  - shuttle-cit2-crc
  - shuttle-cit2-supply
  - shuttle-cit2-oleate
  - shuttle-cit2-glucose
  - shuttle-cit2-acetate
  - shuttle-cit2-pdh
  - shuttle-cit2-plate
  - shuttle-cit2-liquid
  - shuttle-cit2-genetic
  - shuttle-cit2-peak
  - shuttle-cit2-pleiotropy
  - shuttle-cit2-locations
  - shuttle-cit2-synthase
  - shuttle-cit2-crdmem
  - shuttle-cit2-direction
  - shuttle-cit2-chem16452
  - shuttle-cit2-chem57288
  - shuttle-cit2-chem15377
  - shuttle-cit2-chem16947
  - shuttle-cit2-chem57287
  - shuttle-cit2-chem15378
  - shuttle-contact-pex
  - shuttle-contact-fzo
  - shuttle-contact-tag
  - shuttle-contact-pellet
  - shuttle-contact-number
  - shuttle-contact-screen
  - shuttle-contact-apposition
  - shuttle-contact-speed
  - shuttle-contact-trunc
  - shuttle-contact-pool
  - shuttle-contact-reporter
  - shuttle-contact-axis
  - shuttle-contact-control
  - shuttle-contact-deletions
  - shuttle-contact-wt
  - shuttle-contact-native
  - shuttle-contact-fluorescent
  - shuttle-contact-alleles
  - shuttle-contact-cell
  - shuttle-contact-counts
  - shuttle-contact-mixgen
  - shuttle-contact-mix
  - shuttle-contact-denominator
  - shuttle-contact-scores
  - shuttle-contact-dose
  - shuttle-contact-markers
  - shuttle-contact-series
  - shuttle-contact-model
  - reporter-alpha
  - reporter-mating
  - reporter-yat2-blue
  - reporter-yat2-validation
  - reporter-validation
  - reporter-gfp
  - reporter-diploid
  - reporter-score
  - reporter-cat2-split
  - reporter-oleate
  - reporter-sensitivity
  - reporter-crc1
  - reporter-counts
  - reporter-controls
  - reporter-blank
  - reporter-panel
  - reporter-calls
  - reporter-bias
  - reporter-preimport
  - mito-profile-summary
  - mito-profile-yat1
  - mito-profile-yat2
  - mito-profile-ycopy
  - mito-profile-cat-pure
  - mito-profile-crc-pure
  - mito-profile-copy
  - mito-profile-access
  - mito-profile-cat-access
  - mito-profile-crc-access
  - mito-profile-nterm
  - mito-profile-loop
  - mito-profile-cterm
  - mito-profile-helices
  - mito-profile-study
  - mito-profile-search
  - mito-profile-limits
  - mito-profile-crc-pair
  - mito-profile-cat-pair
  - mito-profile-cat-quant
  - mito-profile-carbon
  - mito-profile-sdh-pair
  - mito-profile-sdh-site
  - mito-profile-cat-id
  - mito-profile-article
  - mito-profile-methods
  - mito-profile-high
  - mito-profile-project
  - mito-profile-submito
  - mito-profile-runs
  - mito-profile-peptides
  - mito-profile-other
  - mito-profile-other-paper
  - crn-transfer-out
  - crn-transfer-outnd
  - crn-transfer-outmm
  - crn-transfer-outy
  - crn-transfer-in
  - crn-transfer-innd
  - crn-transfer-inmm
  - crn-transfer-iny
  - crn-transfer-both
  - crn-transfer-bothnd
  - crn-transfer-bothmm
  - crn-transfer-bothy
  - crn-transfer-identity
  - crn-transfer-source
  - crn-transfer-equiv
  - crn-transfer-balance
  - crn-transfer-modes
  - crn-transfer-mitond
  - crn-transfer-poolsnd
  - crn-transfer-mitomm
  - crn-transfer-poolsmm
  - crn-transfer-uptake
  - crn-transfer-yat
  - crn-transfer-older
  - crn-transfer-policy
  - crn-transfer-route
  - crn-transfer-pore
  - crn-transfer-pex11
  - crn-transfer-pex25
  - crn-transfer-membrane
  - crn-transfer-reporter
  - crn-transfer-carbonate
  - crn-transfer-gradient
  - crn-transfer-mito-ester
  - crn-transfer-mito-free
  - crn-transfer-mito-pair
  - crn-transfer-release
  - crn-direction-pda
  - crn-direction-mct
  - crn-direction-rtg
  - crn-direction-aerobic
  - crn-direction-population
  - crn-direction-inward
  - crn-direction-respiration
  - crn-direction-cassette
  - crn-direction-batch
  - crn-direction-intact
  - crn-direction-outward
  - crn-direction-lineage
  - crn-direction-parent
  - crn-direction-remove
  - crn-direction-sources
  - crn-direction-alleles
  - crn-direction-mctpair
  - crn-direction-rtgpair
  - crn-direction-yatpair
  - crn-direction-figure3
  - crn-direction-figure4
  - crn-direction-figure5
  - crn-direction-figure6
  - crn-direction-figure7
  - crn-direction-identity
  - crn-direction-acetate
  - yat-pool-acs
  - yat-pool-ligase
  - yat-pool-reaction
  - yat-pool-extract
  - yat-pool-rates
  - yat-pool-c2
  - yat-pool-act
  - yat-pool-site
  - yat-pool-shuttle
  - yat-pool-pool
  - yat-pool-protein
  - yat-pool-conflict
  - yat-pool-library
  - yat-pool-acs-pair
  - yat-pool-acs-screen
  - yat-pool-threshold
  - yat-pool-other
  - yat-pool-retest
  - yat-pool-union
  - yat-pool-origin
  - yat-pool-affinity
  - yat-pool-pull
  - yat-pool-bait
  - yat-pool-atlas-sd11
  - yat-pool-atlas-sd14
  - yat-pool-atlas-sd15
  - yat-pool-atlas-sd16
  - yat-pool-atlas-sd17
  - yat-pool-yat1-clone
  - yat-pool-yat2-clone
  - yat-pool-yat-intact
  - yat-pool-yat-outer
  - yat-pool-yat-ims-2
  - yat-pool-yat-ims-3
  - yat-pool-yat-ims-4
  - yat-pool-yat-ims-5
  - yat-pool-hypotheses
  - yat-surface-pool
  - yat-surface-sick1
  - yat-surface-reind
  - yat-surface-cat
  - yat-surface-cross
  - yat-surface-mdm
  - yat-surface-nomatch
  - yat-surface-matrix
  - yat-surface-missed
  - yat-surface-quant
  - yat-surface-r1
  - yat-surface-r2
  - yat-surface-cyt
  - yat-surface-htb
  - yat-surface-chr
  - yat-surface-integral
  - cit2-permeability-identity
  - cit2-permeability-solute
  - cit2-permeability-function
  - cit2-permeability-origin
  - cit2-permeability-induction
  - cit2-permeability-citrate
  - cit2-permeability-range
  - cit2-permeability-polarity
  - cit2-permeability-supply
  - cit2-permeability-model
  - cit2-permeability-product
  - translation-fraction
  - translation-arrest
  - translation-probe
  - translation-calls
  - translation-record
  - translation-recordset
  - translation-classification
  - translation-catms
  - translation-crcms
  - translation-yat2rec
  - translation-yat1rec
  - translation-YAT1
  - translation-YAT1id
  - translation-YAT1frac
  - translation-YAT1rib
  - translation-YAT2
  - translation-YAT2id
  - translation-YAT2frac
  - translation-YAT2rib
  - translation-CAT2
  - translation-CAT2id
  - translation-CAT2frac
  - translation-CAT2rib
  - translation-CRC1
  - translation-CRC1id
  - translation-CRC1frac
  - translation-CRC1rib
  - translation-GSM1495501
  - translation-rna-si
  - translation-rna-09
  - translation-rna-10
  - translation-complex-extra
  - crc1-access-oleate
  - crc1-access-ester
  - crc1-access-carbon
  - crc1-access-setup
  - crc1-access-method
  - crc1-access-dose
  - crc1-access-probes
  - crc1-access-damage
  - crc1-access-repeat
  - crc1-access-bars
  - crc1-access-table
  - crc1-access-erratum
  - crc1-access-marker-preparation
  - crc1-access-ester-preparation
  - crc1-access-panels
  - crc1-access-porin
  - carnitine-competition-dform
  - carnitine-competition-esterform
  - carnitine-competition-entry
  - carnitine-competition-dose
  - carnitine-competition-competition
  - carnitine-competition-separate
  - carnitine-competition-vesicles
  - carnitine-competition-esters
  - carnitine-competition-carrier
  - carnitine-competition-gene
  - carnitine-competition-strain
  - carnitine-competition-density
  - carnitine-competition-late
  - carnitine-competition-oxidation
  - carnitine-competition-plasmids
  - carnitine-competition-growth
  - carnitine-competition-expression
  - carnitine-competition-reference
  - carnitine-competition-tracer
  - carnitine-competition-deletions
  - ach1-acetate-transfer
  - ach1-acetate-tracer
  - ach1-acetate-total
  - ach1-acetate-interpret
  - ach1-acetate-model
  - ach1-acetate-double
  - ach1-acetate-ethanol
  - ach1-acetate-rq
  - ach1-acetate-lineages
  - ach1-acetate-loss
  - ach1-acetate-rescue
  - hnm-control-locus
  - hnm-control-protein
  - hnm-control-disrupt
  - hnm-control-phase
  - hnm-control-chem
  - hnm-control-trace
  - hnm-control-amounts
  - hnm-control-intervals
  - hnm-control-paired
  - hnm-control-competition
  - hnm-control-tag
  - hnm-control-turnover
  - hnm-control-delivery
  - hnm-control-rate
  - hnm-control-end4
  - hnm-control-control
  - hnm-control-kinase
  - hnm-control-blot
  - hnm-control-stress
  - uptake-tracer-panel
  - hnm1-agp2-deletion-comparison
  - cat-target-uptake
  - cat-target-bands
  - cat-target-gene
  - cat-target-hnm1
  - hnm1-surface-images
  - cit2-salt-gene
  - cit2-salt-cit
  - cit2-salt-strain
  - cit2-salt-northern
  - cit2-salt-rtg2blot
  - cit2-salt-contrast
  - cit2-salt-long
  - cit2-salt-late
  - cit2-salt-activity
  - cit2-salt-bars
  - cit2-salt-pool
  - cit2-salt-small
  - cit2-salt-competition
  - yat2-swiegers-original
  - yat2-same-laboratory-assays
  - por1-map
  - por1-strain
  - por1-contrast
  - por1-dna
  - por1-hnm1
  - por1-crc1
  - por1-cit2
  - por1-method
  - por1-recovery
  - por1-control
  - por1-model
  - yat2-cenpk-extracts
  - por1-yat2
  - asa-strain
  - asa-cat2
  - asa-yat2
  - asa-crc1
  - asa-agp2
  - asa-cit2
  - asa-pcr
  - asa-extract
  - asa-citrate
  - shuttle-ims-design
  - shuttle-ims-stress
  - shuttle-ims-key
  - shuttle-ims-direct
  - shuttle-ims-capture
  - shuttle-ims-proteinGroups
  - shuttle-ims-peptides
  - shuttle-ims-summary
  - shuttle-ims-parameters
  - shuttle-ims-yat1
  - shuttle-ims-yat1pep
  - shuttle-ims-s288c
  - shuttle-ims-dl1
  - shuttle-ims-yat1signal
  - shuttle-ims-yat2
  - shuttle-ims-yat2mut
  - shuttle-ims-yat2seq
  - shuttle-ims-yat2signal
  - shuttle-ims-mdm
  - shuttle-ims-por
  - shuttle-ims-crc
  - shuttle-ims-crcmut
  - shuttle-ims-cat
  - shuttle-ims-catmut
  - shuttle-ims-catpep
  - fy23-gfp-imaging
  - crc1-exchange-class
  - cat-target-crc1
  - cat2-proximity-comparison
  - cat2-termini-identity
  - cat2-termini-trunc
  - cat2-termini-design
  - cat2-termini-intact
  - cat2-termini-dc
  - cat2-termini-dn
  - cat2-termini-both
  - cat2-termini-mass
  - cat2-termini-ends
  - cat2-termini-list
  - cat2-termini-bounds
  - cat2-termini-partner
  - cat2-termini-pair
  - cat2-termini-mito-methods
  - cat2-termini-count
  - cat2-termini-normal
  - cat2-termini-early
  - cat2-termini-span
  - cat2-termini-filter
  - cat2-termini-pride-evidence
  - cat2-termini-yat1
  - cat2-termini-allele
  - cat2-termini-yat2
  - cat2-termini-mut
  - pex14-cit2-id
  - pex14-cit2-mem
  - pex14-cit2-early
  - pex14-cit2-dock
  - pex14-cit2-allele
  - pex14-cit2-sites
  - pex14-cit2-tab1
  - pex14-cit2-tab4
  - pex14-cit2-screen
  - pex14-cit2-cat
  - pex14-cit2-glucose
  - pex14-cit2-oleate
  - pex14-cit2-cells
  - pex14-cit2-pellet
  - pex14-cit2-supernatant
  - pex14-cit2-control
  - pex14-cit2-fig5
  - pex14-cit2-sup4
  - pex14-cit2-sup5
  - pex14-cit2-growth
  - pex14-cit2-ethanol
  - pex14-cit2-extra
  - pex14-cit2-rescue
  - pex14-cit2-fig3
  - pex14-cit2-fig6
  - pex14-cit2-sup6
  - pex14-cit2-sup7
  - pex14-cit2-pull
  - pex14-cit2-complex
  - pex14-cit2-fig4
  - pex14-cit2-yat1
  - pex14-cit2-yat2
  - pex14-cit2-cit2
  - pex14-cit2-cat2
  - yat2-site-rates
  - yat2-site-alignment
  - yat2-site-binding
  - yat2-site-validation
  - yat2-site-cat
  - yat2-site-tag
  - yat2-site-yat
  - yat2-site-dl
  - yat2-site-site
  - yat2-site-cassettes
  - carnitine-balance-16846
  - carnitine-balance-23177
  - carnitine-balance-21137
  - carnitine-balance-ind750
  - carnitine-balance-imm904
  - carnitine-balance-acrntp
  - carnitine-balance-crntp
  - carnitine-balance-crncartp
  - cat2-extract-lysate
  - cat2-extract-ratio
  - cat2-extract-panel
  - cat2-extract-conflict
  - fy23-cat2-background
  - fy23-cat2-background-controls
  - cat2-extract-contact
  - cat2-extract-rates
  - cat2-extract-catmap
  - cat2-extract-yatmap
  - cat2-extract-uncertain
  - cat2-extract-full
  - cat2-extract-short
  - cat2-extract-equation
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: All 221 graph links resolve to the expected entries, including separate
    links for the two forms of Cat2 tested in FY23. The export retains 2,389 direct
    and 328 endpoint evidence entries. The other 20,901 edges, all 6,876 pre-existing
    nodes and the protein mappings remain unchanged.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  evidence_ids:
  - projection
  - source-bindings
findings:
- finding_id: yat2-catalysis
  issue_key: carnitine-shuttle-20261212-yat2-catalysis
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Cytosolic Yat2 and its conditional shuttle role are established, while direct
    catalysis remains unresolved
  description: Yat2 with an alpha tag gave a blue colony with the matrix reporter.
    Other GFP fusions gave a cytosolic signal. Growth and total extract activity do
    not identify a specific catalyst. Earlier experiments reported activity below
    detection for two expression constructs and for the strain retaining only YAT2
    among the three candidates.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  field_paths:
  - reactions[gomodel:YeastPathways_PWY3O-4/6a46ef0600000742]
  - description
  - mechanistic_edges[id=edge-009]
  - mechanistic_edges[id=yat-imaging-yat2]
  - mechanistic_edges[id=yat-shuttle-growth-yat2]
  - mechanistic_edges[id=yat2-variant-shuttle-phenotype]
  - mechanistic_edges[id=edge-001]
  - mechanistic_edges[id=location-d83c0d11c76d]
  - mechanistic_edges[id=yat2-matrix-complementation]
  - references[id=PMID:37296670]
  - references[id=DOI:10.3390/cells12111550]
  - references[id=PMID:41400464]
  - references[id=DOI:10.7554/eLife.98889]
  - references[id=DOI:10.1016/j.celrep.2017.06.014]
  - references[id=PMID:32332106]
  - references[id=DOI:10.1074/mcp.RA120.002028]
  - references[id=BiGG:iMM904]
  - references[id=BiGG:iND750]
  - mechanistic_edges[id=mct1-shuttle-dependent-growth]
  - mechanistic_edges[id=rtg2-shuttle-dependent-growth]
  - references[id=PMID:27143389]
  - references[id=UniProtKB:P32608]
  - references[id=UniProtKB:Q12283]
  - mechanistic_edges[id=edge-016]
  - mechanistic_edges[id=yat-shuttle-growth-yat1]
  - references[id=PMID:37968396]
  - references[id=DOI:10.1038/s41586-023-06739-5]
  - references[id=PMID:41935050]
  - references[id=DOI:10.1038/s41467-026-70942-x]
  - references[id=PMID:18719252]
  - references[id=DOI:10.1111/febs.15007]
  - references[id=PMID:31323700]
  - references[id=PMID:16407407]
  - mechanistic_edges[id=yat2-gene-product]
  - participants[id=Entrez:856745]
  - references[id=DOI:10.1073/pnas.1921408117]
  - references[id=DOI:10.1126/science.1257522]
  - references[id=DOI:10.1371/journal.pone.0002293]
  - references[id=Entrez:856745]
  - references[id=PMID:18523582]
  - references[id=PMID:25378625]
  - references[id=PMID:32907940]
  - references[id=PMID:36697829]
  - references[id=UniProtKB:P40017]
  - mechanistic_edges[id=por1-yat2-expression]
  - mechanistic_edges[id=carnitine-respiratory-recovery]
  - mechanistic_edges[id=aspirin-yat2-expression]
  - mechanistic_edges[id=aspirin-cat2-expression]
  - mechanistic_edges[id=yat2-ims-proximity]
  - participants[id=GO:0005758]
  - references[id=PMID:40524011]
  - references[id=DOI:10.1038/s44318-025-00486-1]
  - references[id=PMID:33042991]
  - references[id=DOI:10.3389/fcell.2020.549451]
  - mechanistic_edges[id=edge-003]
  - mechanistic_edges[id=edge-004]
  - references[id=UniProtKB:P32796]
  - references[id=DOI:10.1128/mBio.00520-16]
  - references[id=UniProtKB:P80235]
  - references[id=NCBIProtein:CAA52647.1]
  - references[id=DOI:10.2210/pdb2h3p/pdb]
  - references[id=PMID:16870616]
  - mechanistic_edges[id=yat1-coa-for-acetate-activation]
  - mechanistic_edges[id=edge-002]
  - mechanistic_edges[id=edge-010]
  - mechanistic_edges[id=edge-006]
  - mechanistic_edges[id=cat2-vin13-full-lysate]
  - mechanistic_edges[id=cat2-vin13-short-lysate]
  - mechanistic_edges[id=cat2-lysate-donor]
  - mechanistic_edges[id=cat2-lysate-acceptor]
  - mechanistic_edges[id=cat2-lysate-ester]
  - mechanistic_edges[id=cat2-lysate-coa]
  - references[id=hdl:2445/36278]
  - references[id=RHEA:21136]
  - reactions[id=RHEA:21137]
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
  - cat-target-model
  - cat-target-acetate
  - cat-target-yat2
  - shuttle-fractions-pool-reference
  - shuttle-fractions-scores
  - shuttle-fractions-network
  - shuttle-fractions-cutoffs
  - shuttle-fractions-subset
  - shuttle-fractions-subsets
  - shuttle-fractions-network-abstract
  - apex-compartments
  - apex-yat2
  - apex-run-key
  - apex-yat2-search
  - apex-mock-peptide
  - shuttle-cit2-assay
  - shuttle-cit2-cat
  - shuttle-cit2-plate
  - shuttle-cit2-liquid
  - reporter-alpha
  - reporter-mating
  - reporter-yat2-blue
  - reporter-yat2-validation
  - reporter-validation
  - reporter-counts
  - reporter-controls
  - reporter-blank
  - reporter-panel
  - reporter-bias
  - reporter-preimport
  - mito-profile-summary
  - mito-profile-yat2
  - mito-profile-ycopy
  - mito-profile-study
  - mito-profile-search
  - mito-profile-limits
  - mito-profile-methods
  - mito-profile-other
  - mito-profile-other-paper
  - crn-transfer-older
  - crn-transfer-yat
  - crn-transfer-release
  - crn-transfer-policy
  - crn-direction-mct
  - crn-direction-rtg
  - crn-direction-alleles
  - crn-direction-mctpair
  - crn-direction-rtgpair
  - crn-direction-yatpair
  - crn-direction-figure6
  - crn-direction-figure7
  - crn-direction-identity
  - yat-pool-hypotheses
  - yat-pool-retest
  - yat-pool-origin
  - yat-pool-union
  - yat-pool-library
  - yat-pool-pull
  - yat-pool-affinity
  - yat-pool-bait
  - yat-pool-shuttle
  - yat-pool-yat1-clone
  - yat-pool-yat2-clone
  - yat-pool-yat-intact
  - yat-pool-atlas-sd14
  - yat-pool-atlas-sd15
  - yat-pool-atlas-sd17
  - yat-surface-cyt
  - yat-surface-matrix
  - yat-surface-r2
  - yat-surface-quant
  - yat-surface-missed
  - yat-surface-htb
  - yat-surface-chr
  - yat-surface-nomatch
  - translation-YAT2
  - translation-YAT2id
  - translation-YAT2frac
  - translation-YAT2rib
  - translation-yat2rec
  - translation-fraction
  - translation-arrest
  - translation-probe
  - translation-calls
  - translation-record
  - translation-recordset
  - translation-classification
  - translation-GSM1495501
  - translation-rna-si
  - translation-rna-09
  - translation-complex-extra
  - translation-rna-10
  - cit2-salt-small
  - cit2-salt-competition
  - por1-strain
  - por1-array
  - por1-yat2
  - por1-schematic
  - por1-recovery
  - por1-model
  - asa-strain
  - asa-design
  - asa-cat2
  - asa-cat2-data
  - asa-yat2
  - asa-yat2-data
  - asa-pcr
  - asa-extract
  - shuttle-ims-design
  - shuttle-ims-stress
  - shuttle-ims-key
  - shuttle-ims-direct
  - shuttle-ims-capture
  - shuttle-ims-proteinGroups
  - shuttle-ims-peptides
  - shuttle-ims-summary
  - shuttle-ims-parameters
  - shuttle-ims-yat2
  - shuttle-ims-yat2mut
  - shuttle-ims-yat2seq
  - shuttle-ims-yat2signal
  - shuttle-ims-mdm
  - shuttle-ims-por
  - shuttle-ims-crc
  - shuttle-ims-crcmut
  - shuttle-ims-cat
  - shuttle-ims-catmut
  - shuttle-ims-catpep
  - fy23-gfp-imaging
  - cat2-termini-count
  - cat2-termini-normal
  - cat2-termini-early
  - cat2-termini-span
  - cat2-termini-filter
  - cat2-termini-pride-evidence
  - cat2-termini-yat2
  - cat2-termini-mut
  - pex14-cit2-pull
  - pex14-cit2-complex
  - pex14-cit2-fig4
  - pex14-cit2-yat2
  - yat2-site-rates
  - yat2-site-alignment
  - yat2-site-binding
  - yat2-site-validation
  - yat2-site-cat
  - yat2-site-tag
  - yat2-site-yat
  - yat2-site-dl
  - yat2-site-site
  - yat2-site-cassettes
  - carnitine-balance-23177
  - carnitine-balance-21137
  - yat-pool-extract
  - yat-pool-rates
  - cat2-extract-full
  - cat2-extract-short
  - cat2-extract-vin
  - cat2-extract-cassette
  - cat2-extract-lysate
  - cat2-extract-ratio
  - cat2-extract-panel
  - cat2-extract-conflict
  - cat2-extract-equation
  - cat2-extract-donor
  - cat2-extract-products
  - cat2-extract-contact
  - cat2-extract-rates
  - cat2-extract-catmap
  - cat2-extract-yatmap
  - cat2-extract-uncertain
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
  - repository: CultureBotAI/PathwayMech
    review_id: 20261219T152806Z-yeast-carnitine-uptake-and-ester-exchange
    finding_id: yat2-catalysis
  - repository: CultureBotAI/PathwayMech
    review_id: 20261220T103054Z-yeast-carnitine-targeting-and-membranes
    finding_id: yat2-catalysis
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T082346Z-yeast-carnitine-matrix-and-receptor-distribution
    finding_id: yat2-catalysis
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T094530Z-yeast-carnitine-oleate-oxidation
    finding_id: yat2-catalysis
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T164625Z-yeast-carnitine-uptake-and-salt
    finding_id: yat2-catalysis
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T170823Z-yeast-hog1-and-agp2-salt-response
    finding_id: yat2-catalysis
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T213044Z-yeast-carnitine-shuttle-and-citrate-alternative
    finding_id: yat2-catalysis
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T002130Z-yeast-pex34-fzo1-contacts
    finding_id: yat2-catalysis
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T042039Z-yeast-carnitine-split-gfp
    finding_id: yat2-catalysis
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T062527Z-yeast-carnitine-crosslinks
    finding_id: yat2-catalysis
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T113019Z-yeast-carnitine-exchange
    finding_id: yat2-catalysis
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T132828Z-yeast-carnitine-direction
    finding_id: yat2-catalysis
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T211952Z-yeast-yat1-topology
    finding_id: yat2-catalysis
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T001920Z-yeast-yat1-surface
    finding_id: yat2-catalysis
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T103048Z-yeast-cit2-permeability
    finding_id: yat2-catalysis
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T140157Z-yeast-yat1-translation
    finding_id: yat2-catalysis
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T174740Z-yeast-crc1-access
    finding_id: yat2-catalysis
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T205700Z-yeast-carnitine-competition
    finding_id: yat2-catalysis
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T035011Z-yeast-ach1-acetate
    finding_id: yat2-catalysis
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T083002Z-yeast-hnm1-choline
    finding_id: yat2-catalysis
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T152622Z-yeast-rtg2-cit2
    finding_id: yat2-catalysis
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T173452Z-yeast-por1-carnitine
    finding_id: yat2-catalysis
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T215924Z-yeast-aspirin-carnitine
    finding_id: yat2-catalysis
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T030731Z-yeast-yat1-ims
    finding_id: yat2-catalysis
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T055455Z-yeast-cat2-termini
    finding_id: yat2-catalysis
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T074112Z-yeast-pex14-cit2
    finding_id: yat2-catalysis
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T112111Z-yeast-yat2-site
    finding_id: yat2-catalysis
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T174636Z-yeast-carnitine-balance
    finding_id: yat2-catalysis
  disposition_reason: Two VIN13 Cat2 constructs gave activity in FY23 extracts. Neither
    isolates Yat2. The candidate counterpart of mouse Ser554 in Yat2 depends on the
    alignment, and a consistent assignment of Ser419 opposite His343 does not establish
    catalytic activity. A direct product measurement from identified Yat2 remains
    necessary.
- finding_id: yat1-topology
  issue_key: carnitine-shuttle-20261212-yat1-topology
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: The DL-1 sequence is resolved while Yat1 membrane location and sidedness
    remain open
  description: The DL1 fraction and FY23 reporter establish mitochondrial association.
    The newer outer membrane consensus cites the reporter and agrees with DeepMito.
    The reviewed entry favors the inner membrane. The high-confidence proteome row
    carries an annotation flag but no experimental compartment call. Protease accessibility
    after external delivery does not locate endogenous Yat1 or establish its exposed
    face.
  target_ids:
  - gomodel:YeastPathways_PWY3O-4
  field_paths:
  - mechanistic_edges[location-302dac6a15dc]
  - mechanistic_edges[id=edge-003]
  - mechanistic_edges[id=edge-016]
  - mechanistic_edges[id=edge-018]
  - mechanistic_edges[id=yat-imaging-yat1]
  - mechanistic_edges[id=yat-shuttle-growth-yat1]
  - mechanistic_edges[id=yat1-inner-membrane-proposal]
  - mechanistic_edges[id=yat1-outer-membrane-proposal]
  - mechanistic_edges[id=location-302dac6a15dc]
  - references[id=PMID:37296670]
  - references[id=DOI:10.3390/cells12111550]
  - references[id=PMID:41400464]
  - references[id=DOI:10.7554/eLife.98889]
  - mechanistic_edges[id=location-059db5a07874]
  - references[id=DOI:10.1016/j.celrep.2017.06.014]
  - references[id=PMID:32332106]
  - references[id=DOI:10.1074/mcp.RA120.002028]
  - references[id=BiGG:iMM904]
  - references[id=BiGG:iND750]
  - mechanistic_edges[id=carnitine-dependent-population-growth]
  - mechanistic_edges[id=shuttle-dependent-population-growth]
  - references[id=PMID:26895788]
  - references[id=PMID:27143389]
  - mechanistic_edges[id=edge-010]
  - mechanistic_edges[id=edge-014]
  - mechanistic_edges[id=acs1-cytosolic-activation]
  - mechanistic_edges[id=acs1-acetyl-coa-for-yat1]
  - mechanistic_edges[id=yat1-coa-for-acetate-activation]
  - references[id=PMID:41935050]
  - references[id=DOI:10.1038/s41467-026-70942-x]
  - references[id=UniProtKB:Q01574]
  - references[id=NCBIProtein:AAU09675.1]
  - mechanistic_edges[id=yeast-mdm10-mitochondrial-outer-membrane]
  - references[id=PMID:14576278]
  - references[id=DOI:10.1073/pnas.2135385100]
  - references[id=PMID:16823961]
  - references[id=PMID:16407407]
  - references[id=DOI:10.1111/febs.15007]
  - references[id=PMID:31323700]
  - mechanistic_edges[id=yat1-gene-product]
  - participants[id=Entrez:851285]
  - references[id=DOI:10.1073/pnas.1921408117]
  - references[id=DOI:10.1126/science.1257522]
  - references[id=DOI:10.1371/journal.pone.0002293]
  - references[id=Entrez:851285]
  - references[id=PMID:18523582]
  - references[id=PMID:25378625]
  - references[id=PMID:32907940]
  - references[id=PMID:36697829]
  - references[id=UniProtKB:P80235]
  - mechanistic_edges[id=por1-yat1-expression]
  - mechanistic_edges[id=por1-outer-membrane]
  - mechanistic_edges[id=yat1-ims-proximity]
  - mechanistic_edges[id=crc1-native-membrane-fractions]
  - participants[id=GO:0005758]
  - references[id=PMID:40524011]
  - references[id=DOI:10.1038/s44318-025-00486-1]
  - references[id=PMID:33042991]
  - references[id=DOI:10.3389/fcell.2020.549451]
  - references[id=NCBIProtein:CAA52647.1]
  - references[id=DOI:10.2210/pdb2h3p/pdb]
  - references[id=hdl:2445/36278]
  - references[id=PMID:16870616]
  - references[id=UniProtKB:P32796]
  - references[id=UniProtKB:P40017]
  - reactions[id=RHEA:21137]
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
  - cat-target-acetate
  - cat-target-yat1
  - cat-target-outer
  - cat-target-morphology
  - shuttle-fractions-yat1-identity
  - shuttle-fractions-yat1-outer
  - shuttle-fractions-selection
  - shuttle-fractions-yat1-topology-rule
  - shuttle-fractions-prior-rule
  - shuttle-fractions-bait
  - shuttle-fractions-network
  - shuttle-fractions-subset
  - shuttle-fractions-subsets
  - apex-compartments
  - apex-yat1
  - apex-controls
  - apex-run-key
  - apex-yat1-search
  - apex-mock-peptide
  - reporter-blank
  - reporter-panel
  - reporter-bias
  - mito-profile-summary
  - mito-profile-yat1
  - mito-profile-ycopy
  - mito-profile-study
  - mito-profile-search
  - mito-profile-limits
  - mito-profile-high
  - mito-profile-methods
  - mito-profile-other
  - mito-profile-other-paper
  - crn-transfer-older
  - crn-transfer-yat
  - crn-transfer-release
  - crn-transfer-policy
  - crn-direction-cassette
  - crn-direction-batch
  - crn-direction-remove
  - crn-direction-figure4
  - yat-pool-acs-pair
  - yat-pool-acs-screen
  - yat-pool-other
  - yat-pool-threshold
  - yat-pool-library
  - yat-pool-conflict
  - yat-pool-protein
  - yat-pool-pull
  - yat-pool-bait
  - yat-pool-site
  - yat-pool-pool
  - yat-pool-yat-outer
  - yat-pool-yat-ims-2
  - yat-pool-yat-ims-3
  - yat-pool-yat-ims-4
  - yat-pool-yat-ims-5
  - yat-pool-atlas-sd11
  - yat-pool-atlas-sd16
  - yat-surface-pool
  - yat-surface-sick1
  - yat-surface-reind
  - yat-surface-cross
  - yat-surface-mdm
  - yat-surface-nomatch
  - yat-surface-cyt
  - yat-surface-matrix
  - yat-surface-r1
  - yat-surface-quant
  - yat-surface-missed
  - yat-surface-htb
  - yat-surface-chr
  - yat-surface-integral
  - translation-YAT1
  - translation-YAT1id
  - translation-YAT1frac
  - translation-YAT1rib
  - translation-yat1rec
  - translation-fraction
  - translation-arrest
  - translation-probe
  - translation-calls
  - translation-record
  - translation-recordset
  - translation-classification
  - translation-CRC1rib
  - translation-GSM1495501
  - translation-rna-si
  - translation-rna-09
  - translation-complex-extra
  - por1-por
  - por1-map
  - por1-strain
  - por1-yat1
  - por1-schematic
  - asa-strain
  - asa-extract
  - shuttle-ims-design
  - shuttle-ims-stress
  - shuttle-ims-key
  - shuttle-ims-direct
  - shuttle-ims-capture
  - shuttle-ims-proteinGroups
  - shuttle-ims-peptides
  - shuttle-ims-summary
  - shuttle-ims-parameters
  - shuttle-ims-yat1
  - shuttle-ims-yat1pep
  - shuttle-ims-s288c
  - shuttle-ims-dl1
  - shuttle-ims-yat1signal
  - shuttle-ims-mdm
  - shuttle-ims-por
  - shuttle-ims-crc
  - shuttle-ims-crcmut
  - shuttle-ims-cat
  - shuttle-ims-catmut
  - shuttle-ims-catpep
  - cat2-termini-count
  - cat2-termini-normal
  - cat2-termini-early
  - cat2-termini-span
  - cat2-termini-filter
  - cat2-termini-pride-evidence
  - cat2-termini-yat1
  - cat2-termini-allele
  - pex14-cit2-pull
  - pex14-cit2-complex
  - pex14-cit2-fig4
  - pex14-cit2-yat1
  - yat2-site-yat
  - yat2-site-dl
  - yat2-site-alignment
  - carnitine-balance-23177
  - carnitine-balance-21137
  - crc1-access-setup
  - crc1-access-damage
  - crc1-access-repeat
  - cat2-extract-contact
  - cat2-extract-rates
  - cat2-extract-catmap
  - cat2-extract-yatmap
  - cat2-extract-uncertain
  - yat2-site-site
  - yat2-site-validation
  - yat2-site-binding
  - yat2-site-rates
  - cat2-extract-short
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
  - repository: CultureBotAI/PathwayMech
    review_id: 20261219T152806Z-yeast-carnitine-uptake-and-ester-exchange
    finding_id: yat1-topology
  - repository: CultureBotAI/PathwayMech
    review_id: 20261220T103054Z-yeast-carnitine-targeting-and-membranes
    finding_id: yat1-topology
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T082346Z-yeast-carnitine-matrix-and-receptor-distribution
    finding_id: yat1-topology
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T094530Z-yeast-carnitine-oleate-oxidation
    finding_id: yat1-topology
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T164625Z-yeast-carnitine-uptake-and-salt
    finding_id: yat1-topology
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T170823Z-yeast-hog1-and-agp2-salt-response
    finding_id: yat1-topology
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T213044Z-yeast-carnitine-shuttle-and-citrate-alternative
    finding_id: yat1-topology
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T002130Z-yeast-pex34-fzo1-contacts
    finding_id: yat1-topology
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T042039Z-yeast-carnitine-split-gfp
    finding_id: yat1-topology
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T062527Z-yeast-carnitine-crosslinks
    finding_id: yat1-topology
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T113019Z-yeast-carnitine-exchange
    finding_id: yat1-topology
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T132828Z-yeast-carnitine-direction
    finding_id: yat1-topology
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T211952Z-yeast-yat1-topology
    finding_id: yat1-topology
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T001920Z-yeast-yat1-surface
    finding_id: yat1-topology
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T103048Z-yeast-cit2-permeability
    finding_id: yat1-topology
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T140157Z-yeast-yat1-translation
    finding_id: yat1-topology
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T174740Z-yeast-crc1-access
    finding_id: yat1-topology
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T205700Z-yeast-carnitine-competition
    finding_id: yat1-topology
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T035011Z-yeast-ach1-acetate
    finding_id: yat1-topology
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T083002Z-yeast-hnm1-choline
    finding_id: yat1-topology
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T152622Z-yeast-rtg2-cit2
    finding_id: yat1-topology
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T173452Z-yeast-por1-carnitine
    finding_id: yat1-topology
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T215924Z-yeast-aspirin-carnitine
    finding_id: yat1-topology
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T030731Z-yeast-yat1-ims
    finding_id: yat1-topology
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T055455Z-yeast-cat2-termini
    finding_id: yat1-topology
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T074112Z-yeast-pex14-cit2
    finding_id: yat1-topology
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T112111Z-yeast-yat2-site
    finding_id: yat1-topology
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T174636Z-yeast-carnitine-balance
    finding_id: yat1-topology
  disposition_reason: The stable alignment of Yat1 Ser586 to mouse Ser554 concerns
    a potential donor contact. It gives no information about the native mitochondrial
    membrane or which side exposes the site.
- finding_id: shuttle-membrane-transfer
  issue_key: carnitine-shuttle-20261212-shuttle-membrane-transfer
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: Peroxisomal exit and outer-mitochondrial transfer remain unidentified
  description: The inner membrane carrier and peroxisomal Cat2 activity are supported.
    Loss of both CRC1 and CIT2 leaves very little oleate oxidation. The pex11Δ cit2Δ
    bar lies close to pex11Δ, below cit2Δ, although the Results report no further
    decline relative to cit2Δ. The endpoint combines several routes and can change
    with peroxisomal redox balance. Residual surface uptake, peroxisomal exit, mitochondrial
    outer membrane passage and the net direction in cells remain open. In W303-1a,
    disruption of AGP2 leaves a small cell-associated signal. NaCl reduces cellular
    uptake, but independent RNA studies show that the sign of the AGP2 expression
    response cannot be generalized across conditions. Loss of HOG1 attenuates the
    early AGP2 RNA increase in BY4741. The HNM1 comparisons do not establish a corresponding
    change. Neither experiment measures membrane transfer. Octanoate oxidation integrates
    several reactions. The labeled acetylcarnitine assay starts with supplied ester
    and measures carbon dioxide. The Pex34 and Fzo1 perturbations distinguish organelle
    positioning from the partition of labeled octanoate products. Neither the images
    nor the mixing experiment measured ester passage.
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
  - mechanistic_edges[id=yeast-pex5-cat2-targeting]
  - mechanistic_edges[id=yeast-mdm10-cat2-distribution]
  - mechanistic_edges[id=yeast-pex5-organelle-position]
  - mechanistic_edges[id=yeast-pex13-organelle-position]
  - mechanistic_edges[id=yeast-agp2-hnm1-expression]
  - mechanistic_edges[id=yeast-pex3-peroxisomal-membrane]
  - mechanistic_edges[id=yeast-pex3-pex5-abundance]
  - mechanistic_edges[id=yeast-pex13-peroxisomal-membrane]
  - mechanistic_edges[id=yeast-mdm10-mitochondrial-outer-membrane]
  - mechanistic_edges[id=cat2-soluble-matrix-pool]
  - mechanistic_edges[id=location-059db5a07874]
  - mechanistic_edges[id=crc1-native-membrane-fractions]
  - mechanistic_edges[id=pex5-cytosolic-pool]
  - mechanistic_edges[id=pex5-peroxisome-associated-pool]
  - mechanistic_edges[id=edge-029]
  - mechanistic_edges[id=yeast-agp2-gene-product]
  - mechanistic_edges[id=yeast-nacl-agp2-expression]
  - mechanistic_edges[id=yeast-kcl-agp2-expression]
  - mechanistic_edges[id=yeast-sorbitol-agp2-expression]
  - mechanistic_edges[id=yeast-nacl-carnitine-uptake]
  - mechanistic_edges[id=yeast-pbs2dd-carnitine-uptake]
  - mechanistic_edges[id=yeast-pbs2-hog1-activation]
  - mechanistic_edges[id=yeast-hog1-agp2-salt-response]
  - mechanistic_edges[id=cit2-peroxisomal-pool]
  - mechanistic_edges[id=cit2-citrate-formation]
  - mechanistic_edges[id=cit2-peroxisomal-activity]
  - mechanistic_edges[id=cit2-input-16452]
  - mechanistic_edges[id=cit2-input-57288]
  - mechanistic_edges[id=cit2-input-15377]
  - mechanistic_edges[id=cit2-output-16947]
  - mechanistic_edges[id=cit2-output-57287]
  - mechanistic_edges[id=cit2-output-15378]
  - mechanistic_edges[id=crd1-inner-membrane]
  - mechanistic_edges[id=crd1-cellular-acetyl-coa]
  - mechanistic_edges[id=edge-001]
  - mechanistic_edges[id=edge-019]
  - mechanistic_edges[id=edge-021]
  - mechanistic_edges[id=edge-023]
  - mechanistic_edges[id=edge-007]
  - mechanistic_edges[id=edge-024]
  - mechanistic_edges[id=edge-009]
  - mechanistic_edges[id=crc1-substrates-57589]
  - mechanistic_edges[id=yat-shuttle-growth-yat1]
  - mechanistic_edges[id=yat-shuttle-growth-yat2]
  - mechanistic_edges[id=pex34-membrane]
  - mechanistic_edges[id=fzo1-mitochondrial-pool]
  - mechanistic_edges[id=fzo1-peroxisomal-pool]
  - mechanistic_edges[id=pex34-organelle-position]
  - mechanistic_edges[id=fzo1-organelle-position]
  - mechanistic_edges[id=edge-027]
  - mechanistic_edges[id=cat2-matrix-split-gfp]
  - references[id=PMID:41400464]
  - references[id=DOI:10.7554/eLife.98889]
  - mechanistic_edges[id=cat2-native-mitochondrial-fraction]
  - references[id=DOI:10.1016/j.celrep.2017.06.014]
  - references[id=PMID:32332106]
  - references[id=DOI:10.1074/mcp.RA120.002028]
  - references[id=UniProtKB:P21801]
  - mechanistic_edges[id=pex11-peroxisomal-membrane]
  - mechanistic_edges[id=pex25-peroxisomal-membrane]
  - mechanistic_edges[id=ester-export-membrane]
  - mechanistic_edges[id=ester-export-ester-input]
  - mechanistic_edges[id=ester-export-ester-output]
  - mechanistic_edges[id=ester-export-from-cat2]
  - mechanistic_edges[id=ester-export-to-crc1]
  - mechanistic_edges[id=carnitine-import-membrane]
  - mechanistic_edges[id=carnitine-import-free-input]
  - mechanistic_edges[id=carnitine-import-free-output]
  - mechanistic_edges[id=carnitine-import-from-crc1]
  - mechanistic_edges[id=carnitine-import-from-uptake]
  - mechanistic_edges[id=carnitine-import-to-cat2]
  - mechanistic_edges[id=peroxisomal-exchange-membrane]
  - mechanistic_edges[id=peroxisomal-exchange-ester-input]
  - mechanistic_edges[id=peroxisomal-exchange-ester-output]
  - mechanistic_edges[id=peroxisomal-exchange-from-cat2]
  - mechanistic_edges[id=peroxisomal-exchange-to-crc1]
  - mechanistic_edges[id=peroxisomal-exchange-free-input]
  - mechanistic_edges[id=peroxisomal-exchange-free-output]
  - mechanistic_edges[id=peroxisomal-exchange-from-crc1]
  - mechanistic_edges[id=peroxisomal-exchange-from-uptake]
  - mechanistic_edges[id=peroxisomal-exchange-to-cat2]
  - mechanistic_edges[id=crc1-products-16347]
  - references[id=BiGG:iND750]
  - references[id=BiGG:iMM904]
  - references[id=DOI:10.5281/zenodo.14210050]
  - references[id=PMID:39134886]
  - references[id=BiGG:ACRNtp]
  - references[id=BiGG:CRNtp]
  - references[id=BiGG:CRNCARtp]
  - references[id=PMID:26597702]
  - references[id=PMID:12135984]
  - references[id=PMID:14517338]
  - references[id=UniProtKB:Q12462]
  - references[id=UniProtKB:Q02969]
  - mechanistic_edges[id=carnitine-respiratory-recovery]
  - mechanistic_edges[id=carnitine-dependent-population-growth]
  - mechanistic_edges[id=shuttle-dependent-population-growth]
  - mechanistic_edges[id=pda1-shuttle-dependent-growth]
  - mechanistic_edges[id=mct1-shuttle-dependent-growth]
  - mechanistic_edges[id=rtg2-shuttle-dependent-growth]
  - mechanistic_edges[id=shuttle-receiver-acetyl-coa]
  - mechanistic_edges[id=edge-015]
  - mechanistic_edges[id=yat2-variant-shuttle-phenotype]
  - references[id=UniProtKB:P16387]
  - references[id=UniProtKB:P32608]
  - references[id=UniProtKB:Q12283]
  - references[id=GO:0009060]
  - references[id=GO:0008283]
  - references[id=PMID:26895788]
  - references[id=PMID:27143389]
  - mechanistic_edges[id=acs1-activates-acetate]
  - mechanistic_edges[id=acs1-has-input-30089]
  - mechanistic_edges[id=acs1-has-input-30616]
  - mechanistic_edges[id=acs1-has-input-57287]
  - mechanistic_edges[id=acs1-has-output-57288]
  - mechanistic_edges[id=acs1-has-output-456215]
  - mechanistic_edges[id=acs1-has-output-33019]
  - mechanistic_edges[id=acs1-cytosolic-activation]
  - mechanistic_edges[id=acs1-acetyl-coa-for-yat1]
  - mechanistic_edges[id=yat1-coa-for-acetate-activation]
  - mechanistic_edges[id=edge-010]
  - mechanistic_edges[id=edge-014]
  - mechanistic_edges[id=edge-016]
  - references[id=RHEA:23177]
  - references[id=UniProtKB:Q01574]
  - references[id=PMID:8910545]
  - references[id=PMID:22876324]
  - references[id=PMID:14576278]
  - references[id=DOI:10.1073/pnas.2135385100]
  - references[id=PMID:16407407]
  - mechanistic_edges[id=citrate-channel-input]
  - mechanistic_edges[id=citrate-channel-output]
  - mechanistic_edges[id=citrate-channel-membrane]
  - mechanistic_edges[id=dtt-induces-citrate-channel]
  - mechanistic_edges[id=cit2-citrate-for-export]
  - participants[id=CHEBI:18320]
  - reactions[id=GO:0015137]
  - references[id=PMID:19712748]
  - references[id=GO:0015137]
  - references[id=CHEBI:18320]
  - mechanistic_edges[id=edge-008]
  - mechanistic_edges[id=crc1-products-57589]
  - references[id=DOI:10.1016/j.bbalip.2019.04.014]
  - references[id=PMID:10545096]
  - references[id=PMID:30731133]
  - references[id=PMID:9395310]
  - mechanistic_edges[id=carnitine-external-substrate]
  - mechanistic_edges[id=d-carnitine-uptake-inhibition]
  - mechanistic_edges[id=acetylcarnitine-uptake-inhibition]
  - mechanistic_edges[id=agp2-oleate-growth]
  - references[id=CHEBI:11060]
  - references[id=CHEBI:73024]
  - references[id=Entrez:852429]
  - references[id=GO:1901235]
  - references[id=PMID:10622748]
  - participants[id=CHEBI:11060]
  - participants[id=CHEBI:73024]
  - mechanistic_edges[id=ach1-conditional-growth]
  - mechanistic_edges[id=ach1-respiratory-competence]
  - mechanistic_edges[id=ach1-mitochondrial-assimilation]
  - mechanistic_edges[id=ach1-acetate-release]
  - mechanistic_edges[id=ach1-mitochondrial-release]
  - mechanistic_edges[id=ach1-acetate-for-synthetase]
  - mechanistic_edges[id=hnm1-at-cell-surface]
  - mechanistic_edges[id=hnm1-gene-product]
  - mechanistic_edges[id=choline-hnm1-turnover]
  - participants[id=CHEBI:15354]
  - participants[id=Entrez:852803]
  - participants[id=UniProtKB:P19807]
  - references[id=CHEBI:15354]
  - references[id=DOI:10.1371/journal.pone.0065717.g003]
  - references[id=Entrez:852803]
  - references[id=PMID:2203793]
  - references[id=PMID:23755272]
  - references[id=PMID:24187140]
  - references[id=UniProtKB:P19807]
  - mechanistic_edges[id=cit2-gene-product]
  - mechanistic_edges[id=rtg2-cit2-expression]
  - mechanistic_edges[id=nacl-cit2-expression]
  - mechanistic_edges[id=por1-outer-membrane]
  - mechanistic_edges[id=por1-yat1-expression]
  - mechanistic_edges[id=por1-yat2-expression]
  - mechanistic_edges[id=por1-cat2-expression]
  - mechanistic_edges[id=por1-crc1-expression]
  - mechanistic_edges[id=por1-hnm1-expression]
  - mechanistic_edges[id=por1-cit2-expression]
  - mechanistic_edges[id=por1-glucose-respiration]
  - mechanistic_edges[id=aspirin-crc1-expression]
  - mechanistic_edges[id=aspirin-agp2-expression]
  - mechanistic_edges[id=aspirin-cit2-expression]
  - mechanistic_edges[id=yat1-ims-proximity]
  - mechanistic_edges[id=yat2-ims-proximity]
  - mechanistic_edges[id=cat2-ims-atp-synthase-defects]
  - mechanistic_edges[id=yat1-outer-membrane-proposal]
  - mechanistic_edges[id=yat1-inner-membrane-proposal]
  - mechanistic_edges[id=yat2-matrix-complementation]
  - participants[id=GO:0005758]
  - references[id=PMID:40524011]
  - references[id=DOI:10.1038/s44318-025-00486-1]
  - mechanistic_edges[id=cat2-cta1-intact]
  - mechanistic_edges[id=cat2-cta1-delta-c]
  - mechanistic_edges[id=cat2-cta1-delta-n]
  - mechanistic_edges[id=cat2-double-truncation-peroxisomes]
  - mechanistic_edges[id=location-04748433cb18]
  - references[id=DOI:10.1016/j.cell.2009.07.045]
  - references[id=PMID:19837041]
  - references[id=PMID:7628448]
  - references[id=UniProtKB:P32796]
  - mechanistic_edges[id=pex14-docking-site]
  - mechanistic_edges[id=pex14-s266d-cit2-distribution]
  - mechanistic_edges[id=cit2-reporter-peroxisomes]
  - mechanistic_edges[id=cit2-reporter-cytosol]
  - mechanistic_edges[id=cat2-pex14-screen]
  - mechanistic_edges[id=pex14-s266d-growth]
  - mechanistic_edges[id=cit2-dosage-oleate-growth]
  - mechanistic_edges[id=cat2-gene-product]
  - references[id=UniProtKB:P53112]
  - references[id=PMID:33042991]
  - references[id=DOI:10.3389/fcell.2020.549451]
  - references[id=PMID:9094717]
  - references[id=PMID:33323485]
  - mechanistic_edges[id=edge-004]
  - references[id=DOI:10.2210/pdb2h3p/pdb]
  - mechanistic_edges[id=cat2-peroxisomal-activity]
  - mechanistic_edges[id=cat2-vin13-full-lysate]
  - mechanistic_edges[id=cat2-vin13-short-lysate]
  - mechanistic_edges[id=cat2-lysate-donor]
  - mechanistic_edges[id=cat2-lysate-acceptor]
  - mechanistic_edges[id=cat2-lysate-ester]
  - mechanistic_edges[id=cat2-lysate-coa]
  - references[id=hdl:2445/36278]
  - references[id=DOI:10.1128/mBio.00520-16]
  - references[id=RHEA:21136]
  - reactions[id=RHEA:21137]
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
  - cat-target-gene
  - cat-target-hnm1
  - cat-target-bands
  - cat-target-transcripts
  - cat-target-uptake
  - cat-target-agp2
  - cat-target-exchange
  - cat-target-termini
  - cat-target-import
  - cat-target-pas10
  - cat-target-hybrid
  - cat-target-competition
  - cat-target-affinity
  - cat-target-cat2-image
  - cat-target-cat2-curve
  - cat-target-probe
  - cat-target-loss
  - cat-target-counts
  - cat-target-tag
  - cat-target-proximity
  - cat-target-shift
  - cat-target-images
  - cat-target-scoring
  - cat-target-site
  - cat-target-tether
  - cat-target-fusions
  - cat-target-pellet
  - cat-target-markers
  - cat-target-outer
  - cat-target-response
  - cat-target-group
  - cat-target-crc1
  - shuttle-fractions-cat2-identity
  - shuttle-fractions-cat2-ratios
  - shuttle-fractions-cat2-matrix
  - shuttle-fractions-classes
  - shuttle-fractions-cat2-annotation
  - shuttle-fractions-raw-ratios
  - shuttle-fractions-integration
  - shuttle-fractions-mdm10-identity
  - shuttle-fractions-mdm10-outer
  - shuttle-fractions-separation
  - shuttle-fractions-outer-fraction
  - shuttle-fractions-crc1-identity
  - shuttle-fractions-crc1-inner
  - shuttle-fractions-crc1-combined
  - shuttle-fractions-pex5-identity
  - shuttle-fractions-pex5-pellet
  - shuttle-fractions-pex5-release
  - shuttle-fractions-pex5-estimate
  - shuttle-fractions-pex5-survey
  - shuttle-fractions-pool-method
  - shuttle-fractions-pex5-annotation
  - shuttle-fractions-pex5-gradient
  - shuttle-fractions-pex5-classifier
  - shuttle-fractions-markers
  - shuttle-fractions-pool-reference
  - shuttle-fractions-pex5-abstract
  - oleate-genetics
  - oleate-readout
  - oleate-strains
  - oleate-plot
  - oleate-redox
  - oleate-text
  - shuttle-salt-locus
  - shuttle-salt-product
  - shuttle-salt-protein
  - shuttle-salt-pbs
  - shuttle-salt-activity
  - shuttle-salt-salt
  - shuttle-salt-potassium
  - shuttle-salt-polyol
  - shuttle-salt-deletion
  - shuttle-salt-retention
  - shuttle-salt-time
  - shuttle-salt-dosage
  - shuttle-salt-double
  - shuttle-salt-joint
  - shuttle-salt-symbols
  - shuttle-salt-fusion
  - shuttle-salt-reporter
  - shuttle-salt-blot
  - shuttle-salt-sodium-rna
  - shuttle-salt-kcl-rna
  - shuttle-salt-sorb-rna
  - shuttle-salt-nacl-uptake
  - shuttle-salt-construct
  - shuttle-salt-induction
  - shuttle-salt-bars
  - shuttle-salt-rna-limit
  - shuttle-rna-background
  - shuttle-rna-atlas
  - shuttle-rna-coding
  - shuttle-rna-key
  - shuttle-rna-counts
  - shuttle-rna-first
  - shuttle-rna-second
  - shuttle-rna-interaction
  - shuttle-rna-hnm
  - shuttle-rna-classification
  - shuttle-rna-diploid
  - shuttle-rna-strains
  - shuttle-rna-later
  - shuttle-rna-later-hnm
  - shuttle-rna-crosscheck
  - shuttle-rna-macro-methods
  - shuttle-rna-probe
  - shuttle-rna-early-wt
  - shuttle-rna-early-mutant
  - shuttle-hog1-identity
  - shuttle-hog1-sites
  - shuttle-hog1-kinase
  - shuttle-hog1-background
  - shuttle-hog1-recipient
  - shuttle-hog1-restoration
  - shuttle-hog1-time
  - shuttle-hog1-variant
  - shuttle-hog1-signal
  - shuttle-hog1-boundary
  - shuttle-hog1-gene
  - shuttle-hog1-strains
  - shuttle-hog1-model
  - shuttle-hog1-induction
  - shuttle-hog1-interaction
  - shuttle-hog1-separate
  - shuttle-hog1-ploidy
  - shuttle-hog1-pair
  - shuttle-hog1-response
  - shuttle-hog1-control
  - shuttle-cit2-cit2
  - shuttle-cit2-crd1
  - shuttle-cit2-ycat
  - shuttle-cit2-growth
  - shuttle-cit2-background
  - shuttle-cit2-intact
  - shuttle-cit2-lysed
  - shuttle-cit2-parallel
  - shuttle-cit2-pair
  - shuttle-cit2-marker
  - shuttle-cit2-transcript
  - shuttle-cit2-rescue
  - shuttle-cit2-assay
  - shuttle-cit2-cat
  - shuttle-cit2-oxidation
  - shuttle-cit2-crc
  - shuttle-cit2-supply
  - shuttle-cit2-oleate
  - shuttle-cit2-glucose
  - shuttle-cit2-acetate
  - shuttle-cit2-pdh
  - shuttle-cit2-plate
  - shuttle-cit2-liquid
  - shuttle-cit2-genetic
  - shuttle-cit2-peak
  - shuttle-cit2-pleiotropy
  - shuttle-cit2-locations
  - shuttle-cit2-synthase
  - shuttle-cit2-crdmem
  - shuttle-cit2-direction
  - shuttle-cit2-chem16452
  - shuttle-cit2-chem57288
  - shuttle-cit2-chem15377
  - shuttle-cit2-chem16947
  - shuttle-cit2-chem57287
  - shuttle-cit2-chem15378
  - shuttle-contact-pex
  - shuttle-contact-fzo
  - shuttle-contact-tag
  - shuttle-contact-pellet
  - shuttle-contact-number
  - shuttle-contact-screen
  - shuttle-contact-apposition
  - shuttle-contact-speed
  - shuttle-contact-trunc
  - shuttle-contact-pool
  - shuttle-contact-reporter
  - shuttle-contact-axis
  - shuttle-contact-control
  - shuttle-contact-deletions
  - shuttle-contact-wt
  - shuttle-contact-native
  - shuttle-contact-fluorescent
  - shuttle-contact-alleles
  - shuttle-contact-cell
  - shuttle-contact-counts
  - shuttle-contact-mixgen
  - shuttle-contact-mix
  - shuttle-contact-denominator
  - shuttle-contact-scores
  - shuttle-contact-dose
  - shuttle-contact-markers
  - shuttle-contact-series
  - shuttle-contact-model
  - reporter-gfp
  - reporter-diploid
  - reporter-score
  - reporter-cat2-split
  - reporter-oleate
  - reporter-sensitivity
  - reporter-crc1
  - reporter-panel
  - reporter-calls
  - reporter-bias
  - mito-profile-summary
  - mito-profile-cat-pure
  - mito-profile-crc-pure
  - mito-profile-copy
  - mito-profile-access
  - mito-profile-cat-access
  - mito-profile-crc-access
  - mito-profile-nterm
  - mito-profile-loop
  - mito-profile-cterm
  - mito-profile-helices
  - mito-profile-study
  - mito-profile-search
  - mito-profile-crc-pair
  - mito-profile-cat-pair
  - mito-profile-cat-quant
  - mito-profile-carbon
  - mito-profile-sdh-pair
  - mito-profile-sdh-site
  - mito-profile-cat-id
  - mito-profile-article
  - mito-profile-methods
  - mito-profile-high
  - mito-profile-project
  - mito-profile-submito
  - mito-profile-runs
  - mito-profile-peptides
  - mito-profile-other
  - mito-profile-other-paper
  - crn-transfer-out
  - crn-transfer-outnd
  - crn-transfer-outmm
  - crn-transfer-outy
  - crn-transfer-in
  - crn-transfer-innd
  - crn-transfer-inmm
  - crn-transfer-iny
  - crn-transfer-both
  - crn-transfer-bothnd
  - crn-transfer-bothmm
  - crn-transfer-bothy
  - crn-transfer-identity
  - crn-transfer-source
  - crn-transfer-equiv
  - crn-transfer-balance
  - crn-transfer-modes
  - crn-transfer-mitond
  - crn-transfer-poolsnd
  - crn-transfer-mitomm
  - crn-transfer-poolsmm
  - crn-transfer-uptake
  - crn-transfer-policy
  - crn-transfer-route
  - crn-transfer-pore
  - crn-transfer-pex11
  - crn-transfer-pex25
  - crn-transfer-membrane
  - crn-transfer-reporter
  - crn-transfer-carbonate
  - crn-transfer-gradient
  - crn-transfer-mito-ester
  - crn-transfer-mito-free
  - crn-transfer-mito-pair
  - crn-transfer-release
  - crn-direction-pda
  - crn-direction-mct
  - crn-direction-rtg
  - crn-direction-aerobic
  - crn-direction-population
  - crn-direction-inward
  - crn-direction-respiration
  - crn-direction-cassette
  - crn-direction-batch
  - crn-direction-intact
  - crn-direction-outward
  - crn-direction-lineage
  - crn-direction-parent
  - crn-direction-remove
  - crn-direction-sources
  - crn-direction-alleles
  - crn-direction-mctpair
  - crn-direction-rtgpair
  - crn-direction-yatpair
  - crn-direction-figure3
  - crn-direction-figure4
  - crn-direction-figure5
  - crn-direction-figure6
  - crn-direction-figure7
  - crn-direction-identity
  - crn-direction-acetate
  - yat-pool-acs
  - yat-pool-ligase
  - yat-pool-reaction
  - yat-pool-extract
  - yat-pool-rates
  - yat-pool-c2
  - yat-pool-act
  - yat-pool-site
  - yat-pool-shuttle
  - yat-pool-pool
  - yat-pool-yat-outer
  - yat-pool-yat-ims-4
  - yat-surface-pool
  - yat-surface-cat
  - yat-surface-cross
  - yat-surface-mdm
  - yat-surface-nomatch
  - cit2-permeability-identity
  - cit2-permeability-solute
  - cit2-permeability-function
  - cit2-permeability-origin
  - cit2-permeability-induction
  - cit2-permeability-citrate
  - cit2-permeability-range
  - cit2-permeability-polarity
  - cit2-permeability-supply
  - cit2-permeability-model
  - cit2-permeability-product
  - crc1-access-oleate
  - crc1-access-ester
  - crc1-access-carbon
  - crc1-access-setup
  - crc1-access-method
  - crc1-access-dose
  - crc1-access-probes
  - crc1-access-damage
  - crc1-access-repeat
  - crc1-access-bars
  - crc1-access-table
  - crc1-access-erratum
  - crc1-access-marker-preparation
  - crc1-access-ester-preparation
  - crc1-access-panels
  - crc1-access-porin
  - carnitine-competition-dform
  - carnitine-competition-esterform
  - carnitine-competition-entry
  - carnitine-competition-dose
  - carnitine-competition-competition
  - carnitine-competition-separate
  - carnitine-competition-vesicles
  - carnitine-competition-esters
  - carnitine-competition-carrier
  - carnitine-competition-gene
  - carnitine-competition-strain
  - carnitine-competition-density
  - carnitine-competition-late
  - carnitine-competition-oxidation
  - carnitine-competition-plasmids
  - carnitine-competition-growth
  - carnitine-competition-expression
  - carnitine-competition-reference
  - carnitine-competition-tracer
  - carnitine-competition-deletions
  - ach1-acetate-transfer
  - ach1-acetate-tracer
  - ach1-acetate-total
  - ach1-acetate-interpret
  - ach1-acetate-model
  - ach1-acetate-double
  - ach1-acetate-ethanol
  - ach1-acetate-rq
  - ach1-acetate-lineages
  - ach1-acetate-loss
  - ach1-acetate-rescue
  - hnm-control-locus
  - hnm-control-protein
  - hnm-control-disrupt
  - hnm-control-phase
  - hnm-control-chem
  - hnm-control-trace
  - hnm-control-amounts
  - hnm-control-intervals
  - hnm-control-paired
  - hnm-control-competition
  - hnm-control-tag
  - hnm-control-turnover
  - hnm-control-delivery
  - hnm-control-rate
  - hnm-control-end4
  - hnm-control-control
  - hnm-control-kinase
  - hnm-control-blot
  - hnm-control-stress
  - hnm1-surface-images
  - cit2-salt-gene
  - cit2-salt-cit
  - cit2-salt-strain
  - cit2-salt-northern
  - cit2-salt-rtg2blot
  - cit2-salt-contrast
  - cit2-salt-long
  - cit2-salt-late
  - cit2-salt-activity
  - cit2-salt-bars
  - cit2-salt-pool
  - cit2-salt-small
  - cit2-salt-competition
  - yat2-swiegers-original
  - yat2-same-laboratory-assays
  - por1-map
  - por1-strain
  - por1-contrast
  - por1-dna
  - por1-hnm1
  - por1-crc1
  - por1-cit2
  - por1-method
  - por1-recovery
  - por1-control
  - por1-model
  - por1-basal
  - por1-low
  - por1-cat2
  - por1-citrate
  - por1-pore
  - asa-strain
  - asa-design
  - asa-crc1
  - asa-crc1-data
  - asa-agp2
  - asa-agp2-data
  - asa-cit2
  - asa-cit2-data
  - asa-pcr
  - asa-citrate
  - asa-extract
  - shuttle-ims-design
  - shuttle-ims-stress
  - shuttle-ims-key
  - shuttle-ims-direct
  - shuttle-ims-capture
  - shuttle-ims-proteinGroups
  - shuttle-ims-peptides
  - shuttle-ims-summary
  - shuttle-ims-parameters
  - shuttle-ims-yat1
  - shuttle-ims-yat1pep
  - shuttle-ims-s288c
  - shuttle-ims-dl1
  - shuttle-ims-yat1signal
  - shuttle-ims-yat2
  - shuttle-ims-yat2mut
  - shuttle-ims-yat2seq
  - shuttle-ims-yat2signal
  - shuttle-ims-mdm
  - shuttle-ims-por
  - shuttle-ims-crc
  - shuttle-ims-crcmut
  - shuttle-ims-cat
  - shuttle-ims-catmut
  - shuttle-ims-catpep
  - cat2-termini-count
  - cat2-termini-normal
  - cat2-termini-early
  - cat2-termini-span
  - cat2-termini-filter
  - cat2-termini-pride-evidence
  - cat2-termini-identity
  - cat2-termini-trunc
  - cat2-termini-design
  - cat2-termini-intact
  - cat2-termini-dc
  - cat2-termini-dn
  - cat2-termini-both
  - cat2-termini-mass
  - cat2-termini-ends
  - cat2-termini-list
  - cat2-termini-bounds
  - cat2-termini-partner
  - cat2-termini-pair
  - cat2-termini-mito-methods
  - pex14-cit2-id
  - pex14-cit2-mem
  - pex14-cit2-early
  - pex14-cit2-dock
  - pex14-cit2-allele
  - pex14-cit2-sites
  - pex14-cit2-tab1
  - pex14-cit2-tab4
  - pex14-cit2-screen
  - pex14-cit2-cat
  - pex14-cit2-glucose
  - pex14-cit2-oleate
  - pex14-cit2-cells
  - pex14-cit2-pellet
  - pex14-cit2-supernatant
  - pex14-cit2-control
  - pex14-cit2-fig5
  - pex14-cit2-sup4
  - pex14-cit2-sup5
  - translation-CAT2id
  - pex14-cit2-growth
  - pex14-cit2-ethanol
  - pex14-cit2-extra
  - pex14-cit2-rescue
  - pex14-cit2-fig3
  - pex14-cit2-fig6
  - pex14-cit2-sup6
  - pex14-cit2-sup7
  - pex14-cit2-pull
  - pex14-cit2-complex
  - pex14-cit2-fig4
  - pex14-cit2-yat1
  - pex14-cit2-yat2
  - pex14-cit2-cit2
  - pex14-cit2-cat2
  - yat2-site-binding
  - yat2-site-alignment
  - yat2-site-validation
  - carnitine-balance-ind750
  - carnitine-balance-imm904
  - carnitine-balance-acrntp
  - carnitine-balance-crntp
  - carnitine-balance-crncartp
  - cat2-extract-full
  - cat2-extract-short
  - cat2-extract-vin
  - cat2-extract-cassette
  - yat2-site-tag
  - yat2-study-translations
  - cat2-extract-lysate
  - cat2-extract-ratio
  - cat2-extract-panel
  - cat2-extract-conflict
  - fy23-cat2-background
  - fy23-cat2-background-controls
  - cat2-extract-equation
  - cat2-extract-donor
  - cat2-extract-products
  - carnitine-balance-21137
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
  - repository: CultureBotAI/PathwayMech
    review_id: 20261219T152806Z-yeast-carnitine-uptake-and-ester-exchange
    finding_id: shuttle-membrane-transfer
  - repository: CultureBotAI/PathwayMech
    review_id: 20261220T103054Z-yeast-carnitine-targeting-and-membranes
    finding_id: shuttle-membrane-transfer
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T082346Z-yeast-carnitine-matrix-and-receptor-distribution
    finding_id: shuttle-membrane-transfer
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T094530Z-yeast-carnitine-oleate-oxidation
    finding_id: shuttle-membrane-transfer
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T164625Z-yeast-carnitine-uptake-and-salt
    finding_id: shuttle-membrane-transfer
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T170823Z-yeast-hog1-and-agp2-salt-response
    finding_id: shuttle-membrane-transfer
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T213044Z-yeast-carnitine-shuttle-and-citrate-alternative
    finding_id: shuttle-membrane-transfer
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T002130Z-yeast-pex34-fzo1-contacts
    finding_id: shuttle-membrane-transfer
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T042039Z-yeast-carnitine-split-gfp
    finding_id: shuttle-membrane-transfer
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T062527Z-yeast-carnitine-crosslinks
    finding_id: shuttle-membrane-transfer
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T113019Z-yeast-carnitine-exchange
    finding_id: shuttle-membrane-transfer
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T132828Z-yeast-carnitine-direction
    finding_id: shuttle-membrane-transfer
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T211952Z-yeast-yat1-topology
    finding_id: shuttle-membrane-transfer
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T001920Z-yeast-yat1-surface
    finding_id: shuttle-membrane-transfer
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T103048Z-yeast-cit2-permeability
    finding_id: shuttle-membrane-transfer
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T140157Z-yeast-yat1-translation
    finding_id: shuttle-membrane-transfer
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T174740Z-yeast-crc1-access
    finding_id: shuttle-membrane-transfer
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T205700Z-yeast-carnitine-competition
    finding_id: shuttle-membrane-transfer
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T035011Z-yeast-ach1-acetate
    finding_id: shuttle-membrane-transfer
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T083002Z-yeast-hnm1-choline
    finding_id: shuttle-membrane-transfer
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T152622Z-yeast-rtg2-cit2
    finding_id: shuttle-membrane-transfer
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T173452Z-yeast-por1-carnitine
    finding_id: shuttle-membrane-transfer
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T215924Z-yeast-aspirin-carnitine
    finding_id: shuttle-membrane-transfer
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T030731Z-yeast-yat1-ims
    finding_id: shuttle-membrane-transfer
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T055455Z-yeast-cat2-termini
    finding_id: shuttle-membrane-transfer
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T074112Z-yeast-pex14-cit2
    finding_id: shuttle-membrane-transfer
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T112111Z-yeast-yat2-site
    finding_id: shuttle-membrane-transfer
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T174636Z-yeast-carnitine-balance
    finding_id: shuttle-membrane-transfer
  disposition_reason: Cell extracts remove the boundaries at issue. The two targeting
    designs and the chain-length comparison do not establish how acetylcarnitine exits
    the peroxisome or passes the outer mitochondrial membrane.
actions:
- action_id: resolve-yat2-catalysis
  description: Look for direct product measurements from sequence-identified Yat2
    with assay limits and controls. Match the tested protein to its strain. Keep whole-cell
    abundance, growth and total extract activity separate from intrinsic turnover.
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
  description: Seek localization of endogenous Yat1 with controls that distinguish
    membrane identity and exposed face in the same yeast preparation. Track the assayed
    allele and separate post-translational binding from import in cells.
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
  description: Distinguish residual uptake, peroxisomal exit and mitochondrial outer
    membrane passage using direct transport evidence. Keep the carbon source, strain,
    measured product and citrate alternative explicit.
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
- The Pex13 Results reverse the GAL4 fusion assignments in the Figure 8 legend. The
  separate pull-down supports binding of a fragment to Pex5. Neither comparison establishes
  the order of docking events or shows transfer of a metabolite.
- The Cat2 peptide probes have nine native residues and an added tyrosine. The GFP
  competition reporter carries ten native residues. The independent fitted affinities
  do not measure binding of intact Cat2.
- The Mdm10 sequence figure skips a row number interval. The accession links the reference
  protein without resolving alleles in the experimental strains. Figure 6G of the
  later targeting study quantifies Pxp2, so the Cat2 distribution comparison is qualitative.
- Acetate whole-cell measurements do not separate Cat2 isoforms. The two indexed abstracts
  identify the same studies as the JCB scans. The figures, supplements and database
  annotations are not independent replications.
- The matrix assignment integrates solubility and compartment references. Neither
  the proteomic class score nor matrix activity in an older preparation measures the
  fraction attached to the inner membrane. The two studies of Pex5 used different
  recovery methods. Their estimates cannot be pooled.
- The 2026 study used prior compartment information to select and annotate proteins.
  Its pair lists cannot resolve Yat1 topology. The Yat1–Yat2 row is below both cutoffs.
  The difference of 0.01 between the displayed sum and the combined score does not
  change either comparison.
- The Figure 6 activities for pex11Δ cit2Δ, pex11Δ and cit2Δ are estimates from the
  bar positions. The legend names wild type for statistical comparisons. The Methods
  list both backgrounds for pex11Δ and give no separate cit2Δ single-mutant entry.
  No underlying replicate file or direct test between those bars was used.
- The PRIDE comparison uses the submitted MaxQuant tables, without reprocessing raw
  spectra. MS/MS identification, nonzero LFQ intensity and reporter enrichment are
  different measurements. An NA entry supplies no quantitative upper bound.
- CBORG tools were unavailable in this session. The primary article, its figure, the
  retained mitochondrial supplement and the public PRIDE deposit were inspected directly.
  No external review or author contact occurred.
- In Figures 3B and 4B of Lee et al. the plot keys and captions disagree. The Results
  and plot keys agree on direction. No numeric effect is assigned from either disputed
  curve. The methyl and carbon-1 tracer descriptions also differ.
- The TM260 cells carry different PBS2 plasmids. The paper does not show the corresponding
  RNA blot or matched protein concentrations. Direct inhibition of Agp2 or Hnm1 cannot
  be inferred.
- The one-hour W303-1a blots, the 15-minute BY4741 RNA experiment and the 45-minute
  diploid RNA experiment differ in multiple respects. They do not isolate time as
  the explanation for opposite signs. The diploid data come from a preprint.
- RNA abundance does not measure transport. The raw count checks verify labels and
  direction. Adjusted statistics come from the authors’ deposited analyses. No new
  significance tests were performed.
- The kinase study used engineered strains. Its phospho signal does not quantify occupancy
  at individual sites. The named substitutions in the KT234 Pbs2 construct cannot
  be transferred to the TM260 plasmid by the shared DD label.
- The genotype-by-salt interaction comes from the authors’ joint model. The early
  RNA effect does not establish direct promoter binding. Neither HNM1 contrast establishes
  transport or excludes a smaller response.
- The reprint names BJ1991 generally and PSY142 for the cit2 recipient in the disruption
  paragraph. The lysate and intact-cell axes have different units. Figure 7 shows
  the alternative branches. CoA release follows from the balanced reactions and is
  implicit in the discussion of free CoA on page 33. The double-mutant lysate bar
  approaches ycat but remains below wild type.
- The published correction indexed under PMID 31060928 specifies MATa for BY4741.
  It leaves the CRD1 marker discrepancy between the cross and Table 1 unexplained.
  The named comparisons do not establish which marker the plotted strains carried.
- The glucose acetyl-CoA figure, its Results text and the subsequent paper differ
  on the magnitude of the reduction. All support a decrease. No matrix-specific concentration
  follows from these extracts.
- The original abstract reports unstable peroxisomes in a cit2 background. Neither
  growth of SCIYC06 on plates nor the double-mutant oxidation comparison makes the
  citrate branch the only alternative in all strains.
- The 2018 oxidation methods refer to activity relative to control. Figure 5c and
  d display product distributions with each stack totaling 100%. The graph uses approximate
  shares. Absolute transport rates cannot be reconstructed from these bars.
- The whole-cell comparison in Figure 2C uses plasmid GFP-Fzo1 in W303 derivatives.
  The panel and S1 Table indicate an N-terminal tag despite the reverse order in the
  legend. The genomic fusion in Figure 1 is a separate construct.
- For Figure 2E, dividing each attachment frequency by the sum of the tagged and untagged
  frequencies and taking their difference reproduces the reported values. The wild-type
  score of 18.01 is derived from frequencies of 3.83% and 2.66%. It cannot describe
  a fraction of peroxisomes in intact cells.
- The marker combinations differ between the OLE1 promoter series. S1 Table lists
  RFP-SKL for MCY2101, whereas the Figure 3 legend refers back to the mCherry comparison.
  The within-series trend persists in both cases. The small offset between series
  cannot establish an isolated deletion effect.
- A blue colony reports complementation in a particular tagged strain. The mitochondrial
  omega partner is synthesized outside mitochondria, so complementation before import
  remains possible. The separate full-length GFP experiments and the alpha screen
  do not quantify the relative mitochondrial and cytosolic pools of native Yat2. The
  earlier dual annotation in Table S8 could not be independently verified from the
  2014 supplement.
- The study reports 20 positives and 11 negatives in the validation selection. Table
  S8 lists 21 initial blue and ten initial white entries with paired validation scores.
  One row corresponds to Kgd2, which Figure S1 also labels. The Results name Kgd1.
  Yat2 has no score in either validation column.
- The Cat2 GFP11 tag follows the native C terminus and changes the context of the
  AKL peroxisomal signal. The assay does not identify a translation start site, a
  fraction of protein at each organelle or a membrane attachment.
- The value near −29.84 in the Cat2 oleate cell is repeated across 99 wells, including
  both empty wells. The other 45 control wells on plate 2 have a mean near zero and
  sample standard deviation near one. The origin of the repeated value is uncertain.
- The S-BIAD2409 image file lists match CAT2 to plate 2 well O19 and CRC1 to plate
  2 well I13 in all six conditions. I checked the metadata and quantified workbook.
  I did not remeasure the images or obtain a separate quantitative series for Yat1
  or Yat2.
- The article describes 102 added strains. The Data sheet labels 100 as additional
  strains and two as empty. Fifteen observed calls depart from the numerical rule
  in the legend. The Cat2 and Crc1 calls agree with the displayed scores.
- The study lists PXD006128 twice. The submitochondrial protocol and 216 run names
  match PXD007618. I checked the processed peptide data without repeating raw spectrum
  searches.
- The published ratio for residues 101–124 at row 1373 is consistent with zero for
  a missing signal. The method states 0.01. Neither convention affects residues 2–22
  or 165–182. The peptide ending at residue 327 has no mean ratio.
- Whole-cell estimates combine organelle pools. Recovery in purified fractions cannot
  distinguish all forms of association. The persistence of Cat2 after lysis limits
  interpretation of protease protection.
- The two Cat2–Sdh2 spectra use one peptide pair in one file. Sdh2 Lys17 precedes
  the uncertain mature chain boundary. The data leave protein processing and stable
  attachment unresolved.
- The search lists omitted Yat1 and Yat2. The second study supplied 304 pairs in its
  workbook and reported 338 interactions in the article. Neither search can establish
  absence.
- BiGG displays reversible universal equations. The selected directions follow the
  yeast model bounds. The spelling peroxsiome in CRNtp and spacing in CRNCARtp reproduce
  the authority labels.
- BiGG pools have multiple chemical cross-references. Yeast9 maps the carnitine and
  ester species to individual ChEBI terms. The carnitine balance is a local equation
  sum. It cannot establish feasibility of a whole-cell flux distribution.
- Related yeast models share curation history. The four files provide no independent
  experimental replication. Their peroxisomal equations have no assigned proteins.
- Protein A fusions support localization in oleate-induced cells. Pex11 channel properties
  and the deletion effects on organelle size come from abstracts. Neither demonstrates
  carnitine transport. The fraction gradient for Pex25 cannot be extended to Pex11.
- Yeast9 v9.0.2 assigns either YAR035W or YER024W to cytoplasmic ester formation.
  Its bounds permit forward flux. The same reaction is fixed at zero in v9.1.2. The
  discrepancy concerns model settings and cannot establish enzyme activity.
- Table 4 for IMK640 gives a small nonzero mean for ethanol production with carnitine,
  with uncertainty overlapping zero. The text describes its absence. Biomass yield
  remained below the reference.
- The six-gene cassette includes uptake and intracellular shuttle components. The
  extract value is combined activity. The intact PDA1 ACH1 batch comparison does not
  support a universal change in fermentation.
- The plate and liquid comparisons use different carnitine concentrations. The kinetics
  come from optical density in Table 2 and Figure 7. The images show outgrowth and
  do not measure individual division times or acetyl flux.
- The sequence table and genotypes identify RTG2 despite a heading that names RTG1.
  The MCT1 requirement is specific to one reconstruction. A second evolved line carries
  an early stop. The acetate alternative comes from an abstract about a separate pyruvate
  decarboxylase deficient background.
- The Acs1 assay measured NADH in extracts. Stoichiometry and charge derive from Rhea.
  Shared pools in Yeast-GEM do not establish equal flux, channeling or physiological
  direction in all strains.
- The Acs1 deposit encodes Glu328. S288C has Lys328. The sequence comparison does
  not establish a binding effect or the residue present in every fusion. The Yat2
  reference carries Pro58.
- The Yat1 and Yat2 pair is a targeted retest of an older pair. The GFP library did
  not contain Yat1 as bait. I used the binary correlation thresholds because the exported
  raw correlation field lacks a clear decimal scale.
- GPCA and MAPPIT disagree for Acs1 with Yat1. I compared each score with random controls
  from its own experiment. The first IntAct page served only as an index to reports.
- The earlier search covered the main table of PMID 16407407 and nine sheets from
  PMID 22984289. I also checked all 1,791 entries in the newly available peptide table
  from PMID 16407407. Missing matches cannot establish exclusion because each separation
  samples only part of the proteome.
- In the R16 worksheet, 813 of 1,444 rows had three numeric ratios. The seven missed
  controls include two matrix proteins and five membrane proteins with matrix exposure.
  The unfiltered cytosolic reference runs differed for both Yat proteins.
- The R18 comparison measures proximity to the histone reporter. Its positive calls
  do not establish a nuclear reaction, the native proportions of the two proteins
  or transport of a metabolite.
- The 2009 abstract identifies S. cerevisiae. The exact strain and full experimental
  methods were unavailable. The species observation cannot establish an S288C-specific
  result.
- The chloride and citrate permeability ratios concern one inducible channel among
  at least two activities. The reported unitary currents do not measure net export
  in an intact peroxisome.
- A separate Pex11 preparation favored potassium over chloride. Opposite selectivity
  preferences do not rule out changes with assay conditions or identify the inducible
  protein as Pex11 or Pex25.
- Citrate is represented by its trianion. The abstract does not establish the protonation
  state in the pore, a particular membrane orientation or transport of carnitine species
  below the reported size threshold.
- The proposed supply of citrate by Cit2 draws on fractionation, a pathway diagram
  and separate permeability measurements. None follows newly formed citrate across
  the peroxisomal membrane in living cells.
- Galactose-grown CW252 derivatives, BY4742 derivatives in rich glucose medium and
  S288C cells in synthetic medium differ in strain and culture conditions. The three
  RNA assays cannot be treated as paired observations.
- The fractionation assay measures RNA recovery. The puromycin treatment included
  salt. The uridine cutoffs in the RNA recording study use nested subsets of the same
  reads.
- The untreated ribosome libraries have insufficient CAT2 and CRC1 input for classification.
  Arrest prolongs the opportunity for proximity labeling. These comparisons do not
  establish a drug requirement for import.
- Ribosome proximity cannot resolve the start site of CAT2 translation or the membrane
  face occupied by mature Yat1. A lack of enrichment leaves other routes to mitochondria
  possible.
- MitCOM detected Cat2 and Crc1 peptides in isolated mitochondria. The compartment
  field uses prior annotations. Missing Yat1 and Yat2 rows cannot exclude a small
  or transient mitochondrial pool.
- Figure values are approximate readings of bar lengths. Measuring several points
  along a bar checks the graphical reading. It does not recover replicate observations
  or uncertainty.
- The oleate experiment combines carbon dioxide and soluble products. The supplied
  ester experiment counts carbon dioxide alone. Subtracting the percentages would
  not estimate the share of either route.
- The two spheroplast studies cite the same marker paper. Its probe, strain, temperature
  and buffer limit transfer of the digitonin titration. The reported assay conditions
  remain specific to each study.
- The peroxisomal damage control used C8:0-CoA. The separate porin experiment used
  NADH. Neither determines the permeability of the mitochondrial outer membrane to
  acetylcarnitine.
- The whole-cell experiment does not specify the configuration of acetylcarnitine.
  Its identity in the graph leaves that configuration open. This does not imply the
  use of a racemic mixture.
- Optical density and the oxidation of labeled oleate are different readouts. A similar
  density after 120 hours does not imply similar growth kinetics or equal oxidation.
- The percentage estimates come from published plots. Comparing supplemented cells
  requires a wild-type reference at the same dose. The bar heights do not recover
  replicate variation.
- The deletion and competition series use different strain and substrate combinations.
  They cannot determine whether Hnm1, Agp2 or another surface protein accounts for
  the inhibition.
- The Buu and Fleck studies were available here as indexed abstracts. They support
  the fractionation result, differential complementation and the ranking of transfer
  and hydrolysis. They provide no quantitative reverse rate. The cytoplasmic annotation
  does not exclude the predominant mitochondrial fraction.
- The mitochondrial M+2 acetyl-CoA fraction was calculated from glutamate and N-acetylglutamate.
  Whole-cell acetyl-CoA was measured directly. A nonsignificant difference across
  strains does not establish equivalent labeling. Neither readout assigns the CoA
  donor.
- Chen and colleagues report residual growth on solid glucose medium but loss of growth
  in washed liquid cultures. The full-length strain is YACH02 in Table 1 and Figure
  4, with YACH002 in the rate sentence. The localization experiment comes from a different
  study. Neither comparison directly assays reverse catalysis or transport of acetate.
- Loss of respiratory competence was scored by subsequent growth on ethanol. The respiratory
  quotient comes from separate chemostats. The double deletion in that study, the
  pyruvate decarboxylase defect in IMI076 and the two evolved synthetase-deficient
  lines test different ways of supplying acetyl groups.
- The carnitine amounts are visual estimates from a plot of two independent analyses.
  The study does not resolve retained free carnitine from labeled products. The plotted
  differences cannot establish a saturation point.
- The available 1990 abstract supports the CTR sequence length and disruption phenotype.
  It does not report the carnitine competition attributed to that study in 2013. I
  could not verify the original competition assay or its conditions.
- The kinase comparison identifies yck2-2ts in Table 1 and yck2-1ts in the Figure
  6 legend. The independent end4-1 result supports separation of the early change
  in choline uptake from internalization without resolving the kinase allele.
- The stress paper spells the transporter gene HMN1 and cites work on HNM1. The relevant
  genotype and data are unavailable in its strain table and figures. I did not assign
  the phenotype to a verified HNM1 deletion.
- K699 and W303-1B are distinct from the reference strain. The S288C sequences verify
  reference residue numbering. The exact experimental alleles may differ elsewhere.
- The tagged reporters and purified fusion proteins answer different questions. The
  combined Rtg3 mutant cannot establish the contribution of each residue or the order
  of phosphorylation.
- The two long-term studies use different normalizations. Their bars support the direction
  of the expression change. I did not pool the fold changes or infer a quantitative
  effect from near-baseline deletion bars.
- The extract assay reports total activity after eight hours. The RNA assay used a
  separate five-hour measurement. These comparisons cannot apportion activity among
  synthases or identify the source of the intracellular citrate.
- The 1995 study was checked at abstract level. It concerns null mutants and mitochondrial
  CS1 overexpression on acetate. The effect of the W168L variant on CIT2 remains unmeasured
  in the shuttle experiment.
- The salt studies did not trace peroxisomal citrate or acetylcarnitine through either
  membrane. Their expression results do not establish that Hog1 controls carnitine
  transport.
- RNA was measured in growing cultures. The study did not report separate PCR validation
  for these six target genes. CIT1 in the validation panel is distinct from CIT2.
- The rate estimates are visual readings of figures with different scales. The authors
  report three independent experiments. Similar wild-type means do not establish equivalence.
- The mitochondrial DNA deficit, altered abundance of mitochondrial components and
  several concurrent transcriptional changes prevent attribution of the phenotype
  to the permeability of a single pore.
- The shared catalog lookups for the paper and supplement were incomplete. The LBNL
  resolver returned a download page. I inspected the article in PMC, the original
  figure images and the publisher files for Dataset 1 and Figures S5 through S7. CBORG
  tools were unavailable.
- The deposited matrix reproduces the treatment contrasts. It does not reproduce the
  magnitudes in the untreated strain column for these five probes. The difference
  in processing, if any, remains unknown.
- Figure 4 supports the direction and reported significance of the PCR response. I
  did not estimate exact fold changes from bar heights. Separate tests within strains
  do not establish an interaction.
- The transferase assay used total extracts. The citrate synthase assay used a different
  fraction. Neither measures traffic through intact membranes or attributes the treatment
  effect to a particular enzyme.
- Shared catalog retrieval did not supply the files. The institutional resolver located
  the open article at Europe PMC. I checked the PMC figure, the processed GEO matrix
  and the chemical authority. CBORG was unavailable.
- I checked the deposited search results and reference sequences without rescoring
  spectra. The 0.01 peptide filter is a sensitivity check. The only Yat1 peptide crossing
  residue 25 fails it. The data do not establish the complete sequence of Yat1 in
  either wild type.
- The workbook and PRIDE search come from the same experiments. I compared conditions
  by their sample labels. Two workbook columns had their strongest intensity correlation
  with the same search run. I did not infer a one-to-one mapping from those correlations.
- The Yat1 and Yat2 signal tables contain missing values. A missing intensity does
  not establish lack of the protein. Direct peptide counts cannot supply the missing
  quantitative comparisons.
- Neither a captured Yat protein nor an individual peptide identifies an exposed catalytic
  region. The probes also recovered proteins from two different mitochondrial membranes.
  A peripheral association or indirect recovery remains possible.
- The mutant matrix identifications of Yat2 all concern residues 793–806. The observations
  cannot establish active import, matrix residence or substrate specificity.
- The organelle pellet contains both mitochondria and peroxisomes. Its percentage
  measures recovery. I used the marker peaks in Figure 3 to interpret the gradients.
  These constructs do not quantify the native ratio of Cat2 forms.
- The 66-base deletion and current sequence place the second methionine at 23. The
  paper calls it residue 24. A recovered N terminus alone cannot distinguish alternative
  initiation from processing or identify the responsible protease.
- The Cat2 and Sdh2 chain ends were measured separately from the cross-links. The
  Lys17 contact constrains the Sdh2 molecule in that sample. It cannot establish how
  common that form was or identify the Cat2 N terminus.
- I checked the deposited search output without rescoring raw spectra. The individual
  0.01 cutoff and the exclusion of secondary peptide assignments are sensitivity analyses.
  Eighteen Cat2 peptide and run combinations carried a tandem identification flag
  without a positive spectrum count.
- A positive spectrum identifies sequence from a protein recovered before digestion.
  It does not localize the probe label to the peptide. The two early Cat2 assignments
  come from different mutants, each in one run. Neither establishes the route or rate
  of transport.
- The substitution alters one residue in tagged Pex14. The phosphopeptides establish
  site assignments. They give no estimate of occupancy. These assays leave open whether
  phosphorylation of native Pex14 is sufficient to change Cit2 import.
- The reported band intensities are relative to separate postnuclear inputs. They
  do not form a mass balance. The organelle pellet includes other compartments. The
  reported microscopy sample sizes count cells and do not specify independent cultures.
- The GFP-Cat2 panels support qualitative colocalization in glucose. They do not test
  the oleate condition used for GFP-Cit2 fractionation or quantify native Cat2 import.
- The growth comparison across Figures 3 and 6 is descriptive. The reported P value
  in Figure 6 tests two strains carrying extra CIT2. It cannot establish equivalence,
  restoration of import or the route that carries acetyl groups.
- The six protein-group columns cover tagged preparations. Detection alone does not
  show enrichment over an untagged control, direct binding, catalytic activity or
  the membrane face that carries the protein.
- The crystallographic distances come from mouse enzyme models. The validation report
  measures model fit. It does not locate an individual proton or establish the geometry
  of Yat2.
- The mouse H343E protein retained measurable activity with acetyl-CoA. H343A did
  not. These results do not test the effect of serine in mouse or yeast.
- The aligned position persisted across four scoring schemes and two yeast comparisons.
  The alignment cannot rule out a different catalytic arrangement. A short sequence
  pattern elsewhere in Yat2 would not establish such a site.
- The two published YAT2 coding regions and DQ332571.1 identify specific sequences.
  They do not identify every historical assay strain or describe the abundance or
  folding of its protein.
- Equality of the three model balances does not establish a transport rate, the relative
  use of the routes or the existence of an obligate exchanger.
- Cancellation of CoA intermediates assumes a shared pool. Compartment boundaries
  may prevent that pairing.
- The two reconstructions share reaction definitions. Their agreement is not independent
  experimental replication.
- The full-length sequence identifies the VIN13 allele. The shortened construct is
  described by its design. The chain-length panel gives conflicting targeting labels
  and normalizes away absolute activity. No localization or absolute mutant rate follows
  from it.
- The measured distances and kinetic effects belong to mouse enzyme. For Yat2 the
  direct alignments give Thr684 or Ser713 for the serine contact. Comparison through
  the yeast paralogs gives Ala676 or Thr684. No unique assignment survives all comparisons.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20270101T174636Z-yeast-carnitine-balance
  relationship: The preceding review compared transfer across membranes and the balance
    of free coenzyme A. This review checks the unlocalized Cat2 activity that can
    be measured after disruption of the cells.
notes:
- RHEA:21137 describes the assayed reaction without a compartment. The earlier peroxisomal
  activity retains its own supporting evidence. These descriptions represent the same
  chemical conversion.
- This self-review retains all three findings. The mouse measurements cannot substitute
  for evidence of product formation by Yat2.
```
