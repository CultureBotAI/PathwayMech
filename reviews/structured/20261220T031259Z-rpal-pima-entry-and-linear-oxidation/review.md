# Scientific successor review of benzoyl-CoA degradation III (anaerobic)

- Review: 20261220T031259Z-rpal-pima-entry-and-linear-oxidation
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-20T03:12:57.994531Z
- Finished UTC: 2026-12-20T03:12:59.788426Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The graph distinguishes two ways to reach pimeloyl-CoA. BadI opens a cyclic keto thioester and PimA activates free pimelate. The subsequent oxidations, hydration and thiolysis still lack protein-specific evidence in R. palustris.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 91332cd98d488adfac212b48e4e97993fd6e6a76.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:P321-PWY | data/pathways/benzoyl-coa-degradation-iii-anaerobic.yaml | maintained | benzoyl-CoA degradation III (anaerobic) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:P321-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:P321-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/anaerobic-benzoyl-variants-release-1219/kgx | passed | True | MetaCyc:P321-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:P321-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:P321-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:P321-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:P321-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:P321-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:P321-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:P321-PWY | 8448 passed, 3 skipped, 22 warnings in 8784.10s (2:26:24) |
| git diff --check | passed | True | MetaCyc:P321-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:P321-PWY.

The graph distinguishes two ways to reach pimeloyl-CoA. BadI opens a cyclic keto thioester and PimA activates free pimelate. The subsequent oxidations, hydration and thiolysis still lack protein-specific evidence in R. palustris.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:P321-PWY.

The ligase assay follows labeled pimelate into the thioester. A separate assay detects AMP indirectly. The caprylate preference and negative benzoate test distinguish substrate specificity from the transcriptional response. The independent BadI evidence separates the minor reactive component from the major starting peak. The later solvent experiment supports inversion. His-BadH did not oxidize the linear hydroxy thioester. The eight new edges distinguish the complete ligase equation from the proposed transfer into oxidation. The historical and current PimA proteins agree at all 552 positions. The archived BadI sequences both have Lys24 despite the printed Asp24. Peptides, gene order and unchanged translations distinguish the Thauera reductase A and B products despite a duplicated gene label.

### Reassessment of previous findings and remaining evidence gaps

completeness: concern. Targets: MetaCyc:P321-PWY.

Keep the lower catalyst finding open. Direct evidence for both entries narrows the uncertainty to the downstream enzymes, the proposed PimCD assembly and the electron acceptors. Growth and abundance measurements do not identify the catalyst of the eighth step.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:P321-PWY.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### lower-catalyst-gap: Individual lower C7 catalysts in R. palustris remain unresolved

major / open / confirmed; issue key: p321-20261212-lower-catalysts.

The two partially purified activities yielded a linear hydroxy thioester, but the individual proteins and acceptor remain unidentified. EC and Rhea cite the same LP-1 study for the first oxidation. That extract used ferricyanide. The later review labels the next oxidation PimE despite the CGA009 frameshift. The proposed second role for PimF and the possibility of a separate oxidoreductase remain unresolved. The PimA assay, operon deletion and CGA010 abundance comparisons do not establish the roles of PimC, PimD, PimF or PimB on their proposed substrates.

Disposition: The experiment behind three database annotations tests an operon deletion. The CGA009 sequence correction preserves the pimE frameshift. The additional proteomics measurements are from CGA010. Neither the genotype comparison nor protein abundance identifies the catalyst or the electron acceptor.

## Recommended Actions And Acceptance Checks

### resolve-lower-catalysts

Seek protein-specific evidence for oxidation of pimeloyl-CoA, hydration of its enoyl product, oxidation of the hydroxy thioester and thiolysis in R. palustris. Check the electron acceptor and the proposed PimCD assembly. Distinguish a second PimF activity from other dehydrogenases and distinguish pimelate activation from benzoate turnover.

