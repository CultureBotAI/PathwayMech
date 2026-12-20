# Scientific successor review of catechol degradation to β-ketoadipate

- Review: 20261219T230838Z-putida-catechol-catr-pcar-and-hydrolysis
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-19T23:08:32.877469Z
- Finished UTC: 2026-12-19T23:08:38.575741Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

CatR links cis,cis-muconate to transcription from the shared catBCA promoter. The PcaR-controlled pcaBDC group supplies the hydrolase that completes this branch. The product connects to the next pathway. The native hydrolase assembly remains unresolved.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 38ce2458a61a976839dd3daef67f1286cad59784.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | data/pathways/catechol-degradation-to-beta-ketoadipate.yaml | maintained | catechol degradation to β-ketoadipate |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/putida-ortho-regulation-release-1219/kgx | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | 8448 passed, 3 skipped, 22 warnings in 8844.74s (2:27:24) |
| git diff --check | passed | True | MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY.

CatR links cis,cis-muconate to transcription from the shared catBCA promoter. The PcaR-controlled pcaBDC group supplies the hydrolase that completes this branch. The product connects to the next pathway. The native hydrolase assembly remains unresolved.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY.

CatR bound the promoter without inducer. Muconate changed the binding pattern, and both regulator and inducer were required for transcription with E. coli RNA polymerase. CatB activity rose with adipate in the parent and both pcaR mutants. PcaB lost its large response in the two mutants. These observations separate regulation of the early catechol steps from regulation of pcaD. Four author abstracts distinguish promoter occupancy, activation and the proposed internal repression site. The three target genes share a promoter. The 1976 study plots CatC activity, cites a thesis for CatB coordination and describes PcaD in prose. Four balanced conversions lead from catechol to the 3-oxoadipate dianion accepted by the downstream CoA transferase. Both reference protein mappings remain unchanged.

### Reassessment of previous findings and remaining evidence gaps

completeness: concern. Targets: MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY.

Keep the PcaD assembly finding open. The preparation supports catalysis and the source links the gene product to hydrolysis. The sequence comparison cannot distinguish the historical assembly models. The three adipate effects on enzyme synthesis and the repressive effect of the internal site remain predictions. No physical DNA loop, independent transcript quantities or purified single-chain activity is asserted.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### pcad-assembly: The hydrolase titration assumes a molecular mass and leaves the chain count open

major / open / confirmed; issue key: aromatic-cleavage-20261212-pcad-assembly.

The PRS2260 hydrolase gave 30–33 kDa by gel filtration and about 29–31 kDa by sedimentation. The 1980 trimer interpretation rests on a band near 11 kDa after further denaturation and a minimum mass estimated from composition. The 1984 monomer statement cites unpublished sequencing. Its titration assumes 33 kDa. The strain pedigree leads to PRS1, a deposit corresponding to NBRC 14164. A single unmodified NBRC chain has a calculated mass of 28.61 kDa and matches 36 of 37 residues in the historical N terminus. The exact match of a second peptide has no strain attribution. Neither the full PRS2260 sequence nor an independent native chain count follows from this comparison.

## Recommended Actions And Acceptance Checks

### resolve-pcad-assembly

Check for a published sequence and a measurement of native assembly on the same identified PRS2260 preparation. Distinguish native mass, migration after denaturation, composition estimates and assumed mass in activity titrations. Retain evidence for the PcaD reaction without assigning a subunit count from the ancestral reference.

