# Scientific successor review of benzoyl-CoA degradation II (anaerobic)

- Review: 20261220T175948Z-k172-benzoate-activation
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-20T17:59:42.671277Z
- Finished UTC: 2026-12-20T17:59:48.462827Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

K172 BclA supplies benzoyl-CoA before the first ring reduction. Separate ATP requirements belong to the ligase and reductase. The linear C7 catalysts remain unresolved.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base cb0102213eacc450b70309da4a11f3105de9d87d.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:CENTBENZCOA-PWY | data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml | maintained | benzoyl-CoA degradation II (anaerobic) |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:CENTBENZCOA-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:CENTBENZCOA-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/benzoate-activation-and-ligase-regulation-1220/kgx | passed | True | MetaCyc:CENTBENZCOA-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:CENTBENZCOA-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:CENTBENZCOA-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:CENTBENZCOA-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:CENTBENZCOA-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:CENTBENZCOA-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:CENTBENZCOA-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:CENTBENZCOA-PWY | 8448 passed, 3 skipped, 22 warnings in 8545.34s (2:22:25) |
| git diff --check | passed | True | MetaCyc:CENTBENZCOA-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:CENTBENZCOA-PWY.

K172 BclA supplies benzoyl-CoA before the first ring reduction. Separate ATP requirements belong to the ligase and reductase. The linear C7 catalysts remain unresolved.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:CENTBENZCOA-PWY.

The native ligase, deposited bclA translation and tracer experiment support activation and its order relative to ring reduction. Two inferred partial reactions reproduce the net equation and preserve the intermediate within the detailed graph. The activity and protein identifier agree with EC 6.2.1.25 despite the deposited EC qualifier. The draft preserves the disagreement between Results and Table 5. The indexed SaHcd1 thesis abstract describes a preliminary structure without demonstrating catalysis.

### Reassessment of previous findings and remaining evidence gaps

completeness: concern. Targets: MetaCyc:CENTBENZCOA-PWY.

Retain the open major finding. K172 benzoate activation does not assign oxidation of the linear hydroxy thioester or subsequent thiolysis. The SB structural report leaves enzyme activity unverified. The existing evidence in CIB is unchanged.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:CENTBENZCOA-PWY.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### lower-catalyst-gap: Lower catalysts remain unresolved in K172 and predicted in SB and CIB

major / open / confirmed; issue key: centbenzcoa-20261212-lower-catalysts.

K172 extracts and the Had and Oah preparations converge on the linear hydroxy thioester. The native enzyme assignments do not extend to the next oxidation or thiolysis. SB extract measurements on acetoacetyl-CoA and unhydroxylated pimeloyl-CoA do not test the proposed seven-carbon substrates of Hcd, SaHcd1, Act1 and Act2. Structure 7SUB lacks a modeled nucleotide or substrate. In CIB, loss of aabC delayed growth, and aabD transcripts were detected on benzoate. These observations cannot establish either activity or exclude compensation by the second cluster.

## Recommended Actions And Acceptance Checks

### resolve-lower-catalysts

Seek substrate-specific evidence for oxidation of the linear hydroxy thioester and thiolysis of its oxo product in K172, SB and CIB separately. Distinguish the two SB candidate pairs from enzymes acting on acetoacetyl-CoA. Check coenzyme identity and the CIB second-cluster discrepancy. Keep identification of the cyclic intermediate separate from the net Oah reaction.

