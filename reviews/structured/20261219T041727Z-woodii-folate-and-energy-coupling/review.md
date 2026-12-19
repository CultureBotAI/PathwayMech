# Scientific successor review of Acetogenesis

- Review: 20261219T041727Z-woodii-folate-and-energy-coupling
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-19T04:17:22.861141Z
- Finished UTC: 2026-12-19T04:17:27.053804Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The A. woodii graph separates native and recombinant HDCR, adds a second predicted formyl-THF synthetase, and connects hydrogenase, Rnf and sodium-dependent ATP synthesis. The historical dehydrogenase identity and the alternative native HDCR remain unresolved.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base d9ed5c4ba98ad58b13d6cece0005051e456b2347.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| WikiPathways:WP5019 | data/pathways/acetogenesis.yaml | maintained | Acetogenesis |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | WikiPathways:WP5019 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | WikiPathways:WP5019 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-energy-release-1218/kgx | passed | True | WikiPathways:WP5019 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | WikiPathways:WP5019 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | WikiPathways:WP5019 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | WikiPathways:WP5019 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | WikiPathways:WP5019 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | WikiPathways:WP5019 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | WikiPathways:WP5019 | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | WikiPathways:WP5019 | 8448 passed, 3 skipped, 22 warnings in 7551.48s (2:05:51) |
| git diff --check | passed | True | WikiPathways:WP5019 | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: WikiPathways:WP5019.

The A. woodii graph separates native and recombinant HDCR, adds a second predicted formyl-THF synthetase, and connects hydrogenase, Rnf and sodium-dependent ATP synthesis. The historical dehydrogenase identity and the alternative native HDCR remain unresolved.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: WikiPathways:WP5019.

The graph distinguishes measured subunit composition from whole-operon rescue, individual peptide calls and electronic annotation. Directional carrier balances preserve the sodium gradient and reverse membrane experiment. Separate evidence supports each formal connection, with common-pool assignments marked as predictions. Original structures, figures and enzyme measurements identify membrane subunits and cofactors. Peptide comparisons resolve HydC sequence coverage and distinguish two formyl-THF synthetases. The map and Rhea disagree on several carrier depictions. The graph records the actual connectors and uses balanced directional equations for chemistry.

### Explicit predecessor finding reassessment

completeness: concern. Targets: WikiPathways:WP5019.

Retain the major protein assignment finding. The recombinant HDCR and the native operon comparison narrow the evidence gap without resolving native paralog use. The historical dehydrogenase remains unassigned.

### Native and generated graph agreement

representation: supported. Targets: WikiPathways:WP5019.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### woodii-protein-assignments: Historical folate dehydrogenase identity, cofactor discrimination and alternative HDCR assembly remain unresolved

major / open / confirmed; issue key: woodii-20261213-folate-hdcr-assignments.

The historical NAD-dependent dehydrogenase lacks a sequence link to Awo_c09280 and a resolved comparison with its automatic NADP-dependent annotation. RNA counts and one distinguishing HycB1 peptide do not establish the composition of native HDCR. The FdhF1 assignments in PXD026569 are shared or isobaric. A preparation containing FdhF1 and HycB1 is active in E. coli, but complementation in A. woodii restores both paralog pairs together. Native FdhF1 and HycB1 participation remain predictions.

## Recommended Actions And Acceptance Checks

### resolve-woodii-protein-assignments

Seek a sequence assignment and paired cofactor measurements for the native dehydrogenase. For the alternative HDCR, look for native complex evidence distinguishing both paralog pairs and resolving their partners and activity. Keep the recombinant preparation, complete operon rescue, transcripts and peptide identifications distinct.