- Inspect original preparation-specific oligomer measurements and exact sequence or strain identity.
- Preserve competing historical evidence and source-access limits. Write supported corrections through native history and save a successor assessment after required checks.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/catechol-degradation-to-beta-ketoadipate.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 49 top-level edges and 59 references. CatR bound the promoter without inducer. Muconate changed the binding pattern, and both regulator and inducer were required for transcription with E. coli RNA polymerase. CatB activity rose with adipate in the parent and both pcaR mutants. PcaB lost its large response in the two mutants. These observations separate regulation of the early catechol steps from regulation of pcaD. |
| predecessor | reviews/structured/20261218T112621Z-catechol-pcad-inhibition-recovery/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Keep the PcaD assembly finding open. The preparation supports catalysis and the source links the gene product to hydrolysis. The sequence comparison cannot distinguish the historical assembly models. The three adipate effects on enzyme synthesis and the repressive effect of the internal site remain predictions. No physical DNA loop, independent transcript quantities or purified single-chain activity is asserted. |
| projection | Final generated record page and KGX export for MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY; .temp/causal-graphs-2026-12-10/putida-ortho-regulation-release-1219/final-projection-reading.json and .temp/causal-graphs-2026-12-10/putida-ortho-regulation-release-1219/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. All protein mappings are unchanged. The two references to the 1994 paper identify different scanned pages of one study. |
| source-bindings | research/causal_graphs/2026-12-10/putida-ortho-regulation-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | CatR bound the promoter without inducer. Muconate changed the binding pattern, and both regulator and inducer were required for transcription with E. coli RNA polymerase. CatB activity rose with adipate in the parent and both pcaR mutants. PcaB lost its large response in the two mutants. These observations separate regulation of the early catechol steps from regulation of pcaD. |
| pcad-isolate | PMID:7391022; Retained web extraction, Bacterial Strain and Growth Conditions, lines 2147–2167. | supports | The authors describe the hydrolase source PRS2260 as a phage-resistant isolate from strain 2178. |
| pcad-parents | PMID:6501217; Scanned article p. 624, Table 1, PRS2178 and PRS2015 rows, Parent strain column. | supports | The table lists PRS2015 as the parent of PRS2178 and PRS2000 as the parent of PRS2015. |
| pcad-type-origin | PMID:8083169; Scanned article p. 5773, Table 1, first P. putida row. | supports | The strain list identifies PRS2000 as a wild-type derivative of PRS1 (ATCC 12633). |
| pcad-type-catalogue | https://www.nite.go.jp/nbrc/catalogue/NBRCCatalogueDetailServlet?CAT=00014164&amp;ID=IFO; NBRC 14164, catalogue heading and Other Culture Collection No. row. Digest covers only those two public HTML elements separated by a newline. | supports | The issuing catalogue for Pseudomonas putida NBRC 14164 lists ATCC 12633 as a corresponding deposit. |
| pcad-n-terminus | PMID:6776535; Scanned p. 5368, Figure 6, Pseudomonas Hydrolase rows numbered 1–20 and 21–37; Figure 7, bottom row, checks positions 1–30. P. 5366 and reference 4 on p. 5369 identify the source study. | supports | Mature residues 18–19 are Glu–Asn. Residue 36 is Arg. The full numbered N-terminal sequence was inspected against both comparator translations. |
| pcad-tryptic | PMID:3804974; Scanned p. 708, Figure 5, lower enol-lactone hydrolase row and caption, with accompanying Discussion and acknowledgments. | supports | The 21-residue tryptic peptide from P. putida enol-lactone hydrolase was supplied by Yeh. The printed position 60 pertains to the separate dienelactone hydrolase row. The location in the enol-lactone hydrolase and the source strain were not specified. |
| pcad-type-translation | NCBIProtein:BAN52781.1; DDBJ DAD translation, NBRC 14164, gene pcaD, locus PP4_09280, precursor residues 2–38 and 172–192. | supports | Of the N-terminal residues, 36/37 agree. The historical Arg36 aligns to Trp37 of the 263-residue reference translation. The internal peptide matches all 21 residues at 172–192. |
| pcad-kt2440 | UniProtKB:Q88N36; Retained UniProtKB entry, /sequence/value, precursor residues 2–38 and 172–192. | supports | KT2440 differs at three positions in the N-terminal comparison and at two positions in the independently published tryptic peptide comparison. |
| pcad-scheme | PMID:6591865; Fig. 1 and caption, p. 103, hydrolysis and CoA-transfer arrows. | supports | The original scheme shows water and the enol-lactone as inputs and β-ketoadipate as the product passed to the next module. Formal ionic balance is from the reaction authority. The second enzyme lies outside this module. |
| pcad-coupled | PMID:6591865; Inhibition by β-ketoadipate, p. 103, left column. Results on pp. 103–104 and Discussion on p. 104. | supports | The assay generated substrate with muconolactone isomerase. Additional isomerase did not reverse product inhibition. The two product concentrations, adipate and levulinate controls and lack of protection against the thiol reagent constrain the result. This assay supports the exact handoff from muconolactone isomerase. |
| pcad-mass | PMID:6591865; Chemicals and enzymes and Fig. 2, p. 103. Compare Figs. 3–5 on p. 104. | supports | A mass of 33 kDa was assumed in calculating molar amounts. The unpublished amino acid sequence is cited for the monomer interpretation. The Fig. 2 endpoint is consequently no independent measurement of subunit count. The other three figures concern different enzymes or preparations. |
| pcad-pcmb | PMID:6591865; Fig. 2a–b and Results, p. 103. | supports | The original curves show decreasing residual activity with increasing p-chloromercuribenzoate. The titration included 4 µM dithiothreitol. Its molar equivalents refer to an assumed enzyme mass. The donor strain is unspecified. |
| pcad-recovery | PMID:6591865; Inhibition of enol-lactone hydrolases, first paragraph on p. 103. Discussion on p. 104. | supports | The authors report 95% recovery with dithiothreitol after complete inhibition by p-chloromercuribenzoate. Inactivation by 5,5′-dithiobis(2-nitrobenzoic acid) did not show the same recovery. Only the previously inhibited enzyme is the object of the positive effect. The data do not identify a modified residue by sequence. |
| pcad-reagent | PubChem:21226146; Original PubChem property response, PropertyTable.Properties[0], CID 21226146. | supports | The benzoate anion retains chlorine and has charge −1. Comparison with ChEBI 255 distinguishes the neutral acid and the chlorine-free mercuribenzoate. The solution species and reagent stereochemistry were not measured in the enzyme study. |
| pcad-denaturation | PMID:7391022; Retained miniprint, Molecular weight, lines 2900–3032, Figs. 4–5 referenced in text / Retained miniprint, p. 6340 and legends to Figs. 6–7, lines 3232–3414 and 4600–4740 / Retained miniprint, Subunit size, lines 3414–3550, and Table III, lines 4741–4890 | supports | The authors report 30–33 kDa by gel filtration. Equilibrium sedimentation gave about 29 kDa at the highest observable concentration and an extrapolated estimate of 31 kDa. These measurements address the native preparation. The major electrophoretic species migrated near 33 kDa before the additional denaturation step. The Fig. 7 caption assigns 10.8 kDa to the single band after that treatment. The authors interpreted the lower apparent mass as the subunit size. The composition analysis gave minimum mass estimates near 11.1–11.2 kDa by seeking approximately integral residue counts. This estimate uses composition rather than a complete sequence or a direct count of chains. |
| pcad-calculated-chain | NCBIProtein:BAN52781.1; DDBJ BAN52781.1, LOCUS, FEATURES/protein and BEGIN residues 1–263 | supports | The NBRC 14164 pcaD translation has 263 amino acids. Its calculated mean mass is 28.61 kDa for one unmodified chain, or 28.47 kDa when omitting the initial methionine. This comparison does not measure processing or assembly in PRS2260. |
| pcad-kt-comparison | UniProtKB:Q88N36; #/sequence/length, #/sequence/molWeight, #/sequence/value / #/genes/0, #/proteinDescription/submissionNames/0, #/uniProtKBCrossReferences/17 | supports | Q88N36 has 263 residues and an annotated mass of 28,656 Da. Direct comparison to BAN52781.1 gives 246 matches in 263 aligned positions. The two full-length reference proteins have similar calculated masses despite their sequence differences. The KT2440 submission associates PP_1380 (pcaD) with EC 3.1.1.24. The 3-oxoadipate enol-lactonase activity term carries electronic evidence from the EC annotation. This is annotation support only. |
| pcad-monomer-source | MetaCyc:MONOMER-3221; /ptools-xml/Protein/molecular-weight-exp and nested citation/Publication/pubmed-id / /ptools-xml/Protein/synonym, gene/Gene, component-of/Protein and dblink[dblink-db="UNIPROT"] | supports | The source cites PMID:7391022 for its 11 kDa subunit field. The low mass in that paper is conditional on the electrophoretic treatment and the interpretation of the composition data. The PcaD protein frame links gene G-2289 and controller CPLX-2761. Its UniProt cross-reference points to Q88N36. A database link to this KT2440 record cannot identify the PRS2260 allele. |
| pcad-native-source | MetaCyc:CPLX-2761; /ptools-xml/Protein/molecular-weight-exp and nested citation/Publication/pubmed-id / /ptools-xml/Protein/component, catalyzes/Enzymatic-Reaction, comment (first paragraph) | supports | The 33 kDa mass field cites PMID:5916392. This is a MetaCyc attribution. The retained partial text of that paper does not independently verify this value. MetaCyc names the MONOMER-3221 product in the description of the shared hydrolysis step and assigns ENZRXN-3368 to CPLX-2761. The stored coefficient of three is a separate assembly interpretation. |
| pcad-enzymatic-source | MetaCyc:ENZRXN-3368; /ptools-xml/Enzymatic-Reaction/enzyme; reaction; evidence | supports | The activity links enzyme CPLX-2761 to 3-OXOADIPATE-ENOL-LACTONASE-RXN. Native evidence: EV-EXP-IDA-PURIFIED-PROTEIN. |
| pcad-hydrolysis-balance | MetaCyc:3-OXOADIPATE-ENOL-LACTONASE-RXN; /ptools-xml/Reaction/dblink[dblink-db="RHEA"]; left; right; reaction-direction | supports | The native reaction cross-references RHEA:10185; complete structures, formal charges, sides and coefficients agree with the selected directional equation. |
| pcad-product-ion | RHEA:10185; Aggregate rdf:Description by rdf:about: http://rdf.rhea-db.org/10185/rh:products -&gt; http://rdf.rhea-db.org/10184_R/rh:contains1 -&gt; http://rdf.rhea-db.org/Participant_10184_compound_1219/rh:compound -&gt; http://rdf.rhea-db.org/Compound_1219/rh:chebi | supports | RHEA:10185 places CHEBI:15775 on its products side with coefficient 1. |
| pcad-receiving-transferase | RHEA:12049; RDF 12049, substrates 12048_L, contains1 Participant_12048_compound_1219, Compound_1219 accession. Also 12048_R and 12049 equation. | supports | The CoA transferase accepts one 3-oxoadipate (CHEBI:15775) and one succinyl-CoA. The products are 3-oxoadipyl-CoA and succinate. The transferase therefore accepts the same ionic product that the hydrolase supplies. |
| pcar-response-genetics | PMID:3076176; Europe PMC MED, #/resultList/result/0/abstractText, PRS2000 derivatives and linkage results | supports | The genetic analysis of P. putida identified an apparent operon in the order pcaBDC. The authors distinguished the separated pcaE locus and reported a requirement for pcaR in the response to beta-ketoadipate. |
| pcar-reference | UniProtKB:Q52154; #/comments/0/texts/0/value / #/genes/0, #/references/0, #/comments/2, #/sequence/length / #/sequence/value, #/references/0/referenceComments/0 | supports | UniProtKB identifies pcaBDC, pcaIJ and pcaF as targets of positive regulation by PcaR. The reference is the PRS2000 pcaR product. The reviewed sequence has 291 residues, and the entry flags alternative possible translation starts. The genomic citation is Romero-Steiner et al. The nine N-terminal residues reported after cleavage in the later study agree with positions 2–10 of Q52154. Agreement in that segment does not establish the entire sequence of the assay preparation. |
| pcar-promoter-specificity | PMID:10231483; Results p. 255 and Fig. 1B–D, p. 256. Experimental procedures p. 261, PcaR purification / Summary p. 253, Results p. 254 and Figs. 2–3, pp. 256–257 | supports | The PRS2000-derived protein was expressed as a fusion in E. coli. After tag cleavage the reported N terminus matches the native comparison lacking initiator methionine. The authors interpret gel filtration of the cleaved protein as evidence for a homodimer in solution. The pcaBDC assignment is attributed to earlier genetics. Fig. 2 tests PcaR with pcaF, pcaIJ, pcaR and a short probe. Fig. 3 compares pcaR and pcaIJ probes with and without 3-oxoadipate. The experiments do not establish a pcaBDC footprint or binding stoichiometry. |
| pcar-assays | PMID:8083169; Original p. 5773, Table 1 (P. putida rows), Enzyme assays and Nucleotide sequence accession number | supports | Table 1 identifies PRS2000 and two pcaR insertion strains. The authors measured the catB, pcaB and pcaIJ products spectrophotometrically in extracts. The pcaR sequence accession is L33795. |
| pcar-activity-comparison | DOI:10.1128/jb.176.18.5771-5779.1994; Original p. 5775, Table 2, CMLE (pcaB) column and footnotes a–b / Original p. 5775, Table 2, MLE (catB) column and footnotes a–c | supports | With adipate added to glucose, PcaB activity rose from 120 to 1850 mU/mg in PRS2000. The corresponding values were 170 and 160 in PRS3015 and 140 and 162 in PRS4041. The two pcaR insertion strains lacked the large response of the parent. With adipate added to glucose, CatB activity rose from 31 to 196 mU/mg in PRS2000, from 47 to 110 in PRS3015 and from 20 to 67 in PRS4041. The authors used CatB as a control for the response to adipate. |
| cat-adipate-evidence | PMID:1262305; Publisher PDF text, pp. 276–277, Results, paragraph on adipate induction and Fig. 2, retained lines 395–416 / Publisher PDF text, Results p. 277, lines 414–416 / Publisher PDF text, Results p. 277, lines 414–416 after the description of Fig. 2 / Publisher PDF text, Results p. 276, following Table 2, lines 340–351 and pp. 276–277, lines 395–414 | supports | In PRS2000 and PRS2242 the authors plotted the response of carboxymuconolactone decarboxylase and muconolactone isomerase. The mutant required less adipate for comparable responses. Enzyme activities in extracts served as the readout. For the catechol branch, the report attributes coordinated synthesis of muconate cycloisomerase and muconolactone isomerase to a cited thesis. The isomerase is the catechol-branch readout in Fig. 2. The authors report that the cycloisomerase of the protocatechuate branch and the enol-lactone hydrolase responded similarly to the decarboxylase in wild-type and mutant cells. These comparisons are given in the text. The constitutive mutants concentrated adipate faster than their parental strains. The external concentrations needed for an enzyme response therefore cannot be interpreted as direct measures of regulator affinity. |
| catr-sequence | UniProtKB:P20667; #/genes/0, #/organism/taxonId, #/references/0, #/sequence/length / #/comments/0/texts/0/value | supports | The reviewed 289-residue regulator is the catR product from P. putida. The entry cites Rothmel et al. for its genomic sequence. It gives no strain in the organism field. The reviewed function distinguishes promoter occupancy by CatR without inducer from activation of catBC transcription in the presence of cis,cis-muconate. |
| catr-binding | PMID:1688844; Europe PMC MED record, #/resultList/result/0/abstractText, gel retardation and transcription | supports | The original catR study reports DNA binding with or without the inducer and identifies CatR as a positive regulator of catBC. The proposed autoregulatory role was inferred from dot blots. |
| catr-promoter-occupancy | PMID:1447146; Europe PMC MED record, #/resultList/result/0/abstractText, gel shift and DNase I footprinting results | supports | CatR bound promoter DNA without inducer. Muconate favored the second mobility-shift complex and extended the footprint by 27 base pairs. Occupancy of the activation site depended on an intact repression site. |
| catr-transcription | PMID:9079907; Europe PMC MED record, #/resultList/result/0/abstractText, in vitro transcription system and polymerase comparison | supports | The authors assayed P. putida catBCA transcription with E. coli RNA polymerase. CatR and cis,cis-muconate were both required. Truncation of the polymerase alpha subunit impaired activation. |
| catr-internal-site | PMID:9573187; Europe PMC MED record, #/resultList/result/0/abstractText, internal binding site and occupancy / Europe PMC MED record, #/resultList/result/0/abstractText, catB-lacZ reporter, mutagenesis and interpretation | supports | Footprinting and mobility shifts identified a weak CatR site inside catB, at +162 to +193 relative to the transcriptional start. The upstream sites increased CatR binding to this internal site. The authors combined reporter and internal-site mutation studies to infer repression. The loop model was proposed from site location, cooperativity and phasing. |
| pcar-regulon | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1bb3/196781/fceb3e04c855/jbacter00036-0197.png; PMC196781, printed p. 5771, abstract and opening account of the two branches. | supports | The 1994 study places pcaBDC, pcaIJ and pcaF under PcaR control. The authors distinguish the regulation of the initial oxygenase. The original pages cited separately here are parts of this single study. |
| pcar-length-and-binding | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1bb3/196781/a09543e4cbae/jbacter00036-0203.png; PMC196781, printed p. 5777, Discussion of the pcaR open reading frame, the induced operons and the pcaIJ promoter. Compare Fig. 3 on p. 5775. | supports | The text gives 292 amino acids, whereas Q52154 lists 291 residues. The binding experiment discussed for the pcaIJ promoter cannot establish a pcaBDC footprint. The operon assignment and site-specific binding have distinct evidence. |
| pcad-1966-access | https://pubmed.ncbi.nlm.nih.gov/5916392/; J Biol Chem 241, pp. 3787–3794, DOI 10.1016/S0021-9258(18)99840-6. Partial reproduction only, lines 0–1470, especially 5–7, 25, 1368 and the truncated final passage. | context_only | The excerpt identifies the original purification study and ends partway through the methods. It cannot verify the mass attributed to this study in the database. |