- Verify enzyme identity, taxon or strain, construct, reaction substrates/products and direct biochemical or genetic evidence.
- Preserve prediction versus measurement and cross-species distinctions; save supported changes through native history with a successor scientific review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 110 top-level edges and 136 references. The native ligase, deposited bclA translation and tracer experiment support activation and its order relative to ring reduction. Two inferred partial reactions reproduce the net equation and preserve the intermediate within the detailed graph. |
| predecessor | reviews/structured/20261220T031259Z-thauera-oah-net-reaction-and-sb-oxidation/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Retain the open major finding. K172 benzoate activation does not assign oxidation of the linear hydroxy thioester or subsequent thiolysis. The SB structural report leaves enzyme activity unverified. The existing evidence in CIB is unchanged. |
| projection | Final generated record page and KGX export for MetaCyc:CENTBENZCOA-PWY; .temp/causal-graphs-2026-12-10/benzoate-activation-and-ligase-regulation-1220/final-projection-reading.json and .temp/causal-graphs-2026-12-10/benzoate-activation-and-ligase-regulation-1220/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients, endpoint qualifiers and two inferred steps of benzoate activation match the updated record. The record has no source mappings in either revision. The primary and auxiliary source files are distinguished by their checksums. |
| source-bindings | research/causal_graphs/2026-12-10/benzoate-activation-and-ligase-regulation-1220-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | The native ligase, deposited bclA translation and tracer experiment support activation and its order relative to ring reduction. Two inferred partial reactions reproduce the net equation and preserve the intermediate within the detailed graph. |
| sb-route | DOI:10.1111/1462-2920.14601; OSTI combined PDF pp. 7–9, lines 138–166 and 178–184, and p. 35, Figure 1. Discussion p. 15, lines 328–332. | supports | The SB diagram places the BamQ product before net BamA ring opening. Two oxidoreductases and two thiolases appear beside the lower seven-carbon reactions and again in four-carbon metabolism. The authors distinguish the proposed reverse direction from the forward chemistry. |
| sb-abundance | DOI:10.1111/1462-2920.14601; Table S1, combined PDF pp. 51–54. Benz Cocult column, rows SYN_RS09145, SYN_RS14115, SYN_RS14110 and SYN_RS12490 and footnotes a–c. | supports | The respective peptide shares were 0.536, 1.514, 1.103 and 0.969 percent. The table links new and old locus tags. Neither peptide shares nor co-detection identify the substrate used by each protein. |
| sahcd1-structure | PMID:37227375; Abstract, opening paragraph of the Introduction, Section 2.1, Figure 3c and Section 4, Conclusion. | supports | Dinh et al. identify SaHcd1 as SYN_RS14115. The authors propose NAD+ or NADP+ for seven-carbon oxidation. Their structure supports an oxidoreductase fold. Functional confirmation remains open. |
| sb-proteins | UniProtKB:Q2LXS6; UniProtKB 2026_04 search JSON, results[0–3], primaryAccession, organism, genes[0].orfNames, submitted names and RefSeq cross-references. | supports | The four SB entries map SYN_01681, SYN_01310, SYN_01680 and SYN_02642 to Q2LXR7, Q2LUN4, Q2LXS6 and Q2LWQ5 respectively. The unreviewed entries support identity. Their submitted names do not establish substrate specificity. |
| sb-refseq | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&amp;id=NC_007759.1&amp;rettype=gff3&amp;retmode=text; NC_007759.1 GFF3, species line, gene and child CDS rows for SYN_RS09145, SYN_RS14115, SYN_RS14110 and SYN_RS12490. | supports | Each gene carries the corresponding old tag from Table S1. Each child protein accession agrees with the UniProt RefSeq cross-reference in taxon 56780. |
| sahcd1-deposition | https://files.rcsb.org/download/7SUB.cif; 7SUB mmCIF, entity source, structure reference sequence differences, entity table and diffraction resolution. | supports | The 1.78 Å deposition links SYN_01680 to Q2LXS6. The deposited chain has tag residues. Glycerol and water are present alongside the protein. The deposit does not show binding of a nicotinamide cofactor or a seven-carbon CoA substrate. |
| lower-oxidation | MetaCyc:1.1.1.259-RXN; MetaCyc 27.0 XML Reaction, left, right, orphan and reaction-direction. | supports | This reversible NAD-dependent reaction remains YES-PUTATIVE without a listed enzyme. Only the NAD+ alternative is represented by this particular equation. |
| k172-nmr-timecourse | PMID:8436125; Koch et al., Eur. J. Biochem. 211, pp. 649–650, K172 identity and extract; pp. 654–655, Table 1 and compound 7 configuration; pp. 656–657 and p. 659, Fig. 7A filled circles. | supports | Benzoate-grown K172 extracts yielded 3-hydroxypimelyl-CoA labeled at C2–C7. Compound 7 appeared after one minute in the radiotracer series. The authors explicitly left its absolute configuration unresolved. |
| k172-onward-hypothesis | PMID:8436125; Koch et al., p. 660, Fig. 8, compounds 7 and 12 and caption; p. 659 discussion adjacent to Fig. 7. | supports | The authors identify the route from measured compound 7 to glutaryl-CoA (12) as hypothetical. Their comparator glutaryl-CoA dehydrogenase study starts downstream of both targeted reactions. |
| cib-reduction | PMID:15317781; Fig. 2A–B and Results on p. 5767. | supports | The CIB extract consumed labeled benzoyl-CoA. Omission of extract and omission of hydrolysis gave distinct controls. Spot 2 migrated with the diene acid from a Thauera preparation. HPLC comigration was reported without a trace. This supports a tentative diene assignment. |
| cib-operon | PMID:15317781; Fig. 3B–C, Table 3 and transcriptional organization on p. 5772. | supports | The tested transcript junctions and the bzdR to bzdN boundary support separate regulatory and catabolic transcripts. The candidate reductase genes lead the PN-controlled operon. Sequence comparison and extract activity provide different levels of support. |
| cib-transcripts | PMID:22303008; PMC3322966, Figs. 8–9 and Results on cross-regulation. | supports | The native bzdN and boxD readouts distinguish two promoters. Native CIB regulator disruptions, shifts with tagged proteins and heterologous reporter assays support repression of PN. The aerobic box promoter ligand result cannot establish BoxR ligand action at PN. |
| cib-pn-reporter | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/cf6b/3322966/41a3f384d8d2/zbc0151202180008.jpg; PMC3322966, Fig. 8A, C and D. Original image verified against the retained compressed media. | supports | BoxR and BzdR extracts shifted PN. In the separate PN reporter assay either regulator reduced signal from roughly 130 to below 10 Miller units. Panel A shows lanes 1–5 and c. The caption describes lanes 2–6 for the titration, so no lane-specific concentrations are assigned. |
| cib-pn-native | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/cf6b/3322966/d5727c3ca389/zbc0151202180009.jpg; PMC3322966, Fig. 9, striped PN bars for the four CIB genotypes. | supports | On alanine the bzdR disruption had the larger single effect. The double mutant reached a PN signal similar to the induced parent. Filled PD bars refer to the other route. |
| cib-proteins | NCBIProtein:AAQ08805.1; Nine-record GenPept XML, entries 7 and 8, source, accession-version and CDS fields. | supports | CIB CCD33120.1 and AAQ08805.1 identify BoxR and BzdR respectively. The source taxon and original CDS records distinguish the two regulators. The XML digest covers both proteins. |
| bzdr-effector | PMID:20826820; Figs. 4–7, pp. 35700–35702. | supports | His6-BzdR bound PN and showed ligand-dependent fluorescence quenching. The single-site fit gave 157 ± 58 µM. In a separate assay with E. coli polymerase and Fnr*, benzoyl-CoA restored the PN transcript suppressed by the intact tagged repressor. |
| bzdr-linker | PMID:20826820; Fig. 7, lanes 7–10, Figs. 9–10 and accompanying Results on pp. 35702–35704. | supports | The tagged linker deletion retained protection of the promoter and ligand binding, with an apparent dissociation constant of 107 ± 15 µM. Benzoyl-CoA failed to relieve repression in that variant. |
| cib-branch | PMID:35768954; Fig. 7A–B, p. 4999. | supports | Benzoate joins the model at 3-hydroxypimelyl-CoA, downstream of the AabA and AabB arrows. The authors propose AabC for NAD-dependent oxidation and AabD for CoA-dependent cleavage to glutaryl-CoA and acetyl-CoA. The figure gives no absolute configuration at C3. |
| cib-growth | PMID:35768954; Table 1, p. 4990, Fig. 8B, legend and discussion, p. 5000. | supports | On benzoate, growth of the AzCIB_1938 mutant lagged behind the parent but continued. Panel A tested cyclohexane carboxylate. The difference supports a role for the locus and leaves the catalytic specificity of the individual proteins open. |
| cib-gels | DOI:10.1111/1462-2920.16093; Supplementary Fig. S5A–C, EMI-24-4987-s002.pdf, Bz, CHC and Pim labels. | supports | The aabD band is visible on benzoate and cyclohexane carboxylate. In panel C the mutant has a stronger band labeled AzCIB_2912. This is expression evidence. It cannot demonstrate compensating enzyme activity. |
| cib-aab-identities | NCBIProtein:AKU11833.1; Two-record GenPept XML, entries 1–2. Check both CDS locus_tag and coded_by fields and the protein annotations. | supports | AzCIB_1938 encodes AKU11833.1 and AzCIB_1937 encodes AKU11832.1. The submitted names refer to 3-hydroxybutyryl-CoA dehydrogenase and acetyl-CoA acetyltransferase. Neither name specifies turnover of a seven-carbon substrate. |
| cib-cds | https://www.ncbi.nlm.nih.gov/sviewer/viewer.fcgi?id=CP011072.1&amp;db=nuccore&amp;report=gff3&amp;retmode=text; GenBank CP011072.1 GFF3, CDS lines 3949, 3951, 5932 and 5938. | supports | The genomic coordinates match both Aab protein records. The article calls AzCIB_2912 an aabC paralogue. Its annotation describes an acyl-CoA dehydrogenase domain, while AzCIB_2915 shares the product description of AzCIB_1938. The graph preserves the printed gel label without choosing a compensating enzyme. |
| linear-oxidation-class | EC:1.1.1.259; EC 1.1.1.259, Reaction and References, item 1. | supports | The formal oxidation uses NAD+ and yields the 3-oxo thioester, NADH and a proton. The cited work is the 1997 Harwood and Gibson review (PMID:8990279). |
| linear-oxidation-reference | RHEA:11169; Rhea 142 RDF, rh:11169, rh:equation, rh:substrates and rh:products. Master reaction rh:11168. / Rhea 142 RDF, rh:11169, rh:substrates, rh:11168_L, rh:contains1 at rh:Participant_11168_compound_3214. See rh:Compound_3214, rh:accession. / Rhea 142 RDF, rh:11169, rh:products, rh:11168_R, rh:contains1 at rh:Participant_11168_compound_2648. See rh:Compound_2648, rh:accession. | supports | The approved equation consumes 3-hydroxypimeloyl-CoA and forms 3-oxopimeloyl-CoA. The directional reaction cites PMID:8990279, also cited by EC 1.1.1.259. These descriptions share a literature source. In Rhea 11169, 3-hydroxy-6-carboxyhexanoyl-CoA (CHEBI:57343) is a substrate with coefficient 1. In Rhea 11169, 3-oxo-6-carboxyhexanoyl-CoA (CHEBI:57350) is a product with coefficient 1. |
| lower-route-proposals | PMID:19258534; PMC2650882, Figure 3 legend, HTML (//p)[49]. | context_only | The review distinguishes the pimeloyl-CoA entry in R. palustris from entry as the 3-hydroxy thioester in other bacteria. Both lead to a proposed C7 beta-oxidation sequence toward glutaryl-CoA. |
| bcr-chains-and-peptides | PMID:9746358; pp. 150–151, Table 1, Figure 2 and Four genes of benzoyl-CoA reductase. / p. 151, Ferredoxin gene and Four genes of benzoyl-CoA reductase. / p. 150, Table 1, BcrA N terminus, and Figure 2. / p. 150, Table 1, BcrB N terminus, and Figure 2. / p. 150, Table 1, BcrC N terminus, and Figure 2. / p. 150, Table 1, BcrC fragments 1 and 2. / p. 150, Table 1, BcrD N terminus, and Figure 2. / p. 150, Table 1, Dch row and caption. See also p. 152, Dienoyl-CoA hydratase. / p. 150, Table 1, Had, measured and gene-derived rows. / p. 150, Table 1, Oah, and Figure 2. | supports | Four distinct chains, one each of A, B, C and D, constitute the purified Thauera reductase. The corresponding genes follow dch in the order bcrC, bcrB, bcrA and bcrD. The electron donor Fdx is a separate gene product. Iron and acid-labile sulfur reported for the isolated reductase refer to the enzyme itself. These quantities do not count donor molecules. The BcrA N terminus agrees with residues 1–17 of O87876 at all 14 assigned positions. The 3 positions printed as X remain unspecified. The BcrB N terminus agrees with residues 2–16 of O87875 at all 14 assigned positions. The 1 positions printed as X remain unspecified. The BcrC N terminus agrees with residues 2–18 of O87874 at all 16 assigned positions. The 1 positions printed as X remain unspecified. The two internal peptides agree exactly with residues 218–229 and 119–130 of O87874, respectively. Their order in the table differs from their order in the sequence. The BcrD N terminus agrees with residues 2–14 of O87877 at all 13 assigned positions. Every position of the reported peptide was assigned. The 20 assigned positions of the Dch N terminus match residues 2–21 of O87873. This table uses the Laempe hydratase sequence, so the two papers do not provide independent peptide determinations. The nine measured residues align after the initial methionine of the original translation. They match positions 15–23 in the longer O87871 sequence. The peptide alone cannot establish the full historical construct. All eight published N-terminal positions match the start of O87872. The gene map places oah between had and dch. |
| bcr-a-reference | UniProtKB:O87876; #/genes/0, #/uniProtKBCrossReferences/0, #/sequence | supports | O87876 assigns bcrA to the 438-residue BcrA chain and links AJ224959 to CAA12249.1. Both nucleotide releases yield that protein sequence. |
| bcr-b-reference | UniProtKB:O87875; #/genes/0, #/uniProtKBCrossReferences/0, #/sequence | supports | O87875 assigns bcrB to the 432-residue BcrB chain and links AJ224959 to CAA12248.1. Both nucleotide releases yield that protein sequence. |
| bcr-c-reference | UniProtKB:O87874; #/genes/0, #/uniProtKBCrossReferences/0, #/sequence | supports | O87874 assigns bcrC to the 386-residue BcrC chain and links AJ224959 to CAA12247.1. Both nucleotide releases yield that protein sequence. |
| bcr-d-reference | UniProtKB:O87877; #/genes/0, #/uniProtKBCrossReferences/0, #/sequence | supports | O87877 assigns bcrD to the 282-residue BcrD chain and links AJ224959 to CAA12250.1. Both nucleotide releases yield that protein sequence. |
| bcr-a-cds-label | NCBIProtein:CAA12249.1; CAA12249.1, DEFINITION, CDS gene, coded_by, UniProtKB cross-reference and ORIGIN. | supports | The 438-residue A product at AJ224959.2:8839–10155 matches O87876 throughout. Its gene qualifier says bcrB even though its definition identifies the A chain. |
| bcr-b-cds-label | NCBIProtein:CAA12248.1; CAA12248.1, DEFINITION, CDS gene, coded_by, UniProtKB cross-reference and ORIGIN. | supports | The neighboring B product at AJ224959.2:7530–8828 also carries the gene qualifier bcrB. Its 432 residues match O87875. This entry and CAA12249.1 describe separate chains. |
| thauera-first-deposit | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&amp;id=AJ224959.1&amp;rettype=gb&amp;retmode=text; GenBank AJ224959.1, CDS entries CAA12244.1–CAA12250.1, gene and translation fields. | supports | The original order is orf1, orf2, dch, bcrC, bcrB, bcrA and bcrD. The A and B products have different gene qualifiers. The original orf1 product is 355 residues long. |
| thauera-revised-deposit | https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&amp;id=AJ224959.2&amp;rettype=gb&amp;retmode=text; GenBank AJ224959.2, CDS entries CAA12244.2 through CAA12250.1, gene, product and translation. | supports | The updated entry labels the former orf1 as had and extends its translation by 13 residues. The other six translations agree with the earlier deposit. The gene qualifier bcrB is used twice, including on the A product. |
| dch-input-and-direction | RHEA:21857; Rhea 142 RDF, rh:21857, rh:equation, rh:substrates and rh:products. Master reaction rh:21856. / Rhea 142 RDF, rh:21857, rh:substrates, rh:21856_L, rh:contains1 at rh:Participant_21856_compound_4489. See rh:Compound_4489, rh:accession. | supports | The forward equation adds water to the 1,5-diene to give the unsaturated 6-hydroxy thioester. This is the direction selected here, opposite to the routine activity readout. In Rhea 21857, cyclohexa-1,5-diene-1-carbonyl-CoA (CHEBI:57374) is a substrate with coefficient 1. |
| dch-fractions-and-reversibility | PMID:9738901; p. 625, Figure 4, lane 1, and p. 626, Figure 6A–C and caption. / pp. 625–626, Catalytic properties of dienoyl-CoA hydratase and Table 4. / pp. 624–625, Figures 4 and 5 and separation of hydratase activities. / p. 624, Table 2 and separation from benzoyl-CoA reductase. / p. 624, separation results, Figure 5A on p. 625 and Table 4 on p. 626. / p. 626, Table 4, N-terminal sequence and composition rows. | supports | The diene and its hydroxy product interconverted. Figure 6 used the two-band preparation from Figure 4, lane 1. The attribution to the 28 kDa protein also relies on the fractionation results. The approximately 1:1 equilibrium connects the diene to the unsaturated hydroxy thioester. The apparent Km of 60 ± 30 µM and activity of 110 µmol per minute per mg refer to dehydration of that hydroxy compound. Fractionation resolved the 28 kDa diene hydratase from a 29 kDa enoyl hydratase. The authors attributed weak monoene conversion in the diene fraction to residual enoyl hydratase. The reverse diene assay gave 2.1 µmol per minute per mg in anaerobic benzoate-grown Thauera extract and less than 0.0001 in the R. palustris comparison. The reductase and hydratase activities separated. A native estimate of 55 ± 10 kDa and a 28 kDa band support the proposed dimer. The second hydratase gave an apparent mass of 95 ± 10 kDa. The table gives different N termini for the two hydratases. The diene hydratase peptide matches O87873 after its initial methionine. |
| had-redox-equation | RHEA:18266; Rhea 142 RDF, rh:18266, rh:equation, rh:substrates and rh:products. Master reaction rh:18265. / Rhea 142 RDF, rh:18266, rh:substrates, rh:18265_L, rh:contains1 at rh:Participant_18265_compound_3484. See rh:Compound_3484, rh:accession. | supports | The cyclic hydroxy substrate is oxidized to the corresponding oxo thioester with NAD+ reduction and one formal proton product. In Rhea 18266, NAD(+) (CHEBI:57540) is a substrate with coefficient 1. |
| had-oah-assay-series | PMID:10406950; p. 426, equilibrium determination and p. 427, Figure 4A–C. / p. 427, Figure 4 and Substrates and products of Had and Oah. / p. 426, left column, and p. 427, Table 3. / pp. 426–427, Figure 2 and Figure 4B–D. / p. 428, Figure 5 and the final two paragraphs of the Discussion. / pp. 426–428, Oah activity, Figure 4 and Table 4. / pp. 427–428, Purification of the recombinant Had and Oah. / p. 425, Had purification, p. 426, Figure 2, and p. 427, Table 3. / pp. 427–428, results on recombinant Oah. / p. 426, properties of Oah, Figure 2 and p. 428, Table 4. / p. 425, properties of Had, and p. 428, Discussion of metal binding. | supports | Starting with the hydroxy substrate and NAD+, the authors reported 14 µM NADH and 16 µM labeled oxo product at equilibrium. Regeneration of NAD+ favored conversion to peak 2. The paper assigns masses of 892.4, 890.2 and 926.1 to the cyclic hydroxy substrate, cyclic oxo intermediate and open-chain hydroxy product, respectively. The mass spectra are not displayed. The kinetic work used a fraction containing Oah to remove the Had product. The authors report no NADP+ reaction and no activity on the corresponding saturated cyclic 2-hydroxy substrate in this test. The authors separated Had and Oah. Adding both purified preparations led to peak 3, the linear hydroxy thioester, whereas regeneration of NAD+ with Had gave peak 2, the cyclic oxo thioester. The figure proposes a hydrated cyclic intermediate. The authors did not observe its accumulation and could not completely exclude a second hydratase in the preparation. The isolated hydrolase preparation consumed the labeled cyclic oxo thioester. The paper reports the open-chain hydroxy product and writes two waters in the overall equation. GST-Had and the product released after tag removal were active on the unsaturated cyclic hydroxy substrate. Their activities were assessed separately from those of the native protein. For native Had the authors report 78 ± 10 kDa by gel filtration and a 38 kDa chain by SDS-PAGE. They suggest a homodimer. The recombinant Oah preparation yielded an approximately 8 kDa fragment after tag removal. That fragment lacked activity, leaving full-length recombinant turnover unresolved. The isolated protein gave apparent masses of 170 ± 10 kDa in solution and 40 kDa for its subunit. The authors proposed four copies. Chelator insensitivity and lack of enhancement by added zinc led the authors to question metal binding. These activity tests did not quantify native zinc occupancy. |
| oah-hydration-model | RHEA:40064; Rhea 142 RDF, rh:40064, rh:equation, rh:substrates and rh:products. Master reaction rh:40063. / Rhea 142 RDF, rh:40064, rh:products, rh:40063_R, rh:contains1 at rh:Participant_40063_compound_9001. See rh:Compound_9001, rh:accession. | supports | The first formal step hydrates the cyclic oxo thioester to the hydroxy-oxo derivative (CHEBI:76527). In Rhea 40064, 2-hydroxy-6-oxocyclohexane-1-carbonyl-CoA (CHEBI:76527) is a product with coefficient 1. |
| oah-cleavage-model | RHEA:40068; Rhea 142 RDF, rh:40068, rh:equation, rh:substrates and rh:products. Master reaction rh:40067. / Rhea 142 RDF, rh:40068, rh:substrates, rh:40067_L, rh:contains1 at rh:Participant_40067_compound_9001. See rh:Compound_9001, rh:accession. | supports | The second formal step consumes that hydroxy-oxo derivative (CHEBI:76527) and water to give the linear 3-hydroxy thioester and a proton. In Rhea 40068, 2-hydroxy-6-oxocyclohexane-1-carbonyl-CoA (CHEBI:76527) is a substrate with coefficient 1. |
| oah-balanced-sum | RHEA:39652; Rhea 142 RDF, rh:39652, rh:equation, rh:substrates and rh:products. Master reaction rh:39651. / Rhea 142 RDF, rh:39652, rh:substrates, rh:39651_L, rh:contains2 at rh:Participant_39651_compound_1283. See rh:Compound_1283, rh:accession. / Rhea 142 RDF, rh:39652, rh:products, rh:39651_R, rh:contains1 at rh:Participant_39651_compound_3214. See rh:Compound_3214, rh:accession. | supports | The overall equation consumes two waters and gives 3-hydroxypimeloyl-CoA and a proton. It equals the sum of Rhea 40064 and 40068 after cancellation of CHEBI:76527. In Rhea 39652, H2O (CHEBI:15377) is a substrate with coefficient 2. In Rhea 39652, 3-hydroxy-6-carboxyhexanoyl-CoA (CHEBI:57343) is a product with coefficient 1. |
| bamr-fractions | PMID:17122342; Results, HTML (//p)[39], Table 2 and Figure 3 caption. / Results, HTML (//p)[39] and Table 2, BamRSyn row. / Results, HTML (//p)[34] and (//p)[37], and Table 2. / Methods, HTML (//p)[21], and Figure 2 caption. | supports | Both recombinant BamR proteins interconverted the diene and its hydroxy derivative. HPLC retention and UV spectra supported product assignment. The trace in Figure 3 depicts the Geobacter preparation. For the SB protein the Results and table give an apparent diene Km of 30 ± 10 µM. Neither monoene nor crotonyl-CoA was converted at a significant rate. The abstract and table disagree on assignment of specific activities. A gel-filtration mass of 115 ± 10 kDa and a band near 30 kDa support a tetramer for tagged BamRSyn. The alternatives discussed for the Geobacter enzyme apply to that preparation alone. The SB construct omitted the original stop codon to encode the C-terminal His fusion. Figure 2 identifies the tagged protein in the recombinant preparation. |
| sb-redox-and-candidates | PMID:30895699; HTML Results, P13, recombinant SYN_RS14210. / HTML Results, P14, (//p)[22]. / HTML Results, P13, final sentence. / HTML Results, P16, four-carbon metabolism and Figure 2. | supports | The purified recombinant SB protein gave a reported Vmax of 14 units per mg and Km of 72 ± 10 µM for the unsaturated cyclic 6-hydroxy thioester. The paper proposes Hcd or the SYN_RS14115 protein for dehydrogenation and Act1 or Act2 for thiolysis. Peptide abundances vary by culture condition. No individual rate on the seven-carbon substrates is given there. Crotonate-grown pure SB extracts lacked detectable monoene hydration and the tested NAD-linked redox activities on the saturated cyclic substrates. The paper labels these results as data not shown. The authors also consider these dehydrogenase and thiolase candidates for the shorter route from 3-hydroxybutyryl-CoA to acetyl-CoA. Extract measurements do not separate the proposed functions. |
| sb-extract-substrates | PMID:11282627; PMC92791, Methods (//p)[22] and Table 3, L-3-hydroxyacyl-CoA dehydrogenase. / PMC92791, Methods (//p)[22] and Table 3, 3-ketoacyl-CoA thiolase. / PMC92791, Table 3 and Results (//p)[53]. / PMC92791, Methods (//p)[20], Table 3, Results (//p)[53] and Discussion (//p)[62]. / PMC92791, Methods (//p)[21], Table 3, acyl-CoA dehydrogenases. | supports | The dehydrogenase assay measured NADH oxidation during reduction of acetoacetyl-CoA. The values of 1244 and 1488 nmol per minute per mg apply to this four-carbon reaction. The assay cannot identify a seven-carbon dehydrogenase. The thiolase readout was CoA-dependent cleavage of acetoacetyl-CoA. The reported 287 and 323 nmol per minute per mg do not establish turnover of 3-oxopimeloyl-CoA or identify the protein. Activity on the saturated cyclic keto thioester was reported for benzoate-grown coculture extract and was undetected in the pure crotonate culture. This is a different substrate from the unsaturated cyclic thioester assigned to BamA. The two extracts gave 57 versus 2 for coupled monoene hydration and 317 versus 41 for reverse saturated-ring dehydrogenase activity, in nmol per minute per mg. The authors did not test the alternative unsaturated cyclic hydroxy and oxo thioesters in these assays. The reported pimeloyl-CoA rates of 1144 and 581 nmol per minute per mg used ferricenium as acceptor. This is an extract assay on the unhydroxylated compound, separate from oxidation of the linear 3-hydroxy substrate. |
| dch-deposited-sequence | NCBIProtein:CAA12246.1; GenPept, CDS gene, coded_by and db_xref, and ORIGIN. | supports | The dch CDS on AJ224959.2 specifies CAA12246.1, a 258-residue protein identical to O87873. |
| dch-reference | UniProtKB:O87873; #/genes/0, #/uniProtKBCrossReferences/0, #/sequence | supports | The Thauera entry assigns dch to CAA12246.1. The peptide read from the native Thauera preparation matches positions 2–21. |
| dch-gene-frame | MetaCyc:G-246; /ptools-xml/Gene/common-name and product/Protein/@frameid. | supports | MetaCyc 27.0 names G-246 dch and places DCHTHAUERA-MONOMER in its product field. |
| dch-subunit-frame | MetaCyc:DCHTHAUERA-MONOMER; /ptools-xml/Protein, gene/Gene, species/Organism, component-of/Protein and molecular-weight-exp. | supports | The 27.9 kDa subunit links back to G-246, belongs to CPLX-1342 and is assigned to Thauera aromatica (TAX-59405). Sequence and peptide evidence identify its UniProt reference separately. |
| had-long-translation | NCBIProtein:CAA12244.2; GenPept, COMMENT, CDS, ORIGIN. | supports | CAA12244.2 replaced CAA12244.1 in March 2002. Its 368 residues match O87871, including 13 N-terminal residues preceding the historical start. The CDS is at 3297–4403 on AJ224959.2. |
| had-reference-qualifications | UniProtKB:O87871; #/genes/0, #/uniProtKBCrossReferences/0, #/sequence / #/comments/0 / #/comments/2 | supports | The current had reference uses CAA12244.2. Positions 14–368 match the older 355-residue translation. The start of the protein assayed in the original paper cannot be read from the current sequence alone. UniProt also attributes oxidation of a saturated cyclic hydroxy substrate to Had. The 1999 activity study reports a negative result on this compound for its Had fraction. The two-zinc annotation cites PMID:10406950 with ECO:0000305. The cited paper describes chelator and supplementation tests. It did not measure a native zinc count. |
| had-short-translation | NCBIProtein:CAA12244.1; CAA12244.1, DBSOURCE, COMMENT, CDS gene, coded_by, db_xref and ORIGIN. | supports | The orf1 translation at AJ224959.1:696–1763 has 355 residues. It matches positions 14–368 of O87871. The record identifies CAA12244.2 as its successor in March 2002. |
| oah-reference | UniProtKB:O87872; #/genes/0, #/uniProtKBCrossReferences/0, #/sequence | supports | The oah entry links AJ224959 to CAA12245.1. The measured N terminus agrees with positions 1–8 of this sequence. |
| oah-deposited-sequence | NCBIProtein:CAA12245.1; GenPept, CDS gene, coded_by and db_xref, ORIGIN, and DEFINITION. | supports | The 377-residue product of oah on AJ224959.2 matches O87872. The name in the definition refers to hydration. The primary paper identifies activity for the overall opening of the ring. |
| oah-gene-frame | MetaCyc:G-241; /ptools-xml/Gene/common-name and product/Protein/@frameid. | supports | MetaCyc 27.0 names G-241 oah and places OAHTHAUERA-MONOMER in its product field. |
| oah-subunit-frame | MetaCyc:OAHTHAUERA-MONOMER; /ptools-xml/Protein, gene/Gene, species/Organism, component-of/Protein and molecular-weight-exp. | supports | The 40.0 kDa subunit links back to G-241, belongs to CPLX-1361 and is assigned to Thauera aromatica (TAX-59405). Sequence and peptide evidence identify its UniProt reference separately. |
| bamr-untagged-sequence | UniProtKB:Q2LXU6; #/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/0, #/sequence | supports | The SB reference Q2LXU6 is the 256-residue product of SYN_01653, linked to ABC78906.1 on CP000252. |
| sb-peptide-forms | PMID:35189333; PMC8942843.1 XML, Results, p[@id="p0175"], Figure 3B discussion. | supports | The study detected acetylated peptides attributed to BamR (SYN_01653) in SB. Peptide modification does not establish oligomeric state. BamA (SYN_01654) peptides were detected with five alternative acyl modifications at Lys261 and also unmodified. This does not select the active form or measure complex composition. The authors attribute acetylated, glutarylated and 3-hydroxypimelylated peptides to BamQ (SYN_01655). These are peptide assignments, separate from the recombinant activity assay. |
| bama-expression-abstract | PMID:18312395; Europe PMC core, /resultList/result/0/abstractText, sentences on bamA(Syn) and bamA(Geo). | supports | The abstract reports purification and activity of the heterologous BamA proteins on the cyclic oxo thioester. It identifies a 43 kDa subunit and does not specify a 265 kDa native mass or copy number. |
| bama-assembly-comment | UniProtKB:Q2LXU2; #/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/0, #/sequence / #/comments/4 | supports | The SB bamA entry links SYN_01654 to ABC78905.1 on CP000252. Residue 261 of this 382-residue sequence is lysine. The subunit comment gives a homohexamer and cites PMID:18312395. It is a second description of that work, not an independent assembly measurement. |
| thaadh-metal-preparation | PMID:35557486; HTML (//p)[111], opening sentences referring to Table S2. / HTML (//p)[205], final sentence. / HTML (//p)[204], construct descriptions. | supports | The authors report two zinc atoms per monomer by atomic absorption spectroscopy. That measurement concerns recombinant ThaADH and does not determine native metal occupancy in 1999. The authors reserved the Strep-tagged preparation for all work other than crystallization. The metal measurement is distinguished from crystallography. The paper identifies K172 as the gene source and distinguishes C-terminal Strep and N-terminal His versions of wild-type ThaADH from a double mutant. |
| sahcd1-polymer-and-ligands | DOI:10.2210/pdb7sub/pdb; 7SUB, _entity_poly.pdbx_seq_one_letter_code_can, _struct_ref_seq and _struct_ref_seq_dif, chain A. / 7SUB, _refine.ls_d_res_high and _atom_site.label_comp_id, HETATM rows. / 7SUB, _pdbx_struct_assembly, assembly 1, details, oligomeric_details and oligomeric_count. | supports | Positions 10–260 of the 267-residue chain match residues 1–251 of Q2LXS6. The other nine N-terminal and seven C-terminal positions lie outside the reference sequence. The 1.78 Å model contains glycerol and water as nonpolymer species. No pyridine nucleotide or C7 thioester is modeled. Assembly 1 is author-defined as monomeric with one copy. That assignment describes the deposited assembly and cannot determine the solution equilibrium. |
| sahcd1-equilibrium | PMID:37227375; Sections 2.1 and 3, HTML (//p)[17] and (//p)[35]. | supports | The authors interpret size exclusion and crystal contacts as supporting a dimer. They discuss multiple elution peaks and a PISA score of 0.299 as compatible with a monomer–dimer equilibrium. |
| sahcd1-later-report | DOI:10.2172/2475192; PDF p. 19, Crystal structure of Hcd1 section and associated citations. | context_only | The final report repeats the proposed dimer and discusses structural arguments for both cofactor families. It refers to the same 7SUB study and gives no C7 turnover measurement in this section. |
| sahcd1-untagged-sequence | UniProtKB:Q2LXS6; UniProtKB JSON /results/2, primaryAccession, sequence and genes. PDB 7SUB, entity 1. | supports | The untagged SYN_01680 product spans 251 residues, matching polymer positions 10–260. The extensions lie outside the SB reference sequence. The structure contains coordinates for 222 of the 267 polymer residues. |
| oah-authority-page | https://pathway.yeastgenome.org/gene?orgid=META&amp;id=G-241; MetaCyc 22.5 at SGD, gene heading, species, Accession ID, reaction, pathway and evidence. | supports | The page names G-241 oah in Thauera aromatica and presents the net two-water reaction. It cites the 1999 study. It does not independently establish the two proposed partial steps. |
| dch-authority-page | https://pathway.yeastgenome.org/gene?orgid=META&amp;id=G-246; MetaCyc 22.5 at SGD, gene heading, species, Accession ID, reaction, pathway and evidence. | supports | The page places G-246 dch in Thauera aromatica. It shows the reversible reaction with the hydroxy product on the left. The record selects the direction of diene hydration. |
| entry-product-tracer | PMID:8436125; Koch et al., p. 649, abstract and first paragraph. See Fig. 6 on p. 658 and compounds 1–3 in Fig. 8 on p. 660. | supports | The K172 authors trace labeled benzoate through benzoyl-CoA to nonaromatic compounds. The proposed order puts the 1,5-diene first among ring reduction products. The experiment used an extract. It did not demonstrate a physical association between the ligase and reductase. |
| entry-ligase-assay | PMID:12897012; PMC166471, abstract and introduction, paragraphs 1 and 2, #disp-formula1. See #sec23, Catalytic properties. | supports | The authors identify benzoate activation as the source of benzoyl-CoA before ring reduction. Their ligase scheme uses MgATP and CoA and gives the aromatic thioester, AMP and diphosphate. They report one AMP per aromatic substrate in the activity study. |
| entry-strain | UniProtKB:O87876; UniProtKB JSON, organism and references[0].referenceComments, STRAIN. | supports | The reductase A chain entry also identifies DSM 6984, CIP 107765 and K172 as designations of the same strain. |
| entry-reference | UniProtKB:Q8GQN9; UniProtKB JSON, primaryAccession, genes, organism, sequence, references[0] and the AF373594 EMBL cross-reference. | supports | Q8GQN9 is the reviewed 527-residue bclA product of T. aromatica. PMID:12897012 is attached to DSM 6984 / CIP 107765 / K172. AAN32623.1 is the linked translation. The first 35 positions agree with the published read, subject to its two uncertain calls. |
| entry-benzoate-identity | RHEA:10133; Rhea RDF, 10133 / substrates / 10132_L / contains / Participant_10132_compound_1366 / compound / Compound_1366 / accession. | supports | The substrates side of RHEA:10133 lists CHEBI:16150 with coefficient 1. |
| entry-overall-equation | RHEA:10133; Rhea RDF, http://rdf.rhea-db.org/10133, rh:equation, rh:substrates, rh:products, rh:isChemicallyBalanced and rh:status. | supports | Rhea assigns the approved direction benzoate + ATP + CoA =&gt; benzoyl-CoA + AMP + diphosphate. The equation balances with the specified ionic forms. |
| entry-enzyme-class | EC:6.2.1.25; ENZYME enzyme.dat, ID 6.2.1.25, DE, CA and DR for Q8GQN9. Compare ID 6.2.1.24, DE and CA. | supports | The benzoate ligase class lists Q8GQN9 and converts benzoate, ATP and CoA to benzoyl-CoA, AMP and diphosphate. The neighboring class 6.2.1.24 acts on phytanate. The protein and activity assignments here follow 6.2.1.25. |
| entry-paired-activity | PMID:12897012; PMC166471, #sec21–22, Fig. 2A and B and Table 4, anaerobic benzoate and 2-aminobenzoate rows. | supports | Both activities traveled together during fractionation. In the benzoate-grown material the authors report 115 for benzoate and 50 for 2-aminobenzoate, in nmol per minute per mg of original extract protein. Their purified preparation retained both activities. |
| entry-results-kinetics | PMID:12897012; PMC166471, #sec23, Results paragraph before Table 5. | supports | The text gives apparent Michaelis constants of 25 ± 7, 150 ± 50, 160 ± 30 and 370 ± 70 µM for benzoate, 2-aminobenzoate, CoA and ATP, respectively. Reported benzoate turnover is 16 per second. The agreement on relative activity does not reconcile all the numerical differences. |
| entry-table-kinetics | PMID:12897012; PMC166471, #t5, first two header rows and first data row, Thauera aromatica. Compare Discussion, #sec30, paragraph 2. | supports | Table 5 gives apparent Michaelis constants of 16, 150, 180 and 440 µM for benzoate, 2-aminobenzoate, CoA and ATP. The discussion repeats 16 and 150 µM for the two acids. Relative rates are 100 and 60. The first row is the native enzyme from this study. |
| entry-atp-identity | RHEA:10133; Rhea RDF, 10133 / substrates / 10132_L / contains / Participant_10132_compound_6372 / compound / Compound_6372 / accession. | supports | The substrates side of RHEA:10133 lists CHEBI:30616 with coefficient 1. |
| entry-coa-identity | RHEA:10133; Rhea RDF, 10133 / substrates / 10132_L / contains / Participant_10132_compound_1264 / compound / Compound_1264 / accession. | supports | The substrates side of RHEA:10133 lists CHEBI:57287 with coefficient 1. |
| entry-product-identity | RHEA:10133; Rhea RDF, 10133 / products / 10132_R / contains / Participant_10132_compound_1419 / compound / Compound_1419 / accession. | supports | The products side of RHEA:10133 lists CHEBI:57369 with coefficient 1. |
| entry-amp-identity | RHEA:10133; Rhea RDF, 10133 / products / 10132_R / contains / Participant_10132_compound_2590 / compound / Compound_2590 / accession. | supports | The products side of RHEA:10133 lists CHEBI:456215 with coefficient 1. |
| entry-magnesium-assay | PMID:12897012; PMC166471, #disp-formula1 and #t5fn1, activity readout and cosubstrates. | supports | The displayed equation uses magnesium with ATP. The Table 5 footnote lists magnesium in the indirect coupled assay. The measurements do not establish a fixed metal occupancy or independent production of a particular diphosphate ion. |
| entry-ppi-identity | RHEA:10133; Rhea RDF, 10133 / products / 10132_R / contains / Participant_10132_compound_2106 / compound / Compound_2106 / accession. | supports | The products side of RHEA:10133 lists CHEBI:33019 with coefficient 1. |
| entry-monomer | PMID:12897012; PMC166471, #sec22, both purification paragraphs, #sec24, gene identification, and #t5, molecular mass columns. | supports | The purified protein gave approximately 58 kDa by gel filtration and denaturing electrophoresis. The authors interpret it as monomeric. The gene predicts 57 kDa. Material from anaerobic growth on either aromatic substrate gave the same first 11 residues. |
| entry-native-read | PMID:12897012; PMC166471, #sec3, #sec18, #sec22, and #sec24, sequence comparison preceding Table 6. | supports | The paper identifies DSM 6984 and the deposit AF373594. The authors report agreement of the 35-residue amino-terminal read with the gene prediction. Lowercase letters flag uncertainty at positions 31 and 34. The other putative ligase discussed there has a different amino terminus. |
| entry-preparation-comparison | PMID:12897012; PMC166471, #sec26, comparison of aerobic and anaerobic preparations. | supports | The aerobic benzoate preparation shared the 15-residue amino-terminal segment, apparent subunit mass and substrate preference of the anaerobic enzyme. These observations support a shared activation enzyme. They do not identify the downstream aerobic reaction in this record. |
| entry-archive | NCBIProtein:AAN32623.1; AF373594.1, organism and strain fields, linked PMID and bclA CDS, protein_id AAN32623.1, translation and EC_number. | supports | The K172 translation matches Q8GQN9 over all 527 positions. The record links PMID:12897012 and labels the enzyme as an AMP-forming benzoate ligase. Its EC qualifier is 6.2.1.24, inconsistent with the substrate name and current enzyme classification. |
| entry-protein-reaction | UniProtKB:Q8GQN9; UniProtKB JSON, recommendedName.ecNumbers, comments[1].reaction, comments[2].kineticParameters and comments[3]. | supports | The entry assigns EC 6.2.1.25, references master reaction RHEA:10132 and describes a monomer. Its apparent Michaelis constants follow the Results paragraph. The entry relies on the same publication and cannot settle the disagreement with Table 5. |
| entry-magnesium-ion | CHEBI:18420; ChEBI 255, selected record for CHEBI:18420, label and formal charge. | supports | The magnesium ion has charge +2. It does not enter the Rhea net balance as a consumed reactant. |
| entry-metacyc-gene | MetaCyc:G-2181; MetaCyc gene page, heading, organism, accession IDs and evidence. | supports | The T. aromatica page for G-2181 names bcla and the benzoate ligase, links UniProt Q8GQN9 and cites the purification study. The gene symbol differs in capitalization from bclA in AF373594.1. |
| entry-adenylation | RHEA:69804; Rhea RDF, http://rdf.rhea-db.org/69804, rh:equation, rh:substrates, rh:products, rh:isChemicallyBalanced and rh:status. | supports | Rhea assigns the approved direction benzoate + ATP + H(+) =&gt; benzoyl-AMP + diphosphate. The equation balances with the specified ionic forms. |
| entry-decomposition | RHEA:10133; Rhea 142 RDF, comment on 10133 and master 10132. Compare comments on masters 69803 and 69807 and the directional mapping table. | supports | Rhea divides the ligase reaction into 69803 and 69807. Their forward reactions 69804 and 69808 sum to 10133. One benzoyl-AMP and one hydron cancel. The decomposition does not demonstrate an intermediate in K172. |
| entry-benzoyl-amp | CHEBI:149705; ChEBI 255, CHEBI:149705, label, charge, formula and IAO:0000115 in the selected ontology rows. | supports | The benzoyl adenylate is benzoyl-AMP(1-), C17H17N5O8P. Both steps use the identical ionic form. |
| entry-thioester | RHEA:69808; Rhea RDF, http://rdf.rhea-db.org/69808, rh:equation, rh:substrates, rh:products, rh:isChemicallyBalanced and rh:status. | supports | Rhea assigns the approved direction benzoyl-AMP + CoA =&gt; benzoyl-CoA + AMP + H(+). The equation balances with the specified ionic forms. |
| entry-med | https://europepmc.org/article/MED/12897012; Europe PMC, MED 12897012, resultList.result[0], PMID, DOI and abstractText. | context_only | The abstract identifies one AMP-forming ligase with a preference for benzoate. Its summary of a 57 kDa monomer is consistent with the predicted mass. The experimental estimates and the kinetic discrepancy require the full text. |
| entry-ec24 | https://iubmb.qmul.ac.uk/enzyme/EC6/2/1/24.html; EC 6.2.1.24, accepted name, reaction and creation year. Compare AF373594.1. | supports | The classification identifies a phytanate ligase and names phytanoyl-CoA as the thioester. The EC number in the K172 archive entry conflicts with its substrate label and the study. |
| entry-ec25 | https://iubmb.qmul.ac.uk/enzyme/EC6/2/1/25.html; EC 6.2.1.25, accepted name, reaction and creation year. Compare Q8GQN9. | supports | The entry specifies benzoate activation by ATP and CoA with formation of AMP, diphosphate and benzoyl-CoA. This agrees with the accepted EC number in the reviewed protein record. |
| entry-sahcd1 | https://shareok.org/items/394018be-1a05-4877-9f39-775e45577733/full; Dinh, 2022, SHAREOK item 11244/336902, indexed dc.description.abstract on SaHcd1. Digest of selected public catalog fields and curator summary. | context_only | The abstract describes a preliminary structure at 2.30 Å resolution. It explicitly leaves catalytic function for experimental confirmation. The structural proposal does not supply the missing substrate-specific activity measurement in SB. |

## Limits And Additional Notes

- The SB peptide measurements do not distinguish four-carbon activity from seven-carbon activity. The figure assigns a net reaction to BamA without resolving the formal substeps experimentally.
- Historical K172 refers to the subject of the benzoate-extract experiment. The separated other-organism assays do not contribute a K172 enzyme identity.
- Oah net catalysis and possible individual co-purifying activities retain their predecessor qualifications. Evidence from strain LP-1 was excluded.
- The CIB extract comparison supports a tentative diene assignment. Operon repression and effector response do not measure full-route flux.
- CIB growth and transcript evidence leave the seven-carbon enzyme assignments provisional. The label in Fig. S5C is retained despite the different annotation of AzCIB_2912.
- The native Dch time course used a preparation containing both hydratases. Separation and reverse assays inform attribution. The indexed title differs from the 1998 article title. The separate correction notice was unavailable.
- The 1999 Had kinetic tests included Oah. The saturated substrate result differs from the broader UniProt comment. Activity tests did not determine native zinc content. The elemental measurement is reported in the 2022 main text. Table S2 was not independently verified here.
- The native Oah preparation supports a net reaction. A second hydratase could not be excluded. The recombinant fragment does not test the full-length protein. The authors reported product masses without displaying the underlying spectra.
- The SB BamR rate assignments differ between the table and the abstract. The figure trace concerns Geobacter. For BamA the 2008 abstract supports expression and subunit mass. The tag and proposed hexamer rely on annotations. The peptides establish neither assembly nor the active acylation state.
- The author-defined 7SUB assembly and the solution interpretation differ. The chromatogram supplement was unavailable. The technical report discusses the same structure. No modeled substrate establishes a coenzyme preference or a rate.
- The CIB and SB lower reactions are proposals in different organisms. The two class descriptions of linear oxidation cite the same review. Neither supplies strain-specific evidence.
- Results and Table 5 of PMID:12897012 report different apparent Michaelis constants for three substrates. The UniProt entry follows Results. Its agreement with that paragraph supplies no independent determination. The GenBank EC qualifier names another activity.
- The purified protein was compared with the coding sequence over the reported amino terminus. Two calls are uncertain. The complete translation agrees with the reviewed sequence. The ligase study measures AMP indirectly and does not resolve the partial reactions in K172.
- The SHAREOK item returned HTTP 403 on direct retrieval. Only the indexed public metadata and abstract were inspected. The preliminary SB structure adds context without establishing a reaction.
- The bclA translation and the reference sequence agree. The gene and protein pages refer to the same study. The archived EC number conflicts with the measured substrate, and two sets of apparent kinetic constants are reported. Ring reduction and benzoate activation have separate ATP requirements. The proposed linear reactions still lack enzyme-specific support.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261220T175948Z-k172-benzoate-activation
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of benzoyl-CoA degradation II (anaerobic)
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
summary: K172 BclA supplies benzoyl-CoA before the first ring reduction. Separate
  ATP requirements belong to the ligase and reductase. The linear C7 catalysts remain
  unresolved.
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
  - path: data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml
    sha256: f0be021ce1e9514e06e49d05670240329d7562612a682b8f40bdd0986c214001
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/benzoate-activation-and-ligase-regulation-1220-application.json
    sha256: 93a62fe0e320f23b6e44e0da6919eca3d1e5254944a50e4f5f973ce5b1671e8c
    role: context
  - path: reviews/structured/20261220T031259Z-thauera-oah-net-reaction-and-sb-oxidation/review.yaml
    sha256: 7216b79571cf469536ac5e1bba8c5be1c7acc3f6e663269523db1dd693db8eea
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
- target_id: MetaCyc:CENTBENZCOA-PWY
  path: data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml
  label: benzoyl-CoA degradation II (anaerobic)
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:CENTBENZCOA-PWY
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
  - MetaCyc:CENTBENZCOA-PWY
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/benzoate-activation-and-ligase-regulation-1220/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/benzoate-activation-and-ligase-regulation-1220/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 8545.34s (2:22:25)
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-20T17:59:48.462827Z'
  support: supports
  snapshot_sha256: f0be021ce1e9514e06e49d05670240329d7562612a682b8f40bdd0986c214001
  summary: The record has 110 top-level edges and 136 references. The native ligase,
    deposited bclA translation and tracer experiment support activation and its order
    relative to ring reduction. Two inferred partial reactions reproduce the net equation
    and preserve the intermediate within the detailed graph.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261220T031259Z-thauera-oah-net-reaction-and-sb-oxidation/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-20T17:59:48.462827Z'
  support: context_only
  snapshot_sha256: 7216b79571cf469536ac5e1bba8c5be1c7acc3f6e663269523db1dd693db8eea
  summary: Retain the open major finding. K172 benzoate activation does not assign
    oxidation of the linear hydroxy thioester or subsequent thiolysis. The SB structural
    report leaves enzyme activity unverified. The existing evidence in CIB is unchanged.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:CENTBENZCOA-PWY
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
  summary: The native ligase, deposited bclA translation and tracer experiment support
    activation and its order relative to ring reduction. Two inferred partial reactions
    reproduce the net equation and preserve the intermediate within the detailed graph.
- evidence_id: sb-route
  kind: primary_source
  reference: DOI:10.1111/1462-2920.14601
  locator: OSTI combined PDF pp. 7–9, lines 138–166 and 178–184, and p. 35, Figure
    1. Discussion p. 15, lines 328–332.
  snapshot_sha256: 0a681bb7de2475f6478f19127489260ade99b58e4a31956e86b9aff04555d64c
  support: supports
  summary: The SB diagram places the BamQ product before net BamA ring opening. Two
    oxidoreductases and two thiolases appear beside the lower seven-carbon reactions
    and again in four-carbon metabolism. The authors distinguish the proposed reverse
    direction from the forward chemistry.
  accessed_at: '2026-12-16T17:03:49.908414Z'
- evidence_id: sb-abundance
  kind: primary_source
  reference: DOI:10.1111/1462-2920.14601
  locator: Table S1, combined PDF pp. 51–54. Benz Cocult column, rows SYN_RS09145,
    SYN_RS14115, SYN_RS14110 and SYN_RS12490 and footnotes a–c.
  snapshot_sha256: 0a681bb7de2475f6478f19127489260ade99b58e4a31956e86b9aff04555d64c
  support: supports
  summary: The respective peptide shares were 0.536, 1.514, 1.103 and 0.969 percent.
    The table links new and old locus tags. Neither peptide shares nor co-detection
    identify the substrate used by each protein.
  accessed_at: '2026-12-16T17:03:49.908414Z'
- evidence_id: sahcd1-structure
  kind: primary_source
  reference: PMID:37227375
  locator: Abstract, opening paragraph of the Introduction, Section 2.1, Figure 3c
    and Section 4, Conclusion.
  snapshot_sha256: 606b290dafa79fa96a814f6f32753db4a09453b6890479933a5416644a2153fa
  support: supports
  summary: Dinh et al. identify SaHcd1 as SYN_RS14115. The authors propose NAD+ or
    NADP+ for seven-carbon oxidation. Their structure supports an oxidoreductase fold.
    Functional confirmation remains open.
  accessed_at: '2026-12-16T17:03:49.908414Z'
- evidence_id: sb-proteins
  kind: database
  reference: UniProtKB:Q2LXS6
  locator: UniProtKB 2026_04 search JSON, results[0–3], primaryAccession, organism,
    genes[0].orfNames, submitted names and RefSeq cross-references.
  snapshot_sha256: fccdcf751eafb670b4b787085cac431df55a8cb690a63d0dd8e040352763fb3c
  support: supports
  summary: The four SB entries map SYN_01681, SYN_01310, SYN_01680 and SYN_02642 to
    Q2LXR7, Q2LUN4, Q2LXS6 and Q2LWQ5 respectively. The unreviewed entries support
    identity. Their submitted names do not establish substrate specificity.
  accessed_at: '2026-12-16T17:03:49.908414Z'
- evidence_id: sb-refseq
  kind: database
  reference: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=NC_007759.1&rettype=gff3&retmode=text
  locator: NC_007759.1 GFF3, species line, gene and child CDS rows for SYN_RS09145,
    SYN_RS14115, SYN_RS14110 and SYN_RS12490.
  snapshot_sha256: 1081e029320376942d864b99e63bcd149488486857b47616c08351840374194f
  support: supports
  summary: Each gene carries the corresponding old tag from Table S1. Each child protein
    accession agrees with the UniProt RefSeq cross-reference in taxon 56780.
  accessed_at: '2026-12-16T17:03:49.908414Z'
- evidence_id: sahcd1-deposition
  kind: database
  reference: https://files.rcsb.org/download/7SUB.cif
  locator: 7SUB mmCIF, entity source, structure reference sequence differences, entity
    table and diffraction resolution.
  snapshot_sha256: 26c3aefb86dcbaecbb6da6ec83f53af1dfd7fa2cdae2177fb31fa10b39a03b99
  support: supports
  summary: The 1.78 Å deposition links SYN_01680 to Q2LXS6. The deposited chain has
    tag residues. Glycerol and water are present alongside the protein. The deposit
    does not show binding of a nicotinamide cofactor or a seven-carbon CoA substrate.
  accessed_at: '2026-12-16T17:03:49.908414Z'
- evidence_id: lower-oxidation
  kind: database
  reference: MetaCyc:1.1.1.259-RXN
  locator: MetaCyc 27.0 XML Reaction, left, right, orphan and reaction-direction.
  snapshot_sha256: b6591668c106849c13141da28a39ee82a6364e085b0dbd4ac30692af9567c502
  support: supports
  summary: This reversible NAD-dependent reaction remains YES-PUTATIVE without a listed
    enzyme. Only the NAD+ alternative is represented by this particular equation.
  accessed_at: '2026-12-16T17:03:49.908414Z'
- evidence_id: k172-nmr-timecourse
  kind: primary_source
  reference: PMID:8436125
  locator: Koch et al., Eur. J. Biochem. 211, pp. 649–650, K172 identity and extract;
    pp. 654–655, Table 1 and compound 7 configuration; pp. 656–657 and p. 659, Fig.
    7A filled circles.
  summary: Benzoate-grown K172 extracts yielded 3-hydroxypimelyl-CoA labeled at C2–C7.
    Compound 7 appeared after one minute in the radiotracer series. The authors explicitly
    left its absolute configuration unresolved.
  snapshot_sha256: 48d1f493d99714c1e3f74a34131ac7d68742fba8c727df2764a1ea9640e579b7
  support: supports
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: k172-onward-hypothesis
  kind: primary_source
  reference: PMID:8436125
  locator: Koch et al., p. 660, Fig. 8, compounds 7 and 12 and caption; p. 659 discussion
    adjacent to Fig. 7.
  summary: The authors identify the route from measured compound 7 to glutaryl-CoA
    (12) as hypothetical. Their comparator glutaryl-CoA dehydrogenase study starts
    downstream of both targeted reactions.
  snapshot_sha256: 48d1f493d99714c1e3f74a34131ac7d68742fba8c727df2764a1ea9640e579b7
  support: supports
  accessed_at: '2026-12-15T14:31:13.280409Z'
- evidence_id: cib-reduction
  kind: primary_source
  reference: PMID:15317781
  locator: Fig. 2A–B and Results on p. 5767.
  snapshot_sha256: daec5cb5fa04b6354741657cd6262f68df6db24263a070e098da6649c0791efd
  support: supports
  summary: The CIB extract consumed labeled benzoyl-CoA. Omission of extract and omission
    of hydrolysis gave distinct controls. Spot 2 migrated with the diene acid from
    a Thauera preparation. HPLC comigration was reported without a trace. This supports
    a tentative diene assignment.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: cib-operon
  kind: primary_source
  reference: PMID:15317781
  locator: Fig. 3B–C, Table 3 and transcriptional organization on p. 5772.
  snapshot_sha256: daec5cb5fa04b6354741657cd6262f68df6db24263a070e098da6649c0791efd
  support: supports
  summary: The tested transcript junctions and the bzdR to bzdN boundary support separate
    regulatory and catabolic transcripts. The candidate reductase genes lead the PN-controlled
    operon. Sequence comparison and extract activity provide different levels of support.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: cib-transcripts
  kind: primary_source
  reference: PMID:22303008
  locator: PMC3322966, Figs. 8–9 and Results on cross-regulation.
  snapshot_sha256: 363e4fc477b47ed37e0064645a7d67a96b7f861bee1f040dda6b782f4a4d5292
  support: supports
  summary: The native bzdN and boxD readouts distinguish two promoters. Native CIB
    regulator disruptions, shifts with tagged proteins and heterologous reporter assays
    support repression of PN. The aerobic box promoter ligand result cannot establish
    BoxR ligand action at PN.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: cib-pn-reporter
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/cf6b/3322966/41a3f384d8d2/zbc0151202180008.jpg
  locator: PMC3322966, Fig. 8A, C and D. Original image verified against the retained
    compressed media.
  snapshot_sha256: 9ea55ecd1de75f88a23daa1aa2fc763db57df5f759a5e948c81cb3da55cb85db
  support: supports
  summary: BoxR and BzdR extracts shifted PN. In the separate PN reporter assay either
    regulator reduced signal from roughly 130 to below 10 Miller units. Panel A shows
    lanes 1–5 and c. The caption describes lanes 2–6 for the titration, so no lane-specific
    concentrations are assigned.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: cib-pn-native
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/cf6b/3322966/d5727c3ca389/zbc0151202180009.jpg
  locator: PMC3322966, Fig. 9, striped PN bars for the four CIB genotypes.
  snapshot_sha256: 0722139a3f1d92b2c642664f2a94aa35cbeccb53db28650a148e2b2fda9a83e3
  support: supports
  summary: On alanine the bzdR disruption had the larger single effect. The double
    mutant reached a PN signal similar to the induced parent. Filled PD bars refer
    to the other route.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: cib-proteins
  kind: database
  reference: NCBIProtein:AAQ08805.1
  locator: Nine-record GenPept XML, entries 7 and 8, source, accession-version and
    CDS fields.
  snapshot_sha256: 34d8919fcc81de89f5aede038137d867f8c0baf6630d4cd57b18e190c306c2eb
  support: supports
  summary: CIB CCD33120.1 and AAQ08805.1 identify BoxR and BzdR respectively. The
    source taxon and original CDS records distinguish the two regulators. The XML
    digest covers both proteins.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: bzdr-effector
  kind: primary_source
  reference: PMID:20826820
  locator: Figs. 4–7, pp. 35700–35702.
  snapshot_sha256: be702a5826bf202c14f5cf9cdd6f3b13debc2db4f818e8d2e584e624fbb6e653
  support: supports
  summary: His6-BzdR bound PN and showed ligand-dependent fluorescence quenching.
    The single-site fit gave 157 ± 58 µM. In a separate assay with E. coli polymerase
    and Fnr*, benzoyl-CoA restored the PN transcript suppressed by the intact tagged
    repressor.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: bzdr-linker
  kind: primary_source
  reference: PMID:20826820
  locator: Fig. 7, lanes 7–10, Figs. 9–10 and accompanying Results on pp. 35702–35704.
  snapshot_sha256: be702a5826bf202c14f5cf9cdd6f3b13debc2db4f818e8d2e584e624fbb6e653
  support: supports
  summary: The tagged linker deletion retained protection of the promoter and ligand
    binding, with an apparent dissociation constant of 107 ± 15 µM. Benzoyl-CoA failed
    to relieve repression in that variant.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: cib-branch
  kind: primary_source
  reference: PMID:35768954
  locator: Fig. 7A–B, p. 4999.
  snapshot_sha256: 0b4005c53a33f68b3e88fe1b36c411683624ea8333e890db6bd05bb843dedc95
  support: supports
  summary: Benzoate joins the model at 3-hydroxypimelyl-CoA, downstream of the AabA
    and AabB arrows. The authors propose AabC for NAD-dependent oxidation and AabD
    for CoA-dependent cleavage to glutaryl-CoA and acetyl-CoA. The figure gives no
    absolute configuration at C3.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: cib-growth
  kind: primary_source
  reference: PMID:35768954
  locator: Table 1, p. 4990, Fig. 8B, legend and discussion, p. 5000.
  snapshot_sha256: 0b4005c53a33f68b3e88fe1b36c411683624ea8333e890db6bd05bb843dedc95
  support: supports
  summary: On benzoate, growth of the AzCIB_1938 mutant lagged behind the parent but
    continued. Panel A tested cyclohexane carboxylate. The difference supports a role
    for the locus and leaves the catalytic specificity of the individual proteins
    open.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: cib-gels
  kind: primary_source
  reference: DOI:10.1111/1462-2920.16093
  locator: Supplementary Fig. S5A–C, EMI-24-4987-s002.pdf, Bz, CHC and Pim labels.
  snapshot_sha256: e75d8c147491716884340a6cf26cd8e06195a8697d7366ce3e4e9467b8391277
  support: supports
  summary: The aabD band is visible on benzoate and cyclohexane carboxylate. In panel
    C the mutant has a stronger band labeled AzCIB_2912. This is expression evidence.
    It cannot demonstrate compensating enzyme activity.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: cib-aab-identities
  kind: database
  reference: NCBIProtein:AKU11833.1
  locator: Two-record GenPept XML, entries 1–2. Check both CDS locus_tag and coded_by
    fields and the protein annotations.
  snapshot_sha256: bb85c1d0c9658180401670fd73d6a0dbb379aaf1adb5b27848fe4081d1d37657
  support: supports
  summary: AzCIB_1938 encodes AKU11833.1 and AzCIB_1937 encodes AKU11832.1. The submitted
    names refer to 3-hydroxybutyryl-CoA dehydrogenase and acetyl-CoA acetyltransferase.
    Neither name specifies turnover of a seven-carbon substrate.
  accessed_at: '2026-12-18T08:24:08.871121Z'
- evidence_id: cib-cds
  kind: database
  reference: https://www.ncbi.nlm.nih.gov/sviewer/viewer.fcgi?id=CP011072.1&db=nuccore&report=gff3&retmode=text
  locator: GenBank CP011072.1 GFF3, CDS lines 3949, 3951, 5932 and 5938.
  snapshot_sha256: 653f9507a00c1a71e0c427d40c52cd7fcc319181afd6c9492bf88889ad5b2659
  support: supports
  summary: The genomic coordinates match both Aab protein records. The article calls
    AzCIB_2912 an aabC paralogue. Its annotation describes an acyl-CoA dehydrogenase
    domain, while AzCIB_2915 shares the product description of AzCIB_1938. The graph
    preserves the printed gel label without choosing a compensating enzyme.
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
  locator: PMC2650882, Figure 3 legend, HTML (//p)[49].
  snapshot_sha256: bf3e718374f3f458804a87011732d0a4df3c5f6cdac3dd2d098974037b32501a
  support: context_only
  summary: The review distinguishes the pimeloyl-CoA entry in R. palustris from entry
    as the 3-hydroxy thioester in other bacteria. Both lead to a proposed C7 beta-oxidation
    sequence toward glutaryl-CoA.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: bcr-chains-and-peptides
  kind: primary_source
  reference: PMID:9746358
  locator: pp. 150–151, Table 1, Figure 2 and Four genes of benzoyl-CoA reductase.
    / p. 151, Ferredoxin gene and Four genes of benzoyl-CoA reductase. / p. 150, Table
    1, BcrA N terminus, and Figure 2. / p. 150, Table 1, BcrB N terminus, and Figure
    2. / p. 150, Table 1, BcrC N terminus, and Figure 2. / p. 150, Table 1, BcrC fragments
    1 and 2. / p. 150, Table 1, BcrD N terminus, and Figure 2. / p. 150, Table 1,
    Dch row and caption. See also p. 152, Dienoyl-CoA hydratase. / p. 150, Table 1,
    Had, measured and gene-derived rows. / p. 150, Table 1, Oah, and Figure 2.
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
    was assigned. The 20 assigned positions of the Dch N terminus match residues 2–21
    of O87873. This table uses the Laempe hydratase sequence, so the two papers do
    not provide independent peptide determinations. The nine measured residues align
    after the initial methionine of the original translation. They match positions
    15–23 in the longer O87871 sequence. The peptide alone cannot establish the full
    historical construct. All eight published N-terminal positions match the start
    of O87872. The gene map places oah between had and dch.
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
- evidence_id: dch-input-and-direction
  kind: database
  reference: RHEA:21857
  locator: Rhea 142 RDF, rh:21857, rh:equation, rh:substrates and rh:products. Master
    reaction rh:21856. / Rhea 142 RDF, rh:21857, rh:substrates, rh:21856_L, rh:contains1
    at rh:Participant_21856_compound_4489. See rh:Compound_4489, rh:accession.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The forward equation adds water to the 1,5-diene to give the unsaturated
    6-hydroxy thioester. This is the direction selected here, opposite to the routine
    activity readout. In Rhea 21857, cyclohexa-1,5-diene-1-carbonyl-CoA (CHEBI:57374)
    is a substrate with coefficient 1.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: dch-fractions-and-reversibility
  kind: primary_source
  reference: PMID:9738901
  locator: p. 625, Figure 4, lane 1, and p. 626, Figure 6A–C and caption. / pp. 625–626,
    Catalytic properties of dienoyl-CoA hydratase and Table 4. / pp. 624–625, Figures
    4 and 5 and separation of hydratase activities. / p. 624, Table 2 and separation
    from benzoyl-CoA reductase. / p. 624, separation results, Figure 5A on p. 625
    and Table 4 on p. 626. / p. 626, Table 4, N-terminal sequence and composition
    rows.
  snapshot_sha256: 181b235151082b326af0220e40bf5b4c1b6aa13b121e9764f4bcf8bd448aac91
  support: supports
  summary: The diene and its hydroxy product interconverted. Figure 6 used the two-band
    preparation from Figure 4, lane 1. The attribution to the 28 kDa protein also
    relies on the fractionation results. The approximately 1:1 equilibrium connects
    the diene to the unsaturated hydroxy thioester. The apparent Km of 60 ± 30 µM
    and activity of 110 µmol per minute per mg refer to dehydration of that hydroxy
    compound. Fractionation resolved the 28 kDa diene hydratase from a 29 kDa enoyl
    hydratase. The authors attributed weak monoene conversion in the diene fraction
    to residual enoyl hydratase. The reverse diene assay gave 2.1 µmol per minute
    per mg in anaerobic benzoate-grown Thauera extract and less than 0.0001 in the
    R. palustris comparison. The reductase and hydratase activities separated. A native
    estimate of 55 ± 10 kDa and a 28 kDa band support the proposed dimer. The second
    hydratase gave an apparent mass of 95 ± 10 kDa. The table gives different N termini
    for the two hydratases. The diene hydratase peptide matches O87873 after its initial
    methionine.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: had-redox-equation
  kind: database
  reference: RHEA:18266
  locator: Rhea 142 RDF, rh:18266, rh:equation, rh:substrates and rh:products. Master
    reaction rh:18265. / Rhea 142 RDF, rh:18266, rh:substrates, rh:18265_L, rh:contains1
    at rh:Participant_18265_compound_3484. See rh:Compound_3484, rh:accession.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The cyclic hydroxy substrate is oxidized to the corresponding oxo thioester
    with NAD+ reduction and one formal proton product. In Rhea 18266, NAD(+) (CHEBI:57540)
    is a substrate with coefficient 1.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: had-oah-assay-series
  kind: primary_source
  reference: PMID:10406950
  locator: p. 426, equilibrium determination and p. 427, Figure 4A–C. / p. 427, Figure
    4 and Substrates and products of Had and Oah. / p. 426, left column, and p. 427,
    Table 3. / pp. 426–427, Figure 2 and Figure 4B–D. / p. 428, Figure 5 and the final
    two paragraphs of the Discussion. / pp. 426–428, Oah activity, Figure 4 and Table
    4. / pp. 427–428, Purification of the recombinant Had and Oah. / p. 425, Had purification,
    p. 426, Figure 2, and p. 427, Table 3. / pp. 427–428, results on recombinant Oah.
    / p. 426, properties of Oah, Figure 2 and p. 428, Table 4. / p. 425, properties
    of Had, and p. 428, Discussion of metal binding.
  snapshot_sha256: 2174562a44eaafb6f86e8a535aed221a60d9695862a7e75f17db594c26a7bd4a
  support: supports
  summary: Starting with the hydroxy substrate and NAD+, the authors reported 14 µM
    NADH and 16 µM labeled oxo product at equilibrium. Regeneration of NAD+ favored
    conversion to peak 2. The paper assigns masses of 892.4, 890.2 and 926.1 to the
    cyclic hydroxy substrate, cyclic oxo intermediate and open-chain hydroxy product,
    respectively. The mass spectra are not displayed. The kinetic work used a fraction
    containing Oah to remove the Had product. The authors report no NADP+ reaction
    and no activity on the corresponding saturated cyclic 2-hydroxy substrate in this
    test. The authors separated Had and Oah. Adding both purified preparations led
    to peak 3, the linear hydroxy thioester, whereas regeneration of NAD+ with Had
    gave peak 2, the cyclic oxo thioester. The figure proposes a hydrated cyclic intermediate.
    The authors did not observe its accumulation and could not completely exclude
    a second hydratase in the preparation. The isolated hydrolase preparation consumed
    the labeled cyclic oxo thioester. The paper reports the open-chain hydroxy product
    and writes two waters in the overall equation. GST-Had and the product released
    after tag removal were active on the unsaturated cyclic hydroxy substrate. Their
    activities were assessed separately from those of the native protein. For native
    Had the authors report 78 ± 10 kDa by gel filtration and a 38 kDa chain by SDS-PAGE.
    They suggest a homodimer. The recombinant Oah preparation yielded an approximately
    8 kDa fragment after tag removal. That fragment lacked activity, leaving full-length
    recombinant turnover unresolved. The isolated protein gave apparent masses of
    170 ± 10 kDa in solution and 40 kDa for its subunit. The authors proposed four
    copies. Chelator insensitivity and lack of enhancement by added zinc led the authors
    to question metal binding. These activity tests did not quantify native zinc occupancy.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: oah-hydration-model
  kind: database
  reference: RHEA:40064
  locator: Rhea 142 RDF, rh:40064, rh:equation, rh:substrates and rh:products. Master
    reaction rh:40063. / Rhea 142 RDF, rh:40064, rh:products, rh:40063_R, rh:contains1
    at rh:Participant_40063_compound_9001. See rh:Compound_9001, rh:accession.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The first formal step hydrates the cyclic oxo thioester to the hydroxy-oxo
    derivative (CHEBI:76527). In Rhea 40064, 2-hydroxy-6-oxocyclohexane-1-carbonyl-CoA
    (CHEBI:76527) is a product with coefficient 1.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: oah-cleavage-model
  kind: database
  reference: RHEA:40068
  locator: Rhea 142 RDF, rh:40068, rh:equation, rh:substrates and rh:products. Master
    reaction rh:40067. / Rhea 142 RDF, rh:40068, rh:substrates, rh:40067_L, rh:contains1
    at rh:Participant_40067_compound_9001. See rh:Compound_9001, rh:accession.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The second formal step consumes that hydroxy-oxo derivative (CHEBI:76527)
    and water to give the linear 3-hydroxy thioester and a proton. In Rhea 40068,
    2-hydroxy-6-oxocyclohexane-1-carbonyl-CoA (CHEBI:76527) is a substrate with coefficient
    1.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: oah-balanced-sum
  kind: database
  reference: RHEA:39652
  locator: Rhea 142 RDF, rh:39652, rh:equation, rh:substrates and rh:products. Master
    reaction rh:39651. / Rhea 142 RDF, rh:39652, rh:substrates, rh:39651_L, rh:contains2
    at rh:Participant_39651_compound_1283. See rh:Compound_1283, rh:accession. / Rhea
    142 RDF, rh:39652, rh:products, rh:39651_R, rh:contains1 at rh:Participant_39651_compound_3214.
    See rh:Compound_3214, rh:accession.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The overall equation consumes two waters and gives 3-hydroxypimeloyl-CoA
    and a proton. It equals the sum of Rhea 40064 and 40068 after cancellation of
    CHEBI:76527. In Rhea 39652, H2O (CHEBI:15377) is a substrate with coefficient
    2. In Rhea 39652, 3-hydroxy-6-carboxyhexanoyl-CoA (CHEBI:57343) is a product with
    coefficient 1.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: bamr-fractions
  kind: primary_source
  reference: PMID:17122342
  locator: Results, HTML (//p)[39], Table 2 and Figure 3 caption. / Results, HTML
    (//p)[39] and Table 2, BamRSyn row. / Results, HTML (//p)[34] and (//p)[37], and
    Table 2. / Methods, HTML (//p)[21], and Figure 2 caption.
  snapshot_sha256: f91395d68a2e2361d281b04fa7683b02d35ce9aa13fbdde8919f07dcbe113a41
  support: supports
  summary: Both recombinant BamR proteins interconverted the diene and its hydroxy
    derivative. HPLC retention and UV spectra supported product assignment. The trace
    in Figure 3 depicts the Geobacter preparation. For the SB protein the Results
    and table give an apparent diene Km of 30 ± 10 µM. Neither monoene nor crotonyl-CoA
    was converted at a significant rate. The abstract and table disagree on assignment
    of specific activities. A gel-filtration mass of 115 ± 10 kDa and a band near
    30 kDa support a tetramer for tagged BamRSyn. The alternatives discussed for the
    Geobacter enzyme apply to that preparation alone. The SB construct omitted the
    original stop codon to encode the C-terminal His fusion. Figure 2 identifies the
    tagged protein in the recombinant preparation.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: sb-redox-and-candidates
  kind: primary_source
  reference: PMID:30895699
  locator: HTML Results, P13, recombinant SYN_RS14210. / HTML Results, P14, (//p)[22].
    / HTML Results, P13, final sentence. / HTML Results, P16, four-carbon metabolism
    and Figure 2.
  snapshot_sha256: c34a8d2aa9600fb9242b9d1f0d4d14366aed13e55cb84c2608467ccd1b498c4d
  support: supports
  summary: The purified recombinant SB protein gave a reported Vmax of 14 units per
    mg and Km of 72 ± 10 µM for the unsaturated cyclic 6-hydroxy thioester. The paper
    proposes Hcd or the SYN_RS14115 protein for dehydrogenation and Act1 or Act2 for
    thiolysis. Peptide abundances vary by culture condition. No individual rate on
    the seven-carbon substrates is given there. Crotonate-grown pure SB extracts lacked
    detectable monoene hydration and the tested NAD-linked redox activities on the
    saturated cyclic substrates. The paper labels these results as data not shown.
    The authors also consider these dehydrogenase and thiolase candidates for the
    shorter route from 3-hydroxybutyryl-CoA to acetyl-CoA. Extract measurements do
    not separate the proposed functions.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: sb-extract-substrates
  kind: primary_source
  reference: PMID:11282627
  locator: PMC92791, Methods (//p)[22] and Table 3, L-3-hydroxyacyl-CoA dehydrogenase.
    / PMC92791, Methods (//p)[22] and Table 3, 3-ketoacyl-CoA thiolase. / PMC92791,
    Table 3 and Results (//p)[53]. / PMC92791, Methods (//p)[20], Table 3, Results
    (//p)[53] and Discussion (//p)[62]. / PMC92791, Methods (//p)[21], Table 3, acyl-CoA
    dehydrogenases.
  snapshot_sha256: 1559b93da20368270f9f43d51078d45341a2f9f5c38e6df5f5fe0a6f63f07948
  support: supports
  summary: The dehydrogenase assay measured NADH oxidation during reduction of acetoacetyl-CoA.
    The values of 1244 and 1488 nmol per minute per mg apply to this four-carbon reaction.
    The assay cannot identify a seven-carbon dehydrogenase. The thiolase readout was
    CoA-dependent cleavage of acetoacetyl-CoA. The reported 287 and 323 nmol per minute
    per mg do not establish turnover of 3-oxopimeloyl-CoA or identify the protein.
    Activity on the saturated cyclic keto thioester was reported for benzoate-grown
    coculture extract and was undetected in the pure crotonate culture. This is a
    different substrate from the unsaturated cyclic thioester assigned to BamA. The
    two extracts gave 57 versus 2 for coupled monoene hydration and 317 versus 41
    for reverse saturated-ring dehydrogenase activity, in nmol per minute per mg.
    The authors did not test the alternative unsaturated cyclic hydroxy and oxo thioesters
    in these assays. The reported pimeloyl-CoA rates of 1144 and 581 nmol per minute
    per mg used ferricenium as acceptor. This is an extract assay on the unhydroxylated
    compound, separate from oxidation of the linear 3-hydroxy substrate.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: dch-deposited-sequence
  kind: database
  reference: NCBIProtein:CAA12246.1
  locator: GenPept, CDS gene, coded_by and db_xref, and ORIGIN.
  snapshot_sha256: 34051f3403579460dfae5f38795461dfe191f7e5399c6dc9e223b88349a9e835
  support: supports
  summary: The dch CDS on AJ224959.2 specifies CAA12246.1, a 258-residue protein identical
    to O87873.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: dch-reference
  kind: database
  reference: UniProtKB:O87873
  locator: '#/genes/0, #/uniProtKBCrossReferences/0, #/sequence'
  snapshot_sha256: 3eeb8973a5df49020921a3211df2e600e26740057cf572cf3a1dfd19c2c97ba5
  support: supports
  summary: The Thauera entry assigns dch to CAA12246.1. The peptide read from the
    native Thauera preparation matches positions 2–21.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: dch-gene-frame
  kind: database
  reference: MetaCyc:G-246
  locator: /ptools-xml/Gene/common-name and product/Protein/@frameid.
  snapshot_sha256: f7f00b5b6105b98f470d9ff5aed84ad4e20864b2fb5ace5c1b9869426a04d337
  support: supports
  summary: MetaCyc 27.0 names G-246 dch and places DCHTHAUERA-MONOMER in its product
    field.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: dch-subunit-frame
  kind: database
  reference: MetaCyc:DCHTHAUERA-MONOMER
  locator: /ptools-xml/Protein, gene/Gene, species/Organism, component-of/Protein
    and molecular-weight-exp.
  snapshot_sha256: 6d4607632eee8c531904121f9663f88cde935c0c5134a8fb908e001245b8224d
  support: supports
  summary: The 27.9 kDa subunit links back to G-246, belongs to CPLX-1342 and is assigned
    to Thauera aromatica (TAX-59405). Sequence and peptide evidence identify its UniProt
    reference separately.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: had-long-translation
  kind: database
  reference: NCBIProtein:CAA12244.2
  locator: GenPept, COMMENT, CDS, ORIGIN.
  snapshot_sha256: a57ffc849b5c39eccedbda2efe29072cbedb2d670697b19c21149a0ca24f259c
  support: supports
  summary: CAA12244.2 replaced CAA12244.1 in March 2002. Its 368 residues match O87871,
    including 13 N-terminal residues preceding the historical start. The CDS is at
    3297–4403 on AJ224959.2.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: had-reference-qualifications
  kind: database
  reference: UniProtKB:O87871
  locator: '#/genes/0, #/uniProtKBCrossReferences/0, #/sequence / #/comments/0 / #/comments/2'
  snapshot_sha256: 10eff5c9efb8a3bb5c530e540d252798e7fa51ea3fbc9e88b123dea86623a57f
  support: supports
  summary: The current had reference uses CAA12244.2. Positions 14–368 match the older
    355-residue translation. The start of the protein assayed in the original paper
    cannot be read from the current sequence alone. UniProt also attributes oxidation
    of a saturated cyclic hydroxy substrate to Had. The 1999 activity study reports
    a negative result on this compound for its Had fraction. The two-zinc annotation
    cites PMID:10406950 with ECO:0000305. The cited paper describes chelator and supplementation
    tests. It did not measure a native zinc count.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: had-short-translation
  kind: database
  reference: NCBIProtein:CAA12244.1
  locator: CAA12244.1, DBSOURCE, COMMENT, CDS gene, coded_by, db_xref and ORIGIN.
  snapshot_sha256: 50a59695e7723531d0f39292deb080f164fa97d97a152d20bdd81428271c468b
  support: supports
  summary: The orf1 translation at AJ224959.1:696–1763 has 355 residues. It matches
    positions 14–368 of O87871. The record identifies CAA12244.2 as its successor
    in March 2002.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: oah-reference
  kind: database
  reference: UniProtKB:O87872
  locator: '#/genes/0, #/uniProtKBCrossReferences/0, #/sequence'
  snapshot_sha256: 678096efcf706e694d62617e5e80b6e0add363c20394c99109847810f73f6f1c
  support: supports
  summary: The oah entry links AJ224959 to CAA12245.1. The measured N terminus agrees
    with positions 1–8 of this sequence.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: oah-deposited-sequence
  kind: database
  reference: NCBIProtein:CAA12245.1
  locator: GenPept, CDS gene, coded_by and db_xref, ORIGIN, and DEFINITION.
  snapshot_sha256: 1ba9f4f8c1e604d34f681a5fb2f6e9fb51b3733096556c91ef9a13544765d004
  support: supports
  summary: The 377-residue product of oah on AJ224959.2 matches O87872. The name in
    the definition refers to hydration. The primary paper identifies activity for
    the overall opening of the ring.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: oah-gene-frame
  kind: database
  reference: MetaCyc:G-241
  locator: /ptools-xml/Gene/common-name and product/Protein/@frameid.
  snapshot_sha256: 8a81c4e87949c82f9068f79278d6a4ffcb76c85d85d36807b28e7f13980ff1e2
  support: supports
  summary: MetaCyc 27.0 names G-241 oah and places OAHTHAUERA-MONOMER in its product
    field.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: oah-subunit-frame
  kind: database
  reference: MetaCyc:OAHTHAUERA-MONOMER
  locator: /ptools-xml/Protein, gene/Gene, species/Organism, component-of/Protein
    and molecular-weight-exp.
  snapshot_sha256: 81d1ac202cd840c9cd96d105d39baeb35cc090a2d49959b7fab7d3928606e067
  support: supports
  summary: The 40.0 kDa subunit links back to G-241, belongs to CPLX-1361 and is assigned
    to Thauera aromatica (TAX-59405). Sequence and peptide evidence identify its UniProt
    reference separately.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: bamr-untagged-sequence
  kind: database
  reference: UniProtKB:Q2LXU6
  locator: '#/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/0, #/sequence'
  snapshot_sha256: 15dcf3181308da0af6e26d043e3fc379d737f5a40f0f4c66c9387b2891d4869d
  support: supports
  summary: The SB reference Q2LXU6 is the 256-residue product of SYN_01653, linked
    to ABC78906.1 on CP000252.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: sb-peptide-forms
  kind: primary_source
  reference: PMID:35189333
  locator: PMC8942843.1 XML, Results, p[@id="p0175"], Figure 3B discussion.
  snapshot_sha256: 80cc79724a563bbd5a7863eefe6a5627e362d62e59c7a1c67901a3bf612606e6
  support: supports
  summary: The study detected acetylated peptides attributed to BamR (SYN_01653) in
    SB. Peptide modification does not establish oligomeric state. BamA (SYN_01654)
    peptides were detected with five alternative acyl modifications at Lys261 and
    also unmodified. This does not select the active form or measure complex composition.
    The authors attribute acetylated, glutarylated and 3-hydroxypimelylated peptides
    to BamQ (SYN_01655). These are peptide assignments, separate from the recombinant
    activity assay.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: bama-expression-abstract
  kind: primary_source
  reference: PMID:18312395
  locator: Europe PMC core, /resultList/result/0/abstractText, sentences on bamA(Syn)
    and bamA(Geo).
  snapshot_sha256: f10ebe60416f0b80d468226ee0f382d131c3a7f887ca62bf84ec3ccce3c2eb9d
  support: supports
  summary: The abstract reports purification and activity of the heterologous BamA
    proteins on the cyclic oxo thioester. It identifies a 43 kDa subunit and does
    not specify a 265 kDa native mass or copy number.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: bama-assembly-comment
  kind: database
  reference: UniProtKB:Q2LXU2
  locator: '#/genes/0, #/organism/taxonId, #/uniProtKBCrossReferences/0, #/sequence
    / #/comments/4'
  snapshot_sha256: 187025a936194140adf51b7f0829d9a4bae13885d6884fc7d49e850f3000634e
  support: supports
  summary: The SB bamA entry links SYN_01654 to ABC78905.1 on CP000252. Residue 261
    of this 382-residue sequence is lysine. The subunit comment gives a homohexamer
    and cites PMID:18312395. It is a second description of that work, not an independent
    assembly measurement.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: thaadh-metal-preparation
  kind: primary_source
  reference: PMID:35557486
  locator: HTML (//p)[111], opening sentences referring to Table S2. / HTML (//p)[205],
    final sentence. / HTML (//p)[204], construct descriptions.
  snapshot_sha256: b8b1f8983425f98697bf834f109d6a1e01a9797ea2325f12c40560a771aadc44
  support: supports
  summary: The authors report two zinc atoms per monomer by atomic absorption spectroscopy.
    That measurement concerns recombinant ThaADH and does not determine native metal
    occupancy in 1999. The authors reserved the Strep-tagged preparation for all work
    other than crystallization. The metal measurement is distinguished from crystallography.
    The paper identifies K172 as the gene source and distinguishes C-terminal Strep
    and N-terminal His versions of wild-type ThaADH from a double mutant.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: sahcd1-polymer-and-ligands
  kind: database
  reference: DOI:10.2210/pdb7sub/pdb
  locator: 7SUB, _entity_poly.pdbx_seq_one_letter_code_can, _struct_ref_seq and _struct_ref_seq_dif,
    chain A. / 7SUB, _refine.ls_d_res_high and _atom_site.label_comp_id, HETATM rows.
    / 7SUB, _pdbx_struct_assembly, assembly 1, details, oligomeric_details and oligomeric_count.
  snapshot_sha256: 26c3aefb86dcbaecbb6da6ec83f53af1dfd7fa2cdae2177fb31fa10b39a03b99
  support: supports
  summary: Positions 10–260 of the 267-residue chain match residues 1–251 of Q2LXS6.
    The other nine N-terminal and seven C-terminal positions lie outside the reference
    sequence. The 1.78 Å model contains glycerol and water as nonpolymer species.
    No pyridine nucleotide or C7 thioester is modeled. Assembly 1 is author-defined
    as monomeric with one copy. That assignment describes the deposited assembly and
    cannot determine the solution equilibrium.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: sahcd1-equilibrium
  kind: primary_source
  reference: PMID:37227375
  locator: Sections 2.1 and 3, HTML (//p)[17] and (//p)[35].
  snapshot_sha256: 606b290dafa79fa96a814f6f32753db4a09453b6890479933a5416644a2153fa
  support: supports
  summary: The authors interpret size exclusion and crystal contacts as supporting
    a dimer. They discuss multiple elution peaks and a PISA score of 0.299 as compatible
    with a monomer–dimer equilibrium.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: sahcd1-later-report
  kind: primary_source
  reference: DOI:10.2172/2475192
  locator: PDF p. 19, Crystal structure of Hcd1 section and associated citations.
  snapshot_sha256: 814ce074059911bd23f562d150c2ed179c6dbf0d3b118023543a300381c91720
  support: context_only
  summary: The final report repeats the proposed dimer and discusses structural arguments
    for both cofactor families. It refers to the same 7SUB study and gives no C7 turnover
    measurement in this section.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: sahcd1-untagged-sequence
  kind: database
  reference: UniProtKB:Q2LXS6
  locator: UniProtKB JSON /results/2, primaryAccession, sequence and genes. PDB 7SUB,
    entity 1.
  snapshot_sha256: fccdcf751eafb670b4b787085cac431df55a8cb690a63d0dd8e040352763fb3c
  support: supports
  summary: The untagged SYN_01680 product spans 251 residues, matching polymer positions
    10–260. The extensions lie outside the SB reference sequence. The structure contains
    coordinates for 222 of the 267 polymer residues.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: oah-authority-page
  kind: authority
  reference: https://pathway.yeastgenome.org/gene?orgid=META&id=G-241
  locator: MetaCyc 22.5 at SGD, gene heading, species, Accession ID, reaction, pathway
    and evidence.
  snapshot_sha256: 0153c28354adc55149949a6731c2d92af934c007cce3f6f330d08acd6981f939
  support: supports
  summary: The page names G-241 oah in Thauera aromatica and presents the net two-water
    reaction. It cites the 1999 study. It does not independently establish the two
    proposed partial steps.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: dch-authority-page
  kind: authority
  reference: https://pathway.yeastgenome.org/gene?orgid=META&id=G-246
  locator: MetaCyc 22.5 at SGD, gene heading, species, Accession ID, reaction, pathway
    and evidence.
  snapshot_sha256: 24cc786f2f59a60fc528cd9847293c35310094186191def9ca68b1390b43678b
  support: supports
  summary: The page places G-246 dch in Thauera aromatica. It shows the reversible
    reaction with the hydroxy product on the left. The record selects the direction
    of diene hydration.
  accessed_at: '2026-12-20T03:12:59.788426Z'
- evidence_id: entry-product-tracer
  kind: primary_source
  reference: PMID:8436125
  locator: Koch et al., p. 649, abstract and first paragraph. See Fig. 6 on p. 658
    and compounds 1–3 in Fig. 8 on p. 660.
  snapshot_sha256: 48d1f493d99714c1e3f74a34131ac7d68742fba8c727df2764a1ea9640e579b7
  support: supports
  summary: The K172 authors trace labeled benzoate through benzoyl-CoA to nonaromatic
    compounds. The proposed order puts the 1,5-diene first among ring reduction products.
    The experiment used an extract. It did not demonstrate a physical association
    between the ligase and reductase.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-ligase-assay
  kind: primary_source
  reference: PMID:12897012
  locator: 'PMC166471, abstract and introduction, paragraphs 1 and 2, #disp-formula1.
    See #sec23, Catalytic properties.'
  snapshot_sha256: 11034c290db477133f0250333b7a5cdc74ecfd0bbcd8b0c0792ce85c33092101
  support: supports
  summary: The authors identify benzoate activation as the source of benzoyl-CoA before
    ring reduction. Their ligase scheme uses MgATP and CoA and gives the aromatic
    thioester, AMP and diphosphate. They report one AMP per aromatic substrate in
    the activity study.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-strain
  kind: database
  reference: UniProtKB:O87876
  locator: UniProtKB JSON, organism and references[0].referenceComments, STRAIN.
  snapshot_sha256: dc0df29747cc66cfc921d2f077e8e1dc1508d496e5fdfa28b6766693b77ae9ec
  support: supports
  summary: The reductase A chain entry also identifies DSM 6984, CIP 107765 and K172
    as designations of the same strain.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-reference
  kind: database
  reference: UniProtKB:Q8GQN9
  locator: UniProtKB JSON, primaryAccession, genes, organism, sequence, references[0]
    and the AF373594 EMBL cross-reference.
  snapshot_sha256: 685d21254093fc6f30f280629c702039a05df7cefbb2182b9abcf92c351eb339
  support: supports
  summary: Q8GQN9 is the reviewed 527-residue bclA product of T. aromatica. PMID:12897012
    is attached to DSM 6984 / CIP 107765 / K172. AAN32623.1 is the linked translation.
    The first 35 positions agree with the published read, subject to its two uncertain
    calls.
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
- evidence_id: entry-enzyme-class
  kind: database
  reference: EC:6.2.1.25
  locator: ENZYME enzyme.dat, ID 6.2.1.25, DE, CA and DR for Q8GQN9. Compare ID 6.2.1.24,
    DE and CA.
  snapshot_sha256: 8864b3b5312248ffbc30dbc8443f925d71a031eec62886648f2415f38ed06942
  support: supports
  summary: The benzoate ligase class lists Q8GQN9 and converts benzoate, ATP and CoA
    to benzoyl-CoA, AMP and diphosphate. The neighboring class 6.2.1.24 acts on phytanate.
    The protein and activity assignments here follow 6.2.1.25.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-paired-activity
  kind: primary_source
  reference: PMID:12897012
  locator: 'PMC166471, #sec21–22, Fig. 2A and B and Table 4, anaerobic benzoate and
    2-aminobenzoate rows.'
  snapshot_sha256: 11034c290db477133f0250333b7a5cdc74ecfd0bbcd8b0c0792ce85c33092101
  support: supports
  summary: Both activities traveled together during fractionation. In the benzoate-grown
    material the authors report 115 for benzoate and 50 for 2-aminobenzoate, in nmol
    per minute per mg of original extract protein. Their purified preparation retained
    both activities.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-results-kinetics
  kind: primary_source
  reference: PMID:12897012
  locator: 'PMC166471, #sec23, Results paragraph before Table 5.'
  snapshot_sha256: 11034c290db477133f0250333b7a5cdc74ecfd0bbcd8b0c0792ce85c33092101
  support: supports
  summary: The text gives apparent Michaelis constants of 25 ± 7, 150 ± 50, 160 ±
    30 and 370 ± 70 µM for benzoate, 2-aminobenzoate, CoA and ATP, respectively. Reported
    benzoate turnover is 16 per second. The agreement on relative activity does not
    reconcile all the numerical differences.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-table-kinetics
  kind: primary_source
  reference: PMID:12897012
  locator: 'PMC166471, #t5, first two header rows and first data row, Thauera aromatica.
    Compare Discussion, #sec30, paragraph 2.'
  snapshot_sha256: 11034c290db477133f0250333b7a5cdc74ecfd0bbcd8b0c0792ce85c33092101
  support: supports
  summary: Table 5 gives apparent Michaelis constants of 16, 150, 180 and 440 µM for
    benzoate, 2-aminobenzoate, CoA and ATP. The discussion repeats 16 and 150 µM for
    the two acids. Relative rates are 100 and 60. The first row is the native enzyme
    from this study.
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
- evidence_id: entry-magnesium-assay
  kind: primary_source
  reference: PMID:12897012
  locator: 'PMC166471, #disp-formula1 and #t5fn1, activity readout and cosubstrates.'
  snapshot_sha256: 11034c290db477133f0250333b7a5cdc74ecfd0bbcd8b0c0792ce85c33092101
  support: supports
  summary: The displayed equation uses magnesium with ATP. The Table 5 footnote lists
    magnesium in the indirect coupled assay. The measurements do not establish a fixed
    metal occupancy or independent production of a particular diphosphate ion.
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
- evidence_id: entry-monomer
  kind: primary_source
  reference: PMID:12897012
  locator: 'PMC166471, #sec22, both purification paragraphs, #sec24, gene identification,
    and #t5, molecular mass columns.'
  snapshot_sha256: 11034c290db477133f0250333b7a5cdc74ecfd0bbcd8b0c0792ce85c33092101
  support: supports
  summary: The purified protein gave approximately 58 kDa by gel filtration and denaturing
    electrophoresis. The authors interpret it as monomeric. The gene predicts 57 kDa.
    Material from anaerobic growth on either aromatic substrate gave the same first
    11 residues.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-native-read
  kind: primary_source
  reference: PMID:12897012
  locator: 'PMC166471, #sec3, #sec18, #sec22, and #sec24, sequence comparison preceding
    Table 6.'
  snapshot_sha256: 11034c290db477133f0250333b7a5cdc74ecfd0bbcd8b0c0792ce85c33092101
  support: supports
  summary: The paper identifies DSM 6984 and the deposit AF373594. The authors report
    agreement of the 35-residue amino-terminal read with the gene prediction. Lowercase
    letters flag uncertainty at positions 31 and 34. The other putative ligase discussed
    there has a different amino terminus.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-preparation-comparison
  kind: primary_source
  reference: PMID:12897012
  locator: 'PMC166471, #sec26, comparison of aerobic and anaerobic preparations.'
  snapshot_sha256: 11034c290db477133f0250333b7a5cdc74ecfd0bbcd8b0c0792ce85c33092101
  support: supports
  summary: The aerobic benzoate preparation shared the 15-residue amino-terminal segment,
    apparent subunit mass and substrate preference of the anaerobic enzyme. These
    observations support a shared activation enzyme. They do not identify the downstream
    aerobic reaction in this record.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-archive
  kind: database
  reference: NCBIProtein:AAN32623.1
  locator: AF373594.1, organism and strain fields, linked PMID and bclA CDS, protein_id
    AAN32623.1, translation and EC_number.
  snapshot_sha256: 7e1fe11e7d8fc3d921b3c63cc5275cd216f8d6cae6ca07807790bdf839dac712
  support: supports
  summary: The K172 translation matches Q8GQN9 over all 527 positions. The record
    links PMID:12897012 and labels the enzyme as an AMP-forming benzoate ligase. Its
    EC qualifier is 6.2.1.24, inconsistent with the substrate name and current enzyme
    classification.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-protein-reaction
  kind: database
  reference: UniProtKB:Q8GQN9
  locator: UniProtKB JSON, recommendedName.ecNumbers, comments[1].reaction, comments[2].kineticParameters
    and comments[3].
  snapshot_sha256: 685d21254093fc6f30f280629c702039a05df7cefbb2182b9abcf92c351eb339
  support: supports
  summary: The entry assigns EC 6.2.1.25, references master reaction RHEA:10132 and
    describes a monomer. Its apparent Michaelis constants follow the Results paragraph.
    The entry relies on the same publication and cannot settle the disagreement with
    Table 5.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-magnesium-ion
  kind: database
  reference: CHEBI:18420
  locator: ChEBI 255, selected record for CHEBI:18420, label and formal charge.
  snapshot_sha256: 2f821f891fa0c28edf5ecb43b7bf27d2088e5cf76c8179475d42897e53c1f1a1
  support: supports
  summary: The magnesium ion has charge +2. It does not enter the Rhea net balance
    as a consumed reactant.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-metacyc-gene
  kind: database
  reference: MetaCyc:G-2181
  locator: MetaCyc gene page, heading, organism, accession IDs and evidence.
  snapshot_sha256: c9d46c07411230496db534c88785d092295d48bc816b595191490b66d0d9323d
  support: supports
  summary: The T. aromatica page for G-2181 names bcla and the benzoate ligase, links
    UniProt Q8GQN9 and cites the purification study. The gene symbol differs in capitalization
    from bclA in AF373594.1.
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
    69804 and 69808 sum to 10133. One benzoyl-AMP and one hydron cancel. The decomposition
    does not demonstrate an intermediate in K172.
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
- evidence_id: entry-med
  kind: primary_source
  reference: https://europepmc.org/article/MED/12897012
  locator: Europe PMC, MED 12897012, resultList.result[0], PMID, DOI and abstractText.
  snapshot_sha256: 09c064b176d506958f96fe7452955769c972bf48c49651858189155e77653f99
  support: context_only
  summary: The abstract identifies one AMP-forming ligase with a preference for benzoate.
    Its summary of a 57 kDa monomer is consistent with the predicted mass. The experimental
    estimates and the kinetic discrepancy require the full text.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-ec24
  kind: database
  reference: https://iubmb.qmul.ac.uk/enzyme/EC6/2/1/24.html
  locator: EC 6.2.1.24, accepted name, reaction and creation year. Compare AF373594.1.
  snapshot_sha256: 5b2c54e4bdb983d040fa1eb592cdce4daf98da44c7fb55e8c1821818b5c8b06d
  support: supports
  summary: The classification identifies a phytanate ligase and names phytanoyl-CoA
    as the thioester. The EC number in the K172 archive entry conflicts with its substrate
    label and the study.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-ec25
  kind: database
  reference: https://iubmb.qmul.ac.uk/enzyme/EC6/2/1/25.html
  locator: EC 6.2.1.25, accepted name, reaction and creation year. Compare Q8GQN9.
  snapshot_sha256: e573dff283310b086dbf9ecdf5d494f2d5f97afb9c6a11bfb50c6c43fcd34f5f
  support: supports
  summary: The entry specifies benzoate activation by ATP and CoA with formation of
    AMP, diphosphate and benzoyl-CoA. This agrees with the accepted EC number in the
    reviewed protein record.
  accessed_at: '2026-12-20T17:59:48.462827Z'
- evidence_id: entry-sahcd1
  kind: database
  reference: https://shareok.org/items/394018be-1a05-4877-9f39-775e45577733/full
  locator: Dinh, 2022, SHAREOK item 11244/336902, indexed dc.description.abstract
    on SaHcd1. Digest of selected public catalog fields and curator summary.
  snapshot_sha256: f5043a8d44332d584eafc9abc178d824933372ca03adae185a2b9bc211f9a61f
  support: context_only
  summary: The abstract describes a preliminary structure at 2.30 Å resolution. It
    explicitly leaves catalytic function for experimental confirmation. The structural
    proposal does not supply the missing substrate-specific activity measurement in
    SB.
  accessed_at: '2026-12-20T17:59:48.462827Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: K172 BclA supplies benzoyl-CoA before the first ring reduction. Separate
    ATP requirements belong to the ligase and reductase. The linear C7 catalysts remain
    unresolved.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
  evidence_ids:
  - native
  - entry-product-tracer
  - entry-ligase-assay
  - entry-strain
  - entry-reference
  - entry-benzoate-identity
  - entry-overall-equation
  - entry-enzyme-class
  - entry-paired-activity
  - entry-results-kinetics
  - entry-table-kinetics
  - entry-atp-identity
  - entry-coa-identity
  - entry-product-identity
  - entry-amp-identity
  - entry-magnesium-assay
  - entry-ppi-identity
  - entry-monomer
  - entry-native-read
  - entry-preparation-comparison
  - entry-archive
  - entry-protein-reaction
  - entry-magnesium-ion
  - entry-metacyc-gene
  - entry-adenylation
  - entry-decomposition
  - entry-benzoyl-amp
  - entry-thioester
  - entry-med
  - entry-ec24
  - entry-ec25
  - entry-sahcd1
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The native ligase, deposited bclA translation and tracer experiment support
    activation and its order relative to ring reduction. Two inferred partial reactions
    reproduce the net equation and preserve the intermediate within the detailed graph.
    The activity and protein identifier agree with EC 6.2.1.25 despite the deposited
    EC qualifier. The draft preserves the disagreement between Results and Table 5.
    The indexed SaHcd1 thesis abstract describes a preliminary structure without demonstrating
    catalysis.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
  evidence_ids:
  - native
  - entry-product-tracer
  - entry-ligase-assay
  - entry-strain
  - entry-reference
  - entry-benzoate-identity
  - entry-overall-equation
  - entry-enzyme-class
  - entry-paired-activity
  - entry-results-kinetics
  - entry-table-kinetics
  - entry-atp-identity
  - entry-coa-identity
  - entry-product-identity
  - entry-amp-identity
  - entry-magnesium-assay
  - entry-ppi-identity
  - entry-monomer
  - entry-native-read
  - entry-preparation-comparison
  - entry-archive
  - entry-protein-reaction
  - entry-magnesium-ion
  - entry-metacyc-gene
  - entry-adenylation
  - entry-decomposition
  - entry-benzoyl-amp
  - entry-thioester
  - entry-med
  - entry-ec24
  - entry-ec25
  - entry-sahcd1
- assessment_id: remaining-gaps
  area: completeness
  topic: Reassessment of previous findings and remaining evidence gaps
  outcome: concern
  summary: Retain the open major finding. K172 benzoate activation does not assign
    oxidation of the linear hydroxy thioester or subsequent thiolysis. The SB structural
    report leaves enzyme activity unverified. The existing evidence in CIB is unchanged.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
  evidence_ids:
  - native
  - entry-product-tracer
  - entry-ligase-assay
  - entry-strain
  - entry-reference
  - entry-benzoate-identity
  - entry-overall-equation
  - entry-enzyme-class
  - entry-paired-activity
  - entry-results-kinetics
  - entry-table-kinetics
  - entry-atp-identity
  - entry-coa-identity
  - entry-product-identity
  - entry-amp-identity
  - entry-magnesium-assay
  - entry-ppi-identity
  - entry-monomer
  - entry-native-read
  - entry-preparation-comparison
  - entry-archive
  - entry-protein-reaction
  - entry-magnesium-ion
  - entry-metacyc-gene
  - entry-adenylation
  - entry-decomposition
  - entry-benzoyl-amp
  - entry-thioester
  - entry-med
  - entry-ec24
  - entry-ec25
  - entry-sahcd1
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
  evidence_ids:
  - projection
findings:
- finding_id: lower-catalyst-gap
  issue_key: centbenzcoa-20261212-lower-catalysts
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Lower catalysts remain unresolved in K172 and predicted in SB and CIB
  description: K172 extracts and the Had and Oah preparations converge on the linear
    hydroxy thioester. The native enzyme assignments do not extend to the next oxidation
    or thiolysis. SB extract measurements on acetoacetyl-CoA and unhydroxylated pimeloyl-CoA
    do not test the proposed seven-carbon substrates of Hcd, SaHcd1, Act1 and Act2.
    Structure 7SUB lacks a modeled nucleotide or substrate. In CIB, loss of aabC delayed
    growth, and aabD transcripts were detected on benzoate. These observations cannot
    establish either activity or exclude compensation by the second cluster.
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
  field_paths:
  - reactions
  - mechanistic_edges
  - mechanistic_edges[sb-bamq-bama]
  - mechanistic_edges[sb-bama-to-oxidation]
  - mechanistic_edges[sb-syn-rs09145]
  - mechanistic_edges[sb-syn-rs14115]
  - mechanistic_edges[sb-syn-rs14110]
  - mechanistic_edges[sb-syn-rs12490]
  - mechanistic_edges[e029]
  - mechanistic_edges[e033]
  - mechanistic_edges[e035]
  - mechanistic_edges[e044]
  - mechanistic_edges[e045]
  - mechanistic_edges[cib-aabc]
  - mechanistic_edges[cib-aabd]
  - mechanistic_edges[id=e042]
  - mechanistic_edges[id=e043]
  - mechanistic_edges[id=e044]
  - mechanistic_edges[id=e045]
  - mechanistic_edges[id=e049]
  - mechanistic_edges[id=e061]
  - mechanistic_edges[id=sb-bama-to-oxidation]
  - mechanistic_edges[id=sb-syn-rs14115]
  - mechanistic_edges[id=cib-aabc]
  - mechanistic_edges[id=cib-aabd]
  evidence_ids:
  - native
  - sb-route
  - sb-abundance
  - sahcd1-structure
  - sb-proteins
  - sb-refseq
  - sahcd1-deposition
  - lower-oxidation
  - k172-nmr-timecourse
  - k172-onward-hypothesis
  - predecessor
  - cib-branch
  - cib-growth
  - cib-gels
  - cib-aab-identities
  - cib-cds
  - linear-oxidation-class
  - linear-oxidation-reference
  - lower-route-proposals
  - had-oah-assay-series
  - oah-balanced-sum
  - oah-hydration-model
  - oah-cleavage-model
  - sb-redox-and-candidates
  - sb-extract-substrates
  - sb-peptide-forms
  - sahcd1-polymer-and-ligands
  - sahcd1-equilibrium
  - sahcd1-later-report
  - sahcd1-untagged-sequence
  normalization_reason: Keep the original K172 question open. Evaluate the SB and
    CIB proposals independently in their own strains.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261213T053831Z-benzoyl-coa-anaerobic-ii-causal-graph
    finding_id: lower-catalyst-gap
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-benzoyl-anaerobic-k172-isotope-products
    finding_id: lower-catalyst-gap
  - repository: CultureBotAI/PathwayMech
    review_id: 20261216T170349Z-syntrophus-c7
    finding_id: lower-catalyst-gap
  - repository: CultureBotAI/PathwayMech
    review_id: 20261216T174424Z-syntrophus-c7-evidence-correction
    finding_id: lower-catalyst-gap
  - repository: CultureBotAI/PathwayMech
    review_id: 20261218T082408Z-cib-benzoate-repression-aab
    finding_id: lower-catalyst-gap
  - repository: CultureBotAI/PathwayMech
    review_id: 20261220T031259Z-thauera-oah-net-reaction-and-sb-oxidation
    finding_id: lower-catalyst-gap
actions:
- action_id: resolve-lower-catalysts
  description: Seek substrate-specific evidence for oxidation of the linear hydroxy
    thioester and thiolysis of its oxo product in K172, SB and CIB separately. Distinguish
    the two SB candidate pairs from enzymes acting on acetoacetyl-CoA. Check coenzyme
    identity and the CIB second-cluster discrepancy. Keep identification of the cyclic
    intermediate separate from the net Oah reaction.
  finding_ids:
  - lower-catalyst-gap
  target_ids:
  - MetaCyc:CENTBENZCOA-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/benzoyl-coa-degradation-ii-anaerobic.yaml
    role: maintained pathway record
  acceptance_checks:
  - Verify enzyme identity, taxon or strain, construct, reaction substrates/products
    and direct biochemical or genetic evidence.
  - Preserve prediction versus measurement and cross-species distinctions; save supported
    changes through native history with a successor scientific review.
limitations:
- The SB peptide measurements do not distinguish four-carbon activity from seven-carbon
  activity. The figure assigns a net reaction to BamA without resolving the formal
  substeps experimentally.
- Historical K172 refers to the subject of the benzoate-extract experiment. The separated
  other-organism assays do not contribute a K172 enzyme identity.
- Oah net catalysis and possible individual co-purifying activities retain their predecessor
  qualifications. Evidence from strain LP-1 was excluded.
- The CIB extract comparison supports a tentative diene assignment. Operon repression
  and effector response do not measure full-route flux.
- CIB growth and transcript evidence leave the seven-carbon enzyme assignments provisional.
  The label in Fig. S5C is retained despite the different annotation of AzCIB_2912.
- The native Dch time course used a preparation containing both hydratases. Separation
  and reverse assays inform attribution. The indexed title differs from the 1998 article
  title. The separate correction notice was unavailable.
- The 1999 Had kinetic tests included Oah. The saturated substrate result differs
  from the broader UniProt comment. Activity tests did not determine native zinc content.
  The elemental measurement is reported in the 2022 main text. Table S2 was not independently
  verified here.
- The native Oah preparation supports a net reaction. A second hydratase could not
  be excluded. The recombinant fragment does not test the full-length protein. The
  authors reported product masses without displaying the underlying spectra.
- The SB BamR rate assignments differ between the table and the abstract. The figure
  trace concerns Geobacter. For BamA the 2008 abstract supports expression and subunit
  mass. The tag and proposed hexamer rely on annotations. The peptides establish neither
  assembly nor the active acylation state.
- The author-defined 7SUB assembly and the solution interpretation differ. The chromatogram
  supplement was unavailable. The technical report discusses the same structure. No
  modeled substrate establishes a coenzyme preference or a rate.
- The CIB and SB lower reactions are proposals in different organisms. The two class
  descriptions of linear oxidation cite the same review. Neither supplies strain-specific
  evidence.
- Results and Table 5 of PMID:12897012 report different apparent Michaelis constants
  for three substrates. The UniProt entry follows Results. Its agreement with that
  paragraph supplies no independent determination. The GenBank EC qualifier names
  another activity.
- The purified protein was compared with the coding sequence over the reported amino
  terminus. Two calls are uncertain. The complete translation agrees with the reviewed
  sequence. The ligase study measures AMP indirectly and does not resolve the partial
  reactions in K172.
- The SHAREOK item returned HTTP 403 on direct retrieval. Only the indexed public
  metadata and abstract were inspected. The preliminary SB structure adds context
  without establishing a reaction.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261220T031259Z-thauera-oah-net-reaction-and-sb-oxidation
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The bclA translation and the reference sequence agree. The gene and protein pages
  refer to the same study. The archived EC number conflicts with the measured substrate,
  and two sets of apparent kinetic constants are reported. Ring reduction and benzoate
  activation have separate ATP requirements. The proposed linear reactions still lack
  enzyme-specific support.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
