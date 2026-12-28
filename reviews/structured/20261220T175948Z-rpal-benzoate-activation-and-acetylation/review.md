# Scientific successor review of benzoyl-CoA degradation III (anaerobic)

- Review: 20261220T175948Z-rpal-benzoate-activation-and-acetylation
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-20T17:59:42.671277Z
- Finished UTC: 2026-12-20T17:59:48.462827Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

BadA, HbaA and AliA can supply benzoyl-CoA upstream of the nine source reactions. The regulatory measurements distinguish three assay substrates. The individual lower C7 catalysts remain unresolved.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base cb0102213eacc450b70309da4a11f3105de9d87d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:P321-PWY | data/pathways/benzoyl-coa-degradation-iii-anaerobic.yaml | maintained | benzoyl-CoA degradation III (anaerobic) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:P321-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:P321-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/benzoate-activation-and-ligase-regulation-1220/kgx | passed | True | MetaCyc:P321-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:P321-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:P321-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:P321-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:P321-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:P321-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:P321-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:P321-PWY | 8448 passed, 3 skipped, 22 warnings in 8545.34s (2:22:25) |
| git diff --check | passed | True | MetaCyc:P321-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:P321-PWY.

BadA, HbaA and AliA can supply benzoyl-CoA upstream of the nine source reactions. The regulatory measurements distinguish three assay substrates. The individual lower C7 catalysts remain unresolved.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:P321-PWY.

Product identification, concentration-dependent loss of activity and the tagged AliA009 comparison support the three assignments with different physiological scope. The two inferred partial reactions recover the complete ligase equation. Both endpoints of the nine regulatory edges retain assay context. The published HbaA prediction differs from the GenBank translation, which matches the reviewed reference. Historical and current BadA numbering differ. The 4ZJZ polymer differs from the CGA009 sequence at six positions. The substrate and assay controls limit interpretation of transferase activity and apparent reactivation.

### Reassessment of previous findings and remaining evidence gaps

completeness: concern. Targets: MetaCyc:P321-PWY.

