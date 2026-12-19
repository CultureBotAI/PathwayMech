# Scientific successor review of salvage pathways of pyrimidine ribonucleotides

- Review: 20261219T193648Z-yeast-cytidine-entry-and-kinase-specificity
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-19T19:36:39.777014Z
- Finished UTC: 2026-12-19T19:36:48.045728Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Fcy2 connects external cytidine to three proposed intracellular routes. Yeast genetics and assays distinguish hydrolysis, deamination and ATP-dependent phosphorylation. Ura6 supports recovery of UDP from UMP. The GTP-dependent cytidine catalyst and ATP-dependent CMP turnover by Ura6 remain unresolved.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 72cfde9bc0b505a3137f7a9daad36336b17de24c.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_YEAST-RNT-SALV | data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml | maintained | salvage pathways of pyrimidine ribonucleotides |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-q6-salvage-and-pterin-release-1219/kgx | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | 8448 passed, 3 skipped, 22 warnings in 9804.33s (2:43:24) |
| git diff --check | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_YEAST-RNT-SALV.

Fcy2 connects external cytidine to three proposed intracellular routes. Yeast genetics and assays distinguish hydrolysis, deamination and ATP-dependent phosphorylation. Ura6 supports recovery of UDP from UMP. The GTP-dependent cytidine catalyst and ATP-dependent CMP turnover by Ura6 remain unresolved.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_YEAST-RNT-SALV.

Uptake kinetics and a separate membrane fraction comparison support Fcy2. Tracer products and independent recombinant measurements support both cleavage routes. Two deposited translations match the reviewed Ura6 sequence. The SOC8 time course measures UDP. The yeast cytosine and cytidine deaminases have distinct zinc sites and assemblies. Free uracil induced UPRTase activity in cells, while UMP inhibited its own production in a yeast fraction. All 67 imported facts were checked. The graph retains 65 and withholds two donor-specific catalyst links. Seven SGD mappings and the separate Fcy2 identity agree with reviewed S288C entries. Fourteen chemical equations, including adjacent pathway comparisons, were checked for atom and charge balance. The Fur1 output follows the ionic Rhea form. The main text, supplement, reaction metadata and time courses distinguish the two recombinant kinase systems.

### Reassessment of previous findings and remaining evidence gaps

completeness: concern. Targets: gomodel:YeastPathways_YEAST-RNT-SALV.

Keep both findings open. The yeast Urk1 experiment supports ATP donation. Rhea defines the GTP chemistry without assigning a yeast protein. Ura6 evidence for ATP and UMP does not determine the result with CMP. The provisional transfer through CDP also leaves open the precise assignment to Ynk1.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_YEAST-RNT-SALV.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### gtp-cytidine-catalyst: GTP-dependent cytidine kinase has no validated catalyst

major / open / confirmed; issue key: pyrimidine-salvage-20261212-gtp-cytidine-catalyst.

The imported CYTIDINEKIN-RXN requires GTP. The only citation on the Rhea reaction concerns a bacterial enzyme. In yeast the URK1-dependent comparison added ATP and tracked labeled cytidine. CMP and CDP were present by three minutes. The cellular readout measured incorporation. Neither experiment assigns a GTP-dependent yeast kinase. Fcy2 supports entry of cytidine. The five material roles, location and process membership for the GTP reaction remain predictions.

### ura6-cmp-specificity: ATP-dependent CMP phosphorylation by molecularly identified native yeast Ura6 remains disputed

major / open / confirmed; issue key: pyrimidine-salvage-20261212-ura6-cmp-specificity.

Both historical coding records match the S288C Ura6 protein, and the SOC8 comparisons establish UMP phosphorylation. The purified SOC8 endpoint lacks a comparable CMP signal. Commercial yeast preparations supported ATP-dependent CMP phosphorylation but lack matched molecular identities. The two adenine-nucleotide structures, the deoxycytidylate study and the coupled GTP/CMP assay leave the exact ATP/CMP pairing unresolved. Cytidine labeling in extracts does not identify the enzyme for the second transfer.

## Recommended Actions And Acceptance Checks

### resolve-gtp-cytidine-catalyst

Check yeast measurements that identify the phosphate donor and the catalyst for conversion of cytidine to CMP, or a revision of the imported assignment. Keep the ATP experiment distinct from the GTP proposal. Cytidine entry, growth and macromolecular incorporation cannot distinguish these donors.

- Verify exact yeast protein, preparation, donor and substrate identity, product detection and controls.
- Write only evidence-backed changes through native curation/history; regenerate, validate and save a successor scientific assessment.

### resolve-ura6-cmp-specificity

Check the complete 1992 and 1993 comparisons for preparation, phosphate donor, acceptor and product-specific readout. Seek quantified ATP-dependent CMP conversion or a detection limit for molecularly identified yeast Ura6. Distinguish ribo-CMP from dCMP and coupled triphosphate formation from isolated diphosphate production.

