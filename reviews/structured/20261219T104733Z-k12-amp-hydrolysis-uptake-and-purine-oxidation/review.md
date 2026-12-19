# Scientific successor review of adenosine nucleotides degradation II

- Review: 20261219T104733Z-k12-amp-hydrolysis-uptake-and-purine-oxidation
- Repository: CultureBotAI/PathwayMech
- Started UTC: 2026-12-19T10:47:31.107180Z
- Finished UTC: 2026-12-19T10:47:33.642330Z
- Reviewer: codex (self_review)
- Completion: completed
- Verdict: needs_curation
- Scientific review: true

## Summary

The five K-12 reactions connect AMP to urate. The graph distinguishes cytosolic hydrolysis from periplasmic release and proposed NupG uptake. Primary evidence supports Add deamination and inosine phosphorolysis. The XdhABC electron acceptor, bound molybdenum cofactor and historical PNP II preparation remain uncertain.

## Scope And Provenance

Complete exact maintained microbial record and generated projection, including claim-specific evidence and all predecessor findings.

Selection: One exact microbial record with source-bound mechanistic or structural evidence changes in the current curation commit.
Coverage: full; 1 reviewed / 1 in the declared population.
Source: working_tree at Git base 1e5c6a8b11f25404634ec5bcc2c9c4e8e58d3ee0.
Working-tree hashes do not imply those bytes were committed.

| Target | Path / selector | Kind | Label |
| --- | --- | --- | --- |
| MetaCyc:SALVADEHYPOX-PWY | data/pathways/adenosine-nucleotides-degradation-ii.yaml | maintained | adenosine nucleotides degradation II |

## Validation

| Check | Status | Required | Targets | Result |
| --- | --- | --- | --- | --- |
| just render-pages | passed | True | MetaCyc:SALVADEHYPOX-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just sssom-export | passed | True | MetaCyc:SALVADEHYPOX-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-catabolism-release-1219/kgx | passed | True | MetaCyc:SALVADEHYPOX-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just lint | passed | True | MetaCyc:SALVADEHYPOX-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-strict | passed | True | MetaCyc:SALVADEHYPOX-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-identifiers | passed | True | MetaCyc:SALVADEHYPOX-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate-history | passed | True | MetaCyc:SALVADEHYPOX-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just check-pages | passed | True | MetaCyc:SALVADEHYPOX-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just validate | passed | True | MetaCyc:SALVADEHYPOX-PWY | Completed successfully on the applied inputs. Scientific evidence is assessed separately. |
| just test | passed | True | MetaCyc:SALVADEHYPOX-PWY | 8448 passed, 3 skipped, 22 warnings in 7544.05s (2:05:44) |
| git diff --check | passed | True | MetaCyc:SALVADEHYPOX-PWY | No whitespace errors. |

## Scientific And Domain Assessments

### Microbial pathway identity and current graph

graph: supported. Targets: MetaCyc:SALVADEHYPOX-PWY.

The five K-12 reactions connect AMP to urate. The graph distinguishes cytosolic hydrolysis from periplasmic release and proposed NupG uptake. Primary evidence supports Add deamination and inosine phosphorolysis. The XdhABC electron acceptor, bound molybdenum cofactor and historical PNP II preparation remain uncertain.

### Claim-specific source support and causal interpretation

evidence: supported. Targets: MetaCyc:SALVADEHYPOX-PWY.

Extract induction, enzyme assays and promoter reporters answer different questions. Two Add preparations support the deamination product. The XapA specificity study separates phosphorolysis from deamination. The PgeF activity comparison and failed rescue limit the physiological claim. The six directional Rhea equations balance. Exact sequence comparisons distinguish deposited assemblies, mature chains and sequence conflicts. The historical gene mapping separates the two hexamers. The original 1971 activity table and the 1972 regulatory comparison resolve the inducer and background distinction.

### Reassessment of previous findings and remaining evidence gaps

completeness: concern. Targets: MetaCyc:SALVADEHYPOX-PWY.

Keep the XdhABC finding open. The additional complex entry is a curator inference, and the separate oxidation studies do not determine acceptor or cofactor identity. A bounded provenance finding records the unresolved identity of PNP II. Both metal inhibition edges now carry prediction status.

### Native and generated graph agreement

representation: supported. Targets: MetaCyc:SALVADEHYPOX-PWY.

The installed graph preserves the verified reaction input, product, evidence, coefficient and qualifier fields.

## Findings

### xdhabc-physiological-support: Physiological acceptor and cofactor of E. coli XdhABC remain unresolved

major / open / confirmed; issue key: adenosine-degradation-bacteria-20261213-xdhabc-physiological-support.

Whole-cell and tracer results support a role in purine catabolism. Neither experiment resolves the acceptor of the two proposed XdhABC oxidations. The K-12 Complex Portal model and protein annotations share an inferred assembly and cofactor sites. The 2009 strain discrepancy still precludes assigning the two individual deletion curves. The physiological acceptor and XdhA cofactor remain unresolved.

### pnp-metal-provenance: The identity of the historical PNP II preparation remains uncertain

minor / open / confirmed; issue key: adenosine-degradation-bacteria-20261219-pnp-metal-provenance.

EcoCyc attaches copper and zinc inhibition to DeoD. The linked paper names hexameric PNP II. Earlier work from overlapping authors calls DeoD PNPase 1 and identifies the second enzyme with the pndA locus now named xapA. Both enzymes form hexamers. The exact preparation in the metal study remains unverified.

## Recommended Actions And Acceptance Checks

### resolve-xdhabc-physiological-support

Seek direct measurements that distinguish the electron acceptor and chemical cofactor of identified E. coli XdhABC. Preserve the distinctions between the two substrates, the separate XdhD and YagTSR results, and the incompatible single-mutant labels in the paper and stock catalog.

- Retain exact inspected source bytes, claim-specific locators and preparation or structure identity.
- Write supported changes through native history and save a successor scientific review.

### trace-pnp-metal-preparation

Inspect the original 1987 purification and strain references for the copper and zinc measurements. Link the assayed preparation to a particular gene only if the source establishes it. Keep the two historical nomenclatures visible until the conflict is resolved.

- Record the strain or distinguishing biochemical evidence and exact article locator for the assayed enzyme.
- Reassess both metal edges together and preserve independent evidence for phosphorolysis and expression.

## Category Boundaries


## Evidence