Retain the major lower-catalyst finding with its existing direct evidence. Upstream ligation and its regulation do not establish the activities of PimC, PimD, PimF or PimB or identify the native electron acceptor.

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
| native | data/pathways/benzoyl-coa-degradation-iii-anaerobic.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 147 top-level edges and 156 references. Product identification, concentration-dependent loss of activity and the tagged AliA009 comparison support the three assignments with different physiological scope. The two inferred partial reactions recover the complete ligase equation. Both endpoints of the nine regulatory edges retain assay context. |
| predecessor | reviews/structured/20261220T031259Z-rpal-pima-entry-and-linear-oxidation/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Retain the major lower-catalyst finding with its existing direct evidence. Upstream ligation and its regulation do not establish the activities of PimC, PimD, PimF or PimB or identify the native electron acceptor. |
| projection | Final generated record page and KGX export for MetaCyc:P321-PWY; .temp/causal-graphs-2026-12-10/benzoate-activation-and-ligase-regulation-1220/final-projection-reading.json and .temp/causal-graphs-2026-12-10/benzoate-activation-and-ligase-regulation-1220/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients, endpoint qualifiers and two inferred steps of benzoate activation match the updated record. The record has no source mappings in either revision. The primary and auxiliary source files are distinguished by their checksums. |
| source-bindings | research/causal_graphs/2026-12-10/benzoate-activation-and-ligase-regulation-1220-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | Product identification, concentration-dependent loss of activity and the tagged AliA009 comparison support the three assignments with different physiological scope. The two inferred partial reactions recover the complete ligase equation. Both endpoints of the nine regulatory edges retain assay context. |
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
| entry-reaction-diagram | PMID:20345662; p. 875, Fig. 1A, benzoate arm, and p. 881, Fig. 7, BadA reaction. | supports | The pathway diagram places the adenylate between benzoate and benzoyl-CoA. ATP supplies the activation step with diphosphate release. CoA enters the second step with AMP release. BadDEFG follows benzoyl-CoA production. |
| entry-product-tracer | PMID:3350788; Results, p. 1711, soluble fraction and Product identification. | supports | The labeled hydrophilic product coeluted with authentic benzoyl-CoA. After alkaline treatment the label coeluted with benzoic acid. Acetyl-CoA or succinyl-CoA in place of free CoA supported less than 5% as much conversion. |
| entry-badl-comparison | PMID:20345662; p. 877, left column on reversible acetylation, paragraph preceding Table 1. | supports | The authors report no modification of BadA, HbaA or AliA by recombinant BadL in their assay. The underlying data are not shown. The observation limits interpretation of the independent badD transcription result. |
| entry-benzoate-identity | RHEA:10133; Rhea RDF, 10133 / substrates / 10132_L / contains / Participant_10132_compound_1366 / compound / Compound_1366 / accession. | supports | The substrates side of RHEA:10133 lists CHEBI:16150 with coefficient 1. |
| entry-overall-equation | RHEA:10133; Rhea RDF, http://rdf.rhea-db.org/10133, rh:equation, rh:substrates, rh:products, rh:isChemicallyBalanced and rh:status. | supports | Rhea assigns the approved direction benzoate + ATP + CoA =&gt; benzoyl-CoA + AMP + diphosphate. The equation balances with the specified ionic forms. |
| entry-substrate-kinetics | PMID:3350788; Abstract, p. 1709, and Table 3, p. 1712, substrate rows and footnotes. Compare the MED abstract for units. | supports | The purified soluble ligase used benzoate, ATP and free reduced CoA with magnesium. Apparent Michaelis constants were 0.6–2, 2–3 and 90–120 µM, respectively. The table measures benzoyl-CoA formation. |
| entry-low-concentration | PMID:7592432; p. 6548, Table 3, induced extracts, and p. 6549, interpretation. Compare the abstract for the low substrate unit. | supports | At 10 µM benzoate, activities for wild type, badA and badA hbaA were 41.3, 1.7 and 0.4 nmol per minute per mg. At 1 mM they were 56.8, 33.3 and 34.8. The indexed text misrenders the low concentration unit. Residual activity implicates other ligases. |
| entry-atp-identity | RHEA:10133; Rhea RDF, 10133 / substrates / 10132_L / contains / Participant_10132_compound_6372 / compound / Compound_6372 / accession. | supports | The substrates side of RHEA:10133 lists CHEBI:30616 with coefficient 1. |
| entry-coupled-readout | PMID:3350788; Results, p. 1711, Product identification, adenylate kinase omission and coupled readout. | supports | The coupled reaction required adenylate kinase. Two NADH oxidations per benzoate support AMP formation indirectly and are consistent with diphosphate as coproduct. This experiment did not measure diphosphate independently. |
| entry-coa-identity | RHEA:10133; Rhea RDF, 10133 / substrates / 10132_L / contains / Participant_10132_compound_1264 / compound / Compound_1264 / accession. | supports | The substrates side of RHEA:10133 lists CHEBI:57287 with coefficient 1. |
| entry-product-identity | RHEA:10133; Rhea RDF, 10133 / products / 10132_R / contains / Participant_10132_compound_1419 / compound / Compound_1419 / accession. | supports | The products side of RHEA:10133 lists CHEBI:57369 with coefficient 1. |
| entry-amp-identity | RHEA:10133; Rhea RDF, 10133 / products / 10132_R / contains / Participant_10132_compound_2590 / compound / Compound_2590 / accession. | supports | The products side of RHEA:10133 lists CHEBI:456215 with coefficient 1. |
| entry-pat-bada | PMID:20345662; p. 880, Table 3, first row, and p. 884, CoA synthetase activity assay. | supports | BadA activity with benzoate was 8.1 with Pat plus CoA and 0.06 with Pat plus acetyl-CoA, in µmol AMP per minute per mg. The readout couples AMP production to NADH consumption. |
| entry-ppi-identity | RHEA:10133; Rhea RDF, 10133 / products / 10132_R / contains / Participant_10132_compound_2106 / compound / Compound_2106 / accession. | supports | The products side of RHEA:10133 lists CHEBI:33019 with coefficient 1. |
| entry-bada-genetics | PMID:7592432; p. 6546, sequence accession and Table 1. See p. 6547, identification and sequence of badA. | supports | The authors identify CGA009 as the wild type and L42322 as the deposit. The cloned gene conferred benzoyl-CoA formation in an extract. The paper predicts 521 residues and questions the earlier N-terminal assignment because of apparent blockage. |
| entry-bada-reference | UniProtKB:Q6NC13; UniProtKB JSON, primaryAccession, organism, genes, sequence and BX572595 cross-reference. | supports | CGA009 RPA0661 encodes the 524-residue BadA reference. This unreviewed entry maps to CAE26105.1. Its residue 512 lies in the peptide observed in the 2010 study. The ion series identifies a site, not all residues of the preparation. |
| entry-peptide-sites | PMID:22416131; Table 1, RPA0651, RPA0661 and RPA0669 peptide rows, modified positions and technical replicate footnote. | supports | The authors associate AliA, BadA and HbaA with RPA0651, RPA0661 and RPA0669, respectively. Peptide identifications place acetyl groups at residues 532, 512 and 503. Technical replicate detections are not occupancy estimates. |
| entry-hbaa-specificity | PMID:8300518; p. 637, Table 2, first two rows and footnote b, and Substrate specificity. See Table 3, p. 637, substrate constants and units. | supports | Purified 4-hydroxybenzoate ligase gave relative rates of 180 on benzoate and 100 on 4-hydroxybenzoate. Both radioassay and coupled assay favored benzoate at the tested concentration. Apparent Michaelis constants were 400 and 120 µM, respectively. |
| entry-hbaa-requirements | PMID:8300518; Abstract, p. 634. See Table 2 on p. 637 and Discussion on p. 638. | supports | The authors identify MgATP, reduced CoA and a carboxylate including benzoate as requirements for optimal ligase activity. They describe MgATP-dependent thioesterification and AMP and diphosphate production. |
| entry-hbaa-strain | PMID:8300518; p. 634, strain paragraph and abstract. See CGA009 template on p. 635, U02033 on p. 636, and hbaA sequence analysis on p. 638. | supports | Most experiments used CGA001. The authors identify its derivative CGA009 as the source of the amplified gene and give U02033 and a 578-residue prediction. The biochemical measurements do not determine the full sequence of the native enzyme. |
| entry-hbaa-nondetection | PMID:8300518; p. 637, Expression and growth conditions. Compare the later investigation in PMID:7592432. | supports | The original study reports no detectable 4-hydroxybenzoate ligase activity or antigen after anaerobic growth on benzoate. This expression result is separate from substrate turnover by the purified enzyme. |
| entry-hbaa-reappraisal | PMID:7592432; p. 6549, Discussion, reassessment of the 4-hydroxybenzoate ligase immunoblot. Compare PMID:8300518, p. 637. | supports | The later blot detected about one quarter as much 4-hydroxybenzoate ligase antigen in benzoate-grown cells as in 4-hydroxybenzoate-grown cells. The paper explicitly revisits the earlier non-detection. |
| entry-hbaa-kinetics | UniProtKB:Q53005; UniProtKB JSON, comments[0], comments[2].reaction and comments[3].kineticParameters. See comments[4] and references[0]. | supports | The reviewed entry lists the benzoate reaction under RHEA:10132. It assigns homodimer status and an apparent benzoate Km of 400 µM from PMID:8300518. These annotations summarize the original experiment. |
| entry-hbaa-reference | UniProtKB:Q53005; UniProtKB JSON, primaryAccession, organism, genes, sequence and BX572595 cross-reference. | supports | CGA009 RPA0669 encodes the 539-residue HbaA reference. The reviewed entry cross-references U02033 and BX572595. Its kinetic and subunit annotations cite the 1994 paper. The mass spectrometry peptide maps uniquely to the segment containing Lys503. |
| entry-alia-construct | PMID:15686561; p. 1153, comparison of the purified ligases and Table 2 heading. | supports | AliA009 denotes the protein from the CGA009 gene, purified with an N-terminal histidine tag. The two strains occupy separate columns. The compared proteins each gave a single denaturing gel band. |
| entry-alia-kinetics | PMID:15686561; p. 1153, Table 2, benzoate row, second column within each pair, and accompanying comparison of assay methods. | supports | His-tagged AliA009 had an apparent benzoate Km of 372 µM and a turnover number of 3 per second. The authors report comparable benzoate kinetics in isotopic and coupled assays. Cyclohexanecarboxylate was the better substrate. |
| entry-competition | PMID:7592432; p. 6549, Table 4, double mutant row, and Contribution of chc-CoA ligase. | supports | In badA hbaA extracts, adding cyclohexanecarboxylate reduced benzoate activation from 17.7 to 1.5 nmol per minute per mg. The competition experiment implicated a third ligase. It did not identify the active protein in the extract. |
| entry-alia-reference | NCBIProtein:CAE26095.1; GenPept XML, GBSeq accession-version, definition, length, source strain and taxon, CDS locus_tag and coded_by. | supports | CAE26095.1 is the 547-residue product of CGA009 RPA0651 on BX572595.1. The sequence is annotated as cyclohexanecarboxylate-CoA ligase. The site in Table 1 of PMID:22416131 maps to Lys532. Benzoate turnover requires separate evidence. |
| entry-magnesium | CHEBI:18420; ChEBI 255, CHEBI:18420, preferred label and charge. | supports | The magnesium species is magnesium(2+). Its role with ATP is separate from the stoichiometry of the overall ligase reaction. |
| entry-feedback | PMID:3350788; p. 1712, Product inhibition, and p. 1713, Fig. 3 and continuation of the results. | supports | Addition of 0.1 mM benzoyl-CoA inhibited about 80% of the ligase activity. The initial rate was insensitive to small additions of AMP or diphosphate. The substrate comparisons did not support competition with benzoate or ATP for one site. |
| entry-pat-label | PMID:20345662; p. 879, Figs. 4 and 5 and radiolabel comparison, continued on p. 880. | supports | Label from acetyl-CoA transferred to BadA, HbaA and AliA in the presence of Pat. The respective site comparisons implicate Lys512, Lys503 and Lys532. The separate BadA mass spectrum locates the modification in cells. |
| entry-activity-loss | PMID:22416131; Table 2, first three rows and footnote a. Compare Results on activity measurements with and without acetyl-CoA. | supports | The Pat and KatA comparisons report 99% and 60% decreases for BadA with benzoate, 98% and 38% for HbaA with 4-hydroxybenzoate and 99% for AliA with cyclohexanecarboxylate in both series. The two enzyme columns have separate controls. |
| entry-pat-construct | PMID:20345662; p. 877, Table 1, and p. 884, protein acetyltransferase purification. | supports | Table 1 assigns Pat to rpa4240. The N-terminal His6 and maltose-binding protein fusion was removed before the second purification. |
| entry-pat-reference | NCBIProtein:CAE29681.1; GenPept XML, GBSeq accession-version, definition, length, source strain and taxon, CDS locus_tag and coded_by. | supports | CAE29681.1 is the 907-residue product of CGA009 RPA4240 on BX572606.1. The GCN5-related annotation alone does not identify a substrate. Table 1 in PMID:20345662 names this protein Pat. |
| entry-bada-in-cells | PMID:20345662; p. 878, Table 2, partially purified BadA. See Fig. 4 on p. 879 and BadA purification on p. 885. | supports | The H10-BadA comparison used CGA009 backgrounds. Peptide mass spectrometry places acetylation at Lys512 in the double-deacetylase-deficient background. The activity rescue in Table 2 used heterologous CobB, not purified R. palustris SrtN. |
| entry-kata-construct | PMID:22416131; Protein purification, RpKatA. See the Results subsection identifying rpa3031, and Fig. 1A. | supports | The paper assigns KatA to rpa3031 and describes a 207-residue protein and an N-terminal His10 fusion. Purified KatA acetylated AliA in a comparison requiring AliA Lys532. |
| entry-comparison-scope | PMID:22416131; Protein purification, cross-reference 15. See Table 2, unacetylated and acetylated columns. | supports | The study refers purification of the three synthetases and Pat to the earlier work. Table 2 compares specific activities against a separate control for each acetyltransferase. It does not identify the exact termini of each synthetase in those measurements. |
| entry-kata-reference | NCBIProtein:CAE28472.1; GenPept XML, GBSeq accession-version, definition, length, source strain and taxon, CDS locus_tag and coded_by. | supports | CAE28472.1 is the 207-residue product of CGA009 RPA3031 on BX572602.1. The original GNAT family annotation is tentative. The 2012 paper identifies this 207-residue product as KatA. |
| entry-recovery | PMID:20345662; pp. 880–881, reactivation results and Fig. 6B, including the no-synthetase controls. | supports | Following Pat-dependent acetylation, LdaA-enriched extracts restored BadA and AliA activities to the pre-acetylation levels. HbaA recovered about 65% of its initial activity. |
| entry-extract-control | PMID:20345662; p. 877, Table 1. See pp. 880–881, LdaA results and Fig. 6, and pp. 884–885, assay descriptions. | supports | The authors assign LdaA to rpa0954. Poor solubility limited purification. They compared LdaA-enriched lysate with the empty-vector control. The labeled acetyl signal declined on BadA and the activity assay monitored AMP production. |
| entry-ldaa-reference | NCBIProtein:CAE26398.1; GenPept XML, GBSeq accession-version, definition, length, source strain and taxon, CDS locus_tag and coded_by. | supports | CAE26398.1 is the 309-residue product of CGA009 RPA0954 on BX572596.1. The original annotation lists several possible activities. Table 1 in PMID:20345662 assigns this locus to LdaA. |
| entry-srt-scope | PMID:20345662; pp. 878 and 880–881, Fig. 3A, final Results paragraph and proposed model in Fig. 7. | supports | Either deacetylase gene supported recovery of growth in the double mutant. Purified SrtN and SrtN-enriched lysate failed to show the proposed direct BadA deacetylation. The growth phenotype does not identify the immediate SrtN substrate. |
| entry-other-substrates | PMID:20345662; p. 880, Table 3, HbaA and AliA rows and activity footnote. | supports | The HbaA assay used 4-hydroxybenzoate and the AliA assay used cyclohexanecarboxylate. Activities of 2.3 and 10.1 µmol AMP per minute per mg in the Pat plus CoA controls fell below detection after Pat plus acetyl-CoA. |
| entry-native-mass | PMID:3350788; p. 1712, Physicochemical properties of the enzyme, preceding Table 2. | supports | The native estimate of 58 kDa and denaturing estimate of 60 kDa support a monomer in the original preparation. A short amino-terminal read was reported. |
| entry-bada-termini | PMID:20345662; pp. 883–885, descriptions of BadA production, untagged BadA, protein deacetylation assays and purification from R. palustris. | supports | The authors describe N-terminal H10-BadA and a cleavable H6 preparation. The deacetylation assay specifies untagged BadA and the cellular comparison uses H10-BadA. Table 3 does not specify the tag state of each preparation. |
| entry-hbaa-state | PMID:8300518; p. 636, native and subunit masses and N-terminal analysis, and p. 637, Table 3 and Fig. 2 discussion. | supports | The investigators interpret the 117 kDa native protein with 61 kDa subunits as a homodimer. Its N terminus resisted sequencing. |
| entry-hbaa-alia-tags | PMID:20345662; pp. 883–884, protein production and purification of the synthetases. | supports | The HbaA and AliA constructs carry N-terminal decahistidine tags. The separate tag-removal description for the synthetases concerns BadA and Acs. |
| entry-adenylation | RHEA:69804; Rhea RDF, http://rdf.rhea-db.org/69804, rh:equation, rh:substrates, rh:products, rh:isChemicallyBalanced and rh:status. | supports | Rhea assigns the approved direction benzoate + ATP + H(+) =&gt; benzoyl-AMP + diphosphate. The equation balances with the specified ionic forms. |
| entry-decomposition | RHEA:10133; Rhea 142 RDF, comment on 10133 and master 10132. Compare comments on masters 69803 and 69807 and the directional mapping table. | supports | Rhea divides the ligase reaction into 69803 and 69807. Their forward reactions 69804 and 69808 sum to 10133. One benzoyl-AMP and one hydron cancel. The division specifies chemistry independently of organism and protein. |
| entry-benzoyl-amp | CHEBI:149705; ChEBI 255, CHEBI:149705, label, charge, formula and IAO:0000115 in the selected ontology rows. | supports | The benzoyl adenylate is benzoyl-AMP(1-), C17H17N5O8P. Both steps use the identical ionic form. |
| entry-family-steps | PMID:15686561; p. 1153, right column, opening discussion of two partial reactions in CoA ligases. | supports | The authors describe the acyl adenylate as the product of ATP-dependent carboxylate activation and the substrate of CoA thioesterification with AMP release. This family-level account is distinct from the measured net activities. |
| entry-structure | DOI:10.2210/pdb4zjz/pdb; 4ZJZ mmCIF, _struct.title, _refine.ls_d_res_high, _chem_comp and _atom_site. OOB label asym IDs C and K, author chains A and B. | supports | The 1.70 Å model places a benzoyl-AMP beside each protein chain. Both OOB copies contain 31 non-hydrogen atoms. The component formula C17H18N5O8P differs by one hydrogen from the ChEBI monoanion. The model does not fix the solution protonation state. |
| entry-pdb-scope | DOI:10.2210/pdb4zjz/pdb; 4ZJZ mmCIF, _entity_src_gen, _entity_poly, _struct_ref and _struct_ref_seq_dif. Compare the canonical polymer sequence with UniProtKB:Q6NC13. | supports | The source is R. palustris. The deposited file references Q93TK0 and lists conflicts. The 524-residue polymer differs from Q6NC13 at six positions. The structure supports binding by a species enzyme without establishing an exact CGA009 sequence match. |
| entry-thioester | RHEA:69808; Rhea RDF, http://rdf.rhea-db.org/69808, rh:equation, rh:substrates, rh:products, rh:isChemicallyBalanced and rh:status. | supports | Rhea assigns the approved direction benzoyl-AMP + CoA =&gt; benzoyl-CoA + AMP + H(+). The equation balances with the specified ionic forms. |
| entry-med-3350788 | https://europepmc.org/article/MED/3350788; Europe PMC, MED 3350788, resultList.result[0], PMID, DOI and abstractText. | context_only | The MED abstract confirms the micromolar units for the three apparent Michaelis constants in Table 3. Its benzoate range is 0.6 to 2 µM. |
| entry-med-7592432 | https://europepmc.org/article/MED/7592432; Europe PMC, MED 7592432, resultList.result[0], PMID, DOI and abstractText. | context_only | The abstract gives 10 µM as the low substrate concentration for the extract comparison. This resolves the ambiguous character in the indexed table. |
| entry-med-8300518 | https://europepmc.org/article/MED/8300518; Europe PMC, MED 8300518, resultList.result[0], PMID, DOI and abstractText. | context_only | MgATP, reduced CoA and several carboxylates including benzoate appear in the abstract. Table 2 distinguishes rates on benzoate and 4-hydroxybenzoate. |
| entry-med-15686561 | https://europepmc.org/article/MED/15686561; Europe PMC, MED 15686561, resultList.result[0], PMID, DOI and abstractText. | context_only | The abstract identifies the comparative ligase study. Only the CGA009 columns for unmodified AliA009 in the article supply the benzoate kinetic values. |
| entry-med-20345662 | https://europepmc.org/article/MED/20345662; Europe PMC, MED 20345662, resultList.result[0], PMID, DOI and abstractText. | context_only | The abstract connects LdaA with ligase reactivation. Figure 6 and the accompanying text specify the use of lysates and distinguish the extent of activity recovery. |
| entry-med-22416131 | https://europepmc.org/article/MED/22416131; Europe PMC, MED 22416131, resultList.result[0], PMID, DOI and abstractText. | context_only | The abstract identifies Pat and KatA as regulators. The individual rates, controls and substrates come from the full Table 2. |
| entry-bada-archive | https://www.ncbi.nlm.nih.gov/nuccore/L42322.1; L42322.1, CGA009 badA CDS and translation AAA92151.1. Compare Table 1 of PMID:22416131 and UniProtKB:Q6NC13. | supports | The 521-residue deposit agrees with the historical prediction. The later acetylated peptide maps once, at Lys509 in this translation and Lys512 in Q6NC13. The full sequences differ. The graph follows the later paper for site numbering. |
| entry-hbaa-archive | https://www.ncbi.nlm.nih.gov/nuccore/U02033.1; U02033.1 dated 3 March 1995, CGA009 hbaA CDS 113..1732 and translation AAA62604.1. Compare PMID:8300518, p. 638, and UniProtKB:Q53005. | supports | The paper predicts 578 residues. The deposited 539-residue translation agrees exactly with Q53005, including the site at Lys503. This agreement does not identify every residue of the earlier biochemical preparation. |
| entry-pdb-reference | https://www.uniprot.org/uniprotkb/Q93TK0/entry; UniProtKB JSON, primaryAccession, organism and sequence. Compare 4ZJZ _struct_ref_seq, _struct_ref_seq_dif and _entity_poly. | supports | The file aligns polymer positions 2 to 524 against the 523-residue species reference. All three differences in that span match the conflicts annotated for each chain. This comparison is separate from the six differences against CGA009 BadA. |