## Limits And Additional Notes

- The 1980 strain statement comes from a retained text extraction. Both subsequent strain tables were examined in original page scans.
- PcaD peptide data distinguish the compared protein sequences. Their combination does not establish a complete PRS2260 sequence, exact equality to NBRC 14164, a catalytic cysteine, or the native oligomeric state. The explicit PcaD trimer membership remains withheld.
- The inhibition and recovery experiments identify P. putida at species level. Fig. 2 values are approximate readings. The 33 kDa mass assumption underlies the molar comparison.
- The proposed nucleophilic role of a thiol and a possible thioester intermediate remain hypotheses. Neither isolated catalytic residues nor physiological feedback are assigned.
- The retained 1966 article excerpt stops in the methods. The MetaCyc 33 kDa citation remains an attribution. The 1980 miniprint supports the written estimates, but its Table II was insufficient for a reliable 54-cycle sequence comparison.
- The genetic result for pcaBDC is available in an author abstract. The 1994 pages represent one paper. Its reported length differs by one residue from the reviewed PcaR sequence, which flags possible alternative starts. A nine-residue match to the cleaved protein leaves the rest of that preparation unverified.
- The 1999 binding data concern other promoters. The solution dimer does not establish the complex at pcaBDC. The two insertion mutants and the parent support a comparison of extract activity. Different adipate uptake and the lack of gene-specific transcript measurements limit interpretation of the earlier comparisons.
- The catR reference lacks a strain designation. The four additional CatR papers were assessed from primary abstracts. The thesis cited for coordinated CatB synthesis and the original 1976 figure pixels were unavailable.
- CatR-dependent transcription and the proposed repressive effect of an internal site have separate evidence. The tested PcaR promoters cannot establish a footprint at pcaD.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T230838Z-putida-catechol-catr-pcar-and-hydrolysis
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of catechol degradation to β-ketoadipate
started_at: '2026-12-19T23:08:32.877469Z'
finished_at: '2026-12-19T23:08:38.575741Z'
reviewer:
  identity: codex
  kind: agent
  model: gpt-6
  independence: self_review
  independence_basis: The curator performed this self-review. It has no independent
    or human sign-off.