- Verify enzyme identity, taxon or strain, construct, reaction substrates/products and direct biochemical or genetic evidence.
- Preserve prediction versus measurement and cross-species distinctions; save supported changes through native history with a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/benzoyl-coa-degradation-iii-anaerobic.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 125 top-level edges and 138 references. The ligase assay follows labeled pimelate into the thioester. A separate assay detects AMP indirectly. The caprylate preference and negative benzoate test distinguish substrate specificity from the transcriptional response. The independent BadI evidence separates the minor reactive component from the major starting peak. The later solvent experiment supports inversion. His-BadH did not oxidize the linear hydroxy thioester. |
| predecessor | reviews/structured/20261218T082408Z-rpal-badh-badi-pim-oxidation/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Keep the lower catalyst finding open. Direct evidence for both entries narrows the uncertainty to the downstream enzymes, the proposed PimCD assembly and the electron acceptors. Growth and abundance measurements do not identify the catalyst of the eighth step. |
| projection | Final generated record page and KGX export for MetaCyc:P321-PWY; .temp/causal-graphs-2026-12-10/anaerobic-benzoyl-variants-release-1219/final-projection-reading.json and .temp/causal-graphs-2026-12-10/anaerobic-benzoyl-variants-release-1219/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. All protein mappings are unchanged. The primary and auxiliary source files are distinguished by their checksums. |
| source-bindings | research/causal_graphs/2026-12-10/anaerobic-benzoyl-variants-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | The ligase assay follows labeled pimelate into the thioester. A separate assay detects AMP indirectly. The caprylate preference and negative benzoate test distinguish substrate specificity from the transcriptional response. The independent BadI evidence separates the minor reactive component from the major starting peak. The later solvent experiment supports inversion. His-BadH did not oxidize the linear hydroxy thioester. |
| 1994-extract | PMID:16349272 https://doi.org/10.1128/aem.60.6.1775-1782.1994; Original scan pp. 1778–1781, Figures 3, 4 and 6, and Table 3 including its direction-specific footnotes. | supports | Benzoate-induced extracts supported coupled hydration and oxidation. Cell TLC did not resolve the two cyclic keto/hydroxy compounds. The hydrolase extract yielded derivatized pimelate for GC–MS. |
| lower-fractions | PMID:10781543; Materials and Methods, substrate synthesis paragraph; Results, purified tagged BadH substrate comparisons. | supports | The authors generated the C7 hydroxy product with two partially purified activities. They identify neither protein and give no underlying fractionation dataset. Purified BadH separately lacked detected activity on the C7 hydroxyacyl-CoA. |
| harrison-genetics | PMID:15758219; 2005 article pp. 728–734, Table 2, Figure 1 and Discussion of the −1 frameshift at historical genomic position 4192036. | supports | The lower operon deletion has a growth phenotype. The authors propose PimF bifunctionality based on sequence motifs and discuss alternative dehydrogenases. |
| lower-transcripts | PMID:31732577 https://doi.org/10.1128/AEM.01888-19; Oshlag et al. Tables 1–2 and Methods, RNA-seq and construction of SAΔbadE. | supports | SA008.1.07 has higher pimC, pimD, pimF and pimB RNA on hydroxybenzoate than succinate. In the bad-locus mutant benzoate remained after mixed-substrate feeding. The deletion includes flanking badD and badF segments. |
| genome-correction | PMID:37078874 https://doi.org/10.1128/mra.01285-22; Table 1, accession numbers in Data availability, and comparison of the two sequenced strains. | supports | The three corrections to CGA009 lie outside PimE. The reported difference in the related CGA0092 strain lies in ppsR2. |
| pime-feature-1 | https://www.ncbi.nlm.nih.gov/nuccore/BX571963.1; Reverse-strand CDS at 4191642 through 4192413, locus RPA3712, /pseudo and frameshift note. | supports | The full 772-base feature span matches the historic CGA009 sequence. The deposited feature is annotated as a pseudogene. |
| pime-feature-2 | https://www.ncbi.nlm.nih.gov/nuccore/NC_005296.1; Reverse-strand CDS at 4191642 through 4192413, locus TX73_RS18950, /pseudo and frameshift note. | supports | The full 772-base feature span matches the historic CGA009 sequence. The deposited feature is annotated as a pseudogene. |
| pime-feature-3 | https://www.ncbi.nlm.nih.gov/nuccore/CP116810.1; Reverse-strand CDS at 4191643 through 4192414, locus TX73_019230, /pseudo and frameshift note. | supports | The full 772-base feature span matches the historic CGA009 sequence. The deposited feature is annotated as a pseudogene. |
| pime-feature-4 | https://www.ncbi.nlm.nih.gov/nuccore/CP113083.1; Reverse-strand CDS at 4190965 through 4191736, locus OR798_19235, /pseudo and frameshift note. | supports | The full 772-base feature span matches the historic CGA009 sequence. The deposited feature is annotated as a pseudogene. |
| badl-badd-qrtpcr | PMID:30327443; Original Figs. 3–4 and Methods, RNA isolation. In Fig. 4 transcript measurements used fixJ normalization in succinate plus benzoate. | supports | Fig. 4A records the badL-dependent badD expression difference. Fig. 4B separately resolves its badM genetic dependence. The growth experiment and proposed effector model are distinct. |
| badk-extract-mass | PMID:9177244; Results and Discussion, the three reactions leading to the cyclic keto thioester. Methods, Expression of BadI and BadK, and Enzyme Assays. | supports | An extract expressing R. palustris badK hydrated the cyclic monoene. HPLC and electrospray MS support the expected product mass. They leave the stereochemistry unresolved. |
| badh-substrate-boundary | PMID:10781543; Pelletier and Harwood (2000), Results, BadH is a 2-hydroxychc-CoA dehydrogenase, substrate tests and kinetic constants adjacent to Figure 5. | supports | The apparent constants for cyclic 2-hydroxy thioester and NAD+ were 10 ± 5 and 200 µM. Tagged BadH showed no detectable activity on linear 3-hydroxypimeloyl-CoA or with NADP+ under the reported conditions. |
| badh-badi-coupling | PMID:10781543; Pelletier and Harwood (2000), Figure 5, circles, triangles and squares, and the adjacent Results paragraph. | supports | Adding purified hydrolase sustained NAD+ reduction by His-BadH, as did trapping the keto product. The assay supports sequential use of the intermediate without demonstrating substrate channeling. |
| badi-intact-product | PMID:9573182; Pelletier and Harwood (1998), Results, Substrate synthesis and product analysis. The minor substrate peak decreased as the pimeloyl-CoA peak appeared. Electrospray MS gave m/z 908 for the product ion and 892 for the predominant semialdehyde in the starting mixture. | supports | HPLC distinguished the minor substrate from the predominant semialdehyde. The product ion at m/z 908 and its coelution with pimeloyl-CoA support hydrolytic ring cleavage. Free CoA did not stimulate activity. |
| pim-proposal | PMID:15758219; Harrison and Harwood (2005), Figure 1b on p. 728, proposed pimelate sequence. See the alternative dehydrogenase explanations on p. 734. | supports | The authors draw PimF on two consecutive arrows. They offer another dehydrogenase as an alternative for the second one. The hydroxy and oxo intermediate transfers through this proposed step remain predictions. |
| pim-operon-growth | PMID:15758219; Harrison and Harwood (2005), Table 2, p. 732, anaerobic rows for benzoate, pimelate and succinate, and Figure 3 for the CGA151 deletion. | supports | Compared with CGA009, CGA151 lacking the operon grew more slowly on benzoate and pimelate under anaerobic conditions. Growth continued on each substrate. No single blocked enzyme reaction follows from this comparison. |
| pim-proteomics | PMID:18156135; Pan et al. (2008), Table II on p. 945, benzoate versus succinate, protein and mRNA log2 columns. See the strain description on p. 939 and protein significance criteria on p. 940. | supports | CGA010 protein log2 ratios for RPA3713, RPA3714, RPA3715 and RPA3717 were +1.5, +1.7, +1.6 and +1.4. The RPA3717 RNA comparison did not meet the paper’s differential expression criteria. These measurements establish abundance changes. |
| c7-orphan-source | MetaCyc:1.1.1.259-RXN; /ptools-xml/Reaction[@frameid='1.1.1.259-RXN']/orphan; complete reaction object | supports | The reversible formal oxidation is marked YES-PUTATIVE and lacks an enzyme link. The separate prediction for PimF comes from the 2005 paper. |
| pimcd-code | MetaCyc:ENZRXN-26771; /ptools-xml/Enzymatic-Reaction[@frameid='ENZRXN-26771']/evidence, Evidence-Code/@frameid and Publication/pubmed-id. | supports | The native activity cites PMID 15758219 under EV-EXP-IMP-REACTION-BLOCKED. The cited operon comparison does not isolate the reaction, so this assignment remains a prediction. |
| pimf-code | MetaCyc:ENZRXN-26772; /ptools-xml/Enzymatic-Reaction[@frameid='ENZRXN-26772']/evidence, Evidence-Code/@frameid and Publication/pubmed-id. | supports | The native activity cites PMID 15758219 under EV-EXP-IMP-REACTION-BLOCKED. The cited operon comparison does not isolate the reaction, so this assignment remains a prediction. |
| pimb-code | MetaCyc:ENZRXN-26773; /ptools-xml/Enzymatic-Reaction[@frameid='ENZRXN-26773']/evidence, Evidence-Code/@frameid and Publication/pubmed-id. | supports | The native activity cites PMID 15758219 under EV-EXP-IMP-REACTION-BLOCKED. The cited operon comparison does not isolate the reaction, so this assignment remains a prediction. |
| pimc-translation | UniProtKB:Q6N3I0; UniProtKB primaryAccession, sequence, organism, EMBL and BioCyc cross-references. Compare the deposited translations on BX571963.1 and CP116810.1 at the original and corrected CGA009 features. | supports | pimC at RPA3714 and TX73_019240 has matching 396-residue translations. The identical sequence supports the encoding link. |
| pimd-translation | UniProtKB:Q6N3I1; UniProtKB primaryAccession, sequence, organism, EMBL and BioCyc cross-references. Compare the deposited translations on BX571963.1 and CP116810.1 at the original and corrected CGA009 features. | supports | pimD at RPA3713 and TX73_019235 has matching 380-residue translations. The identical sequence supports the encoding link. |
| pimf-translation | UniProtKB:Q6N3H7; UniProtKB primaryAccession, sequence, organism, EMBL and BioCyc cross-references. Compare the deposited translations on BX571963.1 and CP116810.1 at the original and corrected CGA009 features. | supports | pimF at RPA3717 and TX73_019255 has matching 699-residue translations. The identical sequence supports the encoding link. |
| pimb-translation | UniProtKB:Q6N3H9; UniProtKB primaryAccession, sequence, organism, EMBL and BioCyc cross-references. Compare the deposited translations on BX571963.1 and CP116810.1 at the original and corrected CGA009 features. | supports | pimB at RPA3715 and TX73_019245 has matching 395-residue translations. The identical sequence supports the encoding link. |
| linear-oxidation-class | EC:1.1.1.259; EC 1.1.1.259, Reaction and References, item 1. | supports | The formal oxidation uses NAD+ and yields the 3-oxo thioester, NADH and a proton. The cited work is the 1997 Harwood and Gibson review (PMID:8990279). |
| linear-oxidation-reference | RHEA:11169; Rhea 142 RDF, rh:11169, rh:equation, rh:substrates and rh:products. Master reaction rh:11168. / Rhea 142 RDF, rh:11169, rh:substrates, rh:11168_L, rh:contains1 at rh:Participant_11168_compound_3214. See rh:Compound_3214, rh:accession. / Rhea 142 RDF, rh:11169, rh:products, rh:11168_R, rh:contains1 at rh:Participant_11168_compound_2648. See rh:Compound_2648, rh:accession. | supports | The approved equation consumes 3-hydroxypimeloyl-CoA and forms 3-oxopimeloyl-CoA. The directional reaction cites PMID:8990279, also cited by EC 1.1.1.259. These descriptions share a literature source. In Rhea 11169, 3-hydroxy-6-carboxyhexanoyl-CoA (CHEBI:57343) is a substrate with coefficient 1. In Rhea 11169, 3-oxo-6-carboxyhexanoyl-CoA (CHEBI:57350) is a product with coefficient 1. |
| lower-route-proposals | PMID:19258534; PMC2650882, Figure 3 legend, HTML (//p)[49]. / PMC2650882, Figure 3 legend and following paragraph, HTML (//p)[49–50]. / PMC2650882, Figure 3 legend and (//p)[50]. | context_only | The review distinguishes the pimeloyl-CoA entry in R. palustris from entry as the 3-hydroxy thioester in other bacteria. Both lead to a proposed C7 beta-oxidation sequence toward glutaryl-CoA. The diagram labels the hydroxyacyl oxidation PimE. The adjacent text describes predicted functions and allows for participation by alternative beta-oxidation enzymes. Pimelate feeds the lower pathway through the ligase PimA. The figure distinguishes this entry from formation of the same thioester via the central pathway. The review assigns a flavin-linked dehydrogenase role to PimCD in a proposed pathway. It gives no measured subunit ratio. |
| bcr-chains-and-peptides | PMID:9746358; pp. 150–151, Table 1, Figure 2 and Four genes of benzoyl-CoA reductase. / p. 151, Ferredoxin gene and Four genes of benzoyl-CoA reductase. / p. 150, Table 1, BcrA N terminus, and Figure 2. / p. 150, Table 1, BcrB N terminus, and Figure 2. / p. 150, Table 1, BcrC N terminus, and Figure 2. / p. 150, Table 1, BcrC fragments 1 and 2. / p. 150, Table 1, BcrD N terminus, and Figure 2. | supports | Four distinct chains, one each of A, B, C and D, constitute the purified Thauera reductase. The corresponding genes follow dch in the order bcrC, bcrB, bcrA and bcrD. The electron donor Fdx is a separate gene product. Iron and acid-labile sulfur reported for the isolated reductase refer to the enzyme itself. These quantities do not count donor molecules. The BcrA N terminus agrees with residues 1–17 of O87876 at all 14 assigned positions. The 3 positions printed as X remain unspecified. The BcrB N terminus agrees with residues 2–16 of O87875 at all 14 assigned positions. The 1 positions printed as X remain unspecified. The BcrC N terminus agrees with residues 2–18 of O87874 at all 16 assigned positions. The 1 positions printed as X remain unspecified. The two internal peptides agree exactly with residues 218–229 and 119–130 of O87874, respectively. Their order in the table differs from their order in the sequence. The BcrD N terminus agrees with residues 2–14 of O87877 at all 13 assigned positions. Every position of the reported peptide was assigned. |
| bcr-a-reference | UniProtKB:O87876; #/genes/0, #/uniProtKBCrossReferences/0, #/sequence | supports | O87876 assigns bcrA to the 438-residue BcrA chain and links AJ224959 to CAA12249.1. Both nucleotide releases yield that protein sequence. |
| bcr-b-reference | UniProtKB:O87875; #/genes/0, #/uniProtKBCrossReferences/0, #/sequence | supports | O87875 assigns bcrB to the 432-residue BcrB chain and links AJ224959 to CAA12248.1. Both nucleotide releases yield that protein sequence. |
| bcr-c-reference | UniProtKB:O87874; #/genes/0, #/uniProtKBCrossReferences/0, #/sequence | supports | O87874 assigns bcrC to the 386-residue BcrC chain and links AJ224959 to CAA12247.1. Both nucleotide releases yield that protein sequence. |
| bcr-d-reference | UniProtKB:O87877; #/genes/0, #/uniProtKBCrossReferences/0, #/sequence | supports | O87877 assigns bcrD to the 282-residue BcrD chain and links AJ224959 to CAA12250.1. Both nucleotide releases yield that protein sequence. |
| bcr-a-cds-label | NCBIProtein:CAA12249.1; CAA12249.1, DEFINITION, CDS gene, coded_by, UniProtKB cross-reference and ORIGIN. | supports | The 438-residue A product at AJ224959.2:8839–10155 matches O87876 throughout. Its gene qualifier says bcrB even though its definition identifies the A chain. |
| bcr-b-cds-label | NCBIProtein:CAA12248.1; CAA12248.1, DEFINITION, CDS gene, coded_by, UniProtKB cross-reference and ORIGIN. | supports | The neighboring B product at AJ224959.2:7530–8828 also carries the gene qualifier bcrB. Its 432 residues match O87875. This entry and CAA12249.1 describe separate chains. |
| thauera-first-deposit | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&amp;id=AJ224959.1&amp;rettype=gb&amp;retmode=text; GenBank AJ224959.1, CDS entries CAA12244.1–CAA12250.1, gene and translation fields. | supports | The original order is orf1, orf2, dch, bcrC, bcrB, bcrA and bcrD. The A and B products have different gene qualifiers. The original orf1 product is 355 residues long. |
| thauera-revised-deposit | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&amp;id=AJ224959.2&amp;rettype=gb&amp;retmode=text; GenBank AJ224959.2, CDS entries CAA12244.2 through CAA12250.1, gene, product and translation. | supports | The updated entry labels the former orf1 as had and extends its translation by 13 residues. The other six translations agree with the earlier deposit. The gene qualifier bcrB is used twice, including on the A product. |
| badh-oxidation-controls | PMID:10781543; PMC101983, Results, kinetic constants, HTML (//p)[40]. / PMC101983, Results, coenzyme comparison, HTML (//p)[40]. / PMC101983, Results, HTML (//p)[35] and Figure 5. / PMC101983, Results, His-BadH substrate comparison, HTML (//p)[35]. / PMC101983, Materials and Methods, substrate preparation, HTML (//p)[18]. / PMC101983, Results, HTML (//p)[41], with Figure 4. | supports | The measured apparent Km values for the cyclic hydroxy thioester and NAD+ were 10 ± 5 µM and 200 µM, respectively. These values apply to tagged BadH. The authors detected no activity with NADP+ under the conditions used for His-BadH. Removing the cyclic keto product with the hydrolase sustained His-BadH activity. Trapping the keto product chemically also sustained it. Neither result requires direct protein contact. Purified His-BadH showed no detectable activity on 3-hydroxypimeloyl-CoA. The reverse reaction with acetoacetyl-CoA and NADH concerns a four-carbon substrate. The authors made the linear 3-hydroxy thioester from pimeloyl-CoA with two partially purified R. palustris activities, credited to unpublished work. They report mass checks of the products. This preparation cannot assign either activity to an individual protein. Gel filtration of active His-BadH gave 115 kDa. The apparent subunit mass was 32 kDa and the predicted tagged mass 30 kDa. The authors inferred four subunits. |
| badh-reference | UniProtKB:O07457; #/genes/0, #/uniProtKBCrossReferences/0, #/sequence | supports | O07457 links badH to AAC23922.1 on U75363 and contains 255 residues. The reference sequence does not include the recombinant tag. |
| badi-ring-centre | PubChem:90658738; PubChem PropertyTable/Properties/0, CID, InChI connectivity and stereochemistry layers, InChIKey. | supports | The 4− anion has an unspecified stereocentre at ring carbon 15 in the InChI numbering (/t15?). The identifier does not select one configuration at that centre. |
| badi-stereochemistry | PMID:15186151; #/resultList/result/0/abstractText, sentences 2–3, substrate and product. / #/resultList/result/0/abstractText, sentences 3–4, solvent labeling and interpretation. | supports | BadI from R. palustris hydrolyzes a cyclic keto thioester to pimeloyl-CoA. The authors assign the labile 2S substrate configuration to the reacting form. In heavy water, solvent hydrogen entered the 2-proS position of pimeloyl-CoA. The authors infer inversion. This result traces hydrogen and does not identify the origin of a product oxygen atom. |
| badi-peak-and-phenotype | PMID:9573182; PMC107172, Results, substrate analysis, HTML (//p)[27]. / PMC107172, Results, product analysis, HTML (//p)[27]. / PMC107172, Results, enzyme properties, HTML (//p)[36]. / PMC107172, Results, enzyme properties, HTML (//p)[34]. / PMC107172, Results, purification, HTML (//p)[28], last two sentences. / PMC107172, Results, Figure 5 and HTML (//p)[43]. | supports | The reactive HPLC shoulder comprised at most 5% of the starting peak area at 254 nm. The predominant species was a semialdehyde with a negative ion at m/z 892. The intact product coeluted with pimeloyl-CoA and gave the expected negative ion at m/z 908. This mass refers to the product of the minor reactive component. Free CoA did not stimulate cleavage. The free cyclic keto acid and the cyclic hydroxy thioester were inactive. These tests distinguish the BadI reaction from CoA-dependent thiolysis. The authors measured apparent masses of 34.7 kDa by SDS-PAGE and 134 kDa by gel filtration. Their ratio supports a tetramer. The authors describe an exact match to the predicted N terminus. The 25 residues printed in the same paragraph give aspartate at position 24. The other 24 positions agree with AAC23921.1. CGA700 lacked detectable ring hydrolase activity and failed to grow anaerobically on benzoate. Growth on pimelate and succinate persisted. The downstream badJ control retained growth on benzoate. |
| pimelate-first-redox-class | EC:1.3.1.62; EC 1.3.1.62, Reaction and References, item 1. | supports | The entry pairs pimeloyl-CoA oxidation with NAD+ reduction. Its sole reference concerns the denitrifying isolate LP-1 (Gallus and Schink, 1994). |
| pimelate-redox-equation | RHEA:19666; Rhea 142 RDF, rh:19666, rh:equation, rh:substrates and rh:products. Master reaction rh:19665. | supports | Rhea 19666 specifies the NAD couple. It cites Gallus and Schink (PMID:8180704), the same study cited by EC 1.3.1.62. Rhea uses 6-carboxyhex-2-enoyl-CoA (CHEBI:57359). The term lacks an E designation. It agrees with the product class but cannot establish the geometry of PubChem:90657525. |
| lp1-endpoints | PMID:8180704; pp. 413–414, Results and discussion of pimelyl-CoA oxidation in LP-1. / p. 414, Discussion, right column, and p. 415, Figure 4. / p. 414, Discussion of beta-oxidation and p. 415, Figure 4. | supports | An LP-1 extract converted the C7 thioester to glutaryl-CoA and acetyl-CoA with ferricyanide as artificial electron acceptor. The intervening activities could not be assayed individually with authentic C7 intermediates. The LP-1 model marks loss of two reducing equivalents. The extract experiment does not identify a physiological acceptor. The reported NAD specificity of the hydroxyacyl reaction was tested with a four-carbon substrate. The LP-1 model includes an intervening keto diacid thioester that the authors did not detect. The endpoint products in their extract cannot assign a thiolase in R. palustris. |
| pima-measurements | PMID:15758219; p. 731, Enzyme assays, isotopic assay. / p. 731, Enzyme assays, spectrophotometric assay, and p. 734, Table 4 legend. / pp. 733–734, Figure 6 and Table 4, pimelate and caprylate rows. / p. 730, Expression cloning of pimA and Purification of PimA. See also p. 733, N-terminal His tag. / p. 730, Figure 2, and pp. 731–732, Results on the pim genes. / p. 732, Table 2, anaerobic CGA009 and CGA151 columns, and p. 734, Discussion. / p. 732, Figure 4 and adjacent Results, CGA140. | supports | The authors monitored conversion of radiolabeled pimelate to pimeloyl-CoA in an assay containing ATP and reduced CoA. This readout follows the labeled carbon substrate. An auxiliary enzyme system reported AMP formation with purified ligase. The authors found comparable results with pimelate by both assays and reported the more sensitive isotopic determination in Table 4. The purified ligase turned over pimelate with a reported apparent Km of 277 µM and turnover of 0.03 per second. The authors found higher efficiency on caprylate. No benzoate activity appears in the substrate panel. The authors verified the full-length insert in pHisLigase by sequencing and expressed His-tagged PimA in E. coli. The paper does not give the complete vector-derived protein sequence. Intergenic RT-PCR supported cotranscription of the pim genes. The upstream junction was negative. This assigns a transcriptional context rather than an activity to each encoded protein. The operon deletion increased mean doubling time on pimelate from 10.3 to 25.8 hours and on benzoate from 8.4 to 15.5 hours. Growth persisted on both substrates. The comparison does not isolate a requirement for PimA. Anaerobic pimA::lacZ activity in CGA140 was about threefold higher with pimelate or benzoate than with succinate alone. The reporter measures expression and does not show that benzoate is a PimA substrate or a direct ligand. |
| pima-reaction | RHEA:14782; Rhea 142 RDF, rh:14782, rh:equation, rh:substrates and rh:products. Master reaction rh:14781. / Rhea 142 RDF, rh:14782, rh:products, rh:14781_R, rh:contains1 at rh:Participant_14781_compound_1724. See rh:Compound_1724, rh:accession. / Rhea 142 RDF, rh:14782, rh:products, rh:14781_R, rh:contains1 at rh:Participant_14781_compound_2106. See rh:Compound_2106, rh:accession. | supports | The directional equation accounts for one ATP, one CoA and one heptanedioate per activated thioester, AMP and diphosphate. Rhea supplies reaction stoichiometry independently of the CGA009 protein assignment. In Rhea 14782, 6-carboxyhexanoyl-CoA (CHEBI:57360) is a product with coefficient 1. In Rhea 14782, diphosphate (CHEBI:33019) is a product with coefficient 1. |
| badi-current-protein | NCBIProtein:AAC23921.1; AAC23921.1, DBSOURCE, CDS gene and coded_by, ORIGIN positions 1–25 and 1–260. / AAC23921.1, References 3–4 and COMMENT. | supports | The badI product at complement(U75363.1:3724–4506) is 260 residues long and matches O07456 in full. It has lysine at position 24. The submitters recorded an amino acid update in April 1998. The record notes replacement of the prior protein (GI 2190575) that June. The current translation cannot be assumed to be the one available during the protein analysis. |
| badi-reference-caution | UniProtKB:O07456; #/comments/0, #/comments/5 / #/genes/0, #/uniProtKBCrossReferences/0, #/sequence | supports | The MenB-like functional assignment and the caution about feature propagation come from the same automated HAMAP rule. Neither describes a measured BadI reaction. O07456 links badI to AAC23921.1 on U75363. The 260-residue record starts with the same residues reported for the purified protein except for Lys at position 24. |
| badi-may-translation | NCBIProtein:2190575; GenPept GI 2190575, LOCUS and ACCESSION, DBSOURCE, Reference 3, COMMENT and ORIGIN. / GI 2190575, CDS coded_by and ORIGIN 1–260, compared with AAC23921.1. | supports | The May 1998 translation of badI from U75363 already has Lys24. The submitters updated the sequence in April. The record reports replacement by AAC23921.1 in June. Both archived proteins have 260 residues. They differ at 107, 127, 157–161 and 174. Their first 25 residues are identical, so this revision does not explain the aspartate printed at position 24. |
| pima-current-identity | UniProtKB:Q6N3H8; #/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/0, #/sequence / #/proteinDescription/recommendedName, #/entryType | supports | Entry Q6N3H8 identifies pimA at TX73_019250 in CGA009 (taxon 258594) and links CP116810 to WCL93892.1. Its 552 residues match the earlier RPA3716 translation. The unreviewed entry reports EC 6.2.1.3 through ARBA. The experimental substrate assignment comes from the PimA paper. |
| pima-historical-identity | NCBIProtein:CAE29157.1; CAE29157.1, DBSOURCE, source, CDS gene, locus_tag, coded_by, db_xref and ORIGIN. | supports | The historical record assigns pimA (RPA3716) to CGA009 and cross-references Q6N3H8. The 552-residue translation on component BX572605.1 is identical to the current UniProt sequence. |
| badi-prior-locus | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&amp;id=2190571&amp;rettype=gb&amp;retmode=text; Archived NCBI nucleotide GI 2190571, U75363 of 28 May 1998. Reference 3, COMMENT and badI CDS at complement(3724..4506). | supports | The archived badI translation agrees with GI 2190575. The record already reflects an April update and reports replacement in June. Its first 25 residues include Lys24. |
| badi-revised-locus | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&amp;id=U75363.1&amp;rettype=gb&amp;retmode=text; GenBank U75363.1, References 2, 4 and 5, COMMENT and translation of AAC23921.1. | supports | The submitters record an amino acid update and caution that the published sequence predates revisions. The revised 260-residue product has Lys24. Neither of these deposits explains Asp24 in the peptide report. |
| pima-genome-scope | https://rest.kegg.jp/get/gn:rpa; KEGG GENOME T00153, ORG_CODE, NAME, TAXONOMY, DATA_SOURCE and CHROMOSOME. | supports | The rpa genome is CGA009, taxon 258594. The genome entry links assembly GCA_000195775.2 and chromosome CP116810. |
| pima-revised-locus | https://rest.kegg.jp/get/rpa:TX73_019250; KEGG GENES rpa:TX73_019250, ENTRY, SYMBOL, ORGANISM, DBLINKS and AASEQ. | supports | The CGA009 pimA locus links WCL93892 and Q6N3H8. Its 552 translated residues match CAE29157.1 and Q6N3H8. This comparison identifies a gene product. Substrate specificity comes from the activity measurements. |

## Limits And Additional Notes

- Scientific self-review. The two partially purified lower activities were reported in a methods paragraph citing unpublished fractionation work. Individual rates, cofactors and protein sequences were not given.
- The 1994 TLC system did not resolve cyclic keto and hydroxy intermediates. Its mass spectrum reports the derivatized free acid following extraction. The native thioester is supported separately.
- The two historic genome files represent an archival annotation and its RefSeq counterpart. An intact substrate assay is still needed to determine which protein replaces PimE. The RNA-seq strain SA008.1.07 was an adapted derivative.
- The His-BadH assay follows NADH, and the hydrolase experiment identifies the ring-cleavage product. The studies do not establish a stable enzyme complex. The 2008 protein ratios compare substrates in CGA010, a CGA009 derivative.
- The 1998 BadI peptide differs at position 24 from both archived translations. Both sequence records already reflect an April update. The eight subsequent differences fall outside this peptide. The source of the discrepancy remains unknown.
- The 2004 stereochemical result was available in the abstract. Solvent hydrogen does not trace the product oxygen. The PubChem entry leaves the reacting ring centre unspecified. The solvent study cannot identify a particular enzyme for the subsequent linear oxidation.
- The recombinant PimA preparation supports monomeric activity. Its complete tagged sequence was not reported. The coupled assay does not directly detect diphosphate. The growth comparison removes the whole operon and cannot establish which gene accounts for the phenotype.
- The LP-1 extract and the CGA009 route have different organism scopes. The two lower oxidation equations have separate literature histories. The EC 1.1.1.259 and Rhea 11169 citation to the 1997 review was checked in the database entries. Its full text was unavailable. The 2009 diagram is a proposed model.
- PimA activates free pimelate. Its assay does not establish which proteins act after BadI opens the ring. Two historical sequence records agree on Lys24 despite the mismatch with the printed peptide.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T031259Z-rpal-pima-entry-and-linear-oxidation
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of benzoyl-CoA degradation III (anaerobic)
started_at: '2026-12-20T03:12:57.994531Z'
finished_at: '2026-12-20T03:12:59.788426Z'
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
summary: The graph distinguishes two ways to reach pimeloyl-CoA. BadI opens a cyclic
  keto thioester and PimA activates free pimelate. The subsequent oxidations, hydration
  and thiolysis still lack protein-specific evidence in R. palustris.
source:
  git_revision: 91332cd98d488adfac212b48e4e97993fd6e6a76
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 3cdb65fa4d3fadfed7838c3d5c1f9231d06955464eb4b879bab7077487e225d5
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 75508ab62f0d900d5f03ac15551076e25b68d6c89cd593c075bb39851de66291
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 4f88dc5fdf5f01d8f0eb41077841fcfa8f3155d385c2e3b002533f9937dcb2c1
    role: context
  - path: data/pathways/benzoyl-coa-degradation-iii-anaerobic.yaml
    sha256: 0e9bf96785529455e5b24babb27911156b9e280c1e3d3cb1839ecb44bc56c632
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/anaerobic-benzoyl-variants-application.json
    sha256: 581f6df5f13e3c285e4271127127f1502d1199e5fbd8028420890ba4cc16b917
    role: context
  - path: reviews/structured/20261218T082408Z-rpal-badh-badi-pim-oxidation/review.yaml
    sha256: 3324d9a5290c7fe07cfaeff88afda00c58ad04afc8cdbf2776235972933e736c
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
- target_id: MetaCyc:P321-PWY
  path: data/pathways/benzoyl-coa-degradation-iii-anaerobic.yaml
  label: benzoyl-CoA degradation III (anaerobic)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/benzoyl-coa-degradation-iii-anaerobic.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:P321-PWY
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
  - MetaCyc:P321-PWY
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:P321-PWY
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/anaerobic-benzoyl-variants-release-1219/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/anaerobic-benzoyl-variants-release-1219/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:P321-PWY
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:P321-PWY
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:P321-PWY
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:P321-PWY
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:P321-PWY
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:P321-PWY
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:P321-PWY
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 8784.10s (2:26:24)
  target_ids:
  - MetaCyc:P321-PWY
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:P321-PWY
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/benzoyl-coa-degradation-iii-anaerobic.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-20T03:12:59.788426Z'
  support: supports
  snapshot_sha256: 0e9bf96785529455e5b24babb27911156b9e280c1e3d3cb1839ecb44bc56c632
  summary: The record has 125 top-level edges and 138 references. The ligase assay
    follows labeled pimelate into the thioester. A separate assay detects AMP indirectly.
    The caprylate preference and negative benzoate test distinguish substrate specificity
    from the transcriptional response. The independent BadI evidence separates the
    minor reactive component from the major starting peak. The later solvent experiment
    supports inversion. His-BadH did not oxidize the linear hydroxy thioester.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261218T082408Z-rpal-badh-badi-pim-oxidation/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-20T03:12:59.788426Z'
  support: context_only
  snapshot_sha256: 3324d9a5290c7fe07cfaeff88afda00c58ad04afc8cdbf2776235972933e736c
  summary: Keep the lower catalyst finding open. Direct evidence for both entries
    narrows the uncertainty to the downstream enzymes, the proposed PimCD assembly
    and the electron acceptors. Growth and abundance measurements do not identify
    the catalyst of the eighth step.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:P321-PWY
  locator: .temp/causal-graphs-2026-12-10/anaerobic-benzoyl-variants-release-1219/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/anaerobic-benzoyl-variants-release-1219/final-output-checks.json
  accessed_at: '2026-12-20T03:12:59.788426Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. All protein mappings are unchanged. The primary and auxiliary source files
    are distinguished by their checksums.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/anaerobic-benzoyl-variants-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings, implementation scope and source-access limits.
  accessed_at: '2026-12-20T03:12:59.788426Z'
  support: supports
  snapshot_sha256: 581f6df5f13e3c285e4271127127f1502d1199e5fbd8028420890ba4cc16b917
  summary: The ligase assay follows labeled pimelate into the thioester. A separate
    assay detects AMP indirectly. The caprylate preference and negative benzoate test
    distinguish substrate specificity from the transcriptional response. The independent
    BadI evidence separates the minor reactive component from the major starting peak.
    The later solvent experiment supports inversion. His-BadH did not oxidize the
    linear hydroxy thioester.
- evidence_id: 1994-extract
  kind: primary_source
  reference: PMID:16349272 https://doi.org/10.1128/aem.60.6.1775-1782.1994
  locator: Original scan pp. 1778–1781, Figures 3, 4 and 6, and Table 3 including
    its direction-specific footnotes.
  snapshot_sha256: 6c79818e36612e7507e0a61752395556a49da13671292de3cb97786878cdbce0
  support: supports
  summary: Benzoate-induced extracts supported coupled hydration and oxidation. Cell
    TLC did not resolve the two cyclic keto/hydroxy compounds. The hydrolase extract
    yielded derivatized pimelate for GC–MS.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: lower-fractions
  kind: primary_source
  reference: PMID:10781543
  locator: Materials and Methods, substrate synthesis paragraph; Results, purified
    tagged BadH substrate comparisons.
  snapshot_sha256: ca41160644aceaf3565144d651519b2baa940cd2907b5cc6e6c0e6944cf88eb7
  support: supports
  summary: The authors generated the C7 hydroxy product with two partially purified
    activities. They identify neither protein and give no underlying fractionation
    dataset. Purified BadH separately lacked detected activity on the C7 hydroxyacyl-CoA.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: harrison-genetics
  kind: primary_source
  reference: PMID:15758219
  locator: 2005 article pp. 728–734, Table 2, Figure 1 and Discussion of the −1 frameshift
    at historical genomic position 4192036.
  snapshot_sha256: d3cb08cb4c39d928e7c3b0e9591306823c7f7fad152d99359229a17da94e9344
  support: supports
  summary: The lower operon deletion has a growth phenotype. The authors propose PimF
    bifunctionality based on sequence motifs and discuss alternative dehydrogenases.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: lower-transcripts
  kind: primary_source
  reference: PMID:31732577 https://doi.org/10.1128/AEM.01888-19
  locator: Oshlag et al. Tables 1–2 and Methods, RNA-seq and construction of SAΔbadE.
  snapshot_sha256: 9139bca059e0c391e2d76366830fb35fbf35b4cd8b8be94d98b387e63497fd71
  support: supports
  summary: SA008.1.07 has higher pimC, pimD, pimF and pimB RNA on hydroxybenzoate
    than succinate. In the bad-locus mutant benzoate remained after mixed-substrate
    feeding. The deletion includes flanking badD and badF segments.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: genome-correction
  kind: primary_source
  reference: PMID:37078874 https://doi.org/10.1128/mra.01285-22
  locator: Table 1, accession numbers in Data availability, and comparison of the
    two sequenced strains.
  snapshot_sha256: 50befabd77ab8f24115a9e3ac7efecc304056ff47b4ff62c1107b0e03a44b3a4
  support: supports
  summary: The three corrections to CGA009 lie outside PimE. The reported difference
    in the related CGA0092 strain lies in ppsR2.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: pime-feature-1
  kind: database
  reference: https://www.ncbi.nlm.nih.gov/nuccore/BX571963.1
  locator: Reverse-strand CDS at 4191642 through 4192413, locus RPA3712, /pseudo and
    frameshift note.
  snapshot_sha256: 623f93e39aa4b8751b995b2982b9f6d609f53dc8679c55a1c7492bcbd49e95bb
  support: supports
  summary: The full 772-base feature span matches the historic CGA009 sequence. The
    deposited feature is annotated as a pseudogene.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: pime-feature-2
  kind: database
  reference: https://www.ncbi.nlm.nih.gov/nuccore/NC_005296.1
  locator: Reverse-strand CDS at 4191642 through 4192413, locus TX73_RS18950, /pseudo
    and frameshift note.
  snapshot_sha256: cc17dfed6ac1aac6aaf780137f7a8678938c294e0ec21b7faa1aec75c044d67d
  support: supports
  summary: The full 772-base feature span matches the historic CGA009 sequence. The
    deposited feature is annotated as a pseudogene.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: pime-feature-3
  kind: database
  reference: https://www.ncbi.nlm.nih.gov/nuccore/CP116810.1
  locator: Reverse-strand CDS at 4191643 through 4192414, locus TX73_019230, /pseudo
    and frameshift note.
  snapshot_sha256: 2d68002ff2704f98de315a04dc89dce27a320adae33c889e37482ca8591e900e
  support: supports
  summary: The full 772-base feature span matches the historic CGA009 sequence. The
    deposited feature is annotated as a pseudogene.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: pime-feature-4
  kind: database
  reference: https://www.ncbi.nlm.nih.gov/nuccore/CP113083.1
  locator: Reverse-strand CDS at 4190965 through 4191736, locus OR798_19235, /pseudo
    and frameshift note.
  snapshot_sha256: 2a17fdb8a67a3a2841d59477fe36f6e124272fd4788ae9acb1af4280933d8d51
  support: supports
  summary: The full 772-base feature span matches the historic CGA009 sequence. The
    deposited feature is annotated as a pseudogene.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: badl-badd-qrtpcr
  kind: primary_source
  reference: PMID:30327443
  locator: Original Figs. 3–4 and Methods, RNA isolation. In Fig. 4 transcript measurements
    used fixJ normalization in succinate plus benzoate.
  summary: Fig. 4A records the badL-dependent badD expression difference. Fig. 4B
    separately resolves its badM genetic dependence. The growth experiment and proposed
    effector model are distinct.
  snapshot_sha256: 9573c41c1fd934e717b401ee80dc58146e13b4ccb2fb287ba7b5b5b52261cced
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: badk-extract-mass
  kind: primary_source
  reference: PMID:9177244
  locator: Results and Discussion, the three reactions leading to the cyclic keto
    thioester. Methods, Expression of BadI and BadK, and Enzyme Assays.
  snapshot_sha256: f3b8ce845719965b28841882aff9802aba4a7a42588e44bad3c39fc75ff75c98
  support: supports
  summary: An extract expressing R. palustris badK hydrated the cyclic monoene. HPLC
    and electrospray MS support the expected product mass. They leave the stereochemistry
    unresolved.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: badh-substrate-boundary
  kind: primary_source
  reference: PMID:10781543
  locator: Pelletier and Harwood (2000), Results, BadH is a 2-hydroxychc-CoA dehydrogenase,
    substrate tests and kinetic constants adjacent to Figure 5.
  snapshot_sha256: ca41160644aceaf3565144d651519b2baa940cd2907b5cc6e6c0e6944cf88eb7
  support: supports
  summary: The apparent constants for cyclic 2-hydroxy thioester and NAD+ were 10
    ± 5 and 200 µM. Tagged BadH showed no detectable activity on linear 3-hydroxypimeloyl-CoA
    or with NADP+ under the reported conditions.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: badh-badi-coupling
  kind: primary_source
  reference: PMID:10781543
  locator: Pelletier and Harwood (2000), Figure 5, circles, triangles and squares,
    and the adjacent Results paragraph.
  snapshot_sha256: ca41160644aceaf3565144d651519b2baa940cd2907b5cc6e6c0e6944cf88eb7
  support: supports
  summary: Adding purified hydrolase sustained NAD+ reduction by His-BadH, as did
    trapping the keto product. The assay supports sequential use of the intermediate
    without demonstrating substrate channeling.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: badi-intact-product
  kind: primary_source
  reference: PMID:9573182
  locator: Pelletier and Harwood (1998), Results, Substrate synthesis and product
    analysis. The minor substrate peak decreased as the pimeloyl-CoA peak appeared.
    Electrospray MS gave m/z 908 for the product ion and 892 for the predominant semialdehyde
    in the starting mixture.
  snapshot_sha256: a8d81a6deb74b19eed4e371f09ceb30f0fd380c031d7410b8516eca7e5374e88
  support: supports
  summary: HPLC distinguished the minor substrate from the predominant semialdehyde.
    The product ion at m/z 908 and its coelution with pimeloyl-CoA support hydrolytic
    ring cleavage. Free CoA did not stimulate activity.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: pim-proposal
  kind: primary_source
  reference: PMID:15758219
  locator: Harrison and Harwood (2005), Figure 1b on p. 728, proposed pimelate sequence.
    See the alternative dehydrogenase explanations on p. 734.
  snapshot_sha256: d3cb08cb4c39d928e7c3b0e9591306823c7f7fad152d99359229a17da94e9344
  support: supports
  summary: The authors draw PimF on two consecutive arrows. They offer another dehydrogenase
    as an alternative for the second one. The hydroxy and oxo intermediate transfers
    through this proposed step remain predictions.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: pim-operon-growth
  kind: primary_source
  reference: PMID:15758219
  locator: Harrison and Harwood (2005), Table 2, p. 732, anaerobic rows for benzoate,
    pimelate and succinate, and Figure 3 for the CGA151 deletion.
  snapshot_sha256: d3cb08cb4c39d928e7c3b0e9591306823c7f7fad152d99359229a17da94e9344
  support: supports
  summary: Compared with CGA009, CGA151 lacking the operon grew more slowly on benzoate
    and pimelate under anaerobic conditions. Growth continued on each substrate. No
    single blocked enzyme reaction follows from this comparison.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: pim-proteomics
  kind: primary_source
  reference: PMID:18156135
  locator: Pan et al. (2008), Table II on p. 945, benzoate versus succinate, protein
    and mRNA log2 columns. See the strain description on p. 939 and protein significance
    criteria on p. 940.
  snapshot_sha256: 969be067a4b4f1b85e867868171634429155f36713c54efcfab72ba6d467a912
  support: supports
  summary: CGA010 protein log2 ratios for RPA3713, RPA3714, RPA3715 and RPA3717 were
    +1.5, +1.7, +1.6 and +1.4. The RPA3717 RNA comparison did not meet the paper’s
    differential expression criteria. These measurements establish abundance changes.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: c7-orphan-source
  kind: database
  reference: MetaCyc:1.1.1.259-RXN
  locator: /ptools-xml/Reaction[@frameid='1.1.1.259-RXN']/orphan; complete reaction
    object
  snapshot_sha256: b6591668c106849c13141da28a39ee82a6364e085b0dbd4ac30692af9567c502
  support: supports
  summary: The reversible formal oxidation is marked YES-PUTATIVE and lacks an enzyme
    link. The separate prediction for PimF comes from the 2005 paper.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: pimcd-code
  kind: database
  reference: MetaCyc:ENZRXN-26771
  locator: /ptools-xml/Enzymatic-Reaction[@frameid='ENZRXN-26771']/evidence, Evidence-Code/@frameid
    and Publication/pubmed-id.
  snapshot_sha256: c1446f497bc25a621c396fc0f5ad26ca8229fc082445d35b6971ee7125bed7c5
  support: supports
  summary: The native activity cites PMID 15758219 under EV-EXP-IMP-REACTION-BLOCKED.
    The cited operon comparison does not isolate the reaction, so this assignment
    remains a prediction.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: pimf-code
  kind: database
  reference: MetaCyc:ENZRXN-26772
  locator: /ptools-xml/Enzymatic-Reaction[@frameid='ENZRXN-26772']/evidence, Evidence-Code/@frameid
    and Publication/pubmed-id.
  snapshot_sha256: 53c97fa81dbf4ed5f027633058e250a8586f4d204e751c4fd21ab65c1ebdea30
  support: supports
  summary: The native activity cites PMID 15758219 under EV-EXP-IMP-REACTION-BLOCKED.
    The cited operon comparison does not isolate the reaction, so this assignment
    remains a prediction.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: pimb-code
  kind: database
  reference: MetaCyc:ENZRXN-26773
  locator: /ptools-xml/Enzymatic-Reaction[@frameid='ENZRXN-26773']/evidence, Evidence-Code/@frameid
    and Publication/pubmed-id.
  snapshot_sha256: 9677c4bfc4b02aed713044291908bb71a9d44d74ff5e06799819f0f1ab2ee8a3
  support: supports
  summary: The native activity cites PMID 15758219 under EV-EXP-IMP-REACTION-BLOCKED.
    The cited operon comparison does not isolate the reaction, so this assignment
    remains a prediction.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: pimc-translation
  kind: database
  reference: UniProtKB:Q6N3I0
  locator: UniProtKB primaryAccession, sequence, organism, EMBL and BioCyc cross-references.
    Compare the deposited translations on BX571963.1 and CP116810.1 at the original
    and corrected CGA009 features.
  snapshot_sha256: 51cf5e6d8416247d6740245b4acde3ac329ce854b35ad4be3d063d33f852eded
  support: supports
  summary: pimC at RPA3714 and TX73_019240 has matching 396-residue translations.
    The identical sequence supports the encoding link.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: pimd-translation
  kind: database
  reference: UniProtKB:Q6N3I1
  locator: UniProtKB primaryAccession, sequence, organism, EMBL and BioCyc cross-references.
    Compare the deposited translations on BX571963.1 and CP116810.1 at the original
    and corrected CGA009 features.
  snapshot_sha256: ba05dd6e24b069531fb7ba5b03dc20e29e02ff20b6dff32138f55e8a671960d0
  support: supports
  summary: pimD at RPA3713 and TX73_019235 has matching 380-residue translations.
    The identical sequence supports the encoding link.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: pimf-translation
  kind: database
  reference: UniProtKB:Q6N3H7
  locator: UniProtKB primaryAccession, sequence, organism, EMBL and BioCyc cross-references.
    Compare the deposited translations on BX571963.1 and CP116810.1 at the original
    and corrected CGA009 features.
  snapshot_sha256: e80b47e1c24bf7364e5b069ca9ae0d43db5031151a34ac7c1aeec5c58ad39cdb
  support: supports
  summary: pimF at RPA3717 and TX73_019255 has matching 699-residue translations.
    The identical sequence supports the encoding link.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: pimb-translation
  kind: database
  reference: UniProtKB:Q6N3H9
  locator: UniProtKB primaryAccession, sequence, organism, EMBL and BioCyc cross-references.
    Compare the deposited translations on BX571963.1 and CP116810.1 at the original
    and corrected CGA009 features.
  snapshot_sha256: 014f126359728a5e14f213600df78216983b54919ccd34283aa9662101e2338b
  support: supports
  summary: pimB at RPA3715 and TX73_019245 has matching 395-residue translations.
    The identical sequence supports the encoding link.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: linear-oxidation-class
  kind: database
  reference: EC:1.1.1.259
  locator: EC 1.1.1.259, Reaction and References, item 1.
  snapshot_sha256: 44fa8f8e26baa6f2b74872eb995e24c4f4dd0e4e4f26217d74c33aa1ca003f90
  support: supports
  summary: The formal oxidation uses NAD+ and yields the 3-oxo thioester, NADH and
    a proton. The cited work is the 1997 Harwood and Gibson review (PMID:8990279).
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: linear-oxidation-reference
  kind: database
  reference: RHEA:11169
  locator: Rhea 142 RDF, rh:11169, rh:equation, rh:substrates and rh:products. Master
    reaction rh:11168. / Rhea 142 RDF, rh:11169, rh:substrates, rh:11168_L, rh:contains1
    at rh:Participant_11168_compound_3214. See rh:Compound_3214, rh:accession. / Rhea
    142 RDF, rh:11169, rh:products, rh:11168_R, rh:contains1 at rh:Participant_11168_compound_2648.
    See rh:Compound_2648, rh:accession.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The approved equation consumes 3-hydroxypimeloyl-CoA and forms 3-oxopimeloyl-CoA.
    The directional reaction cites PMID:8990279, also cited by EC 1.1.1.259. These
    descriptions share a literature source. In Rhea 11169, 3-hydroxy-6-carboxyhexanoyl-CoA
    (CHEBI:57343) is a substrate with coefficient 1. In Rhea 11169, 3-oxo-6-carboxyhexanoyl-CoA
    (CHEBI:57350) is a product with coefficient 1.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: lower-route-proposals
  kind: primary_source
  reference: PMID:19258534
  locator: PMC2650882, Figure 3 legend, HTML (//p)[49]. / PMC2650882, Figure 3 legend
    and following paragraph, HTML (//p)[49–50]. / PMC2650882, Figure 3 legend and
    (//p)[50].
  snapshot_sha256: bf3e718374f3f458804a87011732d0a4df3c5f6cdac3dd2d098974037b32501a
  support: context_only
  summary: The review distinguishes the pimeloyl-CoA entry in R. palustris from entry
    as the 3-hydroxy thioester in other bacteria. Both lead to a proposed C7 beta-oxidation
    sequence toward glutaryl-CoA. The diagram labels the hydroxyacyl oxidation PimE.
    The adjacent text describes predicted functions and allows for participation by
    alternative beta-oxidation enzymes. Pimelate feeds the lower pathway through the
    ligase PimA. The figure distinguishes this entry from formation of the same thioester
    via the central pathway. The review assigns a flavin-linked dehydrogenase role
    to PimCD in a proposed pathway. It gives no measured subunit ratio.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: bcr-chains-and-peptides
  kind: primary_source
  reference: PMID:9746358
  locator: pp. 150–151, Table 1, Figure 2 and Four genes of benzoyl-CoA reductase.
    / p. 151, Ferredoxin gene and Four genes of benzoyl-CoA reductase. / p. 150, Table
    1, BcrA N terminus, and Figure 2. / p. 150, Table 1, BcrB N terminus, and Figure
    2. / p. 150, Table 1, BcrC N terminus, and Figure 2. / p. 150, Table 1, BcrC fragments
    1 and 2. / p. 150, Table 1, BcrD N terminus, and Figure 2.
  snapshot_sha256: dfa2e9e356b9ddd0b6cdacd504ce5f63c090179dc3eac1a72239a850e9890773
  support: supports
  summary: Four distinct chains, one each of A, B, C and D, constitute the purified
    Thauera reductase. The corresponding genes follow dch in the order bcrC, bcrB,
    bcrA and bcrD. The electron donor Fdx is a separate gene product. Iron and acid-labile
    sulfur reported for the isolated reductase refer to the enzyme itself. These quantities
    do not count donor molecules. The BcrA N terminus agrees with residues 1–17 of
    O87876 at all 14 assigned positions. The 3 positions printed as X remain unspecified.
    The BcrB N terminus agrees with residues 2–16 of O87875 at all 14 assigned positions.
    The 1 positions printed as X remain unspecified. The BcrC N terminus agrees with
    residues 2–18 of O87874 at all 16 assigned positions. The 1 positions printed
    as X remain unspecified. The two internal peptides agree exactly with residues
    218–229 and 119–130 of O87874, respectively. Their order in the table differs
    from their order in the sequence. The BcrD N terminus agrees with residues 2–14
    of O87877 at all 13 assigned positions. Every position of the reported peptide
    was assigned.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: bcr-a-reference
  kind: database
  reference: UniProtKB:O87876
  locator: '#/genes/0, #/uniProtKBCrossReferences/0, #/sequence'
  snapshot_sha256: dc0df29747cc66cfc921d2f077e8e1dc1508d496e5fdfa28b6766693b77ae9ec
  support: supports
  summary: O87876 assigns bcrA to the 438-residue BcrA chain and links AJ224959 to
    CAA12249.1. Both nucleotide releases yield that protein sequence.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: bcr-b-reference
  kind: database
  reference: UniProtKB:O87875
  locator: '#/genes/0, #/uniProtKBCrossReferences/0, #/sequence'
  snapshot_sha256: 4342bcbd9e4801d04b7c28d197b4961e1b9c543296d9115628fab9c42379560c
  support: supports
  summary: O87875 assigns bcrB to the 432-residue BcrB chain and links AJ224959 to
    CAA12248.1. Both nucleotide releases yield that protein sequence.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: bcr-c-reference
  kind: database
  reference: UniProtKB:O87874
  locator: '#/genes/0, #/uniProtKBCrossReferences/0, #/sequence'
  snapshot_sha256: f352d1f3b0426184f3b09922be186b23d1a78d3a96c7e8239e04c82a5c550f70
  support: supports
  summary: O87874 assigns bcrC to the 386-residue BcrC chain and links AJ224959 to
    CAA12247.1. Both nucleotide releases yield that protein sequence.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: bcr-d-reference
  kind: database
  reference: UniProtKB:O87877
  locator: '#/genes/0, #/uniProtKBCrossReferences/0, #/sequence'
  snapshot_sha256: 105c88103b6f704595f041188d9d40207f9fcdc551d89f4a7dab315ac04cad3a
  support: supports
  summary: O87877 assigns bcrD to the 282-residue BcrD chain and links AJ224959 to
    CAA12250.1. Both nucleotide releases yield that protein sequence.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: bcr-a-cds-label
  kind: database
  reference: NCBIProtein:CAA12249.1
  locator: CAA12249.1, DEFINITION, CDS gene, coded_by, UniProtKB cross-reference and
    ORIGIN.
  snapshot_sha256: 98451b7badc670ca74d3a1069d0d0b5ddae95904d2531d66338cf3d705bd60ae
  support: supports
  summary: The 438-residue A product at AJ224959.2:8839–10155 matches O87876 throughout.
    Its gene qualifier says bcrB even though its definition identifies the A chain.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: bcr-b-cds-label
  kind: database
  reference: NCBIProtein:CAA12248.1
  locator: CAA12248.1, DEFINITION, CDS gene, coded_by, UniProtKB cross-reference and
    ORIGIN.
  snapshot_sha256: d8e93d16bfdc8a28d9926932cbb8ab3cd0f31668e87b01140392908f2fda9050
  support: supports
  summary: The neighboring B product at AJ224959.2:7530–8828 also carries the gene
    qualifier bcrB. Its 432 residues match O87875. This entry and CAA12249.1 describe
    separate chains.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: thauera-first-deposit
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=AJ224959.1&rettype=gb&retmode=text
  locator: GenBank AJ224959.1, CDS entries CAA12244.1–CAA12250.1, gene and translation
    fields.
  snapshot_sha256: 2e1549d5266efcdb0de36953e2987a72a39a2b1879dd225025c26eed8bc67689
  support: supports
  summary: The original order is orf1, orf2, dch, bcrC, bcrB, bcrA and bcrD. The A
    and B products have different gene qualifiers. The original orf1 product is 355
    residues long.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: thauera-revised-deposit
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=AJ224959.2&rettype=gb&retmode=text
  locator: GenBank AJ224959.2, CDS entries CAA12244.2 through CAA12250.1, gene, product
    and translation.
  snapshot_sha256: 20de6c05fed29565f59750e76ee54341bbe1b1939567586d259409fe05798514
  support: supports
  summary: The updated entry labels the former orf1 as had and extends its translation
    by 13 residues. The other six translations agree with the earlier deposit. The
    gene qualifier bcrB is used twice, including on the A product.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: badh-oxidation-controls
  kind: primary_source
  reference: PMID:10781543
  locator: PMC101983, Results, kinetic constants, HTML (//p)[40]. / PMC101983, Results,
    coenzyme comparison, HTML (//p)[40]. / PMC101983, Results, HTML (//p)[35] and
    Figure 5. / PMC101983, Results, His-BadH substrate comparison, HTML (//p)[35].
    / PMC101983, Materials and Methods, substrate preparation, HTML (//p)[18]. / PMC101983,
    Results, HTML (//p)[41], with Figure 4.
  snapshot_sha256: ca41160644aceaf3565144d651519b2baa940cd2907b5cc6e6c0e6944cf88eb7
  support: supports
  summary: The measured apparent Km values for the cyclic hydroxy thioester and NAD+
    were 10 ± 5 µM and 200 µM, respectively. These values apply to tagged BadH. The
    authors detected no activity with NADP+ under the conditions used for His-BadH.
    Removing the cyclic keto product with the hydrolase sustained His-BadH activity.
    Trapping the keto product chemically also sustained it. Neither result requires
    direct protein contact. Purified His-BadH showed no detectable activity on 3-hydroxypimeloyl-CoA.
    The reverse reaction with acetoacetyl-CoA and NADH concerns a four-carbon substrate.
    The authors made the linear 3-hydroxy thioester from pimeloyl-CoA with two partially
    purified R. palustris activities, credited to unpublished work. They report mass
    checks of the products. This preparation cannot assign either activity to an individual
    protein. Gel filtration of active His-BadH gave 115 kDa. The apparent subunit
    mass was 32 kDa and the predicted tagged mass 30 kDa. The authors inferred four
    subunits.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: badh-reference
  kind: database
  reference: UniProtKB:O07457
  locator: '#/genes/0, #/uniProtKBCrossReferences/0, #/sequence'
  snapshot_sha256: 7f0604cdec804074074b045836a3629fbe863232cbfbf976413620e85cd55124
  support: supports
  summary: O07457 links badH to AAC23922.1 on U75363 and contains 255 residues. The
    reference sequence does not include the recombinant tag.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: badi-ring-centre
  kind: database
  reference: PubChem:90658738
  locator: PubChem PropertyTable/Properties/0, CID, InChI connectivity and stereochemistry
    layers, InChIKey.
  snapshot_sha256: d6a7eb0e1fb742b3c88226bc59ecdc8a9186b33442a846e9c16af8615763daa0
  support: supports
  summary: The 4− anion has an unspecified stereocentre at ring carbon 15 in the InChI
    numbering (/t15?). The identifier does not select one configuration at that centre.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: badi-stereochemistry
  kind: primary_source
  reference: PMID:15186151
  locator: '#/resultList/result/0/abstractText, sentences 2–3, substrate and product.
    / #/resultList/result/0/abstractText, sentences 3–4, solvent labeling and interpretation.'
  snapshot_sha256: 988524ddf906167a3f1d08a815c78f298ba194671d03836d1bea7a3a24287639
  support: supports
  summary: BadI from R. palustris hydrolyzes a cyclic keto thioester to pimeloyl-CoA.
    The authors assign the labile 2S substrate configuration to the reacting form.
    In heavy water, solvent hydrogen entered the 2-proS position of pimeloyl-CoA.
    The authors infer inversion. This result traces hydrogen and does not identify
    the origin of a product oxygen atom.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: badi-peak-and-phenotype
  kind: primary_source
  reference: PMID:9573182
  locator: PMC107172, Results, substrate analysis, HTML (//p)[27]. / PMC107172, Results,
    product analysis, HTML (//p)[27]. / PMC107172, Results, enzyme properties, HTML
    (//p)[36]. / PMC107172, Results, enzyme properties, HTML (//p)[34]. / PMC107172,
    Results, purification, HTML (//p)[28], last two sentences. / PMC107172, Results,
    Figure 5 and HTML (//p)[43].
  snapshot_sha256: a8d81a6deb74b19eed4e371f09ceb30f0fd380c031d7410b8516eca7e5374e88
  support: supports
  summary: The reactive HPLC shoulder comprised at most 5% of the starting peak area
    at 254 nm. The predominant species was a semialdehyde with a negative ion at m/z
    892. The intact product coeluted with pimeloyl-CoA and gave the expected negative
    ion at m/z 908. This mass refers to the product of the minor reactive component.
    Free CoA did not stimulate cleavage. The free cyclic keto acid and the cyclic
    hydroxy thioester were inactive. These tests distinguish the BadI reaction from
    CoA-dependent thiolysis. The authors measured apparent masses of 34.7 kDa by SDS-PAGE
    and 134 kDa by gel filtration. Their ratio supports a tetramer. The authors describe
    an exact match to the predicted N terminus. The 25 residues printed in the same
    paragraph give aspartate at position 24. The other 24 positions agree with AAC23921.1.
    CGA700 lacked detectable ring hydrolase activity and failed to grow anaerobically
    on benzoate. Growth on pimelate and succinate persisted. The downstream badJ control
    retained growth on benzoate.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: pimelate-first-redox-class
  kind: database
  reference: EC:1.3.1.62
  locator: EC 1.3.1.62, Reaction and References, item 1.
  snapshot_sha256: 9826e91ce18458ab461645c12c00b12aea5da92fc613a38bcf8051dda5f83037
  support: supports
  summary: The entry pairs pimeloyl-CoA oxidation with NAD+ reduction. Its sole reference
    concerns the denitrifying isolate LP-1 (Gallus and Schink, 1994).
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: pimelate-redox-equation
  kind: database
  reference: RHEA:19666
  locator: Rhea 142 RDF, rh:19666, rh:equation, rh:substrates and rh:products. Master
    reaction rh:19665.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Rhea 19666 specifies the NAD couple. It cites Gallus and Schink (PMID:8180704),
    the same study cited by EC 1.3.1.62. Rhea uses 6-carboxyhex-2-enoyl-CoA (CHEBI:57359).
    The term lacks an E designation. It agrees with the product class but cannot establish
    the geometry of PubChem:90657525.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: lp1-endpoints
  kind: primary_source
  reference: PMID:8180704
  locator: pp. 413–414, Results and discussion of pimelyl-CoA oxidation in LP-1. /
    p. 414, Discussion, right column, and p. 415, Figure 4. / p. 414, Discussion of
    beta-oxidation and p. 415, Figure 4.
  snapshot_sha256: 0f933fd7c38afe51b6196bddd5579041f28be3ced122e130c79d2884a403b3d7
  support: supports
  summary: An LP-1 extract converted the C7 thioester to glutaryl-CoA and acetyl-CoA
    with ferricyanide as artificial electron acceptor. The intervening activities
    could not be assayed individually with authentic C7 intermediates. The LP-1 model
    marks loss of two reducing equivalents. The extract experiment does not identify
    a physiological acceptor. The reported NAD specificity of the hydroxyacyl reaction
    was tested with a four-carbon substrate. The LP-1 model includes an intervening
    keto diacid thioester that the authors did not detect. The endpoint products in
    their extract cannot assign a thiolase in R. palustris.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: pima-measurements
  kind: primary_source
  reference: PMID:15758219
  locator: p. 731, Enzyme assays, isotopic assay. / p. 731, Enzyme assays, spectrophotometric
    assay, and p. 734, Table 4 legend. / pp. 733–734, Figure 6 and Table 4, pimelate
    and caprylate rows. / p. 730, Expression cloning of pimA and Purification of PimA.
    See also p. 733, N-terminal His tag. / p. 730, Figure 2, and pp. 731–732, Results
    on the pim genes. / p. 732, Table 2, anaerobic CGA009 and CGA151 columns, and
    p. 734, Discussion. / p. 732, Figure 4 and adjacent Results, CGA140.
  snapshot_sha256: d3cb08cb4c39d928e7c3b0e9591306823c7f7fad152d99359229a17da94e9344
  support: supports
  summary: The authors monitored conversion of radiolabeled pimelate to pimeloyl-CoA
    in an assay containing ATP and reduced CoA. This readout follows the labeled carbon
    substrate. An auxiliary enzyme system reported AMP formation with purified ligase.
    The authors found comparable results with pimelate by both assays and reported
    the more sensitive isotopic determination in Table 4. The purified ligase turned
    over pimelate with a reported apparent Km of 277 µM and turnover of 0.03 per second.
    The authors found higher efficiency on caprylate. No benzoate activity appears
    in the substrate panel. The authors verified the full-length insert in pHisLigase
    by sequencing and expressed His-tagged PimA in E. coli. The paper does not give
    the complete vector-derived protein sequence. Intergenic RT-PCR supported cotranscription
    of the pim genes. The upstream junction was negative. This assigns a transcriptional
    context rather than an activity to each encoded protein. The operon deletion increased
    mean doubling time on pimelate from 10.3 to 25.8 hours and on benzoate from 8.4
    to 15.5 hours. Growth persisted on both substrates. The comparison does not isolate
    a requirement for PimA. Anaerobic pimA::lacZ activity in CGA140 was about threefold
    higher with pimelate or benzoate than with succinate alone. The reporter measures
    expression and does not show that benzoate is a PimA substrate or a direct ligand.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: pima-reaction
  kind: database
  reference: RHEA:14782
  locator: Rhea 142 RDF, rh:14782, rh:equation, rh:substrates and rh:products. Master
    reaction rh:14781. / Rhea 142 RDF, rh:14782, rh:products, rh:14781_R, rh:contains1
    at rh:Participant_14781_compound_1724. See rh:Compound_1724, rh:accession. / Rhea
    142 RDF, rh:14782, rh:products, rh:14781_R, rh:contains1 at rh:Participant_14781_compound_2106.
    See rh:Compound_2106, rh:accession.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The directional equation accounts for one ATP, one CoA and one heptanedioate
    per activated thioester, AMP and diphosphate. Rhea supplies reaction stoichiometry
    independently of the CGA009 protein assignment. In Rhea 14782, 6-carboxyhexanoyl-CoA
    (CHEBI:57360) is a product with coefficient 1. In Rhea 14782, diphosphate (CHEBI:33019)
    is a product with coefficient 1.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: badi-current-protein
  kind: database
  reference: NCBIProtein:AAC23921.1
  locator: AAC23921.1, DBSOURCE, CDS gene and coded_by, ORIGIN positions 1–25 and
    1–260. / AAC23921.1, References 3–4 and COMMENT.
  snapshot_sha256: e7a0370d26a641bcc86a3d8386e93bb2a93922a72ef72cda3cc794a5153dff95
  support: supports
  summary: The badI product at complement(U75363.1:3724–4506) is 260 residues long
    and matches O07456 in full. It has lysine at position 24. The submitters recorded
    an amino acid update in April 1998. The record notes replacement of the prior
    protein (GI 2190575) that June. The current translation cannot be assumed to be
    the one available during the protein analysis.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: badi-reference-caution
  kind: database
  reference: UniProtKB:O07456
  locator: '#/comments/0, #/comments/5 / #/genes/0, #/uniProtKBCrossReferences/0,
    #/sequence'
  snapshot_sha256: 0c9c40ee820ec6613ccb5c52303e2f739ef03e7b56c1c35ea4938b87dc8fcdaf
  support: supports
  summary: The MenB-like functional assignment and the caution about feature propagation
    come from the same automated HAMAP rule. Neither describes a measured BadI reaction.
    O07456 links badI to AAC23921.1 on U75363. The 260-residue record starts with
    the same residues reported for the purified protein except for Lys at position
    24.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: badi-may-translation
  kind: database
  reference: NCBIProtein:2190575
  locator: GenPept GI 2190575, LOCUS and ACCESSION, DBSOURCE, Reference 3, COMMENT
    and ORIGIN. / GI 2190575, CDS coded_by and ORIGIN 1–260, compared with AAC23921.1.
  snapshot_sha256: 9892cf8f4877328289413c959f39a44e114a04162dce3b65edfa8f6c5023f9b9
  support: supports
  summary: The May 1998 translation of badI from U75363 already has Lys24. The submitters
    updated the sequence in April. The record reports replacement by AAC23921.1 in
    June. Both archived proteins have 260 residues. They differ at 107, 127, 157–161
    and 174. Their first 25 residues are identical, so this revision does not explain
    the aspartate printed at position 24.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: pima-current-identity
  kind: database
  reference: UniProtKB:Q6N3H8
  locator: '#/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/0, #/sequence
    / #/proteinDescription/recommendedName, #/entryType'
  snapshot_sha256: 81f555c80911fd388930f5bd526d7086718cb17770d008e44d3bbc56266bedfb
  support: supports
  summary: Entry Q6N3H8 identifies pimA at TX73_019250 in CGA009 (taxon 258594) and
    links CP116810 to WCL93892.1. Its 552 residues match the earlier RPA3716 translation.
    The unreviewed entry reports EC 6.2.1.3 through ARBA. The experimental substrate
    assignment comes from the PimA paper.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: pima-historical-identity
  kind: database
  reference: NCBIProtein:CAE29157.1
  locator: CAE29157.1, DBSOURCE, source, CDS gene, locus_tag, coded_by, db_xref and
    ORIGIN.
  snapshot_sha256: 6b3531c0b21b2321a41d5609f558dad944b4a567b6a7c7a0a621beff4baa2185
  support: supports
  summary: The historical record assigns pimA (RPA3716) to CGA009 and cross-references
    Q6N3H8. The 552-residue translation on component BX572605.1 is identical to the
    current UniProt sequence.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: badi-prior-locus
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=2190571&rettype=gb&retmode=text
  locator: Archived NCBI nucleotide GI 2190571, U75363 of 28 May 1998. Reference 3,
    COMMENT and badI CDS at complement(3724..4506).
  snapshot_sha256: 94a781e572b49fd8129cc7efb132ff8d94a146911bae1f45def124ffbffbf765
  support: supports
  summary: The archived badI translation agrees with GI 2190575. The record already
    reflects an April update and reports replacement in June. Its first 25 residues
    include Lys24.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: badi-revised-locus
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=U75363.1&rettype=gb&retmode=text
  locator: GenBank U75363.1, References 2, 4 and 5, COMMENT and translation of AAC23921.1.
  snapshot_sha256: 375211f9e94ba069c4dae48b35a369f098ae7973e25bc34615d1e6fd5edcb1ca
  support: supports
  summary: The submitters record an amino acid update and caution that the published
    sequence predates revisions. The revised 260-residue product has Lys24. Neither
    of these deposits explains Asp24 in the peptide report.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: pima-genome-scope
  kind: database
  reference: https://rest.kegg.jp/get/gn:rpa
  locator: KEGG GENOME T00153, ORG_CODE, NAME, TAXONOMY, DATA_SOURCE and CHROMOSOME.
  snapshot_sha256: c002b40a69dfa76077da95811135f049664177b0a6187458a6afd9b925f92c58
  support: supports
  summary: The rpa genome is CGA009, taxon 258594. The genome entry links assembly
    GCA_000195775.2 and chromosome CP116810.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: pima-revised-locus
  kind: database
  reference: https://rest.kegg.jp/get/rpa:TX73_019250
  locator: KEGG GENES rpa:TX73_019250, ENTRY, SYMBOL, ORGANISM, DBLINKS and AASEQ.
  snapshot_sha256: 2bec837df4ba224e95d91dbfdf7eb1bc6c278ece3c0064ec4c0554ebb76b5c86
  support: supports
  summary: The CGA009 pimA locus links WCL93892 and Q6N3H8. Its 552 translated residues
    match CAE29157.1 and Q6N3H8. This comparison identifies a gene product. Substrate
    specificity comes from the activity measurements.
  accessed_at: '2026-12-20T03:12:59.788426Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The graph distinguishes two ways to reach pimeloyl-CoA. BadI opens a cyclic
    keto thioester and PimA activates free pimelate. The subsequent oxidations, hydration
    and thiolysis still lack protein-specific evidence in R. palustris.
  target_ids:
  - MetaCyc:P321-PWY
  evidence_ids:
  - native
  - linear-oxidation-class
  - linear-oxidation-reference
  - lower-route-proposals
  - bcr-chains-and-peptides
  - bcr-a-reference
  - bcr-b-reference
  - bcr-c-reference
  - bcr-d-reference
  - bcr-a-cds-label
  - bcr-b-cds-label
  - thauera-first-deposit
  - thauera-revised-deposit
  - badh-oxidation-controls
  - badh-reference
  - badi-ring-centre
  - badi-stereochemistry
  - badi-peak-and-phenotype
  - pimelate-first-redox-class
  - pimelate-redox-equation
  - lp1-endpoints
  - pima-measurements
  - pima-reaction
  - badi-current-protein
  - badi-reference-caution
  - badi-may-translation
  - pima-current-identity
  - pima-historical-identity
  - badi-prior-locus
  - badi-revised-locus
  - pima-genome-scope
  - pima-revised-locus
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The ligase assay follows labeled pimelate into the thioester. A separate
    assay detects AMP indirectly. The caprylate preference and negative benzoate test
    distinguish substrate specificity from the transcriptional response. The independent
    BadI evidence separates the minor reactive component from the major starting peak.
    The later solvent experiment supports inversion. His-BadH did not oxidize the
    linear hydroxy thioester. The eight new edges distinguish the complete ligase
    equation from the proposed transfer into oxidation. The historical and current
    PimA proteins agree at all 552 positions. The archived BadI sequences both have
    Lys24 despite the printed Asp24. Peptides, gene order and unchanged translations
    distinguish the Thauera reductase A and B products despite a duplicated gene label.
  target_ids:
  - MetaCyc:P321-PWY
  evidence_ids:
  - native
  - linear-oxidation-class
  - linear-oxidation-reference
  - lower-route-proposals
  - bcr-chains-and-peptides
  - bcr-a-reference
  - bcr-b-reference
  - bcr-c-reference
  - bcr-d-reference
  - bcr-a-cds-label
  - bcr-b-cds-label
  - thauera-first-deposit
  - thauera-revised-deposit
  - badh-oxidation-controls
  - badh-reference
  - badi-ring-centre
  - badi-stereochemistry
  - badi-peak-and-phenotype
  - pimelate-first-redox-class
  - pimelate-redox-equation
  - lp1-endpoints
  - pima-measurements
  - pima-reaction
  - badi-current-protein
  - badi-reference-caution
  - badi-may-translation
  - pima-current-identity
  - pima-historical-identity
  - badi-prior-locus
  - badi-revised-locus
  - pima-genome-scope
  - pima-revised-locus
- assessment_id: remaining-gaps
  area: completeness
  topic: Reassessment of previous findings and remaining evidence gaps
  outcome: concern
  summary: Keep the lower catalyst finding open. Direct evidence for both entries
    narrows the uncertainty to the downstream enzymes, the proposed PimCD assembly
    and the electron acceptors. Growth and abundance measurements do not identify
    the catalyst of the eighth step.
  target_ids:
  - MetaCyc:P321-PWY
  evidence_ids:
  - native
  - linear-oxidation-class
  - linear-oxidation-reference
  - lower-route-proposals
  - bcr-chains-and-peptides
  - bcr-a-reference
  - bcr-b-reference
  - bcr-c-reference
  - bcr-d-reference
  - bcr-a-cds-label
  - bcr-b-cds-label
  - thauera-first-deposit
  - thauera-revised-deposit
  - badh-oxidation-controls
  - badh-reference
  - badi-ring-centre
  - badi-stereochemistry
  - badi-peak-and-phenotype
  - pimelate-first-redox-class
  - pimelate-redox-equation
  - lp1-endpoints
  - pima-measurements
  - pima-reaction
  - badi-current-protein
  - badi-reference-caution
  - badi-may-translation
  - pima-current-identity
  - pima-historical-identity
  - badi-prior-locus
  - badi-revised-locus
  - pima-genome-scope
  - pima-revised-locus
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - MetaCyc:P321-PWY
  evidence_ids:
  - projection
findings:
- finding_id: lower-catalyst-gap
  issue_key: p321-20261212-lower-catalysts
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Individual lower C7 catalysts in R. palustris remain unresolved
  description: The two partially purified activities yielded a linear hydroxy thioester,
    but the individual proteins and acceptor remain unidentified. EC and Rhea cite
    the same LP-1 study for the first oxidation. That extract used ferricyanide. The
    later review labels the next oxidation PimE despite the CGA009 frameshift. The
    proposed second role for PimF and the possibility of a separate oxidoreductase
    remain unresolved. The PimA assay, operon deletion and CGA010 abundance comparisons
    do not establish the roles of PimC, PimD, PimF or PimB on their proposed substrates.
  target_ids:
  - MetaCyc:P321-PWY
  field_paths:
  - reactions
  - mechanistic_edges
  - mechanistic_edges[id=e041]
  - mechanistic_edges[id=e058]
  - mechanistic_edges[id=e059]
  - mechanistic_edges[id=e066]
  - mechanistic_edges[id=e067]
  - mechanistic_edges[id=e068]
  - mechanistic_edges[id=pimf-linear-c7-oxidation]
  - mechanistic_edges[id=e031]
  - mechanistic_edges[id=e033]
  - mechanistic_edges[id=e035]
  - mechanistic_edges[id=e036]
  - mechanistic_edges[id=e057]
  - mechanistic_edges[id=e081]
  - mechanistic_edges[id=e082]
  - mechanistic_edges[id=e124]
  - mechanistic_edges[id=e125]
  evidence_ids:
  - native
  - 1994-extract
  - lower-fractions
  - harrison-genetics
  - lower-transcripts
  - genome-correction
  - pime-feature-1
  - pime-feature-2
  - pime-feature-3
  - pime-feature-4
  - badl-badd-qrtpcr
  - predecessor
  - badk-extract-mass
  - badh-substrate-boundary
  - badh-badi-coupling
  - badi-intact-product
  - pim-proposal
  - pim-operon-growth
  - pim-proteomics
  - c7-orphan-source
  - pimcd-code
  - pimf-code
  - pimb-code
  - pimc-translation
  - pimd-translation
  - pimf-translation
  - pimb-translation
  - linear-oxidation-class
  - linear-oxidation-reference
  - lower-route-proposals
  - pimelate-first-redox-class
  - pimelate-redox-equation
  - lp1-endpoints
  - pima-measurements
  - pima-reaction
  - pima-current-identity
  - pima-historical-identity
  - badh-oxidation-controls
  - badi-peak-and-phenotype
  - badi-stereochemistry
  normalization_reason: The deposited locus, operon phenotype, distinct substrate-dependent
    transcripts and measured coupled preparation each answer a different part of the
    mechanism. They cannot specify the missing catalyst.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/benzoyl-coa-degradation-iii-anaerobic.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261213T053831Z-benzoyl-coa-anaerobic-iii-causal-graph
    finding_id: lower-catalyst-gap
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-benzoyl-palustris-pime-and-c7-fractions
    finding_id: lower-catalyst-gap
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-rpal-pim-predictions-badl-expression
    finding_id: lower-catalyst-gap
  - repository: CultureBotAI/PathwayMech
    review_id: 20261218T082408Z-rpal-badh-badi-pim-oxidation
    finding_id: lower-catalyst-gap
  disposition_reason: The experiment behind three database annotations tests an operon
    deletion. The CGA009 sequence correction preserves the pimE frameshift. The additional
    proteomics measurements are from CGA010. Neither the genotype comparison nor protein
    abundance identifies the catalyst or the electron acceptor.
actions:
- action_id: resolve-lower-catalysts
  description: Seek protein-specific evidence for oxidation of pimeloyl-CoA, hydration
    of its enoyl product, oxidation of the hydroxy thioester and thiolysis in R. palustris.
    Check the electron acceptor and the proposed PimCD assembly. Distinguish a second
    PimF activity from other dehydrogenases and distinguish pimelate activation from
    benzoate turnover.
  finding_ids:
  - lower-catalyst-gap
  target_ids:
  - MetaCyc:P321-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/benzoyl-coa-degradation-iii-anaerobic.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify enzyme identity, taxon or strain, construct, reaction substrates/products
    and direct biochemical or genetic evidence.
  - Preserve prediction versus measurement and cross-species distinctions; save supported
    changes through native history with a successor scientific review.
limitations:
- Scientific self-review. The two partially purified lower activities were reported
  in a methods paragraph citing unpublished fractionation work. Individual rates,
  cofactors and protein sequences were not given.
- The 1994 TLC system did not resolve cyclic keto and hydroxy intermediates. Its mass
  spectrum reports the derivatized free acid following extraction. The native thioester
  is supported separately.
- The two historic genome files represent an archival annotation and its RefSeq counterpart.
  An intact substrate assay is still needed to determine which protein replaces PimE.
  The RNA-seq strain SA008.1.07 was an adapted derivative.
- The His-BadH assay follows NADH, and the hydrolase experiment identifies the ring-cleavage
  product. The studies do not establish a stable enzyme complex. The 2008 protein
  ratios compare substrates in CGA010, a CGA009 derivative.
- The 1998 BadI peptide differs at position 24 from both archived translations. Both
  sequence records already reflect an April update. The eight subsequent differences
  fall outside this peptide. The source of the discrepancy remains unknown.
- The 2004 stereochemical result was available in the abstract. Solvent hydrogen does
  not trace the product oxygen. The PubChem entry leaves the reacting ring centre
  unspecified. The solvent study cannot identify a particular enzyme for the subsequent
  linear oxidation.
- The recombinant PimA preparation supports monomeric activity. Its complete tagged
  sequence was not reported. The coupled assay does not directly detect diphosphate.
  The growth comparison removes the whole operon and cannot establish which gene accounts
  for the phenotype.
- The LP-1 extract and the CGA009 route have different organism scopes. The two lower
  oxidation equations have separate literature histories. The EC 1.1.1.259 and Rhea
  11169 citation to the 1997 review was checked in the database entries. Its full
  text was unavailable. The 2009 diagram is a proposed model.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261218T082408Z-rpal-badh-badi-pim-oxidation
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- PimA activates free pimelate. Its assay does not establish which proteins act after
  BadI opens the ring. Two historical sequence records agree on Lys24 despite the
  mismatch with the printed peptide.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