## Limits And Additional Notes

- Scientific self-review. The two partially purified lower activities were reported in a methods paragraph citing unpublished fractionation work. Individual rates, cofactors and protein sequences were not given.
- The 1994 TLC system did not resolve cyclic keto and hydroxy intermediates. Its mass spectrum reports the derivatized free acid following extraction. The native thioester is supported separately.
- The two historic genome files represent an archival annotation and its RefSeq counterpart. An intact substrate assay is still needed to determine which protein replaces PimE. The RNA-seq strain SA008.1.07 was an adapted derivative.
- The His-BadH assay follows NADH, and the hydrolase experiment identifies the ring-cleavage product. The studies do not establish a stable enzyme complex. The 2008 protein ratios compare substrates in CGA010, a CGA009 derivative.
- The 1998 BadI peptide differs at position 24 from both archived translations. Both sequence records already reflect an April update. The eight subsequent differences fall outside this peptide. The source of the discrepancy remains unknown.
- The 2004 stereochemical result was available in the abstract. Solvent hydrogen does not trace the product oxygen. The PubChem entry leaves the reacting ring centre unspecified. The solvent study cannot identify a particular enzyme for the subsequent linear oxidation.
- The recombinant PimA preparation supports monomeric activity. Its complete tagged sequence was not reported. The coupled assay does not directly detect diphosphate. The growth comparison removes the whole operon and cannot establish which gene accounts for the phenotype.
- The LP-1 extract and the CGA009 route have different organism scopes. The two lower oxidation equations have separate literature histories. The EC 1.1.1.259 and Rhea 11169 citation to the 1997 review was checked in the database entries. Its full text was unavailable. The 2009 diagram is a proposed model.
- The 1988, 1994 and 1995 papers were checked in selected indexed text. Character recognition distorts units in some lines. The MED abstracts corroborate the low concentrations. The early amino terminus and coding predictions require separate treatment from the later peptide numbering.
- Structure 4ZJZ supports a bound intermediate at species scope. Its deposited protein is not identical to Q6NC13. The structure does not establish free release or exact solution protonation. Both partial equations are inferred.
- The 2010 and 2005 tables were checked in the published PDFs. Columns interleave in the 2012 transcript, although the site and activity rows are identifiable. Detection of an acetyl group in cells cannot identify the responsible transferase. The LdaA preparation was a lysate. The recovery figure does not independently specify the substrate for each enzyme.
- The three benzoate activities have different experimental support. The BadA structure constrains the interpretation of the intermediate, with protein sequence differences retained. Pat and KatA measurements used different ligase substrates. The recovery experiments involved an enriched lysate. The evidence for these upstream reactions leaves the downstream catalyst finding unchanged.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T175948Z-rpal-benzoate-activation-and-acetylation
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of benzoyl-CoA degradation III (anaerobic)
started_at: '2026-12-20T17:59:42.671277Z'
finished_at: '2026-12-20T17:59:48.462827Z'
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
summary: BadA, HbaA and AliA can supply benzoyl-CoA upstream of the nine source reactions.
  The regulatory measurements distinguish three assay substrates. The individual lower
  C7 catalysts remain unresolved.