- Verify exact yeast protein, preparation, donor and substrate identity, product detection and controls.
- Write only evidence-backed changes through native curation/history; regenerate, validate and save a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 132 top-level edges and 67 references. Uptake kinetics and a separate membrane fraction comparison support Fcy2. Tracer products and independent recombinant measurements support both cleavage routes. Two deposited translations match the reviewed Ura6 sequence. The SOC8 time course measures UDP. The yeast cytosine and cytidine deaminases have distinct zinc sites and assemblies. Free uracil induced UPRTase activity in cells, while UMP inhibited its own production in a yeast fraction. |
| predecessor | reviews/structured/20261218T044944Z-yeast-pyrimidine-hydrolysis-and-feedback/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Keep both findings open. The yeast Urk1 experiment supports ATP donation. Rhea defines the GTP chemistry without assigning a yeast protein. Ura6 evidence for ATP and UMP does not determine the result with CMP. The provisional transfer through CDP also leaves open the precise assignment to Ynk1. |
| projection | Final generated record page and KGX export for gomodel:YeastPathways_YEAST-RNT-SALV; .temp/causal-graphs-2026-12-10/yeast-q6-salvage-and-pterin-release-1219/final-projection-reading.json and .temp/causal-graphs-2026-12-10/yeast-q6-salvage-and-pterin-release-1219/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. All protein mappings are unchanged. The source checksums distinguish individual deposits, reports and supplementary tables. |
| source-bindings | research/causal_graphs/2026-12-10/yeast-q6-salvage-and-pterin-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | Uptake kinetics and a separate membrane fraction comparison support Fcy2. Tracer products and independent recombinant measurements support both cleavage routes. Two deposited translations match the reviewed Ura6 sequence. The SOC8 time course measures UDP. The yeast cytosine and cytidine deaminases have distinct zinc sites and assemblies. Free uracil induced UPRTase activity in cells, while UMP inhibited its own production in a yeast fraction. |
| ura6-1990-figure5 | PMID:2172245; Original Figure 5 on printed p. 19124, CMP and dCMP lanes, internal ATP-only controls and UMP/dUMP positive lanes. The named journal article is the source of the independently preserved Semantic Scholar figure crop. | supports | Direct inspection of the original 1990 lane labels and diphosphate migration zone finds no visible CMP spot under those conditions. Identical raster bytes were returned by both the original figure object and its CDN. |
| ura6-1990-assay | PMID:2172245; Original printed pp. 19123–19125, Table I and Figure 3 purification, Figure 5 legend and Results, and Table III selected acceptors. Bound digest is for selected PDF page-text extraction from the public copy. | supports | The original article names strain G1906c/YEp352-SOC8, final fraction V, radiolabelled ATP, nucleotide concentrations and duration. Table III reports no CMP kinetics. |
| 1992-positive-abstract | PMID:1333436; Indexed authors’ abstract in Europe PMC, verified against the archived publisher abstract. The article Methods and quantitative rates were unavailable. | supports | The authors report significant CMP activity and no GMP activity. The abstract does not provide enough information to match the 1990 preparation and detection conditions. |
| kohno-native-yeast-atp-cmp | DOI:10.1271/bbb1961.47.19; Original pp. 19–22, Materials and Methods, Tables I and II (acceptor series and footnote a), Figures 1 and 4. | supports | The 280-fold purified Oriental Yeast Co. baker’s-yeast preparation is apparently homogeneous by the reported gel. With ATP, CMP gave 77% relative activity and apparent Km 0.071 mM. The separate UMP donor panel and dUDP chromatography were distinct assays. |
| haynie-mixed-yeast-atp-cmp | PMID:1693485; Original pp. 211, 213–215. General reagents, equations 15–17, UMP/CMP assay and Table 2, P-100 fraction. | supports | Adding CMP to the ATP-containing brewer’s-yeast fraction increased the PK/LDH-coupled indicator rate. ADP dominated the indicator and the final P-100 fraction contained 35 units in 10 mg of protein. No gene or strain identity was demonstrated. |
| recombinant-ura6-gtp-system | PMID:42177801; Main §§2.2–2.3 and Table 1. The supplementary Fig. S3a and the archived CMP reaction metadata specify the distinct preparation. | supports | The recombinant ScURA6 and acetate kinase coupled system used CMP with GTP as initial donor and produced CTP. |
| gtp-cmp-hplc-timecourse | DOI:10.48436/75wtx-m8t21; Original deposit, Enzyme_Characterization_Compiled_Timecourse_Report.csv, CMP/ScURA6Characterization block, five RP-HPLC time points. | supports | The net CTP signal increased from 0.1 to 6.9 mM. CDP was below detection at all sampled times. The assay gives no direct GDP result. |
| gtp-cmp-reference-equation | RHEA:79856; Rhea release 142 directed substrates/products for 79856, master 79855. RDF contains1 relations. | supports | GTP and CMP are formal substrates and CDP and GDP are formal products, with coefficient one for each nucleotide. |
| go-cam-four-donor-facts | gomodel:YeastPathways_YEAST-RNT-SALV; Yeast model dated 2024-07-15, facts 8 and 58 for RXN-11832, and facts 18 and 44 for CYTIDINEKIN-RXN. | supports | The deposited model assigns each of these two activities to the cytosol and to the salvage process. Both pairs carry imported model evidence. |
| kurtz-urk1-kinase-donor | PMID:10501935; Materials and methods, enzyme assays, uridine/cytidine kinase reaction mixture and crude extract. Results on cytidine phosphorylation in urk1 mutants. | supports | The yeast extract kinase assay used ATP with labeled cytidine or uridine. It supports ATP-dependent Urk1 activity. The authors did not test the matching GTP/cytidine reaction or determine its site in the cell. |
| cytidine-product-series | PMID:10501935; Kurtz et al. (1999), Table 1 on p. 131 and Figures 3–5 with the discussion of the chromatograms on pp. 133–134. | supports | FL100 produced labeled uridine and uracil from cytidine. Uracil persisted without Cdd1. Loss of cytosine deaminase trapped cytosine and additional loss of nucleosidase left cytidine alone. The products distinguish two paths to uracil. Neither path requires a GTP-dependent kinase. |
| urh1-rescue | PMID:12111094; Kurtz et al. (2002), pp. 134–136, Table 1, Figures 2–4 and accompanying text. | supports | Complementation restored labeled uracil formation from uridine. Phosphate and Tris gave similar rates. The H254A variant reduced Vmax approximately 30-fold with little change in Km. Cytidine cleavage is attributed to the earlier study. |
| uridine-inhibition-series | PMID:12111094; Kurtz et al. (2002), pp. 134 and 136, inhibition methods, substrate specificity and Table 2. | supports | The extract measurements classify cytidine and inosine as noncompetitive inhibitors of uridine hydrolysis, with apparent Ki values of 2 and 3 mM. Ribosylthymine and deoxycytidine were competitive inhibitors at 2 and 3 mM respectively. The assay does not establish turnover of every inhibitor. |
| commercial-nucleosidase | PMID:237897; Magni et al. (1975), pp. 9–10 and 12–13, Assays I and II, Specificity, Inhibitors and Figure 2. | supports | Phosphate removal and the ribose phosphate tracer control support hydrolysis. This preparation hydrolyzed uridine and ribosylthymine without detectable cytidine cleavage. Ribose and ribosylthymine inhibited uridine hydrolysis competitively with Ki values of 7.2 and 0.07 mM. No protein sequence was reported. |
| urh1-tag-cleavage | PMID:19001417; Belenky et al. (2009), pp. 159, 161 and 162, purification, kinetics and Table 1, and the supplement entry for pPAB003. | supports | Recombinant Urh1 was purified after removal of its fusion tag. The reported uridine Km of 1.6 mM and kcat of 20 per second give a specificity constant of 12,500 per molar per second. |
| urh1-kinetic-correction | DOI:10.1016/S0021-9258(20)32533-3; Journal of Biological Chemistry 284, p. 8208, correction to the uridine row of Table 1 on p. 162, PMC2658113. | supports | The correction gives a uridine specificity constant of 12,500 per molar per second, tenfold below the value in the original table. |
| uracil-assay-and-product | PMID:240734; Natalini et al. (1975), pp. 1008–1010, Tables I–II, Figures 1–2, the product inhibition paragraph and the pathway scheme. | supports | A commercial yeast fraction formed labeled UMP from uracil in a PRPP-dependent assay. Magnesium was required and 0.42 mM UMP decreased activity by 62%. The authors give two inconsistent ways to read the uracil concentration. The proposed sequence is supported by separate assays for its individual steps. |
| yeast-ynk1-identity | UniProtKB:P36010; Reviewed yeast entry P36010, genes/0, references/0 and uniProtKBCrossReferences/22. | supports | The historical YNK genomic sequence report is linked to YNK1 and to YKL067W, SGD S000001550. The sequence reference names strain SP1. |
| ynk1-genetics | PMID:8392963; Fukuchi et al. (1993), Europe PMC MED abstract, gene dosage and disruption. | supports | Overexpression raised yeast nucleoside diphosphate kinase activity. Disruption retained about 10% of the wild-type activity. The assay substrates are not identified in the abstract. |
| kinase-acceptor-series | PMID:1659321; Jong and Ma (1991), Europe PMC MED abstract, substrate specificity and kinetic studies. | supports | The yeast nucleoside diphosphate kinase accepted CDP, ranking it below dTDP and above UDP. ATP appeared in a separate donor series. These measurements concern phosphorylation of diphosphates. They do not establish phosphate transfer onto CMP by Ura6. |
| ynk1-phosphorylation | PMID:12472466; Amutha and Pain (2003), pp. 806–807, kinase assay and Figure 1B–D with the text on metal dependence. | supports | The His-tagged protein accepted label from ATP and lost it with GDP. The H119G variant lacked detectable autophosphorylation and coupled activity. The coupled assay used ATP and dTDP. The magnesium dependence is reported in the text. |
| ynk1-compartments | PMID:12472466; Amutha and Pain (2003), subcellular fractionation and protease protection, Figures 2C, 3A and 4A–F with their accompanying text. | supports | The authors detected a cytosolic pool and a smaller protected mitochondrial pool. The deletion control, fraction markers, release after opening the outer membrane and protease controls support intermembrane localization. The protection comparison used a C-terminal triple HA tag. |
| salvage-urh1-sequence | UniProtKB:Q04179; #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/20 / #/sequence, #/comments/0 | supports | URH1 at YDR400W is the S288C gene for Q04179. The reviewed protein record links it to SGD:S000002808. This reference identity leaves strain and construct differences open. Q04179 is 340 residues, with a calculated mass of 37,960 Da and Leu259. The function comment includes activity on cytidine. The reviewed sequence is the S288C comparator. |
| salvage-urk1-donors | UniProtKB:P27515; #/comments/1/reaction / #/comments/2/reaction | supports | P27515 is annotated to RHEA:16825, uridine + ATP = UMP + ADP + H(+). The equation identifies the substrate scope of the annotation. P27515 is annotated to RHEA:24674, cytidine + ATP = CMP + ADP + H(+). The equation identifies the substrate scope of the annotation. |
| salvage-ynk1-pair | UniProtKB:P36010; #/comments/2/reaction / #/comments/4/kineticParameters/michaelisConstants/1, #/comments/4/kineticParameters/maximumVelocities/1, #/comments/4/kineticParameters/maximumVelocities/7 | supports | P36010 is annotated to RHEA:18113, a ribonucleoside 5'-diphosphate + ATP = a ribonucleoside 5'-triphosphate + ADP. The equation identifies the substrate scope of the annotation. The reviewed entry lists CDP with a Km of 300 µM and a maximum rate of 220 µmol/min/mg. ATP has a separate rate entry. These annotations do not identify the second nucleotide or the preparation in each assay. |
| salvage-ura6-caution | UniProtKB:P15700; #/comments/0, #/comments/1, #/comments/9 / #/uniProtKBCrossReferences/0, #/uniProtKBCrossReferences/1, #/sequence | supports | The reviewed entry contrasts reports favoring CMP and AMP with those favoring GMP and dTMP. Its explicit catalytic equation is for UMP and ATP. The caution summarizes a dispute. It does not resolve the ATP/CMP assignment. The reviewed entry pairs M31455 with AAA35194.1 and M69295 with AAA35200.1. Both translations match the reviewed sequence. The sequence comparison supports the modern calculated mass without revising the mass reported in 1991. |
| salvage-fcy1-zinc | UniProtKB:Q12178; #/comments/0, #/comments/5, #/sequence / #/comments/2/cofactors/0 | supports | The 158-residue S288C protein is annotated as a homodimer that hydrolyzes cytosine to uracil. The activity concerns the free base. The reviewed entry assigns zinc to Fcy1 and cites PMID 12637534, 12906827 and 15879217 with ECO:0000269. The deposit 1P6O is linked to the second study. |
| salvage-cdd1-assembly | UniProtKB:Q06549; #/comments/1/reaction / #/comments/3, #/comments/4, #/sequence | supports | Q06549 is annotated to RHEA:16069, cytidine + H2O + H(+) = uridine + NH4(+). The equation identifies the substrate scope of the annotation. The reviewed 142-residue entry lists zinc without an individual evidence code and calls the protein a homodimer. The 1R5T assembly differs from this annotation. |
| salvage-fur1-starts | UniProtKB:P18562; #/comments/2/cofactors/0, #/comments/2/note / #/sequence, #/comments/8, #/comments/9, #/comments/10, #/comments/11, #/comments/12 | supports | The magnesium assignment and the note on one Mg-PRPP per subunit both have evidence code ECO:0000250. The binding model is based on similarity. The reviewed Fur1 protein contains 216 residues. The sequence cautions describe erroneous initiation and extended N-termini. The older 251-residue translation is not taken as the length of the S288C protein. |
| salvage-fcy2-identity | UniProtKB:P17064; #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/18, #/uniProtKBCrossReferences/21, #/sequence / #/comments/0, #/uniProtKBCrossReferences/36, #/uniProtKBCrossReferences/38 | supports | Reviewed S288C Fcy2 is a 533-residue protein encoded by YER056C. The gene matches GeneID 856783 and SGD S000000858. This identifies the reference separately from the strains in the transport study. The function summary lists cytosine and purines. SGD assigns GO:0015212 and GO:0015861 by direct assay. Both cytidine annotations refer to PMID 10501935. They represent one experiment series. |
| salvage-atp-cmp-equation | RHEA:11600; Rhea 142 RDF, rh:11600 rh:directionalReaction rh:11601. Direction 11601, rh:substrates rh:11600_L and rh:products rh:11600_R. | supports | The approved direction 11601 reads CMP + ATP =&gt; CDP + ADP. The ATP/CMP equation is distinct from the GTP/CMP assay. The reacting protein in the historical yeast fractions is unidentified. |
| salvage-uprt-synthesis | RHEA:13017; Rhea 142 RDF, rh:13017 rh:directionalReaction rh:13019. Direction 13019, rh:substrates rh:13017_R and rh:products rh:13017_L. / Rhea 142 RDF, rh:13019 rh:products rh:13017_L, rh:contains1 rh:Participant_13017_compound_2106, rh:compound rh:Compound_2106, rh:accession. | supports | The approved direction 13019 reads 5-phospho-alpha-D-ribose 1-diphosphate + uracil =&gt; UMP + diphosphate. Use the reverse of the master for UMP synthesis from PRPP and uracil. The ionic product CHEBI:33019 is the trianion of the acid named in the import. RHEA:13019 assigns diphosphate (CHEBI:33019) to the products side. The unit coefficient is explicit in rh:contains1 on rh:13017_L. |
| salvage-uridine-hydrolysis | RHEA:15577; Rhea 142 RDF, rh:15577 rh:directionalReaction rh:15578. Direction 15578, rh:substrates rh:15577_L and rh:products rh:15577_R. | supports | The approved direction 15578 reads uridine + H2O =&gt; D-ribose + uracil. The chosen substrate is uridine. The D-ribose term specifies the furanose form. The experiments do not measure its anomer distribution. |
| salvage-cytidine-deamination | RHEA:16069; Rhea 142 RDF, rh:16069 rh:directionalReaction rh:16070. Direction 16070, rh:substrates rh:16069_L and rh:products rh:16069_R. | supports | The approved direction 16070 reads cytidine + H2O + H(+) =&gt; uridine + NH4(+). Cytidine deamination retains the ribose moiety in uridine. Free cytosine is a different substrate. |
| salvage-uridine-kinase | RHEA:16825; Rhea 142 RDF, rh:16825 rh:directionalReaction rh:16826. Direction 16826, rh:substrates rh:16825_L and rh:products rh:16825_R. | supports | The approved direction 16826 reads uridine + ATP =&gt; UMP + ADP + H(+). ATP donates phosphate to uridine. This equation does not specify a kinase for a different donor. |
| salvage-cytosine-deamination | RHEA:20605; Rhea 142 RDF, rh:20605 rh:directionalReaction rh:20606. Direction 20606, rh:substrates rh:20605_L and rh:products rh:20605_R. | supports | The approved direction 20606 reads cytosine + H2O + H(+) =&gt; uracil + NH4(+). The deamination substrate is free cytosine. The model accounts for ammonium and proton balance. |
| salvage-atp-cytidine | RHEA:24674; Rhea 142 RDF, rh:24674 rh:directionalReaction rh:24675. Direction 24675, rh:substrates rh:24674_L and rh:products rh:24674_R. | supports | The approved direction 24675 reads cytidine + ATP =&gt; CMP + ADP + H(+). Use ATP as donor for cytidine, independent of the imported GTP reaction. |
| salvage-cdp-extension | RHEA:25237; Rhea 142 RDF, rh:25237 rh:directionalReaction rh:25238. Direction 25238, rh:substrates rh:25237_L and rh:products rh:25237_R. | supports | The approved direction 25238 reads CDP + ATP =&gt; CTP + ADP. The model places CDP in the acceptor position. A chemical equation alone cannot identify a physiological yeast donor and acceptor pair. |
| salvage-cytidine-hydrolysis | RHEA:27958; Rhea 142 RDF, rh:27958 rh:directionalReaction rh:27959. Direction 27959, rh:substrates rh:27958_L and rh:products rh:27958_R. | supports | The approved direction 27959 reads cytidine + H2O =&gt; cytosine + D-ribose. Cytidine cleavage yields cytosine and D-ribose. The yeast assignment rests on the separate URH1 evidence. |
| salvage-gtp-cytidine | RHEA:28162; Rhea 142 RDF, rh:28162 rh:directionalReaction rh:28163. Direction 28163, rh:substrates rh:28162_L and rh:products rh:28162_R. / Rhea 142 RDF, rh:28162 and rh:28163, literature citation and directional equation. | supports | The approved direction 28163 reads cytidine + GTP =&gt; CMP + GDP + H(+). The directional citation is PMID 211379. This equation is a chemical comparison for the GO-CAM prediction. The yeast ATP assay does not establish a GTP donor. Rhea cites PMID 211379 for the cytidine and GTP reaction. Neither the reaction nor that citation identifies a yeast catalyst. |
| salvage-gtp-cmp | RHEA:79856; Rhea 142 RDF, rh:79855 rh:directionalReaction rh:79856. Direction 79856, rh:substrates rh:79855_L and rh:products rh:79855_R. | supports | The approved direction 79856 reads GTP + CMP =&gt; CDP + GDP. Component equation in the coupled GTP/CMP system. The biochemical reference does not identify the catalyst for the yeast record. |
| salvage-ump-kinase | RHEA:24400; Rhea 142 RDF, rh:24400 rh:directionalReaction rh:24401. Reaction 24401, rh:substrates rh:24400_L and rh:products rh:24400_R. | supports | Rhea assigns UMP and ATP to the input side and UDP and ADP to the output side. The four roles balance with unit coefficients and no additional proton. |
| salvage-cmp-donor-unknown | PMID:1333436; Europe PMC MED 1333436, abstract, URA6 suppression and nucleotide specificity. | supports | The authors attribute rescue of AMP kinase deficiency to a side activity of yeast uridylate kinase. They report CMP phosphorylation and lack of significant GMP phosphorylation. The abstract leaves the donor for CMP, the product assay and the protein preparation unspecified. |
| salvage-soc8-lane-panel | PMID:2172245; Printed p. 19124, Fig. 5, CMP, UMP, dCMP and dUMP lanes against ATP-only lanes. The source hash identifies the autoradiogram. | supports | Strong diphosphate spots are visible with UMP and dUMP. The CMP and dCMP lanes lack a comparable spot at that position. The image supplies no numerical upper bound on activity. |
| salvage-soc8-series | PMID:8391780; Europe PMC MED 8391780, abstract, SOC8 identity and characterization. | supports | The purified yeast UMP kinase is assigned to SOC8, allelic with URA6. UMP and dUMP showed high activity. ATP and dATP were the best donors. The acceptor list includes GMP and omits CMP. The separate donor series does not resolve ATP with CMP. The purified UMP kinase required a divalent cation and was active from pH 6 to 9.5. The abstract does not give the number of magnesium ions bound. |
| salvage-fcy2-entry | PMID:10501935; Kurtz et al. (1999), pp. 132–133, Cytidine transport, initial velocity paragraph. / Kurtz et al. (1999), p. 133, continuation of Cytidine transport, first paragraph. / Kurtz et al. (1999), p. 133, end of Cytidine transport. | supports | Wild-type yeast took up cytidine. The authors report an apparent Km of 1.1 mM. They measured the initial uptake of externally supplied substrate. The measurement does not specify a cytosolic concentration or an enzyme receiving cytidine. Cytosine competitively inhibited cytidine entry with a Ki near 1 µM. In the reciprocal comparison even 1 mM cytidine failed to inhibit cytosine entry. The reported competition is directional. The authors report undetectable uptake in the presence of a protonophore and allelism with fcy2 in a subset of mutants. They attribute active cytidine entry to the purine and cytosine permease. The observation does not specify an ion ratio. |
| salvage-urh1-uridine | PMID:12111094; Kurtz et al. (2002), pp. 134–135, Table 1, Figures 2–3 and comparison of phosphate with Tris. | supports | The IRC103-9C extract retained uridine. After complementation with p415-URH1 the uracil spot replaced the uridine spot in Figure 3. The authors also report equal uracil formation rates with phosphate or Tris buffer. |
| salvage-cdd1-activity | PMID:15148397; PMC419566, Methods, CDA assay. Results, Corroboration section, paragraph beginning with the relative assays and referring to Fig. 3A. / PMC419566, Methods, Protein Expression and Purification and Structure Determination. Fig. 1A and D caption and Results, CDA Active-Site Formation. | supports | The authors report 4.3 ± 0.04 nmol/min/mg for the native Cdd1 comparator with free cytidine. The 4.9 ± 0.04 value belongs to a different construct. The cytidine assay is distinct from the RNA reporter readout. The His tag was cleaved from recombinant yeast Cdd1. Endogenous zinc supplied the phasing signal. The tetramer has four active sites and the authors describe contributions from neighboring chains. Each subunit contains a zinc ion. |
| salvage-fur1-extracts | PMID:2189783; Europe PMC MED 2189783, abstract, open reading frame and comparison of four activities in extracts. | supports | The paper reports a 753-base open reading frame corresponding to 251 residues. Comparing extracts with increased FUR1 expression or a deletion assigned uracil phosphoribosyltransferase activity. The other tests were uridine kinase, uridine ribohydrolase and UMP nucleotidase. |
| salvage-recombinant-donor-systems | PMID:42177801; Sections 2.2–2.3 and Table 1, ScURA6 column, C and U rows, footnotes a and d. | supports | The authors report 330 ± 60 and 320 ± 20 U/mg respectively for the purified ScURA6 preparation in the C and U systems. These activities come from coupled assays with different phosphate donors. The table’s activity detection threshold does not define an HPLC concentration limit. |
| salvage-ph-discrepancy | DOI:10.48436/75wtx-m8t21; Reaction Metadata.csv, reaction_id 240813_CMP_ScURA6Characterization_0.001mgmL and 240813_UMP_ScURA6Characterization_0.001mgmL. | supports | Both entries list ScURA6 and EcAcK and a combined ATP/GTP field. They give pH 8.5. The supplement identifies each donor and gives pH 8.0. The deposited column alone cannot distinguish ATP from GTP. |
| salvage-ura6-supplement | DOI:10.1002/bit.70247; Supplement p. 9, Fig. S3a–b, legend and ordinate. / Supplement pp. 23–24, section 3.5.3, protein entry beginning &gt;sp&#124;P15700&#124;KCY_YEAST. | supports | The CMP reaction starts with GTP and the UMP reaction with ATP. Both use yeast ScURA6 and excess bacterial acetate kinase. The figure plots triphosphate in each system at stated pH 8.0. It does not report an ATP/CMP comparison. After six N-terminal histidines the printed protein sequence matches P15700 residues 1–204 exactly. This comparison establishes the reported core sequence. It does not reconstruct all vector junctions. |
| salvage-commercial-kinase | DOI:10.1271/bbb1961.47.19; Kohno et al., pp. 19–22, Materials and Methods, Table I, Figure 1 and Table II (acceptors, footnote a). | supports | Table II gives CMP 77% relative activity and apparent Km 0.071 mM, compared with UMP 100% and 0.052 mM. The authors report a 280-fold purified, apparently homogeneous fraction from commercial baker’s yeast. The acceptor comparison used ATP. |
| salvage-mixed-indicator | PMID:1693485; Haynie and Whitesides, pp. 213–215, equations 15–17, UMP/CMP kinase assay and Table 2, P-100 UMP/CMP fraction. | supports | The brewer’s-yeast preparation was tested with ATP and CMP. The indicator primarily responded to ADP. The authors treated the contribution from CDP as negligible because its phosphorylation by the coupling enzyme was 0.03 times as fast as that of ADP. Adding CMP to the ATP-containing brewer’s-yeast assay increased the coupled indicator rate. Table 2 reports 35 units in 10 mg protein in the final P-100 UMP/CMP-kinase fraction, or 3.5 units/mg. The sample contained multiple kinase activities. |
| salvage-commercial-hydrolase | PMID:237897; Magni et al. (1975), pp. 9–10, Assays I and II and Table I. Page 12, Evidence against Participation of Phosphorolytic Cleavage and Specificity. / Magni et al. (1975), p. 9, Summary, and p. 12, Inhibitors and Figure 2C. | supports | Cytidine gave no detectable cleavage in the commercial yeast preparation tested by the chromatographic assay. The same preparation hydrolyzed uridine. The paper does not establish a URH1 sequence. In a separate commercial yeast preparation the authors tested a panel that included cytidine. Among those bases, nucleosides and nucleotides, only ribosylthymine scored as an inhibitor. |
| salvage-uprt-feedback | PMID:240734; Natalini et al. (1975), pp. 1008–1009, Materials and methods, Tables I–II and Figure 2. / Natalini et al. (1975), p. 1009, Results and discussion, paragraph immediately before the pathway scheme. | supports | The investigators separated the reaction mixture alongside uracil and UMP standards on cellulose and counted radioactivity in the two spots. Adding PRPP and labeled uracil yielded labeled UMP. Of the nucleotides tested, the authors found an effect only for UMP. At 0.42 mM UMP the measured activity fell by 62%. |
| salvage-ndpk-acceptors | PMID:1659321; Europe PMC MED 1659321, abstract, subunit and native mass estimates and donor series. / Europe PMC MED record 1659321, abstract, substrate acceptor and donor series and kinetic comparison. | supports | The authors inferred four subunits from 17–18 kDa on denaturing gels and 68–70 kDa by gel filtration. They tested ATP in a donor series and CDP in an acceptor series. The abstract gives neither the sequence nor a donor for the CDP rate. In the purified yeast enzyme comparison, CDP ranked second among phosphate acceptors, below dTDP and above UDP. The abstract includes CDP among substrates examined kinetically. It does not assign a gene to this preparation. |
| salvage-ynk1-preparations | PMID:12472466; Amutha and Pain (2003), pp. 806–807, enzyme assays and recombinant Ynk1p results, and Figure 1B–D. / Amutha and Pain (2003), mitochondrial fractionation and Results, Figures 2C and 3A. | supports | Recombinant Ynk1p carrying a C-terminal hexahistidine tag accepted radiolabel from ATP. The H119G variant lacked detectable autophosphorylation and coupled activity. The coupled test used ATP and dTDP. Antibodies detected Ynk1 in cytosol and the enriched mitochondrial intermembrane fraction. Pgk1, Put2 and Tom40 markers were below detection in the enriched fraction. |
| salvage-urh1-paired-turnover | PMID:39000137; Section 2.2, Table 1, Uridine and Inosine rows, and Discussion, first paragraph. / Section 2.2 and Table 1, Cytidine and Uridine rows. / Sections 2.2 and 4.4, steady-state kinetic analysis. | supports | Uridine gave kcat 284 ± 14 s⁻¹ and Km 1,400 ± 143 µM. Inosine turnover was below 0.001 s⁻¹. The authors suggest that Tris in earlier work could explain the lower uridine rate. This comparison involves separate preparations. For cytidine the recombinant enzyme gave kcat 12 ± 1.7 s⁻¹ and Km 1,020 ± 80 µM. Its reported efficiency was 0.12 ± 0.02 × 10⁵ M⁻¹ s⁻¹, compared with 2.0 ± 0.2 × 10⁵ for uridine. Both substrates underwent hydrolysis. The study used initial UV changes during conversion of nucleoside to base, in phosphate at pH 7 and 37 °C. The authors include cytidine in the enzyme concentration list but omit its wavelength and extinction change from the substrate-specific list. The assay does not resolve individual ribose forms. |
| salvage-free-uracil-induction | PMID:1913872; Europe PMC MED 1913872, abstract, final sentence on free uracil and wild-type cells. | supports | The authors report increased transcription and uracil phosphoribosyltransferase activity in wild-type yeast in response to free uracil. They distinguish this result from an allele-specific response to UTP. |
| salvage-fcy1-base | PMID:9000374; Europe PMC MED 9000374, abstract, disruption, yeast complementation and protein lengths. | supports | Loss of FCY1 abolished cytosine deaminase activity. Yeast FCY1 restored use of cytosine as a pyrimidine source. The yeast gene encodes 158 residues. The authors distinguished it from a second homolog of 150 residues. |
| salvage-8rih-construct | DOI:10.2210/pdb8rih/pdb; PDB 8RIH, _entity_poly.pdbx_seq_one_letter_code_can, _struct_ref, _struct_ref_seq and _struct_ref_seq_dif, chains A and B. / PDB 8RIH, _atom_site, auth chains A/B, CA400 and residues 13, 18, 130 and 255. | supports | After the GSH extension, both deposited chains have Leu231, Ser259 and Ile313. These differ from Phe, Leu and Val in the deposited A6ZZ00 reference. Across the corresponding 340 residues of Q04179 only position 259 differs. The deposit does not establish the strain. Each modeled calcium is within 2.44 Å of oxygens from Asp13, Asp18, the Thr130 backbone and Asp255 in its own chain. The nearest protein oxygen is 2.40 Å away in A and 2.42 Å in B. These are coordinate distances, without a metal-depletion activity comparison. |
| salvage-mixed-occupancy | PMID:7877173; Europe PMC MED 7877173, abstract, comparison of the two crystal types. | supports | The authors report ADP at the ATP site. At the NMP site they describe mixed AMP and ADP after crystallization with ATP, and AMP after crystallization with ADP. They propose how a pocket accommodating AMP might bind UMP and water. |
| salvage-adenine-geometry | PMID:8107116; Europe PMC MED 8107116, abstract, structural comparisons. | supports | The authors place the phosphate groups by superposition and model a possible transition state. The modeled geometry is distinct from direct identification of a pyrimidine substrate in the crystal. |
| salvage-deoxy-ribo-boundary | PMID:16240436; Abstract, Materials, Table I and Results, URA6 paragraph following Table I. / Determination of Kinetic Parameters, magnesium dependence in Results, Table II dCDP column and Nomenclature. | supports | Table I assigns YKL024C, SGD S000001507 and pET17b-JB3 to URA6. The abstract states ATCC 2610, while Materials and Table I give 2601. The authors report no mutation in the URA6 insert but name a GUK1 fragment in the expression-plasmid sentence. The complete construct is uncertain. The assay followed ADP indirectly via pyruvate kinase and lactate dehydrogenase. The dCDP series varied magnesium and used MgATP and dCMP. The reported Km values for A and B are 0.11 and 0.53 mM respectively. These values do not describe ribo-CMP or measured metal occupancy. |
| salvage-ak9-species | PMID:23416111; Europe PMC MED 23416111, title and abstract, recombinant AK9 specificity. | supports | The GTP-dependent CMP reaction cited by Rhea concerns recombinant human AK9. It distinguishes CMP from dCMP for that donor. It cannot assign donor specificity to yeast Ura6. |
| salvage-1uky | DOI:10.2210/pdb1uky/pdb; PDB 1UKY, _struct_ref_seq, _entity_poly, _pdbx_struct_assembly and _atom_site, author chain A, ADP205 and ADP206. | supports | The 203-residue polymer matches P15700 positions 2–204, with coordinates for 9–204. The author-defined assembly is monomeric. The file models ADP at both sites, including the site reported as mixed in the paper. No CMP is modeled. |
| salvage-1ukz | DOI:10.2210/pdb1ukz/pdb; PDB 1UKZ, _struct_ref_seq, _entity_poly, _pdbx_struct_assembly and _atom_site, author chain A, ADP205 and AMP206. | supports | P15700 positions 2–204 match the polymer and positions 9–204 have coordinates. The monomer contains ADP205 and AMP206. Neither this structure nor its two bound adenine nucleotides establishes CMP turnover. |
| salvage-reporter-compartments | PMID:24150937; Sheet1, row 1 headers and row 1936, columns A, B, F, K, P, U, V and AA. / Sheet1, row 1 headers and row 536, columns A, B, F, K, P, U, V and AA. / Sheet1, row 1 headers and row 851, columns A, B, F, K, P, U, V and AA. | supports | YNR012W is URK1. All six localization calls read nucleus, including the control. YKL067W is YNK1. The starvation column U reads nucleus. The five other localization calls read cytosol. YKL024C is URA6. All six localization calls read cytosol. |
| salvage-tag-scope | DOI:10.1093/nar/gkt933; p. D726, description of the collection and fluorescence analysis. | supports | The yeast collection consists of C-terminal GFP fusions expressed under their natural promoters. The authors scored localization and fluorescence intensity separately. Conditions included nitrogen starvation, DTT and peroxide. |
| salvage-ims-screen | DOI:10.1016/j.celrep.2017.06.014; Table S1, Results - Summary of Study, header row 2 and row 3913, A, B, F, H, M, AT, AV, AW, BH and BI. | supports | YKL067W, YNK1 and P36010 identify the same sequence. The mitochondrial inventory includes Ynk1. Its mean log2 pure to crude ratio is −1.55821 in the class 3 group with four replicates. The high-confidence IMS/IM call groups the intermembrane space and inner membrane together. |
| salvage-soc8-udp | PMID:1655742; Printed p. 18289, Fig. 5B, caption and last Results paragraph. Page 18290, Table III and footnote a. / Printed pp. 18292–18293, supplemental Figs. 1–2 and Table I, paragraph on the deduced composition. | supports | The authors identify YEp352-SOC8 as wild-type URA6. Extracts carrying wild-type URA6 in the ura6-41 comparison formed more UDP than either control at both temperatures. Table III reports six- to eightfold elevation of UMP phosphorylation with YEp352-SOC8 in a separate background. The authors compare the composition of the 204-residue predicted protein with earlier measurements on purified UMP kinase. They identify SOC8 as URA6. The comparison leaves a glycine discrepancy and does not sequence the purified material. |
| salvage-1r5t | DOI:10.2210/pdb1r5t/pdb; PDB 1R5T, _entity_poly, _struct_ref_seq, _pdbx_struct_assembly and _pdbx_struct_assembly_gen, assembly 1. / PDB 1R5T, _atom_site, author A ZN150, B ZN151, C ZN152 and D ZN153. Neighbors from Cartesian coordinates. | supports | Chains A to D each match all 142 residues of Q06549. The assembly specified by the authors and software contains all four chains. This is the single-domain enzyme rather than the engineered two-domain dimer. Each modeled zinc lies within 2.40 Å of the sulfur atoms of Cys61, Cys96 and Cys99 of its own chain. The fourth close contact is a water oxygen in each case. The four protein sites are present in one tetramer. |
| salvage-1p6o | DOI:10.2210/pdb1p6o/pdb; PDB 1P6O, _entity_poly, _struct_ref_seq, _pdbx_struct_assembly and _entity.pdbx_description. / PDB 1P6O, _atom_site, author A ZN401 and HPY411, B ZN400 and HPY410. Distances from Cartesian coordinates. | supports | Chains A and B each contain a GSS extension and all 158 residues of Q12178. A dimer is specified by the depositors and software. HPY is a hydroxylated dihydropyrimidine analog. The structure is not an image of cytosine turnover. Each zinc lies within 2.30 Å of His62 ND1, Cys91 SG and Cys94 SG by reference numbering. The corresponding residues in B are 262, 291 and 294. HPY O4 is 2.05 and 2.06 Å from the two zinc ions. The separate calcium ions occupy different sites. |
| salvage-3b54 | DOI:10.2210/pdb3b54/pdb; PDB 3B54, _entity_poly, _struct_ref_seq and _pdbx_struct_assembly_gen, assembly 1, operators 1, 2 and 3. / PDB 3B54, _atom_site, author chains A and B, PO4 154 O3 and HIS 119 ND1. Distances from Cartesian coordinates. | supports | Chains A and B both contain the 153-residue P36010 sequence after an eight-residue MGHHHHHH prefix. The deposited assembly expands the two chains to a hexamer. Its tag is at the opposite end from the recombinant activity preparation. Phosphate O3 is about 2.65 Å from His119 ND1 in A and 2.50 Å in B. The model has free phosphate at the histidine and no CDP or magnesium. These coordinates do not show a covalent phosphohistidine or an ATP/CDP complex. |
| salvage-bacterial-citation | PMID:211379; Europe PMC core response, #/resultList/result/0/title, /pmid and /doi. | supports | The title identifies the source organism as Escherichia coli. This record does not establish donor preference in yeast or assign the reaction to yeast Urk1. |
| salvage-1uaq-zinc | PMID:12637534; Printed pp. 19111–19112, abstract, deposition note and Table I. Page 19115, Fig. 3A–B and caption. | supports | The authors identify their 1.6 Å yeast dimer as 1UAQ. Table I lists two zinc ions. The anomalous density and active-site map place zinc next to His62, Cys91 and Cys94 and the hydroxyl of a hydrated ligand. The figure labels the ligand DHU. |
| salvage-inhibited-state | PMID:12906827; Europe PMC MED 12906827, abstract, yeast cytosine deaminase structure comparison. | supports | Yeast cytosine deaminase was studied with and without a mechanism-based inhibitor at 1.14 and 1.43 Å respectively. The 1.14 Å structure represents an inhibited state. |
| salvage-process | GO:0010138; QuickGO JSON, #/results/0/id, #/results/0/definition/text and #/results/0/aspect. | supports | The process recovers pyrimidine ribonucleotides from pyrimidine bases or ribonucleosides. The definition sets the pathway scope. It does not localize or identify the responsible enzymes. |
| salvage-carrier-function | GO:0015212; QuickGO JSON, #/results/0/id, #/results/0/definition/text and #/results/0/aspect. | supports | The molecular function transfers the ribonucleoside cytidine across a membrane. The term leaves the direction, coupled species and stoichiometry unspecified. |
| salvage-entry-process | GO:0015861; QuickGO JSON, #/results/0/id, #/results/0/definition/text and #/results/0/aspect. | supports | The biological process describes movement of cytidine into, out of or within a cell. The term does not specify the particular carrier. |
| salvage-early-translation | NCBIProtein:AAA35194.1; M31455.1, RX PUBMED and FT source, CDS /protein_id and /translation. | supports | The entry links PMID 2556145 to AAA35194.1. The gene name in the title is uridine monophosphokinase. The translation matches all 204 residues of P15700. This comparison covers the deposited coding sequence. It does not identify the material in the commercial enzyme assays. |
| salvage-s288c-translation | NCBIProtein:AAA35200.1; M69295.1, RX PUBMED and FT source, CDS /protein_id and /translation. | supports | The entry links PMID 1655742 to AAA35200.1. The source is S288C. The translation matches all 204 residues of P15700. This comparison covers the deposited coding sequence. It does not identify the material in the commercial enzyme assays. |
| salvage-ynk1-assembly | PMID:18607079; PMC2443969, sections 2.1 and 2.3, cloning and refinement, and section 3.2, active site. / PMC2443969, section 3.2, paragraphs flanking Fig. 2, its caption and section 4. | supports | The YKL067W construct has an N-terminal His tag. In 3B54 the authors report missing density for the tag, residue 1 and residues 55–61 of each chain. His119 lies at the bottom of the cleft. The resolution was 3.1 Å. Crystallographic symmetry brings three dimers together. The authors favor a hexamer and discuss conflicting estimates in solution. They suggest gel interactions might bias the size estimate. They do not identify the active assembly in a yeast CDP assay. |
| salvage-fcy2-membrane | PMID:8267570; Europe PMC MED 8267570, abstract, ELISA and Western blot comparisons of the plasma membrane fractions. | supports | The authors detected major 45 kDa and minor 50 kDa signals in a plasma membrane preparation from the pAB strain with amplified FCY2. The FCY2-deficient pJDB comparison gave no signal. They propose that both bands represent products of the gene. |
| salvage-urh1-tris-rate | PMID:19001417; Belenky et al. (2009), p. 159, enzyme kinetics, p. 161, uridine hydrolysis, and p. 162, Table 1, Urh1 rows. | supports | Purified recombinant Urh1 hydrolyzed uridine to uracil. The authors report a uridine Km of 1.6 mM and kcat of 20 s⁻¹. The original table printed a specificity constant inconsistent with those values. |
| salvage-urh1-rate-correction | DOI:10.1016/S0021-9258(20)32533-3; JBC 284 (2009), p. 8208, correction to p. 162, Table 1, uridine row. PMC2658113. | supports | The corrected uridine specificity constant is 12,500 M⁻¹ s⁻¹. It agrees with 20 s⁻¹ divided by 0.0016 M. |
| salvage-ynk1-gene-dosage | PMID:8392963; Europe PMC MED record 8392963, abstract, sequence, overexpression and disruption results. | supports | The cloned yeast YNK gene encodes a predicted 153-residue protein. Increasing gene dosage raised nucleoside diphosphate kinase activity. Disruption left about 10% of wild-type activity. The abstract does not specify a CDP assay. |
| salvage-import-scope | gomodel:YeastPathways_YEAST-RNT-SALV; GO-CAM 2024-07-15, #/facts/24 and /46 with RO:0002333, #/facts/62 and individuals 18, 37, 38, 40, 46, 49, 78 and 84. | supports | The SGD import assigns Urk1 to the GTP-dependent reaction and Ura6 to ATP-dependent CMP kinase. Both assignments are withheld. The neutral diphosphoric acid on the imported Fur1 step becomes diphosphate(3-) in the ionic balance. |
| salvage-identity-audit | https://rest.uniprot.org/uniprotkb/stream; Reviewed S288C proteome, results 2585, 761, 1183, 422, 3006, 2769, 3318 and 453. Accession, gene, locus, organism and SGD cross-references. | supports | URH1, URK1, YNK1, URA6, FCY1, CDD1 and FUR1 agree with the seven existing mappings. Entry 453 connects P17064 with FCY2 and SGD S000000858. These reference identities do not identify historical fractions. |
| salvage-soc8-initial-rate | https://www.researchgate.net/publication/20984301_Purification_and_Characterization_of_Saccharomyces_cerevisiae_Uridine_Monophosphate_Kinase/fulltext/0e602d69f0c46d4f0a973b25/Purification-and-Characterization-of-Saccharomyces-cerevisiae-Uridine-Monophosphate-Kinase.pdf; Selected text of the original paper, printed pp. 19123–19125. Table I, Fig. 5 caption and text discussing Table III. | supports | Fraction V came from the G1906c SOC8 overproducer. The UMP and dUMP initial-rate comparisons gave apparent Km values of 0.15 and 1.0 mM. The endpoint image provides no comparable quantitative CMP rate. |
| salvage-paired-time-courses | https://researchdata.tuwien.ac.at/records/75wtx-m8t21/files/Enzyme_Characterization_Compiled_Timecourse_Report.csv; Enzyme_Characterization_Compiled_Timecourse_Report.csv, CMP and UMP ScURA6Characterization blocks dated 240813 at 0.001 mg/mL, five time points each. | supports | CTP rose from 0.1 to 6.9 mM while UTP reached 6.5 mM in the separate system. All CDP and UDP entries read n.d. Neither block reports the corresponding purine diphosphate. |