- Distinguish native strain, purified enzyme, recombinant construct and inferred homology evidence.
- Do not substitute NADP/cyclohydrolase or membrane-Rnf automatic annotations for organism-specific experiments.
- Preserve original source assertions, save corrections through native history and persist a successor scientific assessment after all gates and generated review.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/acetogenesis.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 186 top-level edges and 88 references. The graph distinguishes measured subunit composition from whole-operon rescue, individual peptide calls and electronic annotation. Directional carrier balances preserve the sodium gradient and reverse membrane experiment. Separate evidence supports each formal connection, with common-pool assignments marked as predictions. |
| predecessor | reviews/structured/20261215T214147Z-woodii-native-and-alternate-catalysts/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Retain the major protein assignment finding. The recombinant HDCR and the native operon comparison narrow the evidence gap without resolving native paralog use. The historical dehydrogenase remains unassigned. |
| projection | Final generated record page and KGX export for WikiPathways:WP5019; .temp/causal-graphs-2026-12-10/microbial-energy-release-1218/final-projection-reading.json and .temp/causal-graphs-2026-12-10/microbial-energy-release-1218/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. Other records and mappings are unchanged. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-energy-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | The graph distinguishes measured subunit composition from whole-operon rescue, individual peptide calls and electronic annotation. Directional carrier balances preserve the sodium gradient and reverse membrane experiment. Separate evidence supports each formal connection, with common-pool assignments marked as predictions. |
| folate-kinetics | PMID:6608524 https://pubmed.ncbi.nlm.nih.gov/6608524/; Europe PMC author abstract, kinetics and enzyme properties. | supports | The purified A. woodii enzyme reduced methenyl-THF with NADH and oxidized methylene-THF with NAD+. The abstract gives Km values for NAD, NADH and the folates, and reports no cyclohydrolase activity in this preparation. The original comparative NADP(H) data and protein sequence remain unverified. |
| folate-preparations | PMID:25733614 https://pubmed.ncbi.nlm.nih.gov/25733614/; Original PMC HTML. Experimental methods, MTHF-DH activity assay. Results, electron-donor experiment for purified MTHFR and final paragraph on stimulation of methyl-THF oxidation. Figure 5. | supports | The separate enriched dehydrogenase fraction oxidized methylene-THF with NAD+ and had a major band near 33 kDa. The coupled assay used this fraction with purified MTHFR to oxidize methyl-THF and reduce NAD+. The negative NADPH result concerns purified MTHFR in the separate electron-donor experiment. |
| woodii-extracts | PMID:30003650 https://publikationen.ub.uni-frankfurt.de/files/54776/kremp_2018_postprint.pdf; Institutional PDF, Results p. 4371, right column. Strain and cell-extract preparation pp. 4380–4381. Enzyme assays p. 4381. | supports | Kremp et al. associate methylene-THF dehydrogenase transcripts with Awo_c09280 and report activities of 11.9 and 12.7 U/mg in native extracts from fructose- and methanol-grown DSMZ 1030, respectively. The assay monitored methylene-THF-dependent reduction of 1 mM NAD+. These extract measurements do not isolate activity of a sequence-identified protein. |
| locus-identity | UniProtKB:H6LBX6 https://rest.uniprot.org/uniprotkb/H6LBX6.json; Exact unreviewed entry, primaryAccession, genes[0].orderedLocusNames, sequence, proteinDescription, annotation attribution. | supports | H6LBX6 is the 301-residue Awo_c09280 product with predicted mass 32,784 Da. The bifunctional NADP/cyclohydrolase annotation has homology-based evidence. Mass agreement with an enriched band cannot establish sequence identity. |
| conditional-hdcr-expression | PMID:34313456 https://pmc.ncbi.nlm.nih.gov/articles/PMC8407422/; NCBI JATS, Results, Genome-scale determination of translation levels. First HDCR comparison at Fig. 1B and Text S1. Growth conditions and profiling methods. | supports | The authors classified fdhF1 and hycB1 as unexpressed at transcript and ribosome-profiling levels in both fructose- and H2/CO2-grown cells. Other HDCR genes showed higher transcription and translation under H2/CO2. The experiment does not measure assembly or establish protein absence under other conditions. |
| purified-hdcr | PMID:26833643 https://pubmed.ncbi.nlm.nih.gov/26833643/; Original Wiley PDF, Results, p. 1312 and Fig. 1A on p. 1313. | supports | The native heterotrophic preparation contains four subunits. Fig. 1A identifies FdhF2, HycB2, HycB3 and HydA2. The study discusses FdhF1 as a possible alternative. No FdhF1/HycB1 complex was isolated in the inspected preparation. |
| diagram-catalysts | WikiPathways:WP5019 https://raw.githubusercontent.com/wikipathways/wikipathways-assets/main/pathways/WP5019/WP5019.gpml; Exact original GPML id192c7b4a, cffef, id58e440b7 and ide2e37f0. | supports | The source assigns FolD on the methenyl-to-methylene step and proposes FdhF1/HycB1 in a separate alternative HDCR. These source assertions identify the scope of each retained positive edge. |
| proteome-affiliation | PMID:34537366; PXD026569 project and published original sample and search tables. PRIDE project reference lists PMID 34537366. | supports | The deposited sample key covers five conditions. The raw-file summary links experiment D8 to sample key D88. Protein groups and peptide records measure peptide-level evidence in separate cultures; they do not measure assembly. |
| proteome-isoforms | PMID:34537366; PXD026569 proteinGroups.txt and peptides.txt. WP_014355214.1/215.1/216.1 and deposited RefSeq search FASTA. | supports | FdhF1 has three assigned peptide sequences. Two are directly shared with FdhF2 and the third differs only in isobaric leucine/isoleucine positions. HycB1 has one distinguishing peptide with eight tandem assignments. Different runs contain the independently distinguishable peptides of the four isolated subunits. |
| proteome-fold | PMID:34537366; PXD026569 WP_014355322.1, peptides.txt and proteinGroups.txt. Whole-sequence comparison against UniProt H6LBX6 and original search FASTA. | supports | FolD has 28 distinguishing peptides across the dataset with 72.8% protein-group sequence coverage. Distinguishing tandem evidence occurs in each of fifteen sample runs. The modern proteome neither measures cofactor specificity nor assigns the older purification. |
| fructose-transcripts | PMID:37150590; Original article Table 1, fructose-grown wild type and ∆metVF; Methods, harvest at OD600 0.2. | supports | Table 1 reports 256, 44 and 11,292 wild-type counts for fdhF1, hycB1 and folD, respectively. The deletion sample gave 280, 38 and 48,052. These counts are distinct from threshold calls in earlier transcript and ribosome profiling and from the later-inspected peptide data. |
| state-or-assignment-observation | PMID:34537366; PXD026569, MaxQuant proteinGroups.txt and peptides.txt paired to the deposited FASTA; DSM1030 whole-cell material in the 5-member community. | supports | Twenty-eight sequence-distinguishing peptides identify the Awo_c09280 product in whole-cell material. Protein expression does not determine the sequence of the historical enzyme preparation. |
| explicit-source-predictions | WikiPathways:WP5019; GPML directed catalyst links for FdhF1 and HycB1 to idee9950c3. | supports | The source proposes two alternative HDCR protein assignments. The purified complex used different paralogs. |
| mthfr-intact-fmn-sites | PMID:25733614 https://pubmed.ncbi.nlm.nih.gov/25733614/; Results, “Basic biochemical properties of the MTHFR of A. woodii,” first paragraph and Figure 3. Figure 3 plots the spectrum of the intact preparation. The accompanying results report flavin extraction, thin-layer chromatography, the calculated FMN content and the proposed protein sites. | supports | The native MetF/MetV/RnfC2 complex purified without added flavins showed a spectral peak near 380 nm. Thin-layer chromatography identified FMN after acid precipitation of the protein. The authors calculated 1.9 mol FMN per mol of complex and proposed flavin-binding sites in MetF and RnfC2. The measurements did not localize either FMN to an individual chain. |
| recombinant-hdcr | PMID:34331557; Results, Par16 and Figs. 2–4. Compare BL21(DE3) ΔiscR and JM109(DE3) preparations, protein identification and separate directions of the activity assay. | supports | LC-MS/MS identified FdhF1, HycB1, HycB3 and His-tagged HydA2 in the active recombinant preparation. Maturation proteins were also present. Both recombinant preparations supported forward and reverse measurements. They do not establish native assembly. |
| hdcr-operon-rescue | PMID:37061584; Results, Par13–15, deletion, growth with added formate and complementation. Compare the discussion of synthetase genes in Par26 with Fig. 6B of Moon et al. | supports | The growth rescue supplied all seven genes together. The experiment implicates the operon without distinguishing alternative subunits. The lost transient pattern in the separate fhs2/fdhC study reflects persistent formate accumulation. |
| substrate-transcript-panel | PMID:33989450; Table 1, pp. 4217–4218 and transcript analysis p. 4224. Figs. 3–7, especially the paired deletion comparisons and the formate balance on p. 4223. | supports | Low but nonzero counts for fdhF1 and hycB1 are distinct from detection of an intact enzyme. The formate model balances hydrogenase, Rnf and ATP synthase with two reductive folate steps. Its coupling assumptions and gene assignments do not trace individual molecules. |
| assayed-dual-acceptors | PMID:22810230; Retained PMC text rendering, lines 117, 144, 195, 203 and 220–224. The cited copy contains the scientific text without figure pixels. | supports | The native preparation reduced one two-electron C. pasteurianum ferredoxin per NAD⁺. The 13-kDa band contained both HydC and HydD. The proposed role of HydD in assembly or stability remained untested. |
| hydabc-native-models | PMID:36811855; JATS body, size exclusion, cofactor analysis, HydB interface and Data availability. Compare the three A. woodii entries separately from the T. kivui reconstructions. | supports | The authors interpret the 306-kDa enzyme as a dimer of heterotrimers. They detected FMN and zinc in the preparation. The reduced coordinate assembly is incomplete relative to that interpretation. The A. woodii entries do not support transfer of the T. kivui mutant results. |
| rnf-proteoliposomes | PMID:33342435; Par21–Par27, Figs. 2–7. Compare constructs, immunoblots, peptide assignments, residual ATPase activity and ²²Na⁺ uptake. | supports | A second His tag at the RnfG C terminus distinguished the purification construct. MALDI-TOF did not identify E. ATP synthase components also appeared, without evidence of an intact active synthase in the preparation. The ionophore blocked NAD⁺-dependent uptake. |
| rnf-structural-measurements | PMID:40055346; Par8–Par14, Figs. 1–4 and Methods Par34 and Par36. Compare the reported iron content and the proposed two pumping strokes. | supports | The six chains carry eight RnfB and two RnfC tetranuclear centers and one shared RnfA/E binuclear center, consistent with 41.8 ± 1.5 iron per assembly. The authors describe RnfC FMN as noncovalent. The pumping sequence is a model. |
| vesicle-reversal | PMID:24045950; Results sec23 and Figs. 6–7. See also Discussion on the detection limit for ATP synthesis. | supports | ATP hydrolysis established the gradient in inverted membranes. With NADH the vesicle sodium content fell from 36 to 6 nmol/mg. Ferredoxin reduction depended on the gradient. ATP production directly coupled to forward Rnf activity was not detected here. |
| resting-atp | PMID:1837273; pp. 120–121, Figs. 1–3 and Discussion, intact resting cells. | supports | A sodium gradient elicited transient ATP formation. Separate pH and voltage tests preclude treating this as an isolated-enzyme specificity measurement. |
| early-atpase | PMID:8033902; Table 2 on p. 279 and Fig. 6 on p. 281. Compare peptide assignments and transport with the later complete preparation. | supports | The unassigned 19-kDa sequence agrees with the delta N terminus at its seven specified positions. The beta match is internal. ATP-dependent sodium uptake is visible despite a discrepancy between the ionophore labels on the graph and in the caption. |
| intact-atpase | PMID:17555523; pp. 3422–3425, Figs. 1–5, complete DSM 1030 enzyme and reconstituted ATP formation. | supports | The 18-kDa band contained a and b. Antibodies distinguished the c subunit classes. Hydrolysis responded to sodium and lithium. In the synthesis assay a sodium concentration difference alone was insufficient. The authors report that voltage, sodium and ADP were required. |
| ring-mass-spectra | PMID:18355313; pp. 2002–2004 and Fig. 4A–B, intact and dissociated rotor from native enzyme. | supports | The intact ring mass was 93.5 ± 0.1 kDa. Fragment spectra supported one c₁ and nine c₂/₃. The authors derived a coupling estimate of 3.3 per ATP. This is not a direct measurement of an in vivo ratio. |
| ring-sodium-sites | PMID:25381992; P5 and P9–P10. Compare the two interfaces to c₁ with the potential internal site near Gln162. | supports | Eight interfaces between single hairpins and both external interfaces of the double hairpin bind sodium. The putative internal site lacks sodium. The paper infers ten ions per turn. |
| distinguishable-rotor-constructs | PMID:26613566; pp. 512–516, 518, Figs. 3, 5 and 6, DK8 expression, c deletions and separately marked c₂ or c₃. | supports | Loss of c₁ left measurable hydrolysis and less than one percent of reference sodium transport. The c₂ fraction of 92.43 ± 1.05% derives from distinguishable recombinant chains. The native c₂/₃ sequence does not distinguish the genes. |
| gamma-loop-control | PMID:30791207; Figs. 1–6, pp. 1896–1903, especially the alignment, mutant gel, hydrolysis and two proteoliposome readouts. | supports | The loop deletion retained hydrolysis but lost ATP synthesis and sodium transport. The alignment and cloning text agree with Thr201 in P50005. The Fig. 5 model caption gives Ile instead. The DK8 comparison cannot establish residue-specific contacts in native enzyme. |
| sequence-versions-hydc | NCBIProtein:WP_052307096.1; Original paired GenPept XML, definitions, organism, length, sequence and CDS data for WP_052307096.1 and AFA49454.1. | supports | Residues 28–156 of the species-level RefSeq protein match the full DSM 1030 translation, which carries the locus tag Awo_c27010. The broader family name on RefSeq alone does not identify a hydrogenase. |
| strain-proteome-recheck | PMID:34537366; PXD026569, 3,546 search sequences, peptide and group tables, raw-file summary and sample key. Check direct MS/MS labels for each of 15 runs, excluding identifications only by matching. | supports | Peptides 361, 718 and 4281 support the HydC extension. The last spans the short start. Of 52 Fhs1 and 51 Fhs2 peptide sequences, 49 coincide. The remaining three and two respectively distinguish the two search proteins. Native FdhF1 still lacks a distinguishing peptide. |
| branch-anchors | WikiPathways:WP5019; GPML groups dd6ca, a21fc and fd7ba. Compare idf316bff7, idc0b1edcc, a0163, bf047 and the other connectors at f6783 and fc73f. | supports | The two membrane groups lack GraphIds. The unarrowed cyclohydrolase connector depicts dihydrogen. The directional equation requires a proton instead. The transfer and synthesis anchors account for the aggregate corrinoid step. |
| direction-46801 | RHEA:46801; Rhea RDF release 142, directional entry 46801, side groups, participant locations, counts and compound accessions. | supports | Ferredoxin oxidation drives the reference outward sodium movement. |
| direction-46802 | RHEA:46802; Rhea RDF release 142, directional entry 46802, side groups, participant locations, counts and compound accessions. | supports | The inverse direction consumes NADH and reduces the formal ferredoxin units. |
| direction-58157 | RHEA:58157; Rhea RDF release 142, directional entry 58157, side groups, participant locations, counts and compound accessions. | supports | ATP hydrolysis is paired with four outward sodium ions in this equation. |
| direction-58158 | RHEA:58158; Rhea RDF release 142, directional entry 58158, side groups, participant locations, counts and compound accessions. | supports | The opposite direction pairs inward sodium with ATP synthesis. Four is the reference coefficient, distinct from estimates based on the A. woodii rotor. |
| coordinates-4bem | DOI:10.2210/pdb4bem/pdb; entity_poly, struct_ref_seq, assembly and atom_site, chains A–J, residue 201 sodium positions and oxygen contacts. | supports | Nine complete 82-residue chains and one 182-residue chain match the DSM 1030 entries. Each modeled Na⁺ has four protein oxygen neighbors and a water oxygen within 2.5 Å. Gln162 OE1 in chain J is 9.16 Å from its nearest modeled sodium. |
| coordinates-9eri | DOI:10.2210/pdb9eri/pdb; entity_poly, struct_ref_seq, atom_site, struct_conn and assembly, author chains A–E and G. Compare the iron distances to the four A/E cysteine sulfurs. | supports | NADH-treated, no sodium sites. The single C501 FMN and C502 NAD entries have unusual covalent linkage records that the other models do not reproduce. The fitted ion count does not give the transported amount. |
| coordinates-9erj | DOI:10.2210/pdb9erj/pdb; entity_poly, struct_ref_seq, atom_site, struct_conn and assembly, author chains A–E and G. Compare the iron distances to the four A/E cysteine sulfurs. | supports | Ferredoxin state 2, three modeled sodium positions. Both RnfD and RnfG have threonine-linked FMN. The fitted ion count does not give the transported amount. |
| coordinates-9erk | DOI:10.2210/pdb9erk/pdb; entity_poly, struct_ref_seq, atom_site, struct_conn and assembly, author chains A–E and G. Compare the iron distances to the four A/E cysteine sulfurs. | supports | Ferredoxin consensus, seven modeled sodium positions. A single FES site has close contacts to all four coordinating cysteines in chains A and E. The fitted ion count does not give the transported amount. |
| coordinates-9erl | DOI:10.2210/pdb9erl/pdb; entity_poly, struct_ref_seq, atom_site, struct_conn and assembly, author chains A–E and G. Compare the iron distances to the four A/E cysteine sulfurs. | supports | Apo preparation, three modeled sodium positions. The absence of a nucleotide does not entail loss of the prosthetic groups. The fitted ion count does not give the transported amount. |
| coordinates-8a5e | DOI:10.2210/pdb8a5e/pdb; entity_poly, struct_ref_seq, atom_site, struct_conn, assembly and EM reconstruction metadata. | supports | The reduced model has two HydA chains, A and D, and one each of B and C. Chain C contains all 156 residues. D is not HydD. |
| coordinates-7q4w | DOI:10.2210/pdb7q4w/pdb; entity_poly, struct_ref_seq, atom_site, struct_conn, assembly and EM reconstruction metadata. | supports | In the symmetric oxidized model both C and G have coordinates for positions 1–129 of the 156-residue polymer. Those are not positions 28–156 covered by H6LFG7. |
| coordinates-7q4v | DOI:10.2210/pdb7q4v/pdb; entity_poly, struct_ref_seq, atom_site, struct_conn, assembly and EM reconstruction metadata. | supports | The asymmetric file models the full C and B chains but parts of G and F. Only chain B models the flexible N-terminal FES site. The file reports 4.7 Å where the article gives 4.5 Å. |
| seq-h6lc27 | UniProtKB:H6LC27; UniProtKB results[3], primary accession, organism, genes, protein description, cross-references and sequence. | supports | RnfB maps to Awo_c22010 in DSM 1030 with 333 residues. The seven-site annotation differs from the eight structural groups. |
| seq-h6lc28 | UniProtKB:H6LC28; UniProtKB results[4], primary accession, organism, genes, protein description, cross-references and sequence. | supports | RnfA maps to Awo_c22020 in DSM 1030 with 192 residues. The structural polymer omits the terminal glycine. |
| seq-h6lc29 | UniProtKB:H6LC29; UniProtKB results[5], primary accession, organism, genes, protein description, cross-references and sequence. | supports | RnfE maps to Awo_c22030 in DSM 1030 with 196 residues. The coordinates identify this chain despite the earlier negative mass fingerprint. |
| seq-h6lc30 | UniProtKB:H6LC30; UniProtKB results[2], primary accession, organism, genes, protein description, cross-references and sequence. | supports | RnfG maps to Awo_c22040 in DSM 1030 with 207 residues. Author chain G maps to label chain F. |
| seq-h6lc31 | UniProtKB:H6LC31; UniProtKB results[0], primary accession, organism, genes, protein description, cross-references and sequence. | supports | RnfD maps to Awo_c22050 in DSM 1030 with 318 residues. Structural evidence distinguishes the riboflavin and FMN sites. |
| seq-h6lc32 | UniProtKB:H6LC32; UniProtKB results[1], primary accession, organism, genes, protein description, cross-references and sequence. | supports | RnfC maps to Awo_c22060 in DSM 1030 with 443 residues. This is membrane-complex RnfC, distinct from RnfC2 in soluble MTHFR. |
| seq-h6lfs9 | UniProtKB:H6LFS9; UniProtKB results[9], primary accession, organism, genes, protein description, cross-references and sequence. | supports | AtpB maps to Awo_c02150 in DSM 1030 with 221 residues. The exact sequence matches its proteomics search entry. |
| seq-h6lft0 | UniProtKB:H6LFT0; UniProtKB results[4], primary accession, organism, genes, protein description, cross-references and sequence. | supports | AtpE1 maps to Awo_c02160 in DSM 1030 with 182 residues. The exact sequence matches its proteomics search entry. |
| seq-h6lft2 | UniProtKB:H6LFT2; UniProtKB results[5], primary accession, organism, genes, protein description, cross-references and sequence. | supports | AtpE2/3 maps to Awo_c02170, Awo_c02180 in DSM 1030 with 82 residues. One sequence corresponds to two loci and nine chains of 4BEM. |
| seq-h6lft3 | UniProtKB:H6LFT3; UniProtKB results[10], primary accession, organism, genes, protein description, cross-references and sequence. | supports | AtpF maps to Awo_c02190 in DSM 1030 with 169 residues. The exact sequence matches its proteomics search entry. |
| seq-h6lft4 | UniProtKB:H6LFT4; UniProtKB results[11], primary accession, organism, genes, protein description, cross-references and sequence. | supports | AtpH maps to Awo_c02200 in DSM 1030 with 180 residues. The exact sequence matches its proteomics search entry. |
| seq-p50000 | UniProtKB:P50000; UniProtKB results[3], primary accession, organism, genes, protein description, cross-references and sequence. | supports | AtpA maps to Awo_c02210 in DSM 1030 with 502 residues. The exact sequence matches its proteomics search entry. |
| seq-p50005 | UniProtKB:P50005; UniProtKB results[1], primary accession, organism, genes, protein description, cross-references and sequence. | supports | AtpG maps to Awo_c02220 in DSM 1030 with 302 residues. The segment at 195–211 contains Thr201. |
| seq-p50002 | UniProtKB:P50002; UniProtKB results[0], primary accession, organism, genes, protein description, cross-references and sequence. | supports | AtpD maps to Awo_c02230 in DSM 1030 with 466 residues. The exact sequence matches its proteomics search entry. |
| seq-p50009 | UniProtKB:P50009; UniProtKB results[2], primary accession, organism, genes, protein description, cross-references and sequence. | supports | AtpC maps to Awo_c02240 in DSM 1030 with 133 residues. The exact sequence matches its proteomics search entry. |
| seq-h6lb46 | UniProtKB:H6LB46; UniProtKB results[0], primary accession, organism, genes, protein description, cross-references and sequence. | supports | Fhs2 maps to Awo_c08040 in DSM 1030 with 559 residues. The exact sequence matches its proteomics search entry. |
| seq-q9rmb3 | UniProtKB:Q9RMB3; UniProtKB batch for GPML a21fc, accession Q9RMB3, gene, organism and sequence. | supports | AtpH agrees with H6LFT4. The map accession is scoped to taxon 33952. |
| seq-q9rmb4 | UniProtKB:Q9RMB4; UniProtKB batch for GPML a21fc, accession Q9RMB4, gene, organism and sequence. | supports | The 184-residue AtpF differs from the 169-residue DSM 1030 record. The map accession is scoped to taxon 33952. |
| seq-q9rmb5 | UniProtKB:Q9RMB5; UniProtKB batch for GPML a21fc, accession Q9RMB5, gene, organism and sequence. | supports | The GPML AtpE maps to the double-hairpin c₁ protein. The map accession is scoped to taxon 33952. |
| seq-q9rmb6 | UniProtKB:Q9RMB6; UniProtKB batch for GPML a21fc, accession Q9RMB6, gene, organism and sequence. | supports | The 220-residue AtpB differs from the 221-residue DSM 1030 record. The map accession is scoped to taxon 33952. |
| operon-supplement | https://pmc-oa-opendata.s3.amazonaws.com/PMC10284823.1/41396_2023_1411_MOESM1_ESM.pdf; Supplement to PMID:37061584, PDF pp. 2–4. Table S1, Fig. S1A–C and Fig. S2A–D. Filled circles mark wild type, triangles the deletion and squares the complemented strain. | supports | The seven genes were removed together. Added formate restored growth on fructose or H₂ plus CO₂. Complementation restored growth in all four comparisons, with later increases than wild type on fructose. The deletion strain still grew on glycine betaine. |
| hdcr-figure-panels | https://pmc.ncbi.nlm.nih.gov/articles/PMC8390402/; Original Figures 2–4 and the bundled image manifest. See the composite HycB1/3 label in Fig. 2 and separate comparison plots in Figs. 3 and 4. | supports | The grouped band label alone does not identify both proteins. The results text lists them separately. The enzyme measurements concern two recombinant preparations, with different panels for each direction. |
| rnf-transport-panels | https://pmc.ncbi.nlm.nih.gov/articles/PMC7751120/; Original Figures 1–7 with manifest. Compare the native complex and subunit analysis with the activity and sodium transport controls. | supports | Electron transfer coupled to sodium uptake is supported for the reconstituted complex. The earlier weak or missing subunit identification is distinct from the later direct structural assignments. |
| rnf-structure-panels | https://pmc.ncbi.nlm.nih.gov/articles/PMC11889175/; Original Figures 1–4 and manifest, including chain assignments, flavin and iron sites, conformational alternatives and the sodium pathway. | supports | The RnfA and E site is shared. The depicted cofactors and the proposed sequence of conformational changes have different evidence. The four coordinate sets differ in coverage and ligand placement. |