skill: review-yaml-record via curate-causal-graphs
completion: completed
verdict: needs_curation
scientific_review: true
summary: CatR links cis,cis-muconate to transcription from the shared catBCA promoter.
  The PcaR-controlled pcaBDC group supplies the hydrolase that completes this branch.
  The product connects to the next pathway. The native hydrolase assembly remains
  unresolved.
source:
  git_revision: 38ce2458a61a976839dd3daef67f1286cad59784
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 96b8349d21d8996f2e847eff57f1b7f15906682cad6640a446fdf861345a95ef
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 3f9493386d434a06340b941ecccd715020923b31badfeb9eb91a05c33ee390d1
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 0ad39b33a83923cc98bf1f29f58ffcdc8d7480f93a2dcce16ab2fc14b6ac6dd4
    role: context
  - path: data/pathways/catechol-degradation-to-beta-ketoadipate.yaml
    sha256: 80ee3c081ac239b69cd31dcb5df70e6e8068954af819041cd4fd0bc9a1adc686
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/putida-ortho-regulation-application.json
    sha256: 6ac5e8fb1af6fbe9ac3c656c31f1974c9aac0495fadae43c1362053718884799
    role: context
  - path: reviews/structured/20261218T112621Z-catechol-pcad-inhibition-recovery/review.yaml
    sha256: 02ed71dc21945318a3851840ad504ca94bcf20d025e51aa42986e946371e8a62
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
- target_id: MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
  path: data/pathways/catechol-degradation-to-beta-ketoadipate.yaml
  label: catechol degradation to β-ketoadipate
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/catechol-degradation-to-beta-ketoadipate.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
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
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/putida-ortho-regulation-release-1219/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/putida-ortho-regulation-release-1219/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 8844.74s (2:27:24)
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/catechol-degradation-to-beta-ketoadipate.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-19T23:08:38.575741Z'
  support: supports
  snapshot_sha256: 80ee3c081ac239b69cd31dcb5df70e6e8068954af819041cd4fd0bc9a1adc686
  summary: The record has 49 top-level edges and 59 references. CatR bound the promoter
    without inducer. Muconate changed the binding pattern, and both regulator and
    inducer were required for transcription with E. coli RNA polymerase. CatB activity
    rose with adipate in the parent and both pcaR mutants. PcaB lost its large response
    in the two mutants. These observations separate regulation of the early catechol
    steps from regulation of pcaD.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261218T112621Z-catechol-pcad-inhibition-recovery/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-19T23:08:38.575741Z'
  support: context_only
  snapshot_sha256: 02ed71dc21945318a3851840ad504ca94bcf20d025e51aa42986e946371e8a62
  summary: Keep the PcaD assembly finding open. The preparation supports catalysis
    and the source links the gene product to hydrolysis. The sequence comparison cannot
    distinguish the historical assembly models. The three adipate effects on enzyme
    synthesis and the repressive effect of the internal site remain predictions. No
    physical DNA loop, independent transcript quantities or purified single-chain
    activity is asserted.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
  locator: .temp/causal-graphs-2026-12-10/putida-ortho-regulation-release-1219/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/putida-ortho-regulation-release-1219/final-output-checks.json
  accessed_at: '2026-12-19T23:08:38.575741Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. All protein mappings are unchanged. The two references to the 1994 paper
    identify different scanned pages of one study.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/putida-ortho-regulation-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings, implementation scope and source-access limits.
  accessed_at: '2026-12-19T23:08:38.575741Z'
  support: supports
  snapshot_sha256: 6ac5e8fb1af6fbe9ac3c656c31f1974c9aac0495fadae43c1362053718884799
  summary: CatR bound the promoter without inducer. Muconate changed the binding pattern,
    and both regulator and inducer were required for transcription with E. coli RNA
    polymerase. CatB activity rose with adipate in the parent and both pcaR mutants.
    PcaB lost its large response in the two mutants. These observations separate regulation
    of the early catechol steps from regulation of pcaD.
- evidence_id: pcad-isolate
  kind: primary_source
  reference: PMID:7391022
  locator: Retained web extraction, Bacterial Strain and Growth Conditions, lines
    2147–2167.
  snapshot_sha256: 86421807d2b899e4bbff1294861b2b459b38042fef2d24712c0f52a8c3690bea
  support: supports
  summary: The authors describe the hydrolase source PRS2260 as a phage-resistant
    isolate from strain 2178.
  accessed_at: '2026-12-16T08:33:43.653892Z'
- evidence_id: pcad-parents
  kind: primary_source
  reference: PMID:6501217
  locator: Scanned article p. 624, Table 1, PRS2178 and PRS2015 rows, Parent strain
    column.
  snapshot_sha256: 97a9a7f3d4330d46686f0695de875383b259936dcf58cb05b4dbe2367ae409b3
  support: supports
  summary: The table lists PRS2015 as the parent of PRS2178 and PRS2000 as the parent
    of PRS2015.
  accessed_at: '2026-12-16T08:33:43.653892Z'
- evidence_id: pcad-type-origin
  kind: primary_source
  reference: PMID:8083169
  locator: Scanned article p. 5773, Table 1, first P. putida row.
  snapshot_sha256: e5f47abbeb8771c15867605846d4baece79616c397a1e975c47c6299d52c45d4
  support: supports
  summary: The strain list identifies PRS2000 as a wild-type derivative of PRS1 (ATCC
    12633).
  accessed_at: '2026-12-16T08:33:43.653892Z'
- evidence_id: pcad-type-catalogue
  kind: database
  reference: https://www.nite.go.jp/nbrc/catalogue/NBRCCatalogueDetailServlet?CAT=00014164&ID=IFO
  locator: NBRC 14164, catalogue heading and Other Culture Collection No. row. Digest
    covers only those two public HTML elements separated by a newline.
  snapshot_sha256: 6814a47dcd58ec88f59305438632af17be0ffccaf3f68dc2a2d0c975e8bb1ae3
  support: supports
  summary: The issuing catalogue for Pseudomonas putida NBRC 14164 lists ATCC 12633
    as a corresponding deposit.
  accessed_at: '2026-12-16T08:33:43.653892Z'