## Limits And Additional Notes

- The commercial baker’s-yeast and brewer’s-yeast samples have no reported strain, sequence or gene identifier. The 1983 gel provides apparent homogeneity, and the 1990 brewer’s-yeast preparation contains several kinase activities.
- The 1983 kinetic comparison was spectrophotometric, and the 1990 brewer’s-yeast assay followed coupled ADP formation. Direct chromatographic identification of CDP in those two ATP/CMP assays remains unverified.
- The 1990 SOC8 panel has no quantified CMP detection limit. Full matched methods for the 1992 and 1993 enzyme studies, native S288C ATP/CMP flux and the independent GTP-specific cytidine kinase remain unresolved.
- The hydrolysis and UMP inhibition measurements are cell-free. The two historical baker’s yeast preparations lack gene assignments. The uracil concentration in Table II of Natalini et al. disagrees with the stated assay quantities.
- The 2002 inhibition methods and results are inconsistent about the strain. The measured ribothymidine inhibition constants differ across preparations. The sugar inhibitor retains generic ribose identity. The comparison with glucose 6-phosphate lacks a specified stereoisomer and the analogue screen is outside the endogenous pathway.
- The two early kinase reports were assessed from indexed abstracts. The 2003 localization study was assessed from indexed publisher text and legends without the original figure images. The uridine kinetic correction was inspected as PMC text.
- The 1991 sequence paper gives a predicted mass of 24,949 Da. The two archived translations agree with the 204-residue P15700 sequence, for which UniProt reports 22,933 Da. That agreement cannot identify the commercial preparations. The 2006 report gives conflicting strain numbers and a conflicting insert description.
- The 2026 comparison used GTP with CMP and ATP with UMP. The supplement and reaction metadata disagree on pH. The metadata combine both donors in one field. The HPLC blocks provide no GDP or ADP measurement and no numerical upper bound for the undetected diphosphates.
- The 1999 CDD1 text and Fig. 4 differ in plasmid notation. The reported 143-residue translation is one residue longer than the reviewed sequence. The 1R5T structural assembly is tetrameric despite a dimer annotation. The primary activity and assembly comparisons used the PMC text and figure captions.
- The 2024 Urh1 report gives discordant masses. The structure has Ser259 where Q04179 has Leu. Tris occupies the crystal site and may contribute to differences between assays. The paper omits a substrate-specific extinction change for cytidine. The metal in 8RIH does not establish native occupancy.
- A protease protection experiment and mitochondrial fractionation support a Ynk1 intermembrane pool. The newer classification groups that space with inner membrane. The GFP atlas concerns tagged proteins. It cannot assign compartment-specific catalytic flux. The crystal hexamer and the older solution estimates concern different preparations.
- The uptake experiment does not identify a coupled ion ratio or follow the intracellular cytidine pool into individual branches. Each proposed transfer from entry is a prediction. Uracil induction and inhibition by UMP concern different preparations and readouts.
- The nucleotide donor and measured product distinguish the ATP assay of cytidine, the SOC8 experiment and the separate coupled assay with CMP and GTP.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T193648Z-yeast-cytidine-entry-and-kinase-specificity
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of salvage pathways of pyrimidine ribonucleotides
started_at: '2026-12-19T19:36:39.777014Z'
finished_at: '2026-12-19T19:36:48.045728Z'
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
summary: Fcy2 connects external cytidine to three proposed intracellular routes. Yeast
  genetics and assays distinguish hydrolysis, deamination and ATP-dependent phosphorylation.
  Ura6 supports recovery of UDP from UMP. The GTP-dependent cytidine catalyst and
  ATP-dependent CMP turnover by Ura6 remain unresolved.