## Limits And Additional Notes

- The original 1984 article remains available here only through its author abstract. The unreviewed 301-residue UniProt assignment and 33-kDa major band do not establish a sequence correspondence.
- The 2015 negative NADPH result applies to purified MTHFR. Its coupled Figure 5 assayed NAD+ and does not rank the dinucleotide preferences of the enriched dehydrogenase.
- The 2018 rates refer to complete cell extracts. The source assigns a locus to transcripts and does not give a purified, sequence-identified Awo_c09280 cofactor comparison.
- Expression calls vary with the sampled conditions and analysis. Neither HycB1 occurrence nor the operon rescue identifies a native FdhF1 complex. The recombinant preparation contains additional maturation proteins.
- The PXD026569 analysis used authors’ reported search results. Counting distinguishable peptides does not estimate abundance across different proteins or establish composition of a purified enzyme preparation. The manuscript’s physiological flux model is not used as an experimental reaction measurement.
- Figure 3 and the FMN measurement concern the intact native enzyme. The sequence-site assignments do not establish which subunit carries a particular flavin or the amount bound to either subunit.
- Formate utilization and two distinct peptides support an Fhs2 role. The growth and metabolite curves do not isolate its catalysis. Loss of the transient formate pattern in the double mutant reflects persistent accumulation in Fig. 6B.
- HydC sequence length and HydD associations depend on the source and preparation. Shared rotor sequences do not distinguish the two coding loci. The membrane complex in the deposited structures is distinct from the soluble RnfC2-containing enzyme.
- Ferredoxin and NADH allocations and the two proposed ATP supplies are common-pool predictions. Directional equation coefficients are formal. Ring occupancy, transport measurements and the formate model do not imply one universal coupling ratio. The adapted CO-growth observations retain their original scope.
- The whole-operon rescue did not distinguish the two HDCR paralog pairs. The recombinant and native protein preparations are separate evidence. The historical NAD-dependent dehydrogenase lacks a sequence link.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T041727Z-woodii-folate-and-energy-coupling
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of Acetogenesis
started_at: '2026-12-19T04:17:22.861141Z'
finished_at: '2026-12-19T04:17:27.053804Z'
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
summary: The A. woodii graph separates native and recombinant HDCR, adds a second
  predicted formyl-THF synthetase, and connects hydrogenase, Rnf and sodium-dependent
  ATP synthesis. The historical dehydrogenase identity and the alternative native
  HDCR remain unresolved.