source:
  git_revision: cb0102213eacc450b70309da4a11f3105de9d87d
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 01e0deee97fe21f196e3ad7b93677c12da5733d4c698914206be2861a28c1641
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 6dd7ec19c96316e464aa26ae3a8423d89a6ad7b899591c2edf3116b09bb09e94
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 38a4dc7be4c04111aa48c68a54187427e65113db743bcf6bfa9aaba02141181e
    role: context
  - path: data/pathways/benzoyl-coa-degradation-iii-anaerobic.yaml
    sha256: 3af0049f04436381fb8e834fc4b3a3f80e19a62351117f1fe089f3429efb94bf
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/benzoate-activation-and-ligase-regulation-1220-application.json
    sha256: 93a62fe0e320f23b6e44e0da6919eca3d1e5254944a50e4f5f973ce5b1671e8c
    role: context
  - path: reviews/structured/20261220T031259Z-rpal-pima-entry-and-linear-oxidation/review.yaml
    sha256: ff341f790623a7aa55bc25df86350c7a112bd2dbe159dc761bd0743d6a986cc1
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
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/benzoate-activation-and-ligase-regulation-1220/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/benzoate-activation-and-ligase-regulation-1220/kgx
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
  summary: 8448 passed, 3 skipped, 22 warnings in 8545.34s (2:22:25)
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
  accessed_at: '2026-12-20T17:59:48.462827Z'
  support: supports
  snapshot_sha256: 3af0049f04436381fb8e834fc4b3a3f80e19a62351117f1fe089f3429efb94bf
  summary: The record has 147 top-level edges and 156 references. Product identification,
    concentration-dependent loss of activity and the tagged AliA009 comparison support
    the three assignments with different physiological scope. The two inferred partial
    reactions recover the complete ligase equation. Both endpoints of the nine regulatory
    edges retain assay context.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261220T031259Z-rpal-pima-entry-and-linear-oxidation/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-20T17:59:48.462827Z'
  support: context_only
  snapshot_sha256: ff341f790623a7aa55bc25df86350c7a112bd2dbe159dc761bd0743d6a986cc1
  summary: Retain the major lower-catalyst finding with its existing direct evidence.
    Upstream ligation and its regulation do not establish the activities of PimC,
    PimD, PimF or PimB or identify the native electron acceptor.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:P321-PWY
  locator: .temp/causal-graphs-2026-12-10/benzoate-activation-and-ligase-regulation-1220/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/benzoate-activation-and-ligase-regulation-1220/final-output-checks.json
  accessed_at: '2026-12-20T17:59:48.462827Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients, endpoint qualifiers and two inferred steps
    of benzoate activation match the updated record. The record has no source mappings
    in either revision. The primary and auxiliary source files are distinguished by
    their checksums.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/benzoate-activation-and-ligase-regulation-1220-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings, implementation scope and source-access limits.
  accessed_at: '2026-12-20T17:59:48.462827Z'
  support: supports
  snapshot_sha256: 93a62fe0e320f23b6e44e0da6919eca3d1e5254944a50e4f5f973ce5b1671e8c
  summary: Product identification, concentration-dependent loss of activity and the
    tagged AliA009 comparison support the three assignments with different physiological
    scope. The two inferred partial reactions recover the complete ligase equation.
    Both endpoints of the nine regulatory edges retain assay context.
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
- evidence_id: entry-reaction-diagram
  kind: primary_source
  reference: PMID:20345662
  locator: p. 875, Fig. 1A, benzoate arm, and p. 881, Fig. 7, BadA reaction.
  snapshot_sha256: 23bfa52cf52244a2352b709e1cd2213ea77d0ee84aef04b442034c112b2a4a50
  support: supports
  summary: The pathway diagram places the adenylate between benzoate and benzoyl-CoA.
    ATP supplies the activation step with diphosphate release. CoA enters the second
    step with AMP release. BadDEFG follows benzoyl-CoA production.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-product-tracer
  kind: primary_source
  reference: PMID:3350788
  locator: Results, p. 1711, soluble fraction and Product identification.
  snapshot_sha256: 02401116b10431ccf04dce5fcde78dc4c90c89ee87e52e53ba86a8e0a30baeb6
  support: supports
  summary: The labeled hydrophilic product coeluted with authentic benzoyl-CoA. After
    alkaline treatment the label coeluted with benzoic acid. Acetyl-CoA or succinyl-CoA
    in place of free CoA supported less than 5% as much conversion.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-badl-comparison
  kind: primary_source
  reference: PMID:20345662
  locator: p. 877, left column on reversible acetylation, paragraph preceding Table
    1.
  snapshot_sha256: 23bfa52cf52244a2352b709e1cd2213ea77d0ee84aef04b442034c112b2a4a50
  support: supports
  summary: The authors report no modification of BadA, HbaA or AliA by recombinant
    BadL in their assay. The underlying data are not shown. The observation limits
    interpretation of the independent badD transcription result.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-benzoate-identity
  kind: database
  reference: RHEA:10133
  locator: Rhea RDF, 10133 / substrates / 10132_L / contains / Participant_10132_compound_1366
    / compound / Compound_1366 / accession.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The substrates side of RHEA:10133 lists CHEBI:16150 with coefficient 1.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-overall-equation
  kind: database
  reference: RHEA:10133
  locator: Rhea RDF, http://rdf.rhea-db.org/10133, rh:equation, rh:substrates, rh:products,
    rh:isChemicallyBalanced and rh:status.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Rhea assigns the approved direction benzoate + ATP + CoA => benzoyl-CoA
    + AMP + diphosphate. The equation balances with the specified ionic forms.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-substrate-kinetics
  kind: primary_source
  reference: PMID:3350788
  locator: Abstract, p. 1709, and Table 3, p. 1712, substrate rows and footnotes.
    Compare the MED abstract for units.
  snapshot_sha256: 02401116b10431ccf04dce5fcde78dc4c90c89ee87e52e53ba86a8e0a30baeb6
  support: supports
  summary: The purified soluble ligase used benzoate, ATP and free reduced CoA with
    magnesium. Apparent Michaelis constants were 0.6–2, 2–3 and 90–120 µM, respectively.
    The table measures benzoyl-CoA formation.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-low-concentration
  kind: primary_source
  reference: PMID:7592432
  locator: p. 6548, Table 3, induced extracts, and p. 6549, interpretation. Compare
    the abstract for the low substrate unit.
  snapshot_sha256: d3ff5e5d26898cc0aa95b5adbbb62dc23db97cdf42c88a44564bbc98e40ebe2e
  support: supports
  summary: At 10 µM benzoate, activities for wild type, badA and badA hbaA were 41.3,
    1.7 and 0.4 nmol per minute per mg. At 1 mM they were 56.8, 33.3 and 34.8. The
    indexed text misrenders the low concentration unit. Residual activity implicates
    other ligases.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-atp-identity
  kind: database
  reference: RHEA:10133
  locator: Rhea RDF, 10133 / substrates / 10132_L / contains / Participant_10132_compound_6372
    / compound / Compound_6372 / accession.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The substrates side of RHEA:10133 lists CHEBI:30616 with coefficient 1.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-coupled-readout
  kind: primary_source
  reference: PMID:3350788
  locator: Results, p. 1711, Product identification, adenylate kinase omission and
    coupled readout.
  snapshot_sha256: 02401116b10431ccf04dce5fcde78dc4c90c89ee87e52e53ba86a8e0a30baeb6
  support: supports
  summary: The coupled reaction required adenylate kinase. Two NADH oxidations per
    benzoate support AMP formation indirectly and are consistent with diphosphate
    as coproduct. This experiment did not measure diphosphate independently.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-coa-identity
  kind: database
  reference: RHEA:10133
  locator: Rhea RDF, 10133 / substrates / 10132_L / contains / Participant_10132_compound_1264
    / compound / Compound_1264 / accession.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The substrates side of RHEA:10133 lists CHEBI:57287 with coefficient 1.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-product-identity
  kind: database
  reference: RHEA:10133
  locator: Rhea RDF, 10133 / products / 10132_R / contains / Participant_10132_compound_1419
    / compound / Compound_1419 / accession.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The products side of RHEA:10133 lists CHEBI:57369 with coefficient 1.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-amp-identity
  kind: database
  reference: RHEA:10133
  locator: Rhea RDF, 10133 / products / 10132_R / contains / Participant_10132_compound_2590
    / compound / Compound_2590 / accession.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The products side of RHEA:10133 lists CHEBI:456215 with coefficient 1.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-pat-bada
  kind: primary_source
  reference: PMID:20345662
  locator: p. 880, Table 3, first row, and p. 884, CoA synthetase activity assay.
  snapshot_sha256: 23bfa52cf52244a2352b709e1cd2213ea77d0ee84aef04b442034c112b2a4a50
  support: supports
  summary: BadA activity with benzoate was 8.1 with Pat plus CoA and 0.06 with Pat
    plus acetyl-CoA, in µmol AMP per minute per mg. The readout couples AMP production
    to NADH consumption.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-ppi-identity
  kind: database
  reference: RHEA:10133
  locator: Rhea RDF, 10133 / products / 10132_R / contains / Participant_10132_compound_2106
    / compound / Compound_2106 / accession.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The products side of RHEA:10133 lists CHEBI:33019 with coefficient 1.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-bada-genetics
  kind: primary_source
  reference: PMID:7592432
  locator: p. 6546, sequence accession and Table 1. See p. 6547, identification and
    sequence of badA.
  snapshot_sha256: d3ff5e5d26898cc0aa95b5adbbb62dc23db97cdf42c88a44564bbc98e40ebe2e
  support: supports
  summary: The authors identify CGA009 as the wild type and L42322 as the deposit.
    The cloned gene conferred benzoyl-CoA formation in an extract. The paper predicts
    521 residues and questions the earlier N-terminal assignment because of apparent
    blockage.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-bada-reference
  kind: database
  reference: UniProtKB:Q6NC13
  locator: UniProtKB JSON, primaryAccession, organism, genes, sequence and BX572595
    cross-reference.
  snapshot_sha256: e681cdee87aec7293a680fd02992e9a4ce8c1a87957a389feae77c5f71aaab0f
  support: supports
  summary: CGA009 RPA0661 encodes the 524-residue BadA reference. This unreviewed
    entry maps to CAE26105.1. Its residue 512 lies in the peptide observed in the
    2010 study. The ion series identifies a site, not all residues of the preparation.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-peptide-sites
  kind: primary_source
  reference: PMID:22416131
  locator: Table 1, RPA0651, RPA0661 and RPA0669 peptide rows, modified positions
    and technical replicate footnote.
  snapshot_sha256: 190e1d5aeac2859c63882b8fa86610363d4553a9e0d09456adf5572e335f3e69
  support: supports
  summary: The authors associate AliA, BadA and HbaA with RPA0651, RPA0661 and RPA0669,
    respectively. Peptide identifications place acetyl groups at residues 532, 512
    and 503. Technical replicate detections are not occupancy estimates.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-hbaa-specificity
  kind: primary_source
  reference: PMID:8300518
  locator: p. 637, Table 2, first two rows and footnote b, and Substrate specificity.
    See Table 3, p. 637, substrate constants and units.
  snapshot_sha256: b805e2343bae583d413c204390f75df9bba2fbdb44944d0add49ac9edec3dc30
  support: supports
  summary: Purified 4-hydroxybenzoate ligase gave relative rates of 180 on benzoate
    and 100 on 4-hydroxybenzoate. Both radioassay and coupled assay favored benzoate
    at the tested concentration. Apparent Michaelis constants were 400 and 120 µM,
    respectively.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-hbaa-requirements
  kind: primary_source
  reference: PMID:8300518
  locator: Abstract, p. 634. See Table 2 on p. 637 and Discussion on p. 638.
  snapshot_sha256: b805e2343bae583d413c204390f75df9bba2fbdb44944d0add49ac9edec3dc30
  support: supports
  summary: The authors identify MgATP, reduced CoA and a carboxylate including benzoate
    as requirements for optimal ligase activity. They describe MgATP-dependent thioesterification
    and AMP and diphosphate production.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-hbaa-strain
  kind: primary_source
  reference: PMID:8300518
  locator: p. 634, strain paragraph and abstract. See CGA009 template on p. 635, U02033
    on p. 636, and hbaA sequence analysis on p. 638.
  snapshot_sha256: b805e2343bae583d413c204390f75df9bba2fbdb44944d0add49ac9edec3dc30
  support: supports
  summary: Most experiments used CGA001. The authors identify its derivative CGA009
    as the source of the amplified gene and give U02033 and a 578-residue prediction.
    The biochemical measurements do not determine the full sequence of the native
    enzyme.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-hbaa-nondetection
  kind: primary_source
  reference: PMID:8300518
  locator: p. 637, Expression and growth conditions. Compare the later investigation
    in PMID:7592432.
  snapshot_sha256: b805e2343bae583d413c204390f75df9bba2fbdb44944d0add49ac9edec3dc30
  support: supports
  summary: The original study reports no detectable 4-hydroxybenzoate ligase activity
    or antigen after anaerobic growth on benzoate. This expression result is separate
    from substrate turnover by the purified enzyme.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-hbaa-reappraisal
  kind: primary_source
  reference: PMID:7592432
  locator: p. 6549, Discussion, reassessment of the 4-hydroxybenzoate ligase immunoblot.
    Compare PMID:8300518, p. 637.
  snapshot_sha256: d3ff5e5d26898cc0aa95b5adbbb62dc23db97cdf42c88a44564bbc98e40ebe2e
  support: supports
  summary: The later blot detected about one quarter as much 4-hydroxybenzoate ligase
    antigen in benzoate-grown cells as in 4-hydroxybenzoate-grown cells. The paper
    explicitly revisits the earlier non-detection.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-hbaa-kinetics
  kind: database
  reference: UniProtKB:Q53005
  locator: UniProtKB JSON, comments[0], comments[2].reaction and comments[3].kineticParameters.
    See comments[4] and references[0].
  snapshot_sha256: 7716b3b29ed0131668501ab95edf8df77346404e82870ea226430599a11366eb
  support: supports
  summary: The reviewed entry lists the benzoate reaction under RHEA:10132. It assigns
    homodimer status and an apparent benzoate Km of 400 µM from PMID:8300518. These
    annotations summarize the original experiment.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-hbaa-reference
  kind: database
  reference: UniProtKB:Q53005
  locator: UniProtKB JSON, primaryAccession, organism, genes, sequence and BX572595
    cross-reference.
  snapshot_sha256: 7716b3b29ed0131668501ab95edf8df77346404e82870ea226430599a11366eb
  support: supports
  summary: CGA009 RPA0669 encodes the 539-residue HbaA reference. The reviewed entry
    cross-references U02033 and BX572595. Its kinetic and subunit annotations cite
    the 1994 paper. The mass spectrometry peptide maps uniquely to the segment containing
    Lys503.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-alia-construct
  kind: primary_source
  reference: PMID:15686561
  locator: p. 1153, comparison of the purified ligases and Table 2 heading.
  snapshot_sha256: 27b033451883e01f1a0acabba395031e1c16a0e661d3bc88d1c8ca64c7070fda
  support: supports
  summary: AliA009 denotes the protein from the CGA009 gene, purified with an N-terminal
    histidine tag. The two strains occupy separate columns. The compared proteins
    each gave a single denaturing gel band.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-alia-kinetics
  kind: primary_source
  reference: PMID:15686561
  locator: p. 1153, Table 2, benzoate row, second column within each pair, and accompanying
    comparison of assay methods.
  snapshot_sha256: 27b033451883e01f1a0acabba395031e1c16a0e661d3bc88d1c8ca64c7070fda
  support: supports
  summary: His-tagged AliA009 had an apparent benzoate Km of 372 µM and a turnover
    number of 3 per second. The authors report comparable benzoate kinetics in isotopic
    and coupled assays. Cyclohexanecarboxylate was the better substrate.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-competition
  kind: primary_source
  reference: PMID:7592432
  locator: p. 6549, Table 4, double mutant row, and Contribution of chc-CoA ligase.
  snapshot_sha256: d3ff5e5d26898cc0aa95b5adbbb62dc23db97cdf42c88a44564bbc98e40ebe2e
  support: supports
  summary: In badA hbaA extracts, adding cyclohexanecarboxylate reduced benzoate activation
    from 17.7 to 1.5 nmol per minute per mg. The competition experiment implicated
    a third ligase. It did not identify the active protein in the extract.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-alia-reference
  kind: database
  reference: NCBIProtein:CAE26095.1
  locator: GenPept XML, GBSeq accession-version, definition, length, source strain
    and taxon, CDS locus_tag and coded_by.
  snapshot_sha256: a4cfa2dbaf3fb1628497d2380260e378fd5eebf8795d524fd7694327b2833352
  support: supports
  summary: CAE26095.1 is the 547-residue product of CGA009 RPA0651 on BX572595.1.
    The sequence is annotated as cyclohexanecarboxylate-CoA ligase. The site in Table
    1 of PMID:22416131 maps to Lys532. Benzoate turnover requires separate evidence.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-magnesium
  kind: database
  reference: CHEBI:18420
  locator: ChEBI 255, CHEBI:18420, preferred label and charge.
  snapshot_sha256: 2f821f891fa0c28edf5ecb43b7bf27d2088e5cf76c8179475d42897e53c1f1a1
  support: supports
  summary: The magnesium species is magnesium(2+). Its role with ATP is separate from
    the stoichiometry of the overall ligase reaction.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-feedback
  kind: primary_source
  reference: PMID:3350788
  locator: p. 1712, Product inhibition, and p. 1713, Fig. 3 and continuation of the
    results.
  snapshot_sha256: 02401116b10431ccf04dce5fcde78dc4c90c89ee87e52e53ba86a8e0a30baeb6
  support: supports
  summary: Addition of 0.1 mM benzoyl-CoA inhibited about 80% of the ligase activity.
    The initial rate was insensitive to small additions of AMP or diphosphate. The
    substrate comparisons did not support competition with benzoate or ATP for one
    site.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-pat-label
  kind: primary_source
  reference: PMID:20345662
  locator: p. 879, Figs. 4 and 5 and radiolabel comparison, continued on p. 880.
  snapshot_sha256: 23bfa52cf52244a2352b709e1cd2213ea77d0ee84aef04b442034c112b2a4a50
  support: supports
  summary: Label from acetyl-CoA transferred to BadA, HbaA and AliA in the presence
    of Pat. The respective site comparisons implicate Lys512, Lys503 and Lys532. The
    separate BadA mass spectrum locates the modification in cells.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-activity-loss
  kind: primary_source
  reference: PMID:22416131
  locator: Table 2, first three rows and footnote a. Compare Results on activity measurements
    with and without acetyl-CoA.
  snapshot_sha256: 190e1d5aeac2859c63882b8fa86610363d4553a9e0d09456adf5572e335f3e69
  support: supports
  summary: The Pat and KatA comparisons report 99% and 60% decreases for BadA with
    benzoate, 98% and 38% for HbaA with 4-hydroxybenzoate and 99% for AliA with cyclohexanecarboxylate
    in both series. The two enzyme columns have separate controls.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-pat-construct
  kind: primary_source
  reference: PMID:20345662
  locator: p. 877, Table 1, and p. 884, protein acetyltransferase purification.
  snapshot_sha256: 23bfa52cf52244a2352b709e1cd2213ea77d0ee84aef04b442034c112b2a4a50
  support: supports
  summary: Table 1 assigns Pat to rpa4240. The N-terminal His6 and maltose-binding
    protein fusion was removed before the second purification.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-pat-reference
  kind: database
  reference: NCBIProtein:CAE29681.1
  locator: GenPept XML, GBSeq accession-version, definition, length, source strain
    and taxon, CDS locus_tag and coded_by.
  snapshot_sha256: beae1eda18f120e722dfa5cb3f6db59481f8dd27b10a160307179e49d05c8b3e
  support: supports
  summary: CAE29681.1 is the 907-residue product of CGA009 RPA4240 on BX572606.1.
    The GCN5-related annotation alone does not identify a substrate. Table 1 in PMID:20345662
    names this protein Pat.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-bada-in-cells
  kind: primary_source
  reference: PMID:20345662
  locator: p. 878, Table 2, partially purified BadA. See Fig. 4 on p. 879 and BadA
    purification on p. 885.
  snapshot_sha256: 23bfa52cf52244a2352b709e1cd2213ea77d0ee84aef04b442034c112b2a4a50
  support: supports
  summary: The H10-BadA comparison used CGA009 backgrounds. Peptide mass spectrometry
    places acetylation at Lys512 in the double-deacetylase-deficient background. The
    activity rescue in Table 2 used heterologous CobB, not purified R. palustris SrtN.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-kata-construct
  kind: primary_source
  reference: PMID:22416131
  locator: Protein purification, RpKatA. See the Results subsection identifying rpa3031,
    and Fig. 1A.
  snapshot_sha256: 190e1d5aeac2859c63882b8fa86610363d4553a9e0d09456adf5572e335f3e69
  support: supports
  summary: The paper assigns KatA to rpa3031 and describes a 207-residue protein and
    an N-terminal His10 fusion. Purified KatA acetylated AliA in a comparison requiring
    AliA Lys532.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-comparison-scope
  kind: primary_source
  reference: PMID:22416131
  locator: Protein purification, cross-reference 15. See Table 2, unacetylated and
    acetylated columns.
  snapshot_sha256: 190e1d5aeac2859c63882b8fa86610363d4553a9e0d09456adf5572e335f3e69
  support: supports
  summary: The study refers purification of the three synthetases and Pat to the earlier
    work. Table 2 compares specific activities against a separate control for each
    acetyltransferase. It does not identify the exact termini of each synthetase in
    those measurements.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-kata-reference
  kind: database
  reference: NCBIProtein:CAE28472.1
  locator: GenPept XML, GBSeq accession-version, definition, length, source strain
    and taxon, CDS locus_tag and coded_by.
  snapshot_sha256: b86cb354da083a85929f8eef7b16e0f3e3be2d630b2e76c2a459afc16e67439c
  support: supports
  summary: CAE28472.1 is the 207-residue product of CGA009 RPA3031 on BX572602.1.
    The original GNAT family annotation is tentative. The 2012 paper identifies this
    207-residue product as KatA.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-recovery
  kind: primary_source
  reference: PMID:20345662
  locator: pp. 880–881, reactivation results and Fig. 6B, including the no-synthetase
    controls.
  snapshot_sha256: 23bfa52cf52244a2352b709e1cd2213ea77d0ee84aef04b442034c112b2a4a50
  support: supports
  summary: Following Pat-dependent acetylation, LdaA-enriched extracts restored BadA
    and AliA activities to the pre-acetylation levels. HbaA recovered about 65% of
    its initial activity.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-extract-control
  kind: primary_source
  reference: PMID:20345662
  locator: p. 877, Table 1. See pp. 880–881, LdaA results and Fig. 6, and pp. 884–885,
    assay descriptions.
  snapshot_sha256: 23bfa52cf52244a2352b709e1cd2213ea77d0ee84aef04b442034c112b2a4a50
  support: supports
  summary: The authors assign LdaA to rpa0954. Poor solubility limited purification.
    They compared LdaA-enriched lysate with the empty-vector control. The labeled
    acetyl signal declined on BadA and the activity assay monitored AMP production.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-ldaa-reference
  kind: database
  reference: NCBIProtein:CAE26398.1
  locator: GenPept XML, GBSeq accession-version, definition, length, source strain
    and taxon, CDS locus_tag and coded_by.
  snapshot_sha256: 2f005e33ed3d82671fa229ec9fc9b3d7ff3f59762ee455c2f7f8333f83ea5643
  support: supports
  summary: CAE26398.1 is the 309-residue product of CGA009 RPA0954 on BX572596.1.
    The original annotation lists several possible activities. Table 1 in PMID:20345662
    assigns this locus to LdaA.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-srt-scope
  kind: primary_source
  reference: PMID:20345662
  locator: pp. 878 and 880–881, Fig. 3A, final Results paragraph and proposed model
    in Fig. 7.
  snapshot_sha256: 23bfa52cf52244a2352b709e1cd2213ea77d0ee84aef04b442034c112b2a4a50
  support: supports
  summary: Either deacetylase gene supported recovery of growth in the double mutant.
    Purified SrtN and SrtN-enriched lysate failed to show the proposed direct BadA
    deacetylation. The growth phenotype does not identify the immediate SrtN substrate.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-other-substrates
  kind: primary_source
  reference: PMID:20345662
  locator: p. 880, Table 3, HbaA and AliA rows and activity footnote.
  snapshot_sha256: 23bfa52cf52244a2352b709e1cd2213ea77d0ee84aef04b442034c112b2a4a50
  support: supports
  summary: The HbaA assay used 4-hydroxybenzoate and the AliA assay used cyclohexanecarboxylate.
    Activities of 2.3 and 10.1 µmol AMP per minute per mg in the Pat plus CoA controls
    fell below detection after Pat plus acetyl-CoA.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-native-mass
  kind: primary_source
  reference: PMID:3350788
  locator: p. 1712, Physicochemical properties of the enzyme, preceding Table 2.
  snapshot_sha256: 02401116b10431ccf04dce5fcde78dc4c90c89ee87e52e53ba86a8e0a30baeb6
  support: supports
  summary: The native estimate of 58 kDa and denaturing estimate of 60 kDa support
    a monomer in the original preparation. A short amino-terminal read was reported.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-bada-termini
  kind: primary_source
  reference: PMID:20345662
  locator: pp. 883–885, descriptions of BadA production, untagged BadA, protein deacetylation
    assays and purification from R. palustris.
  snapshot_sha256: 23bfa52cf52244a2352b709e1cd2213ea77d0ee84aef04b442034c112b2a4a50
  support: supports
  summary: The authors describe N-terminal H10-BadA and a cleavable H6 preparation.
    The deacetylation assay specifies untagged BadA and the cellular comparison uses
    H10-BadA. Table 3 does not specify the tag state of each preparation.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-hbaa-state
  kind: primary_source
  reference: PMID:8300518
  locator: p. 636, native and subunit masses and N-terminal analysis, and p. 637,
    Table 3 and Fig. 2 discussion.
  snapshot_sha256: b805e2343bae583d413c204390f75df9bba2fbdb44944d0add49ac9edec3dc30
  support: supports
  summary: The investigators interpret the 117 kDa native protein with 61 kDa subunits
    as a homodimer. Its N terminus resisted sequencing.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-hbaa-alia-tags
  kind: primary_source
  reference: PMID:20345662
  locator: pp. 883–884, protein production and purification of the synthetases.
  snapshot_sha256: 23bfa52cf52244a2352b709e1cd2213ea77d0ee84aef04b442034c112b2a4a50
  support: supports
  summary: The HbaA and AliA constructs carry N-terminal decahistidine tags. The separate
    tag-removal description for the synthetases concerns BadA and Acs.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-adenylation
  kind: database
  reference: RHEA:69804
  locator: Rhea RDF, http://rdf.rhea-db.org/69804, rh:equation, rh:substrates, rh:products,
    rh:isChemicallyBalanced and rh:status.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Rhea assigns the approved direction benzoate + ATP + H(+) => benzoyl-AMP
    + diphosphate. The equation balances with the specified ionic forms.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-decomposition
  kind: database
  reference: RHEA:10133
  locator: Rhea 142 RDF, comment on 10133 and master 10132. Compare comments on masters
    69803 and 69807 and the directional mapping table.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Rhea divides the ligase reaction into 69803 and 69807. Their forward reactions
    69804 and 69808 sum to 10133. One benzoyl-AMP and one hydron cancel. The division
    specifies chemistry independently of organism and protein.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-benzoyl-amp
  kind: database
  reference: CHEBI:149705
  locator: ChEBI 255, CHEBI:149705, label, charge, formula and IAO:0000115 in the
    selected ontology rows.
  snapshot_sha256: 2f821f891fa0c28edf5ecb43b7bf27d2088e5cf76c8179475d42897e53c1f1a1
  support: supports
  summary: The benzoyl adenylate is benzoyl-AMP(1-), C17H17N5O8P. Both steps use the
    identical ionic form.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-family-steps
  kind: primary_source
  reference: PMID:15686561
  locator: p. 1153, right column, opening discussion of two partial reactions in CoA
    ligases.
  snapshot_sha256: 27b033451883e01f1a0acabba395031e1c16a0e661d3bc88d1c8ca64c7070fda
  support: supports
  summary: The authors describe the acyl adenylate as the product of ATP-dependent
    carboxylate activation and the substrate of CoA thioesterification with AMP release.
    This family-level account is distinct from the measured net activities.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-structure
  kind: database
  reference: DOI:10.2210/pdb4zjz/pdb
  locator: 4ZJZ mmCIF, _struct.title, _refine.ls_d_res_high, _chem_comp and _atom_site.
    OOB label asym IDs C and K, author chains A and B.
  snapshot_sha256: 719285295ca10a8628286eff2219ac5acda3ee4280ad8bc0561fd69ff3252ffe
  support: supports
  summary: The 1.70 Å model places a benzoyl-AMP beside each protein chain. Both OOB
    copies contain 31 non-hydrogen atoms. The component formula C17H18N5O8P differs
    by one hydrogen from the ChEBI monoanion. The model does not fix the solution
    protonation state.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-pdb-scope
  kind: database
  reference: DOI:10.2210/pdb4zjz/pdb
  locator: 4ZJZ mmCIF, _entity_src_gen, _entity_poly, _struct_ref and _struct_ref_seq_dif.
    Compare the canonical polymer sequence with UniProtKB:Q6NC13.
  snapshot_sha256: 719285295ca10a8628286eff2219ac5acda3ee4280ad8bc0561fd69ff3252ffe
  support: supports
  summary: The source is R. palustris. The deposited file references Q93TK0 and lists
    conflicts. The 524-residue polymer differs from Q6NC13 at six positions. The structure
    supports binding by a species enzyme without establishing an exact CGA009 sequence
    match.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-thioester
  kind: database
  reference: RHEA:69808
  locator: Rhea RDF, http://rdf.rhea-db.org/69808, rh:equation, rh:substrates, rh:products,
    rh:isChemicallyBalanced and rh:status.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Rhea assigns the approved direction benzoyl-AMP + CoA => benzoyl-CoA +
    AMP + H(+). The equation balances with the specified ionic forms.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-med-3350788
  kind: primary_source
  reference: https://europepmc.org/article/MED/3350788
  locator: Europe PMC, MED 3350788, resultList.result[0], PMID, DOI and abstractText.
  snapshot_sha256: c96a2bd9fd1526f6ac7994805be437a569f0f84625d4fe02d1d8f627918c9f2b
  support: context_only
  summary: The MED abstract confirms the micromolar units for the three apparent Michaelis
    constants in Table 3. Its benzoate range is 0.6 to 2 µM.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-med-7592432
  kind: primary_source
  reference: https://europepmc.org/article/MED/7592432
  locator: Europe PMC, MED 7592432, resultList.result[0], PMID, DOI and abstractText.
  snapshot_sha256: 0bfc939795afd831bb366b24c9608d93df69af8dd4f4c8a30fbacc865fdcdbb4
  support: context_only
  summary: The abstract gives 10 µM as the low substrate concentration for the extract
    comparison. This resolves the ambiguous character in the indexed table.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-med-8300518
  kind: primary_source
  reference: https://europepmc.org/article/MED/8300518
  locator: Europe PMC, MED 8300518, resultList.result[0], PMID, DOI and abstractText.
  snapshot_sha256: 216316f05729ed18fa2c52c65068886ade7691bc83eac91accdf21b6d1eecbf0
  support: context_only
  summary: MgATP, reduced CoA and several carboxylates including benzoate appear in
    the abstract. Table 2 distinguishes rates on benzoate and 4-hydroxybenzoate.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-med-15686561
  kind: primary_source
  reference: https://europepmc.org/article/MED/15686561
  locator: Europe PMC, MED 15686561, resultList.result[0], PMID, DOI and abstractText.
  snapshot_sha256: 3adff5f33daae1859c7079e9417c561a96f12bee46abf76df6818556b4374e3e
  support: context_only
  summary: The abstract identifies the comparative ligase study. Only the CGA009 columns
    for unmodified AliA009 in the article supply the benzoate kinetic values.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-med-20345662
  kind: primary_source
  reference: https://europepmc.org/article/MED/20345662
  locator: Europe PMC, MED 20345662, resultList.result[0], PMID, DOI and abstractText.
  snapshot_sha256: 5acd61d7eabb831b4923f61acd954a2e361bcb3ba3b37ed6b59f4e66a6dfb7f4
  support: context_only
  summary: The abstract connects LdaA with ligase reactivation. Figure 6 and the accompanying
    text specify the use of lysates and distinguish the extent of activity recovery.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-med-22416131
  kind: primary_source
  reference: https://europepmc.org/article/MED/22416131
  locator: Europe PMC, MED 22416131, resultList.result[0], PMID, DOI and abstractText.
  snapshot_sha256: 67db9788be8b1d7640ced1e7617e71835e9f4619afcd920d68347848271ab57e
  support: context_only
  summary: The abstract identifies Pat and KatA as regulators. The individual rates,
    controls and substrates come from the full Table 2.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-bada-archive
  kind: database
  reference: https://www.ncbi.nlm.nih.gov/nuccore/L42322.1
  locator: L42322.1, CGA009 badA CDS and translation AAA92151.1. Compare Table 1 of
    PMID:22416131 and UniProtKB:Q6NC13.
  snapshot_sha256: fd87ddcc3fcdb8a4ed909c629dc13096f1eba2c5bf83a0debffa7c38f9db92f5
  support: supports
  summary: The 521-residue deposit agrees with the historical prediction. The later
    acetylated peptide maps once, at Lys509 in this translation and Lys512 in Q6NC13.
    The full sequences differ. The graph follows the later paper for site numbering.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-hbaa-archive
  kind: database
  reference: https://www.ncbi.nlm.nih.gov/nuccore/U02033.1
  locator: U02033.1 dated 3 March 1995, CGA009 hbaA CDS 113..1732 and translation
    AAA62604.1. Compare PMID:8300518, p. 638, and UniProtKB:Q53005.
  snapshot_sha256: a982a6cad24e4fecadd926d616811cd67b19965d0d81b152b029f4552e0f826e
  support: supports
  summary: The paper predicts 578 residues. The deposited 539-residue translation
    agrees exactly with Q53005, including the site at Lys503. This agreement does
    not identify every residue of the earlier biochemical preparation.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-pdb-reference
  kind: database
  reference: https://www.uniprot.org/uniprotkb/Q93TK0/entry
  locator: UniProtKB JSON, primaryAccession, organism and sequence. Compare 4ZJZ _struct_ref_seq,
    _struct_ref_seq_dif and _entity_poly.
  snapshot_sha256: c6d8eeeaf0bd57c5092d6fde76fe0c2095f821c578ea2482dd8cee3dc23a548f
  support: supports
  summary: The file aligns polymer positions 2 to 524 against the 523-residue species
    reference. All three differences in that span match the conflicts annotated for
    each chain. This comparison is separate from the six differences against CGA009
    BadA.
  accessed_at: '2026-12-20T17:59:48.462827Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: BadA, HbaA and AliA can supply benzoyl-CoA upstream of the nine source
    reactions. The regulatory measurements distinguish three assay substrates. The
    individual lower C7 catalysts remain unresolved.
  target_ids:
  - MetaCyc:P321-PWY
  evidence_ids:
  - native
  - entry-reaction-diagram
  - entry-product-tracer
  - entry-badl-comparison
  - entry-benzoate-identity
  - entry-overall-equation
  - entry-substrate-kinetics
  - entry-low-concentration
  - entry-atp-identity
  - entry-coupled-readout
  - entry-coa-identity
  - entry-product-identity
  - entry-amp-identity
  - entry-pat-bada
  - entry-ppi-identity
  - entry-bada-genetics
  - entry-bada-reference
  - entry-peptide-sites
  - entry-hbaa-specificity
  - entry-hbaa-requirements
  - entry-hbaa-strain
  - entry-hbaa-nondetection
  - entry-hbaa-reappraisal
  - entry-hbaa-kinetics
  - entry-hbaa-reference
  - entry-alia-construct
  - entry-alia-kinetics
  - entry-competition
  - entry-alia-reference
  - entry-magnesium
  - entry-feedback
  - entry-pat-label
  - entry-activity-loss
  - entry-pat-construct
  - entry-pat-reference
  - entry-bada-in-cells
  - entry-kata-construct
  - entry-comparison-scope
  - entry-kata-reference
  - entry-recovery
  - entry-extract-control
  - entry-ldaa-reference
  - entry-srt-scope
  - entry-other-substrates
  - entry-native-mass
  - entry-bada-termini
  - entry-hbaa-state
  - entry-hbaa-alia-tags
  - entry-adenylation
  - entry-decomposition
  - entry-benzoyl-amp
  - entry-family-steps
  - entry-structure
  - entry-pdb-scope
  - entry-thioester
  - entry-med-3350788
  - entry-med-7592432
  - entry-med-8300518
  - entry-med-15686561
  - entry-med-20345662
  - entry-med-22416131
  - entry-bada-archive
  - entry-hbaa-archive
  - entry-pdb-reference
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Product identification, concentration-dependent loss of activity and the
    tagged AliA009 comparison support the three assignments with different physiological
    scope. The two inferred partial reactions recover the complete ligase equation.
    Both endpoints of the nine regulatory edges retain assay context. The published
    HbaA prediction differs from the GenBank translation, which matches the reviewed
    reference. Historical and current BadA numbering differ. The 4ZJZ polymer differs
    from the CGA009 sequence at six positions. The substrate and assay controls limit
    interpretation of transferase activity and apparent reactivation.
  target_ids:
  - MetaCyc:P321-PWY
  evidence_ids:
  - native
  - entry-reaction-diagram
  - entry-product-tracer
  - entry-badl-comparison
  - entry-benzoate-identity
  - entry-overall-equation
  - entry-substrate-kinetics
  - entry-low-concentration
  - entry-atp-identity
  - entry-coupled-readout
  - entry-coa-identity
  - entry-product-identity
  - entry-amp-identity
  - entry-pat-bada
  - entry-ppi-identity
  - entry-bada-genetics
  - entry-bada-reference
  - entry-peptide-sites
  - entry-hbaa-specificity
  - entry-hbaa-requirements
  - entry-hbaa-strain
  - entry-hbaa-nondetection
  - entry-hbaa-reappraisal
  - entry-hbaa-kinetics
  - entry-hbaa-reference
  - entry-alia-construct
  - entry-alia-kinetics
  - entry-competition
  - entry-alia-reference
  - entry-magnesium
  - entry-feedback
  - entry-pat-label
  - entry-activity-loss
  - entry-pat-construct
  - entry-pat-reference
  - entry-bada-in-cells
  - entry-kata-construct
  - entry-comparison-scope
  - entry-kata-reference
  - entry-recovery
  - entry-extract-control
  - entry-ldaa-reference
  - entry-srt-scope
  - entry-other-substrates
  - entry-native-mass
  - entry-bada-termini
  - entry-hbaa-state
  - entry-hbaa-alia-tags
  - entry-adenylation
  - entry-decomposition
  - entry-benzoyl-amp
  - entry-family-steps
  - entry-structure
  - entry-pdb-scope
  - entry-thioester
  - entry-med-3350788
  - entry-med-7592432
  - entry-med-8300518
  - entry-med-15686561
  - entry-med-20345662
  - entry-med-22416131
  - entry-bada-archive
  - entry-hbaa-archive
  - entry-pdb-reference