source:
  git_revision: 72cfde9bc0b505a3137f7a9daad36336b17de24c
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: e9a3d84886a22044cb2af32762564a6ab1893b7fc80712492c6d07f0c40ad5c0
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 3f9493386d434a06340b941ecccd715020923b31badfeb9eb91a05c33ee390d1
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 8659ab87d67df7cee4371c3f5dc5e7ad83d57d854efc5349fe640140c968762d
    role: context
  - path: data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml
    sha256: badad021cc71453815da34e96cab3422f80abb66c1e3dffb7e73d00de6507b3c
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/yeast-q6-salvage-and-pterin-application.json
    sha256: 4963ac4061992a8ae958b54f2f9610e44d398de544af21484fd38216154eeb26
    role: context
  - path: reviews/structured/20261218T044944Z-yeast-pyrimidine-hydrolysis-and-feedback/review.yaml
    sha256: e49f379c5c71d26a890c4867b4d4dbebb001182a18d395478598da968c0c776f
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
- target_id: gomodel:YeastPathways_YEAST-RNT-SALV
  path: data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml
  label: salvage pathways of pyrimidine ribonucleotides
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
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
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-q6-salvage-and-pterin-release-1219/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/yeast-q6-salvage-and-pterin-release-1219/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 9804.33s (2:43:24)
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-19T19:36:48.045728Z'
  support: supports
  snapshot_sha256: badad021cc71453815da34e96cab3422f80abb66c1e3dffb7e73d00de6507b3c
  summary: The record has 132 top-level edges and 67 references. Uptake kinetics and
    a separate membrane fraction comparison support Fcy2. Tracer products and independent
    recombinant measurements support both cleavage routes. Two deposited translations
    match the reviewed Ura6 sequence. The SOC8 time course measures UDP. The yeast
    cytosine and cytidine deaminases have distinct zinc sites and assemblies. Free
    uracil induced UPRTase activity in cells, while UMP inhibited its own production
    in a yeast fraction.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261218T044944Z-yeast-pyrimidine-hydrolysis-and-feedback/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-19T19:36:48.045728Z'
  support: context_only
  snapshot_sha256: e49f379c5c71d26a890c4867b4d4dbebb001182a18d395478598da968c0c776f
  summary: Keep both findings open. The yeast Urk1 experiment supports ATP donation.
    Rhea defines the GTP chemistry without assigning a yeast protein. Ura6 evidence
    for ATP and UMP does not determine the result with CMP. The provisional transfer
    through CDP also leaves open the precise assignment to Ynk1.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for gomodel:YeastPathways_YEAST-RNT-SALV
  locator: .temp/causal-graphs-2026-12-10/yeast-q6-salvage-and-pterin-release-1219/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/yeast-q6-salvage-and-pterin-release-1219/final-output-checks.json
  accessed_at: '2026-12-19T19:36:48.045728Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. All protein mappings are unchanged. The source checksums distinguish individual
    deposits, reports and supplementary tables.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/yeast-q6-salvage-and-pterin-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings, implementation scope and source-access limits.
  accessed_at: '2026-12-19T19:36:48.045728Z'
  support: supports
  snapshot_sha256: 4963ac4061992a8ae958b54f2f9610e44d398de544af21484fd38216154eeb26
  summary: Uptake kinetics and a separate membrane fraction comparison support Fcy2.
    Tracer products and independent recombinant measurements support both cleavage
    routes. Two deposited translations match the reviewed Ura6 sequence. The SOC8
    time course measures UDP. The yeast cytosine and cytidine deaminases have distinct
    zinc sites and assemblies. Free uracil induced UPRTase activity in cells, while
    UMP inhibited its own production in a yeast fraction.
- evidence_id: ura6-1990-figure5
  kind: primary_source
  reference: PMID:2172245
  locator: Original Figure 5 on printed p. 19124, CMP and dCMP lanes, internal ATP-only
    controls and UMP/dUMP positive lanes. The named journal article is the source
    of the independently preserved Semantic Scholar figure crop.
  support: supports
  snapshot_sha256: cf4afc5fa4dd77bb56491565c3d25e4fe5e16983dde294f33d3e2e53e39efe92
  summary: Direct inspection of the original 1990 lane labels and diphosphate migration
    zone finds no visible CMP spot under those conditions. Identical raster bytes
    were returned by both the original figure object and its CDN.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: ura6-1990-assay
  kind: primary_source
  reference: PMID:2172245
  locator: Original printed pp. 19123–19125, Table I and Figure 3 purification, Figure
    5 legend and Results, and Table III selected acceptors. Bound digest is for selected
    PDF page-text extraction from the public copy.
  support: supports
  snapshot_sha256: 09c964e3cc249ec2f6fbc3ae437b085b81a1fa20ef662961f0333f90097f6f53
  summary: The original article names strain G1906c/YEp352-SOC8, final fraction V,
    radiolabelled ATP, nucleotide concentrations and duration. Table III reports no
    CMP kinetics.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: 1992-positive-abstract
  kind: primary_source
  reference: PMID:1333436
  locator: Indexed authors’ abstract in Europe PMC, verified against the archived
    publisher abstract. The article Methods and quantitative rates were unavailable.
  support: supports
  snapshot_sha256: 36f6a4f3a565ba81c4ccef60b9adddd0aef31528f1dea9e49b9e2722aeeeb097
  summary: The authors report significant CMP activity and no GMP activity. The abstract
    does not provide enough information to match the 1990 preparation and detection
    conditions.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: kohno-native-yeast-atp-cmp
  kind: primary_source
  reference: DOI:10.1271/bbb1961.47.19
  locator: Original pp. 19–22, Materials and Methods, Tables I and II (acceptor series
    and footnote a), Figures 1 and 4.
  summary: The 280-fold purified Oriental Yeast Co. baker’s-yeast preparation is apparently
    homogeneous by the reported gel. With ATP, CMP gave 77% relative activity and
    apparent Km 0.071 mM. The separate UMP donor panel and dUDP chromatography were
    distinct assays.
  support: supports
  snapshot_sha256: 2a35dfc725c01ebbc7710dc8ce433d2d8cbb1aabc987ac03192651abb834f356
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: haynie-mixed-yeast-atp-cmp
  kind: primary_source
  reference: PMID:1693485
  locator: Original pp. 211, 213–215. General reagents, equations 15–17, UMP/CMP assay
    and Table 2, P-100 fraction.
  summary: Adding CMP to the ATP-containing brewer’s-yeast fraction increased the
    PK/LDH-coupled indicator rate. ADP dominated the indicator and the final P-100
    fraction contained 35 units in 10 mg of protein. No gene or strain identity was
    demonstrated.
  support: supports
  snapshot_sha256: c8229eb8228f45f5c51b0023515e97c69b70c0f91c9da4518e98cb300187a8a5
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: recombinant-ura6-gtp-system
  kind: primary_source
  reference: PMID:42177801
  locator: Main §§2.2–2.3 and Table 1. The supplementary Fig. S3a and the archived
    CMP reaction metadata specify the distinct preparation.
  summary: The recombinant ScURA6 and acetate kinase coupled system used CMP with
    GTP as initial donor and produced CTP.
  snapshot_sha256: 37ff1148b1299c0fa60084cf23d30215d86865bcf91e9fe8b833e67756ed94aa
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: gtp-cmp-hplc-timecourse
  kind: primary_source
  reference: DOI:10.48436/75wtx-m8t21
  locator: Original deposit, Enzyme_Characterization_Compiled_Timecourse_Report.csv,
    CMP/ScURA6Characterization block, five RP-HPLC time points.
  summary: The net CTP signal increased from 0.1 to 6.9 mM. CDP was below detection
    at all sampled times. The assay gives no direct GDP result.
  snapshot_sha256: 2fbb988fd63eba7e14c3ce5428525b4c6931c8b2c93abda85466534e957e84e7
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: gtp-cmp-reference-equation
  kind: primary_source
  reference: RHEA:79856
  locator: Rhea release 142 directed substrates/products for 79856, master 79855.
    RDF contains1 relations.
  summary: GTP and CMP are formal substrates and CDP and GDP are formal products,
    with coefficient one for each nucleotide.
  snapshot_sha256: b1726f23983d9a76f7459e42b5b9efed4dca7798fb2183b3e6a384c68557bd13
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: go-cam-four-donor-facts
  kind: database
  reference: gomodel:YeastPathways_YEAST-RNT-SALV
  locator: Yeast model dated 2024-07-15, facts 8 and 58 for RXN-11832, and facts 18
    and 44 for CYTIDINEKIN-RXN.
  support: supports
  snapshot_sha256: a68c94e10d046c1047f9d8056f5f0bcbb8551f93c88980daf59173db036b46ab
  summary: The deposited model assigns each of these two activities to the cytosol
    and to the salvage process. Both pairs carry imported model evidence.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: kurtz-urk1-kinase-donor
  kind: primary_source
  reference: PMID:10501935
  locator: Materials and methods, enzyme assays, uridine/cytidine kinase reaction
    mixture and crude extract. Results on cytidine phosphorylation in urk1 mutants.
  support: supports
  snapshot_sha256: e150ed5d19b2e0dd759f1673a47be85bdea14049f133b41f72900c71491de65f
  summary: The yeast extract kinase assay used ATP with labeled cytidine or uridine.
    It supports ATP-dependent Urk1 activity. The authors did not test the matching
    GTP/cytidine reaction or determine its site in the cell.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: cytidine-product-series
  reference: PMID:10501935
  kind: primary_source
  locator: Kurtz et al. (1999), Table 1 on p. 131 and Figures 3–5 with the discussion
    of the chromatograms on pp. 133–134.
  snapshot_sha256: e150ed5d19b2e0dd759f1673a47be85bdea14049f133b41f72900c71491de65f
  support: supports
  summary: FL100 produced labeled uridine and uracil from cytidine. Uracil persisted
    without Cdd1. Loss of cytosine deaminase trapped cytosine and additional loss
    of nucleosidase left cytidine alone. The products distinguish two paths to uracil.
    Neither path requires a GTP-dependent kinase.
  accessed_at: '2026-12-18T04:49:44.207030Z'
- evidence_id: urh1-rescue
  reference: PMID:12111094
  kind: primary_source
  locator: Kurtz et al. (2002), pp. 134–136, Table 1, Figures 2–4 and accompanying
    text.
  snapshot_sha256: 7c1b341a447ea8b3c4b78f565646d986f9b3213e576c9845a4ac0c075c05ec37
  support: supports
  summary: Complementation restored labeled uracil formation from uridine. Phosphate
    and Tris gave similar rates. The H254A variant reduced Vmax approximately 30-fold
    with little change in Km. Cytidine cleavage is attributed to the earlier study.
  accessed_at: '2026-12-18T04:49:44.207030Z'
- evidence_id: uridine-inhibition-series
  reference: PMID:12111094
  kind: primary_source
  locator: Kurtz et al. (2002), pp. 134 and 136, inhibition methods, substrate specificity
    and Table 2.
  snapshot_sha256: 7c1b341a447ea8b3c4b78f565646d986f9b3213e576c9845a4ac0c075c05ec37
  support: supports
  summary: The extract measurements classify cytidine and inosine as noncompetitive
    inhibitors of uridine hydrolysis, with apparent Ki values of 2 and 3 mM. Ribosylthymine
    and deoxycytidine were competitive inhibitors at 2 and 3 mM respectively. The
    assay does not establish turnover of every inhibitor.
  accessed_at: '2026-12-18T04:49:44.207030Z'
- evidence_id: commercial-nucleosidase
  reference: PMID:237897
  kind: primary_source
  locator: Magni et al. (1975), pp. 9–10 and 12–13, Assays I and II, Specificity,
    Inhibitors and Figure 2.
  snapshot_sha256: bd9316cf331fbf7127d4e8fa2a2df78cde5953ffec92bc070d3dc004cc14fb5b
  support: supports
  summary: Phosphate removal and the ribose phosphate tracer control support hydrolysis.
    This preparation hydrolyzed uridine and ribosylthymine without detectable cytidine
    cleavage. Ribose and ribosylthymine inhibited uridine hydrolysis competitively
    with Ki values of 7.2 and 0.07 mM. No protein sequence was reported.
  accessed_at: '2026-12-18T04:49:44.207030Z'
- evidence_id: urh1-tag-cleavage
  reference: PMID:19001417
  kind: primary_source
  locator: Belenky et al. (2009), pp. 159, 161 and 162, purification, kinetics and
    Table 1, and the supplement entry for pPAB003.
  snapshot_sha256: 27656e5204c98e59aeb8a0b7eddd1237dd4ac430f8113344fac48808a5f8b369
  support: supports
  summary: Recombinant Urh1 was purified after removal of its fusion tag. The reported
    uridine Km of 1.6 mM and kcat of 20 per second give a specificity constant of
    12,500 per molar per second.
  accessed_at: '2026-12-18T04:49:44.207030Z'
- evidence_id: urh1-kinetic-correction
  reference: DOI:10.1016/S0021-9258(20)32533-3
  kind: primary_source
  locator: Journal of Biological Chemistry 284, p. 8208, correction to the uridine
    row of Table 1 on p. 162, PMC2658113.
  snapshot_sha256: 147b74e14a81cdd791b936d70019d964f9a7a59e2a2ed4daab3d20ba8ac73339
  support: supports
  summary: The correction gives a uridine specificity constant of 12,500 per molar
    per second, tenfold below the value in the original table.
  accessed_at: '2026-12-18T04:49:44.207030Z'
- evidence_id: uracil-assay-and-product
  reference: PMID:240734
  kind: primary_source
  locator: Natalini et al. (1975), pp. 1008–1010, Tables I–II, Figures 1–2, the product
    inhibition paragraph and the pathway scheme.
  snapshot_sha256: 3276cb575bac0e80bca301c948b0e00005bdbca7b78355a2cd334981e1009502
  support: supports
  summary: A commercial yeast fraction formed labeled UMP from uracil in a PRPP-dependent
    assay. Magnesium was required and 0.42 mM UMP decreased activity by 62%. The authors
    give two inconsistent ways to read the uracil concentration. The proposed sequence
    is supported by separate assays for its individual steps.
  accessed_at: '2026-12-18T04:49:44.207030Z'
- evidence_id: yeast-ynk1-identity
  reference: UniProtKB:P36010
  kind: database
  locator: Reviewed yeast entry P36010, genes/0, references/0 and uniProtKBCrossReferences/22.
  snapshot_sha256: 3b6bee2bcdd6d60f83dbd1dc9ebc869e4a2d3768ff760e9fccdc01dd90464733
  support: supports
  summary: The historical YNK genomic sequence report is linked to YNK1 and to YKL067W,
    SGD S000001550. The sequence reference names strain SP1.
  accessed_at: '2026-12-18T04:49:44.207030Z'
- evidence_id: ynk1-genetics
  reference: PMID:8392963
  kind: primary_source
  locator: Fukuchi et al. (1993), Europe PMC MED abstract, gene dosage and disruption.
  snapshot_sha256: 982904c74efb3f4ccdcab75ac4607a2c917fd8948c3fb6a4b35864ccc8b8f276
  support: supports
  summary: Overexpression raised yeast nucleoside diphosphate kinase activity. Disruption
    retained about 10% of the wild-type activity. The assay substrates are not identified
    in the abstract.
  accessed_at: '2026-12-18T04:49:44.207030Z'