source:
  git_revision: d9ed5c4ba98ad58b13d6cece0005051e456b2347
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: e240aeaf81066e51df2016fc9fde2bdb720c81aa75b3e3f714c71bf5394f276b
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 2579f83ff5e66735eeefd70018ef093db18f83285db92b66f01c99746a9aa36a
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 1bee30ff579ad25c1adce8f3c5ff58dd1484661e2a2ce2c43c50b1ffda87a8e4
    role: context
  - path: data/pathways/acetogenesis.yaml
    sha256: 20b065a09c228af415756674a3224e028aa5532ade3eb05ef86d511d4abe399a
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-energy-application.json
    sha256: a511f126d93ae2b6239a5cd969f6e8b97091ff3427e640d2d39e21927e8bd11c
    role: context
  - path: reviews/structured/20261215T214147Z-woodii-native-and-alternate-catalysts/review.yaml
    sha256: ede66cecc93826deea187eb61f1b4130f91407420995d7cda47f453b0ebc67d8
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
- target_id: WikiPathways:WP5019
  path: data/pathways/acetogenesis.yaml
  label: Acetogenesis
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/acetogenesis.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - WikiPathways:WP5019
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
  - WikiPathways:WP5019
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP5019
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-energy-release-1218/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-energy-release-1218/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP5019
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP5019
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP5019
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP5019
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP5019
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP5019
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - WikiPathways:WP5019
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 7551.48s (2:05:51)
  target_ids:
  - WikiPathways:WP5019
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - WikiPathways:WP5019
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/acetogenesis.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-19T04:17:27.053804Z'
  support: supports
  snapshot_sha256: 20b065a09c228af415756674a3224e028aa5532ade3eb05ef86d511d4abe399a
  summary: The record has 186 top-level edges and 88 references. The graph distinguishes
    measured subunit composition from whole-operon rescue, individual peptide calls
    and electronic annotation. Directional carrier balances preserve the sodium gradient
    and reverse membrane experiment. Separate evidence supports each formal connection,
    with common-pool assignments marked as predictions.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261215T214147Z-woodii-native-and-alternate-catalysts/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-19T04:17:27.053804Z'
  support: context_only
  snapshot_sha256: ede66cecc93826deea187eb61f1b4130f91407420995d7cda47f453b0ebc67d8
  summary: Retain the major protein assignment finding. The recombinant HDCR and the
    native operon comparison narrow the evidence gap without resolving native paralog
    use. The historical dehydrogenase remains unassigned.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for WikiPathways:WP5019
  locator: .temp/causal-graphs-2026-12-10/microbial-energy-release-1218/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/microbial-energy-release-1218/final-output-checks.json
  accessed_at: '2026-12-19T04:17:27.053804Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. Other records and mappings are unchanged.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/microbial-energy-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings, implementation scope and source-access limits.
  accessed_at: '2026-12-19T04:17:27.053804Z'
  support: supports
  snapshot_sha256: a511f126d93ae2b6239a5cd969f6e8b97091ff3427e640d2d39e21927e8bd11c
  summary: The graph distinguishes measured subunit composition from whole-operon
    rescue, individual peptide calls and electronic annotation. Directional carrier
    balances preserve the sodium gradient and reverse membrane experiment. Separate
    evidence supports each formal connection, with common-pool assignments marked
    as predictions.