| Evidence | Reference / locator | Support | Observation |
| --- | --- | --- | --- |
| native | data/pathways/adenosine-nucleotides-degradation-ii.yaml; Complete maintained record and all edge-local evidence/qualifiers. | supports | The record has 129 top-level edges and 94 references. Extract induction, enzyme assays and promoter reporters answer different questions. Two Add preparations support the deamination product. The XapA specificity study separates phosphorolysis from deamination. The PgeF activity comparison and failed rescue limit the physiological claim. |
| predecessor | reviews/structured/20261217T133729Z-ecoli-xanthine-oxidation/review.yaml; Exact immutable predecessor findings, supporting observations and limitations. | context_only | Keep the XdhABC finding open. The additional complex entry is a curator inference, and the separate oxidation studies do not determine acceptor or cofactor identity. A bounded provenance finding records the unresolved identity of PNP II. Both metal inhibition edges now carry prediction status. |
| projection | Final generated record page and KGX export for MetaCyc:SALVADEHYPOX-PWY; .temp/causal-graphs-2026-12-10/microbial-catabolism-release-1219/final-projection-reading.json and .temp/causal-graphs-2026-12-10/microbial-catabolism-release-1219/final-output-checks.json | supports | The final page matches the reviewed preview with the dated history added. The exported evidence, coefficients and endpoint qualifiers match the updated record. The combined export preserves prior mappings and adds seven verified links from the yeast and AMP records. |
| source-bindings | research/causal_graphs/2026-12-10/microbial-catabolism-application.json; Record-specific candidate, primary/structured-source and local catalog bindings, implementation scope and source-access limits. | supports | Extract induction, enzyme assays and promoter reporters answer different questions. Two Add preparations support the deamination product. The XapA specificity study separates phosphorolysis from deamination. The PgeF activity comparison and failed rescue limit the physiological claim. |
| mg1655-xanthine | PMID:41070194; Li et al., Results p. 5 and Figure 4b–c on p. 7, anaerobic MG1655 cultures. | supports | The final xanthine signal fell below the blank for wild type and ΔxdhD. Only ΔxdhD showed substantial uric acid accumulation. ΔxdhA retained xanthine. These are extracellular relative abundances. |
| xdh-domain-map | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e0c9/110974/6b56be55105c/jb1900365005.jpg; Xi et al., Figure 5A–B. Compare xdhA, xdhB and xdhC with the labeled domains of the reference proteins. | supports | The alignments support distinct molybdenum, FAD and iron–sulfur domain assignments by homology. They leave the physical assembly and bound ligands unresolved. |
| w3110-tracer | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e0c9/110974/5b51dc8887d0/jb1900365006.jpg; Xi et al., Figure 6. W3110, HX1, HX2 and HX3. | supports | The xdhA single and double mutants released less labelled carbon dioxide from adenine than W3110. The b2881 single mutant resembled W3110. The nonzero means agree with the reduction described in Results #sec14. Discussion #sec20 calls the signal eliminated. |
| xdh-assay-limit | PMID:10986234; PMC110974, Table 1 and Results #sec13–14, Discussion #sec20. | supports | The authors propose the three subunits and report that they could not directly assay XDH or xanthine oxidase. Neither substrate-specific turnover nor the physiological electron acceptor follows from the tracer. |
| moca-growth | https://cdn.ncbi.nlm.nih.gov/pmc/blobs/abeb/2755913/b6966d560071/zbc0380985640001.jpg; Neumann et al., Figure 1B. Compare the reported double mutant and mocA mutant with BW25113. | supports | Adenine impaired growth of both mutants more than that of the parent. The double-mutant phenotype cannot identify the chemical form of the cofactor on either protein. |
| moca-strains | PMID:19542235; PMC2755913, Table 1, Figure 1B legend and Table 2 with notes b–d. | supports | The paper assigns JW2849 to xdhA and JW5462 to xdhD. The quantitative molybdenum and CMP measurements were on YagTSR. |
| keio-strain-check | https://www.ecgrc.net/CGSC/KeioList.php; CGSC Keio list, rows 11407 (JW5462-1) and 10213 (JW2849-1), controls 11825 and 8491. | supports | The collection lists JW5462-1 under xdhA and JW2849-1 under xdhD. The correspondence is reversed in the 2009 paper. This discrepancy prevents secure assignment of either individual curve to a particular gene. |
| xdha-locus | UniProtKB:Q46799; K-12 entry, genes[0].orderedLocusNames, cofactor comment and subunit annotation. | supports | The entry identifies xdhA with b2866 and JW5462, consistent with the Keio catalog. The molybdopterin assignment is inferred from similarity. |
| mg1655-feeding | PMID:35488433; DOI:10.1002/bit.28126; Wiley original publisher PDF, Methods §§2.2–2.3, strain and plasmid entries in Table 1, Results §3.1 on pp. 2523–2524, and original Figure 3 pixels. | supports | The MG1655 xdhABC construct gave control-level xanthine in a whole-cell hypoxanthine-feeding assay. The positive comparator used P. putida genes. The overall readout did not isolate the second reaction or test the physiological electron acceptor. |
| add-zinc-source-1 | PMID:25580842; Figure 1, expression and purification of ADA, and Table 2 including the absorbance normalization footnote. | supports | The Add gene came from E. coli 1655 and was expressed in BL21(DE3). Purified enzyme showed 15.5 U/mg. Adding 10 mM ZnCl₂ gave 124.5% of the complete color assay signal for 2 mM adenosine in water. The authors measured medium interference, without determining zinc occupancy or the activity of metal-depleted Add. |
| add-zinc-source-2 | PMID:42352227; Methods, purification of E. coli AdeC and Add; Figure 4B (Add preparation), Figure 5B (TLC) and Figure 6B (HPLC). | supports | A recombinant E. coli Add preparation obtained after zinc sulfate addition to the expression culture converted adenosine and N6-methyladenosine into inosine. TLC and HPLC distinguished these substrates from the dimethyl compound. The experiment did not compare zinc depletion and reconstitution of purified Add. |
| ecoli-amp-layout | EcoCyc:SALVADEHYPOX-PWY; ECOLI 22.5. Pathway, five reaction-list entries, reaction-ordering, reaction-layout and pathway links. | supports | The successive main products are adenosine, inosine, hypoxanthine, xanthine and urate. The K-12 layout terminates at urate. |
| meta-amp-boundary | MetaCyc:SALVADEHYPOX-PWY; META 22.5. Pathway/reaction-ordering and Pathway/pathway-link for URATE, link-target PWY-5691. | supports | The generic definition connects the terminal product to a separate urate conversion pathway. The link does not establish the downstream activities in K-12. |
| meta-urate-boundary | MetaCyc:PWY-5691; META 22.5. Reaction list and layout of URATE-OXIDASE-RXN. | supports | Urate conversion to allantoin I has three reactions of its own. Its first substrate explains the external interface. |
| rhea-amp-29376 | RHEA:29376; Release 142. Master 29375, directionalReaction 29376, substrates, products, contains1 and compound to ChEBI. | supports | 5′-AMP hydrolysis releases adenosine and phosphate. All participants have unit coefficients and the oriented equation balances elements and charge. |
| rhea-amp-24409 | RHEA:24409; Release 142. Master 24408, directionalReaction 24409, substrates, products, contains1 and compound to ChEBI. | supports | Adenosine deamination consumes a proton and produces inosine and ammonium. All participants have unit coefficients and the oriented equation balances elements and charge. |
| rhea-amp-27647 | RHEA:27647; Release 142. Master 27646, directionalReaction 27647, substrates, products, contains1 and compound to ChEBI. | supports | Inosine cleavage consumes phosphate and yields hypoxanthine and α-D-ribose 1-phosphate. All participants have unit coefficients and the oriented equation balances elements and charge. |
| rhea-amp-24671 | RHEA:24671; Release 142. Master 24670, directionalReaction 24671, substrates, products, contains1 and compound to ChEBI. | supports | The equation for hypoxanthine oxidation supplies xanthine. All participants have unit coefficients and the oriented equation balances elements and charge. |
| rhea-amp-16670 | RHEA:16670; Release 142. Master 16669, directionalReaction 16670, substrates, products, contains1 and compound to ChEBI. | supports | The equation labeled with urate points to neutral uric acid, CHEBI:17775. All participants have unit coefficients and the oriented equation balances elements and charge. |
| nupg-import | RHEA:29989; Release 142. Master 29987, reverse direction 29989, side 29987_R to 29987_L, location and contains1. | supports | The directional equation transfers one adenosine and one proton from Out to In. Its direction is relative to the master. The chemistry is unchanged across the membrane. |
| nupg-mapping | UniProtKB:P0AFF4; Entry 135. Comments 0, 1 and 10, BioCyc link to NUPG-MONOMER and GO cross-reference 37. | supports | The K-12 protein is an inner-membrane permease linked to the adenosine and proton transport equation. The entry displays the internal side first. |
| nupg-uptake | PMID:15513740; Indexed abstract, oligohistidine-tagged protein and proton motive force. | supports | Recombinant E. coli supported adenosine and uridine uptake with apparent Km values in the 20–30 μM range. The membrane potential contributed substantially. Proton stoichiometry was not measured in the abstract. |
| nupg-affinity | PMID:33640454; PMC8042404 XML, sec1.1, Fig. 1A caption, sec3.1 and sec3.4. | supports | The reported 99.67 ± 14.57 μM value for adenosine is a binding constant for purified NupG. It cannot be substituted for the transport Km. |
| vesicle-control | PMID:374403; Indexed abstract, vesicle comparison and last mutant observation. | supports | High phosphorylase activity did not compensate for defective transport in the K-12 cell comparison. No specific transporter was assigned in that comparison. |
| usha-kinetics | PMID:18641143; PMC2546799, sections 7–8, 15–16, Table 3, AMP row and footnote a. | supports | The E. coli UshA preparation gave an AMP Km of 1.8 μM with magnesium and a turnover of 372 per second. The table places measurements from a different organism in adjacent columns. |
| periplasmic-growth | PMID:17693717; Indexed abstract, single and double mutants and aphA expression. | supports | Loss of both genes impaired use of purine nucleotides. The authors report induction of aphA with IMP or inosine. The phenotype does not trace adenosine through NupG. |
| usha-closed-forms | PMID:11491293; Indexed abstract, resolutions and ligands of closed and open structures. | supports | Adenosine plus phosphate and the methylene analogue occupy different closed complexes. The ATP comparison used an open form. |
| usha-cobalt | PMID:12603203; Indexed abstract, activation and proposed zinc exchange. | supports | Cobalt stimulated 5′-nucleotidase activity. A site-specific zinc replacement was proposed from variant comparisons. The abstract gives no AMP-specific activation factor. |
| usha-zinc | DOI:10.2210/pdb1ush/pdb; 1USH mmCIF. Polymer, unobserved residues and author chain A zinc 600–601 and carbonate 602. | supports | The sequence includes the signal peptide. The resolved chain begins at 26 and lacks the internal segment 322–331. Asp84 and carbonate contact both zinc ions. |
| usha-manganese | DOI:10.2210/pdb1hpu/pdb; 1HPU mmCIF. Chains A–D, four monomer assemblies, A12 1602 and manganese 600–601. | supports | All four polymer sequences match residues 26–550 of P07024. The inhibitor structure contains manganese and does not establish the resting metal pair. |
| phoa-phosphate | DOI:10.2210/pdb1alk/pdb; 1ALK mmCIF. Assembly, sequence discrepancies and atoms of phosphate 453 and metals 450–452. | supports | The dimer has five sequence conflicts in each chain relative to the corresponding P00634 segment. The two zinc sites contact phosphate. Each chain also contains magnesium. |
| phoa-activation | PMID:1103131; Indexed abstract, measured metal content and zinc-dependent comparisons. | supports | The 89 kDa preparation averaged 1.3 magnesium and 4.0 zinc equivalents. Magnesium enhanced activity with two or four zinc equivalents to different extents. The apoenzyme was unresponsive. |
| apha-gene | PMID:9011040; Indexed abstract, chromosomal interval and characterization of the purified MG1655 enzyme. | supports | The 100 kDa homotetramer hydrolyzed phosphomonoesters and transferred phosphate. Its metal dependence did not identify a specific ion in this abstract. |
| apha-chemistry | PMID:16297670; Indexed abstract, specificity, products and final chelator comparison. | supports | Purified periplasmic AphA acted on 3′ and 5′ mononucleotides. Four chelators inhibited activity. The abstract does not specify an AMP Km. |
| apha-intermediate | PMID:16330049; Indexed abstract, three product complexes and proposed intermediate analogue. | supports | The analogue provides a separate line of evidence for the proposed mechanism. The product structures do not directly capture that intermediate. |
| apha-products | DOI:10.2210/pdb2b82/pdb; 2B82 mmCIF. Polymer, assembly operators, adenosine 1001–1002, phosphate 1004–1005 and magnesium 1013–1014. | supports | The two polymers match P0AE22 positions 27–237 through secondary accession P32697. Two operators generate four subunits. Free adenosine and phosphate occupy the product complex. |
| sure-metals | PMID:15489502; Proudfoot et al., pp. 54688–54692, Figs. 2–4 and 7 and Tables I–III. | supports | The 5′-AMP and 3′-AMP rates differ. The 5′-AMP panel shows the highest activity with cobalt under the tested conditions, while the smallest apparent metal Kd was for manganese. Triphosphate inhibition was tested with 3′-AMP. |
| nagd-substrates | PMID:16990279; Kuznetsova et al., pp. 36150, 36152 and 36155, HAD23 in Fig. 1. | supports | NagD was only partly refolded. The plotted activity on 3′-AMP and the family-wide metal comparison do not establish a metal ranking or kinetic constant for the 5′-AMP reaction. |
| nagd-docking | PMID:16430214; Indexed abstract, 1.80 Å structure, kinetic substrates and docking. | supports | The detailed kinetic comparisons in the abstract concern UMP and GMP. The nucleoside pose is a model. The numerical AMP value in the graph comes from UniProt. |
| nagd-gene | PMID:2190615; Indexed abstract, sequencing distal to nagC and proposed operon organization. | supports | The study identifies a separate nagD reading frame. It leaves gene-specific induction unresolved. |
| nagd-annotation | UniProtKB:P0AF24; Secondary accessions, comments 1–4, kinetic constants 2 and 11, and PDB 2C4N mapping. | supports | The reviewed entry lists AMP and deoxyAMP separately, identifies P15302 as a secondary accession and describes a monomer. |
| nagd-assembly | DOI:10.2210/pdb2c4n/pdb; 2C4N mmCIF. Assembly operators 1–4, polymer and atom sites MG 1251 and PO4 1252–1253. | supports | One independent chain matches all 250 residues. The deposited tetramer differs from the reviewed monomer. Magnesium contacts phosphate 1253 and three aspartates. AMP is absent. |
| add-reading-frame | PMID:1998686; Indexed abstract, complementation, sequence and final catalytic proposal. | supports | The earlier study reported a 996-nucleotide coding region and a 332-residue product. The reviewed K-12 sequence has 333 residues and records a conflict at position 145. |
| add-ammonia | PMID:25580842; PMC4353337, sections 3–7 and 12–16 and Table 2. | supports | The purified enzyme released ammonia with adenosine and deoxyadenosine. AMP and IMP were negative. The ion comparison measured interference in a coupled color reaction. |
| add-fractions | https://pmc.ncbi.nlm.nih.gov/articles/PMC4353337/; PMC4353337, mbt20008-0230-f1.jpg, Figure 1, lane 4. | supports | The nickel-purified preparation has a prominent band labeled 40.6 kDa. This image does not verify an exact tag sequence or establish a metal count. |
| add-nucleosides | PMID:42352227; PMC13296781, sections 2.5 and 3.3–3.4, assay and purification. | supports | The authors describe a C-terminally tagged Add preparation with zinc supplementation during expression. They distinguish deamination of nucleosides by Add from free-base activity by AdeC. |
| add-chromatograms | https://pmc.ncbi.nlm.nih.gov/articles/PMC13296781/; PMC13296781, original images g004–g006, panels B of Figures 4–6. | supports | The gel identifies the Add preparation. TLC lane 2 agrees with the inosine reference in lane 7. The HPLC comparison supports inosine as the product. The A panels pertain to AdeC. |
| pgef-first | PMID:31978345; PMC6978800, Results 2.3 and Methods 4.4.1, 4.4.4 and 4.4.10. | supports | Recombinant K-12 YfiH was purified by StrepTrap and size exclusion. The purine assays were performed in vitro. The other protein in the comparison is YlmD. |
| pgef-first-figure | https://pmc.ncbi.nlm.nih.gov/articles/PMC6978800/; PMC6978800, gr3.jpg, Figure 3A, compared with panels B–E. | supports | The plots separate inosine from adenine formation and show hypoxanthine from inosine. The structural panels depict YlmD. They cannot identify a YfiH active site. |
| pgef-reassessment | PMID:40632566; PMC12280929 XML, sections s3, s6, s10–11, s18 and s20, Figure 6. | supports | PgeF showed weak inosine phosphorolysis at 2.5 μM and none detected at 5 nM. The reported absence of growth rescue limits its physiological interpretation. |
| pgef-constructs | https://pmc.ncbi.nlm.nih.gov/articles/PMC12280929/; PMC12280929, original Figure 6 and SI Appendix pp. 3, 6–8, 10–12, 19 and 26–27. Tables S1–S2 and Figures S5 and S10. | supports | The purification table distinguishes pSA10 from the expression comparison. The fractionation and fusion results favor a cytoplasmic protein. The deoD and xapA plasmids rescued growth, while the pgeF comparison was negative. |
| cytosol-survey | PMID:18304323; Publisher PDF, pp. 1, 3–5, 12–13 and 15. | supports | The MC4100 cytosolic fraction yielded 1,103 identifications. The authors report a 4.26% estimated false-positive rate and discuss recovery of noncytosolic proteins. |
| cytosol-rows | https://pmc-oa-opendata.s3.amazonaws.com/PMC2292177.1/1471-2164-9-102-S2.xls; Additional file 2, 1471-2164-9-102-S2.xls, Sheet1, rows 33, 585, 671, 793, 808 and 921. Columns A–E and AA–AB. | supports | The six rows correspond to DeoD, UshA, YfiH, Add, NagD and YaiE. Accession history links P09743, P15302 and P36768 to current entries. UshA carries a periplasmic annotation despite recovery in this survey. |
| isotope-reaction | PMID:6778874; JBC 256, pp. 767–770, fraction III, Tables I–II and Fig. 1. | supports | The partially purified K-12 fraction cleaved inosine with phosphate. The product was hypoxanthine. The authors distinguish loss of tritium from the residual substrate at high pH. The preparation has no gene assignment in this paper. |
| deod-size | PMID:235429; Indexed abstract, E. coli gel filtration, cross-linking and substrate comparisons. | supports | Mass measurements and cross-linking support six subunits. The phosphate response concerns cooperativity. The other organism in the paper was assessed separately. |
| deod-kinetics | PMID:30337572; PMC6193948 XML, Sections 1, 3, 5, 9 and 11. | supports | The three-dimer hexamer and the comparison of two preparations support the assembly and phosphate discussion. The kinetic series used adenosine and 7-methylguanosine. |
| deod-conformation | PMID:21672603; Indexed abstract, active-site substitutions, activity comparison and crystal structures. | supports | The authors associate Arg24 with a phosphate-dependent conformational change and propose roles for Asp204 and Arg217. The deposit 3OOH and this paper describe one study. |
| deod-sequence | DOI:10.2210/pdb3ooh/pdb; 3OOH mmCIF. Reference, polymers A–R, assemblies 1–3, phosphates 300 and primary citation. | supports | All 18 polymers match residues 2–238 of P0ABP8 although the mmCIF cites C9QST6. Three separate hexamers show phosphate contacts from adjacent chains at Arg43. Inosine is absent. |
| ppnp-pocket | PMID:35094440; Indexed abstract, E. coli comparison and proposed binding pocket. | supports | The study assigns a cupin fold and dimer. The abstract does not report a measurement of inosine consumption by the crystallized preparation. |
| ppnp-dimer | DOI:10.2210/pdb7eyj/pdb; 7EYJ mmCIF. Polymer mapping, extra residue, assembly generators and sulfate 101. | supports | One additional serine precedes the 94 P0C037 residues. The author assembly is a dimer. The modeled sulfate is distinct from a bound nucleoside or reacting phosphate. |
| xapa-induction | PMID:7007809; Indexed abstract, induction and dialyzed extracts. | supports | In the earlier comparison only xanthosine induced the second K-12 phosphorylase. The later low-copy reporter study used distinct genetic backgrounds and detected weaker responses. |
| xapa-index | PMID:3042752; PMC211319, article title, DOI and page links for 3493–3498. | supports | The article identifies the K-12 inosine-guanosine phosphorylase study. The scan set supplies the primary table, assay and reagent observations. |
| xapa-pages | https://pmc.ncbi.nlm.nih.gov/articles/PMC211319/; PMC211319, pp. 3493–3498, reagent definition, Tables 1–2, Figures 1–2 and Methods versus Results on reactivation. | supports | Inosine cleavage required phosphate. Labeled hypoxanthine supplied the reverse reaction. The inosine Km was 340 ± 8 μM. The inactivating reagent was a sulfonic salt. The paper gives two dithiothreitol concentrations for recovery. |
| xapa-hexamer | PMID:15808857; Indexed abstract, gene assignment, three crystal forms and substrate comparison. | supports | The paper identifies PNP-II as XapA and describes a pair of trimers. The native substrate specificity differs from that of the tested variant. |
| xapa-guanine | DOI:10.2210/pdb1yqu/pdb; 1YQU mmCIF. Polymers A–C, assembly 1, GUN 400–402 and PO4 500–502. | supports | The three full-length sequences match P45563 and the operators generate a hexamer. The deposit contains guanine and phosphate. It does not show an inosine-bound enzyme. |
| xapr-reporter | PMID:10400599; PMC93943, strains, Tables 2–5, section 14 and Discussion. | supports | The xapA reporter and enzyme assays respond to xanthosine. The weaker deoxyadenosine response was absent in the add mutant. The Table 4 values differ slightly from the text. These tests do not measure occupancy of XapR. |
| xapr-promoter | EcoCyc:CPLX0-7681; Regulation REG0-5106, mode and regulated promoter. | supports | The database assigns positive control through PM501. Its ligand-bound representation supplies a model for the reporter effect. |
| xapr-unit | EcoCyc:TU301; Transcription-Unit/component/Promoter and component/Gene, PM501 and G85. | supports | The transcription unit links PM501 with the xapA gene G85. A second promoter is distinct. |
| pnp-metal-source | EcoCyc:DEOD-CPLX; Protein comment, Bezirdzhian87 link, disputed nickel and sulfate effects and expression paragraph. | supports | The source assigns copper and zinc inhibition to DeoD and cites the PNP II study. The historical distinction between the two enzymes makes that assignment uncertain. |
| pnp-metals | PMID:3122852; Indexed abstract, title, enzyme specificity, metal effects and kinetic comparison. | supports | The K-12 PNP II preparation showed inhibition by copper and zinc. Its abstract identifies a hexamer without a gene name. Hexameric stoichiometry also occurs for XapA. |
| pnp-kinetic-name | PMID:3125860; Indexed abstract, enzyme name and kinetic model, compared with the author list of PMID 3122852. | supports | The same three authors describe a hexamer as PNP II and propose a random Bi-Bi model with a dead-end complex. This paper supplies no second metal test in the abstract. |
| pnp-distinction | PMID:6437906; Indexed abstract, deoD mutants, regulatory revertants and cellular versus extract specificity. | supports | The group calls DeoD PNPase 1. The second enzyme depends on pndR. An adenosine phenotype in cells did not reproduce in extracts. |
| pnp-structural-gene | PMID:3095187; Indexed abstract, two classes of mutations and genetic map. | supports | The authors place pndR next to pndA and identify pndA as the structural gene for PNPase 2. The study does not identify the preparation in the later inhibition assay. |
| pnp-locus | UniProtKB:P45563; Genes, entry 0, synonyms and ordered locus names. | supports | The reviewed K-12 entry identifies pndA with xapA at b2407. This is a nomenclature link to the second phosphorylase. |
| pnp-regulator | UniProtKB:P23841; Genes, entry 0, synonyms and ordered locus names. | supports | The xapR entry at b2405 records pndR as a synonym. The historical regulator mutants are distinct from the wild-type reporter background. |
| xdha-annotation | UniProtKB:Q46799; Comments 0–6, features 1–4, cross-references 8, 25 and 33. | supports | The two NAD-linked equations coexist with an oxidase alternative. Four proposed cofactor contacts concern one Mo–molybdopterin. Heterotrimer formation is inferred. |
| xdhb-annotation | UniProtKB:Q46800; Function and reaction comments, features 2–5 and cross-references 9, 29 and 37. | supports | The FAD contact regions come from similarity. This entry repeats the two oxidation equations without demonstrating turnover by isolated XdhB. |
| xdhc-annotation | UniProtKB:Q46801; Comments 1 and 3, features 1–4 and cross-references 10, 29 and 35. | supports | The reviewed entry assigns two clusters by similarity under CHEBI:190135. Three PROSITE contacts in one predicted domain do not establish cluster count. |
| xdh-complex-model | https://www.ebi.ac.uk/intact/complex-ws/complex/CPX-5122; Complex Portal, complexAc, systematicName, evidenceType, functions, participants 0–5 and linkedFeatures, crossReferences 3–6 and 11. | supports | The K-12 entry assigns NAD⁺ and cytoplasm by curator inference, ECO:0005547. Only XdhA and the molybdenum cofactor have explicit counts. Its Fe–S entry uses CHEBI:49601 without a count. This model provides no independent evidence of occupancy or electron transfer. |
| xdh-native-model | EcoCyc:CPLX0-761; ECOLI 27.0, Protein comment, components and catalytic assignments. | supports | The proposed heterotrimer and the two reaction links rely on inference from the sequence and genetic study. The comment does not describe a purified XdhABC assay. |
| xdh-tracer-limit | PMID:10986234; PMC110974, Results sections 13–14, Figs. 5–6 and Discussion section 20. | supports | The plotted tracer signal after deletion is reduced with residual counts. Dehydrogenase and oxidase assays were inconclusive. Sequence comparison suggested the other two subunits. |
| add-transcript | PMID:21572102; PMC3159470, sections 9 and 13. | supports | The adenine response of add was 17.61-fold under the specified MG1655 conditions. The authors exclude direct PurR regulation of add, apt and deoD. |
| deo-inducers | PMID:4931185; Wiley TDM PDF, pp. 533–537, Fig. 1A, Tables 1–3, phosphorylase assay and Discussion. | supports | The add mutant responded to inosine and guanosine. The authors attribute the selective adenosine response to deamination. With glucose, thymidine and deoxyadenosine each gave 3.7 times basal phosphorylase activity in K-12 58-161. The assay measured enzyme activity in extracts. |
| deo-regulatory-background | PMID:4559263; Eur. J. Biochem. 27, 208–215. Tables 1–4 and 8, enzyme assays and discussion of deoR mutants. | supports | The response to inosine and thymidine depended on the regulatory background. SØ343 showed induction while SØ331 had a high basal activity that did not rise further. Table 8 summarizes several studies. |