- evidence_id: kinase-acceptor-series
  reference: PMID:1659321
  kind: primary_source
  locator: Jong and Ma (1991), Europe PMC MED abstract, substrate specificity and
    kinetic studies.
  snapshot_sha256: e5accf9de8e4efbca119104365c15b90a7964ce9bb09e64ff2aab260369a3a0a
  support: supports
  summary: The yeast nucleoside diphosphate kinase accepted CDP, ranking it below
    dTDP and above UDP. ATP appeared in a separate donor series. These measurements
    concern phosphorylation of diphosphates. They do not establish phosphate transfer
    onto CMP by Ura6.
  accessed_at: '2026-12-18T04:49:44.207030Z'
- evidence_id: ynk1-phosphorylation
  reference: PMID:12472466
  kind: primary_source
  locator: Amutha and Pain (2003), pp. 806–807, kinase assay and Figure 1B–D with
    the text on metal dependence.
  snapshot_sha256: 5335c2f5633b1bd8148cb4a26f7c2582a719d9e3526d4b134e1eec72eff9e862
  support: supports
  summary: The His-tagged protein accepted label from ATP and lost it with GDP. The
    H119G variant lacked detectable autophosphorylation and coupled activity. The
    coupled assay used ATP and dTDP. The magnesium dependence is reported in the text.
  accessed_at: '2026-12-18T04:49:44.207030Z'
- evidence_id: ynk1-compartments
  reference: PMID:12472466
  kind: primary_source
  locator: Amutha and Pain (2003), subcellular fractionation and protease protection,
    Figures 2C, 3A and 4A–F with their accompanying text.
  snapshot_sha256: 5335c2f5633b1bd8148cb4a26f7c2582a719d9e3526d4b134e1eec72eff9e862
  support: supports
  summary: The authors detected a cytosolic pool and a smaller protected mitochondrial
    pool. The deletion control, fraction markers, release after opening the outer
    membrane and protease controls support intermembrane localization. The protection
    comparison used a C-terminal triple HA tag.
  accessed_at: '2026-12-18T04:49:44.207030Z'