- evidence_id: folate-kinetics
  kind: primary_source
  reference: PMID:6608524 https://pubmed.ncbi.nlm.nih.gov/6608524/
  locator: Europe PMC author abstract, kinetics and enzyme properties.
  support: supports
  snapshot_sha256: 8b50bdf90ea4498473e5adaf47104cc45278616db3f6b7f73fc8ac4175c83ff3
  summary: The purified A. woodii enzyme reduced methenyl-THF with NADH and oxidized
    methylene-THF with NAD+. The abstract gives Km values for NAD, NADH and the folates,
    and reports no cyclohydrolase activity in this preparation. The original comparative
    NADP(H) data and protein sequence remain unverified.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: folate-preparations
  kind: primary_source
  reference: PMID:25733614 https://pubmed.ncbi.nlm.nih.gov/25733614/
  locator: Original PMC HTML. Experimental methods, MTHF-DH activity assay. Results,
    electron-donor experiment for purified MTHFR and final paragraph on stimulation
    of methyl-THF oxidation. Figure 5.
  support: supports
  snapshot_sha256: 5ed710896af8baec495b404fd1738ab93b24a13ca2cce1b5074a428683213d7e
  summary: The separate enriched dehydrogenase fraction oxidized methylene-THF with
    NAD+ and had a major band near 33 kDa. The coupled assay used this fraction with
    purified MTHFR to oxidize methyl-THF and reduce NAD+. The negative NADPH result
    concerns purified MTHFR in the separate electron-donor experiment.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: woodii-extracts
  kind: primary_source
  reference: PMID:30003650 https://publikationen.ub.uni-frankfurt.de/files/54776/kremp_2018_postprint.pdf
  locator: Institutional PDF, Results p. 4371, right column. Strain and cell-extract
    preparation pp. 4380–4381. Enzyme assays p. 4381.
  support: supports
  snapshot_sha256: 8039afeb8cd7d50cebb8e2589bf8f858f7840955cf8828320486c6cada8135a0
  summary: Kremp et al. associate methylene-THF dehydrogenase transcripts with Awo_c09280
    and report activities of 11.9 and 12.7 U/mg in native extracts from fructose-
    and methanol-grown DSMZ 1030, respectively. The assay monitored methylene-THF-dependent
    reduction of 1 mM NAD+. These extract measurements do not isolate activity of
    a sequence-identified protein.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: locus-identity
  kind: database
  reference: UniProtKB:H6LBX6 https://rest.uniprot.org/uniprotkb/H6LBX6.json
  locator: Exact unreviewed entry, primaryAccession, genes[0].orderedLocusNames, sequence,
    proteinDescription, annotation attribution.
  support: supports
  snapshot_sha256: cddefdbe1e0c4b2919ff5132cc4591a8029d7cfd256ed846cbffb50d200d9ba9
  summary: H6LBX6 is the 301-residue Awo_c09280 product with predicted mass 32,784
    Da. The bifunctional NADP/cyclohydrolase annotation has homology-based evidence.
    Mass agreement with an enriched band cannot establish sequence identity.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: conditional-hdcr-expression
  kind: primary_source
  reference: PMID:34313456 https://pmc.ncbi.nlm.nih.gov/articles/PMC8407422/
  locator: NCBI JATS, Results, Genome-scale determination of translation levels. First
    HDCR comparison at Fig. 1B and Text S1. Growth conditions and profiling methods.
  support: supports
  snapshot_sha256: a1c986818d93a9ef5b9618d89cef9e48294fa8737bceee980b91fdfc95a264c6
  summary: The authors classified fdhF1 and hycB1 as unexpressed at transcript and
    ribosome-profiling levels in both fructose- and H2/CO2-grown cells. Other HDCR
    genes showed higher transcription and translation under H2/CO2. The experiment
    does not measure assembly or establish protein absence under other conditions.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: purified-hdcr
  kind: primary_source
  reference: PMID:26833643 https://pubmed.ncbi.nlm.nih.gov/26833643/
  locator: Original Wiley PDF, Results, p. 1312 and Fig. 1A on p. 1313.
  support: supports
  snapshot_sha256: 8b5519b0a938a1d6495dcce485d0017c3d6b6c3ea1aa7db2bae3dd76dd487e60
  summary: The native heterotrophic preparation contains four subunits. Fig. 1A identifies
    FdhF2, HycB2, HycB3 and HydA2. The study discusses FdhF1 as a possible alternative.
    No FdhF1/HycB1 complex was isolated in the inspected preparation.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: diagram-catalysts
  kind: database
  reference: WikiPathways:WP5019 https://raw.githubusercontent.com/wikipathways/wikipathways-assets/main/pathways/WP5019/WP5019.gpml
  locator: Exact original GPML id192c7b4a, cffef, id58e440b7 and ide2e37f0.
  support: supports
  snapshot_sha256: 6e9813b9ec10cf602774230591614b93cc000004b2c91e241ab253239f47924a
  summary: The source assigns FolD on the methenyl-to-methylene step and proposes
    FdhF1/HycB1 in a separate alternative HDCR. These source assertions identify the
    scope of each retained positive edge.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: proteome-affiliation
  kind: database
  reference: PMID:34537366
  locator: PXD026569 project and published original sample and search tables. PRIDE
    project reference lists PMID 34537366.
  snapshot_sha256: 545a61e0d04075ba50e09bd15c2731cb46ab52d1cf6e1944d13ca50556be086f
  summary: The deposited sample key covers five conditions. The raw-file summary links
    experiment D8 to sample key D88. Protein groups and peptide records measure peptide-level
    evidence in separate cultures; they do not measure assembly.
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: proteome-isoforms
  kind: primary_source
  reference: PMID:34537366
  locator: PXD026569 proteinGroups.txt and peptides.txt. WP_014355214.1/215.1/216.1
    and deposited RefSeq search FASTA.
  snapshot_sha256: faffbb70d678d1c43be5908335b650947a5c2908dc392c3e982dd42a185e8dcb
  summary: FdhF1 has three assigned peptide sequences. Two are directly shared with
    FdhF2 and the third differs only in isobaric leucine/isoleucine positions. HycB1
    has one distinguishing peptide with eight tandem assignments. Different runs contain
    the independently distinguishable peptides of the four isolated subunits.
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: proteome-fold
  kind: primary_source
  reference: PMID:34537366
  locator: PXD026569 WP_014355322.1, peptides.txt and proteinGroups.txt. Whole-sequence
    comparison against UniProt H6LBX6 and original search FASTA.
  snapshot_sha256: faffbb70d678d1c43be5908335b650947a5c2908dc392c3e982dd42a185e8dcb
  summary: FolD has 28 distinguishing peptides across the dataset with 72.8% protein-group
    sequence coverage. Distinguishing tandem evidence occurs in each of fifteen sample
    runs. The modern proteome neither measures cofactor specificity nor assigns the
    older purification.
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: fructose-transcripts
  kind: primary_source
  reference: PMID:37150590
  locator: Original article Table 1, fructose-grown wild type and ∆metVF; Methods,
    harvest at OD600 0.2.
  snapshot_sha256: 8645c008b81bdd681fea7faa6fa38ead326598f6af73ae02b04dcad6bd90c614
  summary: Table 1 reports 256, 44 and 11,292 wild-type counts for fdhF1, hycB1 and
    folD, respectively. The deletion sample gave 280, 38 and 48,052. These counts
    are distinct from threshold calls in earlier transcript and ribosome profiling
    and from the later-inspected peptide data.
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: state-or-assignment-observation
  kind: primary_source
  reference: PMID:34537366
  locator: PXD026569, MaxQuant proteinGroups.txt and peptides.txt paired to the deposited
    FASTA; DSM1030 whole-cell material in the 5-member community.
  summary: Twenty-eight sequence-distinguishing peptides identify the Awo_c09280 product
    in whole-cell material. Protein expression does not determine the sequence of
    the historical enzyme preparation.
  snapshot_sha256: 600c4aff34606af0d6bf8c2d03bbf15cd1b92a9c41fa937bda1075ace910a340
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: explicit-source-predictions
  kind: database
  reference: WikiPathways:WP5019
  locator: GPML directed catalyst links for FdhF1 and HycB1 to idee9950c3.
  summary: The source proposes two alternative HDCR protein assignments. The purified
    complex used different paralogs.
  snapshot_sha256: 6e9813b9ec10cf602774230591614b93cc000004b2c91e241ab253239f47924a
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: mthfr-intact-fmn-sites
  kind: primary_source
  reference: PMID:25733614 https://pubmed.ncbi.nlm.nih.gov/25733614/
  locator: Results, “Basic biochemical properties of the MTHFR of A. woodii,” first
    paragraph and Figure 3. Figure 3 plots the spectrum of the intact preparation.
    The accompanying results report flavin extraction, thin-layer chromatography,
    the calculated FMN content and the proposed protein sites.
  support: supports
  snapshot_sha256: 5ed710896af8baec495b404fd1738ab93b24a13ca2cce1b5074a428683213d7e
  summary: The native MetF/MetV/RnfC2 complex purified without added flavins showed
    a spectral peak near 380 nm. Thin-layer chromatography identified FMN after acid
    precipitation of the protein. The authors calculated 1.9 mol FMN per mol of complex
    and proposed flavin-binding sites in MetF and RnfC2. The measurements did not
    localize either FMN to an individual chain.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: recombinant-hdcr
  kind: primary_source
  reference: PMID:34331557
  locator: Results, Par16 and Figs. 2–4. Compare BL21(DE3) ΔiscR and JM109(DE3) preparations,
    protein identification and separate directions of the activity assay.
  snapshot_sha256: 04ca80afc85ae129299ae0329810f557f33c2f447d38d94a19987d8e4f708d1d
  support: supports
  summary: LC-MS/MS identified FdhF1, HycB1, HycB3 and His-tagged HydA2 in the active
    recombinant preparation. Maturation proteins were also present. Both recombinant
    preparations supported forward and reverse measurements. They do not establish
    native assembly.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: hdcr-operon-rescue
  kind: primary_source
  reference: PMID:37061584
  locator: Results, Par13–15, deletion, growth with added formate and complementation.
    Compare the discussion of synthetase genes in Par26 with Fig. 6B of Moon et al.
  snapshot_sha256: b3d1e2b2b3af1a592ee63cda8cbac135055b10e62c90fb9d06170d05fbb34038
  support: supports
  summary: The growth rescue supplied all seven genes together. The experiment implicates
    the operon without distinguishing alternative subunits. The lost transient pattern
    in the separate fhs2/fdhC study reflects persistent formate accumulation.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: substrate-transcript-panel
  kind: primary_source
  reference: PMID:33989450
  locator: Table 1, pp. 4217–4218 and transcript analysis p. 4224. Figs. 3–7, especially
    the paired deletion comparisons and the formate balance on p. 4223.
  snapshot_sha256: dc40993caf14784947672aff5f43d3942e64c02079ac3136bbb487915e46b82c
  support: supports
  summary: Low but nonzero counts for fdhF1 and hycB1 are distinct from detection
    of an intact enzyme. The formate model balances hydrogenase, Rnf and ATP synthase
    with two reductive folate steps. Its coupling assumptions and gene assignments
    do not trace individual molecules.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: assayed-dual-acceptors
  kind: primary_source
  reference: PMID:22810230
  locator: Retained PMC text rendering, lines 117, 144, 195, 203 and 220–224. The
    cited copy contains the scientific text without figure pixels.
  snapshot_sha256: cbbe21075f84f51f73dc804c53158247cd009104f412faccec673364de21df5e
  support: supports
  summary: The native preparation reduced one two-electron C. pasteurianum ferredoxin
    per NAD⁺. The 13-kDa band contained both HydC and HydD. The proposed role of HydD
    in assembly or stability remained untested.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: hydabc-native-models
  kind: primary_source
  reference: PMID:36811855
  locator: JATS body, size exclusion, cofactor analysis, HydB interface and Data availability.
    Compare the three A. woodii entries separately from the T. kivui reconstructions.
  snapshot_sha256: f5ecda2198d8aa7a337569177d7f96d46fe95418a81930971c939cc03168562a
  support: supports
  summary: The authors interpret the 306-kDa enzyme as a dimer of heterotrimers. They
    detected FMN and zinc in the preparation. The reduced coordinate assembly is incomplete
    relative to that interpretation. The A. woodii entries do not support transfer
    of the T. kivui mutant results.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: rnf-proteoliposomes
  kind: primary_source
  reference: PMID:33342435
  locator: Par21–Par27, Figs. 2–7. Compare constructs, immunoblots, peptide assignments,
    residual ATPase activity and ²²Na⁺ uptake.
  snapshot_sha256: 08b8457eea90b965b5c6881a6f0946fd615b581807d35f268f4329e0fe43cf04
  support: supports
  summary: A second His tag at the RnfG C terminus distinguished the purification
    construct. MALDI-TOF did not identify E. ATP synthase components also appeared,
    without evidence of an intact active synthase in the preparation. The ionophore
    blocked NAD⁺-dependent uptake.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: rnf-structural-measurements
  kind: primary_source
  reference: PMID:40055346
  locator: Par8–Par14, Figs. 1–4 and Methods Par34 and Par36. Compare the reported
    iron content and the proposed two pumping strokes.
  snapshot_sha256: e46c2464b5fdfbb95fb0bb59c1bf88bb45379a466412e7731540e342d16e0896
  support: supports
  summary: The six chains carry eight RnfB and two RnfC tetranuclear centers and one
    shared RnfA/E binuclear center, consistent with 41.8 ± 1.5 iron per assembly.
    The authors describe RnfC FMN as noncovalent. The pumping sequence is a model.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: vesicle-reversal
  kind: primary_source
  reference: PMID:24045950
  locator: Results sec23 and Figs. 6–7. See also Discussion on the detection limit
    for ATP synthesis.
  snapshot_sha256: 07b887b75a5bb7307b1695c0a8279e2aceaf460ac0698b99e05633e014ae7150
  support: supports
  summary: ATP hydrolysis established the gradient in inverted membranes. With NADH
    the vesicle sodium content fell from 36 to 6 nmol/mg. Ferredoxin reduction depended
    on the gradient. ATP production directly coupled to forward Rnf activity was not
    detected here.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: resting-atp
  kind: primary_source
  reference: PMID:1837273
  locator: pp. 120–121, Figs. 1–3 and Discussion, intact resting cells.
  snapshot_sha256: d0862a720dfd3e2c1f1ad84a779ddd1497039b09b8d69d312df91a688e5d711b
  support: supports
  summary: A sodium gradient elicited transient ATP formation. Separate pH and voltage
    tests preclude treating this as an isolated-enzyme specificity measurement.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: early-atpase
  kind: primary_source
  reference: PMID:8033902
  locator: Table 2 on p. 279 and Fig. 6 on p. 281. Compare peptide assignments and
    transport with the later complete preparation.
  snapshot_sha256: 1020355a34caf409a11c0edc4cf62567894e79455a0dd488533faf3f5161dafb
  support: supports
  summary: The unassigned 19-kDa sequence agrees with the delta N terminus at its
    seven specified positions. The beta match is internal. ATP-dependent sodium uptake
    is visible despite a discrepancy between the ionophore labels on the graph and
    in the caption.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: intact-atpase
  kind: primary_source
  reference: PMID:17555523
  locator: pp. 3422–3425, Figs. 1–5, complete DSM 1030 enzyme and reconstituted ATP
    formation.
  snapshot_sha256: 5b17fb77e1c28110a23e43a560c5f65f4d3a71c487a2e8e18a6ce27214e2ecaf
  support: supports
  summary: The 18-kDa band contained a and b. Antibodies distinguished the c subunit
    classes. Hydrolysis responded to sodium and lithium. In the synthesis assay a
    sodium concentration difference alone was insufficient. The authors report that
    voltage, sodium and ADP were required.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: ring-mass-spectra
  kind: primary_source
  reference: PMID:18355313
  locator: pp. 2002–2004 and Fig. 4A–B, intact and dissociated rotor from native enzyme.
  snapshot_sha256: 6e06bf112c0882608a7fb29c5911d66ccbf8444860cc4bf7b3ee31777c31fcb7
  support: supports
  summary: The intact ring mass was 93.5 ± 0.1 kDa. Fragment spectra supported one
    c₁ and nine c₂/₃. The authors derived a coupling estimate of 3.3 per ATP. This
    is not a direct measurement of an in vivo ratio.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: ring-sodium-sites
  kind: primary_source
  reference: PMID:25381992
  locator: P5 and P9–P10. Compare the two interfaces to c₁ with the potential internal
    site near Gln162.
  snapshot_sha256: 24846ad6f9b3688c321d275391046f6b6715ae24dec283c0c3e42625d0b7a5ea
  support: supports
  summary: Eight interfaces between single hairpins and both external interfaces of
    the double hairpin bind sodium. The putative internal site lacks sodium. The paper
    infers ten ions per turn.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: distinguishable-rotor-constructs
  kind: primary_source
  reference: PMID:26613566
  locator: pp. 512–516, 518, Figs. 3, 5 and 6, DK8 expression, c deletions and separately
    marked c₂ or c₃.
  snapshot_sha256: a700e27ffc36c479ccc95d8a605caebd24e8127723e79b489bc990006d3c7097
  support: supports
  summary: Loss of c₁ left measurable hydrolysis and less than one percent of reference
    sodium transport. The c₂ fraction of 92.43 ± 1.05% derives from distinguishable
    recombinant chains. The native c₂/₃ sequence does not distinguish the genes.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: gamma-loop-control
  kind: primary_source
  reference: PMID:30791207
  locator: Figs. 1–6, pp. 1896–1903, especially the alignment, mutant gel, hydrolysis
    and two proteoliposome readouts.
  snapshot_sha256: d191fd03d197d54bfce000242caba8b59014119f621b3b6c4d39c11b120bcb38
  support: supports
  summary: The loop deletion retained hydrolysis but lost ATP synthesis and sodium
    transport. The alignment and cloning text agree with Thr201 in P50005. The Fig.
    5 model caption gives Ile instead. The DK8 comparison cannot establish residue-specific
    contacts in native enzyme.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: sequence-versions-hydc
  kind: database
  reference: NCBIProtein:WP_052307096.1
  locator: Original paired GenPept XML, definitions, organism, length, sequence and
    CDS data for WP_052307096.1 and AFA49454.1.
  snapshot_sha256: 0acd426ce5e1e672fa265c93476a30de5fa2d50bdb345d4566e7fe22f220d208
  support: supports
  summary: Residues 28–156 of the species-level RefSeq protein match the full DSM
    1030 translation, which carries the locus tag Awo_c27010. The broader family name
    on RefSeq alone does not identify a hydrogenase.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: strain-proteome-recheck
  kind: primary_source
  reference: PMID:34537366
  locator: PXD026569, 3,546 search sequences, peptide and group tables, raw-file summary
    and sample key. Check direct MS/MS labels for each of 15 runs, excluding identifications
    only by matching.
  snapshot_sha256: 600c4aff34606af0d6bf8c2d03bbf15cd1b92a9c41fa937bda1075ace910a340
  support: supports
  summary: Peptides 361, 718 and 4281 support the HydC extension. The last spans the
    short start. Of 52 Fhs1 and 51 Fhs2 peptide sequences, 49 coincide. The remaining
    three and two respectively distinguish the two search proteins. Native FdhF1 still
    lacks a distinguishing peptide.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: branch-anchors
  kind: database
  reference: WikiPathways:WP5019
  locator: GPML groups dd6ca, a21fc and fd7ba. Compare idf316bff7, idc0b1edcc, a0163,
    bf047 and the other connectors at f6783 and fc73f.
  snapshot_sha256: 6e9813b9ec10cf602774230591614b93cc000004b2c91e241ab253239f47924a
  support: supports
  summary: The two membrane groups lack GraphIds. The unarrowed cyclohydrolase connector
    depicts dihydrogen. The directional equation requires a proton instead. The transfer
    and synthesis anchors account for the aggregate corrinoid step.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: direction-46801
  kind: database
  reference: RHEA:46801
  locator: Rhea RDF release 142, directional entry 46801, side groups, participant
    locations, counts and compound accessions.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Ferredoxin oxidation drives the reference outward sodium movement.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: direction-46802
  kind: database
  reference: RHEA:46802
  locator: Rhea RDF release 142, directional entry 46802, side groups, participant
    locations, counts and compound accessions.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The inverse direction consumes NADH and reduces the formal ferredoxin units.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: direction-58157
  kind: database
  reference: RHEA:58157
  locator: Rhea RDF release 142, directional entry 58157, side groups, participant
    locations, counts and compound accessions.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: ATP hydrolysis is paired with four outward sodium ions in this equation.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: direction-58158
  kind: database
  reference: RHEA:58158
  locator: Rhea RDF release 142, directional entry 58158, side groups, participant
    locations, counts and compound accessions.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The opposite direction pairs inward sodium with ATP synthesis. Four is
    the reference coefficient, distinct from estimates based on the A. woodii rotor.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: coordinates-4bem
  kind: database
  reference: DOI:10.2210/pdb4bem/pdb
  locator: entity_poly, struct_ref_seq, assembly and atom_site, chains A–J, residue
    201 sodium positions and oxygen contacts.
  snapshot_sha256: 2d6e55c4223d731ca3a32c38bf2bda7a22f0b167fa5fcce23edc71feb62ea470
  support: supports
  summary: Nine complete 82-residue chains and one 182-residue chain match the DSM
    1030 entries. Each modeled Na⁺ has four protein oxygen neighbors and a water oxygen
    within 2.5 Å. Gln162 OE1 in chain J is 9.16 Å from its nearest modeled sodium.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: coordinates-9eri
  kind: database
  reference: DOI:10.2210/pdb9eri/pdb
  locator: entity_poly, struct_ref_seq, atom_site, struct_conn and assembly, author
    chains A–E and G. Compare the iron distances to the four A/E cysteine sulfurs.
  snapshot_sha256: 9d081672fad4fc4bd724b9b56de73a634d1f05237783817b998521d3c4bb70ea
  support: supports
  summary: NADH-treated, no sodium sites. The single C501 FMN and C502 NAD entries
    have unusual covalent linkage records that the other models do not reproduce.
    The fitted ion count does not give the transported amount.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: coordinates-9erj
  kind: database
  reference: DOI:10.2210/pdb9erj/pdb
  locator: entity_poly, struct_ref_seq, atom_site, struct_conn and assembly, author
    chains A–E and G. Compare the iron distances to the four A/E cysteine sulfurs.
  snapshot_sha256: a1c8d57eaefc93c5cdee45ef1ca554f57a29a876e96c7d574c5e8e8ef51efd9c
  support: supports
  summary: Ferredoxin state 2, three modeled sodium positions. Both RnfD and RnfG
    have threonine-linked FMN. The fitted ion count does not give the transported
    amount.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: coordinates-9erk
  kind: database
  reference: DOI:10.2210/pdb9erk/pdb
  locator: entity_poly, struct_ref_seq, atom_site, struct_conn and assembly, author
    chains A–E and G. Compare the iron distances to the four A/E cysteine sulfurs.
  snapshot_sha256: ea816b34ed4dbd5f7ad6291cbb4261560aee6506b5588ae5a563a4a43a918794
  support: supports
  summary: Ferredoxin consensus, seven modeled sodium positions. A single FES site
    has close contacts to all four coordinating cysteines in chains A and E. The fitted
    ion count does not give the transported amount.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: coordinates-9erl
  kind: database
  reference: DOI:10.2210/pdb9erl/pdb
  locator: entity_poly, struct_ref_seq, atom_site, struct_conn and assembly, author
    chains A–E and G. Compare the iron distances to the four A/E cysteine sulfurs.
  snapshot_sha256: 92af84f65c08885fad83832cac00d4cf04c7994c818ad1e5ee22f13539403335
  support: supports
  summary: Apo preparation, three modeled sodium positions. The absence of a nucleotide
    does not entail loss of the prosthetic groups. The fitted ion count does not give
    the transported amount.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: coordinates-8a5e
  kind: database
  reference: DOI:10.2210/pdb8a5e/pdb
  locator: entity_poly, struct_ref_seq, atom_site, struct_conn, assembly and EM reconstruction
    metadata.
  snapshot_sha256: 770b790f9ac9d7b8582ce6adf1ffc00b6fc382774fd73f30dbf1fb3d7d82c919
  support: supports
  summary: The reduced model has two HydA chains, A and D, and one each of B and C.
    Chain C contains all 156 residues. D is not HydD.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: coordinates-7q4w
  kind: database
  reference: DOI:10.2210/pdb7q4w/pdb
  locator: entity_poly, struct_ref_seq, atom_site, struct_conn, assembly and EM reconstruction
    metadata.
  snapshot_sha256: 280a40c9441359b3a733d773d86ec0612853e0b2a463a13411a95a4794dfabd1
  support: supports
  summary: In the symmetric oxidized model both C and G have coordinates for positions
    1–129 of the 156-residue polymer. Those are not positions 28–156 covered by H6LFG7.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: coordinates-7q4v
  kind: database
  reference: DOI:10.2210/pdb7q4v/pdb
  locator: entity_poly, struct_ref_seq, atom_site, struct_conn, assembly and EM reconstruction
    metadata.
  snapshot_sha256: fcd3abb2df527478f99eaff03665fd22b24f02cd63f6a74e2621c09f6649f754
  support: supports
  summary: The asymmetric file models the full C and B chains but parts of G and F.
    Only chain B models the flexible N-terminal FES site. The file reports 4.7 Å where
    the article gives 4.5 Å.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: seq-h6lc27
  kind: database
  reference: UniProtKB:H6LC27
  locator: UniProtKB results[3], primary accession, organism, genes, protein description,
    cross-references and sequence.
  snapshot_sha256: 5296cadedabe0387501ca49221db0bc5e66ff60fdf13f21cd32ade32a1a95bb1
  support: supports
  summary: RnfB maps to Awo_c22010 in DSM 1030 with 333 residues. The seven-site annotation
    differs from the eight structural groups.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: seq-h6lc28
  kind: database
  reference: UniProtKB:H6LC28
  locator: UniProtKB results[4], primary accession, organism, genes, protein description,
    cross-references and sequence.
  snapshot_sha256: 5296cadedabe0387501ca49221db0bc5e66ff60fdf13f21cd32ade32a1a95bb1
  support: supports
  summary: RnfA maps to Awo_c22020 in DSM 1030 with 192 residues. The structural polymer
    omits the terminal glycine.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: seq-h6lc29
  kind: database
  reference: UniProtKB:H6LC29
  locator: UniProtKB results[5], primary accession, organism, genes, protein description,
    cross-references and sequence.
  snapshot_sha256: 5296cadedabe0387501ca49221db0bc5e66ff60fdf13f21cd32ade32a1a95bb1
  support: supports
  summary: RnfE maps to Awo_c22030 in DSM 1030 with 196 residues. The coordinates
    identify this chain despite the earlier negative mass fingerprint.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: seq-h6lc30
  kind: database
  reference: UniProtKB:H6LC30
  locator: UniProtKB results[2], primary accession, organism, genes, protein description,
    cross-references and sequence.
  snapshot_sha256: 5296cadedabe0387501ca49221db0bc5e66ff60fdf13f21cd32ade32a1a95bb1
  support: supports
  summary: RnfG maps to Awo_c22040 in DSM 1030 with 207 residues. Author chain G maps
    to label chain F.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: seq-h6lc31
  kind: database
  reference: UniProtKB:H6LC31
  locator: UniProtKB results[0], primary accession, organism, genes, protein description,
    cross-references and sequence.
  snapshot_sha256: 5296cadedabe0387501ca49221db0bc5e66ff60fdf13f21cd32ade32a1a95bb1
  support: supports
  summary: RnfD maps to Awo_c22050 in DSM 1030 with 318 residues. Structural evidence
    distinguishes the riboflavin and FMN sites.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: seq-h6lc32
  kind: database
  reference: UniProtKB:H6LC32
  locator: UniProtKB results[1], primary accession, organism, genes, protein description,
    cross-references and sequence.
  snapshot_sha256: 5296cadedabe0387501ca49221db0bc5e66ff60fdf13f21cd32ade32a1a95bb1
  support: supports
  summary: RnfC maps to Awo_c22060 in DSM 1030 with 443 residues. This is membrane-complex
    RnfC, distinct from RnfC2 in soluble MTHFR.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: seq-h6lfs9
  kind: database
  reference: UniProtKB:H6LFS9
  locator: UniProtKB results[9], primary accession, organism, genes, protein description,
    cross-references and sequence.
  snapshot_sha256: 975876e8844a00eb4ea0d8732d0f6987d10fbe144ed298c41d305732865d62ca
  support: supports
  summary: AtpB maps to Awo_c02150 in DSM 1030 with 221 residues. The exact sequence
    matches its proteomics search entry.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: seq-h6lft0
  kind: database
  reference: UniProtKB:H6LFT0
  locator: UniProtKB results[4], primary accession, organism, genes, protein description,
    cross-references and sequence.
  snapshot_sha256: 975876e8844a00eb4ea0d8732d0f6987d10fbe144ed298c41d305732865d62ca
  support: supports
  summary: AtpE1 maps to Awo_c02160 in DSM 1030 with 182 residues. The exact sequence
    matches its proteomics search entry.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: seq-h6lft2
  kind: database
  reference: UniProtKB:H6LFT2
  locator: UniProtKB results[5], primary accession, organism, genes, protein description,
    cross-references and sequence.
  snapshot_sha256: 975876e8844a00eb4ea0d8732d0f6987d10fbe144ed298c41d305732865d62ca
  support: supports
  summary: AtpE2/3 maps to Awo_c02170, Awo_c02180 in DSM 1030 with 82 residues. One
    sequence corresponds to two loci and nine chains of 4BEM.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: seq-h6lft3
  kind: database
  reference: UniProtKB:H6LFT3
  locator: UniProtKB results[10], primary accession, organism, genes, protein description,
    cross-references and sequence.
  snapshot_sha256: 975876e8844a00eb4ea0d8732d0f6987d10fbe144ed298c41d305732865d62ca
  support: supports
  summary: AtpF maps to Awo_c02190 in DSM 1030 with 169 residues. The exact sequence
    matches its proteomics search entry.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: seq-h6lft4
  kind: database
  reference: UniProtKB:H6LFT4
  locator: UniProtKB results[11], primary accession, organism, genes, protein description,
    cross-references and sequence.
  snapshot_sha256: 975876e8844a00eb4ea0d8732d0f6987d10fbe144ed298c41d305732865d62ca
  support: supports
  summary: AtpH maps to Awo_c02200 in DSM 1030 with 180 residues. The exact sequence
    matches its proteomics search entry.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: seq-p50000
  kind: database
  reference: UniProtKB:P50000
  locator: UniProtKB results[3], primary accession, organism, genes, protein description,
    cross-references and sequence.
  snapshot_sha256: 975876e8844a00eb4ea0d8732d0f6987d10fbe144ed298c41d305732865d62ca
  support: supports
  summary: AtpA maps to Awo_c02210 in DSM 1030 with 502 residues. The exact sequence
    matches its proteomics search entry.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: seq-p50005
  kind: database
  reference: UniProtKB:P50005
  locator: UniProtKB results[1], primary accession, organism, genes, protein description,
    cross-references and sequence.
  snapshot_sha256: 975876e8844a00eb4ea0d8732d0f6987d10fbe144ed298c41d305732865d62ca
  support: supports
  summary: AtpG maps to Awo_c02220 in DSM 1030 with 302 residues. The segment at 195–211
    contains Thr201.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: seq-p50002
  kind: database
  reference: UniProtKB:P50002
  locator: UniProtKB results[0], primary accession, organism, genes, protein description,
    cross-references and sequence.
  snapshot_sha256: 975876e8844a00eb4ea0d8732d0f6987d10fbe144ed298c41d305732865d62ca
  support: supports
  summary: AtpD maps to Awo_c02230 in DSM 1030 with 466 residues. The exact sequence
    matches its proteomics search entry.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: seq-p50009
  kind: database
  reference: UniProtKB:P50009
  locator: UniProtKB results[2], primary accession, organism, genes, protein description,
    cross-references and sequence.
  snapshot_sha256: 975876e8844a00eb4ea0d8732d0f6987d10fbe144ed298c41d305732865d62ca
  support: supports
  summary: AtpC maps to Awo_c02240 in DSM 1030 with 133 residues. The exact sequence
    matches its proteomics search entry.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: seq-h6lb46
  kind: database
  reference: UniProtKB:H6LB46
  locator: UniProtKB results[0], primary accession, organism, genes, protein description,
    cross-references and sequence.
  snapshot_sha256: 8b09d3a56bccde8e135c8f74dcb31cd2598024b3c5ecbcbd7f2ce7e115bc0ff7
  support: supports
  summary: Fhs2 maps to Awo_c08040 in DSM 1030 with 559 residues. The exact sequence
    matches its proteomics search entry.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: seq-q9rmb3
  kind: database
  reference: UniProtKB:Q9RMB3
  locator: UniProtKB batch for GPML a21fc, accession Q9RMB3, gene, organism and sequence.
  snapshot_sha256: 0e0c56b4b92f769cb9e0166f654440514409dd7b519e2534fa060289b83bb570
  support: supports
  summary: AtpH agrees with H6LFT4. The map accession is scoped to taxon 33952.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: seq-q9rmb4
  kind: database
  reference: UniProtKB:Q9RMB4
  locator: UniProtKB batch for GPML a21fc, accession Q9RMB4, gene, organism and sequence.
  snapshot_sha256: 0e0c56b4b92f769cb9e0166f654440514409dd7b519e2534fa060289b83bb570
  support: supports
  summary: The 184-residue AtpF differs from the 169-residue DSM 1030 record. The
    map accession is scoped to taxon 33952.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: seq-q9rmb5
  kind: database
  reference: UniProtKB:Q9RMB5
  locator: UniProtKB batch for GPML a21fc, accession Q9RMB5, gene, organism and sequence.
  snapshot_sha256: 0e0c56b4b92f769cb9e0166f654440514409dd7b519e2534fa060289b83bb570
  support: supports
  summary: The GPML AtpE maps to the double-hairpin c₁ protein. The map accession
    is scoped to taxon 33952.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: seq-q9rmb6
  kind: database
  reference: UniProtKB:Q9RMB6
  locator: UniProtKB batch for GPML a21fc, accession Q9RMB6, gene, organism and sequence.
  snapshot_sha256: 0e0c56b4b92f769cb9e0166f654440514409dd7b519e2534fa060289b83bb570
  support: supports
  summary: The 220-residue AtpB differs from the 221-residue DSM 1030 record. The
    map accession is scoped to taxon 33952.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: operon-supplement
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC10284823.1/41396_2023_1411_MOESM1_ESM.pdf
  locator: Supplement to PMID:37061584, PDF pp. 2–4. Table S1, Fig. S1A–C and Fig.
    S2A–D. Filled circles mark wild type, triangles the deletion and squares the complemented
    strain.
  snapshot_sha256: 0b6941c215b8874ac971aa3d20079463c6a8e13d9f7b46eba3898a048c64671b
  support: supports
  summary: The seven genes were removed together. Added formate restored growth on
    fructose or H₂ plus CO₂. Complementation restored growth in all four comparisons,
    with later increases than wild type on fructose. The deletion strain still grew
    on glycine betaine.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: hdcr-figure-panels
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC8390402/
  locator: Original Figures 2–4 and the bundled image manifest. See the composite
    HycB1/3 label in Fig. 2 and separate comparison plots in Figs. 3 and 4.
  snapshot_sha256: b1d4810783575c6389f4748a0c2408b5074a1d0806c9ad72cc5ec669112fe77b
  support: supports
  summary: The grouped band label alone does not identify both proteins. The results
    text lists them separately. The enzyme measurements concern two recombinant preparations,
    with different panels for each direction.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: rnf-transport-panels
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC7751120/
  locator: Original Figures 1–7 with manifest. Compare the native complex and subunit
    analysis with the activity and sodium transport controls.
  snapshot_sha256: 27bf54cdcfb2826121160b2c00a1ec417932feb75868d53c6f69fd94a4acdd7e
  support: supports
  summary: Electron transfer coupled to sodium uptake is supported for the reconstituted
    complex. The earlier weak or missing subunit identification is distinct from the
    later direct structural assignments.
  accessed_at: '2026-12-19T04:17:27.053804Z'