## Limits And Additional Notes

- Scientific self-review. Supplementary Figure S4 was not available for direct inspection. The range for the three constructs comes from the main text, so an individual value is not assigned to ZFJ13.
- In the 2022 study the hypoxanthine-fed BW25113(F′) experiment did not isolate the second oxidation or measure a physiological electron acceptor. The 2025 study supplied xanthine directly to MG1655 cultures.
- The 2022 result does not measure all culture conditions. Protein and cofactor assignments in the immutable predecessor retain their original evidence grades.
- The E. coli Add zinc cofactor and one-ion-per-subunit assignment are predicted by HAMAP MF_00540. Zinc affected a coupled color readout in one study and was supplied to the expression culture in another. These experiments establish adenosine deamination but leave the native metal and its occupancy unresolved.
- The 2025 Results specify M9 glucose with xanthine for Figure 4b–c. Its general metabolite preparation section describes LB conditions with other substrates. The graph uses the Results and panel-specific caption. Abundance is in arbitrary units.
- The catalog verifies the stock identifiers. It cannot establish which cultures the authors actually assayed. The conflicting single-mutant observations remain unassigned.
- The XdhABC cofactor and subunit assignments remain predictions. Neumann et al. measured purified YagTSR. Li et al. characterized the separate reductive XdhD reaction. Neither result identifies the cofactor bound to XdhABC.
- The NupG binding and uptake studies and the periplasmic hydrolysis experiments used independent preparations. The two transport handoffs are predictions. Cytosolic fraction recovery does not imply exclusive localization.
- The historical induction assays report enzyme levels through extract activity. They do not measure DNA binding, steady-state messenger RNA or the relative flux through each phosphorylase. The exact inducer effects vary across backgrounds.
- The two historical metal effects remain EcoCyc assignments with uncertain protein identity. The genetic and structural evidence does not justify assigning the assay to XapA without checking the preparation.
- The NagD monomer annotation conflicts with the 2C4N assembly. The separate 3′-AMP and surrogate substrate results do not establish a preferred metal for cellular 5′-AMP hydrolysis. The PgeF studies do not establish physiological purine flux.
- Full text, scans, coordinates, supplements and indexed abstracts support different claims. Protein cross-references and the Complex Portal model share evidence. The 2022 supplementary document was identified but could not be retrieved for inspection.
- Structural mapping distinguishes the two hexamers but cannot identify the preparation in the historical metal study. The whole-cell phenotype does not identify the physiological electron acceptor.
- Historical evidence remains in the linked immutable predecessor. Current counts and access statements refer only to this inspected revision.

## Complete Structured Record

The sibling review.yaml is authoritative.

