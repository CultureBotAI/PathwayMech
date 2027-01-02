# What can uridine recovery and nucleotide balances establish in yeast pyrimidine salvage?

- Review: 20270101T174654Z-yeast-salvage-balance
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2027-01-01T17:46:25.824132Z
- Finished UTC: 2027-01-01T17:46:54.419941Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

Hydrolysis of either 3′-UMP or 5′-UMP releases uridine. Rephosphorylation with GTP would return 5′-UMP in both cases, provided the same uridine pool is accessible. Recycling GDP with ATP can obscure the first phosphate donor. The catalyst for GTP-dependent cytidine phosphorylation and the ATP-dependent activity of Ura6 on CMP remain unresolved.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: The full yeast pyrimidine salvage record, eight exact protein mappings, thirteen Rhea reactions, both detailed mechanisms, the diagram and the two disputed kinase assignments. The comparison separates the 3′ and 5′ forms of UMP and distinguishes assays on uridine from assays on cytidine.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base f49e2f8d68d925c201aea6ca034e3e42b796c617.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| gomodel:YeastPathways_YEAST-RNT-SALV | data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml | maintained | salvage pathways of pyrimidine ribonucleotides |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Rendered all 330 records. |
| just sssom-export | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | All source mappings agree with the earlier export. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/m5-shuttle-salvage-balance-0101/kgx | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | The independently exported 21,066 edges and 6,870 nodes match the page downloads. |
| just lint | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Ruff checks passed. |
| just validate-strict | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | The closed schema validated 330 records. |
| just check-identifiers | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | All identifier and label policies passed for 330 records. |
| just validate-history | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | History checks passed for all record events. |
| just check-pages | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | All 330 records agree with the generated pages. |
| just validate | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | Project validation passed for all 330 records. |
| just test | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | 8527 passed, 3 skipped, 22 warnings. |
| git diff --check | passed | True | gomodel:YeastPathways_YEAST-RNT-SALV | The curation commit passed whitespace checks. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: gomodel:YeastPathways_YEAST-RNT-SALV.

The graph has 66 participants, 28 reactions, 309 edges including 74 predictions, 181 references and eight exact protein mappings. Two detailed mechanisms contain 17 more links.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: gomodel:YeastPathways_YEAST-RNT-SALV.

The uridine comparison explicitly tested ATP and GTP. The cytidine observation omitted the donor. The intracellular nucleotide and nucleoside measurements during nitrogen starvation cannot establish what fraction of the released uridine was phosphorylated again.

Starting at 5′-UMP, the two proposed steps would consume water and GTP and release phosphate, GDP and a proton, with no net UMP synthesis. Starting at 3′-UMP adds consumption of one 3′-UMP and production of one 5′-UMP to that balance. Phosphate is released and a different phosphate is supplied. The two steps do not describe a direct relocation of the original phosphate. In a separate route, one Ura6 turnover with ATP could instead consume the newly made 5′-UMP and yield UDP.

### Reassessment of previous findings and remaining evidence gaps

completeness: concern. Targets: gomodel:YeastPathways_YEAST-RNT-SALV.

A net expenditure of ATP can arise by recycling GDP after GTP donation. The same products therefore leave the immediate donor and the identity of the catalyst uncertain. The conflicting Ura6 results still require enzyme-specific evidence.

### Native and generated graph agreement

representation: supported. Targets: gomodel:YeastPathways_YEAST-RNT-SALV.

All 309 links and the additional 17 links resolve. Seventeen coefficients and two descriptions changed in the edge export. The nodes, detailed reactions and eight mappings are unchanged.

## Findings

### gtp-cytidine-catalyst: GTP-dependent cytidine kinase has no validated catalyst

major / open / confirmed; issue key: pyrimidine-salvage-20261212-gtp-cytidine-catalyst.

YeastCyc and GO-CAM fact 24 assign the GTP-dependent cytidine reaction to Urk1. The yeast extract experiment supplied ATP. The inferred yeast Reactome event also pairs cytidine with ATP. The GTP-dependent cytidine experiment used E. coli uridine kinase.

Disposition: The explicit GTP comparison concerned uridine. The cytidine observation lacks a named donor. Coupling the proposed GTP reaction to GDP phosphorylation reproduces the ATP balance, so the net products cannot identify the catalyst.

### ura6-cmp-specificity: ATP-dependent CMP phosphorylation by molecularly identified native yeast Ura6 remains disputed

major / open / confirmed; issue key: pyrimidine-salvage-20261212-ura6-cmp-specificity.

The commercial yeast fraction accepted CMP with ATP, but its protein identity remains uncertain. The older specificity reports disagree. The coupled GTP assays cannot establish ATP-dependent phosphorylation of CMP by Ura6. Multiple inferred Reactome entries refer to the same yeast accession.

Disposition: The direct UMP reaction has a different substrate. Coupling GTP-dependent CMP phosphorylation to GDP phosphorylation can give the same products as ATP-dependent CMP phosphorylation. The conflicting direct substrate reports remain unresolved.

## Recommended Actions And Acceptance Checks

### resolve-gtp-cytidine-catalyst

Look for a measurement linking yeast Urk1 to CMP formation from cytidine with GTP, or an authoritative correction to the yeast pathway assignment. Keep heterologous uridine kinase results separate.

- Verify exact yeast protein, preparation, donor and substrate identity, product detection and controls.
- Write only evidence-backed changes through native curation/history; regenerate, validate and save a successor scientific assessment.

### resolve-ura6-cmp-specificity

Compare the original 1992 and 1993 assay conditions if available. Seek ATP-dependent CDP formation from ribo-CMP by identified yeast Ura6 or a quantitative bound on the rate, with separate identification of the donor and products.

- Verify exact yeast protein, preparation, donor and substrate identity, product detection and controls.
- Write only evidence-backed changes through native curation/history; regenerate, validate and save a successor scientific assessment.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml; All participants, activities, evidence, endpoint qualifiers, predictions and source mappings in the maintained record. | supports | The graph has 66 participants, 28 reactions, 309 edges including 74 predictions, 181 references and eight exact protein mappings. Two detailed mechanisms contain 17 more links. |
| predecessor | reviews/structured/20270101T123742Z-yeast-ura8-salvage/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | The preceding review separated Ura8 synthesis of CTP from the two uncertain kinase assignments. It retained both findings. |
| projection | pages/records/gomodel_YeastPathways_YEAST-RNT-SALV.html; Rendered pathway, all 309 links and both detailed networks, browse page, map, index, downloads and mapping export. | supports | All 309 links and the additional 17 links resolve. Seventeen coefficients and two descriptions changed in the edge export. The nodes, detailed reactions and eight mappings are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/yeast-shuttle-salvage-balance-0101-application.json; Two-record application report, record and history hashes, description and mechanistic edge changes for gomodel:YeastPathways_YEAST-RNT-SALV. | supports | The two-record application includes seventeen unit coefficients in this record. The graph now gives 104 coefficients. It preserves 2,551 direct, 238 endpoint and 144 detailed evidence entries. |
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
| entry-ura6 | SGD:S000001507; YeastCyc YKL024C-MONOMER, URA6 header and synonym, Reactions and Pathways. Follow the link to RXN-11832. | supports | YeastCyc identifies SOC8 as URA6. It lists ATP with UMP in the forward direction and ATP with CMP in a reversible reaction. The two entries describe different acceptors. The listing does not resolve the conflicting CMP measurements. |
| entry-ura6-import | gomodel:YeastPathways_YEAST-RNT-SALV; #/facts/46, #/individuals/38/annotations and /type, #/individuals/46/type and #/individuals/84/annotations. | supports | RO:0002333 links RXN-11832 to SGD:S000001507. The activity label pairs CMP with ATP. Its imported GO:0004127 type is marked obsolete in the model. The donor and ribonucleotide here follow the reaction label and chemical roles. The assignment to Ura6 remains a prediction. |
| entry-urk1-import | gomodel:YeastPathways_YEAST-RNT-SALV; #/facts/24, #/individuals/37/annotations and /type, #/individuals/49/type and #/individuals/78/annotations. | supports | RO:0002333 links CYTIDINEKIN-RXN to SGD:S000005295. The activity label specifies cytidine with GTP despite its uridine kinase type. The model records conversion of an SGD pathway. The assignment to Urk1 remains a prediction. |
| entry-urk1 | SGD:S000005295; YeastCyc YNR012W, URK1 gene and enzyme header, Reactions, CYTIDINEKIN-RXN and Pathways, YEAST-RNT-SALV. | supports | The URK1 page lists GTP with cytidine and links this reaction to the ribonucleotide salvage pathway. Its ATP-dependent cytidine analog is the deoxyribonucleoside. The page lists uridine with ATP and with GTP separately. Those entries cannot identify the donor used with cytidine in yeast. |
| entry-fui1 | UniProtKB:P38196; #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/20, #/sequence / #/uniProtKBCrossReferences/33, #/uniProtKBCrossReferences/34, #/uniProtKBCrossReferences/36, #/uniProtKBCrossReferences/39 | supports | The 639-residue FUI1 reference protein in S288C has locus YBL042C and the SGD cross-reference S000000138. The mapping identifies the yeast protein without assigning its exact sequence to other strains. SGD supplies direct-assay annotations for plasma membrane, uridine transporter activity and uridine transmembrane transport. All three cite PMID 16854981. A separate screen also assigns a vacuolar location. None of these annotations establishes exclusive localization. |
| entry-fui1-growth | PMID:9485596; Europe PMC MED 9485596, abstract, YBL042 disruption, allelism and growth comparison. / Europe PMC MED 9485596, abstract, penultimate sentence on FUI1 dosage and FUR4. | supports | Wagner and colleagues report that the disrupted YBL042 locus is allelic to FUI1. Neither the disruption strain nor the fui1 mutant could use uridine as the sole pyrimidine source. This phenotype connects Fui1 to salvage without identifying the intracellular route. The authors distinguish suppression of a uracil transport phenotype by increased FUI1 dosage from transport of uracil by Fui1. They also report a contribution of Fur4 to uridine transport. The abstract gives no rate or ion ratio for that contribution. |
| entry-fui1-uptake | PMID:10827169; Europe PMC MED 10827169, abstract, radiolabeled uridine influx in yeast, gene disruption and expression comparisons. / Europe PMC MED 10827169, abstract, uridine affinity and comparison with Fun26. | supports | Disrupting FUI1 abolished uridine influx in the tested yeast and expression of its cDNA restored uptake. FUN26 disruption and expression did not give the corresponding effects. The authors attribute cell-surface uridine entry to Fui1. The reported uridine Km for Fui1 was 22 ± 3 µM. The separate oocyte experiment in this article tested Fun26. The authors found tagged Fun26 mainly on intracellular membranes. They did not measure the downstream fate of imported uridine. |
| entry-fui1-coupling | PMID:16854981; Europe PMC MED 16854981, abstract, Fui1 uptake in yeast lacking both endogenous permeases. / Europe PMC MED 16854981, abstract, electrophysiological comparison in Xenopus oocytes. | supports | In yeast lacking both FUR4 and FUI1, production of Fui1 supported uridine uptake. Uptake increased at acidic pH and was sensitive to a protonophore. These observations support proton dependence in yeast without determining the coupling ratio. Electrophysiology on recombinant yeast Fui1 in Xenopus oocytes showed cotransport of one proton per uridine. The reported ratio applies to this expression system. The yeast comparison used an uptake assay. |
| entry-uridine-function | GO:0015394; QuickGO JSON, #/results/0/id, /name, /aspect, /definition/text and /isObsolete. | supports | The defined symport reaction moves uridine and a proton from outside to inside. The equation has one of each species on each side. It specifies neither the transporter nor the organism. |
| entry-uridine-transport | GO:0015862; QuickGO JSON, #/results/0/id, /name, /aspect, /definition/text and /isObsolete. | supports | This process covers directed movement of uridine across a lipid bilayer. The direction of entry follows the uptake experiment. |
| entry-fcy2-sequences | UniProtKB:P17064; #/references/0/citation, #/references/0/referenceComments, #/uniProtKBCrossReferences/0, #/features/21, #/features/22 | supports | The reviewed entry links PMID 2191181 to FL100. The X51751 translation CAA36040.1 has two flagged differences from S288C, Met in place of Val192 and Gly in place of Ala261. These annotations cannot identify the exact construct in every uptake study. |
| entry-fcy2-deposit | NCBIProtein:CAA36040.1; ENA X51751.1, ID and DT lines, RX publication link, source strain, CDS 201..1802, protein_id and translation. | supports | The FL100 record links PMID 2191181 to CAA36040.1. Its 533-residue translation has Met192 and Gly261. These account for both differences with P17064. The earlier sequence provides context for the Met192 numbering in the 1992 comparison. |
| entry-fcy2-length | PMID:2191181; Europe PMC MED 2191181, abstract, opening and closing sentences on the sequenced segment and genetic map. | supports | The authors deduce a protein of 533 residues from the cloned segment and place FCY2 on chromosome V. Their membrane fold is a proposal. The abstract does not identify the residues of the later uptake constructs. |
| entry-fcy2-uptake | PMID:6387700; Schmidt et al. (1984), PMC391906, p. 6277 Table 1, FL100, vector and pAB rows. See p. 6278 for the complementation analysis. / PMC391906, p. 6278 Table 2, cytosine and hypoxanthine columns. Compare the last paragraph of p. 6279. | supports | The initial rate of cytosine uptake relative to FL100 was 0.013 for the deficient strain with vector and 3.4 with pAB. The authors linked the complementing fragment to FCY2 by genetic analysis. This comparison concerns uptake of the free base. The cytosine Km values for wild type and II 4–9 were 2.8 and 3.0 µM. Their maximal rates were 15 and 27 amol per cell per minute. The hypoxanthine values of 10 and 31 fit the discussion’s threefold comparison more closely. The rates are substrate specific. |
| entry-fcy2-bands | PMID:6387700; PMC391906, p. 6278 Figure 2 and legend, p. 6279 Results and p. 6280 first full paragraph on specificity. | supports | The authors assign a 120 kDa photoaffinity signal in the plasma membrane to the transport system. They report protection by cytosine and other substrates. The displayed competitors in Fig. 2 are adenine, uracil and ATP. This signal does not identify the later antibody bands. |
| entry-cytosine-variant | PMID:1483463; Brèthes et al. (1992), p. 786, Strains, Activity measurements and Fig. 1A–B, open squares. Page 787, first Results paragraph. / Brèthes et al., p. 785 summary, p. 786 Strains and pp. 787–788, pAB25 comparison. Compare Figs. 1A and 3A, open squares. | supports | The authors measured initial uptake of labeled cytosine by intact yeast carrying FCY2 on pAB4. Its apparent transport constant increased over the pH range and the maximal rate peaked near pH 5. These measurements concern the amplified wild-type allele. The two NC233-10B derivatives carry FCY2 on pAB4 or fcy2-21 on pAB25. Both transport cytosine. The variant has a higher apparent transport constant. The authors describe multiple substitutions. The comparison cannot attribute the difference to one residue. |
| entry-cytosine-binding | PMID:1483463; Brèthes et al., p. 787, Table 1, cytosine row and Fig. 2. Page 788, Fig. 4 legend. / Brèthes et al., p. 788 Discussion, paragraph above Eq. 1, and p. 789 Scheme 1 and Fig. 5. | supports | Plasma membranes from pAB4 cells bound cytosine. Table 1 gives half-saturation at 4.38 ± 0.73 µM at pH 4.5 and 13.2 ± 3.7 µM at pH 6.0. The pH 5.0 cell is undetermined. The pAB25 value in Fig. 4 is for the variant. These binding measurements are distinct from uptake. The authors discuss proton coupling. The one-to-one assumption used for the binding model concerns hypoxanthine. The cytosine uptake curves do not measure the number of protons accompanying that base. |
| entry-cytosine-proton | PMID:1293884; Hopkins et al. (1992), Europe PMC MED 1293884, abstract, opening sentence and interpretation of cytosine accumulation. | supports | In ATP-depleted cells of NC233-10b carrying pII4-9, the authors measured about one proton equivalent per cytosine at pH 5–6. They interpreted uptake of this base as close to unit symport. This is an estimate for the overexpressed permease in that preparation. |
| entry-vesicles | PMID:9360962; Pinson et al. (1997), pp. 28919–28920, strains, hybrid vesicles and Fig. 2, circles versus crosses. / Pinson et al. (1997), pp. 28921–28923, Fig. 6A–C, Table I and Discussion on stoichiometry and alternative mechanisms. | supports | The authors combined yeast plasma membrane fractions with liposomes containing bovine heart cytochrome c oxidase. Energized vesicles from NC233-10B[pAB4] with multicopy FCY2 accumulated labeled cytosine. The permease-null NC233-10B[pJDB] control stayed near background. With the pH gradient abolished, the vesicles failed to accumulate cytosine even when a potential remained. Accumulation persisted with the pH gradient alone. The data fit one proton per cytosine but could not resolve the ratio accurately. Replacing potassium with sodium preserved uptake. |
| entry-cytosine-function | GO:0015209; QuickGO JSON, #/results/0/id, /name, /aspect, /definition/text and /isObsolete. | supports | The defined molecular activity transfers cytosine across a membrane. This term concerns the free base and does not specify a proton ratio. |
| entry-cytosine-process | GO:0015856; QuickGO JSON, #/results/0/id, /name, /aspect, /definition/text and /isObsolete. | supports | The process covers movement of cytosine into, out of or within cells. The uptake assays identify inward transport here. |
| entry-fur4 | UniProtKB:P05316; #/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/21, #/sequence / #/uniProtKBCrossReferences/35, #/uniProtKBCrossReferences/36, #/uniProtKBCrossReferences/37, #/uniProtKBCrossReferences/39, #/uniProtKBCrossReferences/40 | supports | The 633-residue FUR4 reference protein in S288C has locus YBR021W and the SGD cross-reference S000000225. The mapping identifies the yeast protein without assigning its exact sequence to other strains. The plasma membrane, cation symport and uracil transport annotations refer to the same primary study, PMID 8948441. The uracil import annotation uses phylogenetic evidence. A separate screen places Fur4 in the fungal vacuole as well. |
| entry-fur4-sequence | UniProtKB:P05316; #/references/0, #/uniProtKBCrossReferences/2, #/features/13, #/features/14, #/features/15, #/sequence/value | supports | UniProt links the FL100 study to X06830 and flags differences from CAA29986.1. The S288C residues Met217, Lys229 and Gly320 correspond to Ile, Arg and Arg in the earlier translation. S288C has Lys at position 272. |
| entry-fur4-deposit | NCBIProtein:CAA29986.1; ENA X06830.1, ID and DT lines, RX publication link, source strain, CDS 241..2142, protein_id and translation. | supports | The FL100 record links PMID 3276521 to CAA29986.1. This 633-residue translation contains Ile217, Arg229 and Arg320. It agrees with P05316 at Lys272. These comparisons do not establish the complete sequence of the protein assayed in 1995. |
| entry-uracil-function | GO:0015210; QuickGO JSON, #/results/0/id, /name, /aspect, /definition/text and /isObsolete. | supports | The molecular function transfers uracil across a membrane. The term itself does not impose an ion ratio or identify the carrier. |
| entry-uracil-transport | GO:1903791; QuickGO JSON, #/results/0/id, /name, /aspect, /definition/text and /isObsolete. | supports | This process covers movement of uracil across a membrane. The uptake experiments establish the inward direction of the activity here. |
| entry-fur4-clone | PMID:6290876; Chevallier (1982), PMC369885, p. 978 Table 1 and uracil assay, p. 980 Table 2 and footnotes. Compare p. 981 Table 3. | supports | NC100-7A carries fur4-6. It gave no measurable uracil uptake. TR1 and TR26 gave 11.4 and 11.8 times the uptake of GRF18 Δura2. Relative cytosine uptake was 0.93 and 0.92 against that same reference. The deficient recipient had a different growth supplement for the cytosine assay. |
| entry-fur4-deletion | PMID:3276521; Jund et al. (1988), p. 418 Table 1 and uptake assay, p. 419 Results, Figs. 1–2 and Table 2. | supports | The internal deletion strain EW3-1B had no detectable uracil transport. The cloned intact gene on a multicopy plasmid gave high activity relative to FL100. Loss of activity depended on the deletion. The altered C terminus in Δ4 retained transport at a lower maximum rate. |
| entry-fur4-membrane | PMID:8948441; Urban-Grimal et al. (1995), PMC1136801, p. 848 strains and membrane preparation, p. 849 Fig. 2, lanes 7–8 and Results. | supports | In the NC122-sp6 deletion background, plasma membrane fractions contained comparable permease signals for cloned FUR4 and K272E relative to the membrane ATPase control. Gross failure to reach this fraction does not explain the variant’s low uptake. |
| entry-fur4-kinetics | PMID:8948441; PMC1136801, p. 848 uptake methods, p. 849 Fig. 3 and p. 850 Table 1, transport columns and accompanying text. / PMC1136801, pp. 848 and 850, membrane binding assay and Table 1, binding columns. See discussion on p. 851. | supports | For initial uracil uptake the apparent Km values were 2.5 ± 0.3 µM for the wild type and 162 ± 72 µM for K272E. The variant also had a lower maximal rate. Subtraction of residual vector-control uptake particularly affects the estimate for the variant. Equilibrium uracil binding to isolated plasma membranes gave dissociation constants of 0.74 ± 0.04 and 50.3 ± 10.3 µM for wild type and K272E. These are distinct from uptake Km values. The comparison cannot separate a direct contribution to binding from a conformational effect. |
| entry-uracil-coupling | PMID:9806893; Eddy and Hopkins (1998), Europe PMC MED 9806893, abstract, ATP depletion, plateau and comparison with the basal rate. / Europe PMC MED 9806893, abstract, relation between average rates over increasing intervals. | supports | The authors compared uracil and proton uptake in ATP-depleted yeast overproducing the carrier. The strain could not metabolize uracil. They estimated that proton symport accounted for more than 87% of uracil flux. This experiment does not trace synthesis of UMP. From the relation between mean rates of proton and uracil uptake, Eddy and Hopkins estimated approximately three protons per uracil at pH 4.2 and close to two at pH 6.5. The estimates apply to the overproducing strain and the indicated conditions. |
| entry-uracil-ratio | PMID:9806893; Europe PMC MED 9806893, abstract, basal proton uptake, early rates and final comparison with metabolizing cells. | supports | At pH 4.2 and 4.8 the background proton flux precluded a unique ratio from the initial phase. The authors distinguish the depleted preparation from cells with active energy metabolism. The reported mean ratios do not define a fixed coefficient. |
| entry-uracil-feedback | PMID:10074071; PMC93577, Table 1 and Results on rapid inactivation, Fig. 6 and legend, 27038a with p195gF. / PMC93577, end of Results on inhibition following Fig. 6. Discussion, paragraph on underphosphorylation and the allosteric hypothesis. | supports | After shutoff of GAL10-driven expression in the npi1 background, exposure to uracil rapidly depressed subsequent tracer uptake even after washing. After uracil removal, activity rose from roughly one quarter of the initial value to about two thirds by the final point. Unexposed controls retained nearly full activity. The authors could not demonstrate comparable rapid inhibition by uracil in FL200 with only the chromosomal permease. They propose binding at an intracellular site. The assay measured transport activity and does not establish that binding mechanism. |
| entry-fur4-turnover | PMID:10074071; PMC93577, Table 1, results and legend for Fig. 4, 23344C and the fur1 deletion derivative with p195gF. | supports | At 90 minutes after expression shutoff, the permease signal with uracil was weaker than without uracil in both the parental and fur1 deletion backgrounds. This result separates the turnover response from the conversion of uracil into UMP by Fur1. It is a protein abundance measurement. |
| entry-sgd-gtp | https://pathway.yeastgenome.org/YEAST/NEW-IMAGE?object=CYTIDINEKIN-RXN&amp;type=REACTION; YeastCyc, CYTIDINEKIN-RXN, Enzymes and Genes, equation notice, Enzyme Commission Summary and References. | supports | The reaction associates URK1 with EC 2.7.1.213 but explicitly flags an equation difference. The cited enzyme summary concerns an archaeon. This page identifies the annotation and does not validate GTP use by yeast Urk1. |
| entry-sgd-cmp | https://pathway.yeastgenome.org/YEAST/NEW-IMAGE?object=RXN-11832&amp;type=REACTION; YeastCyc, RXN-11832, Enzymes and Genes, EC entries and References. | supports | The entry names URA6 and groups EC 2.7.4.14 with EC 2.7.4.25. The nonyeast references on that reaction do not resolve the ribonucleotide specificity of yeast Ura6. |
| entry-sgd-pathway | https://pathway.yeastgenome.org/YEAST/NEW-IMAGE?object=YEAST-RNT-SALV&amp;type=PATHWAY; YeastCyc, YEAST-RNT-SALV, Summary, paragraph on imported pyrimidines. | supports | The SGD pathway description identifies Fur4 for uracil, Fcy2 for cytosine and Fui1 for uridine. Its references include the 1982 and 1988 Fur4 papers, the 1984 and 1990 Fcy2 studies and the 1998 Fui1 report. Each relationship was checked against the corresponding publication or abstract. |
| entry-cytosine-abstract | https://europepmc.org/article/MED/1483463; Europe PMC MED 1483463, abstract, pAB4 and pAB25 transport and equilibrium binding comparison. | supports | For each of the three bases the variant has a higher apparent transport constant. The equilibrium model fits hypoxanthine. It cannot give an independent ion ratio for cytosine. |
| entry-vesicle-abstract | https://europepmc.org/article/MED/9360962; Europe PMC MED 9360962, abstract, hybrid vesicles and ion comparisons. | supports | The abstract distinguishes the effect of the pH gradient on accumulation from the effect of internal pH on rate. It gives no exact proton coefficient. The null control and the limitations on the estimate were checked in the full article. |
| entry-panel-4 | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/fff7/93577/dfd39f7767f2/jb0691330004.jpg; PMC93577, original Fig. 4 and corresponding legend in PMID 10074071. | supports | The uracil exposure lanes show weaker permease signals at the final point in both backgrounds. The experiment tracks turnover in 23344C and a derivative lacking FUR1. It is distinct from the uptake experiment in 27038a. |
| entry-panel-6 | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/fff7/93577/9481f9b3a67b/jb0691330006.jpg; PMC93577, original Fig. 6 and corresponding legend in PMID 10074071. | supports | The exposed series drops to about one quarter of its initial uptake. Recovery after removal of uracil is partial. The control remains high. This transport change in npi1 cells does not demonstrate an allosteric binding site. |
| salvage-kinase-fur1-recovery | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (B) Cytosolic pool estimates, row 507, A–G and M. Compare (A) Protein copy numbers, row 473, A–C. | supports | Fur1 (P18562, YHR128W) has mean cytosolic recovery 0.9433 with standard deviation 0.0038 over six maps. The remaining fraction is 0.0567. The estimate describes the protein group. |
| salvage-kinase-design | PMID:41330938; Results, Establishment of the DOMs spatial proteomics approach, Figure 1a–c. Methods, Yeast strains and Cytosolic pool analysis. | supports | The six steady-state maps represent three biological replicates of unperturbed W303-derived yeast with two technical replicates each. The cytosolic estimate uses intensities weighted by protein recovery in each of seven fractions. Proteins released during fractionation can enter the supernatant. |
| salvage-kinase-fur1-marker | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (C) SVM predictions, row 3, A–F and (D) SVMs vs reference database, row 3, A–H. Supplementary Data 2, (B) Compartment markers, row 105, A–D. | supports | The reference assigns Fur1 to the cytosol. The classifier assigns the protein to the cytosol with very high confidence. The same protein served as a training marker. Agreement gives limited independent support. |
| salvage-kinase-classification | PMID:41330938; Methods, Organellar mapping data analysis in DOM-ABC, SVM compartment classification, Cytosolic pool analysis and Comparison of SVM localization predictions with reference database. | supports | The classifier used profiles across the six organelle fractions. The cytosolic fraction was excluded. A protein with an organelle assignment and more than 30% cytosolic recovery was considered potentially dual in distribution. The classifier score is not a fraction of the cellular protein. |
| salvage-kinase-fur1-cutoff | DOI:10.1016/j.cbpa.2018.10.026; Supplementary data 3, Cytosol, A665–E665. Cutoff at D119–E119. See the legend on Vacuole, A1. | supports | The FUR1 row (P18562) has an unfiltered cytosol score of 0.2504 against a cutoff of 0.6974. The score falls below the cutoff. The unfiltered label is not an assignment. |
| salvage-kinase-earlier | PMID:30503867; Paragraph par0180 and Figure 2. Supplementary data 1–4. | supports | The classifier used 2,846 common protein groups from four experiments, including two with a nuclear preparation. The unfiltered output and the assignments retained after applying compartment cutoffs are distinct. |
| salvage-kinase-ura6-recovery | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (B) Cytosolic pool estimates, row 440, A–G and M. Compare (A) Protein copy numbers, row 409, A–C. | supports | Ura6 (P15700, YKL024C) has mean cytosolic recovery 0.9240 with standard deviation 0.0079 over six maps. The remaining fraction is 0.0760. The estimate describes the protein group. |
| salvage-kinase-ura6-marker | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (C) SVM predictions, row 35, A–F and (D) SVMs vs reference database, row 32, A–H. Supplementary Data 2, (B) Compartment markers, row 93, A–D. | supports | The reference assigns Ura6 to the cytosol. The classifier assigns the protein to the cytosol with very high confidence. The same protein served as a training marker. Agreement gives limited independent support. |
| salvage-kinase-ura6-cutoff | DOI:10.1016/j.cbpa.2018.10.026; Supplementary data 3, Cytosol, A691–E691. Cutoff at D119–E119. See the legend on Vacuole, A1. | supports | The URA6 row (P15700) has an unfiltered cytosol score of 0.2469 against a cutoff of 0.6974. The score falls below the cutoff. The unfiltered label is not an assignment. |
| salvage-kinase-urh1-recovery | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (B) Cytosolic pool estimates, row 3425, A–G and M. Compare (A) Protein copy numbers, row 3104, A–C. | supports | Urh1 (Q04179, YDR400W) has mean cytosolic recovery 0.9661 with standard deviation 0.0145 over six maps. The remaining fraction is 0.0339. The estimate describes the protein group. |
| salvage-kinase-urh1-cutoff | DOI:10.1016/j.cbpa.2018.10.026; Supplementary data 3, Cytosol, A527–E527. Cutoff at D119–E119. See the legend on Vacuole, A1. | supports | The URH1 row (Q04179) has an unfiltered cytosol score of 0.2923 against a cutoff of 0.6974. The score falls below the cutoff. The unfiltered label is not an assignment. |
| salvage-kinase-urk1-recovery | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (B) Cytosolic pool estimates, row 848, A–G and M. Compare (A) Protein copy numbers, row 787, A–C. | supports | Urk1 (P27515, YNR012W) has mean cytosolic recovery 0.9438 with standard deviation 0.0112 over six maps. The remaining fraction is 0.0562. The estimate describes the protein group. |
| salvage-kinase-urk1-cutoff | DOI:10.1016/j.cbpa.2018.10.026; Supplementary data 3, Cytosol, A254–E254. Cutoff at D119–E119. See the legend on Vacuole, A1. | supports | The URK1 row (P27515) has an unfiltered cytosol score of 0.5272 against a cutoff of 0.6974. The score falls below the cutoff. The unfiltered label is not an assignment. |
| salvage-kinase-udp-assay | DOI:10.1271/bbb1961.47.19; Page 20, Table I, footnotes a and b. Page 22, Figure 4, ordinate and legend. | supports | The purification assay used UMP and ATP with activity defined by UDP formation. The competition plots use reciprocal velocity of UDP production against reciprocal UMP concentration. The authors measured UDP by chromatography in this comparison. |
| salvage-kinase-comparison | DOI:10.1271/bbb1961.47.19; Pages 21–22, Substrate specificity, Table II footnotes a–b and Figure 4. Pages 23–24, Discussion. | supports | CMP was an acceptor in the ATP series and competed with UMP in the UDP assay. The authors proposed a shared kinase in their preparation. The separate test of GTP as donor used UMP as acceptor. The table does not cross all donors with all acceptors. |
| salvage-kinase-preparation | DOI:10.1271/bbb1961.47.19; Page 19, Materials and Methods. Pages 20–21, Table I, Figure 1 and Figure 2. Pages 23–24, Discussion. | supports | The commercial baker’s yeast preparation showed one prominent electrophoretic band and had an estimated mass of 26 kDa by gel filtration. The authors inferred a single pyrimidine kinase. These observations do not identify its gene or establish identity with SOC8. |
| salvage-kinase-inhibition | DOI:10.1271/bbb1961.47.19; Page 22, Figure 4, left panel labeled CMP and the paragraph above Table II. | supports | The lines become steeper with increasing CMP and approach a common vertical intercept. The authors describe competitive inhibition of UMP phosphorylation. The CMP panel is distinct from the panels for the deoxynucleotides. |
| salvage-kinase-cdd1-recovery | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (B) Cytosolic pool estimates, row 3704, A–G and M. Compare (A) Protein copy numbers, row 3346, A–C. | supports | Cdd1 (Q06549, YLR245C) has mean cytosolic recovery 0.9968 with standard deviation 0.0055 over six maps. The remaining fraction is 0.0032. The estimate describes the protein group. |
| salvage-kinase-fcy1-recovery | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (B) Cytosolic pool estimates, row 4062, A–G and M. Compare (A) Protein copy numbers, row 3654, A–C. | supports | Fcy1 (Q12178, YPR062W) has mean cytosolic recovery 0.9502 with standard deviation 0.0069 over six maps. The remaining fraction is 0.0498. The estimate describes the protein group. |
| salvage-kinase-fcy1-marker | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (C) SVM predictions, row 246, A–F and (D) SVMs vs reference database, row 207, A–H. Supplementary Data 2, (B) Compartment markers, row 350, A–D. | supports | The reference assigns Fcy1 to the cytosol. The classifier assigns the protein to the cytosol with very high confidence. The same protein served as a training marker. Agreement gives limited independent support. |
| salvage-kinase-fcy1-cutoff | DOI:10.1016/j.cbpa.2018.10.026; Supplementary data 3, Cytosol, A776–E776. Cutoff at D119–E119. See the legend on Vacuole, A1. | supports | The FCY1 row (Q12178) has an unfiltered cytosol score of 0.2371 against a cutoff of 0.6974. The score falls below the cutoff. The unfiltered label is not an assignment. |
| salvage-kinase-ynk1-recovery | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (B) Cytosolic pool estimates, row 1349, A–G and M. Compare (A) Protein copy numbers, row 1253, A–C. | supports | Ynk1 (P36010, YKL067W) has mean cytosolic recovery 0.9332 with standard deviation 0.0073 over six maps. The remaining fraction is 0.0668. The estimate describes the protein group. |
| salvage-kinase-ynk1-marker | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (C) SVM predictions, row 322, A–F and (D) SVMs vs reference database, row 328, A–H. Supplementary Data 2, (B) Compartment markers, row 175, A–D. | supports | The reference assigns Ynk1 to the cytosol. The classifier assigns the protein to the cytosol with high confidence. The same protein served as a training marker. Agreement gives limited independent support. |
| salvage-kinase-ynk1-cutoff | DOI:10.1016/j.cbpa.2018.10.026; Supplementary data 3, Cytosol, A103–E103. Cutoff at D119–E119. See the legend on Vacuole, A1. | supports | The YNK1 row (P36010) has an unfiltered cytosol score of 0.7168 against a cutoff of 0.6974. The score passes the cutoff and supports the cytosolic assignment. |
| salvage-kinase-ynk1-soluble | DOI:10.1038/s41467-017-00359-0; Supplementary Data 5, YNK1 row 952, A–M and N–Q. Compare Supplementary Data 2, row 58. | supports | YKL067W has mean supernatant to pellet ratios of 11.4742 after sonication and 11.8367 after carbonate treatment. The soluble score is 0.9754. The table marks the soluble class in G and intermembrane space in P. One of four carbonate ratios is below one. |
| salvage-kinase-matrix-rule | PMID:28819139; Results on protein classes and integration of submitochondrial localization, Figures 1–4. | supports | Mitochondrial fractionation and statistical classification distinguish soluble, peripheral and integral proteins. The integrated subcompartment assignment also uses other evidence. A soluble class alone cannot separate matrix from intermembrane space. |
| salvage-kinase-ynk1-literature | DOI:10.1038/s41467-026-72525-2; Supplementary Data 1, core set, A728–F728 and J728–M728. Compare the headings in rows 3–5. | supports | The YNK1 row names YKL067W and cites PMID 12472466 for intermembrane space. The final assignment is IS. Agreement with the earlier proteomics and the original study does not constitute a new protection assay. |
| salvage-kinase-core-list | PMID:42086547; Results, AP-MS profiling of mitochondrial proteins, opening paragraph and Figure 1b. | supports | The mitochondrial core set combines prior experimental localization evidence and predictions. Repeated labels should be traced to their underlying source. |
| salvage-kinase-ynk1-concordance | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (E) SVMs vs LOPIT, A72–F72. | supports | The comparison lists P36010 (Ynk1) as cytosolic in both classification studies. Neither assignment excludes a second location for a fraction of the protein. |
| salvage-kinase-fcy2-recovery | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (B) Cytosolic pool estimates, row 473, A–G and M. Compare (A) Protein copy numbers, row 441, A–C. | supports | Fcy2 (P17064, YER056C) has mean cytosolic recovery 0.0000 with standard deviation 0.0000 over six maps. The remaining fraction is 1.0000. Recovery outside the cytosol fraction does not resolve a particular membrane. |
| salvage-kinase-fcy2-profile | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (C) SVM predictions, row 850, A–F and (D) SVMs vs reference database, row 2214, A–H. | supports | The reference assigns Fcy2 to the plasma membrane. The classifier assigns the protein to the Golgi apparatus with high confidence. The assignment disagrees with the reference even after considering cytosolic recovery. It is a prediction from a fractionation profile. |
| salvage-kinase-fcy2-cutoff | DOI:10.1016/j.cbpa.2018.10.026; Supplementary data 3, Plasma membrane, A249–E249. Cutoff at D27–E27. See the legend on Vacuole, A1. | supports | The FCY2 row (P17064) has an unfiltered plasma membrane score of 0.3980 against a cutoff of 0.8418. The score falls below the cutoff. The unfiltered label is not an assignment. |
| salvage-kinase-fui1-recovery | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (B) Cytosolic pool estimates, row 1564, A–G and M. Compare (A) Protein copy numbers, row 1450, A–C. | supports | Fui1 (P38196, YBL042C) has mean cytosolic recovery 0.0000 with standard deviation 0.0000 over six maps. The remaining fraction is 1.0000. Recovery outside the cytosol fraction does not resolve a particular membrane. |
| salvage-kinase-fui1-marker | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (C) SVM predictions, row 2209, A–F and (D) SVMs vs reference database, row 2164, A–H. Supplementary Data 2, (B) Compartment markers, row 1602, A–D. | supports | The reference assigns Fui1 to the plasma membrane. The classifier assigns the protein to the plasma membrane with very high confidence. The same protein served as a training marker. Agreement gives limited independent support. |
| salvage-kinase-fui1-cutoff | DOI:10.1016/j.cbpa.2018.10.026; Supplementary data 3, Plasma membrane, A142–E142. Cutoff at D27–E27. See the legend on Vacuole, A1. | supports | The FUI1 row (P38196) has an unfiltered plasma membrane score of 0.5855 against a cutoff of 0.8418. The score falls below the cutoff. The unfiltered label is not an assignment. |
| salvage-kinase-fur4-recovery | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, (B) Cytosolic pool estimates, row 108, A–G and M. Compare Supplementary Data 2, (A) Reference database, row 4732, A–D. | supports | Fur4 (P05316, YBR021W) has mean cytosolic recovery 0.0000 with standard deviation 0.0000 over six maps. The remaining fraction is 1.0000. Recovery outside the cytosol fraction does not resolve a particular membrane. |
| salvage-kinase-fur4-coverage | PMID:41330938; Supplementary Data 14, Steady State Maps, ProteinGroups_Yeast_Steady_State_Maps.txt row 156. AnalysedDatasets_Yeast_Steady_State_Maps.json, 0/1 normalized data, key 95. | supports | P05316 has zero cytosol intensity entries in all six maps. Only map 5 has a complete normalized profile across the six organelle fractions. A zero signal does not establish quantitative exclusion from a compartment. |
| salvage-kinase-ratios | https://pmc-oa-opendata.s3.amazonaws.com/PMC5561175.1/41467_2017_359_MOESM4_ESM.xlsx; Supplementary Data 2, YKL067W row 58. Compare D–E with S, AF, AS, BF, BS, CF, CS and DF. | supports | The eight measurements reproduce both reported mean ratios for Ynk1. All four sonication ratios are above one. One carbonate ratio is 0.6531 while the other three exceed nine. The average does not imply uniform recovery. |
| salvage-kinase-training | https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM5_ESM.xlsx; Supplementary Data 2, (B) Compartment markers, rows 93, 105, 175, 350 and 1602. Reference database rows 4549 and 4561. | supports | The classifier used Ura6, Fur1, Ynk1 and Fcy1 as cytosol markers and Fui1 as a plasma membrane marker. Fcy2 has a plasma membrane reference but is absent from the marker list. |
| salvage-kinase-raw-assignments | https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM6_ESM.xlsx; Supplementary Data 3, MC split Q980, Q1135, Q2838 and Q4000. SVM predictions rows 322, 35 and 850. ReferenceMaps_normalized_data rows 1033, 343 and 367. | supports | Ynk1, Ura6 and Urk1 have high cytosolic recoveries. Fcy2 has zero reported cytosolic recovery and the highest score for Golgi at 0.9172. The steady-state map does not include an organelle classifier assignment for Urk1. |
| salvage-kinase-raw-maps | https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM17_ESM.zip; Supplementary Data 14, Steady State Maps, ProteinGroups_Yeast_Steady_State_Maps.txt rows 156, 522, 559, 595, 948, 1458, 1676, 3577, 3869 and 4241. Compare normalized data in AnalysedDatasets_Yeast_Steady_State_Maps.json. | supports | Each protein maps to a distinct majority accession. Normalization within the six organelle fractions reproduces 41 complete profiles. Urk1 has four such profiles, Fur4 has one, and Urh1 and Cdd1 have cytosolic estimates without complete organelle profiles. |
| salvage-kinase-bait | https://pmc-oa-opendata.s3.amazonaws.com/PMC13350749.1/41467_2026_72525_MOESM4_ESM.xlsx; Supplementary Data 2, A–C, row 478. Compare Supplementary Data 1, core set row 728, BC–BD. | supports | The bait list records one Ynk1 attempt and the core list marks success. These entries do not localize a specific kinase reaction or determine the proportion of Ynk1 in mitochondria. |
| salvage-kinase-comparison-list | https://pmc-oa-opendata.s3.amazonaws.com/PMC13350749.1/41467_2026_72525_MOESM9_ESM.xlsx; Supplementary Data 7, Final from previous sheet, A–J rows 356, 396, 400, 401, 3353, 4544 and 4547. | supports | The compiled list assigns Ynk1 to mitochondria and Ura6 and Urk1 to cytosol. It includes the plasma membrane for all three permeases. These summary labels do not establish exclusive localization or negate the conflicting evidence. |
| salvage-kinase-earlier-profiles | https://pmc-oa-opendata.s3.amazonaws.com/PMC6391909.1/mmc1.csv; Supplementary data 1, mmc1.csv, rows 333, 364, 386, 627, 988, 1139, 2318 and 2689. Compare the four blocks of ten fraction columns. | supports | The shared profiles include Ura6, Fcy2, Fur1, Urk1, Ynk1, Fui1, Urh1 and Fcy1. Detection across the four experiments does not ensure passage of the individual compartment cutoffs. |
| salvage-kinase-earlier-markers | https://pmc-oa-opendata.s3.amazonaws.com/PMC6391909.1/mmc2.xlsx; Supplementary data 2, Appendix 4.1. Marker list compared by systematic locus with Supplementary data 1. | supports | The eight salvage proteins with a profile in the earlier comparison do not occur in this training set. The later survey selected a different set of training proteins. |
| salvage-kinase-earlier-filter | https://pmc-oa-opendata.s3.amazonaws.com/PMC6391909.1/mmc4.xlsx; Supplementary data 4, Cytosol row 80, unknownInLOPITLocalisationInHuh rows 212, 760, 804, 1013, 1065 and 1615 and UnknownInLOPITnotHuh row 26. | supports | Only Ynk1 retains a location among the eight matched proteins. Ura6 and Urk1 are both unknown in the filtered comparison. Fcy2 and Fui1 likewise lack a retained plasma membrane assignment. |
| urk1-extract-comparison | PMID:10501935; Table 1, assay 3 on p. 132 and original Figure 7 on p. 135, cytidine lanes for IRC103-8C and IRC103-9C. | supports | The assay supplied ATP. The URK1 extract in the lower panel gives spots at the CMP and CDP positions by three minutes. The urk1-1 extract in the upper panel lacks those spots. This supports a role for Urk1 in entry to the nucleotide pool. The comparison does not identify the enzyme that added the second phosphate. |
| soc8-acceptor-comparison | PMID:2172245; Original Figure 5, diphosphate region in the CMP and UMP lanes and the flanking controls. | supports | The visible product in the UMP lane has no comparable spot in the CMP lane. The image provides no calibrated upper bound on activity with CMP. |
| cdp-cascade-identity | PMID:42177801; Sections 2.1–2.4, Figure 3a and legend and accompanying cytidine Results. | supports | The first enzyme in the cytidine series was bacterial P0A8F4. Yeast P15700 supplied the monophosphate kinase and bacterial P0A644 the acetate kinase. The legend specifies GTP for cytidine, pH 8.0 and 200 mM acetyl phosphate. The authors report about 94% conversion and a dilution-corrected CTP concentration near 91 mM. |
| cdp-donor-and-acceptor | DOI:10.1002/bit.70247; Figures S3a–b and S9d on pp. 9 and 15. Table S1, p. 20. Table S3, 100 mM cytidine row. | supports | The CMP characterization uses GTP and follows CTP. The corresponding UMP experiment uses ATP. The final cytidine series uses GTP and four equivalents of acetyl phosphate. Its CDP and CTP signals have distinct retention times. The table reports 94% conversion at 240 min. |
| cdp-reaction-metadata | DOI:10.48436/75wtx-m8t21; Reaction Metadata.csv, 240813_CMP_ScURA6Characterization_0.001mgmL and 240917_C_Intensification_100mM. | supports | The first mixture contains ScURA6 and EcAcK. The cytidine mixture adds EcUK. The deposit reports pH 8.5 for both. The joint ATP/GTP column leaves donor identity ambiguous. The cytidine row lists 400 mM acetyl phosphate and a 90 min sample. |
| cdp-characterization-data | DOI:10.48436/75wtx-m8t21; Enzyme_Characterization_Timecourse_Data.csv, 240813_CMP_ScURA6Characterization_0.001mg/mL, all 15 analyte rows. | supports | The five CDP rows have empty peak ratio and concentration fields. The matching report labels them undetectable. CTP rises from 0.1 to 6.9 mM, with no GDP column. These measurements cannot establish a detection limit. |
| cdp-full-reaction-report | DOI:10.48436/75wtx-m8t21; Cascade_Intensification_Compiled_Timecourse_Report.csv, 240917_C_Intensification_100mM, all ten samples, time, peak ratio and concentration fields. | supports | The 20, 60, 180 and 240 min samples report CDP at 0.3, 0.2, 3.7 and 2.1 mM, respectively. The other six report undetectable CDP. Time zero follows enzyme addition. Concentrations derive from peak ratios and the starting concentration. |
| cdp-full-reaction-data | DOI:10.48436/75wtx-m8t21; Cascade_Intensification_Timecourse_Data.csv, 240917_C_Intensification_100mM, all 40 analyte rows. | supports | The 40 rows agree with the compiled signal and concentration columns for cytidine, CMP, CDP and CTP. At 120 min CMP was 3.6 mM. The last sample contained 4.0 mM cytidine, 2.1 mM CDP and 93.9 mM CTP by the deposit calculation. There is no 90 min row or GDP series. |
| cdp-chromatography | DOI:10.48436/75wtx-m8t21; RP-HPLC Metadata.csv, 13 August CMP assay and 17 September 100 mM cytidine series, run_time_min and injection_volume_µL. | supports | The CMP assay used a 4.5 min run and 10 µL injection. The cytidine series used a 5 min run and 5 µL injection. A common quantitative detection threshold cannot be inferred. |
| cdp-replicates | DOI:10.48436/75wtx-m8t21; RepositoryData Readme.md, Cascade reactions, analytical method, enzyme list, replicates and file descriptions. | supports | The deposited setup names yeast P15700 and bacterial P0A8F4 and P0A644. The cascade has no reported replicates. The two tabulations represent the same experiment. |
| cdp-downstream-control | DOI:10.1002/bit.70247; Figure S4a on p. 10, EcAcK with CDP and acetyl phosphate. | context_only | The plotted control follows CTP formation from CDP with the bacterial enzyme alone. The caption specifies 15 mM acetyl phosphate at pH 8.0. This is a separate assay of the downstream enzyme. |
| cdp-downstream-deposit | DOI:10.48436/75wtx-m8t21; Enzyme_Characterization_Timecourse_Data.csv, 240820_CDP_EcAcKCharacterization_0.001mg/mL, CDP and CTP rows. | supports | The deposited EcAcK time series reports 7.8 mM CTP at two minutes and 7.2 mM at twenty minutes. The plotted Figure S4a series is different. These values cannot be pooled with that figure to estimate a rate or constrain CDP turnover by yeast. |
| fun26-id | UniProtKB:P31381; UniProtKB JSON, #/primaryAccession, #/organism, #/genes/0, #/uniProtKBCrossReferences/20 and #/sequence. | supports | The reviewed S288C entry identifies the 517-residue product of FUN26, locus YAL022C, with SGD:S000000020. The primary sequence has Phe249 and Leu390. This identifies the reference positions for the two transport variants. |
| fun26-where | UniProtKB:P31381; UniProtKB JSON, #/uniProtKBCrossReferences/35–36. | context_only | The vacuole membrane annotation cites a direct assay from SGD. The plasma membrane annotation derives from phylogenetic inference. These entries have different evidence and do not quantify the distribution of Fun26. |
| fun26-assay | PMID:29565807; Methods on expression and purification of ScENT1 and preparation of proteoliposomes. | supports | The authors expressed the reference Fun26 construct and two variants in a W303 strain lacking Pep4. They purified the proteins from membranes and checked the preparations by anti-His immunoblotting and peptide analysis. Native in the figures denotes the reference construct. |
| fun26-uptake | PMID:29565807; Methods on proteoliposome transport and Figure 2 legend. | supports | The investigators measured retained tritium after filtration and subtracted the signal from empty liposomes. For the kinetic measurements they followed uptake at four times from 10 to 60 minutes. The curves describe entry into vesicles. |
| fun26-uo | PMID:10827169; Europe PMC MED abstract, FUN26 cDNA in Xenopus oocytes and fractionation of yeast membranes. | supports | Expression of Fun26 increased inward flux of labeled uridine and cytidine in oocytes. Uridine influx was independent of pH. In yeast, tagged Fun26 occurred mainly in intracellular membranes. These are separate measurements. |
| fun26-surface | PMID:10827169; Europe PMC MED abstract, uridine influx in transport-competent and fui1-negative yeast. Compare the oocyte experiment. | supports | Deleting FUN26 did not change uridine influx in transport-competent yeast. Overexpressing its cDNA did not restore influx to yeast lacking Fui1. In the same study FUI1 cDNA restored uptake. The oocyte result cannot substitute for the yeast surface assay. |
| fun26-ph | PMID:25035431; Europe PMC MED abstract, purified Fun26 and the pH gradient comparison. | context_only | Purified Fun26 supported uptake of nucleosides into the lumen of reconstituted vesicles. A membrane pH difference did not stimulate transport. The experiment does not establish a proton ratio in a yeast vacuole. |
| fun26-ur | PMID:29565807; Figure 2a, green series and Native row below the graph. | supports | The fitted apparent Km for uridine was 327 nM and the maximum rate was 1.98 pmol per mg per minute for the reference construct. The series measures uptake of labeled uridine. |
| fun26-cy | PMID:29565807; Figure 2b, green series, right ordinate and Native row below the graph. | supports | For cytidine the reference construct gave an apparent Km of 195 nM and a maximum rate of 0.95 pmol per mg per minute. The green series uses the right scale. The red series uses the left scale. |
| fun26-zero | PMID:29565807; Figure 6, uridine and cytidine bars. Results on removal of residual alcohols and Methods on statistical analysis. | supports | In preparations made without residual alcohols, uptake of both uridine and cytidine exceeded the cytarabine comparison. The figure reports accumulated label. It does not give rates of salvage or transport in intact yeast. |
| fun26-l390 | PMID:29565807; Figure 2a, L390A row. Compare Figure 1, uridine row. | supports | L390A gave an apparent Km of 215 nM and a maximum rate of 1.27 pmol per mg per minute for uridine. Both fitted values were lower than for the reference construct. The separate endpoint comparison for uridine is marked nonsignificant. |
| fun26-f249 | PMID:29565807; Figure 2b, F249I row and left ordinate. Compare Figure 1, cytidine row. | supports | With F249I the apparent Km for cytidine increased to 452 nM and the maximum rate increased to 29.8 pmol per mg per minute. The separate endpoint assay also showed increased cytidine accumulation. |
| fun26-vm | PMID:19001347; Experimental Procedures, Yeast Strain and Cell Growth. Table I, Transport proteins, YAL022C row and column headings. | supports | Fun26 was enriched with purified vacuolar membranes from W303. Table I lists eleven predicted membrane spans. Its GFP column gives no localization. The enrichment experiment supports membrane association independently of a fluorescent fusion. |
| fun26-move | PMID:19001347; Discussion of candidate transporters, FUN26 and YGL114W, immediately before Proteins Degraded in Vacuoles. | context_only | The investigators suggest that the two transporters could recycle degradation products from the vacuole to the cytosol. The membrane preparation did not measure flux of either pyrimidine nucleoside. |
| fun26-nm | PMID:21349851; Europe PMC MED abstract, Fun26 localization and distribution of nicotinamide riboside. | context_only | The authors localize Fun26 to the vacuolar membrane and link it to the sizes of the vacuolar and cytosolic nicotinamide riboside pools. The pool comparison concerned a different nucleoside. |
| fun26-svm | DOI:10.1038/s41467-025-66946-8; Supplementary Data 1, B A937–G937 and C A2806–F2806. Compare Supplementary Data 2, B A1818–E1818. | context_only | The estimated mean cytosol fraction for Fun26 was zero. The classifier assigned it to the vacuole with high confidence. Fun26 was already a vacuole marker, limiting the independence of that assignment. |
| fun26-filter | DOI:10.1016/j.cbpa.2018.10.026; Supplementary data 3, Cytosol, A863–E863 and cutoff D119–E119. Compare Supplementary data 4, UnknownInLOPITnotHuh, row 50. | context_only | The earlier unfiltered cytosol score for Fun26 was 0.2016 against a cutoff of 0.6974. The filtered comparison lists P31381 as unknown. The score cannot establish a soluble pool. |
| fun26-bulk | PMID:25468960; Europe PMC MED abstract, nitrogen starvation, vacuolar RNA breakdown and cytoplasmic nucleoside cleavage. | context_only | RNA breakdown in nitrogen-starved yeast yielded vacuolar nucleosides through Rny1 and Pho8. The authors implicate cytoplasmic Urh1 and Pnp1 in subsequent cleavage. Most resulting bases were excreted. The abstract does not assign transport to Fun26. |
| fun26-ueq | RHEA:71520; Rhea 142 RDF, 71520, substrates 71519_L and products 71519_R, compound 4178. | supports | Rhea assigns one neutral uridine (CHEBI:16704) on the outside and one on the inside. The equation specifies no cotransported ion. The uptake assay defines the inside as the vesicle lumen. |
| fun26-ceq | RHEA:75369; Rhea 142 RDF, 75369, substrates 75367_R and products 75367_L, compound 3062. | supports | The directed entry takes one neutral cytidine (CHEBI:17562) from outside to inside. This uses the right side of the master equation as substrate. No phosphorylation is part of the transfer. |
| fun26-initial | PMID:29565807; Figure 2a–b, tables and scales. Compare the legend for sample counts. | supports | The reference fits used four trials for uridine and two for cytidine. Each variant had three trials. Dividing the displayed maximum rates by apparent Km in µM gives 6.06 and 5.91 for uridine with the reference and L390A, then 4.87 and 65.93 for cytidine with the reference and F249I, in pmol per mg per minute per µM. |
| fun26-time | DOI:10.3390/molecules23040732; Supporting Information, Figure S1a–b on page 4 and legend on page 1. | supports | The representative traces compare 100 and 2,000 nM. The fits use the measurements at 10, 20, 50 and 60 minutes and exclude the origin. Panel b places the reference and F249I on the same scale, unlike Figure 2b. The faster F249I series is particularly clear at 2,000 nM. |
| fun26-mean | PMID:29565807; Figure 1, uridine and cytidine rows, and caption. Compare Figure S5a–c. | supports | At 100 nM the reference construct accumulated 88.7 ± 4.7 pmol/mg of uridine and 148 ± 18 pmol/mg of cytidine. L390A gave 62.4 ± 4.9 for uridine, marked nonsignificant. F249I gave 192 ± 29 for cytidine, marked significant. These are endpoint measurements in the preparation with residual alcohols. |
| fun26-preparation | DOI:10.3390/molecules23040732; Supporting Information, Figure S5a–c on page 8 and legend on page 2. The columns compare preparations of each construct. | context_only | Without residual alcohols the reference means fell from 88.7 to 46.9 pmol/mg for uridine and from 148 to 66.1 for cytidine. The F249I cytidine mean fell from 192 to 72.3. The legend describes separate tests without correction for multiple comparisons. These tests compare preparations within a construct. |
| fun26-relative | DOI:10.3390/molecules23040732; Supporting Information, Figure S6, page 9, uridine and cytidine rows. See the legend on pages 2–3. | context_only | In the preparation without residual alcohols, L390A gave greater uridine accumulation than the reference, 78.3 versus 46.9 pmol/mg. F249I and the reference gave 72.3 and 66.1 for cytidine, a nonsignificant difference. The reference column has nine observations and each variant has three. The main Figure 1 comparison cannot be generalized across preparations. |
| fun26-comparator | PMID:29565807; Figure 6, nucleoside bars and cytarabine control. See Methods on statistical analysis. | supports | Both nucleoside bars are above the cytarabine reference after correction for empty liposomes. Cytosine is marked nonsignificant under these conditions. Cytidine and cytosine should not be treated as equivalent substrates. |
| fun26-dose | PMID:29565807; Figure 4, uridine uptake in the three exposure groups. Compare the legend, Results and proteoliposome assay methods. | context_only | The ethanol and methanol bars are below the water control. The legend and Results give 100 mM uridine, while Methods gives 100 nM. Both refer to the alcohol challenge. Do not assign either concentration to that comparison as an unambiguous value. |
| fun26-membrane | PMID:29565807; Figure 5, emission spectra for loaded proteoliposomes and empty liposomes. | context_only | Panel a compares proteoliposomes and panel b shows empty liposomes. The curves test permeability to an entrapped fluorescent marker. They do not determine transporter orientation, the direction across the yeast membrane or what happens to nucleosides in the cytoplasm. |
| fun26-extract | PMID:10501935; Page 132, assay 3. Page 135, Figure 7, four uridine lanes and four cytidine lanes in each panel. | context_only | The lower URK1 panel shows monophosphate and diphosphate spots for both nucleosides. The corresponding upper urk1 lanes lack these product spots. The reaction mixture included ATP. Fractionation of the labeled products does not identify a vacuolar origin or test GTP donation. |
| fun26-donor | DOI:10.1002/bit.70247; Supplement, page 9, Figure S3a–b, and page 15, Figure S9d, captions and curves. | context_only | The CMP comparison in S3a lists GTP for cytosine nucleotides. The ATP donor in S3b accompanies UMP. S9d starts with cytidine and uses EcUK together with ScURA6 and EcAcK. Production of CTP in these assays leaves both proposed enzyme and donor pairings unresolved. |
| fun26-intermediate | DOI:10.48436/75wtx-m8t21; Cascade_Intensification_Timecourse_Data.csv, reaction 240917_C_Intensification_100mM, CDP analyte, RP-HPLC concentration column. | context_only | The four detectable CDP values are 0.3, 0.2, 3.7 and 2.1 mM at 20, 60, 180 and 240 minutes. The remaining six samples have no quantified CDP. The time course cannot identify the phosphate donor for each transfer. |
| fun26-control | DOI:10.48436/75wtx-m8t21; Enzyme_Characterization_Timecourse_Data.csv, reaction 240813_CMP_ScURA6Characterization_0.001mg/mL, CDP analyte. | context_only | The CDP concentration field is unquantified at 0, 2, 5, 10 and 20 minutes in the separate CMP assay. That result describes the sampled pool. It cannot show that CDP was never formed. |
| kinase-map-cytidine | Reactome:R-SCE-8954327; #/name/1, #/input, #/output, #/isInferred and #/inferredFrom/0/stIdVersion | context_only | The yeast event lists cytidine with ATP, yielding CMP, ADP and a proton. Reactome inferred this reaction from the human event R-HSA-8954327.3. This is a separate annotation from the GTP-dependent cytidine reaction in YeastCyc. |
| kinase-map-uridine | Reactome:R-SCE-8954327; #/name/2, #/input, #/output, #/isInferred and #/inferredFrom/0/stIdVersion | context_only | The second substrate pairing in the inferred event uses uridine and ATP to form UMP, ADP and a proton. It shares a catalyst record with the cytidine pairing. |
| kinase-map-urk-protein | Reactome:R-SCE-8954327; #/catalystActivity/0/physicalEntity, #/evidenceType and #/eventOf/0/stIdVersion | context_only | The inferred catalyst R-SCE-8954322 carries the UCKL1 label and accession P27515. Its coordinates run from 1 to 548. These are model coordinates within the Reactome pyrimidine salvage pathway. |
| kinase-map-urk-template | Reactome:R-HSA-8954322; #/referenceEntity/identifier, #/startCoordinate, #/endCoordinate and #/inferredTo/11 | context_only | The human UCKL1 entity points to Q9NWZ5. The inferred yeast entry at index 11 points back to this entity. Both use positions 1 to 548. |
| kinase-map-urk-chain | UniProtKB:P27515; #/features/0, #/sequence/length, #/genes/0 and #/uniProtKBCrossReferences/22 and /31 | supports | The reviewed S288C chain for Urk1 spans residues 1 to 501. The SGD identifier is S000005295 and the Reactome pathway is R-SCE-73614. Position 548 in the inferred event lies outside this chain. |
| kinase-map-urk-location | Reactome:R-SCE-8954327; #/compartment/0/accession, #/evidenceType/name, #/speciesName, #/name/1 and #/name/2 | context_only | Reactome places both ATP-dependent nucleoside reactions in the cytosol (GO:0005829) by electronic inference. It supplies no measurement of the reaction site in yeast. |
| kinase-map-cmp | Reactome:R-SCE-73548; #/name/2, #/input, #/output, #/evidenceType and #/inferredFrom/0/stIdVersion | context_only | Reactome lists CMP plus ATP yielding CDP plus ADP as one member of a grouped reaction inferred from R-HSA-73548.7. It lists dCMP and UMP separately. The entry does not establish turnover of CMP by a yeast preparation. |
| kinase-map-ump | Reactome:R-SCE-73548; #/name/3, #/isInferred and #/catalystActivity/0/physicalEntity/name | context_only | One alternative in this inferred reaction is UMP plus ATP yielding UDP plus ADP. The catalyst entity lists P15700. Experimental activity with UMP cannot by itself validate the other substrates in the group. |
| kinase-map-ura-protein | Reactome:R-SCE-73548; #/catalystActivity/0/dbId, #/catalystActivity/0/displayName and #/catalystActivity/0/physicalEntity | context_only | Catalyst activity 11142353 mentions CMPK1 and AK1 in its label. Its single physical entity R-SCE-73493 lists CMPK1 and P15700 with positions 1 to 196. The label does not identify a second yeast enzyme. |
| kinase-map-ura-template | Reactome:R-HSA-73493; #/referenceEntity/identifier, #/startCoordinate, #/endCoordinate and #/inferredTo/12 | context_only | The human CMPK1 entry references P30085. Its linked yeast entity R-SCE-73493 repeats the human range of 1 to 196. The shared range does not demonstrate truncation of yeast Ura6. |
| kinase-map-ura-chain | UniProtKB:P15700; #/features/0, #/sequence/length, #/genes/0 and #/uniProtKBCrossReferences/23 and /33 | supports | The reviewed S288C Ura6 chain spans residues 1 to 204. The entry links SGD S000001507 to the protein and lists Reactome pathway R-SCE-499943. This sequence identifies the yeast protein independently of the inferred coordinates. |
| kinase-map-reverse | Reactome:R-SCE-75125; #/name/2, #/isInferred, #/catalystActivity/0/dbId and #/catalystActivity/0/physicalEntity/stId | context_only | The reverse entry lists CDP plus ADP yielding CMP plus ATP. It reuses activity 11142353 and R-SCE-73493 from the forward entry. This is a second representation of the inferred pairing. |
| kinase-map-other | Reactome:R-SCE-110137; #/name/3, #/inferredFrom/0/stIdVersion, #/isInferred and #/catalystActivity/0/physicalEntity | context_only | Another inferred reaction includes CDP plus ADP yielding CMP plus ATP. Its AK9 entity R-SCE-6788784 also lists P15700, this time with positions 1 to 1911. It cannot serve as evidence for a second yeast catalyst. |
| kinase-map-other-template | Reactome:R-HSA-6788784; #/referenceEntity/identifier, #/startCoordinate, #/endCoordinate and #/inferredTo/15 | context_only | The human AK9 entity references Q5TCS8 and spans positions 1 to 1911. The linked yeast entry R-SCE-6788784 has the same span despite its different accession. |
| kinase-map-ura-location | Reactome:R-SCE-73548; #/compartment/0/accession, #/name/2, #/name/3 and #/evidenceType/name | context_only | The cytosol assignment (GO:0005829) applies to the entire inferred group, including the CMP and UMP alternatives. It does not distinguish their sites experimentally. |
| kinase-check-path-urk | https://reactome.org/ContentService/data/query/R-SCE-73614; #/hasEvent/0, #/evidenceType/name and #/speciesName | context_only | Reactome places R-SCE-8954327 in its inferred yeast pyrimidine salvage pathway. The ATP pairings concern cytidine and uridine. Neither supplies the GTP reaction from the imported yeast model. |
| kinase-check-path-ura | https://reactome.org/ContentService/data/query/R-SCE-499943; #/hasEvent/3, /8 and /9, #/isInferred | context_only | The interconversion pathway contains three related entries. Indices 8 and 9 give opposite directions for the CMPK1 group. Index 3 also includes the reverse CDP pairing in a different group. |
| kinase-check-human-set | https://reactome.org/ContentService/data/query/R-HSA-3656537; #/hasMember/0, #/hasCandidate/0 and #/inferredTo/12 | context_only | The human candidate set contains CMPK1 as a member and AK1 as a candidate. The inferred yeast entity at index 12 links the set to P15700. The two human names are not evidence for two yeast enzymes. |
| kinase-check-human-adk | https://reactome.org/ContentService/data/query/R-HSA-6788790; #/hasMember/3 and #/inferredTo/12 | context_only | The second human set includes AK9 as its fourth member and links to the inferred yeast entity R-SCE-6788784. The human coordinate range on that yeast entity exceeds the entire Ura6 chain. |
| kinase-check-human-citations | https://reactome.org/ContentService/data/query/R-HSA-73548; #/literatureReference/0 and /1, #/speciesName, #/orthologousEvent/2 | context_only | PMIDs 11912132 and 40615 belong to the human reaction. Its orthologous event at index 2 links the electronic inference for yeast to this record. The two citations cannot be treated as yeast enzyme assays. |
| kinase-check-cmp-set | https://reactome.org/ContentService/data/query/R-ALL-500009; #/hasMember/0–2 | context_only | The input group contains dCMP, CMP and UMP as separate alternatives. The CMP entity R-ALL-109395 occupies index 1. Phosphorylation of one member does not demonstrate turnover of the other two. |
| kinase-check-cdp-set | https://reactome.org/ContentService/data/query/R-ALL-500006; #/hasMember/0–2 | context_only | The product group distinguishes dCDP, CDP and UDP. The CDP member is R-ALL-110094 at index 1. The pairing with CMP follows the named reaction, without assuming that arbitrary members can be interchanged. |
| kinase-check-adk-prep | PMID:6245882; Europe PMC MED 6245882, #/resultList/result/0/abstractText, substrate comparison. | context_only | The purified baker’s yeast adenylate kinase preparation accepted AMP alone among five monophosphates tested with ATP or dATP. The abstract does not identify the preparation as Ura6 or assign a specific ADK gene. This result cannot settle the Ura6 discrepancy. |
| kinase-check-thesis | UniProtKB:P15700; #/comments/9/texts/0 and #/references/7 | context_only | The specificity caution groups the 1990 Freiburg thesis with PMID 1333436 on the CMP-positive side. This is the database curator’s interpretation. The thesis citation supplies no assay details. |
| kinase-check-study-1992 | PMID:1333436; Europe PMC MED 1333436, #/resultList/result/0/abstractText. | context_only | The authors report CMP phosphorylation by yeast uridylate kinase. The abstract does not specify the donor in that comparison. The respiratory complementation measurement is a separate endpoint. |
| kinase-check-study-1993 | PMID:8391780; Europe PMC MED 8391780, #/resultList/result/0/abstractText. | context_only | The acceptor list includes GMP and dTMP. It omits CMP. The separate ranking of donors favors ATP and dATP. An omission cannot be converted to an upper bound on CMP activity. |
| turnover-PHM8 | UniProtKB:P40025 https://rest.uniprot.org/uniprotkb/P40025.json; #/genes/0, #/organism/taxonId and #/uniProtKBCrossReferences/18 | supports | The reviewed S288C entry UniProtKB:P40025 identifies PHM8 at YER037W and links it to SGD:S000000839 in taxon 559292. The reference sequence does not identify the strain used in each biochemical assay. |
| turnover-SDT1 | UniProtKB:P53078 https://rest.uniprot.org/uniprotkb/P53078.json; #/genes/0, #/organism/taxonId and #/uniProtKBCrossReferences/22 | supports | The reviewed S288C entry UniProtKB:P53078 identifies SDT1 at YGL224C and links it to SGD:S000003192 in taxon 559292. The reference sequence does not identify the strain used in each biochemical assay. |
| turnover-strain | DOI:10.1271/bbb1961.40.93 https://www.jstage.jst.go.jp/article/bbb1961/40/1/40_1_93/_pdf; p. 94, Table I, strain 5 and p. 95, Figure 2 legend | context_only | Strain 5 is haploid S. cerevisiae S288C, mating type alpha, supplied by H. Tamaki. Panel 2-5 is distinct from the crosses, the numbered S288C mutants and the later S. rouxii series. |
| turnover-assay | DOI:10.1271/bbb1961.40.93 https://www.jstage.jst.go.jp/article/bbb1961/40/1/40_1_93/_pdf; p. 94, methods 4 and 5, Reaction and Analyses | context_only | Dried haploid yeast received CMP, glucose, phosphate, magnesium sulfate and phosphorylcholine. The listed mixture lacks added ATP. The authors measured UV absorbance of material extracted from paper chromatograms. They did not identify the phosphate donor in the cells. |
| turnover-signal | DOI:10.1271/bbb1961.40.93 https://www.jstage.jst.go.jp/article/bbb1961/40/1/40_1_93/_pdf; p. 95, Figure 2, panel 5 and legend, open and half-filled circles | context_only | In the S288C preparation CMP fell from about 14 µmol/ml to near baseline by 8 h. The combined CDP plus CTP signal rose from near zero to about 7 µmol/ml. CDP-choline has a separate trace. The figure does not resolve the contribution of CDP to the combined signal. |
| turnover-prior | PMID:11934891 https://pubmed.ncbi.nlm.nih.gov/11934891/; Abstract, YGL224c identity and substrate specificity of purified protein | supports | The authors identify the S. cerevisiae gene SDT1, also called SSM1, at YGL224c. Purified recombinant Sdt1 dephosphorylated both 5′-UMP and 5′-CMP. The drug phenotypes alone would not establish either substrate. |
| turnover-construct | PMID:23670538 https://pmc.ncbi.nlm.nih.gov/articles/PMC4039369/; Methods, cloning and purification of Phm8 and Sdt1 | supports | Yeast PHM8 (YER037W) and SDT1 (YGL224C) were cloned separately in modified pET15b. The authors produced the recombinant proteins in E. coli BL21(DE3) Gold and purified them by nickel affinity chromatography. |
| turnover-substrates | PMID:23670538 https://pmc.ncbi.nlm.nih.gov/articles/PMC4039369/; Figure 4C and legend, CMP and UMP bars | supports | Purified Phm8 released phosphate from CMP and UMP in a screen of 90 metabolites. With 5 mM magnesium the plotted specific activities are about 5.5 and 1.2 µmol/min/mg respectively. The readout measures phosphate release, without separately quantifying either nucleoside. |
| turnover-phmC | PMID:23670538 https://pmc.ncbi.nlm.nih.gov/articles/PMC4039369/; Figure 4D, left kinetic plot and Methods, kinetic parameters | supports | In 5 mM magnesium, the Phm8 fit for CMP gives a Km of 0.063 ± 0.002 mM and a turnover number of 19.8 ± 0.1 per second. The plotted assay measures phosphate production. |
| turnover-sdtC | PMID:23670538 https://pmc.ncbi.nlm.nih.gov/articles/PMC4039369/; Figure 4D, right kinetic plot and Methods, kinetic parameters | supports | Purified Sdt1 released phosphate from CMP in 5 mM magnesium. The fit gives a Km of 1.7 ± 0.2 mM and a turnover number of 0.54 ± 0.02 per second. |
| turnover-cell | PMID:23670538 https://pmc.ncbi.nlm.nih.gov/articles/PMC4039369/; Figure 4A, Results on Phm8 and Methods on yeast strains | context_only | During carbon starvation the sdt1 deletion profile resembled wild type. The phm8 deletion blunted the rise of S7P and SBP while nucleosides and bases still accumulated. The strain set derives from prototrophic S288C or W303. These pools cannot apportion flux through either enzyme. |
| turnover-urhU | PMID:23670538 https://pmc.ncbi.nlm.nih.gov/articles/PMC4039369/; Figure 5, urh1 single deletion, third row for uridine and uracil | supports | Carbon-starved cells lacking URH1 accumulated more uridine and less uracil than wild type. The heat map gives log₂ ratios from duplicate samples. The pool changes support a contribution to uridine hydrolysis without measuring its rate. |
| turnover-urhC | PMID:23670538 https://pmc.ncbi.nlm.nih.gov/articles/PMC4039369/; Figure 5, cytidine third row and Results on the urh1 mutant | supports | The urh1 single deletion accumulated more cytidine than wild type during carbon starvation. Cytosine is a node in the diagram with no corresponding heat map. The comparison does not measure its formation or exclude cytidine deamination. |
| turnover-schemeU | PMID:23670538 https://pmc.ncbi.nlm.nih.gov/articles/PMC4039369/; Figure 1, pyrimidine branch below UMP | context_only | The authors propose phosphate release from UMP by Phm8 followed by Urh1 cleavage of uridine to uracil and ribose. The arrows describe the model. No single uridine molecule was followed between those enzymes. |
| turnover-schemeC | PMID:23670538 https://pmc.ncbi.nlm.nih.gov/articles/PMC4039369/; Figure 1, pyrimidine branch below CMP | context_only | The model shows Phm8 releasing phosphate from CMP to yield cytidine. It assigns hydrolysis of cytidine to Urh1 and deamination to Cdd1. It does not quantify the partition of newly formed cytidine between those routes. |
| turnover-methods | PMID:26071590 https://pmc.ncbi.nlm.nih.gov/articles/PMC4513125/; Experimental Procedures, cloning and purification and phosphatase assays | supports | The study used purified yeast proteins expressed from a modified pET15b vector. The metabolite screen measured phosphate by colorimetry. The HPLC assay for pseudouridine monophosphate concerns a different substrate. |
| turnover-phmU | PMID:26071590 https://pmc.ncbi.nlm.nih.gov/articles/PMC4513125/; Table 2 (HTML T2), PHM8, UMP row | supports | Purified Phm8 acting on UMP in 5 mM magnesium gave a Km of 0.083 ± 0.002 mM and a turnover number of 15.1 ± 0.1 per second. |
| turnover-phmRep | PMID:26071590 https://pmc.ncbi.nlm.nih.gov/articles/PMC4513125/; Table 2 (HTML T2), PHM8, CMP row and PHM8 discussion citing reference 92 | context_only | The Phm8 CMP values of 0.063 mM for Km and 19.8 per second for turnover match those reported in 2013. The overlap precludes counting the identical parameters as independent replication. |
| turnover-sdtMain | PMID:26071590 https://pmc.ncbi.nlm.nih.gov/articles/PMC4513125/; Table 2 (HTML T2), SDT1 rows and table heading | supports | The table specifies 5 mM magnesium. For UMP and CMP the Km values are 0.028 and 0.073 mM respectively, with turnover numbers of 0.64 and 0.78 per second. The supplementary table identifies the rows with these values as including DTT. |
| turnover-isomer | DOI:10.1074/jbc.M115.657916 https://ars.els-cdn.com/content/image/1-s2.0-S0021925820423452-mmc1.pdf; Supplementary Table 2, substrate list | supports | The screen lists UMP and CMP separately from their 2′, 3′ and deoxy counterparts. Activity against a positional isomer or a deoxynucleotide cannot establish the reaction of the corresponding ribonucleoside 5′-monophosphate. |
| turnover-sdtUcond | DOI:10.1074/jbc.M115.657916 https://ars.els-cdn.com/content/image/1-s2.0-S0021925820423452-mmc1.pdf; Supplementary Table 5, protein 7, SDT1, UMP rows | supports | The magnesium row gives an apparent UMP Km of 0.89 ± 0.09 mM and turnover of 0.37 per second. The magnesium plus DTT row gives 0.028 ± 0.004 mM and 0.64 per second. The reducing condition matters when comparing these estimates. |
| turnover-sdtCcond | DOI:10.1074/jbc.M115.657916 https://ars.els-cdn.com/content/image/1-s2.0-S0021925820423452-mmc1.pdf; Supplementary Table 5, protein 7, SDT1, CMP rows | supports | With magnesium the reported CMP Km is 1.74 ± 0.22 mM and turnover is 0.54 per second, consistent with the rounded values in 2013. With magnesium and DTT the estimates are 0.073 ± 0.003 mM and 0.78 per second. |
| turnover-metalPh | DOI:10.1074/jbc.M115.657916 https://ars.els-cdn.com/content/image/1-s2.0-S0021925820423452-mmc1.pdf; Supplementary Table 6, protein 4, PHM8 with CMP, and footnote b | supports | Metal saturation with CMP as the fixed substrate gave a magnesium Kd of 0.19 ± 0.01 mM for Phm8. Cobalt and nickel also supported activity. These apparent constants do not identify the native metal in yeast. |
| turnover-metalSd | DOI:10.1074/jbc.M115.657916 https://ars.els-cdn.com/content/image/1-s2.0-S0021925820423452-mmc1.pdf; Supplementary Table 6, protein 7, SDT1 with UMP and CMP, and footnote b | supports | The reported magnesium Kd from metal saturation was 0.18 ± 0.02 mM with UMP and 0.12 ± 0.02 mM with CMP. Manganese, cobalt and nickel also supported activity. These are metal titrations at fixed substrate. |
| turnover-RHEA-29360substrates | RHEA:29360 https://www.rhea-db.org/rhea/29360; RDF RHEA:29360 rh:substrates and 29359_L rh:contains1 | supports | The approved direction RHEA:29360 consumes one uridine 5'-monophosphate(2-) (CHEBI:57865) and one water (CHEBI:15377). Rhea supplies the balanced chemistry independently of the yeast enzyme assignment. |
| turnover-RHEA-29360products | RHEA:29360 https://www.rhea-db.org/rhea/29360; RDF RHEA:29360 rh:products and 29359_R rh:contains1 | supports | The approved direction RHEA:29360 produces one uridine (CHEBI:16704) and one hydrogenphosphate (CHEBI:43474). Rhea supplies the balanced chemistry independently of the yeast enzyme assignment. |
| turnover-RHEA-29368substrates | RHEA:29368 https://www.rhea-db.org/rhea/29368; RDF RHEA:29368 rh:substrates and 29367_L rh:contains1 | supports | The approved direction RHEA:29368 consumes one cytidine 5'-monophosphate(2-) (CHEBI:60377) and one water (CHEBI:15377). Rhea supplies the balanced chemistry independently of the yeast enzyme assignment. |
| turnover-RHEA-29368products | RHEA:29368 https://www.rhea-db.org/rhea/29368; RDF RHEA:29368 rh:products and 29367_R rh:contains1 | supports | The approved direction RHEA:29368 produces one cytidine (CHEBI:17562) and one hydrogenphosphate (CHEBI:43474). Rhea supplies the balanced chemistry independently of the yeast enzyme assignment. |
| turnover-scheme | PMID:23670538 https://pmc-oa-opendata.s3.amazonaws.com/PMC4039369.1/msb201321-f1.jpg; Figure 1, arrows below CMP and UMP. | context_only | The diagram permits two fates of cytidine. Cdd1 leads to uridine while Urh1 leads to cytosine. These arrows alone cannot show that the measured nucleosides came from Phm8. |
| turnover-kinetics | PMID:23670538 https://pmc-oa-opendata.s3.amazonaws.com/PMC4039369.1/msb201321-f4.jpg; Figure 4A, C and D, deletion ratios, screen and fitted CMP curves. | context_only | The two kinetic plots use different activity scales. Their fitted turnover numbers allow comparison. The sdt1 and phm8 deletion heat maps show changes relative to wild type and cannot substitute for enzyme rates. |
| turnover-single | PMID:23670538 https://pmc-oa-opendata.s3.amazonaws.com/PMC4039369.1/msb201321-f5.jpg; Figure 5, third row in each heat map. | context_only | The third row isolates the urh1 deletion from the double deletion at the top. The uracil ratio decreases after carbon withdrawal. The cytosine label has no quantitative panel. |
| turnover-gene-PHM8 | Entrez:856759 https://www.ncbi.nlm.nih.gov/gene/856759; Gene-ref locus, locus tag, SGD cross-reference and organism. | context_only | The yeast gene entry independently matches PHM8 to YER037W and SGD:S000000839 in S288C. It supports identity only. |
| turnover-gene-SDT1 | Entrez:852648 https://www.ncbi.nlm.nih.gov/gene/852648; Gene-ref locus, locus tag, SGD cross-reference and organism. | context_only | The yeast gene entry independently matches SDT1 to YGL224C and SGD:S000003192 in S288C. It supports identity only. |
| turnover-lookup-1333436 | PMID:1333436 https://doi.org/10.1016/0378-1119(92)90038-Q; Publisher response, coredata element only. | context_only | The response for PMID 1333436 supplied citation metadata without a body or data tables. It adds no evidence for a particular substrate pair. |
| turnover-lookup-8391780 | PMID:8391780 https://doi.org/10.1006/abbi.1993.1339; Publisher response, coredata element only. | context_only | The response for PMID 8391780 supplied citation metadata without a body or data tables. It adds no evidence for a particular substrate pair. |
| turnover-donor-search | https://rucforsk.ruc.dk/ws/portalfiles/portal/57745088/differential_expression_of_genes_involved_in_nucleotide_metabolism_in_rho0_cells_of_saccharomyces_cerevisiae.pdf; Schou et al. (2004), URK1 section across pp. 24–25 and references 54–55. | context_only | The broad donor statement cites reference 54, Ropp and Traut, 1998. The neighboring statement about phosphorylation of uridine and cytidine also cites reference 55, Kurtz et al., 1999. Only the latter is the yeast paper. |
| turnover-mouse-kinase | PMID:9799561 https://pubmed.ncbi.nlm.nih.gov/9799561/; Indexed abstract, organism and Q146R comparison. | context_only | Ropp and Traut studied mouse uridine kinase and a Q146R variant. Their findings on CTP inhibition do not establish GTP use by yeast Urk1 with cytidine. |
| ura6-shuttle-shuttle | PMID:42177801 https://doi.org/10.1002/bit.70247; Methods, Auto-Regeneration Cascades. Results, Figure 6 and the paragraphs on either side. | supports | The product triphosphate served as the phosphate donor. The authors added 2.5 mM target triphosphate to 50 mM nucleoside and recycled it with acetate kinase. The cytidine and uridine reactions reached at least 96% conversion. The authors describe no intermediate buildup. |
| ura6-shuttle-cytidine | DOI:10.1002/bit.70247 https://pmc-oa-opendata.s3.amazonaws.com/PMC13397275.1/BIT-123-2180-s002.pdf; Supplement p. 18, Figure S14a, cytidine panel, legend and conditions. | supports | The cytidine reaction used CTP as the starting shuttle. The caption gives 5 U/mL EcUK, 33 U/mL ScURA6 and 200 U/mL EcAcK at pH 8.0. The CTP trace approaches 50 mM as cytidine falls. CMP and CDP remain near the baseline on this scale. |
| ura6-shuttle-uridine | DOI:10.1002/bit.70247 https://pmc-oa-opendata.s3.amazonaws.com/PMC13397275.1/BIT-123-2180-s002.pdf; Supplement p. 18, Figure S14b, uridine panel, legend and conditions. | supports | The uridine reaction used UTP as the starting shuttle. The caption gives 2.5 U/mL EcUK, 17 U/mL ScURA6 and 100 U/mL EcAcK at pH 8.0. UTP approached 50 mM. The small UMP and UDP pools lie near the baseline. |
| ura6-shuttle-metadata | DOI:10.48436/75wtx-m8t21 https://researchdata.tuwien.ac.at/records/75wtx-m8t21; Reaction Metadata.csv, 251209_C_AutoregenerationCascade_50mM and 251215_U_AutoregenerationCascade_50mM, raw column positions from enzyme_name through reaction_timepoints_min. | context_only | Both rows pair yeast Ura6 with E. coli uridine and acetate kinases. Both place 2.5 in the ATP/GTP field, 8.5 under stirring and TAPS under pH. The shifted time list under reaction_volume omits 90 min for cytidine. The rows alone cannot establish the donor or pH. |
| ura6-shuttle-method | DOI:10.48436/75wtx-m8t21 https://researchdata.tuwien.ac.at/records/75wtx-m8t21/files/AutoregenerationCascade_Compiled_Timecourse_Report.csv?download=1; AutoregenerationCascade_Compiled_Timecourse_Report.csv, lines 7–14 and the two pyrimidine blocks. Companion SHA-256 64b5d2794460dfa987397ea1585f956a2625ed3310e38bd5470f27139c3dc8fd. | context_only | The authors calculated concentrations from chromatographic peak ratios and initial loading. Time zero follows enzyme addition. The first tabulated CTP and UTP concentrations are 6.6 and 6.4 mM, respectively. These samples differ from the nominal starting mixtures. |
| ura6-shuttle-cmp | DOI:10.48436/75wtx-m8t21 https://researchdata.tuwien.ac.at/records/75wtx-m8t21/files/AutoregenerationCascade_Compiled_Timecourse_Report.csv?download=1; AutoregenerationCascade_Compiled_Timecourse_Report.csv, 251209_C_AutoregenerationCascade_50mM, lines 18–27, cytidine, CMP and CTP. Companion SHA-256 64b5d2794460dfa987397ea1585f956a2625ed3310e38bd5470f27139c3dc8fd. | supports | CMP was detectable from 0 through 60 min and undetectable at 90, 120 and 180 min. At 90 min the report lists 49.9 mM CTP and marks cytidine undetectable. At 180 min it lists 49.8 mM CTP. |
| ura6-shuttle-cdp | DOI:10.48436/75wtx-m8t21 https://researchdata.tuwien.ac.at/records/75wtx-m8t21/files/AutoregenerationCascade_Compiled_Timecourse_Report.csv?download=1; AutoregenerationCascade_Compiled_Timecourse_Report.csv, 251209_C_AutoregenerationCascade_50mM, lines 18–27, CDP. Companion SHA-256 64b5d2794460dfa987397ea1585f956a2625ed3310e38bd5470f27139c3dc8fd. | supports | The report marks CDP undetectable at 0, 2, 5 and 10 min. At 20, 30, 60, 90, 120 and 180 min the calculated CDP concentrations are 0.1, 0.1, 0.6, 0.7, 0.8 and 0.8 mM, respectively. |
| ura6-shuttle-cdata | DOI:10.48436/75wtx-m8t21 https://researchdata.tuwien.ac.at/records/75wtx-m8t21/files/AutoregenerationCascade_Timecourse_Data.csv?download=1; AutoregenerationCascade_Timecourse_Data.csv, 251209_C_AutoregenerationCascade_50mM, all 40 analyte rows. Companion SHA-256 76782f6d99c99388b358628824c39efca5dc03ce80fa754073bc1f8943e8d47f. | supports | The four analytes are cytidine, CMP, CDP and CTP. Six of ten CDP rows have numerical values, including 1.4% and 0.7 mM at 90 min. The peak ratios and calculated concentrations agree with the compiled table. There is no GDP measurement in this series. |
| ura6-shuttle-udp | DOI:10.48436/75wtx-m8t21 https://researchdata.tuwien.ac.at/records/75wtx-m8t21/files/AutoregenerationCascade_Compiled_Timecourse_Report.csv?download=1; AutoregenerationCascade_Compiled_Timecourse_Report.csv, 251215_U_AutoregenerationCascade_50mM, lines 64–73, UMP, UDP and UTP. Companion SHA-256 64b5d2794460dfa987397ea1585f956a2625ed3310e38bd5470f27139c3dc8fd. | supports | UMP was detectable from 2 through 90 min. The first six samples through 30 min had no detectable UDP. At 60, 90, 120 and 180 min the report lists 0.3, 0.6, 0.7 and 0.8 mM UDP, respectively. UTP reached 48.8 mM at 180 min. |
| ura6-shuttle-udata | DOI:10.48436/75wtx-m8t21 https://researchdata.tuwien.ac.at/records/75wtx-m8t21/files/AutoregenerationCascade_Timecourse_Data.csv?download=1; AutoregenerationCascade_Timecourse_Data.csv, 251215_U_AutoregenerationCascade_50mM, all 40 analyte rows. Companion SHA-256 76782f6d99c99388b358628824c39efca5dc03ce80fa754073bc1f8943e8d47f. | supports | The four analytes are uridine, UMP, UDP and UTP. Four of ten UDP rows have numerical values, including 1.5% and 0.8 mM at 180 min. The peak ratios and calculated concentrations agree with the compiled table. There is no ADP measurement in this series. |
| ura6-shuttle-times | DOI:10.48436/75wtx-m8t21 https://researchdata.tuwien.ac.at/records/75wtx-m8t21/files/AutoregenerationCascade_Compiled_Timecourse_Report.csv?download=1; Rows 11–14, 18–27 and 64–73, detection codes and sampling. | context_only | The table distinguishes undetectable from unmeasured. At 90 min it lists 0.7 mM CDP and 0.6 mM UDP in separate samples. The cytidine 90 min sample is present despite the omission in the reaction metadata. |
| ura6-shuttle-matching | DOI:10.48436/75wtx-m8t21 https://researchdata.tuwien.ac.at/records/75wtx-m8t21/files/AutoregenerationCascade_Timecourse_Data.csv?download=1; Samples 251209_C and 251215_U, ten sampling times and four analytes per time in each series. | context_only | All 80 analyte rows match the compiled report for both peak ratio and calculated concentration. Blanks in these two RP-HPLC fields coincide with undetectable values. The two files represent the same observations. |
| salvage-feedback-pools | PMID:776213 https://europepmc.org/article/MED/776213; Europe PMC MED 776213, resultList.result[0].abstractText, four ribonucleotide pools and the temperature shift in ts-187. | supports | Gross and Pogo report that UTP and CTP pools rose together during stringency and when protein synthesis was inhibited in ts-187 at 36 °C. They suggest that slower nucleotide use could explain the increase. |
| salvage-feedback-routes | PMID:776213 https://europepmc.org/article/MED/776213; Europe PMC MED 776213, resultList.result[0].abstractText, A364A and ts-187 precursor comparison. | supports | When nuclear RNA polymerase activity declined in A364A and ts-187, less uracil reached UTP and CTP. The authors observed no corresponding decrease with uridine as the precursor. |
| salvage-feedback-model | PMID:776213 https://europepmc.org/article/MED/776213; Europe PMC MED 776213, resultList.result[0].abstractText, interpretation of the uracil and uridine comparison. | supports | The authors propose that UTP and CTP allosterically inhibit uracil phosphoribosyltransferase. The abstract gives no separate enzyme measurements with each effector and does not isolate the contribution of uracil uptake. |
| salvage-feedback-panel | PMID:240734 https://link.springer.com/content/pdf/10.1007/BF02326926.pdf; Natalini et al. (1975), p. 1009, Table II and paragraph before the pathway scheme. | context_only | The authors name UMP as the only effective nucleotide and give no list of the others tested. Table II compares base substrates. It cannot establish whether the inhibition screen included UTP or CTP. |
| salvage-feedback-assay | PMID:240734 https://link.springer.com/content/pdf/10.1007/BF02326926.pdf; Natalini et al. (1975), p. 1008, Materials and methods, standard assay, and p. 1009, Table II, uracil row. | context_only | The standard assay used 8 nmol uracil in 0.2 mL, or 40 µM. At the printed Table II concentration of 0.04 µM, this volume would contain only 0.008 nmol uracil, less than the reported 6.5 nmol of product. The concentration discrepancy remains unresolved. |
| salvage-feedback-uracil | PMID:240734 https://link.springer.com/content/pdf/10.1007/BF02326926.pdf; Natalini et al. (1975), p. 1009, Results and discussion by Figure 2, and Table II. | supports | The authors give an apparent uracil Km of 8.5 µM. They report no product with hypoxanthine, adenine, cytosine, orotate or thymine in Table II. They assayed orotate separately. |
| salvage-feedback-donor | PMID:240734 https://link.springer.com/content/pdf/10.1007/BF02326926.pdf; Natalini et al. (1975), p. 1008, standard assay, and p. 1009, Figures 1–2 and accompanying text. | supports | The standard mixture contained 10 nmol PRPP and 0.6 µmol magnesium chloride in 0.2 mL. The optimum magnesium concentration was 3 mM. The authors give an apparent PRPP Km of 20 µM in the text accompanying the substrate curves. |
| salvage-feedback-compartment | PMID:6986374 https://europepmc.org/article/MED/6986374; Europe PMC MED 6986374, resultList.result[0].abstractText, opening comparison of phosphorylation during starvation. | context_only | Amino acid starvation depressed uridine phosphorylation associated with RNA synthesis more than phosphorylation attributed to other processes. Kelker and Pogo suggest a nuclear salvage pool without directly localizing the kinase. |
| salvage-feedback-separate | PMID:6986374 https://europepmc.org/article/MED/6986374; Europe PMC MED 6986374, resultList.result[0].abstractText, cycloheximide comparison in starved spheroplasts. | context_only | In starved yeast spheroplasts, a low dose of cycloheximide increased incorporation of uridine into total RNA while the measured rate of uridine phosphorylation stayed constant. RNA labeling can therefore change independently of this kinase step. |
| salvage-feedback-kinases | PMID:3025561 https://europepmc.org/article/MED/3025561; Europe PMC MED 3025561, resultList.result[0].abstractText, mutant activity comparison and complementation. | supports | The thermosensitive yeast mutant retained little UMP kinase activity and that activity was heat sensitive. UDP kinase activity remained at wild-type levels. Complementation with a 4.8 kb fragment led to the identification of URA6. |
| salvage-feedback-mutant | PMID:3025561 https://europepmc.org/article/MED/3025561; Europe PMC MED 3025561, resultList.result[0].abstractText, pyrimidine pools at the nonpermissive temperature. | supports | Pyrimidine triphosphate pools in the mutant fell to 10% of wild-type levels at the restrictive temperature. The observation links UMP kinase activity to the pools but does not distinguish salvaged UMP from newly synthesized UMP. |
| salvage-feedback-precursors | PMID:320206 https://europepmc.org/article/MED/320206; Europe PMC MED 320206, resultList.result[0].abstractText, opening precursor comparison. | context_only | Shulman and colleagues report a 10- to 50-fold reduction in labeling of triphosphate pools during amino acid deprivation. The abstract groups bases and nucleosides. The range cannot be attributed specifically to uridine or to a single enzyme. |
| das2-id | UniProtKB:Q12084 https://rest.uniprot.org/uniprotkb/Q12084.json; #/organism/taxonId, /genes/0, /entryAudit, /sequence and /uniProtKBCrossReferences/6, /18, /21. | supports | The reviewed S288C entry Q12084 identifies the 232-residue Das2 protein at YDR020C. It links SGD S000002427, GeneID 851583 and NP_010303.3. Residue 17 in this sequence is glycine. |
| das2-annotations | UniProtKB:Q12084 https://rest.uniprot.org/uniprotkb/Q12084.json; #/comments/0–2 and /uniProtKBCrossReferences/37–39, evidence types. | supports | The two annotated reactions pair ATP with uridine or cytidine. The GO activity links for cytidine and uridine kinase are electronic. The cited functional screen concerns ribosomal DNA transcription. |
| das2-partners | UniProtKB:Q12084 https://rest.uniprot.org/uniprotkb/Q12084.json; #/comments/5/interactions/0, IntAct EBI-35824 and EBI-20151. | context_only | The interaction entry pairs Das2 with Urk1 and lists five experiments. This is a protein association record. It gives neither catalytic stoichiometry nor donor preference. |
| das2-reciprocal | UniProtKB:P27515 https://rest.uniprot.org/uniprotkb/P27515.json; #/comments/5/interactions/0 and /1. | context_only | The reciprocal Urk1 entry lists the same IntAct pair with Das2. It also records an association with Fur1. These pairwise observations do not determine the composition of a single assembly. |
| das2-compartments | UniProtKB:Q12084 https://rest.uniprot.org/uniprotkb/Q12084.json; #/comments/6/subcellularLocations and /uniProtKBCrossReferences/35–36. | supports | The entry lists Das2 in cytoplasm and nucleus. Both GO annotations cite the same high-throughput study, PMID 14562095. |
| das2-gfp | PMID:24150937 https://www.weizmann.ac.il/molgen/loqate/sites/molgen.loqate/files/proteomesummarylatestversion.xlsx; LoQAtE Sheet1, header and rows 1431 and 1936, columns A, B, F, K, P, U, V and AA. | supports | All six Das2 calls include both nucleus and cytosol. The same columns for Urk1 list nucleus alone. The entries describe reporter distribution. |
| das2-recovery | DOI:10.1038/s41467-025-66946-8 https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM4_ESM.xlsx; Supplementary Data 1, sheets A and B. A3613:C3613 and B sheet rows 4010 and 848, columns A–G and M. | supports | Q12084 maps to YDR020C. Mean cytosolic recovery for Das2 was 0.9743 with standard deviation 0.0136 across six maps. Urk1 gave 0.9438 and 0.0112. Both rows have a nuclear reference label. |
| das2-kern | PMID:2169608 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/5f81/332152/3c3bb5ebe920/nar00201-0280.png; p. 5279, left column above the sequence and EMBL accession X53998. | context_only | Kern cloned URK1 by complementation of a uridine kinase deficiency. The paper reports a 501-residue protein. It does not compare donors or assay Das2. |
| das2-earlier | hdl:1807/97769 https://hdl.handle.net/1807/97769; Section 3.2.7.3, p. 64, YDR020C deletion and planned tests. | context_only | The earlier screen reports roughly twice as much uracil in the deletion mutant. Ribosyl transfer is proposed for later testing. The text does not report a purified enzyme assay. |
| das2-phenotype | hdl:1807/105127 https://hdl.handle.net/1807/105127; Chapter 3, section 3.2.1 and Figure 4A–B, pp. 41–42. | supports | The later study identified uridine by mass and retention time against a standard. The figure caption reports about twentyfold accumulation in the prototrophic das2 deletion strain across six biological replicates. |
| das2-pools | hdl:1807/105127 https://hdl.handle.net/1807/105127; Figures 14, 15A, B and E, pp. 72–76. Compare the panel letters with the p. 76 text. | supports | The two single kinase deletions and the double deletion all increased the uridine pool in panel E. The double did not increase it further. The fur1 deletion had the greater uracil effect in panel A. UMP remained close to wild type. These are pool measurements. |
| das2-protein | hdl:1807/105127 https://hdl.handle.net/1807/105127; Sections 2.1.5–6 and 3.2.13, pp. 30–31 and 52. | supports | Yeast Das2 was expressed in E. coli with an N-terminal hexahistidine tag. The Das2 preparation underwent metal affinity and ion exchange separation. The recombinant activity experiment is distinct from the yeast lysate measurements. |
| das2-gtp | hdl:1807/105127 https://hdl.handle.net/1807/105127; Section 3.2.13, pp. 52–53, Figure 7A and caption. | supports | Recombinant Das2 converted labeled uridine to UMP with GTP. The curve varies uridine concentration and summarizes two biological assays. The reported apparent Km for uridine is 154 µM. The panel does not measure an ATP series. |
| das2-atp | hdl:1807/105127 https://hdl.handle.net/1807/105127; Section 3.2.13, p. 52 and Figure 7B on p. 53. | supports | The text reports UMP formation from uridine with either ATP or GTP and about a hundred times more product with GTP. Figure 7B diagrams GTP conversion to GDP. It does not display comparative rate measurements. |
| das2-cyt | hdl:1807/105127 https://hdl.handle.net/1807/105127; Section 3.2.13, p. 52, final two sentences and Figure 7. | supports | The author reports preliminary CMP production from cytidine with Das2. The sentence does not name a phosphate donor. The neighboring donor comparison and plotted series concern uridine. |
| das2-control | hdl:1807/105127 https://hdl.handle.net/1807/105127; Section 2.1.6, p. 31, plasmid pJH0079 on p. 36 and p. 54, first paragraph. | supports | The altered Das2 preparation lacked detectable UMP formation in the radiometric comparison. The text calls the control G17E but describes aspartate. The substitution cannot be specified consistently from those statements. |
| das2-eluate | hdl:1807/105127 https://hdl.handle.net/1807/105127; Section 3.2.14, Figure 8 and caption, p. 55. Compare the green bars and the no-enzyme control. | supports | LC-MS detected UMP in the GTP and uridine reaction with His-tagged Das2 alone and with a Das2 preparation containing Urk1. The panel does not include isolated Urk1. The Fur1 preparations have no corresponding green bars. |
| das2-uprt | hdl:1807/105127 https://hdl.handle.net/1807/105127; Sections 3.2.13–14, pp. 54–55, Figure 8 blue bars and caption. | supports | With uracil and PRPP, the Das2 pull-down containing Urk1 gave UMP, while Das2 alone showed no corresponding bar. Both Fur1 preparations gave UMP. Urk1 was a minor component of the Das2 pull-down and its kinetic parameters could not be resolved. |
| das2-copurified | hdl:1807/105127 https://hdl.handle.net/1807/105127; Section 2.1.5, pp. 30–31 and Figure 8 caption, p. 55. | supports | The coexpression experiment paired tagged Das2 with untagged Urk1 in E. coli. The author used a band near 60 kDa as evidence of copurification. This mixed preparation differs from the separate His-tagged enzymes. |
| das2-lysates | hdl:1807/105127 https://hdl.handle.net/1807/105127; Sections 2.1.2 and 3.5.2, pp. 29, 67–69, Figure 12A and legend. | supports | In prototrophic yeast lysates tested with uridine and GTP, the das2 deletion retained a minority of wild-type activity. Activity was lower in the urk1 deletion and in the double deletion. The fur1 deletion also reduced activity to a small residual fraction. |
| das2-lysatebase | hdl:1807/105127 https://hdl.handle.net/1807/105127; Figure 12C, pp. 68–69, and section 3.5.3, p. 71. | supports | With uracil and PRPP, activity after loss of Fur1 was close to the baseline. Each single kinase deletion retained substantial activity. The double kinase deletion lowered it further. This readout differs from the kinase assay in panel A. |
| das2-epitope | hdl:1807/105127 https://hdl.handle.net/1807/105127; Chapter 2, pp. 30 and 32–33, and Figures 17 and 18, pp. 82 and 84. | supports | The study assayed C-terminal triple HA fusions of Das2 and Urk1 in separate yeast strains. The immunoblots compare tagged protein abundance relative to tubulin. They do not measure catalytic rates or protein half-lives. |
| das2-daslevels | hdl:1807/105127 https://hdl.handle.net/1807/105127; Section 3.7, pp. 81–82, Figure 17A–B and caption. | supports | Loss of URK1 sharply reduced the Das2 reporter. Loss of FUR1 also lowered it. Panel B plots about half the wild-type signal in the fur1 deletion, whereas the text reports 30% and refers to a panel C. The caption and text give different replicate counts. |
| das2-urklevels | hdl:1807/105127 https://hdl.handle.net/1807/105127; Section 3.7, pp. 83–84, Figure 18 and caption. | supports | The Urk1 reporter remained near wild type after loss of DAS2 and fell after loss of FUR1. The plotted fur1 value is near 40% of wild type, while the text reports 60%. Both indicate a reduction. |
| das2-assembly | hdl:1807/105127 https://hdl.handle.net/1807/105127; Section 3.8, pp. 85–86, Figure 19A–B. | context_only | The proposed model assigns the larger uridine kinase contribution to Das2 and a smaller one to Urk1. Urk1 also has a proposed secondary role in uracil salvage. The proposed complex and its activity diagram are interpretations of the perturbations. |
| das2-equation | RHEA:27651 https://www.rhea-db.org/rhea/27651; Rhea 142 RDF, rh:27650 rh:directionalReaction rh:27651. Sides 27650_L and 27650_R, rh:contains1 and rh:compound. | supports | The approved forward equation consumes one uridine and one GTP and yields one UMP, one GDP and one proton. The two sides balance in elemental composition and charge. |
| das2-citation | RHEA:27651 https://www.rhea-db.org/rhea/27651; Rhea 142 RDF, rh:27650 and rh:27651, rh:citation. Compare rh:28162 and rh:28163. | context_only | Both GTP-dependent kinase entries cite PMID 211379. The two equations distinguish uridine from cytidine. Their shared citation does not identify a yeast enzyme. |
| das2-modelu | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; SBML cytosolic reactions r_1077 and r_1078, geneProductAssociation, species references and bounds. | context_only | Both ATP and GTP can supply phosphate for uridine in the model. Each reaction uses the rule YDR020C or YNR012W. The rule permits either gene alone. It does not encode the observed effect of one gene on the abundance of the other protein. |
| das2-modelc | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; SBML r_4747 and r_0315, species references, geneProductAssociation and notes. | context_only | The ATP and cytidine reaction lists Urk1 or Das2 and cites the 1999 metabolism paper and Kern’s 1990 sequence report. The GTP and cytidine reaction lists only Urk1 and carries confidence level 2. |
| das2-modelcmp | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; SBML r_1703, YKL024C, species s_0434, s_0526, s_0394 and s_0467, and notes. | context_only | The model assigns ATP-dependent phosphorylation of CMP to Ura6 with confidence level zero. This is a model assignment without an enzyme measurement in the entry. |
| das2-release | v9.1.2 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.1.2/model/yeast-GEM.xml; Yeast-GEM v9.1.2 SBML, r_1077, r_1078, r_4747, r_0315 and r_1703 compared to v9.0.2. | context_only | The balances, gene rules, notes and bounds agree across the five reactions in both versions. The repeated assignments share model history. They supply no additional yeast enzyme measurements. |
| das2-deletion | PMID:10649455 https://europepmc.org/article/MED/10649455; Europe PMC MED 10649455, resultList.result[0].abstractText. YDR020c and the four viable deletions in the FY1679 background. | context_only | The chromosome IV screen grouped YDR020c with the viable deletions. The abstract reports no significant differences in the basic phenotypes tested. It does not specify an assay of nucleoside kinase activity or an intracellular metabolite panel. |
| cdp-kinase-pair | DOI:10.1016/0003-9861(91)90129-7 https://www.brenda-enzymes.org/literature.php?e=2.7.4.6&amp;r=642651; BRENDA 2026.1, EC 2.7.4.6, literature 642651, Substrates and Products, ATP + CDP row. | supports | BRENDA lists ATP and CDP as substrates and ADP and CTP as products for the S. cerevisiae kinase studied by Jong and Ma. This annotation links the donor to the acceptor. The row does not identify the strain, enzyme sequence, source of CDP or method of product detection. |
| cdp-kinase-km | DOI:10.1016/0003-9861(91)90129-7 https://www.brenda-enzymes.org/literature.php?e=2.7.4.6&amp;r=642651; BRENDA 2026.1, EC 2.7.4.6, literature 642651, KM Value [mM], two CDP rows and the dCDP row. | supports | One CDP entry specifies ATP as cosubstrate and gives a Km range of 0.26–0.37 mM. A second entry repeats this range with pH 7.6 and 37 °C. The dCDP entry with ATP gives 0.50–0.54 mM. The repeated CDP range within this study cannot establish replication. |
| cdp-kinase-relation | DOI:10.1016/0003-9861(91)90129-7 https://www.brenda-enzymes.org/literature.php?e=2.7.4.6&amp;r=642651; BRENDA 2026.1, literature 642651, bibliographic header and link to PubMed 1659321. | context_only | The annotation cites the 1991 report by Jong and Ma in volume 291, pages 241–246. Its substrate assignments and the separate rankings in the indexed abstract describe the same enzyme study. They supply no independent test of recombinant Ynk1. |
| cdp-kinase-assay | PMID:5806496 https://doi.org/10.1111/j.1432-1033.1969.tb00630.x; Edlund et al., p. 452, activity measurement and unit definition, and p. 454, phosphate incorporation. | supports | The authors defined kinase activity using ATP and dGDP. Separately, they measured incorporation of phosphate from labeled ATP into enzyme from baker’s yeast. The activity assay cannot identify CDP as acceptor for this preparation. |
| cdp-kinase-histidine | PMID:5806496 https://doi.org/10.1111/j.1432-1033.1969.tb00630.x; Edlund et al., pp. 454–455, Dowex-1 separation of the alkaline hydrolysate and Figure 5. | supports | After labeling with ATP, 1-phosphohistidine accounted for 42.9% of the total radioactivity in the alkaline hydrolysate. Paper electrophoresis identified 1-phosphohistidine and orthophosphate as the major breakdown products. The analysis identifies the modified amino acid without locating it in the sequence. |
| cdp-kinase-minor | PMID:5806496 https://doi.org/10.1111/j.1432-1033.1969.tb00630.x; Edlund et al., p. 454, isolation of phosphorylated amino acids and Discussion. | context_only | The hydrolysate also yielded 3-phosphohistidine and phospholysine with 2.7% and 0.9% of total radioactivity, respectively. The authors discuss possible conversion of 1-phosphohistidine to its 3-isomer. The minor signals cannot establish additional catalytic sites. |
| cdp-kinase-mass | PMID:5806496 https://doi.org/10.1111/j.1432-1033.1969.tb00630.x; Edlund et al., p. 454, molar incorporation of labeled phosphate from ATP. | context_only | Two preparations incorporated an estimated 3.5 and 3.6 mol of phosphate per mol of enzyme. The denominator used a molecular mass of 100 kDa assumed from brewer’s yeast. These estimates cannot fix the number of active sites per subunit or establish the assembly of Ynk1. |
| cdp-kinase-readout | DOI:10.1271/bbb1961.47.19 https://www.jstage.jst.go.jp/article/bbb1961/47/1/47_1_19/_pdf; Kohno et al., pp. 19–20, enzyme assays, and pp. 21–22, substrate specificity and Table II. | supports | The authors used a spectrophotometric assay for kinetic measurements. Their chromatographic confirmation by comparison with authentic dUDP concerns the weak dUMP reaction. That result cannot establish direct chromatographic detection of CDP in the ATP and CMP experiment. |
| cdp-kinase-ions | DOI:10.1271/bbb1961.47.19 https://www.jstage.jst.go.jp/article/bbb1961/47/1/47_1_19/_pdf; Kohno et al., p. 22, divalent cation requirement and Table III. | supports | The cation comparison used UMP and ATP. Relative to 100% activity with magnesium, the fraction retained 82% with manganese and 78% with cobalt. The authors did not test CMP in this comparison. These values apply to UMP phosphorylation in the isolated preparation. |
| cdp-kinase-brewer | PMID:14114857 https://www.researchgate.net/publication/348252858_Nucleoside_Triphosphate-Nucleoside_Diphosphate_Transphosphorylase_Nucleoside_Diphosphokinase; Ratliff et al., yeast source in Materials, Table II and footnotes on p. 307, substrate comparison on p. 308. | context_only | The authors used the Anheuser-Busch strain of S. carlsbergensis. They report that CDP accepted phosphate from ATP and dATP. Table II lists ADP for the ATP donor comparison. In the reciprocal test with CTP and labeled ADP, the authors recorded 1,890 counts per minute in ATP and 2,103 in ADP. These measurements cannot assign the reaction to S288C Ynk1. |
| cdp-kinase-commercial | BRENDA https://www.brenda-enzymes.org/literature.php?e=2.7.4.14&amp;r=645149; BRENDA 2026.1, EC 2.7.4.14, literature 645149, CMP substrate and kinetic rows. | context_only | The curated entry pairs ATP with CMP to form ADP and CDP and gives a CMP Km of 0.071 mM. It cites the same 1983 study by Kohno and colleagues. This annotation adds no independent enzyme identification or CDP measurement. |
| fcy1-chem-metal | DOI:10.2210/pdb1ox7/pdb https://files.rcsb.org/download/1OX7.cif.gz; 1OX7, struct_ref_seq, struct_ref_seq_dif and atom_site. Author A Zn402 and B Zn400. Residue positions follow Q12178. | supports | The dimer has a GSS extension on each chain and selenomethionine at seven positions per chain. The zinc nearest His62 ND1, Cys91 SG and Cys94 SG lies 2.07–2.32 Å from these atoms. The nearest water oxygen is 1.98 Å away in A and 1.97 Å away in B. |
| fcy1-chem-second | DOI:10.2210/pdb1ox7/pdb https://files.rcsb.org/download/1OX7.cif.gz; 1OX7, struct.title and atom_site. Distances within author chain A, Zn401 to Zn402, and chain B, Zn403 to Zn400. | supports | A second zinc lies 3.24 Å from the first in chain A and 3.23 Å away in B. Each additional zinc is more than 3.7 Å from all three protein donor atoms. This crystal alone cannot establish the number of catalytic zinc ions in cells. |
| fcy1-chem-hpy | DOI:10.2210/pdb1p6o/pdb https://www.rcsb.org/structure/1P6O; 1P6O, chem_comp_bond for HPY and atom_site for HPY411 in A and HPY410 in B. Minimum distance to either carboxyl oxygen of Glu64 or Glu264. | supports | HPY has a single C4–O4 bond and a double C5–C6 bond. The nearest Glu64 carboxyl oxygen is 2.49 Å from O4 and 2.80 Å from N3 in A. The corresponding distances in B are 2.52 and 2.78 Å. Different carboxyl oxygens face O4 and N3 within each site. |
| fcy1-chem-duc | DOI:10.2210/pdb1uaq/pdb https://files.rcsb.org/download/1UAQ.cif.gz; 1UAQ, entity_poly, struct_ref_seq, chem_comp and chem_comp_bond for DUC. Both chains map to Q12178 residues 1–158. | supports | The DUC component is dihydrouracil with a double C4–O4 bond and a single C5–C6 bond. This differs from the hydroxylated adduct described in the associated article. The component assignment and the interpretation in the paper should be distinguished. |
| fcy1-chem-geometry | DOI:10.2210/pdb1uaq/pdb https://files.rcsb.org/download/1UAQ.cif.gz; 1UAQ, atom_site. Chain A and B Zn200, DUC300 and Glu64. Nearest side-chain carboxyl oxygen for each ligand atom. | supports | The modeled O4 lies 2.06 Å from zinc in A and 2.08 Å in B. The nearest Glu64 oxygen lies 2.60 and 2.45 Å from O4, respectively, and 2.82 and 2.81 Å from N3. These contacts locate the ligand but cannot by themselves assign its bond orders. |
| fcy1-chem-paper | PMID:12637534 https://pubmed.ncbi.nlm.nih.gov/12637534/; Printed pp. 19113–19114, inhibitor binding discussion, and p. 19115, Figure 3. | supports | The authors interpret density at position 4 as a hydroxyl on the hydrated inhibitor. They place its oxygen next to zinc. The experiment used 2-hydroxypyrimidine as the inhibitor, so the observed complex does not directly show cytosine deamination. |
| fcy1-chem-relay | PMID:12637534 https://pubmed.ncbi.nlm.nih.gov/12637534/; Printed pp. 19114 and 19116, proposed mechanism from activation of water through product release. | supports | The authors propose that Glu64 transfers a proton from zinc-bound water to cytosine N3. Attack at C4 gives a tetrahedral species. A further proton transfer through Glu64 to the departing amino group would assist C–N cleavage. These events were inferred from a complex with an inhibitor. |
| fcy1-chem-calculation | PMID:15535715 https://pubmed.ncbi.nlm.nih.gov/15535715/; Sklenak et al., indexed abstract, proposed reaction sequence and oxygen exchange. | supports | The ONIOM calculation places N3 protonation before attack by zinc-bound hydroxide at C4, followed by C4–N4 cleavage. The authors also model oxygen exchange during uracil release. Their calculation does not trace individual oxygen atoms in yeast. |
| fcy1-chem-nmr | PMID:22208667 https://pmc.ncbi.nlm.nih.gov/articles/PMC3272785/; PMC3272785, Results, section 2, Figure 2, and Discussion on hydration of 5FPy. | supports | The fluorine NMR shift of bound 5FPy was interpreted as hydration with wild-type enzyme and lack of hydration with E64A. This comparison supports a role for Glu64 in hydration of an inhibitor. It does not directly observe proton transfer during turnover of cytosine. |
| fcy1-chem-preparation | PMID:22208667 https://pmc.ncbi.nlm.nih.gov/articles/PMC3272785/; PMC3272785, Results, section 1 and Table 1, plus Expression and Purification. | supports | The investigators detected a contribution from bacterial cytosine deaminase and described a purification using a removable His tag. The kinetic comparison in Table 1 uses 5-fluorocytosine. The activity of this preparation cannot be read as a rate for cytosine. |
| fcy1-chem-kinetic | UniProtKB:Q12178 https://rest.uniprot.org/uniprotkb/Q12178.json; Q12178, Biophysicochemical properties, kinetic parameters and turnover note citing PMID 15823054. | supports | The reviewed entry lists a Michaelis constant of 1.1 mM and turnover of 91 per second for cytosine. It gives separate values for 5-fluorocytosine. The distinction comes from the curated entry. The original kinetic table was unavailable for comparison. |
| fcy1-chem-release | PMID:15823054 https://pubmed.ncbi.nlm.nih.gov/15823054/; Yao et al., indexed abstract, substrate identity and transient kinetic and NMR results. | supports | The paper identifies cytosine and uracil as the natural substrate and product. Its transient measurements and NMR analysis concern the fluorinated pair. The authors assign slow release to 5-fluorouracil in that series. The abstract does not establish slow release of uracil. |
| fcy1-chem-atlas | M-CSA:636 https://www.ebi.ac.uk/thornton-srv/m-csa/entry/636/; Entry 636, Q12178, reference structure and mechanism introduction. | context_only | The atlas uses 1UAQ and proposes water activation and N3 protonation before nucleophilic attack at C4. It is a synthesis of earlier interpretations. Its choice of structure cannot resolve the difference between the DUC component and the hydrated adduct described in the paper. |
| ura6-pocket-claim | PMID:42177801 https://doi.org/10.1002/bit.70247; Table 1, G row, ScURA6 column and footnote d. Results, specificity comparison and discussion of Figure S5a–d. | context_only | The authors report no detectable ScURA6 activity with GMP under the assay conditions. Table 1 gives a detection limit below 0.05 U/mg. They propose that guanine would clash with the pocket and that adenine, uracil and cytosine fit. This analysis does not test ATP with CMP. |
| ura6-pocket-panels | DOI:10.1002/bit.70247 https://pmc-oa-opendata.s3.amazonaws.com/PMC13397275.1/BIT-123-2180-s002.pdf; Supplement p. 11, Figure S5a–d, residue labels and color key. | supports | Cyan panels a and d label Ile75, Val76, Gly104 and Gln111. Pink panels b and c label Ile64, Val65, Gly90 and Asn97. The caption assigns pink to yeast and cyan to Dictyostelium. The deposited residues give the opposite assignment. |
| ura6-pocket-model | DOI:10.1002/bit.70247 https://pmc-oa-opendata.s3.amazonaws.com/PMC13397275.1/BIT-123-2180-s002.pdf; Supplement p. 11, Figure S5b–d, ligand drawings and legend. | supports | Panel b cites 1UKD. Panel c replaces a carbonyl with an amino group on the same illustrated scaffold. The caption calls this C5. Panel d replaces ADP with GDP and rotates Gln111. Both substitutions are models. |
| ura6-pocket-yeast | DOI:10.2210/pdb1uky/pdb https://www.rcsb.org/structure/1UKY; 1UKY, entity_src_gen, struct_ref_seq and atom_site. Author chain A, residues 75, 76, 104 and 111, ADP205 and ADP206. | supports | The P15700 chain has Ile75, Val76, Gly104 and Gln111. ADP206 N6 lies 2.93 Å from Gly104 O and 3.24 Å from Gln111 OE1. The file models ADP at both sites. Neither ligand is a pyrimidine. |
| ura6-pocket-yeast2 | DOI:10.2210/pdb1ukz/pdb https://www.rcsb.org/structure/1UKZ; 1UKZ, struct_ref_seq and atom_site. Author chain A, ADP205, AMP206 and the base contacts of AMP206. | supports | The second yeast structure has Ile75, Val76, Gly104 and Gln111. AMP206 N6 lies 2.83 Å from Gly104 O and 3.00 Å from Gln111 OE1. The partner is ADP. These distances describe adenine recognition. |
| ura6-pocket-species | DOI:10.2210/pdb1uke/pdb https://files.rcsb.org/download/1UKE.cif; 1UKE, pdbx_database_PDB_obs_spr, entity_src_gen, struct_ref_seq and atom_site, author chain A. | supports | 1UKE superseded 1UKD on 29 April 1998. The protein is Dictyostelium discoideum P20425. It has Ile64, Val65, Gly90 and Asn97. Ligand UP5 at residue 195 links adenosine and uridine through five phosphates. |
| ura6-pocket-bonds | DOI:10.2210/pdb1uke/pdb https://files.rcsb.org/download/1UKE.cif; 1UKE, chem_comp_bond for UP5 and atom_site for UP5 195, waters 199 and 200 and Gly90. | supports | The base has a C4U=O4U bond, a C5U=C6U bond and hydrogen on C5U. O4U lies 2.86 and 3.17 Å from the two water oxygens and 3.39 Å from Gly90 O. The carbonyl corresponding to the amino group in cytosine is at C4. |
| ura6-pocket-inhibitor | PMID:8703943 https://pubmed.ncbi.nlm.nih.gov/8703943/; Author abstract, water contacts and comparison with the yeast complex. | context_only | The authors describe two waters near the uracil base and implicate Asn97 in positioning them. They interpret the linked inhibitor in the Dictyostelium enzyme as closer to ADP and UDP than to ATP and UMP. The comparison uses a separate yeast structure with ADP. |
| ura6-pocket-cmp | DOI:10.2210/pdb2ukd/pdb https://files.rcsb.org/download/2UKD.cif; 2UKD, entity_src_gen, struct_ref_seq, chem_comp_bond and atom_site. Author A, ADP195 and cytidine 5′-monophosphate C5P196. | supports | The Dictyostelium P20425 complex contains separate ADP and CMP molecules. CMP N4 is bonded to C4 and lies 2.85 Å from Gly90 O and 3.17 Å from Asn97 OD1. The CMP amino group thus lies close to the protein in this crystal. |
| ura6-pocket-transfer | PMID:9280438 https://pubmed.ncbi.nlm.nih.gov/9280438/; Author abstract, substrate pairs and interpretation of transition state analogues. | context_only | The authors assign ATP-dependent UMP and CMP phosphorylation and propose associative transfer for Dictyostelium discoideum kinase. Their enzyme is distinct from the yeast protein. |
| ura6-pocket-coord | DOI:10.2210/pdb1uke/pdb https://files.rcsb.org/download/1UKE.cif; 1UKE, atom_site. Oxygen atoms within 2.5 Å of Mg196 in author chain A. | context_only | The magnesium neighbors are UP5 O2B and O2G and four water oxygens at 2.25–2.39 Å. This coordination sphere belongs to the Dictyostelium inhibitor complex. |
| ura6-pocket-coord2 | DOI:10.2210/pdb2ukd/pdb https://files.rcsb.org/download/2UKD.cif; 2UKD, atom_site. Oxygen atoms within 2.5 Å of Mg500 in author chain A. | context_only | ADP195 O2B and five water oxygens lie 2.26–2.39 Å from magnesium in the Dictyostelium ADP and CMP complex. This gives no metal count for yeast Ura6. |
| ura6-pocket-metal | DOI:10.2210/pdb1uky/pdb https://www.rcsb.org/structure/1UKY; 1UKY, atom_site, element and component inventory for the yeast complex. | supports | The deposited ADP complex contains no modeled magnesium ion. This observation does not test the requirement for a divalent cation during turnover. |
| ura6-pocket-mixed | PMID:7877173 https://pubmed.ncbi.nlm.nih.gov/7877173/; Author abstract, cocrystallization with ATP or ADP. | supports | The ATP experiment yielded ADP at the ATP site and a mixture of AMP and ADP at the monophosphate site. The ADP experiment gave ADP and AMP. Neither observation identifies the product of a reaction with CMP. |
| ura6-pocket-archived | archive-1UKD https://files.wwpdb.org/pub/pdb/data/structures/obsolete/mmCIF/uk/1ukd.cif.gz; Archived PDBx/mmCIF, entity_src_gen, struct_ref_seq, pdbx_database_PDB_obs_spr and atom_site. Compare UP5 195 with 1UKE. | context_only | The obsolete file names Dictyostelium discoideum and P20425. All 76 UP5 atom positions match 1UKE despite changes in atom names. The old file lacks the magnesium site present in 1UKE. These are versions of one experiment. |
| ura6-pocket-hybrid | PMID:12045196 https://pubmed.ncbi.nlm.nih.gov/12045196/; Indexed author abstract, Ura6 and Aky2 chimeras. | context_only | The imported Ura6 mutant has helix 5 from Aky2. The result concerns targeting of a hybrid protein. It cannot establish mitochondrial turnover by native Ura6 or identify a phosphate donor. |
| ura6-pocket-amp | PMID:8537371 https://pubmed.ncbi.nlm.nih.gov/8537371/; Indexed author abstract, substrate specificity of the active AKY3 allele. | context_only | The reported GTP and ITP donors were tested with AMP and the encoded Aky3 protein. This gives no evidence for cytidine with Urk1 or CMP with Ura6. |
| ura6-donor-identity | UniProtKB:P15700 https://rest.uniprot.org/uniprotkb/P15700.json; Reviewed entry v218, genes[0], organism.taxonId and uniProtKBCrossReferences[23]. | supports | The S288C URA6 entry lists SOC8 as a synonym, YKL024C as the locus and S000001507 as its SGD accession. |
| ura6-donor-preparation | PMID:8391780 https://pubmed.ncbi.nlm.nih.gov/8391780/; Indexed abstract, opening sentences on SOC8, URA6 and purification. | supports | The authors identify SOC8 as allelic with URA6 and report purification of the yeast UMP kinase to homogeneity. The abstract does not identify the preparation as S288C. |
| ura6-donor-assignment | DOI:10.1006/abbi.1993.1339 https://www.brenda-enzymes.org/literature.php?e=2.7.4.B1&amp;r=663751; Literature 663751, PubMed link, Organism, Purification and Molecular Weight tables. | supports | BRENDA links the report to PMID 8391780 and assigns the yeast enzyme to P15700. It lists a 25 kDa monomer by SDS-PAGE. This database assignment refers to the same preparation described in the paper. |
| ura6-donor-acceptor | PMID:8391780 https://pubmed.ncbi.nlm.nih.gov/8391780/; Indexed abstract, phosphate acceptors and donor ranking. | supports | UMP and dUMP supported high activity. The list of other acceptors includes GMP and dGMP. The abstract gives no CMP measurement. ATP and dATP were the best phosphate donors. |
| ura6-donor-rates | PMID:8391780 https://pubmed.ncbi.nlm.nih.gov/8391780/; Indexed abstract, two sentences comparing alternative phosphate donors. | supports | The authors place GTP with three deoxynucleotides in a group giving 30–50% activity. They report 10–14% for CTP and UTP. These ranges do not supply separate point estimates for each donor. |
| ura6-donor-class | GO:0019205 https://www.ebi.ac.uk/QuickGO/term/GO:0019205; QuickGO results[0], id, name, aspect and definition.text. | supports | This molecular function covers transfer of phosphate to a nucleotide or another nucleobase-containing substrate. The definition names ATP and GTP as common donors. It does not restrict the donor to ATP. |
| ura6-donor-atpclass | GO:0033862 https://www.ebi.ac.uk/QuickGO/term/GO:0033862; QuickGO results[0], definition.text and definition.xrefs. | supports | GO defines UMP kinase activity with ATP and UMP as substrates and ADP and UDP as products. This term specifies the ATP reaction. |
| ura6-donor-atp | DOI:10.1006/abbi.1993.1339 https://www.brenda-enzymes.org/literature.php?e=2.7.4.B1&amp;r=663751; Literature 663751, Substrates and Products, ATP + UMP row, substrates, comment and products. | supports | The curated ATP and UMP pair gives ADP and UDP. One row specifies pH 7.5, 7.5 mM magnesium and 30 °C. The separate donor rows do not repeat those conditions. |
| ura6-donor-gtp | DOI:10.1006/abbi.1993.1339 https://www.brenda-enzymes.org/literature.php?e=2.7.4.B1&amp;r=663751; Literature 663751, Substrates and Products, GTP + UMP row, substrates, comment and products. | supports | With GTP as donor and UMP as acceptor, the database lists GDP and UDP. The rate falls in the range of 30–50% of the activity with ATP or dATP. |
| ura6-donor-ctp | DOI:10.1006/abbi.1993.1339 https://www.brenda-enzymes.org/literature.php?e=2.7.4.B1&amp;r=663751; Literature 663751, Substrates and Products, CTP + UMP row, substrates, comment and products. | supports | The CTP and UMP row lists CDP and UDP. The CTP donor belongs to the group at 10–14% of the activity with ATP or dATP. The cytidine nucleotide loses a phosphate in this reaction. |
| ura6-donor-utp | DOI:10.1006/abbi.1993.1339 https://www.brenda-enzymes.org/literature.php?e=2.7.4.B1&amp;r=663751; Literature 663751, Substrates and Products, UTP + UMP row, substrates, comment and products. | supports | BRENDA pairs UTP with UMP and lists UDP twice as product. UTP belongs to the group at 10–14% of the activity with ATP or dATP. |
| ura6-donor-boundary | DOI:10.1006/abbi.1993.1339 https://www.brenda-enzymes.org/literature.php?e=2.7.4.B1&amp;r=663751; Literature 663751, all 16 rows of Substrates and Products. | context_only | The table distinguishes GTP with UMP from ATP with GMP. It lists neither cytidine with GTP nor CMP with ATP. The table does not establish a detection limit for either missing combination. |
| ura6-donor-metal | DOI:10.1006/abbi.1993.1339 https://www.brenda-enzymes.org/literature.php?e=2.7.4.B1&amp;r=663751; Literature 663751, Metals/Ions, Mg2+, Mn2+, Co2+ and Cd2+ rows. | supports | At 7.5 mM the database reports 100% activity with either magnesium or manganese and 99% with cobalt. It reports no activity with cadmium at that concentration. |
| ura6-donor-inhibit | DOI:10.1006/abbi.1993.1339 https://www.brenda-enzymes.org/literature.php?e=2.7.4.B1&amp;r=663751; Literature 663751, Inhibitors, two entries. | supports | The curated inhibitor list includes N-ethylmaleimide and 5,5′-dithiobis(2-nitrobenzoic acid). Neither row identifies the modified residue. |
| ura6-donor-locations | PMID:8391780 https://pubmed.ncbi.nlm.nih.gov/8391780/; Indexed abstract, subcellular localization results. | supports | The authors assigned approximately 80% of yeast UMP kinase to the cytoplasm and 20% to the nucleus. They did not detect a mitochondrial pool. These percentages do not distinguish donor-specific activities. |
| ura6-donor-specificity | GO:7770148 https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A7770148; QuickGO results[0], name and definition.text. | context_only | This term describes phosphorylation of a residue in tRNA. The yeast assay used free UMP. The broader nucleotide kinase class leaves the donor open, and the assay rows supply the specificity. |
| pho8-pyrimidines-rny | UniProtKB:Q02933 https://rest.uniprot.org/uniprotkb/Q02933.json; Entry 163, genes[0], organism and uniProtKBCrossReferences[19]. | supports | The reviewed S288C entry links RNY1 at YPL123C to SGD S000006044 and identifies its product as a T2-like ribonuclease. This reference does not establish the sequence of the X2180 allele. |
| pho8-pyrimidines-pho | UniProtKB:P11491 https://rest.uniprot.org/uniprotkb/P11491.json; Entry 217, genes[0], organism and uniProtKBCrossReferences[21]. | supports | The S288C PHO8 locus YDR481C maps to SGD S000002889 and encodes the repressible alkaline phosphatase. PHM8 encodes a separate enzyme. |
| pho8-pyrimidines-class | GO:0004540 https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0004540; QuickGO, GO:0004540, name and definition. | supports | RNA nuclease activity cleaves phosphodiester bonds in RNA. The function does not specify a sequence preference or the size of the fragments. |
| pho8-pyrimidines-compartment | GO:0005773 https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0005773; QuickGO, GO:0005773, term name, aspect and definition. | supports | The vacuole term denotes the organelle. It allows a compartment assignment without specifying membrane orientation or a site of cleavage within the organelle. |
| pho8-pyrimidines-polymer | CHEBI:33697 https://www.ebi.ac.uk/chebi/CHEBI:33697; ChEBI 255, CHEBI:33697, label and definition. | supports | The RNA class comprises polymers of ribonucleotides linked by phosphodiester bonds. The class permits a mixed RNA substrate without specifying a transcript. |
| pho8-pyrimidines-isomers | CHEBI:33697 https://www.ebi.ac.uk/chebi/CHEBI:33697; ChEBI 255, CHEBI:60784 and CHEBI:57865, labels, charges, molecular formulae and InChIKeys. | supports | Uridine 3′-monophosphate and uridine 5′-monophosphate have the same formula and charge in the graph. Their distinct InChIKeys distinguish the attachment sites. A measurement of one pool cannot stand for the other. |
| pho8-pyrimidines-substrates | RHEA:27891 https://www.rhea-db.org/rhea/27891; Rhea 142, reaction 27891, side 27890_L, compounds 6282 and 1283. | supports | The hydrolysis consumes one 3′-UMP and one water. The nucleotide maps to CHEBI:60784. The 5′ isomer represented in reaction 29360 is a different substrate. |
| pho8-pyrimidines-products | RHEA:27891 https://www.rhea-db.org/rhea/27891; Rhea 142, reaction 27891, side 27890_R, compounds 4178 and 5518. | supports | The products are one uridine and one phosphate. Rhea maps these to CHEBI:16704 and CHEBI:43474. The equation alone does not identify a yeast enzyme. |
| pho8-pyrimidines-series | DOI:10.15252/embj.201489083 https://pmc.ncbi.nlm.nih.gov/articles/PMC4337068/; Results, first metabolome comparison, and Figure 3 legend. | supports | Huang and colleagues derived the strains from S. cerevisiae X2180. They compared wild type and three deletion strains during nitrogen starvation. Figure 3 shows triplicate measurements normalized to the wild-type peak for each metabolite. |
| pho8-pyrimidines-three | DOI:10.15252/embj.201489083 https://pmc.ncbi.nlm.nih.gov/articles/PMC4337068/; Figure 3C, 3′-UMP panel and legend, right axis for pho8Δ. | supports | The pho8 deletion produced a marked accumulation of intracellular 3′-UMP. The bars at two and three hours read about 20 and just under 30 on the separate right axis. The wild-type signal peaked early and declined. These are approximate relative intensities. |
| pho8-pyrimidines-five | DOI:10.15252/embj.201489083 https://pmc.ncbi.nlm.nih.gov/articles/PMC4337068/; Figure 3B and Results comparing 5′ and 3′ nucleotides. | supports | In pho8Δ the 5′-UMP signal approached three on its own normalized scale at two and three hours. The 5′-CMP signal remained below two. The different normalizations preclude comparing absolute amounts across metabolites. |
| pho8-pyrimidines-missing | DOI:10.15252/embj.201489083 https://pmc.ncbi.nlm.nih.gov/articles/PMC4337068/; Results, paragraph introducing Figure 3C, and Figure 6A. | context_only | The authors lacked a satisfactory standard for 3′-CMP. The metabolic scheme shows its conversion to cytidine, but the 3′-nucleotide measurements cover AMP, GMP and UMP only. |
| pho8-pyrimidines-nucleosides | DOI:10.15252/embj.201489083 https://pmc.ncbi.nlm.nih.gov/articles/PMC4337068/; Figure 3A, cytidine and uridine panels. | supports | Cytidine and uridine rose transiently in wild type. Both responses were much smaller in the atg2, rny1 and pho8 deletions. These intracellular measurements do not distinguish direct conversion from changes in production or consumption elsewhere. |
| pho8-pyrimidines-rny_loss | DOI:10.15252/embj.201489083 https://pmc.ncbi.nlm.nih.gov/articles/PMC4337068/; Figure 3C, left axis, and Results on Rny1. | supports | Loss of Rny1 abolished the transient rise of 3′ nucleotides during nitrogen starvation. The 3′-UMP profile stayed near baseline, as in cells lacking Atg2. Loss of Pho8 produced the opposite pattern. |
| pho8-pyrimidines-rna_load | DOI:10.15252/embj.201489083 https://pmc.ncbi.nlm.nih.gov/articles/PMC4337068/; Figure 4C and accompanying Results, GR Green and FM4-64 at two hours. | supports | During nitrogen starvation, cells lacking Rny1 retained a strong nucleic acid signal in the vacuole. Additional deletion of ATG2 abolished the signal. The authors attribute the accumulated material to RNA delivered by autophagy. |
| pho8-pyrimidines-controls | DOI:10.15252/embj.201489083 https://pmc.ncbi.nlm.nih.gov/articles/PMC4337068/; Results discussing Supplementary Figure S2B–C. | supports | The authors report normal delivery of GFP-Atg8 to vacuoles in both the rny1 and pho8 deletions. They also report preserved alkaline phosphatase reporter activity in the rny1 deletion. These controls address defects in autophagic delivery. |
| pho8-pyrimidines-tags | DOI:10.15252/embj.201489083 https://pmc.ncbi.nlm.nih.gov/articles/PMC4337068/; Figure 4A–B and Results on tagged Rny1 and Pho8. | supports | Chromosomal C-terminal GFP fusions expressed from the native promoters gave vacuolar signals in growing and nitrogen-starved cells. Blots showed substantial release of GFP from both proteins. Fluorescence alone cannot specify the location of an intact enzyme. |
| pho8-pyrimidines-route | DOI:10.15252/embj.201489083 https://pmc.ncbi.nlm.nih.gov/articles/PMC4337068/; Discussion, opening paragraph and interpretation of Figure 3C. | supports | The authors place Rny1 cleavage of RNA before Pho8 removal of phosphate from 3′ nucleotides in the vacuole. This sequence accounts for the opposing deletion effects. It does not require a physical complex between the enzymes. |
| pho8-pyrimidines-pools | DOI:10.15252/embj.201489083 https://pmc.ncbi.nlm.nih.gov/articles/PMC4337068/; Figure 6B, caption and Results giving the two-hour concentrations. | context_only | The authors estimate about 60 μM uridine and 20 μM cytidine inside wild-type cells at two hours. Neither nucleoside rose appreciably in the atg2 deletion. These estimates apply to whole cells and provide no transport rate. |
| pho8-pyrimidines-urh | DOI:10.15252/embj.201489083 https://pmc.ncbi.nlm.nih.gov/articles/PMC4337068/; Results following Figure 6C, discussion of Supplementary Figure S4B–C. | supports | The authors report lower uracil in the urh1 deletion and a cytosolic Urh1 reporter in both growing and nitrogen-starved cells. Their assay did not detect cytosine. It cannot separate the contributions of cytidine and uridine to uracil. |
| pho8-pyrimidines-rescue | PMID:42786977 https://pmc.ncbi.nlm.nih.gov/articles/PMC13824786/; Results section on RNase T2 rescue, Figure 4a and Supplementary Figure 3 discussion. | context_only | Kee and colleagues found that plasmid expression of RNY1 restored PHO84 RNA levels in rny1Δ cells. The catalytic histidine variant failed to rescue despite similar transcript levels. Equal protein stability was assumed. The reporter did not measure a pyrimidine product. |
| ynk1-cdp-template | DOI:10.18154/RWTH-2026-01221 https://doi.org/10.18154/RWTH-2026-01221; Section 2.2.1, Genes and plasmids, and Table 2-1, CDPK row. | supports | Frohnmeyer identifies UniProt P36010 as the source protein for the S. cerevisiae CDP kinase construct (ScCDPK). The gene design specifies a C-terminal His₆ tag and omits the PelB leader. Table 2-1 lists the yeast enzyme under EC 2.7.4.6. |
| ynk1-cdp-host | DOI:10.1016/j.jbiotec.2024.09.001 https://ars.els-cdn.com/content/image/1-s2.0-S0168165624002384-mmc1.pdf; Table S1, p. 1, ScCDPK and EcCMPK rows and footnote a. | supports | The authors list ScCDPK as a 17.2 kDa His₆-tagged kinase of S. cerevisiae origin produced in E. coli BL21(DE3). They list the upstream CMP kinase as a separate E. coli enzyme. The production host does not identify a yeast compartment. |
| ynk1-cdp-isolation | PMID:39241966 https://doi.org/10.1016/j.jbiotec.2024.09.001; Section 2.1, enzyme production and protein recovery. | supports | The authors produced recombinant enzymes in E. coli and purified them by nickel affinity chromatography. They dialyzed the preparations and measured protein by the Bradford assay. |
| ynk1-cdp-peaks | PMID:39241966 https://doi.org/10.1016/j.jbiotec.2024.09.001; Section 2.4, sugar and nucleotide kinase assays. | supports | The ScCDPK assay used 5 mM CDP, 5 mM ATP and 10 mM MgCl₂. The authors quantified ATP and ADP peaks by multiplexed capillary electrophoresis. They do not specify a separate CTP measurement for this isolated kinase assay. |
| ynk1-cdp-atp | PMID:39241966 https://doi.org/10.1016/j.jbiotec.2024.09.001; Section 2.6, kinetic assays for EcCMPK and ScCDPK. | supports | The authors varied ATP from 0.25 to 10 mM at 2.5 mM CDP with purified ScCDPK and 10 mM MgCl₂ at pH 8. The preceding CMP assay used the bacterial kinase. |
| ynk1-cdp-pair | DOI:10.18154/RWTH-2026-01221 https://doi.org/10.18154/RWTH-2026-01221; Section 2.7.4, Table 2-7 and Figure 3-41. See the attribution before the kinetic comparison and the 2024b reference. | context_only | In separate ScCDPK series, Kodra varied either CDP or ATP while holding the other substrate at 2.5 mM. Frohnmeyer identifies Figure 3-41 as the published kinetic experiment. The dissertation and article therefore describe overlapping evidence. |
| ynk1-cdp-curve | DOI:10.1016/j.jbiotec.2024.09.001 https://ars.els-cdn.com/content/image/1-s2.0-S0168165624002384-mmc1.pdf; Figure S1E–F, p. 7, substrate axes and printed fits. See Table S3 on p. 6. | supports | The fitted CDP series gives an apparent Km of 1.2 mM and Vmax of 1,700 U/mg. The ATP series gives 0.28 mM and 1,000 U/mg. Table S3 agrees on both Km values. These fits vary one substrate at a time. |
| ynk1-cdp-conflict | DOI:10.1016/j.jbiotec.2024.09.001 https://ars.els-cdn.com/content/image/1-s2.0-S0168165624002384-mmc1.pdf; Supplemental Results, p. 5, paragraph on the two kinases, compared with Table S3 and Figure S1F. | context_only | The prose assigns 1.2 mM to both substrates. The table and the ATP panel give 0.28 mM for ATP. Two ATP points lie above the fitted maximum. The conflicting descriptions do not establish equal affinities. |
| ynk1-cdp-conditions | DOI:10.18154/RWTH-2026-01221 https://doi.org/10.18154/RWTH-2026-01221; Section 2.7.4, Table 2-7, Figure 3-41 caption and Table 3-24, ScCDPK. | context_only | Table 3-24 gives 1.2 mM for CDP and 0.28 mM for ATP. Table 2-7 specifies 20 mM MgCl₂ in Tris at 30 °C. The figure caption instead specifies 5 mM MgCl₂ in HEPES at 37 °C. The exact conditions for the plotted rates are uncertain. |
| ynk1-cdp-ions | DOI:10.18154/RWTH-2026-01221 https://doi.org/10.18154/RWTH-2026-01221; Results following Figure 3-40 and caption to Figure S29B, comparison of divalent ions. | supports | With ATP and CDP, ScCDPK activity was highest with magnesium, followed by manganese. The authors report residual activity with cobalt, nickel and calcium. Each assay included 5 mM of the tested ion. These comparisons do not establish exclusive use of magnesium. |
| ynk1-cdp-inhibition | DOI:10.18154/RWTH-2026-01221 https://doi.org/10.18154/RWTH-2026-01221; Text following Figure 3-41 and Figure S31B caption. Panel A concerns the bacterial CMP kinase. | supports | At 2.5 mM each ATP and CDP, the authors varied ADP from 0 to 10 mM with 5 mM MgCl₂. They report 66% residual ScCDPK activity at 1 mM ADP and about 10% above 5 mM ADP. Panel B sets 1,228 U/mg to 100%. |
| ynk1-cdp-cascade | PMID:39241966 https://doi.org/10.1016/j.jbiotec.2024.09.001; Section 3.3, CMP-Neu5Ac production from CMP, and Scheme S1 as described in the text. | supports | The authors assign ATP-dependent conversion of CMP to CDP to EcCMPK and conversion of CDP to CTP to ScCDPK. The next enzyme consumes CTP to make CMP-Neu5Ac. The cascade starts with CMP and uses a bacterial enzyme for the first phosphorylation. |
| ynk1-cdp-product | DOI:10.1016/j.jbiotec.2024.09.001 https://ars.els-cdn.com/content/image/1-s2.0-S0168165624002384-mmc1.pdf; pp. 8–9, batch assay, Figure S2 and Table S4. | supports | The mixture containing the two kinases and a CTP-dependent synthetase yielded CMP-Neu5Ac from CMP, ATP and N-acetylneuraminic acid. Figure S2 follows CMP-Neu5Ac concentration. This readout supports CTP supply indirectly and does not resolve the isolated kinase products. |
| ynk1-cdp-thesis-design | DOI:10.18154/RWTH-2026-01221 https://doi.org/10.18154/RWTH-2026-01221; Section 2.2.1 and appendix entries for ScCDPK and SeManC. | context_only | The extracted appendix repeats P36010 next to SeManC. The gene design assigns P26404 to SeManC and P36010 to ScCDPK. The ScCDPK text supports fragments matching the yeast protein but cannot verify the complete insert. |
| ynk1-cdp-coupled-readout | DOI:10.1016/j.jbiotec.2024.09.001 https://ars.els-cdn.com/content/image/1-s2.0-S0168165624002384-mmc1.pdf; Figure S2 and Table S4, p. 9, final product concentrations. | context_only | The two reported endpoint concentrations of 4.15 and 8.75 mM refer to CMP-Neu5Ac. They cannot be used as measurements of free CTP in the kinase assay. |
| fur4-feedback-fusion | PMID:23305501 https://pmc.ncbi.nlm.nih.gov/articles/PMC3594327/; Yeast Strains and Plasmids, Table 3, pJK19, pJK28 and pJK30. | supports | The microscopy experiments used CUP1-driven Fur4 fused to GFP. Table 3 assigns pJK19 to the wild-type fusion, pJK28 to K272A and pJK30 to the N-terminal deletion. The growth assays used a different promoter. |
| fur4-feedback-dosage | PMID:23305501 https://pmc.ncbi.nlm.nih.gov/articles/PMC3594327/; Table 3, pMB449, pJK37 and JKY7. Results, Cytoplasmic uracil causes Fur4 downregulation. | supports | The authors compared high-copy FUR1 with a separate strain carrying both a CDD1 deletion and high-copy FCY1. The FUR1 and FCY1 constructs used their respective promoters on pRS425. The combined perturbation does not isolate the effect of FCY1. |
| fur4-feedback-ratio | PMID:23305501 https://pmc.ncbi.nlm.nih.gov/articles/PMC3594327/; Fluorescence microscopy and Figure 3D–E, methods and legend. | context_only | For each condition the authors measured 50 cells. They compared signal inside a boundary drawn six pixels in from the cell outline with total fluorescence. Figure 3E groups these ratios into bins. Cytoplasmic background contributes to the internal signal. |
| fur4-feedback-baseline | PMID:23305501 https://pmc.ncbi.nlm.nih.gov/articles/PMC3594327/; Figure 3D–E, control panels at zero minutes and corresponding Results. | supports | Without added cytosine or uracil, Fur4-GFP was concentrated at the cell surface in all three backgrounds. The strain with extra FUR1 showed a shift toward lower internal fractions even before addition of a base. |
| fur4-feedback-uracil | PMID:23305501 https://pmc.ncbi.nlm.nih.gov/articles/PMC3594327/; Figure 3D–E, 5 mg/L uracil for 60 minutes. | supports | Uracil shifted Fur4-GFP toward the cell interior in all three backgrounds. The most populated bins were centered at 0.9 in wild type, 0.7 with CDD1 deleted and extra FCY1, and 0.5 with extra FUR1. These centers describe the distributions and are not mean ratios. |
| fur4-feedback-cytosine | PMID:23305501 https://pmc.ncbi.nlm.nih.gov/articles/PMC3594327/; Figure 3D–E, 5 mg/L cytosine for 60 minutes. | supports | Cytosine caused partial redistribution of wild-type Fur4-GFP. The fraction of cells in the highest internal-signal bin was larger with CDD1 deleted and extra FCY1 than in wild type. Extra FUR1 shifted most cells into the bins centered at 0.3 and 0.5. |
| fur4-feedback-mixture | PMID:23305501 https://pmc.ncbi.nlm.nih.gov/articles/PMC3594327/; Results, Cytoplasmic uracil causes Fur4 downregulation, mixed-cell control described for Figure S1E. | context_only | The authors report no downregulation in a mixture of wild-type cells carrying the reporter and separate cells with CDD1 deleted and extra FCY1. This argues against secretion and reuptake of uracil as the sole explanation for the strong response in the combined strain. The supplement was unavailable for direct inspection. |
| fur4-feedback-k272a | PMID:23305501 https://pmc.ncbi.nlm.nih.gov/articles/PMC3594327/; Figure 3A and D, K272A and wild-type Fur4-GFP. | supports | The K272A reporter retained a peripheral signal after uracil exposure and responded poorly to cytosine even in cells with CDD1 deleted and extra FCY1. The experiment tests redistribution. It does not measure binding to the cytoplasmic side of Fur4. |
| fur4-feedback-retention | PMID:23305501 https://pmc.ncbi.nlm.nih.gov/articles/PMC3594327/; Figures 2A and 3A, wild-type, ΔN60, K38,41R and K272A reporters. | supports | After 60 minutes with 20 mg/L uracil, wild-type Fur4-GFP moved from the cell surface to internal structures. Removing the first 60 residues or replacing Lys38 and Lys41 with arginine preserved the surface signal. The K272A substitution also impaired the response. |
| fur4-feedback-assay | PMID:23305501 https://pmc.ncbi.nlm.nih.gov/articles/PMC3594327/; Figure 2A–B, ΔN60, and Uracil uptake assay. | supports | The ΔN60 fusion remained at the surface after peroxide treatment. In a separate assay, peroxide-treated cells accumulated much less uracil over ten minutes than controls. The authors measured uracil in extracts by HPLC. A surface signal alone cannot establish transport activity. |
| fur4-feedback-model | PMID:23305501 https://pmc.ncbi.nlm.nih.gov/articles/PMC3594327/; Figure 3C and Results, Cytoplasmic uracil causes Fur4 downregulation, first paragraph. | context_only | The authors proposed that increasing Fur1 would divert free uracil into UMP. The microscopy experiment did not measure either metabolite. The arrows for interconversion in Figure 3C are a model and do not establish reverse deaminase activity. |
| fur4-feedback-blot | PMID:10074071 https://pmc.ncbi.nlm.nih.gov/articles/PMC93577/; Figure 1, lanes 8–13 and legend, NC122sp6. | supports | With multicopy FUR4 under its own promoter the immunoblot signal was weaker in cells grown with uracil or cytosine than in the unsupplemented control. The K272E variant showed little change. The comparison measured steady-state protein abundance. |
| fur4-feedback-rna | PMID:10074071 https://pmc.ncbi.nlm.nih.gov/articles/PMC93577/; Figure 2A–B, lanes 6–8 and 11–12. | supports | In cells carrying multicopy FUR4, the FUR4 transcript normalized to ACT1 fell to about half of control with either base. In the centromeric GAL10 construct the uracil comparison showed little difference. The authors report similar normalized FCY2 transcript levels across the treatments. |
| fur4-feedback-decay | PMID:10074071 https://pmc.ncbi.nlm.nih.gov/articles/PMC93577/; Figure 3A–B and accompanying Results, glucose addition. | context_only | After glucose shutoff of GAL10-driven expression, the authors detected no faster FUR4 mRNA decay with uracil. The native-promoter control showed an increase in transcript after glucose addition. The change in steady-state RNA abundance does not establish its mechanism. |
| fur4-feedback-deletion | PMID:10074071 https://pmc.ncbi.nlm.nih.gov/articles/PMC93577/; Figure 4, 23344C and 23344Cfur1Δ, lanes 2–3 and 7–8. | supports | The investigators repressed synthesis from plasmid p195gF with glucose. At 90 minutes the uracil-treated cultures had a weaker Fur4 band in both backgrounds. Fur1 was dispensable for this loss of protein under the conditions tested. |
| fur4-feedback-fast | PMID:10074071 https://pmc.ncbi.nlm.nih.gov/articles/PMC93577/; Figure 6, uptake after washing, and Results on rapid inactivation. | supports | In 27038a npi1 cells expressing FUR4 from p195gF, uracil uptake fell with a reported half-time of one minute. The cells were defective in permease internalization. Removing uracil after eight minutes allowed partial recovery. The assay traced uracil uptake after washing. |
| fur4-feedback-native | PMID:10074071 https://pmc.ncbi.nlm.nih.gov/articles/PMC93577/; Results, final paragraph before Discussion, comparison with FL200 following Figure 6. | supports | The authors report that cytosine rapidly inhibited the chromosomally encoded uracil permease in FL200. They could not demonstrate the same inhibition with uracil in that strain. They did not show the cytosine data. Figure 6 concerns a different strain and plasmid. |
| fur4-feedback-panel2 | PMID:23305501 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/86eb/3594327/810c57d9a25d/nihms434158f2.jpg; Figure 2A–B, ΔN60. | context_only | Panel A labels the microscopy treatment as 30 minutes. The label and caption for the uptake comparison give 20 minutes of peroxide treatment. The HPLC comparison tests accumulation after ten minutes with uracil. These are separate observations. |
| fur4-feedback-panel3 | PMID:23305501 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/86eb/3594327/3895f7fb76d4/nihms434158f3.jpg; Figure 3C–E, scheme, micrographs and binned reporter distributions. | context_only | Panel C depicts interconversion. Panel E shows the distribution of internal fluorescence fractions. The values of 0.42 and 0.86 reported in the text describe selected wild-type examples in D. They are not means of the 50 cells in each condition. |
| fur4-feedback-seron1 | PMID:10074071 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/fff7/93577/4edffa34e09e/jb0691330001.jpg; Figure 1, lanes 8–13. | context_only | The control, uracil and cytosine lanes for multicopy wild-type FUR4 are 8, 9 and 10. The K272E comparison uses lanes 11, 12 and 13. The three K272E bands remain prominent. |
| fur4-feedback-seron2 | PMID:10074071 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/fff7/93577/88d680574967/jb0691330002.jpg; Figure 2A–B, normalized blots. | context_only | The FUR4 signal normalized to ACT1 in lanes 7 and 8 is near half the value in lane 6. The bars for lanes 11 and 12 are both near 100 percent in the centromeric comparison. |
| fur4-feedback-seron3 | PMID:10074071 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/fff7/93577/61e9015fd020/jb0691330003.jpg; Figure 3A–B, transcription shutoff. | context_only | The transcript falls in both treatments in panel A. The time axis ends at six minutes. Panel B tests a different promoter and shows increased signal at five and 30 minutes after glucose addition. |
| fur4-feedback-seron4 | PMID:10074071 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/fff7/93577/dfd39f7767f2/jb0691330004.jpg; Figure 4, matched exposures at 90 minutes. | context_only | The band is weaker in lane 3 than lane 2 and in lane 8 than lane 7. Lanes 6–10 are the FUR1 deletion series. Loss of signal in this series does not require uracil conversion by Fur1. |
| fur4-feedback-seron6 | PMID:10074071 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/fff7/93577/9481f9b3a67b/jb0691330006.jpg; Figure 6, activity after uracil exposure and washout. | context_only | The open squares rise from about one quarter of initial uptake activity to about two thirds. The chromosomal cytosine comparison is absent from this plot. |
| blondel-fui | PMID:14657252 https://pmc.ncbi.nlm.nih.gov/articles/PMC329401/; PMC329401, Materials and Methods, plasmid construction and Table 1. | supports | The authors tagged the C terminus of Fui1 with GFP(S65T), checked chromosomal integration by PCR and moved the fusion to pFL38 under GAL10 control. Table 1 lists MOB52 as the end3 deletion strain. |
| blondel-stop | PMID:14657252 https://pmc.ncbi.nlm.nih.gov/articles/PMC329401/; PMC329401, Figure 2A legend and Results on the FUI1 permease. | supports | The authors first produced Fui1-GFP on galactose. They then added glucose to repress expression and uridine at the same time. They compared wild type and end3Δ after two hours. This panel lacks a glucose-only comparison. |
| blondel-surface | DOI:10.1091/mbc.E03-04-0202 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/2602/329401/cbf1edc361e4/zmk0020425290002.jpg; PMC329401, Figure 2A, GFP and differential interference contrast images at 0 and 2 h. | supports | Both strains show fluorescent cell outlines at the start. At two hours the wild-type cells show bright internal patches in place of the outlines. The end3 deletion cells retain the outlines. |
| blondel-pulse | PMID:14657252 https://pmc.ncbi.nlm.nih.gov/articles/PMC329401/; PMC329401, Figure 2B legend and Results on the FUI1 permease. | supports | In a separate experiment the authors induced Fui1-GFP for two hours in end3Δ cells with or without uridine. They compared the GFP signal with CMAC staining of vacuoles. The mutation impairs internalization from the surface. |
| blondel-distribution | DOI:10.1091/mbc.E03-04-0202 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/2602/329401/cbf1edc361e4/zmk0020425290002.jpg; PMC329401, Figure 2B, GFP and CMAC columns, −urd and +urd rows. | supports | Without added uridine the outlines of the cells dominate the GFP image. With uridine, both outlines and internal signals are visible. The internal signals coincide with vacuoles in the paired CMAC image. The figure gives no fraction of the protein in each compartment. |
| blondel-fur | PMID:14657252 https://pmc.ncbi.nlm.nih.gov/articles/PMC329401/; PMC329401, Materials and Methods, pFL38GalFUR4-GFP and Figure 1A–C legends. | supports | The GAL10 construct encodes a C-terminal GFP fusion to Fur4. The authors shut off synthesis with glucose in panel A. In panels B and C they induced synthesis in end3Δ cells for two hours with or without uracil. |
| blondel-furstop | PMID:14657252 https://pmc.ncbi.nlm.nih.gov/articles/PMC329401/; PMC329401, Figure 1A and corresponding Results on newly synthesized uracil permease. | supports | After glucose and uracil addition, wild-type cells lost surface fluorescence over two hours. The end3 deletion cells retained it. Both strains showed surface fluorescence before the additions. |
| blondel-furpulse | PMID:14657252 https://pmc.ncbi.nlm.nih.gov/articles/PMC329401/; PMC329401, Figure 1B, end3Δ and pep12Δ, and accompanying Results. | supports | With uracil present during synthesis, end3Δ cells showed vacuolar fluorescence as well as surface signal. In pep12Δ cells the authors observed internal puncta instead of vacuolar staining. They interpreted this as a role for the endosomal sorting pathway. |
| blondel-blot | PMID:14657252 https://pmc.ncbi.nlm.nih.gov/articles/PMC329401/; PMC329401, Figure 1C and Results on sucrose gradient fractionation. | supports | With or without uracil, the high-density fraction contained Fur4-GFP and the plasma membrane marker Pma1. Uracil increased the low-density signal for free GFP. The authors estimated that about 30–40% of Fur4 took the early route to degradation. |
| blondel-activity | PMID:14657252 https://pmc.ncbi.nlm.nih.gov/articles/PMC329401/; PMC329401, Results following Figure 1C, comparison of uptake after two hours of synthesis. | context_only | The authors estimated 40–50% lower uracil uptake in end3Δ cells exposed to uracil during Fur4-GFP synthesis. They caution that prior uracil exposure compromises this assay even after washing. Uptake cannot by itself quantify the surface pool. |
| blondel-variant | PMID:14657252 https://pmc.ncbi.nlm.nih.gov/articles/PMC329401/; PMC329401, Materials and Methods, Fur4 variants, and Figure 5B legend. | context_only | The SA reporter has alanine at positions 42, 43, 45, 55 and 56 in place of serine. The authors compared it with the same reporter bearing K272E. Wild-type cells also carried Yep46FUR4 to supply active permease separately. |
| blondel-sorting | PMID:14657252 https://pmc.ncbi.nlm.nih.gov/articles/PMC329401/; PMC329401, Figure 5B, Fur4SA,272 and Fur4SA, and corresponding Results. | supports | With uracil present, adding K272E to the SA reporter greatly reduced the vacuolar GFP signal. CMAC still marked the vacuoles. The authors proposed that uracil binding triggers sorting. The experiment followed reporter distribution without measuring binding. |
| recycling-gdp | RHEA:27687 https://www.rhea-db.org/rhea/27687; Rhea 142 RDF, 27687, substrates 27686_L, contains1 Participant_27686_compound_4973, compound Compound_4973, accession CHEBI:58189. | supports | Rhea assigns one molecule of GDP (CHEBI:58189) as a substrate in the forward reaction that transfers a phosphate from ATP to GDP. |
| recycling-atp | RHEA:27687 https://www.rhea-db.org/rhea/27687; Rhea 142 RDF, 27687, substrates 27686_L, contains1 Participant_27686_compound_6372, compound Compound_6372, accession CHEBI:30616. | supports | Rhea assigns one molecule of ATP (CHEBI:30616) as a substrate in the forward reaction that transfers a phosphate from ATP to GDP. |
| recycling-gtp | RHEA:27687 https://www.rhea-db.org/rhea/27687; Rhea 142 RDF, 27687, products 27686_R, contains1 Participant_27686_compound_6355, compound Compound_6355, accession CHEBI:37565. | supports | Rhea assigns one molecule of GTP (CHEBI:37565) as a product in the forward reaction that transfers a phosphate from ATP to GDP. |
| recycling-adp | RHEA:27687 https://www.rhea-db.org/rhea/27687; Rhea 142 RDF, 27687, products 27686_R, contains1 Participant_27686_compound_2710, compound Compound_2710, accession CHEBI:456216. | supports | Rhea assigns one molecule of ADP (CHEBI:456216) as a product in the forward reaction that transfers a phosphate from ATP to GDP. |
| recycling-model | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; Yeast-GEM v9.0.2, r_0800, reactants, products, geneProductAssociation and notes. Species s_0434, s_0739, s_0394 and s_0785. | context_only | The model assigns ATP plus GDP to ADP plus GTP to YKL067W alone, with confidence level 2. Each coefficient is one. All four species belong to compartment c. |
| recycling-pools | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; Yeast-GEM v9.0.2, r_0800 and r_4775. Compare the species compartments and gene product rules. | context_only | The second YKL067W reaction uses mitochondrial ATP, GDP, ADP and GTP (s_0437, s_0741, s_0397 and s_0786). Its GTP cannot supply a cytosolic reaction in the model without a separate exchange step. |
| recycling-protein | UniProtKB:P36010 https://rest.uniprot.org/uniprotkb/P36010.json; Reviewed P36010, #/genes/0, #/uniProtKBCrossReferences/22 and #/comments/2/reaction. | supports | YNK1 at YKL067W corresponds to SGD S000001550. The entry assigns ATP as donor for the class of ribonucleoside diphosphates in Rhea 18113. This assignment includes no rate for GDP. |
| recycling-ranking | PMID:1659321 https://pubmed.ncbi.nlm.nih.gov/1659321/; Jong and Ma, indexed abstract, separate rankings of diphosphate acceptors and triphosphate donors. | supports | Purified yeast nucleoside diphosphate kinase accepted GDP and could use ATP as a donor. The abstract ranks acceptors and donors separately. It does not specify which donor the researchers paired with GDP. |
| recycling-side1 | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; Yeast-GEM v9.0.2, r_0315 and r_0800 compared with r_4747. Inspect s_0739, s_0785 and s_0794 on both sides. | context_only | Adding the two cytosolic reactions cancels one GDP and one GTP. The remaining inputs are cytidine and ATP. The products are CMP, ADP and one proton, exactly as in r_4747. The sum presupposes access to a guanine nucleotide pool. |
| recycling-side2 | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; Yeast-GEM v9.0.2, r_1703, species s_0526, s_0434, s_0467 and s_0394. Compare r_0315 and r_4747. | context_only | The model assigns forward CMP phosphorylation with ATP to YKL024C at confidence level zero. With r_0315, this uses one GTP and one ATP per CDP. With r_4747, it uses two ATP per CDP. |
| recycling-gtpcmp | RHEA:79856 https://www.rhea-db.org/rhea/79856; Rhea 142 RDF, equation 79856, substrates 79855_L and products 79855_R. | supports | One GTP and one CMP yield one GDP and one CDP. The equation places guanine nucleotide turnover at the second phosphorylation if the pathway starts with cytidine and ATP. |
| recycling-relay | RHEA:27687 https://www.rhea-db.org/rhea/27687; Rhea 142 RDF, 27687, substrates 27686_L and products 27686_R. Compare the GDP and GTP coefficients in 79856. | supports | Adding this GDP phosphorylation to the GTP-dependent CMP reaction cancels one GDP and one GTP. CMP and ATP then give CDP and ADP overall. The sum describes a possible balance without establishing coupled turnover. |
| recycling-atpcy | RHEA:24674 https://www.rhea-db.org/rhea/24674; Rhea 142 RDF, 24674, equation and sides 24674_L and 24674_R, read from left to right. | supports | Cytidine and ATP give CMP, ADP and one proton. Using GTP next to phosphorylate that CMP would leave the same products as using GTP first and ATP second. |
| recycling-carbon | PMID:10501935 https://pubmed.ncbi.nlm.nih.gov/10501935/; Kurtz et al., p. 132, assay 3, and p. 135, Figure 7, cytidine lanes for IRC103-8C and IRC103-9C. | supports | The authors added ATP to yeast extracts and followed cytidine labeled with carbon-14 at position 2. The label in CMP and CDP tracks the pyrimidine ring. It cannot identify the nucleotides that supplied the two phosphates. |
| recycling-cascade | PMID:42177801 https://doi.org/10.1002/bit.70247; Methods §§2.2–2.3, activity assay and donor choice for the C series. Compare Table 1 and Figure S3a. | supports | The coupled CMP assay used yeast Ura6 and bacterial acetate kinase with GTP and acetyl phosphate. The bacterial enzyme provides a separate route to regenerate GTP from GDP. This preparation does not test recycling by yeast Ynk1. |
| recycling-enzymes | DOI:10.48436/75wtx-m8t21 https://researchdata.tuwien.ac.at/records/75wtx-m8t21; Reaction Metadata.csv, 240813_CMP_ScURA6Characterization_0.001mgmL, enzyme names, substrate and nucleotide concentrations. | supports | The deposited CMP characterization lists ScURA6 and EcAcK. The combined ATP/GTP column gives a concentration without specifying the donor. The article identifies GTP for this series. |
| salvage-reporter-urk1 | Entrez:855746 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=gene&amp;id=855746&amp;rettype=xml; Gene 855746, Gene-track, BioSource, Gene-ref, SGD and UniProtKB/Swiss-Prot Dbtags and nested RefSeq Gene-commentary accessions and versions. | supports | The S288C gene URK1 at YNR012W links to SGD S000005295 and UniProtKB P27515. The transcript NM_001183189.1 specifies NP_014409.1. |
| salvage-reporter-urk1ref | UniProtKB:P27515 https://rest.uniprot.org/uniprotkb/P27515.json; P27515, genes[0], organism, sequence and cross-references 5, 19 and 22 in the reviewed entry. | supports | The 501-residue S288C product of YNR012W links to GeneID 855746, SGD S000005295 and the RefSeq pair NM_001183189.1 and NP_014409.1. The length refers to the reference protein. |
| salvage-reporter-das2 | Entrez:851583 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=gene&amp;id=851583&amp;rettype=xml; Gene 851583, Gene-track, BioSource, Gene-ref, SGD and UniProtKB/Swiss-Prot Dbtags and nested RefSeq Gene-commentary accessions and versions. | supports | The S288C gene DAS2 at YDR020C links to SGD S000002427 and UniProtKB Q12084. The transcript NM_001180328.3 specifies NP_010303.3. |
| salvage-reporter-das2ref | UniProtKB:Q12084 https://rest.uniprot.org/uniprotkb/Q12084.json; Q12084, genes[0], organism, sequence and cross-references 6, 18 and 21 in the reviewed entry. | supports | The 232-residue S288C product of YDR020C links to GeneID 851583, SGD S000002427 and the RefSeq pair NM_001180328.3 and NP_010303.3. The length refers to the reference protein. |
| salvage-reporter-fur1 | Entrez:856529 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=gene&amp;id=856529&amp;rettype=xml; Gene 856529, Gene-track, BioSource, Gene-ref, SGD and UniProtKB/Swiss-Prot Dbtags and nested RefSeq Gene-commentary accessions and versions. | supports | The S288C gene FUR1 at YHR128W links to SGD S000001170 and UniProtKB P18562. The transcript NM_001179258.1 specifies NP_011996.2. |
| salvage-reporter-fur1ref | UniProtKB:P18562 https://rest.uniprot.org/uniprotkb/P18562.json; P18562, genes[0], organism, sequence and cross-references 7, 20 and 23 in the reviewed entry. | supports | The 216-residue S288C product of YHR128W links to GeneID 856529, SGD S000001170 and the RefSeq pair NM_001179258.1 and NP_011996.2. The length refers to the reference protein. |
| salvage-reporter-tag | hdl:1807/105127 https://hdl.handle.net/1807/105127; Hanchard (2019), sections 2.1.4 and 3.7, pp. 30 and 81. Figures 17 and 18, pp. 82 and 84. | supports | The author placed a triple HA tag at the C terminus of each kinase in separate yeast strains. The plots compare immunoblot signal normalized to tubulin and expressed relative to wild type. These measurements concern steady-state abundance. |
| salvage-reporter-dasstrains | hdl:1807/105127 https://hdl.handle.net/1807/105127; Table 2, p. 39, JH0410, JH0417 and JH0442. Compare Figure 17A and B, p. 82. | supports | The table lists Das2-3XHA alone and with deletion markers at the loci printed as urk and fur1. Figure 17A labels the former comparison urk1Δ. The strain list abbreviates the gene name in JH0417. The panels identify genotypes without giving strain numbers. |
| salvage-reporter-urkstrains | hdl:1807/105127 https://hdl.handle.net/1807/105127; Table 2, p. 39, JH0409, JH0412, JH0423 and JH0420. Compare Figure 18, p. 84. | supports | The strain list distinguishes Urk1-3XHA alone, with a DAS2 deletion, with a FUR1 deletion and with a DAS2 point mutation. The deletion and point mutant correspond to separate lanes in Figure 18. |
| salvage-reporter-asym | hdl:1807/105127 https://hdl.handle.net/1807/105127; Figure 17A, p. 82, wild type and urk1Δ. Figure 18, p. 84, wild type, das2Δ and the adjacent das2 kinase mutant. | supports | The Das2 reporter fell to about 13% of wild type without URK1. The Urk1 reporter remained near 90% without DAS2. The neighboring point mutant gave about 60%. These approximate means come from separate plots. The point mutant cannot stand in for the deletion. |
| salvage-reporter-replicates | hdl:1807/105127 https://hdl.handle.net/1807/105127; Section 3.7, p. 81, first paragraph, and Figure 17 caption, p. 82. | supports | The text reports four replicate blots and less than 20% of the wild-type Das2 signal after URK1 deletion. The legend specifies three independent biological replicates. Both accounts support a large decrease. The number of samples behind the plotted mean remains uncertain. |
| salvage-reporter-fd | hdl:1807/105127 https://hdl.handle.net/1807/105127; Figure 17B, p. 82, wild type and fur1Δ. Compare section 3.7, p. 81. | supports | The fur1 deletion reduced the Das2 reporter. The mean in panel B is near half the control. The text gives 30% and cites panel C, while the displayed figure has panels A and B. The direction agrees across the plot and prose. |
| salvage-reporter-fu | hdl:1807/105127 https://hdl.handle.net/1807/105127; Figure 18, p. 84, rightmost point and matched wild type. Compare section 3.7, p. 83. | supports | The Urk1 reporter in the fur1 deletion is near 40% of wild type in the plot. The text gives 60%. The neighboring mutant lanes refer to changes in URK1 itself. I use only the direction of the FUR1 effect. |
| salvage-reporter-lysate | hdl:1807/105127 https://hdl.handle.net/1807/105127; Figure 12A and C, pp. 68–69, wild type and three single deletions. Compare Figures 17 and 18. | supports | With uridine and GTP, the das2 deletion retained roughly 12% of wild-type lysate activity. The urk1 and fur1 deletions each retained less than 5% by visual estimate. With uracil and PRPP, activity remained near wild type in the das2 and urk1 deletions and fell near baseline in the fur1 deletion. |
| salvage-reporter-bounds | PMID:10501935 https://pubmed.ncbi.nlm.nih.gov/10501935/; Table 1, IRC103-8C and IRC103-9C. Enzyme assay methods and Figure 7, cytidine and uridine panels. | supports | The extract study compared the urk1-1 allele with URK1 in segregants defective in three other salvage activities. ATP was supplied with either labeled nucleoside. These segregants are distinct from the reporter deletion strains. The gels do not quantify Das2. |
| salvage-reporter-sites | UniProtKB:P27515 https://rest.uniprot.org/uniprotkb/P27515.json; Reviewed P27515, sequence positions 63 and 424 and binding site 63–70. | supports | Both reference residues are glycine. The ATP site at 63–70 carries ECO:0000255. This sequence annotation cannot specify the donor used in a particular kinase assay or identify the lesion in urk1-1. |
| salvage-reporter-dasrefsite | UniProtKB:Q12084 https://rest.uniprot.org/uniprotkb/Q12084.json; Reviewed Q12084, sequence position 17 and binding site 17–24. | supports | Residue 17 is glycine. The predicted ATP site starts there and carries ECO:0000255. A predicted site does not establish which donor the protein uses with cytidine. |
| salvage-reporter-caution | UniProtKB:P18562 https://rest.uniprot.org/uniprotkb/P18562.json; P18562 sequence version 2, sequence caution for AAA34611.1. | supports | The reviewed entry flags the older translation AAA34611.1 for an extended N terminus due to the initiation assignment. The 216-residue reference and the older 251-residue coding proposal use different starts. |
| salvage-reporter-conditions | PMID:37080200 https://europepmc.org/articles/PMC7615649; Figure 1C and STAR Methods, strain collection, quantification and differential protein abundance analysis. | supports | The authors profiled a prototrophic yeast deletion collection. The filtered matrix covers 1,850 proteins. The analysis compares individual deletion samples with 388 controls and uses a Benjamini–Hochberg adjusted threshold of 0.01. Most deletions have one sample. |
| salvage-reporter-furint | DOI:10.17632/w8jtmnszd9.2 https://data.mendeley.com/datasets/w8jtmnszd9/2; yeast5k_noimpute_wide.csv, P18562 row 307, one-based columns 139 and 2706. Match filenames to yeast5k_metadata.csv and compare the 388 HIS3 controls. | supports | Fur1 relative intensities were 3514.24 for the DAS2 deletion and 3502.57 for the URK1 deletion. The median for the control samples was 3489.70. Both observations were present before imputation. Each deletion has one sample. |
| salvage-reporter-furstats | DOI:10.17632/w8jtmnszd9.2 https://data.mendeley.com/datasets/w8jtmnszd9/2; yeast5k_dataset_long.csv, rows keyed by 1369306 and 6898956. Compare yeast5k_stat_DE.csv row 307, columns 740 and 3729, and yeast5k_stat_DE_bySTRAIN.csv row 307, columns 83 and 2258. | supports | The P18562 fold changes were 1.007 for YDR020C and 1.004 for YNR012W. Both adjusted probabilities exceeded 0.99 in the strain and gene tables. Neither result establishes equivalence. The filtered matrices lack P27515 and Q12084 rows, so they cannot verify the tagged kinase measurements. |
| ynk1-gdp-cam | gomodel:YeastPathways_YEAST-RNT-SALV https://current.geneontology.org/products/json/noctua-models-json.tgz; GO-CAM facts 6, 32, 38, 43 and 46, indexed from zero. Compare individual 38 and the types of the four chemical individuals. | supports | RXN-11832 takes CMP and ATP and yields CDP and ADP in the displayed direction. The controller links to YKL024C. The import assigns no role to GDP or GTP in this reaction. |
| ynk1-gdp-net | RHEA:11600 https://www.rhea-db.org/rhea/11600; Rhea 142 RDF, 11601, sides 11600_L and 11600_R. Follow each contains1 link to the compound accession. | supports | One CMP and one ATP yield one CDP and one ADP. The forward equation specifies the products but contains no intermediate or enzyme. |
| ynk1-gdp-gdp | RHEA:27687 https://www.rhea-db.org/rhea/27687; Rhea 142 RDF, 27687, substrates 27686_L and products 27686_R. Compare the four contains1 links and compound accessions. | supports | One GDP (CHEBI:58189) accepts phosphate from ATP (CHEBI:30616) to form GTP (CHEBI:37565) and ADP (CHEBI:456216). This equation alone does not specify the source of GDP. |
| ynk1-gdp-cmp | RHEA:79856 https://www.rhea-db.org/rhea/79856; Rhea 142 RDF, 79856, substrates 79855_L and products 79855_R. Compare the four contains1 links with Rhea 27687 and 11601. | supports | One GTP and one CMP yield one CDP and one GDP. Adding Rhea 27687 cancels one GTP and one GDP and gives the forward equation of Rhea 11600. The cancellation requires a shared guanine nucleotide pool. |
| ynk1-gdp-model | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; Yeast-GEM v9.0.2, r_1703 and r_0800, geneProductAssociation and notes. Compare s_0739 and s_0785 with s_0741 and s_0786 in r_4775. | supports | The model gives confidence levels 0 and 2 to the YKL024C reaction with ATP and CMP and the YKL067W reaction with ATP and GDP, respectively. The mitochondrial equation uses different GDP and GTP pools. These rows do not assign Ynk1 to a coupled reaction with Ura6. |
| ynk1-gdp-active | UniProtKB:P36010 https://rest.uniprot.org/uniprotkb/P36010.json; #/genes/0, #/sequence/value residue 119, #/features/1 and #/uniProtKBCrossReferences/22. | context_only | P36010 is the 153-residue YNK1 product of YKL067W. His119 matches the proposed active site. The phosphohistidine annotation carries ECO:0000250 and cites P22392 by similarity. It is not an analysis of a modified yeast peptide. |
| ynk1-gdp-wt | PMID:12472466 https://portlandpress.com/biochemj/article-pdf/370/3/805/711222/bj3700805.pdf; Amutha and Pain, pp. 806–807, recombinant Ynk1p purification, Results and Figure 1A–B. | supports | Both proteins were produced in bacteria with a C-terminal His₆ tag. Wild-type Ynk1 took up label from the terminal phosphate of ATP at 50 ng of protein. H119G showed no detectable labeling at 1 µg. Neither lane directly identifies the modified residue. |
| ynk1-gdp-discharge | PMID:12472466 https://portlandpress.com/biochemj/article-pdf/370/3/805/711222/bj3700805.pdf; Transphosphorylation assay, Figure 1C legend and accompanying Results on pp. 806–807. | supports | After labeling Ynk1 with ATP, the authors removed excess ATP by dialysis. With 1 mM MgCl₂, 1 mM GDP removed label from the protein within five minutes. The same concentration of AMP did not. The gel followed the labeled protein. |
| ynk1-gdp-limit | PMID:12472466 https://portlandpress.com/biochemj/article-pdf/370/3/805/711222/bj3700805.pdf; Results on recombinant activity, second criterion, and Figure 1C. Compare the assay in Figure 1D. | context_only | The authors attribute the loss of label to triphosphate formation. The reported metal dependence has no accompanying data. Figure 1C does not resolve free GTP. The spectrophotometric assay in Figure 1D used ATP and dTDP, not GDP. |
| ynk1-gdp-old | PMID:5806496 https://doi.org/10.1111/j.1432-1033.1969.tb00630.x; Edlund et al., pp. 454–455, alkaline hydrolysate, ion exchange and Figure 5. | context_only | After ATP labeling of a baker’s yeast kinase fraction, 1-phosphohistidine accounted for 42.9% of radioactivity in the hydrolysate. The analysis identifies the modified amino acid without giving its position in Ynk1. |
| ynk1-gdp-src | PMID:42177801 https://doi.org/10.1002/bit.70247; Methods, enzyme sources and activity assays. Compare ScURA6 with EcAcK and the substrates of each individual assay. | supports | The authors assigned P15700 to yeast Ura6 and P0A644 to E. coli acetate kinase. They tested acetate kinase on CDP and GDP without the upstream kinases. For CDP the text specifies 0.005 mg/mL of acetate kinase. |
| ynk1-gdp-tag | DOI:10.1002/bit.70247 https://pmc-oa-opendata.s3.amazonaws.com/PMC13397275.1/BIT-123-2180-s002.pdf; p. 24, ScURA6 translation. Compare the sequence after the six histidines with UniProtKB P15700. | supports | The sequence following the six histidines matches the complete 204-residue P15700 sequence. The extra residues precede the yeast enzyme. This identifies the recombinant protein without establishing its native activity. |
| ynk1-gdp-mixed | DOI:10.1002/bit.70247 https://pmc-oa-opendata.s3.amazonaws.com/PMC13397275.1/BIT-123-2180-s002.pdf; Figure S3a, p. 9, plotted CTP and caption. Compare panel b with UMP. | supports | Ura6 and bacterial acetate kinase received 10 mM CMP, 0.5 mM GTP and 40 mM acetyl phosphate. The CTP signal reached about 6.9 mM after 20 minutes. The paired UMP experiment used ATP. Neither comparison used yeast Ynk1. |
| ynk1-gdp-graph | DOI:10.1002/bit.70247 https://pmc-oa-opendata.s3.amazonaws.com/PMC13397275.1/BIT-123-2180-s002.pdf; Figure S4a and d, p. 10, ordinate at 20 min and caption. Compare Figure S3a, p. 9. | supports | For acetate kinase acting on CDP the CTP point lies just under 4 mM at 20 minutes. With GDP the GTP point exceeds 9 mM. The caption gives pH 8.0 and 15 mM acetyl phosphate. The two panels specify different enzyme activities. |
| ynk1-gdp-doses | DOI:10.48436/75wtx-m8t21 https://researchdata.tuwien.ac.at/records/75wtx-m8t21; Reaction Metadata.csv, lines 8, 11 and 14. Compare enzyme_concentration, AcP_concentration_mM and pH with the Methods and Figure S4. | supports | The deposit lists pH 8.5 and 40 mM acetyl phosphate for all three assays. Its CDP row gives 0.001 mg/mL acetate kinase. The article gives five times this concentration. The deposit and Figure S4 cannot be assumed to describe identical conditions. |
| ynk1-gdp-ratios | DOI:10.48436/75wtx-m8t21 https://researchdata.tuwien.ac.at/records/75wtx-m8t21; RepositoryData Readme.md, Data collection and generation, peak integration and calculations 4 and 5. | context_only | The authors divided each assigned peak area by the total assigned area and multiplied the fraction by the substrate loading. The resulting concentration sum is constrained by the calculation. It does not independently measure nucleotide recovery. |
| ynk1-gdp-depgdp | DOI:10.48436/75wtx-m8t21 https://researchdata.tuwien.ac.at/records/75wtx-m8t21; Enzyme_Characterization_Compiled_Timecourse_Report.csv, lines 100–108. Compare Enzyme_Characterization_Timecourse_Data.csv, lines 210–223. Both files use 240819_GDP_EcAcKCharacterization. | supports | In the acetate kinase series started with GDP, the estimated GTP concentration rose from 0.4 to 9.3 mM at 20 minutes and 9.8 mM at 60 minutes. The separate CMP assay did not track either guanine nucleotide. |
| ynk1-gdp-depcdp | DOI:10.48436/75wtx-m8t21 https://researchdata.tuwien.ac.at/records/75wtx-m8t21; Enzyme_Characterization_Compiled_Timecourse_Report.csv, lines 130–138. Compare Enzyme_Characterization_Timecourse_Data.csv, lines 252–265, 240820_CDP_EcAcKCharacterization. | supports | In the CDP series the CTP estimates at 0, 2, 5, 20 and 60 minutes were 1.0, 7.8, 6.0, 7.2 and 8.9 mM. The initial rise and decline differ from the plotted series in Figure S4a. Neither series measures the rate of Ura6. |
| ynk1-gdp-depcmp | DOI:10.48436/75wtx-m8t21 https://researchdata.tuwien.ac.at/records/75wtx-m8t21; Enzyme_Characterization_Compiled_Timecourse_Report.csv, lines 74–80. Compare Enzyme_Characterization_Timecourse_Data.csv, lines 159–173, 240813_CMP_ScURA6Characterization. | supports | With CMP, the CTP estimates rose from 0.1 to 6.9 mM in 20 minutes. The compiled file marks CDP as undetected at all five times. The long table has blank CDP values. The three reported analytes were CMP, CDP and CTP. |
| ynk1-gdp-hist | PMID:1333436 https://pubmed.ncbi.nlm.nih.gov/1333436/; Indexed abstract, concluding comparison of yeast uridylate kinase activity with CMP and GMP. | context_only | The authors reported CMP phosphorylation but did not name its paired donor in the abstract. This result cannot distinguish direct use of ATP from another route. |
| ynk1-gdp-panel | PMID:8391780 https://pubmed.ncbi.nlm.nih.gov/8391780/; Indexed abstract, acceptor series followed by donor comparison. | context_only | The authors listed active acceptors without mentioning CMP. They identified ATP and dATP as the best donors. These are separate comparisons and give no quantitative limit on phosphorylation of CMP by ATP. |
| ynk1-gdp-tracer | PMID:10501935 https://pubmed.ncbi.nlm.nih.gov/10501935/; Kurtz et al., pp. 132 and 135, assay 3 and Figure 7, cytidine lanes. | supports | The yeast extract assay supplied ATP and followed labeled cytidine into CMP and CDP in the URK1 strain. The carbon tracer does not identify the phosphate donor that converted CMP to CDP. |
| ynk1-gdp-cdp | PMID:39241966 https://doi.org/10.1016/j.jbiotec.2024.09.001; Sections 2.4 and 2.6, ScCDPK, and the authors’ scheme for the two cytidine nucleotide kinases. | supports | The authors supplied CDP and ATP to recombinant yeast ScCDPK and quantified ATP and ADP. The upstream CMP kinase in the complete reaction was bacterial. These experiments do not trace CDP from Ura6 to Ynk1. |
| ura6-udp-prep | PMID:2172245 https://figures.semanticscholar.org/88804302c4ed8fa6ace2e58a63e3061909a6801f/3-Figure5-1.png; Printed pp. 19123–19125, Table I, Fig. 3, Fig. 5 caption and Discussion. Companion page-text SHA-256 09c964e3cc249ec2f6fbc3ae437b085b81a1fa20ef662961f0333f90097f6f53. | supports | The authors purified SOC8 from G1906c carrying YEp352-SOC8. The final Superose 12 fraction V gave similar native and denaturing mass estimates near 25 kDa. The Fig. 5 comparison used this fraction with labeled ATP. The authors adopt URA6 for SOC8. |
| ura6-udp-salvage | PMID:10501935 https://pubmed.ncbi.nlm.nih.gov/10501935/; Kurtz et al. (1999), p. 135, Fig. 7, left-hand lanes and nucleotide labels. | supports | Labeled uridine gave UMP and UDP spots in the URK1 extract at three and six minutes. The corresponding urk1-1 lanes lack the two product spots. A UMP marker is separate from the assay lanes. |
| ura6-udp-twice | RHEA:78332 https://www.rhea-db.org/rhea/78332; Rhea 142 RDF, 78332, sides 78331_L and 78331_R. Follow contains1 to compounds 6435 and 2283 and contains2 to compound 2692. | supports | UTP (CHEBI:46398) and UMP (CHEBI:57865) each enter once. The single product species UDP (CHEBI:58223) has coefficient two. One uridylate loses a phosphate and the other gains one. |
| ura6-udp-regen | RHEA:25098 https://www.rhea-db.org/rhea/25098; Rhea 142 RDF, forward direction 25099 of 25098. Follow contains1 on 25098_L to compounds 2692 and 6372 and on 25098_R to 6435 and 2710. | supports | UDP (CHEBI:58223) and ATP (CHEBI:30616) give UTP (CHEBI:46398) and ADP (CHEBI:456216), with unit coefficients. The substrates specify ribonucleotides. |
| ura6-udp-balance | RHEA:24400 https://www.rhea-db.org/rhea/24400; Rhea 142 RDF, 24401, sides 24400_L and 24400_R. Compare directions 78332 and 25099. | supports | One ATP and one UMP yield one ADP and one UDP. Adding the two other equations cancels one UTP and one of the two UDP molecules, leaving the same balance. This comparison assumes the reactions share a pool. |
| ura6-udp-utp | PMID:8391780 https://pubmed.ncbi.nlm.nih.gov/8391780/; Europe PMC record 8391780, abstract, SOC8 identity and phosphate acceptor and donor comparisons. | supports | Purified yeast UMP kinase accepts UMP. The authors group UTP with CTP at 10–14% activity and rank ATP and dATP highest. They give no separate percentage for UTP in the abstract. |
| ura6-udp-rank | PMID:1659321 https://pubmed.ncbi.nlm.nih.gov/1659321/; Europe PMC record 1659321, abstract, purification, acceptor and donor rankings and kinetic measurements. | supports | Purified yeast nucleoside diphosphate kinase accepted UDP less readily than CDP and more readily than dUDP. UTP ranked first in a separate donor series. The abstract identifies neither the gene nor the strain of the preparation. |
| ura6-udp-acceptor | DOI:10.1016/0003-9861(91)90129-7 https://www.brenda-enzymes.org/literature.php?e=2.7.4.6&amp;r=642651; BRENDA 642651, EC 2.7.4.6, Saccharomyces cerevisiae, Substrates and Products, ATP + UDP row. | supports | The entry for Jong and Ma pairs ATP with UDP and gives ADP and UTP as products. This row specifies the pair for the same study as PMID:1659321. |
| ura6-udp-km | DOI:10.1016/0003-9861(91)90129-7 https://www.brenda-enzymes.org/literature.php?e=2.7.4.6&amp;r=642651; BRENDA 642651, KM Value table in mM, UDP and dUDP rows with ATP at 37 °C and pH 7.6. | supports | The UDP row gives a Michaelis constant of 0.28 mM with ATP. The 0.50–0.54 mM range belongs to dUDP. The table does not establish the concentration of either substrate in yeast. |
| ura6-udp-gene | PMID:8392963 https://pubmed.ncbi.nlm.nih.gov/8392963/; Europe PMC record 8392963, abstract, overexpression and disruption of YNK. | supports | Increasing YNK expression raised diphosphate kinase activity. Cells with disrupted YNK retained about a tenth of wild-type activity. The abstract does not report a UDP-specific test. |
| ura6-udp-ynk | UniProtKB:P36010 https://rest.uniprot.org/uniprotkb/P36010.json; Reviewed P36010, genes[0], SGD cross-reference, organism.taxonId and comments[2].reaction. | supports | P36010 links S288C YNK1 at YKL067W to SGD S000001550. Rhea 18113 covers ATP and a ribonucleoside diphosphate. This class annotation alone cannot identify the protein in the UDP assay. |
| ura6-udp-model | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; Yeast-GEM 9.0.2 SBML, r_0811, reactants s_0434 and s_1538, products s_0394 and s_1559, geneProductAssociation and confidence note. | supports | The model assigns cytosolic ATP and UDP conversion to ADP and UTP to YKL067W alone. It marks the step irreversible with confidence level 2. This direction describes the model. |
| ura6-udp-pools | DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml; Yeast-GEM 9.0.2 SBML, r_1072 and r_1073, YKL024C rules and products. Compare r_0811, compartments c and n. | supports | Both modeled UMP kinase reactions use ATP. The cytosolic reaction produces the UDP species s_1538 consumed by r_0811. The nuclear reaction produces s_1540. Neither equation uses UTP as the donor. |
| ura6-udp-trace | PMID:776213 https://europepmc.org/article/MED/776213; Europe PMC 776213, abstract, A364A and ts-187, pool sizes and precursor comparison. | context_only | UTP and CTP pools rose during inhibition of protein synthesis. Inhibition of nuclear RNA polymerases reduced conversion of uracil into these pools while sparing conversion of uridine. Pool sizes and precursor incorporation do not identify the UDP kinase. |
| ura6-udp-methods | PMID:42177801 https://doi.org/10.1002/bit.70247; Methods, enzyme characterization, standard mixtures and separate EcAcK assay. Compare the enzyme identities in Table 1. | context_only | The standard UMP assay uses ATP, yeast Ura6 and bacterial acetate kinase. The separate diphosphate assay omits the upstream kinases. Neither assay includes yeast Ynk1. |
| ura6-udp-plot | DOI:10.1002/bit.70247 https://pmc-oa-opendata.s3.amazonaws.com/PMC13397275.1/BIT-123-2180-s002.pdf; Supplement pp. 9–10, Figures S3b and S4b, blue triangles and legends. | context_only | The UMP reaction reaches about 6.5 mM UTP at 20 minutes. Bacterial acetate kinase with UDP reaches about 5.8 mM at 20 minutes and 8.3 mM at 60 minutes. Both captions give pH 8.0. The latter lists 15 mM acetyl phosphate. |
| ura6-udp-meta | DOI:10.48436/75wtx-m8t21 https://researchdata.tuwien.ac.at/records/75wtx-m8t21; Reaction Metadata.csv, rows 9 and 12 including header, substrate, enzyme, acetyl phosphate and pH fields. | context_only | The UMP assay lists ScURA6 and EcAcK. The UDP assay lists EcAcK alone. Both rows specify 10 mM substrate, pH 8.5 and 40 mM acetyl phosphate. The pH in both rows and the acetyl phosphate value for UDP differ from the captions. |
| ura6-udp-long | DOI:10.48436/75wtx-m8t21 https://researchdata.tuwien.ac.at/records/75wtx-m8t21; Enzyme_Characterization_Timecourse_Data.csv, rows 210–237 including header. Compare concentrations in the two blocks by time and analyte class. SHA-256 aaa10260969660d8e9cd163dbba11f01bce40602e5ff81defd09fdf71eca292d. | context_only | The UDP and UTP block repeats all 14 concentrations from the preceding GDP and GTP block despite different peak ratios. At 60 minutes the UTP row pairs 83.1% with 9.8 mM. The preceding GTP series ends at 98.4% and 9.8 mM. |
| ura6-udp-compiled | DOI:10.48436/75wtx-m8t21 https://researchdata.tuwien.ac.at/records/75wtx-m8t21; Enzyme_Characterization_Compiled_Timecourse_Report.csv, rows 82–88 and 110–118 including header. SHA-256 2fbb988fd63eba7e14c3ce5428525b4c6931c8b2c93abda85466534e957e84e7. | context_only | The compiled UDP assay gives 83.1% and 8.3 mM UTP at 60 minutes. The UMP assay shows no detectable UDP in five samples while UTP reaches 6.5 mM. The UDP control shows how the bacterial enzyme could consume the intermediate. |
| ura6-udp-calc | DOI:10.48436/75wtx-m8t21 https://researchdata.tuwien.ac.at/records/75wtx-m8t21; RepositoryData Readme.md, peak ratio and concentration formulas. SHA-256 61a3a3e89870805541d4a61b3e47f1735a03964d33be311e214e044586de7236. | context_only | The authors multiply the fractional peak area by the initial substrate concentration. At 10 mM substrate the 83.1% peak gives 8.31 mM. This calculation agrees with the compiled report to rounding and does not measure recovery independently. |
| salvage-pairs-screen | PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/PMC13230783.1.xml; PMC13230783.1, Supplementary Data 16, row 1958, activation and DNA binding fusions, three screen flags and growth score. Workbook SHA-256 46d6c775c3203e5bf74c6f882438c3b976a5a1b5100ba60bcf7d43067a1e609c | supports | The Das2 activation domain fusion and Urk1 DNA binding domain fusion appeared in the third of three screens. The manual growth score was 3. |
| salvage-pairs-retest | DOI:10.1038/s41467-026-70942-x https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/41467_2026_70942_MOESM11_ESM.xlsx; Supplementary Data 10, rows 8988–8989, 9169, 9560 and 12979. Compare fusion IDs 937 and 10599 and the source datasets. | supports | Both orientations of the Das2 and Urk1 two-hybrid pair scored positive. Five rows cover four source datasets. Repeated listings of the same orientation do not count as separate experiments. |
| salvage-pairs-furtest | DOI:10.1038/s41467-026-70942-x https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/41467_2026_70942_MOESM11_ESM.xlsx; Supplementary Data 10, row 8391, AD YHR128W (1444), DB YNR012W (10599), Ito-core. | supports | The Fur1 activation domain fusion paired with the Urk1 DNA binding domain fusion scored negative in this retest. The result applies to the reported orientation. |
| salvage-pairs-historic | PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/PMC13230783.1.xml; PMC13230783.1, Supplementary Data 17, rows 1188 and 2961, Uetz-screen, Ito-core, CCSB-YI1 and YeRI flags. Workbook SHA-256 60d5afd226dad2cc2bba49b9c508f04e7803b915266089a11c9dc8010402e689 | supports | Das2 and Urk1 appear together in all four pair sets. Fur1 and Urk1 appear in Ito-core and CCSB-YI1. The YeRI column does not list that latter pair as recovered. |
| salvage-pairs-orthogonal | PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/PMC13230783.1.xml; PMC13230783.1, Supplementary Data 11, MAPPIT Sv04, row 8009 and scRRS-v2 controls including row 7727. See Methods on MAPPIT and assay thresholds. Workbook SHA-256 c844b5d22449f0033a8f0a5897373de6c2e4bb0fb1c3e7125bd6e0e5060cfd57 | supports | The HEK293T reporter scored the Das2 and Urk1 pair positive. Its score of 3.93546 was just above the highest of 159 numeric random reference scores in the same experiment, 3.90689. The assay measures a reporter response to the yeast protein pair. |
| salvage-pairs-library | PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/PMC13230783.1.xml; PMC13230783.1, Supplementary Data 15, rows 2050, 3939 and 5552, accessions and screening orientations. Workbook SHA-256 785e05c53b1efb7f8912a103f5d6d58ab759fae8db14e933e2b28784cc0799e0 | supports | The library lists MN048730 for URK1, AY558571 for DAS2 and AY693082 for FUR1. The two kinases were screened in both fusion roles. Fur1 was screened only as an activation domain fusion. |
| salvage-pairs-long | NCBIProtein:AAT93101.1 https://www.ebi.ac.uk/ena/browser/api/embl/AY693082; AY693082.1, DE and CDS 1..756, protein_id AAT93101.1, translation positions 1–251. | supports | The FLEXGene YHR128W clone encodes 251 residues. Positions 36–251 match the complete 216-residue sequence of the reviewed S288C Fur1. The clone has 35 additional residues at its N terminus. |
| salvage-pairs-caution | UniProtKB:P18562 https://rest.uniprot.org/uniprotkb/P18562.json; P18562, sequence, comments[11] and uniProtKBCrossReferences[4] for AY693082. | supports | UniProt flags the initiation assignment in AAT93101.1 as erroneous and identifies an extended N terminus. This caution concerns the clone associated with the interaction screen. |
| salvage-pairs-affinity | PMID:37968396 https://pmc-oa-opendata.s3.amazonaws.com/PMC10700138.1/PMC10700138.1.xml; Results, interaction score and inclusion threshold. Methods, scoring of forward and reverse enrichments and correlations. | supports | The yeast GFP affinity purification survey assigns up to four points in each direction for prey enrichment. The correlation contributes up to two more points. The authors retained pairs scoring at least two. A score cannot specify molecular contacts or stoichiometry. |
| salvage-pairs-capture | DOI:10.1038/s41586-023-06739-5 https://pmc-oa-opendata.s3.amazonaws.com/PMC10700138.1/41586_2023_6739_MOESM4_ESM.rar; Interactome_Data/The_Yeast_Interactome_Edges.csv, row 20575, YDR020C to YNR012W, F_FDR, R_FDR and score columns. | supports | Das2 bait enriched Urk1 at the 1% false discovery rate threshold. The reverse comparison did not reach the 5% threshold. The total score of 2 came from forward enrichment alone. |
| salvage-pairs-furcapture | DOI:10.1038/s41586-023-06739-5 https://pmc-oa-opendata.s3.amazonaws.com/PMC10700138.1/41586_2023_6739_MOESM4_ESM.rar; Interactome_Data/The_Yeast_Interactome_Edges.csv, row 21366, YNR012W to YHR128W, forward flags and score columns. | supports | Urk1 bait enriched Fur1 at the 0.01% false discovery rate threshold. Four points came from the forward pull-down and two from the correlation, giving a total score of 6. |
| salvage-pairs-availability | DOI:10.1038/s41586-023-06739-5 https://pmc-oa-opendata.s3.amazonaws.com/PMC10700138.1/41586_2023_6739_MOESM4_ESM.rar; Interactome_Data/The_Yeast_Interactome_Nodes.csv, rows 486, 2562 and 2684. Check UniProt ID, inGFPlibrary, bait enrichment and Markov cluster. | supports | Urk1 and Das2 were present and enriched as GFP baits. Fur1 was absent from the bait library. The three proteins belong to cluster 160. Clustering cannot show that all three occupied one complex at the same time. |
| salvage-pairs-contacts | UniProtKB:P27515 https://rest.uniprot.org/uniprotkb/P27515.json; P27515, comments[5], interactions[0–1]. | supports | The reviewed Urk1 entry links P27515 to Q12084 and P18562 in IntAct. It lists five experiments for Das2 and four for Fur1. These database counts may include the published screens. |
| salvage-pairs-daspos | UniProtKB:Q12084 https://rest.uniprot.org/uniprotkb/Q12084.json; Q12084, genes[0], organism, sequence position 17 and uniProtKBCrossReferences[21]. | supports | The S288C Das2 sequence has glycine at position 17. The YDR020C entry links to SGD S000002427. Its reference sequence cannot establish the replacement residue in a mutant strain. |
| salvage-pairs-urkpos | UniProtKB:P27515 https://rest.uniprot.org/uniprotkb/P27515.json; P27515, genes[0], organism, sequence positions 63 and 424 and uniProtKBCrossReferences[22]. | supports | The S288C Urk1 sequence has glycine at positions 63 and 424. The YNR012W entry links to SGD S000005295. |
| salvage-pairs-kinase | hdl:1807/105127 https://hdl.handle.net/1807/105127; Sections 2.1.7 and 3.5.2, pp. 31 and 67. Figure 12A and caption, pp. 68–69. | supports | The yeast lysate assay used labeled uridine with GTP. The author measured retained radioactivity as UMP formation and normalized rates to total protein. The points summarize three biological assays with duplicate measurements. This assay did not measure CMP or resolve which enzyme made UMP. |
| salvage-pairs-urkloss | hdl:1807/105127 https://hdl.handle.net/1807/105127; Section 3.5.2, p. 67 and Figure 12A, p. 68, wild type, urk1Δ and das2Δ urk1Δ. | supports | The text reports 4% of wild-type uridine kinase activity in the URK1 deletion. The double deletion with DAS2 also gave very little activity. Both means lie below 5% on the plot. |
| salvage-pairs-dasloss | hdl:1807/105127 https://hdl.handle.net/1807/105127; Section 3.5.2, p. 67 and Figure 12A, p. 68, das2Δ and urk1Δ. | supports | The text reports 15% residual uridine kinase activity without DAS2. The plotted mean is closer to 12%. Both place this deletion above the URK1 deletion and far below wild type. |
| salvage-pairs-furloss | hdl:1807/105127 https://hdl.handle.net/1807/105127; Figure 12A and C, p. 68, fur1Δ, urk1Δ and wild type. See also section 3.5.2, p. 67. | supports | The FUR1 deletion retained less than 5% of the control signal with uridine and GTP. It also gave little activity with uracil and PRPP. The two panels measure different routes to UMP. |
| salvage-pairs-comparison | hdl:1807/105127 https://hdl.handle.net/1807/105127; Section 3.5.3, p. 71 and Figure 12C, p. 68, wild type and the single and double kinase deletions. | supports | With uracil and PRPP, each single kinase deletion retained activity near wild type. The double deletion reduced the activity by about 40%. The lysate effects therefore depend on the substrates supplied. |
| salvage-pairs-labels | hdl:1807/105127 https://hdl.handle.net/1807/105127; Table 2, p. 39, JH0409, JH0412, JH0420, JH0410, JH0416 and JH0415. Compare the Das2 control on p. 54 and section 3.7 on p. 81. | supports | Table 2 pairs the Urk1 reporter with a DAS2 deletion or the allele labeled G17E. The Das2 reporter appears with Urk1 alleles labeled G63E and G424E. The text describes replacement by aspartate, while E denotes glutamate. The labels identify the comparisons but leave the substituted residues uncertain. |
| salvage-pairs-daspoint | hdl:1807/105127 https://hdl.handle.net/1807/105127; Figure 18, p. 84, wild type, das2Δ and das2 ukase. Compare section 3.7, p. 83. | supports | The Urk1-3XHA signal was near 90% of the control after DAS2 deletion and near 60% in the kinase point mutant. The author normalized the signals to tubulin. The plot reports means and standard errors for three biological replicates. |
| salvage-pairs-urkpoint | hdl:1807/105127 https://hdl.handle.net/1807/105127; Section 3.7, p. 81 and Figure 17A, p. 82, urk1Δ and the two urk1 point mutants. | supports | The author reports Das2-3XHA signals of about 35% and 45% of wild type in the Urk1 kinase and phosphoribosyltransferase domain mutants, respectively. The deletion left less than 20%. These measurements give steady-state protein levels. |
| salvage-pairs-model | hdl:1807/105127 https://hdl.handle.net/1807/105127; Sections 3.2.8 and 3.8, pp. 46–47 and 85–86, Figure 19. | supports | The author proposes an assembly involving Urk1, Das2 and Fur1 and assigns most uridine kinase activity to Das2. The diagram interprets the deletion and protein abundance data. It does not directly measure assembly or the turnover of either protein. |
| salvage-pairs-cutoff | PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/41467_2026_70942_MOESM12_ESM.xlsx; Supplementary Data 11, MAPPIT Sv04 rows 8009 and 7727. Compare all rows labeled scRRS-v2 in Sv04 with a numeric score. | context_only | The Urk1 and Das2 score exceeds the highest of the 159 random reference scores by about 0.02857. This result narrowly clears the experiment-specific threshold. It supplies no estimate of the binding affinity. |
| salvage-pairs-roles | PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/41467_2026_70942_MOESM16_ESM.xlsx; Supplementary Data 15, Rows 2050, 3939 and 5552. Accession, collection and screen flags. | context_only | The URK1 entry comes from the additional collection. The DAS2 and FUR1 entries come from FLEXGene. Only the activation domain screening flag is true for FUR1. Both flags are true for each kinase. |
| salvage-pairs-replicates | PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/41467_2026_70942_MOESM17_ESM.xlsx; Supplementary Data 16, Row 1958, AD YDR020C and DB YNR012W, screen flags and manual score. | context_only | The first two screens have zero flags and the third has a positive flag. The three screens therefore provide one recovery for this orientation. Counting all the later comparison rows as new independent recoveries would overstate replication. |
| salvage-pairs-prior | PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/41467_2026_70942_MOESM18_ESM.xlsx; Supplementary Data 17, Rows 1188 and 2961, membership of each pair in the four sets. | context_only | The Urk1 and Das2 row includes YeRI and all three earlier data sets. The Urk1 and Fur1 row includes two earlier data sets. This table reports membership and cannot determine which construct or condition accounts for a negative retest. |
| salvage-pairs-urkclone | GenBank MN048730.1 https://www.ncbi.nlm.nih.gov/nuccore/MN048730.1; Gateway clone CCSBy3021C11, YNR012W gene feature 23..1528. Compare its translation with P27515. | context_only | Translation of the gene interval gives 501 residues followed by a stop. Every residue matches the reviewed Urk1 reference. The accession describes the entry clone. It does not establish the sequence of every fusion used in the study. |
| salvage-pairs-dasclone | GenBank AY558571.1 https://www.ebi.ac.uk/ena/browser/api/embl/AY558571; YDR020C clone FLH001359.01X, CDS 1..699 and translation AAS56897.1. Compare with Q12084. | context_only | The translated coding region gives the same 232 residues as the reviewed Das2 sequence. This is distinct from the kinase point mutant in the reporter experiment. |
| salvage-pairs-historical | PMID:20489023 https://pmc.ncbi.nlm.nih.gov/articles/PMC3983991/; First two paragraphs of the main text on affinity capture and SAINT scoring. Compare the historical citations in the 2023 interaction table. | context_only | The earlier study used affinity capture with several expression systems and selected its network by SAINT probability. I did not recover the original supplemental interaction tables. The pair-specific affinity evidence here comes from the 2023 archive. |
| cytidine-pool-strain | PMID:20620046 https://doi.org/10.1016/j.biortech.2010.06.006; p. 8808, sections 2.1 and 2.2, strain and whole-cell assay. | context_only | The authors used diploid S. cerevisiae As 2.398, a spontaneous mutant of strain 1002. They added whole yeast cells to the reaction mixture. The experiment differs from the dried S288C assay. |
| cytidine-pool-scheme | PMID:20620046 https://doi.org/10.1016/j.biortech.2010.06.006; p. 8808, Figure 1, CMP, CDP and CTP column and adjacent choline branch. | context_only | The diagram shows ATP conversion to ADP beside both CMP to CDP and CDP to CTP. It also assigns one ATP to choline phosphorylation. The diagram names neither yeast nucleotide kinase. |
| cytidine-pool-readout | PMID:20620046 https://doi.org/10.1016/j.biortech.2010.06.006; pp. 8808–8809, section 2.3, HPLC analytes. Compare p. 8812, Figure 5A and B and symbol key. | context_only | The HPLC methods list CMP, CTP and CDP-choline. The squares in Figure 5 show CDP-choline. Free CDP has no separate trace. Measuring the choline conjugate cannot establish the size of the CDP pool. |
| cytidine-pool-budget | PMID:20620046 https://doi.org/10.1016/j.biortech.2010.06.006; p. 8809, section 2.4, equations 1 and 2, numerator and denominator. | context_only | The authors calculate energy utilization from three times the amount of CDP-choline divided by twice the amount of glucose. The factor of three assumes the ATP demand per product molecule. The calculation cannot identify the immediate phosphate donor to CMP. |
| cytidine-pool-cmp-cost | RHEA:11600 https://www.rhea-db.org/rhea/11600; Rhea 142 RDF, directions 11601 and 25238, both left to right. Compare 79856 and 27687. | supports | Adding the CMP and CDP kinase equations gives CMP plus two ATP yielding CTP plus two ADP. Substituting GTP-dependent CMP phosphorylation and ATP-dependent GDP phosphorylation for the first step gives the same net equation because GTP and GDP cancel. |
| cytidine-pool-pool | RHEA:25237 https://www.rhea-db.org/rhea/25237; Rhea 142 RDF, 25238, contains1 on 25237_L and 25237_R. Compare products in 11601 and 79856. | supports | Conversion of one CDP to one CTP leaves the sum of CDP and CTP unchanged. The same holds in reverse. By contrast, phosphorylation of CMP adds one CDP to that sum before any downstream consumption. |
| cytidine-pool-ump-cost | RHEA:24400 https://www.rhea-db.org/rhea/24400; Rhea 142 RDF, 24401 and 25238, unit coefficients on both sides. Compare the CTP donor row in BRENDA literature 663751. | supports | Adding CDP plus ATP to form CTP and ADP to the transfer from CTP to UMP cancels CDP and CTP. The remaining UMP, ATP, UDP and ADP have the same coefficients as in the forward UMP kinase reaction. |
| cytidine-pool-cdp | RHEA:25237 https://www.rhea-db.org/rhea/25237; Rhea 142 RDF, rh:25238 rh:substrates rh:25237_L, rh:contains1 rh:Participant_25237_compound_1585, rh:compound rh:Compound_1585, rh:accession. | supports | RHEA:25238 assigns CDP (CHEBI:58069) to the substrates side. The unit coefficient is explicit in rh:contains1 on rh:25237_L. |
| cytidine-pool-ctp | RHEA:25237 https://www.rhea-db.org/rhea/25237; Rhea 142 RDF, rh:25238 rh:products rh:25237_R, rh:contains1 rh:Participant_25237_compound_6434, rh:compound rh:Compound_6434, rh:accession. | supports | RHEA:25238 assigns CTP (CHEBI:37563) to the products side. The unit coefficient is explicit in rh:contains1 on rh:25237_R. |
| ura8-salvage-induction | PMID:35239666 https://pmc.ncbi.nlm.nih.gov/articles/PMC8923462/; Results, Ura8 induction is specific to pyrimidine limitation. Figure 5A and B legend. | supports | The authors monitored endogenous HA-tagged Ura8 four hours after reducing the supply of uracil or adenine. They report induction at a 64-fold dilution of uracil without methionine sulfoximine (MSX). At a 256-fold dilution, even MSX failed to induce Ura8. |
| ura8-salvage-blot | DOI:10.1371/journal.pgen.1010101.g005 https://doi.org/10.1371/journal.pgen.1010101.g005; Figure 5A, uracil dilutions 1, 64 and 256, paired lanes with and without MSX. Compare Figure 5B, adenine series. | supports | Without MSX, the Ura8-HA band at 64-fold uracil dilution is stronger than at the original concentration. At 256-fold dilution the signal is weak even with MSX. Pgk1 remains visible. Adenine dilution alone gives no comparable increase. The arrows alongside the blots depict expected pool changes. |
| ura8-salvage-tag | PMID:35239666 https://pmc.ncbi.nlm.nih.gov/articles/PMC8923462/; Results, description of the endogenous HA fusions before Figure 1F. Figure 5A and B legend. | supports | The authors tagged the C terminus of Ura8 at its native locus. Figure 5 follows this reporter by Western blot. It does not report the catalytic rate of the tagged protein. |
| ura8-salvage-strain | DOI:10.1371/journal.pgen.1010101.s008 https://doi.org/10.1371/journal.pgen.1010101.s008; S5 Table, row 14, columns A–F. Compare rows 29, 30 and 44. | supports | The entry labeled URA8-HA is CY16211, a W303 derivative carrying ura3-1, ade2-1 and a triple HA tag on Ura8. Other entries combine the reporter with additional deletions. Figure 5A does not give a strain number. |
| ura8-salvage-identity | UniProtKB:P38627 https://rest.uniprot.org/uniprotkb/P38627.json; Entry 208, primaryAccession, organism, genes[0] and uniProtKBCrossReferences[20]. | supports | Reviewed S288C protein P38627 is the product of URA8 at YJR103W. The SGD cross-reference identifies S000003864. This identifies the reference protein independently of the reporter strain. |
| ura8-salvage-reaction | UniProtKB:P38627 https://rest.uniprot.org/uniprotkb/P38627.json; Entry 208, comments[1], reaction name and first reaction cross-reference. | supports | UniProt assigns the glutamine-dependent conversion of UTP to CTP to P38627 and links that reaction to RHEA:26426. |
| ura8-salvage-metal | UniProtKB:P38627 https://rest.uniprot.org/uniprotkb/P38627.json; Entry 208, comments[2], cofactors[0]. | supports | The cofactor annotation for P38627 identifies magnesium(2+) as CHEBI:18420. |
| ura8-salvage-purified | PMID:7559626 https://pubmed.ncbi.nlm.nih.gov/7559626/; Abstract, purification, subunit mass and antibody recognition. | supports | The authors purified Ura8 from a yeast cytosolic fraction. Its apparent subunit mass agreed with the predicted mass, and antibodies against a fusion containing the URA8 product recognized the purified protein. |
| ura8-salvage-kinetics | PMID:7559626 https://pubmed.ncbi.nlm.nih.gov/7559626/; Abstract, substrate saturation measurements for the URA8 enzyme. | supports | Purified yeast Ura8 showed saturation with UTP, ATP and glutamine. The reported Michaelis constants were 74 µM, 22 µM and 0.14 mM, respectively. |
| ura8-salvage-magnesium | PMID:7559626 https://pubmed.ncbi.nlm.nih.gov/7559626/; Abstract, dependence of maximal URA8 activity on magnesium. | supports | Maximal activity of purified Ura8 depended on magnesium. The reported activation constant was 2.4 mM. This value does not specify how many metal ions bind. |
| ura8-salvage-activation | PMID:7559626 https://pubmed.ncbi.nlm.nih.gov/7559626/; Abstract, GTP stimulation of the URA8 enzyme. | supports | GTP increased the activity of purified Ura8 twelvefold. The reported activation constant was 26 µM. The measurement concerns CTP synthase activity. |
| ura8-salvage-inhibition | PMID:7559626 https://pubmed.ncbi.nlm.nih.gov/7559626/; Abstract, product inhibition and response to UTP. | supports | CTP inhibited purified Ura8 with a reported IC50 of 85 µM. In its presence, the dependence of activity on UTP became cooperative. |
| ura8-salvage-role-chebi-46398 | RHEA:26426 https://www.rhea-db.org/rhea/26426; Rhea 142 RDF, 26427, 26426_L, contains1, Participant_26426_compound_6435 and Compound_6435. | supports | The forward reaction assigns UTP(4-) (CHEBI:46398) to the input side with coefficient 1. |
| ura8-salvage-role-chebi-58359 | RHEA:26426 https://www.rhea-db.org/rhea/26426; Rhea 142 RDF, 26427, 26426_L, contains1, Participant_26426_compound_4893 and Compound_4893. | supports | The forward reaction assigns L-glutamine zwitterion (CHEBI:58359) to the input side with coefficient 1. |
| ura8-salvage-role-chebi-30616 | RHEA:26426 https://www.rhea-db.org/rhea/26426; Rhea 142 RDF, 26427, 26426_L, contains1, Participant_26426_compound_6372 and Compound_6372. | supports | The forward reaction assigns ATP(4-) (CHEBI:30616) to the input side with coefficient 1. |
| ura8-salvage-role-chebi-15377 | RHEA:26426 https://www.rhea-db.org/rhea/26426; Rhea 142 RDF, 26427, 26426_L, contains1, Participant_26426_compound_1283 and Compound_1283. | supports | The forward reaction assigns water (CHEBI:15377) to the input side with coefficient 1. |
| ura8-salvage-role-chebi-37563 | RHEA:26426 https://www.rhea-db.org/rhea/26426; Rhea 142 RDF, 26427, 26426_R, contains1, Participant_26426_compound_6434 and Compound_6434. | supports | The forward reaction assigns CTP(4-) (CHEBI:37563) to the output side with coefficient 1. |
| ura8-salvage-role-chebi-29985 | RHEA:26426 https://www.rhea-db.org/rhea/26426; Rhea 142 RDF, 26427, 26426_R, contains1, Participant_26426_compound_2079 and Compound_2079. | supports | The forward reaction assigns L-glutamate(1-) (CHEBI:29985) to the output side with coefficient 1. |
| ura8-salvage-role-chebi-456216 | RHEA:26426 https://www.rhea-db.org/rhea/26426; Rhea 142 RDF, 26427, 26426_R, contains1, Participant_26426_compound_2710 and Compound_2710. | supports | The forward reaction assigns ADP(3-) (CHEBI:456216) to the output side with coefficient 1. |
| ura8-salvage-role-chebi-43474 | RHEA:26426 https://www.rhea-db.org/rhea/26426; Rhea 142 RDF, 26427, 26426_R, contains1, Participant_26426_compound_5518 and Compound_5518. | supports | The forward reaction assigns hydrogenphosphate (CHEBI:43474) to the output side with coefficient 1. |
| ura8-salvage-role-chebi-15378 | RHEA:26426 https://www.rhea-db.org/rhea/26426; Rhea 142 RDF, 26427, 26426_R, contains2, Participant_26426_compound_3249 and Compound_3249. | supports | The forward reaction assigns hydron (CHEBI:15378) to the output side with coefficient 2. |
| ura8-salvage-net | RHEA:26426 https://www.rhea-db.org/rhea/26426; Rhea 142 RDF, 26427, both sides. Compare UDP phosphorylation in 25099. | supports | Adding the two forward equations cancels UTP. One UDP and two ATP yield one CTP and two ADP, with consumption of glutamine and water and release of glutamate, phosphate and two hydrons. Neither equation uses CMP. |
| ura8-salvage-precursors | PMID:776213 https://europepmc.org/article/MED/776213; Abstract, comparison of uracil and uridine incorporation in A364A and ts-187. | context_only | Inhibition of nuclear RNA polymerases reduced conversion of uracil into UTP and CTP while sparing conversion of uridine. The authors did not distinguish the contributions of the CTP synthase isozymes in this comparison. |
| ura8-salvage-udp | PMID:1659321 https://pubmed.ncbi.nlm.nih.gov/1659321/; Abstract, phosphate acceptor ranking and UDP kinetics. | context_only | The purified yeast diphosphate kinase accepted UDP. The authors measured its kinetic parameters with UDP. The acceptor ranking alone does not identify which phosphate donor the enzyme used in cells. |
| ura8-salvage-donor | PMID:8391780 https://pubmed.ncbi.nlm.nih.gov/8391780/; Abstract, comparison of phosphate donors to yeast UMP kinase. | context_only | The authors report that CTP and UTP each supported phosphorylation of UMP, with activities in the range of 10–14% of the ATP or dATP reference. They did not trace the origin of the CTP. |
| ura8-salvage-pair | RHEA:25098 https://www.rhea-db.org/rhea/25098; Rhea 142 RDF, reaction 25099, compounds 2692 and 6372 on 25098_L and 6435 and 2710 on 25098_R. | supports | UDP accepts phosphate from ATP to form UTP and ADP. The UTP product has accession CHEBI:46398, the same species that enters reaction 26427. |
| salvage-balance-29360 | RHEA:29360 https://www.rhea-db.org/rhea/29360; Rhea 142 RDF, master 29359, direction 29360, sides 29359_L and 29359_R. I checked rh:contains1, rh:compound, accessions, formulas and charges. | supports | One 5′-UMP and one water give one uridine and one phosphate. Both the UMP and the uridine cancel if this reaction is followed by GTP-dependent uridine phosphorylation in one pool. |
| salvage-balance-27891 | RHEA:27891 https://www.rhea-db.org/rhea/27891; Rhea 142 RDF, master 27890, direction 27891, sides 27890_L and 27890_R. I checked rh:contains1, rh:compound, accessions, formulas and charges. | supports | One 3′-UMP and one water also give one uridine and one phosphate. After GTP-dependent phosphorylation only the uridine cancels. The product 5′-UMP differs from the starting nucleotide. |
| salvage-balance-27651 | RHEA:27651 https://www.rhea-db.org/rhea/27651; Rhea 142 RDF, master 27650, direction 27651, sides 27650_L and 27650_R. I checked rh:contains1, rh:compound, accessions, formulas and charges. | supports | One GTP transfers phosphate to one uridine. The products are one 5′-UMP, one GDP and one proton. The definition specifies the nucleoside and cannot establish activity on cytidine. |
| salvage-balance-24400 | RHEA:24400 https://www.rhea-db.org/rhea/24400; Rhea 142 RDF, master 24400, direction 24401, sides 24400_L and 24400_R. I checked rh:contains1, rh:compound, accessions, formulas and charges. | supports | One 5′-UMP and one ATP yield one UDP and one ADP in direction 24401. Combining this with GTP-dependent uridine phosphorylation consumes one GTP and one ATP per UDP. |
| salvage-balance-29368 | RHEA:29368 https://www.rhea-db.org/rhea/29368; Rhea 142 RDF, master 29367, direction 29368, sides 29367_L and 29367_R. I checked rh:contains1, rh:compound, accessions, formulas and charges. | supports | One CMP and one water yield one cytidine and one phosphate. Replacing the phosphate with one from ATP would restore CMP without net CMP synthesis. |
| salvage-balance-24674 | RHEA:24674 https://www.rhea-db.org/rhea/24674; Rhea 142 RDF, master 24674, direction 24675, sides 24674_L and 24674_R. I checked rh:contains1, rh:compound, accessions, formulas and charges. | supports | Direction 24675 consumes one cytidine and one ATP, giving one CMP, one ADP and one proton. This matches the net sum of the proposed GTP-dependent cytidine step and GDP phosphorylation. |
| salvage-balance-27687 | RHEA:27687 https://www.rhea-db.org/rhea/27687; Rhea 142 RDF, master 27686, direction 27687, sides 27686_L and 27686_R. I checked rh:contains1, rh:compound, accessions, formulas and charges. | supports | One GDP and one ATP yield one GTP and one ADP. Pairing this reaction with either GTP-dependent nucleoside phosphorylation cancels the guanine nucleotides if the steps use a common pool. |
| salvage-balance-79856 | RHEA:79856 https://www.rhea-db.org/rhea/79856; Rhea 142 RDF, master 79855, direction 79856, sides 79855_L and 79855_R. I checked rh:contains1, rh:compound, accessions, formulas and charges. | supports | One GTP and one CMP give one CDP and one GDP. Adding GDP phosphorylation makes the overall balance look like direct ATP use on CMP, even when GTP is the immediate donor. |

## Limits And Additional Notes

- The commercial baker’s-yeast and brewer’s-yeast samples have no reported strain, sequence or gene identifier. The 1983 gel provides apparent homogeneity, and the 1990 brewer’s-yeast preparation contains several kinase activities.
- The 1983 kinetic comparison was spectrophotometric, and the 1990 brewer’s-yeast assay followed coupled ADP formation. Direct chromatographic identification of CDP in those two ATP/CMP assays remains unverified.
- The 1990 SOC8 panel has no quantified CMP detection limit. Full matched methods for the 1992 and 1993 enzyme studies, native S288C ATP/CMP flux and the independent GTP-specific cytidine kinase remain unresolved.
- The hydrolysis and UMP inhibition measurements are cell-free. The two historical baker’s yeast preparations lack gene assignments. The uracil concentration in Table II of Natalini et al. disagrees with the stated assay quantities.
- The 2002 inhibition methods and results are inconsistent about the strain. The measured ribothymidine inhibition constants differ across preparations. The sugar inhibitor retains generic ribose identity. The comparison with glucose 6-phosphate lacks a specified stereoisomer and the analogue screen is outside the endogenous pathway.
- The two early kinase reports were assessed from indexed abstracts. The 2003 localization study was assessed from indexed publisher text and legends without the original figure images. The uridine kinetic correction was inspected as PMC text.
- The 1991 sequence paper gives a predicted mass of 24,949 Da. The two archived translations agree with the 204-residue P15700 sequence, for which UniProt reports 22,933 Da. That agreement cannot identify the commercial preparations. The 2006 report gives conflicting strain numbers and a conflicting insert description.
- The paired Ura6 characterization experiments used GTP with CMP and ATP with UMP. Their undetected diphosphates have no reported numerical upper bound. The three-enzyme cytidine series has positive CDP readings. None of the cytidine nucleotide series follows GDP.
- The 1999 CDD1 text and Fig. 4 differ in plasmid notation. The reported 143-residue translation is one residue longer than the reviewed sequence. The 1R5T structural assembly is tetrameric despite a dimer annotation. The primary activity and assembly comparisons used the PMC text and figure captions.
- The 2024 Urh1 report gives discordant masses. The structure has Ser259 where Q04179 has Leu. Tris occupies the crystal site and may contribute to differences between assays. The paper omits a substrate-specific extinction change for cytidine. The metal in 8RIH does not establish native occupancy.
- A protease protection experiment and mitochondrial fractionation support a Ynk1 intermembrane pool. The newer classification groups that space with inner membrane. The GFP atlas concerns tagged proteins. It cannot assign compartment-specific catalytic flux. The crystal hexamer and the older solution estimates concern different preparations.
- The uptake experiment does not identify a coupled ion ratio or follow the intracellular cytidine pool into individual branches. Each proposed transfer from entry is a prediction. Uracil induction and inhibition by UMP concern different preparations and readouts.
- The three Fui1 reports and the FCY2 sequence paper were assessed from indexed abstracts. The oocyte ratio concerns recombinant Fui1. The earlier FUR4 observation in the uridine study lacks a carrier-specific uptake measurement in the inspected abstract.
- The cytosine and uracil proton comparisons from 1992 and 1998 were assessed from indexed abstracts. The 1997 cytosine vesicle paper explicitly limits the accuracy of the ion ratio. The uracil estimate depends on pH, interval and background correction.
- The two FL100 translations differ from S288C. The complete assay sequences remain uncertain. The membrane binding data, transport measurements and photoaffinity signals are separate observations. The full Brèthes, Jund and Pinson papers were inspected locally.
- The rapid decrease in uracil uptake was measured in 27038a with plasmid expression. Protein loss was measured in a separate strain comparison. The chromosomal FL200 control limits generalization. The proposed intracellular binding site and the fraction of each substrate entering each salvage branch remain unresolved.
- The competition figure measures UDP. The competing CMP also supported activity in a separate acceptor series. These results neither identify the kinase by sequence nor demonstrate feedback at physiological concentrations.
- Cytosolic recovery after disruption can include nuclear release. Only Ynk1 passed the earlier compartment cutoff among the eight matched proteins. Five proteins served as markers in the later survey. The reported cytosol estimates and organelle classifier scores use different fractions.
- The original Ynk1 figure images remained unavailable. The text and legends distinguish the native comparison from the tagged protection assay. The later mitochondrial core list cites the same paper.
- Figure S9 specifies pH 8.0 and four equivalents of acetyl phosphate. The deposit gives pH 8.5 and 400 mM acetyl phosphate for 100 mM cytidine. Figure 3 specifies 200 mM. The 90 min sample listed in metadata has no matching result in either processed table. No interpolation was used.
- The downstream control in Figure S4a and the CDP-only deposit have different reported conditions and concentration profiles. The comparison does not establish a matched quantitative control for the coupled assay.
- The available 1992 and 1993 abstracts give incomplete donor and product detail. Catalog searches by DOI and PMID yielded no verified full text here. CBORG was unavailable. The underlying record, private source indexes and prior provenance were checked with ignored paths included.
- The reconstituted reference protein and variants were produced in a W303 derivative. The S288C sequence establishes reference residue numbering. The construct comparisons do not establish activity in unmodified cells.
- Figure 1 and Figure S6 compare constructs under different preparation conditions. Figure S5 compares conditions within a construct. The initial-rate fits and 3.5-hour endpoint measurements are separate comparisons.
- The 100 mM and 100 nM uridine concentrations disagree for the alcohol challenge. The main uptake comparisons do not rely on selecting a value for that experiment.
- An enrichment in vacuolar membranes and a marker-based localization score cannot determine the side on which a substrate appears. The Rhea equations represent uptake in vesicles. The proposed transfer to a cytosolic enzyme would require release from the yeast vacuole.
- The pH comparison, the nicotinamide riboside study and the nitrogen starvation study were checked at abstract level. The latter two do not trace Fun26-dependent pyrimidine flux. They cannot identify the fate of individual transported molecules.
- The earlier coupled phosphorylation time course detects CDP without identifying the enzyme responsible for each transfer. The current Ynk1 assignment rests on a separate experiment with a defined recombinant preparation. The two upstream yeast kinase assignments remain predictions.
- The protein ranges and labels in the inferred yeast events trace to human templates. They do not identify yeast isoforms, engineered truncations or a second yeast catalyst.
- The earlier cytosolic classifier score for Urk1 fell below its cutoff. The six fractionation maps include two measurements for each of three biological replicates. They locate protein, and the extract experiment measures conversion without resolving the cellular site.
- The 1992 and 1993 reports were available as abstracts. The positive statement lacks a paired donor in the abstract. Omission of CMP from the later acceptor list supplies no bound on activity. The thesis attribution comes from UniProtKB. The original thesis was unavailable for comparison.
- The 1976 S288C panel reports CDP and CTP together. It cannot establish the rate of either phosphorylation step or distinguish endogenous phosphate donors.
- Substrate saturation and metal saturation measure different quantities. The magnesium plus DTT rows account for the lower Sdt1 Km values in the main table. The overlapping Phm8 CMP values do not provide independent replication.
- The starvation study used S288C or W303 derivatives. A change in a metabolite pool cannot establish direct transfer to Urh1 or Cdd1. Figure 5 supplies no quantitative cytosine panel.
- The 2002 substrate claim is limited to the indexed abstract. New publisher responses for the 1992 and 1993 papers supplied only citation metadata.
- Figure S14 and the methods give pH 8.0 for both reactions. The corresponding metadata put 8.5 under stirring and TAPS under pH. The joint ATP/GTP field cannot identify the donor. The caption and methods supply the donor assignments.
- The article reports no intermediate buildup. The deposited tables show small diphosphate pools. Their presence establishes detection at particular times. Neither the figure nor the tabulated concentrations measure flux through an individual step.
- The first tabulated samples follow enzyme addition. They cannot establish the nominal initial CTP or UTP concentration. The peak ratios and the concentrations calculated from them are dependent observations.
- The GTP and CTP series differ in starting substrate concentration and reaction conditions. The four and six positive samples do not constitute a comparison of donor preference.
- Gross and Pogo describe joint pool changes and propose feedback by UTP and CTP. The abstract does not separate the individual nucleotides, test binding or exclude changes in transport. The two predictions depend on the same observation.
- The 1975 paper identifies UMP as the only effective nucleotide in the inhibition screen. Table II compares bases. Neither passage tells us whether UTP or CTP was tested. The fraction lacks a strain and a molecular identification.
- At the standard volume, 0.04 µM uracil as printed in Table II would supply 0.008 nmol for a reported yield of 6.5 nmol. The methods specify 8 nmol. The graph retains the discrepancy and uses the apparent Km values reported in the text.
- The two starvation reports use different readouts. Changes in uridine phosphorylation, label in RNA and triphosphate pools cannot be treated as interchangeable. The proposed nuclear pool does not establish a reaction site.
- Complementation and the kinase comparison link URA6 to UMP phosphorylation. The triphosphate phenotype does not distinguish de novo synthesis from salvage or test ATP and CMP together.
- The two Toronto theses describe different metabolite signals. The earlier report calls the accumulated compound uracil. The later uridine result includes a standard comparison. Neither measurement quantifies flux through one enzyme.
- The dissertation provides a uridine concentration series with GTP. Its ATP comparison and preliminary cytidine result lack comparable curves. The altered control is called G17E but the text describes aspartate. The graph makes no claim about the exact substitution.
- Figures 17 and 18 and the accompanying text disagree on the size of the Fur1 effect. The blots support a qualitative reduction. A change in tagged protein abundance cannot establish direct binding, turnover rate or an obligatory complex.
- The uracil assay used a mixed preparation. Recovery of Urk1 with Das2 and the pairwise interaction records cannot assign the activity to a purified second enzyme or establish a stoichiometry for a three-protein assembly.
- The two Yeast-GEM releases share the same five reaction definitions. A rule permitting either gene does not model the effect of URK1 deletion on tagged Das2 abundance. The deletion screen abstract does not resolve substrate or donor specificity.
- The GFP calls and cytosolic recovery measurements describe protein distribution under different conditions. They leave the site of the uridine reaction, substrate channeling from Fui1 and product transfer to Ura6 conditional.
- The primary abstract of Jong and Ma ranks donors and acceptors separately. The paired ATP and CDP annotation comes from BRENDA. The full paper and original product detection method were unavailable for this assessment.
- The alkaline hydrolysate of labeled baker’s yeast kinase identifies the modified amino acid without a residue number. Incorporation estimates depend on a molecular weight borrowed from brewer’s yeast. Isomerization could contribute to the minor 3-phosphohistidine signal.
- The C-terminally tagged activity preparation and N-terminally tagged structure probe different states. The free phosphate model cannot demonstrate a covalent bond to His119 or binding of CDP.
- The earlier brewer’s yeast article was available as indexed text. Its table columns were interleaved, so the forward comparison is qualitative. The yeast species differs from S. cerevisiae.
- A substrate annotation for the commercial monophosphate kinase cannot identify Ura6. The downstream CDP reaction does not establish transfer of CDP between the two preparations.
- The DUC component in 1UAQ contains a C4 carbonyl. The paper interprets the ligand as a hydrated inhibitor with a hydroxyl at that position. I used the measured geometry for comparison and the HPY single bond in 1P6O for the hydroxylated analogue. Neither complex contains cytosine itself.
- The inhibitor-free 1OX7 structure has a GSS extension, selenomethionine substitutions and two zinc ions near each active site. The nearest water oxygen is about 2 Å from the zinc coordinated by His62, Cys91 and Cys94. The physiological occupancy of the extra site remains unknown.
- The fluorine NMR comparison tested 5FPy. The kinetic data in the same paper used 5-fluorocytosine. The natural-substrate kinetic values are a UniProt annotation. The primary table was unavailable. I have not transferred a rate-limiting step from the fluorinated reaction.
- The proposed proton transfers and modeled oxygen exchange remain mechanistic hypotheses. The tracer series tracked the bases. It did not trace water oxygen, proton motion or release of ammonium.
- The caption of Figure S5 assigns the colors differently from the residue numbers and identities in 1UKY and 1UKE. I used those identities to attribute the panels. The original modeling files were unavailable for comparison.
- Panel c depicts a change to the uracil base of a linked inhibitor. The 1UKE and 2UKD component bonds put the change at C4. They cannot reconstruct the precise modeling procedure or establish an affinity for yeast Ura6.
- Table 1 reports no detectable ScURA6 activity with GMP. Its detection limit applies to this experiment. It cannot bound the activity with CMP or exclude activity with GMP in another preparation. The contact distances come from modeled atomic coordinates. They cannot determine protonation, solution occupancy or catalytic rates. I treated the magnesium difference between 1UKD and 1UKE as a deposition difference.
- The two Dictyostelium studies and the Aky2 and Aky3 comparisons use indexed abstracts for the authors’ claims. The coordinate observations come directly from the deposits. None of these records resolves the two yeast donor assignments.
- The indexed abstract identifies purified yeast UMP kinase. It leaves the strain, construct and details of individual assays unspecified. S288C provides the identifier mapping.
- The paper abstract and BRENDA rows describe one study. Its full methods were unavailable. The numerical ranges apply to groups of donors, and the ATP conditions may differ from those for the other donors.
- Each alternative reaction uses one donor with UMP. The common activity node groups these alternatives. Its output edges do not imply simultaneous production of all three diphosphates.
- The single-concentration ion comparison cannot establish affinity, bound stoichiometry or the metal used in vivo. The inhibitor results leave the modified residue unknown.
- The yeast assays leave intracellular donor use and flux open. The coupled experiments do not trace which nucleotide supplied CDP or distinguish the two sources of UDP in the UTP reaction.
- The nitrogen starvation experiments used X2180 derivatives. The S288C records establish reference identities. The tested alleles were not sequenced here.
- The 3′-UMP panel in Figure 3C uses a separate scale for pho8Δ. Approximate bar readings are relative intensities. The 5′-UMP panel uses its own normalization.
- The scheme in Figure 6A includes 3′-CMP, but a suitable standard was unavailable. The reported cytidine concentration cannot substitute for a measurement of 3′-CMP or its hydrolysis.
- The GFP fusions underwent processing. The Results give the Urh1 localization and uracil phenotype. The separate Supplementary Figure S4 was unavailable for independent reading. The direction of Fun26 transport in cells remains open.
- Kee and colleagues measured PHO84 RNA in a separate rescue experiment. Similar RNY1 transcript levels do not guarantee equal protein levels. This reporter cannot identify a pyrimidine substrate or measure Pho8 activity.
- The design names P36010. The extracted appendix has an ambiguous adjacent accession and an incomplete reading frame. Exact translated fragments of at least nine residues across forward frames match 136 of 153 protein positions. This check cannot establish full sequence identity or the strain of the construct.
- The ATP panel and Table S3 give an apparent Km of 0.28 mM. The prose gives 1.2 mM. Two points exceed the fitted maximum. The article and dissertation differ on magnesium concentration, buffer and temperature. I did not refit the data or infer equal substrate affinities.
- The isolated kinase assay reports ATP and ADP peaks. CMP-Neu5Ac in the coupled assay supports CTP availability indirectly. These measurements give no independent free CTP yield, intracellular flux or compartment assignment.
- The ADP comparison measures inhibition of a purified preparation. It does not distinguish product inhibition mechanisms or establish regulation of pyrimidine salvage in living yeast.
- Séron et al. report rapid inhibition of the chromosomal uracil permease by cytosine without presenting the measurements. Figure 6 reports an npi1 strain expressing FUR4 from a plasmid. Its uracil time course cannot quantify the cytosine effect in FL200.
- Deleting CDD1 and increasing FCY1 dosage together preclude assignment to FCY1 alone. I checked the reported mixed-cell result in the main text. The linked supplementary document was unavailable. I did not inspect Figure S1E itself.
- The reporter measurements are internal-to-total ratios. The boundary, background signal and possible delivery of GFP to the vacuole limit interpretation as intact protein. They do not measure uptake rates, endocytosis rates or free uracil concentrations.
- The dosage and deletion experiments used different backgrounds and readouts. High-copy FUR1 could reduce free uracil, but the fluorescence experiment did not assay UMP formation. I kept transfer of the imported base to Fur1 as a prediction.
- K272A and K272E are distinct substitutions. The ΔN60 peroxide comparison uses different exposure times for the fluorescence and accumulation panels. A change in steady-state transcript abundance alone does not establish a change in transcript half-life.
- Glucose and uridine were added together in Figure 2A. Figure 2B isolates the effect of uridine during synthesis. Neither panel tracks individual Fui1 molecules through an intermediate compartment.
- Free GFP survives vacuolar processing of Fur4-GFP. The Fui1 images cannot quantify intact permease in the vacuole or establish transport there. The authors also caution that prior uracil exposure complicates activity measurements.
- Figure 5B used the SA background with a separate active permease. The reduction in vacuolar signal with K272E does not directly measure ligand binding or establish the same mechanism for Fui1.
- I found no exact cytosolic GTP plus CMP equation in either direction among the 4,131 reactions of Yeast-GEM v9.0.2. That comparison concerns a single model release.
- The substrate rankings for yeast nucleoside diphosphate kinase do not give a rate for the ATP and GDP pair. Recombinant Ynk1 measurements with CDP concern a different acceptor.
- The cytidine tracer experiment did not quantify GDP recycling. Equal net equations cannot establish the direction or rate of a reaction in the extract.
- Table 2 abbreviates the deletion in JH0417 as urk. Figure 17A labels the genotype urk1Δ without giving the strain number. The plotted genotypes support the interpretation, but the lane assignments rely on the strain list.
- Figure 17 describes three independent biological replicates. The accompanying text mentions four blots. I could not reconcile the counts or the differing means given for the FUR1 deletions in figures 17 and 18.
- The deletion survey contains a single sample for each of YDR020C and YNR012W. A Fur1 intensity near the control median does not demonstrate equivalence. The filtered matrices lack rows for both kinases and the sample table lacks a YHR128W deletion.
- I verified the checksums for three complete matrices and the sample metadata. I retrieved only the regions containing the two Fur1 rows and header of the long table. The data reference digest identifies the retained selection and its provenance.
- The publisher text and legends document the Ynk1 labeling experiment. I could not inspect the original gel image or independently establish the yield of free GTP.
- The shared library returned incomplete PDF searches for the Ynk1 paper and the two older Ura6 specificity reports. The 1992 and 1993 comparisons remain limited to indexed abstracts.
- The CDP control differs between Figure S4a and the deposit. I did not combine them or infer a rate. An undetected intermediate in the coupled assay gives no quantitative upper limit without a detection threshold.
- Cancellation of GDP and GTP describes the possible net chemistry. It cannot establish pool access or nucleotide flux in living yeast.
- The shared library lookup for full text of the three older kinase papers was incomplete. The donor and acceptor comparisons rely on indexed abstracts and the linked kinetic rows where available.
- The UDP assay and the YNK gene perturbations do not identify the assayed protein and its substrate together. A compartment assignment for the reaction is a prediction.
- The two yeast reactions would have to share a nucleotide pool for the proposed recycling to occur. The equations establish stoichiometric compatibility only.
- The UDP assay concentration series conflicts with its own peak ratios. The plotted points and compiled estimates agree within rounding, but differences in the reported conditions preclude quantitative comparison of rates.
- The yeast extract assay tracks uridine and normalizes to total protein. It cannot partition the activity between enzymes or quantify GDP release. The separate assay with cytidine used ATP.
- The strain table labels the substitutions with E, which denotes glutamate, while the text names aspartate. I retained the reported allele labels only for identifying comparisons. The measurements do not identify the cause of the protein abundance changes.
- The negative Fur1 retest used one orientation and the listed entry clone has an extended N terminus. The data do not establish that the extension explains the result or that every tested fusion matched its entry clone.
- The random controls apply to one reporter experiment. The affinity scores combine distinct types of evidence. They cannot distinguish co-isolation through another protein from direct binding or show simultaneous occupancy by all three proteins.
- I reused the retained yeast interaction datasets and dissertation and checked the deposited clone records. The library searches for the older affinity paper did not provide its supplementary tables. Its full text establishes the assay design only. CBORG was unavailable.
- The S288C measurements cannot separate changes in CDP from changes in CTP. They also cannot determine how much of either nucleotide entered other products.
- Tang et al. used a different yeast strain. Their diagram and energy calculation do not measure direct transfer from ATP to CMP. The free nucleotide CDP and the product CDP-choline require separate interpretation.
- Cancelling nucleotides in a reaction sum assumes access to the same pool. Cytosolic recovery of both proteins does not establish substrate transfer, physical association or the relative flux through these routes.
- The shared library lookups were incomplete. The institutional resolver did not supply the full 1992 or 1993 reports and CBORG was unavailable. The 1993 donor comparison uses the indexed abstract and a separately identified curated reaction row.
- The restriction blot follows tagged protein. At 256-fold uracil dilution even MSX failed to induce it. This comparison cannot define a monotonic response, identify the metabolite sensed or quantify CTP production.
- The strain list places the single Ura8-HA reporter in W303. The blot legend gives no strain number. Reference protein mapping does not establish that the tagged reporter has the kinetics of the purified preparation.
- The precursor study leaves Ura7 and Ura8 unresolved. Neither predicted transfer through the common pool establishes physical association or the contribution of this route to the rise in pooled CDP and CTP.
- Shared catalog discovery was incomplete. The institutional resolver supplied the open article. I used the indexed abstract for the purified Ura8 study and checked the figure and strain table separately from the full text.
- Uridine from the two phosphate isomers is chemically identical. The hypothesis requires access to the same pool and does not measure transfer from the vacuole.
- The ATP and GTP comparisons cancel GDP and GTP only when GDP phosphorylation can occur in the same system. They do not establish that it occurred in any particular assay.
- Restoration of 5′-UMP can consume GTP without increasing UMP. The calculated balance does not measure how often this happens.
- All 54 participant roles in thirteen Rhea reactions agree, including the two UDP molecules produced by the UTP and UMP reaction and two protons released during CTP synthesis.
- The shared identifier update added two Rhea identifiers and the corresponding terms. It left the earlier definitions and eight exact protein mappings intact.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20270101T174654Z-yeast-salvage-balance
kind: record
repository: CultureBotAI/PathwayMech
title: What can uridine recovery and nucleotide balances establish in yeast pyrimidine
  salvage?
started_at: '2027-01-01T17:46:25.824132Z'
finished_at: '2027-01-01T17:46:54.419941Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The same agent curated and assessed this record. This is a self-review.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: needs_curation
scientific_review: true
summary: Hydrolysis of either 3′-UMP or 5′-UMP releases uridine. Rephosphorylation
  with GTP would return 5′-UMP in both cases, provided the same uridine pool is accessible.
  Recycling GDP with ATP can obscure the first phosphate donor. The catalyst for GTP-dependent
  cytidine phosphorylation and the ATP-dependent activity of Ura6 on CMP remain unresolved.
source:
  git_revision: f49e2f8d68d925c201aea6ca034e3e42b796c617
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
    sha256: aff944988bd4fc4d50bee934e0335e98d6b8ff6205d7c3c0a33c3211c8a0b498
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 00a08a401f986b419c035a77e7008a7a3a6f616f59aa8059e6d2916a6ca2a6a8
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: fc7bd871d7925bda44172868c0e9a4f4339529ec1c3e2b82b2da90519f709c11
    role: context
  - path: data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml
    sha256: 439e688057cdad029aee84f084b850d11936911f61c8e913e697b03d22e5b95b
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
  - path: history/records/salvage-pathways-of-pyrimidine-ribonucleotides/2027-01-01T172631Z-codex-6c365b.yaml
    sha256: 13bf6d06ac9e5363e380888bff2de99a40bcf41dcca6ca1ae060baedac3792f5
    role: context
  - path: research/causal_graphs/2026-12-10/yeast-shuttle-salvage-balance-0101-application.json
    sha256: b9d1c17e3dd9cede601804bdb4dee3eb1a8f033ed5a813f7aa3ae4a0b75a6b8c
    role: context
  - path: reviews/structured/20270101T123742Z-yeast-ura8-salvage/review.yaml
    sha256: 4c4beaffe482373efc9ebcfe1428c2bed5dfbc20757a6693e28192b775a7af0a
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
  selection: The full yeast pyrimidine salvage record, eight exact protein mappings,
    thirteen Rhea reactions, both detailed mechanisms, the diagram and the two disputed
    kinase assignments. The comparison separates the 3′ and 5′ forms of UMP and distinguishes
    assays on uridine from assays on cytidine.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
checks:
- check_id: render-pages
  name: just render-pages
  command: just render-pages
  status: passed
  required: true
  exit_code: 0
  summary: Rendered all 330 records.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: sssom-export
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: All source mappings agree with the earlier export.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: kgx-export
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/m5-shuttle-salvage-balance-0101/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/m5-shuttle-salvage-balance-0101/kgx
  status: passed
  required: true
  exit_code: 0
  summary: The independently exported 21,066 edges and 6,870 nodes match the page
    downloads.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: lint
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Ruff checks passed.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: validate-strict
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: The closed schema validated 330 records.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: check-identifiers
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: All identifier and label policies passed for 330 records.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: validate-history
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: History checks passed for all record events.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: check-pages
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: All 330 records agree with the generated pages.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: validate
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Project validation passed for all 330 records.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: test
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8527 passed, 3 skipped, 22 warnings.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: The curation commit passed whitespace checks.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/salvage-pathways-of-pyrimidine-ribonucleotides.yaml
  locator: All participants, activities, evidence, endpoint qualifiers, predictions
    and source mappings in the maintained record.
  accessed_at: '2027-01-01T17:46:53.786330Z'
  support: supports
  snapshot_sha256: 439e688057cdad029aee84f084b850d11936911f61c8e913e697b03d22e5b95b
  summary: The graph has 66 participants, 28 reactions, 309 edges including 74 predictions,
    181 references and eight exact protein mappings. Two detailed mechanisms contain
    17 more links.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20270101T123742Z-yeast-ura8-salvage/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2027-01-01T17:46:53.786330Z'
  support: context_only
  snapshot_sha256: 4c4beaffe482373efc9ebcfe1428c2bed5dfbc20757a6693e28192b775a7af0a
  summary: The preceding review separated Ura8 synthesis of CTP from the two uncertain
    kinase assignments. It retained both findings.
- evidence_id: projection
  kind: record_content
  reference: pages/records/gomodel_YeastPathways_YEAST-RNT-SALV.html
  locator: Rendered pathway, all 309 links and both detailed networks, browse page,
    map, index, downloads and mapping export.
  accessed_at: '2027-01-01T17:46:53.786330Z'
  support: supports
  summary: All 309 links and the additional 17 links resolve. Seventeen coefficients
    and two descriptions changed in the edge export. The nodes, detailed reactions
    and eight mappings are unchanged.
  snapshot_sha256: 37d8a92f41a50f2d5bafff453bf73bf923fc87c385170e661c6c8d6e05878a59
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/yeast-shuttle-salvage-balance-0101-application.json
  locator: Two-record application report, record and history hashes, description and
    mechanistic edge changes for gomodel:YeastPathways_YEAST-RNT-SALV.
  accessed_at: '2027-01-01T17:46:53.786330Z'
  support: supports
  snapshot_sha256: b9d1c17e3dd9cede601804bdb4dee3eb1a8f033ed5a813f7aa3ae4a0b75a6b8c
  summary: The two-record application includes seventeen unit coefficients in this
    record. The graph now gives 104 coefficients. It preserves 2,551 direct, 238 endpoint
    and 144 detailed evidence entries.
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
- evidence_id: entry-ura6
  kind: database
  reference: SGD:S000001507
  locator: YeastCyc YKL024C-MONOMER, URA6 header and synonym, Reactions and Pathways.
    Follow the link to RXN-11832.
  snapshot_sha256: 454c14bd44fa18d75b6bbba3404f23068ceb03d0f03da6154c3626c1323168df
  support: supports
  summary: YeastCyc identifies SOC8 as URA6. It lists ATP with UMP in the forward
    direction and ATP with CMP in a reversible reaction. The two entries describe
    different acceptors. The listing does not resolve the conflicting CMP measurements.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: entry-ura6-import
  kind: database
  reference: gomodel:YeastPathways_YEAST-RNT-SALV
  locator: '#/facts/46, #/individuals/38/annotations and /type, #/individuals/46/type
    and #/individuals/84/annotations.'
  snapshot_sha256: a68c94e10d046c1047f9d8056f5f0bcbb8551f93c88980daf59173db036b46ab
  support: supports
  summary: RO:0002333 links RXN-11832 to SGD:S000001507. The activity label pairs
    CMP with ATP. Its imported GO:0004127 type is marked obsolete in the model. The
    donor and ribonucleotide here follow the reaction label and chemical roles. The
    assignment to Ura6 remains a prediction.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: entry-urk1-import
  kind: database
  reference: gomodel:YeastPathways_YEAST-RNT-SALV
  locator: '#/facts/24, #/individuals/37/annotations and /type, #/individuals/49/type
    and #/individuals/78/annotations.'
  snapshot_sha256: a68c94e10d046c1047f9d8056f5f0bcbb8551f93c88980daf59173db036b46ab
  support: supports
  summary: RO:0002333 links CYTIDINEKIN-RXN to SGD:S000005295. The activity label
    specifies cytidine with GTP despite its uridine kinase type. The model records
    conversion of an SGD pathway. The assignment to Urk1 remains a prediction.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: entry-urk1
  kind: database
  reference: SGD:S000005295
  locator: YeastCyc YNR012W, URK1 gene and enzyme header, Reactions, CYTIDINEKIN-RXN
    and Pathways, YEAST-RNT-SALV.
  snapshot_sha256: b36e7023263476782f7e078b6e75ab9c59663e37608219acbf012efe840648a2
  support: supports
  summary: The URK1 page lists GTP with cytidine and links this reaction to the ribonucleotide
    salvage pathway. Its ATP-dependent cytidine analog is the deoxyribonucleoside.
    The page lists uridine with ATP and with GTP separately. Those entries cannot
    identify the donor used with cytidine in yeast.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: entry-fui1
  kind: database
  reference: UniProtKB:P38196
  locator: '#/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/20, #/sequence
    / #/uniProtKBCrossReferences/33, #/uniProtKBCrossReferences/34, #/uniProtKBCrossReferences/36,
    #/uniProtKBCrossReferences/39'
  snapshot_sha256: 1e2e23292981328457d5de6b82b4fe2dd4dd1c74065248145024f279757ea094
  support: supports
  summary: The 639-residue FUI1 reference protein in S288C has locus YBL042C and the
    SGD cross-reference S000000138. The mapping identifies the yeast protein without
    assigning its exact sequence to other strains. SGD supplies direct-assay annotations
    for plasma membrane, uridine transporter activity and uridine transmembrane transport.
    All three cite PMID 16854981. A separate screen also assigns a vacuolar location.
    None of these annotations establishes exclusive localization.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: entry-fui1-growth
  kind: primary_source
  reference: PMID:9485596
  locator: Europe PMC MED 9485596, abstract, YBL042 disruption, allelism and growth
    comparison. / Europe PMC MED 9485596, abstract, penultimate sentence on FUI1 dosage
    and FUR4.
  snapshot_sha256: 84b5dbb370784b308dbff0ffe2f0448aad9cc971c898d9afa1dd47aa04f5d0db
  support: supports
  summary: Wagner and colleagues report that the disrupted YBL042 locus is allelic
    to FUI1. Neither the disruption strain nor the fui1 mutant could use uridine as
    the sole pyrimidine source. This phenotype connects Fui1 to salvage without identifying
    the intracellular route. The authors distinguish suppression of a uracil transport
    phenotype by increased FUI1 dosage from transport of uracil by Fui1. They also
    report a contribution of Fur4 to uridine transport. The abstract gives no rate
    or ion ratio for that contribution.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: entry-fui1-uptake
  kind: primary_source
  reference: PMID:10827169
  locator: Europe PMC MED 10827169, abstract, radiolabeled uridine influx in yeast,
    gene disruption and expression comparisons. / Europe PMC MED 10827169, abstract,
    uridine affinity and comparison with Fun26.
  snapshot_sha256: 545326339bba16cc0f5574da5ac9f27a0220077ccfc3e092294468f898ed55b9
  support: supports
  summary: Disrupting FUI1 abolished uridine influx in the tested yeast and expression
    of its cDNA restored uptake. FUN26 disruption and expression did not give the
    corresponding effects. The authors attribute cell-surface uridine entry to Fui1.
    The reported uridine Km for Fui1 was 22 ± 3 µM. The separate oocyte experiment
    in this article tested Fun26. The authors found tagged Fun26 mainly on intracellular
    membranes. They did not measure the downstream fate of imported uridine.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: entry-fui1-coupling
  kind: primary_source
  reference: PMID:16854981
  locator: Europe PMC MED 16854981, abstract, Fui1 uptake in yeast lacking both endogenous
    permeases. / Europe PMC MED 16854981, abstract, electrophysiological comparison
    in Xenopus oocytes.
  snapshot_sha256: af3788f2cad87691fc4d12ab76c8deb2962fb3b901687021abff62d1908dd960
  support: supports
  summary: In yeast lacking both FUR4 and FUI1, production of Fui1 supported uridine
    uptake. Uptake increased at acidic pH and was sensitive to a protonophore. These
    observations support proton dependence in yeast without determining the coupling
    ratio. Electrophysiology on recombinant yeast Fui1 in Xenopus oocytes showed cotransport
    of one proton per uridine. The reported ratio applies to this expression system.
    The yeast comparison used an uptake assay.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: entry-uridine-function
  kind: database
  reference: GO:0015394
  locator: 'QuickGO JSON, #/results/0/id, /name, /aspect, /definition/text and /isObsolete.'
  snapshot_sha256: 7f13bfbc5b1d49969dd958d20d2405f1f4f67c7e0cacc47ae87a12ca221909ed
  support: supports
  summary: The defined symport reaction moves uridine and a proton from outside to
    inside. The equation has one of each species on each side. It specifies neither
    the transporter nor the organism.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: entry-uridine-transport
  kind: database
  reference: GO:0015862
  locator: 'QuickGO JSON, #/results/0/id, /name, /aspect, /definition/text and /isObsolete.'
  snapshot_sha256: 742e63ca6fdf39010874af7a2cb69072b6b71f62cda8c54b49cd0908e52bd9d3
  support: supports
  summary: This process covers directed movement of uridine across a lipid bilayer.
    The direction of entry follows the uptake experiment.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: entry-fcy2-sequences
  kind: database
  reference: UniProtKB:P17064
  locator: '#/references/0/citation, #/references/0/referenceComments, #/uniProtKBCrossReferences/0,
    #/features/21, #/features/22'
  snapshot_sha256: a98e6ac80726c3a3dfd7ece11f2d4a48c33dbe6094e49cdd76788e8d6087d143
  support: supports
  summary: The reviewed entry links PMID 2191181 to FL100. The X51751 translation
    CAA36040.1 has two flagged differences from S288C, Met in place of Val192 and
    Gly in place of Ala261. These annotations cannot identify the exact construct
    in every uptake study.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: entry-fcy2-deposit
  kind: database
  reference: NCBIProtein:CAA36040.1
  locator: ENA X51751.1, ID and DT lines, RX publication link, source strain, CDS
    201..1802, protein_id and translation.
  snapshot_sha256: 597c327f6b23f14ed4fcd8e03b268f3d2ed81d27156e2376686d862a47f819e1
  support: supports
  summary: The FL100 record links PMID 2191181 to CAA36040.1. Its 533-residue translation
    has Met192 and Gly261. These account for both differences with P17064. The earlier
    sequence provides context for the Met192 numbering in the 1992 comparison.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: entry-fcy2-length
  kind: primary_source
  reference: PMID:2191181
  locator: Europe PMC MED 2191181, abstract, opening and closing sentences on the
    sequenced segment and genetic map.
  snapshot_sha256: b9c7e737b7081389558112701966776c7599c085f856c2efcc588f893faaaa70
  support: supports
  summary: The authors deduce a protein of 533 residues from the cloned segment and
    place FCY2 on chromosome V. Their membrane fold is a proposal. The abstract does
    not identify the residues of the later uptake constructs.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: entry-fcy2-uptake
  kind: primary_source
  reference: PMID:6387700
  locator: Schmidt et al. (1984), PMC391906, p. 6277 Table 1, FL100, vector and pAB
    rows. See p. 6278 for the complementation analysis. / PMC391906, p. 6278 Table
    2, cytosine and hypoxanthine columns. Compare the last paragraph of p. 6279.
  snapshot_sha256: 4bc8dea668fb1910745b11fdb932d78bc5bf43c441b03a31660741a9aa38d700
  support: supports
  summary: The initial rate of cytosine uptake relative to FL100 was 0.013 for the
    deficient strain with vector and 3.4 with pAB. The authors linked the complementing
    fragment to FCY2 by genetic analysis. This comparison concerns uptake of the free
    base. The cytosine Km values for wild type and II 4–9 were 2.8 and 3.0 µM. Their
    maximal rates were 15 and 27 amol per cell per minute. The hypoxanthine values
    of 10 and 31 fit the discussion’s threefold comparison more closely. The rates
    are substrate specific.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: entry-fcy2-bands
  kind: primary_source
  reference: PMID:6387700
  locator: PMC391906, p. 6278 Figure 2 and legend, p. 6279 Results and p. 6280 first
    full paragraph on specificity.
  snapshot_sha256: 4bc8dea668fb1910745b11fdb932d78bc5bf43c441b03a31660741a9aa38d700
  support: supports
  summary: The authors assign a 120 kDa photoaffinity signal in the plasma membrane
    to the transport system. They report protection by cytosine and other substrates.
    The displayed competitors in Fig. 2 are adenine, uracil and ATP. This signal does
    not identify the later antibody bands.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: entry-cytosine-variant
  kind: primary_source
  reference: PMID:1483463
  locator: Brèthes et al. (1992), p. 786, Strains, Activity measurements and Fig.
    1A–B, open squares. Page 787, first Results paragraph. / Brèthes et al., p. 785
    summary, p. 786 Strains and pp. 787–788, pAB25 comparison. Compare Figs. 1A and
    3A, open squares.
  snapshot_sha256: d78694bf74a72734ff27f94aedfa6315f61e46f977d45d69082fe54e5fa11c4f
  support: supports
  summary: The authors measured initial uptake of labeled cytosine by intact yeast
    carrying FCY2 on pAB4. Its apparent transport constant increased over the pH range
    and the maximal rate peaked near pH 5. These measurements concern the amplified
    wild-type allele. The two NC233-10B derivatives carry FCY2 on pAB4 or fcy2-21
    on pAB25. Both transport cytosine. The variant has a higher apparent transport
    constant. The authors describe multiple substitutions. The comparison cannot attribute
    the difference to one residue.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: entry-cytosine-binding
  kind: primary_source
  reference: PMID:1483463
  locator: Brèthes et al., p. 787, Table 1, cytosine row and Fig. 2. Page 788, Fig.
    4 legend. / Brèthes et al., p. 788 Discussion, paragraph above Eq. 1, and p. 789
    Scheme 1 and Fig. 5.
  snapshot_sha256: d78694bf74a72734ff27f94aedfa6315f61e46f977d45d69082fe54e5fa11c4f
  support: supports
  summary: Plasma membranes from pAB4 cells bound cytosine. Table 1 gives half-saturation
    at 4.38 ± 0.73 µM at pH 4.5 and 13.2 ± 3.7 µM at pH 6.0. The pH 5.0 cell is undetermined.
    The pAB25 value in Fig. 4 is for the variant. These binding measurements are distinct
    from uptake. The authors discuss proton coupling. The one-to-one assumption used
    for the binding model concerns hypoxanthine. The cytosine uptake curves do not
    measure the number of protons accompanying that base.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: entry-cytosine-proton
  kind: primary_source
  reference: PMID:1293884
  locator: Hopkins et al. (1992), Europe PMC MED 1293884, abstract, opening sentence
    and interpretation of cytosine accumulation.
  snapshot_sha256: 8854d794fbd7699ca19dd6d81c31db12bec8661df1dfec2a19d1d4683c253512
  support: supports
  summary: In ATP-depleted cells of NC233-10b carrying pII4-9, the authors measured
    about one proton equivalent per cytosine at pH 5–6. They interpreted uptake of
    this base as close to unit symport. This is an estimate for the overexpressed
    permease in that preparation.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: entry-vesicles
  kind: primary_source
  reference: PMID:9360962
  locator: Pinson et al. (1997), pp. 28919–28920, strains, hybrid vesicles and Fig.
    2, circles versus crosses. / Pinson et al. (1997), pp. 28921–28923, Fig. 6A–C,
    Table I and Discussion on stoichiometry and alternative mechanisms.
  snapshot_sha256: e1d096e5a71d061ee55cd8ed7f94c1ecf2808cae917a1ba219c997ea8a004e0d
  support: supports
  summary: The authors combined yeast plasma membrane fractions with liposomes containing
    bovine heart cytochrome c oxidase. Energized vesicles from NC233-10B[pAB4] with
    multicopy FCY2 accumulated labeled cytosine. The permease-null NC233-10B[pJDB]
    control stayed near background. With the pH gradient abolished, the vesicles failed
    to accumulate cytosine even when a potential remained. Accumulation persisted
    with the pH gradient alone. The data fit one proton per cytosine but could not
    resolve the ratio accurately. Replacing potassium with sodium preserved uptake.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: entry-cytosine-function
  kind: database
  reference: GO:0015209
  locator: 'QuickGO JSON, #/results/0/id, /name, /aspect, /definition/text and /isObsolete.'
  snapshot_sha256: 2cfd0d1a40ef54620792ae41caaacee051348068dedcaa81fc566b4f0d75d40f
  support: supports
  summary: The defined molecular activity transfers cytosine across a membrane. This
    term concerns the free base and does not specify a proton ratio.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: entry-cytosine-process
  kind: database
  reference: GO:0015856
  locator: 'QuickGO JSON, #/results/0/id, /name, /aspect, /definition/text and /isObsolete.'
  snapshot_sha256: 4d6a370f6acf1effdde68d917a92490ab762617e005a6433b6f034b0856d41f6
  support: supports
  summary: The process covers movement of cytosine into, out of or within cells. The
    uptake assays identify inward transport here.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: entry-fur4
  kind: database
  reference: UniProtKB:P05316
  locator: '#/organism/taxonId, #/genes/0, #/uniProtKBCrossReferences/21, #/sequence
    / #/uniProtKBCrossReferences/35, #/uniProtKBCrossReferences/36, #/uniProtKBCrossReferences/37,
    #/uniProtKBCrossReferences/39, #/uniProtKBCrossReferences/40'
  snapshot_sha256: 03b6b5a69fceb55d9c7789e4f59cc192ac02e3bde6169cca6b86bf4d179e5b53
  support: supports
  summary: The 633-residue FUR4 reference protein in S288C has locus YBR021W and the
    SGD cross-reference S000000225. The mapping identifies the yeast protein without
    assigning its exact sequence to other strains. The plasma membrane, cation symport
    and uracil transport annotations refer to the same primary study, PMID 8948441.
    The uracil import annotation uses phylogenetic evidence. A separate screen places
    Fur4 in the fungal vacuole as well.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: entry-fur4-sequence
  kind: database
  reference: UniProtKB:P05316
  locator: '#/references/0, #/uniProtKBCrossReferences/2, #/features/13, #/features/14,
    #/features/15, #/sequence/value'
  snapshot_sha256: 03b6b5a69fceb55d9c7789e4f59cc192ac02e3bde6169cca6b86bf4d179e5b53
  support: supports
  summary: UniProt links the FL100 study to X06830 and flags differences from CAA29986.1.
    The S288C residues Met217, Lys229 and Gly320 correspond to Ile, Arg and Arg in
    the earlier translation. S288C has Lys at position 272.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: entry-fur4-deposit
  kind: database
  reference: NCBIProtein:CAA29986.1
  locator: ENA X06830.1, ID and DT lines, RX publication link, source strain, CDS
    241..2142, protein_id and translation.
  snapshot_sha256: 955facb1c3372d09d4dff16a3089b710113dc106122334845d41fddd4904dbfd
  support: supports
  summary: The FL100 record links PMID 3276521 to CAA29986.1. This 633-residue translation
    contains Ile217, Arg229 and Arg320. It agrees with P05316 at Lys272. These comparisons
    do not establish the complete sequence of the protein assayed in 1995.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: entry-uracil-function
  kind: database
  reference: GO:0015210
  locator: 'QuickGO JSON, #/results/0/id, /name, /aspect, /definition/text and /isObsolete.'
  snapshot_sha256: 14b22c60326ac50968c45e926f1fe2fa7e4f195dedff63d1fa2a75771cbc722d
  support: supports
  summary: The molecular function transfers uracil across a membrane. The term itself
    does not impose an ion ratio or identify the carrier.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: entry-uracil-transport
  kind: database
  reference: GO:1903791
  locator: 'QuickGO JSON, #/results/0/id, /name, /aspect, /definition/text and /isObsolete.'
  snapshot_sha256: a1515192ec36a7aa99c5dfb87df700f8558739f4636ac8527eb9458854c410fb
  support: supports
  summary: This process covers movement of uracil across a membrane. The uptake experiments
    establish the inward direction of the activity here.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: entry-fur4-clone
  kind: primary_source
  reference: PMID:6290876
  locator: Chevallier (1982), PMC369885, p. 978 Table 1 and uracil assay, p. 980 Table
    2 and footnotes. Compare p. 981 Table 3.
  snapshot_sha256: 5b3ed0c2efdf1227ef5c0ec3bf3be3e0bac2b886998efc6539a00fbc80ece31d
  support: supports
  summary: NC100-7A carries fur4-6. It gave no measurable uracil uptake. TR1 and TR26
    gave 11.4 and 11.8 times the uptake of GRF18 Δura2. Relative cytosine uptake was
    0.93 and 0.92 against that same reference. The deficient recipient had a different
    growth supplement for the cytosine assay.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: entry-fur4-deletion
  kind: primary_source
  reference: PMID:3276521
  locator: Jund et al. (1988), p. 418 Table 1 and uptake assay, p. 419 Results, Figs.
    1–2 and Table 2.
  snapshot_sha256: 01266a0baaee5be7b6625a223b288f7295865f89c86763c62f604faf1c5f68a7
  support: supports
  summary: The internal deletion strain EW3-1B had no detectable uracil transport.
    The cloned intact gene on a multicopy plasmid gave high activity relative to FL100.
    Loss of activity depended on the deletion. The altered C terminus in Δ4 retained
    transport at a lower maximum rate.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: entry-fur4-membrane
  kind: primary_source
  reference: PMID:8948441
  locator: Urban-Grimal et al. (1995), PMC1136801, p. 848 strains and membrane preparation,
    p. 849 Fig. 2, lanes 7–8 and Results.
  snapshot_sha256: a88826cb549a7b006d14292c21dd4c45ec8f3401880b824381fce1945265ca7a
  support: supports
  summary: In the NC122-sp6 deletion background, plasma membrane fractions contained
    comparable permease signals for cloned FUR4 and K272E relative to the membrane
    ATPase control. Gross failure to reach this fraction does not explain the variant’s
    low uptake.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: entry-fur4-kinetics
  kind: primary_source
  reference: PMID:8948441
  locator: PMC1136801, p. 848 uptake methods, p. 849 Fig. 3 and p. 850 Table 1, transport
    columns and accompanying text. / PMC1136801, pp. 848 and 850, membrane binding
    assay and Table 1, binding columns. See discussion on p. 851.
  snapshot_sha256: a88826cb549a7b006d14292c21dd4c45ec8f3401880b824381fce1945265ca7a
  support: supports
  summary: For initial uracil uptake the apparent Km values were 2.5 ± 0.3 µM for
    the wild type and 162 ± 72 µM for K272E. The variant also had a lower maximal
    rate. Subtraction of residual vector-control uptake particularly affects the estimate
    for the variant. Equilibrium uracil binding to isolated plasma membranes gave
    dissociation constants of 0.74 ± 0.04 and 50.3 ± 10.3 µM for wild type and K272E.
    These are distinct from uptake Km values. The comparison cannot separate a direct
    contribution to binding from a conformational effect.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: entry-uracil-coupling
  kind: primary_source
  reference: PMID:9806893
  locator: Eddy and Hopkins (1998), Europe PMC MED 9806893, abstract, ATP depletion,
    plateau and comparison with the basal rate. / Europe PMC MED 9806893, abstract,
    relation between average rates over increasing intervals.
  snapshot_sha256: bb1ab59a3c5936bb33296654e4ce25992190e023e2fbb16dc3c92adaee18481e
  support: supports
  summary: The authors compared uracil and proton uptake in ATP-depleted yeast overproducing
    the carrier. The strain could not metabolize uracil. They estimated that proton
    symport accounted for more than 87% of uracil flux. This experiment does not trace
    synthesis of UMP. From the relation between mean rates of proton and uracil uptake,
    Eddy and Hopkins estimated approximately three protons per uracil at pH 4.2 and
    close to two at pH 6.5. The estimates apply to the overproducing strain and the
    indicated conditions.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: entry-uracil-ratio
  kind: primary_source
  reference: PMID:9806893
  locator: Europe PMC MED 9806893, abstract, basal proton uptake, early rates and
    final comparison with metabolizing cells.
  snapshot_sha256: bb1ab59a3c5936bb33296654e4ce25992190e023e2fbb16dc3c92adaee18481e
  support: supports
  summary: At pH 4.2 and 4.8 the background proton flux precluded a unique ratio from
    the initial phase. The authors distinguish the depleted preparation from cells
    with active energy metabolism. The reported mean ratios do not define a fixed
    coefficient.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: entry-uracil-feedback
  kind: primary_source
  reference: PMID:10074071
  locator: PMC93577, Table 1 and Results on rapid inactivation, Fig. 6 and legend,
    27038a with p195gF. / PMC93577, end of Results on inhibition following Fig. 6.
    Discussion, paragraph on underphosphorylation and the allosteric hypothesis.
  snapshot_sha256: c7ff969983ad1c43979c09982b8fa7df2832bf29a9a002ceb4fb62f081109fbc
  support: supports
  summary: After shutoff of GAL10-driven expression in the npi1 background, exposure
    to uracil rapidly depressed subsequent tracer uptake even after washing. After
    uracil removal, activity rose from roughly one quarter of the initial value to
    about two thirds by the final point. Unexposed controls retained nearly full activity.
    The authors could not demonstrate comparable rapid inhibition by uracil in FL200
    with only the chromosomal permease. They propose binding at an intracellular site.
    The assay measured transport activity and does not establish that binding mechanism.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: entry-fur4-turnover
  kind: primary_source
  reference: PMID:10074071
  locator: PMC93577, Table 1, results and legend for Fig. 4, 23344C and the fur1 deletion
    derivative with p195gF.
  snapshot_sha256: c7ff969983ad1c43979c09982b8fa7df2832bf29a9a002ceb4fb62f081109fbc
  support: supports
  summary: At 90 minutes after expression shutoff, the permease signal with uracil
    was weaker than without uracil in both the parental and fur1 deletion backgrounds.
    This result separates the turnover response from the conversion of uracil into
    UMP by Fur1. It is a protein abundance measurement.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: entry-sgd-gtp
  kind: database
  reference: https://pathway.yeastgenome.org/YEAST/NEW-IMAGE?object=CYTIDINEKIN-RXN&type=REACTION
  locator: YeastCyc, CYTIDINEKIN-RXN, Enzymes and Genes, equation notice, Enzyme Commission
    Summary and References.
  snapshot_sha256: 0b3d9ad4e45e34e637b65d4953c39293c380a6f14fb9f876e71fa865df85e1cd
  support: supports
  summary: The reaction associates URK1 with EC 2.7.1.213 but explicitly flags an
    equation difference. The cited enzyme summary concerns an archaeon. This page
    identifies the annotation and does not validate GTP use by yeast Urk1.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: entry-sgd-cmp
  kind: database
  reference: https://pathway.yeastgenome.org/YEAST/NEW-IMAGE?object=RXN-11832&type=REACTION
  locator: YeastCyc, RXN-11832, Enzymes and Genes, EC entries and References.
  snapshot_sha256: 0472561191bb5d61f3c9b115ff84730a8fb7ac105379c8c641095b915c6e2974
  support: supports
  summary: The entry names URA6 and groups EC 2.7.4.14 with EC 2.7.4.25. The nonyeast
    references on that reaction do not resolve the ribonucleotide specificity of yeast
    Ura6.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: entry-sgd-pathway
  kind: database
  reference: https://pathway.yeastgenome.org/YEAST/NEW-IMAGE?object=YEAST-RNT-SALV&type=PATHWAY
  locator: YeastCyc, YEAST-RNT-SALV, Summary, paragraph on imported pyrimidines.
  snapshot_sha256: 768b4160156c8a2b5e238975f484b54ddfa0f1f6e0a6ce2ae615fb1ecf41e32a
  support: supports
  summary: The SGD pathway description identifies Fur4 for uracil, Fcy2 for cytosine
    and Fui1 for uridine. Its references include the 1982 and 1988 Fur4 papers, the
    1984 and 1990 Fcy2 studies and the 1998 Fui1 report. Each relationship was checked
    against the corresponding publication or abstract.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: entry-cytosine-abstract
  kind: primary_source
  reference: https://europepmc.org/article/MED/1483463
  locator: Europe PMC MED 1483463, abstract, pAB4 and pAB25 transport and equilibrium
    binding comparison.
  snapshot_sha256: 2f28aa5d4162da4ba728b328e8d554e926718a7a4caff3b78627e720e6906089
  support: supports
  summary: For each of the three bases the variant has a higher apparent transport
    constant. The equilibrium model fits hypoxanthine. It cannot give an independent
    ion ratio for cytosine.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: entry-vesicle-abstract
  kind: primary_source
  reference: https://europepmc.org/article/MED/9360962
  locator: Europe PMC MED 9360962, abstract, hybrid vesicles and ion comparisons.
  snapshot_sha256: 4d72cec32dc1878d79ddacd071530a492f7907260afb5cc9017f9be16366519c
  support: supports
  summary: The abstract distinguishes the effect of the pH gradient on accumulation
    from the effect of internal pH on rate. It gives no exact proton coefficient.
    The null control and the limitations on the estimate were checked in the full
    article.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: entry-panel-4
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/fff7/93577/dfd39f7767f2/jb0691330004.jpg
  locator: PMC93577, original Fig. 4 and corresponding legend in PMID 10074071.
  snapshot_sha256: 28b69299f3365f5ffcd2052a3254504be6a018d48d813a0139f309e4cc0de1b5
  support: supports
  summary: The uracil exposure lanes show weaker permease signals at the final point
    in both backgrounds. The experiment tracks turnover in 23344C and a derivative
    lacking FUR1. It is distinct from the uptake experiment in 27038a.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: entry-panel-6
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/fff7/93577/9481f9b3a67b/jb0691330006.jpg
  locator: PMC93577, original Fig. 6 and corresponding legend in PMID 10074071.
  snapshot_sha256: a83f32009103e65f5ff35543a9de4999c0f1db272819931ec0d8ac8c28d3ee03
  support: supports
  summary: The exposed series drops to about one quarter of its initial uptake. Recovery
    after removal of uracil is partial. The control remains high. This transport change
    in npi1 cells does not demonstrate an allosteric binding site.
  accessed_at: '2026-12-20T10:30:54.468049Z'
- evidence_id: salvage-kinase-fur1-recovery
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (B) Cytosolic pool estimates, row 507, A–G and M.
    Compare (A) Protein copy numbers, row 473, A–C.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: Fur1 (P18562, YHR128W) has mean cytosolic recovery 0.9433 with standard
    deviation 0.0038 over six maps. The remaining fraction is 0.0567. The estimate
    describes the protein group.
  accessed_at: '2026-12-28T08:23:46.883977Z'
- evidence_id: salvage-kinase-design
  kind: primary_source
  reference: PMID:41330938
  locator: Results, Establishment of the DOMs spatial proteomics approach, Figure
    1a–c. Methods, Yeast strains and Cytosolic pool analysis.
  snapshot_sha256: 40e548d5bca26c46d3fb4facf256c81a840314e065823a2c62e6334fab8c28bd
  support: supports
  summary: The six steady-state maps represent three biological replicates of unperturbed
    W303-derived yeast with two technical replicates each. The cytosolic estimate
    uses intensities weighted by protein recovery in each of seven fractions. Proteins
    released during fractionation can enter the supernatant.
  accessed_at: '2026-12-28T08:23:46.884095Z'
- evidence_id: salvage-kinase-fur1-marker
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (C) SVM predictions, row 3, A–F and (D) SVMs vs reference
    database, row 3, A–H. Supplementary Data 2, (B) Compartment markers, row 105,
    A–D.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: The reference assigns Fur1 to the cytosol. The classifier assigns the protein
    to the cytosol with very high confidence. The same protein served as a training
    marker. Agreement gives limited independent support.
  accessed_at: '2026-12-28T08:23:46.884597Z'
- evidence_id: salvage-kinase-classification
  kind: primary_source
  reference: PMID:41330938
  locator: Methods, Organellar mapping data analysis in DOM-ABC, SVM compartment classification,
    Cytosolic pool analysis and Comparison of SVM localization predictions with reference
    database.
  snapshot_sha256: 40e548d5bca26c46d3fb4facf256c81a840314e065823a2c62e6334fab8c28bd
  support: supports
  summary: The classifier used profiles across the six organelle fractions. The cytosolic
    fraction was excluded. A protein with an organelle assignment and more than 30%
    cytosolic recovery was considered potentially dual in distribution. The classifier
    score is not a fraction of the cellular protein.
  accessed_at: '2026-12-28T08:23:46.884689Z'
- evidence_id: salvage-kinase-fur1-cutoff
  kind: primary_source
  reference: DOI:10.1016/j.cbpa.2018.10.026
  locator: Supplementary data 3, Cytosol, A665–E665. Cutoff at D119–E119. See the
    legend on Vacuole, A1.
  snapshot_sha256: 89360626ba39ddf4b5b074f99563fd5e9ba9911bfcb77edcbae0b777ae4b480b
  support: supports
  summary: The FUR1 row (P18562) has an unfiltered cytosol score of 0.2504 against
    a cutoff of 0.6974. The score falls below the cutoff. The unfiltered label is
    not an assignment.
  accessed_at: '2026-12-28T08:23:46.884777Z'
- evidence_id: salvage-kinase-earlier
  kind: primary_source
  reference: PMID:30503867
  locator: Paragraph par0180 and Figure 2. Supplementary data 1–4.
  snapshot_sha256: 22466db6d0acd3f5a0b6da45fa9c9833b0c3b71670a8bd16021d135002f0bbf0
  support: supports
  summary: The classifier used 2,846 common protein groups from four experiments,
    including two with a nuclear preparation. The unfiltered output and the assignments
    retained after applying compartment cutoffs are distinct.
  accessed_at: '2026-12-28T08:23:46.884867Z'
- evidence_id: salvage-kinase-ura6-recovery
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (B) Cytosolic pool estimates, row 440, A–G and M.
    Compare (A) Protein copy numbers, row 409, A–C.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: Ura6 (P15700, YKL024C) has mean cytosolic recovery 0.9240 with standard
    deviation 0.0079 over six maps. The remaining fraction is 0.0760. The estimate
    describes the protein group.
  accessed_at: '2026-12-28T08:23:46.885370Z'
- evidence_id: salvage-kinase-ura6-marker
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (C) SVM predictions, row 35, A–F and (D) SVMs vs
    reference database, row 32, A–H. Supplementary Data 2, (B) Compartment markers,
    row 93, A–D.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: The reference assigns Ura6 to the cytosol. The classifier assigns the protein
    to the cytosol with very high confidence. The same protein served as a training
    marker. Agreement gives limited independent support.
  accessed_at: '2026-12-28T08:23:46.885848Z'
- evidence_id: salvage-kinase-ura6-cutoff
  kind: primary_source
  reference: DOI:10.1016/j.cbpa.2018.10.026
  locator: Supplementary data 3, Cytosol, A691–E691. Cutoff at D119–E119. See the
    legend on Vacuole, A1.
  snapshot_sha256: 89360626ba39ddf4b5b074f99563fd5e9ba9911bfcb77edcbae0b777ae4b480b
  support: supports
  summary: The URA6 row (P15700) has an unfiltered cytosol score of 0.2469 against
    a cutoff of 0.6974. The score falls below the cutoff. The unfiltered label is
    not an assignment.
  accessed_at: '2026-12-28T08:23:46.885937Z'
- evidence_id: salvage-kinase-urh1-recovery
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (B) Cytosolic pool estimates, row 3425, A–G and M.
    Compare (A) Protein copy numbers, row 3104, A–C.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: Urh1 (Q04179, YDR400W) has mean cytosolic recovery 0.9661 with standard
    deviation 0.0145 over six maps. The remaining fraction is 0.0339. The estimate
    describes the protein group.
  accessed_at: '2026-12-28T08:23:46.886407Z'
- evidence_id: salvage-kinase-urh1-cutoff
  kind: primary_source
  reference: DOI:10.1016/j.cbpa.2018.10.026
  locator: Supplementary data 3, Cytosol, A527–E527. Cutoff at D119–E119. See the
    legend on Vacuole, A1.
  snapshot_sha256: 89360626ba39ddf4b5b074f99563fd5e9ba9911bfcb77edcbae0b777ae4b480b
  support: supports
  summary: The URH1 row (Q04179) has an unfiltered cytosol score of 0.2923 against
    a cutoff of 0.6974. The score falls below the cutoff. The unfiltered label is
    not an assignment.
  accessed_at: '2026-12-28T08:23:46.886488Z'
- evidence_id: salvage-kinase-urk1-recovery
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (B) Cytosolic pool estimates, row 848, A–G and M.
    Compare (A) Protein copy numbers, row 787, A–C.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: Urk1 (P27515, YNR012W) has mean cytosolic recovery 0.9438 with standard
    deviation 0.0112 over six maps. The remaining fraction is 0.0562. The estimate
    describes the protein group.
  accessed_at: '2026-12-28T08:23:46.886955Z'
- evidence_id: salvage-kinase-urk1-cutoff
  kind: primary_source
  reference: DOI:10.1016/j.cbpa.2018.10.026
  locator: Supplementary data 3, Cytosol, A254–E254. Cutoff at D119–E119. See the
    legend on Vacuole, A1.
  snapshot_sha256: 89360626ba39ddf4b5b074f99563fd5e9ba9911bfcb77edcbae0b777ae4b480b
  support: supports
  summary: The URK1 row (P27515) has an unfiltered cytosol score of 0.5272 against
    a cutoff of 0.6974. The score falls below the cutoff. The unfiltered label is
    not an assignment.
  accessed_at: '2026-12-28T08:23:46.887034Z'
- evidence_id: salvage-kinase-udp-assay
  kind: primary_source
  reference: DOI:10.1271/bbb1961.47.19
  locator: Page 20, Table I, footnotes a and b. Page 22, Figure 4, ordinate and legend.
  snapshot_sha256: 2a35dfc725c01ebbc7710dc8ce433d2d8cbb1aabc987ac03192651abb834f356
  support: supports
  summary: The purification assay used UMP and ATP with activity defined by UDP formation.
    The competition plots use reciprocal velocity of UDP production against reciprocal
    UMP concentration. The authors measured UDP by chromatography in this comparison.
  accessed_at: '2026-12-28T08:23:46.887993Z'
- evidence_id: salvage-kinase-comparison
  kind: primary_source
  reference: DOI:10.1271/bbb1961.47.19
  locator: Pages 21–22, Substrate specificity, Table II footnotes a–b and Figure 4.
    Pages 23–24, Discussion.
  snapshot_sha256: 2a35dfc725c01ebbc7710dc8ce433d2d8cbb1aabc987ac03192651abb834f356
  support: supports
  summary: CMP was an acceptor in the ATP series and competed with UMP in the UDP
    assay. The authors proposed a shared kinase in their preparation. The separate
    test of GTP as donor used UMP as acceptor. The table does not cross all donors
    with all acceptors.
  accessed_at: '2026-12-28T08:23:46.888313Z'
- evidence_id: salvage-kinase-preparation
  kind: primary_source
  reference: DOI:10.1271/bbb1961.47.19
  locator: Page 19, Materials and Methods. Pages 20–21, Table I, Figure 1 and Figure
    2. Pages 23–24, Discussion.
  snapshot_sha256: 2a35dfc725c01ebbc7710dc8ce433d2d8cbb1aabc987ac03192651abb834f356
  support: supports
  summary: The commercial baker’s yeast preparation showed one prominent electrophoretic
    band and had an estimated mass of 26 kDa by gel filtration. The authors inferred
    a single pyrimidine kinase. These observations do not identify its gene or establish
    identity with SOC8.
  accessed_at: '2026-12-28T08:23:46.888611Z'
- evidence_id: salvage-kinase-inhibition
  kind: primary_source
  reference: DOI:10.1271/bbb1961.47.19
  locator: Page 22, Figure 4, left panel labeled CMP and the paragraph above Table
    II.
  snapshot_sha256: 2a35dfc725c01ebbc7710dc8ce433d2d8cbb1aabc987ac03192651abb834f356
  support: supports
  summary: The lines become steeper with increasing CMP and approach a common vertical
    intercept. The authors describe competitive inhibition of UMP phosphorylation.
    The CMP panel is distinct from the panels for the deoxynucleotides.
  accessed_at: '2026-12-28T08:23:46.888906Z'
- evidence_id: salvage-kinase-cdd1-recovery
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (B) Cytosolic pool estimates, row 3704, A–G and M.
    Compare (A) Protein copy numbers, row 3346, A–C.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: Cdd1 (Q06549, YLR245C) has mean cytosolic recovery 0.9968 with standard
    deviation 0.0055 over six maps. The remaining fraction is 0.0032. The estimate
    describes the protein group.
  accessed_at: '2026-12-28T08:23:46.889436Z'
- evidence_id: salvage-kinase-fcy1-recovery
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (B) Cytosolic pool estimates, row 4062, A–G and M.
    Compare (A) Protein copy numbers, row 3654, A–C.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: Fcy1 (Q12178, YPR062W) has mean cytosolic recovery 0.9502 with standard
    deviation 0.0069 over six maps. The remaining fraction is 0.0498. The estimate
    describes the protein group.
  accessed_at: '2026-12-28T08:23:46.889902Z'
- evidence_id: salvage-kinase-fcy1-marker
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (C) SVM predictions, row 246, A–F and (D) SVMs vs
    reference database, row 207, A–H. Supplementary Data 2, (B) Compartment markers,
    row 350, A–D.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: The reference assigns Fcy1 to the cytosol. The classifier assigns the protein
    to the cytosol with very high confidence. The same protein served as a training
    marker. Agreement gives limited independent support.
  accessed_at: '2026-12-28T08:23:46.890371Z'
- evidence_id: salvage-kinase-fcy1-cutoff
  kind: primary_source
  reference: DOI:10.1016/j.cbpa.2018.10.026
  locator: Supplementary data 3, Cytosol, A776–E776. Cutoff at D119–E119. See the
    legend on Vacuole, A1.
  snapshot_sha256: 89360626ba39ddf4b5b074f99563fd5e9ba9911bfcb77edcbae0b777ae4b480b
  support: supports
  summary: The FCY1 row (Q12178) has an unfiltered cytosol score of 0.2371 against
    a cutoff of 0.6974. The score falls below the cutoff. The unfiltered label is
    not an assignment.
  accessed_at: '2026-12-28T08:23:46.890499Z'
- evidence_id: salvage-kinase-ynk1-recovery
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (B) Cytosolic pool estimates, row 1349, A–G and M.
    Compare (A) Protein copy numbers, row 1253, A–C.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: Ynk1 (P36010, YKL067W) has mean cytosolic recovery 0.9332 with standard
    deviation 0.0073 over six maps. The remaining fraction is 0.0668. The estimate
    describes the protein group.
  accessed_at: '2026-12-28T08:23:46.891018Z'
- evidence_id: salvage-kinase-ynk1-marker
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (C) SVM predictions, row 322, A–F and (D) SVMs vs
    reference database, row 328, A–H. Supplementary Data 2, (B) Compartment markers,
    row 175, A–D.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: The reference assigns Ynk1 to the cytosol. The classifier assigns the protein
    to the cytosol with high confidence. The same protein served as a training marker.
    Agreement gives limited independent support.
  accessed_at: '2026-12-28T08:23:46.891501Z'
- evidence_id: salvage-kinase-ynk1-cutoff
  kind: primary_source
  reference: DOI:10.1016/j.cbpa.2018.10.026
  locator: Supplementary data 3, Cytosol, A103–E103. Cutoff at D119–E119. See the
    legend on Vacuole, A1.
  snapshot_sha256: 89360626ba39ddf4b5b074f99563fd5e9ba9911bfcb77edcbae0b777ae4b480b
  support: supports
  summary: The YNK1 row (P36010) has an unfiltered cytosol score of 0.7168 against
    a cutoff of 0.6974. The score passes the cutoff and supports the cytosolic assignment.
  accessed_at: '2026-12-28T08:23:46.891586Z'
- evidence_id: salvage-kinase-ynk1-soluble
  kind: primary_source
  reference: DOI:10.1038/s41467-017-00359-0
  locator: Supplementary Data 5, YNK1 row 952, A–M and N–Q. Compare Supplementary
    Data 2, row 58.
  snapshot_sha256: b31619df13a0b0b321f9f0e38b425e83f87534ad8ca1c7d454a356eb78f1d1f7
  support: supports
  summary: YKL067W has mean supernatant to pellet ratios of 11.4742 after sonication
    and 11.8367 after carbonate treatment. The soluble score is 0.9754. The table
    marks the soluble class in G and intermembrane space in P. One of four carbonate
    ratios is below one.
  accessed_at: '2026-12-28T08:23:46.891711Z'
- evidence_id: salvage-kinase-matrix-rule
  kind: primary_source
  reference: PMID:28819139
  locator: Results on protein classes and integration of submitochondrial localization,
    Figures 1–4.
  snapshot_sha256: 25bbbde34f60fcc7a047ba8fcdd8971f4ea9c76acaf3827007613aad3d21b2df
  support: supports
  summary: Mitochondrial fractionation and statistical classification distinguish
    soluble, peripheral and integral proteins. The integrated subcompartment assignment
    also uses other evidence. A soluble class alone cannot separate matrix from intermembrane
    space.
  accessed_at: '2026-12-28T08:23:46.891810Z'
- evidence_id: salvage-kinase-ynk1-literature
  kind: primary_source
  reference: DOI:10.1038/s41467-026-72525-2
  locator: Supplementary Data 1, core set, A728–F728 and J728–M728. Compare the headings
    in rows 3–5.
  snapshot_sha256: db3dc2e60a57b4cd83b49abefb6ab330f518f0cb06950a7d5cdfae2798d4a5a9
  support: supports
  summary: The YNK1 row names YKL067W and cites PMID 12472466 for intermembrane space.
    The final assignment is IS. Agreement with the earlier proteomics and the original
    study does not constitute a new protection assay.
  accessed_at: '2026-12-28T08:23:46.891924Z'
- evidence_id: salvage-kinase-core-list
  kind: primary_source
  reference: PMID:42086547
  locator: Results, AP-MS profiling of mitochondrial proteins, opening paragraph and
    Figure 1b.
  snapshot_sha256: 0676077f1719a62f1fca70f1b730fe46c652fe9a18c4b1e1c27fb09a98bcf54f
  support: supports
  summary: The mitochondrial core set combines prior experimental localization evidence
    and predictions. Repeated labels should be traced to their underlying source.
  accessed_at: '2026-12-28T08:23:46.892032Z'
- evidence_id: salvage-kinase-ynk1-concordance
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (E) SVMs vs LOPIT, A72–F72.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: The comparison lists P36010 (Ynk1) as cytosolic in both classification
    studies. Neither assignment excludes a second location for a fraction of the protein.
  accessed_at: '2026-12-28T08:23:46.892546Z'
- evidence_id: salvage-kinase-fcy2-recovery
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (B) Cytosolic pool estimates, row 473, A–G and M.
    Compare (A) Protein copy numbers, row 441, A–C.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: Fcy2 (P17064, YER056C) has mean cytosolic recovery 0.0000 with standard
    deviation 0.0000 over six maps. The remaining fraction is 1.0000. Recovery outside
    the cytosol fraction does not resolve a particular membrane.
  accessed_at: '2026-12-28T08:23:46.893023Z'
- evidence_id: salvage-kinase-fcy2-profile
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (C) SVM predictions, row 850, A–F and (D) SVMs vs
    reference database, row 2214, A–H.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: The reference assigns Fcy2 to the plasma membrane. The classifier assigns
    the protein to the Golgi apparatus with high confidence. The assignment disagrees
    with the reference even after considering cytosolic recovery. It is a prediction
    from a fractionation profile.
  accessed_at: '2026-12-28T08:23:46.893498Z'
- evidence_id: salvage-kinase-fcy2-cutoff
  kind: primary_source
  reference: DOI:10.1016/j.cbpa.2018.10.026
  locator: Supplementary data 3, Plasma membrane, A249–E249. Cutoff at D27–E27. See
    the legend on Vacuole, A1.
  snapshot_sha256: 89360626ba39ddf4b5b074f99563fd5e9ba9911bfcb77edcbae0b777ae4b480b
  support: supports
  summary: The FCY2 row (P17064) has an unfiltered plasma membrane score of 0.3980
    against a cutoff of 0.8418. The score falls below the cutoff. The unfiltered label
    is not an assignment.
  accessed_at: '2026-12-28T08:23:46.893578Z'
- evidence_id: salvage-kinase-fui1-recovery
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (B) Cytosolic pool estimates, row 1564, A–G and M.
    Compare (A) Protein copy numbers, row 1450, A–C.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: Fui1 (P38196, YBL042C) has mean cytosolic recovery 0.0000 with standard
    deviation 0.0000 over six maps. The remaining fraction is 1.0000. Recovery outside
    the cytosol fraction does not resolve a particular membrane.
  accessed_at: '2026-12-28T08:23:46.894060Z'
- evidence_id: salvage-kinase-fui1-marker
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (C) SVM predictions, row 2209, A–F and (D) SVMs vs
    reference database, row 2164, A–H. Supplementary Data 2, (B) Compartment markers,
    row 1602, A–D.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: The reference assigns Fui1 to the plasma membrane. The classifier assigns
    the protein to the plasma membrane with very high confidence. The same protein
    served as a training marker. Agreement gives limited independent support.
  accessed_at: '2026-12-28T08:23:46.894546Z'
- evidence_id: salvage-kinase-fui1-cutoff
  kind: primary_source
  reference: DOI:10.1016/j.cbpa.2018.10.026
  locator: Supplementary data 3, Plasma membrane, A142–E142. Cutoff at D27–E27. See
    the legend on Vacuole, A1.
  snapshot_sha256: 89360626ba39ddf4b5b074f99563fd5e9ba9911bfcb77edcbae0b777ae4b480b
  support: supports
  summary: The FUI1 row (P38196) has an unfiltered plasma membrane score of 0.5855
    against a cutoff of 0.8418. The score falls below the cutoff. The unfiltered label
    is not an assignment.
  accessed_at: '2026-12-28T08:23:46.894655Z'
- evidence_id: salvage-kinase-fur4-recovery
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, (B) Cytosolic pool estimates, row 108, A–G and M.
    Compare Supplementary Data 2, (A) Reference database, row 4732, A–D.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  summary: Fur4 (P05316, YBR021W) has mean cytosolic recovery 0.0000 with standard
    deviation 0.0000 over six maps. The remaining fraction is 1.0000. Recovery outside
    the cytosol fraction does not resolve a particular membrane.
  accessed_at: '2026-12-28T08:23:46.895172Z'
- evidence_id: salvage-kinase-fur4-coverage
  kind: primary_source
  reference: PMID:41330938
  locator: Supplementary Data 14, Steady State Maps, ProteinGroups_Yeast_Steady_State_Maps.txt
    row 156. AnalysedDatasets_Yeast_Steady_State_Maps.json, 0/1 normalized data, key
    95.
  snapshot_sha256: 40e548d5bca26c46d3fb4facf256c81a840314e065823a2c62e6334fab8c28bd
  support: supports
  summary: P05316 has zero cytosol intensity entries in all six maps. Only map 5 has
    a complete normalized profile across the six organelle fractions. A zero signal
    does not establish quantitative exclusion from a compartment.
  accessed_at: '2026-12-28T08:23:46.895279Z'
- evidence_id: salvage-kinase-ratios
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC5561175.1/41467_2017_359_MOESM4_ESM.xlsx
  locator: Supplementary Data 2, YKL067W row 58. Compare D–E with S, AF, AS, BF, BS,
    CF, CS and DF.
  snapshot_sha256: 92817f80b8f41954a4379cd073a50efe3e829756663eedf792f718545d518a6b
  support: supports
  summary: The eight measurements reproduce both reported mean ratios for Ynk1. All
    four sonication ratios are above one. One carbonate ratio is 0.6531 while the
    other three exceed nine. The average does not imply uniform recovery.
  accessed_at: '2026-12-28T08:23:46.895744Z'
- evidence_id: salvage-kinase-training
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM5_ESM.xlsx
  locator: Supplementary Data 2, (B) Compartment markers, rows 93, 105, 175, 350 and
    1602. Reference database rows 4549 and 4561.
  snapshot_sha256: d78659c95201f2e44f4ddf2003b78908d410e9c4c19519cedc799fa82c84bead
  support: supports
  summary: The classifier used Ura6, Fur1, Ynk1 and Fcy1 as cytosol markers and Fui1
    as a plasma membrane marker. Fcy2 has a plasma membrane reference but is absent
    from the marker list.
  accessed_at: '2026-12-28T08:23:46.895963Z'
- evidence_id: salvage-kinase-raw-assignments
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM6_ESM.xlsx
  locator: Supplementary Data 3, MC split Q980, Q1135, Q2838 and Q4000. SVM predictions
    rows 322, 35 and 850. ReferenceMaps_normalized_data rows 1033, 343 and 367.
  snapshot_sha256: 95f0a55f7e759e5f0ab46c3e99b8eb2c1f72bf9081db6542177c54b139a2bc0b
  support: supports
  summary: Ynk1, Ura6 and Urk1 have high cytosolic recoveries. Fcy2 has zero reported
    cytosolic recovery and the highest score for Golgi at 0.9172. The steady-state
    map does not include an organelle classifier assignment for Urk1.
  accessed_at: '2026-12-28T08:23:46.899420Z'
- evidence_id: salvage-kinase-raw-maps
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM17_ESM.zip
  locator: Supplementary Data 14, Steady State Maps, ProteinGroups_Yeast_Steady_State_Maps.txt
    rows 156, 522, 559, 595, 948, 1458, 1676, 3577, 3869 and 4241. Compare normalized
    data in AnalysedDatasets_Yeast_Steady_State_Maps.json.
  snapshot_sha256: f54c1f5f519732a75b35e86a7a9aa6f32e769968ac9671644f33ec3b1b020945
  support: supports
  summary: Each protein maps to a distinct majority accession. Normalization within
    the six organelle fractions reproduces 41 complete profiles. Urk1 has four such
    profiles, Fur4 has one, and Urh1 and Cdd1 have cytosolic estimates without complete
    organelle profiles.
  accessed_at: '2026-12-28T08:23:46.904686Z'
- evidence_id: salvage-kinase-bait
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC13350749.1/41467_2026_72525_MOESM4_ESM.xlsx
  locator: Supplementary Data 2, A–C, row 478. Compare Supplementary Data 1, core
    set row 728, BC–BD.
  snapshot_sha256: 68201bdcf2f1fac7a6d7e38573c52f4940521bbf8b444003fc80cbda3a05e760
  support: supports
  summary: The bait list records one Ynk1 attempt and the core list marks success.
    These entries do not localize a specific kinase reaction or determine the proportion
    of Ynk1 in mitochondria.
  accessed_at: '2026-12-28T08:23:46.904740Z'
- evidence_id: salvage-kinase-comparison-list
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC13350749.1/41467_2026_72525_MOESM9_ESM.xlsx
  locator: Supplementary Data 7, Final from previous sheet, A–J rows 356, 396, 400,
    401, 3353, 4544 and 4547.
  snapshot_sha256: 8d3733c5e7eb5c35a0afdf56bd980f93ea41187648adf201bd5f47cdf9429549
  support: supports
  summary: The compiled list assigns Ynk1 to mitochondria and Ura6 and Urk1 to cytosol.
    It includes the plasma membrane for all three permeases. These summary labels
    do not establish exclusive localization or negate the conflicting evidence.
  accessed_at: '2026-12-28T08:23:46.906238Z'
- evidence_id: salvage-kinase-earlier-profiles
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC6391909.1/mmc1.csv
  locator: Supplementary data 1, mmc1.csv, rows 333, 364, 386, 627, 988, 1139, 2318
    and 2689. Compare the four blocks of ten fraction columns.
  snapshot_sha256: 98abb07c6d27a0dcf6f8b75dc6ea4060f6930c6ef6e4af17527673e5d94e17e2
  support: supports
  summary: The shared profiles include Ura6, Fcy2, Fur1, Urk1, Ynk1, Fui1, Urh1 and
    Fcy1. Detection across the four experiments does not ensure passage of the individual
    compartment cutoffs.
  accessed_at: '2026-12-28T08:23:46.907045Z'
- evidence_id: salvage-kinase-earlier-markers
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC6391909.1/mmc2.xlsx
  locator: Supplementary data 2, Appendix 4.1. Marker list compared by systematic
    locus with Supplementary data 1.
  snapshot_sha256: b832649b693dbc25e467b4d6e7f10e1adeb8b940d4a47332492e60f2e04daea7
  support: supports
  summary: The eight salvage proteins with a profile in the earlier comparison do
    not occur in this training set. The later survey selected a different set of training
    proteins.
  accessed_at: '2026-12-28T08:23:46.907080Z'
- evidence_id: salvage-kinase-earlier-filter
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC6391909.1/mmc4.xlsx
  locator: Supplementary data 4, Cytosol row 80, unknownInLOPITLocalisationInHuh rows
    212, 760, 804, 1013, 1065 and 1615 and UnknownInLOPITnotHuh row 26.
  snapshot_sha256: ebb2e4f3c739a3f71707ea857c74b0708f22f023608b150345e56d0c37c47992
  support: supports
  summary: Only Ynk1 retains a location among the eight matched proteins. Ura6 and
    Urk1 are both unknown in the filtered comparison. Fcy2 and Fui1 likewise lack
    a retained plasma membrane assignment.
  accessed_at: '2026-12-28T08:23:46.907233Z'
- evidence_id: urk1-extract-comparison
  kind: primary_source
  reference: PMID:10501935
  locator: Table 1, assay 3 on p. 132 and original Figure 7 on p. 135, cytidine lanes
    for IRC103-8C and IRC103-9C.
  summary: The assay supplied ATP. The URK1 extract in the lower panel gives spots
    at the CMP and CDP positions by three minutes. The urk1-1 extract in the upper
    panel lacks those spots. This supports a role for Urk1 in entry to the nucleotide
    pool. The comparison does not identify the enzyme that added the second phosphate.
  snapshot_sha256: e150ed5d19b2e0dd759f1673a47be85bdea14049f133b41f72900c71491de65f
  support: supports
  accessed_at: '2026-12-28T09:18:47.518144Z'
- evidence_id: soc8-acceptor-comparison
  kind: primary_source
  reference: PMID:2172245
  locator: Original Figure 5, diphosphate region in the CMP and UMP lanes and the
    flanking controls.
  summary: The visible product in the UMP lane has no comparable spot in the CMP lane.
    The image provides no calibrated upper bound on activity with CMP.
  snapshot_sha256: cf4afc5fa4dd77bb56491565c3d25e4fe5e16983dde294f33d3e2e53e39efe92
  support: supports
  accessed_at: '2026-12-28T09:18:47.518144Z'
- evidence_id: cdp-cascade-identity
  kind: primary_source
  reference: PMID:42177801
  locator: Sections 2.1–2.4, Figure 3a and legend and accompanying cytidine Results.
  summary: The first enzyme in the cytidine series was bacterial P0A8F4. Yeast P15700
    supplied the monophosphate kinase and bacterial P0A644 the acetate kinase. The
    legend specifies GTP for cytidine, pH 8.0 and 200 mM acetyl phosphate. The authors
    report about 94% conversion and a dilution-corrected CTP concentration near 91
    mM.
  snapshot_sha256: 37ff1148b1299c0fa60084cf23d30215d86865bcf91e9fe8b833e67756ed94aa
  support: supports
  accessed_at: '2026-12-28T09:18:47.518144Z'
- evidence_id: cdp-donor-and-acceptor
  kind: primary_source
  reference: DOI:10.1002/bit.70247
  locator: Figures S3a–b and S9d on pp. 9 and 15. Table S1, p. 20. Table S3, 100 mM
    cytidine row.
  summary: The CMP characterization uses GTP and follows CTP. The corresponding UMP
    experiment uses ATP. The final cytidine series uses GTP and four equivalents of
    acetyl phosphate. Its CDP and CTP signals have distinct retention times. The table
    reports 94% conversion at 240 min.
  snapshot_sha256: 98ff248ad32139d98d46efe5d4fb5fc32c7afb239c265677bf421ab914707ddb
  support: supports
  accessed_at: '2026-12-28T09:18:47.518144Z'
- evidence_id: cdp-reaction-metadata
  kind: primary_source
  reference: DOI:10.48436/75wtx-m8t21
  locator: Reaction Metadata.csv, 240813_CMP_ScURA6Characterization_0.001mgmL and
    240917_C_Intensification_100mM.
  summary: The first mixture contains ScURA6 and EcAcK. The cytidine mixture adds
    EcUK. The deposit reports pH 8.5 for both. The joint ATP/GTP column leaves donor
    identity ambiguous. The cytidine row lists 400 mM acetyl phosphate and a 90 min
    sample.
  snapshot_sha256: e0051ef49a4040a945601a9aea0545067d6d569c46cff40fde9007ab27200c0b
  support: supports
  accessed_at: '2026-12-28T09:18:47.518144Z'
- evidence_id: cdp-characterization-data
  kind: primary_source
  reference: DOI:10.48436/75wtx-m8t21
  locator: Enzyme_Characterization_Timecourse_Data.csv, 240813_CMP_ScURA6Characterization_0.001mg/mL,
    all 15 analyte rows.
  summary: The five CDP rows have empty peak ratio and concentration fields. The matching
    report labels them undetectable. CTP rises from 0.1 to 6.9 mM, with no GDP column.
    These measurements cannot establish a detection limit.
  snapshot_sha256: aaa10260969660d8e9cd163dbba11f01bce40602e5ff81defd09fdf71eca292d
  support: supports
  accessed_at: '2026-12-28T09:18:47.518144Z'
- evidence_id: cdp-full-reaction-report
  kind: primary_source
  reference: DOI:10.48436/75wtx-m8t21
  locator: Cascade_Intensification_Compiled_Timecourse_Report.csv, 240917_C_Intensification_100mM,
    all ten samples, time, peak ratio and concentration fields.
  summary: The 20, 60, 180 and 240 min samples report CDP at 0.3, 0.2, 3.7 and 2.1
    mM, respectively. The other six report undetectable CDP. Time zero follows enzyme
    addition. Concentrations derive from peak ratios and the starting concentration.
  snapshot_sha256: fcdadc709079a9b7fdbd83d398e59f193ebc7471cb607cb6627f99574a3f09db
  support: supports
  accessed_at: '2026-12-28T09:18:47.518144Z'
- evidence_id: cdp-full-reaction-data
  kind: primary_source
  reference: DOI:10.48436/75wtx-m8t21
  locator: Cascade_Intensification_Timecourse_Data.csv, 240917_C_Intensification_100mM,
    all 40 analyte rows.
  summary: The 40 rows agree with the compiled signal and concentration columns for
    cytidine, CMP, CDP and CTP. At 120 min CMP was 3.6 mM. The last sample contained
    4.0 mM cytidine, 2.1 mM CDP and 93.9 mM CTP by the deposit calculation. There
    is no 90 min row or GDP series.
  snapshot_sha256: 8020a7d8d4d26ad93cad1611ca477ab75367beebff79af758f1141fc39e05fb0
  support: supports
  accessed_at: '2026-12-28T09:18:47.518144Z'
- evidence_id: cdp-chromatography
  kind: primary_source
  reference: DOI:10.48436/75wtx-m8t21
  locator: RP-HPLC Metadata.csv, 13 August CMP assay and 17 September 100 mM cytidine
    series, run_time_min and injection_volume_µL.
  summary: The CMP assay used a 4.5 min run and 10 µL injection. The cytidine series
    used a 5 min run and 5 µL injection. A common quantitative detection threshold
    cannot be inferred.
  snapshot_sha256: 9bdc37661de4e0d4e36efc4d105b4aa2f2fa1ad954402c41e67e3eee43f48e77
  support: supports
  accessed_at: '2026-12-28T09:18:47.518144Z'
- evidence_id: cdp-replicates
  kind: primary_source
  reference: DOI:10.48436/75wtx-m8t21
  locator: RepositoryData Readme.md, Cascade reactions, analytical method, enzyme
    list, replicates and file descriptions.
  summary: The deposited setup names yeast P15700 and bacterial P0A8F4 and P0A644.
    The cascade has no reported replicates. The two tabulations represent the same
    experiment.
  snapshot_sha256: 61a3a3e89870805541d4a61b3e47f1735a03964d33be311e214e044586de7236
  support: supports
  accessed_at: '2026-12-28T09:18:47.518144Z'
- evidence_id: cdp-downstream-control
  kind: primary_source
  reference: DOI:10.1002/bit.70247
  locator: Figure S4a on p. 10, EcAcK with CDP and acetyl phosphate.
  summary: The plotted control follows CTP formation from CDP with the bacterial enzyme
    alone. The caption specifies 15 mM acetyl phosphate at pH 8.0. This is a separate
    assay of the downstream enzyme.
  snapshot_sha256: 98ff248ad32139d98d46efe5d4fb5fc32c7afb239c265677bf421ab914707ddb
  support: context_only
  accessed_at: '2026-12-28T09:18:47.518144Z'
- evidence_id: cdp-downstream-deposit
  kind: primary_source
  reference: DOI:10.48436/75wtx-m8t21
  locator: Enzyme_Characterization_Timecourse_Data.csv, 240820_CDP_EcAcKCharacterization_0.001mg/mL,
    CDP and CTP rows.
  summary: The deposited EcAcK time series reports 7.8 mM CTP at two minutes and 7.2
    mM at twenty minutes. The plotted Figure S4a series is different. These values
    cannot be pooled with that figure to estimate a rate or constrain CDP turnover
    by yeast.
  snapshot_sha256: aaa10260969660d8e9cd163dbba11f01bce40602e5ff81defd09fdf71eca292d
  support: supports
  accessed_at: '2026-12-28T09:18:47.518144Z'
- evidence_id: fun26-id
  kind: database
  reference: UniProtKB:P31381
  locator: 'UniProtKB JSON, #/primaryAccession, #/organism, #/genes/0, #/uniProtKBCrossReferences/20
    and #/sequence.'
  summary: The reviewed S288C entry identifies the 517-residue product of FUN26, locus
    YAL022C, with SGD:S000000020. The primary sequence has Phe249 and Leu390. This
    identifies the reference positions for the two transport variants.
  snapshot_sha256: f1938d3a89427788ba5874f95ea4779a11d6ca2e0ac0a172d30f5bc0c8ea6392
  support: supports
  accessed_at: '2026-12-28T15:56:35.723480Z'
- evidence_id: fun26-where
  kind: database
  reference: UniProtKB:P31381
  locator: 'UniProtKB JSON, #/uniProtKBCrossReferences/35–36.'
  summary: The vacuole membrane annotation cites a direct assay from SGD. The plasma
    membrane annotation derives from phylogenetic inference. These entries have different
    evidence and do not quantify the distribution of Fun26.
  snapshot_sha256: f1938d3a89427788ba5874f95ea4779a11d6ca2e0ac0a172d30f5bc0c8ea6392
  support: context_only
  accessed_at: '2026-12-28T15:56:35.723480Z'
- evidence_id: fun26-assay
  kind: primary_source
  reference: PMID:29565807
  locator: Methods on expression and purification of ScENT1 and preparation of proteoliposomes.
  summary: The authors expressed the reference Fun26 construct and two variants in
    a W303 strain lacking Pep4. They purified the proteins from membranes and checked
    the preparations by anti-His immunoblotting and peptide analysis. Native in the
    figures denotes the reference construct.
  snapshot_sha256: e5ceeca91d109235643a08eebfe6c8fbee04c2d1617b29ee65525b3c0fca246e
  support: supports
  accessed_at: '2026-12-28T15:56:35.723480Z'
- evidence_id: fun26-uptake
  kind: primary_source
  reference: PMID:29565807
  locator: Methods on proteoliposome transport and Figure 2 legend.
  summary: The investigators measured retained tritium after filtration and subtracted
    the signal from empty liposomes. For the kinetic measurements they followed uptake
    at four times from 10 to 60 minutes. The curves describe entry into vesicles.
  snapshot_sha256: e5ceeca91d109235643a08eebfe6c8fbee04c2d1617b29ee65525b3c0fca246e
  support: supports
  accessed_at: '2026-12-28T15:56:35.723480Z'
- evidence_id: fun26-uo
  kind: primary_source
  reference: PMID:10827169
  locator: Europe PMC MED abstract, FUN26 cDNA in Xenopus oocytes and fractionation
    of yeast membranes.
  summary: Expression of Fun26 increased inward flux of labeled uridine and cytidine
    in oocytes. Uridine influx was independent of pH. In yeast, tagged Fun26 occurred
    mainly in intracellular membranes. These are separate measurements.
  snapshot_sha256: 545326339bba16cc0f5574da5ac9f27a0220077ccfc3e092294468f898ed55b9
  support: supports
  accessed_at: '2026-12-28T15:56:35.723480Z'
- evidence_id: fun26-surface
  kind: primary_source
  reference: PMID:10827169
  locator: Europe PMC MED abstract, uridine influx in transport-competent and fui1-negative
    yeast. Compare the oocyte experiment.
  summary: Deleting FUN26 did not change uridine influx in transport-competent yeast.
    Overexpressing its cDNA did not restore influx to yeast lacking Fui1. In the same
    study FUI1 cDNA restored uptake. The oocyte result cannot substitute for the yeast
    surface assay.
  snapshot_sha256: 545326339bba16cc0f5574da5ac9f27a0220077ccfc3e092294468f898ed55b9
  support: supports
  accessed_at: '2026-12-28T15:56:35.723480Z'
- evidence_id: fun26-ph
  kind: primary_source
  reference: PMID:25035431
  locator: Europe PMC MED abstract, purified Fun26 and the pH gradient comparison.
  summary: Purified Fun26 supported uptake of nucleosides into the lumen of reconstituted
    vesicles. A membrane pH difference did not stimulate transport. The experiment
    does not establish a proton ratio in a yeast vacuole.
  snapshot_sha256: 4191bcb9bb595d637d02a10c7cd6b441fbba9071b7f936bb9878079481e5a9ae
  support: context_only
  accessed_at: '2026-12-28T15:56:35.723480Z'
- evidence_id: fun26-ur
  kind: primary_source
  reference: PMID:29565807
  locator: Figure 2a, green series and Native row below the graph.
  summary: The fitted apparent Km for uridine was 327 nM and the maximum rate was
    1.98 pmol per mg per minute for the reference construct. The series measures uptake
    of labeled uridine.
  snapshot_sha256: e5ceeca91d109235643a08eebfe6c8fbee04c2d1617b29ee65525b3c0fca246e
  support: supports
  accessed_at: '2026-12-28T15:56:35.723480Z'
- evidence_id: fun26-cy
  kind: primary_source
  reference: PMID:29565807
  locator: Figure 2b, green series, right ordinate and Native row below the graph.
  summary: For cytidine the reference construct gave an apparent Km of 195 nM and
    a maximum rate of 0.95 pmol per mg per minute. The green series uses the right
    scale. The red series uses the left scale.
  snapshot_sha256: e5ceeca91d109235643a08eebfe6c8fbee04c2d1617b29ee65525b3c0fca246e
  support: supports
  accessed_at: '2026-12-28T15:56:35.723480Z'
- evidence_id: fun26-zero
  kind: primary_source
  reference: PMID:29565807
  locator: Figure 6, uridine and cytidine bars. Results on removal of residual alcohols
    and Methods on statistical analysis.
  summary: In preparations made without residual alcohols, uptake of both uridine
    and cytidine exceeded the cytarabine comparison. The figure reports accumulated
    label. It does not give rates of salvage or transport in intact yeast.
  snapshot_sha256: e5ceeca91d109235643a08eebfe6c8fbee04c2d1617b29ee65525b3c0fca246e
  support: supports
  accessed_at: '2026-12-28T15:56:35.723480Z'
- evidence_id: fun26-l390
  kind: primary_source
  reference: PMID:29565807
  locator: Figure 2a, L390A row. Compare Figure 1, uridine row.
  summary: L390A gave an apparent Km of 215 nM and a maximum rate of 1.27 pmol per
    mg per minute for uridine. Both fitted values were lower than for the reference
    construct. The separate endpoint comparison for uridine is marked nonsignificant.
  snapshot_sha256: e5ceeca91d109235643a08eebfe6c8fbee04c2d1617b29ee65525b3c0fca246e
  support: supports
  accessed_at: '2026-12-28T15:56:35.723480Z'
- evidence_id: fun26-f249
  kind: primary_source
  reference: PMID:29565807
  locator: Figure 2b, F249I row and left ordinate. Compare Figure 1, cytidine row.
  summary: With F249I the apparent Km for cytidine increased to 452 nM and the maximum
    rate increased to 29.8 pmol per mg per minute. The separate endpoint assay also
    showed increased cytidine accumulation.
  snapshot_sha256: e5ceeca91d109235643a08eebfe6c8fbee04c2d1617b29ee65525b3c0fca246e
  support: supports
  accessed_at: '2026-12-28T15:56:35.723480Z'
- evidence_id: fun26-vm
  kind: primary_source
  reference: PMID:19001347
  locator: Experimental Procedures, Yeast Strain and Cell Growth. Table I, Transport
    proteins, YAL022C row and column headings.
  summary: Fun26 was enriched with purified vacuolar membranes from W303. Table I
    lists eleven predicted membrane spans. Its GFP column gives no localization. The
    enrichment experiment supports membrane association independently of a fluorescent
    fusion.
  snapshot_sha256: aa33765947cb4b9a8fecbce0bdcd52a06cc91e265d9c4613c8bc12c2733144c0
  support: supports
  accessed_at: '2026-12-28T15:56:35.723480Z'
- evidence_id: fun26-move
  kind: primary_source
  reference: PMID:19001347
  locator: Discussion of candidate transporters, FUN26 and YGL114W, immediately before
    Proteins Degraded in Vacuoles.
  summary: The investigators suggest that the two transporters could recycle degradation
    products from the vacuole to the cytosol. The membrane preparation did not measure
    flux of either pyrimidine nucleoside.
  snapshot_sha256: aa33765947cb4b9a8fecbce0bdcd52a06cc91e265d9c4613c8bc12c2733144c0
  support: context_only
  accessed_at: '2026-12-28T15:56:35.723480Z'
- evidence_id: fun26-nm
  kind: primary_source
  reference: PMID:21349851
  locator: Europe PMC MED abstract, Fun26 localization and distribution of nicotinamide
    riboside.
  summary: The authors localize Fun26 to the vacuolar membrane and link it to the
    sizes of the vacuolar and cytosolic nicotinamide riboside pools. The pool comparison
    concerned a different nucleoside.
  snapshot_sha256: ef056e30745e19190a7849a4419a4775bd82188239e12f9b4303dc9a1df22658
  support: context_only
  accessed_at: '2026-12-28T15:56:35.723480Z'
- evidence_id: fun26-svm
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8
  locator: Supplementary Data 1, B A937–G937 and C A2806–F2806. Compare Supplementary
    Data 2, B A1818–E1818.
  summary: The estimated mean cytosol fraction for Fun26 was zero. The classifier
    assigned it to the vacuole with high confidence. Fun26 was already a vacuole marker,
    limiting the independence of that assignment.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: context_only
  accessed_at: '2026-12-28T15:56:35.723480Z'
- evidence_id: fun26-filter
  kind: primary_source
  reference: DOI:10.1016/j.cbpa.2018.10.026
  locator: Supplementary data 3, Cytosol, A863–E863 and cutoff D119–E119. Compare
    Supplementary data 4, UnknownInLOPITnotHuh, row 50.
  summary: The earlier unfiltered cytosol score for Fun26 was 0.2016 against a cutoff
    of 0.6974. The filtered comparison lists P31381 as unknown. The score cannot establish
    a soluble pool.
  snapshot_sha256: 89360626ba39ddf4b5b074f99563fd5e9ba9911bfcb77edcbae0b777ae4b480b
  support: context_only
  accessed_at: '2026-12-28T15:56:35.723480Z'
- evidence_id: fun26-bulk
  kind: primary_source
  reference: PMID:25468960
  locator: Europe PMC MED abstract, nitrogen starvation, vacuolar RNA breakdown and
    cytoplasmic nucleoside cleavage.
  summary: RNA breakdown in nitrogen-starved yeast yielded vacuolar nucleosides through
    Rny1 and Pho8. The authors implicate cytoplasmic Urh1 and Pnp1 in subsequent cleavage.
    Most resulting bases were excreted. The abstract does not assign transport to
    Fun26.
  snapshot_sha256: ee550db09d95db65eb7005cc4c815c4789410bb0017bb31719a9960575f78eaa
  support: context_only
  accessed_at: '2026-12-28T15:56:35.723480Z'
- evidence_id: fun26-ueq
  kind: database
  reference: RHEA:71520
  locator: Rhea 142 RDF, 71520, substrates 71519_L and products 71519_R, compound
    4178.
  summary: Rhea assigns one neutral uridine (CHEBI:16704) on the outside and one on
    the inside. The equation specifies no cotransported ion. The uptake assay defines
    the inside as the vesicle lumen.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-28T15:56:35.723480Z'
- evidence_id: fun26-ceq
  kind: database
  reference: RHEA:75369
  locator: Rhea 142 RDF, 75369, substrates 75367_R and products 75367_L, compound
    3062.
  summary: The directed entry takes one neutral cytidine (CHEBI:17562) from outside
    to inside. This uses the right side of the master equation as substrate. No phosphorylation
    is part of the transfer.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-28T15:56:35.723480Z'
- evidence_id: fun26-initial
  kind: primary_source
  reference: PMID:29565807
  locator: Figure 2a–b, tables and scales. Compare the legend for sample counts.
  summary: The reference fits used four trials for uridine and two for cytidine. Each
    variant had three trials. Dividing the displayed maximum rates by apparent Km
    in µM gives 6.06 and 5.91 for uridine with the reference and L390A, then 4.87
    and 65.93 for cytidine with the reference and F249I, in pmol per mg per minute
    per µM.
  snapshot_sha256: 2c42e81457da848e9a5fcfe0276632021fc35353a7c77db424c9247af0cafdb0
  support: supports
  accessed_at: '2026-12-28T15:56:35.723480Z'
- evidence_id: fun26-time
  kind: primary_source
  reference: DOI:10.3390/molecules23040732
  locator: Supporting Information, Figure S1a–b on page 4 and legend on page 1.
  summary: The representative traces compare 100 and 2,000 nM. The fits use the measurements
    at 10, 20, 50 and 60 minutes and exclude the origin. Panel b places the reference
    and F249I on the same scale, unlike Figure 2b. The faster F249I series is particularly
    clear at 2,000 nM.
  snapshot_sha256: a2e9d2b1bd3f4cac69d5fa525da00161a685e0c3739d1ea2d619c702f4954fad
  support: supports
  accessed_at: '2026-12-28T15:56:35.723480Z'
- evidence_id: fun26-mean
  kind: primary_source
  reference: PMID:29565807
  locator: Figure 1, uridine and cytidine rows, and caption. Compare Figure S5a–c.
  summary: At 100 nM the reference construct accumulated 88.7 ± 4.7 pmol/mg of uridine
    and 148 ± 18 pmol/mg of cytidine. L390A gave 62.4 ± 4.9 for uridine, marked nonsignificant.
    F249I gave 192 ± 29 for cytidine, marked significant. These are endpoint measurements
    in the preparation with residual alcohols.
  snapshot_sha256: 0ca8ff645851cdaf87de91580a48a02692f5a8ce9e924caf2e7496e2e2c3b1f9
  support: supports
  accessed_at: '2026-12-28T15:56:35.723480Z'
- evidence_id: fun26-preparation
  kind: primary_source
  reference: DOI:10.3390/molecules23040732
  locator: Supporting Information, Figure S5a–c on page 8 and legend on page 2. The
    columns compare preparations of each construct.
  summary: Without residual alcohols the reference means fell from 88.7 to 46.9 pmol/mg
    for uridine and from 148 to 66.1 for cytidine. The F249I cytidine mean fell from
    192 to 72.3. The legend describes separate tests without correction for multiple
    comparisons. These tests compare preparations within a construct.
  snapshot_sha256: a2e9d2b1bd3f4cac69d5fa525da00161a685e0c3739d1ea2d619c702f4954fad
  support: context_only
  accessed_at: '2026-12-28T15:56:35.723480Z'
- evidence_id: fun26-relative
  kind: primary_source
  reference: DOI:10.3390/molecules23040732
  locator: Supporting Information, Figure S6, page 9, uridine and cytidine rows. See
    the legend on pages 2–3.
  summary: In the preparation without residual alcohols, L390A gave greater uridine
    accumulation than the reference, 78.3 versus 46.9 pmol/mg. F249I and the reference
    gave 72.3 and 66.1 for cytidine, a nonsignificant difference. The reference column
    has nine observations and each variant has three. The main Figure 1 comparison
    cannot be generalized across preparations.
  snapshot_sha256: a2e9d2b1bd3f4cac69d5fa525da00161a685e0c3739d1ea2d619c702f4954fad
  support: context_only
  accessed_at: '2026-12-28T15:56:35.723480Z'
- evidence_id: fun26-comparator
  kind: primary_source
  reference: PMID:29565807
  locator: Figure 6, nucleoside bars and cytarabine control. See Methods on statistical
    analysis.
  summary: Both nucleoside bars are above the cytarabine reference after correction
    for empty liposomes. Cytosine is marked nonsignificant under these conditions.
    Cytidine and cytosine should not be treated as equivalent substrates.
  snapshot_sha256: 67d7b6feeb53ead524428b94f8b031f367e416ae892f3670a857b9f641c838b6
  support: supports
  accessed_at: '2026-12-28T15:56:35.723480Z'
- evidence_id: fun26-dose
  kind: primary_source
  reference: PMID:29565807
  locator: Figure 4, uridine uptake in the three exposure groups. Compare the legend,
    Results and proteoliposome assay methods.
  summary: The ethanol and methanol bars are below the water control. The legend and
    Results give 100 mM uridine, while Methods gives 100 nM. Both refer to the alcohol
    challenge. Do not assign either concentration to that comparison as an unambiguous
    value.
  snapshot_sha256: 5690bfc7133dc0cdba351c09bac479fa31dc3acc15e24d5dd6239b21049e036b
  support: context_only
  accessed_at: '2026-12-28T15:56:35.723480Z'
- evidence_id: fun26-membrane
  kind: primary_source
  reference: PMID:29565807
  locator: Figure 5, emission spectra for loaded proteoliposomes and empty liposomes.
  summary: Panel a compares proteoliposomes and panel b shows empty liposomes. The
    curves test permeability to an entrapped fluorescent marker. They do not determine
    transporter orientation, the direction across the yeast membrane or what happens
    to nucleosides in the cytoplasm.
  snapshot_sha256: 6c065b26b7ffb0455d390e6817abe398f7f69c15f6d11958a5681e83895a5bfb
  support: context_only
  accessed_at: '2026-12-28T15:56:35.723480Z'
- evidence_id: fun26-extract
  kind: primary_source
  reference: PMID:10501935
  locator: Page 132, assay 3. Page 135, Figure 7, four uridine lanes and four cytidine
    lanes in each panel.
  summary: The lower URK1 panel shows monophosphate and diphosphate spots for both
    nucleosides. The corresponding upper urk1 lanes lack these product spots. The
    reaction mixture included ATP. Fractionation of the labeled products does not
    identify a vacuolar origin or test GTP donation.
  snapshot_sha256: e150ed5d19b2e0dd759f1673a47be85bdea14049f133b41f72900c71491de65f
  support: context_only
  accessed_at: '2026-12-28T15:56:35.723480Z'
- evidence_id: fun26-donor
  kind: primary_source
  reference: DOI:10.1002/bit.70247
  locator: Supplement, page 9, Figure S3a–b, and page 15, Figure S9d, captions and
    curves.
  summary: The CMP comparison in S3a lists GTP for cytosine nucleotides. The ATP donor
    in S3b accompanies UMP. S9d starts with cytidine and uses EcUK together with ScURA6
    and EcAcK. Production of CTP in these assays leaves both proposed enzyme and donor
    pairings unresolved.
  snapshot_sha256: 98ff248ad32139d98d46efe5d4fb5fc32c7afb239c265677bf421ab914707ddb
  support: context_only
  accessed_at: '2026-12-28T15:56:35.723480Z'
- evidence_id: fun26-intermediate
  kind: primary_source
  reference: DOI:10.48436/75wtx-m8t21
  locator: Cascade_Intensification_Timecourse_Data.csv, reaction 240917_C_Intensification_100mM,
    CDP analyte, RP-HPLC concentration column.
  summary: The four detectable CDP values are 0.3, 0.2, 3.7 and 2.1 mM at 20, 60,
    180 and 240 minutes. The remaining six samples have no quantified CDP. The time
    course cannot identify the phosphate donor for each transfer.
  snapshot_sha256: 8020a7d8d4d26ad93cad1611ca477ab75367beebff79af758f1141fc39e05fb0
  support: context_only
  accessed_at: '2026-12-28T15:56:35.723480Z'
- evidence_id: fun26-control
  kind: primary_source
  reference: DOI:10.48436/75wtx-m8t21
  locator: Enzyme_Characterization_Timecourse_Data.csv, reaction 240813_CMP_ScURA6Characterization_0.001mg/mL,
    CDP analyte.
  summary: The CDP concentration field is unquantified at 0, 2, 5, 10 and 20 minutes
    in the separate CMP assay. That result describes the sampled pool. It cannot show
    that CDP was never formed.
  snapshot_sha256: aaa10260969660d8e9cd163dbba11f01bce40602e5ff81defd09fdf71eca292d
  support: context_only
  accessed_at: '2026-12-28T15:56:35.723480Z'
- evidence_id: kinase-map-cytidine
  reference: Reactome:R-SCE-8954327
  kind: database
  locator: '#/name/1, #/input, #/output, #/isInferred and #/inferredFrom/0/stIdVersion'
  summary: The yeast event lists cytidine with ATP, yielding CMP, ADP and a proton.
    Reactome inferred this reaction from the human event R-HSA-8954327.3. This is
    a separate annotation from the GTP-dependent cytidine reaction in YeastCyc.
  snapshot_sha256: c807cee06b6b0a273601e4e2c72e97ea7d08244fe3e7f4ea3cbd5fb7b7617808
  accessed_at: '2026-12-28T17:29:33.058102Z'
  support: context_only
- evidence_id: kinase-map-uridine
  reference: Reactome:R-SCE-8954327
  kind: database
  locator: '#/name/2, #/input, #/output, #/isInferred and #/inferredFrom/0/stIdVersion'
  summary: The second substrate pairing in the inferred event uses uridine and ATP
    to form UMP, ADP and a proton. It shares a catalyst record with the cytidine pairing.
  snapshot_sha256: c807cee06b6b0a273601e4e2c72e97ea7d08244fe3e7f4ea3cbd5fb7b7617808
  accessed_at: '2026-12-28T17:29:33.058102Z'
  support: context_only
- evidence_id: kinase-map-urk-protein
  reference: Reactome:R-SCE-8954327
  kind: database
  locator: '#/catalystActivity/0/physicalEntity, #/evidenceType and #/eventOf/0/stIdVersion'
  summary: The inferred catalyst R-SCE-8954322 carries the UCKL1 label and accession
    P27515. Its coordinates run from 1 to 548. These are model coordinates within
    the Reactome pyrimidine salvage pathway.
  snapshot_sha256: c807cee06b6b0a273601e4e2c72e97ea7d08244fe3e7f4ea3cbd5fb7b7617808
  accessed_at: '2026-12-28T17:29:33.058102Z'
  support: context_only
- evidence_id: kinase-map-urk-template
  reference: Reactome:R-HSA-8954322
  kind: database
  locator: '#/referenceEntity/identifier, #/startCoordinate, #/endCoordinate and #/inferredTo/11'
  summary: The human UCKL1 entity points to Q9NWZ5. The inferred yeast entry at index
    11 points back to this entity. Both use positions 1 to 548.
  snapshot_sha256: 001e7f183a107a24cea39612db87b11b8055ccdc529204fc71c29a13905dad7b
  accessed_at: '2026-12-28T17:29:33.058102Z'
  support: context_only
- evidence_id: kinase-map-urk-chain
  reference: UniProtKB:P27515
  kind: database
  locator: '#/features/0, #/sequence/length, #/genes/0 and #/uniProtKBCrossReferences/22
    and /31'
  summary: The reviewed S288C chain for Urk1 spans residues 1 to 501. The SGD identifier
    is S000005295 and the Reactome pathway is R-SCE-73614. Position 548 in the inferred
    event lies outside this chain.
  snapshot_sha256: 6d9301a9c1bee40bfab821511904f4549a85555db6dc09f29433cd006f38df2e
  accessed_at: '2026-12-28T17:29:33.058102Z'
  support: supports
- evidence_id: kinase-map-urk-location
  reference: Reactome:R-SCE-8954327
  kind: database
  locator: '#/compartment/0/accession, #/evidenceType/name, #/speciesName, #/name/1
    and #/name/2'
  summary: Reactome places both ATP-dependent nucleoside reactions in the cytosol
    (GO:0005829) by electronic inference. It supplies no measurement of the reaction
    site in yeast.
  snapshot_sha256: c807cee06b6b0a273601e4e2c72e97ea7d08244fe3e7f4ea3cbd5fb7b7617808
  accessed_at: '2026-12-28T17:29:33.058102Z'
  support: context_only
- evidence_id: kinase-map-cmp
  reference: Reactome:R-SCE-73548
  kind: database
  locator: '#/name/2, #/input, #/output, #/evidenceType and #/inferredFrom/0/stIdVersion'
  summary: Reactome lists CMP plus ATP yielding CDP plus ADP as one member of a grouped
    reaction inferred from R-HSA-73548.7. It lists dCMP and UMP separately. The entry
    does not establish turnover of CMP by a yeast preparation.
  snapshot_sha256: b34c291a23343b60869d50d8166f5b123122291587cd5b8bea8b9bf934181d3b
  accessed_at: '2026-12-28T17:29:33.058102Z'
  support: context_only
- evidence_id: kinase-map-ump
  reference: Reactome:R-SCE-73548
  kind: database
  locator: '#/name/3, #/isInferred and #/catalystActivity/0/physicalEntity/name'
  summary: One alternative in this inferred reaction is UMP plus ATP yielding UDP
    plus ADP. The catalyst entity lists P15700. Experimental activity with UMP cannot
    by itself validate the other substrates in the group.
  snapshot_sha256: b34c291a23343b60869d50d8166f5b123122291587cd5b8bea8b9bf934181d3b
  accessed_at: '2026-12-28T17:29:33.058102Z'
  support: context_only
- evidence_id: kinase-map-ura-protein
  reference: Reactome:R-SCE-73548
  kind: database
  locator: '#/catalystActivity/0/dbId, #/catalystActivity/0/displayName and #/catalystActivity/0/physicalEntity'
  summary: Catalyst activity 11142353 mentions CMPK1 and AK1 in its label. Its single
    physical entity R-SCE-73493 lists CMPK1 and P15700 with positions 1 to 196. The
    label does not identify a second yeast enzyme.
  snapshot_sha256: b34c291a23343b60869d50d8166f5b123122291587cd5b8bea8b9bf934181d3b
  accessed_at: '2026-12-28T17:29:33.058102Z'
  support: context_only
- evidence_id: kinase-map-ura-template
  reference: Reactome:R-HSA-73493
  kind: database
  locator: '#/referenceEntity/identifier, #/startCoordinate, #/endCoordinate and #/inferredTo/12'
  summary: The human CMPK1 entry references P30085. Its linked yeast entity R-SCE-73493
    repeats the human range of 1 to 196. The shared range does not demonstrate truncation
    of yeast Ura6.
  snapshot_sha256: 58e4f491d942a5bfb564e749bee02e2bca467f8ce3d5b56e86f47c21bde7c0be
  accessed_at: '2026-12-28T17:29:33.058102Z'
  support: context_only
- evidence_id: kinase-map-ura-chain
  reference: UniProtKB:P15700
  kind: database
  locator: '#/features/0, #/sequence/length, #/genes/0 and #/uniProtKBCrossReferences/23
    and /33'
  summary: The reviewed S288C Ura6 chain spans residues 1 to 204. The entry links
    SGD S000001507 to the protein and lists Reactome pathway R-SCE-499943. This sequence
    identifies the yeast protein independently of the inferred coordinates.
  snapshot_sha256: 30b0b98f2aa338a46dadfbaacdc5b532c408f6c82db0047a5fdc6ee76021ac10
  accessed_at: '2026-12-28T17:29:33.058102Z'
  support: supports
- evidence_id: kinase-map-reverse
  reference: Reactome:R-SCE-75125
  kind: database
  locator: '#/name/2, #/isInferred, #/catalystActivity/0/dbId and #/catalystActivity/0/physicalEntity/stId'
  summary: The reverse entry lists CDP plus ADP yielding CMP plus ATP. It reuses activity
    11142353 and R-SCE-73493 from the forward entry. This is a second representation
    of the inferred pairing.
  snapshot_sha256: 86372bf86b689f6cdbc42250ffbfb857615fac4325fe88d92d511abe49545354
  accessed_at: '2026-12-28T17:29:33.058102Z'
  support: context_only
- evidence_id: kinase-map-other
  reference: Reactome:R-SCE-110137
  kind: database
  locator: '#/name/3, #/inferredFrom/0/stIdVersion, #/isInferred and #/catalystActivity/0/physicalEntity'
  summary: Another inferred reaction includes CDP plus ADP yielding CMP plus ATP.
    Its AK9 entity R-SCE-6788784 also lists P15700, this time with positions 1 to
    1911. It cannot serve as evidence for a second yeast catalyst.
  snapshot_sha256: 87fbeb2382fbf4bf02f9aa49d652833b203a52193fe9ef649b728aaab23799a9
  accessed_at: '2026-12-28T17:29:33.058102Z'
  support: context_only
- evidence_id: kinase-map-other-template
  reference: Reactome:R-HSA-6788784
  kind: database
  locator: '#/referenceEntity/identifier, #/startCoordinate, #/endCoordinate and #/inferredTo/15'
  summary: The human AK9 entity references Q5TCS8 and spans positions 1 to 1911. The
    linked yeast entry R-SCE-6788784 has the same span despite its different accession.
  snapshot_sha256: f03e79482b10945f8d8453445bd9898e9d4cc1f0cd7b175772e1122a025cfe6c
  accessed_at: '2026-12-28T17:29:33.058102Z'
  support: context_only
- evidence_id: kinase-map-ura-location
  reference: Reactome:R-SCE-73548
  kind: database
  locator: '#/compartment/0/accession, #/name/2, #/name/3 and #/evidenceType/name'
  summary: The cytosol assignment (GO:0005829) applies to the entire inferred group,
    including the CMP and UMP alternatives. It does not distinguish their sites experimentally.
  snapshot_sha256: b34c291a23343b60869d50d8166f5b123122291587cd5b8bea8b9bf934181d3b
  accessed_at: '2026-12-28T17:29:33.058102Z'
  support: context_only
- reference: https://reactome.org/ContentService/data/query/R-SCE-73614
  kind: database
  locator: '#/hasEvent/0, #/evidenceType/name and #/speciesName'
  summary: Reactome places R-SCE-8954327 in its inferred yeast pyrimidine salvage
    pathway. The ATP pairings concern cytidine and uridine. Neither supplies the GTP
    reaction from the imported yeast model.
  snapshot_sha256: f981f70385e8e8b69398e5b0217d23726b2439774ff2ea2e2dc78f59b4139c46
  evidence_id: kinase-check-path-urk
  support: context_only
  accessed_at: '2026-12-28T17:29:33.058102Z'
- reference: https://reactome.org/ContentService/data/query/R-SCE-499943
  kind: database
  locator: '#/hasEvent/3, /8 and /9, #/isInferred'
  summary: The interconversion pathway contains three related entries. Indices 8 and
    9 give opposite directions for the CMPK1 group. Index 3 also includes the reverse
    CDP pairing in a different group.
  snapshot_sha256: adf52f1e52e34a762f9e0c61dc08fe9be87010a7796f0d76f79da0d66ea63b9c
  evidence_id: kinase-check-path-ura
  support: context_only
  accessed_at: '2026-12-28T17:29:33.058102Z'
- reference: https://reactome.org/ContentService/data/query/R-HSA-3656537
  kind: database
  locator: '#/hasMember/0, #/hasCandidate/0 and #/inferredTo/12'
  summary: The human candidate set contains CMPK1 as a member and AK1 as a candidate.
    The inferred yeast entity at index 12 links the set to P15700. The two human names
    are not evidence for two yeast enzymes.
  snapshot_sha256: 3804a74620d666b090f10d4d9c6206318001e903793565d51b4fa60e7cbadf29
  evidence_id: kinase-check-human-set
  support: context_only
  accessed_at: '2026-12-28T17:29:33.058102Z'
- reference: https://reactome.org/ContentService/data/query/R-HSA-6788790
  kind: database
  locator: '#/hasMember/3 and #/inferredTo/12'
  summary: The second human set includes AK9 as its fourth member and links to the
    inferred yeast entity R-SCE-6788784. The human coordinate range on that yeast
    entity exceeds the entire Ura6 chain.
  snapshot_sha256: 452667529535adc8800e0be5fa9bb5643cbee5861cb2351c4b61fdc7105df176
  evidence_id: kinase-check-human-adk
  support: context_only
  accessed_at: '2026-12-28T17:29:33.058102Z'
- reference: https://reactome.org/ContentService/data/query/R-HSA-73548
  kind: database
  locator: '#/literatureReference/0 and /1, #/speciesName, #/orthologousEvent/2'
  summary: PMIDs 11912132 and 40615 belong to the human reaction. Its orthologous
    event at index 2 links the electronic inference for yeast to this record. The
    two citations cannot be treated as yeast enzyme assays.
  snapshot_sha256: f99fadc18d3fb20fcfff140edbf3f45e474db2dd0a8a3a71a56ff8bfadf3e72d
  evidence_id: kinase-check-human-citations
  support: context_only
  accessed_at: '2026-12-28T17:29:33.058102Z'
- reference: https://reactome.org/ContentService/data/query/R-ALL-500009
  kind: database
  locator: '#/hasMember/0–2'
  summary: The input group contains dCMP, CMP and UMP as separate alternatives. The
    CMP entity R-ALL-109395 occupies index 1. Phosphorylation of one member does not
    demonstrate turnover of the other two.
  snapshot_sha256: 4fc8938bbde5cf0c96af17bdb983a29c990eb93ad0485242948df081bd0573b1
  evidence_id: kinase-check-cmp-set
  support: context_only
  accessed_at: '2026-12-28T17:29:33.058102Z'
- reference: https://reactome.org/ContentService/data/query/R-ALL-500006
  kind: database
  locator: '#/hasMember/0–2'
  summary: The product group distinguishes dCDP, CDP and UDP. The CDP member is R-ALL-110094
    at index 1. The pairing with CMP follows the named reaction, without assuming
    that arbitrary members can be interchanged.
  snapshot_sha256: ba4c4c0ac96907edfbc4aefeb1265c5afcd3e4a8b45fd44cd3b476139332599b
  evidence_id: kinase-check-cdp-set
  support: context_only
  accessed_at: '2026-12-28T17:29:33.058102Z'
- reference: PMID:6245882
  kind: primary_source
  locator: 'Europe PMC MED 6245882, #/resultList/result/0/abstractText, substrate
    comparison.'
  summary: The purified baker’s yeast adenylate kinase preparation accepted AMP alone
    among five monophosphates tested with ATP or dATP. The abstract does not identify
    the preparation as Ura6 or assign a specific ADK gene. This result cannot settle
    the Ura6 discrepancy.
  snapshot_sha256: 6b7cb28ab035c92b40729972263c69820d203e7078ed36e1adef7aac2880d74b
  evidence_id: kinase-check-adk-prep
  support: context_only
  accessed_at: '2026-12-28T17:29:33.058102Z'
- reference: UniProtKB:P15700
  kind: database
  locator: '#/comments/9/texts/0 and #/references/7'
  summary: The specificity caution groups the 1990 Freiburg thesis with PMID 1333436
    on the CMP-positive side. This is the database curator’s interpretation. The thesis
    citation supplies no assay details.
  snapshot_sha256: 30b0b98f2aa338a46dadfbaacdc5b532c408f6c82db0047a5fdc6ee76021ac10
  evidence_id: kinase-check-thesis
  support: context_only
  accessed_at: '2026-12-28T17:29:33.058102Z'
- reference: PMID:1333436
  kind: primary_source
  locator: 'Europe PMC MED 1333436, #/resultList/result/0/abstractText.'
  summary: The authors report CMP phosphorylation by yeast uridylate kinase. The abstract
    does not specify the donor in that comparison. The respiratory complementation
    measurement is a separate endpoint.
  snapshot_sha256: 36f6a4f3a565ba81c4ccef60b9adddd0aef31528f1dea9e49b9e2722aeeeb097
  evidence_id: kinase-check-study-1992
  support: context_only
  accessed_at: '2026-12-28T17:29:33.058102Z'
- reference: PMID:8391780
  kind: primary_source
  locator: 'Europe PMC MED 8391780, #/resultList/result/0/abstractText.'
  summary: The acceptor list includes GMP and dTMP. It omits CMP. The separate ranking
    of donors favors ATP and dATP. An omission cannot be converted to an upper bound
    on CMP activity.
  snapshot_sha256: 045e0dc068670ba7b6f79ab07457752755f5fd30c69070fcc4a36176d2f4bb14
  evidence_id: kinase-check-study-1993
  support: context_only
  accessed_at: '2026-12-28T17:29:33.058102Z'
- evidence_id: turnover-PHM8
  kind: database
  reference: UniProtKB:P40025 https://rest.uniprot.org/uniprotkb/P40025.json
  locator: '#/genes/0, #/organism/taxonId and #/uniProtKBCrossReferences/18'
  summary: The reviewed S288C entry UniProtKB:P40025 identifies PHM8 at YER037W and
    links it to SGD:S000000839 in taxon 559292. The reference sequence does not identify
    the strain used in each biochemical assay.
  snapshot_sha256: 543f0c574c649c69bb2ce4a7b5df9f0e0f7a84ca9f954c9ca90f2baee2b8fd9f
  support: supports
  accessed_at: '2026-12-28T23:27:04.679525Z'
- evidence_id: turnover-SDT1
  kind: database
  reference: UniProtKB:P53078 https://rest.uniprot.org/uniprotkb/P53078.json
  locator: '#/genes/0, #/organism/taxonId and #/uniProtKBCrossReferences/22'
  summary: The reviewed S288C entry UniProtKB:P53078 identifies SDT1 at YGL224C and
    links it to SGD:S000003192 in taxon 559292. The reference sequence does not identify
    the strain used in each biochemical assay.
  snapshot_sha256: 9b01d11863e81eb3b1281a90ac031defd5ba32766187608263b1171562b04435
  support: supports
  accessed_at: '2026-12-28T23:27:04.679525Z'
- evidence_id: turnover-strain
  kind: primary_source
  reference: DOI:10.1271/bbb1961.40.93 https://www.jstage.jst.go.jp/article/bbb1961/40/1/40_1_93/_pdf
  locator: p. 94, Table I, strain 5 and p. 95, Figure 2 legend
  summary: Strain 5 is haploid S. cerevisiae S288C, mating type alpha, supplied by
    H. Tamaki. Panel 2-5 is distinct from the crosses, the numbered S288C mutants
    and the later S. rouxii series.
  snapshot_sha256: c4af62b179bf3eb09d17be9239358523d470dd3774734a531cf694011eeef20d
  support: context_only
  accessed_at: '2026-12-28T23:27:04.679525Z'
- evidence_id: turnover-assay
  kind: primary_source
  reference: DOI:10.1271/bbb1961.40.93 https://www.jstage.jst.go.jp/article/bbb1961/40/1/40_1_93/_pdf
  locator: p. 94, methods 4 and 5, Reaction and Analyses
  summary: Dried haploid yeast received CMP, glucose, phosphate, magnesium sulfate
    and phosphorylcholine. The listed mixture lacks added ATP. The authors measured
    UV absorbance of material extracted from paper chromatograms. They did not identify
    the phosphate donor in the cells.
  snapshot_sha256: c4af62b179bf3eb09d17be9239358523d470dd3774734a531cf694011eeef20d
  support: context_only
  accessed_at: '2026-12-28T23:27:04.679525Z'
- evidence_id: turnover-signal
  kind: primary_source
  reference: DOI:10.1271/bbb1961.40.93 https://www.jstage.jst.go.jp/article/bbb1961/40/1/40_1_93/_pdf
  locator: p. 95, Figure 2, panel 5 and legend, open and half-filled circles
  summary: In the S288C preparation CMP fell from about 14 µmol/ml to near baseline
    by 8 h. The combined CDP plus CTP signal rose from near zero to about 7 µmol/ml.
    CDP-choline has a separate trace. The figure does not resolve the contribution
    of CDP to the combined signal.
  snapshot_sha256: c4af62b179bf3eb09d17be9239358523d470dd3774734a531cf694011eeef20d
  support: context_only
  accessed_at: '2026-12-28T23:27:04.679525Z'
- evidence_id: turnover-prior
  kind: primary_source
  reference: PMID:11934891 https://pubmed.ncbi.nlm.nih.gov/11934891/
  locator: Abstract, YGL224c identity and substrate specificity of purified protein
  summary: The authors identify the S. cerevisiae gene SDT1, also called SSM1, at
    YGL224c. Purified recombinant Sdt1 dephosphorylated both 5′-UMP and 5′-CMP. The
    drug phenotypes alone would not establish either substrate.
  snapshot_sha256: a2c8f83f5c37a64de64ba1ff65fd63dc5bfedf974a677388449d41ce89a14b94
  support: supports
  accessed_at: '2026-12-28T23:27:04.679525Z'
- evidence_id: turnover-construct
  kind: primary_source
  reference: PMID:23670538 https://pmc.ncbi.nlm.nih.gov/articles/PMC4039369/
  locator: Methods, cloning and purification of Phm8 and Sdt1
  summary: Yeast PHM8 (YER037W) and SDT1 (YGL224C) were cloned separately in modified
    pET15b. The authors produced the recombinant proteins in E. coli BL21(DE3) Gold
    and purified them by nickel affinity chromatography.
  snapshot_sha256: ff3ed308038256428223edfd23f9a0c12fb7e8c01b70536b091128a6ba984e1f
  support: supports
  accessed_at: '2026-12-28T23:27:04.679525Z'
- evidence_id: turnover-substrates
  kind: primary_source
  reference: PMID:23670538 https://pmc.ncbi.nlm.nih.gov/articles/PMC4039369/
  locator: Figure 4C and legend, CMP and UMP bars
  summary: Purified Phm8 released phosphate from CMP and UMP in a screen of 90 metabolites.
    With 5 mM magnesium the plotted specific activities are about 5.5 and 1.2 µmol/min/mg
    respectively. The readout measures phosphate release, without separately quantifying
    either nucleoside.
  snapshot_sha256: ff3ed308038256428223edfd23f9a0c12fb7e8c01b70536b091128a6ba984e1f
  support: supports
  accessed_at: '2026-12-28T23:27:04.679525Z'
- evidence_id: turnover-phmC
  kind: primary_source
  reference: PMID:23670538 https://pmc.ncbi.nlm.nih.gov/articles/PMC4039369/
  locator: Figure 4D, left kinetic plot and Methods, kinetic parameters
  summary: In 5 mM magnesium, the Phm8 fit for CMP gives a Km of 0.063 ± 0.002 mM
    and a turnover number of 19.8 ± 0.1 per second. The plotted assay measures phosphate
    production.
  snapshot_sha256: ff3ed308038256428223edfd23f9a0c12fb7e8c01b70536b091128a6ba984e1f
  support: supports
  accessed_at: '2026-12-28T23:27:04.679525Z'
- evidence_id: turnover-sdtC
  kind: primary_source
  reference: PMID:23670538 https://pmc.ncbi.nlm.nih.gov/articles/PMC4039369/
  locator: Figure 4D, right kinetic plot and Methods, kinetic parameters
  summary: Purified Sdt1 released phosphate from CMP in 5 mM magnesium. The fit gives
    a Km of 1.7 ± 0.2 mM and a turnover number of 0.54 ± 0.02 per second.
  snapshot_sha256: ff3ed308038256428223edfd23f9a0c12fb7e8c01b70536b091128a6ba984e1f
  support: supports
  accessed_at: '2026-12-28T23:27:04.679525Z'
- evidence_id: turnover-cell
  kind: primary_source
  reference: PMID:23670538 https://pmc.ncbi.nlm.nih.gov/articles/PMC4039369/
  locator: Figure 4A, Results on Phm8 and Methods on yeast strains
  summary: During carbon starvation the sdt1 deletion profile resembled wild type.
    The phm8 deletion blunted the rise of S7P and SBP while nucleosides and bases
    still accumulated. The strain set derives from prototrophic S288C or W303. These
    pools cannot apportion flux through either enzyme.
  snapshot_sha256: ff3ed308038256428223edfd23f9a0c12fb7e8c01b70536b091128a6ba984e1f
  support: context_only
  accessed_at: '2026-12-28T23:27:04.679525Z'
- evidence_id: turnover-urhU
  kind: primary_source
  reference: PMID:23670538 https://pmc.ncbi.nlm.nih.gov/articles/PMC4039369/
  locator: Figure 5, urh1 single deletion, third row for uridine and uracil
  summary: Carbon-starved cells lacking URH1 accumulated more uridine and less uracil
    than wild type. The heat map gives log₂ ratios from duplicate samples. The pool
    changes support a contribution to uridine hydrolysis without measuring its rate.
  snapshot_sha256: ff3ed308038256428223edfd23f9a0c12fb7e8c01b70536b091128a6ba984e1f
  support: supports
  accessed_at: '2026-12-28T23:27:04.679525Z'
- evidence_id: turnover-urhC
  kind: primary_source
  reference: PMID:23670538 https://pmc.ncbi.nlm.nih.gov/articles/PMC4039369/
  locator: Figure 5, cytidine third row and Results on the urh1 mutant
  summary: The urh1 single deletion accumulated more cytidine than wild type during
    carbon starvation. Cytosine is a node in the diagram with no corresponding heat
    map. The comparison does not measure its formation or exclude cytidine deamination.
  snapshot_sha256: ff3ed308038256428223edfd23f9a0c12fb7e8c01b70536b091128a6ba984e1f
  support: supports
  accessed_at: '2026-12-28T23:27:04.679525Z'
- evidence_id: turnover-schemeU
  kind: primary_source
  reference: PMID:23670538 https://pmc.ncbi.nlm.nih.gov/articles/PMC4039369/
  locator: Figure 1, pyrimidine branch below UMP
  summary: The authors propose phosphate release from UMP by Phm8 followed by Urh1
    cleavage of uridine to uracil and ribose. The arrows describe the model. No single
    uridine molecule was followed between those enzymes.
  snapshot_sha256: ff3ed308038256428223edfd23f9a0c12fb7e8c01b70536b091128a6ba984e1f
  support: context_only
  accessed_at: '2026-12-28T23:27:04.679525Z'
- evidence_id: turnover-schemeC
  kind: primary_source
  reference: PMID:23670538 https://pmc.ncbi.nlm.nih.gov/articles/PMC4039369/
  locator: Figure 1, pyrimidine branch below CMP
  summary: The model shows Phm8 releasing phosphate from CMP to yield cytidine. It
    assigns hydrolysis of cytidine to Urh1 and deamination to Cdd1. It does not quantify
    the partition of newly formed cytidine between those routes.
  snapshot_sha256: ff3ed308038256428223edfd23f9a0c12fb7e8c01b70536b091128a6ba984e1f
  support: context_only
  accessed_at: '2026-12-28T23:27:04.679525Z'
- evidence_id: turnover-methods
  kind: primary_source
  reference: PMID:26071590 https://pmc.ncbi.nlm.nih.gov/articles/PMC4513125/
  locator: Experimental Procedures, cloning and purification and phosphatase assays
  summary: The study used purified yeast proteins expressed from a modified pET15b
    vector. The metabolite screen measured phosphate by colorimetry. The HPLC assay
    for pseudouridine monophosphate concerns a different substrate.
  snapshot_sha256: 973ac481b87ca0eebefd4a72fb4f2da2d16224bb923c2b072a64d382970365b4
  support: supports
  accessed_at: '2026-12-28T23:27:04.679525Z'
- evidence_id: turnover-phmU
  kind: primary_source
  reference: PMID:26071590 https://pmc.ncbi.nlm.nih.gov/articles/PMC4513125/
  locator: Table 2 (HTML T2), PHM8, UMP row
  summary: Purified Phm8 acting on UMP in 5 mM magnesium gave a Km of 0.083 ± 0.002
    mM and a turnover number of 15.1 ± 0.1 per second.
  snapshot_sha256: 973ac481b87ca0eebefd4a72fb4f2da2d16224bb923c2b072a64d382970365b4
  support: supports
  accessed_at: '2026-12-28T23:27:04.679525Z'
- evidence_id: turnover-phmRep
  kind: primary_source
  reference: PMID:26071590 https://pmc.ncbi.nlm.nih.gov/articles/PMC4513125/
  locator: Table 2 (HTML T2), PHM8, CMP row and PHM8 discussion citing reference 92
  summary: The Phm8 CMP values of 0.063 mM for Km and 19.8 per second for turnover
    match those reported in 2013. The overlap precludes counting the identical parameters
    as independent replication.
  snapshot_sha256: 973ac481b87ca0eebefd4a72fb4f2da2d16224bb923c2b072a64d382970365b4
  support: context_only
  accessed_at: '2026-12-28T23:27:04.679525Z'
- evidence_id: turnover-sdtMain
  kind: primary_source
  reference: PMID:26071590 https://pmc.ncbi.nlm.nih.gov/articles/PMC4513125/
  locator: Table 2 (HTML T2), SDT1 rows and table heading
  summary: The table specifies 5 mM magnesium. For UMP and CMP the Km values are 0.028
    and 0.073 mM respectively, with turnover numbers of 0.64 and 0.78 per second.
    The supplementary table identifies the rows with these values as including DTT.
  snapshot_sha256: 973ac481b87ca0eebefd4a72fb4f2da2d16224bb923c2b072a64d382970365b4
  support: supports
  accessed_at: '2026-12-28T23:27:04.679525Z'
- evidence_id: turnover-isomer
  kind: primary_source
  reference: DOI:10.1074/jbc.M115.657916 https://ars.els-cdn.com/content/image/1-s2.0-S0021925820423452-mmc1.pdf
  locator: Supplementary Table 2, substrate list
  summary: The screen lists UMP and CMP separately from their 2′, 3′ and deoxy counterparts.
    Activity against a positional isomer or a deoxynucleotide cannot establish the
    reaction of the corresponding ribonucleoside 5′-monophosphate.
  snapshot_sha256: faf9a10cb04812ad4a33664e0715d8be507ba9fc3df914434062617c7ac6b43b
  support: supports
  accessed_at: '2026-12-28T23:27:04.679525Z'
- evidence_id: turnover-sdtUcond
  kind: primary_source
  reference: DOI:10.1074/jbc.M115.657916 https://ars.els-cdn.com/content/image/1-s2.0-S0021925820423452-mmc1.pdf
  locator: Supplementary Table 5, protein 7, SDT1, UMP rows
  summary: The magnesium row gives an apparent UMP Km of 0.89 ± 0.09 mM and turnover
    of 0.37 per second. The magnesium plus DTT row gives 0.028 ± 0.004 mM and 0.64
    per second. The reducing condition matters when comparing these estimates.
  snapshot_sha256: faf9a10cb04812ad4a33664e0715d8be507ba9fc3df914434062617c7ac6b43b
  support: supports
  accessed_at: '2026-12-28T23:27:04.679525Z'
- evidence_id: turnover-sdtCcond
  kind: primary_source
  reference: DOI:10.1074/jbc.M115.657916 https://ars.els-cdn.com/content/image/1-s2.0-S0021925820423452-mmc1.pdf
  locator: Supplementary Table 5, protein 7, SDT1, CMP rows
  summary: With magnesium the reported CMP Km is 1.74 ± 0.22 mM and turnover is 0.54
    per second, consistent with the rounded values in 2013. With magnesium and DTT
    the estimates are 0.073 ± 0.003 mM and 0.78 per second.
  snapshot_sha256: faf9a10cb04812ad4a33664e0715d8be507ba9fc3df914434062617c7ac6b43b
  support: supports
  accessed_at: '2026-12-28T23:27:04.679525Z'
- evidence_id: turnover-metalPh
  kind: primary_source
  reference: DOI:10.1074/jbc.M115.657916 https://ars.els-cdn.com/content/image/1-s2.0-S0021925820423452-mmc1.pdf
  locator: Supplementary Table 6, protein 4, PHM8 with CMP, and footnote b
  summary: Metal saturation with CMP as the fixed substrate gave a magnesium Kd of
    0.19 ± 0.01 mM for Phm8. Cobalt and nickel also supported activity. These apparent
    constants do not identify the native metal in yeast.
  snapshot_sha256: faf9a10cb04812ad4a33664e0715d8be507ba9fc3df914434062617c7ac6b43b
  support: supports
  accessed_at: '2026-12-28T23:27:04.679525Z'
- evidence_id: turnover-metalSd
  kind: primary_source
  reference: DOI:10.1074/jbc.M115.657916 https://ars.els-cdn.com/content/image/1-s2.0-S0021925820423452-mmc1.pdf
  locator: Supplementary Table 6, protein 7, SDT1 with UMP and CMP, and footnote b
  summary: The reported magnesium Kd from metal saturation was 0.18 ± 0.02 mM with
    UMP and 0.12 ± 0.02 mM with CMP. Manganese, cobalt and nickel also supported activity.
    These are metal titrations at fixed substrate.
  snapshot_sha256: faf9a10cb04812ad4a33664e0715d8be507ba9fc3df914434062617c7ac6b43b
  support: supports
  accessed_at: '2026-12-28T23:27:04.679525Z'
- evidence_id: turnover-RHEA-29360substrates
  kind: database
  reference: RHEA:29360 https://www.rhea-db.org/rhea/29360
  locator: RDF RHEA:29360 rh:substrates and 29359_L rh:contains1
  summary: The approved direction RHEA:29360 consumes one uridine 5'-monophosphate(2-)
    (CHEBI:57865) and one water (CHEBI:15377). Rhea supplies the balanced chemistry
    independently of the yeast enzyme assignment.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-28T23:27:04.679525Z'
- evidence_id: turnover-RHEA-29360products
  kind: database
  reference: RHEA:29360 https://www.rhea-db.org/rhea/29360
  locator: RDF RHEA:29360 rh:products and 29359_R rh:contains1
  summary: The approved direction RHEA:29360 produces one uridine (CHEBI:16704) and
    one hydrogenphosphate (CHEBI:43474). Rhea supplies the balanced chemistry independently
    of the yeast enzyme assignment.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-28T23:27:04.679525Z'
- evidence_id: turnover-RHEA-29368substrates
  kind: database
  reference: RHEA:29368 https://www.rhea-db.org/rhea/29368
  locator: RDF RHEA:29368 rh:substrates and 29367_L rh:contains1
  summary: The approved direction RHEA:29368 consumes one cytidine 5'-monophosphate(2-)
    (CHEBI:60377) and one water (CHEBI:15377). Rhea supplies the balanced chemistry
    independently of the yeast enzyme assignment.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-28T23:27:04.679525Z'
- evidence_id: turnover-RHEA-29368products
  kind: database
  reference: RHEA:29368 https://www.rhea-db.org/rhea/29368
  locator: RDF RHEA:29368 rh:products and 29367_R rh:contains1
  summary: The approved direction RHEA:29368 produces one cytidine (CHEBI:17562) and
    one hydrogenphosphate (CHEBI:43474). Rhea supplies the balanced chemistry independently
    of the yeast enzyme assignment.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-28T23:27:04.679525Z'
- evidence_id: turnover-scheme
  kind: primary_source
  reference: PMID:23670538 https://pmc-oa-opendata.s3.amazonaws.com/PMC4039369.1/msb201321-f1.jpg
  locator: Figure 1, arrows below CMP and UMP.
  summary: The diagram permits two fates of cytidine. Cdd1 leads to uridine while
    Urh1 leads to cytosine. These arrows alone cannot show that the measured nucleosides
    came from Phm8.
  snapshot_sha256: ef87e15e8e8ddcf13f773ba716549aeed3414be65873bbb734c03bde2431bb10
  support: context_only
  accessed_at: '2026-12-28T23:27:04.679525Z'
- evidence_id: turnover-kinetics
  kind: primary_source
  reference: PMID:23670538 https://pmc-oa-opendata.s3.amazonaws.com/PMC4039369.1/msb201321-f4.jpg
  locator: Figure 4A, C and D, deletion ratios, screen and fitted CMP curves.
  summary: The two kinetic plots use different activity scales. Their fitted turnover
    numbers allow comparison. The sdt1 and phm8 deletion heat maps show changes relative
    to wild type and cannot substitute for enzyme rates.
  snapshot_sha256: 55a7e1ee4c22ece6cfac34c7f0b4fd878290c004d22dd37df42ff4f301695827
  support: context_only
  accessed_at: '2026-12-28T23:27:04.679525Z'
- evidence_id: turnover-single
  kind: primary_source
  reference: PMID:23670538 https://pmc-oa-opendata.s3.amazonaws.com/PMC4039369.1/msb201321-f5.jpg
  locator: Figure 5, third row in each heat map.
  summary: The third row isolates the urh1 deletion from the double deletion at the
    top. The uracil ratio decreases after carbon withdrawal. The cytosine label has
    no quantitative panel.
  snapshot_sha256: 30b1671aa61269d9ea55519d7db1c520652eec6c076487827b1f74d6016972f3
  support: context_only
  accessed_at: '2026-12-28T23:27:04.679525Z'
- evidence_id: turnover-gene-PHM8
  kind: database
  reference: Entrez:856759 https://www.ncbi.nlm.nih.gov/gene/856759
  locator: Gene-ref locus, locus tag, SGD cross-reference and organism.
  summary: The yeast gene entry independently matches PHM8 to YER037W and SGD:S000000839
    in S288C. It supports identity only.
  snapshot_sha256: c96db275f53d02af05ddb5c56fa5513f5b74d856d575b804f08a73cb80b444a8
  support: context_only
  accessed_at: '2026-12-28T23:27:04.679525Z'
- evidence_id: turnover-gene-SDT1
  kind: database
  reference: Entrez:852648 https://www.ncbi.nlm.nih.gov/gene/852648
  locator: Gene-ref locus, locus tag, SGD cross-reference and organism.
  summary: The yeast gene entry independently matches SDT1 to YGL224C and SGD:S000003192
    in S288C. It supports identity only.
  snapshot_sha256: 0517068326a8d1a9b3525a91fa343e50db7d37bc4b42bd0fd8f7db38e82dc7ad
  support: context_only
  accessed_at: '2026-12-28T23:27:04.679525Z'
- evidence_id: turnover-lookup-1333436
  kind: database
  reference: PMID:1333436 https://doi.org/10.1016/0378-1119(92)90038-Q
  locator: Publisher response, coredata element only.
  summary: The response for PMID 1333436 supplied citation metadata without a body
    or data tables. It adds no evidence for a particular substrate pair.
  snapshot_sha256: e66d44ec4932d2e20ad840e75341f8f2cd80f39b0d728ac478a00b1b659e959f
  support: context_only
  accessed_at: '2026-12-28T23:27:04.679525Z'
- evidence_id: turnover-lookup-8391780
  kind: database
  reference: PMID:8391780 https://doi.org/10.1006/abbi.1993.1339
  locator: Publisher response, coredata element only.
  summary: The response for PMID 8391780 supplied citation metadata without a body
    or data tables. It adds no evidence for a particular substrate pair.
  snapshot_sha256: cf4fc71c910818ae2681e903a0609b7d8fc26700a7e717b6f81a9a5edbb67aa6
  support: context_only
  accessed_at: '2026-12-28T23:27:04.679525Z'
- evidence_id: turnover-donor-search
  kind: search
  reference: https://rucforsk.ruc.dk/ws/portalfiles/portal/57745088/differential_expression_of_genes_involved_in_nucleotide_metabolism_in_rho0_cells_of_saccharomyces_cerevisiae.pdf
  locator: Schou et al. (2004), URK1 section across pp. 24–25 and references 54–55.
  summary: The broad donor statement cites reference 54, Ropp and Traut, 1998. The
    neighboring statement about phosphorylation of uridine and cytidine also cites
    reference 55, Kurtz et al., 1999. Only the latter is the yeast paper.
  snapshot_sha256: f02850cfbbcd445ac9790afd1f696cf0b73df00e139daf9d6194725019be7277
  support: context_only
  accessed_at: '2026-12-28T23:27:04.679525Z'
  search_scope: Searched indexed Roskilde University text for URK1 and phosphate donors.
    The digest identifies the local search record with a short extract. Direct retrieval
    of the PDF failed. The cited studies were checked separately.
- evidence_id: turnover-mouse-kinase
  kind: primary_source
  reference: PMID:9799561 https://pubmed.ncbi.nlm.nih.gov/9799561/
  locator: Indexed abstract, organism and Q146R comparison.
  summary: Ropp and Traut studied mouse uridine kinase and a Q146R variant. Their
    findings on CTP inhibition do not establish GTP use by yeast Urk1 with cytidine.
  snapshot_sha256: b172e1c2bb5bbe1e90b71ae0cf8c335bf523747c6b4cfa5f2cadeace77d7146a
  support: context_only
  accessed_at: '2026-12-28T23:27:04.679525Z'
- evidence_id: ura6-shuttle-shuttle
  kind: primary_source
  reference: PMID:42177801 https://doi.org/10.1002/bit.70247
  locator: Methods, Auto-Regeneration Cascades. Results, Figure 6 and the paragraphs
    on either side.
  summary: The product triphosphate served as the phosphate donor. The authors added
    2.5 mM target triphosphate to 50 mM nucleoside and recycled it with acetate kinase.
    The cytidine and uridine reactions reached at least 96% conversion. The authors
    describe no intermediate buildup.
  snapshot_sha256: 37ff1148b1299c0fa60084cf23d30215d86865bcf91e9fe8b833e67756ed94aa
  support: supports
  accessed_at: '2026-12-29T02:16:09.725446Z'
- evidence_id: ura6-shuttle-cytidine
  kind: primary_source
  reference: DOI:10.1002/bit.70247 https://pmc-oa-opendata.s3.amazonaws.com/PMC13397275.1/BIT-123-2180-s002.pdf
  locator: Supplement p. 18, Figure S14a, cytidine panel, legend and conditions.
  summary: The cytidine reaction used CTP as the starting shuttle. The caption gives
    5 U/mL EcUK, 33 U/mL ScURA6 and 200 U/mL EcAcK at pH 8.0. The CTP trace approaches
    50 mM as cytidine falls. CMP and CDP remain near the baseline on this scale.
  snapshot_sha256: 98ff248ad32139d98d46efe5d4fb5fc32c7afb239c265677bf421ab914707ddb
  support: supports
  accessed_at: '2026-12-29T02:16:09.725446Z'
- evidence_id: ura6-shuttle-uridine
  kind: primary_source
  reference: DOI:10.1002/bit.70247 https://pmc-oa-opendata.s3.amazonaws.com/PMC13397275.1/BIT-123-2180-s002.pdf
  locator: Supplement p. 18, Figure S14b, uridine panel, legend and conditions.
  summary: The uridine reaction used UTP as the starting shuttle. The caption gives
    2.5 U/mL EcUK, 17 U/mL ScURA6 and 100 U/mL EcAcK at pH 8.0. UTP approached 50
    mM. The small UMP and UDP pools lie near the baseline.
  snapshot_sha256: 98ff248ad32139d98d46efe5d4fb5fc32c7afb239c265677bf421ab914707ddb
  support: supports
  accessed_at: '2026-12-29T02:16:09.725446Z'
- evidence_id: ura6-shuttle-metadata
  kind: primary_source
  reference: DOI:10.48436/75wtx-m8t21 https://researchdata.tuwien.ac.at/records/75wtx-m8t21
  locator: Reaction Metadata.csv, 251209_C_AutoregenerationCascade_50mM and 251215_U_AutoregenerationCascade_50mM,
    raw column positions from enzyme_name through reaction_timepoints_min.
  summary: Both rows pair yeast Ura6 with E. coli uridine and acetate kinases. Both
    place 2.5 in the ATP/GTP field, 8.5 under stirring and TAPS under pH. The shifted
    time list under reaction_volume omits 90 min for cytidine. The rows alone cannot
    establish the donor or pH.
  snapshot_sha256: e0051ef49a4040a945601a9aea0545067d6d569c46cff40fde9007ab27200c0b
  support: context_only
  accessed_at: '2026-12-29T02:16:09.725446Z'
- evidence_id: ura6-shuttle-method
  kind: primary_source
  reference: DOI:10.48436/75wtx-m8t21 https://researchdata.tuwien.ac.at/records/75wtx-m8t21/files/AutoregenerationCascade_Compiled_Timecourse_Report.csv?download=1
  locator: AutoregenerationCascade_Compiled_Timecourse_Report.csv, lines 7–14 and
    the two pyrimidine blocks. Companion SHA-256 64b5d2794460dfa987397ea1585f956a2625ed3310e38bd5470f27139c3dc8fd.
  summary: The authors calculated concentrations from chromatographic peak ratios
    and initial loading. Time zero follows enzyme addition. The first tabulated CTP
    and UTP concentrations are 6.6 and 6.4 mM, respectively. These samples differ
    from the nominal starting mixtures.
  snapshot_sha256: 64b5d2794460dfa987397ea1585f956a2625ed3310e38bd5470f27139c3dc8fd
  support: context_only
  accessed_at: '2026-12-29T02:16:09.725446Z'
- evidence_id: ura6-shuttle-cmp
  kind: primary_source
  reference: DOI:10.48436/75wtx-m8t21 https://researchdata.tuwien.ac.at/records/75wtx-m8t21/files/AutoregenerationCascade_Compiled_Timecourse_Report.csv?download=1
  locator: AutoregenerationCascade_Compiled_Timecourse_Report.csv, 251209_C_AutoregenerationCascade_50mM,
    lines 18–27, cytidine, CMP and CTP. Companion SHA-256 64b5d2794460dfa987397ea1585f956a2625ed3310e38bd5470f27139c3dc8fd.
  summary: CMP was detectable from 0 through 60 min and undetectable at 90, 120 and
    180 min. At 90 min the report lists 49.9 mM CTP and marks cytidine undetectable.
    At 180 min it lists 49.8 mM CTP.
  snapshot_sha256: 64b5d2794460dfa987397ea1585f956a2625ed3310e38bd5470f27139c3dc8fd
  support: supports
  accessed_at: '2026-12-29T02:16:09.725446Z'
- evidence_id: ura6-shuttle-cdp
  kind: primary_source
  reference: DOI:10.48436/75wtx-m8t21 https://researchdata.tuwien.ac.at/records/75wtx-m8t21/files/AutoregenerationCascade_Compiled_Timecourse_Report.csv?download=1
  locator: AutoregenerationCascade_Compiled_Timecourse_Report.csv, 251209_C_AutoregenerationCascade_50mM,
    lines 18–27, CDP. Companion SHA-256 64b5d2794460dfa987397ea1585f956a2625ed3310e38bd5470f27139c3dc8fd.
  summary: The report marks CDP undetectable at 0, 2, 5 and 10 min. At 20, 30, 60,
    90, 120 and 180 min the calculated CDP concentrations are 0.1, 0.1, 0.6, 0.7,
    0.8 and 0.8 mM, respectively.
  snapshot_sha256: 64b5d2794460dfa987397ea1585f956a2625ed3310e38bd5470f27139c3dc8fd
  support: supports
  accessed_at: '2026-12-29T02:16:09.725446Z'
- evidence_id: ura6-shuttle-cdata
  kind: primary_source
  reference: DOI:10.48436/75wtx-m8t21 https://researchdata.tuwien.ac.at/records/75wtx-m8t21/files/AutoregenerationCascade_Timecourse_Data.csv?download=1
  locator: AutoregenerationCascade_Timecourse_Data.csv, 251209_C_AutoregenerationCascade_50mM,
    all 40 analyte rows. Companion SHA-256 76782f6d99c99388b358628824c39efca5dc03ce80fa754073bc1f8943e8d47f.
  summary: The four analytes are cytidine, CMP, CDP and CTP. Six of ten CDP rows have
    numerical values, including 1.4% and 0.7 mM at 90 min. The peak ratios and calculated
    concentrations agree with the compiled table. There is no GDP measurement in this
    series.
  snapshot_sha256: 76782f6d99c99388b358628824c39efca5dc03ce80fa754073bc1f8943e8d47f
  support: supports
  accessed_at: '2026-12-29T02:16:09.725446Z'
- evidence_id: ura6-shuttle-udp
  kind: primary_source
  reference: DOI:10.48436/75wtx-m8t21 https://researchdata.tuwien.ac.at/records/75wtx-m8t21/files/AutoregenerationCascade_Compiled_Timecourse_Report.csv?download=1
  locator: AutoregenerationCascade_Compiled_Timecourse_Report.csv, 251215_U_AutoregenerationCascade_50mM,
    lines 64–73, UMP, UDP and UTP. Companion SHA-256 64b5d2794460dfa987397ea1585f956a2625ed3310e38bd5470f27139c3dc8fd.
  summary: UMP was detectable from 2 through 90 min. The first six samples through
    30 min had no detectable UDP. At 60, 90, 120 and 180 min the report lists 0.3,
    0.6, 0.7 and 0.8 mM UDP, respectively. UTP reached 48.8 mM at 180 min.
  snapshot_sha256: 64b5d2794460dfa987397ea1585f956a2625ed3310e38bd5470f27139c3dc8fd
  support: supports
  accessed_at: '2026-12-29T02:16:09.725446Z'
- evidence_id: ura6-shuttle-udata
  kind: primary_source
  reference: DOI:10.48436/75wtx-m8t21 https://researchdata.tuwien.ac.at/records/75wtx-m8t21/files/AutoregenerationCascade_Timecourse_Data.csv?download=1
  locator: AutoregenerationCascade_Timecourse_Data.csv, 251215_U_AutoregenerationCascade_50mM,
    all 40 analyte rows. Companion SHA-256 76782f6d99c99388b358628824c39efca5dc03ce80fa754073bc1f8943e8d47f.
  summary: The four analytes are uridine, UMP, UDP and UTP. Four of ten UDP rows have
    numerical values, including 1.5% and 0.8 mM at 180 min. The peak ratios and calculated
    concentrations agree with the compiled table. There is no ADP measurement in this
    series.
  snapshot_sha256: 76782f6d99c99388b358628824c39efca5dc03ce80fa754073bc1f8943e8d47f
  support: supports
  accessed_at: '2026-12-29T02:16:09.725446Z'
- evidence_id: ura6-shuttle-times
  kind: primary_source
  reference: DOI:10.48436/75wtx-m8t21 https://researchdata.tuwien.ac.at/records/75wtx-m8t21/files/AutoregenerationCascade_Compiled_Timecourse_Report.csv?download=1
  locator: Rows 11–14, 18–27 and 64–73, detection codes and sampling.
  summary: The table distinguishes undetectable from unmeasured. At 90 min it lists
    0.7 mM CDP and 0.6 mM UDP in separate samples. The cytidine 90 min sample is present
    despite the omission in the reaction metadata.
  snapshot_sha256: 64b5d2794460dfa987397ea1585f956a2625ed3310e38bd5470f27139c3dc8fd
  support: context_only
  accessed_at: '2026-12-29T02:16:09.725446Z'
- evidence_id: ura6-shuttle-matching
  kind: primary_source
  reference: DOI:10.48436/75wtx-m8t21 https://researchdata.tuwien.ac.at/records/75wtx-m8t21/files/AutoregenerationCascade_Timecourse_Data.csv?download=1
  locator: Samples 251209_C and 251215_U, ten sampling times and four analytes per
    time in each series.
  summary: All 80 analyte rows match the compiled report for both peak ratio and calculated
    concentration. Blanks in these two RP-HPLC fields coincide with undetectable values.
    The two files represent the same observations.
  snapshot_sha256: 76782f6d99c99388b358628824c39efca5dc03ce80fa754073bc1f8943e8d47f
  support: context_only
  accessed_at: '2026-12-29T02:16:09.725446Z'
- evidence_id: salvage-feedback-pools
  kind: primary_source
  reference: PMID:776213 https://europepmc.org/article/MED/776213
  locator: Europe PMC MED 776213, resultList.result[0].abstractText, four ribonucleotide
    pools and the temperature shift in ts-187.
  summary: Gross and Pogo report that UTP and CTP pools rose together during stringency
    and when protein synthesis was inhibited in ts-187 at 36 °C. They suggest that
    slower nucleotide use could explain the increase.
  snapshot_sha256: fb24f77152878d90f12b9c937088861a757e74c6a42170ea6097ece6b4d441b8
  support: supports
  accessed_at: '2026-12-29T06:59:59.407890Z'
- evidence_id: salvage-feedback-routes
  kind: primary_source
  reference: PMID:776213 https://europepmc.org/article/MED/776213
  locator: Europe PMC MED 776213, resultList.result[0].abstractText, A364A and ts-187
    precursor comparison.
  summary: When nuclear RNA polymerase activity declined in A364A and ts-187, less
    uracil reached UTP and CTP. The authors observed no corresponding decrease with
    uridine as the precursor.
  snapshot_sha256: fb24f77152878d90f12b9c937088861a757e74c6a42170ea6097ece6b4d441b8
  support: supports
  accessed_at: '2026-12-29T06:59:59.407890Z'
- evidence_id: salvage-feedback-model
  kind: primary_source
  reference: PMID:776213 https://europepmc.org/article/MED/776213
  locator: Europe PMC MED 776213, resultList.result[0].abstractText, interpretation
    of the uracil and uridine comparison.
  summary: The authors propose that UTP and CTP allosterically inhibit uracil phosphoribosyltransferase.
    The abstract gives no separate enzyme measurements with each effector and does
    not isolate the contribution of uracil uptake.
  snapshot_sha256: fb24f77152878d90f12b9c937088861a757e74c6a42170ea6097ece6b4d441b8
  support: supports
  accessed_at: '2026-12-29T06:59:59.407890Z'
- evidence_id: salvage-feedback-panel
  kind: primary_source
  reference: PMID:240734 https://link.springer.com/content/pdf/10.1007/BF02326926.pdf
  locator: Natalini et al. (1975), p. 1009, Table II and paragraph before the pathway
    scheme.
  summary: The authors name UMP as the only effective nucleotide and give no list
    of the others tested. Table II compares base substrates. It cannot establish whether
    the inhibition screen included UTP or CTP.
  snapshot_sha256: 3276cb575bac0e80bca301c948b0e00005bdbca7b78355a2cd334981e1009502
  support: context_only
  accessed_at: '2026-12-29T06:59:59.407890Z'
- evidence_id: salvage-feedback-assay
  kind: primary_source
  reference: PMID:240734 https://link.springer.com/content/pdf/10.1007/BF02326926.pdf
  locator: Natalini et al. (1975), p. 1008, Materials and methods, standard assay,
    and p. 1009, Table II, uracil row.
  summary: The standard assay used 8 nmol uracil in 0.2 mL, or 40 µM. At the printed
    Table II concentration of 0.04 µM, this volume would contain only 0.008 nmol uracil,
    less than the reported 6.5 nmol of product. The concentration discrepancy remains
    unresolved.
  snapshot_sha256: 3276cb575bac0e80bca301c948b0e00005bdbca7b78355a2cd334981e1009502
  support: context_only
  accessed_at: '2026-12-29T06:59:59.407890Z'
- evidence_id: salvage-feedback-uracil
  kind: primary_source
  reference: PMID:240734 https://link.springer.com/content/pdf/10.1007/BF02326926.pdf
  locator: Natalini et al. (1975), p. 1009, Results and discussion by Figure 2, and
    Table II.
  summary: The authors give an apparent uracil Km of 8.5 µM. They report no product
    with hypoxanthine, adenine, cytosine, orotate or thymine in Table II. They assayed
    orotate separately.
  snapshot_sha256: 3276cb575bac0e80bca301c948b0e00005bdbca7b78355a2cd334981e1009502
  support: supports
  accessed_at: '2026-12-29T06:59:59.407890Z'
- evidence_id: salvage-feedback-donor
  kind: primary_source
  reference: PMID:240734 https://link.springer.com/content/pdf/10.1007/BF02326926.pdf
  locator: Natalini et al. (1975), p. 1008, standard assay, and p. 1009, Figures 1–2
    and accompanying text.
  summary: The standard mixture contained 10 nmol PRPP and 0.6 µmol magnesium chloride
    in 0.2 mL. The optimum magnesium concentration was 3 mM. The authors give an apparent
    PRPP Km of 20 µM in the text accompanying the substrate curves.
  snapshot_sha256: 3276cb575bac0e80bca301c948b0e00005bdbca7b78355a2cd334981e1009502
  support: supports
  accessed_at: '2026-12-29T06:59:59.407890Z'
- evidence_id: salvage-feedback-compartment
  kind: primary_source
  reference: PMID:6986374 https://europepmc.org/article/MED/6986374
  locator: Europe PMC MED 6986374, resultList.result[0].abstractText, opening comparison
    of phosphorylation during starvation.
  summary: Amino acid starvation depressed uridine phosphorylation associated with
    RNA synthesis more than phosphorylation attributed to other processes. Kelker
    and Pogo suggest a nuclear salvage pool without directly localizing the kinase.
  snapshot_sha256: e97a6cebfe0c084b335b0de8b3e4fc0d1999f5bcef0137150c70d43488531444
  support: context_only
  accessed_at: '2026-12-29T06:59:59.407890Z'
- evidence_id: salvage-feedback-separate
  kind: primary_source
  reference: PMID:6986374 https://europepmc.org/article/MED/6986374
  locator: Europe PMC MED 6986374, resultList.result[0].abstractText, cycloheximide
    comparison in starved spheroplasts.
  summary: In starved yeast spheroplasts, a low dose of cycloheximide increased incorporation
    of uridine into total RNA while the measured rate of uridine phosphorylation stayed
    constant. RNA labeling can therefore change independently of this kinase step.
  snapshot_sha256: e97a6cebfe0c084b335b0de8b3e4fc0d1999f5bcef0137150c70d43488531444
  support: context_only
  accessed_at: '2026-12-29T06:59:59.407890Z'
- evidence_id: salvage-feedback-kinases
  kind: primary_source
  reference: PMID:3025561 https://europepmc.org/article/MED/3025561
  locator: Europe PMC MED 3025561, resultList.result[0].abstractText, mutant activity
    comparison and complementation.
  summary: The thermosensitive yeast mutant retained little UMP kinase activity and
    that activity was heat sensitive. UDP kinase activity remained at wild-type levels.
    Complementation with a 4.8 kb fragment led to the identification of URA6.
  snapshot_sha256: 3aee39d96a9e184ec21875ebd62be05832548acafa1eab3a731f9f65ddc66119
  support: supports
  accessed_at: '2026-12-29T06:59:59.407890Z'
- evidence_id: salvage-feedback-mutant
  kind: primary_source
  reference: PMID:3025561 https://europepmc.org/article/MED/3025561
  locator: Europe PMC MED 3025561, resultList.result[0].abstractText, pyrimidine pools
    at the nonpermissive temperature.
  summary: Pyrimidine triphosphate pools in the mutant fell to 10% of wild-type levels
    at the restrictive temperature. The observation links UMP kinase activity to the
    pools but does not distinguish salvaged UMP from newly synthesized UMP.
  snapshot_sha256: 3aee39d96a9e184ec21875ebd62be05832548acafa1eab3a731f9f65ddc66119
  support: supports
  accessed_at: '2026-12-29T06:59:59.407890Z'
- evidence_id: salvage-feedback-precursors
  kind: primary_source
  reference: PMID:320206 https://europepmc.org/article/MED/320206
  locator: Europe PMC MED 320206, resultList.result[0].abstractText, opening precursor
    comparison.
  summary: Shulman and colleagues report a 10- to 50-fold reduction in labeling of
    triphosphate pools during amino acid deprivation. The abstract groups bases and
    nucleosides. The range cannot be attributed specifically to uridine or to a single
    enzyme.
  snapshot_sha256: ad436ac9b4e4239931c158e3abe1b386d27c9a89c09239509918fff9c3e3e1c2
  support: context_only
  accessed_at: '2026-12-29T06:59:59.407890Z'
- evidence_id: das2-id
  kind: database
  reference: UniProtKB:Q12084 https://rest.uniprot.org/uniprotkb/Q12084.json
  locator: '#/organism/taxonId, /genes/0, /entryAudit, /sequence and /uniProtKBCrossReferences/6,
    /18, /21.'
  summary: The reviewed S288C entry Q12084 identifies the 232-residue Das2 protein
    at YDR020C. It links SGD S000002427, GeneID 851583 and NP_010303.3. Residue 17
    in this sequence is glycine.
  snapshot_sha256: 078b8c1408fddce3b4c9db9629871df8e68b978414c7135226891314adfb0743
  support: supports
  accessed_at: '2026-12-29T09:53:38.032568Z'
- evidence_id: das2-annotations
  kind: database
  reference: UniProtKB:Q12084 https://rest.uniprot.org/uniprotkb/Q12084.json
  locator: '#/comments/0–2 and /uniProtKBCrossReferences/37–39, evidence types.'
  summary: The two annotated reactions pair ATP with uridine or cytidine. The GO activity
    links for cytidine and uridine kinase are electronic. The cited functional screen
    concerns ribosomal DNA transcription.
  snapshot_sha256: 078b8c1408fddce3b4c9db9629871df8e68b978414c7135226891314adfb0743
  support: supports
  accessed_at: '2026-12-29T09:53:38.032568Z'
- evidence_id: das2-partners
  kind: database
  reference: UniProtKB:Q12084 https://rest.uniprot.org/uniprotkb/Q12084.json
  locator: '#/comments/5/interactions/0, IntAct EBI-35824 and EBI-20151.'
  summary: The interaction entry pairs Das2 with Urk1 and lists five experiments.
    This is a protein association record. It gives neither catalytic stoichiometry
    nor donor preference.
  snapshot_sha256: 078b8c1408fddce3b4c9db9629871df8e68b978414c7135226891314adfb0743
  support: context_only
  accessed_at: '2026-12-29T09:53:38.032568Z'
- evidence_id: das2-reciprocal
  kind: database
  reference: UniProtKB:P27515 https://rest.uniprot.org/uniprotkb/P27515.json
  locator: '#/comments/5/interactions/0 and /1.'
  summary: The reciprocal Urk1 entry lists the same IntAct pair with Das2. It also
    records an association with Fur1. These pairwise observations do not determine
    the composition of a single assembly.
  snapshot_sha256: 6d9301a9c1bee40bfab821511904f4549a85555db6dc09f29433cd006f38df2e
  support: context_only
  accessed_at: '2026-12-29T09:53:38.032568Z'
- evidence_id: das2-compartments
  kind: database
  reference: UniProtKB:Q12084 https://rest.uniprot.org/uniprotkb/Q12084.json
  locator: '#/comments/6/subcellularLocations and /uniProtKBCrossReferences/35–36.'
  summary: The entry lists Das2 in cytoplasm and nucleus. Both GO annotations cite
    the same high-throughput study, PMID 14562095.
  snapshot_sha256: 078b8c1408fddce3b4c9db9629871df8e68b978414c7135226891314adfb0743
  support: supports
  accessed_at: '2026-12-29T09:53:38.032568Z'
- evidence_id: das2-gfp
  kind: primary_source
  reference: PMID:24150937 https://www.weizmann.ac.il/molgen/loqate/sites/molgen.loqate/files/proteomesummarylatestversion.xlsx
  locator: LoQAtE Sheet1, header and rows 1431 and 1936, columns A, B, F, K, P, U,
    V and AA.
  summary: All six Das2 calls include both nucleus and cytosol. The same columns for
    Urk1 list nucleus alone. The entries describe reporter distribution.
  snapshot_sha256: 9ad7901893ba0cc015d941a9f25540f041d9131f59bf1b92dd8f83000a0e43e7
  support: supports
  accessed_at: '2026-12-29T09:53:38.032568Z'
- evidence_id: das2-recovery
  kind: primary_source
  reference: DOI:10.1038/s41467-025-66946-8 https://pmc-oa-opendata.s3.amazonaws.com/PMC12672650.1/41467_2025_66946_MOESM4_ESM.xlsx
  locator: Supplementary Data 1, sheets A and B. A3613:C3613 and B sheet rows 4010
    and 848, columns A–G and M.
  summary: Q12084 maps to YDR020C. Mean cytosolic recovery for Das2 was 0.9743 with
    standard deviation 0.0136 across six maps. Urk1 gave 0.9438 and 0.0112. Both rows
    have a nuclear reference label.
  snapshot_sha256: 0d8d363adab87aa42d9cc291ab69d6585128bc058d47cca8808b887a125c9a09
  support: supports
  accessed_at: '2026-12-29T09:53:38.032568Z'
- evidence_id: das2-kern
  kind: primary_source
  reference: PMID:2169608 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/5f81/332152/3c3bb5ebe920/nar00201-0280.png
  locator: p. 5279, left column above the sequence and EMBL accession X53998.
  summary: Kern cloned URK1 by complementation of a uridine kinase deficiency. The
    paper reports a 501-residue protein. It does not compare donors or assay Das2.
  snapshot_sha256: cbb5084d7e94bccea634fd533facb82d1aa901bf8489c66053e5290a288b2463
  support: context_only
  accessed_at: '2026-12-29T09:53:38.032568Z'
- evidence_id: das2-earlier
  kind: primary_source
  reference: hdl:1807/97769 https://hdl.handle.net/1807/97769
  locator: Section 3.2.7.3, p. 64, YDR020C deletion and planned tests.
  summary: The earlier screen reports roughly twice as much uracil in the deletion
    mutant. Ribosyl transfer is proposed for later testing. The text does not report
    a purified enzyme assay.
  snapshot_sha256: a4332c5bf6c7d840ed654f3718f9b478a024b9853ea15c0893b96d55dae0b4e7
  support: context_only
  accessed_at: '2026-12-29T09:53:38.032568Z'
- evidence_id: das2-phenotype
  kind: primary_source
  reference: hdl:1807/105127 https://hdl.handle.net/1807/105127
  locator: Chapter 3, section 3.2.1 and Figure 4A–B, pp. 41–42.
  summary: The later study identified uridine by mass and retention time against a
    standard. The figure caption reports about twentyfold accumulation in the prototrophic
    das2 deletion strain across six biological replicates.
  snapshot_sha256: cb8792ab1bd6e9d662b738bcbcdc1d4d4ea1ee86d9e1603b5e8fc90e09da1d73
  support: supports
  accessed_at: '2026-12-29T09:53:38.032568Z'
- evidence_id: das2-pools
  kind: primary_source
  reference: hdl:1807/105127 https://hdl.handle.net/1807/105127
  locator: Figures 14, 15A, B and E, pp. 72–76. Compare the panel letters with the
    p. 76 text.
  summary: The two single kinase deletions and the double deletion all increased the
    uridine pool in panel E. The double did not increase it further. The fur1 deletion
    had the greater uracil effect in panel A. UMP remained close to wild type. These
    are pool measurements.
  snapshot_sha256: cb8792ab1bd6e9d662b738bcbcdc1d4d4ea1ee86d9e1603b5e8fc90e09da1d73
  support: supports
  accessed_at: '2026-12-29T09:53:38.032568Z'
- evidence_id: das2-protein
  kind: primary_source
  reference: hdl:1807/105127 https://hdl.handle.net/1807/105127
  locator: Sections 2.1.5–6 and 3.2.13, pp. 30–31 and 52.
  summary: Yeast Das2 was expressed in E. coli with an N-terminal hexahistidine tag.
    The Das2 preparation underwent metal affinity and ion exchange separation. The
    recombinant activity experiment is distinct from the yeast lysate measurements.
  snapshot_sha256: cb8792ab1bd6e9d662b738bcbcdc1d4d4ea1ee86d9e1603b5e8fc90e09da1d73
  support: supports
  accessed_at: '2026-12-29T09:53:38.032568Z'
- evidence_id: das2-gtp
  kind: primary_source
  reference: hdl:1807/105127 https://hdl.handle.net/1807/105127
  locator: Section 3.2.13, pp. 52–53, Figure 7A and caption.
  summary: Recombinant Das2 converted labeled uridine to UMP with GTP. The curve varies
    uridine concentration and summarizes two biological assays. The reported apparent
    Km for uridine is 154 µM. The panel does not measure an ATP series.
  snapshot_sha256: cb8792ab1bd6e9d662b738bcbcdc1d4d4ea1ee86d9e1603b5e8fc90e09da1d73
  support: supports
  accessed_at: '2026-12-29T09:53:38.032568Z'
- evidence_id: das2-atp
  kind: primary_source
  reference: hdl:1807/105127 https://hdl.handle.net/1807/105127
  locator: Section 3.2.13, p. 52 and Figure 7B on p. 53.
  summary: The text reports UMP formation from uridine with either ATP or GTP and
    about a hundred times more product with GTP. Figure 7B diagrams GTP conversion
    to GDP. It does not display comparative rate measurements.
  snapshot_sha256: cb8792ab1bd6e9d662b738bcbcdc1d4d4ea1ee86d9e1603b5e8fc90e09da1d73
  support: supports
  accessed_at: '2026-12-29T09:53:38.032568Z'
- evidence_id: das2-cyt
  kind: primary_source
  reference: hdl:1807/105127 https://hdl.handle.net/1807/105127
  locator: Section 3.2.13, p. 52, final two sentences and Figure 7.
  summary: The author reports preliminary CMP production from cytidine with Das2.
    The sentence does not name a phosphate donor. The neighboring donor comparison
    and plotted series concern uridine.
  snapshot_sha256: cb8792ab1bd6e9d662b738bcbcdc1d4d4ea1ee86d9e1603b5e8fc90e09da1d73
  support: supports
  accessed_at: '2026-12-29T09:53:38.032568Z'
- evidence_id: das2-control
  kind: primary_source
  reference: hdl:1807/105127 https://hdl.handle.net/1807/105127
  locator: Section 2.1.6, p. 31, plasmid pJH0079 on p. 36 and p. 54, first paragraph.
  summary: The altered Das2 preparation lacked detectable UMP formation in the radiometric
    comparison. The text calls the control G17E but describes aspartate. The substitution
    cannot be specified consistently from those statements.
  snapshot_sha256: cb8792ab1bd6e9d662b738bcbcdc1d4d4ea1ee86d9e1603b5e8fc90e09da1d73
  support: supports
  accessed_at: '2026-12-29T09:53:38.032568Z'
- evidence_id: das2-eluate
  kind: primary_source
  reference: hdl:1807/105127 https://hdl.handle.net/1807/105127
  locator: Section 3.2.14, Figure 8 and caption, p. 55. Compare the green bars and
    the no-enzyme control.
  summary: LC-MS detected UMP in the GTP and uridine reaction with His-tagged Das2
    alone and with a Das2 preparation containing Urk1. The panel does not include
    isolated Urk1. The Fur1 preparations have no corresponding green bars.
  snapshot_sha256: cb8792ab1bd6e9d662b738bcbcdc1d4d4ea1ee86d9e1603b5e8fc90e09da1d73
  support: supports
  accessed_at: '2026-12-29T09:53:38.032568Z'
- evidence_id: das2-uprt
  kind: primary_source
  reference: hdl:1807/105127 https://hdl.handle.net/1807/105127
  locator: Sections 3.2.13–14, pp. 54–55, Figure 8 blue bars and caption.
  summary: With uracil and PRPP, the Das2 pull-down containing Urk1 gave UMP, while
    Das2 alone showed no corresponding bar. Both Fur1 preparations gave UMP. Urk1
    was a minor component of the Das2 pull-down and its kinetic parameters could not
    be resolved.
  snapshot_sha256: cb8792ab1bd6e9d662b738bcbcdc1d4d4ea1ee86d9e1603b5e8fc90e09da1d73
  support: supports
  accessed_at: '2026-12-29T09:53:38.032568Z'
- evidence_id: das2-copurified
  kind: primary_source
  reference: hdl:1807/105127 https://hdl.handle.net/1807/105127
  locator: Section 2.1.5, pp. 30–31 and Figure 8 caption, p. 55.
  summary: The coexpression experiment paired tagged Das2 with untagged Urk1 in E.
    coli. The author used a band near 60 kDa as evidence of copurification. This mixed
    preparation differs from the separate His-tagged enzymes.
  snapshot_sha256: cb8792ab1bd6e9d662b738bcbcdc1d4d4ea1ee86d9e1603b5e8fc90e09da1d73
  support: supports
  accessed_at: '2026-12-29T09:53:38.032568Z'
- evidence_id: das2-lysates
  kind: primary_source
  reference: hdl:1807/105127 https://hdl.handle.net/1807/105127
  locator: Sections 2.1.2 and 3.5.2, pp. 29, 67–69, Figure 12A and legend.
  summary: In prototrophic yeast lysates tested with uridine and GTP, the das2 deletion
    retained a minority of wild-type activity. Activity was lower in the urk1 deletion
    and in the double deletion. The fur1 deletion also reduced activity to a small
    residual fraction.
  snapshot_sha256: cb8792ab1bd6e9d662b738bcbcdc1d4d4ea1ee86d9e1603b5e8fc90e09da1d73
  support: supports
  accessed_at: '2026-12-29T09:53:38.032568Z'
- evidence_id: das2-lysatebase
  kind: primary_source
  reference: hdl:1807/105127 https://hdl.handle.net/1807/105127
  locator: Figure 12C, pp. 68–69, and section 3.5.3, p. 71.
  summary: With uracil and PRPP, activity after loss of Fur1 was close to the baseline.
    Each single kinase deletion retained substantial activity. The double kinase deletion
    lowered it further. This readout differs from the kinase assay in panel A.
  snapshot_sha256: cb8792ab1bd6e9d662b738bcbcdc1d4d4ea1ee86d9e1603b5e8fc90e09da1d73
  support: supports
  accessed_at: '2026-12-29T09:53:38.032568Z'
- evidence_id: das2-epitope
  kind: primary_source
  reference: hdl:1807/105127 https://hdl.handle.net/1807/105127
  locator: Chapter 2, pp. 30 and 32–33, and Figures 17 and 18, pp. 82 and 84.
  summary: The study assayed C-terminal triple HA fusions of Das2 and Urk1 in separate
    yeast strains. The immunoblots compare tagged protein abundance relative to tubulin.
    They do not measure catalytic rates or protein half-lives.
  snapshot_sha256: cb8792ab1bd6e9d662b738bcbcdc1d4d4ea1ee86d9e1603b5e8fc90e09da1d73
  support: supports
  accessed_at: '2026-12-29T09:53:38.032568Z'
- evidence_id: das2-daslevels
  kind: primary_source
  reference: hdl:1807/105127 https://hdl.handle.net/1807/105127
  locator: Section 3.7, pp. 81–82, Figure 17A–B and caption.
  summary: Loss of URK1 sharply reduced the Das2 reporter. Loss of FUR1 also lowered
    it. Panel B plots about half the wild-type signal in the fur1 deletion, whereas
    the text reports 30% and refers to a panel C. The caption and text give different
    replicate counts.
  snapshot_sha256: cb8792ab1bd6e9d662b738bcbcdc1d4d4ea1ee86d9e1603b5e8fc90e09da1d73
  support: supports
  accessed_at: '2026-12-29T09:53:38.032568Z'
- evidence_id: das2-urklevels
  kind: primary_source
  reference: hdl:1807/105127 https://hdl.handle.net/1807/105127
  locator: Section 3.7, pp. 83–84, Figure 18 and caption.
  summary: The Urk1 reporter remained near wild type after loss of DAS2 and fell after
    loss of FUR1. The plotted fur1 value is near 40% of wild type, while the text
    reports 60%. Both indicate a reduction.
  snapshot_sha256: cb8792ab1bd6e9d662b738bcbcdc1d4d4ea1ee86d9e1603b5e8fc90e09da1d73
  support: supports
  accessed_at: '2026-12-29T09:53:38.032568Z'
- evidence_id: das2-assembly
  kind: primary_source
  reference: hdl:1807/105127 https://hdl.handle.net/1807/105127
  locator: Section 3.8, pp. 85–86, Figure 19A–B.
  summary: The proposed model assigns the larger uridine kinase contribution to Das2
    and a smaller one to Urk1. Urk1 also has a proposed secondary role in uracil salvage.
    The proposed complex and its activity diagram are interpretations of the perturbations.
  snapshot_sha256: cb8792ab1bd6e9d662b738bcbcdc1d4d4ea1ee86d9e1603b5e8fc90e09da1d73
  support: context_only
  accessed_at: '2026-12-29T09:53:38.032568Z'
- evidence_id: das2-equation
  kind: database
  reference: RHEA:27651 https://www.rhea-db.org/rhea/27651
  locator: Rhea 142 RDF, rh:27650 rh:directionalReaction rh:27651. Sides 27650_L and
    27650_R, rh:contains1 and rh:compound.
  summary: The approved forward equation consumes one uridine and one GTP and yields
    one UMP, one GDP and one proton. The two sides balance in elemental composition
    and charge.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-29T09:53:38.032568Z'
- evidence_id: das2-citation
  kind: database
  reference: RHEA:27651 https://www.rhea-db.org/rhea/27651
  locator: Rhea 142 RDF, rh:27650 and rh:27651, rh:citation. Compare rh:28162 and
    rh:28163.
  summary: Both GTP-dependent kinase entries cite PMID 211379. The two equations distinguish
    uridine from cytidine. Their shared citation does not identify a yeast enzyme.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: context_only
  accessed_at: '2026-12-29T09:53:38.032568Z'
- evidence_id: das2-modelu
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: SBML cytosolic reactions r_1077 and r_1078, geneProductAssociation, species
    references and bounds.
  summary: Both ATP and GTP can supply phosphate for uridine in the model. Each reaction
    uses the rule YDR020C or YNR012W. The rule permits either gene alone. It does
    not encode the observed effect of one gene on the abundance of the other protein.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: context_only
  accessed_at: '2026-12-29T09:53:38.032568Z'
- evidence_id: das2-modelc
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: SBML r_4747 and r_0315, species references, geneProductAssociation and
    notes.
  summary: The ATP and cytidine reaction lists Urk1 or Das2 and cites the 1999 metabolism
    paper and Kern’s 1990 sequence report. The GTP and cytidine reaction lists only
    Urk1 and carries confidence level 2.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: context_only
  accessed_at: '2026-12-29T09:53:38.032568Z'
- evidence_id: das2-modelcmp
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: SBML r_1703, YKL024C, species s_0434, s_0526, s_0394 and s_0467, and notes.
  summary: The model assigns ATP-dependent phosphorylation of CMP to Ura6 with confidence
    level zero. This is a model assignment without an enzyme measurement in the entry.
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: context_only
  accessed_at: '2026-12-29T09:53:38.032568Z'
- evidence_id: das2-release
  kind: database
  reference: v9.1.2 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.1.2/model/yeast-GEM.xml
  locator: Yeast-GEM v9.1.2 SBML, r_1077, r_1078, r_4747, r_0315 and r_1703 compared
    to v9.0.2.
  summary: The balances, gene rules, notes and bounds agree across the five reactions
    in both versions. The repeated assignments share model history. They supply no
    additional yeast enzyme measurements.
  snapshot_sha256: 1d107f1d5508324ff82b05bb4c974b41711cdf1599733aabe92ace150ea4808f
  support: context_only
  accessed_at: '2026-12-29T09:53:38.032568Z'
- evidence_id: das2-deletion
  kind: primary_source
  reference: PMID:10649455 https://europepmc.org/article/MED/10649455
  locator: Europe PMC MED 10649455, resultList.result[0].abstractText. YDR020c and
    the four viable deletions in the FY1679 background.
  summary: The chromosome IV screen grouped YDR020c with the viable deletions. The
    abstract reports no significant differences in the basic phenotypes tested. It
    does not specify an assay of nucleoside kinase activity or an intracellular metabolite
    panel.
  snapshot_sha256: 235892686b8a9a7ff8fc35a034d92cf64355bb0e57bc43b1303b589bda5d93ef
  support: context_only
  accessed_at: '2026-12-29T09:53:38.032568Z'
- evidence_id: cdp-kinase-pair
  kind: database
  reference: DOI:10.1016/0003-9861(91)90129-7 https://www.brenda-enzymes.org/literature.php?e=2.7.4.6&r=642651
  locator: BRENDA 2026.1, EC 2.7.4.6, literature 642651, Substrates and Products,
    ATP + CDP row.
  summary: BRENDA lists ATP and CDP as substrates and ADP and CTP as products for
    the S. cerevisiae kinase studied by Jong and Ma. This annotation links the donor
    to the acceptor. The row does not identify the strain, enzyme sequence, source
    of CDP or method of product detection.
  snapshot_sha256: 0207a18d48e5ec0d9d132442179ab79572fda052f7a8b9912addd269678d6da8
  support: supports
  accessed_at: '2026-12-29T16:31:28.305653Z'
- evidence_id: cdp-kinase-km
  kind: database
  reference: DOI:10.1016/0003-9861(91)90129-7 https://www.brenda-enzymes.org/literature.php?e=2.7.4.6&r=642651
  locator: BRENDA 2026.1, EC 2.7.4.6, literature 642651, KM Value [mM], two CDP rows
    and the dCDP row.
  summary: One CDP entry specifies ATP as cosubstrate and gives a Km range of 0.26–0.37
    mM. A second entry repeats this range with pH 7.6 and 37 °C. The dCDP entry with
    ATP gives 0.50–0.54 mM. The repeated CDP range within this study cannot establish
    replication.
  snapshot_sha256: 0207a18d48e5ec0d9d132442179ab79572fda052f7a8b9912addd269678d6da8
  support: supports
  accessed_at: '2026-12-29T16:31:28.305653Z'
- evidence_id: cdp-kinase-relation
  kind: database
  reference: DOI:10.1016/0003-9861(91)90129-7 https://www.brenda-enzymes.org/literature.php?e=2.7.4.6&r=642651
  locator: BRENDA 2026.1, literature 642651, bibliographic header and link to PubMed
    1659321.
  summary: The annotation cites the 1991 report by Jong and Ma in volume 291, pages
    241–246. Its substrate assignments and the separate rankings in the indexed abstract
    describe the same enzyme study. They supply no independent test of recombinant
    Ynk1.
  snapshot_sha256: 0207a18d48e5ec0d9d132442179ab79572fda052f7a8b9912addd269678d6da8
  support: context_only
  accessed_at: '2026-12-29T16:31:28.305653Z'
- evidence_id: cdp-kinase-assay
  kind: primary_source
  reference: PMID:5806496 https://doi.org/10.1111/j.1432-1033.1969.tb00630.x
  locator: Edlund et al., p. 452, activity measurement and unit definition, and p.
    454, phosphate incorporation.
  summary: The authors defined kinase activity using ATP and dGDP. Separately, they
    measured incorporation of phosphate from labeled ATP into enzyme from baker’s
    yeast. The activity assay cannot identify CDP as acceptor for this preparation.
  snapshot_sha256: 69d56f1d9e85512418f23e56b22fe6edf282eefa1c59e9d2277d4100197d620f
  support: supports
  accessed_at: '2026-12-29T16:31:28.305653Z'
- evidence_id: cdp-kinase-histidine
  kind: primary_source
  reference: PMID:5806496 https://doi.org/10.1111/j.1432-1033.1969.tb00630.x
  locator: Edlund et al., pp. 454–455, Dowex-1 separation of the alkaline hydrolysate
    and Figure 5.
  summary: After labeling with ATP, 1-phosphohistidine accounted for 42.9% of the
    total radioactivity in the alkaline hydrolysate. Paper electrophoresis identified
    1-phosphohistidine and orthophosphate as the major breakdown products. The analysis
    identifies the modified amino acid without locating it in the sequence.
  snapshot_sha256: 69d56f1d9e85512418f23e56b22fe6edf282eefa1c59e9d2277d4100197d620f
  support: supports
  accessed_at: '2026-12-29T16:31:28.305653Z'
- evidence_id: cdp-kinase-minor
  kind: primary_source
  reference: PMID:5806496 https://doi.org/10.1111/j.1432-1033.1969.tb00630.x
  locator: Edlund et al., p. 454, isolation of phosphorylated amino acids and Discussion.
  summary: The hydrolysate also yielded 3-phosphohistidine and phospholysine with
    2.7% and 0.9% of total radioactivity, respectively. The authors discuss possible
    conversion of 1-phosphohistidine to its 3-isomer. The minor signals cannot establish
    additional catalytic sites.
  snapshot_sha256: 69d56f1d9e85512418f23e56b22fe6edf282eefa1c59e9d2277d4100197d620f
  support: context_only
  accessed_at: '2026-12-29T16:31:28.305653Z'
- evidence_id: cdp-kinase-mass
  kind: primary_source
  reference: PMID:5806496 https://doi.org/10.1111/j.1432-1033.1969.tb00630.x
  locator: Edlund et al., p. 454, molar incorporation of labeled phosphate from ATP.
  summary: Two preparations incorporated an estimated 3.5 and 3.6 mol of phosphate
    per mol of enzyme. The denominator used a molecular mass of 100 kDa assumed from
    brewer’s yeast. These estimates cannot fix the number of active sites per subunit
    or establish the assembly of Ynk1.
  snapshot_sha256: 69d56f1d9e85512418f23e56b22fe6edf282eefa1c59e9d2277d4100197d620f
  support: context_only
  accessed_at: '2026-12-29T16:31:28.305653Z'
- evidence_id: cdp-kinase-readout
  kind: primary_source
  reference: DOI:10.1271/bbb1961.47.19 https://www.jstage.jst.go.jp/article/bbb1961/47/1/47_1_19/_pdf
  locator: Kohno et al., pp. 19–20, enzyme assays, and pp. 21–22, substrate specificity
    and Table II.
  summary: The authors used a spectrophotometric assay for kinetic measurements. Their
    chromatographic confirmation by comparison with authentic dUDP concerns the weak
    dUMP reaction. That result cannot establish direct chromatographic detection of
    CDP in the ATP and CMP experiment.
  snapshot_sha256: 2a35dfc725c01ebbc7710dc8ce433d2d8cbb1aabc987ac03192651abb834f356
  support: supports
  accessed_at: '2026-12-29T16:31:28.305653Z'
- evidence_id: cdp-kinase-ions
  kind: primary_source
  reference: DOI:10.1271/bbb1961.47.19 https://www.jstage.jst.go.jp/article/bbb1961/47/1/47_1_19/_pdf
  locator: Kohno et al., p. 22, divalent cation requirement and Table III.
  summary: The cation comparison used UMP and ATP. Relative to 100% activity with
    magnesium, the fraction retained 82% with manganese and 78% with cobalt. The authors
    did not test CMP in this comparison. These values apply to UMP phosphorylation
    in the isolated preparation.
  snapshot_sha256: 2a35dfc725c01ebbc7710dc8ce433d2d8cbb1aabc987ac03192651abb834f356
  support: supports
  accessed_at: '2026-12-29T16:31:28.305653Z'
- evidence_id: cdp-kinase-brewer
  kind: primary_source
  reference: PMID:14114857 https://www.researchgate.net/publication/348252858_Nucleoside_Triphosphate-Nucleoside_Diphosphate_Transphosphorylase_Nucleoside_Diphosphokinase
  locator: Ratliff et al., yeast source in Materials, Table II and footnotes on p.
    307, substrate comparison on p. 308.
  summary: The authors used the Anheuser-Busch strain of S. carlsbergensis. They report
    that CDP accepted phosphate from ATP and dATP. Table II lists ADP for the ATP
    donor comparison. In the reciprocal test with CTP and labeled ADP, the authors
    recorded 1,890 counts per minute in ATP and 2,103 in ADP. These measurements cannot
    assign the reaction to S288C Ynk1.
  snapshot_sha256: e8ec2c9669eec9161f54ce43be8ba68599e75dacc6c0056940acbb755f2ebb8e
  support: context_only
  accessed_at: '2026-12-29T16:31:28.305653Z'
- evidence_id: cdp-kinase-commercial
  kind: database
  reference: BRENDA https://www.brenda-enzymes.org/literature.php?e=2.7.4.14&r=645149
  locator: BRENDA 2026.1, EC 2.7.4.14, literature 645149, CMP substrate and kinetic
    rows.
  summary: The curated entry pairs ATP with CMP to form ADP and CDP and gives a CMP
    Km of 0.071 mM. It cites the same 1983 study by Kohno and colleagues. This annotation
    adds no independent enzyme identification or CDP measurement.
  snapshot_sha256: 52a49bc31f1a85581ebf037ef7bcf75816b0492922a83960f32b9e0f263958e5
  support: context_only
  accessed_at: '2026-12-29T16:31:28.305653Z'
- evidence_id: fcy1-chem-metal
  kind: database
  reference: DOI:10.2210/pdb1ox7/pdb https://files.rcsb.org/download/1OX7.cif.gz
  locator: 1OX7, struct_ref_seq, struct_ref_seq_dif and atom_site. Author A Zn402
    and B Zn400. Residue positions follow Q12178.
  summary: The dimer has a GSS extension on each chain and selenomethionine at seven
    positions per chain. The zinc nearest His62 ND1, Cys91 SG and Cys94 SG lies 2.07–2.32
    Å from these atoms. The nearest water oxygen is 1.98 Å away in A and 1.97 Å away
    in B.
  snapshot_sha256: 694e4c0d727b519207f2f8a1c874d1cb075c29164e351d3f7260327d52dba053
  support: supports
  accessed_at: '2026-12-29T18:17:11.810604Z'
- evidence_id: fcy1-chem-second
  kind: database
  reference: DOI:10.2210/pdb1ox7/pdb https://files.rcsb.org/download/1OX7.cif.gz
  locator: 1OX7, struct.title and atom_site. Distances within author chain A, Zn401
    to Zn402, and chain B, Zn403 to Zn400.
  summary: A second zinc lies 3.24 Å from the first in chain A and 3.23 Å away in
    B. Each additional zinc is more than 3.7 Å from all three protein donor atoms.
    This crystal alone cannot establish the number of catalytic zinc ions in cells.
  snapshot_sha256: 694e4c0d727b519207f2f8a1c874d1cb075c29164e351d3f7260327d52dba053
  support: supports
  accessed_at: '2026-12-29T18:17:11.810604Z'
- evidence_id: fcy1-chem-hpy
  kind: database
  reference: DOI:10.2210/pdb1p6o/pdb https://www.rcsb.org/structure/1P6O
  locator: 1P6O, chem_comp_bond for HPY and atom_site for HPY411 in A and HPY410 in
    B. Minimum distance to either carboxyl oxygen of Glu64 or Glu264.
  summary: HPY has a single C4–O4 bond and a double C5–C6 bond. The nearest Glu64
    carboxyl oxygen is 2.49 Å from O4 and 2.80 Å from N3 in A. The corresponding distances
    in B are 2.52 and 2.78 Å. Different carboxyl oxygens face O4 and N3 within each
    site.
  snapshot_sha256: c76f7f583ecdc787073278083fc3371dc3d38d1874191d59180cf6a275e358e5
  support: supports
  accessed_at: '2026-12-29T18:17:11.810604Z'
- evidence_id: fcy1-chem-duc
  kind: database
  reference: DOI:10.2210/pdb1uaq/pdb https://files.rcsb.org/download/1UAQ.cif.gz
  locator: 1UAQ, entity_poly, struct_ref_seq, chem_comp and chem_comp_bond for DUC.
    Both chains map to Q12178 residues 1–158.
  summary: The DUC component is dihydrouracil with a double C4–O4 bond and a single
    C5–C6 bond. This differs from the hydroxylated adduct described in the associated
    article. The component assignment and the interpretation in the paper should be
    distinguished.
  snapshot_sha256: 5bc4afeeecb78fed43edbbf8d2d607d30b4a3e92f816aa33e2ad0e10b9b2042d
  support: supports
  accessed_at: '2026-12-29T18:17:11.810604Z'
- evidence_id: fcy1-chem-geometry
  kind: database
  reference: DOI:10.2210/pdb1uaq/pdb https://files.rcsb.org/download/1UAQ.cif.gz
  locator: 1UAQ, atom_site. Chain A and B Zn200, DUC300 and Glu64. Nearest side-chain
    carboxyl oxygen for each ligand atom.
  summary: The modeled O4 lies 2.06 Å from zinc in A and 2.08 Å in B. The nearest
    Glu64 oxygen lies 2.60 and 2.45 Å from O4, respectively, and 2.82 and 2.81 Å from
    N3. These contacts locate the ligand but cannot by themselves assign its bond
    orders.
  snapshot_sha256: 5bc4afeeecb78fed43edbbf8d2d607d30b4a3e92f816aa33e2ad0e10b9b2042d
  support: supports
  accessed_at: '2026-12-29T18:17:11.810604Z'
- evidence_id: fcy1-chem-paper
  kind: primary_source
  reference: PMID:12637534 https://pubmed.ncbi.nlm.nih.gov/12637534/
  locator: Printed pp. 19113–19114, inhibitor binding discussion, and p. 19115, Figure
    3.
  summary: The authors interpret density at position 4 as a hydroxyl on the hydrated
    inhibitor. They place its oxygen next to zinc. The experiment used 2-hydroxypyrimidine
    as the inhibitor, so the observed complex does not directly show cytosine deamination.
  snapshot_sha256: 7c237e59e83c9363bf0add0be006ec1396f92fbf496fe71a9105ac243957ea7a
  support: supports
  accessed_at: '2026-12-29T18:17:11.810604Z'
- evidence_id: fcy1-chem-relay
  kind: primary_source
  reference: PMID:12637534 https://pubmed.ncbi.nlm.nih.gov/12637534/
  locator: Printed pp. 19114 and 19116, proposed mechanism from activation of water
    through product release.
  summary: The authors propose that Glu64 transfers a proton from zinc-bound water
    to cytosine N3. Attack at C4 gives a tetrahedral species. A further proton transfer
    through Glu64 to the departing amino group would assist C–N cleavage. These events
    were inferred from a complex with an inhibitor.
  snapshot_sha256: 7c237e59e83c9363bf0add0be006ec1396f92fbf496fe71a9105ac243957ea7a
  support: supports
  accessed_at: '2026-12-29T18:17:11.810604Z'
- evidence_id: fcy1-chem-calculation
  kind: primary_source
  reference: PMID:15535715 https://pubmed.ncbi.nlm.nih.gov/15535715/
  locator: Sklenak et al., indexed abstract, proposed reaction sequence and oxygen
    exchange.
  summary: The ONIOM calculation places N3 protonation before attack by zinc-bound
    hydroxide at C4, followed by C4–N4 cleavage. The authors also model oxygen exchange
    during uracil release. Their calculation does not trace individual oxygen atoms
    in yeast.
  snapshot_sha256: 454c1c7df0606d56d14c0a91b62adc7e8166ebbf75e7afbb111502f327577d38
  support: supports
  accessed_at: '2026-12-29T18:17:11.810604Z'
- evidence_id: fcy1-chem-nmr
  kind: primary_source
  reference: PMID:22208667 https://pmc.ncbi.nlm.nih.gov/articles/PMC3272785/
  locator: PMC3272785, Results, section 2, Figure 2, and Discussion on hydration of
    5FPy.
  summary: The fluorine NMR shift of bound 5FPy was interpreted as hydration with
    wild-type enzyme and lack of hydration with E64A. This comparison supports a role
    for Glu64 in hydration of an inhibitor. It does not directly observe proton transfer
    during turnover of cytosine.
  snapshot_sha256: 734c34839f256630e9b63764b45ce4355977a9d2e470f8323565e9a6f43670b9
  support: supports
  accessed_at: '2026-12-29T18:17:11.810604Z'
- evidence_id: fcy1-chem-preparation
  kind: primary_source
  reference: PMID:22208667 https://pmc.ncbi.nlm.nih.gov/articles/PMC3272785/
  locator: PMC3272785, Results, section 1 and Table 1, plus Expression and Purification.
  summary: The investigators detected a contribution from bacterial cytosine deaminase
    and described a purification using a removable His tag. The kinetic comparison
    in Table 1 uses 5-fluorocytosine. The activity of this preparation cannot be read
    as a rate for cytosine.
  snapshot_sha256: 734c34839f256630e9b63764b45ce4355977a9d2e470f8323565e9a6f43670b9
  support: supports
  accessed_at: '2026-12-29T18:17:11.810604Z'
- evidence_id: fcy1-chem-kinetic
  kind: database
  reference: UniProtKB:Q12178 https://rest.uniprot.org/uniprotkb/Q12178.json
  locator: Q12178, Biophysicochemical properties, kinetic parameters and turnover
    note citing PMID 15823054.
  summary: The reviewed entry lists a Michaelis constant of 1.1 mM and turnover of
    91 per second for cytosine. It gives separate values for 5-fluorocytosine. The
    distinction comes from the curated entry. The original kinetic table was unavailable
    for comparison.
  snapshot_sha256: 4ae190d99ec9228024fc65eef63109c914e6ab5093d07ce985a1dbdc62601e00
  support: supports
  accessed_at: '2026-12-29T18:17:11.810604Z'
- evidence_id: fcy1-chem-release
  kind: primary_source
  reference: PMID:15823054 https://pubmed.ncbi.nlm.nih.gov/15823054/
  locator: Yao et al., indexed abstract, substrate identity and transient kinetic
    and NMR results.
  summary: The paper identifies cytosine and uracil as the natural substrate and product.
    Its transient measurements and NMR analysis concern the fluorinated pair. The
    authors assign slow release to 5-fluorouracil in that series. The abstract does
    not establish slow release of uracil.
  snapshot_sha256: 5f1a4c50fdc6b09f0d011e485ff3eb5e7218b20a07e5ecb9679c50ad2b402367
  support: supports
  accessed_at: '2026-12-29T18:17:11.810604Z'
- evidence_id: fcy1-chem-atlas
  kind: database
  reference: M-CSA:636 https://www.ebi.ac.uk/thornton-srv/m-csa/entry/636/
  locator: Entry 636, Q12178, reference structure and mechanism introduction.
  summary: The atlas uses 1UAQ and proposes water activation and N3 protonation before
    nucleophilic attack at C4. It is a synthesis of earlier interpretations. Its choice
    of structure cannot resolve the difference between the DUC component and the hydrated
    adduct described in the paper.
  snapshot_sha256: b5cbfbf38f3870ea2db11126ef44d006636bba368bdb363d4e0c43adaa3ba951
  support: context_only
  accessed_at: '2026-12-29T18:17:11.810604Z'
- evidence_id: ura6-pocket-claim
  kind: primary_source
  reference: PMID:42177801 https://doi.org/10.1002/bit.70247
  locator: Table 1, G row, ScURA6 column and footnote d. Results, specificity comparison
    and discussion of Figure S5a–d.
  summary: The authors report no detectable ScURA6 activity with GMP under the assay
    conditions. Table 1 gives a detection limit below 0.05 U/mg. They propose that
    guanine would clash with the pocket and that adenine, uracil and cytosine fit.
    This analysis does not test ATP with CMP.
  snapshot_sha256: 37ff1148b1299c0fa60084cf23d30215d86865bcf91e9fe8b833e67756ed94aa
  support: context_only
  accessed_at: '2026-12-30T01:33:46.296964Z'
- evidence_id: ura6-pocket-panels
  kind: primary_source
  reference: DOI:10.1002/bit.70247 https://pmc-oa-opendata.s3.amazonaws.com/PMC13397275.1/BIT-123-2180-s002.pdf
  locator: Supplement p. 11, Figure S5a–d, residue labels and color key.
  summary: Cyan panels a and d label Ile75, Val76, Gly104 and Gln111. Pink panels
    b and c label Ile64, Val65, Gly90 and Asn97. The caption assigns pink to yeast
    and cyan to Dictyostelium. The deposited residues give the opposite assignment.
  snapshot_sha256: 98ff248ad32139d98d46efe5d4fb5fc32c7afb239c265677bf421ab914707ddb
  support: supports
  accessed_at: '2026-12-30T01:33:46.296964Z'
- evidence_id: ura6-pocket-model
  kind: primary_source
  reference: DOI:10.1002/bit.70247 https://pmc-oa-opendata.s3.amazonaws.com/PMC13397275.1/BIT-123-2180-s002.pdf
  locator: Supplement p. 11, Figure S5b–d, ligand drawings and legend.
  summary: Panel b cites 1UKD. Panel c replaces a carbonyl with an amino group on
    the same illustrated scaffold. The caption calls this C5. Panel d replaces ADP
    with GDP and rotates Gln111. Both substitutions are models.
  snapshot_sha256: 98ff248ad32139d98d46efe5d4fb5fc32c7afb239c265677bf421ab914707ddb
  support: supports
  accessed_at: '2026-12-30T01:33:46.296964Z'
- evidence_id: ura6-pocket-yeast
  kind: database
  reference: DOI:10.2210/pdb1uky/pdb https://www.rcsb.org/structure/1UKY
  locator: 1UKY, entity_src_gen, struct_ref_seq and atom_site. Author chain A, residues
    75, 76, 104 and 111, ADP205 and ADP206.
  summary: The P15700 chain has Ile75, Val76, Gly104 and Gln111. ADP206 N6 lies 2.93
    Å from Gly104 O and 3.24 Å from Gln111 OE1. The file models ADP at both sites.
    Neither ligand is a pyrimidine.
  snapshot_sha256: 85bfcc58c20a49dbcf0f147955a3be48280e1dcc9c95924bdcb49f3ea5bf6fb2
  support: supports
  accessed_at: '2026-12-30T01:33:46.296964Z'
- evidence_id: ura6-pocket-yeast2
  kind: database
  reference: DOI:10.2210/pdb1ukz/pdb https://www.rcsb.org/structure/1UKZ
  locator: 1UKZ, struct_ref_seq and atom_site. Author chain A, ADP205, AMP206 and
    the base contacts of AMP206.
  summary: The second yeast structure has Ile75, Val76, Gly104 and Gln111. AMP206
    N6 lies 2.83 Å from Gly104 O and 3.00 Å from Gln111 OE1. The partner is ADP. These
    distances describe adenine recognition.
  snapshot_sha256: e7f8f5727e137c5cfc849dab61cde9ddc06c4079ea86cb9ba7a4f76422d96bda
  support: supports
  accessed_at: '2026-12-30T01:33:46.296964Z'
- evidence_id: ura6-pocket-species
  kind: database
  reference: DOI:10.2210/pdb1uke/pdb https://files.rcsb.org/download/1UKE.cif
  locator: 1UKE, pdbx_database_PDB_obs_spr, entity_src_gen, struct_ref_seq and atom_site,
    author chain A.
  summary: 1UKE superseded 1UKD on 29 April 1998. The protein is Dictyostelium discoideum
    P20425. It has Ile64, Val65, Gly90 and Asn97. Ligand UP5 at residue 195 links
    adenosine and uridine through five phosphates.
  snapshot_sha256: 8f17018c5acbd9c5aa2ab215fab35082f008a06f663cf54fcf733fadf85f9d5d
  support: supports
  accessed_at: '2026-12-30T01:33:46.296964Z'
- evidence_id: ura6-pocket-bonds
  kind: database
  reference: DOI:10.2210/pdb1uke/pdb https://files.rcsb.org/download/1UKE.cif
  locator: 1UKE, chem_comp_bond for UP5 and atom_site for UP5 195, waters 199 and
    200 and Gly90.
  summary: The base has a C4U=O4U bond, a C5U=C6U bond and hydrogen on C5U. O4U lies
    2.86 and 3.17 Å from the two water oxygens and 3.39 Å from Gly90 O. The carbonyl
    corresponding to the amino group in cytosine is at C4.
  snapshot_sha256: 8f17018c5acbd9c5aa2ab215fab35082f008a06f663cf54fcf733fadf85f9d5d
  support: supports
  accessed_at: '2026-12-30T01:33:46.296964Z'
- evidence_id: ura6-pocket-inhibitor
  kind: primary_source
  reference: PMID:8703943 https://pubmed.ncbi.nlm.nih.gov/8703943/
  locator: Author abstract, water contacts and comparison with the yeast complex.
  summary: The authors describe two waters near the uracil base and implicate Asn97
    in positioning them. They interpret the linked inhibitor in the Dictyostelium
    enzyme as closer to ADP and UDP than to ATP and UMP. The comparison uses a separate
    yeast structure with ADP.
  snapshot_sha256: 9110cbc2a06572bc6978fad1abbc9c1e9dca504d99b978791d89aa86f69392cb
  support: context_only
  accessed_at: '2026-12-30T01:33:46.296964Z'
- evidence_id: ura6-pocket-cmp
  kind: database
  reference: DOI:10.2210/pdb2ukd/pdb https://files.rcsb.org/download/2UKD.cif
  locator: 2UKD, entity_src_gen, struct_ref_seq, chem_comp_bond and atom_site. Author
    A, ADP195 and cytidine 5′-monophosphate C5P196.
  summary: The Dictyostelium P20425 complex contains separate ADP and CMP molecules.
    CMP N4 is bonded to C4 and lies 2.85 Å from Gly90 O and 3.17 Å from Asn97 OD1.
    The CMP amino group thus lies close to the protein in this crystal.
  snapshot_sha256: 4887de990d0650fb54225847ae828dba6dc1347ce9ba4db294fafbd74d4d199f
  support: supports
  accessed_at: '2026-12-30T01:33:46.296964Z'
- evidence_id: ura6-pocket-transfer
  kind: primary_source
  reference: PMID:9280438 https://pubmed.ncbi.nlm.nih.gov/9280438/
  locator: Author abstract, substrate pairs and interpretation of transition state
    analogues.
  summary: The authors assign ATP-dependent UMP and CMP phosphorylation and propose
    associative transfer for Dictyostelium discoideum kinase. Their enzyme is distinct
    from the yeast protein.
  snapshot_sha256: 2dac4d0c9eec2474c9b79e670f5349c2308889856000979b6a0fd3107dd74656
  support: context_only
  accessed_at: '2026-12-30T01:33:46.296964Z'
- evidence_id: ura6-pocket-coord
  kind: database
  reference: DOI:10.2210/pdb1uke/pdb https://files.rcsb.org/download/1UKE.cif
  locator: 1UKE, atom_site. Oxygen atoms within 2.5 Å of Mg196 in author chain A.
  summary: The magnesium neighbors are UP5 O2B and O2G and four water oxygens at 2.25–2.39
    Å. This coordination sphere belongs to the Dictyostelium inhibitor complex.
  snapshot_sha256: 8f17018c5acbd9c5aa2ab215fab35082f008a06f663cf54fcf733fadf85f9d5d
  support: context_only
  accessed_at: '2026-12-30T01:33:46.296964Z'
- evidence_id: ura6-pocket-coord2
  kind: database
  reference: DOI:10.2210/pdb2ukd/pdb https://files.rcsb.org/download/2UKD.cif
  locator: 2UKD, atom_site. Oxygen atoms within 2.5 Å of Mg500 in author chain A.
  summary: ADP195 O2B and five water oxygens lie 2.26–2.39 Å from magnesium in the
    Dictyostelium ADP and CMP complex. This gives no metal count for yeast Ura6.
  snapshot_sha256: 4887de990d0650fb54225847ae828dba6dc1347ce9ba4db294fafbd74d4d199f
  support: context_only
  accessed_at: '2026-12-30T01:33:46.296964Z'
- evidence_id: ura6-pocket-metal
  kind: database
  reference: DOI:10.2210/pdb1uky/pdb https://www.rcsb.org/structure/1UKY
  locator: 1UKY, atom_site, element and component inventory for the yeast complex.
  summary: The deposited ADP complex contains no modeled magnesium ion. This observation
    does not test the requirement for a divalent cation during turnover.
  snapshot_sha256: 85bfcc58c20a49dbcf0f147955a3be48280e1dcc9c95924bdcb49f3ea5bf6fb2
  support: supports
  accessed_at: '2026-12-30T01:33:46.296964Z'
- evidence_id: ura6-pocket-mixed
  kind: primary_source
  reference: PMID:7877173 https://pubmed.ncbi.nlm.nih.gov/7877173/
  locator: Author abstract, cocrystallization with ATP or ADP.
  summary: The ATP experiment yielded ADP at the ATP site and a mixture of AMP and
    ADP at the monophosphate site. The ADP experiment gave ADP and AMP. Neither observation
    identifies the product of a reaction with CMP.
  snapshot_sha256: 2089134c73c2054abe519b71146ba8bba373f6d9cdf2d4ede9ecc967c65aa514
  support: supports
  accessed_at: '2026-12-30T01:33:46.296964Z'
- evidence_id: ura6-pocket-archived
  kind: database
  reference: archive-1UKD https://files.wwpdb.org/pub/pdb/data/structures/obsolete/mmCIF/uk/1ukd.cif.gz
  locator: Archived PDBx/mmCIF, entity_src_gen, struct_ref_seq, pdbx_database_PDB_obs_spr
    and atom_site. Compare UP5 195 with 1UKE.
  summary: The obsolete file names Dictyostelium discoideum and P20425. All 76 UP5
    atom positions match 1UKE despite changes in atom names. The old file lacks the
    magnesium site present in 1UKE. These are versions of one experiment.
  snapshot_sha256: 377303b93e1924738508e7767a91354fe4a97e95bfc14620eae63b0c1eb96db8
  support: context_only
  accessed_at: '2026-12-30T01:33:46.296964Z'
- evidence_id: ura6-pocket-hybrid
  kind: primary_source
  reference: PMID:12045196 https://pubmed.ncbi.nlm.nih.gov/12045196/
  locator: Indexed author abstract, Ura6 and Aky2 chimeras.
  summary: The imported Ura6 mutant has helix 5 from Aky2. The result concerns targeting
    of a hybrid protein. It cannot establish mitochondrial turnover by native Ura6
    or identify a phosphate donor.
  snapshot_sha256: 0109cad5539729555381e309b81c129323e5ea6c8663089571c8a419b891ffa0
  support: context_only
  accessed_at: '2026-12-30T01:33:46.296964Z'
- evidence_id: ura6-pocket-amp
  kind: primary_source
  reference: PMID:8537371 https://pubmed.ncbi.nlm.nih.gov/8537371/
  locator: Indexed author abstract, substrate specificity of the active AKY3 allele.
  summary: The reported GTP and ITP donors were tested with AMP and the encoded Aky3
    protein. This gives no evidence for cytidine with Urk1 or CMP with Ura6.
  snapshot_sha256: 9765fae43a131ee400d4b4eff0d7513d591d1909740f0cb9a05036ddaa53c274
  support: context_only
  accessed_at: '2026-12-30T01:33:46.296964Z'
- evidence_id: ura6-donor-identity
  kind: database
  reference: UniProtKB:P15700 https://rest.uniprot.org/uniprotkb/P15700.json
  locator: Reviewed entry v218, genes[0], organism.taxonId and uniProtKBCrossReferences[23].
  summary: The S288C URA6 entry lists SOC8 as a synonym, YKL024C as the locus and
    S000001507 as its SGD accession.
  snapshot_sha256: 30b0b98f2aa338a46dadfbaacdc5b532c408f6c82db0047a5fdc6ee76021ac10
  support: supports
  accessed_at: '2026-12-30T09:30:42.611977Z'
- evidence_id: ura6-donor-preparation
  kind: primary_source
  reference: PMID:8391780 https://pubmed.ncbi.nlm.nih.gov/8391780/
  locator: Indexed abstract, opening sentences on SOC8, URA6 and purification.
  summary: The authors identify SOC8 as allelic with URA6 and report purification
    of the yeast UMP kinase to homogeneity. The abstract does not identify the preparation
    as S288C.
  snapshot_sha256: 045e0dc068670ba7b6f79ab07457752755f5fd30c69070fcc4a36176d2f4bb14
  support: supports
  accessed_at: '2026-12-30T09:30:42.611977Z'
- evidence_id: ura6-donor-assignment
  kind: database
  reference: DOI:10.1006/abbi.1993.1339 https://www.brenda-enzymes.org/literature.php?e=2.7.4.B1&r=663751
  locator: Literature 663751, PubMed link, Organism, Purification and Molecular Weight
    tables.
  summary: BRENDA links the report to PMID 8391780 and assigns the yeast enzyme to
    P15700. It lists a 25 kDa monomer by SDS-PAGE. This database assignment refers
    to the same preparation described in the paper.
  snapshot_sha256: 94c2f80e942e1c2ac9f4ae112d5995984cec65f573a7f8b01d5b88a64970c907
  support: supports
  accessed_at: '2026-12-30T09:30:42.611977Z'
- evidence_id: ura6-donor-acceptor
  kind: primary_source
  reference: PMID:8391780 https://pubmed.ncbi.nlm.nih.gov/8391780/
  locator: Indexed abstract, phosphate acceptors and donor ranking.
  summary: UMP and dUMP supported high activity. The list of other acceptors includes
    GMP and dGMP. The abstract gives no CMP measurement. ATP and dATP were the best
    phosphate donors.
  snapshot_sha256: 045e0dc068670ba7b6f79ab07457752755f5fd30c69070fcc4a36176d2f4bb14
  support: supports
  accessed_at: '2026-12-30T09:30:42.611977Z'
- evidence_id: ura6-donor-rates
  kind: primary_source
  reference: PMID:8391780 https://pubmed.ncbi.nlm.nih.gov/8391780/
  locator: Indexed abstract, two sentences comparing alternative phosphate donors.
  summary: The authors place GTP with three deoxynucleotides in a group giving 30–50%
    activity. They report 10–14% for CTP and UTP. These ranges do not supply separate
    point estimates for each donor.
  snapshot_sha256: 045e0dc068670ba7b6f79ab07457752755f5fd30c69070fcc4a36176d2f4bb14
  support: supports
  accessed_at: '2026-12-30T09:30:42.611977Z'
- evidence_id: ura6-donor-class
  kind: database
  reference: GO:0019205 https://www.ebi.ac.uk/QuickGO/term/GO:0019205
  locator: QuickGO results[0], id, name, aspect and definition.text.
  summary: This molecular function covers transfer of phosphate to a nucleotide or
    another nucleobase-containing substrate. The definition names ATP and GTP as common
    donors. It does not restrict the donor to ATP.
  snapshot_sha256: dcdd397101b1364b8682bea492dc4dc100575917a53071d583f482f2f13c0aec
  support: supports
  accessed_at: '2026-12-30T09:30:42.611977Z'
- evidence_id: ura6-donor-atpclass
  kind: database
  reference: GO:0033862 https://www.ebi.ac.uk/QuickGO/term/GO:0033862
  locator: QuickGO results[0], definition.text and definition.xrefs.
  summary: GO defines UMP kinase activity with ATP and UMP as substrates and ADP and
    UDP as products. This term specifies the ATP reaction.
  snapshot_sha256: d70d5cbd0ba1a73857ff3592148543d8137395ac1303cff46ccf8d659d5f1773
  support: supports
  accessed_at: '2026-12-30T09:30:42.611977Z'
- evidence_id: ura6-donor-atp
  kind: database
  reference: DOI:10.1006/abbi.1993.1339 https://www.brenda-enzymes.org/literature.php?e=2.7.4.B1&r=663751
  locator: Literature 663751, Substrates and Products, ATP + UMP row, substrates,
    comment and products.
  summary: The curated ATP and UMP pair gives ADP and UDP. One row specifies pH 7.5,
    7.5 mM magnesium and 30 °C. The separate donor rows do not repeat those conditions.
  snapshot_sha256: 94c2f80e942e1c2ac9f4ae112d5995984cec65f573a7f8b01d5b88a64970c907
  support: supports
  accessed_at: '2026-12-30T09:30:42.611977Z'
- evidence_id: ura6-donor-gtp
  kind: database
  reference: DOI:10.1006/abbi.1993.1339 https://www.brenda-enzymes.org/literature.php?e=2.7.4.B1&r=663751
  locator: Literature 663751, Substrates and Products, GTP + UMP row, substrates,
    comment and products.
  summary: With GTP as donor and UMP as acceptor, the database lists GDP and UDP.
    The rate falls in the range of 30–50% of the activity with ATP or dATP.
  snapshot_sha256: 94c2f80e942e1c2ac9f4ae112d5995984cec65f573a7f8b01d5b88a64970c907
  support: supports
  accessed_at: '2026-12-30T09:30:42.611977Z'
- evidence_id: ura6-donor-ctp
  kind: database
  reference: DOI:10.1006/abbi.1993.1339 https://www.brenda-enzymes.org/literature.php?e=2.7.4.B1&r=663751
  locator: Literature 663751, Substrates and Products, CTP + UMP row, substrates,
    comment and products.
  summary: The CTP and UMP row lists CDP and UDP. The CTP donor belongs to the group
    at 10–14% of the activity with ATP or dATP. The cytidine nucleotide loses a phosphate
    in this reaction.
  snapshot_sha256: 94c2f80e942e1c2ac9f4ae112d5995984cec65f573a7f8b01d5b88a64970c907
  support: supports
  accessed_at: '2026-12-30T09:30:42.611977Z'
- evidence_id: ura6-donor-utp
  kind: database
  reference: DOI:10.1006/abbi.1993.1339 https://www.brenda-enzymes.org/literature.php?e=2.7.4.B1&r=663751
  locator: Literature 663751, Substrates and Products, UTP + UMP row, substrates,
    comment and products.
  summary: BRENDA pairs UTP with UMP and lists UDP twice as product. UTP belongs to
    the group at 10–14% of the activity with ATP or dATP.
  snapshot_sha256: 94c2f80e942e1c2ac9f4ae112d5995984cec65f573a7f8b01d5b88a64970c907
  support: supports
  accessed_at: '2026-12-30T09:30:42.611977Z'
- evidence_id: ura6-donor-boundary
  kind: database
  reference: DOI:10.1006/abbi.1993.1339 https://www.brenda-enzymes.org/literature.php?e=2.7.4.B1&r=663751
  locator: Literature 663751, all 16 rows of Substrates and Products.
  summary: The table distinguishes GTP with UMP from ATP with GMP. It lists neither
    cytidine with GTP nor CMP with ATP. The table does not establish a detection limit
    for either missing combination.
  snapshot_sha256: 94c2f80e942e1c2ac9f4ae112d5995984cec65f573a7f8b01d5b88a64970c907
  support: context_only
  accessed_at: '2026-12-30T09:30:42.611977Z'
- evidence_id: ura6-donor-metal
  kind: database
  reference: DOI:10.1006/abbi.1993.1339 https://www.brenda-enzymes.org/literature.php?e=2.7.4.B1&r=663751
  locator: Literature 663751, Metals/Ions, Mg2+, Mn2+, Co2+ and Cd2+ rows.
  summary: At 7.5 mM the database reports 100% activity with either magnesium or manganese
    and 99% with cobalt. It reports no activity with cadmium at that concentration.
  snapshot_sha256: 94c2f80e942e1c2ac9f4ae112d5995984cec65f573a7f8b01d5b88a64970c907
  support: supports
  accessed_at: '2026-12-30T09:30:42.611977Z'
- evidence_id: ura6-donor-inhibit
  kind: database
  reference: DOI:10.1006/abbi.1993.1339 https://www.brenda-enzymes.org/literature.php?e=2.7.4.B1&r=663751
  locator: Literature 663751, Inhibitors, two entries.
  summary: The curated inhibitor list includes N-ethylmaleimide and 5,5′-dithiobis(2-nitrobenzoic
    acid). Neither row identifies the modified residue.
  snapshot_sha256: 94c2f80e942e1c2ac9f4ae112d5995984cec65f573a7f8b01d5b88a64970c907
  support: supports
  accessed_at: '2026-12-30T09:30:42.611977Z'
- evidence_id: ura6-donor-locations
  kind: primary_source
  reference: PMID:8391780 https://pubmed.ncbi.nlm.nih.gov/8391780/
  locator: Indexed abstract, subcellular localization results.
  summary: The authors assigned approximately 80% of yeast UMP kinase to the cytoplasm
    and 20% to the nucleus. They did not detect a mitochondrial pool. These percentages
    do not distinguish donor-specific activities.
  snapshot_sha256: 045e0dc068670ba7b6f79ab07457752755f5fd30c69070fcc4a36176d2f4bb14
  support: supports
  accessed_at: '2026-12-30T09:30:42.611977Z'
- evidence_id: ura6-donor-specificity
  kind: database
  reference: GO:7770148 https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A7770148
  locator: QuickGO results[0], name and definition.text.
  summary: This term describes phosphorylation of a residue in tRNA. The yeast assay
    used free UMP. The broader nucleotide kinase class leaves the donor open, and
    the assay rows supply the specificity.
  snapshot_sha256: d8bd8ca2c6d7f65ce90f149eb1560790861fc512695c634d4749d520b415d6be
  support: context_only
  accessed_at: '2026-12-30T09:30:42.611977Z'
- evidence_id: pho8-pyrimidines-rny
  kind: database
  reference: UniProtKB:Q02933 https://rest.uniprot.org/uniprotkb/Q02933.json
  locator: Entry 163, genes[0], organism and uniProtKBCrossReferences[19].
  summary: The reviewed S288C entry links RNY1 at YPL123C to SGD S000006044 and identifies
    its product as a T2-like ribonuclease. This reference does not establish the sequence
    of the X2180 allele.
  snapshot_sha256: 58afb642437a1b5f1bf55cacf1411320b6a105c9e1755b52ad21af90264072b9
  support: supports
  accessed_at: '2026-12-30T11:00:49.929291Z'
- evidence_id: pho8-pyrimidines-pho
  kind: database
  reference: UniProtKB:P11491 https://rest.uniprot.org/uniprotkb/P11491.json
  locator: Entry 217, genes[0], organism and uniProtKBCrossReferences[21].
  summary: The S288C PHO8 locus YDR481C maps to SGD S000002889 and encodes the repressible
    alkaline phosphatase. PHM8 encodes a separate enzyme.
  snapshot_sha256: 088df9eb7c5e24da3969c2a71a1884d7a92e616fd0dd7718a2dd3efc04427c0e
  support: supports
  accessed_at: '2026-12-30T11:00:49.929291Z'
- evidence_id: pho8-pyrimidines-class
  kind: database
  reference: GO:0004540 https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0004540
  locator: QuickGO, GO:0004540, name and definition.
  summary: RNA nuclease activity cleaves phosphodiester bonds in RNA. The function
    does not specify a sequence preference or the size of the fragments.
  snapshot_sha256: ddf9feaf8869f001625400a1d800b2e2cc8a849349986e84c04a45784c2d402d
  support: supports
  accessed_at: '2026-12-30T11:00:49.929291Z'
- evidence_id: pho8-pyrimidines-compartment
  kind: database
  reference: GO:0005773 https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO%3A0005773
  locator: QuickGO, GO:0005773, term name, aspect and definition.
  summary: The vacuole term denotes the organelle. It allows a compartment assignment
    without specifying membrane orientation or a site of cleavage within the organelle.
  snapshot_sha256: c0f666d9b0135c4de299ec9446402845aa4c013d7d677fb82fef35e91033e709
  support: supports
  accessed_at: '2026-12-30T11:00:49.929291Z'
- evidence_id: pho8-pyrimidines-polymer
  kind: database
  reference: CHEBI:33697 https://www.ebi.ac.uk/chebi/CHEBI:33697
  locator: ChEBI 255, CHEBI:33697, label and definition.
  summary: The RNA class comprises polymers of ribonucleotides linked by phosphodiester
    bonds. The class permits a mixed RNA substrate without specifying a transcript.
  snapshot_sha256: 56b59779ed43b1ae22a208c5c5acf1b96906c434bfc139a96f2d5da6596b1030
  support: supports
  accessed_at: '2026-12-30T11:00:49.929291Z'
- evidence_id: pho8-pyrimidines-isomers
  kind: database
  reference: CHEBI:33697 https://www.ebi.ac.uk/chebi/CHEBI:33697
  locator: ChEBI 255, CHEBI:60784 and CHEBI:57865, labels, charges, molecular formulae
    and InChIKeys.
  summary: Uridine 3′-monophosphate and uridine 5′-monophosphate have the same formula
    and charge in the graph. Their distinct InChIKeys distinguish the attachment sites.
    A measurement of one pool cannot stand for the other.
  snapshot_sha256: 56b59779ed43b1ae22a208c5c5acf1b96906c434bfc139a96f2d5da6596b1030
  support: supports
  accessed_at: '2026-12-30T11:00:49.929291Z'
- evidence_id: pho8-pyrimidines-substrates
  kind: database
  reference: RHEA:27891 https://www.rhea-db.org/rhea/27891
  locator: Rhea 142, reaction 27891, side 27890_L, compounds 6282 and 1283.
  summary: The hydrolysis consumes one 3′-UMP and one water. The nucleotide maps to
    CHEBI:60784. The 5′ isomer represented in reaction 29360 is a different substrate.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-30T11:00:49.929291Z'
- evidence_id: pho8-pyrimidines-products
  kind: database
  reference: RHEA:27891 https://www.rhea-db.org/rhea/27891
  locator: Rhea 142, reaction 27891, side 27890_R, compounds 4178 and 5518.
  summary: The products are one uridine and one phosphate. Rhea maps these to CHEBI:16704
    and CHEBI:43474. The equation alone does not identify a yeast enzyme.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  accessed_at: '2026-12-30T11:00:49.929291Z'
- evidence_id: pho8-pyrimidines-series
  kind: primary_source
  reference: DOI:10.15252/embj.201489083 https://pmc.ncbi.nlm.nih.gov/articles/PMC4337068/
  locator: Results, first metabolome comparison, and Figure 3 legend.
  summary: Huang and colleagues derived the strains from S. cerevisiae X2180. They
    compared wild type and three deletion strains during nitrogen starvation. Figure
    3 shows triplicate measurements normalized to the wild-type peak for each metabolite.
  snapshot_sha256: 6a66b5c0a2f6d6efadfe471485b3115ae53096e1649d696af8d9b74bc324218f
  support: supports
  accessed_at: '2026-12-30T11:00:49.929291Z'
- evidence_id: pho8-pyrimidines-three
  kind: primary_source
  reference: DOI:10.15252/embj.201489083 https://pmc.ncbi.nlm.nih.gov/articles/PMC4337068/
  locator: Figure 3C, 3′-UMP panel and legend, right axis for pho8Δ.
  summary: The pho8 deletion produced a marked accumulation of intracellular 3′-UMP.
    The bars at two and three hours read about 20 and just under 30 on the separate
    right axis. The wild-type signal peaked early and declined. These are approximate
    relative intensities.
  snapshot_sha256: 6a66b5c0a2f6d6efadfe471485b3115ae53096e1649d696af8d9b74bc324218f
  support: supports
  accessed_at: '2026-12-30T11:00:49.929291Z'
- evidence_id: pho8-pyrimidines-five
  kind: primary_source
  reference: DOI:10.15252/embj.201489083 https://pmc.ncbi.nlm.nih.gov/articles/PMC4337068/
  locator: Figure 3B and Results comparing 5′ and 3′ nucleotides.
  summary: In pho8Δ the 5′-UMP signal approached three on its own normalized scale
    at two and three hours. The 5′-CMP signal remained below two. The different normalizations
    preclude comparing absolute amounts across metabolites.
  snapshot_sha256: 6a66b5c0a2f6d6efadfe471485b3115ae53096e1649d696af8d9b74bc324218f
  support: supports
  accessed_at: '2026-12-30T11:00:49.929291Z'
- evidence_id: pho8-pyrimidines-missing
  kind: primary_source
  reference: DOI:10.15252/embj.201489083 https://pmc.ncbi.nlm.nih.gov/articles/PMC4337068/
  locator: Results, paragraph introducing Figure 3C, and Figure 6A.
  summary: The authors lacked a satisfactory standard for 3′-CMP. The metabolic scheme
    shows its conversion to cytidine, but the 3′-nucleotide measurements cover AMP,
    GMP and UMP only.
  snapshot_sha256: 6a66b5c0a2f6d6efadfe471485b3115ae53096e1649d696af8d9b74bc324218f
  support: context_only
  accessed_at: '2026-12-30T11:00:49.929291Z'
- evidence_id: pho8-pyrimidines-nucleosides
  kind: primary_source
  reference: DOI:10.15252/embj.201489083 https://pmc.ncbi.nlm.nih.gov/articles/PMC4337068/
  locator: Figure 3A, cytidine and uridine panels.
  summary: Cytidine and uridine rose transiently in wild type. Both responses were
    much smaller in the atg2, rny1 and pho8 deletions. These intracellular measurements
    do not distinguish direct conversion from changes in production or consumption
    elsewhere.
  snapshot_sha256: 6a66b5c0a2f6d6efadfe471485b3115ae53096e1649d696af8d9b74bc324218f
  support: supports
  accessed_at: '2026-12-30T11:00:49.929291Z'
- evidence_id: pho8-pyrimidines-rny_loss
  kind: primary_source
  reference: DOI:10.15252/embj.201489083 https://pmc.ncbi.nlm.nih.gov/articles/PMC4337068/
  locator: Figure 3C, left axis, and Results on Rny1.
  summary: Loss of Rny1 abolished the transient rise of 3′ nucleotides during nitrogen
    starvation. The 3′-UMP profile stayed near baseline, as in cells lacking Atg2.
    Loss of Pho8 produced the opposite pattern.
  snapshot_sha256: 6a66b5c0a2f6d6efadfe471485b3115ae53096e1649d696af8d9b74bc324218f
  support: supports
  accessed_at: '2026-12-30T11:00:49.929291Z'
- evidence_id: pho8-pyrimidines-rna_load
  kind: primary_source
  reference: DOI:10.15252/embj.201489083 https://pmc.ncbi.nlm.nih.gov/articles/PMC4337068/
  locator: Figure 4C and accompanying Results, GR Green and FM4-64 at two hours.
  summary: During nitrogen starvation, cells lacking Rny1 retained a strong nucleic
    acid signal in the vacuole. Additional deletion of ATG2 abolished the signal.
    The authors attribute the accumulated material to RNA delivered by autophagy.
  snapshot_sha256: 6a66b5c0a2f6d6efadfe471485b3115ae53096e1649d696af8d9b74bc324218f
  support: supports
  accessed_at: '2026-12-30T11:00:49.929291Z'
- evidence_id: pho8-pyrimidines-controls
  kind: primary_source
  reference: DOI:10.15252/embj.201489083 https://pmc.ncbi.nlm.nih.gov/articles/PMC4337068/
  locator: Results discussing Supplementary Figure S2B–C.
  summary: The authors report normal delivery of GFP-Atg8 to vacuoles in both the
    rny1 and pho8 deletions. They also report preserved alkaline phosphatase reporter
    activity in the rny1 deletion. These controls address defects in autophagic delivery.
  snapshot_sha256: 6a66b5c0a2f6d6efadfe471485b3115ae53096e1649d696af8d9b74bc324218f
  support: supports
  accessed_at: '2026-12-30T11:00:49.929291Z'
- evidence_id: pho8-pyrimidines-tags
  kind: primary_source
  reference: DOI:10.15252/embj.201489083 https://pmc.ncbi.nlm.nih.gov/articles/PMC4337068/
  locator: Figure 4A–B and Results on tagged Rny1 and Pho8.
  summary: Chromosomal C-terminal GFP fusions expressed from the native promoters
    gave vacuolar signals in growing and nitrogen-starved cells. Blots showed substantial
    release of GFP from both proteins. Fluorescence alone cannot specify the location
    of an intact enzyme.
  snapshot_sha256: 6a66b5c0a2f6d6efadfe471485b3115ae53096e1649d696af8d9b74bc324218f
  support: supports
  accessed_at: '2026-12-30T11:00:49.929291Z'
- evidence_id: pho8-pyrimidines-route
  kind: primary_source
  reference: DOI:10.15252/embj.201489083 https://pmc.ncbi.nlm.nih.gov/articles/PMC4337068/
  locator: Discussion, opening paragraph and interpretation of Figure 3C.
  summary: The authors place Rny1 cleavage of RNA before Pho8 removal of phosphate
    from 3′ nucleotides in the vacuole. This sequence accounts for the opposing deletion
    effects. It does not require a physical complex between the enzymes.
  snapshot_sha256: 6a66b5c0a2f6d6efadfe471485b3115ae53096e1649d696af8d9b74bc324218f
  support: supports
  accessed_at: '2026-12-30T11:00:49.929291Z'
- evidence_id: pho8-pyrimidines-pools
  kind: primary_source
  reference: DOI:10.15252/embj.201489083 https://pmc.ncbi.nlm.nih.gov/articles/PMC4337068/
  locator: Figure 6B, caption and Results giving the two-hour concentrations.
  summary: The authors estimate about 60 μM uridine and 20 μM cytidine inside wild-type
    cells at two hours. Neither nucleoside rose appreciably in the atg2 deletion.
    These estimates apply to whole cells and provide no transport rate.
  snapshot_sha256: 6a66b5c0a2f6d6efadfe471485b3115ae53096e1649d696af8d9b74bc324218f
  support: context_only
  accessed_at: '2026-12-30T11:00:49.929291Z'
- evidence_id: pho8-pyrimidines-urh
  kind: primary_source
  reference: DOI:10.15252/embj.201489083 https://pmc.ncbi.nlm.nih.gov/articles/PMC4337068/
  locator: Results following Figure 6C, discussion of Supplementary Figure S4B–C.
  summary: The authors report lower uracil in the urh1 deletion and a cytosolic Urh1
    reporter in both growing and nitrogen-starved cells. Their assay did not detect
    cytosine. It cannot separate the contributions of cytidine and uridine to uracil.
  snapshot_sha256: 6a66b5c0a2f6d6efadfe471485b3115ae53096e1649d696af8d9b74bc324218f
  support: supports
  accessed_at: '2026-12-30T11:00:49.929291Z'
- evidence_id: pho8-pyrimidines-rescue
  kind: primary_source
  reference: PMID:42786977 https://pmc.ncbi.nlm.nih.gov/articles/PMC13824786/
  locator: Results section on RNase T2 rescue, Figure 4a and Supplementary Figure
    3 discussion.
  summary: Kee and colleagues found that plasmid expression of RNY1 restored PHO84
    RNA levels in rny1Δ cells. The catalytic histidine variant failed to rescue despite
    similar transcript levels. Equal protein stability was assumed. The reporter did
    not measure a pyrimidine product.
  snapshot_sha256: aaa2c646a26df5e1bb52442bac9c0d9b3035d977cdcc5abb4e94770ccf3cdde1
  support: context_only
  accessed_at: '2026-12-30T11:00:49.929291Z'
- evidence_id: ynk1-cdp-template
  kind: primary_source
  reference: DOI:10.18154/RWTH-2026-01221 https://doi.org/10.18154/RWTH-2026-01221
  locator: Section 2.2.1, Genes and plasmids, and Table 2-1, CDPK row.
  summary: Frohnmeyer identifies UniProt P36010 as the source protein for the S. cerevisiae
    CDP kinase construct (ScCDPK). The gene design specifies a C-terminal His₆ tag
    and omits the PelB leader. Table 2-1 lists the yeast enzyme under EC 2.7.4.6.
  snapshot_sha256: a05609d3acdbd2b30cd259f80ef108d37897085b121c32febb2f6157e001969b
  support: supports
  accessed_at: '2026-12-30T18:49:39.349276Z'
- evidence_id: ynk1-cdp-host
  kind: primary_source
  reference: DOI:10.1016/j.jbiotec.2024.09.001 https://ars.els-cdn.com/content/image/1-s2.0-S0168165624002384-mmc1.pdf
  locator: Table S1, p. 1, ScCDPK and EcCMPK rows and footnote a.
  summary: The authors list ScCDPK as a 17.2 kDa His₆-tagged kinase of S. cerevisiae
    origin produced in E. coli BL21(DE3). They list the upstream CMP kinase as a separate
    E. coli enzyme. The production host does not identify a yeast compartment.
  snapshot_sha256: 29daa30f234d22a19fee96f3fb0c97d88b8d53d72fa7da4c76fb81472ba93429
  support: supports
  accessed_at: '2026-12-30T18:49:39.349276Z'
- evidence_id: ynk1-cdp-isolation
  kind: primary_source
  reference: PMID:39241966 https://doi.org/10.1016/j.jbiotec.2024.09.001
  locator: Section 2.1, enzyme production and protein recovery.
  summary: The authors produced recombinant enzymes in E. coli and purified them by
    nickel affinity chromatography. They dialyzed the preparations and measured protein
    by the Bradford assay.
  snapshot_sha256: 0c595ce1418e049422177c72b82c1632fe47a3b45440c2bd739f29fd1523213c
  support: supports
  accessed_at: '2026-12-30T18:49:39.349276Z'
- evidence_id: ynk1-cdp-peaks
  kind: primary_source
  reference: PMID:39241966 https://doi.org/10.1016/j.jbiotec.2024.09.001
  locator: Section 2.4, sugar and nucleotide kinase assays.
  summary: The ScCDPK assay used 5 mM CDP, 5 mM ATP and 10 mM MgCl₂. The authors quantified
    ATP and ADP peaks by multiplexed capillary electrophoresis. They do not specify
    a separate CTP measurement for this isolated kinase assay.
  snapshot_sha256: 0c595ce1418e049422177c72b82c1632fe47a3b45440c2bd739f29fd1523213c
  support: supports
  accessed_at: '2026-12-30T18:49:39.349276Z'
- evidence_id: ynk1-cdp-atp
  kind: primary_source
  reference: PMID:39241966 https://doi.org/10.1016/j.jbiotec.2024.09.001
  locator: Section 2.6, kinetic assays for EcCMPK and ScCDPK.
  summary: The authors varied ATP from 0.25 to 10 mM at 2.5 mM CDP with purified ScCDPK
    and 10 mM MgCl₂ at pH 8. The preceding CMP assay used the bacterial kinase.
  snapshot_sha256: 0c595ce1418e049422177c72b82c1632fe47a3b45440c2bd739f29fd1523213c
  support: supports
  accessed_at: '2026-12-30T18:49:39.349276Z'
- evidence_id: ynk1-cdp-pair
  kind: primary_source
  reference: DOI:10.18154/RWTH-2026-01221 https://doi.org/10.18154/RWTH-2026-01221
  locator: Section 2.7.4, Table 2-7 and Figure 3-41. See the attribution before the
    kinetic comparison and the 2024b reference.
  summary: In separate ScCDPK series, Kodra varied either CDP or ATP while holding
    the other substrate at 2.5 mM. Frohnmeyer identifies Figure 3-41 as the published
    kinetic experiment. The dissertation and article therefore describe overlapping
    evidence.
  snapshot_sha256: a05609d3acdbd2b30cd259f80ef108d37897085b121c32febb2f6157e001969b
  support: context_only
  accessed_at: '2026-12-30T18:49:39.349276Z'
- evidence_id: ynk1-cdp-curve
  kind: primary_source
  reference: DOI:10.1016/j.jbiotec.2024.09.001 https://ars.els-cdn.com/content/image/1-s2.0-S0168165624002384-mmc1.pdf
  locator: Figure S1E–F, p. 7, substrate axes and printed fits. See Table S3 on p.
    6.
  summary: The fitted CDP series gives an apparent Km of 1.2 mM and Vmax of 1,700
    U/mg. The ATP series gives 0.28 mM and 1,000 U/mg. Table S3 agrees on both Km
    values. These fits vary one substrate at a time.
  snapshot_sha256: 29daa30f234d22a19fee96f3fb0c97d88b8d53d72fa7da4c76fb81472ba93429
  support: supports
  accessed_at: '2026-12-30T18:49:39.349276Z'
- evidence_id: ynk1-cdp-conflict
  kind: primary_source
  reference: DOI:10.1016/j.jbiotec.2024.09.001 https://ars.els-cdn.com/content/image/1-s2.0-S0168165624002384-mmc1.pdf
  locator: Supplemental Results, p. 5, paragraph on the two kinases, compared with
    Table S3 and Figure S1F.
  summary: The prose assigns 1.2 mM to both substrates. The table and the ATP panel
    give 0.28 mM for ATP. Two ATP points lie above the fitted maximum. The conflicting
    descriptions do not establish equal affinities.
  snapshot_sha256: 29daa30f234d22a19fee96f3fb0c97d88b8d53d72fa7da4c76fb81472ba93429
  support: context_only
  accessed_at: '2026-12-30T18:49:39.349276Z'
- evidence_id: ynk1-cdp-conditions
  kind: primary_source
  reference: DOI:10.18154/RWTH-2026-01221 https://doi.org/10.18154/RWTH-2026-01221
  locator: Section 2.7.4, Table 2-7, Figure 3-41 caption and Table 3-24, ScCDPK.
  summary: Table 3-24 gives 1.2 mM for CDP and 0.28 mM for ATP. Table 2-7 specifies
    20 mM MgCl₂ in Tris at 30 °C. The figure caption instead specifies 5 mM MgCl₂
    in HEPES at 37 °C. The exact conditions for the plotted rates are uncertain.
  snapshot_sha256: a05609d3acdbd2b30cd259f80ef108d37897085b121c32febb2f6157e001969b
  support: context_only
  accessed_at: '2026-12-30T18:49:39.349276Z'
- evidence_id: ynk1-cdp-ions
  kind: primary_source
  reference: DOI:10.18154/RWTH-2026-01221 https://doi.org/10.18154/RWTH-2026-01221
  locator: Results following Figure 3-40 and caption to Figure S29B, comparison of
    divalent ions.
  summary: With ATP and CDP, ScCDPK activity was highest with magnesium, followed
    by manganese. The authors report residual activity with cobalt, nickel and calcium.
    Each assay included 5 mM of the tested ion. These comparisons do not establish
    exclusive use of magnesium.
  snapshot_sha256: a05609d3acdbd2b30cd259f80ef108d37897085b121c32febb2f6157e001969b
  support: supports
  accessed_at: '2026-12-30T18:49:39.349276Z'
- evidence_id: ynk1-cdp-inhibition
  kind: primary_source
  reference: DOI:10.18154/RWTH-2026-01221 https://doi.org/10.18154/RWTH-2026-01221
  locator: Text following Figure 3-41 and Figure S31B caption. Panel A concerns the
    bacterial CMP kinase.
  summary: At 2.5 mM each ATP and CDP, the authors varied ADP from 0 to 10 mM with
    5 mM MgCl₂. They report 66% residual ScCDPK activity at 1 mM ADP and about 10%
    above 5 mM ADP. Panel B sets 1,228 U/mg to 100%.
  snapshot_sha256: a05609d3acdbd2b30cd259f80ef108d37897085b121c32febb2f6157e001969b
  support: supports
  accessed_at: '2026-12-30T18:49:39.349276Z'
- evidence_id: ynk1-cdp-cascade
  kind: primary_source
  reference: PMID:39241966 https://doi.org/10.1016/j.jbiotec.2024.09.001
  locator: Section 3.3, CMP-Neu5Ac production from CMP, and Scheme S1 as described
    in the text.
  summary: The authors assign ATP-dependent conversion of CMP to CDP to EcCMPK and
    conversion of CDP to CTP to ScCDPK. The next enzyme consumes CTP to make CMP-Neu5Ac.
    The cascade starts with CMP and uses a bacterial enzyme for the first phosphorylation.
  snapshot_sha256: 0c595ce1418e049422177c72b82c1632fe47a3b45440c2bd739f29fd1523213c
  support: supports
  accessed_at: '2026-12-30T18:49:39.349276Z'
- evidence_id: ynk1-cdp-product
  kind: primary_source
  reference: DOI:10.1016/j.jbiotec.2024.09.001 https://ars.els-cdn.com/content/image/1-s2.0-S0168165624002384-mmc1.pdf
  locator: pp. 8–9, batch assay, Figure S2 and Table S4.
  summary: The mixture containing the two kinases and a CTP-dependent synthetase yielded
    CMP-Neu5Ac from CMP, ATP and N-acetylneuraminic acid. Figure S2 follows CMP-Neu5Ac
    concentration. This readout supports CTP supply indirectly and does not resolve
    the isolated kinase products.
  snapshot_sha256: 29daa30f234d22a19fee96f3fb0c97d88b8d53d72fa7da4c76fb81472ba93429
  support: supports
  accessed_at: '2026-12-30T18:49:39.349276Z'
- evidence_id: ynk1-cdp-thesis-design
  kind: primary_source
  reference: DOI:10.18154/RWTH-2026-01221 https://doi.org/10.18154/RWTH-2026-01221
  locator: Section 2.2.1 and appendix entries for ScCDPK and SeManC.
  summary: The extracted appendix repeats P36010 next to SeManC. The gene design assigns
    P26404 to SeManC and P36010 to ScCDPK. The ScCDPK text supports fragments matching
    the yeast protein but cannot verify the complete insert.
  snapshot_sha256: a05609d3acdbd2b30cd259f80ef108d37897085b121c32febb2f6157e001969b
  support: context_only
  accessed_at: '2026-12-30T18:49:39.349276Z'
- evidence_id: ynk1-cdp-coupled-readout
  kind: primary_source
  reference: DOI:10.1016/j.jbiotec.2024.09.001 https://ars.els-cdn.com/content/image/1-s2.0-S0168165624002384-mmc1.pdf
  locator: Figure S2 and Table S4, p. 9, final product concentrations.
  summary: The two reported endpoint concentrations of 4.15 and 8.75 mM refer to CMP-Neu5Ac.
    They cannot be used as measurements of free CTP in the kinase assay.
  snapshot_sha256: 29daa30f234d22a19fee96f3fb0c97d88b8d53d72fa7da4c76fb81472ba93429
  support: context_only
  accessed_at: '2026-12-30T18:49:39.349276Z'
- evidence_id: fur4-feedback-fusion
  kind: primary_source
  reference: PMID:23305501 https://pmc.ncbi.nlm.nih.gov/articles/PMC3594327/
  locator: Yeast Strains and Plasmids, Table 3, pJK19, pJK28 and pJK30.
  summary: The microscopy experiments used CUP1-driven Fur4 fused to GFP. Table 3
    assigns pJK19 to the wild-type fusion, pJK28 to K272A and pJK30 to the N-terminal
    deletion. The growth assays used a different promoter.
  snapshot_sha256: 20bbfc8b502257fe7307e2df746261380f526d012ce9f52b09073ac2f4d5794b
  support: supports
  accessed_at: '2026-12-30T19:49:46.894299Z'
- evidence_id: fur4-feedback-dosage
  kind: primary_source
  reference: PMID:23305501 https://pmc.ncbi.nlm.nih.gov/articles/PMC3594327/
  locator: Table 3, pMB449, pJK37 and JKY7. Results, Cytoplasmic uracil causes Fur4
    downregulation.
  summary: The authors compared high-copy FUR1 with a separate strain carrying both
    a CDD1 deletion and high-copy FCY1. The FUR1 and FCY1 constructs used their respective
    promoters on pRS425. The combined perturbation does not isolate the effect of
    FCY1.
  snapshot_sha256: 20bbfc8b502257fe7307e2df746261380f526d012ce9f52b09073ac2f4d5794b
  support: supports
  accessed_at: '2026-12-30T19:49:46.894299Z'
- evidence_id: fur4-feedback-ratio
  kind: primary_source
  reference: PMID:23305501 https://pmc.ncbi.nlm.nih.gov/articles/PMC3594327/
  locator: Fluorescence microscopy and Figure 3D–E, methods and legend.
  summary: For each condition the authors measured 50 cells. They compared signal
    inside a boundary drawn six pixels in from the cell outline with total fluorescence.
    Figure 3E groups these ratios into bins. Cytoplasmic background contributes to
    the internal signal.
  snapshot_sha256: 20bbfc8b502257fe7307e2df746261380f526d012ce9f52b09073ac2f4d5794b
  support: context_only
  accessed_at: '2026-12-30T19:49:46.894299Z'
- evidence_id: fur4-feedback-baseline
  kind: primary_source
  reference: PMID:23305501 https://pmc.ncbi.nlm.nih.gov/articles/PMC3594327/
  locator: Figure 3D–E, control panels at zero minutes and corresponding Results.
  summary: Without added cytosine or uracil, Fur4-GFP was concentrated at the cell
    surface in all three backgrounds. The strain with extra FUR1 showed a shift toward
    lower internal fractions even before addition of a base.
  snapshot_sha256: 20bbfc8b502257fe7307e2df746261380f526d012ce9f52b09073ac2f4d5794b
  support: supports
  accessed_at: '2026-12-30T19:49:46.894299Z'
- evidence_id: fur4-feedback-uracil
  kind: primary_source
  reference: PMID:23305501 https://pmc.ncbi.nlm.nih.gov/articles/PMC3594327/
  locator: Figure 3D–E, 5 mg/L uracil for 60 minutes.
  summary: Uracil shifted Fur4-GFP toward the cell interior in all three backgrounds.
    The most populated bins were centered at 0.9 in wild type, 0.7 with CDD1 deleted
    and extra FCY1, and 0.5 with extra FUR1. These centers describe the distributions
    and are not mean ratios.
  snapshot_sha256: 20bbfc8b502257fe7307e2df746261380f526d012ce9f52b09073ac2f4d5794b
  support: supports
  accessed_at: '2026-12-30T19:49:46.894299Z'
- evidence_id: fur4-feedback-cytosine
  kind: primary_source
  reference: PMID:23305501 https://pmc.ncbi.nlm.nih.gov/articles/PMC3594327/
  locator: Figure 3D–E, 5 mg/L cytosine for 60 minutes.
  summary: Cytosine caused partial redistribution of wild-type Fur4-GFP. The fraction
    of cells in the highest internal-signal bin was larger with CDD1 deleted and extra
    FCY1 than in wild type. Extra FUR1 shifted most cells into the bins centered at
    0.3 and 0.5.
  snapshot_sha256: 20bbfc8b502257fe7307e2df746261380f526d012ce9f52b09073ac2f4d5794b
  support: supports
  accessed_at: '2026-12-30T19:49:46.894299Z'
- evidence_id: fur4-feedback-mixture
  kind: primary_source
  reference: PMID:23305501 https://pmc.ncbi.nlm.nih.gov/articles/PMC3594327/
  locator: Results, Cytoplasmic uracil causes Fur4 downregulation, mixed-cell control
    described for Figure S1E.
  summary: The authors report no downregulation in a mixture of wild-type cells carrying
    the reporter and separate cells with CDD1 deleted and extra FCY1. This argues
    against secretion and reuptake of uracil as the sole explanation for the strong
    response in the combined strain. The supplement was unavailable for direct inspection.
  snapshot_sha256: 20bbfc8b502257fe7307e2df746261380f526d012ce9f52b09073ac2f4d5794b
  support: context_only
  accessed_at: '2026-12-30T19:49:46.894299Z'
- evidence_id: fur4-feedback-k272a
  kind: primary_source
  reference: PMID:23305501 https://pmc.ncbi.nlm.nih.gov/articles/PMC3594327/
  locator: Figure 3A and D, K272A and wild-type Fur4-GFP.
  summary: The K272A reporter retained a peripheral signal after uracil exposure and
    responded poorly to cytosine even in cells with CDD1 deleted and extra FCY1. The
    experiment tests redistribution. It does not measure binding to the cytoplasmic
    side of Fur4.
  snapshot_sha256: 20bbfc8b502257fe7307e2df746261380f526d012ce9f52b09073ac2f4d5794b
  support: supports
  accessed_at: '2026-12-30T19:49:46.894299Z'
- evidence_id: fur4-feedback-retention
  kind: primary_source
  reference: PMID:23305501 https://pmc.ncbi.nlm.nih.gov/articles/PMC3594327/
  locator: Figures 2A and 3A, wild-type, ΔN60, K38,41R and K272A reporters.
  summary: After 60 minutes with 20 mg/L uracil, wild-type Fur4-GFP moved from the
    cell surface to internal structures. Removing the first 60 residues or replacing
    Lys38 and Lys41 with arginine preserved the surface signal. The K272A substitution
    also impaired the response.
  snapshot_sha256: 20bbfc8b502257fe7307e2df746261380f526d012ce9f52b09073ac2f4d5794b
  support: supports
  accessed_at: '2026-12-30T19:49:46.894299Z'
- evidence_id: fur4-feedback-assay
  kind: primary_source
  reference: PMID:23305501 https://pmc.ncbi.nlm.nih.gov/articles/PMC3594327/
  locator: Figure 2A–B, ΔN60, and Uracil uptake assay.
  summary: The ΔN60 fusion remained at the surface after peroxide treatment. In a
    separate assay, peroxide-treated cells accumulated much less uracil over ten minutes
    than controls. The authors measured uracil in extracts by HPLC. A surface signal
    alone cannot establish transport activity.
  snapshot_sha256: 20bbfc8b502257fe7307e2df746261380f526d012ce9f52b09073ac2f4d5794b
  support: supports
  accessed_at: '2026-12-30T19:49:46.894299Z'
- evidence_id: fur4-feedback-model
  kind: primary_source
  reference: PMID:23305501 https://pmc.ncbi.nlm.nih.gov/articles/PMC3594327/
  locator: Figure 3C and Results, Cytoplasmic uracil causes Fur4 downregulation, first
    paragraph.
  summary: The authors proposed that increasing Fur1 would divert free uracil into
    UMP. The microscopy experiment did not measure either metabolite. The arrows for
    interconversion in Figure 3C are a model and do not establish reverse deaminase
    activity.
  snapshot_sha256: 20bbfc8b502257fe7307e2df746261380f526d012ce9f52b09073ac2f4d5794b
  support: context_only
  accessed_at: '2026-12-30T19:49:46.894299Z'
- evidence_id: fur4-feedback-blot
  kind: primary_source
  reference: PMID:10074071 https://pmc.ncbi.nlm.nih.gov/articles/PMC93577/
  locator: Figure 1, lanes 8–13 and legend, NC122sp6.
  summary: With multicopy FUR4 under its own promoter the immunoblot signal was weaker
    in cells grown with uracil or cytosine than in the unsupplemented control. The
    K272E variant showed little change. The comparison measured steady-state protein
    abundance.
  snapshot_sha256: c7ff969983ad1c43979c09982b8fa7df2832bf29a9a002ceb4fb62f081109fbc
  support: supports
  accessed_at: '2026-12-30T19:49:46.894299Z'
- evidence_id: fur4-feedback-rna
  kind: primary_source
  reference: PMID:10074071 https://pmc.ncbi.nlm.nih.gov/articles/PMC93577/
  locator: Figure 2A–B, lanes 6–8 and 11–12.
  summary: In cells carrying multicopy FUR4, the FUR4 transcript normalized to ACT1
    fell to about half of control with either base. In the centromeric GAL10 construct
    the uracil comparison showed little difference. The authors report similar normalized
    FCY2 transcript levels across the treatments.
  snapshot_sha256: c7ff969983ad1c43979c09982b8fa7df2832bf29a9a002ceb4fb62f081109fbc
  support: supports
  accessed_at: '2026-12-30T19:49:46.894299Z'
- evidence_id: fur4-feedback-decay
  kind: primary_source
  reference: PMID:10074071 https://pmc.ncbi.nlm.nih.gov/articles/PMC93577/
  locator: Figure 3A–B and accompanying Results, glucose addition.
  summary: After glucose shutoff of GAL10-driven expression, the authors detected
    no faster FUR4 mRNA decay with uracil. The native-promoter control showed an increase
    in transcript after glucose addition. The change in steady-state RNA abundance
    does not establish its mechanism.
  snapshot_sha256: c7ff969983ad1c43979c09982b8fa7df2832bf29a9a002ceb4fb62f081109fbc
  support: context_only
  accessed_at: '2026-12-30T19:49:46.894299Z'
- evidence_id: fur4-feedback-deletion
  kind: primary_source
  reference: PMID:10074071 https://pmc.ncbi.nlm.nih.gov/articles/PMC93577/
  locator: Figure 4, 23344C and 23344Cfur1Δ, lanes 2–3 and 7–8.
  summary: The investigators repressed synthesis from plasmid p195gF with glucose.
    At 90 minutes the uracil-treated cultures had a weaker Fur4 band in both backgrounds.
    Fur1 was dispensable for this loss of protein under the conditions tested.
  snapshot_sha256: c7ff969983ad1c43979c09982b8fa7df2832bf29a9a002ceb4fb62f081109fbc
  support: supports
  accessed_at: '2026-12-30T19:49:46.894299Z'
- evidence_id: fur4-feedback-fast
  kind: primary_source
  reference: PMID:10074071 https://pmc.ncbi.nlm.nih.gov/articles/PMC93577/
  locator: Figure 6, uptake after washing, and Results on rapid inactivation.
  summary: In 27038a npi1 cells expressing FUR4 from p195gF, uracil uptake fell with
    a reported half-time of one minute. The cells were defective in permease internalization.
    Removing uracil after eight minutes allowed partial recovery. The assay traced
    uracil uptake after washing.
  snapshot_sha256: c7ff969983ad1c43979c09982b8fa7df2832bf29a9a002ceb4fb62f081109fbc
  support: supports
  accessed_at: '2026-12-30T19:49:46.894299Z'
- evidence_id: fur4-feedback-native
  kind: primary_source
  reference: PMID:10074071 https://pmc.ncbi.nlm.nih.gov/articles/PMC93577/
  locator: Results, final paragraph before Discussion, comparison with FL200 following
    Figure 6.
  summary: The authors report that cytosine rapidly inhibited the chromosomally encoded
    uracil permease in FL200. They could not demonstrate the same inhibition with
    uracil in that strain. They did not show the cytosine data. Figure 6 concerns
    a different strain and plasmid.
  snapshot_sha256: c7ff969983ad1c43979c09982b8fa7df2832bf29a9a002ceb4fb62f081109fbc
  support: supports
  accessed_at: '2026-12-30T19:49:46.894299Z'
- evidence_id: fur4-feedback-panel2
  kind: primary_source
  reference: PMID:23305501 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/86eb/3594327/810c57d9a25d/nihms434158f2.jpg
  locator: Figure 2A–B, ΔN60.
  summary: Panel A labels the microscopy treatment as 30 minutes. The label and caption
    for the uptake comparison give 20 minutes of peroxide treatment. The HPLC comparison
    tests accumulation after ten minutes with uracil. These are separate observations.
  snapshot_sha256: 9aaa7b9a804d55652ea691b6b9d25cc5f88be866a567a663bfaaedf8eeacfb3e
  support: context_only
  accessed_at: '2026-12-30T19:49:46.894299Z'
- evidence_id: fur4-feedback-panel3
  kind: primary_source
  reference: PMID:23305501 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/86eb/3594327/3895f7fb76d4/nihms434158f3.jpg
  locator: Figure 3C–E, scheme, micrographs and binned reporter distributions.
  summary: Panel C depicts interconversion. Panel E shows the distribution of internal
    fluorescence fractions. The values of 0.42 and 0.86 reported in the text describe
    selected wild-type examples in D. They are not means of the 50 cells in each condition.
  snapshot_sha256: 713188fc35003c5b52a659c34b362ad997f905e4e8dc80584772599e9844d49a
  support: context_only
  accessed_at: '2026-12-30T19:49:46.894299Z'
- evidence_id: fur4-feedback-seron1
  kind: primary_source
  reference: PMID:10074071 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/fff7/93577/4edffa34e09e/jb0691330001.jpg
  locator: Figure 1, lanes 8–13.
  summary: The control, uracil and cytosine lanes for multicopy wild-type FUR4 are
    8, 9 and 10. The K272E comparison uses lanes 11, 12 and 13. The three K272E bands
    remain prominent.
  snapshot_sha256: 248053fd63617514f703943fb50a65b3fe5e80b45640e9a6fcc2881c8ab4d6fb
  support: context_only
  accessed_at: '2026-12-30T19:49:46.894299Z'
- evidence_id: fur4-feedback-seron2
  kind: primary_source
  reference: PMID:10074071 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/fff7/93577/88d680574967/jb0691330002.jpg
  locator: Figure 2A–B, normalized blots.
  summary: The FUR4 signal normalized to ACT1 in lanes 7 and 8 is near half the value
    in lane 6. The bars for lanes 11 and 12 are both near 100 percent in the centromeric
    comparison.
  snapshot_sha256: 6f20aa631246ec06505e87e94a42de74437b107f257f5cde9ab6ac89ec3b1016
  support: context_only
  accessed_at: '2026-12-30T19:49:46.894299Z'
- evidence_id: fur4-feedback-seron3
  kind: primary_source
  reference: PMID:10074071 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/fff7/93577/61e9015fd020/jb0691330003.jpg
  locator: Figure 3A–B, transcription shutoff.
  summary: The transcript falls in both treatments in panel A. The time axis ends
    at six minutes. Panel B tests a different promoter and shows increased signal
    at five and 30 minutes after glucose addition.
  snapshot_sha256: c77e1e29587536e371b9c1122c1da9bd79e0705bec237a6580683afa7f3adadb
  support: context_only
  accessed_at: '2026-12-30T19:49:46.894299Z'
- evidence_id: fur4-feedback-seron4
  kind: primary_source
  reference: PMID:10074071 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/fff7/93577/dfd39f7767f2/jb0691330004.jpg
  locator: Figure 4, matched exposures at 90 minutes.
  summary: The band is weaker in lane 3 than lane 2 and in lane 8 than lane 7. Lanes
    6–10 are the FUR1 deletion series. Loss of signal in this series does not require
    uracil conversion by Fur1.
  snapshot_sha256: 28b69299f3365f5ffcd2052a3254504be6a018d48d813a0139f309e4cc0de1b5
  support: context_only
  accessed_at: '2026-12-30T19:49:46.894299Z'
- evidence_id: fur4-feedback-seron6
  kind: primary_source
  reference: PMID:10074071 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/fff7/93577/9481f9b3a67b/jb0691330006.jpg
  locator: Figure 6, activity after uracil exposure and washout.
  summary: The open squares rise from about one quarter of initial uptake activity
    to about two thirds. The chromosomal cytosine comparison is absent from this plot.
  snapshot_sha256: a83f32009103e65f5ff35543a9de4999c0f1db272819931ec0d8ac8c28d3ee03
  support: context_only
  accessed_at: '2026-12-30T19:49:46.894299Z'
- evidence_id: blondel-fui
  kind: primary_source
  reference: PMID:14657252 https://pmc.ncbi.nlm.nih.gov/articles/PMC329401/
  locator: PMC329401, Materials and Methods, plasmid construction and Table 1.
  summary: The authors tagged the C terminus of Fui1 with GFP(S65T), checked chromosomal
    integration by PCR and moved the fusion to pFL38 under GAL10 control. Table 1
    lists MOB52 as the end3 deletion strain.
  accessed_at: '2026-12-31T01:12:59.942454Z'
  snapshot_sha256: fc9bfccfb937ebb442e79791f4e4e378445ad28ab277c170dc794a7afdf8e67e
  support: supports
- evidence_id: blondel-stop
  kind: primary_source
  reference: PMID:14657252 https://pmc.ncbi.nlm.nih.gov/articles/PMC329401/
  locator: PMC329401, Figure 2A legend and Results on the FUI1 permease.
  summary: The authors first produced Fui1-GFP on galactose. They then added glucose
    to repress expression and uridine at the same time. They compared wild type and
    end3Δ after two hours. This panel lacks a glucose-only comparison.
  accessed_at: '2026-12-31T01:12:59.942454Z'
  snapshot_sha256: fc9bfccfb937ebb442e79791f4e4e378445ad28ab277c170dc794a7afdf8e67e
  support: supports
- evidence_id: blondel-surface
  kind: primary_source
  reference: DOI:10.1091/mbc.E03-04-0202 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/2602/329401/cbf1edc361e4/zmk0020425290002.jpg
  locator: PMC329401, Figure 2A, GFP and differential interference contrast images
    at 0 and 2 h.
  summary: Both strains show fluorescent cell outlines at the start. At two hours
    the wild-type cells show bright internal patches in place of the outlines. The
    end3 deletion cells retain the outlines.
  accessed_at: '2026-12-31T01:12:59.942454Z'
  snapshot_sha256: f32134a944863cc3a7dba23705100c47db052e8451288128426e0faf59bad708
  support: supports
- evidence_id: blondel-pulse
  kind: primary_source
  reference: PMID:14657252 https://pmc.ncbi.nlm.nih.gov/articles/PMC329401/
  locator: PMC329401, Figure 2B legend and Results on the FUI1 permease.
  summary: In a separate experiment the authors induced Fui1-GFP for two hours in
    end3Δ cells with or without uridine. They compared the GFP signal with CMAC staining
    of vacuoles. The mutation impairs internalization from the surface.
  accessed_at: '2026-12-31T01:12:59.942454Z'
  snapshot_sha256: fc9bfccfb937ebb442e79791f4e4e378445ad28ab277c170dc794a7afdf8e67e
  support: supports
- evidence_id: blondel-distribution
  kind: primary_source
  reference: DOI:10.1091/mbc.E03-04-0202 https://cdn.ncbi.nlm.nih.gov/pmc/blobs/2602/329401/cbf1edc361e4/zmk0020425290002.jpg
  locator: PMC329401, Figure 2B, GFP and CMAC columns, −urd and +urd rows.
  summary: Without added uridine the outlines of the cells dominate the GFP image.
    With uridine, both outlines and internal signals are visible. The internal signals
    coincide with vacuoles in the paired CMAC image. The figure gives no fraction
    of the protein in each compartment.
  accessed_at: '2026-12-31T01:12:59.942454Z'
  snapshot_sha256: f32134a944863cc3a7dba23705100c47db052e8451288128426e0faf59bad708
  support: supports
- evidence_id: blondel-fur
  kind: primary_source
  reference: PMID:14657252 https://pmc.ncbi.nlm.nih.gov/articles/PMC329401/
  locator: PMC329401, Materials and Methods, pFL38GalFUR4-GFP and Figure 1A–C legends.
  summary: The GAL10 construct encodes a C-terminal GFP fusion to Fur4. The authors
    shut off synthesis with glucose in panel A. In panels B and C they induced synthesis
    in end3Δ cells for two hours with or without uracil.
  accessed_at: '2026-12-31T01:12:59.942454Z'
  snapshot_sha256: fc9bfccfb937ebb442e79791f4e4e378445ad28ab277c170dc794a7afdf8e67e
  support: supports
- evidence_id: blondel-furstop
  kind: primary_source
  reference: PMID:14657252 https://pmc.ncbi.nlm.nih.gov/articles/PMC329401/
  locator: PMC329401, Figure 1A and corresponding Results on newly synthesized uracil
    permease.
  summary: After glucose and uracil addition, wild-type cells lost surface fluorescence
    over two hours. The end3 deletion cells retained it. Both strains showed surface
    fluorescence before the additions.
  accessed_at: '2026-12-31T01:12:59.942454Z'
  snapshot_sha256: fc9bfccfb937ebb442e79791f4e4e378445ad28ab277c170dc794a7afdf8e67e
  support: supports
- evidence_id: blondel-furpulse
  kind: primary_source
  reference: PMID:14657252 https://pmc.ncbi.nlm.nih.gov/articles/PMC329401/
  locator: PMC329401, Figure 1B, end3Δ and pep12Δ, and accompanying Results.
  summary: With uracil present during synthesis, end3Δ cells showed vacuolar fluorescence
    as well as surface signal. In pep12Δ cells the authors observed internal puncta
    instead of vacuolar staining. They interpreted this as a role for the endosomal
    sorting pathway.
  accessed_at: '2026-12-31T01:12:59.942454Z'
  snapshot_sha256: fc9bfccfb937ebb442e79791f4e4e378445ad28ab277c170dc794a7afdf8e67e
  support: supports
- evidence_id: blondel-blot
  kind: primary_source
  reference: PMID:14657252 https://pmc.ncbi.nlm.nih.gov/articles/PMC329401/
  locator: PMC329401, Figure 1C and Results on sucrose gradient fractionation.
  summary: With or without uracil, the high-density fraction contained Fur4-GFP and
    the plasma membrane marker Pma1. Uracil increased the low-density signal for free
    GFP. The authors estimated that about 30–40% of Fur4 took the early route to degradation.
  accessed_at: '2026-12-31T01:12:59.942454Z'
  snapshot_sha256: fc9bfccfb937ebb442e79791f4e4e378445ad28ab277c170dc794a7afdf8e67e
  support: supports
- evidence_id: blondel-activity
  kind: primary_source
  reference: PMID:14657252 https://pmc.ncbi.nlm.nih.gov/articles/PMC329401/
  locator: PMC329401, Results following Figure 1C, comparison of uptake after two
    hours of synthesis.
  summary: The authors estimated 40–50% lower uracil uptake in end3Δ cells exposed
    to uracil during Fur4-GFP synthesis. They caution that prior uracil exposure compromises
    this assay even after washing. Uptake cannot by itself quantify the surface pool.
  accessed_at: '2026-12-31T01:12:59.942454Z'
  snapshot_sha256: fc9bfccfb937ebb442e79791f4e4e378445ad28ab277c170dc794a7afdf8e67e
  support: context_only
- evidence_id: blondel-variant
  kind: primary_source
  reference: PMID:14657252 https://pmc.ncbi.nlm.nih.gov/articles/PMC329401/
  locator: PMC329401, Materials and Methods, Fur4 variants, and Figure 5B legend.
  summary: The SA reporter has alanine at positions 42, 43, 45, 55 and 56 in place
    of serine. The authors compared it with the same reporter bearing K272E. Wild-type
    cells also carried Yep46FUR4 to supply active permease separately.
  accessed_at: '2026-12-31T01:12:59.942454Z'
  snapshot_sha256: fc9bfccfb937ebb442e79791f4e4e378445ad28ab277c170dc794a7afdf8e67e
  support: context_only
- evidence_id: blondel-sorting
  kind: primary_source
  reference: PMID:14657252 https://pmc.ncbi.nlm.nih.gov/articles/PMC329401/
  locator: PMC329401, Figure 5B, Fur4SA,272 and Fur4SA, and corresponding Results.
  summary: With uracil present, adding K272E to the SA reporter greatly reduced the
    vacuolar GFP signal. CMAC still marked the vacuoles. The authors proposed that
    uracil binding triggers sorting. The experiment followed reporter distribution
    without measuring binding.
  accessed_at: '2026-12-31T01:12:59.942454Z'
  snapshot_sha256: fc9bfccfb937ebb442e79791f4e4e378445ad28ab277c170dc794a7afdf8e67e
  support: supports
- evidence_id: recycling-gdp
  kind: database
  reference: RHEA:27687 https://www.rhea-db.org/rhea/27687
  locator: Rhea 142 RDF, 27687, substrates 27686_L, contains1 Participant_27686_compound_4973,
    compound Compound_4973, accession CHEBI:58189.
  summary: Rhea assigns one molecule of GDP (CHEBI:58189) as a substrate in the forward
    reaction that transfers a phosphate from ATP to GDP.
  accessed_at: '2026-12-31T07:14:56.560578Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: recycling-atp
  kind: database
  reference: RHEA:27687 https://www.rhea-db.org/rhea/27687
  locator: Rhea 142 RDF, 27687, substrates 27686_L, contains1 Participant_27686_compound_6372,
    compound Compound_6372, accession CHEBI:30616.
  summary: Rhea assigns one molecule of ATP (CHEBI:30616) as a substrate in the forward
    reaction that transfers a phosphate from ATP to GDP.
  accessed_at: '2026-12-31T07:14:56.560578Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: recycling-gtp
  kind: database
  reference: RHEA:27687 https://www.rhea-db.org/rhea/27687
  locator: Rhea 142 RDF, 27687, products 27686_R, contains1 Participant_27686_compound_6355,
    compound Compound_6355, accession CHEBI:37565.
  summary: Rhea assigns one molecule of GTP (CHEBI:37565) as a product in the forward
    reaction that transfers a phosphate from ATP to GDP.
  accessed_at: '2026-12-31T07:14:56.560578Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: recycling-adp
  kind: database
  reference: RHEA:27687 https://www.rhea-db.org/rhea/27687
  locator: Rhea 142 RDF, 27687, products 27686_R, contains1 Participant_27686_compound_2710,
    compound Compound_2710, accession CHEBI:456216.
  summary: Rhea assigns one molecule of ADP (CHEBI:456216) as a product in the forward
    reaction that transfers a phosphate from ATP to GDP.
  accessed_at: '2026-12-31T07:14:56.560578Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: recycling-model
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: Yeast-GEM v9.0.2, r_0800, reactants, products, geneProductAssociation and
    notes. Species s_0434, s_0739, s_0394 and s_0785.
  summary: The model assigns ATP plus GDP to ADP plus GTP to YKL067W alone, with confidence
    level 2. Each coefficient is one. All four species belong to compartment c.
  accessed_at: '2026-12-31T07:14:56.560578Z'
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: context_only
- evidence_id: recycling-pools
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: Yeast-GEM v9.0.2, r_0800 and r_4775. Compare the species compartments and
    gene product rules.
  summary: The second YKL067W reaction uses mitochondrial ATP, GDP, ADP and GTP (s_0437,
    s_0741, s_0397 and s_0786). Its GTP cannot supply a cytosolic reaction in the
    model without a separate exchange step.
  accessed_at: '2026-12-31T07:14:56.560578Z'
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: context_only
- evidence_id: recycling-protein
  kind: authority
  reference: UniProtKB:P36010 https://rest.uniprot.org/uniprotkb/P36010.json
  locator: 'Reviewed P36010, #/genes/0, #/uniProtKBCrossReferences/22 and #/comments/2/reaction.'
  summary: YNK1 at YKL067W corresponds to SGD S000001550. The entry assigns ATP as
    donor for the class of ribonucleoside diphosphates in Rhea 18113. This assignment
    includes no rate for GDP.
  accessed_at: '2026-12-31T07:14:56.560578Z'
  snapshot_sha256: 3b6bee2bcdd6d60f83dbd1dc9ebc869e4a2d3768ff760e9fccdc01dd90464733
  support: supports
- evidence_id: recycling-ranking
  kind: primary_source
  reference: PMID:1659321 https://pubmed.ncbi.nlm.nih.gov/1659321/
  locator: Jong and Ma, indexed abstract, separate rankings of diphosphate acceptors
    and triphosphate donors.
  summary: Purified yeast nucleoside diphosphate kinase accepted GDP and could use
    ATP as a donor. The abstract ranks acceptors and donors separately. It does not
    specify which donor the researchers paired with GDP.
  accessed_at: '2026-12-31T07:14:56.560578Z'
  snapshot_sha256: e5accf9de8e4efbca119104365c15b90a7964ce9bb09e64ff2aab260369a3a0a
  support: supports
- evidence_id: recycling-side1
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: Yeast-GEM v9.0.2, r_0315 and r_0800 compared with r_4747. Inspect s_0739,
    s_0785 and s_0794 on both sides.
  summary: Adding the two cytosolic reactions cancels one GDP and one GTP. The remaining
    inputs are cytidine and ATP. The products are CMP, ADP and one proton, exactly
    as in r_4747. The sum presupposes access to a guanine nucleotide pool.
  accessed_at: '2026-12-31T07:14:56.560578Z'
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: context_only
- evidence_id: recycling-side2
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: Yeast-GEM v9.0.2, r_1703, species s_0526, s_0434, s_0467 and s_0394. Compare
    r_0315 and r_4747.
  summary: The model assigns forward CMP phosphorylation with ATP to YKL024C at confidence
    level zero. With r_0315, this uses one GTP and one ATP per CDP. With r_4747, it
    uses two ATP per CDP.
  accessed_at: '2026-12-31T07:14:56.560578Z'
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: context_only
- evidence_id: recycling-gtpcmp
  kind: database
  reference: RHEA:79856 https://www.rhea-db.org/rhea/79856
  locator: Rhea 142 RDF, equation 79856, substrates 79855_L and products 79855_R.
  summary: One GTP and one CMP yield one GDP and one CDP. The equation places guanine
    nucleotide turnover at the second phosphorylation if the pathway starts with cytidine
    and ATP.
  accessed_at: '2026-12-31T07:14:56.560578Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: recycling-relay
  kind: database
  reference: RHEA:27687 https://www.rhea-db.org/rhea/27687
  locator: Rhea 142 RDF, 27687, substrates 27686_L and products 27686_R. Compare the
    GDP and GTP coefficients in 79856.
  summary: Adding this GDP phosphorylation to the GTP-dependent CMP reaction cancels
    one GDP and one GTP. CMP and ATP then give CDP and ADP overall. The sum describes
    a possible balance without establishing coupled turnover.
  accessed_at: '2026-12-31T07:14:56.560578Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: recycling-atpcy
  kind: database
  reference: RHEA:24674 https://www.rhea-db.org/rhea/24674
  locator: Rhea 142 RDF, 24674, equation and sides 24674_L and 24674_R, read from
    left to right.
  summary: Cytidine and ATP give CMP, ADP and one proton. Using GTP next to phosphorylate
    that CMP would leave the same products as using GTP first and ATP second.
  accessed_at: '2026-12-31T07:14:56.560578Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: recycling-carbon
  kind: primary_source
  reference: PMID:10501935 https://pubmed.ncbi.nlm.nih.gov/10501935/
  locator: Kurtz et al., p. 132, assay 3, and p. 135, Figure 7, cytidine lanes for
    IRC103-8C and IRC103-9C.
  summary: The authors added ATP to yeast extracts and followed cytidine labeled with
    carbon-14 at position 2. The label in CMP and CDP tracks the pyrimidine ring.
    It cannot identify the nucleotides that supplied the two phosphates.
  accessed_at: '2026-12-31T07:14:56.560578Z'
  snapshot_sha256: e150ed5d19b2e0dd759f1673a47be85bdea14049f133b41f72900c71491de65f
  support: supports
- evidence_id: recycling-cascade
  kind: primary_source
  reference: PMID:42177801 https://doi.org/10.1002/bit.70247
  locator: Methods §§2.2–2.3, activity assay and donor choice for the C series. Compare
    Table 1 and Figure S3a.
  summary: The coupled CMP assay used yeast Ura6 and bacterial acetate kinase with
    GTP and acetyl phosphate. The bacterial enzyme provides a separate route to regenerate
    GTP from GDP. This preparation does not test recycling by yeast Ynk1.
  accessed_at: '2026-12-31T07:14:56.560578Z'
  snapshot_sha256: 37ff1148b1299c0fa60084cf23d30215d86865bcf91e9fe8b833e67756ed94aa
  support: supports
- evidence_id: recycling-enzymes
  kind: primary_source
  reference: DOI:10.48436/75wtx-m8t21 https://researchdata.tuwien.ac.at/records/75wtx-m8t21
  locator: Reaction Metadata.csv, 240813_CMP_ScURA6Characterization_0.001mgmL, enzyme
    names, substrate and nucleotide concentrations.
  summary: The deposited CMP characterization lists ScURA6 and EcAcK. The combined
    ATP/GTP column gives a concentration without specifying the donor. The article
    identifies GTP for this series.
  accessed_at: '2026-12-31T07:14:56.560578Z'
  snapshot_sha256: e0051ef49a4040a945601a9aea0545067d6d569c46cff40fde9007ab27200c0b
  support: supports
- evidence_id: salvage-reporter-urk1
  kind: authority
  reference: Entrez:855746 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=gene&id=855746&rettype=xml
  locator: Gene 855746, Gene-track, BioSource, Gene-ref, SGD and UniProtKB/Swiss-Prot
    Dbtags and nested RefSeq Gene-commentary accessions and versions.
  summary: The S288C gene URK1 at YNR012W links to SGD S000005295 and UniProtKB P27515.
    The transcript NM_001183189.1 specifies NP_014409.1.
  accessed_at: '2026-12-31T09:41:02.503418Z'
  snapshot_sha256: 2bd7f1e299e4d680ea91d4f171183363d926d3b0bb109ab7bd94042b7110e127
  support: supports
- evidence_id: salvage-reporter-urk1ref
  kind: authority
  reference: UniProtKB:P27515 https://rest.uniprot.org/uniprotkb/P27515.json
  locator: P27515, genes[0], organism, sequence and cross-references 5, 19 and 22
    in the reviewed entry.
  summary: The 501-residue S288C product of YNR012W links to GeneID 855746, SGD S000005295
    and the RefSeq pair NM_001183189.1 and NP_014409.1. The length refers to the reference
    protein.
  accessed_at: '2026-12-31T09:41:02.503418Z'
  snapshot_sha256: 6d9301a9c1bee40bfab821511904f4549a85555db6dc09f29433cd006f38df2e
  support: supports
- evidence_id: salvage-reporter-das2
  kind: authority
  reference: Entrez:851583 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=gene&id=851583&rettype=xml
  locator: Gene 851583, Gene-track, BioSource, Gene-ref, SGD and UniProtKB/Swiss-Prot
    Dbtags and nested RefSeq Gene-commentary accessions and versions.
  summary: The S288C gene DAS2 at YDR020C links to SGD S000002427 and UniProtKB Q12084.
    The transcript NM_001180328.3 specifies NP_010303.3.
  accessed_at: '2026-12-31T09:41:02.503418Z'
  snapshot_sha256: 4a7d9abe763cd86346bd01eae871eb9178dd9f509820708a16821071cb4d0717
  support: supports
- evidence_id: salvage-reporter-das2ref
  kind: authority
  reference: UniProtKB:Q12084 https://rest.uniprot.org/uniprotkb/Q12084.json
  locator: Q12084, genes[0], organism, sequence and cross-references 6, 18 and 21
    in the reviewed entry.
  summary: The 232-residue S288C product of YDR020C links to GeneID 851583, SGD S000002427
    and the RefSeq pair NM_001180328.3 and NP_010303.3. The length refers to the reference
    protein.
  accessed_at: '2026-12-31T09:41:02.503418Z'
  snapshot_sha256: 078b8c1408fddce3b4c9db9629871df8e68b978414c7135226891314adfb0743
  support: supports
- evidence_id: salvage-reporter-fur1
  kind: authority
  reference: Entrez:856529 https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=gene&id=856529&rettype=xml
  locator: Gene 856529, Gene-track, BioSource, Gene-ref, SGD and UniProtKB/Swiss-Prot
    Dbtags and nested RefSeq Gene-commentary accessions and versions.
  summary: The S288C gene FUR1 at YHR128W links to SGD S000001170 and UniProtKB P18562.
    The transcript NM_001179258.1 specifies NP_011996.2.
  accessed_at: '2026-12-31T09:41:02.503418Z'
  snapshot_sha256: 8ebcb7ef4f9c8e5637a9666bfa9fda7c64dddfbdab46cb4a25858a2c3dc48eef
  support: supports
- evidence_id: salvage-reporter-fur1ref
  kind: authority
  reference: UniProtKB:P18562 https://rest.uniprot.org/uniprotkb/P18562.json
  locator: P18562, genes[0], organism, sequence and cross-references 7, 20 and 23
    in the reviewed entry.
  summary: The 216-residue S288C product of YHR128W links to GeneID 856529, SGD S000001170
    and the RefSeq pair NM_001179258.1 and NP_011996.2. The length refers to the reference
    protein.
  accessed_at: '2026-12-31T09:41:02.503418Z'
  snapshot_sha256: 231fbc0c9640ca9c381bf7afd0bef82fdbc6b50d7d6713ddb882a11350eac03b
  support: supports
- evidence_id: salvage-reporter-tag
  kind: primary_source
  reference: hdl:1807/105127 https://hdl.handle.net/1807/105127
  locator: Hanchard (2019), sections 2.1.4 and 3.7, pp. 30 and 81. Figures 17 and
    18, pp. 82 and 84.
  summary: The author placed a triple HA tag at the C terminus of each kinase in separate
    yeast strains. The plots compare immunoblot signal normalized to tubulin and expressed
    relative to wild type. These measurements concern steady-state abundance.
  accessed_at: '2026-12-31T09:41:02.503418Z'
  snapshot_sha256: cb8792ab1bd6e9d662b738bcbcdc1d4d4ea1ee86d9e1603b5e8fc90e09da1d73
  support: supports
- evidence_id: salvage-reporter-dasstrains
  kind: primary_source
  reference: hdl:1807/105127 https://hdl.handle.net/1807/105127
  locator: Table 2, p. 39, JH0410, JH0417 and JH0442. Compare Figure 17A and B, p.
    82.
  summary: The table lists Das2-3XHA alone and with deletion markers at the loci printed
    as urk and fur1. Figure 17A labels the former comparison urk1Δ. The strain list
    abbreviates the gene name in JH0417. The panels identify genotypes without giving
    strain numbers.
  accessed_at: '2026-12-31T09:41:02.503418Z'
  snapshot_sha256: cb8792ab1bd6e9d662b738bcbcdc1d4d4ea1ee86d9e1603b5e8fc90e09da1d73
  support: supports
- evidence_id: salvage-reporter-urkstrains
  kind: primary_source
  reference: hdl:1807/105127 https://hdl.handle.net/1807/105127
  locator: Table 2, p. 39, JH0409, JH0412, JH0423 and JH0420. Compare Figure 18, p.
    84.
  summary: The strain list distinguishes Urk1-3XHA alone, with a DAS2 deletion, with
    a FUR1 deletion and with a DAS2 point mutation. The deletion and point mutant
    correspond to separate lanes in Figure 18.
  accessed_at: '2026-12-31T09:41:02.503418Z'
  snapshot_sha256: cb8792ab1bd6e9d662b738bcbcdc1d4d4ea1ee86d9e1603b5e8fc90e09da1d73
  support: supports
- evidence_id: salvage-reporter-asym
  kind: primary_source
  reference: hdl:1807/105127 https://hdl.handle.net/1807/105127
  locator: Figure 17A, p. 82, wild type and urk1Δ. Figure 18, p. 84, wild type, das2Δ
    and the adjacent das2 kinase mutant.
  summary: The Das2 reporter fell to about 13% of wild type without URK1. The Urk1
    reporter remained near 90% without DAS2. The neighboring point mutant gave about
    60%. These approximate means come from separate plots. The point mutant cannot
    stand in for the deletion.
  accessed_at: '2026-12-31T09:41:02.503418Z'
  snapshot_sha256: cb8792ab1bd6e9d662b738bcbcdc1d4d4ea1ee86d9e1603b5e8fc90e09da1d73
  support: supports
- evidence_id: salvage-reporter-replicates
  kind: primary_source
  reference: hdl:1807/105127 https://hdl.handle.net/1807/105127
  locator: Section 3.7, p. 81, first paragraph, and Figure 17 caption, p. 82.
  summary: The text reports four replicate blots and less than 20% of the wild-type
    Das2 signal after URK1 deletion. The legend specifies three independent biological
    replicates. Both accounts support a large decrease. The number of samples behind
    the plotted mean remains uncertain.
  accessed_at: '2026-12-31T09:41:02.503418Z'
  snapshot_sha256: cb8792ab1bd6e9d662b738bcbcdc1d4d4ea1ee86d9e1603b5e8fc90e09da1d73
  support: supports
- evidence_id: salvage-reporter-fd
  kind: primary_source
  reference: hdl:1807/105127 https://hdl.handle.net/1807/105127
  locator: Figure 17B, p. 82, wild type and fur1Δ. Compare section 3.7, p. 81.
  summary: The fur1 deletion reduced the Das2 reporter. The mean in panel B is near
    half the control. The text gives 30% and cites panel C, while the displayed figure
    has panels A and B. The direction agrees across the plot and prose.
  accessed_at: '2026-12-31T09:41:02.503418Z'
  snapshot_sha256: cb8792ab1bd6e9d662b738bcbcdc1d4d4ea1ee86d9e1603b5e8fc90e09da1d73
  support: supports
- evidence_id: salvage-reporter-fu
  kind: primary_source
  reference: hdl:1807/105127 https://hdl.handle.net/1807/105127
  locator: Figure 18, p. 84, rightmost point and matched wild type. Compare section
    3.7, p. 83.
  summary: The Urk1 reporter in the fur1 deletion is near 40% of wild type in the
    plot. The text gives 60%. The neighboring mutant lanes refer to changes in URK1
    itself. I use only the direction of the FUR1 effect.
  accessed_at: '2026-12-31T09:41:02.503418Z'
  snapshot_sha256: cb8792ab1bd6e9d662b738bcbcdc1d4d4ea1ee86d9e1603b5e8fc90e09da1d73
  support: supports
- evidence_id: salvage-reporter-lysate
  kind: primary_source
  reference: hdl:1807/105127 https://hdl.handle.net/1807/105127
  locator: Figure 12A and C, pp. 68–69, wild type and three single deletions. Compare
    Figures 17 and 18.
  summary: With uridine and GTP, the das2 deletion retained roughly 12% of wild-type
    lysate activity. The urk1 and fur1 deletions each retained less than 5% by visual
    estimate. With uracil and PRPP, activity remained near wild type in the das2 and
    urk1 deletions and fell near baseline in the fur1 deletion.
  accessed_at: '2026-12-31T09:41:02.503418Z'
  snapshot_sha256: cb8792ab1bd6e9d662b738bcbcdc1d4d4ea1ee86d9e1603b5e8fc90e09da1d73
  support: supports
- evidence_id: salvage-reporter-bounds
  kind: primary_source
  reference: PMID:10501935 https://pubmed.ncbi.nlm.nih.gov/10501935/
  locator: Table 1, IRC103-8C and IRC103-9C. Enzyme assay methods and Figure 7, cytidine
    and uridine panels.
  summary: The extract study compared the urk1-1 allele with URK1 in segregants defective
    in three other salvage activities. ATP was supplied with either labeled nucleoside.
    These segregants are distinct from the reporter deletion strains. The gels do
    not quantify Das2.
  accessed_at: '2026-12-31T09:41:02.503418Z'
  snapshot_sha256: e150ed5d19b2e0dd759f1673a47be85bdea14049f133b41f72900c71491de65f
  support: supports
- evidence_id: salvage-reporter-sites
  kind: authority
  reference: UniProtKB:P27515 https://rest.uniprot.org/uniprotkb/P27515.json
  locator: Reviewed P27515, sequence positions 63 and 424 and binding site 63–70.
  summary: Both reference residues are glycine. The ATP site at 63–70 carries ECO:0000255.
    This sequence annotation cannot specify the donor used in a particular kinase
    assay or identify the lesion in urk1-1.
  accessed_at: '2026-12-31T09:41:02.503418Z'
  snapshot_sha256: 6d9301a9c1bee40bfab821511904f4549a85555db6dc09f29433cd006f38df2e
  support: supports
- evidence_id: salvage-reporter-dasrefsite
  kind: authority
  reference: UniProtKB:Q12084 https://rest.uniprot.org/uniprotkb/Q12084.json
  locator: Reviewed Q12084, sequence position 17 and binding site 17–24.
  summary: Residue 17 is glycine. The predicted ATP site starts there and carries
    ECO:0000255. A predicted site does not establish which donor the protein uses
    with cytidine.
  accessed_at: '2026-12-31T09:41:02.503418Z'
  snapshot_sha256: 078b8c1408fddce3b4c9db9629871df8e68b978414c7135226891314adfb0743
  support: supports
- evidence_id: salvage-reporter-caution
  kind: authority
  reference: UniProtKB:P18562 https://rest.uniprot.org/uniprotkb/P18562.json
  locator: P18562 sequence version 2, sequence caution for AAA34611.1.
  summary: The reviewed entry flags the older translation AAA34611.1 for an extended
    N terminus due to the initiation assignment. The 216-residue reference and the
    older 251-residue coding proposal use different starts.
  accessed_at: '2026-12-31T09:41:02.503418Z'
  snapshot_sha256: 231fbc0c9640ca9c381bf7afd0bef82fdbc6b50d7d6713ddb882a11350eac03b
  support: supports
- evidence_id: salvage-reporter-conditions
  kind: primary_source
  reference: PMID:37080200 https://europepmc.org/articles/PMC7615649
  locator: Figure 1C and STAR Methods, strain collection, quantification and differential
    protein abundance analysis.
  summary: The authors profiled a prototrophic yeast deletion collection. The filtered
    matrix covers 1,850 proteins. The analysis compares individual deletion samples
    with 388 controls and uses a Benjamini–Hochberg adjusted threshold of 0.01. Most
    deletions have one sample.
  accessed_at: '2026-12-31T09:41:02.503418Z'
  snapshot_sha256: f5655fcadecdd2a5389397f914301370befc27c806f418fada7c2f4ef7f23fdc
  support: supports
- evidence_id: salvage-reporter-furint
  kind: primary_source
  reference: DOI:10.17632/w8jtmnszd9.2 https://data.mendeley.com/datasets/w8jtmnszd9/2
  locator: yeast5k_noimpute_wide.csv, P18562 row 307, one-based columns 139 and 2706.
    Match filenames to yeast5k_metadata.csv and compare the 388 HIS3 controls.
  summary: Fur1 relative intensities were 3514.24 for the DAS2 deletion and 3502.57
    for the URK1 deletion. The median for the control samples was 3489.70. Both observations
    were present before imputation. Each deletion has one sample.
  accessed_at: '2026-12-31T09:41:02.503418Z'
  snapshot_sha256: ad8bbfe8c04fe2111c419fca44badb37d865a5212368402f1697d5c1a3de3461
  support: supports
- evidence_id: salvage-reporter-furstats
  kind: primary_source
  reference: DOI:10.17632/w8jtmnszd9.2 https://data.mendeley.com/datasets/w8jtmnszd9/2
  locator: yeast5k_dataset_long.csv, rows keyed by 1369306 and 6898956. Compare yeast5k_stat_DE.csv
    row 307, columns 740 and 3729, and yeast5k_stat_DE_bySTRAIN.csv row 307, columns
    83 and 2258.
  summary: The P18562 fold changes were 1.007 for YDR020C and 1.004 for YNR012W. Both
    adjusted probabilities exceeded 0.99 in the strain and gene tables. Neither result
    establishes equivalence. The filtered matrices lack P27515 and Q12084 rows, so
    they cannot verify the tagged kinase measurements.
  accessed_at: '2026-12-31T09:41:02.503418Z'
  snapshot_sha256: ad8bbfe8c04fe2111c419fca44badb37d865a5212368402f1697d5c1a3de3461
  support: supports
- evidence_id: ynk1-gdp-cam
  kind: database
  reference: gomodel:YeastPathways_YEAST-RNT-SALV https://current.geneontology.org/products/json/noctua-models-json.tgz
  locator: GO-CAM facts 6, 32, 38, 43 and 46, indexed from zero. Compare individual
    38 and the types of the four chemical individuals.
  summary: RXN-11832 takes CMP and ATP and yields CDP and ADP in the displayed direction.
    The controller links to YKL024C. The import assigns no role to GDP or GTP in this
    reaction.
  accessed_at: '2026-12-31T13:47:55.713888Z'
  snapshot_sha256: a68c94e10d046c1047f9d8056f5f0bcbb8551f93c88980daf59173db036b46ab
  support: supports
- evidence_id: ynk1-gdp-net
  kind: database
  reference: RHEA:11600 https://www.rhea-db.org/rhea/11600
  locator: Rhea 142 RDF, 11601, sides 11600_L and 11600_R. Follow each contains1 link
    to the compound accession.
  summary: One CMP and one ATP yield one CDP and one ADP. The forward equation specifies
    the products but contains no intermediate or enzyme.
  accessed_at: '2026-12-31T13:47:55.713888Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: ynk1-gdp-gdp
  kind: database
  reference: RHEA:27687 https://www.rhea-db.org/rhea/27687
  locator: Rhea 142 RDF, 27687, substrates 27686_L and products 27686_R. Compare the
    four contains1 links and compound accessions.
  summary: One GDP (CHEBI:58189) accepts phosphate from ATP (CHEBI:30616) to form
    GTP (CHEBI:37565) and ADP (CHEBI:456216). This equation alone does not specify
    the source of GDP.
  accessed_at: '2026-12-31T13:47:55.713888Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: ynk1-gdp-cmp
  kind: database
  reference: RHEA:79856 https://www.rhea-db.org/rhea/79856
  locator: Rhea 142 RDF, 79856, substrates 79855_L and products 79855_R. Compare the
    four contains1 links with Rhea 27687 and 11601.
  summary: One GTP and one CMP yield one CDP and one GDP. Adding Rhea 27687 cancels
    one GTP and one GDP and gives the forward equation of Rhea 11600. The cancellation
    requires a shared guanine nucleotide pool.
  accessed_at: '2026-12-31T13:47:55.713888Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: ynk1-gdp-model
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: Yeast-GEM v9.0.2, r_1703 and r_0800, geneProductAssociation and notes.
    Compare s_0739 and s_0785 with s_0741 and s_0786 in r_4775.
  summary: The model gives confidence levels 0 and 2 to the YKL024C reaction with
    ATP and CMP and the YKL067W reaction with ATP and GDP, respectively. The mitochondrial
    equation uses different GDP and GTP pools. These rows do not assign Ynk1 to a
    coupled reaction with Ura6.
  accessed_at: '2026-12-31T13:47:55.713888Z'
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: supports
- evidence_id: ynk1-gdp-active
  kind: database
  reference: UniProtKB:P36010 https://rest.uniprot.org/uniprotkb/P36010.json
  locator: '#/genes/0, #/sequence/value residue 119, #/features/1 and #/uniProtKBCrossReferences/22.'
  summary: P36010 is the 153-residue YNK1 product of YKL067W. His119 matches the proposed
    active site. The phosphohistidine annotation carries ECO:0000250 and cites P22392
    by similarity. It is not an analysis of a modified yeast peptide.
  accessed_at: '2026-12-31T13:47:55.713888Z'
  snapshot_sha256: 3b6bee2bcdd6d60f83dbd1dc9ebc869e4a2d3768ff760e9fccdc01dd90464733
  support: context_only
- evidence_id: ynk1-gdp-wt
  kind: primary_source
  reference: PMID:12472466 https://portlandpress.com/biochemj/article-pdf/370/3/805/711222/bj3700805.pdf
  locator: Amutha and Pain, pp. 806–807, recombinant Ynk1p purification, Results and
    Figure 1A–B.
  summary: Both proteins were produced in bacteria with a C-terminal His₆ tag. Wild-type
    Ynk1 took up label from the terminal phosphate of ATP at 50 ng of protein. H119G
    showed no detectable labeling at 1 µg. Neither lane directly identifies the modified
    residue.
  accessed_at: '2026-12-31T13:47:55.713888Z'
  snapshot_sha256: 8b1bdd9dd77763a70d26f7012868f31cee55de82e7627a6ded54ec8496d43038
  support: supports
- evidence_id: ynk1-gdp-discharge
  kind: primary_source
  reference: PMID:12472466 https://portlandpress.com/biochemj/article-pdf/370/3/805/711222/bj3700805.pdf
  locator: Transphosphorylation assay, Figure 1C legend and accompanying Results on
    pp. 806–807.
  summary: After labeling Ynk1 with ATP, the authors removed excess ATP by dialysis.
    With 1 mM MgCl₂, 1 mM GDP removed label from the protein within five minutes.
    The same concentration of AMP did not. The gel followed the labeled protein.
  accessed_at: '2026-12-31T13:47:55.713888Z'
  snapshot_sha256: 8b1bdd9dd77763a70d26f7012868f31cee55de82e7627a6ded54ec8496d43038
  support: supports
- evidence_id: ynk1-gdp-limit
  kind: primary_source
  reference: PMID:12472466 https://portlandpress.com/biochemj/article-pdf/370/3/805/711222/bj3700805.pdf
  locator: Results on recombinant activity, second criterion, and Figure 1C. Compare
    the assay in Figure 1D.
  summary: The authors attribute the loss of label to triphosphate formation. The
    reported metal dependence has no accompanying data. Figure 1C does not resolve
    free GTP. The spectrophotometric assay in Figure 1D used ATP and dTDP, not GDP.
  accessed_at: '2026-12-31T13:47:55.713888Z'
  snapshot_sha256: 8b1bdd9dd77763a70d26f7012868f31cee55de82e7627a6ded54ec8496d43038
  support: context_only
- evidence_id: ynk1-gdp-old
  kind: primary_source
  reference: PMID:5806496 https://doi.org/10.1111/j.1432-1033.1969.tb00630.x
  locator: Edlund et al., pp. 454–455, alkaline hydrolysate, ion exchange and Figure
    5.
  summary: After ATP labeling of a baker’s yeast kinase fraction, 1-phosphohistidine
    accounted for 42.9% of radioactivity in the hydrolysate. The analysis identifies
    the modified amino acid without giving its position in Ynk1.
  accessed_at: '2026-12-31T13:47:55.713888Z'
  snapshot_sha256: 69d56f1d9e85512418f23e56b22fe6edf282eefa1c59e9d2277d4100197d620f
  support: context_only
- evidence_id: ynk1-gdp-src
  kind: primary_source
  reference: PMID:42177801 https://doi.org/10.1002/bit.70247
  locator: Methods, enzyme sources and activity assays. Compare ScURA6 with EcAcK
    and the substrates of each individual assay.
  summary: The authors assigned P15700 to yeast Ura6 and P0A644 to E. coli acetate
    kinase. They tested acetate kinase on CDP and GDP without the upstream kinases.
    For CDP the text specifies 0.005 mg/mL of acetate kinase.
  accessed_at: '2026-12-31T13:47:55.713888Z'
  snapshot_sha256: 37ff1148b1299c0fa60084cf23d30215d86865bcf91e9fe8b833e67756ed94aa
  support: supports
- evidence_id: ynk1-gdp-tag
  kind: primary_source
  reference: DOI:10.1002/bit.70247 https://pmc-oa-opendata.s3.amazonaws.com/PMC13397275.1/BIT-123-2180-s002.pdf
  locator: p. 24, ScURA6 translation. Compare the sequence after the six histidines
    with UniProtKB P15700.
  summary: The sequence following the six histidines matches the complete 204-residue
    P15700 sequence. The extra residues precede the yeast enzyme. This identifies
    the recombinant protein without establishing its native activity.
  accessed_at: '2026-12-31T13:47:55.713888Z'
  snapshot_sha256: 98ff248ad32139d98d46efe5d4fb5fc32c7afb239c265677bf421ab914707ddb
  support: supports
- evidence_id: ynk1-gdp-mixed
  kind: primary_source
  reference: DOI:10.1002/bit.70247 https://pmc-oa-opendata.s3.amazonaws.com/PMC13397275.1/BIT-123-2180-s002.pdf
  locator: Figure S3a, p. 9, plotted CTP and caption. Compare panel b with UMP.
  summary: Ura6 and bacterial acetate kinase received 10 mM CMP, 0.5 mM GTP and 40
    mM acetyl phosphate. The CTP signal reached about 6.9 mM after 20 minutes. The
    paired UMP experiment used ATP. Neither comparison used yeast Ynk1.
  accessed_at: '2026-12-31T13:47:55.713888Z'
  snapshot_sha256: 98ff248ad32139d98d46efe5d4fb5fc32c7afb239c265677bf421ab914707ddb
  support: supports
- evidence_id: ynk1-gdp-graph
  kind: primary_source
  reference: DOI:10.1002/bit.70247 https://pmc-oa-opendata.s3.amazonaws.com/PMC13397275.1/BIT-123-2180-s002.pdf
  locator: Figure S4a and d, p. 10, ordinate at 20 min and caption. Compare Figure
    S3a, p. 9.
  summary: For acetate kinase acting on CDP the CTP point lies just under 4 mM at
    20 minutes. With GDP the GTP point exceeds 9 mM. The caption gives pH 8.0 and
    15 mM acetyl phosphate. The two panels specify different enzyme activities.
  accessed_at: '2026-12-31T13:47:55.713888Z'
  snapshot_sha256: 98ff248ad32139d98d46efe5d4fb5fc32c7afb239c265677bf421ab914707ddb
  support: supports
- evidence_id: ynk1-gdp-doses
  kind: primary_source
  reference: DOI:10.48436/75wtx-m8t21 https://researchdata.tuwien.ac.at/records/75wtx-m8t21
  locator: Reaction Metadata.csv, lines 8, 11 and 14. Compare enzyme_concentration,
    AcP_concentration_mM and pH with the Methods and Figure S4.
  summary: The deposit lists pH 8.5 and 40 mM acetyl phosphate for all three assays.
    Its CDP row gives 0.001 mg/mL acetate kinase. The article gives five times this
    concentration. The deposit and Figure S4 cannot be assumed to describe identical
    conditions.
  accessed_at: '2026-12-31T13:47:55.713888Z'
  snapshot_sha256: e0051ef49a4040a945601a9aea0545067d6d569c46cff40fde9007ab27200c0b
  support: supports
- evidence_id: ynk1-gdp-ratios
  kind: primary_source
  reference: DOI:10.48436/75wtx-m8t21 https://researchdata.tuwien.ac.at/records/75wtx-m8t21
  locator: RepositoryData Readme.md, Data collection and generation, peak integration
    and calculations 4 and 5.
  summary: The authors divided each assigned peak area by the total assigned area
    and multiplied the fraction by the substrate loading. The resulting concentration
    sum is constrained by the calculation. It does not independently measure nucleotide
    recovery.
  accessed_at: '2026-12-31T13:47:55.713888Z'
  snapshot_sha256: 61a3a3e89870805541d4a61b3e47f1735a03964d33be311e214e044586de7236
  support: context_only
- evidence_id: ynk1-gdp-depgdp
  kind: primary_source
  reference: DOI:10.48436/75wtx-m8t21 https://researchdata.tuwien.ac.at/records/75wtx-m8t21
  locator: Enzyme_Characterization_Compiled_Timecourse_Report.csv, lines 100–108.
    Compare Enzyme_Characterization_Timecourse_Data.csv, lines 210–223. Both files
    use 240819_GDP_EcAcKCharacterization.
  summary: In the acetate kinase series started with GDP, the estimated GTP concentration
    rose from 0.4 to 9.3 mM at 20 minutes and 9.8 mM at 60 minutes. The separate CMP
    assay did not track either guanine nucleotide.
  accessed_at: '2026-12-31T13:47:55.713888Z'
  snapshot_sha256: 2fbb988fd63eba7e14c3ce5428525b4c6931c8b2c93abda85466534e957e84e7
  support: supports
- evidence_id: ynk1-gdp-depcdp
  kind: primary_source
  reference: DOI:10.48436/75wtx-m8t21 https://researchdata.tuwien.ac.at/records/75wtx-m8t21
  locator: Enzyme_Characterization_Compiled_Timecourse_Report.csv, lines 130–138.
    Compare Enzyme_Characterization_Timecourse_Data.csv, lines 252–265, 240820_CDP_EcAcKCharacterization.
  summary: In the CDP series the CTP estimates at 0, 2, 5, 20 and 60 minutes were
    1.0, 7.8, 6.0, 7.2 and 8.9 mM. The initial rise and decline differ from the plotted
    series in Figure S4a. Neither series measures the rate of Ura6.
  accessed_at: '2026-12-31T13:47:55.713888Z'
  snapshot_sha256: 2fbb988fd63eba7e14c3ce5428525b4c6931c8b2c93abda85466534e957e84e7
  support: supports
- evidence_id: ynk1-gdp-depcmp
  kind: primary_source
  reference: DOI:10.48436/75wtx-m8t21 https://researchdata.tuwien.ac.at/records/75wtx-m8t21
  locator: Enzyme_Characterization_Compiled_Timecourse_Report.csv, lines 74–80. Compare
    Enzyme_Characterization_Timecourse_Data.csv, lines 159–173, 240813_CMP_ScURA6Characterization.
  summary: With CMP, the CTP estimates rose from 0.1 to 6.9 mM in 20 minutes. The
    compiled file marks CDP as undetected at all five times. The long table has blank
    CDP values. The three reported analytes were CMP, CDP and CTP.
  accessed_at: '2026-12-31T13:47:55.713888Z'
  snapshot_sha256: 2fbb988fd63eba7e14c3ce5428525b4c6931c8b2c93abda85466534e957e84e7
  support: supports
- evidence_id: ynk1-gdp-hist
  kind: primary_source
  reference: PMID:1333436 https://pubmed.ncbi.nlm.nih.gov/1333436/
  locator: Indexed abstract, concluding comparison of yeast uridylate kinase activity
    with CMP and GMP.
  summary: The authors reported CMP phosphorylation but did not name its paired donor
    in the abstract. This result cannot distinguish direct use of ATP from another
    route.
  accessed_at: '2026-12-31T13:47:55.713888Z'
  snapshot_sha256: 36f6a4f3a565ba81c4ccef60b9adddd0aef31528f1dea9e49b9e2722aeeeb097
  support: context_only
- evidence_id: ynk1-gdp-panel
  kind: primary_source
  reference: PMID:8391780 https://pubmed.ncbi.nlm.nih.gov/8391780/
  locator: Indexed abstract, acceptor series followed by donor comparison.
  summary: The authors listed active acceptors without mentioning CMP. They identified
    ATP and dATP as the best donors. These are separate comparisons and give no quantitative
    limit on phosphorylation of CMP by ATP.
  accessed_at: '2026-12-31T13:47:55.713888Z'
  snapshot_sha256: 045e0dc068670ba7b6f79ab07457752755f5fd30c69070fcc4a36176d2f4bb14
  support: context_only
- evidence_id: ynk1-gdp-tracer
  kind: primary_source
  reference: PMID:10501935 https://pubmed.ncbi.nlm.nih.gov/10501935/
  locator: Kurtz et al., pp. 132 and 135, assay 3 and Figure 7, cytidine lanes.
  summary: The yeast extract assay supplied ATP and followed labeled cytidine into
    CMP and CDP in the URK1 strain. The carbon tracer does not identify the phosphate
    donor that converted CMP to CDP.
  accessed_at: '2026-12-31T13:47:55.713888Z'
  snapshot_sha256: e150ed5d19b2e0dd759f1673a47be85bdea14049f133b41f72900c71491de65f
  support: supports
- evidence_id: ynk1-gdp-cdp
  kind: primary_source
  reference: PMID:39241966 https://doi.org/10.1016/j.jbiotec.2024.09.001
  locator: Sections 2.4 and 2.6, ScCDPK, and the authors’ scheme for the two cytidine
    nucleotide kinases.
  summary: The authors supplied CDP and ATP to recombinant yeast ScCDPK and quantified
    ATP and ADP. The upstream CMP kinase in the complete reaction was bacterial. These
    experiments do not trace CDP from Ura6 to Ynk1.
  accessed_at: '2026-12-31T13:47:55.713888Z'
  snapshot_sha256: 0c595ce1418e049422177c72b82c1632fe47a3b45440c2bd739f29fd1523213c
  support: supports
- evidence_id: ura6-udp-prep
  kind: primary_source
  reference: PMID:2172245 https://figures.semanticscholar.org/88804302c4ed8fa6ace2e58a63e3061909a6801f/3-Figure5-1.png
  locator: Printed pp. 19123–19125, Table I, Fig. 3, Fig. 5 caption and Discussion.
    Companion page-text SHA-256 09c964e3cc249ec2f6fbc3ae437b085b81a1fa20ef662961f0333f90097f6f53.
  summary: The authors purified SOC8 from G1906c carrying YEp352-SOC8. The final Superose
    12 fraction V gave similar native and denaturing mass estimates near 25 kDa. The
    Fig. 5 comparison used this fraction with labeled ATP. The authors adopt URA6
    for SOC8.
  accessed_at: '2026-12-31T16:29:51.825110Z'
  snapshot_sha256: 09c964e3cc249ec2f6fbc3ae437b085b81a1fa20ef662961f0333f90097f6f53
  support: supports
- evidence_id: ura6-udp-salvage
  kind: primary_source
  reference: PMID:10501935 https://pubmed.ncbi.nlm.nih.gov/10501935/
  locator: Kurtz et al. (1999), p. 135, Fig. 7, left-hand lanes and nucleotide labels.
  summary: Labeled uridine gave UMP and UDP spots in the URK1 extract at three and
    six minutes. The corresponding urk1-1 lanes lack the two product spots. A UMP
    marker is separate from the assay lanes.
  accessed_at: '2026-12-31T16:29:51.825110Z'
  snapshot_sha256: e150ed5d19b2e0dd759f1673a47be85bdea14049f133b41f72900c71491de65f
  support: supports
- evidence_id: ura6-udp-twice
  kind: database
  reference: RHEA:78332 https://www.rhea-db.org/rhea/78332
  locator: Rhea 142 RDF, 78332, sides 78331_L and 78331_R. Follow contains1 to compounds
    6435 and 2283 and contains2 to compound 2692.
  summary: UTP (CHEBI:46398) and UMP (CHEBI:57865) each enter once. The single product
    species UDP (CHEBI:58223) has coefficient two. One uridylate loses a phosphate
    and the other gains one.
  accessed_at: '2026-12-31T16:29:51.825110Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: ura6-udp-regen
  kind: database
  reference: RHEA:25098 https://www.rhea-db.org/rhea/25098
  locator: Rhea 142 RDF, forward direction 25099 of 25098. Follow contains1 on 25098_L
    to compounds 2692 and 6372 and on 25098_R to 6435 and 2710.
  summary: UDP (CHEBI:58223) and ATP (CHEBI:30616) give UTP (CHEBI:46398) and ADP
    (CHEBI:456216), with unit coefficients. The substrates specify ribonucleotides.
  accessed_at: '2026-12-31T16:29:51.825110Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: ura6-udp-balance
  kind: database
  reference: RHEA:24400 https://www.rhea-db.org/rhea/24400
  locator: Rhea 142 RDF, 24401, sides 24400_L and 24400_R. Compare directions 78332
    and 25099.
  summary: One ATP and one UMP yield one ADP and one UDP. Adding the two other equations
    cancels one UTP and one of the two UDP molecules, leaving the same balance. This
    comparison assumes the reactions share a pool.
  accessed_at: '2026-12-31T16:29:51.825110Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: ura6-udp-utp
  kind: primary_source
  reference: PMID:8391780 https://pubmed.ncbi.nlm.nih.gov/8391780/
  locator: Europe PMC record 8391780, abstract, SOC8 identity and phosphate acceptor
    and donor comparisons.
  summary: Purified yeast UMP kinase accepts UMP. The authors group UTP with CTP at
    10–14% activity and rank ATP and dATP highest. They give no separate percentage
    for UTP in the abstract.
  accessed_at: '2026-12-31T16:29:51.825110Z'
  snapshot_sha256: 045e0dc068670ba7b6f79ab07457752755f5fd30c69070fcc4a36176d2f4bb14
  support: supports
- evidence_id: ura6-udp-rank
  kind: primary_source
  reference: PMID:1659321 https://pubmed.ncbi.nlm.nih.gov/1659321/
  locator: Europe PMC record 1659321, abstract, purification, acceptor and donor rankings
    and kinetic measurements.
  summary: Purified yeast nucleoside diphosphate kinase accepted UDP less readily
    than CDP and more readily than dUDP. UTP ranked first in a separate donor series.
    The abstract identifies neither the gene nor the strain of the preparation.
  accessed_at: '2026-12-31T16:29:51.825110Z'
  snapshot_sha256: e5accf9de8e4efbca119104365c15b90a7964ce9bb09e64ff2aab260369a3a0a
  support: supports
- evidence_id: ura6-udp-acceptor
  kind: database
  reference: DOI:10.1016/0003-9861(91)90129-7 https://www.brenda-enzymes.org/literature.php?e=2.7.4.6&r=642651
  locator: BRENDA 642651, EC 2.7.4.6, Saccharomyces cerevisiae, Substrates and Products,
    ATP + UDP row.
  summary: The entry for Jong and Ma pairs ATP with UDP and gives ADP and UTP as products.
    This row specifies the pair for the same study as PMID:1659321.
  accessed_at: '2026-12-31T16:29:51.825110Z'
  snapshot_sha256: 0207a18d48e5ec0d9d132442179ab79572fda052f7a8b9912addd269678d6da8
  support: supports
- evidence_id: ura6-udp-km
  kind: database
  reference: DOI:10.1016/0003-9861(91)90129-7 https://www.brenda-enzymes.org/literature.php?e=2.7.4.6&r=642651
  locator: BRENDA 642651, KM Value table in mM, UDP and dUDP rows with ATP at 37 °C
    and pH 7.6.
  summary: The UDP row gives a Michaelis constant of 0.28 mM with ATP. The 0.50–0.54
    mM range belongs to dUDP. The table does not establish the concentration of either
    substrate in yeast.
  accessed_at: '2026-12-31T16:29:51.825110Z'
  snapshot_sha256: 0207a18d48e5ec0d9d132442179ab79572fda052f7a8b9912addd269678d6da8
  support: supports
- evidence_id: ura6-udp-gene
  kind: primary_source
  reference: PMID:8392963 https://pubmed.ncbi.nlm.nih.gov/8392963/
  locator: Europe PMC record 8392963, abstract, overexpression and disruption of YNK.
  summary: Increasing YNK expression raised diphosphate kinase activity. Cells with
    disrupted YNK retained about a tenth of wild-type activity. The abstract does
    not report a UDP-specific test.
  accessed_at: '2026-12-31T16:29:51.825110Z'
  snapshot_sha256: 982904c74efb3f4ccdcab75ac4607a2c917fd8948c3fb6a4b35864ccc8b8f276
  support: supports
- evidence_id: ura6-udp-ynk
  kind: database
  reference: UniProtKB:P36010 https://rest.uniprot.org/uniprotkb/P36010.json
  locator: Reviewed P36010, genes[0], SGD cross-reference, organism.taxonId and comments[2].reaction.
  summary: P36010 links S288C YNK1 at YKL067W to SGD S000001550. Rhea 18113 covers
    ATP and a ribonucleoside diphosphate. This class annotation alone cannot identify
    the protein in the UDP assay.
  accessed_at: '2026-12-31T16:29:51.825110Z'
  snapshot_sha256: 3b6bee2bcdd6d60f83dbd1dc9ebc869e4a2d3768ff760e9fccdc01dd90464733
  support: supports
- evidence_id: ura6-udp-model
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: Yeast-GEM 9.0.2 SBML, r_0811, reactants s_0434 and s_1538, products s_0394
    and s_1559, geneProductAssociation and confidence note.
  summary: The model assigns cytosolic ATP and UDP conversion to ADP and UTP to YKL067W
    alone. It marks the step irreversible with confidence level 2. This direction
    describes the model.
  accessed_at: '2026-12-31T16:29:51.825110Z'
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: supports
- evidence_id: ura6-udp-pools
  kind: database
  reference: DOI:10.5281/zenodo.14210050 https://raw.githubusercontent.com/SysBioChalmers/yeast-GEM/v9.0.2/model/yeast-GEM.xml
  locator: Yeast-GEM 9.0.2 SBML, r_1072 and r_1073, YKL024C rules and products. Compare
    r_0811, compartments c and n.
  summary: Both modeled UMP kinase reactions use ATP. The cytosolic reaction produces
    the UDP species s_1538 consumed by r_0811. The nuclear reaction produces s_1540.
    Neither equation uses UTP as the donor.
  accessed_at: '2026-12-31T16:29:51.825110Z'
  snapshot_sha256: 9fd2c572cace73c2ea835205617313554d1bf89f4ef077f49defbdfa219a4ad7
  support: supports
- evidence_id: ura6-udp-trace
  kind: primary_source
  reference: PMID:776213 https://europepmc.org/article/MED/776213
  locator: Europe PMC 776213, abstract, A364A and ts-187, pool sizes and precursor
    comparison.
  summary: UTP and CTP pools rose during inhibition of protein synthesis. Inhibition
    of nuclear RNA polymerases reduced conversion of uracil into these pools while
    sparing conversion of uridine. Pool sizes and precursor incorporation do not identify
    the UDP kinase.
  accessed_at: '2026-12-31T16:29:51.825110Z'
  snapshot_sha256: fb24f77152878d90f12b9c937088861a757e74c6a42170ea6097ece6b4d441b8
  support: context_only
- evidence_id: ura6-udp-methods
  kind: primary_source
  reference: PMID:42177801 https://doi.org/10.1002/bit.70247
  locator: Methods, enzyme characterization, standard mixtures and separate EcAcK
    assay. Compare the enzyme identities in Table 1.
  summary: The standard UMP assay uses ATP, yeast Ura6 and bacterial acetate kinase.
    The separate diphosphate assay omits the upstream kinases. Neither assay includes
    yeast Ynk1.
  accessed_at: '2026-12-31T16:29:51.825110Z'
  snapshot_sha256: 37ff1148b1299c0fa60084cf23d30215d86865bcf91e9fe8b833e67756ed94aa
  support: context_only
- evidence_id: ura6-udp-plot
  kind: primary_source
  reference: DOI:10.1002/bit.70247 https://pmc-oa-opendata.s3.amazonaws.com/PMC13397275.1/BIT-123-2180-s002.pdf
  locator: Supplement pp. 9–10, Figures S3b and S4b, blue triangles and legends.
  summary: The UMP reaction reaches about 6.5 mM UTP at 20 minutes. Bacterial acetate
    kinase with UDP reaches about 5.8 mM at 20 minutes and 8.3 mM at 60 minutes. Both
    captions give pH 8.0. The latter lists 15 mM acetyl phosphate.
  accessed_at: '2026-12-31T16:29:51.825110Z'
  snapshot_sha256: 98ff248ad32139d98d46efe5d4fb5fc32c7afb239c265677bf421ab914707ddb
  support: context_only
- evidence_id: ura6-udp-meta
  kind: primary_source
  reference: DOI:10.48436/75wtx-m8t21 https://researchdata.tuwien.ac.at/records/75wtx-m8t21
  locator: Reaction Metadata.csv, rows 9 and 12 including header, substrate, enzyme,
    acetyl phosphate and pH fields.
  summary: The UMP assay lists ScURA6 and EcAcK. The UDP assay lists EcAcK alone.
    Both rows specify 10 mM substrate, pH 8.5 and 40 mM acetyl phosphate. The pH in
    both rows and the acetyl phosphate value for UDP differ from the captions.
  accessed_at: '2026-12-31T16:29:51.825110Z'
  snapshot_sha256: e0051ef49a4040a945601a9aea0545067d6d569c46cff40fde9007ab27200c0b
  support: context_only
- evidence_id: ura6-udp-long
  kind: primary_source
  reference: DOI:10.48436/75wtx-m8t21 https://researchdata.tuwien.ac.at/records/75wtx-m8t21
  locator: Enzyme_Characterization_Timecourse_Data.csv, rows 210–237 including header.
    Compare concentrations in the two blocks by time and analyte class. SHA-256 aaa10260969660d8e9cd163dbba11f01bce40602e5ff81defd09fdf71eca292d.
  summary: The UDP and UTP block repeats all 14 concentrations from the preceding
    GDP and GTP block despite different peak ratios. At 60 minutes the UTP row pairs
    83.1% with 9.8 mM. The preceding GTP series ends at 98.4% and 9.8 mM.
  accessed_at: '2026-12-31T16:29:51.825110Z'
  snapshot_sha256: aaa10260969660d8e9cd163dbba11f01bce40602e5ff81defd09fdf71eca292d
  support: context_only
- evidence_id: ura6-udp-compiled
  kind: primary_source
  reference: DOI:10.48436/75wtx-m8t21 https://researchdata.tuwien.ac.at/records/75wtx-m8t21
  locator: Enzyme_Characterization_Compiled_Timecourse_Report.csv, rows 82–88 and
    110–118 including header. SHA-256 2fbb988fd63eba7e14c3ce5428525b4c6931c8b2c93abda85466534e957e84e7.
  summary: The compiled UDP assay gives 83.1% and 8.3 mM UTP at 60 minutes. The UMP
    assay shows no detectable UDP in five samples while UTP reaches 6.5 mM. The UDP
    control shows how the bacterial enzyme could consume the intermediate.
  accessed_at: '2026-12-31T16:29:51.825110Z'
  snapshot_sha256: 2fbb988fd63eba7e14c3ce5428525b4c6931c8b2c93abda85466534e957e84e7
  support: context_only
- evidence_id: ura6-udp-calc
  kind: primary_source
  reference: DOI:10.48436/75wtx-m8t21 https://researchdata.tuwien.ac.at/records/75wtx-m8t21
  locator: RepositoryData Readme.md, peak ratio and concentration formulas. SHA-256
    61a3a3e89870805541d4a61b3e47f1735a03964d33be311e214e044586de7236.
  summary: The authors multiply the fractional peak area by the initial substrate
    concentration. At 10 mM substrate the 83.1% peak gives 8.31 mM. This calculation
    agrees with the compiled report to rounding and does not measure recovery independently.
  accessed_at: '2026-12-31T16:29:51.825110Z'
  snapshot_sha256: 61a3a3e89870805541d4a61b3e47f1735a03964d33be311e214e044586de7236
  support: context_only
- evidence_id: salvage-pairs-screen
  kind: primary_source
  reference: PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/PMC13230783.1.xml
  locator: PMC13230783.1, Supplementary Data 16, row 1958, activation and DNA binding
    fusions, three screen flags and growth score. Workbook SHA-256 46d6c775c3203e5bf74c6f882438c3b976a5a1b5100ba60bcf7d43067a1e609c
  summary: The Das2 activation domain fusion and Urk1 DNA binding domain fusion appeared
    in the third of three screens. The manual growth score was 3.
  accessed_at: '2026-12-31T23:53:39.986650Z'
  snapshot_sha256: 4a70b54d208ad1c9d290b86f160f0bdec8fd361af6231e2e5588363d30295a7d
  support: supports
- evidence_id: salvage-pairs-retest
  kind: primary_source
  reference: DOI:10.1038/s41467-026-70942-x https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/41467_2026_70942_MOESM11_ESM.xlsx
  locator: Supplementary Data 10, rows 8988–8989, 9169, 9560 and 12979. Compare fusion
    IDs 937 and 10599 and the source datasets.
  summary: Both orientations of the Das2 and Urk1 two-hybrid pair scored positive.
    Five rows cover four source datasets. Repeated listings of the same orientation
    do not count as separate experiments.
  accessed_at: '2026-12-31T23:53:39.986650Z'
  snapshot_sha256: 252f4349d479ad3674a7266e9ec6c37f772f539f55f0ef4885f94e6f5d7d975c
  support: supports
- evidence_id: salvage-pairs-furtest
  kind: primary_source
  reference: DOI:10.1038/s41467-026-70942-x https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/41467_2026_70942_MOESM11_ESM.xlsx
  locator: Supplementary Data 10, row 8391, AD YHR128W (1444), DB YNR012W (10599),
    Ito-core.
  summary: The Fur1 activation domain fusion paired with the Urk1 DNA binding domain
    fusion scored negative in this retest. The result applies to the reported orientation.
  accessed_at: '2026-12-31T23:53:39.986650Z'
  snapshot_sha256: 252f4349d479ad3674a7266e9ec6c37f772f539f55f0ef4885f94e6f5d7d975c
  support: supports
- evidence_id: salvage-pairs-historic
  kind: primary_source
  reference: PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/PMC13230783.1.xml
  locator: PMC13230783.1, Supplementary Data 17, rows 1188 and 2961, Uetz-screen,
    Ito-core, CCSB-YI1 and YeRI flags. Workbook SHA-256 60d5afd226dad2cc2bba49b9c508f04e7803b915266089a11c9dc8010402e689
  summary: Das2 and Urk1 appear together in all four pair sets. Fur1 and Urk1 appear
    in Ito-core and CCSB-YI1. The YeRI column does not list that latter pair as recovered.
  accessed_at: '2026-12-31T23:53:39.986650Z'
  snapshot_sha256: 4a70b54d208ad1c9d290b86f160f0bdec8fd361af6231e2e5588363d30295a7d
  support: supports
- evidence_id: salvage-pairs-orthogonal
  kind: primary_source
  reference: PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/PMC13230783.1.xml
  locator: PMC13230783.1, Supplementary Data 11, MAPPIT Sv04, row 8009 and scRRS-v2
    controls including row 7727. See Methods on MAPPIT and assay thresholds. Workbook
    SHA-256 c844b5d22449f0033a8f0a5897373de6c2e4bb0fb1c3e7125bd6e0e5060cfd57
  summary: The HEK293T reporter scored the Das2 and Urk1 pair positive. Its score
    of 3.93546 was just above the highest of 159 numeric random reference scores in
    the same experiment, 3.90689. The assay measures a reporter response to the yeast
    protein pair.
  accessed_at: '2026-12-31T23:53:39.986650Z'
  snapshot_sha256: 4a70b54d208ad1c9d290b86f160f0bdec8fd361af6231e2e5588363d30295a7d
  support: supports
- evidence_id: salvage-pairs-library
  kind: primary_source
  reference: PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/PMC13230783.1.xml
  locator: PMC13230783.1, Supplementary Data 15, rows 2050, 3939 and 5552, accessions
    and screening orientations. Workbook SHA-256 785e05c53b1efb7f8912a103f5d6d58ab759fae8db14e933e2b28784cc0799e0
  summary: The library lists MN048730 for URK1, AY558571 for DAS2 and AY693082 for
    FUR1. The two kinases were screened in both fusion roles. Fur1 was screened only
    as an activation domain fusion.
  accessed_at: '2026-12-31T23:53:39.986650Z'
  snapshot_sha256: 4a70b54d208ad1c9d290b86f160f0bdec8fd361af6231e2e5588363d30295a7d
  support: supports
- evidence_id: salvage-pairs-long
  kind: database
  reference: NCBIProtein:AAT93101.1 https://www.ebi.ac.uk/ena/browser/api/embl/AY693082
  locator: AY693082.1, DE and CDS 1..756, protein_id AAT93101.1, translation positions
    1–251.
  summary: The FLEXGene YHR128W clone encodes 251 residues. Positions 36–251 match
    the complete 216-residue sequence of the reviewed S288C Fur1. The clone has 35
    additional residues at its N terminus.
  accessed_at: '2026-12-31T23:53:39.986650Z'
  snapshot_sha256: c3a8bfd7a7938ea02a9fd90a0548e70db0d7f31ce60c0f8001d2f7f131655755
  support: supports
- evidence_id: salvage-pairs-caution
  kind: database
  reference: UniProtKB:P18562 https://rest.uniprot.org/uniprotkb/P18562.json
  locator: P18562, sequence, comments[11] and uniProtKBCrossReferences[4] for AY693082.
  summary: UniProt flags the initiation assignment in AAT93101.1 as erroneous and
    identifies an extended N terminus. This caution concerns the clone associated
    with the interaction screen.
  accessed_at: '2026-12-31T23:53:39.986650Z'
  snapshot_sha256: 231fbc0c9640ca9c381bf7afd0bef82fdbc6b50d7d6713ddb882a11350eac03b
  support: supports
- evidence_id: salvage-pairs-affinity
  kind: primary_source
  reference: PMID:37968396 https://pmc-oa-opendata.s3.amazonaws.com/PMC10700138.1/PMC10700138.1.xml
  locator: Results, interaction score and inclusion threshold. Methods, scoring of
    forward and reverse enrichments and correlations.
  summary: The yeast GFP affinity purification survey assigns up to four points in
    each direction for prey enrichment. The correlation contributes up to two more
    points. The authors retained pairs scoring at least two. A score cannot specify
    molecular contacts or stoichiometry.
  accessed_at: '2026-12-31T23:53:39.986650Z'
  snapshot_sha256: 2415a6d3397360e3018ac616a72f7b9487ba7e919e0c27f7874b1f093f68c3d1
  support: supports
- evidence_id: salvage-pairs-capture
  kind: primary_source
  reference: DOI:10.1038/s41586-023-06739-5 https://pmc-oa-opendata.s3.amazonaws.com/PMC10700138.1/41586_2023_6739_MOESM4_ESM.rar
  locator: Interactome_Data/The_Yeast_Interactome_Edges.csv, row 20575, YDR020C to
    YNR012W, F_FDR, R_FDR and score columns.
  summary: Das2 bait enriched Urk1 at the 1% false discovery rate threshold. The reverse
    comparison did not reach the 5% threshold. The total score of 2 came from forward
    enrichment alone.
  accessed_at: '2026-12-31T23:53:39.986650Z'
  snapshot_sha256: 49b0c66fb09bf041615c9d3de5b8645474fb59dc99781f0f4f804e987b369345
  support: supports
- evidence_id: salvage-pairs-furcapture
  kind: primary_source
  reference: DOI:10.1038/s41586-023-06739-5 https://pmc-oa-opendata.s3.amazonaws.com/PMC10700138.1/41586_2023_6739_MOESM4_ESM.rar
  locator: Interactome_Data/The_Yeast_Interactome_Edges.csv, row 21366, YNR012W to
    YHR128W, forward flags and score columns.
  summary: Urk1 bait enriched Fur1 at the 0.01% false discovery rate threshold. Four
    points came from the forward pull-down and two from the correlation, giving a
    total score of 6.
  accessed_at: '2026-12-31T23:53:39.986650Z'
  snapshot_sha256: 49b0c66fb09bf041615c9d3de5b8645474fb59dc99781f0f4f804e987b369345
  support: supports
- evidence_id: salvage-pairs-availability
  kind: primary_source
  reference: DOI:10.1038/s41586-023-06739-5 https://pmc-oa-opendata.s3.amazonaws.com/PMC10700138.1/41586_2023_6739_MOESM4_ESM.rar
  locator: Interactome_Data/The_Yeast_Interactome_Nodes.csv, rows 486, 2562 and 2684.
    Check UniProt ID, inGFPlibrary, bait enrichment and Markov cluster.
  summary: Urk1 and Das2 were present and enriched as GFP baits. Fur1 was absent from
    the bait library. The three proteins belong to cluster 160. Clustering cannot
    show that all three occupied one complex at the same time.
  accessed_at: '2026-12-31T23:53:39.986650Z'
  snapshot_sha256: 49b0c66fb09bf041615c9d3de5b8645474fb59dc99781f0f4f804e987b369345
  support: supports
- evidence_id: salvage-pairs-contacts
  kind: database
  reference: UniProtKB:P27515 https://rest.uniprot.org/uniprotkb/P27515.json
  locator: P27515, comments[5], interactions[0–1].
  summary: The reviewed Urk1 entry links P27515 to Q12084 and P18562 in IntAct. It
    lists five experiments for Das2 and four for Fur1. These database counts may include
    the published screens.
  accessed_at: '2026-12-31T23:53:39.986650Z'
  snapshot_sha256: 6d9301a9c1bee40bfab821511904f4549a85555db6dc09f29433cd006f38df2e
  support: supports
- evidence_id: salvage-pairs-daspos
  kind: database
  reference: UniProtKB:Q12084 https://rest.uniprot.org/uniprotkb/Q12084.json
  locator: Q12084, genes[0], organism, sequence position 17 and uniProtKBCrossReferences[21].
  summary: The S288C Das2 sequence has glycine at position 17. The YDR020C entry links
    to SGD S000002427. Its reference sequence cannot establish the replacement residue
    in a mutant strain.
  accessed_at: '2026-12-31T23:53:39.986650Z'
  snapshot_sha256: 078b8c1408fddce3b4c9db9629871df8e68b978414c7135226891314adfb0743
  support: supports
- evidence_id: salvage-pairs-urkpos
  kind: database
  reference: UniProtKB:P27515 https://rest.uniprot.org/uniprotkb/P27515.json
  locator: P27515, genes[0], organism, sequence positions 63 and 424 and uniProtKBCrossReferences[22].
  summary: The S288C Urk1 sequence has glycine at positions 63 and 424. The YNR012W
    entry links to SGD S000005295.
  accessed_at: '2026-12-31T23:53:39.986650Z'
  snapshot_sha256: 6d9301a9c1bee40bfab821511904f4549a85555db6dc09f29433cd006f38df2e
  support: supports
- evidence_id: salvage-pairs-kinase
  kind: primary_source
  reference: hdl:1807/105127 https://hdl.handle.net/1807/105127
  locator: Sections 2.1.7 and 3.5.2, pp. 31 and 67. Figure 12A and caption, pp. 68–69.
  summary: The yeast lysate assay used labeled uridine with GTP. The author measured
    retained radioactivity as UMP formation and normalized rates to total protein.
    The points summarize three biological assays with duplicate measurements. This
    assay did not measure CMP or resolve which enzyme made UMP.
  accessed_at: '2026-12-31T23:53:39.986650Z'
  snapshot_sha256: cb8792ab1bd6e9d662b738bcbcdc1d4d4ea1ee86d9e1603b5e8fc90e09da1d73
  support: supports
- evidence_id: salvage-pairs-urkloss
  kind: primary_source
  reference: hdl:1807/105127 https://hdl.handle.net/1807/105127
  locator: Section 3.5.2, p. 67 and Figure 12A, p. 68, wild type, urk1Δ and das2Δ
    urk1Δ.
  summary: The text reports 4% of wild-type uridine kinase activity in the URK1 deletion.
    The double deletion with DAS2 also gave very little activity. Both means lie below
    5% on the plot.
  accessed_at: '2026-12-31T23:53:39.986650Z'
  snapshot_sha256: cb8792ab1bd6e9d662b738bcbcdc1d4d4ea1ee86d9e1603b5e8fc90e09da1d73
  support: supports
- evidence_id: salvage-pairs-dasloss
  kind: primary_source
  reference: hdl:1807/105127 https://hdl.handle.net/1807/105127
  locator: Section 3.5.2, p. 67 and Figure 12A, p. 68, das2Δ and urk1Δ.
  summary: The text reports 15% residual uridine kinase activity without DAS2. The
    plotted mean is closer to 12%. Both place this deletion above the URK1 deletion
    and far below wild type.
  accessed_at: '2026-12-31T23:53:39.986650Z'
  snapshot_sha256: cb8792ab1bd6e9d662b738bcbcdc1d4d4ea1ee86d9e1603b5e8fc90e09da1d73
  support: supports
- evidence_id: salvage-pairs-furloss
  kind: primary_source
  reference: hdl:1807/105127 https://hdl.handle.net/1807/105127
  locator: Figure 12A and C, p. 68, fur1Δ, urk1Δ and wild type. See also section 3.5.2,
    p. 67.
  summary: The FUR1 deletion retained less than 5% of the control signal with uridine
    and GTP. It also gave little activity with uracil and PRPP. The two panels measure
    different routes to UMP.
  accessed_at: '2026-12-31T23:53:39.986650Z'
  snapshot_sha256: cb8792ab1bd6e9d662b738bcbcdc1d4d4ea1ee86d9e1603b5e8fc90e09da1d73
  support: supports
- evidence_id: salvage-pairs-comparison
  kind: primary_source
  reference: hdl:1807/105127 https://hdl.handle.net/1807/105127
  locator: Section 3.5.3, p. 71 and Figure 12C, p. 68, wild type and the single and
    double kinase deletions.
  summary: With uracil and PRPP, each single kinase deletion retained activity near
    wild type. The double deletion reduced the activity by about 40%. The lysate effects
    therefore depend on the substrates supplied.
  accessed_at: '2026-12-31T23:53:39.986650Z'
  snapshot_sha256: cb8792ab1bd6e9d662b738bcbcdc1d4d4ea1ee86d9e1603b5e8fc90e09da1d73
  support: supports
- evidence_id: salvage-pairs-labels
  kind: primary_source
  reference: hdl:1807/105127 https://hdl.handle.net/1807/105127
  locator: Table 2, p. 39, JH0409, JH0412, JH0420, JH0410, JH0416 and JH0415. Compare
    the Das2 control on p. 54 and section 3.7 on p. 81.
  summary: Table 2 pairs the Urk1 reporter with a DAS2 deletion or the allele labeled
    G17E. The Das2 reporter appears with Urk1 alleles labeled G63E and G424E. The
    text describes replacement by aspartate, while E denotes glutamate. The labels
    identify the comparisons but leave the substituted residues uncertain.
  accessed_at: '2026-12-31T23:53:39.986650Z'
  snapshot_sha256: cb8792ab1bd6e9d662b738bcbcdc1d4d4ea1ee86d9e1603b5e8fc90e09da1d73
  support: supports
- evidence_id: salvage-pairs-daspoint
  kind: primary_source
  reference: hdl:1807/105127 https://hdl.handle.net/1807/105127
  locator: Figure 18, p. 84, wild type, das2Δ and das2 ukase. Compare section 3.7,
    p. 83.
  summary: The Urk1-3XHA signal was near 90% of the control after DAS2 deletion and
    near 60% in the kinase point mutant. The author normalized the signals to tubulin.
    The plot reports means and standard errors for three biological replicates.
  accessed_at: '2026-12-31T23:53:39.986650Z'
  snapshot_sha256: cb8792ab1bd6e9d662b738bcbcdc1d4d4ea1ee86d9e1603b5e8fc90e09da1d73
  support: supports
- evidence_id: salvage-pairs-urkpoint
  kind: primary_source
  reference: hdl:1807/105127 https://hdl.handle.net/1807/105127
  locator: Section 3.7, p. 81 and Figure 17A, p. 82, urk1Δ and the two urk1 point
    mutants.
  summary: The author reports Das2-3XHA signals of about 35% and 45% of wild type
    in the Urk1 kinase and phosphoribosyltransferase domain mutants, respectively.
    The deletion left less than 20%. These measurements give steady-state protein
    levels.
  accessed_at: '2026-12-31T23:53:39.986650Z'
  snapshot_sha256: cb8792ab1bd6e9d662b738bcbcdc1d4d4ea1ee86d9e1603b5e8fc90e09da1d73
  support: supports
- evidence_id: salvage-pairs-model
  kind: primary_source
  reference: hdl:1807/105127 https://hdl.handle.net/1807/105127
  locator: Sections 3.2.8 and 3.8, pp. 46–47 and 85–86, Figure 19.
  summary: The author proposes an assembly involving Urk1, Das2 and Fur1 and assigns
    most uridine kinase activity to Das2. The diagram interprets the deletion and
    protein abundance data. It does not directly measure assembly or the turnover
    of either protein.
  accessed_at: '2026-12-31T23:53:39.986650Z'
  snapshot_sha256: cb8792ab1bd6e9d662b738bcbcdc1d4d4ea1ee86d9e1603b5e8fc90e09da1d73
  support: supports
- evidence_id: salvage-pairs-cutoff
  kind: primary_source
  reference: PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/41467_2026_70942_MOESM12_ESM.xlsx
  locator: Supplementary Data 11, MAPPIT Sv04 rows 8009 and 7727. Compare all rows
    labeled scRRS-v2 in Sv04 with a numeric score.
  summary: The Urk1 and Das2 score exceeds the highest of the 159 random reference
    scores by about 0.02857. This result narrowly clears the experiment-specific threshold.
    It supplies no estimate of the binding affinity.
  accessed_at: '2026-12-31T23:53:39.986650Z'
  snapshot_sha256: c844b5d22449f0033a8f0a5897373de6c2e4bb0fb1c3e7125bd6e0e5060cfd57
  support: context_only
- evidence_id: salvage-pairs-roles
  kind: primary_source
  reference: PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/41467_2026_70942_MOESM16_ESM.xlsx
  locator: Supplementary Data 15, Rows 2050, 3939 and 5552. Accession, collection
    and screen flags.
  summary: The URK1 entry comes from the additional collection. The DAS2 and FUR1
    entries come from FLEXGene. Only the activation domain screening flag is true
    for FUR1. Both flags are true for each kinase.
  accessed_at: '2026-12-31T23:53:39.986650Z'
  snapshot_sha256: 785e05c53b1efb7f8912a103f5d6d58ab759fae8db14e933e2b28784cc0799e0
  support: context_only
- evidence_id: salvage-pairs-replicates
  kind: primary_source
  reference: PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/41467_2026_70942_MOESM17_ESM.xlsx
  locator: Supplementary Data 16, Row 1958, AD YDR020C and DB YNR012W, screen flags
    and manual score.
  summary: The first two screens have zero flags and the third has a positive flag.
    The three screens therefore provide one recovery for this orientation. Counting
    all the later comparison rows as new independent recoveries would overstate replication.
  accessed_at: '2026-12-31T23:53:39.986650Z'
  snapshot_sha256: 46d6c775c3203e5bf74c6f882438c3b976a5a1b5100ba60bcf7d43067a1e609c
  support: context_only
- evidence_id: salvage-pairs-prior
  kind: primary_source
  reference: PMID:41935050 https://pmc-oa-opendata.s3.amazonaws.com/PMC13230783.1/41467_2026_70942_MOESM18_ESM.xlsx
  locator: Supplementary Data 17, Rows 1188 and 2961, membership of each pair in the
    four sets.
  summary: The Urk1 and Das2 row includes YeRI and all three earlier data sets. The
    Urk1 and Fur1 row includes two earlier data sets. This table reports membership
    and cannot determine which construct or condition accounts for a negative retest.
  accessed_at: '2026-12-31T23:53:39.986650Z'
  snapshot_sha256: 60d5afd226dad2cc2bba49b9c508f04e7803b915266089a11c9dc8010402e689
  support: context_only
- evidence_id: salvage-pairs-urkclone
  kind: database
  reference: GenBank MN048730.1 https://www.ncbi.nlm.nih.gov/nuccore/MN048730.1
  locator: Gateway clone CCSBy3021C11, YNR012W gene feature 23..1528. Compare its
    translation with P27515.
  summary: Translation of the gene interval gives 501 residues followed by a stop.
    Every residue matches the reviewed Urk1 reference. The accession describes the
    entry clone. It does not establish the sequence of every fusion used in the study.
  accessed_at: '2026-12-31T23:53:39.986650Z'
  snapshot_sha256: aca1384c492d1614a1dbc0bd000514781af6e1d6d7b9ba24012ee806e588b66b
  support: context_only
- evidence_id: salvage-pairs-dasclone
  kind: database
  reference: GenBank AY558571.1 https://www.ebi.ac.uk/ena/browser/api/embl/AY558571
  locator: YDR020C clone FLH001359.01X, CDS 1..699 and translation AAS56897.1. Compare
    with Q12084.
  summary: The translated coding region gives the same 232 residues as the reviewed
    Das2 sequence. This is distinct from the kinase point mutant in the reporter experiment.
  accessed_at: '2026-12-31T23:53:39.986650Z'
  snapshot_sha256: 623571ed6e2181b194e5aaa0a30a88e58f116e9cb9b5687b6ea0db433e616150
  support: context_only
- evidence_id: salvage-pairs-historical
  kind: primary_source
  reference: PMID:20489023 https://pmc.ncbi.nlm.nih.gov/articles/PMC3983991/
  locator: First two paragraphs of the main text on affinity capture and SAINT scoring.
    Compare the historical citations in the 2023 interaction table.
  summary: The earlier study used affinity capture with several expression systems
    and selected its network by SAINT probability. I did not recover the original
    supplemental interaction tables. The pair-specific affinity evidence here comes
    from the 2023 archive.
  accessed_at: '2026-12-31T23:53:39.986650Z'
  snapshot_sha256: 710d9615363789c3430f19e5e95346c2a617d5805b662bc851684decbdc614a4
  support: context_only
- evidence_id: cytidine-pool-strain
  kind: primary_source
  reference: PMID:20620046 https://doi.org/10.1016/j.biortech.2010.06.006
  locator: p. 8808, sections 2.1 and 2.2, strain and whole-cell assay.
  summary: The authors used diploid S. cerevisiae As 2.398, a spontaneous mutant of
    strain 1002. They added whole yeast cells to the reaction mixture. The experiment
    differs from the dried S288C assay.
  accessed_at: '2027-01-01T07:05:30.120170Z'
  snapshot_sha256: d0f8194bdb96e67c9ab67d0025b29a14986fc84c4c1a6e4e0d064845f57c25fd
  support: context_only
- evidence_id: cytidine-pool-scheme
  kind: primary_source
  reference: PMID:20620046 https://doi.org/10.1016/j.biortech.2010.06.006
  locator: p. 8808, Figure 1, CMP, CDP and CTP column and adjacent choline branch.
  summary: The diagram shows ATP conversion to ADP beside both CMP to CDP and CDP
    to CTP. It also assigns one ATP to choline phosphorylation. The diagram names
    neither yeast nucleotide kinase.
  accessed_at: '2027-01-01T07:05:30.120170Z'
  snapshot_sha256: d0f8194bdb96e67c9ab67d0025b29a14986fc84c4c1a6e4e0d064845f57c25fd
  support: context_only
- evidence_id: cytidine-pool-readout
  kind: primary_source
  reference: PMID:20620046 https://doi.org/10.1016/j.biortech.2010.06.006
  locator: pp. 8808–8809, section 2.3, HPLC analytes. Compare p. 8812, Figure 5A and
    B and symbol key.
  summary: The HPLC methods list CMP, CTP and CDP-choline. The squares in Figure 5
    show CDP-choline. Free CDP has no separate trace. Measuring the choline conjugate
    cannot establish the size of the CDP pool.
  accessed_at: '2027-01-01T07:05:30.120170Z'
  snapshot_sha256: d0f8194bdb96e67c9ab67d0025b29a14986fc84c4c1a6e4e0d064845f57c25fd
  support: context_only
- evidence_id: cytidine-pool-budget
  kind: primary_source
  reference: PMID:20620046 https://doi.org/10.1016/j.biortech.2010.06.006
  locator: p. 8809, section 2.4, equations 1 and 2, numerator and denominator.
  summary: The authors calculate energy utilization from three times the amount of
    CDP-choline divided by twice the amount of glucose. The factor of three assumes
    the ATP demand per product molecule. The calculation cannot identify the immediate
    phosphate donor to CMP.
  accessed_at: '2027-01-01T07:05:30.120170Z'
  snapshot_sha256: d0f8194bdb96e67c9ab67d0025b29a14986fc84c4c1a6e4e0d064845f57c25fd
  support: context_only
- evidence_id: cytidine-pool-cmp-cost
  kind: database
  reference: RHEA:11600 https://www.rhea-db.org/rhea/11600
  locator: Rhea 142 RDF, directions 11601 and 25238, both left to right. Compare 79856
    and 27687.
  summary: Adding the CMP and CDP kinase equations gives CMP plus two ATP yielding
    CTP plus two ADP. Substituting GTP-dependent CMP phosphorylation and ATP-dependent
    GDP phosphorylation for the first step gives the same net equation because GTP
    and GDP cancel.
  accessed_at: '2027-01-01T07:05:30.120170Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: cytidine-pool-pool
  kind: database
  reference: RHEA:25237 https://www.rhea-db.org/rhea/25237
  locator: Rhea 142 RDF, 25238, contains1 on 25237_L and 25237_R. Compare products
    in 11601 and 79856.
  summary: Conversion of one CDP to one CTP leaves the sum of CDP and CTP unchanged.
    The same holds in reverse. By contrast, phosphorylation of CMP adds one CDP to
    that sum before any downstream consumption.
  accessed_at: '2027-01-01T07:05:30.120170Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: cytidine-pool-ump-cost
  kind: database
  reference: RHEA:24400 https://www.rhea-db.org/rhea/24400
  locator: Rhea 142 RDF, 24401 and 25238, unit coefficients on both sides. Compare
    the CTP donor row in BRENDA literature 663751.
  summary: Adding CDP plus ATP to form CTP and ADP to the transfer from CTP to UMP
    cancels CDP and CTP. The remaining UMP, ATP, UDP and ADP have the same coefficients
    as in the forward UMP kinase reaction.
  accessed_at: '2027-01-01T07:05:30.120170Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: cytidine-pool-cdp
  kind: database
  reference: RHEA:25237 https://www.rhea-db.org/rhea/25237
  locator: Rhea 142 RDF, rh:25238 rh:substrates rh:25237_L, rh:contains1 rh:Participant_25237_compound_1585,
    rh:compound rh:Compound_1585, rh:accession.
  summary: RHEA:25238 assigns CDP (CHEBI:58069) to the substrates side. The unit coefficient
    is explicit in rh:contains1 on rh:25237_L.
  accessed_at: '2027-01-01T07:05:30.120170Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: cytidine-pool-ctp
  kind: database
  reference: RHEA:25237 https://www.rhea-db.org/rhea/25237
  locator: Rhea 142 RDF, rh:25238 rh:products rh:25237_R, rh:contains1 rh:Participant_25237_compound_6434,
    rh:compound rh:Compound_6434, rh:accession.
  summary: RHEA:25238 assigns CTP (CHEBI:37563) to the products side. The unit coefficient
    is explicit in rh:contains1 on rh:25237_R.
  accessed_at: '2027-01-01T07:05:30.120170Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: ura8-salvage-induction
  kind: primary_source
  reference: PMID:35239666 https://pmc.ncbi.nlm.nih.gov/articles/PMC8923462/
  locator: Results, Ura8 induction is specific to pyrimidine limitation. Figure 5A
    and B legend.
  summary: The authors monitored endogenous HA-tagged Ura8 four hours after reducing
    the supply of uracil or adenine. They report induction at a 64-fold dilution of
    uracil without methionine sulfoximine (MSX). At a 256-fold dilution, even MSX
    failed to induce Ura8.
  accessed_at: '2027-01-01T12:37:41.701966Z'
  snapshot_sha256: 66e40a9fae550e7fb689907465f9c47fe5c5ddc4b0829ec6b7c5edae4bc21cc0
  support: supports
- evidence_id: ura8-salvage-blot
  kind: primary_source
  reference: DOI:10.1371/journal.pgen.1010101.g005 https://doi.org/10.1371/journal.pgen.1010101.g005
  locator: Figure 5A, uracil dilutions 1, 64 and 256, paired lanes with and without
    MSX. Compare Figure 5B, adenine series.
  summary: Without MSX, the Ura8-HA band at 64-fold uracil dilution is stronger than
    at the original concentration. At 256-fold dilution the signal is weak even with
    MSX. Pgk1 remains visible. Adenine dilution alone gives no comparable increase.
    The arrows alongside the blots depict expected pool changes.
  accessed_at: '2027-01-01T12:37:41.701966Z'
  snapshot_sha256: 3f7296fcdb1185864202a981e2bc42472d635cf529c923adf3cba52d4c7c2f2c
  support: supports
- evidence_id: ura8-salvage-tag
  kind: primary_source
  reference: PMID:35239666 https://pmc.ncbi.nlm.nih.gov/articles/PMC8923462/
  locator: Results, description of the endogenous HA fusions before Figure 1F. Figure
    5A and B legend.
  summary: The authors tagged the C terminus of Ura8 at its native locus. Figure 5
    follows this reporter by Western blot. It does not report the catalytic rate of
    the tagged protein.
  accessed_at: '2027-01-01T12:37:41.701966Z'
  snapshot_sha256: 66e40a9fae550e7fb689907465f9c47fe5c5ddc4b0829ec6b7c5edae4bc21cc0
  support: supports
- evidence_id: ura8-salvage-strain
  kind: primary_source
  reference: DOI:10.1371/journal.pgen.1010101.s008 https://doi.org/10.1371/journal.pgen.1010101.s008
  locator: S5 Table, row 14, columns A–F. Compare rows 29, 30 and 44.
  summary: The entry labeled URA8-HA is CY16211, a W303 derivative carrying ura3-1,
    ade2-1 and a triple HA tag on Ura8. Other entries combine the reporter with additional
    deletions. Figure 5A does not give a strain number.
  accessed_at: '2027-01-01T12:37:41.701966Z'
  snapshot_sha256: 9f8dad2c5f249daa5e5d4b0a4241d688e64336ad942d5a81b015dfca055f3a34
  support: supports
- evidence_id: ura8-salvage-identity
  kind: database
  reference: UniProtKB:P38627 https://rest.uniprot.org/uniprotkb/P38627.json
  locator: Entry 208, primaryAccession, organism, genes[0] and uniProtKBCrossReferences[20].
  summary: Reviewed S288C protein P38627 is the product of URA8 at YJR103W. The SGD
    cross-reference identifies S000003864. This identifies the reference protein independently
    of the reporter strain.
  accessed_at: '2027-01-01T12:37:41.701966Z'
  snapshot_sha256: a5bec8c2ddac1ad43d4605f766c569e4bbfc380369013f4f32cc861972452914
  support: supports
- evidence_id: ura8-salvage-reaction
  kind: database
  reference: UniProtKB:P38627 https://rest.uniprot.org/uniprotkb/P38627.json
  locator: Entry 208, comments[1], reaction name and first reaction cross-reference.
  summary: UniProt assigns the glutamine-dependent conversion of UTP to CTP to P38627
    and links that reaction to RHEA:26426.
  accessed_at: '2027-01-01T12:37:41.701966Z'
  snapshot_sha256: a5bec8c2ddac1ad43d4605f766c569e4bbfc380369013f4f32cc861972452914
  support: supports
- evidence_id: ura8-salvage-metal
  kind: database
  reference: UniProtKB:P38627 https://rest.uniprot.org/uniprotkb/P38627.json
  locator: Entry 208, comments[2], cofactors[0].
  summary: The cofactor annotation for P38627 identifies magnesium(2+) as CHEBI:18420.
  accessed_at: '2027-01-01T12:37:41.701966Z'
  snapshot_sha256: a5bec8c2ddac1ad43d4605f766c569e4bbfc380369013f4f32cc861972452914
  support: supports
- evidence_id: ura8-salvage-purified
  kind: primary_source
  reference: PMID:7559626 https://pubmed.ncbi.nlm.nih.gov/7559626/
  locator: Abstract, purification, subunit mass and antibody recognition.
  summary: The authors purified Ura8 from a yeast cytosolic fraction. Its apparent
    subunit mass agreed with the predicted mass, and antibodies against a fusion containing
    the URA8 product recognized the purified protein.
  accessed_at: '2027-01-01T12:37:41.701966Z'
  snapshot_sha256: 8789a0700dce49f7eac6dcd28ffcae274b8963d9fb67273097344f464dcffe9a
  support: supports
- evidence_id: ura8-salvage-kinetics
  kind: primary_source
  reference: PMID:7559626 https://pubmed.ncbi.nlm.nih.gov/7559626/
  locator: Abstract, substrate saturation measurements for the URA8 enzyme.
  summary: Purified yeast Ura8 showed saturation with UTP, ATP and glutamine. The
    reported Michaelis constants were 74 µM, 22 µM and 0.14 mM, respectively.
  accessed_at: '2027-01-01T12:37:41.701966Z'
  snapshot_sha256: 8789a0700dce49f7eac6dcd28ffcae274b8963d9fb67273097344f464dcffe9a
  support: supports
- evidence_id: ura8-salvage-magnesium
  kind: primary_source
  reference: PMID:7559626 https://pubmed.ncbi.nlm.nih.gov/7559626/
  locator: Abstract, dependence of maximal URA8 activity on magnesium.
  summary: Maximal activity of purified Ura8 depended on magnesium. The reported activation
    constant was 2.4 mM. This value does not specify how many metal ions bind.
  accessed_at: '2027-01-01T12:37:41.701966Z'
  snapshot_sha256: 8789a0700dce49f7eac6dcd28ffcae274b8963d9fb67273097344f464dcffe9a
  support: supports
- evidence_id: ura8-salvage-activation
  kind: primary_source
  reference: PMID:7559626 https://pubmed.ncbi.nlm.nih.gov/7559626/
  locator: Abstract, GTP stimulation of the URA8 enzyme.
  summary: GTP increased the activity of purified Ura8 twelvefold. The reported activation
    constant was 26 µM. The measurement concerns CTP synthase activity.
  accessed_at: '2027-01-01T12:37:41.701966Z'
  snapshot_sha256: 8789a0700dce49f7eac6dcd28ffcae274b8963d9fb67273097344f464dcffe9a
  support: supports
- evidence_id: ura8-salvage-inhibition
  kind: primary_source
  reference: PMID:7559626 https://pubmed.ncbi.nlm.nih.gov/7559626/
  locator: Abstract, product inhibition and response to UTP.
  summary: CTP inhibited purified Ura8 with a reported IC50 of 85 µM. In its presence,
    the dependence of activity on UTP became cooperative.
  accessed_at: '2027-01-01T12:37:41.701966Z'
  snapshot_sha256: 8789a0700dce49f7eac6dcd28ffcae274b8963d9fb67273097344f464dcffe9a
  support: supports
- evidence_id: ura8-salvage-role-chebi-46398
  kind: database
  reference: RHEA:26426 https://www.rhea-db.org/rhea/26426
  locator: Rhea 142 RDF, 26427, 26426_L, contains1, Participant_26426_compound_6435
    and Compound_6435.
  summary: The forward reaction assigns UTP(4-) (CHEBI:46398) to the input side with
    coefficient 1.
  accessed_at: '2027-01-01T12:37:41.701966Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: ura8-salvage-role-chebi-58359
  kind: database
  reference: RHEA:26426 https://www.rhea-db.org/rhea/26426
  locator: Rhea 142 RDF, 26427, 26426_L, contains1, Participant_26426_compound_4893
    and Compound_4893.
  summary: The forward reaction assigns L-glutamine zwitterion (CHEBI:58359) to the
    input side with coefficient 1.
  accessed_at: '2027-01-01T12:37:41.701966Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: ura8-salvage-role-chebi-30616
  kind: database
  reference: RHEA:26426 https://www.rhea-db.org/rhea/26426
  locator: Rhea 142 RDF, 26427, 26426_L, contains1, Participant_26426_compound_6372
    and Compound_6372.
  summary: The forward reaction assigns ATP(4-) (CHEBI:30616) to the input side with
    coefficient 1.
  accessed_at: '2027-01-01T12:37:41.701966Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: ura8-salvage-role-chebi-15377
  kind: database
  reference: RHEA:26426 https://www.rhea-db.org/rhea/26426
  locator: Rhea 142 RDF, 26427, 26426_L, contains1, Participant_26426_compound_1283
    and Compound_1283.
  summary: The forward reaction assigns water (CHEBI:15377) to the input side with
    coefficient 1.
  accessed_at: '2027-01-01T12:37:41.701966Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: ura8-salvage-role-chebi-37563
  kind: database
  reference: RHEA:26426 https://www.rhea-db.org/rhea/26426
  locator: Rhea 142 RDF, 26427, 26426_R, contains1, Participant_26426_compound_6434
    and Compound_6434.
  summary: The forward reaction assigns CTP(4-) (CHEBI:37563) to the output side with
    coefficient 1.
  accessed_at: '2027-01-01T12:37:41.701966Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: ura8-salvage-role-chebi-29985
  kind: database
  reference: RHEA:26426 https://www.rhea-db.org/rhea/26426
  locator: Rhea 142 RDF, 26427, 26426_R, contains1, Participant_26426_compound_2079
    and Compound_2079.
  summary: The forward reaction assigns L-glutamate(1-) (CHEBI:29985) to the output
    side with coefficient 1.
  accessed_at: '2027-01-01T12:37:41.701966Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: ura8-salvage-role-chebi-456216
  kind: database
  reference: RHEA:26426 https://www.rhea-db.org/rhea/26426
  locator: Rhea 142 RDF, 26427, 26426_R, contains1, Participant_26426_compound_2710
    and Compound_2710.
  summary: The forward reaction assigns ADP(3-) (CHEBI:456216) to the output side
    with coefficient 1.
  accessed_at: '2027-01-01T12:37:41.701966Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: ura8-salvage-role-chebi-43474
  kind: database
  reference: RHEA:26426 https://www.rhea-db.org/rhea/26426
  locator: Rhea 142 RDF, 26427, 26426_R, contains1, Participant_26426_compound_5518
    and Compound_5518.
  summary: The forward reaction assigns hydrogenphosphate (CHEBI:43474) to the output
    side with coefficient 1.
  accessed_at: '2027-01-01T12:37:41.701966Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: ura8-salvage-role-chebi-15378
  kind: database
  reference: RHEA:26426 https://www.rhea-db.org/rhea/26426
  locator: Rhea 142 RDF, 26427, 26426_R, contains2, Participant_26426_compound_3249
    and Compound_3249.
  summary: The forward reaction assigns hydron (CHEBI:15378) to the output side with
    coefficient 2.
  accessed_at: '2027-01-01T12:37:41.701966Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: ura8-salvage-net
  kind: database
  reference: RHEA:26426 https://www.rhea-db.org/rhea/26426
  locator: Rhea 142 RDF, 26427, both sides. Compare UDP phosphorylation in 25099.
  summary: Adding the two forward equations cancels UTP. One UDP and two ATP yield
    one CTP and two ADP, with consumption of glutamine and water and release of glutamate,
    phosphate and two hydrons. Neither equation uses CMP.
  accessed_at: '2027-01-01T12:37:41.701966Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: ura8-salvage-precursors
  kind: primary_source
  reference: PMID:776213 https://europepmc.org/article/MED/776213
  locator: Abstract, comparison of uracil and uridine incorporation in A364A and ts-187.
  summary: Inhibition of nuclear RNA polymerases reduced conversion of uracil into
    UTP and CTP while sparing conversion of uridine. The authors did not distinguish
    the contributions of the CTP synthase isozymes in this comparison.
  accessed_at: '2027-01-01T12:37:41.701966Z'
  snapshot_sha256: fb24f77152878d90f12b9c937088861a757e74c6a42170ea6097ece6b4d441b8
  support: context_only
- evidence_id: ura8-salvage-udp
  kind: primary_source
  reference: PMID:1659321 https://pubmed.ncbi.nlm.nih.gov/1659321/
  locator: Abstract, phosphate acceptor ranking and UDP kinetics.
  summary: The purified yeast diphosphate kinase accepted UDP. The authors measured
    its kinetic parameters with UDP. The acceptor ranking alone does not identify
    which phosphate donor the enzyme used in cells.
  accessed_at: '2027-01-01T12:37:41.701966Z'
  snapshot_sha256: e5accf9de8e4efbca119104365c15b90a7964ce9bb09e64ff2aab260369a3a0a
  support: context_only
- evidence_id: ura8-salvage-donor
  kind: primary_source
  reference: PMID:8391780 https://pubmed.ncbi.nlm.nih.gov/8391780/
  locator: Abstract, comparison of phosphate donors to yeast UMP kinase.
  summary: The authors report that CTP and UTP each supported phosphorylation of UMP,
    with activities in the range of 10–14% of the ATP or dATP reference. They did
    not trace the origin of the CTP.
  accessed_at: '2027-01-01T12:37:41.701966Z'
  snapshot_sha256: 045e0dc068670ba7b6f79ab07457752755f5fd30c69070fcc4a36176d2f4bb14
  support: context_only
- evidence_id: ura8-salvage-pair
  kind: database
  reference: RHEA:25098 https://www.rhea-db.org/rhea/25098
  locator: Rhea 142 RDF, reaction 25099, compounds 2692 and 6372 on 25098_L and 6435
    and 2710 on 25098_R.
  summary: UDP accepts phosphate from ATP to form UTP and ADP. The UTP product has
    accession CHEBI:46398, the same species that enters reaction 26427.
  accessed_at: '2027-01-01T12:37:41.701966Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: salvage-balance-29360
  kind: database
  reference: RHEA:29360 https://www.rhea-db.org/rhea/29360
  locator: Rhea 142 RDF, master 29359, direction 29360, sides 29359_L and 29359_R.
    I checked rh:contains1, rh:compound, accessions, formulas and charges.
  summary: One 5′-UMP and one water give one uridine and one phosphate. Both the UMP
    and the uridine cancel if this reaction is followed by GTP-dependent uridine phosphorylation
    in one pool.
  accessed_at: '2027-01-01T17:46:53.786330Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: salvage-balance-27891
  kind: database
  reference: RHEA:27891 https://www.rhea-db.org/rhea/27891
  locator: Rhea 142 RDF, master 27890, direction 27891, sides 27890_L and 27890_R.
    I checked rh:contains1, rh:compound, accessions, formulas and charges.
  summary: One 3′-UMP and one water also give one uridine and one phosphate. After
    GTP-dependent phosphorylation only the uridine cancels. The product 5′-UMP differs
    from the starting nucleotide.
  accessed_at: '2027-01-01T17:46:53.786330Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: salvage-balance-27651
  kind: database
  reference: RHEA:27651 https://www.rhea-db.org/rhea/27651
  locator: Rhea 142 RDF, master 27650, direction 27651, sides 27650_L and 27650_R.
    I checked rh:contains1, rh:compound, accessions, formulas and charges.
  summary: One GTP transfers phosphate to one uridine. The products are one 5′-UMP,
    one GDP and one proton. The definition specifies the nucleoside and cannot establish
    activity on cytidine.
  accessed_at: '2027-01-01T17:46:53.786330Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: salvage-balance-24400
  kind: database
  reference: RHEA:24400 https://www.rhea-db.org/rhea/24400
  locator: Rhea 142 RDF, master 24400, direction 24401, sides 24400_L and 24400_R.
    I checked rh:contains1, rh:compound, accessions, formulas and charges.
  summary: One 5′-UMP and one ATP yield one UDP and one ADP in direction 24401. Combining
    this with GTP-dependent uridine phosphorylation consumes one GTP and one ATP per
    UDP.
  accessed_at: '2027-01-01T17:46:53.786330Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: salvage-balance-29368
  kind: database
  reference: RHEA:29368 https://www.rhea-db.org/rhea/29368
  locator: Rhea 142 RDF, master 29367, direction 29368, sides 29367_L and 29367_R.
    I checked rh:contains1, rh:compound, accessions, formulas and charges.
  summary: One CMP and one water yield one cytidine and one phosphate. Replacing the
    phosphate with one from ATP would restore CMP without net CMP synthesis.
  accessed_at: '2027-01-01T17:46:53.786330Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: salvage-balance-24674
  kind: database
  reference: RHEA:24674 https://www.rhea-db.org/rhea/24674
  locator: Rhea 142 RDF, master 24674, direction 24675, sides 24674_L and 24674_R.
    I checked rh:contains1, rh:compound, accessions, formulas and charges.
  summary: Direction 24675 consumes one cytidine and one ATP, giving one CMP, one
    ADP and one proton. This matches the net sum of the proposed GTP-dependent cytidine
    step and GDP phosphorylation.
  accessed_at: '2027-01-01T17:46:53.786330Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: salvage-balance-27687
  kind: database
  reference: RHEA:27687 https://www.rhea-db.org/rhea/27687
  locator: Rhea 142 RDF, master 27686, direction 27687, sides 27686_L and 27686_R.
    I checked rh:contains1, rh:compound, accessions, formulas and charges.
  summary: One GDP and one ATP yield one GTP and one ADP. Pairing this reaction with
    either GTP-dependent nucleoside phosphorylation cancels the guanine nucleotides
    if the steps use a common pool.
  accessed_at: '2027-01-01T17:46:53.786330Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
- evidence_id: salvage-balance-79856
  kind: database
  reference: RHEA:79856 https://www.rhea-db.org/rhea/79856
  locator: Rhea 142 RDF, master 79855, direction 79856, sides 79855_L and 79855_R.
    I checked rh:contains1, rh:compound, accessions, formulas and charges.
  summary: One GTP and one CMP give one CDP and one GDP. Adding GDP phosphorylation
    makes the overall balance look like direct ATP use on CMP, even when GTP is the
    immediate donor.
  accessed_at: '2027-01-01T17:46:53.786330Z'
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The graph has 66 participants, 28 reactions, 309 edges including 74 predictions,
    181 references and eight exact protein mappings. Two detailed mechanisms contain
    17 more links.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  evidence_ids:
  - native
  - salvage-kinase-fur1-recovery
  - salvage-kinase-design
  - salvage-kinase-fur1-marker
  - salvage-kinase-classification
  - salvage-kinase-fur1-cutoff
  - salvage-kinase-earlier
  - salvage-kinase-ura6-recovery
  - salvage-kinase-ura6-marker
  - salvage-kinase-ura6-cutoff
  - salvage-kinase-urh1-recovery
  - salvage-kinase-urh1-cutoff
  - salvage-kinase-urk1-recovery
  - salvage-kinase-urk1-cutoff
  - salvage-kinase-udp-assay
  - salvage-kinase-comparison
  - salvage-kinase-preparation
  - salvage-kinase-inhibition
  - salvage-kinase-cdd1-recovery
  - salvage-kinase-fcy1-recovery
  - salvage-kinase-fcy1-marker
  - salvage-kinase-fcy1-cutoff
  - salvage-kinase-ynk1-recovery
  - salvage-kinase-ynk1-marker
  - salvage-kinase-ynk1-cutoff
  - salvage-kinase-ynk1-soluble
  - salvage-kinase-matrix-rule
  - salvage-kinase-ynk1-literature
  - salvage-kinase-core-list
  - salvage-kinase-ynk1-concordance
  - salvage-kinase-fcy2-recovery
  - salvage-kinase-fcy2-profile
  - salvage-kinase-fcy2-cutoff
  - salvage-kinase-fui1-recovery
  - salvage-kinase-fui1-marker
  - salvage-kinase-fui1-cutoff
  - salvage-kinase-fur4-recovery
  - salvage-kinase-fur4-coverage
  - salvage-kinase-ratios
  - salvage-kinase-training
  - salvage-kinase-raw-assignments
  - salvage-kinase-raw-maps
  - salvage-kinase-bait
  - salvage-kinase-comparison-list
  - salvage-kinase-earlier-profiles
  - salvage-kinase-earlier-markers
  - salvage-kinase-earlier-filter
  - urk1-extract-comparison
  - soc8-acceptor-comparison
  - cdp-cascade-identity
  - cdp-donor-and-acceptor
  - cdp-reaction-metadata
  - cdp-characterization-data
  - cdp-full-reaction-report
  - cdp-full-reaction-data
  - cdp-chromatography
  - cdp-replicates
  - cdp-downstream-control
  - cdp-downstream-deposit
  - fun26-id
  - fun26-where
  - fun26-assay
  - fun26-uptake
  - fun26-uo
  - fun26-surface
  - fun26-ph
  - fun26-ur
  - fun26-cy
  - fun26-zero
  - fun26-l390
  - fun26-f249
  - fun26-vm
  - fun26-move
  - fun26-nm
  - fun26-svm
  - fun26-filter
  - fun26-bulk
  - fun26-ueq
  - fun26-ceq
  - fun26-initial
  - fun26-time
  - fun26-mean
  - fun26-preparation
  - fun26-relative
  - fun26-comparator
  - fun26-dose
  - fun26-membrane
  - fun26-extract
  - fun26-donor
  - fun26-intermediate
  - fun26-control
  - kinase-map-cytidine
  - kinase-map-uridine
  - kinase-map-urk-protein
  - kinase-map-urk-template
  - kinase-map-urk-chain
  - kinase-map-urk-location
  - kinase-map-cmp
  - kinase-map-ump
  - kinase-map-ura-protein
  - kinase-map-ura-template
  - kinase-map-ura-chain
  - kinase-map-reverse
  - kinase-map-other
  - kinase-map-other-template
  - kinase-map-ura-location
  - kinase-check-path-urk
  - kinase-check-path-ura
  - kinase-check-human-set
  - kinase-check-human-adk
  - kinase-check-human-citations
  - kinase-check-cmp-set
  - kinase-check-cdp-set
  - kinase-check-adk-prep
  - kinase-check-thesis
  - kinase-check-study-1992
  - kinase-check-study-1993
  - turnover-PHM8
  - turnover-SDT1
  - turnover-strain
  - turnover-assay
  - turnover-signal
  - turnover-prior
  - turnover-construct
  - turnover-substrates
  - turnover-phmC
  - turnover-sdtC
  - turnover-cell
  - turnover-urhU
  - turnover-urhC
  - turnover-schemeU
  - turnover-schemeC
  - turnover-methods
  - turnover-phmU
  - turnover-phmRep
  - turnover-sdtMain
  - turnover-isomer
  - turnover-sdtUcond
  - turnover-sdtCcond
  - turnover-metalPh
  - turnover-metalSd
  - turnover-RHEA-29360substrates
  - turnover-RHEA-29360products
  - turnover-RHEA-29368substrates
  - turnover-RHEA-29368products
  - turnover-scheme
  - turnover-kinetics
  - turnover-single
  - turnover-gene-PHM8
  - turnover-gene-SDT1
  - turnover-lookup-1333436
  - turnover-lookup-8391780
  - turnover-donor-search
  - turnover-mouse-kinase
  - ura6-shuttle-shuttle
  - ura6-shuttle-cytidine
  - ura6-shuttle-uridine
  - ura6-shuttle-metadata
  - ura6-shuttle-method
  - ura6-shuttle-cmp
  - ura6-shuttle-cdp
  - ura6-shuttle-cdata
  - ura6-shuttle-udp
  - ura6-shuttle-udata
  - ura6-shuttle-times
  - ura6-shuttle-matching
  - salvage-feedback-pools
  - salvage-feedback-routes
  - salvage-feedback-model
  - salvage-feedback-panel
  - salvage-feedback-assay
  - salvage-feedback-uracil
  - salvage-feedback-donor
  - salvage-feedback-compartment
  - salvage-feedback-separate
  - salvage-feedback-kinases
  - salvage-feedback-mutant
  - salvage-feedback-precursors
  - das2-id
  - das2-annotations
  - das2-partners
  - das2-reciprocal
  - das2-compartments
  - das2-gfp
  - das2-recovery
  - das2-kern
  - das2-earlier
  - das2-phenotype
  - das2-pools
  - das2-protein
  - das2-gtp
  - das2-atp
  - das2-cyt
  - das2-control
  - das2-eluate
  - das2-uprt
  - das2-copurified
  - das2-lysates
  - das2-lysatebase
  - das2-epitope
  - das2-daslevels
  - das2-urklevels
  - das2-assembly
  - das2-equation
  - das2-citation
  - das2-modelu
  - das2-modelc
  - das2-modelcmp
  - das2-release
  - das2-deletion
  - cdp-kinase-pair
  - cdp-kinase-km
  - cdp-kinase-relation
  - cdp-kinase-assay
  - cdp-kinase-histidine
  - cdp-kinase-minor
  - cdp-kinase-mass
  - cdp-kinase-readout
  - cdp-kinase-ions
  - cdp-kinase-brewer
  - cdp-kinase-commercial
  - fcy1-chem-metal
  - fcy1-chem-second
  - fcy1-chem-hpy
  - fcy1-chem-duc
  - fcy1-chem-geometry
  - fcy1-chem-paper
  - fcy1-chem-relay
  - fcy1-chem-calculation
  - fcy1-chem-nmr
  - fcy1-chem-preparation
  - fcy1-chem-kinetic
  - fcy1-chem-release
  - fcy1-chem-atlas
  - ura6-pocket-claim
  - ura6-pocket-panels
  - ura6-pocket-model
  - ura6-pocket-yeast
  - ura6-pocket-yeast2
  - ura6-pocket-species
  - ura6-pocket-bonds
  - ura6-pocket-inhibitor
  - ura6-pocket-cmp
  - ura6-pocket-transfer
  - ura6-pocket-coord
  - ura6-pocket-coord2
  - ura6-pocket-metal
  - ura6-pocket-mixed
  - ura6-pocket-archived
  - ura6-pocket-hybrid
  - ura6-pocket-amp
  - ura6-donor-identity
  - ura6-donor-preparation
  - ura6-donor-assignment
  - ura6-donor-acceptor
  - ura6-donor-rates
  - ura6-donor-class
  - ura6-donor-atpclass
  - ura6-donor-atp
  - ura6-donor-gtp
  - ura6-donor-ctp
  - ura6-donor-utp
  - ura6-donor-boundary
  - ura6-donor-metal
  - ura6-donor-inhibit
  - ura6-donor-locations
  - ura6-donor-specificity
  - pho8-pyrimidines-rny
  - pho8-pyrimidines-pho
  - pho8-pyrimidines-class
  - pho8-pyrimidines-compartment
  - pho8-pyrimidines-polymer
  - pho8-pyrimidines-isomers
  - pho8-pyrimidines-substrates
  - pho8-pyrimidines-products
  - pho8-pyrimidines-series
  - pho8-pyrimidines-three
  - pho8-pyrimidines-five
  - pho8-pyrimidines-missing
  - pho8-pyrimidines-nucleosides
  - pho8-pyrimidines-rny_loss
  - pho8-pyrimidines-rna_load
  - pho8-pyrimidines-controls
  - pho8-pyrimidines-tags
  - pho8-pyrimidines-route
  - pho8-pyrimidines-pools
  - pho8-pyrimidines-urh
  - pho8-pyrimidines-rescue
  - ynk1-cdp-template
  - ynk1-cdp-host
  - ynk1-cdp-isolation
  - ynk1-cdp-peaks
  - ynk1-cdp-atp
  - ynk1-cdp-pair
  - ynk1-cdp-curve
  - ynk1-cdp-conflict
  - ynk1-cdp-conditions
  - ynk1-cdp-ions
  - ynk1-cdp-inhibition
  - ynk1-cdp-cascade
  - ynk1-cdp-product
  - ynk1-cdp-thesis-design
  - ynk1-cdp-coupled-readout
  - fur4-feedback-fusion
  - fur4-feedback-dosage
  - fur4-feedback-ratio
  - fur4-feedback-baseline
  - fur4-feedback-uracil
  - fur4-feedback-cytosine
  - fur4-feedback-mixture
  - fur4-feedback-k272a
  - fur4-feedback-retention
  - fur4-feedback-assay
  - fur4-feedback-model
  - fur4-feedback-blot
  - fur4-feedback-rna
  - fur4-feedback-decay
  - fur4-feedback-deletion
  - fur4-feedback-fast
  - fur4-feedback-native
  - fur4-feedback-panel2
  - fur4-feedback-panel3
  - fur4-feedback-seron1
  - fur4-feedback-seron2
  - fur4-feedback-seron3
  - fur4-feedback-seron4
  - fur4-feedback-seron6
  - blondel-fui
  - blondel-stop
  - blondel-surface
  - blondel-pulse
  - blondel-distribution
  - blondel-fur
  - blondel-furstop
  - blondel-furpulse
  - blondel-blot
  - blondel-activity
  - blondel-variant
  - blondel-sorting
  - recycling-model
  - recycling-protein
  - recycling-pools
  - salvage-reporter-urk1
  - salvage-reporter-urk1ref
  - salvage-reporter-das2
  - salvage-reporter-das2ref
  - salvage-reporter-fur1
  - salvage-reporter-fur1ref
  - salvage-reporter-sites
  - salvage-reporter-dasrefsite
  - salvage-reporter-caution
  - ynk1-gdp-cam
  - ynk1-gdp-net
  - ynk1-gdp-gdp
  - ynk1-gdp-cmp
  - ynk1-gdp-model
  - ura6-udp-twice
  - ura6-udp-balance
  - ura6-udp-regen
  - ura6-udp-model
  - ura6-udp-pools
  - salvage-pairs-library
  - salvage-pairs-long
  - salvage-pairs-caution
  - salvage-pairs-urkclone
  - salvage-pairs-dasclone
  - cytidine-pool-strain
  - cytidine-pool-cdp
  - cytidine-pool-ctp
  - ura8-salvage-identity
  - ura8-salvage-reaction
  - ura8-salvage-strain
  - salvage-balance-29360
  - salvage-balance-27891
  - salvage-balance-27651
  - salvage-balance-24400
  - salvage-balance-29368
  - salvage-balance-24674
  - salvage-balance-27687
  - salvage-balance-79856
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The uridine comparison explicitly tested ATP and GTP. The cytidine observation
    omitted the donor. The intracellular nucleotide and nucleoside measurements during
    nitrogen starvation cannot establish what fraction of the released uridine was
    phosphorylated again.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  evidence_ids:
  - native
  - salvage-kinase-fur1-recovery
  - salvage-kinase-design
  - salvage-kinase-fur1-marker
  - salvage-kinase-classification
  - salvage-kinase-fur1-cutoff
  - salvage-kinase-earlier
  - salvage-kinase-ura6-recovery
  - salvage-kinase-ura6-marker
  - salvage-kinase-ura6-cutoff
  - salvage-kinase-urh1-recovery
  - salvage-kinase-urh1-cutoff
  - salvage-kinase-urk1-recovery
  - salvage-kinase-urk1-cutoff
  - salvage-kinase-udp-assay
  - salvage-kinase-comparison
  - salvage-kinase-preparation
  - salvage-kinase-inhibition
  - salvage-kinase-cdd1-recovery
  - salvage-kinase-fcy1-recovery
  - salvage-kinase-fcy1-marker
  - salvage-kinase-fcy1-cutoff
  - salvage-kinase-ynk1-recovery
  - salvage-kinase-ynk1-marker
  - salvage-kinase-ynk1-cutoff
  - salvage-kinase-ynk1-soluble
  - salvage-kinase-matrix-rule
  - salvage-kinase-ynk1-literature
  - salvage-kinase-core-list
  - salvage-kinase-ynk1-concordance
  - salvage-kinase-fcy2-recovery
  - salvage-kinase-fcy2-profile
  - salvage-kinase-fcy2-cutoff
  - salvage-kinase-fui1-recovery
  - salvage-kinase-fui1-marker
  - salvage-kinase-fui1-cutoff
  - salvage-kinase-fur4-recovery
  - salvage-kinase-fur4-coverage
  - salvage-kinase-ratios
  - salvage-kinase-training
  - salvage-kinase-raw-assignments
  - salvage-kinase-raw-maps
  - salvage-kinase-bait
  - salvage-kinase-comparison-list
  - salvage-kinase-earlier-profiles
  - salvage-kinase-earlier-markers
  - salvage-kinase-earlier-filter
  - urk1-extract-comparison
  - soc8-acceptor-comparison
  - cdp-cascade-identity
  - cdp-donor-and-acceptor
  - cdp-reaction-metadata
  - cdp-characterization-data
  - cdp-full-reaction-report
  - cdp-full-reaction-data
  - cdp-chromatography
  - cdp-replicates
  - cdp-downstream-control
  - cdp-downstream-deposit
  - fun26-id
  - fun26-where
  - fun26-assay
  - fun26-uptake
  - fun26-uo
  - fun26-surface
  - fun26-ph
  - fun26-ur
  - fun26-cy
  - fun26-zero
  - fun26-l390
  - fun26-f249
  - fun26-vm
  - fun26-move
  - fun26-nm
  - fun26-svm
  - fun26-filter
  - fun26-bulk
  - fun26-ueq
  - fun26-ceq
  - fun26-initial
  - fun26-time
  - fun26-mean
  - fun26-preparation
  - fun26-relative
  - fun26-comparator
  - fun26-dose
  - fun26-membrane
  - fun26-extract
  - fun26-donor
  - fun26-intermediate
  - fun26-control
  - kinase-map-cytidine
  - kinase-map-uridine
  - kinase-map-urk-protein
  - kinase-map-urk-template
  - kinase-map-urk-chain
  - kinase-map-urk-location
  - kinase-map-cmp
  - kinase-map-ump
  - kinase-map-ura-protein
  - kinase-map-ura-template
  - kinase-map-ura-chain
  - kinase-map-reverse
  - kinase-map-other
  - kinase-map-other-template
  - kinase-map-ura-location
  - kinase-check-path-urk
  - kinase-check-path-ura
  - kinase-check-human-set
  - kinase-check-human-adk
  - kinase-check-human-citations
  - kinase-check-cmp-set
  - kinase-check-cdp-set
  - kinase-check-adk-prep
  - kinase-check-thesis
  - kinase-check-study-1992
  - kinase-check-study-1993
  - turnover-PHM8
  - turnover-SDT1
  - turnover-strain
  - turnover-assay
  - turnover-signal
  - turnover-prior
  - turnover-construct
  - turnover-substrates
  - turnover-phmC
  - turnover-sdtC
  - turnover-cell
  - turnover-urhU
  - turnover-urhC
  - turnover-schemeU
  - turnover-schemeC
  - turnover-methods
  - turnover-phmU
  - turnover-phmRep
  - turnover-sdtMain
  - turnover-isomer
  - turnover-sdtUcond
  - turnover-sdtCcond
  - turnover-metalPh
  - turnover-metalSd
  - turnover-RHEA-29360substrates
  - turnover-RHEA-29360products
  - turnover-RHEA-29368substrates
  - turnover-RHEA-29368products
  - turnover-scheme
  - turnover-kinetics
  - turnover-single
  - turnover-gene-PHM8
  - turnover-gene-SDT1
  - turnover-lookup-1333436
  - turnover-lookup-8391780
  - turnover-donor-search
  - turnover-mouse-kinase
  - ura6-shuttle-shuttle
  - ura6-shuttle-cytidine
  - ura6-shuttle-uridine
  - ura6-shuttle-metadata
  - ura6-shuttle-method
  - ura6-shuttle-cmp
  - ura6-shuttle-cdp
  - ura6-shuttle-cdata
  - ura6-shuttle-udp
  - ura6-shuttle-udata
  - ura6-shuttle-times
  - ura6-shuttle-matching
  - salvage-feedback-pools
  - salvage-feedback-routes
  - salvage-feedback-model
  - salvage-feedback-panel
  - salvage-feedback-assay
  - salvage-feedback-uracil
  - salvage-feedback-donor
  - salvage-feedback-compartment
  - salvage-feedback-separate
  - salvage-feedback-kinases
  - salvage-feedback-mutant
  - salvage-feedback-precursors
  - das2-id
  - das2-annotations
  - das2-partners
  - das2-reciprocal
  - das2-compartments
  - das2-gfp
  - das2-recovery
  - das2-kern
  - das2-earlier
  - das2-phenotype
  - das2-pools
  - das2-protein
  - das2-gtp
  - das2-atp
  - das2-cyt
  - das2-control
  - das2-eluate
  - das2-uprt
  - das2-copurified
  - das2-lysates
  - das2-lysatebase
  - das2-epitope
  - das2-daslevels
  - das2-urklevels
  - das2-assembly
  - das2-equation
  - das2-citation
  - das2-modelu
  - das2-modelc
  - das2-modelcmp
  - das2-release
  - das2-deletion
  - cdp-kinase-pair
  - cdp-kinase-km
  - cdp-kinase-relation
  - cdp-kinase-assay
  - cdp-kinase-histidine
  - cdp-kinase-minor
  - cdp-kinase-mass
  - cdp-kinase-readout
  - cdp-kinase-ions
  - cdp-kinase-brewer
  - cdp-kinase-commercial
  - fcy1-chem-metal
  - fcy1-chem-second
  - fcy1-chem-hpy
  - fcy1-chem-duc
  - fcy1-chem-geometry
  - fcy1-chem-paper
  - fcy1-chem-relay
  - fcy1-chem-calculation
  - fcy1-chem-nmr
  - fcy1-chem-preparation
  - fcy1-chem-kinetic
  - fcy1-chem-release
  - fcy1-chem-atlas
  - ura6-pocket-claim
  - ura6-pocket-panels
  - ura6-pocket-model
  - ura6-pocket-yeast
  - ura6-pocket-yeast2
  - ura6-pocket-species
  - ura6-pocket-bonds
  - ura6-pocket-inhibitor
  - ura6-pocket-cmp
  - ura6-pocket-transfer
  - ura6-pocket-coord
  - ura6-pocket-coord2
  - ura6-pocket-metal
  - ura6-pocket-mixed
  - ura6-pocket-archived
  - ura6-pocket-hybrid
  - ura6-pocket-amp
  - ura6-donor-identity
  - ura6-donor-preparation
  - ura6-donor-assignment
  - ura6-donor-acceptor
  - ura6-donor-rates
  - ura6-donor-class
  - ura6-donor-atpclass
  - ura6-donor-atp
  - ura6-donor-gtp
  - ura6-donor-ctp
  - ura6-donor-utp
  - ura6-donor-boundary
  - ura6-donor-metal
  - ura6-donor-inhibit
  - ura6-donor-locations
  - ura6-donor-specificity
  - pho8-pyrimidines-rny
  - pho8-pyrimidines-pho
  - pho8-pyrimidines-class
  - pho8-pyrimidines-compartment
  - pho8-pyrimidines-polymer
  - pho8-pyrimidines-isomers
  - pho8-pyrimidines-substrates
  - pho8-pyrimidines-products
  - pho8-pyrimidines-series
  - pho8-pyrimidines-three
  - pho8-pyrimidines-five
  - pho8-pyrimidines-missing
  - pho8-pyrimidines-nucleosides
  - pho8-pyrimidines-rny_loss
  - pho8-pyrimidines-rna_load
  - pho8-pyrimidines-controls
  - pho8-pyrimidines-tags
  - pho8-pyrimidines-route
  - pho8-pyrimidines-pools
  - pho8-pyrimidines-urh
  - pho8-pyrimidines-rescue
  - ynk1-cdp-template
  - ynk1-cdp-host
  - ynk1-cdp-isolation
  - ynk1-cdp-peaks
  - ynk1-cdp-atp
  - ynk1-cdp-pair
  - ynk1-cdp-curve
  - ynk1-cdp-conflict
  - ynk1-cdp-conditions
  - ynk1-cdp-ions
  - ynk1-cdp-inhibition
  - ynk1-cdp-cascade
  - ynk1-cdp-product
  - ynk1-cdp-thesis-design
  - ynk1-cdp-coupled-readout
  - fur4-feedback-fusion
  - fur4-feedback-dosage
  - fur4-feedback-ratio
  - fur4-feedback-baseline
  - fur4-feedback-uracil
  - fur4-feedback-cytosine
  - fur4-feedback-mixture
  - fur4-feedback-k272a
  - fur4-feedback-retention
  - fur4-feedback-assay
  - fur4-feedback-model
  - fur4-feedback-blot
  - fur4-feedback-rna
  - fur4-feedback-decay
  - fur4-feedback-deletion
  - fur4-feedback-fast
  - fur4-feedback-native
  - fur4-feedback-panel2
  - fur4-feedback-panel3
  - fur4-feedback-seron1
  - fur4-feedback-seron2
  - fur4-feedback-seron3
  - fur4-feedback-seron4
  - fur4-feedback-seron6
  - blondel-fui
  - blondel-stop
  - blondel-surface
  - blondel-pulse
  - blondel-distribution
  - blondel-fur
  - blondel-furstop
  - blondel-furpulse
  - blondel-blot
  - blondel-activity
  - blondel-variant
  - blondel-sorting
  - recycling-gdp
  - recycling-atp
  - recycling-gtp
  - recycling-adp
  - recycling-model
  - recycling-pools
  - recycling-protein
  - recycling-ranking
  - recycling-side1
  - recycling-side2
  - recycling-gtpcmp
  - recycling-relay
  - recycling-atpcy
  - recycling-carbon
  - recycling-cascade
  - recycling-enzymes
  - salvage-reporter-urk1
  - salvage-reporter-urk1ref
  - salvage-reporter-das2
  - salvage-reporter-das2ref
  - salvage-reporter-fur1
  - salvage-reporter-fur1ref
  - salvage-reporter-sites
  - salvage-reporter-dasrefsite
  - salvage-reporter-caution
  - salvage-reporter-tag
  - salvage-reporter-dasstrains
  - salvage-reporter-urkstrains
  - salvage-reporter-asym
  - salvage-reporter-replicates
  - salvage-reporter-fd
  - salvage-reporter-fu
  - salvage-reporter-lysate
  - salvage-reporter-conditions
  - salvage-reporter-furint
  - salvage-reporter-furstats
  - salvage-reporter-bounds
  - ura6-1990-figure5
  - recombinant-ura6-gtp-system
  - gtp-cmp-hplc-timecourse
  - ynk1-gdp-cam
  - ynk1-gdp-net
  - ynk1-gdp-gdp
  - ynk1-gdp-cmp
  - ynk1-gdp-model
  - ynk1-gdp-active
  - ynk1-gdp-wt
  - ynk1-gdp-discharge
  - ynk1-gdp-limit
  - ynk1-gdp-old
  - ynk1-gdp-src
  - ynk1-gdp-tag
  - ynk1-gdp-mixed
  - ynk1-gdp-graph
  - ynk1-gdp-doses
  - ynk1-gdp-ratios
  - ynk1-gdp-depgdp
  - ynk1-gdp-depcdp
  - ynk1-gdp-depcmp
  - ynk1-gdp-hist
  - ynk1-gdp-panel
  - ynk1-gdp-tracer
  - ynk1-gdp-cdp
  - ynk1-phosphorylation
  - salvage-soc8-lane-panel
  - ura6-udp-prep
  - ura6-udp-salvage
  - ura6-udp-twice
  - ura6-udp-regen
  - ura6-udp-balance
  - ura6-udp-utp
  - ura6-udp-rank
  - ura6-udp-acceptor
  - ura6-udp-km
  - ura6-udp-gene
  - ura6-udp-ynk
  - ura6-udp-model
  - ura6-udp-pools
  - ura6-udp-trace
  - ura6-udp-methods
  - ura6-udp-plot
  - ura6-udp-meta
  - ura6-udp-long
  - ura6-udp-compiled
  - ura6-udp-calc
  - salvage-pairs-screen
  - salvage-pairs-retest
  - salvage-pairs-furtest
  - salvage-pairs-historic
  - salvage-pairs-orthogonal
  - salvage-pairs-library
  - salvage-pairs-long
  - salvage-pairs-caution
  - salvage-pairs-affinity
  - salvage-pairs-capture
  - salvage-pairs-furcapture
  - salvage-pairs-availability
  - salvage-pairs-contacts
  - salvage-pairs-daspos
  - salvage-pairs-urkpos
  - salvage-pairs-kinase
  - salvage-pairs-urkloss
  - salvage-pairs-dasloss
  - salvage-pairs-furloss
  - salvage-pairs-comparison
  - salvage-pairs-labels
  - salvage-pairs-daspoint
  - salvage-pairs-urkpoint
  - salvage-pairs-model
  - salvage-pairs-cutoff
  - salvage-pairs-roles
  - salvage-pairs-replicates
  - salvage-pairs-prior
  - salvage-pairs-urkclone
  - salvage-pairs-dasclone
  - salvage-pairs-historical
  - salvage-atp-cmp-equation
  - 1992-positive-abstract
  - cytidine-pool-strain
  - cytidine-pool-scheme
  - cytidine-pool-readout
  - cytidine-pool-budget
  - cytidine-pool-cmp-cost
  - cytidine-pool-pool
  - cytidine-pool-ump-cost
  - cytidine-pool-cdp
  - cytidine-pool-ctp
  - ura8-salvage-induction
  - ura8-salvage-blot
  - ura8-salvage-tag
  - ura8-salvage-strain
  - ura8-salvage-identity
  - ura8-salvage-reaction
  - ura8-salvage-metal
  - ura8-salvage-purified
  - ura8-salvage-kinetics
  - ura8-salvage-magnesium
  - ura8-salvage-activation
  - ura8-salvage-inhibition
  - ura8-salvage-role-chebi-46398
  - ura8-salvage-role-chebi-58359
  - ura8-salvage-role-chebi-30616
  - ura8-salvage-role-chebi-15377
  - ura8-salvage-role-chebi-37563
  - ura8-salvage-role-chebi-29985
  - ura8-salvage-role-chebi-456216
  - ura8-salvage-role-chebi-43474
  - ura8-salvage-role-chebi-15378
  - ura8-salvage-net
  - ura8-salvage-precursors
  - ura8-salvage-udp
  - ura8-salvage-donor
  - ura8-salvage-pair
  - salvage-balance-29360
  - salvage-balance-27891
  - salvage-balance-27651
  - salvage-balance-24400
  - salvage-balance-29368
  - salvage-balance-24674
  - salvage-balance-27687
  - salvage-balance-79856
  - ynk1-compartments
  - ura6-1990-assay
  - salvage-ura6-caution
  dimensions:
  - name: evidence_tier
    value: Directed reactions and measured products
    definition: The phosphate positions follow from the chemical identifiers. Uridine
      kinase assays and whole-cell metabolite changes provide different kinds of evidence
      for the proposed sequence.
    evidence_ids:
    - salvage-balance-29360
    - salvage-balance-27891
    - salvage-balance-27651
    - salvage-balance-24400
    - salvage-balance-29368
    - salvage-balance-24674
    - salvage-balance-27687
    - salvage-balance-79856
    - das2-gtp
    - das2-atp
    - das2-cyt
    - das2-eluate
    - pho8-pyrimidines-three
    - pho8-pyrimidines-five
    - pho8-pyrimidines-nucleosides
    - ynk1-phosphorylation
    - ynk1-compartments
    - ura6-1990-assay
    - recombinant-ura6-gtp-system
    - salvage-ura6-caution
  - name: taxon_condition
    value: Yeast enzyme preparations and nitrogen starvation
    definition: The purified preparations and lysate experiments do not trace vacuolar
      breakdown products. The yeast starvation time course cannot establish a shared
      uridine pool or quantify its delivery to a kinase.
    evidence_ids:
    - das2-gtp
    - das2-atp
    - das2-cyt
    - das2-eluate
    - pho8-pyrimidines-three
    - pho8-pyrimidines-five
    - pho8-pyrimidines-nucleosides
    - ynk1-phosphorylation
    - ynk1-compartments
    - ura6-1990-assay
    - recombinant-ura6-gtp-system
    - salvage-ura6-caution
  - name: source_object
    value: Phosphate position and phosphate donor
    definition: I compared the directional Rhea sides and compound accessions, including
      3′-UMP and 5′-UMP. The separate cytidine observation does not name its phosphate
      donor.
    evidence_ids:
    - salvage-balance-29360
    - salvage-balance-27891
    - salvage-balance-27651
    - salvage-balance-24400
    - salvage-balance-29368
    - salvage-balance-24674
    - salvage-balance-27687
    - salvage-balance-79856
  - name: component_role
    value: Hydrolysis, rephosphorylation and GDP recycling
    definition: Uridine is a possible intermediate between hydrolysis and UMP formation.
      GDP phosphorylation could replenish GTP. Neither cancellation establishes a
      physical handoff or the relative rates of the contributing reactions.
    evidence_ids:
    - salvage-balance-29360
    - salvage-balance-27891
    - salvage-balance-27651
    - salvage-balance-24400
    - salvage-balance-29368
    - salvage-balance-24674
    - salvage-balance-27687
    - salvage-balance-79856
    - das2-gtp
    - das2-atp
    - das2-cyt
    - das2-eluate
    - pho8-pyrimidines-three
    - pho8-pyrimidines-five
    - pho8-pyrimidines-nucleosides
    - ynk1-phosphorylation
    - ynk1-compartments
    - ura6-1990-assay
    - recombinant-ura6-gtp-system
    - salvage-ura6-caution
  details: Starting at 5′-UMP, the two proposed steps would consume water and GTP
    and release phosphate, GDP and a proton, with no net UMP synthesis. Starting at
    3′-UMP adds consumption of one 3′-UMP and production of one 5′-UMP to that balance.
    Phosphate is released and a different phosphate is supplied. The two steps do
    not describe a direct relocation of the original phosphate. In a separate route,
    one Ura6 turnover with ATP could instead consume the newly made 5′-UMP and yield
    UDP.
- assessment_id: remaining-gaps
  area: completeness
  topic: Reassessment of previous findings and remaining evidence gaps
  outcome: concern
  summary: A net expenditure of ATP can arise by recycling GDP after GTP donation.
    The same products therefore leave the immediate donor and the identity of the
    catalyst uncertain. The conflicting Ura6 results still require enzyme-specific
    evidence.
  target_ids:
  - gomodel:YeastPathways_YEAST-RNT-SALV
  evidence_ids:
  - native
  - salvage-kinase-fur1-recovery
  - salvage-kinase-design
  - salvage-kinase-fur1-marker
  - salvage-kinase-classification
  - salvage-kinase-fur1-cutoff
  - salvage-kinase-earlier
  - salvage-kinase-ura6-recovery
  - salvage-kinase-ura6-marker
  - salvage-kinase-ura6-cutoff
  - salvage-kinase-urh1-recovery
  - salvage-kinase-urh1-cutoff
  - salvage-kinase-urk1-recovery
  - salvage-kinase-urk1-cutoff
  - salvage-kinase-udp-assay
  - salvage-kinase-comparison
  - salvage-kinase-preparation
  - salvage-kinase-inhibition
  - salvage-kinase-cdd1-recovery
  - salvage-kinase-fcy1-recovery
  - salvage-kinase-fcy1-marker
  - salvage-kinase-fcy1-cutoff
  - salvage-kinase-ynk1-recovery
  - salvage-kinase-ynk1-marker
  - salvage-kinase-ynk1-cutoff
  - salvage-kinase-ynk1-soluble
  - salvage-kinase-matrix-rule
  - salvage-kinase-ynk1-literature
  - salvage-kinase-core-list
  - salvage-kinase-ynk1-concordance
  - salvage-kinase-fcy2-recovery
  - salvage-kinase-fcy2-profile
  - salvage-kinase-fcy2-cutoff
  - salvage-kinase-fui1-recovery
  - salvage-kinase-fui1-marker
  - salvage-kinase-fui1-cutoff
  - salvage-kinase-fur4-recovery
  - salvage-kinase-fur4-coverage
  - salvage-kinase-ratios
  - salvage-kinase-training
  - salvage-kinase-raw-assignments
  - salvage-kinase-raw-maps
  - salvage-kinase-bait
  - salvage-kinase-comparison-list
  - salvage-kinase-earlier-profiles
  - salvage-kinase-earlier-markers
  - salvage-kinase-earlier-filter
  - predecessor
  - urk1-extract-comparison
  - soc8-acceptor-comparison
  - cdp-cascade-identity
  - cdp-donor-and-acceptor
  - cdp-reaction-metadata
  - cdp-characterization-data
  - cdp-full-reaction-report
  - cdp-full-reaction-data
  - cdp-chromatography
  - cdp-replicates
  - cdp-downstream-control
  - cdp-downstream-deposit
  - fun26-extract
  - fun26-donor
  - fun26-intermediate
  - fun26-control
  - fun26-cy
  - fun26-ceq
  - fun26-surface
  - kinase-map-cytidine
  - kinase-map-uridine
  - kinase-map-urk-protein
  - kinase-map-urk-template
  - kinase-map-urk-chain
  - kinase-map-urk-location
  - kinase-map-cmp
  - kinase-map-ump
  - kinase-map-ura-protein
  - kinase-map-ura-template
  - kinase-map-ura-chain
  - kinase-map-reverse
  - kinase-map-other
  - kinase-map-other-template
  - kinase-map-ura-location
  - kinase-check-path-urk
  - kinase-check-path-ura
  - kinase-check-human-set
  - kinase-check-human-adk
  - kinase-check-human-citations
  - kinase-check-cmp-set
  - kinase-check-cdp-set
  - kinase-check-adk-prep
  - kinase-check-thesis
  - kinase-check-study-1992
  - kinase-check-study-1993
  - turnover-schemeC
  - turnover-urhC
  - turnover-phmC
  - turnover-sdtC
  - turnover-single
  - turnover-donor-search
  - turnover-mouse-kinase
  - turnover-strain
  - turnover-assay
  - turnover-signal
  - turnover-sdtCcond
  - turnover-lookup-1333436
  - turnover-lookup-8391780
  - ura6-shuttle-shuttle
  - ura6-shuttle-cytidine
  - ura6-shuttle-uridine
  - ura6-shuttle-metadata
  - ura6-shuttle-method
  - ura6-shuttle-cmp
  - ura6-shuttle-cdp
  - ura6-shuttle-cdata
  - ura6-shuttle-udp
  - ura6-shuttle-udata
  - ura6-shuttle-times
  - ura6-shuttle-matching
  - salvage-feedback-routes
  - salvage-feedback-model
  - salvage-feedback-panel
  - salvage-feedback-kinases
  - salvage-feedback-mutant
  - das2-gtp
  - das2-cyt
  - das2-atp
  - das2-eluate
  - das2-daslevels
  - das2-modelu
  - das2-modelc
  - das2-modelcmp
  - das2-release
  - cdp-kinase-pair
  - cdp-kinase-km
  - cdp-kinase-readout
  - cdp-kinase-ions
  - cdp-kinase-commercial
  - cdp-kinase-brewer
  - cytidine-product-series
  - fcy1-chem-release
  - fcy1-chem-kinetic
  - ura6-pocket-claim
  - ura6-pocket-panels
  - ura6-pocket-model
  - ura6-pocket-yeast
  - ura6-pocket-yeast2
  - ura6-pocket-species
  - ura6-pocket-bonds
  - ura6-pocket-inhibitor
  - ura6-pocket-cmp
  - ura6-pocket-transfer
  - ura6-pocket-coord
  - ura6-pocket-coord2
  - ura6-pocket-metal
  - ura6-pocket-mixed
  - ura6-pocket-archived
  - ura6-donor-identity
  - ura6-donor-preparation
  - ura6-donor-assignment
  - ura6-donor-acceptor
  - ura6-donor-rates
  - ura6-donor-class
  - ura6-donor-atpclass
  - ura6-donor-atp
  - ura6-donor-gtp
  - ura6-donor-ctp
  - ura6-donor-utp
  - ura6-donor-boundary
  - ura6-donor-metal
  - ura6-donor-inhibit
  - ura6-donor-locations
  - ura6-donor-specificity
  - pho8-pyrimidines-rny
  - pho8-pyrimidines-pho
  - pho8-pyrimidines-class
  - pho8-pyrimidines-compartment
  - pho8-pyrimidines-polymer
  - pho8-pyrimidines-isomers
  - pho8-pyrimidines-substrates
  - pho8-pyrimidines-products
  - pho8-pyrimidines-series
  - pho8-pyrimidines-three
  - pho8-pyrimidines-five
  - pho8-pyrimidines-missing
  - pho8-pyrimidines-nucleosides
  - pho8-pyrimidines-rny_loss
  - pho8-pyrimidines-rna_load
  - pho8-pyrimidines-controls
  - pho8-pyrimidines-tags
  - pho8-pyrimidines-route
  - pho8-pyrimidines-pools
  - pho8-pyrimidines-urh
  - pho8-pyrimidines-rescue
  - ynk1-cdp-template
  - ynk1-cdp-host
  - ynk1-cdp-isolation
  - ynk1-cdp-peaks
  - ynk1-cdp-atp
  - ynk1-cdp-pair
  - ynk1-cdp-curve
  - ynk1-cdp-conflict
  - ynk1-cdp-conditions
  - ynk1-cdp-ions
  - ynk1-cdp-inhibition
  - ynk1-cdp-cascade
  - ynk1-cdp-product
  - ynk1-cdp-thesis-design
  - ynk1-cdp-coupled-readout
  - fur4-feedback-fusion
  - fur4-feedback-dosage
  - fur4-feedback-ratio
  - fur4-feedback-baseline
  - fur4-feedback-uracil
  - fur4-feedback-cytosine
  - fur4-feedback-mixture
  - fur4-feedback-k272a
  - fur4-feedback-retention
  - fur4-feedback-assay
  - fur4-feedback-model
  - fur4-feedback-blot
  - fur4-feedback-rna
  - fur4-feedback-decay
  - fur4-feedback-deletion
  - fur4-feedback-fast
  - fur4-feedback-native
  - fur4-feedback-panel2
  - fur4-feedback-panel3
  - fur4-feedback-seron1
  - fur4-feedback-seron2
  - fur4-feedback-seron3
  - fur4-feedback-seron4
  - fur4-feedback-seron6
  - kurtz-urk1-kinase-donor
  - kohno-native-yeast-atp-cmp
  - salvage-soc8-series
  - salvage-cmp-donor-unknown
  - recombinant-ura6-gtp-system
  - blondel-pulse
  - blondel-distribution
  - blondel-blot
  - recycling-carbon
  - recycling-side1
  - recycling-side2
  - recycling-atpcy
  - recycling-gtpcmp
  - recycling-relay
  - recycling-model
  - recycling-pools
  - recycling-protein
  - recycling-ranking
  - recycling-gtp
  - recycling-gdp
  - recycling-cascade
  - recycling-enzymes
  - recycling-adp
  - recycling-atp
  - gtp-cmp-hplc-timecourse
  - 1992-positive-abstract
  - salvage-reporter-urk1
  - salvage-reporter-urk1ref
  - salvage-reporter-das2
  - salvage-reporter-das2ref
  - salvage-reporter-fur1
  - salvage-reporter-fur1ref
  - salvage-reporter-sites
  - salvage-reporter-dasrefsite
  - salvage-reporter-caution
  - salvage-reporter-tag
  - salvage-reporter-dasstrains
  - salvage-reporter-urkstrains
  - salvage-reporter-asym
  - salvage-reporter-replicates
  - salvage-reporter-fd
  - salvage-reporter-fu
  - salvage-reporter-lysate
  - salvage-reporter-conditions
  - salvage-reporter-furint
  - salvage-reporter-furstats
  - salvage-reporter-bounds
  - das2-control
  - das2-lysates
  - das2-epitope
  - das2-urklevels
  - ura6-1990-figure5
  - ynk1-gdp-cam
  - ynk1-gdp-net
  - ynk1-gdp-gdp
  - ynk1-gdp-cmp
  - ynk1-gdp-model
  - ynk1-gdp-active
  - ynk1-gdp-wt
  - ynk1-gdp-discharge
  - ynk1-gdp-limit
  - ynk1-gdp-old
  - ynk1-gdp-src
  - ynk1-gdp-tag
  - ynk1-gdp-mixed
  - ynk1-gdp-graph
  - ynk1-gdp-doses
  - ynk1-gdp-ratios
  - ynk1-gdp-depgdp
  - ynk1-gdp-depcdp
  - ynk1-gdp-depcmp
  - ynk1-gdp-hist
  - ynk1-gdp-panel
  - ynk1-gdp-tracer
  - ynk1-gdp-cdp
  - ynk1-phosphorylation
  - ura6-udp-prep
  - salvage-soc8-lane-panel
  - ura6-udp-salvage
  - ura6-udp-methods
  - ura6-udp-compiled
  - ura6-udp-plot
  - ura6-udp-rank
  - ura6-udp-gene
  - das2-assembly
  - das2-copurified
  - salvage-atp-cmp-equation
  - salvage-pairs-kinase
  - salvage-pairs-urkloss
  - salvage-pairs-dasloss
  - salvage-pairs-furloss
  - salvage-pairs-comparison
  - salvage-pairs-model
  - cytidine-pool-scheme
  - cytidine-pool-budget
  - cytidine-pool-cmp-cost
  - ura8-salvage-activation
  - ura8-salvage-net
  - ura8-salvage-precursors
  - ura8-salvage-donor
  - salvage-balance-29360
  - salvage-balance-27891
  - salvage-balance-27651
  - salvage-balance-24400
  - salvage-balance-29368
  - salvage-balance-24674
  - salvage-balance-27687
  - salvage-balance-79856
  - ynk1-compartments
  - ura6-1990-assay
  - salvage-ura6-caution
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: All 309 links and the additional 17 links resolve. Seventeen coefficients
    and two descriptions changed in the edge export. The nodes, detailed reactions
    and eight mappings are unchanged.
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
  description: YeastCyc and GO-CAM fact 24 assign the GTP-dependent cytidine reaction
    to Urk1. The yeast extract experiment supplied ATP. The inferred yeast Reactome
    event also pairs cytidine with ATP. The GTP-dependent cytidine experiment used
    E. coli uridine kinase.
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
  - mechanistic_edges[id=edge-025]
  - mechanistic_edges[id=cytidine-entry-to-gtp-proposal]
  - mechanistic_edges[id=gtp-cytidine-to-cmp-kinase]
  - mechanistic_edges[id=edge-031]
  - mechanistic_edges[id=location-072f393379b1]
  - mechanistic_edges[id=urk1-inferred-cytosol]
  - mechanistic_edges[id=fun26-cytidine-to-phosphorylation]
  - mechanistic_edges[id=fun26-cytidine-uptake]
  - references[id=PMID:29565807]
  - mechanistic_edges[id=edge-057]
  - mechanistic_edges[id=cytidine-atp-phosphorylation-cytosol]
  - references[id=Reactome:R-SCE-8954327]
  - references[id=Reactome:R-HSA-8954322]
  - references[id=UniProtKB:P27515]
  - mechanistic_edges[id=cmp-hydrolysis-nucleoside]
  - mechanistic_edges[id=cmp-hydrolysis-to-cdd1]
  - mechanistic_edges[id=edge-030]
  - mechanistic_edges[id=gtp-cmp-role-37565]
  - mechanistic_edges[id=das2-gtp-uridine]
  - mechanistic_edges[id=das2-atp-uridine]
  - mechanistic_edges[id=das2-atp-cytidine]
  - mechanistic_edges[id=das2-urk1-gtp-uridine]
  - references[id=PMID:2169608]
  - references[id=hdl:1807/105127]
  - references[id=UniProtKB:Q12084]
  - references[id=DOI:10.5281/zenodo.14210050]
  - references[id=RHEA:27651]
  - mechanistic_edges[id=edge-014]
  - mechanistic_edges[id=pyrimidine-curated-006]
  - mechanistic_edges[id=edge-048]
  - mechanistic_edges[id=pyrimidine-curated-007]
  - mechanistic_edges[id=ura6-ump-other-donors]
  - mechanistic_edges[id=ura6-alt-input-ump]
  - mechanistic_edges[id=ura6-alt-input-gtp]
  - mechanistic_edges[id=ura6-alt-output-gdp]
  - mechanistic_edges[id=ura6-alt-output-udp]
  - references[id=PMID:8391780]
  - references[id=DOI:10.1006/abbi.1993.1339]
  - reactions[id=GO:0019205]
  - mechanistic_edges[id=pho8-uridine-to-fun26]
  - mechanistic_edges[id=three-ump-uridine]
  - references[id=DOI:10.15252/embj.201489083]
  - reactions[id=RHEA:27687]
  - references[id=RHEA:27687]
  - mechanistic_edges[id=ynk1-phosphorylates-gdp]
  - mechanistic_edges[id=gdp-phosphorylation-cytosol]
  - mechanistic_edges[id=edge-066]
  - mechanistic_edges[id=urk1-reference-product]
  - mechanistic_edges[id=das2-reference-product]
  - mechanistic_edges[id=fur1-reference-product]
  - mechanistic_edges[id=urk1-das2-abundance]
  - mechanistic_edges[id=fur1-das2-abundance]
  - mechanistic_edges[id=fur1-urk1-abundance]
  - participants[id=Entrez:855746]
  - participants[id=Entrez:851583]
  - participants[id=Entrez:856529]
  - references[id=Entrez:855746]
  - references[id=Entrez:851583]
  - references[id=Entrez:856529]
  - references[id=PMID:37080200]
  - references[id=DOI:10.17632/w8jtmnszd9.2]
  - mechanistic_edges[id=cmp-from-atp-cytidine-to-ura6]
  - mechanistic_edges[id=urk1-lysate-uridine-kinase]
  - mechanistic_edges[id=das2-lysate-uridine-kinase]
  - mechanistic_edges[id=fur1-lysate-uridine-kinase]
  - mechanistic_edges[id=das2-allele-urk1-abundance]
  - mechanistic_edges[id=das2-urk1-uracil]
  - mechanistic_edges[id=das2-gtp-to-ura6]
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
  - entry-urk1
  - entry-urk1-import
  - entry-sgd-gtp
  - entry-sgd-pathway
  - salvage-kinase-design
  - salvage-kinase-urk1-recovery
  - salvage-kinase-urk1-cutoff
  - salvage-kinase-earlier
  - salvage-kinase-earlier-profiles
  - salvage-kinase-earlier-filter
  - salvage-kinase-raw-assignments
  - salvage-kinase-raw-maps
  - urk1-extract-comparison
  - cdp-cascade-identity
  - cdp-donor-and-acceptor
  - cdp-reaction-metadata
  - cdp-replicates
  - fun26-extract
  - fun26-donor
  - fun26-intermediate
  - fun26-control
  - fun26-cy
  - fun26-ceq
  - fun26-surface
  - kinase-map-cytidine
  - kinase-map-uridine
  - kinase-map-urk-protein
  - kinase-map-urk-template
  - kinase-map-urk-chain
  - kinase-map-urk-location
  - kinase-check-path-urk
  - turnover-schemeC
  - turnover-urhC
  - turnover-phmC
  - turnover-sdtC
  - turnover-single
  - turnover-donor-search
  - turnover-mouse-kinase
  - ura6-shuttle-shuttle
  - ura6-shuttle-cytidine
  - ura6-shuttle-metadata
  - ura6-shuttle-cdata
  - ura6-shuttle-matching
  - das2-id
  - das2-annotations
  - das2-kern
  - das2-protein
  - das2-gtp
  - das2-atp
  - das2-cyt
  - das2-control
  - das2-eluate
  - das2-copurified
  - das2-lysates
  - das2-epitope
  - das2-daslevels
  - das2-urklevels
  - das2-citation
  - das2-modelu
  - das2-modelc
  - das2-release
  - cdp-kinase-pair
  - fcy1-chem-kinetic
  - fcy1-chem-release
  - ura6-donor-identity
  - ura6-donor-preparation
  - ura6-donor-assignment
  - ura6-donor-acceptor
  - ura6-donor-rates
  - ura6-donor-gtp
  - ura6-donor-boundary
  - pho8-pyrimidines-isomers
  - pho8-pyrimidines-five
  - pho8-pyrimidines-missing
  - pho8-pyrimidines-pools
  - pho8-pyrimidines-nucleosides
  - recycling-carbon
  - recycling-side1
  - recycling-side2
  - recycling-atpcy
  - recycling-gtpcmp
  - recycling-relay
  - recycling-model
  - recycling-pools
  - das2-modelcmp
  - recycling-protein
  - recycling-ranking
  - recycling-gtp
  - recycling-gdp
  - salvage-reporter-urk1
  - salvage-reporter-urk1ref
  - salvage-reporter-das2
  - salvage-reporter-das2ref
  - salvage-reporter-fur1
  - salvage-reporter-fur1ref
  - salvage-reporter-sites
  - salvage-reporter-dasrefsite
  - salvage-reporter-caution
  - salvage-reporter-tag
  - salvage-reporter-dasstrains
  - salvage-reporter-urkstrains
  - salvage-reporter-asym
  - salvage-reporter-replicates
  - salvage-reporter-fd
  - salvage-reporter-fu
  - salvage-reporter-lysate
  - salvage-reporter-conditions
  - salvage-reporter-furint
  - salvage-reporter-furstats
  - salvage-reporter-bounds
  - ynk1-gdp-tracer
  - ynk1-gdp-mixed
  - ynk1-gdp-cmp
  - ynk1-gdp-gdp
  - ynk1-gdp-model
  - ura6-udp-salvage
  - ura6-udp-trace
  - das2-assembly
  - salvage-pairs-kinase
  - salvage-pairs-urkloss
  - salvage-pairs-dasloss
  - salvage-pairs-furloss
  - salvage-pairs-comparison
  - salvage-pairs-capture
  - salvage-pairs-furcapture
  - salvage-pairs-retest
  - salvage-pairs-orthogonal
  - salvage-pairs-daspoint
  - salvage-pairs-model
  - cytidine-pool-strain
  - cytidine-pool-scheme
  - ura8-salvage-activation
  - ura8-salvage-kinetics
  - ura8-salvage-reaction
  - salvage-balance-27651
  - salvage-balance-29368
  - salvage-balance-24674
  - salvage-balance-27687
  - ynk1-phosphorylation
  - ynk1-compartments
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
  - repository: CultureBotAI/PathwayMech
    review_id: 20261219T193648Z-yeast-cytidine-entry-and-kinase-specificity
    finding_id: gtp-cytidine-catalyst
  - repository: CultureBotAI/PathwayMech
    review_id: 20261220T103054Z-yeast-pyrimidine-entry-and-donor-assignments
    finding_id: gtp-cytidine-catalyst
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T082346Z-yeast-pyrimidine-competition-and-kinase-locations
    finding_id: gtp-cytidine-catalyst
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T091847Z-yeast-ura6-cdp-detection
    finding_id: gtp-cytidine-catalyst
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T155635Z-yeast-fun26
    finding_id: gtp-cytidine-catalyst
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T172933Z-yeast-pyrimidine-kinase-inference
    finding_id: gtp-cytidine-catalyst
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T232704Z-yeast-pyrimidine-turnover
    finding_id: gtp-cytidine-catalyst
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T021609Z-yeast-ura6-donor-recycling
    finding_id: gtp-cytidine-catalyst
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T065959Z-yeast-pyrimidine-feedback
    finding_id: gtp-cytidine-catalyst
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T095338Z-yeast-das2-uridine
    finding_id: gtp-cytidine-catalyst
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T163128Z-yeast-ynk1-cdp
    finding_id: gtp-cytidine-catalyst
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T181711Z-yeast-fcy1-deamination
    finding_id: gtp-cytidine-catalyst
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T013346Z-yeast-ura6-structure
    finding_id: gtp-cytidine-catalyst
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T093042Z-yeast-ura6-ump-donors
    finding_id: gtp-cytidine-catalyst
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T110049Z-yeast-pho8-pyrimidines
    finding_id: gtp-cytidine-catalyst
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T184939Z-yeast-ynk1-cdp
    finding_id: gtp-cytidine-catalyst
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T194946Z-yeast-fur4-feedback
    finding_id: gtp-cytidine-catalyst
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T011300Z-yeast-fui1-uridine
    finding_id: gtp-cytidine-catalyst
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T071457Z-yeast-cytidine-donors
    finding_id: gtp-cytidine-catalyst
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T094102Z-yeast-urk1-das2
    finding_id: gtp-cytidine-catalyst
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T134756Z-yeast-ynk1-gdp
    finding_id: gtp-cytidine-catalyst
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T162952Z-yeast-ura6-udp
    finding_id: gtp-cytidine-catalyst
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T235340Z-yeast-urk1-das2-association
    finding_id: gtp-cytidine-catalyst
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T070530Z-yeast-ura6-cytidine-pools
    finding_id: gtp-cytidine-catalyst
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T123742Z-yeast-ura8-salvage
    finding_id: gtp-cytidine-catalyst
  disposition_reason: The explicit GTP comparison concerned uridine. The cytidine
    observation lacks a named donor. Coupling the proposed GTP reaction to GDP phosphorylation
    reproduces the ATP balance, so the net products cannot identify the catalyst.
- finding_id: ura6-cmp-specificity
  issue_key: pyrimidine-salvage-20261212-ura6-cmp-specificity
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: ATP-dependent CMP phosphorylation by molecularly identified native yeast
    Ura6 remains disputed
  description: The commercial yeast fraction accepted CMP with ATP, but its protein
    identity remains uncertain. The older specificity reports disagree. The coupled
    GTP assays cannot establish ATP-dependent phosphorylation of CMP by Ura6. Multiple
    inferred Reactome entries refer to the same yeast accession.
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
  - mechanistic_edges[id=edge-047]
  - mechanistic_edges[id=gtp-cytidine-to-cmp-kinase]
  - mechanistic_edges[id=ump-kinase-role-57865]
  - mechanistic_edges[id=ump-kinase-role-30616]
  - mechanistic_edges[id=ump-kinase-role-58223]
  - mechanistic_edges[id=cmp-competes-with-ump-phosphorylation]
  - mechanistic_edges[id=ura6-endogenous-cytosol]
  - mechanistic_edges[id=ump-phosphorylation-cytosol]
  - mechanistic_edges[id=gtp-cmp-role-37565]
  - mechanistic_edges[id=gtp-cmp-role-60377]
  - mechanistic_edges[id=gtp-cmp-role-58069]
  - mechanistic_edges[id=gtp-cmp-role-58189]
  - references[id=Reactome:R-SCE-73548]
  - references[id=Reactome:R-HSA-73493]
  - references[id=UniProtKB:P15700]
  - references[id=Reactome:R-SCE-75125]
  - references[id=Reactome:R-SCE-110137]
  - references[id=Reactome:R-HSA-6788784]
  - mechanistic_edges[id=phm8-cmp-hydrolysis]
  - mechanistic_edges[id=sdt1-cmp-hydrolysis]
  - mechanistic_edges[id=edge-054]
  - references[id=PMID:3025561]
  - references[id=DOI:10.5281/zenodo.14210050]
  - references[id=hdl:1807/105127]
  - references[id=DOI:10.1271/bbb1961.47.19]
  - mechanistic_edges[id=pyrimidine-curated-006]
  - mechanistic_edges[id=edge-048]
  - mechanistic_edges[id=pyrimidine-curated-007]
  - mechanistic_edges[id=cofactor-4142683ba983]
  - references[id=DOI:10.2210/pdb1uke/pdb]
  - references[id=DOI:10.2210/pdb2ukd/pdb]
  - references[id=PMID:8703943]
  - references[id=PMID:9280438]
  - mechanistic_edges[id=ura6-ump-other-donors]
  - mechanistic_edges[id=ura6-alt-input-ump]
  - mechanistic_edges[id=ura6-alt-input-ctp]
  - mechanistic_edges[id=ura6-alt-output-cdp]
  - mechanistic_edges[id=ura6-alt-input-utp]
  - mechanistic_edges[id=ura6-alt-output-udp]
  - references[id=PMID:8391780]
  - references[id=DOI:10.1006/abbi.1993.1339]
  - reactions[id=GO:0019205]
  - mechanistic_edges[id=phm8-ump-hydrolysis]
  - mechanistic_edges[id=three-ump-substrate]
  - references[id=DOI:10.15252/embj.201489083]
  - mechanistic_edges[id=edge-032]
  - mechanistic_edges[id=edge-043]
  - references[id=PMID:39241966]
  - references[id=DOI:10.1016/j.jbiotec.2024.09.001]
  - reactions[id=RHEA:27687]
  - references[id=RHEA:27687]
  - mechanistic_edges[id=ynk1-phosphorylates-gdp]
  - mechanistic_edges[id=gdp-phosphorylation-cytosol]
  - mechanistic_edges[id=gdp-phosphorylation-atp]
  - mechanistic_edges[id=gdp-phosphorylation-gdp]
  - mechanistic_edges[id=gdp-phosphorylation-gtp]
  - mechanistic_edges[id=cmp-from-atp-cytidine-to-ura6]
  - mechanistic_edges[id=ynk1-gtp-to-cmp-kinase]
  - mechanistic_edges[id=gtp-cmp-to-cdp-kinase]
  - reactions[id=RHEA:79856]
  - references[id=PMID:12472466]
  - reaction_mechanisms[key=cmp-guanine-nucleotide-recycling]
  - references[id=PMID:20620046]
  - mechanistic_edges[id=cmp-kinase-returns-gdp]
  - mechanistic_edges[id=ctp-donation-supplies-cdp]
  - mechanistic_edges[id=cdp-kinase-restores-ctp]
  - mechanistic_edges[id=udp-kinase-supplies-ura8]
  - mechanistic_edges[id=ura8-supplies-ctp-for-ump]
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
  - entry-ura6
  - entry-ura6-import
  - entry-sgd-cmp
  - entry-sgd-pathway
  - salvage-kinase-design
  - salvage-kinase-ura6-recovery
  - salvage-kinase-ura6-marker
  - salvage-kinase-ura6-cutoff
  - salvage-kinase-udp-assay
  - salvage-kinase-comparison
  - salvage-kinase-preparation
  - salvage-kinase-inhibition
  - salvage-kinase-raw-assignments
  - salvage-kinase-raw-maps
  - salvage-kinase-training
  - salvage-kinase-earlier-filter
  - urk1-extract-comparison
  - soc8-acceptor-comparison
  - cdp-cascade-identity
  - cdp-donor-and-acceptor
  - cdp-reaction-metadata
  - cdp-characterization-data
  - cdp-full-reaction-report
  - cdp-full-reaction-data
  - cdp-chromatography
  - cdp-replicates
  - cdp-downstream-control
  - cdp-downstream-deposit
  - fun26-donor
  - fun26-intermediate
  - fun26-control
  - kinase-map-cmp
  - kinase-map-ump
  - kinase-map-ura-protein
  - kinase-map-ura-template
  - kinase-map-ura-chain
  - kinase-map-reverse
  - kinase-map-other
  - kinase-map-other-template
  - kinase-map-ura-location
  - kinase-check-path-ura
  - kinase-check-human-set
  - kinase-check-human-adk
  - kinase-check-human-citations
  - kinase-check-cmp-set
  - kinase-check-cdp-set
  - kinase-check-adk-prep
  - kinase-check-thesis
  - kinase-check-study-1992
  - kinase-check-study-1993
  - turnover-strain
  - turnover-assay
  - turnover-signal
  - turnover-phmC
  - turnover-sdtC
  - turnover-sdtCcond
  - turnover-lookup-1333436
  - turnover-lookup-8391780
  - ura6-shuttle-shuttle
  - ura6-shuttle-cytidine
  - ura6-shuttle-uridine
  - ura6-shuttle-metadata
  - ura6-shuttle-method
  - ura6-shuttle-cmp
  - ura6-shuttle-cdp
  - ura6-shuttle-cdata
  - ura6-shuttle-udp
  - ura6-shuttle-udata
  - ura6-shuttle-times
  - ura6-shuttle-matching
  - salvage-feedback-kinases
  - salvage-feedback-mutant
  - das2-gtp
  - das2-cyt
  - das2-modelcmp
  - das2-release
  - cdp-kinase-pair
  - cdp-kinase-km
  - cdp-kinase-readout
  - cdp-kinase-ions
  - cdp-kinase-commercial
  - cytidine-product-series
  - fcy1-chem-kinetic
  - fcy1-chem-release
  - ura6-pocket-claim
  - ura6-pocket-panels
  - ura6-pocket-model
  - ura6-pocket-yeast
  - ura6-pocket-yeast2
  - ura6-pocket-species
  - ura6-pocket-bonds
  - ura6-pocket-inhibitor
  - ura6-pocket-cmp
  - ura6-pocket-transfer
  - ura6-pocket-coord
  - ura6-pocket-coord2
  - ura6-pocket-metal
  - ura6-pocket-mixed
  - ura6-pocket-archived
  - ura6-donor-identity
  - ura6-donor-preparation
  - ura6-donor-assignment
  - ura6-donor-acceptor
  - ura6-donor-class
  - ura6-donor-atpclass
  - ura6-donor-atp
  - ura6-donor-rates
  - ura6-donor-ctp
  - ura6-donor-utp
  - ura6-donor-boundary
  - ura6-donor-metal
  - pho8-pyrimidines-isomers
  - pho8-pyrimidines-five
  - pho8-pyrimidines-missing
  - pho8-pyrimidines-pools
  - pho8-pyrimidines-nucleosides
  - ynk1-cdp-host
  - ynk1-cdp-atp
  - ynk1-cdp-peaks
  - ynk1-cdp-cascade
  - ynk1-cdp-product
  - ynk1-cdp-coupled-readout
  - recycling-carbon
  - recycling-side1
  - recycling-side2
  - recycling-atpcy
  - recycling-gtpcmp
  - recycling-relay
  - recycling-model
  - recycling-pools
  - das2-modelc
  - recycling-cascade
  - recycling-enzymes
  - recycling-adp
  - recycling-atp
  - ynk1-gdp-cam
  - ynk1-gdp-net
  - ynk1-gdp-gdp
  - ynk1-gdp-cmp
  - ynk1-gdp-model
  - ynk1-gdp-active
  - ynk1-gdp-wt
  - ynk1-gdp-discharge
  - ynk1-gdp-limit
  - ynk1-gdp-old
  - ynk1-gdp-src
  - ynk1-gdp-tag
  - ynk1-gdp-mixed
  - ynk1-gdp-graph
  - ynk1-gdp-doses
  - ynk1-gdp-ratios
  - ynk1-gdp-depgdp
  - ynk1-gdp-depcdp
  - ynk1-gdp-depcmp
  - ynk1-gdp-hist
  - ynk1-gdp-panel
  - ynk1-gdp-tracer
  - ynk1-gdp-cdp
  - salvage-reporter-bounds
  - ura6-udp-prep
  - ura6-udp-utp
  - ura6-udp-methods
  - ura6-udp-plot
  - ura6-udp-meta
  - ura6-udp-compiled
  - ura6-udp-long
  - ura6-udp-calc
  - cytidine-pool-strain
  - cytidine-pool-scheme
  - cytidine-pool-readout
  - cytidine-pool-budget
  - cytidine-pool-cmp-cost
  - cytidine-pool-pool
  - cytidine-pool-ump-cost
  - salvage-kinase-ynk1-recovery
  - cytidine-pool-cdp
  - cytidine-pool-ctp
  - ura8-salvage-net
  - ura8-salvage-pair
  - ura8-salvage-precursors
  - ura8-salvage-donor
  - ura8-salvage-induction
  - ura8-salvage-blot
  - ura8-salvage-kinetics
  - salvage-balance-24400
  - salvage-balance-27687
  - salvage-balance-79856
  - ynk1-compartments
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
  - repository: CultureBotAI/PathwayMech
    review_id: 20261219T193648Z-yeast-cytidine-entry-and-kinase-specificity
    finding_id: ura6-cmp-specificity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261220T103054Z-yeast-pyrimidine-entry-and-donor-assignments
    finding_id: ura6-cmp-specificity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T082346Z-yeast-pyrimidine-competition-and-kinase-locations
    finding_id: ura6-cmp-specificity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T091847Z-yeast-ura6-cdp-detection
    finding_id: ura6-cmp-specificity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T155635Z-yeast-fun26
    finding_id: ura6-cmp-specificity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T172933Z-yeast-pyrimidine-kinase-inference
    finding_id: ura6-cmp-specificity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261228T232704Z-yeast-pyrimidine-turnover
    finding_id: ura6-cmp-specificity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T021609Z-yeast-ura6-donor-recycling
    finding_id: ura6-cmp-specificity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T065959Z-yeast-pyrimidine-feedback
    finding_id: ura6-cmp-specificity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T095338Z-yeast-das2-uridine
    finding_id: ura6-cmp-specificity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T163128Z-yeast-ynk1-cdp
    finding_id: ura6-cmp-specificity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261229T181711Z-yeast-fcy1-deamination
    finding_id: ura6-cmp-specificity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T013346Z-yeast-ura6-structure
    finding_id: ura6-cmp-specificity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T093042Z-yeast-ura6-ump-donors
    finding_id: ura6-cmp-specificity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T110049Z-yeast-pho8-pyrimidines
    finding_id: ura6-cmp-specificity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T184939Z-yeast-ynk1-cdp
    finding_id: ura6-cmp-specificity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261230T194946Z-yeast-fur4-feedback
    finding_id: ura6-cmp-specificity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T011300Z-yeast-fui1-uridine
    finding_id: ura6-cmp-specificity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T071457Z-yeast-cytidine-donors
    finding_id: ura6-cmp-specificity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T094102Z-yeast-urk1-das2
    finding_id: ura6-cmp-specificity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T134756Z-yeast-ynk1-gdp
    finding_id: ura6-cmp-specificity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T162952Z-yeast-ura6-udp
    finding_id: ura6-cmp-specificity
  - repository: CultureBotAI/PathwayMech
    review_id: 20261231T235340Z-yeast-urk1-das2-association
    finding_id: ura6-cmp-specificity
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T070530Z-yeast-ura6-cytidine-pools
    finding_id: ura6-cmp-specificity
  - repository: CultureBotAI/PathwayMech
    review_id: 20270101T123742Z-yeast-ura8-salvage
    finding_id: ura6-cmp-specificity
  disposition_reason: The direct UMP reaction has a different substrate. Coupling
    GTP-dependent CMP phosphorylation to GDP phosphorylation can give the same products
    as ATP-dependent CMP phosphorylation. The conflicting direct substrate reports
    remain unresolved.
actions:
- action_id: resolve-gtp-cytidine-catalyst
  description: Look for a measurement linking yeast Urk1 to CMP formation from cytidine
    with GTP, or an authoritative correction to the yeast pathway assignment. Keep
    heterologous uridine kinase results separate.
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
  description: Compare the original 1992 and 1993 assay conditions if available. Seek
    ATP-dependent CDP formation from ribo-CMP by identified yeast Ura6 or a quantitative
    bound on the rate, with separate identification of the donor and products.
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
- The paired Ura6 characterization experiments used GTP with CMP and ATP with UMP.
  Their undetected diphosphates have no reported numerical upper bound. The three-enzyme
  cytidine series has positive CDP readings. None of the cytidine nucleotide series
  follows GDP.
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
- The three Fui1 reports and the FCY2 sequence paper were assessed from indexed abstracts.
  The oocyte ratio concerns recombinant Fui1. The earlier FUR4 observation in the
  uridine study lacks a carrier-specific uptake measurement in the inspected abstract.
- The cytosine and uracil proton comparisons from 1992 and 1998 were assessed from
  indexed abstracts. The 1997 cytosine vesicle paper explicitly limits the accuracy
  of the ion ratio. The uracil estimate depends on pH, interval and background correction.
- The two FL100 translations differ from S288C. The complete assay sequences remain
  uncertain. The membrane binding data, transport measurements and photoaffinity signals
  are separate observations. The full Brèthes, Jund and Pinson papers were inspected
  locally.
- The rapid decrease in uracil uptake was measured in 27038a with plasmid expression.
  Protein loss was measured in a separate strain comparison. The chromosomal FL200
  control limits generalization. The proposed intracellular binding site and the fraction
  of each substrate entering each salvage branch remain unresolved.
- The competition figure measures UDP. The competing CMP also supported activity in
  a separate acceptor series. These results neither identify the kinase by sequence
  nor demonstrate feedback at physiological concentrations.
- Cytosolic recovery after disruption can include nuclear release. Only Ynk1 passed
  the earlier compartment cutoff among the eight matched proteins. Five proteins served
  as markers in the later survey. The reported cytosol estimates and organelle classifier
  scores use different fractions.
- The original Ynk1 figure images remained unavailable. The text and legends distinguish
  the native comparison from the tagged protection assay. The later mitochondrial
  core list cites the same paper.
- Figure S9 specifies pH 8.0 and four equivalents of acetyl phosphate. The deposit
  gives pH 8.5 and 400 mM acetyl phosphate for 100 mM cytidine. Figure 3 specifies
  200 mM. The 90 min sample listed in metadata has no matching result in either processed
  table. No interpolation was used.
- The downstream control in Figure S4a and the CDP-only deposit have different reported
  conditions and concentration profiles. The comparison does not establish a matched
  quantitative control for the coupled assay.
- The available 1992 and 1993 abstracts give incomplete donor and product detail.
  Catalog searches by DOI and PMID yielded no verified full text here. CBORG was unavailable.
  The underlying record, private source indexes and prior provenance were checked
  with ignored paths included.
- The reconstituted reference protein and variants were produced in a W303 derivative.
  The S288C sequence establishes reference residue numbering. The construct comparisons
  do not establish activity in unmodified cells.
- Figure 1 and Figure S6 compare constructs under different preparation conditions.
  Figure S5 compares conditions within a construct. The initial-rate fits and 3.5-hour
  endpoint measurements are separate comparisons.
- The 100 mM and 100 nM uridine concentrations disagree for the alcohol challenge.
  The main uptake comparisons do not rely on selecting a value for that experiment.
- An enrichment in vacuolar membranes and a marker-based localization score cannot
  determine the side on which a substrate appears. The Rhea equations represent uptake
  in vesicles. The proposed transfer to a cytosolic enzyme would require release from
  the yeast vacuole.
- The pH comparison, the nicotinamide riboside study and the nitrogen starvation study
  were checked at abstract level. The latter two do not trace Fun26-dependent pyrimidine
  flux. They cannot identify the fate of individual transported molecules.
- The earlier coupled phosphorylation time course detects CDP without identifying
  the enzyme responsible for each transfer. The current Ynk1 assignment rests on a
  separate experiment with a defined recombinant preparation. The two upstream yeast
  kinase assignments remain predictions.
- The protein ranges and labels in the inferred yeast events trace to human templates.
  They do not identify yeast isoforms, engineered truncations or a second yeast catalyst.
- The earlier cytosolic classifier score for Urk1 fell below its cutoff. The six fractionation
  maps include two measurements for each of three biological replicates. They locate
  protein, and the extract experiment measures conversion without resolving the cellular
  site.
- The 1992 and 1993 reports were available as abstracts. The positive statement lacks
  a paired donor in the abstract. Omission of CMP from the later acceptor list supplies
  no bound on activity. The thesis attribution comes from UniProtKB. The original
  thesis was unavailable for comparison.
- The 1976 S288C panel reports CDP and CTP together. It cannot establish the rate
  of either phosphorylation step or distinguish endogenous phosphate donors.
- Substrate saturation and metal saturation measure different quantities. The magnesium
  plus DTT rows account for the lower Sdt1 Km values in the main table. The overlapping
  Phm8 CMP values do not provide independent replication.
- The starvation study used S288C or W303 derivatives. A change in a metabolite pool
  cannot establish direct transfer to Urh1 or Cdd1. Figure 5 supplies no quantitative
  cytosine panel.
- The 2002 substrate claim is limited to the indexed abstract. New publisher responses
  for the 1992 and 1993 papers supplied only citation metadata.
- Figure S14 and the methods give pH 8.0 for both reactions. The corresponding metadata
  put 8.5 under stirring and TAPS under pH. The joint ATP/GTP field cannot identify
  the donor. The caption and methods supply the donor assignments.
- The article reports no intermediate buildup. The deposited tables show small diphosphate
  pools. Their presence establishes detection at particular times. Neither the figure
  nor the tabulated concentrations measure flux through an individual step.
- The first tabulated samples follow enzyme addition. They cannot establish the nominal
  initial CTP or UTP concentration. The peak ratios and the concentrations calculated
  from them are dependent observations.
- The GTP and CTP series differ in starting substrate concentration and reaction conditions.
  The four and six positive samples do not constitute a comparison of donor preference.
- Gross and Pogo describe joint pool changes and propose feedback by UTP and CTP.
  The abstract does not separate the individual nucleotides, test binding or exclude
  changes in transport. The two predictions depend on the same observation.
- The 1975 paper identifies UMP as the only effective nucleotide in the inhibition
  screen. Table II compares bases. Neither passage tells us whether UTP or CTP was
  tested. The fraction lacks a strain and a molecular identification.
- At the standard volume, 0.04 µM uracil as printed in Table II would supply 0.008
  nmol for a reported yield of 6.5 nmol. The methods specify 8 nmol. The graph retains
  the discrepancy and uses the apparent Km values reported in the text.
- The two starvation reports use different readouts. Changes in uridine phosphorylation,
  label in RNA and triphosphate pools cannot be treated as interchangeable. The proposed
  nuclear pool does not establish a reaction site.
- Complementation and the kinase comparison link URA6 to UMP phosphorylation. The
  triphosphate phenotype does not distinguish de novo synthesis from salvage or test
  ATP and CMP together.
- The two Toronto theses describe different metabolite signals. The earlier report
  calls the accumulated compound uracil. The later uridine result includes a standard
  comparison. Neither measurement quantifies flux through one enzyme.
- The dissertation provides a uridine concentration series with GTP. Its ATP comparison
  and preliminary cytidine result lack comparable curves. The altered control is called
  G17E but the text describes aspartate. The graph makes no claim about the exact
  substitution.
- Figures 17 and 18 and the accompanying text disagree on the size of the Fur1 effect.
  The blots support a qualitative reduction. A change in tagged protein abundance
  cannot establish direct binding, turnover rate or an obligatory complex.
- The uracil assay used a mixed preparation. Recovery of Urk1 with Das2 and the pairwise
  interaction records cannot assign the activity to a purified second enzyme or establish
  a stoichiometry for a three-protein assembly.
- The two Yeast-GEM releases share the same five reaction definitions. A rule permitting
  either gene does not model the effect of URK1 deletion on tagged Das2 abundance.
  The deletion screen abstract does not resolve substrate or donor specificity.
- The GFP calls and cytosolic recovery measurements describe protein distribution
  under different conditions. They leave the site of the uridine reaction, substrate
  channeling from Fui1 and product transfer to Ura6 conditional.
- The primary abstract of Jong and Ma ranks donors and acceptors separately. The paired
  ATP and CDP annotation comes from BRENDA. The full paper and original product detection
  method were unavailable for this assessment.
- The alkaline hydrolysate of labeled baker’s yeast kinase identifies the modified
  amino acid without a residue number. Incorporation estimates depend on a molecular
  weight borrowed from brewer’s yeast. Isomerization could contribute to the minor
  3-phosphohistidine signal.
- The C-terminally tagged activity preparation and N-terminally tagged structure probe
  different states. The free phosphate model cannot demonstrate a covalent bond to
  His119 or binding of CDP.
- The earlier brewer’s yeast article was available as indexed text. Its table columns
  were interleaved, so the forward comparison is qualitative. The yeast species differs
  from S. cerevisiae.
- A substrate annotation for the commercial monophosphate kinase cannot identify Ura6.
  The downstream CDP reaction does not establish transfer of CDP between the two preparations.
- The DUC component in 1UAQ contains a C4 carbonyl. The paper interprets the ligand
  as a hydrated inhibitor with a hydroxyl at that position. I used the measured geometry
  for comparison and the HPY single bond in 1P6O for the hydroxylated analogue. Neither
  complex contains cytosine itself.
- The inhibitor-free 1OX7 structure has a GSS extension, selenomethionine substitutions
  and two zinc ions near each active site. The nearest water oxygen is about 2 Å from
  the zinc coordinated by His62, Cys91 and Cys94. The physiological occupancy of the
  extra site remains unknown.
- The fluorine NMR comparison tested 5FPy. The kinetic data in the same paper used
  5-fluorocytosine. The natural-substrate kinetic values are a UniProt annotation.
  The primary table was unavailable. I have not transferred a rate-limiting step from
  the fluorinated reaction.
- The proposed proton transfers and modeled oxygen exchange remain mechanistic hypotheses.
  The tracer series tracked the bases. It did not trace water oxygen, proton motion
  or release of ammonium.
- The caption of Figure S5 assigns the colors differently from the residue numbers
  and identities in 1UKY and 1UKE. I used those identities to attribute the panels.
  The original modeling files were unavailable for comparison.
- Panel c depicts a change to the uracil base of a linked inhibitor. The 1UKE and
  2UKD component bonds put the change at C4. They cannot reconstruct the precise modeling
  procedure or establish an affinity for yeast Ura6.
- Table 1 reports no detectable ScURA6 activity with GMP. Its detection limit applies
  to this experiment. It cannot bound the activity with CMP or exclude activity with
  GMP in another preparation. The contact distances come from modeled atomic coordinates.
  They cannot determine protonation, solution occupancy or catalytic rates. I treated
  the magnesium difference between 1UKD and 1UKE as a deposition difference.
- The two Dictyostelium studies and the Aky2 and Aky3 comparisons use indexed abstracts
  for the authors’ claims. The coordinate observations come directly from the deposits.
  None of these records resolves the two yeast donor assignments.
- The indexed abstract identifies purified yeast UMP kinase. It leaves the strain,
  construct and details of individual assays unspecified. S288C provides the identifier
  mapping.
- The paper abstract and BRENDA rows describe one study. Its full methods were unavailable.
  The numerical ranges apply to groups of donors, and the ATP conditions may differ
  from those for the other donors.
- Each alternative reaction uses one donor with UMP. The common activity node groups
  these alternatives. Its output edges do not imply simultaneous production of all
  three diphosphates.
- The single-concentration ion comparison cannot establish affinity, bound stoichiometry
  or the metal used in vivo. The inhibitor results leave the modified residue unknown.
- The yeast assays leave intracellular donor use and flux open. The coupled experiments
  do not trace which nucleotide supplied CDP or distinguish the two sources of UDP
  in the UTP reaction.
- The nitrogen starvation experiments used X2180 derivatives. The S288C records establish
  reference identities. The tested alleles were not sequenced here.
- The 3′-UMP panel in Figure 3C uses a separate scale for pho8Δ. Approximate bar readings
  are relative intensities. The 5′-UMP panel uses its own normalization.
- The scheme in Figure 6A includes 3′-CMP, but a suitable standard was unavailable.
  The reported cytidine concentration cannot substitute for a measurement of 3′-CMP
  or its hydrolysis.
- The GFP fusions underwent processing. The Results give the Urh1 localization and
  uracil phenotype. The separate Supplementary Figure S4 was unavailable for independent
  reading. The direction of Fun26 transport in cells remains open.
- Kee and colleagues measured PHO84 RNA in a separate rescue experiment. Similar RNY1
  transcript levels do not guarantee equal protein levels. This reporter cannot identify
  a pyrimidine substrate or measure Pho8 activity.
- The design names P36010. The extracted appendix has an ambiguous adjacent accession
  and an incomplete reading frame. Exact translated fragments of at least nine residues
  across forward frames match 136 of 153 protein positions. This check cannot establish
  full sequence identity or the strain of the construct.
- The ATP panel and Table S3 give an apparent Km of 0.28 mM. The prose gives 1.2 mM.
  Two points exceed the fitted maximum. The article and dissertation differ on magnesium
  concentration, buffer and temperature. I did not refit the data or infer equal substrate
  affinities.
- The isolated kinase assay reports ATP and ADP peaks. CMP-Neu5Ac in the coupled assay
  supports CTP availability indirectly. These measurements give no independent free
  CTP yield, intracellular flux or compartment assignment.
- The ADP comparison measures inhibition of a purified preparation. It does not distinguish
  product inhibition mechanisms or establish regulation of pyrimidine salvage in living
  yeast.
- Séron et al. report rapid inhibition of the chromosomal uracil permease by cytosine
  without presenting the measurements. Figure 6 reports an npi1 strain expressing
  FUR4 from a plasmid. Its uracil time course cannot quantify the cytosine effect
  in FL200.
- Deleting CDD1 and increasing FCY1 dosage together preclude assignment to FCY1 alone.
  I checked the reported mixed-cell result in the main text. The linked supplementary
  document was unavailable. I did not inspect Figure S1E itself.
- The reporter measurements are internal-to-total ratios. The boundary, background
  signal and possible delivery of GFP to the vacuole limit interpretation as intact
  protein. They do not measure uptake rates, endocytosis rates or free uracil concentrations.
- The dosage and deletion experiments used different backgrounds and readouts. High-copy
  FUR1 could reduce free uracil, but the fluorescence experiment did not assay UMP
  formation. I kept transfer of the imported base to Fur1 as a prediction.
- K272A and K272E are distinct substitutions. The ΔN60 peroxide comparison uses different
  exposure times for the fluorescence and accumulation panels. A change in steady-state
  transcript abundance alone does not establish a change in transcript half-life.
- Glucose and uridine were added together in Figure 2A. Figure 2B isolates the effect
  of uridine during synthesis. Neither panel tracks individual Fui1 molecules through
  an intermediate compartment.
- Free GFP survives vacuolar processing of Fur4-GFP. The Fui1 images cannot quantify
  intact permease in the vacuole or establish transport there. The authors also caution
  that prior uracil exposure complicates activity measurements.
- Figure 5B used the SA background with a separate active permease. The reduction
  in vacuolar signal with K272E does not directly measure ligand binding or establish
  the same mechanism for Fui1.
- I found no exact cytosolic GTP plus CMP equation in either direction among the 4,131
  reactions of Yeast-GEM v9.0.2. That comparison concerns a single model release.
- The substrate rankings for yeast nucleoside diphosphate kinase do not give a rate
  for the ATP and GDP pair. Recombinant Ynk1 measurements with CDP concern a different
  acceptor.
- The cytidine tracer experiment did not quantify GDP recycling. Equal net equations
  cannot establish the direction or rate of a reaction in the extract.
- Table 2 abbreviates the deletion in JH0417 as urk. Figure 17A labels the genotype
  urk1Δ without giving the strain number. The plotted genotypes support the interpretation,
  but the lane assignments rely on the strain list.
- Figure 17 describes three independent biological replicates. The accompanying text
  mentions four blots. I could not reconcile the counts or the differing means given
  for the FUR1 deletions in figures 17 and 18.
- The deletion survey contains a single sample for each of YDR020C and YNR012W. A
  Fur1 intensity near the control median does not demonstrate equivalence. The filtered
  matrices lack rows for both kinases and the sample table lacks a YHR128W deletion.
- I verified the checksums for three complete matrices and the sample metadata. I
  retrieved only the regions containing the two Fur1 rows and header of the long table.
  The data reference digest identifies the retained selection and its provenance.
- The publisher text and legends document the Ynk1 labeling experiment. I could not
  inspect the original gel image or independently establish the yield of free GTP.
- The shared library returned incomplete PDF searches for the Ynk1 paper and the two
  older Ura6 specificity reports. The 1992 and 1993 comparisons remain limited to
  indexed abstracts.
- The CDP control differs between Figure S4a and the deposit. I did not combine them
  or infer a rate. An undetected intermediate in the coupled assay gives no quantitative
  upper limit without a detection threshold.
- Cancellation of GDP and GTP describes the possible net chemistry. It cannot establish
  pool access or nucleotide flux in living yeast.
- The shared library lookup for full text of the three older kinase papers was incomplete.
  The donor and acceptor comparisons rely on indexed abstracts and the linked kinetic
  rows where available.
- The UDP assay and the YNK gene perturbations do not identify the assayed protein
  and its substrate together. A compartment assignment for the reaction is a prediction.
- The two yeast reactions would have to share a nucleotide pool for the proposed recycling
  to occur. The equations establish stoichiometric compatibility only.
- The UDP assay concentration series conflicts with its own peak ratios. The plotted
  points and compiled estimates agree within rounding, but differences in the reported
  conditions preclude quantitative comparison of rates.
- The yeast extract assay tracks uridine and normalizes to total protein. It cannot
  partition the activity between enzymes or quantify GDP release. The separate assay
  with cytidine used ATP.
- The strain table labels the substitutions with E, which denotes glutamate, while
  the text names aspartate. I retained the reported allele labels only for identifying
  comparisons. The measurements do not identify the cause of the protein abundance
  changes.
- The negative Fur1 retest used one orientation and the listed entry clone has an
  extended N terminus. The data do not establish that the extension explains the result
  or that every tested fusion matched its entry clone.
- The random controls apply to one reporter experiment. The affinity scores combine
  distinct types of evidence. They cannot distinguish co-isolation through another
  protein from direct binding or show simultaneous occupancy by all three proteins.
- I reused the retained yeast interaction datasets and dissertation and checked the
  deposited clone records. The library searches for the older affinity paper did not
  provide its supplementary tables. Its full text establishes the assay design only.
  CBORG was unavailable.
- The S288C measurements cannot separate changes in CDP from changes in CTP. They
  also cannot determine how much of either nucleotide entered other products.
- Tang et al. used a different yeast strain. Their diagram and energy calculation
  do not measure direct transfer from ATP to CMP. The free nucleotide CDP and the
  product CDP-choline require separate interpretation.
- Cancelling nucleotides in a reaction sum assumes access to the same pool. Cytosolic
  recovery of both proteins does not establish substrate transfer, physical association
  or the relative flux through these routes.
- The shared library lookups were incomplete. The institutional resolver did not supply
  the full 1992 or 1993 reports and CBORG was unavailable. The 1993 donor comparison
  uses the indexed abstract and a separately identified curated reaction row.
- The restriction blot follows tagged protein. At 256-fold uracil dilution even MSX
  failed to induce it. This comparison cannot define a monotonic response, identify
  the metabolite sensed or quantify CTP production.
- The strain list places the single Ura8-HA reporter in W303. The blot legend gives
  no strain number. Reference protein mapping does not establish that the tagged reporter
  has the kinetics of the purified preparation.
- The precursor study leaves Ura7 and Ura8 unresolved. Neither predicted transfer
  through the common pool establishes physical association or the contribution of
  this route to the rise in pooled CDP and CTP.
- Shared catalog discovery was incomplete. The institutional resolver supplied the
  open article. I used the indexed abstract for the purified Ura8 study and checked
  the figure and strain table separately from the full text.
- Uridine from the two phosphate isomers is chemically identical. The hypothesis requires
  access to the same pool and does not measure transfer from the vacuole.
- The ATP and GTP comparisons cancel GDP and GTP only when GDP phosphorylation can
  occur in the same system. They do not establish that it occurred in any particular
  assay.
- Restoration of 5′-UMP can consume GTP without increasing UMP. The calculated balance
  does not measure how often this happens.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20270101T123742Z-yeast-ura8-salvage
  relationship: Follows the Ura8 review and tests whether the nucleotide balances
    distinguish kinase substrates and phosphate donors.
notes:
- All 54 participant roles in thirteen Rhea reactions agree, including the two UDP
  molecules produced by the UTP and UMP reaction and two protons released during CTP
  synthesis.
- The shared identifier update added two Rhea identifiers and the corresponding terms.
  It left the earlier definitions and eight exact protein mappings intact.
```