- evidence_id: salvage-urh1-sequence
  kind: database
  reference: UniProtKB:Q04179
  locator: '#/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/20 / #/sequence,
    #/comments/0'
  snapshot_sha256: 74927fe1db243da90a745e17d425d9d3f24345f45dfd4fb90139addce9bc3171
  support: supports
  summary: URH1 at YDR400W is the S288C gene for Q04179. The reviewed protein record
    links it to SGD:S000002808. This reference identity leaves strain and construct
    differences open. Q04179 is 340 residues, with a calculated mass of 37,960 Da
    and Leu259. The function comment includes activity on cytidine. The reviewed sequence
    is the S288C comparator.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-urk1-donors
  kind: database
  reference: UniProtKB:P27515
  locator: '#/comments/1/reaction / #/comments/2/reaction'
  snapshot_sha256: 6d9301a9c1bee40bfab821511904f4549a85555db6dc09f29433cd006f38df2e
  support: supports
  summary: P27515 is annotated to RHEA:16825, uridine + ATP = UMP + ADP + H(+). The
    equation identifies the substrate scope of the annotation. P27515 is annotated
    to RHEA:24674, cytidine + ATP = CMP + ADP + H(+). The equation identifies the
    substrate scope of the annotation.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-ynk1-pair
  kind: database
  reference: UniProtKB:P36010
  locator: '#/comments/2/reaction / #/comments/4/kineticParameters/michaelisConstants/1,
    #/comments/4/kineticParameters/maximumVelocities/1, #/comments/4/kineticParameters/maximumVelocities/7'
  snapshot_sha256: 3b6bee2bcdd6d60f83dbd1dc9ebc869e4a2d3768ff760e9fccdc01dd90464733
  support: supports
  summary: P36010 is annotated to RHEA:18113, a ribonucleoside 5'-diphosphate + ATP
    = a ribonucleoside 5'-triphosphate + ADP. The equation identifies the substrate
    scope of the annotation. The reviewed entry lists CDP with a Km of 300 µM and
    a maximum rate of 220 µmol/min/mg. ATP has a separate rate entry. These annotations
    do not identify the second nucleotide or the preparation in each assay.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-ura6-caution
  kind: database
  reference: UniProtKB:P15700
  locator: '#/comments/0, #/comments/1, #/comments/9 / #/uniProtKBCrossReferences/0,
    #/uniProtKBCrossReferences/1, #/sequence'
  snapshot_sha256: 30b0b98f2aa338a46dadfbaacdc5b532c408f6c82db0047a5fdc6ee76021ac10
  support: supports
  summary: The reviewed entry contrasts reports favoring CMP and AMP with those favoring
    GMP and dTMP. Its explicit catalytic equation is for UMP and ATP. The caution
    summarizes a dispute. It does not resolve the ATP/CMP assignment. The reviewed
    entry pairs M31455 with AAA35194.1 and M69295 with AAA35200.1. Both translations
    match the reviewed sequence. The sequence comparison supports the modern calculated
    mass without revising the mass reported in 1991.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-fcy1-zinc
  kind: database
  reference: UniProtKB:Q12178
  locator: '#/comments/0, #/comments/5, #/sequence / #/comments/2/cofactors/0'
  snapshot_sha256: 4ae190d99ec9228024fc65eef63109c914e6ab5093d07ce985a1dbdc62601e00
  support: supports
  summary: The 158-residue S288C protein is annotated as a homodimer that hydrolyzes
    cytosine to uracil. The activity concerns the free base. The reviewed entry assigns
    zinc to Fcy1 and cites PMID 12637534, 12906827 and 15879217 with ECO:0000269.
    The deposit 1P6O is linked to the second study.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-cdd1-assembly
  kind: database
  reference: UniProtKB:Q06549
  locator: '#/comments/1/reaction / #/comments/3, #/comments/4, #/sequence'
  snapshot_sha256: bb393ee2d5e26e5b5ace061e1358a262841902d900d283d62d8610d9cb0e7b5b
  support: supports
  summary: Q06549 is annotated to RHEA:16069, cytidine + H2O + H(+) = uridine + NH4(+).
    The equation identifies the substrate scope of the annotation. The reviewed 142-residue
    entry lists zinc without an individual evidence code and calls the protein a homodimer.
    The 1R5T assembly differs from this annotation.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-fur1-starts
  kind: database
  reference: UniProtKB:P18562
  locator: '#/comments/2/cofactors/0, #/comments/2/note / #/sequence, #/comments/8,
    #/comments/9, #/comments/10, #/comments/11, #/comments/12'
  snapshot_sha256: 231fbc0c9640ca9c381bf7afd0bef82fdbc6b50d7d6713ddb882a11350eac03b
  support: supports
  summary: The magnesium assignment and the note on one Mg-PRPP per subunit both have
    evidence code ECO:0000250. The binding model is based on similarity. The reviewed
    Fur1 protein contains 216 residues. The sequence cautions describe erroneous initiation
    and extended N-termini. The older 251-residue translation is not taken as the
    length of the S288C protein.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-fcy2-identity
  kind: database
  reference: UniProtKB:P17064
  locator: '#/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/18, #/uniProtKBCrossReferences/21,
    #/sequence / #/comments/0, #/uniProtKBCrossReferences/36, #/uniProtKBCrossReferences/38'
  snapshot_sha256: a98e6ac80726c3a3dfd7ece11f2d4a48c33dbe6094e49cdd76788e8d6087d143
  support: supports
  summary: Reviewed S288C Fcy2 is a 533-residue protein encoded by YER056C. The gene
    matches GeneID 856783 and SGD S000000858. This identifies the reference separately
    from the strains in the transport study. The function summary lists cytosine and
    purines. SGD assigns GO:0015212 and GO:0015861 by direct assay. Both cytidine
    annotations refer to PMID 10501935. They represent one experiment series.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-atp-cmp-equation
  kind: database
  reference: RHEA:11600
  locator: Rhea 142 RDF, rh:11600 rh:directionalReaction rh:11601. Direction 11601,
    rh:substrates rh:11600_L and rh:products rh:11600_R.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved direction 11601 reads CMP + ATP => CDP + ADP. The ATP/CMP
    equation is distinct from the GTP/CMP assay. The reacting protein in the historical
    yeast fractions is unidentified.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-uprt-synthesis
  kind: database
  reference: RHEA:13017
  locator: Rhea 142 RDF, rh:13017 rh:directionalReaction rh:13019. Direction 13019,
    rh:substrates rh:13017_R and rh:products rh:13017_L. / Rhea 142 RDF, rh:13019
    rh:products rh:13017_L, rh:contains1 rh:Participant_13017_compound_2106, rh:compound
    rh:Compound_2106, rh:accession.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved direction 13019 reads 5-phospho-alpha-D-ribose 1-diphosphate
    + uracil => UMP + diphosphate. Use the reverse of the master for UMP synthesis
    from PRPP and uracil. The ionic product CHEBI:33019 is the trianion of the acid
    named in the import. RHEA:13019 assigns diphosphate (CHEBI:33019) to the products
    side. The unit coefficient is explicit in rh:contains1 on rh:13017_L.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-uridine-hydrolysis
  kind: database
  reference: RHEA:15577
  locator: Rhea 142 RDF, rh:15577 rh:directionalReaction rh:15578. Direction 15578,
    rh:substrates rh:15577_L and rh:products rh:15577_R.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved direction 15578 reads uridine + H2O => D-ribose + uracil.
    The chosen substrate is uridine. The D-ribose term specifies the furanose form.
    The experiments do not measure its anomer distribution.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-cytidine-deamination
  kind: database
  reference: RHEA:16069
  locator: Rhea 142 RDF, rh:16069 rh:directionalReaction rh:16070. Direction 16070,
    rh:substrates rh:16069_L and rh:products rh:16069_R.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved direction 16070 reads cytidine + H2O + H(+) => uridine + NH4(+).
    Cytidine deamination retains the ribose moiety in uridine. Free cytosine is a
    different substrate.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-uridine-kinase
  kind: database
  reference: RHEA:16825
  locator: Rhea 142 RDF, rh:16825 rh:directionalReaction rh:16826. Direction 16826,
    rh:substrates rh:16825_L and rh:products rh:16825_R.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved direction 16826 reads uridine + ATP => UMP + ADP + H(+). ATP
    donates phosphate to uridine. This equation does not specify a kinase for a different
    donor.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-cytosine-deamination
  kind: database
  reference: RHEA:20605
  locator: Rhea 142 RDF, rh:20605 rh:directionalReaction rh:20606. Direction 20606,
    rh:substrates rh:20605_L and rh:products rh:20605_R.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved direction 20606 reads cytosine + H2O + H(+) => uracil + NH4(+).
    The deamination substrate is free cytosine. The model accounts for ammonium and
    proton balance.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-atp-cytidine
  kind: database
  reference: RHEA:24674
  locator: Rhea 142 RDF, rh:24674 rh:directionalReaction rh:24675. Direction 24675,
    rh:substrates rh:24674_L and rh:products rh:24674_R.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved direction 24675 reads cytidine + ATP => CMP + ADP + H(+).
    Use ATP as donor for cytidine, independent of the imported GTP reaction.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-cdp-extension
  kind: database
  reference: RHEA:25237
  locator: Rhea 142 RDF, rh:25237 rh:directionalReaction rh:25238. Direction 25238,
    rh:substrates rh:25237_L and rh:products rh:25237_R.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved direction 25238 reads CDP + ATP => CTP + ADP. The model places
    CDP in the acceptor position. A chemical equation alone cannot identify a physiological
    yeast donor and acceptor pair.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-cytidine-hydrolysis
  kind: database
  reference: RHEA:27958
  locator: Rhea 142 RDF, rh:27958 rh:directionalReaction rh:27959. Direction 27959,
    rh:substrates rh:27958_L and rh:products rh:27958_R.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved direction 27959 reads cytidine + H2O => cytosine + D-ribose.
    Cytidine cleavage yields cytosine and D-ribose. The yeast assignment rests on
    the separate URH1 evidence.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-gtp-cytidine
  kind: database
  reference: RHEA:28162
  locator: Rhea 142 RDF, rh:28162 rh:directionalReaction rh:28163. Direction 28163,
    rh:substrates rh:28162_L and rh:products rh:28162_R. / Rhea 142 RDF, rh:28162
    and rh:28163, literature citation and directional equation.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved direction 28163 reads cytidine + GTP => CMP + GDP + H(+).
    The directional citation is PMID 211379. This equation is a chemical comparison
    for the GO-CAM prediction. The yeast ATP assay does not establish a GTP donor.
    Rhea cites PMID 211379 for the cytidine and GTP reaction. Neither the reaction
    nor that citation identifies a yeast catalyst.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-gtp-cmp
  kind: database
  reference: RHEA:79856
  locator: Rhea 142 RDF, rh:79855 rh:directionalReaction rh:79856. Direction 79856,
    rh:substrates rh:79855_L and rh:products rh:79855_R.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved direction 79856 reads GTP + CMP => CDP + GDP. Component equation
    in the coupled GTP/CMP system. The biochemical reference does not identify the
    catalyst for the yeast record.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-ump-kinase
  kind: database
  reference: RHEA:24400
  locator: Rhea 142 RDF, rh:24400 rh:directionalReaction rh:24401. Reaction 24401,
    rh:substrates rh:24400_L and rh:products rh:24400_R.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Rhea assigns UMP and ATP to the input side and UDP and ADP to the output
    side. The four roles balance with unit coefficients and no additional proton.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-cmp-donor-unknown
  kind: primary_source
  reference: PMID:1333436
  locator: Europe PMC MED 1333436, abstract, URA6 suppression and nucleotide specificity.
  snapshot_sha256: 36f6a4f3a565ba81c4ccef60b9adddd0aef31528f1dea9e49b9e2722aeeeb097
  support: supports
  summary: The authors attribute rescue of AMP kinase deficiency to a side activity
    of yeast uridylate kinase. They report CMP phosphorylation and lack of significant
    GMP phosphorylation. The abstract leaves the donor for CMP, the product assay
    and the protein preparation unspecified.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-soc8-lane-panel
  kind: primary_source
  reference: PMID:2172245
  locator: Printed p. 19124, Fig. 5, CMP, UMP, dCMP and dUMP lanes against ATP-only
    lanes. The source hash identifies the autoradiogram.
  snapshot_sha256: cf4afc5fa4dd77bb56491565c3d25e4fe5e16983dde294f33d3e2e53e39efe92
  support: supports
  summary: Strong diphosphate spots are visible with UMP and dUMP. The CMP and dCMP
    lanes lack a comparable spot at that position. The image supplies no numerical
    upper bound on activity.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-soc8-series
  kind: primary_source
  reference: PMID:8391780
  locator: Europe PMC MED 8391780, abstract, SOC8 identity and characterization.
  snapshot_sha256: 045e0dc068670ba7b6f79ab07457752755f5fd30c69070fcc4a36176d2f4bb14
  support: supports
  summary: The purified yeast UMP kinase is assigned to SOC8, allelic with URA6. UMP
    and dUMP showed high activity. ATP and dATP were the best donors. The acceptor
    list includes GMP and omits CMP. The separate donor series does not resolve ATP
    with CMP. The purified UMP kinase required a divalent cation and was active from
    pH 6 to 9.5. The abstract does not give the number of magnesium ions bound.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-fcy2-entry
  kind: primary_source
  reference: PMID:10501935
  locator: Kurtz et al. (1999), pp. 132–133, Cytidine transport, initial velocity
    paragraph. / Kurtz et al. (1999), p. 133, continuation of Cytidine transport,
    first paragraph. / Kurtz et al. (1999), p. 133, end of Cytidine transport.
  snapshot_sha256: e150ed5d19b2e0dd759f1673a47be85bdea14049f133b41f72900c71491de65f
  support: supports
  summary: Wild-type yeast took up cytidine. The authors report an apparent Km of
    1.1 mM. They measured the initial uptake of externally supplied substrate. The
    measurement does not specify a cytosolic concentration or an enzyme receiving
    cytidine. Cytosine competitively inhibited cytidine entry with a Ki near 1 µM.
    In the reciprocal comparison even 1 mM cytidine failed to inhibit cytosine entry.
    The reported competition is directional. The authors report undetectable uptake
    in the presence of a protonophore and allelism with fcy2 in a subset of mutants.
    They attribute active cytidine entry to the purine and cytosine permease. The
    observation does not specify an ion ratio.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-urh1-uridine
  kind: primary_source
  reference: PMID:12111094
  locator: Kurtz et al. (2002), pp. 134–135, Table 1, Figures 2–3 and comparison of
    phosphate with Tris.
  snapshot_sha256: 7c1b341a447ea8b3c4b78f565646d986f9b3213e576c9845a4ac0c075c05ec37
  support: supports
  summary: The IRC103-9C extract retained uridine. After complementation with p415-URH1
    the uracil spot replaced the uridine spot in Figure 3. The authors also report
    equal uracil formation rates with phosphate or Tris buffer.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-cdd1-activity
  kind: primary_source
  reference: PMID:15148397
  locator: PMC419566, Methods, CDA assay. Results, Corroboration section, paragraph
    beginning with the relative assays and referring to Fig. 3A. / PMC419566, Methods,
    Protein Expression and Purification and Structure Determination. Fig. 1A and D
    caption and Results, CDA Active-Site Formation.
  snapshot_sha256: 7e376bc671dd902af95fd17e2b9730230acf403bdf667604f2db288b4542e114
  support: supports
  summary: The authors report 4.3 ± 0.04 nmol/min/mg for the native Cdd1 comparator
    with free cytidine. The 4.9 ± 0.04 value belongs to a different construct. The
    cytidine assay is distinct from the RNA reporter readout. The His tag was cleaved
    from recombinant yeast Cdd1. Endogenous zinc supplied the phasing signal. The
    tetramer has four active sites and the authors describe contributions from neighboring
    chains. Each subunit contains a zinc ion.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-fur1-extracts
  kind: primary_source
  reference: PMID:2189783
  locator: Europe PMC MED 2189783, abstract, open reading frame and comparison of
    four activities in extracts.
  snapshot_sha256: 47f3c53bf7e516dc9633c5dfc6ebc2a59650ca739b71b8275a8a5aaa9038616e
  support: supports
  summary: The paper reports a 753-base open reading frame corresponding to 251 residues.
    Comparing extracts with increased FUR1 expression or a deletion assigned uracil
    phosphoribosyltransferase activity. The other tests were uridine kinase, uridine
    ribohydrolase and UMP nucleotidase.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-recombinant-donor-systems
  kind: primary_source
  reference: PMID:42177801
  locator: Sections 2.2–2.3 and Table 1, ScURA6 column, C and U rows, footnotes a
    and d.
  snapshot_sha256: 37ff1148b1299c0fa60084cf23d30215d86865bcf91e9fe8b833e67756ed94aa
  support: supports
  summary: The authors report 330 ± 60 and 320 ± 20 U/mg respectively for the purified
    ScURA6 preparation in the C and U systems. These activities come from coupled
    assays with different phosphate donors. The table’s activity detection threshold
    does not define an HPLC concentration limit.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-ph-discrepancy
  kind: primary_source
  reference: DOI:10.48436/75wtx-m8t21
  locator: Reaction Metadata.csv, reaction_id 240813_CMP_ScURA6Characterization_0.001mgmL
    and 240813_UMP_ScURA6Characterization_0.001mgmL.
  snapshot_sha256: e0051ef49a4040a945601a9aea0545067d6d569c46cff40fde9007ab27200c0b
  support: supports
  summary: Both entries list ScURA6 and EcAcK and a combined ATP/GTP field. They give
    pH 8.5. The supplement identifies each donor and gives pH 8.0. The deposited column
    alone cannot distinguish ATP from GTP.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-ura6-supplement
  kind: primary_source
  reference: DOI:10.1002/bit.70247
  locator: Supplement p. 9, Fig. S3a–b, legend and ordinate. / Supplement pp. 23–24,
    section 3.5.3, protein entry beginning >sp|P15700|KCY_YEAST.
  snapshot_sha256: 98ff248ad32139d98d46efe5d4fb5fc32c7afb239c265677bf421ab914707ddb
  support: supports
  summary: The CMP reaction starts with GTP and the UMP reaction with ATP. Both use
    yeast ScURA6 and excess bacterial acetate kinase. The figure plots triphosphate
    in each system at stated pH 8.0. It does not report an ATP/CMP comparison. After
    six N-terminal histidines the printed protein sequence matches P15700 residues
    1–204 exactly. This comparison establishes the reported core sequence. It does
    not reconstruct all vector junctions.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-commercial-kinase
  kind: primary_source
  reference: DOI:10.1271/bbb1961.47.19
  locator: Kohno et al., pp. 19–22, Materials and Methods, Table I, Figure 1 and Table
    II (acceptors, footnote a).
  snapshot_sha256: 2a35dfc725c01ebbc7710dc8ce433d2d8cbb1aabc987ac03192651abb834f356
  support: supports
  summary: Table II gives CMP 77% relative activity and apparent Km 0.071 mM, compared
    with UMP 100% and 0.052 mM. The authors report a 280-fold purified, apparently
    homogeneous fraction from commercial baker’s yeast. The acceptor comparison used
    ATP.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-mixed-indicator
  kind: primary_source
  reference: PMID:1693485
  locator: Haynie and Whitesides, pp. 213–215, equations 15–17, UMP/CMP kinase assay
    and Table 2, P-100 UMP/CMP fraction.
  snapshot_sha256: c8229eb8228f45f5c51b0023515e97c69b70c0f91c9da4518e98cb300187a8a5
  support: supports
  summary: The brewer’s-yeast preparation was tested with ATP and CMP. The indicator
    primarily responded to ADP. The authors treated the contribution from CDP as negligible
    because its phosphorylation by the coupling enzyme was 0.03 times as fast as that
    of ADP. Adding CMP to the ATP-containing brewer’s-yeast assay increased the coupled
    indicator rate. Table 2 reports 35 units in 10 mg protein in the final P-100 UMP/CMP-kinase
    fraction, or 3.5 units/mg. The sample contained multiple kinase activities.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-commercial-hydrolase
  kind: primary_source
  reference: PMID:237897
  locator: Magni et al. (1975), pp. 9–10, Assays I and II and Table I. Page 12, Evidence
    against Participation of Phosphorolytic Cleavage and Specificity. / Magni et al.
    (1975), p. 9, Summary, and p. 12, Inhibitors and Figure 2C.
  snapshot_sha256: bd9316cf331fbf7127d4e8fa2a2df78cde5953ffec92bc070d3dc004cc14fb5b
  support: supports
  summary: Cytidine gave no detectable cleavage in the commercial yeast preparation
    tested by the chromatographic assay. The same preparation hydrolyzed uridine.
    The paper does not establish a URH1 sequence. In a separate commercial yeast preparation
    the authors tested a panel that included cytidine. Among those bases, nucleosides
    and nucleotides, only ribosylthymine scored as an inhibitor.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-uprt-feedback
  kind: primary_source
  reference: PMID:240734
  locator: Natalini et al. (1975), pp. 1008–1009, Materials and methods, Tables I–II
    and Figure 2. / Natalini et al. (1975), p. 1009, Results and discussion, paragraph
    immediately before the pathway scheme.
  snapshot_sha256: 3276cb575bac0e80bca301c948b0e00005bdbca7b78355a2cd334981e1009502
  support: supports
  summary: The investigators separated the reaction mixture alongside uracil and UMP
    standards on cellulose and counted radioactivity in the two spots. Adding PRPP
    and labeled uracil yielded labeled UMP. Of the nucleotides tested, the authors
    found an effect only for UMP. At 0.42 mM UMP the measured activity fell by 62%.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-ndpk-acceptors
  kind: primary_source
  reference: PMID:1659321
  locator: Europe PMC MED 1659321, abstract, subunit and native mass estimates and
    donor series. / Europe PMC MED record 1659321, abstract, substrate acceptor and
    donor series and kinetic comparison.
  snapshot_sha256: e5accf9de8e4efbca119104365c15b90a7964ce9bb09e64ff2aab260369a3a0a
  support: supports
  summary: The authors inferred four subunits from 17–18 kDa on denaturing gels and
    68–70 kDa by gel filtration. They tested ATP in a donor series and CDP in an acceptor
    series. The abstract gives neither the sequence nor a donor for the CDP rate.
    In the purified yeast enzyme comparison, CDP ranked second among phosphate acceptors,
    below dTDP and above UDP. The abstract includes CDP among substrates examined
    kinetically. It does not assign a gene to this preparation.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-ynk1-preparations
  kind: primary_source
  reference: PMID:12472466
  locator: Amutha and Pain (2003), pp. 806–807, enzyme assays and recombinant Ynk1p
    results, and Figure 1B–D. / Amutha and Pain (2003), mitochondrial fractionation
    and Results, Figures 2C and 3A.
  snapshot_sha256: 5335c2f5633b1bd8148cb4a26f7c2582a719d9e3526d4b134e1eec72eff9e862
  support: supports
  summary: Recombinant Ynk1p carrying a C-terminal hexahistidine tag accepted radiolabel
    from ATP. The H119G variant lacked detectable autophosphorylation and coupled
    activity. The coupled test used ATP and dTDP. Antibodies detected Ynk1 in cytosol
    and the enriched mitochondrial intermembrane fraction. Pgk1, Put2 and Tom40 markers
    were below detection in the enriched fraction.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-urh1-paired-turnover
  kind: primary_source
  reference: PMID:39000137
  locator: Section 2.2, Table 1, Uridine and Inosine rows, and Discussion, first paragraph.
    / Section 2.2 and Table 1, Cytidine and Uridine rows. / Sections 2.2 and 4.4,
    steady-state kinetic analysis.
  snapshot_sha256: a48261d83a776caafa2dcea0420ecc27deba07335b17b47b72d250986ccfb712
  support: supports
  summary: Uridine gave kcat 284 ± 14 s⁻¹ and Km 1,400 ± 143 µM. Inosine turnover
    was below 0.001 s⁻¹. The authors suggest that Tris in earlier work could explain
    the lower uridine rate. This comparison involves separate preparations. For cytidine
    the recombinant enzyme gave kcat 12 ± 1.7 s⁻¹ and Km 1,020 ± 80 µM. Its reported
    efficiency was 0.12 ± 0.02 × 10⁵ M⁻¹ s⁻¹, compared with 2.0 ± 0.2 × 10⁵ for uridine.
    Both substrates underwent hydrolysis. The study used initial UV changes during
    conversion of nucleoside to base, in phosphate at pH 7 and 37 °C. The authors
    include cytidine in the enzyme concentration list but omit its wavelength and
    extinction change from the substrate-specific list. The assay does not resolve
    individual ribose forms.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-free-uracil-induction
  kind: primary_source
  reference: PMID:1913872
  locator: Europe PMC MED 1913872, abstract, final sentence on free uracil and wild-type
    cells.
  snapshot_sha256: 52e39067e8ccaccfb2b6b81e92878c9090c91b69f03db7ccdddff6c488dc0f8b
  support: supports
  summary: The authors report increased transcription and uracil phosphoribosyltransferase
    activity in wild-type yeast in response to free uracil. They distinguish this
    result from an allele-specific response to UTP.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-fcy1-base
  kind: primary_source
  reference: PMID:9000374
  locator: Europe PMC MED 9000374, abstract, disruption, yeast complementation and
    protein lengths.
  snapshot_sha256: 294d1a2761b85d67219b024e8033fe0e7e4ad64098baa19900942ae40b79572b
  support: supports
  summary: Loss of FCY1 abolished cytosine deaminase activity. Yeast FCY1 restored
    use of cytosine as a pyrimidine source. The yeast gene encodes 158 residues. The
    authors distinguished it from a second homolog of 150 residues.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-8rih-construct
  kind: database
  reference: DOI:10.2210/pdb8rih/pdb
  locator: PDB 8RIH, _entity_poly.pdbx_seq_one_letter_code_can, _struct_ref, _struct_ref_seq
    and _struct_ref_seq_dif, chains A and B. / PDB 8RIH, _atom_site, auth chains A/B,
    CA400 and residues 13, 18, 130 and 255.
  snapshot_sha256: 3bab8282fc7faf530aa43dfc4ce60624b832dee9b6b59a5e1f97f46604cbecdb
  support: supports
  summary: After the GSH extension, both deposited chains have Leu231, Ser259 and
    Ile313. These differ from Phe, Leu and Val in the deposited A6ZZ00 reference.
    Across the corresponding 340 residues of Q04179 only position 259 differs. The
    deposit does not establish the strain. Each modeled calcium is within 2.44 Å of
    oxygens from Asp13, Asp18, the Thr130 backbone and Asp255 in its own chain. The
    nearest protein oxygen is 2.40 Å away in A and 2.42 Å in B. These are coordinate
    distances, without a metal-depletion activity comparison.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-mixed-occupancy
  kind: primary_source
  reference: PMID:7877173
  locator: Europe PMC MED 7877173, abstract, comparison of the two crystal types.
  snapshot_sha256: 2089134c73c2054abe519b71146ba8bba373f6d9cdf2d4ede9ecc967c65aa514
  support: supports
  summary: The authors report ADP at the ATP site. At the NMP site they describe mixed
    AMP and ADP after crystallization with ATP, and AMP after crystallization with
    ADP. They propose how a pocket accommodating AMP might bind UMP and water.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-adenine-geometry
  kind: primary_source
  reference: PMID:8107116
  locator: Europe PMC MED 8107116, abstract, structural comparisons.
  snapshot_sha256: e30cb95f81614c97ab6d6dc4ae0bc78307b24a538285023573335c5593faa550
  support: supports
  summary: The authors place the phosphate groups by superposition and model a possible
    transition state. The modeled geometry is distinct from direct identification
    of a pyrimidine substrate in the crystal.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-deoxy-ribo-boundary
  kind: primary_source
  reference: PMID:16240436
  locator: Abstract, Materials, Table I and Results, URA6 paragraph following Table
    I. / Determination of Kinetic Parameters, magnesium dependence in Results, Table
    II dCDP column and Nomenclature.
  snapshot_sha256: f3548f65e860f2292070d2ae6cd57409fda9b025d68c06e5d348ce466245f575
  support: supports
  summary: Table I assigns YKL024C, SGD S000001507 and pET17b-JB3 to URA6. The abstract
    states ATCC 2610, while Materials and Table I give 2601. The authors report no
    mutation in the URA6 insert but name a GUK1 fragment in the expression-plasmid
    sentence. The complete construct is uncertain. The assay followed ADP indirectly
    via pyruvate kinase and lactate dehydrogenase. The dCDP series varied magnesium
    and used MgATP and dCMP. The reported Km values for A and B are 0.11 and 0.53
    mM respectively. These values do not describe ribo-CMP or measured metal occupancy.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-ak9-species
  kind: primary_source
  reference: PMID:23416111
  locator: Europe PMC MED 23416111, title and abstract, recombinant AK9 specificity.
  snapshot_sha256: 86907393d322b8945af9921746444fb5e195d66ebed99f2b97de6afd900ca67a
  support: supports
  summary: The GTP-dependent CMP reaction cited by Rhea concerns recombinant human
    AK9. It distinguishes CMP from dCMP for that donor. It cannot assign donor specificity
    to yeast Ura6.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-1uky
  kind: database
  reference: DOI:10.2210/pdb1uky/pdb
  locator: PDB 1UKY, _struct_ref_seq, _entity_poly, _pdbx_struct_assembly and _atom_site,
    author chain A, ADP205 and ADP206.
  snapshot_sha256: 85bfcc58c20a49dbcf0f147955a3be48280e1dcc9c95924bdcb49f3ea5bf6fb2
  support: supports
  summary: The 203-residue polymer matches P15700 positions 2–204, with coordinates
    for 9–204. The author-defined assembly is monomeric. The file models ADP at both
    sites, including the site reported as mixed in the paper. No CMP is modeled.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-1ukz
  kind: database
  reference: DOI:10.2210/pdb1ukz/pdb
  locator: PDB 1UKZ, _struct_ref_seq, _entity_poly, _pdbx_struct_assembly and _atom_site,
    author chain A, ADP205 and AMP206.
  snapshot_sha256: e7f8f5727e137c5cfc849dab61cde9ddc06c4079ea86cb9ba7a4f76422d96bda
  support: supports
  summary: P15700 positions 2–204 match the polymer and positions 9–204 have coordinates.
    The monomer contains ADP205 and AMP206. Neither this structure nor its two bound
    adenine nucleotides establishes CMP turnover.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-reporter-compartments
  kind: primary_source
  reference: PMID:24150937
  locator: Sheet1, row 1 headers and row 1936, columns A, B, F, K, P, U, V and AA.
    / Sheet1, row 1 headers and row 536, columns A, B, F, K, P, U, V and AA. / Sheet1,
    row 1 headers and row 851, columns A, B, F, K, P, U, V and AA.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  summary: YNR012W is URK1. All six localization calls read nucleus, including the
    control. YKL067W is YNK1. The starvation column U reads nucleus. The five other
    localization calls read cytosol. YKL024C is URA6. All six localization calls read
    cytosol.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-tag-scope
  kind: primary_source
  reference: DOI:10.1093/nar/gkt933
  locator: p. D726, description of the collection and fluorescence analysis.
  snapshot_sha256: cd7208baef193038737d86f83a5c589d8fdda3ca52aceeccb7fb0471a4eb86ca
  support: supports
  summary: The yeast collection consists of C-terminal GFP fusions expressed under
    their natural promoters. The authors scored localization and fluorescence intensity
    separately. Conditions included nitrogen starvation, DTT and peroxide.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-ims-screen
  kind: primary_source
  reference: DOI:10.1016/j.celrep.2017.06.014
  locator: Table S1, Results - Summary of Study, header row 2 and row 3913, A, B,
    F, H, M, AT, AV, AW, BH and BI.
  snapshot_sha256: 6ba5e58d420dccfa4369e75ce1c33796197fb236ac579bf43088004443da64e7
  support: supports
  summary: YKL067W, YNK1 and P36010 identify the same sequence. The mitochondrial
    inventory includes Ynk1. Its mean log2 pure to crude ratio is −1.55821 in the
    class 3 group with four replicates. The high-confidence IMS/IM call groups the
    intermembrane space and inner membrane together.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-soc8-udp
  kind: primary_source
  reference: PMID:1655742
  locator: Printed p. 18289, Fig. 5B, caption and last Results paragraph. Page 18290,
    Table III and footnote a. / Printed pp. 18292–18293, supplemental Figs. 1–2 and
    Table I, paragraph on the deduced composition.
  snapshot_sha256: 97d4920992322e21c158fd6f86262c4b6b9b81584dd32922204ec661e8e128db
  support: supports
  summary: The authors identify YEp352-SOC8 as wild-type URA6. Extracts carrying wild-type
    URA6 in the ura6-41 comparison formed more UDP than either control at both temperatures.
    Table III reports six- to eightfold elevation of UMP phosphorylation with YEp352-SOC8
    in a separate background. The authors compare the composition of the 204-residue
    predicted protein with earlier measurements on purified UMP kinase. They identify
    SOC8 as URA6. The comparison leaves a glycine discrepancy and does not sequence
    the purified material.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-1r5t
  kind: database
  reference: DOI:10.2210/pdb1r5t/pdb
  locator: PDB 1R5T, _entity_poly, _struct_ref_seq, _pdbx_struct_assembly and _pdbx_struct_assembly_gen,
    assembly 1. / PDB 1R5T, _atom_site, author A ZN150, B ZN151, C ZN152 and D ZN153.
    Neighbors from Cartesian coordinates.
  snapshot_sha256: 52c23f07ba70a873a2d0d78b9f4b880e9128ce4c0eed13b99334c5a6305a2e5c
  support: supports
  summary: Chains A to D each match all 142 residues of Q06549. The assembly specified
    by the authors and software contains all four chains. This is the single-domain
    enzyme rather than the engineered two-domain dimer. Each modeled zinc lies within
    2.40 Å of the sulfur atoms of Cys61, Cys96 and Cys99 of its own chain. The fourth
    close contact is a water oxygen in each case. The four protein sites are present
    in one tetramer.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-1p6o
  kind: database
  reference: DOI:10.2210/pdb1p6o/pdb
  locator: PDB 1P6O, _entity_poly, _struct_ref_seq, _pdbx_struct_assembly and _entity.pdbx_description.
    / PDB 1P6O, _atom_site, author A ZN401 and HPY411, B ZN400 and HPY410. Distances
    from Cartesian coordinates.
  snapshot_sha256: c76f7f583ecdc787073278083fc3371dc3d38d1874191d59180cf6a275e358e5
  support: supports
  summary: Chains A and B each contain a GSS extension and all 158 residues of Q12178.
    A dimer is specified by the depositors and software. HPY is a hydroxylated dihydropyrimidine
    analog. The structure is not an image of cytosine turnover. Each zinc lies within
    2.30 Å of His62 ND1, Cys91 SG and Cys94 SG by reference numbering. The corresponding
    residues in B are 262, 291 and 294. HPY O4 is 2.05 and 2.06 Å from the two zinc
    ions. The separate calcium ions occupy different sites.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-3b54
  kind: database
  reference: DOI:10.2210/pdb3b54/pdb
  locator: PDB 3B54, _entity_poly, _struct_ref_seq and _pdbx_struct_assembly_gen,
    assembly 1, operators 1, 2 and 3. / PDB 3B54, _atom_site, author chains A and
    B, PO4 154 O3 and HIS 119 ND1. Distances from Cartesian coordinates.
  snapshot_sha256: c9eb25b1b9ac48a2f661fcd9b6d680f052226805d3ac708d55362226445ab212
  support: supports
  summary: Chains A and B both contain the 153-residue P36010 sequence after an eight-residue
    MGHHHHHH prefix. The deposited assembly expands the two chains to a hexamer. Its
    tag is at the opposite end from the recombinant activity preparation. Phosphate
    O3 is about 2.65 Å from His119 ND1 in A and 2.50 Å in B. The model has free phosphate
    at the histidine and no CDP or magnesium. These coordinates do not show a covalent
    phosphohistidine or an ATP/CDP complex.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-bacterial-citation
  kind: database
  reference: PMID:211379
  locator: 'Europe PMC core response, #/resultList/result/0/title, /pmid and /doi.'
  snapshot_sha256: 716f7ed72a65c294d1915be2bb44b05e2cb700fe1893a9c654b0528b1475f9fa
  support: supports
  summary: The title identifies the source organism as Escherichia coli. This record
    does not establish donor preference in yeast or assign the reaction to yeast Urk1.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-1uaq-zinc
  kind: primary_source
  reference: PMID:12637534
  locator: Printed pp. 19111–19112, abstract, deposition note and Table I. Page 19115,
    Fig. 3A–B and caption.
  snapshot_sha256: 7c237e59e83c9363bf0add0be006ec1396f92fbf496fe71a9105ac243957ea7a
  support: supports
  summary: The authors identify their 1.6 Å yeast dimer as 1UAQ. Table I lists two
    zinc ions. The anomalous density and active-site map place zinc next to His62,
    Cys91 and Cys94 and the hydroxyl of a hydrated ligand. The figure labels the ligand
    DHU.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-inhibited-state
  kind: primary_source
  reference: PMID:12906827
  locator: Europe PMC MED 12906827, abstract, yeast cytosine deaminase structure comparison.
  snapshot_sha256: 80770ea86feee9da0d8a0de0a137f83408448933c11380a14b67d859f7505a5f
  support: supports
  summary: Yeast cytosine deaminase was studied with and without a mechanism-based
    inhibitor at 1.14 and 1.43 Å respectively. The 1.14 Å structure represents an
    inhibited state.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-process
  kind: database
  reference: GO:0010138
  locator: 'QuickGO JSON, #/results/0/id, #/results/0/definition/text and #/results/0/aspect.'
  snapshot_sha256: 3a855796d9b5f5809883caf04f95ad653c896ed4f204aeb4eaa26066d6fc8049
  support: supports
  summary: The process recovers pyrimidine ribonucleotides from pyrimidine bases or
    ribonucleosides. The definition sets the pathway scope. It does not localize or
    identify the responsible enzymes.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-carrier-function
  kind: database
  reference: GO:0015212
  locator: 'QuickGO JSON, #/results/0/id, #/results/0/definition/text and #/results/0/aspect.'
  snapshot_sha256: 9bd4dc786e26b165538b28615bfc256dc0772f10fce96cffe38b815ffcd228d5
  support: supports
  summary: The molecular function transfers the ribonucleoside cytidine across a membrane.
    The term leaves the direction, coupled species and stoichiometry unspecified.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-entry-process
  kind: database
  reference: GO:0015861
  locator: 'QuickGO JSON, #/results/0/id, #/results/0/definition/text and #/results/0/aspect.'
  snapshot_sha256: d638b99ae7bb9c3c08f8ee13f61e2d880f19b142c5b83ebb5dbd6dc8fbf01678
  support: supports
  summary: The biological process describes movement of cytidine into, out of or within
    a cell. The term does not specify the particular carrier.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-early-translation
  kind: database
  reference: NCBIProtein:AAA35194.1
  locator: M31455.1, RX PUBMED and FT source, CDS /protein_id and /translation.
  snapshot_sha256: 0db923c8e96021cf153a1c2fadd8d6adb7eb6f9129be0b888722166db4e72d64
  support: supports
  summary: The entry links PMID 2556145 to AAA35194.1. The gene name in the title
    is uridine monophosphokinase. The translation matches all 204 residues of P15700.
    This comparison covers the deposited coding sequence. It does not identify the
    material in the commercial enzyme assays.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-s288c-translation
  kind: database
  reference: NCBIProtein:AAA35200.1
  locator: M69295.1, RX PUBMED and FT source, CDS /protein_id and /translation.
  snapshot_sha256: 1d82a05e2e87554f292ed2a00ecdfe4933e91a9d0239c4524f46b9a769cf725d
  support: supports
  summary: The entry links PMID 1655742 to AAA35200.1. The source is S288C. The translation
    matches all 204 residues of P15700. This comparison covers the deposited coding
    sequence. It does not identify the material in the commercial enzyme assays.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-ynk1-assembly
  kind: primary_source
  reference: PMID:18607079
  locator: PMC2443969, sections 2.1 and 2.3, cloning and refinement, and section 3.2,
    active site. / PMC2443969, section 3.2, paragraphs flanking Fig. 2, its caption
    and section 4.
  snapshot_sha256: da12d39e32a5ebd6de8d9e5da1c7bce8be4898ef6914ae863063fd3722e0ce8f
  support: supports
  summary: The YKL067W construct has an N-terminal His tag. In 3B54 the authors report
    missing density for the tag, residue 1 and residues 55–61 of each chain. His119
    lies at the bottom of the cleft. The resolution was 3.1 Å. Crystallographic symmetry
    brings three dimers together. The authors favor a hexamer and discuss conflicting
    estimates in solution. They suggest gel interactions might bias the size estimate.
    They do not identify the active assembly in a yeast CDP assay.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-fcy2-membrane
  kind: primary_source
  reference: PMID:8267570
  locator: Europe PMC MED 8267570, abstract, ELISA and Western blot comparisons of
    the plasma membrane fractions.
  snapshot_sha256: 16730b5e034bdcd4cfea9a8f5db35135d6d3391e301e92d1c4d8b8bda9b7173f
  support: supports
  summary: The authors detected major 45 kDa and minor 50 kDa signals in a plasma
    membrane preparation from the pAB strain with amplified FCY2. The FCY2-deficient
    pJDB comparison gave no signal. They propose that both bands represent products
    of the gene.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-urh1-tris-rate
  kind: primary_source
  reference: PMID:19001417
  locator: Belenky et al. (2009), p. 159, enzyme kinetics, p. 161, uridine hydrolysis,
    and p. 162, Table 1, Urh1 rows.
  snapshot_sha256: 27656e5204c98e59aeb8a0b7eddd1237dd4ac430f8113344fac48808a5f8b369
  support: supports
  summary: Purified recombinant Urh1 hydrolyzed uridine to uracil. The authors report
    a uridine Km of 1.6 mM and kcat of 20 s⁻¹. The original table printed a specificity
    constant inconsistent with those values.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-urh1-rate-correction
  kind: primary_source
  reference: DOI:10.1016/S0021-9258(20)32533-3
  locator: JBC 284 (2009), p. 8208, correction to p. 162, Table 1, uridine row. PMC2658113.
  snapshot_sha256: 147b74e14a81cdd791b936d70019d964f9a7a59e2a2ed4daab3d20ba8ac73339
  support: supports
  summary: The corrected uridine specificity constant is 12,500 M⁻¹ s⁻¹. It agrees
    with 20 s⁻¹ divided by 0.0016 M.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-ynk1-gene-dosage
  kind: primary_source
  reference: PMID:8392963
  locator: Europe PMC MED record 8392963, abstract, sequence, overexpression and disruption
    results.
  snapshot_sha256: 982904c74efb3f4ccdcab75ac4607a2c917fd8948c3fb6a4b35864ccc8b8f276
  support: supports
  summary: The cloned yeast YNK gene encodes a predicted 153-residue protein. Increasing
    gene dosage raised nucleoside diphosphate kinase activity. Disruption left about
    10% of wild-type activity. The abstract does not specify a CDP assay.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-import-scope
  kind: database
  reference: gomodel:YeastPathways_YEAST-RNT-SALV
  locator: 'GO-CAM 2024-07-15, #/facts/24 and /46 with RO:0002333, #/facts/62 and
    individuals 18, 37, 38, 40, 46, 49, 78 and 84.'
  snapshot_sha256: a68c94e10d046c1047f9d8056f5f0bcbb8551f93c88980daf59173db036b46ab
  support: supports
  summary: The SGD import assigns Urk1 to the GTP-dependent reaction and Ura6 to ATP-dependent
    CMP kinase. Both assignments are withheld. The neutral diphosphoric acid on the
    imported Fur1 step becomes diphosphate(3-) in the ionic balance.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-identity-audit
  kind: database
  reference: https://rest.uniprot.org/uniprotkb/stream
  locator: Reviewed S288C proteome, results 2585, 761, 1183, 422, 3006, 2769, 3318
    and 453. Accession, gene, locus, organism and SGD cross-references.
  snapshot_sha256: 1378282d22c5518215707964664b55946f468ba74a227a6ea1bbf27db69ddbc4
  support: supports
  summary: URH1, URK1, YNK1, URA6, FCY1, CDD1 and FUR1 agree with the seven existing
    mappings. Entry 453 connects P17064 with FCY2 and SGD S000000858. These reference
    identities do not identify historical fractions.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-soc8-initial-rate
  kind: primary_source
  reference: https://www.researchgate.net/publication/20984301_Purification_and_Characterization_of_Saccharomyces_cerevisiae_Uridine_Monophosphate_Kinase/fulltext/0e602d69f0c46d4f0a973b25/Purification-and-Characterization-of-Saccharomyces-cerevisiae-Uridine-Monophosphate-Kinase.pdf
  locator: Selected text of the original paper, printed pp. 19123–19125. Table I,
    Fig. 5 caption and text discussing Table III.
  snapshot_sha256: 09c964e3cc249ec2f6fbc3ae437b085b81a1fa20ef662961f0333f90097f6f53
  support: supports
  summary: Fraction V came from the G1906c SOC8 overproducer. The UMP and dUMP initial-rate
    comparisons gave apparent Km values of 0.15 and 1.0 mM. The endpoint image provides
    no comparable quantitative CMP rate.
  accessed_at: '2026-12-19T19:36:48.045728Z'