- evidence_id: pcad-n-terminus
  kind: primary_source
  reference: PMID:6776535
  locator: Scanned p. 5368, Figure 6, Pseudomonas Hydrolase rows numbered 1–20 and
    21–37; Figure 7, bottom row, checks positions 1–30. P. 5366 and reference 4 on
    p. 5369 identify the source study.
  support: supports
  snapshot_sha256: da334714258d021e1f51bf57ad0f5b3f514e976e9c0cd979688cd7ed85da7a0f
  summary: Mature residues 18–19 are Glu–Asn. Residue 36 is Arg. The full numbered
    N-terminal sequence was inspected against both comparator translations.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: pcad-tryptic
  kind: primary_source
  reference: PMID:3804974
  locator: Scanned p. 708, Figure 5, lower enol-lactone hydrolase row and caption,
    with accompanying Discussion and acknowledgments.
  support: supports
  snapshot_sha256: 8cd69e142b70dd859ea39b76f4273699eb7a951fa70db210a7ee36a1d687afdc
  summary: The 21-residue tryptic peptide from P. putida enol-lactone hydrolase was
    supplied by Yeh. The printed position 60 pertains to the separate dienelactone
    hydrolase row. The location in the enol-lactone hydrolase and the source strain
    were not specified.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: pcad-type-translation
  kind: primary_source
  reference: NCBIProtein:BAN52781.1
  locator: DDBJ DAD translation, NBRC 14164, gene pcaD, locus PP4_09280, precursor
    residues 2–38 and 172–192.
  support: supports
  snapshot_sha256: 9b5566928226110f862a9dc4e83f11ebf8a1b9916ba2c46d6f163828ff8fe67b
  summary: Of the N-terminal residues, 36/37 agree. The historical Arg36 aligns to
    Trp37 of the 263-residue reference translation. The internal peptide matches all
    21 residues at 172–192.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: pcad-kt2440
  kind: primary_source
  reference: UniProtKB:Q88N36
  locator: Retained UniProtKB entry, /sequence/value, precursor residues 2–38 and
    172–192.
  support: supports
  snapshot_sha256: ddd53c9c676d8848d435db93b0abd422af2b88ad7854893f2770299fe861eef1
  summary: KT2440 differs at three positions in the N-terminal comparison and at two
    positions in the independently published tryptic peptide comparison.
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: pcad-scheme
  kind: primary_source
  reference: PMID:6591865
  locator: Fig. 1 and caption, p. 103, hydrolysis and CoA-transfer arrows.
  snapshot_sha256: 3d31b58834688f30ff88173c8c578dc0823c99f8b3e82d70d8f0d32a43dd7d2a
  support: supports
  summary: The original scheme shows water and the enol-lactone as inputs and β-ketoadipate
    as the product passed to the next module. Formal ionic balance is from the reaction
    authority. The second enzyme lies outside this module.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: pcad-coupled
  kind: primary_source
  reference: PMID:6591865
  locator: Inhibition by β-ketoadipate, p. 103, left column. Results on pp. 103–104
    and Discussion on p. 104.
  snapshot_sha256: 3d31b58834688f30ff88173c8c578dc0823c99f8b3e82d70d8f0d32a43dd7d2a
  support: supports
  summary: The assay generated substrate with muconolactone isomerase. Additional
    isomerase did not reverse product inhibition. The two product concentrations,
    adipate and levulinate controls and lack of protection against the thiol reagent
    constrain the result. This assay supports the exact handoff from muconolactone
    isomerase.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: pcad-mass
  kind: primary_source
  reference: PMID:6591865
  locator: Chemicals and enzymes and Fig. 2, p. 103. Compare Figs. 3–5 on p. 104.
  snapshot_sha256: 3d31b58834688f30ff88173c8c578dc0823c99f8b3e82d70d8f0d32a43dd7d2a
  support: supports
  summary: A mass of 33 kDa was assumed in calculating molar amounts. The unpublished
    amino acid sequence is cited for the monomer interpretation. The Fig. 2 endpoint
    is consequently no independent measurement of subunit count. The other three figures
    concern different enzymes or preparations.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: pcad-pcmb
  kind: primary_source
  reference: PMID:6591865
  locator: Fig. 2a–b and Results, p. 103.
  snapshot_sha256: 3d31b58834688f30ff88173c8c578dc0823c99f8b3e82d70d8f0d32a43dd7d2a
  support: supports
  summary: The original curves show decreasing residual activity with increasing p-chloromercuribenzoate.
    The titration included 4 µM dithiothreitol. Its molar equivalents refer to an
    assumed enzyme mass. The donor strain is unspecified.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: pcad-recovery
  kind: primary_source
  reference: PMID:6591865
  locator: Inhibition of enol-lactone hydrolases, first paragraph on p. 103. Discussion
    on p. 104.
  snapshot_sha256: 3d31b58834688f30ff88173c8c578dc0823c99f8b3e82d70d8f0d32a43dd7d2a
  support: supports
  summary: The authors report 95% recovery with dithiothreitol after complete inhibition
    by p-chloromercuribenzoate. Inactivation by 5,5′-dithiobis(2-nitrobenzoic acid)
    did not show the same recovery. Only the previously inhibited enzyme is the object
    of the positive effect. The data do not identify a modified residue by sequence.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: pcad-reagent
  kind: database
  reference: PubChem:21226146
  locator: Original PubChem property response, PropertyTable.Properties[0], CID 21226146.
  snapshot_sha256: b51a5fe76412c7b84e144b955890d3ca0aee4a0e404f037728285668a669442a
  support: supports
  summary: The benzoate anion retains chlorine and has charge −1. Comparison with
    ChEBI 255 distinguishes the neutral acid and the chlorine-free mercuribenzoate.
    The solution species and reagent stereochemistry were not measured in the enzyme
    study.
  accessed_at: '2026-12-18T11:26:21.790853Z'
- evidence_id: pcad-denaturation
  kind: primary_source
  reference: PMID:7391022
  locator: Retained miniprint, Molecular weight, lines 2900–3032, Figs. 4–5 referenced
    in text / Retained miniprint, p. 6340 and legends to Figs. 6–7, lines 3232–3414
    and 4600–4740 / Retained miniprint, Subunit size, lines 3414–3550, and Table III,
    lines 4741–4890
  snapshot_sha256: 86421807d2b899e4bbff1294861b2b459b38042fef2d24712c0f52a8c3690bea
  support: supports
  summary: The authors report 30–33 kDa by gel filtration. Equilibrium sedimentation
    gave about 29 kDa at the highest observable concentration and an extrapolated
    estimate of 31 kDa. These measurements address the native preparation. The major
    electrophoretic species migrated near 33 kDa before the additional denaturation
    step. The Fig. 7 caption assigns 10.8 kDa to the single band after that treatment.
    The authors interpreted the lower apparent mass as the subunit size. The composition
    analysis gave minimum mass estimates near 11.1–11.2 kDa by seeking approximately
    integral residue counts. This estimate uses composition rather than a complete
    sequence or a direct count of chains.
  accessed_at: '2026-12-19T23:08:38.575741Z'
- evidence_id: pcad-calculated-chain
  kind: database
  reference: NCBIProtein:BAN52781.1
  locator: DDBJ BAN52781.1, LOCUS, FEATURES/protein and BEGIN residues 1–263
  snapshot_sha256: 9b5566928226110f862a9dc4e83f11ebf8a1b9916ba2c46d6f163828ff8fe67b
  support: supports
  summary: The NBRC 14164 pcaD translation has 263 amino acids. Its calculated mean
    mass is 28.61 kDa for one unmodified chain, or 28.47 kDa when omitting the initial
    methionine. This comparison does not measure processing or assembly in PRS2260.
  accessed_at: '2026-12-19T23:08:38.575741Z'
- evidence_id: pcad-kt-comparison
  kind: database
  reference: UniProtKB:Q88N36
  locator: '#/sequence/length, #/sequence/molWeight, #/sequence/value / #/genes/0,
    #/proteinDescription/submissionNames/0, #/uniProtKBCrossReferences/17'
  snapshot_sha256: ddd53c9c676d8848d435db93b0abd422af2b88ad7854893f2770299fe861eef1
  support: supports
  summary: Q88N36 has 263 residues and an annotated mass of 28,656 Da. Direct comparison
    to BAN52781.1 gives 246 matches in 263 aligned positions. The two full-length
    reference proteins have similar calculated masses despite their sequence differences.
    The KT2440 submission associates PP_1380 (pcaD) with EC 3.1.1.24. The 3-oxoadipate
    enol-lactonase activity term carries electronic evidence from the EC annotation.
    This is annotation support only.
  accessed_at: '2026-12-19T23:08:38.575741Z'
- evidence_id: pcad-monomer-source
  kind: database
  reference: MetaCyc:MONOMER-3221
  locator: /ptools-xml/Protein/molecular-weight-exp and nested citation/Publication/pubmed-id
    / /ptools-xml/Protein/synonym, gene/Gene, component-of/Protein and dblink[dblink-db="UNIPROT"]
  snapshot_sha256: bef54b62a37d74247a167bdb3b83c699bb5bf0be60a575b24d224c4f294f9e71
  support: supports
  summary: The source cites PMID:7391022 for its 11 kDa subunit field. The low mass
    in that paper is conditional on the electrophoretic treatment and the interpretation
    of the composition data. The PcaD protein frame links gene G-2289 and controller
    CPLX-2761. Its UniProt cross-reference points to Q88N36. A database link to this
    KT2440 record cannot identify the PRS2260 allele.
  accessed_at: '2026-12-19T23:08:38.575741Z'