- evidence_id: rnf-structure-panels
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC11889175/
  locator: Original Figures 1–4 and manifest, including chain assignments, flavin
    and iron sites, conformational alternatives and the sodium pathway.
  snapshot_sha256: 02c759aa4cc1c65c6da8da2bda975bbb8232fc51a3b03b1e1c05e56dd2fc98b1
  support: supports
  summary: The RnfA and E site is shared. The depicted cofactors and the proposed
    sequence of conformational changes have different evidence. The four coordinate
    sets differ in coverage and ligand placement.
  accessed_at: '2026-12-19T04:17:27.053804Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The A. woodii graph separates native and recombinant HDCR, adds a second
    predicted formyl-THF synthetase, and connects hydrogenase, Rnf and sodium-dependent
    ATP synthesis. The historical dehydrogenase identity and the alternative native
    HDCR remain unresolved.
  target_ids:
  - WikiPathways:WP5019
  evidence_ids:
  - native
  - recombinant-hdcr
  - hdcr-operon-rescue
  - substrate-transcript-panel
  - assayed-dual-acceptors
  - hydabc-native-models
  - rnf-proteoliposomes
  - rnf-structural-measurements
  - vesicle-reversal
  - resting-atp
  - early-atpase
  - intact-atpase
  - ring-mass-spectra
  - ring-sodium-sites
  - distinguishable-rotor-constructs
  - gamma-loop-control
  - sequence-versions-hydc
  - strain-proteome-recheck
  - branch-anchors
  - direction-46801
  - direction-46802
  - direction-58157
  - direction-58158
  - coordinates-4bem
  - coordinates-9eri
  - coordinates-9erj
  - coordinates-9erk
  - coordinates-9erl
  - coordinates-8a5e
  - coordinates-7q4w
  - coordinates-7q4v
  - seq-h6lc27
  - seq-h6lc28
  - seq-h6lc29
  - seq-h6lc30
  - seq-h6lc31
  - seq-h6lc32
  - seq-h6lfs9
  - seq-h6lft0
  - seq-h6lft2
  - seq-h6lft3
  - seq-h6lft4
  - seq-p50000
  - seq-p50005
  - seq-p50002
  - seq-p50009
  - seq-h6lb46
  - seq-q9rmb3
  - seq-q9rmb4
  - seq-q9rmb5
  - seq-q9rmb6
  - operon-supplement
  - hdcr-figure-panels
  - rnf-transport-panels
  - rnf-structure-panels
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: The graph distinguishes measured subunit composition from whole-operon
    rescue, individual peptide calls and electronic annotation. Directional carrier
    balances preserve the sodium gradient and reverse membrane experiment. Separate
    evidence supports each formal connection, with common-pool assignments marked
    as predictions. Original structures, figures and enzyme measurements identify
    membrane subunits and cofactors. Peptide comparisons resolve HydC sequence coverage
    and distinguish two formyl-THF synthetases. The map and Rhea disagree on several
    carrier depictions. The graph records the actual connectors and uses balanced
    directional equations for chemistry.
  target_ids:
  - WikiPathways:WP5019
  evidence_ids:
  - native
  - recombinant-hdcr
  - hdcr-operon-rescue
  - substrate-transcript-panel
  - assayed-dual-acceptors
  - hydabc-native-models
  - rnf-proteoliposomes
  - rnf-structural-measurements
  - vesicle-reversal
  - resting-atp
  - early-atpase
  - intact-atpase
  - ring-mass-spectra
  - ring-sodium-sites
  - distinguishable-rotor-constructs
  - gamma-loop-control
  - sequence-versions-hydc
  - strain-proteome-recheck
  - branch-anchors
  - direction-46801
  - direction-46802
  - direction-58157
  - direction-58158
  - coordinates-4bem
  - coordinates-9eri
  - coordinates-9erj
  - coordinates-9erk
  - coordinates-9erl
  - coordinates-8a5e
  - coordinates-7q4w
  - coordinates-7q4v
  - seq-h6lc27
  - seq-h6lc28
  - seq-h6lc29
  - seq-h6lc30
  - seq-h6lc31
  - seq-h6lc32
  - seq-h6lfs9
  - seq-h6lft0
  - seq-h6lft2
  - seq-h6lft3
  - seq-h6lft4
  - seq-p50000
  - seq-p50005
  - seq-p50002
  - seq-p50009
  - seq-h6lb46
  - seq-q9rmb3
  - seq-q9rmb4
  - seq-q9rmb5
  - seq-q9rmb6
  - operon-supplement
  - hdcr-figure-panels
  - rnf-transport-panels
  - rnf-structure-panels