- evidence_id: salvage-paired-time-courses
  kind: primary_source
  reference: https://researchdata.tuwien.ac.at/records/75wtx-m8t21/files/Enzyme_Characterization_Compiled_Timecourse_Report.csv
  locator: Enzyme_Characterization_Compiled_Timecourse_Report.csv, CMP and UMP ScURA6Characterization
    blocks dated 240813 at 0.001 mg/mL, five time points each.
  snapshot_sha256: 2fbb988fd63eba7e14c3ce5428525b4c6931c8b2c93abda85466534e957e84e7
  support: supports
  summary: CTP rose from 0.1 to 6.9 mM while UTP reached 6.5 mM in the separate system.
    All CDP and UDP entries read n.d. Neither block reports the corresponding purine
    diphosphate.
  accessed_at: '2026-12-19T19:36:48.045728Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: Fcy2 connects external cytidine to three proposed intracellular routes.
    Yeast genetics and assays distinguish hydrolysis, deamination and ATP-dependent
    phosphorylation. Ura6 supports recovery of UDP from UMP. The GTP-dependent cytidine
    catalyst and ATP-dependent CMP turnover by Ura6 remain unresolved.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  evidence_ids:
  - native
  - salvage-urh1-sequence
  - salvage-urk1-donors
  - salvage-ynk1-pair
  - salvage-ura6-caution
  - salvage-fcy1-zinc
  - salvage-cdd1-assembly
  - salvage-fur1-starts
  - salvage-fcy2-identity
  - salvage-atp-cmp-equation
  - salvage-uprt-synthesis
  - salvage-uridine-hydrolysis
  - salvage-cytidine-deamination
  - salvage-uridine-kinase
  - salvage-cytosine-deamination
  - salvage-atp-cytidine
  - salvage-cdp-extension
  - salvage-cytidine-hydrolysis
  - salvage-gtp-cytidine
  - salvage-gtp-cmp
  - salvage-ump-kinase
  - salvage-cmp-donor-unknown
  - salvage-soc8-lane-panel
  - salvage-soc8-series
  - salvage-fcy2-entry
  - salvage-urh1-uridine
  - salvage-cdd1-activity
  - salvage-fur1-extracts
  - salvage-recombinant-donor-systems
  - salvage-ph-discrepancy
  - salvage-ura6-supplement
  - salvage-commercial-kinase
  - salvage-mixed-indicator
  - salvage-commercial-hydrolase
  - salvage-uprt-feedback
  - salvage-ndpk-acceptors
  - salvage-ynk1-preparations
  - salvage-urh1-paired-turnover
  - salvage-free-uracil-induction
  - salvage-fcy1-base
  - salvage-8rih-construct
  - salvage-mixed-occupancy
  - salvage-adenine-geometry
  - salvage-deoxy-ribo-boundary
  - salvage-ak9-species
  - salvage-1uky
  - salvage-1ukz
  - salvage-reporter-compartments
  - salvage-tag-scope
  - salvage-ims-screen
  - salvage-soc8-udp
  - salvage-1r5t
  - salvage-1p6o
  - salvage-3b54
  - salvage-bacterial-citation
  - salvage-1uaq-zinc
  - salvage-inhibited-state
  - salvage-process
  - salvage-carrier-function
  - salvage-entry-process
  - salvage-early-translation
  - salvage-s288c-translation
  - salvage-ynk1-assembly
  - salvage-fcy2-membrane
  - salvage-urh1-tris-rate
  - salvage-urh1-rate-correction
  - salvage-ynk1-gene-dosage
  - salvage-import-scope
  - salvage-identity-audit
  - salvage-soc8-initial-rate
  - salvage-paired-time-courses
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Uptake kinetics and a separate membrane fraction comparison support Fcy2.
    Tracer products and independent recombinant measurements support both cleavage
    routes. Two deposited translations match the reviewed Ura6 sequence. The SOC8
    time course measures UDP. The yeast cytosine and cytidine deaminases have distinct
    zinc sites and assemblies. Free uracil induced UPRTase activity in cells, while
    UMP inhibited its own production in a yeast fraction. All 67 imported facts were
    checked. The graph retains 65 and withholds two donor-specific catalyst links.
    Seven SGD mappings and the separate Fcy2 identity agree with reviewed S288C entries.
    Fourteen chemical equations, including adjacent pathway comparisons, were checked
    for atom and charge balance. The Fur1 output follows the ionic Rhea form. The
    main text, supplement, reaction metadata and time courses distinguish the two
    recombinant kinase systems.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  evidence_ids:
  - native
  - salvage-urh1-sequence
  - salvage-urk1-donors
  - salvage-ynk1-pair
  - salvage-ura6-caution
  - salvage-fcy1-zinc
  - salvage-cdd1-assembly
  - salvage-fur1-starts
  - salvage-fcy2-identity
  - salvage-atp-cmp-equation
  - salvage-uprt-synthesis
  - salvage-uridine-hydrolysis
  - salvage-cytidine-deamination
  - salvage-uridine-kinase
  - salvage-cytosine-deamination
  - salvage-atp-cytidine
  - salvage-cdp-extension
  - salvage-cytidine-hydrolysis
  - salvage-gtp-cytidine
  - salvage-gtp-cmp
  - salvage-ump-kinase
  - salvage-cmp-donor-unknown
  - salvage-soc8-lane-panel
  - salvage-soc8-series
  - salvage-fcy2-entry
  - salvage-urh1-uridine
  - salvage-cdd1-activity
  - salvage-fur1-extracts
  - salvage-recombinant-donor-systems
  - salvage-ph-discrepancy
  - salvage-ura6-supplement
  - salvage-commercial-kinase
  - salvage-mixed-indicator
  - salvage-commercial-hydrolase
  - salvage-uprt-feedback
  - salvage-ndpk-acceptors
  - salvage-ynk1-preparations
  - salvage-urh1-paired-turnover
  - salvage-free-uracil-induction
  - salvage-fcy1-base
  - salvage-8rih-construct
  - salvage-mixed-occupancy
  - salvage-adenine-geometry
  - salvage-deoxy-ribo-boundary
  - salvage-ak9-species
  - salvage-1uky
  - salvage-1ukz
  - salvage-reporter-compartments
  - salvage-tag-scope
  - salvage-ims-screen
  - salvage-soc8-udp
  - salvage-1r5t
  - salvage-1p6o
  - salvage-3b54
  - salvage-bacterial-citation
  - salvage-1uaq-zinc
  - salvage-inhibited-state
  - salvage-process
  - salvage-carrier-function
  - salvage-entry-process
  - salvage-early-translation
  - salvage-s288c-translation
  - salvage-ynk1-assembly
  - salvage-fcy2-membrane
  - salvage-urh1-tris-rate
  - salvage-urh1-rate-correction
  - salvage-ynk1-gene-dosage
  - salvage-import-scope
  - salvage-identity-audit
  - salvage-soc8-initial-rate
  - salvage-paired-time-courses