- assessment_id: remaining-gaps
  area: completeness
  topic: Reassessment of previous findings and remaining evidence gaps
  outcome: concern
  summary: Retain the major lower-catalyst finding with its existing direct evidence.
    Upstream ligation and its regulation do not establish the activities of PimC,
    PimD, PimF or PimB or identify the native electron acceptor.
  target_ids:
  - MetaCyc:P321-PWY
  evidence_ids:
  - native
  - entry-reaction-diagram
  - entry-product-tracer
  - entry-badl-comparison
  - entry-benzoate-identity
  - entry-overall-equation
  - entry-substrate-kinetics
  - entry-low-concentration
  - entry-atp-identity
  - entry-coupled-readout
  - entry-coa-identity
  - entry-product-identity
  - entry-amp-identity
  - entry-pat-bada
  - entry-ppi-identity
  - entry-bada-genetics
  - entry-bada-reference
  - entry-peptide-sites
  - entry-hbaa-specificity
  - entry-hbaa-requirements
  - entry-hbaa-strain
  - entry-hbaa-nondetection
  - entry-hbaa-reappraisal
  - entry-hbaa-kinetics
  - entry-hbaa-reference
  - entry-alia-construct
  - entry-alia-kinetics
  - entry-competition
  - entry-alia-reference
  - entry-magnesium
  - entry-feedback
  - entry-pat-label
  - entry-activity-loss
  - entry-pat-construct
  - entry-pat-reference
  - entry-bada-in-cells
  - entry-kata-construct
  - entry-comparison-scope
  - entry-kata-reference
  - entry-recovery
  - entry-extract-control
  - entry-ldaa-reference
  - entry-srt-scope
  - entry-other-substrates
  - entry-native-mass
  - entry-bada-termini
  - entry-hbaa-state
  - entry-hbaa-alia-tags
  - entry-adenylation
  - entry-decomposition
  - entry-benzoyl-amp
  - entry-family-steps
  - entry-structure
  - entry-pdb-scope
  - entry-thioester
  - entry-med-3350788
  - entry-med-7592432
  - entry-med-8300518
  - entry-med-15686561
  - entry-med-20345662
  - entry-med-22416131
  - entry-bada-archive
  - entry-hbaa-archive
  - entry-pdb-reference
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
  - repository: CultureBotAI/PathwayMech
    review_id: 20261220T031259Z-rpal-pima-entry-and-linear-oxidation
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
- The 1988, 1994 and 1995 papers were checked in selected indexed text. Character
  recognition distorts units in some lines. The MED abstracts corroborate the low
  concentrations. The early amino terminus and coding predictions require separate
  treatment from the later peptide numbering.
- Structure 4ZJZ supports a bound intermediate at species scope. Its deposited protein
  is not identical to Q6NC13. The structure does not establish free release or exact
  solution protonation. Both partial equations are inferred.
- The 2010 and 2005 tables were checked in the published PDFs. Columns interleave
  in the 2012 transcript, although the site and activity rows are identifiable. Detection
  of an acetyl group in cells cannot identify the responsible transferase. The LdaA
  preparation was a lysate. The recovery figure does not independently specify the
  substrate for each enzyme.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261220T031259Z-rpal-pima-entry-and-linear-oxidation
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The three benzoate activities have different experimental support. The BadA structure
  constrains the interpretation of the intermediate, with protein sequence differences
  retained. Pat and KatA measurements used different ligase substrates. The recovery
  experiments involved an enriched lysate. The evidence for these upstream reactions
  leaves the downstream catalyst finding unchanged.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