- evidence_id: pcad-native-source
  kind: database
  reference: MetaCyc:CPLX-2761
  locator: /ptools-xml/Protein/molecular-weight-exp and nested citation/Publication/pubmed-id
    / /ptools-xml/Protein/component, catalyzes/Enzymatic-Reaction, comment (first
    paragraph)
  snapshot_sha256: 47b3c6b84e9dffb235b17eb4a47da3f67d90d2f1d73216e44c6ad386651094ef
  support: supports
  summary: The 33 kDa mass field cites PMID:5916392. This is a MetaCyc attribution.
    The retained partial text of that paper does not independently verify this value.
    MetaCyc names the MONOMER-3221 product in the description of the shared hydrolysis
    step and assigns ENZRXN-3368 to CPLX-2761. The stored coefficient of three is
    a separate assembly interpretation.
  accessed_at: '2026-12-19T23:08:38.575741Z'
- evidence_id: pcad-enzymatic-source
  kind: database
  reference: MetaCyc:ENZRXN-3368
  locator: /ptools-xml/Enzymatic-Reaction/enzyme; reaction; evidence
  snapshot_sha256: 63811b8900c5a700e97dada418b38c3fd46b77189636b1ad1d17cc1d7202ebcc
  support: supports
  summary: 'The activity links enzyme CPLX-2761 to 3-OXOADIPATE-ENOL-LACTONASE-RXN.
    Native evidence: EV-EXP-IDA-PURIFIED-PROTEIN.'
  accessed_at: '2026-12-19T23:08:38.575741Z'
- evidence_id: pcad-hydrolysis-balance
  kind: database
  reference: MetaCyc:3-OXOADIPATE-ENOL-LACTONASE-RXN
  locator: /ptools-xml/Reaction/dblink[dblink-db="RHEA"]; left; right; reaction-direction
  snapshot_sha256: 7a438bdff84971939300f99d5202a19abccaee11ea2a909a931ccd9edfc902be
  support: supports
  summary: The native reaction cross-references RHEA:10185; complete structures, formal
    charges, sides and coefficients agree with the selected directional equation.
  accessed_at: '2026-12-19T23:08:38.575741Z'
- evidence_id: pcad-product-ion
  kind: database
  reference: RHEA:10185
  locator: 'Aggregate rdf:Description by rdf:about: http://rdf.rhea-db.org/10185/rh:products
    -> http://rdf.rhea-db.org/10184_R/rh:contains1 -> http://rdf.rhea-db.org/Participant_10184_compound_1219/rh:compound
    -> http://rdf.rhea-db.org/Compound_1219/rh:chebi'
  snapshot_sha256: e2ea8dd975a57dd3fd20ff1ae4b1f80bd369d23532a22d9c36c7c20c61fefc16
  support: supports
  summary: RHEA:10185 places CHEBI:15775 on its products side with coefficient 1.
  accessed_at: '2026-12-19T23:08:38.575741Z'
- evidence_id: pcad-receiving-transferase
  kind: database
  reference: RHEA:12049
  locator: RDF 12049, substrates 12048_L, contains1 Participant_12048_compound_1219,
    Compound_1219 accession. Also 12048_R and 12049 equation.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The CoA transferase accepts one 3-oxoadipate (CHEBI:15775) and one succinyl-CoA.
    The products are 3-oxoadipyl-CoA and succinate. The transferase therefore accepts
    the same ionic product that the hydrolase supplies.
  accessed_at: '2026-12-19T23:08:38.575741Z'
- evidence_id: pcar-response-genetics
  kind: primary_source
  reference: PMID:3076176
  locator: 'Europe PMC MED, #/resultList/result/0/abstractText, PRS2000 derivatives
    and linkage results'
  snapshot_sha256: b220394fe037180ddee4ce685d94ff02f7763b61a53ccd5f75c29f020ef00107
  support: supports
  summary: The genetic analysis of P. putida identified an apparent operon in the
    order pcaBDC. The authors distinguished the separated pcaE locus and reported
    a requirement for pcaR in the response to beta-ketoadipate.
  accessed_at: '2026-12-19T23:08:38.575741Z'
- evidence_id: pcar-reference
  kind: database
  reference: UniProtKB:Q52154
  locator: '#/comments/0/texts/0/value / #/genes/0, #/references/0, #/comments/2,
    #/sequence/length / #/sequence/value, #/references/0/referenceComments/0'
  snapshot_sha256: 408333fab03c6183dfb9e6a98a5b1416605d0dcd2dc35ed738a2335fa1b64c06
  support: supports
  summary: UniProtKB identifies pcaBDC, pcaIJ and pcaF as targets of positive regulation
    by PcaR. The reference is the PRS2000 pcaR product. The reviewed sequence has
    291 residues, and the entry flags alternative possible translation starts. The
    genomic citation is Romero-Steiner et al. The nine N-terminal residues reported
    after cleavage in the later study agree with positions 2–10 of Q52154. Agreement
    in that segment does not establish the entire sequence of the assay preparation.
  accessed_at: '2026-12-19T23:08:38.575741Z'
- evidence_id: pcar-promoter-specificity
  kind: primary_source
  reference: PMID:10231483
  locator: Results p. 255 and Fig. 1B–D, p. 256. Experimental procedures p. 261, PcaR
    purification / Summary p. 253, Results p. 254 and Figs. 2–3, pp. 256–257
  snapshot_sha256: e41ca12832151a5d44093e720945e71e6dc07da4520e40df81b0f97fb072a71d
  support: supports
  summary: The PRS2000-derived protein was expressed as a fusion in E. coli. After
    tag cleavage the reported N terminus matches the native comparison lacking initiator
    methionine. The authors interpret gel filtration of the cleaved protein as evidence
    for a homodimer in solution. The pcaBDC assignment is attributed to earlier genetics.
    Fig. 2 tests PcaR with pcaF, pcaIJ, pcaR and a short probe. Fig. 3 compares pcaR
    and pcaIJ probes with and without 3-oxoadipate. The experiments do not establish
    a pcaBDC footprint or binding stoichiometry.
  accessed_at: '2026-12-19T23:08:38.575741Z'
- evidence_id: pcar-assays
  kind: primary_source
  reference: PMID:8083169
  locator: Original p. 5773, Table 1 (P. putida rows), Enzyme assays and Nucleotide
    sequence accession number
  snapshot_sha256: e5f47abbeb8771c15867605846d4baece79616c397a1e975c47c6299d52c45d4
  support: supports
  summary: Table 1 identifies PRS2000 and two pcaR insertion strains. The authors
    measured the catB, pcaB and pcaIJ products spectrophotometrically in extracts.
    The pcaR sequence accession is L33795.
  accessed_at: '2026-12-19T23:08:38.575741Z'
- evidence_id: pcar-activity-comparison
  kind: primary_source
  reference: DOI:10.1128/jb.176.18.5771-5779.1994
  locator: Original p. 5775, Table 2, CMLE (pcaB) column and footnotes a–b / Original
    p. 5775, Table 2, MLE (catB) column and footnotes a–c
  snapshot_sha256: abba5579e7e9e0855852732d722cd5d1805bcfbddce8e587091dd4ee572866c0
  support: supports
  summary: With adipate added to glucose, PcaB activity rose from 120 to 1850 mU/mg
    in PRS2000. The corresponding values were 170 and 160 in PRS3015 and 140 and 162
    in PRS4041. The two pcaR insertion strains lacked the large response of the parent.
    With adipate added to glucose, CatB activity rose from 31 to 196 mU/mg in PRS2000,
    from 47 to 110 in PRS3015 and from 20 to 67 in PRS4041. The authors used CatB
    as a control for the response to adipate.
  accessed_at: '2026-12-19T23:08:38.575741Z'