- assessment_id: remaining-gaps
  area: completeness
  topic: Explicit predecessor finding reassessment
  outcome: concern
  summary: Retain the major protein assignment finding. The recombinant HDCR and the
    native operon comparison narrow the evidence gap without resolving native paralog
    use. The historical dehydrogenase remains unassigned.
  target_ids:
  - WikiPathways:WP5019
  evidence_ids:
  - native
  - recombinant-hdcr
  - hdcr-operon-rescue
  - substrate-transcript-panel
  - assayed-dual-acceptors
  - hydabc-native-models
  - rnf-proteoliposomes
  - rnf-structural-measurements
  - vesicle-reversal
  - resting-atp
  - early-atpase
  - intact-atpase
  - ring-mass-spectra
  - ring-sodium-sites
  - distinguishable-rotor-constructs
  - gamma-loop-control
  - sequence-versions-hydc
  - strain-proteome-recheck
  - branch-anchors
  - direction-46801
  - direction-46802
  - direction-58157
  - direction-58158
  - coordinates-4bem
  - coordinates-9eri
  - coordinates-9erj
  - coordinates-9erk
  - coordinates-9erl
  - coordinates-8a5e
  - coordinates-7q4w
  - coordinates-7q4v
  - seq-h6lc27
  - seq-h6lc28
  - seq-h6lc29
  - seq-h6lc30
  - seq-h6lc31
  - seq-h6lc32
  - seq-h6lfs9
  - seq-h6lft0
  - seq-h6lft2
  - seq-h6lft3
  - seq-h6lft4
  - seq-p50000
  - seq-p50005
  - seq-p50002
  - seq-p50009
  - seq-h6lb46
  - seq-q9rmb3
  - seq-q9rmb4
  - seq-q9rmb5
  - seq-q9rmb6
  - operon-supplement
  - hdcr-figure-panels
  - rnf-transport-panels
  - rnf-structure-panels
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - WikiPathways:WP5019
  evidence_ids:
  - projection