```yaml
schema_version: 1.0.0
review_id: 20261219T104733Z-k12-amp-hydrolysis-uptake-and-purine-oxidation
kind: record
repository: CultureBotAI/PathwayMech
title: Scientific successor review of adenosine nucleotides degradation II
started_at: '2026-12-19T10:47:31.107180Z'
finished_at: '2026-12-19T10:47:33.642330Z'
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
summary: The five K-12 reactions connect AMP to urate. The graph distinguishes cytosolic
  hydrolysis from periplasmic release and proposed NupG uptake. Primary evidence supports
  Add deamination and inosine phosphorolysis. The XdhABC electron acceptor, bound
  molybdenum cofactor and historical PNP II preparation remain uncertain.
source:
  git_revision: 1e5c6a8b11f25404634ec5bcc2c9c4e8e58d3ee0
  state: working_tree
  inputs:
  - path: conf/identifier_sources.json
    sha256: 9ebf843421b2cc377f9fcd05a97b387030ed6bcf15021baf810273e52e208638
    role: context
  - path: data/identifier_authorities/ontology.json
    sha256: 4ebc1b84b50ec011e37844bdc98e40ed3bf57a6fbc008e40a507626fb3946f4c
    role: context
  - path: data/identifier_authorities/sources.json
    sha256: 4f235a4b691ae8f1ef33d91042cd0bff257b43add032b9f18ce42fe3e2c5f7e4
    role: context
  - path: data/pathways/adenosine-nucleotides-degradation-ii.yaml
    sha256: b385ff1dbf76ae40f8fa4cb6d7b414ac16fcd9f5099577ae9a77d4e269be63ed
    role: target
  - path: docs/CAUSAL_GRAPHS.md
    sha256: b20616d4c3504a1b2bfa4f0e044772467932c23b0c5a6827490eb14dce7e8230
    role: context
  - path: research/causal_graphs/2026-12-10/microbial-catabolism-application.json
    sha256: e582f86c66ff18e76411e3ec9729f53a0b5d42c5ed5898f50b6f608c07da63d9
    role: context
  - path: reviews/structured/20261217T133729Z-ecoli-xanthine-oxidation/review.yaml
    sha256: 48a0ea64fb564cc368904d032d498a1a89c6c7309eaff2634065d5f230e4e6ee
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
- target_id: MetaCyc:SALVADEHYPOX-PWY
  path: data/pathways/adenosine-nucleotides-degradation-ii.yaml
  label: adenosine nucleotides degradation II
  kind: maintained
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/adenosine-nucleotides-degradation-ii.yaml
    role: maintained pathway record
scope:
  description: Complete exact maintained microbial record and generated projection,
    including claim-specific evidence and all predecessor findings.
  selection: One exact microbial record with source-bound mechanistic or structural
    evidence changes in the current curation commit.
  coverage: full
  population_size: 1
  reviewed_target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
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
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: gate-2
  name: just sssom-export
  command: just sssom-export
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: gate-3
  name: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-catabolism-release-1219/kgx
  command: just kgx-export --output-dir .temp/causal-graphs-2026-12-10/microbial-catabolism-release-1219/kgx
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: gate-4
  name: just lint
  command: just lint
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: gate-5
  name: just validate-strict
  command: just validate-strict
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: gate-6
  name: just check-identifiers
  command: just check-identifiers
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: gate-7
  name: just validate-history
  command: just validate-history
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: gate-8
  name: just check-pages
  command: just check-pages
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: gate-9
  name: just validate
  command: just validate
  status: passed
  required: true
  exit_code: 0
  summary: Completed successfully on the applied inputs. Scientific evidence is assessed
    separately.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: full-suite
  name: just test
  command: just test
  status: passed
  required: true
  exit_code: 0
  summary: 8448 passed, 3 skipped, 22 warnings in 7544.05s (2:05:44)
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
- check_id: diff-check
  name: git diff --check
  command: git diff --check
  status: passed
  required: true
  exit_code: 0
  summary: No whitespace errors.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
evidence:
- evidence_id: native
  kind: record_content
  reference: data/pathways/adenosine-nucleotides-degradation-ii.yaml
  locator: Complete maintained record and all edge-local evidence/qualifiers.
  accessed_at: '2026-12-19T10:47:33.642330Z'
  support: supports
  snapshot_sha256: b385ff1dbf76ae40f8fa4cb6d7b414ac16fcd9f5099577ae9a77d4e269be63ed
  summary: The record has 129 top-level edges and 94 references. Extract induction,
    enzyme assays and promoter reporters answer different questions. Two Add preparations
    support the deamination product. The XapA specificity study separates phosphorolysis
    from deamination. The PgeF activity comparison and failed rescue limit the physiological
    claim.
- evidence_id: predecessor
  kind: record_content
  reference: reviews/structured/20261217T133729Z-ecoli-xanthine-oxidation/review.yaml
  locator: Exact immutable predecessor findings, supporting observations and limitations.
  accessed_at: '2026-12-19T10:47:33.642330Z'
  support: context_only
  snapshot_sha256: 48a0ea64fb564cc368904d032d498a1a89c6c7309eaff2634065d5f230e4e6ee
  summary: Keep the XdhABC finding open. The additional complex entry is a curator
    inference, and the separate oxidation studies do not determine acceptor or cofactor
    identity. A bounded provenance finding records the unresolved identity of PNP
    II. Both metal inhibition edges now carry prediction status.
- evidence_id: projection
  kind: record_content
  reference: Final generated record page and KGX export for MetaCyc:SALVADEHYPOX-PWY
  locator: .temp/causal-graphs-2026-12-10/microbial-catabolism-release-1219/final-projection-reading.json
    and .temp/causal-graphs-2026-12-10/microbial-catabolism-release-1219/final-output-checks.json
  accessed_at: '2026-12-19T10:47:33.642330Z'
  support: supports
  summary: The final page matches the reviewed preview with the dated history added.
    The exported evidence, coefficients and endpoint qualifiers match the updated
    record. The combined export preserves prior mappings and adds seven verified links
    from the yeast and AMP records.
- evidence_id: source-bindings
  kind: record_content
  reference: research/causal_graphs/2026-12-10/microbial-catabolism-application.json
  locator: Record-specific candidate, primary/structured-source and local catalog
    bindings, implementation scope and source-access limits.
  accessed_at: '2026-12-19T10:47:33.642330Z'
  support: supports
  snapshot_sha256: e582f86c66ff18e76411e3ec9729f53a0b5d42c5ed5898f50b6f608c07da63d9
  summary: Extract induction, enzyme assays and promoter reporters answer different
    questions. Two Add preparations support the deamination product. The XapA specificity
    study separates phosphorolysis from deamination. The PgeF activity comparison
    and failed rescue limit the physiological claim.
- evidence_id: mg1655-xanthine
  kind: primary_source
  reference: PMID:41070194
  locator: Li et al., Results p. 5 and Figure 4b–c on p. 7, anaerobic MG1655 cultures.
  snapshot_sha256: 2edfe99bfb142ecec00175b86218aa7566add43983e8fd112c9b0cdbf9e6f690
  support: supports
  summary: The final xanthine signal fell below the blank for wild type and ΔxdhD.
    Only ΔxdhD showed substantial uric acid accumulation. ΔxdhA retained xanthine.
    These are extracellular relative abundances.
  accessed_at: '2026-12-17T13:37:29.780845Z'
- evidence_id: xdh-domain-map
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e0c9/110974/6b56be55105c/jb1900365005.jpg
  locator: Xi et al., Figure 5A–B. Compare xdhA, xdhB and xdhC with the labeled domains
    of the reference proteins.
  snapshot_sha256: dbaaf46e42891426b6fae38e2117ae5b8beda25e1420aba47651f76524a87ac5
  support: supports
  summary: The alignments support distinct molybdenum, FAD and iron–sulfur domain
    assignments by homology. They leave the physical assembly and bound ligands unresolved.
  accessed_at: '2026-12-17T13:37:29.780845Z'
- evidence_id: w3110-tracer
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/e0c9/110974/5b51dc8887d0/jb1900365006.jpg
  locator: Xi et al., Figure 6. W3110, HX1, HX2 and HX3.
  snapshot_sha256: 7510e12d11df087060f05aff547a96086b601fc9cbca4d7f0543832ca47d5268
  support: supports
  summary: 'The xdhA single and double mutants released less labelled carbon dioxide
    from adenine than W3110. The b2881 single mutant resembled W3110. The nonzero
    means agree with the reduction described in Results #sec14. Discussion #sec20
    calls the signal eliminated.'
  accessed_at: '2026-12-17T13:37:29.780845Z'
- evidence_id: xdh-assay-limit
  kind: primary_source
  reference: PMID:10986234
  locator: 'PMC110974, Table 1 and Results #sec13–14, Discussion #sec20.'
  snapshot_sha256: f4b17cbf088d70acaf7f9e39eb8275208941eff46def37dadcbbe2da5913453d
  support: supports
  summary: The authors propose the three subunits and report that they could not directly
    assay XDH or xanthine oxidase. Neither substrate-specific turnover nor the physiological
    electron acceptor follows from the tracer.
  accessed_at: '2026-12-17T13:37:29.780845Z'
- evidence_id: moca-growth
  kind: primary_source
  reference: https://cdn.ncbi.nlm.nih.gov/pmc/blobs/abeb/2755913/b6966d560071/zbc0380985640001.jpg
  locator: Neumann et al., Figure 1B. Compare the reported double mutant and mocA
    mutant with BW25113.
  snapshot_sha256: d5828b3886f4ee65ae07c8418b615aba65f4080bba883cdfa628932a2b134daa
  support: supports
  summary: Adenine impaired growth of both mutants more than that of the parent. The
    double-mutant phenotype cannot identify the chemical form of the cofactor on either
    protein.
  accessed_at: '2026-12-17T13:37:29.780845Z'
- evidence_id: moca-strains
  kind: primary_source
  reference: PMID:19542235
  locator: PMC2755913, Table 1, Figure 1B legend and Table 2 with notes b–d.
  snapshot_sha256: 7a4a17691bfad457e9b826b7a124c93f39f9c27575e132f0ac4fe4ee872b63d9
  support: supports
  summary: The paper assigns JW2849 to xdhA and JW5462 to xdhD. The quantitative molybdenum
    and CMP measurements were on YagTSR.
  accessed_at: '2026-12-17T13:37:29.780845Z'
- evidence_id: keio-strain-check
  kind: database
  reference: https://www.ecgrc.net/CGSC/KeioList.php
  locator: CGSC Keio list, rows 11407 (JW5462-1) and 10213 (JW2849-1), controls 11825
    and 8491.
  snapshot_sha256: 78575e96d864ca1a3214710ad9635bf2cc3e4579cb0655b419cec510c8360538
  support: supports
  summary: The collection lists JW5462-1 under xdhA and JW2849-1 under xdhD. The correspondence
    is reversed in the 2009 paper. This discrepancy prevents secure assignment of
    either individual curve to a particular gene.
  accessed_at: '2026-12-17T13:37:29.780845Z'
- evidence_id: xdha-locus
  kind: database
  reference: UniProtKB:Q46799
  locator: K-12 entry, genes[0].orderedLocusNames, cofactor comment and subunit annotation.
  snapshot_sha256: 2f61ae644762d44230ce1c3f005a6524256f84635e2708cd5694dc77220dd4e2
  support: supports
  summary: The entry identifies xdhA with b2866 and JW5462, consistent with the Keio
    catalog. The molybdopterin assignment is inferred from similarity.
  accessed_at: '2026-12-17T13:37:29.780845Z'
- evidence_id: mg1655-feeding
  kind: primary_source
  reference: PMID:35488433; DOI:10.1002/bit.28126
  snapshot_sha256: 60a8afafb8f2c0ba830e7294cb9e0bf0f888c559368a7943be61a8288e68dc9c
  locator: Wiley original publisher PDF, Methods §§2.2–2.3, strain and plasmid entries
    in Table 1, Results §3.1 on pp. 2523–2524, and original Figure 3 pixels.
  support: supports
  summary: The MG1655 xdhABC construct gave control-level xanthine in a whole-cell
    hypoxanthine-feeding assay. The positive comparator used P. putida genes. The
    overall readout did not isolate the second reaction or test the physiological
    electron acceptor.
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: add-zinc-source-1
  kind: primary_source
  reference: PMID:25580842
  locator: Figure 1, expression and purification of ADA, and Table 2 including the
    absorbance normalization footnote.
  summary: The Add gene came from E. coli 1655 and was expressed in BL21(DE3). Purified
    enzyme showed 15.5 U/mg. Adding 10 mM ZnCl₂ gave 124.5% of the complete color
    assay signal for 2 mM adenosine in water. The authors measured medium interference,
    without determining zinc occupancy or the activity of metal-depleted Add.
  snapshot_sha256: 9fd2aa4fa935686079ffc3f84c4d48dbf5088930ee2d7fbc9f79c48d84848ffa
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: add-zinc-source-2
  kind: primary_source
  reference: PMID:42352227
  locator: Methods, purification of E. coli AdeC and Add; Figure 4B (Add preparation),
    Figure 5B (TLC) and Figure 6B (HPLC).
  summary: A recombinant E. coli Add preparation obtained after zinc sulfate addition
    to the expression culture converted adenosine and N6-methyladenosine into inosine.
    TLC and HPLC distinguished these substrates from the dimethyl compound. The experiment
    did not compare zinc depletion and reconstitution of purified Add.
  snapshot_sha256: acb460eefd64678cd421f064b0d1ac364bf34087e78c42423d54141679ddc2ae
  support: supports
  accessed_at: '2026-12-15T21:41:47.405889Z'
- evidence_id: ecoli-amp-layout
  kind: database
  reference: EcoCyc:SALVADEHYPOX-PWY
  locator: ECOLI 22.5. Pathway, five reaction-list entries, reaction-ordering, reaction-layout
    and pathway links.
  snapshot_sha256: 3c7b4e92b63982cd09def5a9aabe7166f8655b01b3f9a0924503fa2d3b52dd1d
  support: supports
  summary: The successive main products are adenosine, inosine, hypoxanthine, xanthine
    and urate. The K-12 layout terminates at urate.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: meta-amp-boundary
  kind: database
  reference: MetaCyc:SALVADEHYPOX-PWY
  locator: META 22.5. Pathway/reaction-ordering and Pathway/pathway-link for URATE,
    link-target PWY-5691.
  snapshot_sha256: 001fc2e1c3cc7cbf7e5cd8009099ed6747bbedbbb8f1e68bca6b4d5f9ca633b7
  support: supports
  summary: The generic definition connects the terminal product to a separate urate
    conversion pathway. The link does not establish the downstream activities in K-12.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: meta-urate-boundary
  kind: database
  reference: MetaCyc:PWY-5691
  locator: META 22.5. Reaction list and layout of URATE-OXIDASE-RXN.
  snapshot_sha256: 07371af5f1de73d78cf909bb2fbf9a1265da9644e14d1844b3b9a7bef4867d77
  support: supports
  summary: Urate conversion to allantoin I has three reactions of its own. Its first
    substrate explains the external interface.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: rhea-amp-29376
  kind: database
  reference: RHEA:29376
  locator: Release 142. Master 29375, directionalReaction 29376, substrates, products,
    contains1 and compound to ChEBI.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: 5′-AMP hydrolysis releases adenosine and phosphate. All participants have
    unit coefficients and the oriented equation balances elements and charge.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: rhea-amp-24409
  kind: database
  reference: RHEA:24409
  locator: Release 142. Master 24408, directionalReaction 24409, substrates, products,
    contains1 and compound to ChEBI.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Adenosine deamination consumes a proton and produces inosine and ammonium.
    All participants have unit coefficients and the oriented equation balances elements
    and charge.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: rhea-amp-27647
  kind: database
  reference: RHEA:27647
  locator: Release 142. Master 27646, directionalReaction 27647, substrates, products,
    contains1 and compound to ChEBI.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: Inosine cleavage consumes phosphate and yields hypoxanthine and α-D-ribose
    1-phosphate. All participants have unit coefficients and the oriented equation
    balances elements and charge.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: rhea-amp-24671
  kind: database
  reference: RHEA:24671
  locator: Release 142. Master 24670, directionalReaction 24671, substrates, products,
    contains1 and compound to ChEBI.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The equation for hypoxanthine oxidation supplies xanthine. All participants
    have unit coefficients and the oriented equation balances elements and charge.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: rhea-amp-16670
  kind: database
  reference: RHEA:16670
  locator: Release 142. Master 16669, directionalReaction 16670, substrates, products,
    contains1 and compound to ChEBI.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The equation labeled with urate points to neutral uric acid, CHEBI:17775.
    All participants have unit coefficients and the oriented equation balances elements
    and charge.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: nupg-import
  kind: database
  reference: RHEA:29989
  locator: Release 142. Master 29987, reverse direction 29989, side 29987_R to 29987_L,
    location and contains1.
  snapshot_sha256: 8ee48d7044cf3eef1001fa730dae2a491902ab25b259b519d6826796bb8acedf
  support: supports
  summary: The directional equation transfers one adenosine and one proton from Out
    to In. Its direction is relative to the master. The chemistry is unchanged across
    the membrane.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: nupg-mapping
  kind: database
  reference: UniProtKB:P0AFF4
  locator: Entry 135. Comments 0, 1 and 10, BioCyc link to NUPG-MONOMER and GO cross-reference
    37.
  snapshot_sha256: b152f1bc3655a5b8c9768779196c2965d8816900ee1056afbb9ee53725ebdbdf
  support: supports
  summary: The K-12 protein is an inner-membrane permease linked to the adenosine
    and proton transport equation. The entry displays the internal side first.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: nupg-uptake
  kind: primary_source
  reference: PMID:15513740
  locator: Indexed abstract, oligohistidine-tagged protein and proton motive force.
  snapshot_sha256: e21afd6791e898cccbdb85899293360b5ac135d5a5d7dddd28027dc09e4ea3ea
  support: supports
  summary: Recombinant E. coli supported adenosine and uridine uptake with apparent
    Km values in the 20–30 μM range. The membrane potential contributed substantially.
    Proton stoichiometry was not measured in the abstract.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: nupg-affinity
  kind: primary_source
  reference: PMID:33640454
  locator: PMC8042404 XML, sec1.1, Fig. 1A caption, sec3.1 and sec3.4.
  snapshot_sha256: 1231b772f3c063f906b2398cc82e9a0d69a9294a4681b10a6455f58c2d0d31f5
  support: supports
  summary: The reported 99.67 ± 14.57 μM value for adenosine is a binding constant
    for purified NupG. It cannot be substituted for the transport Km.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: vesicle-control
  kind: primary_source
  reference: PMID:374403
  locator: Indexed abstract, vesicle comparison and last mutant observation.
  snapshot_sha256: df1f96c88b61f80b9f432d1152d467cca1f8f4fbff1f295e7c516c8a14cb50d7
  support: supports
  summary: High phosphorylase activity did not compensate for defective transport
    in the K-12 cell comparison. No specific transporter was assigned in that comparison.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: usha-kinetics
  kind: primary_source
  reference: PMID:18641143
  locator: PMC2546799, sections 7–8, 15–16, Table 3, AMP row and footnote a.
  snapshot_sha256: bb9063c3046a4279e4320e059c63addb6db500db42cb961fbdc0a666a9c24639
  support: supports
  summary: The E. coli UshA preparation gave an AMP Km of 1.8 μM with magnesium and
    a turnover of 372 per second. The table places measurements from a different organism
    in adjacent columns.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: periplasmic-growth
  kind: primary_source
  reference: PMID:17693717
  locator: Indexed abstract, single and double mutants and aphA expression.
  snapshot_sha256: a68e542007eff340e93b25fbaca9f717227a57f82f09601b2a0cde9889f6e4ab
  support: supports
  summary: Loss of both genes impaired use of purine nucleotides. The authors report
    induction of aphA with IMP or inosine. The phenotype does not trace adenosine
    through NupG.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: usha-closed-forms
  kind: primary_source
  reference: PMID:11491293
  locator: Indexed abstract, resolutions and ligands of closed and open structures.
  snapshot_sha256: 5873c81f868e646d5be45c2a89094124b41dd30a8e9cbb1b56b1f587dacf5278
  support: supports
  summary: Adenosine plus phosphate and the methylene analogue occupy different closed
    complexes. The ATP comparison used an open form.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: usha-cobalt
  kind: primary_source
  reference: PMID:12603203
  locator: Indexed abstract, activation and proposed zinc exchange.
  snapshot_sha256: fb9059d608e2529721aa980ce9ae266b6c394edf6732967e4730f87b1fde7c33
  support: supports
  summary: Cobalt stimulated 5′-nucleotidase activity. A site-specific zinc replacement
    was proposed from variant comparisons. The abstract gives no AMP-specific activation
    factor.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: usha-zinc
  kind: database
  reference: DOI:10.2210/pdb1ush/pdb
  locator: 1USH mmCIF. Polymer, unobserved residues and author chain A zinc 600–601
    and carbonate 602.
  snapshot_sha256: 33e848f2359bd0fd2bf1ee8feb5b0f22c75da6a2b9734e9efc2765c0f131fd12
  support: supports
  summary: The sequence includes the signal peptide. The resolved chain begins at
    26 and lacks the internal segment 322–331. Asp84 and carbonate contact both zinc
    ions.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: usha-manganese
  kind: database
  reference: DOI:10.2210/pdb1hpu/pdb
  locator: 1HPU mmCIF. Chains A–D, four monomer assemblies, A12 1602 and manganese
    600–601.
  snapshot_sha256: 4c6c55aacedac560c94cf67b3e5f5d992bbbd1dd78a10d460d9fba155d9f6112
  support: supports
  summary: All four polymer sequences match residues 26–550 of P07024. The inhibitor
    structure contains manganese and does not establish the resting metal pair.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: phoa-phosphate
  kind: database
  reference: DOI:10.2210/pdb1alk/pdb
  locator: 1ALK mmCIF. Assembly, sequence discrepancies and atoms of phosphate 453
    and metals 450–452.
  snapshot_sha256: e78ddc72c568107f61deb6d65f5050bf5465af23cc30e5bcc43b4ddfc47d8f7f
  support: supports
  summary: The dimer has five sequence conflicts in each chain relative to the corresponding
    P00634 segment. The two zinc sites contact phosphate. Each chain also contains
    magnesium.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: phoa-activation
  kind: primary_source
  reference: PMID:1103131
  locator: Indexed abstract, measured metal content and zinc-dependent comparisons.
  snapshot_sha256: 09b3e6536f6a9d686ce691e15ac7c949427b6b79d1d248ff908d926b84c2e83d
  support: supports
  summary: The 89 kDa preparation averaged 1.3 magnesium and 4.0 zinc equivalents.
    Magnesium enhanced activity with two or four zinc equivalents to different extents.
    The apoenzyme was unresponsive.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: apha-gene
  kind: primary_source
  reference: PMID:9011040
  locator: Indexed abstract, chromosomal interval and characterization of the purified
    MG1655 enzyme.
  snapshot_sha256: b55405d7c8fa8463516ecadfa30f03426b7d7ca1f5f1910c4381fb39e93ed02a
  support: supports
  summary: The 100 kDa homotetramer hydrolyzed phosphomonoesters and transferred phosphate.
    Its metal dependence did not identify a specific ion in this abstract.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: apha-chemistry
  kind: primary_source
  reference: PMID:16297670
  locator: Indexed abstract, specificity, products and final chelator comparison.
  snapshot_sha256: 6ab9c04ea145de4889e1c1a9c37c5f774352b2e94aa3f5ca47d08cd180d04334
  support: supports
  summary: Purified periplasmic AphA acted on 3′ and 5′ mononucleotides. Four chelators
    inhibited activity. The abstract does not specify an AMP Km.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: apha-intermediate
  kind: primary_source
  reference: PMID:16330049
  locator: Indexed abstract, three product complexes and proposed intermediate analogue.
  snapshot_sha256: 07f128f317eb6a6d197d2abd70b8b73a0a71e011b332e4177973997e2ba62bc7
  support: supports
  summary: The analogue provides a separate line of evidence for the proposed mechanism.
    The product structures do not directly capture that intermediate.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: apha-products
  kind: database
  reference: DOI:10.2210/pdb2b82/pdb
  locator: 2B82 mmCIF. Polymer, assembly operators, adenosine 1001–1002, phosphate
    1004–1005 and magnesium 1013–1014.
  snapshot_sha256: c155078cc1e45e2301b243d6148467851db7ea7cded3647011176d3445dd2cdc
  support: supports
  summary: The two polymers match P0AE22 positions 27–237 through secondary accession
    P32697. Two operators generate four subunits. Free adenosine and phosphate occupy
    the product complex.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: sure-metals
  kind: primary_source
  reference: PMID:15489502
  locator: Proudfoot et al., pp. 54688–54692, Figs. 2–4 and 7 and Tables I–III.
  snapshot_sha256: be15d05188774b934a79ea5eba8a0e7d2ba9dc6774a26aedb2720f54986bd514
  support: supports
  summary: The 5′-AMP and 3′-AMP rates differ. The 5′-AMP panel shows the highest
    activity with cobalt under the tested conditions, while the smallest apparent
    metal Kd was for manganese. Triphosphate inhibition was tested with 3′-AMP.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: nagd-substrates
  kind: primary_source
  reference: PMID:16990279
  locator: Kuznetsova et al., pp. 36150, 36152 and 36155, HAD23 in Fig. 1.
  snapshot_sha256: 8f1e6cfa598b2f9fc4747a87f01bcbf274c5b039ee1fa530f0150f2499edcfae
  support: supports
  summary: NagD was only partly refolded. The plotted activity on 3′-AMP and the family-wide
    metal comparison do not establish a metal ranking or kinetic constant for the
    5′-AMP reaction.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: nagd-docking
  kind: primary_source
  reference: PMID:16430214
  locator: Indexed abstract, 1.80 Å structure, kinetic substrates and docking.
  snapshot_sha256: 90a4bc0dd6147c1f978331a9d6f65455978183d410706306142366f33039d19e
  support: supports
  summary: The detailed kinetic comparisons in the abstract concern UMP and GMP. The
    nucleoside pose is a model. The numerical AMP value in the graph comes from UniProt.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: nagd-gene
  kind: primary_source
  reference: PMID:2190615
  locator: Indexed abstract, sequencing distal to nagC and proposed operon organization.
  snapshot_sha256: b41de5897c24c03e52e944af778c1eaffc70ac862c4a43bbc13f7a75a1dcfb8e
  support: supports
  summary: The study identifies a separate nagD reading frame. It leaves gene-specific
    induction unresolved.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: nagd-annotation
  kind: database
  reference: UniProtKB:P0AF24
  locator: Secondary accessions, comments 1–4, kinetic constants 2 and 11, and PDB
    2C4N mapping.
  snapshot_sha256: bbe66e87789b7eb538154c6bae57c8735338afece2a27ea3b5c5d40d68741840
  support: supports
  summary: The reviewed entry lists AMP and deoxyAMP separately, identifies P15302
    as a secondary accession and describes a monomer.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: nagd-assembly
  kind: database
  reference: DOI:10.2210/pdb2c4n/pdb
  locator: 2C4N mmCIF. Assembly operators 1–4, polymer and atom sites MG 1251 and
    PO4 1252–1253.
  snapshot_sha256: cfa6b33c64b378f68c36702d17ce34dd98528d70c28f1e86b3049df5e8665215
  support: supports
  summary: One independent chain matches all 250 residues. The deposited tetramer
    differs from the reviewed monomer. Magnesium contacts phosphate 1253 and three
    aspartates. AMP is absent.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: add-reading-frame
  kind: primary_source
  reference: PMID:1998686
  locator: Indexed abstract, complementation, sequence and final catalytic proposal.
  snapshot_sha256: e8f1aaea60acb33225c28630fe05ecb744d5144ef4a1d4d0cc0afd06c65ee38c
  support: supports
  summary: The earlier study reported a 996-nucleotide coding region and a 332-residue
    product. The reviewed K-12 sequence has 333 residues and records a conflict at
    position 145.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: add-ammonia
  kind: primary_source
  reference: PMID:25580842
  locator: PMC4353337, sections 3–7 and 12–16 and Table 2.
  snapshot_sha256: 9fd2aa4fa935686079ffc3f84c4d48dbf5088930ee2d7fbc9f79c48d84848ffa
  support: supports
  summary: The purified enzyme released ammonia with adenosine and deoxyadenosine.
    AMP and IMP were negative. The ion comparison measured interference in a coupled
    color reaction.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: add-fractions
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC4353337/
  locator: PMC4353337, mbt20008-0230-f1.jpg, Figure 1, lane 4.
  snapshot_sha256: c8aad90beae03a83afbcd24a7af4d194ed125bc07b017b35a74e6cda672351d8
  support: supports
  summary: The nickel-purified preparation has a prominent band labeled 40.6 kDa.
    This image does not verify an exact tag sequence or establish a metal count.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: add-nucleosides
  kind: primary_source
  reference: PMID:42352227
  locator: PMC13296781, sections 2.5 and 3.3–3.4, assay and purification.
  snapshot_sha256: acb460eefd64678cd421f064b0d1ac364bf34087e78c42423d54141679ddc2ae
  support: supports
  summary: The authors describe a C-terminally tagged Add preparation with zinc supplementation
    during expression. They distinguish deamination of nucleosides by Add from free-base
    activity by AdeC.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: add-chromatograms
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC13296781/
  locator: PMC13296781, original images g004–g006, panels B of Figures 4–6.
  snapshot_sha256: b7d6dd5eebc8799c255b0357f88b5eac8814086bf249ab0d1df81accc4a44291
  support: supports
  summary: The gel identifies the Add preparation. TLC lane 2 agrees with the inosine
    reference in lane 7. The HPLC comparison supports inosine as the product. The
    A panels pertain to AdeC.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: pgef-first
  kind: primary_source
  reference: PMID:31978345
  locator: PMC6978800, Results 2.3 and Methods 4.4.1, 4.4.4 and 4.4.10.
  snapshot_sha256: 09b8a48728e6608421501f95d9091e119146d9ae372452fe4b5315b533a204ea
  support: supports
  summary: Recombinant K-12 YfiH was purified by StrepTrap and size exclusion. The
    purine assays were performed in vitro. The other protein in the comparison is
    YlmD.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: pgef-first-figure
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC6978800/
  locator: PMC6978800, gr3.jpg, Figure 3A, compared with panels B–E.
  snapshot_sha256: 2366ea78f7b0b9ef4390a18520adb0b77ae963a56113d96c4fa077bba0e60e5a
  support: supports
  summary: The plots separate inosine from adenine formation and show hypoxanthine
    from inosine. The structural panels depict YlmD. They cannot identify a YfiH active
    site.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: pgef-reassessment
  kind: primary_source
  reference: PMID:40632566
  locator: PMC12280929 XML, sections s3, s6, s10–11, s18 and s20, Figure 6.
  snapshot_sha256: 7d4a7fc06fb7efabe7c924e7319d53421f68acfd808d0cd0712feb9bda3cc09a
  support: supports
  summary: PgeF showed weak inosine phosphorolysis at 2.5 μM and none detected at
    5 nM. The reported absence of growth rescue limits its physiological interpretation.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: pgef-constructs
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC12280929/
  locator: PMC12280929, original Figure 6 and SI Appendix pp. 3, 6–8, 10–12, 19 and
    26–27. Tables S1–S2 and Figures S5 and S10.
  snapshot_sha256: c95e57282af3c0207217cd42b1440acb823e8fd0bbd3d3b6fbad4bb076bbe3d6
  support: supports
  summary: The purification table distinguishes pSA10 from the expression comparison.
    The fractionation and fusion results favor a cytoplasmic protein. The deoD and
    xapA plasmids rescued growth, while the pgeF comparison was negative.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: cytosol-survey
  kind: primary_source
  reference: PMID:18304323
  locator: Publisher PDF, pp. 1, 3–5, 12–13 and 15.
  snapshot_sha256: f046cf56e678e298ad420e6d130306663768a4d09c053c29441f11b0d7f2d599
  support: supports
  summary: The MC4100 cytosolic fraction yielded 1,103 identifications. The authors
    report a 4.26% estimated false-positive rate and discuss recovery of noncytosolic
    proteins.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: cytosol-rows
  kind: primary_source
  reference: https://pmc-oa-opendata.s3.amazonaws.com/PMC2292177.1/1471-2164-9-102-S2.xls
  locator: Additional file 2, 1471-2164-9-102-S2.xls, Sheet1, rows 33, 585, 671, 793,
    808 and 921. Columns A–E and AA–AB.
  snapshot_sha256: 99661bdd916d25344a85bdd2c15eb459cea9e1511a29c6f1d123517e492137b0
  support: supports
  summary: The six rows correspond to DeoD, UshA, YfiH, Add, NagD and YaiE. Accession
    history links P09743, P15302 and P36768 to current entries. UshA carries a periplasmic
    annotation despite recovery in this survey.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: isotope-reaction
  kind: primary_source
  reference: PMID:6778874
  locator: JBC 256, pp. 767–770, fraction III, Tables I–II and Fig. 1.
  snapshot_sha256: c73401e8efa10178181e26b9fdb89212b159688a0eba4bfa77201f873fded115
  support: supports
  summary: The partially purified K-12 fraction cleaved inosine with phosphate. The
    product was hypoxanthine. The authors distinguish loss of tritium from the residual
    substrate at high pH. The preparation has no gene assignment in this paper.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: deod-size
  kind: primary_source
  reference: PMID:235429
  locator: Indexed abstract, E. coli gel filtration, cross-linking and substrate comparisons.
  snapshot_sha256: 68fad32058c6868fbdae95ffb269a2391ca89224c48d4d0bec2fd3bcc508b3f9
  support: supports
  summary: Mass measurements and cross-linking support six subunits. The phosphate
    response concerns cooperativity. The other organism in the paper was assessed
    separately.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: deod-kinetics
  kind: primary_source
  reference: PMID:30337572
  locator: PMC6193948 XML, Sections 1, 3, 5, 9 and 11.
  snapshot_sha256: 0c51eed472206bdb260953635e23b7354cf89098eb6abc75e21c6c0bc8e1fd63
  support: supports
  summary: The three-dimer hexamer and the comparison of two preparations support
    the assembly and phosphate discussion. The kinetic series used adenosine and 7-methylguanosine.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: deod-conformation
  kind: primary_source
  reference: PMID:21672603
  locator: Indexed abstract, active-site substitutions, activity comparison and crystal
    structures.
  snapshot_sha256: df7e3980c2ad6771d433f37adf15375854cf7951edfd39e16b408ae10247b807
  support: supports
  summary: The authors associate Arg24 with a phosphate-dependent conformational change
    and propose roles for Asp204 and Arg217. The deposit 3OOH and this paper describe
    one study.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: deod-sequence
  kind: database
  reference: DOI:10.2210/pdb3ooh/pdb
  locator: 3OOH mmCIF. Reference, polymers A–R, assemblies 1–3, phosphates 300 and
    primary citation.
  snapshot_sha256: ee762a4addadefec84f1de5b8784fcf73b8f8623a2d767f8c9dbeda0670f2571
  support: supports
  summary: All 18 polymers match residues 2–238 of P0ABP8 although the mmCIF cites
    C9QST6. Three separate hexamers show phosphate contacts from adjacent chains at
    Arg43. Inosine is absent.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: ppnp-pocket
  kind: primary_source
  reference: PMID:35094440
  locator: Indexed abstract, E. coli comparison and proposed binding pocket.
  snapshot_sha256: 11615fe285c35f909f5adbed72613d2fdc208e6bebf6566e5b85d4ea50417fb4
  support: supports
  summary: The study assigns a cupin fold and dimer. The abstract does not report
    a measurement of inosine consumption by the crystallized preparation.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: ppnp-dimer
  kind: database
  reference: DOI:10.2210/pdb7eyj/pdb
  locator: 7EYJ mmCIF. Polymer mapping, extra residue, assembly generators and sulfate
    101.
  snapshot_sha256: b49311a8ee111a647256be150816c7c476b585864154492524c3b058945c426a
  support: supports
  summary: One additional serine precedes the 94 P0C037 residues. The author assembly
    is a dimer. The modeled sulfate is distinct from a bound nucleoside or reacting
    phosphate.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: xapa-induction
  kind: primary_source
  reference: PMID:7007809
  locator: Indexed abstract, induction and dialyzed extracts.
  snapshot_sha256: 758a9cd5b125ea38c4a832269958d8bfa67659e6d899c2ae3121f0414b0fff85
  support: supports
  summary: In the earlier comparison only xanthosine induced the second K-12 phosphorylase.
    The later low-copy reporter study used distinct genetic backgrounds and detected
    weaker responses.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: xapa-index
  kind: primary_source
  reference: PMID:3042752
  locator: PMC211319, article title, DOI and page links for 3493–3498.
  snapshot_sha256: 989f1f2f14ffd20b003a350a87e77db1e19331fd1d950d21ed2e582397eef4a1
  support: supports
  summary: The article identifies the K-12 inosine-guanosine phosphorylase study.
    The scan set supplies the primary table, assay and reagent observations.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: xapa-pages
  kind: primary_source
  reference: https://pmc.ncbi.nlm.nih.gov/articles/PMC211319/
  locator: PMC211319, pp. 3493–3498, reagent definition, Tables 1–2, Figures 1–2 and
    Methods versus Results on reactivation.
  snapshot_sha256: 1bf9379ba766259ce43468d8d865e0af3856007ed5039a9318b7501a04433e3a
  support: supports
  summary: Inosine cleavage required phosphate. Labeled hypoxanthine supplied the
    reverse reaction. The inosine Km was 340 ± 8 μM. The inactivating reagent was
    a sulfonic salt. The paper gives two dithiothreitol concentrations for recovery.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: xapa-hexamer
  kind: primary_source
  reference: PMID:15808857
  locator: Indexed abstract, gene assignment, three crystal forms and substrate comparison.
  snapshot_sha256: 90efde3b7b2a69df4cfbd44d40d2207bda31970a11f51db025cfa02e391c31ad
  support: supports
  summary: The paper identifies PNP-II as XapA and describes a pair of trimers. The
    native substrate specificity differs from that of the tested variant.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: xapa-guanine
  kind: database
  reference: DOI:10.2210/pdb1yqu/pdb
  locator: 1YQU mmCIF. Polymers A–C, assembly 1, GUN 400–402 and PO4 500–502.
  snapshot_sha256: 417e681ca22a0a99ef5c9e1260ace53aeafdc788254b6d370af8b54d74332ca9
  support: supports
  summary: The three full-length sequences match P45563 and the operators generate
    a hexamer. The deposit contains guanine and phosphate. It does not show an inosine-bound
    enzyme.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: xapr-reporter
  kind: primary_source
  reference: PMID:10400599
  locator: PMC93943, strains, Tables 2–5, section 14 and Discussion.
  snapshot_sha256: d1e6fc9f59ddde5aa5664d6d9e7770246a1f69f33c1b1cc79a19c804cab167e1
  support: supports
  summary: The xapA reporter and enzyme assays respond to xanthosine. The weaker deoxyadenosine
    response was absent in the add mutant. The Table 4 values differ slightly from
    the text. These tests do not measure occupancy of XapR.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: xapr-promoter
  kind: database
  reference: EcoCyc:CPLX0-7681
  locator: Regulation REG0-5106, mode and regulated promoter.
  snapshot_sha256: e779e3dcc9e2fd43259a7f3b6846bfde56b5a3b5e16267bfabd72436316e27a3
  support: supports
  summary: The database assigns positive control through PM501. Its ligand-bound representation
    supplies a model for the reporter effect.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: xapr-unit
  kind: database
  reference: EcoCyc:TU301
  locator: Transcription-Unit/component/Promoter and component/Gene, PM501 and G85.
  snapshot_sha256: 3a1d70774f95af50b0e9962aa59a4707b219e637c370c6bf63e191d3d3fd0fb0
  support: supports
  summary: The transcription unit links PM501 with the xapA gene G85. A second promoter
    is distinct.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: pnp-metal-source
  kind: database
  reference: EcoCyc:DEOD-CPLX
  locator: Protein comment, Bezirdzhian87 link, disputed nickel and sulfate effects
    and expression paragraph.
  snapshot_sha256: 87ab3e0bda1204524ecaac08b36b83b254c9b976c829585797b72ea82d508b15
  support: supports
  summary: The source assigns copper and zinc inhibition to DeoD and cites the PNP
    II study. The historical distinction between the two enzymes makes that assignment
    uncertain.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: pnp-metals
  kind: primary_source
  reference: PMID:3122852
  locator: Indexed abstract, title, enzyme specificity, metal effects and kinetic
    comparison.
  snapshot_sha256: ec1f1d32079f0dc7c88e4c1e71ffec9036933ad01781db995dea4b96aac6f081
  support: supports
  summary: The K-12 PNP II preparation showed inhibition by copper and zinc. Its abstract
    identifies a hexamer without a gene name. Hexameric stoichiometry also occurs
    for XapA.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: pnp-kinetic-name
  kind: primary_source
  reference: PMID:3125860
  locator: Indexed abstract, enzyme name and kinetic model, compared with the author
    list of PMID 3122852.
  snapshot_sha256: f4d1556cc489e9909757a20b58faf70c5cfdc3bdb796fdc87b33e3c0c2a655b9
  support: supports
  summary: The same three authors describe a hexamer as PNP II and propose a random
    Bi-Bi model with a dead-end complex. This paper supplies no second metal test
    in the abstract.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: pnp-distinction
  kind: primary_source
  reference: PMID:6437906
  locator: Indexed abstract, deoD mutants, regulatory revertants and cellular versus
    extract specificity.
  snapshot_sha256: 7e1416a59b96ee379110bbbafbe1a6a77d252226fb723d0be7a08e05c31886c4
  support: supports
  summary: The group calls DeoD PNPase 1. The second enzyme depends on pndR. An adenosine
    phenotype in cells did not reproduce in extracts.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: pnp-structural-gene
  kind: primary_source
  reference: PMID:3095187
  locator: Indexed abstract, two classes of mutations and genetic map.
  snapshot_sha256: 791d4c6ec98363f623fc5e313ac83b6a30ea881ee298bb4a9c87e0ba8a36ac7a
  support: supports
  summary: The authors place pndR next to pndA and identify pndA as the structural
    gene for PNPase 2. The study does not identify the preparation in the later inhibition
    assay.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: pnp-locus
  kind: database
  reference: UniProtKB:P45563
  locator: Genes, entry 0, synonyms and ordered locus names.
  snapshot_sha256: 22f9e67f3de93186a1ab085ebb8b109a4a2b23e947b4f461ccff469cc829078b
  support: supports
  summary: The reviewed K-12 entry identifies pndA with xapA at b2407. This is a nomenclature
    link to the second phosphorylase.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: pnp-regulator
  kind: database
  reference: UniProtKB:P23841
  locator: Genes, entry 0, synonyms and ordered locus names.
  snapshot_sha256: 8461104d43846e5f303d5bb16331dc01a4f06bf5fb352f4c19261d8c3890ab5d
  support: supports
  summary: The xapR entry at b2405 records pndR as a synonym. The historical regulator
    mutants are distinct from the wild-type reporter background.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: xdha-annotation
  kind: database
  reference: UniProtKB:Q46799
  locator: Comments 0–6, features 1–4, cross-references 8, 25 and 33.
  snapshot_sha256: 2f61ae644762d44230ce1c3f005a6524256f84635e2708cd5694dc77220dd4e2
  support: supports
  summary: The two NAD-linked equations coexist with an oxidase alternative. Four
    proposed cofactor contacts concern one Mo–molybdopterin. Heterotrimer formation
    is inferred.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: xdhb-annotation
  kind: database
  reference: UniProtKB:Q46800
  locator: Function and reaction comments, features 2–5 and cross-references 9, 29
    and 37.
  snapshot_sha256: e8c4284c390adbabc3d0f11c7dc9424ec5098ae3a7094c93bb8dee4a1ae16c60
  support: supports
  summary: The FAD contact regions come from similarity. This entry repeats the two
    oxidation equations without demonstrating turnover by isolated XdhB.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: xdhc-annotation
  kind: database
  reference: UniProtKB:Q46801
  locator: Comments 1 and 3, features 1–4 and cross-references 10, 29 and 35.
  snapshot_sha256: 0fa22cfcdbff155242ff4517617c6218d529984ca1209211a2bf1997db47a533
  support: supports
  summary: The reviewed entry assigns two clusters by similarity under CHEBI:190135.
    Three PROSITE contacts in one predicted domain do not establish cluster count.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: xdh-complex-model
  kind: database
  reference: https://www.ebi.ac.uk/intact/complex-ws/complex/CPX-5122
  locator: Complex Portal, complexAc, systematicName, evidenceType, functions, participants
    0–5 and linkedFeatures, crossReferences 3–6 and 11.
  snapshot_sha256: 9fa1a05bb1e355715d26c6159f820d29236f314b4d09c3de4dec52a16081bee6
  support: supports
  summary: The K-12 entry assigns NAD⁺ and cytoplasm by curator inference, ECO:0005547.
    Only XdhA and the molybdenum cofactor have explicit counts. Its Fe–S entry uses
    CHEBI:49601 without a count. This model provides no independent evidence of occupancy
    or electron transfer.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: xdh-native-model
  kind: database
  reference: EcoCyc:CPLX0-761
  locator: ECOLI 27.0, Protein comment, components and catalytic assignments.
  snapshot_sha256: fc615b976598946853d367ee13910521bf13ae45418da38fe93b4f8c838e7b0a
  support: supports
  summary: The proposed heterotrimer and the two reaction links rely on inference
    from the sequence and genetic study. The comment does not describe a purified
    XdhABC assay.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: xdh-tracer-limit
  kind: primary_source
  reference: PMID:10986234
  locator: PMC110974, Results sections 13–14, Figs. 5–6 and Discussion section 20.
  snapshot_sha256: f4b17cbf088d70acaf7f9e39eb8275208941eff46def37dadcbbe2da5913453d
  support: supports
  summary: The plotted tracer signal after deletion is reduced with residual counts.
    Dehydrogenase and oxidase assays were inconclusive. Sequence comparison suggested
    the other two subunits.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: add-transcript
  kind: primary_source
  reference: PMID:21572102
  locator: PMC3159470, sections 9 and 13.
  snapshot_sha256: 8c63c7c63b6113fca3888ea6d0882a3641ad3e9f5d5d1ac560e6c103705b7060
  support: supports
  summary: The adenine response of add was 17.61-fold under the specified MG1655 conditions.
    The authors exclude direct PurR regulation of add, apt and deoD.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: deo-inducers
  kind: primary_source
  reference: PMID:4931185
  locator: Wiley TDM PDF, pp. 533–537, Fig. 1A, Tables 1–3, phosphorylase assay and
    Discussion.
  snapshot_sha256: 6d24e6b30ef4dd3d1377911503955203cc8681ce5857f0181e80c2d7d41bfd52
  support: supports
  summary: The add mutant responded to inosine and guanosine. The authors attribute
    the selective adenosine response to deamination. With glucose, thymidine and deoxyadenosine
    each gave 3.7 times basal phosphorylase activity in K-12 58-161. The assay measured
    enzyme activity in extracts.
  accessed_at: '2026-12-19T10:47:33.642330Z'
- evidence_id: deo-regulatory-background
  kind: primary_source
  reference: PMID:4559263
  locator: Eur. J. Biochem. 27, 208–215. Tables 1–4 and 8, enzyme assays and discussion
    of deoR mutants.
  snapshot_sha256: 25ee32dbc3253d2395391fb14a7d3e6354eaa5fb149c47d7bbe6b9b92ad12ca4
  support: supports
  summary: The response to inosine and thymidine depended on the regulatory background.
    SØ343 showed induction while SØ331 had a high basal activity that did not rise
    further. Table 8 summarizes several studies.
  accessed_at: '2026-12-19T10:47:33.642330Z'
assessments:
- assessment_id: current-scope
  area: graph
  topic: Microbial pathway identity and current graph
  outcome: supported
  summary: The five K-12 reactions connect AMP to urate. The graph distinguishes cytosolic
    hydrolysis from periplasmic release and proposed NupG uptake. Primary evidence
    supports Add deamination and inosine phosphorolysis. The XdhABC electron acceptor,
    bound molybdenum cofactor and historical PNP II preparation remain uncertain.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
  evidence_ids:
  - native
  - ecoli-amp-layout
  - meta-amp-boundary
  - meta-urate-boundary
  - rhea-amp-29376
  - rhea-amp-24409
  - rhea-amp-27647
  - rhea-amp-24671
  - rhea-amp-16670
  - nupg-import
  - nupg-mapping
  - nupg-uptake
  - nupg-affinity
  - vesicle-control
  - usha-kinetics
  - periplasmic-growth
  - usha-closed-forms
  - usha-cobalt
  - usha-zinc
  - usha-manganese
  - phoa-phosphate
  - phoa-activation
  - apha-gene
  - apha-chemistry
  - apha-intermediate
  - apha-products
  - sure-metals
  - nagd-substrates
  - nagd-docking
  - nagd-gene
  - nagd-annotation
  - nagd-assembly
  - add-reading-frame
  - add-ammonia
  - add-fractions
  - add-nucleosides
  - add-chromatograms
  - pgef-first
  - pgef-first-figure
  - pgef-reassessment
  - pgef-constructs
  - cytosol-survey
  - cytosol-rows
  - isotope-reaction
  - deod-size
  - deod-kinetics
  - deod-conformation
  - deod-sequence
  - ppnp-pocket
  - ppnp-dimer
  - xapa-induction
  - xapa-index
  - xapa-pages
  - xapa-hexamer
  - xapa-guanine
  - xapr-reporter
  - xapr-promoter
  - xapr-unit
  - pnp-metal-source
  - pnp-metals
  - pnp-kinetic-name
  - pnp-distinction
  - pnp-structural-gene
  - pnp-locus
  - pnp-regulator
  - xdha-annotation
  - xdhb-annotation
  - xdhc-annotation
  - xdh-complex-model
  - xdh-native-model
  - xdh-tracer-limit
  - add-transcript
  - deo-inducers
  - deo-regulatory-background
- assessment_id: source-specific-support
  area: evidence
  topic: Claim-specific source support and causal interpretation
  outcome: supported
  summary: Extract induction, enzyme assays and promoter reporters answer different
    questions. Two Add preparations support the deamination product. The XapA specificity
    study separates phosphorolysis from deamination. The PgeF activity comparison
    and failed rescue limit the physiological claim. The six directional Rhea equations
    balance. Exact sequence comparisons distinguish deposited assemblies, mature chains
    and sequence conflicts. The historical gene mapping separates the two hexamers.
    The original 1971 activity table and the 1972 regulatory comparison resolve the
    inducer and background distinction.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
  evidence_ids:
  - native
  - ecoli-amp-layout
  - meta-amp-boundary
  - meta-urate-boundary
  - rhea-amp-29376
  - rhea-amp-24409
  - rhea-amp-27647
  - rhea-amp-24671
  - rhea-amp-16670
  - nupg-import
  - nupg-mapping
  - nupg-uptake
  - nupg-affinity
  - vesicle-control
  - usha-kinetics
  - periplasmic-growth
  - usha-closed-forms
  - usha-cobalt
  - usha-zinc
  - usha-manganese
  - phoa-phosphate
  - phoa-activation
  - apha-gene
  - apha-chemistry
  - apha-intermediate
  - apha-products
  - sure-metals
  - nagd-substrates
  - nagd-docking
  - nagd-gene
  - nagd-annotation
  - nagd-assembly
  - add-reading-frame
  - add-ammonia
  - add-fractions
  - add-nucleosides
  - add-chromatograms
  - pgef-first
  - pgef-first-figure
  - pgef-reassessment
  - pgef-constructs
  - cytosol-survey
  - cytosol-rows
  - isotope-reaction
  - deod-size
  - deod-kinetics
  - deod-conformation
  - deod-sequence
  - ppnp-pocket
  - ppnp-dimer
  - xapa-induction
  - xapa-index
  - xapa-pages
  - xapa-hexamer
  - xapa-guanine
  - xapr-reporter
  - xapr-promoter
  - xapr-unit
  - pnp-metal-source
  - pnp-metals
  - pnp-kinetic-name
  - pnp-distinction
  - pnp-structural-gene
  - pnp-locus
  - pnp-regulator
  - xdha-annotation
  - xdhb-annotation
  - xdhc-annotation
  - xdh-complex-model
  - xdh-native-model
  - xdh-tracer-limit
  - add-transcript
  - deo-inducers
  - deo-regulatory-background
- assessment_id: remaining-gaps
  area: completeness
  topic: Reassessment of previous findings and remaining evidence gaps
  outcome: concern
  summary: Keep the XdhABC finding open. The additional complex entry is a curator
    inference, and the separate oxidation studies do not determine acceptor or cofactor
    identity. A bounded provenance finding records the unresolved identity of PNP
    II. Both metal inhibition edges now carry prediction status.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
  evidence_ids:
  - native
  - ecoli-amp-layout
  - meta-amp-boundary
  - meta-urate-boundary
  - rhea-amp-29376
  - rhea-amp-24409
  - rhea-amp-27647
  - rhea-amp-24671
  - rhea-amp-16670
  - nupg-import
  - nupg-mapping
  - nupg-uptake
  - nupg-affinity
  - vesicle-control
  - usha-kinetics
  - periplasmic-growth
  - usha-closed-forms
  - usha-cobalt
  - usha-zinc
  - usha-manganese
  - phoa-phosphate
  - phoa-activation
  - apha-gene
  - apha-chemistry
  - apha-intermediate
  - apha-products
  - sure-metals
  - nagd-substrates
  - nagd-docking
  - nagd-gene
  - nagd-annotation
  - nagd-assembly
  - add-reading-frame
  - add-ammonia
  - add-fractions
  - add-nucleosides
  - add-chromatograms
  - pgef-first
  - pgef-first-figure
  - pgef-reassessment
  - pgef-constructs
  - cytosol-survey
  - cytosol-rows
  - isotope-reaction
  - deod-size
  - deod-kinetics
  - deod-conformation
  - deod-sequence
  - ppnp-pocket
  - ppnp-dimer
  - xapa-induction
  - xapa-index
  - xapa-pages
  - xapa-hexamer
  - xapa-guanine
  - xapr-reporter
  - xapr-promoter
  - xapr-unit
  - pnp-metal-source
  - pnp-metals
  - pnp-kinetic-name
  - pnp-distinction
  - pnp-structural-gene
  - pnp-locus
  - pnp-regulator
  - xdha-annotation
  - xdhb-annotation
  - xdhc-annotation
  - xdh-complex-model
  - xdh-native-model
  - xdh-tracer-limit
  - add-transcript
  - deo-inducers
  - deo-regulatory-background
  - predecessor
- assessment_id: projection-agreement
  area: representation
  topic: Native and generated graph agreement
  outcome: supported
  summary: The installed graph preserves the verified reaction input, product, evidence,
    coefficient and qualifier fields.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
  evidence_ids:
  - projection
findings:
- finding_id: xdhabc-physiological-support
  issue_key: adenosine-degradation-bacteria-20261213-xdhabc-physiological-support
  category: evidence
  severity: major
  status: open
  certainty: confirmed
  title: Physiological acceptor and cofactor of E. coli XdhABC remain unresolved
  description: Whole-cell and tracer results support a role in purine catabolism.
    Neither experiment resolves the acceptor of the two proposed XdhABC oxidations.
    The K-12 Complex Portal model and protein annotations share an inferred assembly
    and cofactor sites. The 2009 strain discrepancy still precludes assigning the
    two individual deletion curves. The physiological acceptor and XdhA cofactor remain
    unresolved.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
  field_paths:
  - mechanistic_edges
  - references
  - mechanistic_edges[id=adenosine-degradation-024]
  - mechanistic_edges[id=adenosine-degradation-027]
  - mechanistic_edges[id=adenosine-degradation-041]
  - mechanistic_edges[id=adenosine-degradation-042]
  - mechanistic_edges[id=adenosine-degradation-043]
  - mechanistic_edges[id=adenosine-degradation-053]
  - mechanistic_edges[id=adenosine-degradation-054]
  - mechanistic_edges[id=adenosine-degradation-068]
  - mechanistic_edges[id=adenosine-degradation-069]
  - mechanistic_edges[id=adenosine-degradation-070]
  - mechanistic_edges[id=adenosine-degradation-018]
  - mechanistic_edges[id=adenosine-degradation-021]
  - mechanistic_edges[id=adenosine-degradation-025]
  - mechanistic_edges[id=adenosine-degradation-028]
  - mechanistic_edges[id=adenosine-degradation-033]
  - mechanistic_edges[id=adenosine-degradation-034]
  - mechanistic_edges[id=adenosine-degradation-127]
  evidence_ids:
  - native
  - predecessor
  - source-bindings
  - mg1655-xanthine
  - xdh-domain-map
  - w3110-tracer
  - xdh-assay-limit
  - moca-growth
  - moca-strains
  - keio-strain-check
  - xdha-locus
  - mg1655-feeding
  - rhea-amp-24671
  - rhea-amp-16670
  - xdha-annotation
  - xdhb-annotation
  - xdhc-annotation
  - xdh-complex-model
  - xdh-native-model
  - xdh-tracer-limit
  normalization_reason: Both the reference domain map and the growth phenotypes are
    indirect. The strain conflict precludes assigning the two individual curves. Separate
    metabolite measurements support oxidation in whole cells but leave the NAD-linked
    reaction and cofactor identity unverified.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/adenosine-nucleotides-degradation-ii.yaml
    role: maintained pathway record
  previous_occurrences:
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T000111Z-adenosine-degradation-bacteria-causal-graph
    finding_id: xdhabc-physiological-support
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T143113Z-adenosine-xdhabc-strain-feeding
    finding_id: xdhabc-physiological-support
  - repository: CultureBotAI/PathwayMech
    review_id: 20261215T214147Z-adenosine-nucleotides-degradation-ii-add-zinc
    finding_id: xdhabc-physiological-support
  - repository: CultureBotAI/PathwayMech
    review_id: 20261217T133729Z-ecoli-xanthine-oxidation
    finding_id: xdhabc-physiological-support
- finding_id: pnp-metal-provenance
  issue_key: adenosine-degradation-bacteria-20261219-pnp-metal-provenance
  category: evidence
  severity: minor
  status: open
  certainty: confirmed
  title: The identity of the historical PNP II preparation remains uncertain
  description: EcoCyc attaches copper and zinc inhibition to DeoD. The linked paper
    names hexameric PNP II. Earlier work from overlapping authors calls DeoD PNPase
    1 and identifies the second enzyme with the pndA locus now named xapA. Both enzymes
    form hexamers. The exact preparation in the metal study remains unverified.
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
  field_paths:
  - mechanistic_edges[id=adenosine-degradation-089]
  - mechanistic_edges[id=adenosine-degradation-090]
  - references
  evidence_ids:
  - native
  - source-bindings
  - pnp-metal-source
  - pnp-metals
  - pnp-kinetic-name
  - pnp-distinction
  - pnp-structural-gene
  - pnp-locus
  - pnp-regulator
  - xapa-hexamer
  - deod-size
  - deod-sequence
  - xapa-guanine
  normalization_reason: The record now marks both targets as uncertain predictions
    and preserves the source attribution. The remaining gap concerns the provenance
    of a historical preparation. It does not change the supported inosine reaction
    or establish metal inhibition of XapA.
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/adenosine-nucleotides-degradation-ii.yaml
    role: maintained pathway record
actions:
- action_id: resolve-xdhabc-physiological-support
  description: Seek direct measurements that distinguish the electron acceptor and
    chemical cofactor of identified E. coli XdhABC. Preserve the distinctions between
    the two substrates, the separate XdhD and YagTSR results, and the incompatible
    single-mutant labels in the paper and stock catalog.
  finding_ids:
  - xdhabc-physiological-support
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/adenosine-nucleotides-degradation-ii.yaml
    role: maintained pathway record
  acceptance_checks:
  - Retain exact inspected source bytes, claim-specific locators and preparation or
    structure identity.
  - Write supported changes through native history and save a successor scientific
    review.
- action_id: trace-pnp-metal-preparation
  description: Inspect the original 1987 purification and strain references for the
    copper and zinc measurements. Link the assayed preparation to a particular gene
    only if the source establishes it. Keep the two historical nomenclatures visible
    until the conflict is resolved.
  finding_ids:
  - pnp-metal-provenance
  target_ids:
  - MetaCyc:SALVADEHYPOX-PWY
  owner_paths:
  - repository: CultureBotAI/PathwayMech
    path: data/pathways/adenosine-nucleotides-degradation-ii.yaml
    role: maintained pathway record
  acceptance_checks:
  - Record the strain or distinguishing biochemical evidence and exact article locator
    for the assayed enzyme.
  - Reassess both metal edges together and preserve independent evidence for phosphorolysis
    and expression.
limitations:
- Scientific self-review. Supplementary Figure S4 was not available for direct inspection.
  The range for the three constructs comes from the main text, so an individual value
  is not assigned to ZFJ13.
- In the 2022 study the hypoxanthine-fed BW25113(F′) experiment did not isolate the
  second oxidation or measure a physiological electron acceptor. The 2025 study supplied
  xanthine directly to MG1655 cultures.
- The 2022 result does not measure all culture conditions. Protein and cofactor assignments
  in the immutable predecessor retain their original evidence grades.
- The E. coli Add zinc cofactor and one-ion-per-subunit assignment are predicted by
  HAMAP MF_00540. Zinc affected a coupled color readout in one study and was supplied
  to the expression culture in another. These experiments establish adenosine deamination
  but leave the native metal and its occupancy unresolved.
- The 2025 Results specify M9 glucose with xanthine for Figure 4b–c. Its general metabolite
  preparation section describes LB conditions with other substrates. The graph uses
  the Results and panel-specific caption. Abundance is in arbitrary units.
- The catalog verifies the stock identifiers. It cannot establish which cultures the
  authors actually assayed. The conflicting single-mutant observations remain unassigned.
- The XdhABC cofactor and subunit assignments remain predictions. Neumann et al. measured
  purified YagTSR. Li et al. characterized the separate reductive XdhD reaction. Neither
  result identifies the cofactor bound to XdhABC.
- The NupG binding and uptake studies and the periplasmic hydrolysis experiments used
  independent preparations. The two transport handoffs are predictions. Cytosolic
  fraction recovery does not imply exclusive localization.
- The historical induction assays report enzyme levels through extract activity. They
  do not measure DNA binding, steady-state messenger RNA or the relative flux through
  each phosphorylase. The exact inducer effects vary across backgrounds.
- The two historical metal effects remain EcoCyc assignments with uncertain protein
  identity. The genetic and structural evidence does not justify assigning the assay
  to XapA without checking the preparation.
- The NagD monomer annotation conflicts with the 2C4N assembly. The separate 3′-AMP
  and surrogate substrate results do not establish a preferred metal for cellular
  5′-AMP hydrolysis. The PgeF studies do not establish physiological purine flux.
- Full text, scans, coordinates, supplements and indexed abstracts support different
  claims. Protein cross-references and the Complex Portal model share evidence. The
  2022 supplementary document was identified but could not be retrieved for inspection.
related_reviews:
- repository: CultureBotAI/PathwayMech
  review_id: 20261217T133729Z-ecoli-xanthine-oxidation
  relationship: Scientific successor explicitly reassessing every prior finding with
    exact lineage and current source scope.
notes:
- Structural mapping distinguishes the two hexamers but cannot identify the preparation
  in the historical metal study. The whole-cell phenotype does not identify the physiological
  electron acceptor.
- Historical evidence remains in the linked immutable predecessor. Current counts
  and access statements refer only to this inspected revision.
```