- evidence_id: cat-adipate-evidence
  kind: primary_source
  reference: PMID:1262305
  locator: Publisher PDF text, pp. 276–277, Results, paragraph on adipate induction
    and Fig. 2, retained lines 395–416 / Publisher PDF text, Results p. 277, lines
    414–416 / Publisher PDF text, Results p. 277, lines 414–416 after the description
    of Fig. 2 / Publisher PDF text, Results p. 276, following Table 2, lines 340–351
    and pp. 276–277, lines 395–414
  snapshot_sha256: 6f4c7f1897fac733e8a0363f7c79ebd95dca9375126c9155f5689581dea97c9e
  support: supports
  summary: In PRS2000 and PRS2242 the authors plotted the response of carboxymuconolactone
    decarboxylase and muconolactone isomerase. The mutant required less adipate for
    comparable responses. Enzyme activities in extracts served as the readout. For
    the catechol branch, the report attributes coordinated synthesis of muconate cycloisomerase
    and muconolactone isomerase to a cited thesis. The isomerase is the catechol-branch
    readout in Fig. 2. The authors report that the cycloisomerase of the protocatechuate
    branch and the enol-lactone hydrolase responded similarly to the decarboxylase
    in wild-type and mutant cells. These comparisons are given in the text. The constitutive
    mutants concentrated adipate faster than their parental strains. The external
    concentrations needed for an enzyme response therefore cannot be interpreted as
    direct measures of regulator affinity.
  accessed_at: '2026-12-19T23:08:38.575741Z'
- evidence_id: catr-sequence
  kind: database
  reference: UniProtKB:P20667
  locator: '#/genes/0, #/organism/taxonId, #/references/0, #/sequence/length / #/comments/0/texts/0/value'
  snapshot_sha256: f88e3390990bc31f1349d73d1f3793f194a970d9e7e0664e9216d25fc1be71a5
  support: supports
  summary: The reviewed 289-residue regulator is the catR product from P. putida.
    The entry cites Rothmel et al. for its genomic sequence. It gives no strain in
    the organism field. The reviewed function distinguishes promoter occupancy by
    CatR without inducer from activation of catBC transcription in the presence of
    cis,cis-muconate.
  accessed_at: '2026-12-19T23:08:38.575741Z'
- evidence_id: catr-binding
  kind: primary_source
  reference: PMID:1688844
  locator: 'Europe PMC MED record, #/resultList/result/0/abstractText, gel retardation
    and transcription'
  snapshot_sha256: 557df88882595b4f8630dad32df1ff4bb2bae6059d64ec383a668c79d4552156
  support: supports
  summary: The original catR study reports DNA binding with or without the inducer
    and identifies CatR as a positive regulator of catBC. The proposed autoregulatory
    role was inferred from dot blots.
  accessed_at: '2026-12-19T23:08:38.575741Z'
- evidence_id: catr-promoter-occupancy
  kind: primary_source
  reference: PMID:1447146
  locator: 'Europe PMC MED record, #/resultList/result/0/abstractText, gel shift and
    DNase I footprinting results'
  snapshot_sha256: 2e25db0a5650160cf700eeb9da452af6b516f2356ad05102473dc5ef89add417
  support: supports
  summary: CatR bound promoter DNA without inducer. Muconate favored the second mobility-shift
    complex and extended the footprint by 27 base pairs. Occupancy of the activation
    site depended on an intact repression site.
  accessed_at: '2026-12-19T23:08:38.575741Z'
- evidence_id: catr-transcription
  kind: primary_source
  reference: PMID:9079907
  locator: 'Europe PMC MED record, #/resultList/result/0/abstractText, in vitro transcription
    system and polymerase comparison'
  snapshot_sha256: 93dbefe118772491de4abebc939632a4c10e8050c7447b43c2b8a2cc9a64a6e3
  support: supports
  summary: The authors assayed P. putida catBCA transcription with E. coli RNA polymerase.
    CatR and cis,cis-muconate were both required. Truncation of the polymerase alpha
    subunit impaired activation.
  accessed_at: '2026-12-19T23:08:38.575741Z'
- evidence_id: catr-internal-site
  kind: primary_source
  reference: PMID:9573187
  locator: 'Europe PMC MED record, #/resultList/result/0/abstractText, internal binding
    site and occupancy / Europe PMC MED record, #/resultList/result/0/abstractText,
    catB-lacZ reporter, mutagenesis and interpretation'
  snapshot_sha256: c06094a5fa5098bcd97fcfee2a191565ff028b5783f63e2166b9220be6a20e6a
  support: supports
  summary: Footprinting and mobility shifts identified a weak CatR site inside catB,
    at +162 to +193 relative to the transcriptional start. The upstream sites increased
    CatR binding to this internal site. The authors combined reporter and internal-site
    mutation studies to infer repression. The loop model was proposed from site location,
    cooperativity and phasing.
  accessed_at: '2026-12-19T23:08:38.575741Z'
- evidence_id: pcar-regulon
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1bb3/196781/fceb3e04c855/jbacter00036-0197.png
  locator: PMC196781, printed p. 5771, abstract and opening account of the two branches.
  snapshot_sha256: d3d987b507eb8c69216b87adc9fa3b49229114690f9962cb582278f9befdaca3
  support: supports
  summary: The 1994 study places pcaBDC, pcaIJ and pcaF under PcaR control. The authors
    distinguish the regulation of the initial oxygenase. The original pages cited
    separately here are parts of this single study.
  accessed_at: '2026-12-19T23:08:38.575741Z'
- evidence_id: pcar-length-and-binding
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/1bb3/196781/a09543e4cbae/jbacter00036-0203.png
  locator: PMC196781, printed p. 5777, Discussion of the pcaR open reading frame,
    the induced operons and the pcaIJ promoter. Compare Fig. 3 on p. 5775.
  snapshot_sha256: 9259c1e2f2c08c23790e8a11cfacbc593b56729b95c3b2fad1e2c3a697eb0737
  support: supports
  summary: The text gives 292 amino acids, whereas Q52154 lists 291 residues. The
    binding experiment discussed for the pcaIJ promoter cannot establish a pcaBDC
    footprint. The operon assignment and site-specific binding have distinct evidence.
  accessed_at: '2026-12-19T23:08:38.575741Z'
- evidence_id: pcad-1966-access
  kind: primary_source
  reference: https://pubmed.ncbi.nlm.nih.gov/5916392/
  locator: J Biol Chem 241, pp. 3787–3794, DOI 10.1016/S0021-9258(18)99840-6. Partial
    reproduction only, lines 0–1470, especially 5–7, 25, 1368 and the truncated final
    passage.
  snapshot_sha256: 3fc21a3f04dc681f6cb4108aeec35febc2e404ece21062e7b7831f9e6a4f62f4
  support: context_only
  summary: The excerpt identifies the original purification study and ends partway
    through the methods. It cannot verify the mass attributed to this study in the
    database.
  accessed_at: '2026-12-19T23:08:38.575741Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: CatR links cis,cis-muconate to transcription from the shared catBCA promoter.
    The PcaR-controlled pcaBDC group supplies the hydrolase that completes this branch.
    The product connects to the next pathway. The native hydrolase assembly remains
    unresolved.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
  evidence_ids:
  - native
  - pcad-denaturation
  - pcad-calculated-chain
  - pcad-kt-comparison
  - pcad-monomer-source
  - pcad-native-source
  - pcad-enzymatic-source
  - pcad-hydrolysis-balance
  - pcad-product-ion
  - pcad-receiving-transferase
  - pcar-response-genetics
  - pcar-reference
  - pcar-promoter-specificity
  - pcar-assays
  - pcar-activity-comparison
  - cat-adipate-evidence
  - catr-sequence
  - catr-binding
  - catr-promoter-occupancy
  - catr-transcription
  - catr-internal-site
  - pcar-regulon
  - pcar-length-and-binding
  - pcad-1966-access
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: CatR bound the promoter without inducer. Muconate changed the binding pattern,
    and both regulator and inducer were required for transcription with E. coli RNA
    polymerase. CatB activity rose with adipate in the parent and both pcaR mutants.
    PcaB lost its large response in the two mutants. These observations separate regulation
    of the early catechol steps from regulation of pcaD. Four author abstracts distinguish
    promoter occupancy, activation and the proposed internal repression site. The
    three target genes share a promoter. The 1976 study plots CatC activity, cites
    a thesis for CatB coordination and describes PcaD in prose. Four balanced conversions
    lead from catechol to the 3-oxoadipate dianion accepted by the downstream CoA
    transferase. Both reference protein mappings remain unchanged.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
  evidence_ids:
  - native
  - pcad-denaturation
  - pcad-calculated-chain
  - pcad-kt-comparison
  - pcad-monomer-source
  - pcad-native-source
  - pcad-enzymatic-source
  - pcad-hydrolysis-balance
  - pcad-product-ion
  - pcad-receiving-transferase
  - pcar-response-genetics
  - pcar-reference
  - pcar-promoter-specificity
  - pcar-assays
  - pcar-activity-comparison
  - cat-adipate-evidence
  - catr-sequence
  - catr-binding
  - catr-promoter-occupancy
  - catr-transcription
  - catr-internal-site
  - pcar-regulon
  - pcar-length-and-binding
  - pcad-1966-access