findings:
- finding_id: woodii-protein-assignments
  issue_key: woodii-20261213-folate-hdcr-assignments
  category: completeness
  severity: major
  status: open
  certainty: confirmed
  title: Historical folate dehydrogenase identity, cofactor discrimination and alternative
    HDCR assembly remain unresolved
  description: The historical NAD-dependent dehydrogenase lacks a sequence link to
    Awo_c09280 and a resolved comparison with its automatic NADP-dependent annotation.
    RNA counts and one distinguishing HycB1 peptide do not establish the composition
    of native HDCR. The FdhF1 assignments in PXD026569 are shared or isobaric. A preparation
    containing FdhF1 and HycB1 is active in E. coli, but complementation in A. woodii
    restores both paralog pairs together. Native FdhF1 and HycB1 participation remain
    predictions.
  target_ids:
  - WikiPathways:WP5019
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/acetogenesis.yaml
    role: maintained pathway record
  field_paths:
  - mechanistic_edges[id=causal-review-46]
  - mechanistic_edges[id=causal-review-30]
  - mechanistic_edges[id=causal-review-31]
  - references[id=PMID:6608524]
  - references[id=PMID:30003650]
  - references[id=PMID:34313456]
  evidence_ids:
  - native
  - folate-kinetics
  - folate-preparations
  - woodii-extracts
  - locus-identity
  - conditional-hdcr-expression
  - purified-hdcr
  - diagram-catalysts
  - predecessor
  - proteome-affiliation
  - proteome-isoforms
  - proteome-fold
  - fructose-transcripts
  - source-bindings
  - strain-proteome-recheck
  - substrate-transcript-panel
  - recombinant-hdcr
  - hdcr-figure-panels
  - hdcr-operon-rescue
  - operon-supplement
  - mthfr-intact-fmn-sites
  normalization_reason: Keep native sequence detection, historical enzyme identity
    and physical assembly as separate claims. Search-table uniqueness alone did not
    distinguish the formate-dehydrogenase paralogs.
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261214T173557Z-acetogenesis-woodii-causal-graph
    finding_id: woodii-protein-assignments
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-woodii-folate-hdcr-preparations
    finding_id: woodii-protein-assignments
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-woodii-native-and-alternate-catalysts
    finding_id: woodii-protein-assignments
actions:
- action_id: resolve-woodii-protein-assignments
  description: Seek a sequence assignment and paired cofactor measurements for the
    native dehydrogenase. For the alternative HDCR, look for native complex evidence
    distinguishing both paralog pairs and resolving their partners and activity. Keep
    the recombinant preparation, complete operon rescue, transcripts and peptide identifications
    distinct.
  finding_ids:
  - woodii-protein-assignments
  target_ids:
  - WikiPathways:WP5019
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/acetogenesis.yaml
    role: maintained pathway record
  acceptance_checks:
  - Distinguish native strain, purified enzyme, recombinant construct and inferred
    homology evidence.
  - Do not substitute NADP/cyclohydrolase or membrane-Rnf automatic annotations for
    organism-specific experiments.
  - Preserve original source assertions, save corrections through native history and
    persist a successor scientific assessment after all gates and generated review.
limitations:
- The original 1984 article remains available here only through its author abstract.
  The unreviewed 301-residue UniProt assignment and 33-kDa major band do not establish
  a sequence correspondence.
- The 2015 negative NADPH result applies to purified MTHFR. Its coupled Figure 5 assayed
  NAD+ and does not rank the dinucleotide preferences of the enriched dehydrogenase.
- The 2018 rates refer to complete cell extracts. The source assigns a locus to transcripts
  and does not give a purified, sequence-identified Awo_c09280 cofactor comparison.
- Expression calls vary with the sampled conditions and analysis. Neither HycB1 occurrence
  nor the operon rescue identifies a native FdhF1 complex. The recombinant preparation
  contains additional maturation proteins.
- The PXD026569 analysis used authors’ reported search results. Counting distinguishable
  peptides does not estimate abundance across different proteins or establish composition
  of a purified enzyme preparation. The manuscript’s physiological flux model is not
  used as an experimental reaction measurement.
- Figure 3 and the FMN measurement concern the intact native enzyme. The sequence-site
  assignments do not establish which subunit carries a particular flavin or the amount
  bound to either subunit.
- Formate utilization and two distinct peptides support an Fhs2 role. The growth and
  metabolite curves do not isolate its catalysis. Loss of the transient formate pattern
  in the double mutant reflects persistent accumulation in Fig. 6B.
- HydC sequence length and HydD associations depend on the source and preparation.
  Shared rotor sequences do not distinguish the two coding loci. The membrane complex
  in the deposited structures is distinct from the soluble RnfC2-containing enzyme.
- Ferredoxin and NADH allocations and the two proposed ATP supplies are common-pool
  predictions. Directional equation coefficients are formal. Ring occupancy, transport
  measurements and the formate model do not imply one universal coupling ratio. The
  adapted CO-growth observations retain their original scope.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261215T214147Z-woodii-native-and-alternate-catalysts
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- The whole-operon rescue did not distinguish the two HDCR paralog pairs. The recombinant
  and native protein preparations are separate evidence. The historical NAD-dependent
  dehydrogenase lacks a sequence link.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