- assessment_id: remaining-gaps
  area: completeness
  topic: Reassessment of previous findings and remaining evidence gaps
  outcome: concern
  summary: Keep both findings open. The yeast Urk1 experiment supports ATP donation.
    Rhea defines the GTP chemistry without assigning a yeast protein. Ura6 evidence
    for ATP and UMP does not determine the result with CMP. The provisional transfer
    through CDP also leaves open the precise assignment to Ynk1.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  evidence_ids:
  - native
  - salvage-urh1-sequence
  - salvage-urk1-donors
  - salvage-ynk1-pair
  - salvage-ura6-caution
  - salvage-fcy1-zinc
  - salvage-cdd1-assembly
  - salvage-fur1-starts
  - salvage-fcy2-identity
  - salvage-atp-cmp-equation
  - salvage-uprt-synthesis
  - salvage-uridine-hydrolysis
  - salvage-cytidine-deamination
  - salvage-uridine-kinase
  - salvage-cytosine-deamination
  - salvage-atp-cytidine
  - salvage-cdp-extension
  - salvage-cytidine-hydrolysis
  - salvage-gtp-cytidine
  - salvage-gtp-cmp
  - salvage-ump-kinase
  - salvage-cmp-donor-unknown
  - salvage-soc8-lane-panel
  - salvage-soc8-series
  - salvage-fcy2-entry
  - salvage-urh1-uridine
  - salvage-cdd1-activity
  - salvage-fur1-extracts
  - salvage-recombinant-donor-systems
  - salvage-ph-discrepancy
  - salvage-ura6-supplement
  - salvage-commercial-kinase
  - salvage-mixed-indicator
  - salvage-commercial-hydrolase
  - salvage-uprt-feedback
  - salvage-ndpk-acceptors
  - salvage-ynk1-preparations
  - salvage-urh1-paired-turnover
  - salvage-free-uracil-induction
  - salvage-fcy1-base
  - salvage-8rih-construct
  - salvage-mixed-occupancy
  - salvage-adenine-geometry
  - salvage-deoxy-ribo-boundary
  - salvage-ak9-species
  - salvage-1uky
  - salvage-1ukz
  - salvage-reporter-compartments
  - salvage-tag-scope
  - salvage-ims-screen
  - salvage-soc8-udp
  - salvage-1r5t
  - salvage-1p6o
  - salvage-3b54
  - salvage-bacterial-citation
  - salvage-1uaq-zinc
  - salvage-inhibited-state
  - salvage-process
  - salvage-carrier-function
  - salvage-entry-process
  - salvage-early-translation
  - salvage-s288c-translation
  - salvage-ynk1-assembly
  - salvage-fcy2-membrane
  - salvage-urh1-tris-rate
  - salvage-urh1-rate-correction
  - salvage-ynk1-gene-dosage
  - salvage-import-scope
  - salvage-identity-audit
  - salvage-soc8-initial-rate
  - salvage-paired-time-courses
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  evidence_ids:
  - projection
findings:
- finding_id: gtp-cytidine-catalyst
  issue_key: pyrimidine-salvage-20261212-gtp-cytidine-catalyst
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: GTP-dependent cytidine kinase has no validated catalyst
  description: The imported CYTIDINEKIN-RXN requires GTP. The only citation on the
    Rhea reaction concerns a bacterial enzyme. In yeast the URK1-dependent comparison
    added ATP and tracked labeled cytidine. CMP and CDP were present by three minutes.
    The cellular readout measured incorporation. Neither experiment assigns a GTP-dependent
    yeast kinase. Fcy2 supports entry of cytidine. The five material roles, location
    and process membership for the GTP reaction remain predictions.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  field_paths:
  - reactions[id=gomodel:CYTIDINEKIN-RXN]
  - references[id=gomodel:YeastPathways_YEAST-RNT-SALV]
  - mechanistic_edges[id=pyrimidine-curated-013]
  - mechanistic_edges[id=edge-019]
  - mechanistic_edges[id=edge-045]
  - mechanistic_edges[id=edge-026]
  - mechanistic_edges[id=edge-027]
  - mechanistic_edges[id=edge-029]
  - mechanistic_edges[id=edge-037]
  - mechanistic_edges[id=edge-055]
  - mechanistic_edges[id=fcy2-imports-cytidine]
  - mechanistic_edges[id=cytidine-entry-to-phosphorylation]
  evidence_ids:
  - native
  - ura6-1990-figure5
  - ura6-1990-assay
  - 1992-positive-abstract
  - kohno-native-yeast-atp-cmp
  - haynie-mixed-yeast-atp-cmp
  - recombinant-ura6-gtp-system
  - gtp-cmp-hplc-timecourse
  - gtp-cmp-reference-equation
  - go-cam-four-donor-facts
  - kurtz-urk1-kinase-donor
  - predecessor
  - cytidine-product-series
  - urh1-rescue
  - salvage-import-scope
  - salvage-urk1-donors
  - salvage-atp-cytidine
  - salvage-gtp-cytidine
  - salvage-bacterial-citation
  - salvage-fcy2-entry
  - salvage-fcy2-identity
  - salvage-fcy2-membrane
  - salvage-urh1-paired-turnover
  - salvage-cdd1-activity
  normalization_reason: The TLC product assignments concern nucleoside breakdown.
    They cannot identify the enzyme or donor for phosphorylation. The modeled location
    and process membership retain prediction status.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T144345Z-pyrimidine-salvage-yeast-causal-graph
    finding_id: gtp-cytidine-catalyst
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T120535Z-pyrimidine-salvage-evidence-followup
    finding_id: gtp-cytidine-catalyst
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-yeast-ura6-1990-atp-acceptor-screen
    finding_id: gtp-cytidine-catalyst
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-yeast-pyrimidine-donor-specific-model-claims
    finding_id: gtp-cytidine-catalyst
  - repository: CultureBotAI/PathwayMech
    review_id: 20261218T044944Z-yeast-pyrimidine-hydrolysis-and-feedback
    finding_id: gtp-cytidine-catalyst
- finding_id: ura6-cmp-specificity
  issue_key: pyrimidine-salvage-20261212-ura6-cmp-specificity
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: ATP-dependent CMP phosphorylation by molecularly identified native yeast
    Ura6 remains disputed
  description: Both historical coding records match the S288C Ura6 protein, and the
    SOC8 comparisons establish UMP phosphorylation. The purified SOC8 endpoint lacks
    a comparable CMP signal. Commercial yeast preparations supported ATP-dependent
    CMP phosphorylation but lack matched molecular identities. The two adenine-nucleotide
    structures, the deoxycytidylate study and the coupled GTP/CMP assay leave the
    exact ATP/CMP pairing unresolved. Cytidine labeling in extracts does not identify
    the enzyme for the second transfer.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  field_paths:
  - mechanistic_edges[id=recombinant-ura6-gtp-cmp]
  - mechanistic_edges[id=edge-044]
  - references[id=PMID:1333436]
  - references[id=PMID:2172245]
  - mechanistic_edges[id=edge-009]
  - mechanistic_edges[id=edge-059]
  - mechanistic_edges[id=edge-007]
  - mechanistic_edges[id=edge-033]
  - mechanistic_edges[id=edge-039]
  - mechanistic_edges[id=ura6-phosphorylates-ump]
  - mechanistic_edges[id=pyrimidine-curated-011]
  - mechanistic_edges[id=pyrimidine-curated-012]
  evidence_ids:
  - native
  - ura6-1990-figure5
  - ura6-1990-assay
  - 1992-positive-abstract
  - kohno-native-yeast-atp-cmp
  - haynie-mixed-yeast-atp-cmp
  - recombinant-ura6-gtp-system
  - gtp-cmp-hplc-timecourse
  - gtp-cmp-reference-equation
  - go-cam-four-donor-facts
  - kurtz-urk1-kinase-donor
  - predecessor
  - kinase-acceptor-series
  - ynk1-phosphorylation
  - salvage-import-scope
  - salvage-atp-cmp-equation
  - salvage-ura6-caution
  - salvage-soc8-lane-panel
  - salvage-soc8-initial-rate
  - salvage-soc8-udp
  - salvage-early-translation
  - salvage-s288c-translation
  - salvage-commercial-kinase
  - salvage-mixed-indicator
  - salvage-cmp-donor-unknown
  - salvage-soc8-series
  - salvage-deoxy-ribo-boundary
  - salvage-mixed-occupancy
  - salvage-1uky
  - salvage-1ukz
  - salvage-paired-time-courses
  - salvage-ph-discrepancy
  - salvage-ura6-supplement
  - salvage-recombinant-donor-systems
  - salvage-gtp-cmp
  - salvage-ak9-species
  normalization_reason: The CDP acceptor series informs the next phosphorylation step.
    It cannot settle the donor or protein identity of the preceding CMP reaction.
    Native ATP-dependent CMP turnover by yeast Ura6 remains unresolved.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T144345Z-pyrimidine-salvage-yeast-causal-graph
    finding_id: ura6-cmp-specificity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T120535Z-pyrimidine-salvage-evidence-followup
    finding_id: ura6-cmp-specificity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-yeast-ura6-1990-atp-acceptor-screen
    finding_id: ura6-cmp-specificity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-yeast-pyrimidine-donor-specific-model-claims
    finding_id: ura6-cmp-specificity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261218T044944Z-yeast-pyrimidine-hydrolysis-and-feedback
    finding_id: ura6-cmp-specificity
actions:
- action_id: resolve-gtp-cytidine-catalyst
  description: Check yeast measurements that identify the phosphate donor and the
    catalyst for conversion of cytidine to CMP, or a revision of the imported assignment.
    Keep the ATP experiment distinct from the GTP proposal. Cytidine entry, growth
    and macromolecular incorporation cannot distinguish these donors.
  finding_ids:
  - gtp-cytidine-catalyst
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify exact yeast protein, preparation, donor and substrate identity, product
    detection and controls.
  - Write only evidence-backed changes through native curation/history; regenerate,
    validate and save a successor scientific assessment.
- action_id: resolve-ura6-cmp-specificity
  description: Check the complete 1992 and 1993 comparisons for preparation, phosphate
    donor, acceptor and product-specific readout. Seek quantified ATP-dependent CMP
    conversion or a detection limit for molecularly identified yeast Ura6. Distinguish
    ribo-CMP from dCMP and coupled triphosphate formation from isolated diphosphate
    production.
  finding_ids:
  - ura6-cmp-specificity
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify exact yeast protein, preparation, donor and substrate identity, product
    detection and controls.
  - Write only evidence-backed changes through native curation/history; regenerate,
    validate and save a successor scientific assessment.
limitations:
- The commercial baker’s-yeast and brewer’s-yeast samples have no reported strain,
  sequence or gene identifier. The 1983 gel provides apparent homogeneity, and the
  1990 brewer’s-yeast preparation contains several kinase activities.
- The 1983 kinetic comparison was spectrophotometric, and the 1990 brewer’s-yeast
  assay followed coupled ADP formation. Direct chromatographic identification of CDP
  in those two ATP/CMP assays remains unverified.
- The 1990 SOC8 panel has no quantified CMP detection limit. Full matched methods
  for the 1992 and 1993 enzyme studies, native S288C ATP/CMP flux and the independent
  GTP-specific cytidine kinase remain unresolved.
- The hydrolysis and UMP inhibition measurements are cell-free. The two historical
  baker’s yeast preparations lack gene assignments. The uracil concentration in Table
  II of Natalini et al. disagrees with the stated assay quantities.
- The 2002 inhibition methods and results are inconsistent about the strain. The measured
  ribothymidine inhibition constants differ across preparations. The sugar inhibitor
  retains generic ribose identity. The comparison with glucose 6-phosphate lacks a
  specified stereoisomer and the analogue screen is outside the endogenous pathway.
- The two early kinase reports were assessed from indexed abstracts. The 2003 localization
  study was assessed from indexed publisher text and legends without the original
  figure images. The uridine kinetic correction was inspected as PMC text.
- The 1991 sequence paper gives a predicted mass of 24,949 Da. The two archived translations
  agree with the 204-residue P15700 sequence, for which UniProt reports 22,933 Da.
  That agreement cannot identify the commercial preparations. The 2006 report gives
  conflicting strain numbers and a conflicting insert description.
- The 2026 comparison used GTP with CMP and ATP with UMP. The supplement and reaction
  metadata disagree on pH. The metadata combine both donors in one field. The HPLC
  blocks provide no GDP or ADP measurement and no numerical upper bound for the undetected
  diphosphates.
- The 1999 CDD1 text and Fig. 4 differ in plasmid notation. The reported 143-residue
  translation is one residue longer than the reviewed sequence. The 1R5T structural
  assembly is tetrameric despite a dimer annotation. The primary activity and assembly
  comparisons used the PMC text and figure captions.
- The 2024 Urh1 report gives discordant masses. The structure has Ser259 where Q04179
  has Leu. Tris occupies the crystal site and may contribute to differences between
  assays. The paper omits a substrate-specific extinction change for cytidine. The
  metal in 8RIH does not establish native occupancy.
- A protease protection experiment and mitochondrial fractionation support a Ynk1
  intermembrane pool. The newer classification groups that space with inner membrane.
  The GFP atlas concerns tagged proteins. It cannot assign compartment-specific catalytic
  flux. The crystal hexamer and the older solution estimates concern different preparations.
- The uptake experiment does not identify a coupled ion ratio or follow the intracellular
  cytidine pool into individual branches. Each proposed transfer from entry is a prediction.
  Uracil induction and inhibition by UMP concern different preparations and readouts.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261218T044944Z-yeast-pyrimidine-hydrolysis-and-feedback
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The nucleotide donor and measured product distinguish the ATP assay of cytidine,
  the SOC8 experiment and the separate coupled assay with CMP and GTP.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