- assessment_id: remaining-gaps
  area: completeness
  topic: Reassessment of previous findings and remaining evidence gaps
  outcome: concern
  summary: Keep the PcaD assembly finding open. The preparation supports catalysis
    and the source links the gene product to hydrolysis. The sequence comparison cannot
    distinguish the historical assembly models. The three adipate effects on enzyme
    synthesis and the repressive effect of the internal site remain predictions. No
    physical DNA loop, independent transcript quantities or purified single-chain
    activity is asserted.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
  evidence_ids:
  - native
  - pcad-denaturation
  - pcad-calculated-chain
  - pcad-kt-comparison
  - pcad-monomer-source
  - pcad-native-source
  - pcad-enzymatic-source
  - pcad-hydrolysis-balance
  - pcad-product-ion
  - pcad-receiving-transferase
  - pcar-response-genetics
  - pcar-reference
  - pcar-promoter-specificity
  - pcar-assays
  - pcar-activity-comparison
  - cat-adipate-evidence
  - catr-sequence
  - catr-binding
  - catr-promoter-occupancy
  - catr-transcription
  - catr-internal-site
  - pcar-regulon
  - pcar-length-and-binding
  - pcad-1966-access
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
  evidence_ids:
  - projection
findings:
- finding_id: pcad-assembly
  issue_key: aromatic-cleavage-20261212-pcad-assembly
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: The hydrolase titration assumes a molecular mass and leaves the chain count
    open
  description: The PRS2260 hydrolase gave 30–33 kDa by gel filtration and about 29–31
    kDa by sedimentation. The 1980 trimer interpretation rests on a band near 11 kDa
    after further denaturation and a minimum mass estimated from composition. The
    1984 monomer statement cites unpublished sequencing. Its titration assumes 33
    kDa. The strain pedigree leads to PRS1, a deposit corresponding to NBRC 14164.
    A single unmodified NBRC chain has a calculated mass of 28.61 kDa and matches
    36 of 37 residues in the historical N terminus. The exact match of a second peptide
    has no strain attribution. Neither the full PRS2260 sequence nor an independent
    native chain count follows from this comparison.
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
  field_paths:
  - participants[id=MetaCyc:CPLX-2761]
  - mechanistic_edges[id=cat-027]
  - references[id=PMID:7391022]
  - references[id=PMID:6501217]
  - references[id=PMID:8083169]
  - references[id=NCBIProtein:BAN52781.1]
  - references[id=PMID:6591865]
  - mechanistic_edges[id=cat-pcmb-hydrolase]
  - mechanistic_edges[id=cat-dtnb-hydrolase]
  - mechanistic_edges[id=cat-dtt-hydrolase-recovery]
  - mechanistic_edges[id=cat-pcad-enables-hydrolysis]
  - participants[id=MetaCyc:MONOMER-3221]
  - references[id=UniProtKB:Q88N36]
  - references[id=MetaCyc:CPLX-2761]
  - references[id=MetaCyc:MONOMER-3221]
  evidence_ids:
  - native
  - pcad-isolate
  - pcad-parents
  - pcad-type-origin
  - pcad-type-catalogue
  - pcad-n-terminus
  - pcad-tryptic
  - pcad-type-translation
  - pcad-kt2440
  - predecessor
  - pcad-scheme
  - pcad-coupled
  - pcad-mass
  - pcad-pcmb
  - pcad-recovery
  - pcad-reagent
  - pcad-denaturation
  - pcad-calculated-chain
  - pcad-kt-comparison
  - pcad-monomer-source
  - pcad-native-source
  - pcad-enzymatic-source
  - pcad-hydrolysis-balance
  - pcad-1966-access
  normalization_reason: The PRS2260 ancestry and the comparator choice are documented.
    The available data do not establish the oligomeric state of that preparation.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/catechol-degradation-to-beta-ketoadipate.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261212T161317Z-catechol-ortho-putida-causal-graph
    finding_id: pcad-assembly
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T120535Z-pcad-catechol-ortho-putida-evidence-followup
    finding_id: pcad-assembly
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-catechol-ortho-pcad-peptide-evidence
    finding_id: pcad-assembly
  - repository: CultureBotAI/PathwayMech
    review_id: 20261216T083432Z-catechol-pcad-strain-lineage
    finding_id: pcad-assembly
  - repository: CultureBotAI/PathwayMech
    review_id: 20261218T112621Z-catechol-pcad-inhibition-recovery
    finding_id: pcad-assembly
actions:
- action_id: resolve-pcad-assembly
  description: Check for a published sequence and a measurement of native assembly
    on the same identified PRS2260 preparation. Distinguish native mass, migration
    after denaturation, composition estimates and assumed mass in activity titrations.
    Retain evidence for the PcaD reaction without assigning a subunit count from the
    ancestral reference.
  finding_ids:
  - pcad-assembly
  target_ids:
  - MetaCyc:CATECHOL-ORTHO-CLEAVAGE-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/catechol-degradation-to-beta-ketoadipate.yaml
    role: maintained pathway record
  acceptance_checks:
  - Inspect original preparation-specific oligomer measurements and exact sequence
    or strain identity.
  - Preserve competing historical evidence and source-access limits. Write supported
    corrections through native history and save a successor assessment after required
    checks.
limitations:
- The 1980 strain statement comes from a retained text extraction. Both subsequent
  strain tables were examined in original page scans.
- PcaD peptide data distinguish the compared protein sequences. Their combination
  does not establish a complete PRS2260 sequence, exact equality to NBRC 14164, a
  catalytic cysteine, or the native oligomeric state. The explicit PcaD trimer membership
  remains withheld.
- The inhibition and recovery experiments identify P. putida at species level. Fig.
  2 values are approximate readings. The 33 kDa mass assumption underlies the molar
  comparison.
- The proposed nucleophilic role of a thiol and a possible thioester intermediate
  remain hypotheses. Neither isolated catalytic residues nor physiological feedback
  are assigned.
- The retained 1966 article excerpt stops in the methods. The MetaCyc 33 kDa citation
  remains an attribution. The 1980 miniprint supports the written estimates, but its
  Table II was insufficient for a reliable 54-cycle sequence comparison.
- The genetic result for pcaBDC is available in an author abstract. The 1994 pages
  represent one paper. Its reported length differs by one residue from the reviewed
  PcaR sequence, which flags possible alternative starts. A nine-residue match to
  the cleaved protein leaves the rest of that preparation unverified.
- The 1999 binding data concern other promoters. The solution dimer does not establish
  the complex at pcaBDC. The two insertion mutants and the parent support a comparison
  of extract activity. Different adipate uptake and the lack of gene-specific transcript
  measurements limit interpretation of the earlier comparisons.
- The catR reference lacks a strain designation. The four additional CatR papers were
  assessed from primary abstracts. The thesis cited for coordinated CatB synthesis
  and the original 1976 figure pixels were unavailable.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261218T112621Z-catechol-pcad-inhibition-recovery
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- CatR-dependent transcription and the proposed repressive effect of an internal site
  have separate evidence. The tested PcaR promoters cannot establish a footprint at
  pcaD.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
